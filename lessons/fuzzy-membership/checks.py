# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson fuzzy-membership: temperature as a linguistic variable with the terms cold, mild and warm, a
triangle as a membership function, AND as the minimum or the product (two t-norms), OR as the maximum, NOT as one
minus the degree, and the hedges very (the square) and somewhat (the square root); triangle, combine and not_very,
the functions the learner writes, and their pictures.

Cold is 1 at 8 °C or colder and 0 at 16 °C or warmer, mild a triangle from 10 °C over 18 °C to 26 °C, and warm 0 at
18 °C or colder and 1 at 28 °C or warmer, as in the lesson fuzzy-sets. The code and the pictures are the course's
own."""
import ast
import contextlib
import copy
import html
import io
import math

import numpy as np

from everything_ai import chart, check, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the terms of the linguistic variable temperature ------------------------------------------------------------------

MILD = (10, 18, 26)        # the triangle of mild: 0 at 10 °C, 1 at 18 °C, 0 at 26 °C
HERE = 22                  # the temperature of the examples
TEMPS = tuple(range(8, 35))   # the temperatures of the block where the learner sets one


def triangle(x, a, b, c):
    """The course's solution of exercise 1: a triangle that is 0 at a, 1 at b and 0 at c."""
    rising = (x - a) / (b - a)
    falling = (c - x) / (c - b)
    return max(min(rising, falling), 0)


def combine(a, b):
    """The course's solution of exercise 2: AND as the minimum and as the product, OR as the maximum, and NOT a."""
    and_min = min(a, b)
    and_product = a * b
    or_max = max(a, b)
    not_a = 1 - a
    return and_min, and_product, or_max, not_a


def not_very(degrees):
    """The course's solution of exercise 3: not very, one minus the square of every degree."""
    very = degrees ** 2
    return 1 - very


def cold(t: float) -> float:
    return max(min((16 - t) / 8, 1.0), 0.0)


def mild(t: float) -> float:
    return float(triangle(t, *MILD))


def warm(t: float) -> float:
    return max(min((t - 18) / 10, 1.0), 0.0)


# --- words and drawing -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def number(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text: a decimal comma in Dutch, and a real minus sign."""
    out = f"{x + 0.0:.{digits}f}".replace("-", "−")
    out = out[1:] if out.startswith("−") and set(out[1:]) <= set("0.") else out   # no "−0.00"
    return out.replace(".", ",") if lang == "nl" else out


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


WORDS = {
    "en": {"temp": "temperature (°C)", "degree": "degree", "cold": "cold", "mild": "mild", "warm": "warm",
           "very": "very warm", "somewhat": "somewhat warm", "not_very": "not very warm",
           "and_min": "AND (min)", "and_product": "AND (product)", "or_max": "OR",
           "not_mild": "not mild"},
    "nl": {"temp": "temperatuur (°C)", "degree": "graad", "cold": "koud", "mild": "mild", "warm": "warm",
           "very": "heel warm", "somewhat": "enigszins warm", "not_very": "niet heel warm",
           "and_min": "EN (min)", "and_product": "EN (product)", "or_max": "OF",
           "not_mild": "niet mild"},
}

CURVE = tuple(8 + k * 0.25 for k in range(105))   # 8 to 34 °C in steps of a quarter degree


def _temp_panel(lang: str) -> chart.Panel:
    w = WORDS[lang]
    return chart.Panel((8, 34), (-0.06, 1.14), xlabel=w["temp"], ylabel=w["degree"], xticks=[10, 15, 20, 25, 30],
                       yticks=[0, 0.5, 1])


def _terms(p: chart.Panel, lang: str, role: str = "ink-3", width: float = 1.4) -> None:
    """The three terms of temperature, with their names."""
    w = WORDS[lang]
    p.line([8, 16, 34], [1, 0, 0], role, width)
    p.line([8, MILD[0], MILD[1], MILD[2], 34], [0, 0, 1, 0, 0], role, width)
    p.line([8, 18, 28, 34], [0, 0, 1, 1], role, width)
    p.text(8.4, 1.05, w["cold"], "ink-2", anchor="start")
    p.text(16.6, 1.05, w["mild"], "ink-2", anchor="start")
    p.text(29, 1.05, w["warm"], "ink-2", anchor="start")


def _clipped(v: float) -> float:
    return min(max(v, -0.05), 1.12)


IDEA_TEXT = {
    "en": {"title": "Temperature: three terms and a hedge",
           "alt": "Three blue curves over the temperature from 8 to 34 °C: cold falls from 1 at 8 °C to 0 at 16 °C, mild is a triangle from 10 °C over 18 °C to 26 °C, and warm climbs from 0 at 18 °C to 1 at 28 °C. A dashed blue curve below warm: very warm, the square of warm.",
           "note": "Blue: the membership functions of cold, mild and warm. Dashed: very warm, the square of warm. At 22 °C, mild is 0.50, warm 0.40 and very warm 0.16; cold is 0."},
    "nl": {"title": "Temperatuur: drie termen en een hedge",
           "alt": "Drie blauwe lijnen over de temperatuur van 8 tot 34 °C: koud daalt van 1 bij 8 °C naar 0 bij 16 °C, mild is een driehoek van 10 °C via 18 °C naar 26 °C, en warm klimt van 0 bij 18 °C naar 1 bij 28 °C. Een gestreepte blauwe lijn onder warm: heel warm, het kwadraat van warm.",
           "note": "Blauw: de lidmaatschapsfuncties van koud, mild en warm. Gestreept: heel warm, het kwadraat van warm. Bij 22 °C is mild 0,50, warm 0,40 en heel warm 0,16; koud is 0."},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    p = _temp_panel(lang)
    _terms(p, lang, "pred", 2.2)
    p.line(list(CURVE), [warm(x) ** 2 for x in CURVE], "pred", 1.8, dashed=True)
    p.line([HERE, HERE], [-0.06, 1.0], "ink-3", 1.0, dashed=True)
    p.points([HERE] * 3, [mild(HERE), warm(HERE), warm(HERE) ** 2], "pred", r=4.2)
    return yours.figure(t["title"], _svg([p], t["alt"], lang) + _note(t["note"]), alt=t["title"])


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds: float = PICTURE_SECONDS):
    """make() within a time limit, with what it prints thrown away; _SLOW when the time runs out, _STOPPED when it
    stops with an error."""
    from everything_ai.check import Timeout, with_time_limit
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return with_time_limit(make, max(seconds, 0.05))
    except Timeout:
        return _SLOW
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


def _finite(v) -> float | None:
    """v as a finite float, or None."""
    if isinstance(v, bool):
        return None
    try:
        x = float(v)
    except Exception:   # noqa: BLE001
        return None
    return x if math.isfinite(x) else None


def _four(v) -> tuple | None:
    """v as four finite floats, or None."""
    if not isinstance(v, (tuple, list)) or len(v) != 4:
        return None
    out = tuple(_finite(x) for x in v)
    return None if None in out else out


def _array_of(fn, values) -> list | None:
    """The learner's not_very of an array, as a list of finite floats of the same length, or None."""
    try:
        got = fn(np.array(values, dtype=float))
        out = [_finite(v) for v in np.asarray(got, dtype=float).ravel()]
    except Exception:   # noqa: BLE001
        return None
    return out if len(out) == len(values) and None not in out else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "triangle": {"title": "Your triangle as mild",
                     "alt": "A blue line: your triangle with 10, 18 and 26 for every temperature from 8 to 34 °C, between the gray curves of cold and warm; dots at 14 and 22 °C.",
                     "head": "Blue: your `triangle(t, 10, 18, 26)`, the term mild. Gray: cold and warm.",
                     "say": "Your triangle gives {a} at 14 °C, {b} at 18 °C and {c} at 22 °C.",
                     "none": "Your `triangle` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "combine": {"title": "Your combine for mild and warm",
                    "alt": "Two blue lines over the temperature: your AND of mild and warm with the minimum (solid) and with the product (dashed), under the gray curves of mild and warm.",
                    "head": "For every temperature, your `combine(mild, warm)`: solid blue is AND as the minimum, dashed blue AND as the product. Gray: mild and warm.",
                    "say": "At 22 °C, mild is 0.50 and warm 0.40: your AND gives {a} with the minimum and {b} with the product, your OR {c}, and NOT mild {d}.",
                    "none": "Your `combine` stops with an error, takes too long or gives no four numbers: there is nothing to draw yet."},
        "not_very": {"title": "Your not_very for warm",
                     "alt": "A blue line: your not_very of warm for every temperature from 8 to 34 °C; gray: warm, and dashed gray: very warm.",
                     "head": "Blue: your `not_very` of the degrees of warm. Gray: warm; dashed: very warm, the square of warm.",
                     "say": "At 22 °C warm is 0.40 and very warm 0.16; your not very warm gives {a}. At 28 °C it gives {b}.",
                     "none": "Your `not_very` stops with an error, takes too long or gives no array of numbers: there is nothing to draw yet."},
    },
    "nl": {
        "triangle": {"title": "Je driehoek als mild",
                     "alt": "Een blauwe lijn: je driehoek met 10, 18 en 26 voor elke temperatuur van 8 tot 34 °C, tussen de grijze lijnen van koud en warm; punten bij 14 en 22 °C.",
                     "head": "Blauw: je `triangle(t, 10, 18, 26)`, de term mild. Grijs: koud en warm.",
                     "say": "Je driehoek geeft {a} bij 14 °C, {b} bij 18 °C en {c} bij 22 °C.",
                     "none": "Je `triangle` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "combine": {"title": "Je EN, OF en NIET voor mild en warm",
                    "alt": "Twee blauwe lijnen over de temperatuur: je EN van mild en warm met het minimum (doorgetrokken) en met het product (gestreept), onder de grijze lijnen van mild en warm.",
                    "head": "Voor elke temperatuur je `combine(mild, warm)`: doorgetrokken blauw is EN als het minimum, gestreept blauw EN als het product. Grijs: mild en warm.",
                    "say": "Bij 22 °C is mild 0,50 en warm 0,40: je EN geeft {a} met het minimum en {b} met het product, je OF {c}, en NIET mild {d}.",
                    "none": "Je `combine` stopt met een fout, duurt te lang of geeft geen vier getallen: er valt nog niets te tekenen."},
        "not_very": {"title": "Je not_very voor warm",
                     "alt": "Een blauwe lijn: je not_very van warm voor elke temperatuur van 8 tot 34 °C; grijs: warm, en gestreept grijs: heel warm.",
                     "head": "Blauw: je `not_very` van de graden van warm. Grijs: warm; gestreept: heel warm, het kwadraat van warm.",
                     "say": "Bij 22 °C is warm 0,40 en heel warm 0,16; je niet heel warm geeft {a}. Bij 28 °C geeft je functie {b}.",
                     "none": "Je `not_very` stopt met een fout, duurt te lang of geeft geen array met getallen: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def triangle_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["triangle"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(t, *MILD)) for t in CURVE])
    at = _call(lambda: [_finite(fn(t, *MILD)) for t in (14, 18, 22)])
    if not isinstance(got, list) or None in got or not isinstance(at, list) or None in at:
        return _none(w, head)
    p = _temp_panel(lang)
    p.line([8, 16, 34], [1, 0, 0], "ink-3", 1.4)
    p.line([8, 18, 28, 34], [0, 0, 1, 1], "ink-3", 1.4)
    p.line(list(CURVE), [_clipped(v) for v in got], "pred", 2.4)
    p.points([14, 22], [_clipped(at[0]), _clipped(at[2])], "pred", r=4.6)
    say = w["say"].format(a=number(at[0], lang), b=number(at[1], lang), c=number(at[2], lang))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def combine_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["combine"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_four(fn(mild(t), warm(t))) for t in CURVE])
    at = _call(lambda: _four(fn(mild(HERE), warm(HERE))))
    if not isinstance(got, list) or None in got or not isinstance(at, tuple):
        return _none(w, head)
    p = _temp_panel(lang)
    p.line([8, MILD[0], MILD[1], MILD[2], 34], [0, 0, 1, 0, 0], "ink-3", 1.4)
    p.line([8, 18, 28, 34], [0, 0, 1, 1], "ink-3", 1.4)
    p.line(list(CURVE), [_clipped(v[0]) for v in got], "pred", 2.4)
    p.line(list(CURVE), [_clipped(v[1]) for v in got], "pred", 1.8, dashed=True)
    say = w["say"].format(**{k: number(v, lang) for k, v in zip("abcd", at)})
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def not_very_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["not_very"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    degrees = [warm(t) for t in CURVE]
    got = _call(lambda: _array_of(fn, degrees))
    at = _call(lambda: _array_of(fn, [warm(HERE), warm(28)]))
    if not isinstance(got, list) or not isinstance(at, list):
        return _none(w, head)
    p = _temp_panel(lang)
    p.line(list(CURVE), degrees, "ink-3", 1.4)
    p.line(list(CURVE), [d ** 2 for d in degrees], "ink-3", 1.4, dashed=True)
    p.line(list(CURVE), [_clipped(v) for v in got], "pred", 2.4)
    p.points([HERE], [_clipped(at[0])], "pred", r=4.6)
    say = w["say"].format(a=number(at[0], lang), b=number(at[1], lang))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


# --- the block where the learner sets the temperature --------------------------------------------------------------

_LEARNER: dict = {}


def learner_fn(key: str, text):
    """The learner's function of an exercise, once it passes its check; else None. Kept per text."""
    if text is MISSING or not isinstance(text, str):
        return None
    if (key, text) not in _LEARNER:
        ex = EXERCISES[key]
        fn = None
        if ex.check(text).state == "correct":
            fn = check.run_code(text, dict(ex.names)).names.get(ex.function)
        if len(_LEARNER) > 32:
            _LEARNER.clear()
        _LEARNER[(key, text)] = fn if callable(fn) else None
    return _LEARNER[(key, text)]


def _temp(v) -> int:
    """A slider's value as one of TEMPS; HERE for anything else."""
    x = _finite(v)
    if x is None:
        return HERE
    return min(TEMPS, key=lambda s: abs(s - x))


ROWS = ("cold", "mild", "warm", "very", "somewhat", "not_very", "and_min", "and_product", "or_max")

EXPLORE_TEXT = {
    "en": {"title": "Every word at {t} °C",
           "alt": "The three terms cold, mild and warm over the temperature, with a dashed line at the chosen temperature, and below them a blue bar for every word and combination: how well it fits that temperature.",
           "head": "Top: cold, mild and warm, with a dashed line at {t} °C. Bottom: how well each word fits {t} °C, and AND and OR of mild and warm.",
           "course": "Worked out with the course's functions; once your `triangle`, `combine` and `not_very` pass their checks, the picture uses them.",
           "yours": "Worked out with your `triangle`, `combine` and `not_very`."},
    "nl": {"title": "Elk woord bij {t} °C",
           "alt": "De drie termen koud, mild en warm over de temperatuur, met een gestreepte lijn bij de gekozen temperatuur, en daaronder een blauwe staaf voor elk woord en elke combinatie: hoe goed het woord bij deze temperatuur past.",
           "head": "Boven: koud, mild en warm, met een gestreepte lijn bij {t} °C. Onder: hoe goed elk woord bij {t} °C past, en EN en OF van mild en warm.",
           "course": "Berekend met de functies van de course. Komen je eigen `triangle`, `combine` en `not_very` door de check, dan gebruikt de afbeelding je eigen functies.",
           "yours": "Berekend met je `triangle`, `combine` en `not_very`."},
}


def degrees_at(t: float, triangle_fn=None, combine_fn=None, not_very_fn=None) -> tuple:
    """Every row of the explore block at t, and whether the learner's functions made them."""
    def make(tri, com, nv):
        m = _finite(tri(t, *MILD))
        w_ = warm(t)
        both = _four(com(m, w_)) if m is not None else None
        nv_ = _array_of(nv, [w_])
        if m is None or both is None or nv_ is None:
            return None
        return {"cold": cold(t), "mild": m, "warm": w_, "very": w_ ** 2, "somewhat": w_ ** 0.5,
                "not_very": nv_[0], "and_min": both[0], "and_product": both[1], "or_max": both[2]}
    if None not in (triangle_fn, combine_fn, not_very_fn):
        got = _call(lambda: make(triangle_fn, combine_fn, not_very_fn))
        if isinstance(got, dict):
            return got, True
    return make(triangle, combine, not_very), False


def explore_html(t, lang: str, triangle_fn=None, combine_fn=None, not_very_fn=None) -> str:
    lang = _lang(lang)
    w, words = EXPLORE_TEXT[lang], WORDS[lang]
    t = _temp(t)
    values, mine = degrees_at(t, triangle_fn, combine_fn, not_very_fn)
    top = _temp_panel(lang)
    _terms(top, lang, "ink-3", 1.6)
    top.line([t, t], [-0.06, 1.0], "pred", 1.6, dashed=True)
    bars = chart.Panel((-1.25, 1.18), (0.3, len(ROWS) + 0.7), xticks=[], yticks=[])
    for k, key in enumerate(ROWS):
        y = len(ROWS) - k
        v = values[key]
        bars.text(-1.22, y - 0.2, words[key], "ink-2", anchor="start")
        bars.rect(0, y - 0.32, 0.02, y + 0.32, "ink-3", solid=True)
        if v > 0:
            bars.rect(0, y - 0.32, min(v, 1.0), y + 0.32, "pred", solid=True)
        bars.text(min(max(v, 0.0), 1.0) + 0.03, y - 0.2, number(v, lang), "ink-2", anchor="start")
    body = (_note(w["head"].format(t=t)) + _svg([top], w["alt"], lang, height=200)
            + _svg([bars], w["alt"], lang, height=300) + _note(w["yours"] if mine else w["course"]))
    title = w["title"].format(t=t)
    return yours.figure(title, body, alt=title)


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["triangle", "combine", "not_very", "pick_and", "add_up"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


def _value(v) -> str:
    """A value the way code writes it, numbers rounded to six decimals."""
    if isinstance(v, (list, tuple)):
        inner = ", ".join(_value(x) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, (float, np.floating)):
        return repr(round(float(v), 6) + 0.0)
    if isinstance(v, np.integer):
        return repr(int(v))
    if isinstance(v, np.ndarray):
        return "array(" + _value(v.round(6).tolist()) + ")" if v.size <= 12 else "array of " + str(v.shape)
    return repr(v)


def _as_tuple(v):
    """Four values in a list count as the same four values in a tuple."""
    return tuple(v) if isinstance(v, list) else v


def _show(v):
    out = _value(v)
    return out if len(out) <= 300 else out[:300] + "…"


def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: triangle. Mild on both sides of its top, then the top, both feet, below and above, and a lopsided triangle
TRIANGLE_CASES = [(14, 10, 18, 26), (22, 10, 18, 26), (18, 10, 18, 26), (10, 10, 18, 26), (26, 10, 18, 26),
                  (5, 10, 18, 26), (30, 10, 18, 26), (2, 0, 5, 6), (5.5, 0, 5, 6)]
_T_START = ("def triangle(x, a, b, c):\n"
            "    rising = ...                         # 0 at a, 1 at b\n"
            "    falling = ...                        # 1 at b, 0 at c\n"
            "    return max(min(rising, falling), 0)  # the lower side, and never below 0\n")
_T = (_T_START.replace("rising = ...", "rising = (x - a) / (b - a)")
      .replace("falling = ...", "falling = (c - x) / (c - b)"))
_T_SAME = _T.replace("(c - x) / (c - b)", "(c - x) / (b - a)")
_T_WHOLE = _T.replace("(x - a) / (b - a)", "(x - a) / (c - a)")
_T_SIGN = _T.replace("(c - x) / (c - b)", "(x - c) / (c - b)")
_T_DOWN = _T.replace("(x - a) / (b - a)", "(b - x) / (b - a)")

# exercise 2: combine. Warm and mild at 22 °C, then the other way around, false and true, true and true, two equal
# degrees, and two far apart
COMBINE_CASES = [(0.4, 0.5), (0.5, 0.4), (0, 1), (1, 1), (0.7, 0.7), (0.9, 0.2)]
_C_START = ("def combine(a, b):\n"
            "    and_min = ...       # AND as the minimum\n"
            "    and_product = ...   # AND as the product, another t-norm\n"
            "    or_max = ...        # OR as the maximum\n"
            "    not_a = ...         # NOT a: one minus the degree\n"
            "    return and_min, and_product, or_max, not_a\n")
_C = (_C_START.replace("and_min = ...", "and_min = min(a, b)").replace("and_product = ...", "and_product = a * b")
      .replace("or_max = ...", "or_max = max(a, b)").replace("not_a = ...", "not_a = 1 - a"))
_C_SWAP = _C.replace("and_min = min(a, b)", "and_min = max(a, b)").replace("or_max = max(a, b)", "or_max = min(a, b)")
_C_NOT_B = _C.replace("not_a = 1 - a", "not_a = 1 - b")
_C_SUM = _C.replace("or_max = max(a, b)", "or_max = a + b")
_C_MEAN = _C.replace("and_product = a * b", "and_product = (a + b) / 2")

# exercise 3: not_very. Four degrees, then one, a table of two rows, two fully true ones, and a small one
_DEGREES = "np.array([0, 0.4, 0.7, 1])"
VERY_CASES = [(_Val(_DEGREES, np.array([0, 0.4, 0.7, 1])),), (_Val("np.array([0.5])", np.array([0.5])),),
              (_Val("np.array([[0.2, 0.9], [0.3, 0.6]])", np.array([[0.2, 0.9], [0.3, 0.6]])),),
              (_Val("np.array([1.0, 1.0])", np.array([1.0, 1.0])),), (_Val("np.array([0.1])", np.array([0.1])),)]
_V_START = ("def not_very(degrees):\n"
            "    very = ...   # the hedge very: the square of every degree\n"
            "    return ...   # NOT very: one minus that\n")
_V = _V_START.replace("very = ...", "very = degrees ** 2").replace("return ...", "return 1 - very")
_V_ORDER = _V.replace("very = degrees ** 2", "very = (1 - degrees) ** 2").replace("return 1 - very", "return very")
_V_ROOT = _V.replace("degrees ** 2", "degrees ** 0.5")
_V_TWICE = _V.replace("degrees ** 2", "degrees * 2")
_V_VERY = _V.replace("return 1 - very", "return very")

EXERCISES = {
    "triangle": FunctionBox(
        name="triangle",
        picture=triangle_picture,
        function="triangle",
        start=_T_START,
        solution=_T,
        show=_show,
        visible=TRIANGLE_CASES[:2],
        hidden=TRIANGLE_CASES[2:],
        first=[_DOTS],
        mistakes=[
            Mistake("same", wrong=_T_SAME, state="almost",
                    en="Right for mild. But `{call}` gives {got}, and it should give {want}: your falling side divides by `b - a`, the width of the rising side. In a lopsided triangle the two sides differ; how far is it from the top `b` to the foot `c`?",
                    nl="Goed voor mild. Maar `{call}` geeft {got}, en het moet {want} zijn: je dalende kant deelt door `b - a`, de breedte van de stijgende kant. In een scheve driehoek verschillen de twee kanten; hoe ver is het van de top `b` naar de voet `c`?"),
            Mistake("whole", wrong=_T_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your rising side divides by `c - a`, the whole triangle, so it reaches 1 only at the far foot. Where should the rising side reach 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stijgende kant deelt door `c - a`, de hele driehoek, en komt pas bij de verre voet op 1. Waar moet de stijgende kant 1 worden?"),
            Mistake("sign", wrong=_T_SIGN,
                    en="`{call}` gives {got}, and it should give {want}: `x - c` is below 0 for every `x` inside the triangle, so the lower side is always below 0. The falling side is 1 at `b` and 0 at `c`; what do you take away from what?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `x - c` ligt onder 0 voor elke `x` in de driehoek, en dan ligt de laagste kant altijd onder 0. De dalende kant is 1 bij `b` en 0 bij `c`; wat trek je van wat af?"),
            Mistake("down", wrong=_T_DOWN,
                    en="`{call}` gives {got}, and it should give {want}: your rising side goes down, from 1 at `a` to 0 at `b`. It should start at 0 at `a`; what do you take away from `x`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stijgende kant gaat omlaag, van 1 bij `a` naar 0 bij `b`. De kant moet bij `a` op 0 beginnen; wat trek je van `x` af?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the rising side from `a` to `b`, and the falling side from `b` to `c`.",
                      "nl": "Vervang de twee keer `...`: de stijgende kant van `a` naar `b`, en de dalende kant van `b` naar `c`."},
            "arguments": {"en": "The check calls `{call}`, with four values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(x, a, b, c)`?",
                          "nl": "De check roept `{call}` aan, met vier waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x, a, b, c)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `rising` 0 at `a` and 1 at `b`, and `falling` 1 at `b` and 0 at `c`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `rising` 0 bij `a` en 1 bij `b`, en `falling` 1 bij `b` en 0 bij `c`?"},
            "almost": {"en": "Right for mild. But `{call}` gives {got}, and it should give {want}. Does your function work for any triangle, also a lopsided one?",
                       "nl": "Goed voor mild. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke driehoek, ook een scheve?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: mild is 0.5 at 14 °C and at 22 °C, 1 at 18 °C, and 0 from 26 °C on, and a lopsided triangle works too. In the picture, your triangle sits between cold and warm.",
                        "nl": "Goed: mild is 0,5 bij 14 °C en bij 22 °C, 1 bij 18 °C, en 0 vanaf 26 °C, en een scheve driehoek werkt ook. In de afbeelding staat je driehoek tussen koud en warm."},
        },
    ),
    "combine": FunctionBox(
        name="combine",
        picture=combine_picture,
        function="combine",
        start=_C_START,
        solution=_C,
        show=_show,
        collect=_as_tuple,
        visible=COMBINE_CASES[:1],
        hidden=COMBINE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swap", wrong=_C_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: your AND takes the larger degree and your OR the smaller. Warm and mild can only be as true as the less true of the two; which one is that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je EN neemt de grootste graad en je OF de kleinste. Warm en mild samen kan hooguit zo waar zijn als de minst ware van de twee; welke is dat?"),
            Mistake("not-b", wrong=_C_NOT_B,
                    en="`{call}` gives {got}, and it should give {want}: your NOT turns `b` around, not `a`. Which name holds the degree that NOT a turns around?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je NIET draait `b` om, en niet `a`. Welke naam bevat de graad voor NIET a?"),
            Mistake("sum", wrong=_C_SUM,
                    en="`{call}` gives {got}, and it should give {want}: OR as the sum can go above 1, and a degree stops at 1. Which of the two degrees does OR keep?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: OF als de som kan boven 1 komen, en een graad stopt bij 1. Welke van de twee graden houdt OF?"),
            Mistake("mean", wrong=_C_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: the average lies between the two degrees, so AND would be truer than its weakest part. The second t-norm multiplies; what is `a` times `b`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gemiddelde ligt tussen de twee graden in, en dan is EN waarder dan het zwakste deel. De tweede t-norm vermenigvuldigt; wat is `a` keer `b`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the four `...`: the minimum, the product, the maximum, and one minus `a`.",
                      "nl": "Vervang de vier keer `...`: het minimum, het product, het maximum, en één min `a`."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(a, b)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(a, b)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Are the four values the minimum, the product, the maximum and one minus `a`, in that order?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zijn de vier waarden het minimum, het product, het maximum en één min `a`, in deze volgorde?"},
            "almost": {"en": "Right for 0.4 and 0.5. But `{call}` gives {got}, and it should give {want}. Does your function work for any two degrees?",
                       "nl": "Goed voor 0,4 en 0,5. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke twee graden?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give four numbers. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet vier getallen geven. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: for 0.4 and 0.5, AND gives 0.4 with the minimum and 0.2 with the product, OR gives 0.5, and NOT a gives 0.6. In the picture, the product lies below the minimum everywhere.",
                        "nl": "Goed: voor 0,4 en 0,5 geeft EN 0,4 met het minimum en 0,2 met het product, OF geeft 0,5, en NIET a geeft 0,6. In de afbeelding ligt het product overal onder het minimum."},
        },
    ),
    "not_very": FunctionBox(
        name="not_very",
        picture=not_very_picture,
        function="not_very",
        start=_V_START,
        solution=_V,
        show=_show,
        visible=VERY_CASES[:1],
        hidden=VERY_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("order", wrong=_V_ORDER,
                    en="`{call}` gives {got}, and it should give {want}: that is very not warm, the square of NOT. Not very warm takes NOT of very warm; which step comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is heel niet warm, het kwadraat van NIET. Niet heel warm neemt NIET van heel warm; welke stap komt eerst?"),
            Mistake("root", wrong=_V_ROOT,
                    en="`{call}` gives {got}, and it should give {want}: the square root is the hedge somewhat, not very. Which power makes a degree smaller?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de wortel is de hedge enigszins, en niet heel. Welke macht maakt een graad kleiner?"),
            Mistake("twice", wrong=_V_TWICE,
                    en="`{call}` gives {got}, and it should give {want}: `degrees * 2` doubles every degree, and can go above 1. The square is a degree times itself; how do you write that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `degrees * 2` verdubbelt elke graad, en kan boven 1 komen. Het kwadraat is een graad keer zichzelf; hoe schrijf je dat?"),
            Mistake("very", wrong=_V_VERY,
                    en="`{call}` gives {got}, and it should give {want}: that is very warm itself, without NOT. What does NOT do to a degree?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is heel warm zelf, zonder NIET. Wat doet NIET met een graad?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the square of every degree, and one minus that.",
                      "nl": "Vervang de twee keer `...`: het kwadraat van elke graad, en één min dat kwadraat."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(degrees)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(degrees)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `very` hold the square of every degree, and does your function give one minus `very`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `very` het kwadraat van elke graad, en geeft je functie één min `very`?"},
            "almost": {"en": "Right for the four degrees. But `{call}` gives {got}, and it should give {want}. Does your function work for any array of degrees, of any shape?",
                       "nl": "Goed voor de vier graden. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke array met graden, van elke vorm?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give an array. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een array zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: 0.4 becomes 0.16 when very, so not very gives 0.84, and 0.7 gives 0.51. In the picture, not very warm stays high long after warm has begun.",
                        "nl": "Goed: 0,4 wordt 0,16 met heel, en niet heel geeft 0,84, en 0,7 geeft 0,51. In de afbeelding blijft niet heel warm lang hoog, ook als warm al begonnen is."},
        },
    ),
}

CASES = [
    ("triangle", _T_START, "empty", None),
    ("triangle", _T, "correct", None),
    ("triangle", _T_SAME, "almost", "same"),
    ("triangle", _T_WHOLE, "wrong", "whole"),
    ("triangle", _T_SIGN, "wrong", "sign"),
    ("triangle", _T_DOWN, "wrong", "down"),
    ("triangle", "def triangle(x, a, b, c):\n    return max(min((x - a) / (b - a), (c - x) / (c - b)), 0)\n", "correct",
     None),
    ("triangle", "def triangle(x, a, b, c):\n    if x <= a or x >= c:\n        return 0\n    if x <= b:\n"
                 "        return (x - a) / (b - a)\n    return (c - x) / (c - b)\n", "correct", None),
    ("triangle", _T_START.replace("rising = ...", "rising = (x - a) / (b - a)"), "wrong", "dots-left"),
    ("triangle", "def triangle(x, a, b, c):\n    return 0.5\n", "almost", None),
    ("triangle", _T.replace("(x - a) / (b - a)", "(x - a) / (b - a) * 2"), "wrong", None),
    ("combine", _C_START, "empty", None),
    ("combine", _C, "correct", None),
    ("combine", _C_SWAP, "wrong", "swap"),
    ("combine", _C_NOT_B, "wrong", "not-b"),
    ("combine", _C_SUM, "wrong", "sum"),
    ("combine", _C_MEAN, "wrong", "mean"),
    ("combine", "def combine(a, b):\n    return min(a, b), a * b, max(a, b), 1 - a\n", "correct", None),
    ("combine", "def combine(a, b):\n    return [min(a, b), a * b, max(a, b), 1 - a]\n", "correct", None),
    ("combine", "def combine(a, b):\n    return 0.4, 0.2, 0.5, 0.6\n", "almost", None),
    ("combine", _C.replace("not_a = 1 - a", "not_a = -a"), "wrong", None),
    ("not_very", _V_START, "empty", None),
    ("not_very", _V, "correct", None),
    ("not_very", _V_ORDER, "wrong", "order"),
    ("not_very", _V_ROOT, "wrong", "root"),
    ("not_very", _V_TWICE, "wrong", "twice"),
    ("not_very", _V_VERY, "wrong", "very"),
    ("not_very", _V.replace("degrees ** 2", "degrees * degrees"), "correct", None),
    ("not_very", "def not_very(degrees):\n    return 1 - degrees ** 2\n", "correct", None),
    ("not_very", "import numpy as np\n\n\ndef not_very(degrees):\n    return np.array([1, 0.84, 0.51, 0])\n", "almost",
     None),
    ("not_very", _V.replace("return 1 - very", "return 2 - very"), "wrong", None),
]
