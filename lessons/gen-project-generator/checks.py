# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-project-generator: the first step of the project gen, an image generator in the learner's
own project folder. The course's run (data/course-project-generator.json and the pictures in
data/course-project-generator/, made by data/tools/record_course_project_generator.py): the lighthouse of
gen-image-prompts with Stable Diffusion 1.5 and LCM-LoRA at 4 seeds and 4 numbers of steps, the seconds of every
picture, and one picture made twice. A function that makes a picture and saves it with its settings (make), one that
makes it again from the saved settings and counts the numbers that differ (again), and one that lays out a sheet of
pictures (sheet), each saved in the learner's project as work/projects/gen/<module>.py. The checks use a stand-in for
the pipeline that plays back the course's run (Recording), and run each case in a folder of its own. And the pictures:
the files the learner's make writes, the picture the learner's again makes beside the saved one, and the sheet of the
course's run laid out by the learner's sheet; the demo runs the learner's make and again with the real model."""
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

LESSON = "gen-project-generator"
LANGS = ("en", "nl")
projects.provide(LESSON)   # gen/png.py, which the lesson gives, even when only the checks are loaded

DATA = "data/course-project-generator.json"     # see data/README.md
FOLDER = "data/course-project-generator"
DOWNLOADS = {"Stable Diffusion 1.5": imagegen.files()}   # what the demo downloads, for the line under the header

PROMPT = "a lighthouse on a rocky coast, watercolor, at sunset"   # the lighthouse of gen-image-prompts
SEEDS = [0, 1, 2, 3]      # the columns of the sheet of the course's run
STEPS = [1, 2, 4, 8]      # its rows
TILE = 96                 # pixels on each side of a picture of the course's run, as the lesson keeps it
SIZE = 512                # pixels on each side of a picture of Stable Diffusion 1.5
NUMBERS = SIZE * SIZE * 3   # the numbers of one picture: 786,432
WIDTH = 330


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


# ======== the recorded run =============================================================================================

def recorded() -> dict:
    """The course's run (data/course-project-generator.json): its settings, and per picture of the sheet its seed,
    steps, file, seconds and SHA-256; and the picture made twice."""
    import json
    return kept((LESSON, "recorded"), lambda: json.loads((paths.ROOT / DATA).read_text(encoding="utf-8")))


def tile(seed: int, steps: int) -> np.ndarray:
    """The picture of the course's run at a seed and a number of steps, TILE by TILE by 3 numbers from 0 to 255."""
    def make():
        from PIL import Image
        with Image.open(paths.ROOT / FOLDER / f"seed{seed}-steps{steps}.png") as picture:
            return np.array(picture.convert("RGB"))
    return kept((LESSON, "tile", seed, steps), make).copy()


def seconds(steps: int) -> float:
    """The mean seconds of a picture of the sheet at a number of steps, in the course's run."""
    times = [p["seconds"] for p in recorded()["pictures"] if p["steps"] == steps]
    return sum(times) / len(times)


def sheet_seconds() -> float:
    """The seconds of all 16 pictures of the sheet together, in the course's run."""
    return sum(p["seconds"] for p in recorded()["pictures"])


def _png_source(pixels: np.ndarray) -> str:
    from PIL import Image
    out = io.BytesIO()
    Image.fromarray(np.asarray(pixels, dtype=np.uint8)).save(out, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(out.getvalue()).decode("ascii")


def _clean(text: str) -> str:
    """A prompt as the text encoder reads it: one space between words, lowercase (everything_ai.clip_tokenizer.clean)."""
    import unicodedata
    return " ".join(unicodedata.normalize("NFC", text).split()).lower()


def picture_for(prompt: str, negative: str, seed: int, steps: int) -> np.ndarray:
    """What the stand-in pipeline makes: the course's picture for the prompt of the sheet without a negative prompt
    at a seed and a number of steps of the sheet, else blocks of color worked out from the settings, the same for the
    same settings."""
    if _clean(prompt) == PROMPT and _clean(negative) == "" and seed in SEEDS and steps in STEPS:
        return tile(seed, steps)
    key = repr((_clean(prompt), _clean(negative), seed, steps)).encode("utf-8")
    rng = np.random.default_rng(zlib.crc32(key))
    blocks = rng.integers(40, 230, size=(4, 4, 3))
    return np.repeat(np.repeat(blocks, TILE // 4, axis=0), TILE // 4, axis=1).astype(np.uint8)


class Recording:
    """A stand-in for the pipeline of the course (everything_ai.stable_diffusion.Pipeline) that runs no model: its
    `make` takes the same arguments, checks them as the real one does, writes down every call, and gives the picture
    of picture_for, TILE by TILE pixels."""

    def __init__(self, name: str = "pipeline"):
        self.name = name
        self.calls = []
        self.last = None    # the last picture it made

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self

    def make(self, prompt, negative="", seed=0, steps=4, size=SIZE, guidance=2.0, on_step=None):
        for what, value in (("prompt", prompt), ("negative prompt", negative)):
            if not isinstance(value, str):
                raise TypeError(f"the {what} is a text, not {type(value).__name__}")
        if isinstance(seed, bool) or not isinstance(seed, int):
            raise RuntimeError(f"manual_seed expected a long, but got {type(seed).__name__}")
        if isinstance(steps, bool) or not isinstance(steps, int):
            raise TypeError(f"'{type(steps).__name__}' object cannot be interpreted as an integer")
        self.calls.append((prompt, negative, seed, steps))
        self.last = picture_for(prompt, negative, seed, steps)
        return self.last.copy()


PIPELINE = Recording()


# ======== saving and reading back ======================================================================================

def write_settings(prompt: str, negative: str, seed: int, steps: int) -> str:
    """The settings file the course's make writes, as text: one line per setting, `name: value`."""
    return f"prompt: {prompt}\nnegative: {negative}\nseed: {seed}\nsteps: {steps}\n"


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
    """A path the way the lesson shows it, such as "pictures/lighthouse": in a check it leads into the case's own
    folder. `saved` holds the settings of the files a case starts from, `edit` the side of a square of pixels in the
    middle of the saved picture that was changed by hand, and `seed` a seed written over the saved one."""

    def __new__(cls, value: str, saved=None, edit: int = 0, seed=None):
        out = str.__new__(cls, value)
        out.saved, out.edit, out.seed = saved, edit, seed
        return out

    def __deepcopy__(self, memo):
        return self


def save_case(folder: Path, shown: Shown) -> None:
    """The files `shown` starts from in `folder`, written as the course's make writes them, then changed by hand as
    `shown` says."""
    from PIL import Image
    prompt, negative, seed, steps = shown.saved
    pixels = picture_for(prompt, negative, seed, steps)
    if shown.edit:
        k, mid = shown.edit, TILE // 2
        pixels[mid:mid + k, mid:mid + k] = 255 - pixels[mid:mid + k, mid:mid + k]
    base = folder / shown
    base.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(pixels).save(base.with_name(base.name + ".png"))
    text = write_settings(prompt, negative, seed if shown.seed is None else shown.seed, steps)
    base.with_name(base.name + ".txt").write_text(text, encoding="utf-8")


class Made:
    """What a make did in its folder: what it gave back, the picture in the .png it saved, the settings in the .txt,
    and every file it wrote."""

    def __init__(self, back, picture, settings, text, files):
        self.back, self.picture, self.settings, self.text, self.files = back, picture, settings, text, files

    def __eq__(self, other):
        return isinstance(other, Made) and same_made(self, other)

    def __repr__(self):
        return f"Made({self.files}, {self.settings})"


def _same_pixels(a, b) -> bool:
    if isinstance(a, np.ndarray) and isinstance(b, np.ndarray):
        return a.shape == b.shape and bool((a == b).all())
    return a is None and b is None or (isinstance(a, str) and a == b)


def same_made(a, b) -> bool:
    if not isinstance(a, Made) or not isinstance(b, Made):
        return check.same_value(a, b)
    return (a.files == b.files and a.settings == b.settings and _same_pixels(a.picture, b.picture)
            and _same_pixels(np.asarray(a.back) if isinstance(a.back, np.ndarray) else a.back,
                             np.asarray(b.back) if isinstance(b.back, np.ndarray) else b.back))


class _InFolder(FunctionBox):
    """A FunctionBox for a function that writes or reads files: every case runs in a folder of its own, where each
    path of the case (a Shown) leads, after save_case wrote the files the path starts from."""

    def _run(self, fn, case):
        folder = Path(tempfile.mkdtemp(prefix="eai-gen-"))
        try:
            (folder / "pictures").mkdir()
            for a in case:
                if isinstance(a, Shown) and a.saved is not None:
                    save_case(folder, a)
            args = [str(folder / a) if isinstance(a, Shown) else a for a in case]
            for a in args:
                if isinstance(a, Recording):
                    a.calls, a.last = [], None
            return self._outcome(fn(*args), case, folder)
        finally:
            shutil.rmtree(folder, ignore_errors=True)

    def _outcome(self, value, case, folder):
        return value


class _MakeBox(_InFolder):
    def _outcome(self, value, case, folder):
        if value is None:
            return None   # the check then says that make gives nothing back
        base = folder / case[1]
        png, txt = base.with_name(base.name + ".png"), base.with_name(base.name + ".txt")
        files = tuple(sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()))
        text = txt.read_text(encoding="utf-8", errors="replace") if txt.exists() else None
        return Made(value, _read_png(png) if png.exists() else None,
                    read_settings(text) if text is not None else None, text, files)


class _AgainBox(_InFolder):
    def _outcome(self, value, case, folder):
        if isinstance(value, np.generic):
            value = value.item()
        return value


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


def _img(pixels, alt: str, width: int, pixelated: bool = False) -> str:
    look = "image-rendering:pixelated;" if pixelated else ""
    return (f'<img src="{_png_source(pixels)}" alt="{html.escape(alt)}" width="{width}" height="{width}" '
            f'style="display:block;width:{width}px;height:{width}px;border-radius:3px;{look}">')


def _empty(text_: str, width: int) -> str:
    return (f'<div style="width:{width}px;height:{width}px;border:1px dashed var(--ea-line);border-radius:3px;'
            f'display:flex;align-items:center;justify-content:center;text-align:center;padding:4px;'
            f'box-sizing:border-box;{_SMALL}">{html.escape(text_)}</div>')


def _labeled(label: str, body: str) -> str:
    return f'<div style="display:flex;flex-direction:column;gap:3px"><div style="{_SMALL}">{_marked(label)}</div>{body}</div>'


IDEA_TEXT = {
    "en": {"title": "Make, save, make again",
           "settings": "settings", "make": "make", "again": "again",
           "png": "lighthouse.png", "txt": "lighthouse.txt",
           "made": "the picture", "read": "reads the settings, makes the picture again",
           "count": "and counts the numbers that differ: 0",
           "alt": "The four settings go into make, which saves the picture as lighthouse.png and the settings as lighthouse.txt; again reads lighthouse.txt, makes the picture again and compares it with lighthouse.png: 0 numbers differ."},
    "nl": {"title": "Maken, bewaren, opnieuw maken",
           "settings": "instellingen", "make": "make", "again": "again",
           "png": "lighthouse.png", "txt": "lighthouse.txt",
           "made": "het beeld", "read": "leest de instellingen, maakt het beeld opnieuw",
           "count": "en telt de getallen met een verschil: 0",
           "alt": "De vier instellingen gaan naar make, en make bewaart het beeld als lighthouse.png en de instellingen als lighthouse.txt; again leest lighthouse.txt, maakt het beeld opnieuw en vergelijkt het met lighthouse.png: 0 getallen verschillen."},
}


def idea_html(lang: str) -> str:
    """The idea of the lesson: the settings go into make, which saves the picture and its settings side by side;
    again reads the settings, makes the picture again and counts the numbers that differ."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    settings = write_settings(PROMPT, "", 2, 4)
    box = "border:1px solid var(--ea-line);border-radius:6px;padding:6px 8px;background:var(--ea-page)"
    arrow = f'<div style="{_SMALL};text-align:center">↓</div>'
    files = (f'<div style="display:flex;gap:8px;align-items:flex-start;flex-wrap:wrap">'
             f'{_labeled("`" + w["png"] + "`", _img(tile(2, 4), w["made"], 96))}'
             f'{_labeled("`" + w["txt"] + "`", f"<pre style=\"{_CODE};width:210px\">{html.escape(settings)}</pre>")}</div>')
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px;display:flex;'
            f'flex-direction:column;gap:4px">'
            f'<div style="{box};{_SMALL}"><b>{html.escape(w["settings"])}</b>: prompt, negative, seed 2, steps 4</div>'
            f'{arrow}<div style="{box};{_SMALL}"><code>{w["make"]}</code></div>{arrow}{files}{arrow}'
            f'<div style="{box};{_SMALL}"><code>{w["again"]}</code> {html.escape(w["read"])}</div>{arrow}'
            f'<div style="{_SMALL}">{html.escape(w["count"])}</div></div>')
    return yours.figure(w["title"], body, alt=w["alt"])


SHEET_TEXT = {
    "en": {"seed": "seed {s}", "steps": "{n} step", "steps_n": "{n} steps", "seeds": "seed →", "rows": "steps ↓",
           "alt": "A sheet of 16 lighthouses: a column per seed, 0 to 3, and a row per number of steps, 1, 2, 4 and 8."},
    "nl": {"seed": "seed {s}", "steps": "{n} stap", "steps_n": "{n} stappen", "seeds": "seed →", "rows": "stappen ↓",
           "alt": "Een vel met 16 vuurtorens: een kolom per seed, 0 tot 3, en een rij per aantal stappen, 1, 2, 4 en 8."},
}


def framed_sheet(pixels, lang: str, width: int = 300) -> str:
    """A sheet of the course's run (a row per number of steps, a column per seed) with the seeds above it and the
    steps beside it."""
    w = SHEET_TEXT[_lang(lang)]
    side = width / len(SEEDS)
    top = "".join(f'<div style="width:{side:.1f}px;text-align:center;{_SMALL}">{w["seed"].format(s=s)}</div>'
                  for s in SEEDS)
    left = "".join(f'<div style="height:{side:.1f}px;display:flex;align-items:center;justify-content:flex-end;'
                   f'{_SMALL}">{(w["steps"] if n == 1 else w["steps_n"]).format(n=n)}</div>' for n in STEPS)
    return (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="display:grid;'
            f'grid-template-columns:auto {width}px;gap:2px 6px;align-items:start;max-width:{WIDTH}px">'
            f'<div></div><div style="display:flex">{top}</div>'
            f'<div style="display:flex;flex-direction:column">{left}</div>'
            f'<img src="{_png_source(pixels)}" alt="" width="{width}" height="{width}" '
            f'style="display:block;width:{width}px;height:{width}px;border-radius:3px"></div>')


def course_rows() -> list:
    """The 16 pictures of the course's run as a sheet: a row per number of steps, a column per seed."""
    return [[tile(seed, steps) for seed in SEEDS] for steps in STEPS]


def course_sheet() -> np.ndarray:
    return sheet(course_rows())


def learner_sheet(text: str | None) -> np.ndarray:
    """The sheet of the course's run laid out by the learner's sheet (the text of the box, when it passes its check),
    or by the course's: the course's when the learner's stops or gives no sheet of that size."""
    want = course_sheet()
    fn = learner_function(text, "sheet") if text else None
    got = _call(fn, course_rows()) if fn is not None else None
    if isinstance(got, np.ndarray) and got.shape == want.shape:
        return np.clip(got, 0, 255).astype(np.uint8)
    return want


PICTURE_SECONDS = 3   # what the learner's function gets for a picture

YOURS_TEXT = {
    "en": {
        "make": {"title": "The files your make writes",
                 "intro": "Your `make` with the stand-in pipeline, on the lighthouse at seed 2 and 4 steps, in a folder of its own: what is in `pictures/` afterward.",
                 "png": "`pictures/lighthouse.png`", "txt": "`pictures/lighthouse.txt`",
                 "no_png": "no .png file", "no_txt": "no .txt file", "unreadable": "not a picture",
                 "others": "Your `make` also wrote: {files}.",
                 "ok": "The picture and its four settings, side by side under one name: everything `again` needs to make the picture again.",
                 "off": "The course's `make` writes the picture and the four lines of settings, `prompt`, `negative`, `seed` and `steps`, under one name.",
                 "none": "Your function stopped with an error, or gave nothing back, so there is nothing to show yet.",
                 "alt": "The picture your make saved, and beside it the text of the settings file it wrote."},
        "again": {"title": "Your again, on two saved pictures",
                  "intro": "Your `again` with the stand-in pipeline. On the left the saved picture, in the middle the picture made again from the saved settings, on the right the pixels that differ.",
                  "saved": "saved", "made": "made again", "differ": "differ", "same": "no difference",
                  "plain": "`pictures/lighthouse`, as `make` saved it",
                  "edited": "`pictures/edited`: a square of 5 by 5 pixels changed by hand",
                  "said": "your `again`: {n}", "said_off": "your `again`: {n}, and it should be {want}",
                  "error": "your `again` stops with an error",
                  "none": "Your function did not give back a number for these files, so there is nothing to show yet.",
                  "alt": "Two rows: a saved picture, the picture your again made from its settings, and the pixels where the two differ."},
        "sheet": {"title": "Your sheet of the course's run",
                  "intro": "Your `sheet` on the 16 pictures of the course's run, a row per number of steps and a column per seed, each picture {t} by {t} pixels here.",
                  "ok": "One picture of {h} by {w} pixels, with every picture in its place.",
                  "off": "Your sheet has the shape {shape}; the course's has the shape {want}.",
                  "misplaced": "Your sheet has the right shape, {shape}, but not every picture is in its place.",
                  "none": "Your function did not give back an array for the 16 pictures, so there is nothing to show yet.",
                  "alt": "The sheet your sheet function laid out from the 16 pictures of the course's run."},
    },
    "nl": {
        "make": {"title": "De bestanden van je make",
                 "intro": "Je `make` met de vervangende pipeline, op de vuurtoren bij seed 2 en 4 stappen, in een eigen map: wat er daarna in `pictures/` staat.",
                 "png": "`pictures/lighthouse.png`", "txt": "`pictures/lighthouse.txt`",
                 "no_png": "geen .png-bestand", "no_txt": "geen .txt-bestand", "unreadable": "geen beeld",
                 "others": "Je `make` schreef ook: {files}.",
                 "ok": "Het beeld en de vier instellingen, naast elkaar onder één naam: alles wat `again` nodig heeft om het beeld opnieuw te maken.",
                 "off": "De `make` van de course schrijft het beeld en de vier regels met instellingen, `prompt`, `negative`, `seed` en `steps`, onder één naam.",
                 "none": "Je functie stopte met een fout, of gaf niets terug, en er valt nog niets te laten zien.",
                 "alt": "Het beeld dat je make bewaarde, en ernaast de tekst van het bestand met instellingen."},
        "again": {"title": "Je again, op twee bewaarde beelden",
                  "intro": "Je `again` met de vervangende pipeline. Links het bewaarde beeld, in het midden het beeld dat opnieuw gemaakt is uit de bewaarde instellingen, rechts de pixels met een verschil.",
                  "saved": "bewaard", "made": "opnieuw gemaakt", "differ": "verschil", "same": "geen verschil",
                  "plain": "`pictures/lighthouse`, zoals `make` het bewaarde",
                  "edited": "`pictures/edited`: een vierkant van 5 bij 5 pixels met de hand veranderd",
                  "said": "je `again`: {n}", "said_off": "je `again`: {n}, en het moet {want} zijn",
                  "error": "je `again` stopt met een fout",
                  "none": "Je functie gaf geen getal terug voor deze bestanden, en er valt nog niets te laten zien.",
                  "alt": "Twee rijen: een bewaard beeld, het beeld dat je again uit de instellingen maakte, en de pixels waar de twee verschillen."},
        "sheet": {"title": "Je vel van de run van de course",
                  "intro": "Je `sheet` op de 16 beelden van de run van de course, een rij per aantal stappen en een kolom per seed, elk beeld hier {t} bij {t} pixels.",
                  "ok": "Eén beeld van {h} bij {w} pixels, met elk beeld op de eigen plaats.",
                  "off": "Je vel heeft de vorm {shape}; het vel van de course heeft de vorm {want}.",
                  "misplaced": "Je vel heeft de goede vorm, {shape}, alleen staat niet elk beeld op de eigen plaats.",
                  "none": "Je functie gaf geen array terug voor de 16 beelden, en er valt nog niets te laten zien.",
                  "alt": "Het vel dat je functie sheet maakte van de 16 beelden uit de run van de course."},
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


def make_picture(seen) -> str:
    """The files the learner's make writes for the visible case: the saved picture and the text of the .txt."""
    w = YOURS_TEXT[_lang(seen.lang)]["make"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    box = EXERCISES["make"]
    got = _call(lambda: box._run(fn, MAKE_CASES[0]))
    if not isinstance(got, Made):
        return _none(w)
    want = box._run(box._fn(box.solution), MAKE_CASES[0])
    if isinstance(got.picture, np.ndarray) and got.picture.ndim == 3 and got.picture.shape[2] == 3:
        picture = _img(got.picture, w["png"], 120)
    else:
        picture = _empty(w["unreadable"] if isinstance(got.picture, str) else w["no_png"], 120)
    text = (f'<pre style="{_CODE};width:190px">{html.escape(got.text)}</pre>' if got.text is not None
            else _empty(w["no_txt"], 120))
    body = (f'<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:flex-start;margin:6px 0">'
            f'{_labeled(w["png"], picture)}{_labeled(w["txt"], text)}</div>')
    others = [f for f in got.files if f not in ("pictures/lighthouse.png", "pictures/lighthouse.txt")]
    if others:
        body += _note(w["others"].format(files=", ".join(f"`{f}`" for f in others)))
    ok = same_made(got, want)
    return _figure(w, body, w["ok"] if ok else w["off"], not ok)


def _differ_map(a, b, side: int) -> str:
    """The pixels where two pictures of the same size differ, in the color of mistakes, on paper."""
    if not (isinstance(a, np.ndarray) and isinstance(b, np.ndarray) and a.shape == b.shape):
        return _empty("?", side)
    where = (a != b).any(axis=2)
    ys, xs = np.nonzero(where)
    h, wd = where.shape
    rects = "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, x in zip(ys[:2000], xs[:2000]))
    return (f'<svg viewBox="0 0 {wd} {h}" width="{side}" height="{side}" style="display:block;border:1px solid '
            f'var(--ea-line);border-radius:3px;background:var(--ea-page);shape-rendering:crispEdges">'
            f'<g style="fill:var(--ea-loss)">{rects}</g></svg>')


def again_picture(seen) -> str:
    """The learner's again on the saved lighthouse and on the edited one: the saved picture, the picture made
    again, the pixels that differ, and the number the learner's again gives."""
    w = YOURS_TEXT[_lang(seen.lang)]["again"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    box = EXERCISES["again"]
    rows, bad = [], False
    for case, label in ((AGAIN_CASES[0], w["plain"]), (EDITED, w["edited"])):
        want = box._run(box._fn(box.solution), case)
        mine = Recording()
        got = _call(lambda: box._run(fn, (mine, case[1])))
        shown = case[1]
        saved = picture_for(*shown.saved)
        if shown.edit:
            k, mid = shown.edit, TILE // 2
            saved[mid:mid + k, mid:mid + k] = 255 - saved[mid:mid + k, mid:mid + k]
        made = mine.last
        if got is None:
            said, off = w["error"], True
        elif check.same_value(got, want):
            said, off = w["said"].format(n=number(got, seen.lang) if isinstance(got, (int, float)) else got), False
        else:
            said, off = w["said_off"].format(n=got, want=number(want, seen.lang)), True
        bad = bad or off
        same = isinstance(made, np.ndarray) and made.shape == saved.shape and not (saved != made).any()
        cells = (f'{_labeled(w["saved"], _img(saved, w["saved"], 88))}'
                 f'{_labeled(w["made"], _img(made, w["made"], 88) if isinstance(made, np.ndarray) else _empty("–", 88))}'
                 f'{_labeled(w["same"] if same else w["differ"], _differ_map(saved, made, 88))}')
        rows.append(f'<div style="margin:6px 0">{_note(label)}<div style="display:flex;gap:6px;flex-wrap:wrap">'
                    f'{cells}</div>{_note(said, _LOSS_UI if off else _UI)}</div>')
    return yours.figure(w["title"], _note(w["intro"]) + "".join(rows), alt=w["alt"])


def sheet_picture(seen) -> str:
    """The learner's sheet of the 16 pictures of the course's run, with the seeds above it and the steps beside it."""
    lang = _lang(seen.lang)
    w = dict(YOURS_TEXT[lang]["sheet"], intro=YOURS_TEXT[lang]["sheet"]["intro"].format(t=TILE))
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(fn, course_rows())
    if not isinstance(got, np.ndarray) or got.ndim != 3 or got.shape[2] != 3 or got.size == 0:
        return _none(w)
    want = course_sheet()
    pixels = np.clip(got, 0, 255).astype(np.uint8)
    intro = w["intro"]
    if got.shape == want.shape:
        body = framed_sheet(pixels, lang)
    else:
        body = _img(pixels, w["alt"], 200)
    ok = same_sheet(got, want)
    said = (w["ok"].format(h=got.shape[0], w=got.shape[1]) if ok
            else w["misplaced"].format(shape=tuple(got.shape)) if got.shape == want.shape
            else w["off"].format(shape=tuple(got.shape), want=tuple(want.shape)))
    return yours.figure(w["title"], _note(intro) + body + _note(said, _UI if ok else _LOSS_UI), alt=w["alt"])


# ======== the exercises ================================================================================================

# exercise 1: make
_K_HEAD = ("from gen.png import save_png\n\n\n"
           "def make(pipeline, path, prompt, negative, seed, steps):\n")
_K_CALL = "pipeline.make(prompt, negative, seed=seed, steps=steps)"
_K_SAVE = '    save_png(pixels, f"{path}.png")\n'
_K_OPEN = '    with open(f"{path}.txt", "w") as f:\n'
_K_LINES = ('        f.write(f"prompt: {prompt}\\n")\n'
            '        f.write(f"negative: {negative}\\n")\n'
            '        f.write(f"seed: {seed}\\n")\n'
            '        f.write(f"steps: {steps}\\n")\n')
_K_BACK = "    return pixels\n"


def _k(call: str = _K_CALL, lines: str = _K_LINES, save: str = _K_SAVE, back: str = _K_BACK, opened: str = _K_OPEN) -> str:
    return _K_HEAD + f"    pixels = {call}\n" + save + opened + lines + back


_K_START = _k("...", "        ...\n")
_K = _k()
_K_SWAPPED = _k("pipeline.make(prompt, negative, seed=steps, steps=seed)")
_K_NO_NEGATIVE = _k("pipeline.make(prompt, seed=seed, steps=steps)")
_K_POSITIONAL = _k("pipeline.make(prompt, seed, steps)")
_K_NO_NEWLINE = _k(lines=_K_LINES.replace("\\n", ""))
_K_NO_NEGATIVE_LINE = _k(lines=_K_LINES.replace('        f.write(f"negative: {negative}\\n")\n', ""))
_K_NAMES = _k(lines=('        f.write(f"{prompt}\\n")\n'
                     '        f.write(f"{negative}\\n")\n'
                     '        f.write(f"{seed}\\n")\n'
                     '        f.write(f"{steps}\\n")\n'))
_K_NO_SAVE = _k(save="")
_K_SAME_NAME = _k(save='    save_png(pixels, path)\n', opened='    with open(path, "w") as f:\n')


# exercise 2: again
_A_HEAD = ("from gen.png import read_png\n\n\n"
           "def again(pipeline, path):\n"
           "    settings = {}\n"
           '    with open(f"{path}.txt") as f:\n'
           "        for line in f:\n")
_A_SPLIT = ('            name, value = line.split(":", 1)\n'
            "            settings[name] = value.strip()\n")
_A_MAKE = ('pipeline.make(settings["prompt"], settings["negative"],\n'
           '                           seed=int(settings["seed"]), steps=int(settings["steps"]))')
_A_COUNT = '(pixels != read_png(f"{path}.png")).sum()'


def _a(split: str = _A_SPLIT, make: str = _A_MAKE, count: str = _A_COUNT) -> str:
    return _A_HEAD + split + f"    pixels = {make}\n" + f"    return {count}\n"


_A_START = _a("            ...\n", "...", "...")
_A = _a()
_A_NO_INT = _a(make='pipeline.make(settings["prompt"], settings["negative"],\n'
                    '                           seed=settings["seed"], steps=settings["steps"])')
_A_ALL_COLONS = _a(split=('            name, value = line.split(":")\n'
                          "            settings[name] = value.strip()\n"))
_A_STRIP_FIRST = _a(split=('            name, value = line.strip().split(": ")\n'
                           "            settings[name] = value\n"))
_A_SAME = _a(count='(pixels == read_png(f"{path}.png")).sum()')
_A_SHARE = _a(count='(pixels != read_png(f"{path}.png")).mean()')
_A_NEWLINE = _a(split=('            name, value = line.split(":", 1)\n'
                       "            settings[name] = value\n"))
_A_BOOL = _a(count='(pixels != read_png(f"{path}.png")).any()')


# exercise 3: sheet
_S_HEAD = ("import numpy as np\n\n\n"
           "def sheet(rows):\n"
           "    height, width, channels = rows[0][0].shape\n")
_S_ZEROS = "np.zeros((len(rows) * height, len(rows[0]) * width, channels), dtype=rows[0][0].dtype)"
_S_LOOPS = ("    for r in range(len(rows)):\n"
            "        for c in range(len(rows[r])):\n")
_S_PASTE = "            out[r * height:(r + 1) * height, c * width:(c + 1) * width] = rows[r][c]\n"


def _s(zeros: str = _S_ZEROS, paste: str = _S_PASTE, loops: str = _S_LOOPS) -> str:
    return _S_HEAD + f"    out = {zeros}\n" + loops + paste + "    return out\n"


_S_START = _s("np.zeros((..., ..., channels), dtype=rows[0][0].dtype)", "            ...\n")
_S = _s()
_S_SWAPPED = _s(paste="            out[c * height:(c + 1) * height, r * width:(r + 1) * width] = rows[r][c]\n")
_S_HW = _s(zeros="np.zeros((len(rows) * width, len(rows[0]) * height, channels), dtype=rows[0][0].dtype)",
           paste="            out[r * width:(r + 1) * width, c * height:(c + 1) * height] = rows[r][c]\n")
_S_ROWS_COLS = _s(zeros="np.zeros((len(rows[0]) * height, len(rows) * width, channels), dtype=rows[0][0].dtype)")
_S_ONE_PIXEL = _s(paste="            out[r, c] = rows[r][c][0, 0]\n")


def sheet(rows):
    """The course's sheet: the pictures of `rows`, all of one size, side by side in one picture, row by row."""
    height, width, channels = rows[0][0].shape
    out = np.zeros((len(rows) * height, len(rows[0]) * width, channels), dtype=rows[0][0].dtype)
    for r in range(len(rows)):
        for c in range(len(rows[r])):
            out[r * height:(r + 1) * height, c * width:(c + 1) * width] = rows[r][c]
    return out


class _Rows(list):
    """Pictures for a sheet that name themselves in a call the check shows, as `small_rows`."""

    def __init__(self, rows, name: str):
        super().__init__(rows)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return _Rows([[p.copy() for p in row] for row in self], self.name)


def _small(place: int, height: int = 2, width: int = 2) -> np.ndarray:
    """A small picture of one color: every number is 10 times its place on the sheet, counted row by row from 1."""
    return np.full((height, width, 3), 10 * place, dtype=np.uint8)


SMALL_ROWS = [[_small(r * 3 + c + 1) for c in range(3)] for r in range(2)]   # 2 rows of 3 pictures of 2 by 2 pixels
SMALL = _Rows(SMALL_ROWS, "small_rows")


def same_sheet(a, b) -> bool:
    try:
        a, b = np.asarray(a), np.asarray(b)
    except Exception:   # noqa: BLE001
        return False
    return a.shape == b.shape and bool(np.array_equal(a, b))


def _show_sheet(v):
    """A sheet as its shape and its first channel."""
    if isinstance(v, np.ndarray) and v.ndim == 3 and v.size <= 400:
        first = check._as_code(np.asarray(v[:, :, 0]).astype(int).tolist())
        return {"en": f"an array of the shape {tuple(v.shape)}, with in its first channel {first}",
                "nl": f"een array met de vorm {tuple(v.shape)}, met in het eerste kanaal {first}"}
    if isinstance(v, np.ndarray):
        return {"en": f"an array of the shape {tuple(v.shape)}", "nl": f"een array met de vorm {tuple(v.shape)}"}
    return check._as_value(v)


def _show_made(v):
    """What a make did, in words: the files it wrote and the settings in its .txt."""
    if not isinstance(v, Made):
        return check._as_value(v)
    files = ", ".join(f"`{f}`" for f in v.files) or "-"
    if v.settings is None:
        settings = {"en": "no settings", "nl": "geen instellingen"}
    else:
        settings = {lang: check._as_code(v.settings) for lang in LANGS}
    back = isinstance(v.back, np.ndarray)
    return {"en": f"the files {files}, the settings {settings['en']}, and " + ("the picture back" if back else "no picture back"),
            "nl": f"de bestanden {files}, de instellingen {settings['nl']}, en " + ("het beeld terug" if back else "geen beeld terug")}


MAKE_CASES = [
    (PIPELINE, Shown("pictures/lighthouse"), PROMPT, "", 2, 4),
    (PIPELINE, Shown("pictures/harbor"), "a harbor at dawn, oil painting", "boats", 7, 2),
    (PIPELINE, Shown("pictures/poster"), "a travel poster: mountains and a lake, flat colors", "", 11, 8),
    (PIPELINE, Shown("pictures/first"), PROMPT, "", 0, 1),
]

AGAIN_CASES = [
    (PIPELINE, Shown("pictures/lighthouse", saved=(PROMPT, "", 2, 4))),
    (PIPELINE, Shown("pictures/poster", saved=("a travel poster: mountains and a lake, flat colors", "text", 11, 4))),
    (PIPELINE, Shown("pictures/harbor", saved=("a harbor at dawn, oil painting", "boats", 7, 2))),
    (PIPELINE, Shown("pictures/edited", saved=(PROMPT, "", 3, 8), edit=5)),
    (PIPELINE, Shown("pictures/changed", saved=(PROMPT, "", 2, 4), seed=1)),
]
EDITED = AGAIN_CASES[3]

SHEET_CASES = [
    (SMALL,),
    (_Rows([[_small(1, 3, 2)]], "one_tall"),),                                          # 1 picture, 3 high and 2 wide
    (_Rows([[_small(r * 2 + c + 1, 2, 3) for c in range(2)] for r in range(3)], "wide_3x2"),),   # 3 rows of 2, 2 by 3
    (_Rows([[_small(c + 1, 3, 2) for c in range(4)]], "tall_1x4"),),                    # 1 row of 4, each 3 by 2
    (_Rows([[_small(r * 4 + c + 1, 1, 1) for c in range(4)] for r in range(4)], "tiny_4x4"),),   # 4 rows of 4 pixels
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


def _kept(name: str) -> dict:
    return {"en": f"Your `{name}` is right. You changed `{{saved}}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
            "nl": f"Je `{name}` klopt. Je hebt `{{saved}}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."}


def _error_has(kind, *words):
    return lambda e: isinstance(e, kind) and all(w in str(e) for w in words)


def _no_txt(got, text_) -> bool:
    return isinstance(got, Made) and got.text is None


EXERCISES = {
    "make": _MakeBox(
        name="make",
        picture=make_picture,
        function="make",
        start=_K_START,
        solution=_K,
        visible=MAKE_CASES[:1],
        hidden=MAKE_CASES[1:],
        compare=same_made,
        show=_show_made,
        first=[_DOTS],
        save_as=("gen", "make"),
        mistakes=[
            Mistake("negative-type", error=_error_has(TypeError, "negative prompt is a text"),
                    en="With `{call}`, the pipeline stops: the negative prompt is a text, and your call gives it a number. `pipeline.make` takes the prompt and then the negative prompt; the seed and the steps go in by name, `seed=seed` and `steps=steps`. Does your call give them that way?",
                    nl="Met `{call}` stopt de pipeline: de negative prompt is een tekst, en je aanroep geeft er een getal voor. `pipeline.make` krijgt eerst de prompt en dan de negative prompt; de seed en de stappen gaan erin met de naam, `seed=seed` en `steps=steps`. Geeft je aanroep de seed en de stappen zo mee?"),
            Mistake("no-file", error=lambda e: isinstance(e, (FileNotFoundError, NotADirectoryError)),
                    en="With `{call}`, Python cannot write the file: the folder of the path is not there. The check gives `path` without an ending, in a folder `pictures/` that is there; do you write only to `path` with `.png` after it and to `path` with `.txt` after it?",
                    nl="Met `{call}` kan Python het bestand niet schrijven: de map van het pad bestaat niet. De check geeft `path` zonder uitgang, in een bestaande map `pictures/`; schrijf je alleen naar `path` met `.png` erachter en naar `path` met `.txt` erachter?"),
            Mistake("write-number", error=_error_has(TypeError, "write() argument must be str"),
                    en="With `{call}`, Python stops at `f.write`: it writes text only, and your code gives it a number. Can you put each setting in an f-string, so that a seed of 2 becomes the text `\"seed: 2\\n\"`?",
                    nl="Met `{call}` stopt Python bij `f.write`: `f.write` schrijft alleen tekst, en je code geeft er een getal aan. Kun je elke instelling in een f-string zetten, zodat een seed van 2 de tekst `\"seed: 2\\n\"` wordt?"),
            Mistake("swapped", wrong=_K_SWAPPED,
                    en="With `{call}`, your picture is the one of seed 4 at 2 steps, not seed 2 at 4 steps: the seed and the steps are swapped in your call of `pipeline.make`. Which name goes after `seed=`?",
                    nl="Met `{call}` is je beeld dat van seed 4 bij 2 stappen, niet van seed 2 bij 4 stappen: de seed en de stappen zijn verwisseld in je aanroep van `pipeline.make`. Welke naam hoort na `seed=`?"),
            Mistake("no-negative", wrong=_K_NO_NEGATIVE,
                    en="With `{call}`, your picture is right, but with the negative prompt *boats* it is made without it: your call of `pipeline.make` does not pass `negative` on. Where does it go, after the prompt?",
                    nl="Met `{call}` klopt je beeld, maar met de negative prompt *boats* wordt het beeld zonder gemaakt: je aanroep van `pipeline.make` geeft `negative` niet door. Waar hoort `negative`, na de prompt?"),
            Mistake("no-save", wrong=_K_NO_SAVE,
                    en="With `{call}`, your `make` writes the settings but not the picture: `pictures/lighthouse.png` is missing. Which function of `gen.png` saves the picture?",
                    nl="Met `{call}` schrijft je `make` de instellingen, maar niet het beeld: er is geen `pictures/lighthouse.png`. Welke functie uit `gen.png` bewaart het beeld?"),
            Mistake("no-ending", error=_error_has(ValueError, "unknown file extension"),
                    en="With `{call}`, Python cannot save the picture: `pictures/lighthouse` has no ending, and the ending says which kind of file to make. The picture goes to `path` with `.png` after it, the settings to `path` with `.txt` after it: two files with one name.",
                    nl="Met `{call}` kan Python het beeld niet bewaren: `pictures/lighthouse` heeft geen uitgang, en de uitgang zegt wat voor bestand het wordt. Het beeld gaat naar `path` met `.png` erachter, de instellingen naar `path` met `.txt` erachter: twee bestanden met één naam."),
            Mistake("one-line", wrong=_K_NO_NEWLINE,
                    en="With `{call}`, all four settings end up on one line: `f.write` adds no newline of its own. Can you end each line with `\\n`, as in `\"seed: 2\\n\"`?",
                    nl="Met `{call}` komen alle vier de instellingen op één regel: `f.write` zet zelf geen nieuwe regel. Kun je elke regel laten eindigen op `\\n`, zoals in `\"seed: 2\\n\"`?"),
            Mistake("no-negative-line", wrong=_K_NO_NEGATIVE_LINE,
                    en="With `{call}`, your settings file has three lines, without `negative`. Without the negative prompt, `again` cannot make the picture again; can you add the line `negative: ...`?",
                    nl="Met `{call}` heeft je bestand met instellingen drie regels, zonder `negative`. Zonder de negative prompt kan `again` het beeld niet opnieuw maken; kun je de regel `negative: ...` toevoegen?"),
            Mistake("no-names", wrong=_K_NAMES,
                    en="With `{call}`, your settings file holds the four values, but not their names. `again` finds each setting by its name, before the colon; can you write `prompt: `, `negative: `, `seed: ` and `steps: ` in front of them?",
                    nl="Met `{call}` staan de vier waarden in je bestand met instellingen, maar niet de namen. `again` vindt elke instelling aan de naam, voor de dubbele punt; kun je `prompt: `, `negative: `, `seed: ` en `steps: ` voor de waarden zetten?"),
            Mistake("no-settings-file", matches=_no_txt,
                    en="With `{call}`, the `.txt` file with the settings is missing. Does your `make` open `path` with `.txt` after it, with `\"w\"`, and write a line for each setting?",
                    nl="Met `{call}` is er geen `.txt`-bestand met de instellingen. Opent je `make` `path` met `.txt` erachter, met `\"w\"`, en schrijft je `make` een regel voor elke instelling?"),
        ],
        texts={
            **_SAME_TEXTS,
            "empty": {"en": "Replace the two `...`: the picture from `pipeline.make` with the four settings, and the four lines of the settings file.",
                      "nl": "Vervang de twee `...`: het beeld uit `pipeline.make` met de vier instellingen, en de vier regels van het bestand met instellingen."},
            "arguments": {"en": "The check calls `{call}`, with six values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(pipeline, path, prompt, negative, seed, steps)`?",
                          "nl": "De check roept `{call}` aan, met zes waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pipeline, path, prompt, negative, seed, steps)` houden?"},
            "no_function": {"en": "Your box does not make a function `make`. Keep the line `def make(pipeline, path, prompt, negative, seed, steps):`.",
                            "nl": "Je vak maakt geen functie `make`. Houd de regel `def make(pipeline, path, prompt, negative, seed, steps):`."},
            "no_return": {"en": "Your `make` gives nothing back. Can you end it with `return pixels`, so that whoever calls it gets the picture?",
                          "nl": "Je `make` geeft niets terug. Kun je eindigen met `return pixels`? Dan krijgt wie de functie aanroept het beeld."},
            "wrong": {"en": "With `{call}`, your `make` leaves {got}, and the course's {want}. Does it make the picture with all four settings, save it under `path` with `.png`, and write one line `name: value` for each setting under `path` with `.txt`?",
                      "nl": "Met `{call}` laat je `make` dit achter: {got}; de `make` van de course laat {want} achter. Maakt je `make` het beeld met alle vier de instellingen, bewaart je `make` het onder `path` met `.png`, en schrijft je `make` voor elke instelling één regel `naam: waarde` onder `path` met `.txt`?"},
            "almost": {"en": "Right for the example. But with `{call}`, your `make` leaves {got}, and the course's {want}. Does it work for every prompt, negative prompt, seed and number of steps?",
                       "nl": "Goed voor het voorbeeld. Maar met `{call}` laat je `make` dit achter: {got}; de `make` van de course laat {want} achter. Werkt je `make` voor elke prompt, negative prompt, seed en elk aantal stappen?"},
            "correct": {"en": "Right: the picture as `pictures/lighthouse.png`, and beside it the four settings it was made with. Your `make` is now in your project, as `{saved}`. In the picture you see the two files it wrote; could you make the picture again from the text alone?",
                        "nl": "Goed: het beeld als `pictures/lighthouse.png`, en ernaast de vier instellingen waarmee het gemaakt is. Je `make` staat nu in je project, als `{saved}`. In de afbeelding zie je de twee bestanden; zou je het beeld opnieuw kunnen maken uit de tekst alleen?"},
            "kept": _kept("make"),
        },
    ),
    "again": _AgainBox(
        name="again",
        picture=again_picture,
        function="again",
        start=_A_START,
        solution=_A,
        visible=AGAIN_CASES[:1],
        hidden=AGAIN_CASES[1:],
        first=[_DOTS],
        save_as=("gen", "again"),
        mistakes=[
            Mistake("no-int", error=_error_has(RuntimeError, "manual_seed expected a long"),
                    en="With `{call}`, the pipeline stops: the seed is the text `\"2\"`, read from the file, and the pipeline needs a whole number. Everything in a text file is text; `int(...)` turns `\"2\"` into 2. Do you give the seed and the steps that way?",
                    nl="Met `{call}` stopt de pipeline: de seed is de tekst `\"2\"`, gelezen uit het bestand, en de pipeline heeft een geheel getal nodig. Alles in een tekstbestand is tekst; `int(...)` maakt van `\"2\"` het getal 2. Geef je de seed en de stappen zo mee?"),
            Mistake("no-int-steps", error=_error_has(TypeError, "cannot be interpreted as an integer"),
                    en="With `{call}`, the pipeline stops: the steps are the text `\"4\"`, read from the file, and the pipeline needs a whole number. `int(...)` turns `\"4\"` into 4; do you give the steps that way?",
                    nl="Met `{call}` stopt de pipeline: de stappen zijn de tekst `\"4\"`, gelezen uit het bestand, en de pipeline heeft een geheel getal nodig. `int(...)` maakt van `\"4\"` het getal 4; geef je de stappen zo mee?"),
            Mistake("all-colons", error=_error_has(ValueError, "too many values to unpack"),
                    en="With `{call}`, Python stops: the prompt *a travel poster: mountains and a lake, flat colors* has a colon of its own, so `split(\":\")` gives three pieces, and there are two names to put them in. `split(\":\", 1)` splits at the first colon only; does your `split` have that 1?",
                    nl="Met `{call}` stopt Python: de prompt *a travel poster: mountains and a lake, flat colors* heeft zelf een dubbele punt, en `split(\":\")` geeft drie stukken voor twee namen. `split(\":\", 1)` splitst alleen bij de eerste dubbele punt; staat de 1 in je `split`?"),
            Mistake("strip-first", error=_error_has(ValueError, "not enough values to unpack"),
                    en="With `{call}`, Python stops at a line with only one piece: with an empty negative prompt the line is `negative: ` with a space at the end, and `strip()` takes that space away, so `split(\": \")` finds no `\": \"`. Can you split at `\":\"` first, and strip the value afterward?",
                    nl="Met `{call}` stopt Python bij een regel met slechts één stuk: bij een lege negative prompt is de regel `negative: ` met een spatie aan het eind, en `strip()` haalt de spatie weg, en `split(\": \")` vindt geen `\": \"`. Kun je eerst splitsen bij `\":\"`, en daarna de waarde strippen?"),
            Mistake("no-file", error=lambda e: isinstance(e, FileNotFoundError),
                    en="With `{call}`, Python cannot find a file. The check gives `path` without an ending: the settings are in `path` with `.txt` after it, and the picture in `path` with `.png` after it. Does your code open those two?",
                    nl="Met `{call}` kan Python een bestand niet vinden. De check geeft `path` zonder uitgang: de instellingen staan in `path` met `.txt` erachter, en het beeld in `path` met `.png` erachter. Opent je code de twee bestanden?"),
            Mistake("no-key", error=lambda e: isinstance(e, KeyError),
                    en="With `{call}`, Python cannot find a setting in `settings`: a `KeyError`. Each line of the file is `name: value`, such as `seed: 2`; does your loop put the value under the name before the colon, without spaces or a newline around the name?",
                    nl="Met `{call}` kan Python een instelling niet vinden in `settings`: een `KeyError`. Elke regel van het bestand is `naam: waarde`, zoals `seed: 2`; zet je loop de waarde onder de naam voor de dubbele punt, zonder spaties of een nieuwe regel om de naam?"),
            Mistake("same", wrong=_A_SAME,
                    en="With `{call}`, your `again` gives {got}: it counts the numbers that are the same, with `==`. The question is how many differ; which comparison is true where two numbers differ?",
                    nl="Met `{call}` geeft je `again` {got}: je `again` telt de gelijke getallen, met `==`. De vraag is hoeveel er verschillen; welke vergelijking is waar waar twee getallen verschillen?"),
            Mistake("share", wrong=_A_SHARE,
                    en="With `{call}`, your `again` gives {got}, a share: `mean()` divides by the number of numbers. The question is how many numbers differ; which method of an array adds up the `True`s?",
                    nl="Met `{call}` geeft je `again` {got}, een deel: `mean()` deelt door het aantal getallen. De vraag is hoeveel getallen er verschillen; welke method van een array telt de `True`'s op?"),
            Mistake("any", wrong=_A_BOOL,
                    en="With `{call}`, your `again` gives {got}: `any()` says whether any number differs, not how many. Which method of an array counts the `True`s?",
                    nl="Met `{call}` geeft je `again` {got}: `any()` zegt of er een getal verschilt, niet hoeveel. Welke method van een array telt de `True`'s?"),
        ],
        texts={
            **_SAME_TEXTS,
            "empty": {"en": "Replace the three `...`: put each line in `settings` under its name, make the picture with the four settings, and count the numbers that differ from the saved picture.",
                      "nl": "Vervang de drie `...`: zet elke regel in `settings` onder de naam, maak het beeld met de vier instellingen, en tel hoeveel getallen verschillen van het bewaarde beeld."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(pipeline, path)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pipeline, path)` houden?"},
            "no_function": {"en": "Your box does not make a function `again`. Keep the line `def again(pipeline, path):`.",
                            "nl": "Je vak maakt geen functie `again`. Houd de regel `def again(pipeline, path):`."},
            "wrong": {"en": "With `{call}`, your `again` gives {got}, and it should give {want}. Does it read the four settings, make the picture with them, and count with `(pixels != ...).sum()` how many numbers differ from the saved picture?",
                      "nl": "Met `{call}` geeft je `again` {got}, en het moet {want} zijn. Leest je `again` de vier instellingen, maakt je `again` daarmee het beeld, en telt je `again` met `(pixels != ...).sum()` hoeveel getallen verschillen van het bewaarde beeld?"},
            "almost": {"en": "Right for the example. But with `{call}`, your `again` gives {got}, and it should give {want}. That case has a negative prompt, a picture changed by hand, or a seed changed in the file; does your `again` read every setting from the file?",
                       "nl": "Goed voor het voorbeeld. Maar met `{call}` geeft je `again` {got}, en het moet {want} zijn. Die keer is er een negative prompt, een beeld dat met de hand veranderd is, of een met de hand veranderde seed in het bestand; leest je `again` elke instelling uit het bestand?"},
            "correct": {"en": "Right: from the four lines of `pictures/lighthouse.txt`, your `again` makes the lighthouse again, and 0 numbers differ. Your `again` is now in your project, as `{saved}`. In the picture, one saved picture was changed by hand; how many numbers did your `again` count there?",
                        "nl": "Goed: uit de vier regels van `pictures/lighthouse.txt` maakt je `again` de vuurtoren opnieuw, en 0 getallen verschillen. Je `again` staat nu in je project, als `{saved}`. In de afbeelding is een bewaard beeld met de hand veranderd; hoeveel getallen telde je `again` daar?"},
            "kept": _kept("again"),
        },
    ),
    "sheet": FunctionBox(
        name="sheet",
        picture=sheet_picture,
        function="sheet",
        names={"np": np, "small_rows": SMALL},
        start=_S_START,
        solution=_S,
        visible=SHEET_CASES[:1],
        hidden=SHEET_CASES[1:],
        compare=same_sheet,
        show=_show_sheet,
        first=[_DOTS],
        save_as=("gen", "sheet"),
        mistakes=[
            Mistake("no-fit", error=_error_has(ValueError, "could not broadcast"),
                    en="With `{call}`, a picture does not fit its place in `out`: the place has a different shape from the picture. Is `out` `len(rows)` pictures high and `len(rows[0])` pictures wide, and is the place of row `r` and column `c` `height` high and `width` wide?",
                    nl="Met `{call}` past een beeld niet op de plaats in `out`: de plaats heeft een andere vorm dan het beeld. Is `out` `len(rows)` beelden hoog en `len(rows[0])` beelden breed, en is de plaats van rij `r` en kolom `c` `height` hoog en `width` breed?"),
            Mistake("one-pixel", wrong=_S_ONE_PIXEL,
                    en="With `{call}`, your sheet copies one pixel of each picture, not the whole picture. A slice such as `out[r * height:(r + 1) * height, c * width:(c + 1) * width]` is the whole place of a picture; can you copy `rows[r][c]` into that?",
                    nl="Met `{call}` kopieert je vel één pixel van elk beeld, niet het hele beeld. Een slice zoals `out[r * height:(r + 1) * height, c * width:(c + 1) * width]` is de hele plaats van een beeld; kun je `rows[r][c]` daarin kopiëren?"),
        ],
        texts={
            **_SAME_TEXTS,
            "empty": {"en": "Replace the `...`: the height and the width of the whole sheet in `np.zeros`, and in the loop the line that copies `rows[r][c]` to its place.",
                      "nl": "Vervang de `...`: de hoogte en de breedte van het hele vel in `np.zeros`, en in de loop een regel om `rows[r][c]` naar de eigen plaats te kopiëren."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rows)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rows)` houden?"},
            "wrong": {"en": "With `{call}`, your `sheet` gives {got}, and it should give {want}. Is `out` as high as all rows and as wide as all columns, and does every picture go to its own place?",
                      "nl": "Met `{call}` geeft je `sheet` {got}, en het moet {want} zijn. Is `out` zo hoog als alle rijen en zo breed als alle kolommen, en gaat elk beeld naar de eigen plaats?"},
            "almost": {"en": "Right for the example. But with `{call}`, your `sheet` gives {got}, and it should give {want}. Does it work for pictures that are not square, and for any number of rows and columns?",
                       "nl": "Goed voor het voorbeeld. Maar met `{call}` geeft je `sheet` {got}, en het moet {want} zijn. Werkt je `sheet` voor niet-vierkante beelden, en voor elk aantal rijen en kolommen?"},
            "correct": {"en": "Right: 2 rows of 3 pictures make one picture of 4 by 6 pixels, every picture in its place. Your `sheet` is now in your project, as `{saved}`. In the picture it lays out the 16 pictures of the course's run; which picture would you make again, in full?",
                        "nl": "Goed: 2 rijen van 3 beelden worden één beeld van 4 bij 6 pixels, elk beeld op de eigen plaats. Je `sheet` staat nu in je project, als `{saved}`. In de afbeelding legt je `sheet` de 16 beelden van de run van de course neer; welk beeld zou je opnieuw maken, helemaal?"},
            "kept": _kept("sheet"),
        },
    ),
}

REQUIRED = ["make", "again", "computer", "sheet", "layout"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("make", _K_START, "empty", None),
    ("make", "", "empty", None),
    ("make", _K, "correct", None),
    ("make", _k("pipeline.make(prompt, negative, seed, steps)"), "correct", None),
    ("make", _k(lines=('        f.write(f"prompt: {prompt}\\nnegative: {negative}\\n")\n'
                       '        f.write(f"seed: {seed}\\nsteps: {steps}\\n")\n')), "correct", None),
    ("make", _k(lines=('        f.write(f"steps: {steps}\\n")\n'
                       '        f.write(f"seed: {seed}\\n")\n'
                       '        f.write(f"negative: {negative}\\n")\n'
                       '        f.write(f"prompt: {prompt}\\n")\n')), "correct", None),
    ("make", _K_SWAPPED, "wrong", "swapped"),
    ("make", _K_NO_NEGATIVE, "wrong", "no-negative"),
    ("make", _K_POSITIONAL, "error", "negative-type"),
    ("make", _K_NO_NEWLINE, "wrong", "one-line"),
    ("make", _K_NO_NEGATIVE_LINE, "wrong", "no-negative-line"),
    ("make", _K_NAMES, "wrong", "no-names"),
    ("make", _K_NO_SAVE, "wrong", "no-save"),
    ("make", _K_SAME_NAME, "error", "no-ending"),
    ("make", _k(opened="", lines=""), "wrong", "no-settings-file"),
    ("make", _k(lines="        f.write(seed)\n"), "error", "write-number"),
    ("make", _k(save='    save_png(pixels, f"out/{path}.png")\n'), "error", "no-file"),
    ("make", _K.replace("    return pixels\n", ""), "wrong", "no-return"),
    ("make", _K.replace("def make(pipeline, path, prompt, negative, seed, steps):", "def make(pipeline, prompt, negative, seed, steps):"),
     "error", "arguments"),
    ("make", _k(lines="        ...\n"), "wrong", "dots-left"),
    ("make", "x = 1\n", "wrong", "no-function"),
    ("again", _A_START, "empty", None),
    ("again", "", "empty", None),
    ("again", _A, "correct", None),
    ("again", _A_NEWLINE, "correct", None),
    ("again", _a(split=('            name, value = line.split(": ", 1)\n'
                        "            settings[name] = value.strip()\n")), "correct", None),
    ("again", _a(count='int((pixels != read_png(f"{path}.png")).sum())'), "correct", None),
    ("again", _A_NO_INT, "error", "no-int"),
    ("again", _a(make='pipeline.make(settings["prompt"], settings["negative"],\n'
                      '                           seed=int(settings["seed"]), steps=settings["steps"])'), "error", "no-int-steps"),
    ("again", _A_ALL_COLONS, "error", "all-colons"),
    ("again", _A_STRIP_FIRST, "error", "strip-first"),
    ("again", _A_SAME, "wrong", "same"),
    ("again", _A_SHARE, "wrong", "share"),
    ("again", _A_BOOL, "wrong", "any"),
    ("again", _a(make='pipeline.make(settings["prompt"], "",\n'
                      '                           seed=int(settings["seed"]), steps=int(settings["steps"]))'), "almost", None),
    ("again", _a(count="0"), "almost", None),
    ("again", _A.replace('    with open(f"{path}.txt") as f:', '    with open(path) as f:'), "error", "no-file"),
    ("again", _a(split=('            name, value = line.split(":", 1)\n'
                        "            settings[name + \" \"] = value.strip()\n")), "error", "no-key"),
    ("again", _A.replace("def again(pipeline, path):", "def again(path):"), "error", "arguments"),
    ("again", _a(count="..."), "wrong", "dots-left"),
    ("again", "x = 1\n", "wrong", "no-function"),
    ("sheet", _S_START, "empty", None),
    ("sheet", "", "empty", None),
    ("sheet", _S, "correct", None),
    ("sheet", _s(zeros="np.zeros((len(rows) * height, len(rows[0]) * width, channels))"), "correct", None),
    ("sheet", _s(paste="            out[r * height:r * height + height, c * width:c * width + width] = rows[r][c]\n"), "correct", None),
    ("sheet", _S_SWAPPED, "error", "no-fit"),
    ("sheet", _S_HW, "error", "no-fit"),
    ("sheet", _S_ROWS_COLS, "error", "no-fit"),
    ("sheet", _S_ONE_PIXEL, "wrong", "one-pixel"),
    ("sheet", _s(zeros="np.zeros((2 * height, 3 * width, channels), dtype=rows[0][0].dtype)"), "almost", None),
    ("sheet", _S.replace("    return out\n", ""), "wrong", "no-return"),
    ("sheet", _S.replace("def sheet(rows):", "def sheet(rows, gap):"), "error", "arguments"),
    ("sheet", _s(paste="            ...\n"), "wrong", "dots-left"),
    ("sheet", "x = 1\n", "wrong", "no-function"),
]


# ======== the demo =====================================================================================================

DEMO_TEXT = {
    "en": {
        "title": "Your picture, made by your make",
        "again_title": "Your picture, made again by your again",
        "loading": "Loading Stable Diffusion 1.5 …",
        "step": "step {k} of {n}",
        "saved": "Saved as `{png}` and `{txt}`, in {s} seconds:",
        "load": "Loading Stable Diffusion 1.5 stops with an error. Close other programs and press the button again; if it happens again, report it on GitHub.",
        "memory": "The memory of your device is full. Close other programs, and press the button again.",
        "error": "Your `{fn}` stops with an error with the real model: {why}. Does it still pass its check?",
        "no_picture": "Your `make` did not give back a picture. Does it still pass its check?",
        "no_files": "`{png}` with a `{txt}` beside it is not there yet. Make the picture first, with the button above, under this name.",
        "count": "Your `again` made the picture again from `{txt}` in {s} seconds: {n} of the {total} numbers differ from `{png}`.",
        "not_number": "Your `again` gave back `{got}`, not a number. Does it still pass its check?",
        "alt": "TAESD's rough picture after each step, and the picture your make saved.",
        "again_alt": "The picture your again made from the saved settings.",
    },
    "nl": {
        "title": "Jouw beeld, gemaakt door je make",
        "again_title": "Jouw beeld, opnieuw gemaakt door je again",
        "loading": "Stable Diffusion 1.5 laden …",
        "step": "stap {k} van {n}",
        "saved": "Bewaard als `{png}` en `{txt}`, in {s} seconden:",
        "load": "Het laden van Stable Diffusion 1.5 stopt met een fout. Sluit andere programma's en druk opnieuw op de knop; gebeurt het weer, meld het dan op GitHub.",
        "memory": "Het geheugen van je apparaat is vol. Sluit andere programma's, en druk opnieuw op de knop.",
        "error": "Je `{fn}` stopt met een fout bij het echte model: {why}. Slaagt je `{fn}` nog voor de check?",
        "no_picture": "Je `make` gaf geen beeld terug. Slaagt je `make` nog voor de check?",
        "no_files": "Er staat nog geen `{png}` met een `{txt}` ernaast. Maak eerst het beeld, met de knop hierboven, onder deze naam.",
        "count": "Je `again` maakte het beeld opnieuw uit `{txt}` in {s} seconden: {n} van de {total} getallen verschillen van `{png}`.",
        "not_number": "Je `again` gaf `{got}` terug, geen getal. Slaagt je `again` nog voor de check?",
        "alt": "Het ruwe beeld van TAESD na elke stap, en het beeld dat je make bewaarde.",
        "again_alt": "Het beeld dat je again uit de bewaarde instellingen maakte.",
    },
}

NAME = re.compile(r"[A-Za-z0-9_-]{1,40}")


def good_name(name: str) -> bool:
    """A name for a picture in work/projects/gen/pictures/: letters, digits, - and _, at most 40."""
    return bool(NAME.fullmatch(name or ""))


def picture_path(name: str) -> Path:
    """Where the demo saves a picture and its settings: work/projects/gen/pictures/<name>, without an ending."""
    folder = projects.folder() / "gen" / "pictures"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / name


def learner_function(text: str, name: str):
    """The learner's function `name` from the box of its exercise, or None."""
    run_ = check.run_code(text, dict(EXERCISES[name].names))
    fn = run_.names.get(name) if run_.error is None else None
    return fn if callable(fn) else None


def course_function(name: str):
    run_ = check.run_code(EXERCISES[name].solution, {})
    return run_.names[name]


class Heard:
    """The real pipeline, with a `make` that also tells `on_step` about every step, for the demo's rough pictures."""

    def __init__(self, pipeline, on_step):
        self.pipeline, self.on_step = pipeline, on_step

    def make(self, prompt, negative="", seed=0, steps=4, size=SIZE, guidance=2.0, on_step=None):
        return self.pipeline.make(prompt, negative, seed=seed, steps=steps, size=size, guidance=guidance,
                                  on_step=self.on_step)


def _shown_path(path: Path, ending: str) -> str:
    return projects.shown(path.with_name(path.name + ending))


def demo_make(make_fn, prompt: str, negative: str, seed: int, steps: int, name: str, show, lang: str) -> str:
    """The demo of make: `make_fn` (the learner's make, or the course's) with the real pipeline, saving to
    work/projects/gen/pictures/<name>. `show(html)` hears TAESD's rough picture after every step. The saved picture
    with its settings file, or what went wrong."""
    import time
    from everything_ai.chat import memory_full
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    show(f'<p><em>{html.escape(w["loading"])}</em></p>')
    try:
        model = imagegen.loaded()
    except Exception as e:   # noqa: BLE001
        return _note(w["memory" if memory_full(e) else "load"], _LOSS_UI)
    thumbs = []

    def heard(i, latent):
        thumbs.append(f'<img src="{imagegen.png(model.preview(latent), 64)}" alt="{html.escape(w["step"].format(k=i + 1, n=steps))}" '
                      f'width="64" height="64" style="display:block;border-radius:3px">')
        show(yours.figure(w["title"], f'<div style="display:flex;gap:6px;flex-wrap:wrap">{"".join(thumbs)}</div>',
                          alt=w["alt"]))
    path = picture_path(name)
    start = time.perf_counter()
    try:
        pixels = make_fn(Heard(model, heard), str(path), prompt, negative, int(seed), int(steps))
    except Exception as e:   # noqa: BLE001
        if memory_full(e):
            return _note(w["memory"], _LOSS_UI)
        return _note(w["error"].format(fn="make", why=f"{type(e).__name__}: {e}"), _LOSS_UI)
    took = time.perf_counter() - start
    if not isinstance(pixels, np.ndarray) or pixels.ndim != 3 or pixels.shape[2] != 3:
        return _note(w["no_picture"], _LOSS_UI)
    pixels = np.clip(pixels, 0, 255).astype(np.uint8)
    txt = path.with_name(path.name + ".txt")
    text = txt.read_text(encoding="utf-8", errors="replace") if txt.exists() else ""
    row = f'<div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px">{"".join(thumbs)}</div>' if thumbs else ""
    body = (row + _note(w["saved"].format(png=_shown_path(path, ".png"), txt=_shown_path(path, ".txt"),
                                          s=number(took, lang, 1)))
            + f'<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:flex-start;margin-top:6px">'
            f'<img src="{imagegen.png(pixels, 330)}" alt="{html.escape(prompt)}" '
            f'style="display:block;width:100%;max-width:200px;border-radius:4px">'
            f'<pre style="{_CODE};max-width:330px">{html.escape(text)}</pre></div>')
    return yours.figure(w["title"], body, alt=w["alt"])


def demo_again(again_fn, name: str, lang: str) -> str:
    """The demo of again: `again_fn` (the learner's again, or the course's) with the real pipeline, on the files of
    work/projects/gen/pictures/<name>. The picture it made and the number of numbers that differ, or what went wrong."""
    import time
    from everything_ai.chat import memory_full
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    path = picture_path(name)
    png, txt = _shown_path(path, ".png"), _shown_path(path, ".txt")
    if not path.with_name(path.name + ".png").exists() or not path.with_name(path.name + ".txt").exists():
        return _note(w["no_files"].format(png=png, txt=txt), _LOSS_UI)
    try:
        model = imagegen.loaded()
    except Exception as e:   # noqa: BLE001
        return _note(w["memory" if memory_full(e) else "load"], _LOSS_UI)
    made = {}

    class Keeping:
        def make(self, prompt, negative="", seed=0, steps=4, size=SIZE, guidance=2.0, on_step=None):
            made["pixels"] = model.make(prompt, negative, seed=seed, steps=steps, size=size, guidance=guidance)
            return made["pixels"]
    start = time.perf_counter()
    try:
        got = again_fn(Keeping(), str(path))
    except Exception as e:   # noqa: BLE001
        if memory_full(e):
            return _note(w["memory"], _LOSS_UI)
        return _note(w["error"].format(fn="again", why=f"{type(e).__name__}: {e}"), _LOSS_UI)
    took = time.perf_counter() - start
    if isinstance(got, np.generic):
        got = got.item()
    if not isinstance(got, (int, float)) or isinstance(got, bool):
        return _note(w["not_number"].format(got=html.escape(repr(got))[:80]), _LOSS_UI)
    picture = (f'<img src="{imagegen.png(made["pixels"], 330)}" alt="{html.escape(w["again_alt"])}" '
               f'style="display:block;width:100%;max-width:200px;border-radius:4px">' if "pixels" in made else "")
    return yours.figure(w["again_title"], picture + _note(w["count"].format(
        txt=txt, png=png, s=number(took, lang, 1), n=number(got, lang), total=number(NUMBERS, lang))), alt=w["again_alt"])
