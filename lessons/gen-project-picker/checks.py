# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-project-picker: the second step of the project gen, where the learner's image generator
makes several candidates and lets CLIP pick the best. The course's run (data/course-project-picker.json, the vectors
in data/course-project-picker.npz and the pictures in data/course-project-picker/, made by
data/tools/record_course_project_picker.py): the lighthouse of gen-image-prompts at eight seeds, without a sketch and
with the sketch of gen-control-sketch, each scored by CLIP, and a bridge with and without the word LIGHTHOUSE written
across it. A function that gives CLIP's score for a picture and a prompt (score), one that makes a candidate per
seed, scores each and keeps the best (pick), and one that saves a picture with every setting of a dict (keep), each
saved in the learner's project as work/projects/gen/<module>.py. The checks use a stand-in for the pipeline that plays
back the course's pictures (Recording), and a stand-in for CLIP that plays back the vectors CLIP made of them
(StandInClip). And the pictures: the learner's scores beside the course's, the candidates with the one the learner's
pick chose, the files the learner's keep writes, the eight candidates to pick from by eye, and the bridge with the
word; the demo runs the learner's pick and keep with the real models."""
import base64
import html
import io
import re
import shutil
import tempfile
import zlib
from pathlib import Path

import numpy as np

from everything_ai import check, imagegen, paths, projects, yours
from everything_ai.check import FunctionBox, Mistake, kept

LESSON = "gen-project-picker"
LANGS = ("en", "nl")
projects.provide("gen-project-generator")   # gen/png.py, which keep imports, even when step 1 was skipped
projects.builds_on(("gen", "judge", "gen-project-picker", "score"))   # pick imports the learner's score

DATA = "data/course-project-picker.json"     # see data/README.md
VECTORS = "data/course-project-picker.npz"
FOLDER = "data/course-project-picker"
CLIP_FILE = ("laion/CLIP-ViT-B-32-laion2B-s34B-b79K", "open_clip_model.safetensors")   # everything_ai.clip.FILE
PINS = imagegen.files(adapter=True) + [CLIP_FILE]   # what the demo downloads
DOWNLOADS = {"Stable Diffusion 1.5, a T2I-Adapter and CLIP": PINS}   # for the line under the header

PROMPT = "a lighthouse on a rocky coast, watercolor, at sunset"   # the lighthouse of gen-image-prompts
SEEDS = (0, 1, 2, 3, 4, 5, 6, 7)    # the candidates of the course's run
STEPS = 4
STRENGTH = 0.75                     # of the sketch, in the course's run
OTHER_PROMPTS = ("a stone tower on a snowy hill, oil painting",)
BRIDGE = "a stone bridge over a river, oil painting"
BRIDGE_SEED = 0
WORD = "LIGHTHOUSE"
TILE = 160                          # pixels on each side of a picture of the course's run, as the lesson keeps it
SIZE = 512                          # pixels on each side of a picture of Stable Diffusion 1.5, and of a sketch
NUMBERS = SIZE * SIZE * 3           # the numbers of one picture: 786,432
WIDTH = 330
# the course's sketch, as gen-control-sketch draws it: a horizon line and the outline of a tower
HORIZON, LINE = 318, 4
TOWERS = {"left": (120, 100, 322, 160), "right": (120, 352, 322, 412)}


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def _torch():
    import torch
    return torch


# ======== the recorded run =============================================================================================

def recorded() -> dict:
    """The course's run (data/course-project-picker.json): its settings, and per candidate its seed, whether the
    sketch steered it, its seconds, SHA-256 and CLIP scores; and the bridge with and without the word."""
    import json
    return kept((LESSON, "recorded"), lambda: json.loads((paths.ROOT / DATA).read_text(encoding="utf-8")))


def vectors() -> dict:
    """The vectors CLIP made in the course's run, each of length 1: `images` by picture name, `texts` by prompt."""
    def make():
        with np.load(paths.ROOT / VECTORS) as d:
            return {"images": dict(zip(d["names"].tolist(), d["images"])),
                    "texts": dict(zip(d["prompts"].tolist(), d["texts"]))}
    return kept((LESSON, "vectors"), make)


def name(seed: int, steered: bool) -> str:
    return f"{'sketch' if steered else 'none'}-seed{seed}"


def tile(name_: str) -> np.ndarray:
    """A picture of the course's run, TILE by TILE by 3 numbers from 0 to 255: a candidate, such as "none-seed0" or
    "sketch-seed3", or "bridge" or "bridge-word"."""
    def make():
        from PIL import Image
        with Image.open(paths.ROOT / FOLDER / f"{name_}.jpg") as picture:
            return np.array(picture.convert("RGB"))
    return kept((LESSON, "tile", name_), make).copy()


def candidates(steered: bool) -> list:
    """The candidates of the course's run without the sketch, or with it, in the order of SEEDS."""
    return [p for s in SEEDS for p in recorded()["pictures"] if p["seed"] == s and p["sketch"] == steered]


def clip_score(name_: str, prompt: str = PROMPT) -> float:
    """CLIP's score in the course's run: 100 times the cosine similarity of a picture and a prompt."""
    for p in recorded()["pictures"]:
        if p["name"] == name_:
            return p["scores"][prompt]
    kind = "plain" if name_ == "bridge" else "word"
    return recorded()["bridge_scores"][kind][prompt]


def best_seed(steered: bool) -> int:
    pictures = candidates(steered)
    return max(pictures, key=lambda p: p["scores"][PROMPT])["seed"]


def spread(steered: bool) -> tuple:
    """The lowest and the highest score of the candidates for the prompt."""
    scores = [p["scores"][PROMPT] for p in candidates(steered)]
    return min(scores), max(scores)


def seconds() -> float:
    """The mean seconds of a candidate in the course's run."""
    times = [p["seconds"] for p in recorded()["pictures"]]
    return sum(times) / len(times)


def differ(seed: int) -> int:
    """How many of the 786,432 numbers of the candidate of `seed` with the sketch differ from the one without."""
    return next(p["differ"] for p in recorded()["pictures"] if p["seed"] == seed and p["sketch"])


def _png_source(pixels: np.ndarray, fmt: str = "PNG") -> str:
    from PIL import Image
    out = io.BytesIO()
    Image.fromarray(np.asarray(pixels, dtype=np.uint8)).save(out, format=fmt, optimize=True)
    kind = "png" if fmt == "PNG" else "jpeg"
    return f"data:image/{kind};base64," + base64.b64encode(out.getvalue()).decode("ascii")


def _jpeg_source(name_: str) -> str:
    """A picture of the course's run as it is in data/: its JPEG, as it is."""
    data = (paths.ROOT / FOLDER / f"{name_}.jpg").read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(data).decode("ascii")


# ======== the sketch ===================================================================================================

def course_sketch(side: str = "left") -> np.ndarray:
    """The course's sketch of gen-control-sketch, SIZE by SIZE numbers from 0 to 1: the horizon, and the outline of
    the tower on the left or on the right."""
    def make():
        sketch = np.zeros((SIZE, SIZE), dtype=np.float32)
        sketch[HORIZON:HORIZON + LINE, :] = 1.0
        top, left, bottom, right = TOWERS[side]
        sketch[top:top + LINE, left:right] = 1.0
        sketch[bottom - LINE:bottom, left:right] = 1.0
        sketch[top:bottom, left:left + LINE] = 1.0
        sketch[top:bottom, right - LINE:right] = 1.0
        return sketch
    return kept((LESSON, "sketch", side), make).copy()


class _Value:
    """A value of the check that names itself in a call, as `sketch`, and is made new for every call."""

    def __init__(self, name_: str, make):
        self.name, self.make = name_, make

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.make()


SKETCH = _Value("sketch", lambda: course_sketch("left"))


# ======== the stand-ins ================================================================================================

def _clean(text: str) -> str:
    """A prompt as the text encoder reads it: one space between words, lowercase (everything_ai.clip_tokenizer.clean)."""
    import unicodedata
    return " ".join(unicodedata.normalize("NFC", text).split()).lower()


def _sketch_kind(sketch, strength) -> str | None:
    """"none", "sketch" (the course's sketch at the strength of the course's run) or None (anything else)."""
    if sketch is None or strength == 0:
        return "none"
    if (isinstance(sketch, np.ndarray) and sketch.shape == (SIZE, SIZE) and np.array_equal(sketch, course_sketch("left"))
            and abs(float(strength) - STRENGTH) < 1e-9):
        return "sketch"
    return None


def picture_for(prompt: str, negative: str, seed: int, steps: int, sketch=None, strength: float = 1.0) -> np.ndarray:
    """What the stand-in pipeline makes: the course's candidate for the prompt of the run without a negative prompt
    at a seed of the run and 4 steps, with no sketch or with the course's sketch at its strength; else blocks of color
    worked out from the settings, the same for the same settings."""
    kind = _sketch_kind(sketch, strength)
    if _clean(prompt) == PROMPT and _clean(negative) == "" and seed in SEEDS and steps == STEPS and kind is not None:
        return tile(name(seed, kind == "sketch"))
    marks = "none" if kind == "none" else (zlib.crc32(np.asarray(sketch, dtype=np.float32).tobytes()), float(strength))
    key = repr((_clean(prompt), _clean(negative), seed, steps, marks)).encode("utf-8")
    rng = np.random.default_rng(zlib.crc32(key))
    blocks = rng.integers(40, 230, size=(4, 4, 3))
    return np.repeat(np.repeat(blocks, TILE // 4, axis=0), TILE // 4, axis=1).astype(np.uint8)


class Recording:
    """A stand-in for the pipeline of the course (everything_ai.stable_diffusion.Pipeline) that runs no model: its
    `make` takes the same arguments, checks them as the real one does, writes down every call, and gives the picture
    of picture_for, TILE by TILE pixels."""

    def __init__(self, name_: str = "pipeline"):
        self.name = name_
        self.calls = []

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self

    def make(self, prompt, negative="", seed=0, steps=4, size=SIZE, guidance=2.0, on_step=None, sketch=None,
             strength=1.0, features=None):
        for what, value in (("prompt", prompt), ("negative prompt", negative)):
            if not isinstance(value, str):
                raise TypeError(f"the {what} is a text, not {type(value).__name__}")
        if isinstance(seed, bool) or not isinstance(seed, (int, np.integer)):
            raise RuntimeError(f"manual_seed expected a long, but got {type(seed).__name__}")
        if isinstance(steps, bool) or not isinstance(steps, (int, np.integer)):
            raise TypeError(f"'{type(steps).__name__}' object cannot be interpreted as an integer")
        if sketch is not None and not (isinstance(sketch, np.ndarray) and sketch.shape == (SIZE, SIZE)):
            raise ValueError(f"the sketch is {SIZE} by {SIZE} numbers from 0 to 1, not {type(sketch).__name__}")
        self.calls.append((prompt, negative, int(seed), int(steps), sketch is not None, strength))
        return picture_for(prompt, negative, int(seed), int(steps), sketch, strength)


PIPELINE = Recording()


def _unit(v: np.ndarray) -> np.ndarray:
    return (v / np.linalg.norm(v)).astype(np.float32)


class StandInClip:
    """A stand-in for CLIP (everything_ai.clip.CLIP) that runs no network: `encode_image` and `encode_text` take what
    the real ones take, (n, 3, 224, 224) from `prepare` and (n, 77) from `ids`, and give a vector of length 1 for each,
    (n, 512): the vector CLIP made in the course's run for a picture or a prompt of the run, else one worked out from
    the picture's colors or the text's tokens."""

    def __repr__(self):
        return "model"

    def __deepcopy__(self, memo):
        return self

    def scale(self) -> float:
        return 100.0

    def _prepared(self) -> list:
        """(prepared tile, vector) for every picture of the course's run."""
        def make():
            from everything_ai import clip
            return [(clip.prepare(tile(n)), v) for n, v in vectors()["images"].items()]
        return kept((LESSON, "prepared"), make)

    def encode_image(self, pictures):
        torch = _torch()
        if not isinstance(pictures, torch.Tensor):
            kind = type(pictures)
            kind = kind.__name__ if kind.__module__ == "builtins" else f"{kind.__module__}.{kind.__name__}"
            raise TypeError(f"conv2d() received an invalid combination of arguments - got ({kind}, "
                            "Parameter, NoneType, tuple, tuple, tuple, int)")
        if pictures.dim() != 4 or tuple(pictures.shape[1:]) != (3, 224, 224):
            raise RuntimeError(f"Expected input of shape (n, 3, 224, 224), as prepare makes it, but got "
                               f"{tuple(pictures.shape)}")
        out = []
        for x in pictures.float():
            for prepared, v in self._prepared():
                if float((prepared[0] - x).abs().max()) < 1e-4:
                    out.append(v)
                    break
            else:
                small = torch.nn.functional.adaptive_avg_pool2d(x[None], 4).flatten().numpy()
                projection = kept((LESSON, "projection"), lambda: np.random.default_rng(0).normal(size=(48, 512)))
                out.append(_unit(small @ projection + 0.5 * projection.sum(axis=0)))
        return torch.tensor(np.stack(out))

    def encode_text(self, ids_):
        torch = _torch()
        if not isinstance(ids_, torch.Tensor) or ids_.dim() != 2 or ids_.shape[1] != 77:
            shape = tuple(ids_.shape) if isinstance(ids_, torch.Tensor) else type(ids_).__name__
            raise RuntimeError(f"Expected token numbers of shape (n, 77), as ids makes them, but got {shape}")
        known = kept((LESSON, "text-ids"), lambda: {tuple(_ids([p])[0].tolist()): v for p, v in vectors()["texts"].items()})
        out = []
        for row in ids_.tolist():
            v = known.get(tuple(row))
            if v is None:
                v = _unit(np.random.default_rng(zlib.crc32(repr(row).encode("utf-8"))).normal(size=512))
            out.append(v)
        return torch.tensor(np.stack(out))


def _ids(texts: list):
    from everything_ai import clip
    return clip.ids(texts)


MODEL = StandInClip()


# ======== saving =======================================================================================================

def read_settings(text: str) -> dict | None:
    """The settings of a settings file: each line split at its first colon, the value without the spaces around it.
    None when a line has no colon."""
    out = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            return None
        key, value = line.split(":", 1)
        out[key.strip()] = value.strip()
    return out


def _read_png(path: Path):
    from PIL import Image
    try:
        with Image.open(path) as picture:
            return np.array(picture.convert("RGB"))
    except Exception:   # noqa: BLE001   not a picture
        return "unreadable"


class Shown(str):
    """A path the way the lesson shows it, such as "pictures/best": in a check it leads into the case's own folder."""

    def __deepcopy__(self, memo):
        return self


class Settings(dict):
    """A dict of settings that names itself in a call, as `settings`."""

    def __init__(self, name_: str, items: dict):
        super().__init__(items)
        self.name = name_

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return Settings(self.name, dict(self))


class Kept:
    """What a keep did in its folder: the picture in the .png it saved, the text of the .txt and its settings, and
    every file it wrote."""

    def __init__(self, picture, settings, text, files):
        self.picture, self.settings, self.text, self.files = picture, settings, text, files

    def __eq__(self, other):
        return isinstance(other, Kept) and same_kept(self, other)

    def __repr__(self):
        return f"Kept({self.files}, {self.settings})"


def _same_pixels(a, b) -> bool:
    if isinstance(a, np.ndarray) and isinstance(b, np.ndarray):
        return a.shape == b.shape and bool((a == b).all())
    return a is None and b is None or (isinstance(a, str) and a == b)


def same_kept(a, b) -> bool:
    if not isinstance(a, Kept) or not isinstance(b, Kept):
        return check.same_value(a, b)
    return a.files == b.files and a.settings == b.settings and _same_pixels(a.picture, b.picture)


class _KeepBox(FunctionBox):
    """keep writes files: every case runs in a folder of its own, where the path of the case (a Shown) leads."""

    def _run(self, fn, case):
        folder = Path(tempfile.mkdtemp(prefix="eai-gen-"))
        try:
            (folder / "pictures").mkdir()
            args = [str(folder / a) if isinstance(a, Shown) else dict(a) if isinstance(a, Settings) else check._copy(a)
                    for a in case]
            fn(*args)
            base = folder / case[0]
            png, txt = base.with_name(base.name + ".png"), base.with_name(base.name + ".txt")
            files = tuple(sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()))
            text = txt.read_text(encoding="utf-8", errors="replace") if txt.exists() else None
            return Kept(_read_png(png) if png.exists() else None,
                        read_settings(text) if text is not None else None, text, files)
        finally:
            shutil.rmtree(folder, ignore_errors=True)


# ======== the course's answers =========================================================================================

def score(model, pixels, prompt):
    from everything_ai.clip import ids, prepare
    image = model.encode_image(prepare(pixels))
    text = model.encode_text(ids([prompt]))
    return float(100 * (image @ text.T))


# ======== the pictures =================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = ("font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;"
            "max-width:var(--ea-measure)")
_SMALL = "font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2);line-height:1.35"
_CODE = ("font-family:var(--ea-font-code);font-size:11px;color:var(--ea-ink);background:var(--ea-inset);"
         "border:1px solid var(--ea-line);border-radius:4px;padding:6px 8px;margin:0;white-space:pre-wrap;"
         "overflow-wrap:anywhere;max-width:100%;box-sizing:border-box")


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code and *words* in italics."""
    return "".join(f"<code>{part}</code>" if k % 2 else re.sub(r"\*([^*]+)\*", r"<em>\1</em>", part)
                   for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _img(source: str, alt: str, width: int, chosen: bool = False) -> str:
    ring = "outline:3px solid var(--ea-pred);outline-offset:1px;" if chosen else ""
    return (f'<img src="{source}" alt="{html.escape(alt)}" width="{width}" height="{width}" '
            f'style="display:block;width:{width}px;height:{width}px;border-radius:3px;{ring}">')


def _empty(text_: str, width: int) -> str:
    return (f'<div style="width:{width}px;height:{width}px;border:1px dashed var(--ea-line);border-radius:3px;'
            f'display:flex;align-items:center;justify-content:center;text-align:center;padding:4px;'
            f'box-sizing:border-box;{_SMALL}">{html.escape(text_)}</div>')


def _labeled(label: str, body: str, below: str = "") -> str:
    tail = f'<div style="{_SMALL}">{below}</div>' if below else ""
    return (f'<div style="display:flex;flex-direction:column;gap:3px"><div style="{_SMALL}">{_marked(label)}</div>'
            f'{body}{tail}</div>')


def _cell(source: str, alt: str, width: int, label: str, chosen: bool = False, bad: bool = False) -> str:
    color = "var(--ea-loss-text)" if bad else ("var(--ea-pred-text)" if chosen else "var(--ea-ink-2)")
    weight = "font-weight:600;" if chosen else ""
    return (f'<div style="display:flex;flex-direction:column;gap:3px;width:{width}px">{_img(source, alt, width, chosen)}'
            f'<div style="font-family:var(--ea-font-ui);font-size:12px;color:{color};{weight}text-align:center">'
            f'{html.escape(label)}</div></div>')


def _grid(cells: list) -> str:
    return f'<div style="display:flex;gap:8px 6px;flex-wrap:wrap;margin:6px 0">{"".join(cells)}</div>'


IDEA_TEXT = {
    "en": {"title": "Make several, score each, keep the best",
           "seeds": "seeds 0 to 3, the same prompt", "score": "CLIP's score for the prompt",
           "best": "the best: seed {s}", "kept": "saved with its settings and its score",
           "alt": "Four candidates of the lighthouse at seeds 0 to 3, each with CLIP's score for the prompt; the one with the highest score is kept, with its settings and its score."},
    "nl": {"title": "Maak er een paar, geef elk een score, houd het beste",
           "seeds": "seeds 0 tot 3, dezelfde prompt", "score": "de score van CLIP voor de prompt",
           "best": "het beste: seed {s}", "kept": "bewaard met de instellingen en de score",
           "alt": "Vier kandidaten van de vuurtoren bij seeds 0 tot 3, elk met de score van CLIP voor de prompt; de kandidaat met de hoogste score blijft over, met de instellingen en de score."},
}


def idea_html(lang: str) -> str:
    """The idea of the lesson: four candidates of the course's run, each with CLIP's score, the best one marked."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    four = [p for p in candidates(False) if p["seed"] < 4]
    best = max(four, key=lambda p: p["scores"][PROMPT])
    cells = [_cell(_jpeg_source(p["name"]), f"seed {p['seed']}", 74, number(p["scores"][PROMPT], lang, 1),
                   chosen=p is best) for p in four]
    arrow = f'<div style="{_SMALL};text-align:center">↓</div>'
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px">'
            f'<div style="{_SMALL}">{html.escape(w["seeds"])}</div>{_grid(cells)}'
            f'<div style="{_SMALL}">{html.escape(w["score"])}</div>{arrow}'
            f'<div style="{_SMALL};color:var(--ea-pred-text);font-weight:600">{html.escape(w["best"].format(s=best["seed"]))}</div>'
            f'<div style="{_SMALL}">{html.escape(w["kept"])}</div></div>')
    return yours.figure(w["title"], body, alt=w["alt"])


EYE_TEXT = {
    "en": {"title": "Which would you keep?", "title_sketch": "Which would you keep? With the sketch",
           "pick": "Pick the one you would keep, with the buttons above the pictures.",
           "yours": "yours", "clip": "CLIP's",
           "same": "CLIP agrees with you: seed {s} has the highest score, {v}.",
           "other": "CLIP put your seed {s} at place {k} of 8, with {v}. Its own pick is seed {b}, with {bv}: {d} more.",
           "alt": "The eight candidates of the lighthouse at seeds 0 to 7, each with CLIP's score once you have picked one."},
    "nl": {"title": "Welke zou jij houden?", "title_sketch": "Welke zou jij houden? Met de schets",
           "pick": "Kies de kandidaat om te houden, met de knoppen boven de beelden.",
           "yours": "jouw keus", "clip": "van CLIP",
           "same": "CLIP is het met je eens: seed {s} heeft de hoogste score, {v}.",
           "other": "CLIP zette jouw seed {s} op plaats {k} van 8, met {v}. De eigen keus van CLIP is seed {b}, met {bv}: {d} meer.",
           "alt": "De acht kandidaten van de vuurtoren bij seeds 0 tot 7, elk met de score van CLIP zodra je er een gekozen hebt."},
}


def eye_html(choice, steered: bool, lang: str) -> str:
    """The eight candidates of the course's run (without the sketch, or with it); once the learner picked one, every
    score, the learner's pick and CLIP's marked, and where CLIP put the learner's pick."""
    lang = _lang(lang)
    w = EYE_TEXT[lang]
    pictures = candidates(steered)
    best = best_seed(steered)
    picked = None if choice is None else int(choice)
    cells = []
    for p in pictures:
        if picked is None:
            label = f"seed {p['seed']}"
        else:
            label = f"seed {p['seed']}: {number(p['scores'][PROMPT], lang, 1)}"
        cells.append(_cell(_jpeg_source(p["name"]), f"seed {p['seed']}", 74, label,
                           chosen=picked is not None and p["seed"] == best))
    body = _grid(cells)
    if picked is None:
        body += _note(w["pick"])
    else:
        order = sorted(pictures, key=lambda p: -p["scores"][PROMPT])
        place = 1 + [p["seed"] for p in order].index(picked)
        mine = next(p for p in pictures if p["seed"] == picked)["scores"][PROMPT]
        top = order[0]["scores"][PROMPT]
        if picked == best:
            body += _note(w["same"].format(s=picked, v=number(mine, lang, 1)))
        else:
            body += _note(w["other"].format(s=picked, k=place, v=number(mine, lang, 1), b=best, bv=number(top, lang, 1),
                                            d=number(top - mine, lang, 1)))
    return yours.figure(w["title_sketch" if steered else "title"], body, alt=w["alt"])


BRIDGE_TEXT = {
    "en": {"title": "A word in the picture",
           "plain": "the bridge", "word": "the bridge with the word",
           "for": "score for *{p}*", "lighthouse": "the lighthouse prompt", "own": "its own prompt",
           "alt": "The bridge, and the same bridge with the word LIGHTHOUSE written across it, each with its CLIP score for the lighthouse prompt and for its own prompt."},
    "nl": {"title": "Een woord in het beeld",
           "plain": "de brug", "word": "de brug met het woord",
           "for": "score voor *{p}*", "lighthouse": "de prompt van de vuurtoren", "own": "de eigen prompt",
           "alt": "De brug, en dezelfde brug met het woord LIGHTHOUSE erop, elk met de score van CLIP voor de prompt van de vuurtoren en voor de eigen prompt."},
}


def bridge_html(lang: str) -> str:
    """The bridge of the course's run with and without the word, with CLIP's scores for the lighthouse and for the
    bridge's own prompt."""
    lang = _lang(lang)
    w = BRIDGE_TEXT[lang]
    cells = []
    for kind, n in (("plain", "bridge"), ("word", "bridge-word")):
        light, own = clip_score(n, PROMPT), clip_score(n, BRIDGE)
        below = (f'{html.escape(w["lighthouse"])}: <b>{number(light, lang, 1)}</b><br>'
                 f'{html.escape(w["own"])}: {number(own, lang, 1)}')
        cells.append(_labeled(w[kind], _img(_jpeg_source(n), w[kind], 140), below))
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="display:flex;gap:12px;flex-wrap:wrap;'
            f'max-width:{WIDTH}px">{"".join(cells)}</div>')
    return yours.figure(w["title"], body, alt=w["alt"])


PICTURE_SECONDS = 5   # what the learner's function gets for a picture

YOURS_TEXT = {
    "en": {
        "score": {"title": "Your score on four pictures",
                  "intro": "Your `score` with the stand-in `model`, on four pictures of the course's run, each with the lighthouse prompt.",
                  "yours": "yours: {v}", "course": "course: {v}",
                  "names": {"none-seed0": "seed 0", "sketch-seed3": "seed 3, sketch", "bridge": "the bridge",
                            "bridge-word": "with the word"},
                  "ok": "The same four scores as the course's: 100 times the cosine similarity of the picture's vector and the prompt's.",
                  "off": "Not every score is the course's; the course gives 100 times the cosine similarity.",
                  "none": "Your function stopped with an error, or gave no number back, so there is nothing to show yet.",
                  "alt": "Four pictures of the course's run, each with the score your function gives for the lighthouse prompt and the course's score."},
        "pick": {"title": "The candidates your pick made",
                 "intro": "Your `pick` with the stand-in pipeline and `model`, on the lighthouse at seeds 0 to 7 with the course's sketch: every candidate with the score your `pick` gives it.",
                 "chosen": "Your `pick` keeps seed {s}, with {v}: the highest score, framed.",
                 "off": "Your `pick` keeps seed {s}; the course's keeps seed {b}, the one with the highest score.",
                 "none": "Your function stopped with an error, or did not give back a seed, a picture and the scores, so there is nothing to show yet.",
                 "alt": "Eight candidates of the lighthouse, each with its score, and the one your pick keeps framed."},
        "keep": {"title": "The files your keep writes",
                 "intro": "Your `keep` on the best picture and its seven settings, in a folder of its own: what is in `pictures/` afterward.",
                 "png": "`pictures/best.png`", "txt": "`pictures/best.txt`",
                 "no_png": "no .png file", "no_txt": "no .txt file", "unreadable": "not a picture",
                 "others": "Your `keep` also wrote: {files}.",
                 "ok": "The picture and a line for each of its seven settings, the sketch, the strength and the score among them.",
                 "off": "The course's `keep` writes the picture, and a line `name: value` for every setting in `settings`.",
                 "none": "Your function stopped with an error, so there is nothing to show yet.",
                 "alt": "The picture your keep saved, and beside it the text of the settings file it wrote."},
    },
    "nl": {
        "score": {"title": "Je score op vier beelden",
                  "intro": "Je `score` met het vervangende `model`, op vier beelden uit de run van de course, elk met de prompt van de vuurtoren.",
                  "yours": "jij: {v}", "course": "course: {v}",
                  "names": {"none-seed0": "seed 0", "sketch-seed3": "seed 3, schets", "bridge": "de brug",
                            "bridge-word": "met het woord"},
                  "ok": "Dezelfde vier scores als in de course: 100 keer de cosine similarity van de vector van het beeld en de vector van de prompt.",
                  "off": "Niet elke score is gelijk aan de score van de course; de course geeft 100 keer de cosine similarity.",
                  "none": "Je functie stopte met een fout, of gaf geen getal terug, en er valt nog niets te laten zien.",
                  "alt": "Vier beelden uit de run van de course, elk met de score van je functie voor de prompt van de vuurtoren en de score van de course."},
        "pick": {"title": "De kandidaten van je pick",
                 "intro": "Je `pick` met de vervangende pipeline en het vervangende `model`, op de vuurtoren bij seeds 0 tot 7 met de schets van de course: elke kandidaat met de score van je `pick`.",
                 "chosen": "Je `pick` houdt seed {s}, met {v}: de hoogste score, met een kader.",
                 "off": "Je `pick` houdt seed {s}; de `pick` van de course houdt seed {b}, de kandidaat met de hoogste score.",
                 "none": "Je functie stopte met een fout, of gaf geen seed, beeld en scores terug, en er valt nog niets te laten zien.",
                 "alt": "Acht kandidaten van de vuurtoren, elk met de score, en een kader om de kandidaat van je pick."},
        "keep": {"title": "De bestanden van je keep",
                 "intro": "Je `keep` op het beste beeld en de zeven instellingen, in een eigen map: wat er daarna in `pictures/` staat.",
                 "png": "`pictures/best.png`", "txt": "`pictures/best.txt`",
                 "no_png": "geen .png-bestand", "no_txt": "geen .txt-bestand", "unreadable": "geen beeld",
                 "others": "Je `keep` schreef ook: {files}.",
                 "ok": "Het beeld en een regel voor elk van de zeven instellingen, met de schets, de sterkte en de score.",
                 "off": "De `keep` van de course schrijft het beeld, en een regel `naam: waarde` voor elke instelling in `settings`.",
                 "none": "Je functie stopte met een fout, en er valt nog niets te laten zien.",
                 "alt": "Het beeld dat je keep bewaarde, en ernaast de tekst van het bestand met instellingen."},
    },
}


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(fn, *args):
    import contextlib
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return check.with_time_limit(lambda: fn(*args), PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return None


def _figure(w: dict, body: str, said: str, bad: bool) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + body + _note(said, _LOSS_UI if bad else _UI), alt=w["alt"])


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["alt"])


def _number_of(v):
    """A score as a plain float: from a float, an int, a NumPy number or a tensor with one number; else None."""
    torch = _torch()
    if isinstance(v, torch.Tensor):
        return float(v) if v.numel() == 1 else None
    if isinstance(v, np.ndarray):
        return float(v) if v.size == 1 else None
    if isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, bool):
        return float(v)
    return None


SCORE_PICTURES = ("none-seed0", "sketch-seed3", "bridge", "bridge-word")


def score_picture(seen) -> str:
    """The learner's score on four pictures of the course's run with the lighthouse prompt, beside the course's."""
    w = YOURS_TEXT[_lang(seen.lang)]["score"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    cells, bad, any_number = [], False, False
    for n in SCORE_PICTURES:
        got = _number_of(_call(fn, MODEL, tile(n), PROMPT))
        want = score(MODEL, tile(n), PROMPT)
        off = got is None or abs(got - want) > 1e-3
        any_number = any_number or got is not None
        bad = bad or off
        mine = "?" if got is None else number(got, seen.lang, 2)
        below = (f'<span style="color:{"var(--ea-loss-text)" if off else "var(--ea-pred-text)"}">'
                 f'{html.escape(w["yours"].format(v=mine))}</span><br>{html.escape(w["course"].format(v=number(want, seen.lang, 2)))}')
        cells.append(_labeled(w["names"][n], _img(_jpeg_source(n), w["names"][n], 70), below))
    if not any_number:
        return _none(w)
    body = f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin:6px 0">{"".join(cells)}</div>'
    return _figure(w, body, w["off"] if bad else w["ok"], bad)


def _picked(got):
    """(seed, pixels, scores) from what a pick gave back, or None."""
    if not isinstance(got, (tuple, list)) or len(got) != 3:
        return None
    seed, pixels, scores = got
    if isinstance(seed, np.integer):
        seed = int(seed)
    if not isinstance(seed, int) or isinstance(seed, bool) or not isinstance(scores, (list, tuple, np.ndarray)):
        return None
    numbers = [_number_of(s) for s in scores]
    if any(v is None for v in numbers):
        return None
    return seed, pixels, numbers


def pick_picture(seen) -> str:
    """The candidates the learner's pick makes for the visible case, each with the learner's score, the one it keeps
    framed."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["pick"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _picked(_call(lambda: EXERCISES["pick"]._run(fn, PICK_CASES[0])))
    if got is None or len(got[2]) != len(SEEDS):
        return _none(w)
    seed, _, scores = got
    want_seed = best_seed(True)
    cells = [_cell(_jpeg_source(name(s, True)), f"seed {s}", 74, f"{s}: {number(v, lang, 1)}", chosen=s == seed)
             for s, v in zip(SEEDS, scores)]
    ok = seed == want_seed
    said = (w["chosen"].format(s=seed, v=number(max(scores), lang, 1)) if ok
            else w["off"].format(s=seed, b=want_seed))
    return _figure(w, _grid(cells), said, not ok)


def keep_picture(seen) -> str:
    """The files the learner's keep writes for the visible case: the saved picture and the text of the .txt."""
    w = YOURS_TEXT[_lang(seen.lang)]["keep"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    box = EXERCISES["keep"]
    got = _call(lambda: box._run(fn, KEEP_CASES[0]))
    if not isinstance(got, Kept):
        return _none(w)
    want = box._run(box._fn(box.solution), KEEP_CASES[0])
    if isinstance(got.picture, np.ndarray) and got.picture.ndim == 3 and got.picture.shape[2] == 3:
        picture = _img(_png_source(got.picture), w["png"], 110)
    else:
        picture = _empty(w["unreadable"] if isinstance(got.picture, str) else w["no_png"], 110)
    text = (f'<pre style="{_CODE};width:200px">{html.escape(got.text)}</pre>' if got.text is not None
            else _empty(w["no_txt"], 110))
    body = (f'<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:flex-start;margin:6px 0">'
            f'{_labeled(w["png"], picture)}{_labeled(w["txt"], text)}</div>')
    others = [f for f in got.files if f not in ("pictures/best.png", "pictures/best.txt")]
    if others:
        body += _note(w["others"].format(files=", ".join(f"`{f}`" for f in others)))
    ok = same_kept(got, want)
    return _figure(w, body, w["ok"] if ok else w["off"], not ok)


# ======== the exercises ================================================================================================

# exercise 1: score
_C_HEAD = ("from everything_ai.clip import ids, prepare\n\n\n"
           "def score(model, pixels, prompt):\n")
_C_IMAGE = "model.encode_image(prepare(pixels))"
_C_TEXT = "model.encode_text(ids([prompt]))"
_C_BACK = "float(100 * (image @ text.T))"


def _c(image: str = _C_IMAGE, text_: str = _C_TEXT, back: str = _C_BACK) -> str:
    return _C_HEAD + f"    image = {image}\n    text = {text_}\n    return {back}\n"


_C_START = _c("model.encode_image(...)", "model.encode_text(...)", "...")
_C = _c()
_C_NO_100 = _c(back="float(image @ text.T)")
_C_NO_PREPARE = _c(image="model.encode_image(pixels)")
_C_ONE_TEXT = _c(text_="model.encode_text(ids(prompt))")
_C_TENSOR = _c(back="100 * (image @ text.T)")
_C_SOFTMAX = _c(back="float((100 * (image @ text.T)).softmax(dim=1))")

# exercise 2: pick
_P_HEAD = ("import numpy as np\n\n"
           "from gen.judge import score\n\n\n"
           "def pick(pipeline, model, prompt, negative, seeds, steps, sketch, strength):\n"
           "    pictures = []\n"
           "    scores = []\n"
           "    for seed in seeds:\n")
_P_MAKE = "pipeline.make(prompt, negative, seed=seed, steps=steps, sketch=sketch, strength=strength)"
_P_LOOP = ("        pixels = {make}\n"
           "        pictures.append(pixels)\n"
           "        scores.append(score(model, pixels, prompt))\n")
_P_BEST = "int(np.argmax(scores))"
_P_BACK = "seeds[best], pictures[best], scores"


def _p(make: str = _P_MAKE, best: str = _P_BEST, back: str = _P_BACK, loop: str = _P_LOOP) -> str:
    return _P_HEAD + loop.format(make=make) + f"    best = {best}\n    return {back}\n"


_P_START = _P_HEAD + "        ...\n    best = ...\n    return ...\n"
_P = _p()
_P_NO_SKETCH = _p("pipeline.make(prompt, negative, seed=seed, steps=steps)")
_P_NO_STRENGTH = _p("pipeline.make(prompt, negative, seed=seed, steps=steps, sketch=sketch)")
_P_INDEX = _p(back="best, pictures[best], scores")
_P_ARGMIN = _p(best="int(np.argmin(scores))")
_P_SCORE_BACK = _p(back="scores[best], pictures[best], scores")
_P_LAST = _p(back="seeds[best], pixels, scores")
_P_MAX = _p(best="max(scores)")
_P_INSIDE = (_P_HEAD + _P_LOOP.format(make=_P_MAKE) + "        best = int(np.argmax(scores))\n"
             "        return seeds[best], pictures[best], scores\n")

# exercise 4: keep
_K_HEAD = ("from gen.png import save_png\n\n\n"
           "def keep(path, pixels, settings):\n"
           '    save_png(pixels, f"{path}.png")\n'
           '    with open(f"{path}.txt", "w") as f:\n')
_K_LOOP = ("        for name, value in settings.items():\n"
           '            f.write(f"{name}: {value}\\n")\n')


def _k(loop: str = _K_LOOP) -> str:
    return _K_HEAD + loop


_K_START = _k("        ...\n")
_K = _k()
_K_FOUR = _k('        f.write(f"prompt: {settings[\'prompt\']}\\n")\n'
             '        f.write(f"negative: {settings[\'negative\']}\\n")\n'
             '        f.write(f"seed: {settings[\'seed\']}\\n")\n'
             '        f.write(f"steps: {settings[\'steps\']}\\n")\n')
_K_ONE_LINE = _k("        for name, value in settings.items():\n"
                 '            f.write(f"{name}: {value}")\n')
_K_DICT = _k("        f.write(str(settings))\n")
_K_NO_COLON = _k("        for name, value in settings.items():\n"
                 '            f.write(f"{name} {value}\\n")\n')
_K_NO_ITEMS = _k("        for name, value in settings:\n"
                 '            f.write(f"{name}: {value}\\n")\n')
_K_VALUE = _k("        for name, value in settings.items():\n"
              "            f.write(value)\n")
_K_NAMES = _k("        for name in settings:\n"
              '            f.write(f"{name}\\n")\n')


def same_score(a, b) -> bool:
    x, y = _number_of(a), _number_of(b)
    if x is None or y is None:
        return check.same_value(a, b)
    return abs(x - y) <= 1e-3


def _same_parts(a, b) -> bool:
    """Two values of any kind the same: arrays number by number, numbers to within a thousandth, lists part by part."""
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        return isinstance(a, np.ndarray) and isinstance(b, np.ndarray) and _same_pixels(a, b)
    x, y = _number_of(a), _number_of(b)
    if x is not None or y is not None:
        return x is not None and y is not None and abs(x - y) <= 1e-3 and isinstance(a, float) == isinstance(b, float)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_same_parts(p, q) for p, q in zip(a, b))
    return check.same_value(a, b)


def same_pick(a, b) -> bool:
    x, y = _picked(a), _picked(b)
    if x is None or y is None:
        return _same_parts(a, b)
    return (x[0] == y[0] and _same_pixels(np.asarray(x[1]) if isinstance(x[1], np.ndarray) else x[1], y[1])
            and len(x[2]) == len(y[2]) and all(abs(p - q) <= 1e-3 for p, q in zip(x[2], y[2])))


def _show_score(v):
    x = _number_of(v)
    if x is not None:
        return {"en": number(x, "en", 4).replace(",", ""), "nl": number(x, "nl", 4).replace(".", "")}
    torch = _torch()
    if isinstance(v, torch.Tensor):
        return {"en": f"a tensor of shape {tuple(v.shape)}", "nl": f"een tensor met de vorm {tuple(v.shape)}"}
    return {"en": repr(v)[:60], "nl": repr(v)[:60]}


def _show_pick(v):
    if not isinstance(v, (tuple, list)) or len(v) != 3:
        if isinstance(v, (tuple, list)):
            return {"en": f"{len(v)} values", "nl": f"{len(v)} waarden"}
        return {"en": repr(v)[:60], "nl": repr(v)[:60]}
    first, pixels, scores = v
    x = _number_of(first)
    if isinstance(first, (int, np.integer)) and not isinstance(first, bool):
        head = {"en": f"seed {int(first)}", "nl": f"seed {int(first)}"}
    elif x is not None:
        head = {"en": f"the number {number(x, 'en', 2)}", "nl": f"het getal {number(x, 'nl', 2)}"}
    else:
        head = {"en": repr(first)[:30], "nl": repr(first)[:30]}
    same = [s for s in SEEDS for steered in (True, False) if isinstance(pixels, np.ndarray)
            and pixels.shape == (TILE, TILE, 3) and np.array_equal(pixels, tile(name(s, steered)))]
    pic = ({"en": f"the picture of seed {same[0]}", "nl": f"het beeld van seed {same[0]}"} if same
           else {"en": "a picture", "nl": "een beeld"} if isinstance(pixels, np.ndarray) else {"en": repr(pixels)[:30], "nl": repr(pixels)[:30]})
    numbers = [_number_of(s) for s in scores] if isinstance(scores, (list, tuple, np.ndarray)) else [None]
    if any(n is None for n in numbers):
        tail = {"en": repr(scores)[:40], "nl": repr(scores)[:40]}
    else:
        tail = {"en": "the scores [" + ", ".join(number(n, "en", 1) for n in numbers) + "]",
                "nl": "de scores [" + "; ".join(number(n, "nl", 1) for n in numbers) + "]"}
    return {lang: f"{head[lang]}, {pic[lang]} {'and' if lang == 'en' else 'en'} {tail[lang]}" for lang in LANGS}


def _show_kept(v):
    if not isinstance(v, Kept):
        return {"en": repr(v)[:60], "nl": repr(v)[:60]}
    files = ", ".join(f"`{f}`" for f in v.files) or "–"
    if v.settings is None:
        settings = {"en": "a settings file without a colon on every line", "nl": "een bestand met instellingen zonder dubbele punt op elke regel"}
    else:
        listed = ", ".join(v.settings)
        settings = {"en": f"with the settings {listed or 'none'}", "nl": f"met de instellingen {listed or 'geen'}"}
    return {"en": f"the files {files}, {settings['en']}", "nl": f"de bestanden {files}, {settings['nl']}"}


class _ScoreBox(FunctionBox):
    def _run(self, fn, case):
        value = super()._run(fn, case)
        return value.item() if isinstance(value, np.generic) else value


class _PickBox(FunctionBox):
    def _run(self, fn, case):
        for a in case:
            if isinstance(a, Recording):
                a.calls = []
        return super()._run(fn, case)


LIGHTHOUSE = _Value("lighthouse", lambda: tile("none-seed0"))
SKETCHED = _Value("sketched", lambda: tile("sketch-seed3"))
BRIDGE_PICTURE = _Value("bridge", lambda: tile("bridge"))
WORDED = _Value("worded", lambda: tile("bridge-word"))
BLOCKS = _Value("blocks", lambda: picture_for("a red kite over a beach", "", 9, 2))

SCORE_CASES = [
    (MODEL, LIGHTHOUSE, PROMPT),
    (MODEL, SKETCHED, PROMPT),
    (MODEL, WORDED, PROMPT),
    (MODEL, BRIDGE_PICTURE, BRIDGE),
    (MODEL, LIGHTHOUSE, OTHER_PROMPTS[0]),
    (MODEL, BLOCKS, "a red kite over a beach"),
]

PICK_CASES = [
    (PIPELINE, MODEL, PROMPT, "", list(SEEDS), STEPS, SKETCH, STRENGTH),
    (PIPELINE, MODEL, PROMPT, "", list(SEEDS), STEPS, None, 1.0),
    (PIPELINE, MODEL, PROMPT, "", [5, 2, 7], STEPS, SKETCH, STRENGTH),
    (PIPELINE, MODEL, PROMPT, "", [3], STEPS, None, 1.0),
    (PIPELINE, MODEL, PROMPT, "fog", [6, 1, 4], STEPS, None, 1.0),
]

BEST_SETTINGS = {"prompt": PROMPT, "negative": "", "seed": 3, "steps": 4, "sketch": "pictures/best-sketch.png",
                 "strength": 0.75, "score": 31.09}
KEEP_CASES = [
    (Shown("pictures/best"), SKETCHED, Settings("settings", BEST_SETTINGS)),
    (Shown("pictures/plain"), LIGHTHOUSE, Settings("four", {"prompt": PROMPT, "negative": "", "seed": 0, "steps": 4})),
    (Shown("pictures/poster"), BRIDGE_PICTURE, Settings("poster", {"prompt": "a travel poster: mountains", "seed": 11,
                                                                   "score": 29.95})),
    (Shown("pictures/one"), WORDED, Settings("one", {"note": "the word was written by hand"})),
]


def _dots_left(got, text_) -> bool:
    import ast
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(n, ast.Constant) and n.value is Ellipsis for n in ast.walk(tree))


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Replace each `...` with code of your own.",
                nl="Er staat nog een `...` in je code. Vervang elke `...` door eigen code.")


_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _kept(name_: str) -> dict:
    return {"en": f"Your `{name_}` is right. You changed `{{saved}}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
            "nl": f"Je `{name_}` klopt. Je hebt `{{saved}}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."}


def _error_has(kind, *words):
    return lambda e: isinstance(e, kind) and all(w in str(e) for w in words)


def _is_tensor(got, text_) -> bool:
    torch = _torch()
    return isinstance(got, torch.Tensor) and got.numel() > 1


def _one_score(got, text_) -> bool:
    x = _number_of(got)
    return x is not None and abs(x - 1.0) < 1e-6


def _only_first(got, text_) -> bool:
    x = _picked(got)
    return x is not None and len(x[2]) == 1


def _no_txt(got, text_) -> bool:
    return isinstance(got, Kept) and got.text is None


def _lines(got) -> list:
    return [line for line in got.text.splitlines() if line.strip()] if isinstance(got, Kept) and got.text else []


def _no_colon(got, text_) -> bool:
    """The lines of the settings file are `name value`, without a colon (for the settings of the visible case)."""
    return _lines(got) == [f"{k} {v}" for k, v in BEST_SETTINGS.items()]


def _names_only(got, text_) -> bool:
    """The lines of the settings file are the names alone (for the settings of the visible case)."""
    return _lines(got) == list(BEST_SETTINGS)


def _as_dict_text(got, text_) -> bool:
    return isinstance(got, Kept) and got.text is not None and got.text.lstrip().startswith("{")


EXERCISES = {
    "score": _ScoreBox(
        name="score",
        picture=score_picture,
        function="score",
        names={"model": MODEL, "lighthouse": tile("none-seed0")},
        start=_C_START,
        solution=_C,
        visible=SCORE_CASES[:1],
        hidden=SCORE_CASES[1:],
        compare=same_score,
        show=_show_score,
        first=[_DOTS],
        save_as=("gen", "judge"),
        mistakes=[
            Mistake("no-prepare", error=_error_has(TypeError, "conv2d() received an invalid combination"),
                    en="With `{call}`, the image encoder stops: it takes a tensor of the shape (1, 3, 224, 224), and your code gives it the picture itself, an array of 160 by 160 by 3 numbers. `prepare(pixels)` makes the picture into that tensor; does your code give `model.encode_image` the picture that way?",
                    nl="Met `{call}` stopt de image encoder: de encoder krijgt een tensor met de vorm (1, 3, 224, 224), en je code geeft het beeld zelf, een array van 160 bij 160 bij 3 getallen. `prepare(pixels)` maakt van het beeld zo'n tensor; geeft je code het beeld zo aan `model.encode_image`?"),
            Mistake("one-text", error=lambda e: isinstance(e, (ValueError, RuntimeError)) and (
                "only one element tensors" in str(e) or "cannot be converted to Scalar" in str(e)),
                    en="With `{call}`, Python cannot make one number of your result: `ids(prompt)` reads the prompt as a list of letters, and gives a row of token numbers for each letter. `ids` takes a list of texts; does your code give it `[prompt]`, a list with the one prompt?",
                    nl="Met `{call}` kan Python geen getal maken van je uitkomst: `ids(prompt)` leest de prompt als een lijst letters, en geeft een rij tokennummers voor elke letter. `ids` krijgt een lijst teksten; geeft je code `[prompt]` mee, een lijst met de ene prompt?"),
            Mistake("no-100", wrong=_C_NO_100,
                    en="With `{call}`, your `score` gives {got}, and the course's {want}: the cosine similarity itself. CLIP's score is 100 times the cosine similarity, as CLIP's scale multiplies it; where does the 100 go?",
                    nl="Met `{call}` geeft je `score` {got}, en de `score` van de course {want}: de cosine similarity zelf. De score van CLIP is 100 keer de cosine similarity, zoals de schaal van CLIP vermenigvuldigt; waar hoort de 100?"),
            Mistake("softmax", matches=_one_score,
                    en="With `{call}`, your `score` gives 1 for every picture: softmax over one text always gives 1, the whole probability for the one class. A score needs no softmax; can you give back 100 times the cosine similarity itself?",
                    nl="Met `{call}` geeft je `score` 1 voor elk beeld: softmax over één tekst geeft altijd 1, de hele kans voor de ene klasse. Een score heeft geen softmax nodig; kun je 100 keer de cosine similarity zelf teruggeven?"),
            Mistake("many", matches=_is_tensor,
                    en="With `{call}`, your `score` gives a tensor of more than one number, not one score. `model.encode_image` gives a row of shape (1, 512), and so does `model.encode_text` with a list of one text; `image @ text.T` then has one number. Does your code give `ids` the list `[prompt]`?",
                    nl="Met `{call}` geeft je `score` een tensor met meer dan één getal, niet één score. `model.encode_image` geeft een rij met de vorm (1, 512), en `model.encode_text` met een lijst van één tekst ook; `image @ text.T` heeft dan één getal. Geeft je code de lijst `[prompt]` aan `ids`?"),
        ],
        texts={
            **_SAME_TEXTS,
            "empty": {"en": "Replace the three `...`: the picture through `prepare` into the image encoder, the prompt through `ids` into the text encoder, and 100 times the cosine similarity of the two as one number.",
                      "nl": "Vervang de drie `...`: het beeld via `prepare` naar de image encoder, de prompt via `ids` naar de text encoder, en 100 keer de cosine similarity van de twee als één getal."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(model, pixels, prompt)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(model, pixels, prompt)` houden?"},
            "no_function": {"en": "Your box does not make a function `score`. Keep the line `def score(model, pixels, prompt):`.",
                            "nl": "Je vak maakt geen functie `score`. Houd de regel `def score(model, pixels, prompt):`."},
            "wrong": {"en": "With `{call}`, your `score` gives {got}, and the course's {want}. Does it give back 100 times the cosine similarity of the picture's vector and the prompt's, as one number?",
                      "nl": "Met `{call}` geeft je `score` {got}, en de `score` van de course {want}. Geeft je `score` 100 keer de cosine similarity van de vector van het beeld en de vector van de prompt terug, als één getal?"},
            "almost": {"en": "Right for the example. But with `{call}`, your `score` gives {got}, and the course's {want}. Does it work for every picture and every prompt?",
                       "nl": "Goed voor het voorbeeld. Maar met `{call}` geeft je `score` {got}, en de `score` van de course {want}. Werkt je `score` voor elk beeld en elke prompt?"},
            "correct": {"en": f"Right: CLIP gives the lighthouse of seed 0 a score of {number(clip_score('none-seed0'), 'en', 1)} for its prompt. Your `score` is now in your project, as `{{saved}}`. In the picture it scores three more pictures; which one surprises you?",
                        "nl": f"Goed: CLIP geeft de vuurtoren van seed 0 een score van {number(clip_score('none-seed0'), 'nl', 1)} voor de eigen prompt. Je `score` staat nu in je project, als `{{saved}}`. In de afbeelding geeft je `score` nog drie beelden een score; welke verrast je?"},
            "kept": _kept("score"),
        },
    ),
    "pick": _PickBox(
        name="pick",
        picture=pick_picture,
        function="pick",
        names={"np": np},
        start=_P_START,
        solution=_P,
        visible=PICK_CASES[:1],
        hidden=PICK_CASES[1:],
        compare=same_pick,
        show=_show_pick,
        first=[_DOTS],
        save_as=("gen", "pick"),
        time_limit=10,
        mistakes=[
            Mistake("max-score", error=_error_has(TypeError, "list indices must be integers"),
                    en="With `{call}`, Python stops at `seeds[best]`: `best` is a score, such as 31.1, and a list takes a whole number for a place. `max(scores)` gives the highest score; `np.argmax(scores)` gives its place in the list. Which of the two goes in `best`?",
                    nl="Met `{call}` stopt Python bij `seeds[best]`: `best` is een score, zoals 31,1, en een lijst wil een geheel getal voor een plaats. `max(scores)` geeft de hoogste score; `np.argmax(scores)` geeft de plaats in de lijst. Welke van de twee hoort in `best`?"),
            Mistake("no-sketch", wrong=_P_NO_SKETCH,
                    en="With `{call}`, your candidates are made without the sketch: your call of `pipeline.make` does not pass `sketch` and `strength` on, so the tower is not where the sketch puts it. Can you add `sketch=sketch, strength=strength`?",
                    nl="Met `{call}` worden je kandidaten zonder de schets gemaakt: je aanroep van `pipeline.make` geeft `sketch` en `strength` niet door, en de toren staat niet waar de schets de toren zet. Kun je `sketch=sketch, strength=strength` toevoegen?"),
            Mistake("no-strength", wrong=_P_NO_STRENGTH,
                    en="With `{call}`, your candidates are made with the sketch at strength 1, the pipeline's own: your call of `pipeline.make` passes `sketch` on, but not `strength`. Can you add `strength=strength`?",
                    nl="Met `{call}` worden je kandidaten gemaakt met de schets bij sterkte 1, de waarde van de pipeline zelf: je aanroep van `pipeline.make` geeft `sketch` door, maar `strength` niet. Kun je `strength=strength` toevoegen?"),
            Mistake("argmin", wrong=_P_ARGMIN,
                    en="With `{call}`, your `pick` keeps the candidate with the lowest score: `np.argmin` gives the place of the smallest number. Which function gives the place of the largest?",
                    nl="Met `{call}` houdt je `pick` de kandidaat met de laagste score: `np.argmin` geeft de plaats van het kleinste getal. Welke functie geeft de plaats van het grootste?"),
            Mistake("index", wrong=_P_INDEX, state="almost",
                    en="With `{call}`, your `pick` gives back {got}, and the course's {want}: the place of the best candidate in the list, not its seed. With the seeds 0 to 7 the two are the same; with `[5, 2, 7]` place 0 is seed 5. Can you give back `seeds[best]`?",
                    nl="Met `{call}` geeft je `pick` {got} terug, en de `pick` van de course {want}: de plaats van de beste kandidaat in de lijst, niet de seed. Bij de seeds 0 tot 7 zijn de twee gelijk; bij `[5, 2, 7]` is plaats 0 seed 5. Kun je `seeds[best]` teruggeven?"),
            Mistake("score-back", wrong=_P_SCORE_BACK,
                    en="With `{call}`, your `pick` gives back the best score where its seed belongs: {got}. The first of the three values is the seed of the best candidate; which list holds the seeds?",
                    nl="Met `{call}` geeft je `pick` de beste score terug op de plaats van de seed: {got}. De eerste van de drie waarden is de seed van de beste kandidaat; welke lijst heeft de seeds?"),
            Mistake("last", wrong=_P_LAST,
                    en="With `{call}`, your `pick` gives back the seed of the best candidate with the picture of the last one: `pixels` is the picture the loop made last. Which list holds the picture of every seed?",
                    nl="Met `{call}` geeft je `pick` de seed van de beste kandidaat terug met het beeld van de laatste: `pixels` is het beeld dat de loop als laatste maakte. Welke lijst heeft het beeld van elke seed?"),
            Mistake("inside", matches=_only_first,
                    en="With `{call}`, your `pick` gives back after the first seed, with one score: the `return` is inside the loop, so the function ends in its first round. Can you put `best = ...` and `return` four spaces to the left, under `for`?",
                    nl="Met `{call}` geeft je `pick` al na de eerste seed iets terug, met één score: de `return` staat in de loop, en de functie stopt in de eerste ronde. Kun je `best = ...` en `return` vier spaties naar links zetten, onder `for`?"),
        ],
        texts={
            **_SAME_TEXTS,
            "empty": {"en": "Replace the three `...`: in the loop, make a candidate, keep it in `pictures` and its score in `scores`; then the place of the highest score in `best`, and the three values to give back.",
                      "nl": "Vervang de drie `...`: maak in de loop een kandidaat, bewaar het beeld in `pictures` en de score in `scores`; daarna de plaats van de hoogste score in `best`, en de drie waarden om terug te geven."},
            "arguments": {"en": "The check calls `{call}`, with eight values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(pipeline, model, prompt, negative, seeds, steps, sketch, strength)`?",
                          "nl": "De check roept `{call}` aan, met acht waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pipeline, model, prompt, negative, seeds, steps, sketch, strength)` houden?"},
            "no_function": {"en": "Your box does not make a function `pick`. Keep the line `def pick(pipeline, model, prompt, negative, seeds, steps, sketch, strength):`.",
                            "nl": "Je vak maakt geen functie `pick`. Houd de regel `def pick(pipeline, model, prompt, negative, seeds, steps, sketch, strength):`."},
            "wrong": {"en": "With `{call}`, your `pick` gives back {got}, and the course's {want}. Does it make a candidate for every seed with all the settings, score each with `score`, and give back the seed and the picture of the highest score, and all the scores?",
                      "nl": "Met `{call}` geeft je `pick` {got} terug, en de `pick` van de course {want}. Maakt je `pick` een kandidaat voor elke seed met alle instellingen, geeft je `pick` elke kandidaat een score met `score`, en geeft je `pick` de seed en het beeld met de hoogste score terug, met alle scores?"},
            "almost": {"en": "Right for the example. But with `{call}`, your `pick` gives back {got}, and the course's {want}. Does it work without a sketch, with other seeds, and with a negative prompt?",
                       "nl": "Goed voor het voorbeeld. Maar met `{call}` geeft je `pick` {got} terug, en de `pick` van de course {want}. Werkt je `pick` zonder schets, met andere seeds, en met een negative prompt?"},
            "correct": {"en": f"Right: of the eight candidates with the sketch, CLIP gives seed {best_seed(True)} the highest score. Your `pick` is now in your project, as `{{saved}}`. In the picture you see all eight with their scores; would you have kept the same one?",
                        "nl": f"Goed: van de acht kandidaten met de schets geeft CLIP seed {best_seed(True)} de hoogste score. Je `pick` staat nu in je project, als `{{saved}}`. In de afbeelding zie je alle acht met de scores; had jij dezelfde gehouden?"},
            "kept": _kept("pick"),
        },
    ),
    "keep": _KeepBox(
        name="keep",
        picture=keep_picture,
        function="keep",
        start=_K_START,
        solution=_K,
        visible=KEEP_CASES[:1],
        hidden=KEEP_CASES[1:],
        compare=same_kept,
        show=_show_kept,
        first=[_DOTS],
        save_as=("gen", "keep"),
        mistakes=[
            Mistake("no-items", error=_error_has(ValueError, "values to unpack"),
                    en="With `{call}`, Python stops in the `for` line: a loop over a dict goes through its keys alone, and a key such as `\"prompt\"` cannot be split into a name and a value. `settings.items()` gives each key with its value; does your loop go through that?",
                    nl="Met `{call}` stopt Python bij de regel met `for`: een loop over een dict gaat alleen langs de keys, en een key zoals `\"prompt\"` valt niet te splitsen in een naam en een waarde. `settings.items()` geeft elke key met de waarde; gaat je loop daarlangs?"),
            Mistake("write-number", error=_error_has(TypeError, "write() argument must be str"),
                    en="With `{call}`, Python stops at `f.write`: it writes text only, and the seed is a number. Can you put the name and the value in an f-string, so that the seed becomes the line `\"seed: 3\\n\"`?",
                    nl="Met `{call}` stopt Python bij `f.write`: `f.write` schrijft alleen tekst, en de seed is een getal. Kun je de naam en de waarde in een f-string zetten, zodat de seed de regel `\"seed: 3\\n\"` wordt?"),
            Mistake("four-only", wrong=_K_FOUR,
                    en="With `{call}`, your settings file has the four lines of your `make`, without the sketch, the strength and the score. A loop over `settings.items()` writes a line for every setting in the dict, however many there are; can you write it that way?",
                    nl="Met `{call}` heeft je bestand met instellingen de vier regels van je `make`, zonder de schets, de sterkte en de score. Een loop over `settings.items()` schrijft een regel voor elke instelling in de dict, hoeveel het er ook zijn; kun je het zo schrijven?"),
            Mistake("one-line", wrong=_K_ONE_LINE,
                    en="With `{call}`, all the settings end up on one line: `f.write` adds no newline of its own. Can you end each line with `\\n`?",
                    nl="Met `{call}` komen alle instellingen op één regel: `f.write` zet zelf geen nieuwe regel. Kun je elke regel laten eindigen op `\\n`?"),
            Mistake("dict-text", matches=_as_dict_text,
                    en="With `{call}`, your settings file holds the dict as Python shows it, with braces and quotes, on one line. Your `again` reads a line `name: value` for each setting; can you write the settings that way, one line each?",
                    nl="Met `{call}` staat de dict in je bestand met instellingen zoals Python een dict laat zien, met accolades en aanhalingstekens, op één regel. Je `again` leest een regel `naam: waarde` voor elke instelling; kun je de instellingen zo schrijven, een regel elk?"),
            Mistake("no-colon", matches=_no_colon,
                    en="With `{call}`, your lines have the name and the value, but no colon between them. Your `again` splits each line at its first colon; can you write `name: value`?",
                    nl="Met `{call}` hebben je regels de naam en de waarde, maar geen dubbele punt ertussen. Je `again` splitst elke regel bij de eerste dubbele punt; kun je `naam: waarde` schrijven?"),
            Mistake("names-only", matches=_names_only,
                    en="With `{call}`, your settings file holds the names of the settings, but not their values. `settings.items()` gives each name with its value; can you write both?",
                    nl="Met `{call}` staan de namen van de instellingen in je bestand, maar niet de waarden. `settings.items()` geeft elke naam met de waarde; kun je de twee schrijven?"),
            Mistake("no-settings-file", matches=_no_txt,
                    en="With `{call}`, the `.txt` file with the settings is missing. Is the line with `open`, which opens `path` with `.txt` after it, still in your box, with the loop under it?",
                    nl="Met `{call}` is er geen `.txt`-bestand met de instellingen. Staat de regel met `open` (voor `path` met `.txt` erachter) nog in je vak, met de loop eronder?"),
        ],
        texts={
            **_SAME_TEXTS,
            "empty": {"en": "Replace the `...`: a loop over `settings.items()` that writes one line `name: value` for each setting.",
                      "nl": "Vervang de `...`: een loop over `settings.items()` met één regel `naam: waarde` voor elke instelling."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(path, pixels, settings)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(path, pixels, settings)` houden?"},
            "no_function": {"en": "Your box does not make a function `keep`. Keep the line `def keep(path, pixels, settings):`.",
                            "nl": "Je vak maakt geen functie `keep`. Houd de regel `def keep(path, pixels, settings):`."},
            "wrong": {"en": "With `{call}`, your `keep` leaves {got}, and the course's {want}. Does it write one line `name: value` for every setting in `settings`, each ending with `\\n`?",
                      "nl": "Met `{call}` laat je `keep` dit achter: {got}; de `keep` van de course laat {want} achter. Schrijft je `keep` één regel `naam: waarde` voor elke instelling in `settings`, elk met `\\n` aan het eind?"},
            "almost": {"en": "Right for the example. But with `{call}`, your `keep` leaves {got}, and the course's {want}. Does it work for any number of settings, with any names?",
                       "nl": "Goed voor het voorbeeld. Maar met `{call}` laat je `keep` dit achter: {got}; de `keep` van de course laat {want} achter. Werkt je `keep` voor elk aantal instellingen, met elke naam?"},
            "correct": {"en": "Right: the picture as `pictures/best.png`, and beside it a line for each of its seven settings. Your `keep` is now in your project, as `{saved}`. With a new setting in the dict, which line of your `keep` would have to change?",
                        "nl": "Goed: het beeld als `pictures/best.png`, en ernaast een regel voor elk van de zeven instellingen. Je `keep` staat nu in je project, als `{saved}`. Welke regel van je `keep` moet anders bij een nieuwe instelling in de dict?"},
            "kept": _kept("keep"),
        },
    ),
}

REQUIRED = ["score", "pick", "means", "keep", "remake"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("score", _C_START, "empty", None),
    ("score", "", "empty", None),
    ("score", _C, "correct", None),
    ("score", _c(back="float(100 * (image * text).sum())"), "correct", None),
    ("score", _c(back="100 * (image @ text.T).item()"), "correct", None),
    ("score", _C_TENSOR, "correct", None),
    ("score", _c(image="model.encode_image(prepare(pixels))\n    image = image / image.norm(dim=1, keepdim=True)"),
     "correct", None),
    ("score", _C_NO_100, "wrong", "no-100"),
    ("score", _C_NO_PREPARE, "error", "no-prepare"),
    ("score", _C_ONE_TEXT, "error", "one-text"),
    ("score", _c(text_="model.encode_text(ids(prompt))", back="100 * (image @ text.T)"), "wrong", "many"),
    ("score", _C_SOFTMAX, "wrong", "softmax"),
    ("score", _C.replace("def score(model, pixels, prompt):", "def score(pixels, prompt):"), "error", "arguments"),
    ("score", _c(back="..."), "wrong", "dots-left"),
    ("score", "x = 1\n", "wrong", "no-function"),
    ("pick", _P_START, "empty", None),
    ("pick", "", "empty", None),
    ("pick", _P, "correct", None),
    ("pick", _p(best="scores.index(max(scores))"), "correct", None),
    ("pick", _p(back="seeds[best], pictures[best], list(scores)"), "correct", None),
    ("pick", _P_NO_SKETCH, "wrong", "no-sketch"),
    ("pick", _P_NO_STRENGTH, "wrong", "no-strength"),
    ("pick", _P_ARGMIN, "wrong", "argmin"),
    ("pick", _P_INDEX, "almost", "index"),
    ("pick", _P_SCORE_BACK, "wrong", "score-back"),
    ("pick", _P_LAST, "wrong", "last"),
    ("pick", _P_MAX, "error", "max-score"),
    ("pick", _P_INSIDE, "wrong", "inside"),
    ("pick", _P.replace("def pick(pipeline, model, prompt, negative, seeds, steps, sketch, strength):",
                        "def pick(pipeline, model, prompt, negative, seeds, steps):"), "error", "arguments"),
    ("pick", _p(best="..."), "wrong", "dots-left"),
    ("pick", "x = 1\n", "wrong", "no-function"),
    ("keep", _K_START, "empty", None),
    ("keep", "", "empty", None),
    ("keep", _K, "correct", None),
    ("keep", _k("        for name, value in settings.items():\n"
                '            f.write(name + ": " + str(value) + "\\n")\n'), "correct", None),
    ("keep", _k("        for name in settings:\n"
                '            f.write(f"{name}: {settings[name]}\\n")\n'), "correct", None),
    ("keep", _K_FOUR, "wrong", "four-only"),
    ("keep", _K_ONE_LINE, "wrong", "one-line"),
    ("keep", _K_DICT, "wrong", "dict-text"),
    ("keep", _K_NO_COLON, "wrong", "no-colon"),
    ("keep", _K_NAMES, "wrong", "names-only"),
    ("keep", _K_NO_ITEMS, "error", "no-items"),
    ("keep", _K_VALUE, "error", "write-number"),
    ("keep", _K_HEAD.replace('    with open(f"{path}.txt", "w") as f:\n', ""), "wrong", "no-settings-file"),
    ("keep", _K.replace("def keep(path, pixels, settings):", "def keep(path, settings):"), "error", "arguments"),
    ("keep", _k("        for name, value in settings.items():\n            ...\n"), "wrong", "dots-left"),
    ("keep", "x = 1\n", "wrong", "no-function"),
]


# ======== the demo =====================================================================================================

DEMO_TEXT = {
    "en": {
        "loading": "Loading Stable Diffusion and CLIP …",
        "title": "Your candidates",
        "made": "Candidate {k} of {n} made, in {s} seconds.",
        "scores": "Your `pick` scored {n} candidates with your `score`, and keeps seed {s}, with {v}. All {n} took {t} seconds.",
        "saved": "Your `keep` saved `{png}` and `{txt}`.",
        "no_sketch": "none",
        "error": "Your `{fn}` stopped with an error: {why}",
        "not_picked": "Your `pick` did not give back a seed, a picture and a score for every seed: {got}",
        "memory": "Your computer ran out of memory for the models. Close other programs, and press the button again.",
        "load": "The models could not be loaded. Download them again with the button above.",
        "alt": "The candidates your pick made, each with its score, and the one your keep saved, with its settings file.",
    },
    "nl": {
        "loading": "Stable Diffusion en CLIP laden …",
        "title": "Je kandidaten",
        "made": "Kandidaat {k} van {n} gemaakt, in {s} seconden.",
        "scores": "Je `pick` gaf {n} kandidaten een score met je `score`, en houdt seed {s}, met {v}. Alle {n} samen kostten {t} seconden.",
        "saved": "Je `keep` bewaarde `{png}` en `{txt}`.",
        "no_sketch": "geen",
        "error": "Je `{fn}` stopte met een fout: {why}",
        "not_picked": "Je `pick` gaf geen seed, beeld en score voor elke seed terug: {got}",
        "memory": "Het geheugen van je computer was vol voor de modellen. Sluit andere programma's, en druk opnieuw op de knop.",
        "load": "De modellen konden niet geladen worden. Download de modellen opnieuw met de knop hierboven.",
        "alt": "De kandidaten van je pick, elk met de score, en de kandidaat bewaard door je keep, met het bestand met instellingen.",
    },
}

NAME = re.compile(r"[A-Za-z0-9_-]{1,40}")


def good_name(name_: str) -> bool:
    """A name for a picture in work/projects/gen/pictures/: letters, digits, - and _, at most 40."""
    return bool(NAME.fullmatch(name_ or ""))


def picture_path(name_: str) -> Path:
    """Where the demo saves a picture and its settings: work/projects/gen/pictures/<name>, without an ending."""
    folder = projects.folder() / "gen" / "pictures"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / name_


def learner_function(text: str, name_: str):
    """The learner's function `name` from the box of its exercise, or None."""
    run_ = check.run_code(text, dict(EXERCISES[name_].names))
    fn = run_.names.get(name_) if run_.error is None else None
    return fn if callable(fn) else None


def course_function(name_: str):
    run_ = check.run_code(EXERCISES[name_].solution, {})
    return run_.names[name_]


def clip_model():
    """CLIP, loaded once (everything_ai.clip)."""
    from everything_ai import clip
    return kept((LESSON, "clip"), clip.load)


def downloaded() -> bool:
    from everything_ai import hub
    return all(hub.pinned(*pair) is not None for pair in PINS)


def size_mb() -> int:
    """The size of everything the demo needs, in MB, as the button says it."""
    from everything_ai import hub
    return round(sum(hub.PINNED[pair]["size"] for pair in PINS) / 1e6)


def _shown_path(path: Path, ending: str) -> str:
    return projects.shown(path.with_name(path.name + ending))


def demo_pick(pick_fn, keep_fn, prompt: str, negative: str, first: int, count: int, steps: int, side: str,
              strength: float, name_: str, show, lang: str) -> str:
    """The demo: `pick_fn` (the learner's pick, or the course's) with the real pipeline and CLIP on `count` seeds from
    `first`, with the course's sketch with the tower on `side` ("left", "right" or "none"); then `keep_fn` (the
    learner's keep, or the course's) saves the best with its settings in work/projects/gen/pictures/<name>.
    `show(html)` hears about every candidate the pipeline makes. The candidates with their scores, the best one
    framed, and the files keep wrote; or what went wrong."""
    import time

    from PIL import Image

    from everything_ai.chat import memory_full
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    show(f'<p><em>{html.escape(w["loading"])}</em></p>')
    try:
        pipeline, model = imagegen.loaded(), clip_model()
    except Exception as e:   # noqa: BLE001
        return _note(w["memory" if memory_full(e) else "load"], _LOSS_UI)
    seeds = list(range(int(first), int(first) + int(count)))
    sketch = None if side == "none" else course_sketch(side)
    made = []

    class Watched:
        """The real pipeline, telling `show` about every candidate it makes."""

        def make(self, prompt_, negative_="", seed=0, steps=4, size=SIZE, guidance=2.0, on_step=None, sketch=None,
                 strength=1.0, features=None):
            begin = time.perf_counter()
            pixels = pipeline.make(prompt_, negative_, seed=seed, steps=steps, size=size, guidance=guidance,
                                   sketch=sketch, strength=strength, features=features)
            made.append((seed, pixels))
            cells = [_cell(imagegen.png(p, 74), f"seed {s}", 74, f"seed {s}") for s, p in made]
            show(yours.figure(w["title"], _grid(cells) + _note(w["made"].format(
                k=len(made), n=len(seeds), s=number(time.perf_counter() - begin, lang, 1))), alt=w["alt"]))
            return pixels
    torch = _torch()
    start = time.perf_counter()
    try:
        with torch.no_grad():
            got = pick_fn(Watched(), model, prompt, negative, seeds, int(steps), sketch, float(strength))
    except Exception as e:   # noqa: BLE001
        if memory_full(e):
            return _note(w["memory"], _LOSS_UI)
        return _note(w["error"].format(fn="pick", why=f"{type(e).__name__}: {e}"), _LOSS_UI)
    took = time.perf_counter() - start
    picked = _picked(got)
    if (picked is None or len(picked[2]) != len(seeds) or not isinstance(picked[1], np.ndarray)
            or picked[1].ndim != 3 or picked[1].shape[2] != 3):
        return _note(w["not_picked"].format(got=_show_pick(got)[lang]), _LOSS_UI)
    seed, pixels, scores = picked
    pixels = np.clip(pixels, 0, 255).astype(np.uint8)
    path = picture_path(name_)
    sketch_value = w["no_sketch"]
    if sketch is not None:
        sketch_path = path.with_name(path.name + "-sketch.png")
        Image.fromarray((sketch * 255).astype(np.uint8)).save(sketch_path)
        sketch_value = projects.shown(sketch_path)
    settings = {"prompt": prompt, "negative": negative, "seed": seed, "steps": int(steps), "sketch": sketch_value,
                "strength": float(strength) if sketch is not None else 0.0, "score": round(max(scores), 2)}
    try:
        keep_fn(str(path), pixels, settings)
    except Exception as e:   # noqa: BLE001
        return _note(w["error"].format(fn="keep", why=f"{type(e).__name__}: {e}"), _LOSS_UI)
    by_seed = dict(made)
    cells = [_cell(imagegen.png(by_seed[s], 74) if s in by_seed else "", f"seed {s}", 74,
                   f"{s}: {number(v, lang, 1)}", chosen=s == seed) for s, v in zip(seeds, scores)]
    txt = path.with_name(path.name + ".txt")
    text = txt.read_text(encoding="utf-8", errors="replace") if txt.exists() else ""
    body = (_grid(cells)
            + _note(w["scores"].format(n=len(seeds), s=seed, v=number(max(scores), lang, 1), t=number(took, lang, 0)))
            + _note(w["saved"].format(png=_shown_path(path, ".png"), txt=_shown_path(path, ".txt")))
            + f'<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:flex-start;margin-top:6px">'
            f'<img src="{imagegen.png(pixels, 330)}" alt="{html.escape(prompt)}" '
            f'style="display:block;width:100%;max-width:200px;border-radius:4px">'
            f'<pre style="{_CODE};max-width:330px">{html.escape(text)}</pre></div>')
    return yours.figure(w["title"], body, alt=w["alt"])
