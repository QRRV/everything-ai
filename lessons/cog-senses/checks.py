# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-senses: combine weighs what two senses say about one height by how reliable each sense is,
and combined_sd gives the spread of that combination, which is smaller than the spread of each sense alone.

Sources, read for this lesson:
- English Wikipedia, "Sense": "A sense is a biological system used by an organism for sensation, the process of
  gathering information" ... "through the detection of stimuli."; "Although, in some cultures, five human
  senses were traditionally identified as such (namely sight, smell, touch, taste, and hearing), many more are now recognized.";
  "Senses used by non-human organisms are even greater in variety and number."; "some animals are able to detect
  electrical fields and magnetic fields, air moisture, or polarized light."; "Others sense and perceive through
  alternative systems such as echolocation."; "Some other organisms have receptors that humans lack, such as the heat
  sensors of snakes,"; "the ultraviolet light sensors of bees, or magnetic receptors in migratory birds.";
  "Multimodality integrates different senses into one unified perceptual experience."
- Lancaster University, Psychology glossary, "Multisensory cue integration": "The process by which separate sensory
  cues to (typically) the same event in the external environment are combined (integrated) into a single
  multisensory percept."; "they weight each cue in the combined estimate in accordance with its reliability (Ernst &
  Banks, 2002)."
- Marc O. Ernst and Martin S. Banks, "Humans integrate visual and haptic information in a statistically optimal
  fashion", Nature 415 (2002), pp. 429-433, doi 10.1038/415429a: "When a person looks at an object while exploring it
  with their hand, vision and touch both provide information"; "Observers looked at and/or felt a raised ridge (Fig.
  2) and judged its height (vertical extent)."; "Four observers (aged 22 to 33), naive to the experimental purpose,
  participated."; noise in the seen ridge of 0, 67, 133 or 200 percent; "As the noise increased from 0 to 200%, the
  visual discrimination thresholds increased from 0.04 to 0.2 times the average height."; "the MLE rule states that
  the optimal means of estimation (in the sense of producing the lowest-variance estimate) is to add the sensor
  estimates weighted by their normalized reciprocal variances."; "Thus, the final estimate has lower variance than
  either the visual or the haptic estimator."; "Visual dominance occurs when the variance associated with visual
  estimation is lower than that associated with haptic"; the height judgments (in the paper's British spelling) were
  "remarkably similar to those predicted by the MLE integrator." The weights are one over the variance of each
  sense, divided by their sum; the variance of the combination is the product of the two variances divided by their
  sum, so one over it is the sum of one over each.

The heights of 54 and 58 millimeters and the spreads of 1 and 2 millimeters are made up for this lesson; so are the
spreads of 1 to 4 millimeters for the four steps of noise in the picture. Every value a learner's code gives back is
shown through html.escape."""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-senses"
LANGS = ("en", "nl")

# ======== the course's data and functions =================================================================================

# Made up for this lesson: a ridge that looks 54 millimeters high and feels 58 millimeters high, with a spread of 1
# millimeter for seeing and 2 for touch. In the picture, seeing gets a spread of 1, 2, 3 and 4 millimeters at the four
# steps of noise of Ernst and Banks (0, 67, 133 and 200 percent); touch stays at 2.
SEEN, FELT = 54, 58
SD_SEEN, SD_FELT = 1, 2
NOISE = [1, 2, 3, 4]
WIDE = [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4]   # spreads of seeing for the picture of combined_sd


def combine(seen, felt, sd_seen, sd_felt):
    """The height of the two senses together: each weighed by its share of the reliability of both."""
    r_seen = 1 / sd_seen ** 2
    r_felt = 1 / sd_felt ** 2
    w_seen = r_seen / (r_seen + r_felt)
    w_felt = 1 - w_seen
    return round(w_seen * seen + w_felt * felt, 2)


def combined_sd(sd_seen, sd_felt):
    """The spread of the combination: one over the root of the reliabilities added up."""
    r_seen = 1 / sd_seen ** 2
    r_felt = 1 / sd_felt ** 2
    r_both = r_seen + r_felt
    return round(1 / r_both ** 0.5, 3)


def weight(sd_seen, sd_felt) -> float:
    """The weight of seeing, for the text."""
    r_seen, r_felt = 1 / sd_seen ** 2, 1 / sd_felt ** 2
    return r_seen / (r_seen + r_felt)


def numbers() -> dict:
    """The numbers the lesson's text names, for the test."""
    return {
        "combined": combine(SEEN, FELT, SD_SEEN, SD_FELT),
        "spread": combined_sd(SD_SEEN, SD_FELT),
        "weights": [round(weight(s, SD_FELT), 2) for s in NOISE],
        "noise": [combine(SEEN, FELT, s, SD_FELT) for s in NOISE],
        "spreads": [combined_sd(s, SD_FELT) for s in NOISE],
        "example": (1 / 1 ** 2, 1 / 2 ** 2, round(0.8 * 54 + 0.2 * 58, 2)),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:520px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_MONO = "var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", font: str = "") -> str:
    family = f"font-family:{font};" if font else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{family}font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "", rx: float = 3) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{rx:.0f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)", width: float = 1.2,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')



IDEA_TEXT = {
    "en": {
        "curves": [("seeing", "54 mm, spread 1"), ("touch", "58 mm, spread 2"), ("both", "54.8 mm, spread 0.89")],
        "axis": "height of the ridge (mm)",
        "alt": "Three bell curves over the height of a ridge in millimeters. Seeing says 54 with a spread of 1, touch "
               "says 58 with a spread of 2, and both together say 54.8 with a spread of 0.89: the narrowest and "
               "tallest curve, close to seeing.",
    },
    "nl": {
        "curves": [("zien", "54 mm, spreiding 1"), ("voelen", "58 mm, spreiding 2"), ("samen", "54,8 mm, spreiding 0,89")],
        "axis": "hoogte van de richel (mm)",
        "alt": "Drie klokvormen boven de hoogte van een richel in millimeters. Zien zegt 54 met een spreiding van 1, "
               "voelen zegt 58 met een spreiding van 2, en samen geven de twee zintuigen 54,8 met een spreiding van 0,89: de "
               "smalste en hoogste klokvorm, dicht bij zien.",
    },
}

_IX0, _IX1, _IA, _IB = 20.0, 310.0, 49.0, 63.0   # x of the axis, and the heights in millimeters at its ends


def _ix(mm: float) -> float:
    return _IX0 + (_IX1 - _IX0) * (mm - _IA) / (_IB - _IA)


def _bell(mid: float, sd: float, y0: float, top: float, stroke: str, width: float, dash: str = "") -> str:
    """A bell curve of the given middle and spread, with its area the same for every spread."""
    points = []
    lo, hi = sorted([_IA, mid - 4 * sd])[1], sorted([mid + 4 * sd, _IB])[0]   # where the curve leaves the axis
    for k in range(121):
        mm = lo + (hi - lo) * k / 120
        y = y0 - top / sd * math.exp(-0.5 * ((mm - mid) / sd) ** 2)
        points.append(f"{_ix(mm):.1f},{y:.1f}")
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<polyline points="{" ".join(points)}" style="fill:none;stroke:{stroke};stroke-width:{width}'
            f'{dashed}"/>')


def idea_picture(lang: str) -> str:
    """Seeing, touch and both together as bell curves: both is the narrowest, close to seeing (ink only)."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-line)"
    y0, top = 104.0, 64.0
    both = combined_sd(SD_SEEN, SD_FELT)
    parts = [_line(_IX0, y0, _IX1, y0, line, 1)]
    for mm in range(50, 63, 2):
        parts.append(_line(_ix(mm), y0, _ix(mm), y0 + 3, line, 1))
        parts.append(_t(_ix(mm), y0 + 12, str(mm), 7, 400, ink2, "middle"))
    parts.append(_t((_IX0 + _IX1) / 2, y0 + 24, w["axis"], 7, 400, ink2, "middle"))
    parts.append(_bell(FELT, SD_FELT, y0, top, ink3, 1.4, "3 2"))
    parts.append(_bell(SEEN, SD_SEEN, y0, top, ink2, 1.4))
    parts.append(_bell(combine(SEEN, FELT, SD_SEEN, SD_FELT), both, y0, top, ink, 2.2))
    (n_seen, v_seen), (n_felt, v_felt), (n_both, v_both) = w["curves"]
    parts.append(_t(_ix(52.3), y0 - top * 0.62, n_seen, 8, 700, ink2, "end"))
    parts.append(_t(_ix(52.3), y0 - top * 0.62 + 10, v_seen, 7, 400, ink2, "end"))
    parts.append(_t(_ix(FELT) + 30, y0 - top / SD_FELT - 6, n_felt, 8, 700, ink3, "start"))
    parts.append(_t(_ix(FELT) + 30, y0 - top / SD_FELT + 4, v_felt, 7, 400, ink3, "start"))
    peak = y0 - top / both
    parts.append(_t(_ix(56.2), peak + 4, n_both, 8, 700, ink, "start"))
    parts.append(_t(_ix(56.2), peak + 14, v_both, 7, 400, ink, "start"))
    return _svg(134, w["alt"], parts)
_STOPPED = object()   # what _call gives for a function that stopped with an error
PICTURE_SECONDS = 3   # what the learner's function gets for each picture


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make_):
    """make_() within a time limit; _STOPPED when it stops with an error or runs out of time."""
    try:
        return check.with_time_limit(make_, PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED



YOURS_TEXT = {
    "en": {
        "combine": {
            "title": "Your combine() at four steps of noise",
            "intro": "Each dot is what your `combine` gives for a ridge seen at 54 mm and felt at 58 mm, with a spread of 2 mm for touch and, from top to bottom, a spread of 1 to 4 mm for seeing: the made-up spreads of the four steps of noise.",
            "none": "Once your `combine` gives back a number for these heights and spreads, the dots appear here.",
            "right": "Right: with a sharp picture, your height lies close to what you see; as seeing gets noisier, it moves toward what you feel. Which sense wins when both have a spread of 2 mm?",
            "off": "Some dots differ from the course's, drawn as dashed rings. Is the weight of seeing its share of the reliability of both senses?",
            "row": "seeing {n} mm",
            "seen": "seen",
            "felt": "felt",
            "axis": "height (mm)",
        },
        "combined_sd": {
            "title": "Your combined_sd() beside each sense alone",
            "intro": "The solid line is what your `combined_sd` gives with a spread of 2 mm for touch and a spread of 0.5 to 4 mm for seeing, beside the spread of each sense alone.",
            "none": "Once your `combined_sd` gives back a number for these spreads, the line appears here.",
            "right": "Your line matches the course's: the combination always has a smaller spread than the sharper sense alone, and gains most where the two senses are equally sharp. Why does a second sense never make the height less sharp?",
            "off": "Your line differs from the course's, drawn dashed. Is `r_both` the reliability of the two senses together?",
            "seeing": "seeing alone",
            "touch": "touch alone",
            "yours": "yours",
            "axis": "spread of seeing (mm)",
            "mm": "spread (mm)",
        },
        "alt_combine": "Your combine for each spread of seeing: {rows}",
        "alt_spread": "Your combined_sd for each spread of seeing: {rows}",
        "alt_row": "{label}: {value}",
    },
    "nl": {
        "combine": {
            "title": "Je combine() bij vier stappen ruis",
            "intro": "Elke stip is wat je `combine` teruggeeft voor een richel die er 54 mm hoog uitziet en 58 mm hoog voelt, met een spreiding van 2 mm voor voelen en, van boven naar beneden, een spreiding van 1 tot 4 mm voor zien: de verzonnen spreidingen van de vier stappen ruis.",
            "none": "Zodra je `combine` voor deze hoogtes en spreidingen een getal teruggeeft, verschijnen hier de stippen.",
            "right": "Goed: met een scherp beeld ligt je hoogte dicht bij wat je ziet; hoe meer ruis zien krijgt, hoe meer de hoogte opschuift naar wat je voelt. Welk zintuig wint als beide een spreiding van 2 mm hebben?",
            "off": "Sommige stippen wijken af van de course; de course staat als gestippelde ring. Is de weging van zien het aandeel van zien in de betrouwbaarheid van beide zintuigen?",
            "row": "zien {n} mm",
            "seen": "gezien",
            "felt": "gevoeld",
            "axis": "hoogte (mm)",
        },
        "combined_sd": {
            "title": "Je combined_sd() naast elk zintuig apart",
            "intro": "De doorgetrokken lijn is wat je `combined_sd` teruggeeft met een spreiding van 2 mm voor voelen en een spreiding van 0,5 tot 4 mm voor zien, naast de spreiding van elk zintuig apart.",
            "none": "Zodra je `combined_sd` voor deze spreidingen een getal teruggeeft, verschijnt hier de lijn.",
            "right": "Je lijn valt samen met de lijn van de course: de combinatie heeft altijd een kleinere spreiding dan het scherpste zintuig apart, en wint het meest waar de twee zintuigen even scherp zijn. Waarom maakt een tweede zintuig de hoogte nooit minder scherp?",
            "off": "Je lijn wijkt af van de course; de course staat gestippeld. Is `r_both` de betrouwbaarheid van de twee zintuigen samen?",
            "seeing": "alleen zien",
            "touch": "alleen voelen",
            "yours": "jouw lijn",
            "axis": "spreiding van zien (mm)",
            "mm": "spreiding (mm)",
        },
        "alt_combine": "Je combine bij elke spreiding van zien: {rows}",
        "alt_spread": "Je combined_sd bij elke spreiding van zien: {rows}",
        "alt_row": "{label}: {value}",
    },
}


def _num(v: float, digits: int, lang: str) -> str:
    """A number with the given digits after the point, with a decimal comma in Dutch."""
    text_ = f"{v:.{digits}f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _plain(v: float, lang: str) -> str:
    """A spread such as 0.5 or 2, without zeros at the end."""
    text_ = f"{v:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _is_number(v) -> bool:
    return type(v) in (int, float) and math.isfinite(v)


def _same(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


def _ring(x: float, y: float, r: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill};stroke:{stroke};stroke-width:1.2'
            f'{dashed}"/>')


_CX0, _CX1, _CA, _CB = 92.0, 282.0, 52.0, 60.0   # x of the height axis, and the heights in millimeters at its ends


def _cx(mm: float) -> float:
    mm = sorted([_CA - 0.6, mm, _CB + 0.6])[1]   # a height beyond the axis stops just past its end
    return _CX0 + (_CX1 - _CX0) * (mm - _CA) / (_CB - _CA)


def combine_svg(got: list, lang: str) -> tuple:
    """A row per spread of seeing with the learner's height, and the course's as a dashed ring where it differs."""
    w, words_ = YOURS_TEXT[lang]["combine"], YOURS_TEXT[lang]
    ink, ink2, ink3, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-line)"
    want = [combine(SEEN, FELT, s, SD_FELT) for s in NOISE]
    parts, rows, off = [], [], False
    parts.append(_t(_cx(SEEN), 12, w["seen"], 7.5, 700, ink2, "middle"))
    parts.append(_t(_cx(FELT), 12, w["felt"], 7.5, 700, ink3, "middle"))
    for r, (s, g, c) in enumerate(zip(NOISE, got, want)):
        y = 30 + r * 22
        label = w["row"].format(n=_plain(s, lang))
        parts.append(_t(_CX0 - 10, y + 3, label, 8, 600, ink, "end"))
        parts.append(_line(_CX0, y, _CX1, y, line, 1))
        parts.append(_line(_cx(SEEN), y - 6, _cx(SEEN), y + 6, ink2, 1.6))
        parts.append(_line(_cx(FELT), y - 6, _cx(FELT), y + 6, ink3, 1.6, "3 2"))
        differs = not _same(g, c)
        off = off or differs
        if differs:
            parts.append(_ring(_cx(c), y, 4.6, "none", ink3, "2 1.5"))
        parts.append(_ring(_cx(g), y, 3.6, "var(--ea-pred)"))
        value = _num(g, 2, lang)
        parts.append(_t(_CX1 + 12, y + 3, value, 7.5, 700, "var(--ea-loss-text)" if differs else "var(--ea-pred)"))
        rows.append(words_["alt_row"].format(label=label, value=value))
    y_axis = 30 + 3 * 22 + 14
    parts.append(_line(_CX0, y_axis, _CX1, y_axis, line, 1))
    for mm in range(52, 61, 2):
        parts.append(_line(_cx(mm), y_axis, _cx(mm), y_axis + 3, line, 1))
        parts.append(_t(_cx(mm), y_axis + 12, str(mm), 7, 400, ink2, "middle"))
    parts.append(_t((_CX0 + _CX1) / 2, y_axis + 24, w["axis"], 7, 400, ink2, "middle"))
    return _svg(y_axis + 30, words_["alt_combine"].format(rows="; ".join(rows)), parts), off


def combine_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["combine"]
    fn = _fn(seen)

    def run_():
        out = [fn(SEEN, FELT, s, SD_FELT) for s in NOISE]
        if not all(_is_number(v) for v in out):
            raise ValueError("not a number")
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = combine_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


_SX0, _SX1, _SY0, _SY1, _STOP = 46.0, 262.0, 116.0, 14.0, 4.5   # the plot of combined_sd: x, y and the top spread


def _sx(sd: float) -> float:
    return _SX0 + (_SX1 - _SX0) * sd / 4.0


def _sy(sd: float) -> float:
    sd = sorted([0.0, sd, _STOP])[1]   # a spread beyond the plot stops at its edge
    return _SY0 - (_SY0 - _SY1) * sd / _STOP


def _halo(x: float, y: float, text_: str, fill: str, anchor: str) -> str:
    """A label with a ring of the page's color around its letters, so that it stays readable over a line."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:7.5px;font-weight:600;fill:{fill};'
            f'paint-order:stroke;stroke:var(--ea-page);stroke-width:3px">{html.escape(text_)}</text>')


def _path(points: list, stroke: str, width: float, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    joined = " ".join(f"{_sx(x):.1f},{_sy(y):.1f}" for x, y in points)
    return f'<polyline points="{joined}" style="fill:none;stroke:{stroke};stroke-width:{width}{dashed}"/>'


def spread_svg(got: list, lang: str) -> tuple:
    """The learner's combined_sd against the spread of seeing, beside each sense alone, and the course's dashed."""
    w, words_ = YOURS_TEXT[lang]["combined_sd"], YOURS_TEXT[lang]
    ink2, ink3, line = "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-line)"
    want = [combined_sd(s, SD_FELT) for s in WIDE]
    off = not all(_same(g, c) for g, c in zip(got, want))
    parts = [_line(_SX0, _SY0, _SX1, _SY0, line, 1), _line(_SX0, _SY0, _SX0, _SY1, line, 1)]
    for sd in range(0, 5):
        parts.append(_line(_SX0 - 3, _sy(sd), _SX0, _sy(sd), line, 1))
        parts.append(_t(_SX0 - 6, _sy(sd) + 2.5, str(sd), 7, 400, ink2, "end"))
    for sd in WIDE:
        parts.append(_line(_sx(sd), _SY0, _sx(sd), _SY0 + 3, line, 1))
        parts.append(_t(_sx(sd), _SY0 + 12, _plain(sd, lang), 7, 400, ink2, "middle"))
    parts.append(_t((_SX0 + _SX1) / 2, _SY0 + 24, w["axis"], 7, 400, ink2, "middle"))
    parts.append(_t(_SX0 - 6, _SY1 - 5, w["mm"], 7, 400, ink2, "start"))
    parts.append(_path([(WIDE[0], WIDE[0]), (WIDE[-1], WIDE[-1])], ink2, 1.3))
    parts.append(_path([(WIDE[0], SD_FELT), (WIDE[-1], SD_FELT)], ink3, 1.3))
    if off:
        parts.append(_path(list(zip(WIDE, want)), ink3, 1.4, "2 1.5"))
    parts.append(_path(list(zip(WIDE, got)), "var(--ea-pred)", 2.2))
    for x, y in zip(WIDE, got):
        parts.append(_ring(_sx(x), _sy(y), 2.4, "var(--ea-pred)"))
    parts.append(_halo(_sx(3.1) - 4, _sy(3.1) - 4, w["seeing"], ink2, "end"))
    parts.append(_halo(_sx(WIDE[0]), _sy(SD_FELT) - 5, w["touch"], ink3, "start"))
    last = _num(got[-1], 2, lang)
    parts.append(_t(_SX1 + 8, _sy(got[-1]) + 3, f'{w["yours"]} {last}', 7.5, 700,
                    "var(--ea-loss-text)" if off else "var(--ea-pred)"))
    rows = [words_["alt_row"].format(label=_plain(x, lang), value=_num(y, 2, lang)) for x, y in zip(WIDE, got)]
    return _svg(_SY0 + 30, words_["alt_spread"].format(rows="; ".join(rows)), parts), off


def spread_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["combined_sd"]
    fn = _fn(seen)

    def run_():
        out = [fn(s, SD_FELT) for s in WIDE]
        if not all(_is_number(v) for v in out):
            raise ValueError("not a number")
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = spread_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])
def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Can you replace it with your own code?",
                nl="Er staat nog een `...` in je code. Kun je de `...` vervangen door je eigen code?")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


# ======== the exercises ===================================================================================================

# exercise 1: combine
_C_HEAD = ("def combine(seen, felt, sd_seen, sd_felt):\n"
           "    r_seen = 1 / sd_seen ** 2\n"
           "    r_felt = 1 / sd_felt ** 2\n")
_C_END = "    return round(w_seen * seen + w_felt * felt, 2)\n"


def _cg(fill: str) -> str:
    return _C_HEAD + f"    w_seen = {fill}\n    w_felt = 1 - w_seen\n" + _C_END


_C_START = _cg("...")
_C = _cg("r_seen / (r_seen + r_felt)")
_C_FLIP = _cg("r_felt / (r_seen + r_felt)")
_C_SPREAD = _cg("sd_seen / (sd_seen + sd_felt)")
_C_HALF = _cg("0.5")
_C_SHARE = _cg("r_seen")
_C_COPY = _cg("0.8")

# exercise 2: combined_sd
_S_HEAD = ("def combined_sd(sd_seen, sd_felt):\n"
           "    r_seen = 1 / sd_seen ** 2\n"
           "    r_felt = 1 / sd_felt ** 2\n")
_S_END = "    return round(1 / r_both ** 0.5, 3)\n"


def _sg(fill: str) -> str:
    return _S_HEAD + f"    r_both = {fill}\n" + _S_END


_S_START = _sg("...")
_S = _sg("r_seen + r_felt")
_S_MEAN = _sg("(r_seen + r_felt) / 2")
_S_TIMES = _sg("r_seen * r_felt")
_S_SPREADS = _sg("sd_seen + sd_felt")
_S_ONE = _sg("r_seen")
_S_TOUCH = _sg("r_seen + 0.25")

EXERCISES = {
    "combine": FunctionBox(
        name="combine",
        function="combine",
        start=_C_START,
        solution=_C,
        visible=[(54, 58, 1, 2), (55, 55, 1, 2), (50, 60, 1, 2)],
        hidden=[(54, 58, 2, 2), (54, 58, 3, 2), (54, 58, 4, 2), (54, 58, 2, 1), (10, 20, 0.5, 1), (0, 10, 3, 4),
                (60, 50, 1, 3)],
        python_values=True,
        first=[_DOTS],
        picture=combine_picture,
        mistakes=[
            Mistake("flip", wrong=_C_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `w_seen` is the share of touch, so the less reliable sense counts most. Which reliability goes above the line?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `w_seen` is het aandeel van voelen, dus telt het minst betrouwbare zintuig het zwaarst. Welke betrouwbaarheid komt boven de streep?"),
            Mistake("spread", wrong=_C_SPREAD,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `w_seen` is the share of seeing in the spreads, so the sense with the larger spread counts most. Which sense should count most: the one with the small spread, or the one with the large spread?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `w_seen` is het aandeel van zien in de spreidingen, dus telt het zintuig met de grootste spreiding het zwaarst. Welk zintuig hoort het zwaarst te tellen: het zintuig met de kleine spreiding, of het zintuig met de grote?"),
            Mistake("half", wrong=_C_HALF,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `w_seen` is 0.5 whatever the spreads, so the two senses always count the same. How does the weight of seeing depend on `r_seen` and `r_felt`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `w_seen` is 0,5, wat de spreidingen ook zijn, dus tellen de twee zintuigen altijd even zwaar. Hoe hangt de weging van zien af van `r_seen` en `r_felt`?"),
            Mistake("share", wrong=_C_SHARE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `w_seen` is `r_seen` itself, the reliability of seeing, and not its share of the two together; with a spread of 1, that is 1, and touch counts for nothing. Of which number is `r_seen` a share?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `w_seen` is `r_seen` zelf, de betrouwbaarheid van zien, en niet het aandeel in de twee samen; bij een spreiding van 1 is dat 1, en telt voelen niet mee. Van welk getal is `r_seen` een deel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the weight of seeing: its share of the reliability of the two senses together.",
                      "nl": "Vervang de `...` door de weging van zien: het aandeel van zien in de betrouwbaarheid van de twee zintuigen samen."},
            "arguments": {"en": "The check calls `{call}`, with two heights and two spreads, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(seen, felt, sd_seen, sd_felt)`?",
                          "nl": "De check roept `{call}` aan, met twee hoogtes en twee spreidingen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(seen, felt, sd_seen, sd_felt)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your `w_seen` the reliability of seeing, divided by the reliability of both senses together?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je `w_seen` de betrouwbaarheid van zien, gedeeld door de betrouwbaarheid van beide zintuigen samen?"},
            "almost": {"en": "Right for the cases the check shows first, where seeing has a spread of 1 and touch a spread of 2. But `{call}` gives `{got}`, and it should give `{want}`. Does your `w_seen` change when the spreads change?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met een spreiding van 1 voor zien en 2 voor voelen. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Verandert je `w_seen` als de spreidingen veranderen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return round(w_seen * seen + w_felt * felt, 2)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return round(w_seen * seen + w_felt * felt, 2)`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where does the combined height go as seeing gets noisier?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar gaat de gecombineerde hoogte heen als zien meer ruis krijgt?"},
        },
    ),
    "combined_sd": FunctionBox(
        name="combined_sd",
        function="combined_sd",
        start=_S_START,
        solution=_S,
        visible=[(1, 2), (2, 2), (4, 2)],
        hidden=[(2, 1), (1, 1), (3, 4), (0.5, 0.5), (2, 4), (10, 1)],
        python_values=True,
        first=[_DOTS],
        picture=spread_picture,
        mistakes=[
            Mistake("mean", wrong=_S_MEAN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `r_both` is the mean of the two reliabilities, so the spread lands between the two spreads, not below both. What happens to the reliability when a second sense adds its own?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `r_both` is het gemiddelde van de twee betrouwbaarheden, dus komt de spreiding tussen de twee spreidingen uit, niet onder beide. Wat gebeurt er met de betrouwbaarheid als een tweede zintuig de eigen betrouwbaarheid toevoegt?"),
            Mistake("times", wrong=_S_TIMES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `r_both` multiplies the two reliabilities, and with reliabilities below 1 the product is smaller than each, so the spread grows. Should a second sense make the height less sharp, or sharper?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `r_both` vermenigvuldigt de twee betrouwbaarheden, en bij betrouwbaarheden onder 1 is het product kleiner dan elk van beide, dus groeit de spreiding. Hoort een tweede zintuig de hoogte minder scherp te maken, of scherper?"),
            Mistake("spreads", wrong=_S_SPREADS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `r_both` adds up the spreads, not the reliabilities. Which two names in your function hold the reliabilities?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `r_both` telt de spreidingen op, niet de betrouwbaarheden. Welke twee namen in je functie bevatten de betrouwbaarheden?"),
            Mistake("one", wrong=_S_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `r_both` is the reliability of seeing alone, so touch adds nothing. What does touch add?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `r_both` is de betrouwbaarheid van alleen zien, dus voegt voelen niets toe. Wat voegt voelen toe?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the reliability of the two senses together.",
                      "nl": "Vervang de `...` door de betrouwbaarheid van de twee zintuigen samen."},
            "arguments": {"en": "The check calls `{call}`, with the spread of seeing and the spread of touch, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(sd_seen, sd_felt)`?",
                          "nl": "De check roept `{call}` aan, met de spreiding van zien en de spreiding van voelen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(sd_seen, sd_felt)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your `r_both` the reliabilities of the two senses added up?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je `r_both` de betrouwbaarheden van de twee zintuigen bij elkaar opgeteld?"},
            "almost": {"en": "Right for the cases the check shows first, where touch has a spread of 2. But `{call}` gives `{got}`, and it should give `{want}`. Does your function work for another spread of touch?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met een spreiding van 2 voor voelen. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je functie ook voor een andere spreiding van voelen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return round(1 / r_both ** 0.5, 3)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return round(1 / r_both ** 0.5, 3)`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: is the combination ever less sharp than the sharper sense alone?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: is de combinatie ooit minder scherp dan het scherpste zintuig apart?"},
        },
    ),
}

# The lesson is done when these are correct. "noise" is the choice question at the end.
REQUIRED = ["combine", "combined_sd", "noise"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("combine", _C_START, "empty", None),
    ("combine", "", "empty", None),
    ("combine", _C, "correct", None),
    ("combine", _cg("r_seen / (r_felt + r_seen)"), "correct", None),
    ("combine", _cg("1 / (1 + r_felt / r_seen)"), "correct", None),
    ("combine", _cg("sd_felt ** 2 / (sd_seen ** 2 + sd_felt ** 2)"), "correct", None),
    ("combine", _C_FLIP, "wrong", "flip"),
    ("combine", _C_SPREAD, "wrong", "spread"),
    ("combine", _C_HALF, "wrong", "half"),
    ("combine", _C_SHARE, "wrong", "share"),
    ("combine", _C_COPY, "almost", None),
    ("combine", _cg("r_seen - r_felt"), "wrong", None),
    ("combine", _cg("r_seen / (r_seen + r_flet)"), "error", None),
    ("combine", _C.replace("def combine(seen, felt, sd_seen, sd_felt):", "def combine(seen, felt):"), "error", "arguments"),
    ("combine", _C.replace(_C_END, "    if w_seen < 0:\n    " + _C_END), "wrong", "unreached"),
    ("combine", _C.replace(_C_END, "    result = round(w_seen * seen + w_felt * felt, 2)\n"), "wrong", "no-return"),
    ("combine", _C.replace(_C_END, "    print(round(w_seen * seen + w_felt * felt, 2))\n"), "wrong", "prints"),
    ("combine", _C.replace(_C_END, "    extra = ...\n" + _C_END), "wrong", "dots-left"),
    ("combine", "x = 1\n", "wrong", "no-function"),
    ("combined_sd", _S_START, "empty", None),
    ("combined_sd", "", "empty", None),
    ("combined_sd", _S, "correct", None),
    ("combined_sd", _sg("r_felt + r_seen"), "correct", None),
    ("combined_sd", _sg("1 / sd_seen ** 2 + 1 / sd_felt ** 2"), "correct", None),
    ("combined_sd", _S_MEAN, "wrong", "mean"),
    ("combined_sd", _S_TIMES, "wrong", "times"),
    ("combined_sd", _S_SPREADS, "wrong", "spreads"),
    ("combined_sd", _S_ONE, "wrong", "one"),
    ("combined_sd", _S_TOUCH, "almost", None),
    ("combined_sd", _sg("r_seen + 1"), "wrong", None),
    ("combined_sd", _sg("r_seen + r_flet"), "error", None),
    ("combined_sd", _S.replace("def combined_sd(sd_seen, sd_felt):", "def combined_sd(sd_seen):"), "error", "arguments"),
    ("combined_sd", _S.replace(_S_END, "    if r_both < 0:\n    " + _S_END), "wrong", "unreached"),
    ("combined_sd", _S.replace(_S_END, "    result = round(1 / r_both ** 0.5, 3)\n"), "wrong", "no-return"),
    ("combined_sd", _S.replace(_S_END, "    print(round(1 / r_both ** 0.5, 3))\n"), "wrong", "prints"),
    ("combined_sd", _S.replace(_S_END, "    extra = ...\n" + _S_END), "wrong", "dots-left"),
    ("combined_sd", "x = 1\n", "wrong", "no-function"),
]
