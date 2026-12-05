# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-control-sketch: steering Stable Diffusion with a sketch. The course's run of Stable
Diffusion 1.5 with LCM-LoRA and TencentARC's T2I-Adapter for sketches (data/course-control-sketch.json and the
pictures in data/course-control-sketch/, made by data/tools/record_course_control_sketch.py): the lighthouse with the
course's sketch at five strengths, the sketch with two more prompts, the tower on the right, and the seconds of the
adapter and of every step. The outline of the tower in the sketch with NumPy (outline), the shapes of the adapter's
four maps (map_shapes), and adding the maps to the levels of the U-Net (steer). And the pictures: the three ways to
add a second input, a slider through the strengths, the sketch with other prompts, where the time goes, the
learner's sketch beside the course's picture, the learner's maps beside the U-Net's levels, and what the learner's
steer does at three strengths."""
import base64
import html

from everything_ai import check, imagegen, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gen-control-sketch"
LANGS = ("en", "nl")

DATA = "data/course-control-sketch.json"     # see data/README.md
FOLDER = "data/course-control-sketch"
DOWNLOADS = {"Stable Diffusion 1.5 and a T2I-Adapter": imagegen.files(adapter=True)}   # for the line under the header

PROMPT = "a lighthouse on a rocky coast, watercolor, at sunset"   # the lighthouse of gen-image-prompts, seed 0
SEED = 0
SIZE = 512                      # pixels on each side of the picture, and of the sketch
LINE = 4                        # pixels of a line of the course's sketch
HORIZON = 318                   # the first row of the horizon line
TOWER = (120, 100, 322, 160)    # top, left, bottom, right of the tower's outline
TOWER_RIGHT = (120, 352, 322, 412)
TOWER_WIDE = 60                 # pixels from the left of the tower to its right, in the demo
STRENGTHS = (0.0, 0.25, 0.5, 0.75, 1.0)
PROMPT_STRENGTHS = (0.75, 1.0)   # of the pictures of the other prompts and of the tower on the right
PROMPTS = (PROMPT, "a stone tower on a snowy hill, oil painting", "a rocket on its launch pad at night, digital art")
CHANNELS = (320, 640, 1280, 1280)   # of the four levels of the U-Net's way down, and of the adapter's maps
WIDTH = 330


def _torch():
    import torch
    return torch


def _np():
    import numpy as np
    return np


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def _strength(s: float, lang: str) -> str:
    """A strength as the lesson writes it: 0, 0.25, 0.5 (in Dutch 0,25 and 0,5)."""
    out = f"{s:g}"
    return out.replace(".", ",") if lang == "nl" else out


# ======== the recorded run =============================================================================================

def recorded() -> dict:
    """The course's run (data/course-control-sketch.json): its settings, the adapter's seconds and maps, and every
    picture with its seconds."""
    import json
    return check.kept((LESSON, "recorded"), lambda: json.loads((paths.ROOT / DATA).read_text(encoding="utf-8")))


def runs() -> dict:
    """The pictures of the course's run by name: none, strength-0 .. strength-1, prompt-1, prompt-2, right, function."""
    return {r["name"]: r for r in recorded()["runs"]}


def source(name: str) -> str:
    """A recorded picture as a data address for <img>."""
    def make():
        raw = (paths.ROOT / FOLDER / name).read_bytes()
        kind = "png" if name.endswith(".png") else "jpeg"
        return f"data:image/{kind};base64," + base64.b64encode(raw).decode("ascii")
    return check.kept((LESSON, "picture", name), make)


def strength_name(s: float) -> str:
    return f"strength-{s:g}"


def step_seconds(name: str = "strength-1") -> float:
    """The mean seconds of a step of the denoiser in a run of the course."""
    steps = runs()[name]["steps"]
    return sum(steps) / len(steps)


def step_range() -> tuple:
    """The fewest and the most seconds of a step of the denoiser over all pictures of the course's run."""
    steps = [s for r in recorded()["runs"] for s in r["steps"]]
    return min(steps), max(steps)


def millions(part: str, lang: str) -> str:
    """The parameters of "adapter", "unet" or "unet_down" in millions."""
    return number(recorded()["parameters"][part] / 1e6, lang)


# ======== HTML helpers ================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = ("font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;"
            "max-width:var(--ea-measure)")
_SMALL = "font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2);line-height:1.35"
_CODE = "font-family:var(--ea-font-code);font-size:11px;color:var(--ea-ink-2)"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code and *words* in italics."""
    import re
    return "".join(f"<code>{part}</code>" if k % 2 else re.sub(r"\*([^*]+)\*", r"<em>\1</em>", part)
                   for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _picture(src: str, alt: str, width: int, pixelated: bool = False) -> str:
    look = "image-rendering:pixelated;" if pixelated else ""
    return (f'<img src="{src}" alt="{html.escape(alt)}" width="{width}" height="{width}" '
            f'style="display:block;width:{width}px;height:{width}px;border-radius:3px;{look}">')


def _img(name: str, alt: str, width: int, pixelated: bool = False) -> str:
    return _picture(source(name), alt, width, pixelated)


def _empty(text_: str, width: int) -> str:
    """The place of a picture the course's run does not have."""
    return (f'<div style="width:{width}px;height:{width}px;border:1px dashed var(--ea-line);border-radius:3px;'
            f'display:flex;align-items:center;justify-content:center;text-align:center;padding:4px;'
            f'box-sizing:border-box;{_SMALL}">{html.escape(text_)}</div>')


def _cell(pic: str, caption: str, width: int) -> str:
    return (f'<div>{pic}<div style="{_SMALL};margin-top:3px;max-width:{width}px">{html.escape(caption)}</div></div>')


def _shape_text(shape) -> str:
    return " × ".join(str(n) for n in shape)


def sketch_source(sketch) -> str:
    """A sketch (height by width numbers, 1 on a line) as a data address for <img>: the largest number of each square
    of 4 by 4, so a line of the sketch stays a line, in white on dark."""
    np = _np()
    a = np.clip(np.nan_to_num(np.asarray(sketch, dtype=np.float32)), 0, 1)
    h, w = a.shape[0] // 4 * 4, a.shape[1] // 4 * 4
    small = a[:h, :w].reshape(h // 4, 4, w // 4, 4).max(axis=(1, 3))
    gray = (small * 255).round().astype(np.uint8)
    return imagegen.png(np.stack([gray, gray, gray], axis=-1))


# ======== the three ways to add a second input =========================================================================

WAYS_TEXT = {
    "en": {
        "title": "Three ways to add a second input",
        "controlnet": "ControlNet",
        "controlnet_lines": ["a trainable copy of the U-Net's way down: {m} million parameters",
                             "reads the sketch beside the latent",
                             "adds its outputs to the U-Net through zero convolutions",
                             "runs at every step"],
        "t2i": "T2I-Adapter",
        "t2i_lines": ["a small network of its own: {a} million parameters",
                      "turns the sketch into four maps",
                      "the U-Net adds a map to each level of its way down",
                      "runs once per picture"],
        "ip": "IP-Adapter",
        "ip_lines": ["CLIP's image encoder, and a second cross-attention beside each cross-attention",
                     "reads an example picture as part of the prompt",
                     "22 million parameters trained",
                     "the image encoder runs once, the new cross-attention at every step"],
        "note": "In all three the U-Net of Stable Diffusion stays frozen: only the new part learns.",
        "alt": "Three boxes, one for each way: ControlNet, a copy of the way down of the U-Net that runs at every step; "
               "the T2I-Adapter, a small network that runs once per picture; and IP-Adapter, a second cross-attention "
               "for an example picture.",
    },
    "nl": {
        "title": "Drie manieren om een tweede invoer toe te voegen",
        "controlnet": "ControlNet",
        "controlnet_lines": ["een trainbare kopie van de weg omlaag van de U-Net: {m} miljoen parameters",
                             "leest de schets naast de latent",
                             "telt de uitkomsten via zero convolutions op bij de U-Net",
                             "draait bij elke stap"],
        "t2i": "T2I-Adapter",
        "t2i_lines": ["een eigen klein netwerk: {a} miljoen parameters",
                      "maakt van de schets vier feature maps",
                      "de U-Net telt bij elk niveau van de weg omlaag een feature map op",
                      "draait één keer per beeld"],
        "ip": "IP-Adapter",
        "ip_lines": ["de image encoder van CLIP, en een tweede cross-attention naast elke cross-attention",
                     "leest een voorbeeldbeeld als deel van de prompt",
                     "22 miljoen getrainde parameters",
                     "de image encoder draait één keer, de nieuwe cross-attention bij elke stap"],
        "note": "In alle drie blijft de U-Net van Stable Diffusion bevroren: alleen het nieuwe deel leert.",
        "alt": "Drie vakken, één per manier: ControlNet, een kopie van de weg omlaag van de U-Net, draait bij elke stap; "
               "de T2I-Adapter, een klein netwerk, draait één keer per beeld; en IP-Adapter voegt een tweede "
               "cross-attention toe voor een voorbeeldbeeld.",
    },
}


def _box(name: str, lines: list) -> str:
    rest = "".join(f'<div style="{_SMALL}">{html.escape(x)}</div>' for x in lines)
    return (f'<div style="border:1.5px solid var(--ea-ink);border-radius:6px;padding:6px 10px;background:var(--ea-page);'
            f'margin-bottom:8px"><div style="font-family:var(--ea-font-ui);font-size:13px;font-weight:600;'
            f'color:var(--ea-ink)">{html.escape(name)}</div>{rest}</div>')


def ways_html(lang: str) -> str:
    """ControlNet, the T2I-Adapter and IP-Adapter, each with what it is, what it reads and how often it runs."""
    lang = _lang(lang)
    w = WAYS_TEXT[lang]
    m, a = millions("unet_down", lang), millions("adapter", lang)
    body = (_box(w["controlnet"], [x.format(m=m) for x in w["controlnet_lines"]])
            + _box(w["t2i"], [x.format(a=a) for x in w["t2i_lines"]])
            + _box(w["ip"], w["ip_lines"]))
    return yours.figure(w["title"], f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px">'
                                    f'{body}</div>' + _note(w["note"]), alt=w["alt"])


# ======== the slider through the strengths =============================================================================

EXPLORE_TEXT = {
    "en": {
        "sketch": "the sketch, 512 × 512",
        "picture": "strength {s}",
        "alt": "Left, the course's sketch: a horizon and the outline of a tower on the left. Right, the picture at this "
               "strength. {said}",
        "said": {
            0.0: "Strength 0: the maps are multiplied by 0, so the U-Net gets nothing from the sketch. The picture is the lighthouse without a sketch, the same pixels as in *Inside Stable Diffusion*.",
            0.25: "Strength 0.25: almost the same picture. The horizon has moved down a little, and the lighthouse still stands on the cliff at the top left.",
            0.5: "Strength 0.5: the horizon lies on the line of the sketch, and a second, smaller tower stands in the outline, beside the lighthouse on the cliff.",
            0.75: "Strength 0.75: the lighthouse itself stands in the outline, on the horizon of the sketch, with a smaller cliff behind it.",
            1.0: "Strength 1, the default of Diffusers: the lighthouse fills the outline, the cliff is gone, and the colors glare more.",
        },
    },
    "nl": {
        "sketch": "de schets, 512 × 512",
        "picture": "sterkte {s}",
        "alt": "Links de schets van de course: een horizon en de omtrek van een toren links. Rechts het beeld bij deze "
               "sterkte. {said}",
        "said": {
            0.0: "Sterkte 0: de feature maps gaan keer 0, en de U-Net krijgt niets van de schets. Het beeld is de vuurtoren zonder schets, met dezelfde pixels als in *Binnen in Stable Diffusion*.",
            0.25: "Sterkte 0,25: bijna hetzelfde beeld. De horizon ligt iets lager, en de vuurtoren staat nog op de klif linksboven.",
            0.5: "Sterkte 0,5: de horizon ligt op de lijn van de schets, en in de omtrek staat een tweede, kleinere toren naast de vuurtoren op de klif.",
            0.75: "Sterkte 0,75: de vuurtoren zelf staat in de omtrek, op de horizon van de schets, met een kleinere klif erachter.",
            1.0: "Sterkte 1, de standaard van Diffusers: de vuurtoren vult de omtrek, de klif is weg, en de kleuren zijn feller.",
        },
    },
}


def explore_frame(s: float, lang: str) -> tuple[str, str]:
    """A stop of the slider: the course's sketch beside the picture at strength s."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    s = min(STRENGTHS, key=lambda x: abs(x - float(s)))
    said = w["said"][s]
    cap = w["picture"].format(s=_strength(s, lang))
    body = (f'<div role="img" aria-label="{html.escape(w["alt"].format(said=said.replace("*", "")))}" '
            f'style="display:flex;gap:12px;flex-wrap:wrap;max-width:{WIDTH}px">'
            + _cell(_img("sketch.png", w["sketch"], 150, pixelated=True), w["sketch"], 150)
            + _cell(_img(f"{strength_name(s)}.jpg", cap, 150), cap, 150) + '</div>')
    return body, said


# ======== one sketch, other prompts ====================================================================================

PROMPTS_TEXT = {
    "en": {
        "title": "One sketch, three prompts, and the tower moved",
        "row": "strength {s}",
        "labels": ["lighthouse", "stone tower", "rocket", "tower on the right"],
        "alt": "Two rows of four pictures, at strength 0.75 and at strength 1. In each row three pictures with the "
               "course's sketch and three prompts, a lighthouse, a stone tower on a snowy hill and a rocket on its launch "
               "pad, and a fourth with the tower on the right. At 0.75 the outline becomes a lighthouse, a tower of "
               "bricks and a rocket; at 1 the stone tower and the rocket are dark blocks.",
        "note": "Seed 0. The prompts: *{p0}*, *{p1}* and *{p2}*; the fourth picture of a row has the first prompt with "
                "the sketch of the tower on the right.",
    },
    "nl": {
        "title": "Eén schets, drie prompts, en de toren verplaatst",
        "row": "sterkte {s}",
        "labels": ["vuurtoren", "stenen toren", "raket", "toren rechts"],
        "alt": "Twee rijen van vier beelden, bij sterkte 0,75 en bij sterkte 1. In elke rij drie beelden met de schets "
               "van de course en drie prompts, een vuurtoren, een stenen toren op een besneeuwde heuvel en een raket op "
               "het lanceerplatform, en een vierde met de toren rechts. Bij 0,75 wordt de omtrek een vuurtoren, een "
               "toren van baksteen en een raket; bij 1 zijn de stenen toren en de raket donkere blokken.",
        "note": "Seed 0. De prompts: *{p0}*, *{p1}* en *{p2}*; het vierde beeld van een rij heeft de eerste prompt met "
                "de schets van de toren rechts.",
    },
}


def prompts_html(lang: str) -> str:
    """The course's sketch with the three prompts, and the lighthouse with the tower on the right, at each strength of
    PROMPT_STRENGTHS: one row per strength."""
    lang = _lang(lang)
    w = PROMPTS_TEXT[lang]
    rows = []
    for s in PROMPT_STRENGTHS:
        names = [strength_name(s), f"prompt-1-{s:g}", f"prompt-2-{s:g}", f"right-{s:g}"]
        caps = w["labels"]
        cells = [_cell(_img(f"{n}.jpg", c, 76), c, 76) for n, c in zip(names, caps)]
        rows.append(f'<div style="{_SMALL};margin:4px 0 2px">{html.escape(w["row"].format(s=_strength(s, lang)))}</div>'
                    f'<div style="display:flex;gap:8px">{"".join(cells)}</div>')
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px">{"".join(rows)}</div>'
            + _note(w["note"].format(p0=PROMPTS[0], p1=PROMPTS[1], p2=PROMPTS[2])))
    return yours.figure(w["title"], body, alt=w["alt"])


# ======== where the time goes ==========================================================================================

TIMES_TEXT = {
    "en": {
        "title": "Where the time goes with a sketch",
        "adapter": "T2I-Adapter, once",
        "step": "denoiser, step {k}",
        "unit": "{s} s",
        "note": "The course's run at strength 1, on a processor with four cores. Loading the adapter took {l} seconds "
                "the first time. In the run's {n} pictures every step of the denoiser took between {lo} and {hi} "
                "seconds, with a sketch or without: adding four maps costs next to nothing beside the U-Net.",
        "alt": "Bars of seconds: the T2I-Adapter {t} s, once; each of the four steps of the denoiser about {a} s.",
    },
    "nl": {
        "title": "Waar de tijd heen gaat met een schets",
        "adapter": "T2I-Adapter, één keer",
        "step": "denoiser, stap {k}",
        "unit": "{s} s",
        "note": "De run van de course bij sterkte 1, op een processor met vier kernen. Het laden van de adapter kostte "
                "de eerste keer {l} seconden. In de {n} beelden van de run kostte elke stap van de denoiser tussen {lo} "
                "en {hi} seconden, met of zonder schets: vier feature maps optellen kost bijna niets naast de U-Net.",
        "alt": "Balken van seconden: de T2I-Adapter {t} s, één keer; elk van de vier stappen van de denoiser ongeveer {a} s.",
    },
}


def times_html(lang: str) -> str:
    """The seconds of the adapter and of each step of the denoiser in the course's run at strength 1, as bars."""
    lang = _lang(lang)
    w = TIMES_TEXT[lang]
    r = recorded()
    rows = [(w["adapter"], r["adapter_seconds"])]
    rows += [(w["step"].format(k=k + 1), s) for k, s in enumerate(runs()["strength-1"]["steps"])]
    top = max(s for _, s in rows)
    out = []
    for label, s in rows:
        width = max(2, round(140 * s / top))
        out.append(f'<div style="display:flex;align-items:center;gap:6px;margin:2px 0">'
                   f'<span style="{_SMALL};width:120px;flex:none">{html.escape(label)}</span>'
                   f'<span style="display:inline-block;height:12px;width:{width}px;background:var(--ea-ink-2);'
                   f'border-radius:2px"></span>'
                   f'<span style="{_SMALL}">{w["unit"].format(s=number(s, lang, 2 if s < 1 else 1))}</span></div>')
    lo, hi = step_range()
    alt = w["alt"].format(t=number(r["adapter_seconds"], lang, 2), a=number(step_seconds("strength-1"), lang, 1))
    body = (f'<div role="img" aria-label="{html.escape(alt)}" style="max-width:{WIDTH}px">{"".join(out)}</div>'
            + _note(w["note"].format(l=number(r["adapter_load_seconds"], lang, 1), n=len(runs()),
                                     lo=number(lo, lang, 1), hi=number(hi, lang, 1))))
    return yours.figure(w["title"], body, alt=alt)


# ======== the course's answers ========================================================================================

def outline(sketch, top, left, bottom, right, width):
    sketch[top:top + width, left:right] = 1.0          # the top edge
    sketch[bottom - width:bottom, left:right] = 1.0    # the bottom edge
    sketch[top:bottom, left:left + width] = 1.0        # the left edge
    sketch[top:bottom, right - width:right] = 1.0      # the right edge
    return sketch


def map_shapes(size):
    side = size // 8
    shapes = []
    for c in CHANNELS:
        shapes.append((1, c, side, side))
        side = side // 2
    return shapes


def steer(features, maps, strength):
    steered = []
    for feature, map_ in zip(features, maps):
        steered.append(feature + strength * map_)
    return steered


def horizon_sketch():
    """A dark sketch of SIZE by SIZE with the horizon line of the course: LINE rows of 1 from HORIZON."""
    np = _np()
    sketch = np.zeros((SIZE, SIZE), dtype=np.float32)
    sketch[HORIZON:HORIZON + LINE, :] = 1.0
    return sketch


def course_sketch(tower=TOWER, draw=outline):
    """The course's sketch: the horizon, and the outline of a tower drawn with `draw` (the course's outline, or the
    learner's)."""
    return draw(horizon_sketch(), *tower, LINE)


class _Value:
    """A value of the check that names itself in a call, as `C.BLANK`, and is made new for every call."""

    def __init__(self, name: str, make):
        self.name, self.make = name, make

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.make()


def _zeros(rows: int, cols: int):
    return _np().zeros((rows, cols))


BLANK = _Value("C.BLANK", lambda: _zeros(10, 12))           # a dark sketch of 10 rows of 12 numbers
TALL = _Value("C.TALL", lambda: _zeros(20, 8))
HORIZON_SKETCH = _Value("C.HORIZON", horizon_sketch)        # the course's sketch with only its horizon


def _t(*xs):
    return _torch().tensor(xs)


def _random(shape, seed: int):
    torch = _torch()
    return torch.randn(shape, generator=torch.Generator().manual_seed(seed))


FEATURES = _Value("C.FEATURES", lambda: [_t(1.0, 2.0), _t(3.0, 4.0, 5.0)])     # two levels of a small U-Net
MAPS = _Value("C.MAPS", lambda: [_t(0.4, -0.2), _t(1.0, 0.0, -1.0)])
_FOUR = [(3, 4), (4, 2), (5, 2), (5, 1)]   # channels and side of the four levels of a tiny U-Net
FEATURES_4 = _Value("C.FEATURES_4", lambda: [_random((2, c, s, s), 10 + k) for k, (c, s) in enumerate(_FOUR)])
MAPS_4 = _Value("C.MAPS_4", lambda: [_random((1, c, s, s), 20 + k) for k, (c, s) in enumerate(_FOUR)])


# ======== under the checks: what the learner's functions give ========================================================

PICTURE_SECONDS = 3   # what the learner's function gets for a picture

YOURS_TEXT = {
    "en": {
        "outline": {"title": "Your sketch",
                    "intro": "The course's horizon, with the tower your `outline` draws with the numbers of the course: `outline(sketch, 120, 100, 322, 160, 4)`. Beside it, the picture the course's run made of the course's sketch.",
                    "sketch": "your sketch, 512 × 512", "picture": "the course's run, strength 1",
                    "no_picture": "the course's run has no picture of this sketch",
                    "ok": "Your sketch is the course's sketch, number for number: {n} numbers are 1. Through the T2I-Adapter it gave this lighthouse.",
                    "off": "Your sketch differs from the course's at {d} of its {n} numbers, so the course's run has no picture of it. Compare your edges with the outline in the exercise.",
                    "none": "Here you see the sketch your `outline` draws, once it gives back a sketch of 512 by 512 without an error.",
                    "alt": "Left, the sketch your outline draws; right, the picture of the course's run if the sketch is the course's."},
        "maps": {"title": "Your maps beside the U-Net",
                 "intro": "The four levels of the U-Net's way down for a picture of 512 by 512, each with the shape of its features, and the map your `map_shapes(512)` gives for that level. The U-Net can add a map only where the two shapes are the same.",
                 "level": "level {k}", "unet": "U-Net {shape}", "yours": "your map {shape}", "missing": "no map",
                 "ok": "Every map has the shape of its level, so the U-Net can add all four.",
                 "off": "Your map for level {k} has the shape {shape}, and the U-Net has {want} there: adding the two stops with an error.",
                 "count": "Your `map_shapes(512)` gives {n} shapes, and the U-Net has 4 levels.",
                 "none": "Here you see your maps beside the levels of the U-Net, once your `map_shapes(512)` gives back a list of shapes without an error.",
                 "alt": "Four rows, one for each level of the U-Net's way down: a square as large as the level, its shape, and the shape of your map."},
        "steer": {"title": "What your steer does to the picture",
                  "intro": "Your `steer` at the strengths 0, 0.5 and 1, on one number of a level and one number of a map, and the picture of the course's run that fits what it adds.",
                  "cell": "strength {s}: adds {k} × the map", "lost": "strength {s}: the U-Net's 1 becomes {f}",
                  "no_picture": "no picture in the course's run",
                  "ok": "Your steer keeps the U-Net's own numbers and adds the map times the strength: at 0 the sketch does nothing, at 1 it steers with the whole map.",
                  "off_lost": "Your `steer` changes the U-Net's own numbers: with a map of 0, a 1 of the U-Net becomes {f} at strength {s}. The map should come on top, with the U-Net's numbers kept.",
                  "off_add": "At strength {s} your `steer` adds {k} times the map. It should add the map times the strength.",
                  "levels": "Your `steer` gives back {n} of the 2 levels it gets: the U-Net needs a steered feature for every level. Does `return steered` stand after the loop?",
                  "none": "Here you see what your `steer` does at three strengths, once it gives back a list of tensors without an error.",
                  "alt": "Three pictures of the course's run, or empty places, for what your steer adds at the strengths 0, 0.5 and 1."},
    },
    "nl": {
        "outline": {"title": "Jouw schets",
                    "intro": "De horizon van de course, met de toren uit je `outline` met de getallen van de course: `outline(sketch, 120, 100, 322, 160, 4)`. Ernaast het beeld uit de run van de course bij de schets van de course.",
                    "sketch": "je schets, 512 × 512", "picture": "de run van de course, sterkte 1",
                    "no_picture": "de run van de course heeft geen beeld van deze schets",
                    "ok": "Je schets is de schets van de course, getal voor getal: {n} getallen zijn 1. Via de T2I-Adapter gaf deze schets de vuurtoren.",
                    "off": "Je schets verschilt van de schets van de course op {d} van de {n} getallen, en de run van de course heeft geen beeld van je schets. Vergelijk je randen met de omtrek in de oefening.",
                    "none": "Hier zie je de schets uit je `outline`, zodra je functie zonder fout een schets van 512 bij 512 teruggeeft.",
                    "alt": "Links de schets uit je outline; rechts het beeld uit de run van de course als de schets gelijk is aan de schets van de course."},
        "maps": {"title": "Jouw feature maps naast de U-Net",
                 "intro": "De vier niveaus van de weg omlaag van de U-Net voor een beeld van 512 bij 512, elk met de vorm van de features op dat niveau, en de feature map uit je `map_shapes(512)` voor dat niveau. De U-Net kan een feature map slechts optellen waar de twee vormen gelijk zijn.",
                 "level": "niveau {k}", "unet": "U-Net {shape}", "yours": "je feature map {shape}", "missing": "geen feature map",
                 "ok": "Elke feature map heeft de vorm van het niveau, en de U-Net kan alle vier optellen.",
                 "off": "Je feature map voor niveau {k} heeft de vorm {shape}, en de U-Net heeft daar {want}: optellen stopt met een fout.",
                 "count": "Je `map_shapes(512)` geeft {n} vormen, en de U-Net heeft 4 niveaus.",
                 "none": "Hier zie je je feature maps naast de niveaus van de U-Net, zodra je `map_shapes(512)` zonder fout een lijst met vormen teruggeeft.",
                 "alt": "Vier rijen, één per niveau van de weg omlaag van de U-Net: een vierkant zo groot als het niveau, de vorm van het niveau, en de vorm van jouw feature map."},
        "steer": {"title": "Wat je steer met het beeld doet",
                  "intro": "Je `steer` bij de sterktes 0, 0,5 en 1, op één getal van een niveau en één getal van een feature map, met het beeld uit de run van de course dat past bij wat je functie optelt.",
                  "cell": "sterkte {s}: telt {k} × de feature map op", "lost": "sterkte {s}: de 1 van de U-Net wordt {f}",
                  "no_picture": "geen beeld in de run van de course",
                  "ok": "Je steer houdt de eigen getallen van de U-Net en telt de feature map keer de sterkte erbij op: bij 0 doet de schets niets, bij 1 stuurt de hele feature map.",
                  "off_lost": "Je `steer` verandert de eigen getallen van de U-Net: met een feature map van 0 wordt een 1 van de U-Net bij sterkte {s} een {f}. De feature map hoort erbovenop te komen, en de getallen van de U-Net horen te blijven.",
                  "off_add": "Bij sterkte {s} telt je `steer` {k} keer de feature map op. De functie hoort de feature map keer de sterkte op te tellen.",
                  "levels": "Je `steer` geeft {n} van de 2 meegegeven niveaus terug: de U-Net heeft voor elk niveau een gestuurde feature nodig. Staat `return steered` na de loop?",
                  "none": "Hier zie je wat je `steer` bij drie sterktes doet, zodra je functie zonder fout een lijst met tensors teruggeeft.",
                  "alt": "Drie beelden uit de run van de course, of lege plekken, voor wat je steer optelt bij de sterktes 0, 0,5 en 1."},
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
    import copy
    import io
    import warnings
    try:
        with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return check.with_time_limit(lambda: fn(*(copy.deepcopy(a) for a in args)), PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return None


def _figure(w: dict, body: str, said: str, bad: bool) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + body + _note(said, _LOSS_UI if bad else _UI), alt=w["title"])


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def outline_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["outline"]
    np = _np()
    fn = _fn(seen)
    got = _call(fn, HORIZON_SKETCH, *TOWER, LINE) if fn is not None else None
    if not isinstance(got, np.ndarray) or got.shape != (SIZE, SIZE):
        return _none(w)
    want = course_sketch()
    try:
        d = int(np.count_nonzero(got != want))
    except (TypeError, ValueError):
        return _none(w)
    mine = _cell(_picture(sketch_source(got), w["sketch"], 150, pixelated=True), w["sketch"], 150)
    if d == 0:
        theirs = _cell(_img("strength-1.jpg", w["picture"], 150), w["picture"], 150)
        said = w["ok"].format(n=number(int(want.sum()), lang))
    else:
        theirs = _cell(_empty(w["no_picture"], 150), w["picture"], 150)
        said = w["off"].format(d=number(d, lang), n=number(SIZE * SIZE, lang))
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="display:flex;gap:12px;flex-wrap:wrap;'
            f'max-width:{WIDTH}px">{mine}{theirs}</div>')
    return _figure(w, body, said, d != 0)


def as_shape(v):
    """v as a tuple of whole numbers, as `torch.randn` takes a shape, or None."""
    torch = _torch()
    if isinstance(v, torch.Size):
        v = tuple(v)
    if isinstance(v, (tuple, list)) and v and all(isinstance(n, int) and not isinstance(n, bool) for n in v):
        return tuple(v)
    return None


def _shape_said(v) -> str:
    shape = as_shape(v)
    if shape is not None:
        return _shape_text(shape)
    text_ = repr(v)
    return text_ if len(text_) <= 28 else text_[:27] + "…"


def same_shapes(got, want) -> bool:
    return (isinstance(got, (list, tuple)) and len(got) == len(want)
            and all(as_shape(a) is not None and as_shape(a) == tuple(b) for a, b in zip(got, want)))


def maps_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["maps"]
    fn = _fn(seen)
    got = _call(fn, SIZE) if fn is not None else None
    if not isinstance(got, (list, tuple)) or not got:
        return _none(w)
    want = map_shapes(SIZE)
    rows, said, y = [], None, 4
    for k, shape in enumerate(want):
        side = max(6, round(shape[-1] * 0.75))
        mine = got[k] if k < len(got) else None
        bad = mine is None or as_shape(mine) != shape
        if bad and said is None:
            said = (w["count"].format(n=len(got)) if mine is None
                    else w["off"].format(k=k + 1, shape=_shape_said(mine), want=_shape_text(shape)))
        rows.append(f'<rect x="4" y="{y}" width="{side}" height="{side}" fill="var(--ea-page)" stroke="var(--ea-ink)" '
                    f'stroke-width="1"/>'
                    f'<text x="62" y="{y + 11}" font-size="11" font-family="var(--ea-font-ui)" fill="var(--ea-ink)">'
                    f'{html.escape(w["level"].format(k=k + 1) + " · " + w["unet"].format(shape=_shape_text(shape)))}</text>'
                    f'<text x="62" y="{y + 26}" font-size="11" font-family="var(--ea-font-ui)" '
                    f'fill="{"var(--ea-loss-text)" if bad else "var(--ea-ink-2)"}">'
                    f'{html.escape(w["missing"] if mine is None else w["yours"].format(shape=_shape_said(mine)))}</text>')
        y += max(side, 30) + 8
    if said is None and len(got) != len(want):
        said = w["count"].format(n=len(got))
    svg = (f'<svg viewBox="0 0 {WIDTH} {y}" width="{WIDTH}" role="img" aria-label="{html.escape(w["alt"])}" '
           f'style="max-width:100%">{"".join(rows)}</svg>')
    return _figure(w, svg, said or w["ok"], said is not None)


def _first_number(v):
    """The first number of the first tensor in a list the learner's steer gave, or None."""
    torch = _torch()
    try:
        x = v[0] if isinstance(v, (list, tuple)) else v
        out = float(x.flatten()[0]) if isinstance(x, torch.Tensor) else float(x)
    except (TypeError, ValueError, IndexError, RuntimeError):
        return None
    import math
    return out if math.isfinite(out) else None


def _plain_number(x: float, lang: str) -> str:
    out = f"{round(x, 3):g}"
    return out.replace(".", ",") if lang == "nl" else out


def steer_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["steer"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    cells, said = [], None
    for s in (0.0, 0.5, 1.0):
        kept = _first_number(_call(fn, [_t(1.0)], [_t(0.0)], s))
        added = _first_number(_call(fn, [_t(0.0)], [_t(1.0)], s))
        if kept is None or added is None:
            return _none(w)
        if abs(kept - 1) > 1e-5:
            cap = w["lost"].format(s=_strength(s, lang), f=_plain_number(kept, lang))
            cells.append(_cell(_empty(w["no_picture"], 96), cap, 96))
            said = said or w["off_lost"].format(s=_strength(s, lang), f=_plain_number(kept, lang))
            continue
        match = next((r for r in STRENGTHS if abs(r - added) < 1e-5), None)
        cap = w["cell"].format(s=_strength(s, lang), k=_plain_number(added, lang))
        pic = _img(f"{strength_name(match)}.jpg", cap, 96) if match is not None else _empty(w["no_picture"], 96)
        cells.append(_cell(pic, cap, 96))
        if abs(added - s) > 1e-5:
            said = said or w["off_add"].format(s=_strength(s, lang), k=_plain_number(added, lang))
    both = _call(fn, [_t(1.0), _t(1.0)], [_t(0.0), _t(1.0)], 0.5)
    if isinstance(both, (list, tuple)) and len(both) != 2:
        said = said or w["levels"].format(n=len(both))
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="display:flex;gap:10px;max-width:{WIDTH}px">'
            f'{"".join(cells)}</div>')
    return _figure(w, body, said or w["ok"], said is not None)


# ======== what the check shows and compares ===========================================================================

def same_sketch(got, want) -> bool:
    np = _np()
    return isinstance(got, np.ndarray) and got.shape == want.shape and bool(np.array_equal(got, want))


def _show_sketch(v):
    """A sketch by its size and where it is not 0, anything else as Python shows it."""
    np = _np()
    if isinstance(v, np.ndarray) and v.ndim == 2:
        h, w = v.shape
        ones = np.argwhere(v != 0)
        if len(ones) == 0:
            return {"en": f"a dark array of {h} by {w}, without a single line",
                    "nl": f"een donkere array van {h} bij {w}, zonder één lijn"}
        (r0, c0), (r1, c1) = ones.min(axis=0), ones.max(axis=0)
        n = len(ones)
        return {"en": f"an array of {h} by {w} in which {number(n, 'en')} numbers are not 0, in rows {r0} to {r1} and "
                      f"columns {c0} to {c1}",
                "nl": f"een array van {h} bij {w} waarin {number(n, 'nl')} getallen niet 0 zijn, in de rijen {r0} tot en "
                      f"met {r1} en de kolommen {c0} tot en met {c1}"}
    out = check._as_value(v)
    return out if out.startswith("`") else f"`{out}`"


def same_tensors(got, want) -> bool:
    torch = _torch()
    if not isinstance(got, (list, tuple)) or len(got) != len(want):
        return False
    for a, b in zip(got, want):
        if not isinstance(a, torch.Tensor) or tuple(a.shape) != tuple(b.shape):
            return False
        if not torch.allclose(a.float(), b.float(), atol=1e-5):
            return False
    return True


def _show_tensors(v):
    """A list of small tensors with their numbers, of larger ones by their shapes."""
    torch = _torch()
    if isinstance(v, (list, tuple)) and v and all(isinstance(x, torch.Tensor) for x in v):
        if all(x.numel() <= 4 for x in v):
            inner = ", ".join("tensor([" + ", ".join(repr(round(float(n), 4)) for n in x.flatten()) + "])" for x in v)
            return f"`[{inner}]`"
        shapes = "; ".join(_shape_text(x.shape) for x in v)
        return {"en": f"a list of {len(v)} tensors, of the shapes {shapes}",
                "nl": f"een lijst van {len(v)} tensors, met de vormen {shapes}"}
    if isinstance(v, torch.Tensor):
        return {"en": f"a tensor of the shape {_shape_text(v.shape)}", "nl": f"een tensor met de vorm {_shape_text(v.shape)}"}
    out = check._as_value(v)
    return out if out.startswith("`") else f"`{out}`"


def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


def _floats(got, text_) -> bool:
    return isinstance(got, (list, tuple)) and any(
        isinstance(s, (tuple, list)) and any(isinstance(n, float) for n in s) for s in got)


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Can you replace it with your own code?",
                nl="Er staat nog een `...` in je code. Kun je de `...` vervangen door je eigen code?")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: outline
_O_HEAD = "def outline(sketch, top, left, bottom, right, width):\n"
_O_TOP = "    sketch[top:top + width, left:right] = 1.0"


def _o(bottom: str, left: str, right: str, head: str = _O_HEAD, first: str = "") -> str:
    return (head + first + f"{_O_TOP}   # the top edge\n" + f"    sketch[{bottom}] = 1.0   # the bottom edge\n"
            + f"    sketch[{left}] = 1.0   # the left edge\n" + f"    sketch[{right}] = 1.0   # the right edge\n"
            + "    return sketch\n")


_O_BOTTOM, _O_LEFT, _O_RIGHT = "bottom - width:bottom, left:right", "top:bottom, left:left + width", "top:bottom, right - width:right"
_O_START = _o("...", "...", "...")
_O = _o(_O_BOTTOM, _O_LEFT, _O_RIGHT)
_O_FILLED = _o("top:bottom, left:right", "top:bottom, left:right", "top:bottom, left:right")
_O_OUTSIDE = _o("bottom:bottom + width, left:right", _O_LEFT, "top:bottom, right:right + width")
_O_ACROSS = _o(_O_BOTTOM, "left:left + width, top:bottom", "right - width:right, top:bottom")
_O_THIN = _o("bottom - 1:bottom, left:right", "top:bottom, left:left + 1", "top:bottom, right - 1:right")
_O_NEW = _o(_O_BOTTOM, _O_LEFT, _O_RIGHT, head="import numpy as np\n\n\n" + _O_HEAD,
            first="    sketch = np.zeros(sketch.shape)\n")

# exercise 2: map_shapes
_M_HEAD = ("def map_shapes(size):\n"
           "    channels = [320, 640, 1280, 1280]   # of the four levels of the U-Net's way down\n"
           "    side = size // 8                     # the side of the latent\n"
           "    shapes = []\n"
           "    for c in channels:\n")


def _m(add: str, halve: str, swap: bool = False, back: str = "    return shapes\n") -> str:
    lines = [f"        shapes.append({add})\n", f"        side = {halve}\n"]
    return _M_HEAD + "".join(reversed(lines) if swap else lines) + back


_M_START = _m("...", "...")
_M = _m("(1, c, side, side)", "side // 2")
_M_SAME = _m("(1, c, side, side)", "side")
_M_FIRST = _m("(1, c, side, side)", "side // 2", swap=True)
_M_NO_BATCH = _m("(c, side, side)", "side // 2")
_M_LAST = _m("(1, side, side, c)", "side // 2")
_M_FLOATS = _m("(1, c, side, side)", "side / 2")
_M_IN_LOOP = _m("(1, c, side, side)", "side // 2", back="        return shapes\n")

# exercise 3: steer
_S_HEAD = ("def steer(features, maps, strength):\n"
           "    steered = []\n"
           "    for feature, map_ in zip(features, maps):\n")


def _s(add: str, back: str = "    return steered\n") -> str:
    return _S_HEAD + f"        steered.append({add})\n" + back


_S_START = _s("...")
_S = _s("feature + strength * map_")
_S_WHOLE = _s("feature + map_")
_S_ONLY = _s("strength * map_")
_S_ALL = _s("strength * (feature + map_)")
_S_TIMES = _s("feature * strength * map_")
_S_IN_LOOP = _s("feature + strength * map_", back="        return steered\n")


EXERCISES = {
    "outline": FunctionBox(
        name="outline",
        function="outline",
        start=_O_START,
        solution=_O,
        visible=[(BLANK, 2, 3, 8, 10, 1)],
        hidden=[(HORIZON_SKETCH, *TOWER, LINE), (BLANK, 0, 0, 10, 12, 2), (TALL, 3, 1, 18, 7, 2),
                (HORIZON_SKETCH, 40, 300, 322, 420, 8)],
        compare=same_sketch,
        show=_show_sketch,
        first=[_DOTS],
        picture=outline_picture,
        mistakes=[
            Mistake("filled", wrong=_O_FILLED,
                    en="`{call}` gives {got}, and it should give {want}: your box is filled, a white block instead of an "
                       "outline. The adapter learned from lines, and a block steers it in a different way. Each edge is "
                       "a strip of `width` rows or columns, not the whole box.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vak is gevuld, een wit blok in plaats van een "
                       "omtrek. De adapter leerde van lijnen, en een blok stuurt anders. Een rand is telkens een strook "
                       "van `width` rijen of kolommen en niet het hele vak."),
            Mistake("outside", wrong=_O_OUTSIDE,
                    en="`{call}` gives {got}, and it should give {want}: your bottom and right edges lie just outside the "
                       "box. A slice stops one place before the number after its colon, so the last `width` rows of the "
                       "box run from `bottom - width` up to `bottom`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je onderste en rechter rand liggen net buiten het "
                       "vak. Een slice stopt één plaats eerder dan het getal na de dubbele punt: de laatste `width` rijen "
                       "van het vak lopen van `bottom - width` tot `bottom`."),
            Mistake("across", wrong=_O_ACROSS,
                    en="`{call}` gives {got}, and it should give {want}: your left and right edges lie across instead of "
                       "up and down. The first index of `sketch` picks the rows, the second the columns.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je linker en rechter rand liggen dwars in plaats "
                       "van rechtop. De eerste index van `sketch` kiest de rijen en de tweede de kolommen."),
            Mistake("thin", wrong=_O_THIN,
                    state="almost",
                    en="Right for the small sketch, where `width` is 1. But `{call}` gives {got}, and it should give "
                       "{want}: your bottom, left and right edges are 1 pixel thick, whatever the `width`. Each edge "
                       "should be `width` rows or columns thick, as the top edge is.",
                    nl="Goed voor de kleine schets, waar `width` 1 is. Maar `{call}` geeft {got}, en het moet {want} "
                       "zijn: je onderste, linker en rechter rand zijn 1 pixel dik, wat `width` ook is. Net als de "
                       "bovenste rand hoort elke rand `width` rijen of kolommen dik te zijn."),
            Mistake("new-array", wrong=_O_NEW,
                    state="almost",
                    en="Right for the dark sketch. But `{call}` gives {got}, and it should give {want}: the horizon that "
                       "was already in the sketch is gone. Your function makes a new array; draw in the `sketch` it gets.",
                    nl="Goed voor de donkere schets. Maar `{call}` geeft {got}, en het moet {want} zijn: de horizon in "
                       "de schets is weg. Je functie maakt een nieuwe array; teken in de meegegeven `sketch`."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...` with the slices of the other three edges: the bottom edge, the left edge and the right edge, each `width` thick.",
                      "nl": "Vervang de drie `...` door de slices van de andere drie randen: de onderste, de linker en de rechter rand, elk `width` dik."},
            "arguments": {"en": "The check calls `{call}`, with a sketch, four edges and a width, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(sketch, top, left, bottom, right, width)`?",
                          "nl": "De check roept `{call}` aan, met een schets, vier randen en een dikte, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(sketch, top, left, bottom, right, width)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is each edge a strip of `width`: the top rows from `top`, the bottom rows up to `bottom`, the left columns from `left` and the right columns up to `right`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is elke rand een strook van `width`: de bovenste rijen vanaf `top`, de onderste rijen tot `bottom`, de linker kolommen vanaf `left` en de rechter kolommen tot `right`?"},
            "almost": {"en": "Right for the small sketch. But `{call}` gives {got}, and it should give {want}. Does your function use the `width` it gets, and draw in the `sketch` it gets?",
                       "nl": "Goed voor de kleine schets. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `width`, en tekent je functie in de meegegeven `sketch`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return sketch`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return sketch`?"},
            "correct": {"en": "Right in all {n} cases. With the course's numbers your outline draws a tower of 60 by 202 pixels that stands on the horizon. In the picture: your sketch beside what the course's run made of it.",
                        "nl": "Goed in alle {n} gevallen. Met de getallen van de course tekent je outline een toren van 60 bij 202 pixels op de horizon. In de afbeelding: je schets naast het beeld uit de run van de course."},
        },
    ),
    "maps": FunctionBox(
        name="maps",
        function="map_shapes",
        start=_M_START,
        solution=_M,
        visible=[(512,)],
        hidden=[(768,), (256,), (1024,), (640,), (384,)],
        compare=same_shapes,
        first=[_DOTS],
        picture=maps_picture,
        mistakes=[
            Mistake("same-side", wrong=_M_SAME,
                    en="`{call}` gives {got}, and it should give {want}: every map has the side of the latent. On its "
                       "way down the U-Net makes its features half as large on each side from one level to the next, so "
                       "`side` should be halved after each map.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke feature map heeft de zijde van de latent. Op "
                       "de weg omlaag maakt de U-Net de features per niveau aan elke kant half zo groot: halveer `side` "
                       "na elke feature map."),
            Mistake("halve-first", wrong=_M_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: your first map is already half the latent. The "
                       "first level works at the size of the latent itself; halve `side` after the map, not before.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je eerste feature map is al half zo groot als de "
                       "latent. Het eerste niveau werkt op de grootte van de latent zelf; halveer `side` na de feature "
                       "map, niet eerder."),
            Mistake("no-batch", wrong=_M_NO_BATCH,
                    en="`{call}` gives {got}, and it should give {want}: a map holds a batch of 1 in front, as the latent "
                       "does, so that the U-Net can add it to its features.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een feature map heeft vooraan een batch van 1, net "
                       "als de latent, zodat de U-Net de feature map bij de features kan optellen."),
            Mistake("channels-last", wrong=_M_LAST,
                    en="`{call}` gives {got}, and it should give {want}: PyTorch puts the channels right after the batch, "
                       "before the height and the width.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: PyTorch zet de kanalen direct na de batch, en "
                       "pas daarna de hoogte en de breedte."),
            Mistake("floats", matches=_floats,
                    en="`{call}` gives {got}, and it should give {want}: `/` gives a float such as `32.0`, and a shape "
                       "takes whole numbers. `//` divides into a whole number.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `/` geeft een float zoals `32.0`, en een vorm "
                       "neemt gehele getallen. `//` deelt tot een geheel getal."),
            Mistake("return-in-loop", wrong=_M_IN_LOOP,
                    en="`{call}` gives {got}, and it should give {want}: your function gives back the list after the "
                       "first map. `return shapes` stands inside the loop; move it back, under `for`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de lijst na de eerste feature map "
                       "al terug. `return shapes` staat in de loop; zet de regel terug, onder `for`."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: add the shape of the map at this level to `shapes` with `shapes.append`, and make `side` half as large for the next level.",
                      "nl": "Vervang de twee `...`: voeg met `shapes.append` de vorm van de feature map op dit niveau toe aan `shapes`, en maak `side` half zo groot voor het volgende niveau."},
            "arguments": {"en": "The check calls `{call}`, with the size of a picture, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(size)`?",
                          "nl": "De check roept `{call}` aan, met de grootte van een beeld, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(size)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is each shape 1, the channels `c`, and `side` twice, with `side` halved with `//` after each map?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is elke vorm 1, de kanalen `c`, en twee keer `side`, met `side` na elke feature map gehalveerd met `//`?"},
            "almost": {"en": "Right for 512. But `{call}` gives {got}, and it should give {want}. Does your function start from the `size` it gets?",
                       "nl": "Goed voor 512. Maar `{call}` geeft {got}, en het moet {want} zijn. Begint je functie bij de meegegeven `size`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return shapes`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return shapes`?"},
            "correct": {"en": "Right in all {n} cases. For 512 by 512 the maps are 64, 32, 16 and 8 places on each side, with 320, 640, 1,280 and 1,280 channels: the shapes of the four levels of the U-Net's way down. In the picture: your maps beside those levels.",
                        "nl": "Goed in alle {n} gevallen. Voor 512 bij 512 zijn de feature maps 64, 32, 16 en 8 plaatsen aan elke kant, met 320, 640, 1.280 en 1.280 kanalen: de vormen van de vier niveaus van de weg omlaag van de U-Net. In de afbeelding: je feature maps naast deze niveaus."},
        },
    ),
    "steer": FunctionBox(
        name="steer",
        function="steer",
        start=_S_START,
        solution=_S,
        visible=[(FEATURES, MAPS, 0.5)],
        hidden=[(FEATURES, MAPS, 0.0), (FEATURES, MAPS, 1.0), (FEATURES_4, MAPS_4, 0.75), (MAPS, FEATURES, 2.0)],
        compare=same_tensors,
        show=_show_tensors,
        first=[_DOTS],
        picture=steer_picture,
        mistakes=[
            Mistake("whole-map", wrong=_S_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your steer adds the whole map, whatever the "
                       "strength. Multiply the map by `strength` first.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je steer telt de hele feature map op, wat de "
                       "sterkte ook is. Vermenigvuldig de feature map eerst met `strength`."),
            Mistake("map-only", wrong=_S_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: the U-Net's own numbers are gone, and only the "
                       "map is left. The map comes on top of `feature`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de eigen getallen van de U-Net zijn weg, en alleen "
                       "de feature map blijft over. De feature map komt bovenop `feature`."),
            Mistake("all-scaled", wrong=_S_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your steer multiplies the U-Net's own numbers "
                       "too, so at strength 0 the level becomes 0. Only the map should be multiplied by `strength`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je steer vermenigvuldigt ook de eigen getallen van "
                       "de U-Net, en bij sterkte 0 wordt het niveau 0. Vermenigvuldig slechts de feature map met "
                       "`strength`."),
            Mistake("times", wrong=_S_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: your steer multiplies the U-Net's numbers by the "
                       "map. The map is added, with `+`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je steer vermenigvuldigt de getallen van de U-Net "
                       "met de feature map. De feature map gaat erbij, met `+`."),
            Mistake("return-in-loop", wrong=_S_IN_LOOP,
                    en="`{call}` gives {got}, and it should give {want}: your function gives back the list after the "
                       "first level. `return steered` stands inside the loop; move it back, under `for`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de lijst na het eerste niveau al "
                       "terug. `return steered` staat in de loop; zet de regel terug, onder `for`."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the steered level: the U-Net's `feature`, plus `strength` times the `map_` of the same level.",
                      "nl": "Vervang de `...` door het gestuurde niveau: de `feature` van de U-Net, plus `strength` keer de `map_` van hetzelfde niveau."},
            "arguments": {"en": "The check calls `{call}`, with the features of the levels, the maps and a strength, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(features, maps, strength)`?",
                          "nl": "De check roept `{call}` aan, met de features van de niveaus, de feature maps en een sterkte, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(features, maps, strength)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is each steered level `feature` plus `strength` times `map_`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is elk gestuurd niveau `feature` plus `strength` keer `map_`?"},
            "almost": {"en": "Right for strength 0.5. But `{call}` gives {got}, and it should give {want}. Does your function use the `strength` it gets, at every level?",
                       "nl": "Goed voor sterkte 0,5. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `strength`, op elk niveau?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return steered`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return steered`?"},
            "correct": {"en": "Right in all {n} cases. At strength 0 your steer gives back the U-Net's own numbers, and at 1 it adds the whole map. In the picture: what your steer does at three strengths. In the demo after this exercise, the U-Net runs your steer at every step.",
                        "nl": "Goed in alle {n} gevallen. Bij sterkte 0 geeft je steer de eigen getallen van de U-Net terug, en bij 1 telt je steer de hele feature map op. In de afbeelding: wat je steer bij drie sterktes doet. In de demo na deze oefening draait de U-Net je steer bij elke stap."},
        },
    ),
}

# The lesson is done when these are correct. "example" is the choice question at the end.
REQUIRED = ["outline", "maps", "steer", "example"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("outline", _O_START, "empty", None),
    ("outline", "", "empty", None),
    ("outline", _O, "correct", None),
    ("outline", _o("bottom - width:bottom, left:right", "top:bottom, left:left + width", "top:bottom, right - width:right"),
     "correct", None),
    ("outline", _o("bottom - width:bottom, left:right", "top + width:bottom - width, left:left + width",
                   "top + width:bottom - width, right - width:right"), "correct", None),
    ("outline", _o("-width + bottom:bottom, left:right", "top:bottom, left:width + left", "top:bottom, right - width:right"),
     "correct", None),
    ("outline", _O_FILLED, "wrong", "filled"),
    ("outline", _O_OUTSIDE, "wrong", "outside"),
    ("outline", _O_ACROSS, "wrong", "across"),
    ("outline", _O_THIN, "almost", "thin"),
    ("outline", _O_NEW, "almost", "new-array"),
    ("outline", _o(_O_BOTTOM, _O_LEFT, "top:bottom, right - width:rigth"), "error", None),
    ("outline", _O.replace(_O_HEAD, "def outline(sketch, top, left, bottom, right):\n"), "error", "arguments"),
    ("outline", _O.replace("    return sketch\n", ""), "wrong", "no-return"),
    ("outline", _o(_O_BOTTOM, "...", _O_RIGHT), "wrong", "dots-left"),
    ("outline", "x = 1\n", "wrong", "no-function"),
    ("maps", _M_START, "empty", None),
    ("maps", "", "empty", None),
    ("maps", _M, "correct", None),
    ("maps", _m("[1, c, side, side]", "side // 2"), "correct", None),
    ("maps", _m("(1, c, side, side)", "int(side / 2)"), "correct", None),
    ("maps", _M_SAME, "wrong", "same-side"),
    ("maps", _M_FIRST, "wrong", "halve-first"),
    ("maps", _M_NO_BATCH, "wrong", "no-batch"),
    ("maps", _M_LAST, "wrong", "channels-last"),
    ("maps", _M_FLOATS, "wrong", "floats"),
    ("maps", _M_IN_LOOP, "wrong", "return-in-loop"),
    ("maps", _M_HEAD.replace("side = size // 8 ", "side = 64        ") + "        shapes.append((1, c, side, side))\n"
             "        side = side // 2\n    return shapes\n", "almost", None),
    ("maps", _m("(1, c, sied, side)", "side // 2"), "error", None),
    ("maps", _M.replace("def map_shapes(size):", "def map_shapes():"), "error", "arguments"),
    ("maps", _M.replace("    return shapes\n", ""), "wrong", "no-return"),
    ("maps", _m("(1, c, side, side)", "..."), "wrong", "dots-left"),
    ("maps", "x = 1\n", "wrong", "no-function"),
    ("steer", _S_START, "empty", None),
    ("steer", "", "empty", None),
    ("steer", _S, "correct", None),
    ("steer", _s("map_ * strength + feature"), "correct", None),
    ("steer", _s("feature.add(map_, alpha=strength)"), "correct", None),
    ("steer", _S_WHOLE, "wrong", "whole-map"),
    ("steer", _S_ONLY, "wrong", "map-only"),
    ("steer", _S_ALL, "wrong", "all-scaled"),
    ("steer", _S_TIMES, "wrong", "times"),
    ("steer", _S_IN_LOOP, "wrong", "return-in-loop"),
    ("steer", _s("feature + 0.5 * map_"), "almost", None),
    ("steer", _s("feature + strenght * map_"), "error", None),
    ("steer", _S.replace("def steer(features, maps, strength):", "def steer(features, maps):"), "error", "arguments"),
    ("steer", _S.replace("    return steered\n", ""), "wrong", "no-return"),
    ("steer", "x = 1\n", "wrong", "no-function"),
]


# ======== the demo =====================================================================================================

DEMO_TEXT = {
    "en": {
        "title": "Your picture",
        "sketch_title": "Your sketch",
        "sketch_note": "A tower from column {l} to {r} and from row {t} down to the horizon at row {h}, drawn with {who}.",
        "yours": "your `outline`", "course": "the course's `outline`, since yours does not pass its check yet",
        "too_low": "The top of the tower lies at or below the horizon. Move the top up, or the horizon down.",
        "outline_error": "Your `outline` stops with an error for this tower: {why}. Does it still pass its check?",
        "no_sketch": "Your `outline` did not give back a sketch of 512 by 512. Does it still pass its check?",
        "loading": "Loading Stable Diffusion 1.5 and the T2I-Adapter …",
        "adapter": "T2I-Adapter, once: {s} s",
        "step": "denoiser, step {k}: {s} s",
        "decode": "decoder: {s} s",
        "sum": "Together {t} seconds, at strength {g}.",
        "load": "Loading Stable Diffusion 1.5 stops with an error. Close other programs and press the button again; if it happens again, report it on GitHub.",
        "memory": "The memory of your device is full. Close other programs, and press the button again.",
        "error": "The U-Net stops with an error in your `steer`: {why}. Does it still pass its check?",
        "alt": "Your sketch, the rough picture after each step of the denoiser, and the decoder's picture at the end.",
    },
    "nl": {
        "title": "Jouw beeld",
        "sketch_title": "Jouw schets",
        "sketch_note": "Een toren van kolom {l} tot {r} en van rij {t} omlaag tot de horizon op rij {h}, getekend met {who}.",
        "yours": "je `outline`", "course": "de `outline` van de course, omdat je eigen versie nog niet slaagt voor de check",
        "too_low": "De top van de toren ligt op of onder de horizon. Zet de top hoger, of de horizon lager.",
        "outline_error": "Je `outline` stopt met een fout bij deze toren: {why}. Slaagt je `outline` nog voor de check?",
        "no_sketch": "Je `outline` gaf geen schets van 512 bij 512 terug. Slaagt je `outline` nog voor de check?",
        "loading": "Stable Diffusion 1.5 en de T2I-Adapter laden …",
        "adapter": "T2I-Adapter, één keer: {s} s",
        "step": "denoiser, stap {k}: {s} s",
        "decode": "decoder: {s} s",
        "sum": "Samen {t} seconden, bij sterkte {g}.",
        "load": "Het laden van Stable Diffusion 1.5 stopt met een fout. Sluit andere programma's en druk opnieuw op de knop; gebeurt het weer, meld het dan op GitHub.",
        "memory": "Het geheugen van je apparaat is vol. Sluit andere programma's, en druk opnieuw op de knop.",
        "error": "De U-Net stopt met een fout in je `steer`: {why}. Slaagt je `steer` nog voor de check?",
        "alt": "Je schets, het ruwe beeld na elke stap van de denoiser, en het beeld van de decoder aan het eind.",
    },
}


def learner_function(text: str, name: str):
    """The learner's function `name` from the box of its exercise, or None."""
    box = {"outline": "outline", "map_shapes": "maps", "steer": "steer"}[name]
    run_ = check.run_code(text, dict(EXERCISES[box].names))
    fn = run_.names.get(name) if run_.error is None else None
    return fn if callable(fn) else None


def demo_tower(left, top, horizon) -> tuple:
    """The tower of the demo: TOWER_WIDE pixels wide from `left`, from `top` down to the bottom of the horizon line."""
    left, top, horizon = int(left), int(top), int(horizon)
    return (top, left, horizon + LINE, left + TOWER_WIDE)


def demo_sketch(outline_fn, left, top, horizon):
    """The demo's sketch: the horizon at row `horizon`, and the tower drawn with `outline_fn`."""
    np = _np()
    sketch = np.zeros((SIZE, SIZE), dtype=np.float32)
    sketch[int(horizon):int(horizon) + LINE, :] = 1.0
    return outline_fn(sketch, *demo_tower(left, top, horizon), LINE)


def _ok_sketch(v) -> bool:
    np = _np()
    return isinstance(v, np.ndarray) and v.shape == (SIZE, SIZE)


def sketch_html(outline_fn, mine: bool, left, top, horizon, lang: str) -> str:
    """The demo's sketch as the learner sets it, drawn with `outline_fn` (the learner's outline when `mine`)."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    if int(top) >= int(horizon) - LINE:
        return _note(w["too_low"], _LOSS_UI)
    try:
        sketch = demo_sketch(outline_fn, left, top, horizon)
    except Exception as e:   # noqa: BLE001
        return _note(w["outline_error"].format(why=f"{type(e).__name__}: {e}"), _LOSS_UI)
    if not _ok_sketch(sketch):
        return _note(w["no_sketch"], _LOSS_UI)
    t, l, b, r = demo_tower(left, top, horizon)
    body = (_picture(sketch_source(sketch), w["sketch_title"], 160, pixelated=True)
            + _note(w["sketch_note"].format(l=l, r=r, t=t, h=int(horizon), who=w["yours" if mine else "course"])))
    return yours.figure(w["sketch_title"], body, alt=w["sketch_title"])


def demo(outline_fn, steer_fn, left, top, horizon, strength: float, prompt: str, seed: int, show, lang: str) -> str:
    """The lesson's demo: the sketch from `outline_fn` (the learner's outline, or the course's), the T2I-Adapter's maps
    of it, and the picture of Stable Diffusion with the maps added at every step by `steer_fn` (the learner's steer,
    or the course's) at `strength`. `show(html)` hears after the adapter and after every step what it took, with
    TAESD's rough picture. The picture with the seconds, or what went wrong."""
    import time

    from everything_ai.chat import memory_full
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    if int(top) >= int(horizon) - LINE:
        return _note(w["too_low"], _LOSS_UI)
    try:
        sketch = demo_sketch(outline_fn, left, top, horizon)
    except Exception as e:   # noqa: BLE001
        return _note(w["outline_error"].format(why=f"{type(e).__name__}: {e}"), _LOSS_UI)
    if not _ok_sketch(sketch):
        return _note(w["no_sketch"], _LOSS_UI)
    show(f'<p><em>{html.escape(w["loading"])}</em></p>')
    try:
        model = imagegen.loaded()
        start = time.perf_counter()
        maps = model.sketch_features(sketch, 1.0)
    except Exception as e:   # noqa: BLE001
        return f'<p><em>{html.escape(w["memory" if memory_full(e) else "load"])}</em></p>'
    lines, thumbs = [w["adapter"].format(s=number(time.perf_counter() - start, lang, 2))], []
    side = _picture(sketch_source(sketch), w["sketch_title"], 72, pixelated=True)

    def drawn(final: str = "") -> str:
        rows = "".join(f'<div style="{_SMALL}">{html.escape(x)}</div>' for x in lines)
        row = f'<div style="display:flex;gap:6px;flex-wrap:wrap;margin:6px 0">{side}{"".join(thumbs)}</div>'
        body = f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px">{rows}{row}{final}</div>'
        return yours.figure(w["title"], body, alt=w["alt"])
    show(drawn())
    clock = [time.perf_counter()]

    def on_step(i, denoised):
        now = time.perf_counter()
        lines.append(w["step"].format(k=i + 1, s=number(now - clock[0], lang, 1)))
        clock[0] = now
        thumbs.append(f'<img src="{imagegen.png(model.preview(denoised), 72)}" alt="" width="72" height="72" '
                      f'style="display:block;border-radius:3px">')
        show(drawn())

    def features(level, x):
        return steer_fn([x], [maps[level]], float(strength))[0]
    begin = time.perf_counter()
    try:
        pixels = model.make(prompt, "", int(seed), features=features, on_step=on_step)
    except Exception as e:   # noqa: BLE001
        if memory_full(e):
            return f'<p><em>{html.escape(w["memory"])}</em></p>'
        return _note(w["error"].format(why=f"{type(e).__name__}: {e}"), _LOSS_UI)
    lines.append(w["decode"].format(s=number(time.perf_counter() - clock[0], lang, 1)))
    total = time.perf_counter() - begin + (begin - start)
    final = (f'<img src="{imagegen.png(pixels, 330)}" alt="{html.escape(prompt)}" '
             f'style="display:block;width:100%;max-width:330px;border-radius:4px">'
             + _note(w["sum"].format(t=number(total, lang, 1), g=_strength(round(float(strength), 2), lang))))
    return drawn(final)
