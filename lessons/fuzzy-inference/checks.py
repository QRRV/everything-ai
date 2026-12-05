# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson fuzzy-inference: three fuzzy rules from the temperature to the speed of a fan (if cold, then
slow; if mild, then medium; if warm, then fast). In Mamdani inference every rule fires to the degree its condition
holds, cuts its output set off at that height, and the cut sets are joined with the maximum; in Sugeno inference every
rule gives a speed, and the answer is their average weighted by how strongly each rule fires. cut, join and sugeno,
the functions the learner writes, and their pictures.

Cold, mild and warm are those of the lesson fuzzy-membership. The output sets are over the speed from 0 to 100 %:
slow falls from 1 at 0 % to 0 at 50 %, medium is a triangle from 25 % over 50 % to 75 %, fast climbs from 0 at 50 %
to 1 at 100 %. The Sugeno rules give 10, 50 and 90 %. The code and the pictures are the course's own."""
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

# --- the rules ---------------------------------------------------------------------------------------------------------

HERE = 22                         # the temperature of the examples
TEMPS = tuple(range(8, 35))       # the temperatures of the block where the learner sets one
SPEEDS = np.arange(0, 101)        # the speeds of the fan, 0 to 100 %, in steps of 1 %
SLOW = np.clip((50 - SPEEDS) / 50, 0, 1)
MEDIUM = np.maximum(np.minimum((SPEEDS - 25) / 25, (75 - SPEEDS) / 25), 0)
FAST = np.clip((SPEEDS - 50) / 50, 0, 1)
RULE_SPEEDS = (10, 50, 90)        # what the three Sugeno rules give: slow, medium, fast


def cold(t: float) -> float:
    return max(min((16 - t) / 8, 1.0), 0.0)


def mild(t: float) -> float:
    return max(min((t - 10) / 8, (26 - t) / 8), 0.0)


def warm(t: float) -> float:
    return max(min((t - 18) / 10, 1.0), 0.0)


def strengths_at(t: float) -> np.ndarray:
    """How strongly the three rules fire at t: if cold, if mild, if warm."""
    return np.array([cold(t), mild(t), warm(t)])


def cut(shape, strength):
    """The course's solution of exercise 1: the output set cut off at the height strength."""
    cut_shape = shape.copy()                       # a copy: the course's set stays as it is
    cut_shape[cut_shape > strength] = strength     # every degree above strength becomes strength
    return cut_shape


def join(cuts):
    """The course's solution of exercise 2: the cut sets joined with the maximum, at every speed."""
    joined = np.zeros_like(cuts[0])                # nothing yet: 0 at every speed
    for cut_set in cuts:
        joined = np.maximum(joined, cut_set)       # the larger of the two degrees, at every speed
    return joined


def sugeno(strengths, speeds):
    """The course's solution of exercise 3: the speeds of the rules, averaged with how strongly each rule fires."""
    weighted = strengths * speeds                  # every rule's speed times how strongly it fires
    return weighted.sum() / strengths.sum()        # the weighted average


def cuts_at(t: float) -> list:
    """The three output sets, each cut off at how strongly its rule fires at t."""
    w = strengths_at(t)
    return [cut(SLOW, w[0]), cut(MEDIUM, w[1]), cut(FAST, w[2])]


def mamdani(t: float) -> np.ndarray:
    return join(cuts_at(t))


def sugeno_at(t: float) -> float:
    return float(sugeno(strengths_at(t), np.array(RULE_SPEEDS, dtype=float)))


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
    "en": {"temp": "temperature (°C)", "speed": "speed of the fan (%)", "degree": "degree", "cold": "cold",
           "mild": "mild", "warm": "warm", "slow": "slow", "medium": "medium", "fast": "fast", "sugeno": "Sugeno"},
    "nl": {"temp": "temperatuur (°C)", "speed": "snelheid van de ventilator (%)", "degree": "graad", "cold": "koud",
           "mild": "mild", "warm": "warm", "slow": "langzaam", "medium": "middel", "fast": "snel", "sugeno": "Sugeno"},
}

CURVE = tuple(8 + k * 0.25 for k in range(105))   # 8 to 34 °C in steps of a quarter degree


def _speed_panel(lang: str) -> chart.Panel:
    w = WORDS[lang]
    return chart.Panel((0, 100), (-0.06, 1.14), xlabel=w["speed"], ylabel=w["degree"], xticks=[0, 25, 50, 75, 100],
                       yticks=[0, 0.5, 1])


def _temp_panel(lang: str) -> chart.Panel:
    w = WORDS[lang]
    return chart.Panel((8, 34), (-0.06, 1.14), xlabel=w["temp"], ylabel=w["degree"], xticks=[10, 15, 20, 25, 30],
                       yticks=[0, 0.5, 1])


def _outputs(p: chart.Panel, lang: str, role: str = "ink-3", width: float = 1.4, dashed: bool = False) -> None:
    """The three output sets, slow, medium and fast, with their names."""
    w = WORDS[lang]
    p.line([0, 50, 100], [1, 0, 0], role, width, dashed=dashed)
    p.line([0, 25, 50, 75, 100], [0, 0, 1, 0, 0], role, width, dashed=dashed)
    p.line([0, 50, 100], [0, 0, 1], role, width, dashed=dashed)
    p.text(2, 1.06, w["slow"], "ink-2", anchor="start")
    p.text(50, 1.06, w["medium"], "ink-2")
    p.text(98, 1.06, w["fast"], "ink-2", anchor="end")


def _terms(p: chart.Panel, lang: str, role: str = "ink-3", width: float = 1.4) -> None:
    """The three terms of temperature, with their names."""
    w = WORDS[lang]
    p.line([8, 16, 34], [1, 0, 0], role, width)
    p.line([8, 10, 18, 26, 34], [0, 0, 1, 0, 0], role, width)
    p.line([8, 18, 28, 34], [0, 0, 1, 1], role, width)
    p.text(8.4, 1.05, w["cold"], "ink-2", anchor="start")
    p.text(16.6, 1.05, w["mild"], "ink-2", anchor="start")
    p.text(29, 1.05, w["warm"], "ink-2", anchor="start")


def _clipped(v: float) -> float:
    return min(max(v, -0.05), 1.12)


IDEA_TEXT = {
    "en": {"title": "Three rules at 22 °C",
           "alt": "The speed of a fan from 0 to 100 % with three gray output sets, slow, medium and fast. Medium is cut off at 0.5 and fast at 0.4; the blue shape is the two cut sets joined. A dashed blue line at 67.8 %: the Sugeno speed.",
           "note": "At 22 °C the rule for cold fires with 0, the rule for mild with 0.50 and the rule for warm with 0.40. Gray: the output sets. Blue: Mamdani, the cut sets joined with the maximum. Dashed: Sugeno, 67.8 %."},
    "nl": {"title": "Drie regels bij 22 °C",
           "alt": "De snelheid van een ventilator van 0 tot 100 % met drie grijze outputverzamelingen: langzaam, middel en snel. Middel is afgekapt op 0,5 en snel op 0,4; de blauwe vorm is de twee afgekapte verzamelingen samen. Een gestreepte blauwe lijn bij 67,8 %: de snelheid van Sugeno.",
           "note": "Bij 22 °C vuurt de regel voor koud met 0, de regel voor mild met 0,50 en de regel voor warm met 0,40. Grijs: de outputverzamelingen. Blauw: Mamdani, de afgekapte verzamelingen samengevoegd met het maximum. Gestreept: Sugeno, 67,8 %."},
}


def _sugeno_line(p: chart.Panel, speed: float, lang: str) -> None:
    p.line([speed, speed], [-0.06, 0.9], "pred", 1.8, dashed=True)
    p.text(speed, 0.96, WORDS[lang]["sugeno"], "ink-2")


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    p = _speed_panel(lang)
    _outputs(p, lang)
    shape = mamdani(HERE)
    p.area(list(SPEEDS), list(shape), "pred")
    p.line(list(SPEEDS), list(shape), "pred", 2.4)
    _sugeno_line(p, sugeno_at(HERE), lang)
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


def _shape(v) -> list | None:
    """v as a list of one finite float for every speed, or None."""
    try:
        out = [_finite(x) for x in np.asarray(v, dtype=float).ravel()]
    except Exception:   # noqa: BLE001
        return None
    return out if len(out) == len(SPEEDS) and None not in out else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "cut": {"title": "Your cut at 22 °C",
                "alt": "The speed of a fan with three gray output sets; in blue, your cut of each set at how strongly its rule fires at 22 °C: slow at 0, medium at 0.5 and fast at 0.4.",
                "head": "Blue: your `cut` of slow, medium and fast at 22 °C, at 0, 0.5 and 0.4. Gray: the sets themselves.",
                "say": "Your cut medium is {a} at 50 % and {b} at 30 %; your cut fast is {c} at 90 %.",
                "none": "Your `cut` stops with an error, takes too long or gives no array of 101 numbers: there is nothing to draw yet."},
        "join": {"title": "Your join at 22 °C",
                 "alt": "The speed of a fan with the three cut output sets at 22 °C as dashed gray lines, and in blue your joined shape.",
                 "head": "Blue: your `join` of the three cut sets at 22 °C. Dashed gray: the cut sets.",
                 "say": "Your joined shape is {a} at 50 %, {b} at 70 % and {c} at 90 %.",
                 "none": "Your `join` stops with an error, takes too long or gives no array of 101 numbers: there is nothing to draw yet."},
        "sugeno": {"title": "Your sugeno for every temperature",
                   "alt": "A blue line: your Sugeno speed of the fan for every temperature from 8 to 34 °C, with dots at 12, 22 and 28 °C.",
                   "head": "Blue: your `sugeno` with the rule speeds 10, 50 and 90 %, for every temperature.",
                   "say": "Your speed is {a} % at 12 °C, {b} % at 22 °C and {c} % at 28 °C.",
                   "none": "Your `sugeno` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
    },
    "nl": {
        "cut": {"title": "Je afgekapte verzamelingen bij 22 °C",
                "alt": "De snelheid van een ventilator met drie grijze outputverzamelingen; in blauw je afgekapte versie van elke verzameling, op de hoogte waarmee de regel bij 22 °C vuurt: langzaam op 0, middel op 0,5 en snel op 0,4.",
                "head": "Blauw: je `cut` van langzaam, middel en snel bij 22 °C, op 0, 0,5 en 0,4. Grijs: de verzamelingen zelf.",
                "say": "Je afgekapte middel is {a} bij 50 % en {b} bij 30 %; je afgekapte snel is {c} bij 90 %.",
                "none": "Je `cut` stopt met een fout, duurt te lang of geeft geen array met 101 getallen: er valt nog niets te tekenen."},
        "join": {"title": "Je samengevoegde vorm bij 22 °C",
                 "alt": "De snelheid van een ventilator met de drie afgekapte outputverzamelingen bij 22 °C als gestreepte grijze lijnen, en in blauw je samengevoegde vorm.",
                 "head": "Blauw: je `join` van de drie afgekapte verzamelingen bij 22 °C. Gestreept grijs: de afgekapte verzamelingen.",
                 "say": "Je samengevoegde vorm is {a} bij 50 %, {b} bij 70 % en {c} bij 90 %.",
                 "none": "Je `join` stopt met een fout, duurt te lang of geeft geen array met 101 getallen: er valt nog niets te tekenen."},
        "sugeno": {"title": "Je snelheid volgens Sugeno voor elke temperatuur",
                   "alt": "Een blauwe lijn: je snelheid van de ventilator volgens Sugeno voor elke temperatuur van 8 tot 34 °C, met punten bij 12, 22 en 28 °C.",
                   "head": "Blauw: je `sugeno` met de snelheden 10, 50 en 90 % van de regels, voor elke temperatuur.",
                   "say": "Je snelheid is {a} % bij 12 °C, {b} % bij 22 °C en {c} % bij 28 °C.",
                   "none": "Je `sugeno` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def cut_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["cut"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    strengths = strengths_at(HERE)
    got = _call(lambda: [_shape(fn(shape.copy(), float(s))) for shape, s in zip((SLOW, MEDIUM, FAST), strengths)])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    p = _speed_panel(lang)
    _outputs(p, lang)
    for shape in got:
        p.line(list(SPEEDS), [_clipped(v) for v in shape], "pred", 2.4)
    say = w["say"].format(a=number(got[1][50], lang), b=number(got[1][30], lang), c=number(got[2][90], lang))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def join_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["join"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    cuts = cuts_at(HERE)
    got = _call(lambda: _shape(fn(copy.deepcopy(cuts))))
    if not isinstance(got, list):
        return _none(w, head)
    p = _speed_panel(lang)
    _outputs(p, lang, "ink-3", 1.0)
    for one in cuts:
        p.line(list(SPEEDS), list(one), "ink-3", 1.6, dashed=True)
    p.area(list(SPEEDS), [min(max(v, 0.0), 1.12) for v in got], "pred")
    p.line(list(SPEEDS), [_clipped(v) for v in got], "pred", 2.4)
    say = w["say"].format(a=number(got[50], lang), b=number(got[70], lang), c=number(got[90], lang))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def _speed_of(fn, t: float) -> float | None:
    return _finite(fn(strengths_at(t), np.array(RULE_SPEEDS, dtype=float)))


def sugeno_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["sugeno"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_speed_of(fn, t) for t in CURVE])
    at = _call(lambda: [_speed_of(fn, t) for t in (12, HERE, 28)])
    if not isinstance(got, list) or None in got or not isinstance(at, list) or None in at:
        return _none(w, head)
    p = chart.Panel((8, 34), (-5, 110), xlabel=WORDS[lang]["temp"], ylabel=WORDS[lang]["speed"],
                    xticks=[10, 15, 20, 25, 30], yticks=[0, 50, 100])
    p.line(list(CURVE), [min(max(v, -4.0), 108.0) for v in got], "pred", 2.4)
    p.points([12, HERE, 28], [min(max(v, -4.0), 108.0) for v in at], "pred", r=4.6)
    say = w["say"].format(a=number(at[0], lang, 1), b=number(at[1], lang, 1), c=number(at[2], lang, 1))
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


EXPLORE_TEXT = {
    "en": {"title": "The fan at {t} °C",
           "alt": "Top: the terms cold, mild and warm over the temperature, with a dashed blue line at the chosen temperature. Bottom: the output sets of the fan, the blue shape of Mamdani, and a dashed blue line at the speed of Sugeno.",
           "head": "Top: cold, mild and warm at {t} °C. Bottom: the output sets in gray, Mamdani's joined shape in blue, and Sugeno's speed as a dashed line.",
           "fire": "The rules fire with {a} (cold), {b} (mild) and {c} (warm). Sugeno: {s} %.",
           "course": "Worked out with the course's functions; once your `cut`, `join` and `sugeno` pass their checks, the picture uses them.",
           "yours": "Worked out with your `cut`, `join` and `sugeno`."},
    "nl": {"title": "De ventilator bij {t} °C",
           "alt": "Boven: de termen koud, mild en warm over de temperatuur, met een gestreepte blauwe lijn bij de gekozen temperatuur. Onder: de outputverzamelingen van de ventilator, de blauwe vorm van Mamdani, en een gestreepte blauwe lijn bij de snelheid van Sugeno.",
           "head": "Boven: koud, mild en warm bij {t} °C. Onder: de outputverzamelingen in grijs, de samengevoegde vorm van Mamdani in blauw, en de snelheid van Sugeno als gestreepte lijn.",
           "fire": "De regels vuren met {a} (koud), {b} (mild) en {c} (warm). Sugeno: {s} %.",
           "course": "Berekend met de functies van de course. Komen je eigen `cut`, `join` en `sugeno` door de check, dan gebruikt de afbeelding je eigen functies.",
           "yours": "Berekend met je `cut`, `join` en `sugeno`."},
}


def inference_at(t: float, cut_fn=None, join_fn=None, sugeno_fn=None) -> tuple:
    """Mamdani's shape and Sugeno's speed at t, and whether the learner's functions made them."""
    def make(cu, jo, su):
        w = strengths_at(t)
        cuts = [cu(shape.copy(), float(s)) for shape, s in zip((SLOW, MEDIUM, FAST), w)]
        shape = _shape(jo([np.asarray(c, dtype=float) for c in cuts]))
        speed = _finite(su(w, np.array(RULE_SPEEDS, dtype=float)))
        if shape is None or speed is None:
            return None
        return shape, speed
    if None not in (cut_fn, join_fn, sugeno_fn):
        got = _call(lambda: make(cut_fn, join_fn, sugeno_fn))
        if isinstance(got, tuple):
            return got[0], got[1], True
    shape, speed = make(cut, join, sugeno)
    return shape, speed, False


def explore_html(t, lang: str, cut_fn=None, join_fn=None, sugeno_fn=None) -> str:
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    t = _temp(t)
    shape, speed, mine = inference_at(t, cut_fn, join_fn, sugeno_fn)
    strengths = strengths_at(t)
    top = _temp_panel(lang)
    _terms(top, lang, "ink-3", 1.6)
    top.line([t, t], [-0.06, 1.0], "pred", 1.6, dashed=True)
    top.points([t] * 3, list(strengths), "pred", r=4.2)
    bottom = _speed_panel(lang)
    _outputs(bottom, lang)
    bottom.area(list(SPEEDS), [min(max(v, 0.0), 1.12) for v in shape], "pred")
    bottom.line(list(SPEEDS), [_clipped(v) for v in shape], "pred", 2.4)
    _sugeno_line(bottom, min(max(speed, 0.0), 100.0), lang)
    fire = w["fire"].format(a=number(strengths[0], lang), b=number(strengths[1], lang), c=number(strengths[2], lang),
                            s=number(speed, lang, 1))
    body = (_note(w["head"].format(t=t)) + _svg([top], w["alt"], lang, height=200)
            + _svg([bottom], w["alt"], lang, height=230) + _note(fire) + _note(w["yours"] if mine else w["course"]))
    title = w["title"].format(t=t)
    return yours.figure(title, body, alt=title)


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["cut", "join", "sugeno", "fire_and", "compare"]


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
        if v.size <= 12:
            return "array(" + _value(v.round(6).tolist()) + ")"
        return "an array of " + str(v.size) + " numbers that starts with " + _value(v.round(6).tolist()[:4])[:-1] + ", …]"
    return repr(v)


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

_NAMES = {"np": np, "SPEEDS": SPEEDS, "SLOW": SLOW, "MEDIUM": MEDIUM, "FAST": FAST}

# exercise 1: cut. Medium and fast at 22 °C, then slow at 0 and at 1, four degrees, and a table of two rows
CUT_CASES = [(_Val("MEDIUM", MEDIUM), 0.5), (_Val("FAST", FAST), 0.4), (_Val("SLOW", SLOW), 0.0),
             (_Val("SLOW", SLOW), 1.0),
             (_Val("np.array([0.0, 0.3, 0.8, 1.0])", np.array([0.0, 0.3, 0.8, 1.0])), 0.6),
             (_Val("np.array([[0.2, 0.9], [0.5, 1.0]])", np.array([[0.2, 0.9], [0.5, 1.0]])), 0.5)]
_U_START = ("def cut(shape, strength):\n"
            "    cut_shape = shape.copy()   # a copy: the course's set stays as it is\n"
            "    ...                        # every degree above strength becomes strength\n"
            "    return cut_shape\n")
_U = _U_START.replace("    ...                        #", "    cut_shape[cut_shape > strength] = strength   #")
_U_BELOW = _U.replace("cut_shape[cut_shape > strength]", "cut_shape[cut_shape < strength]")
_U_SCALE = _U.replace("cut_shape[cut_shape > strength] = strength", "cut_shape = cut_shape * strength")
_U_FLAT = _U.replace("cut_shape[cut_shape > strength] = strength", "cut_shape[:] = strength")
_U_FIXED = _U.replace("cut_shape[cut_shape > strength] = strength", "cut_shape[cut_shape > 0.5] = 0.5")

# exercise 2: join. The three cut sets at 22 °C, then at 12 °C, one set, three short ones, and tables of two rows
CUTS_22 = cuts_at(22)
JOIN_CASES = [(_Val("cuts_22", CUTS_22),), (_Val("cuts_12", cuts_at(12)),), (_Val("[FAST]", [FAST.copy()]),),
              (_Val("[np.array([0.1, 0.6]), np.array([0.5, 0.2]), np.array([0.3, 0.3])]",
                    [np.array([0.1, 0.6]), np.array([0.5, 0.2]), np.array([0.3, 0.3])]),),
              (_Val("[np.array([[0.2, 0.9], [0.5, 0.0]]), np.array([[0.4, 0.1], [0.5, 0.7]])]",
                    [np.array([[0.2, 0.9], [0.5, 0.0]]), np.array([[0.4, 0.1], [0.5, 0.7]])]),),
              (_Val("cuts_20", cuts_at(20)),)]
_J_START = ("def join(cuts):\n"
            "    joined = np.zeros_like(cuts[0])   # nothing yet: 0 at every speed\n"
            "    for cut_set in cuts:\n"
            "        joined = ...                  # the larger of the two degrees, at every speed\n"
            "    return joined\n")
_J = _J_START.replace("joined = ...                 ", "joined = np.maximum(joined, cut_set)")
_J_MIN = _J.replace("np.maximum(joined, cut_set)", "np.minimum(joined, cut_set)")
_J_SUM = _J.replace("np.maximum(joined, cut_set)", "joined + cut_set")
_J_LAST = _J.replace("np.maximum(joined, cut_set)", "cut_set")
_J_THREE = _J.replace("np.maximum(joined, cut_set)", "np.maximum(np.maximum(cuts[0], cuts[1]), cuts[2])")

# exercise 3: sugeno. 22 °C, then cold only, 14 °C, warm only, three equal strengths, and two rules
_RULES = "np.array([10, 50, 90])"
SUGENO_CASES = [(_Val("np.array([0, 0.5, 0.4])", np.array([0, 0.5, 0.4])), _Val(_RULES, np.array([10, 50, 90]))),
                (_Val("np.array([1, 0, 0])", np.array([1, 0, 0])), _Val(_RULES, np.array([10, 50, 90]))),
                (_Val("np.array([0.25, 0.5, 0])", np.array([0.25, 0.5, 0])), _Val(_RULES, np.array([10, 50, 90]))),
                (_Val("np.array([0, 0, 1])", np.array([0, 0, 1])), _Val(_RULES, np.array([10, 50, 90]))),
                (_Val("np.array([0.5, 0.5, 0.5])", np.array([0.5, 0.5, 0.5])), _Val(_RULES, np.array([10, 50, 90]))),
                (_Val("np.array([0.2, 0.8])", np.array([0.2, 0.8])), _Val("np.array([0, 100])", np.array([0, 100])))]
_S_START = ("def sugeno(strengths, speeds):\n"
            "    weighted = ...   # every rule's speed times how strongly it fires\n"
            "    return ...       # the weighted average: divided by the sum of the strengths\n")
_S = (_S_START.replace("weighted = ...", "weighted = strengths * speeds")
      .replace("return ...      ", "return weighted.sum() / strengths.sum()"))
_S_NO_DIVIDE = _S.replace("weighted.sum() / strengths.sum()", "weighted.sum()")
_S_COUNT = _S.replace("weighted.sum() / strengths.sum()", "weighted.sum() / len(strengths)")
_S_PLAIN = _S.replace("weighted.sum() / strengths.sum()", "speeds.mean()")
_S_STRONGEST = _S.replace("weighted.sum() / strengths.sum()", "speeds[strengths.argmax()]")
_S_FIXED = _S.replace("weighted.sum() / strengths.sum()", "weighted.sum() / 0.9")

EXERCISES = {
    "cut": FunctionBox(
        name="cut",
        picture=cut_picture,
        function="cut",
        names=_NAMES,
        start=_U_START,
        solution=_U,
        show=_show,
        visible=CUT_CASES[:1],
        hidden=CUT_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("below", wrong=_U_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your code lifts every degree below `strength` up to `strength`, so the set gets a floor. A cut takes off the top; which degrees are too high?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code tilt elke graad onder `strength` op tot `strength`, en dan krijgt de verzameling een bodem. Afkappen haalt de top eraf; welke graden zijn te hoog?"),
            Mistake("scale", wrong=_U_SCALE,
                    en="`{call}` gives {got}, and it should give {want}: multiplying shrinks the whole set, also its low sides. That is another method; Mamdani cuts the set off and leaves the degrees below `strength` as they are. Which degrees change in a cut?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: vermenigvuldigen maakt de hele verzameling kleiner, ook de lage kanten. Dat is een andere methode; Mamdani kapt de verzameling af en laat de graden onder `strength` gelijk. Welke graden veranderen bij afkappen?"),
            Mistake("flat", wrong=_U_FLAT,
                    en="`{call}` gives {got}, and it should give {want}: `cut_shape[:]` sets every degree to `strength`, even where the set is 0. Only the degrees above `strength` change; which boolean mask picks them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `cut_shape[:]` zet elke graad op `strength`, ook waar de verzameling 0 is. Alleen de graden boven `strength` veranderen; welke boolean mask kiest deze graden?"),
            Mistake("fixed", wrong=_U_FIXED, state="almost",
                    en="Right for medium at 0.5. But `{call}` gives {got}, and it should give {want}: your code cuts at 0.5 whatever `strength` is. Which name holds the height of the cut?",
                    nl="Goed voor middel op 0,5. Maar `{call}` geeft {got}, en het moet {want} zijn: je code kapt af op 0,5, wat `strength` ook is. Welke naam bevat de hoogte van het afkappen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a line that sets every degree of `cut_shape` above `strength` to `strength`.",
                      "nl": "Vervang de `...` door een regel: elke graad van `cut_shape` boven `strength` wordt `strength`."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(shape, strength)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(shape, strength)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every degree above `strength` become `strength`, and does every other degree stay as it is?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Wordt elke graad boven `strength` gelijk aan `strength`, en blijft elke andere graad gelijk?"},
            "almost": {"en": "Right for medium at 0.5. But `{call}` gives {got}, and it should give {want}. Does your function work for any set and any height?",
                       "nl": "Goed voor middel op 0,5. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke verzameling en elke hoogte?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give an array. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een array zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: medium cut at 0.5 keeps its sides up to 0.5 and gets a flat top, fast cut at 0.4 stops at 0.4, and slow cut at 0 is gone. In the picture, every set is cut off at the height of its rule.",
                        "nl": "Goed: middel afgekapt op 0,5 houdt de kanten tot 0,5 en krijgt een vlakke top, snel afgekapt op 0,4 stopt bij 0,4, en langzaam afgekapt op 0 is weg. In de afbeelding is elke verzameling afgekapt op de hoogte van de regel."},
        },
    ),
    "join": FunctionBox(
        name="join",
        picture=join_picture,
        function="join",
        names=_NAMES,
        start=_J_START,
        solution=_J,
        show=_show,
        visible=JOIN_CASES[:1],
        hidden=JOIN_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("min", wrong=_J_MIN,
                    en="`{call}` gives {got}, and it should give {want}: `np.minimum` keeps the smaller degree, and `joined` starts at 0, so it stays 0. Joining keeps every speed that some rule allows; which of the two degrees does that keep?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.minimum` houdt de kleinste graad, en `joined` begint op 0, en blijft dan 0. Samenvoegen houdt elke snelheid zolang een van de regels deze snelheid toelaat; welke van de twee graden houdt dat?"),
            Mistake("sum", wrong=_J_SUM,
                    en="`{call}` gives {got}, and it should give {want}: adding counts a speed twice where two cut sets overlap, and can go above 1. Which of the two degrees does OR keep?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: optellen telt een snelheid dubbel waar twee afgekapte verzamelingen overlappen, en kan boven 1 komen. Welke van de twee graden houdt OF?"),
            Mistake("last", wrong=_J_LAST,
                    en="`{call}` gives {got}, and it should give {want}: each round replaces `joined` by the next cut set, so only the last one is left. What should `joined` keep from the rounds before?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke ronde vervangt `joined` door de volgende afgekapte verzameling, en alleen de laatste blijft over. Wat moet `joined` bewaren van de eerdere rondes?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: the larger of `joined` and `cut_set`, at every speed.",
                      "nl": "Vervang de `...`: de grootste van `joined` en `cut_set`, bij elke snelheid."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(cuts)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(cuts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `joined` keep, at every speed, the larger of what it had and the degree of `cut_set`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt `joined` bij elke snelheid de grootste van wat het had en de graad van `cut_set`?"},
            "almost": {"en": "Right for the three cut sets at 22 °C. But `{call}` gives {got}, and it should give {want}. Does your function work for any number of cut sets?",
                       "nl": "Goed voor de drie afgekapte verzamelingen bij 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aantal afgekapte verzamelingen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give an array. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een array zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: at 22 °C the joined shape is 0.5 at 50 %, 0.4 at 70 % and 0.4 at 90 %, the flat tops of medium and fast side by side. That shape is Mamdani's answer: how well every speed fits.",
                        "nl": "Goed: bij 22 °C is de samengevoegde vorm 0,5 bij 50 %, 0,4 bij 70 % en 0,4 bij 90 %: de vlakke toppen van middel en snel naast elkaar. Deze vorm is het antwoord van Mamdani: hoe goed elke snelheid past."},
        },
    ),
    "sugeno": FunctionBox(
        name="sugeno",
        picture=sugeno_picture,
        function="sugeno",
        names=_NAMES,
        start=_S_START,
        solution=_S,
        show=_show,
        visible=SUGENO_CASES[:1],
        hidden=SUGENO_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-divide", wrong=_S_NO_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: the sum of the weighted speeds is not yet an average, and grows when every rule fires harder. What do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de som van de gewogen snelheden is nog geen gemiddelde, en groeit als elke regel harder vuurt. Waardoor deel je?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: dividing by the number of rules counts a rule that does not fire as well. A weighted average divides by the total weight; what is that here?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen door het aantal regels telt ook regels mee met sterkte 0. Een gewogen gemiddelde deelt door het totale gewicht; wat is dat hier?"),
            Mistake("plain", wrong=_S_PLAIN,
                    en="`{call}` gives {got}, and it should give {want}: the plain average of the speeds ignores how strongly each rule fires. Where do the strengths come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gewone gemiddelde van de snelheden kijkt niet naar hoe sterk elke regel vuurt. Waar komen de sterktes erbij?"),
            Mistake("strongest", wrong=_S_STRONGEST,
                    en="`{call}` gives {got}, and it should give {want}: the speed of the strongest rule alone throws away the other rules. How do all the rules count, each with its own weight?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: alleen de snelheid van de sterkste regel gooit de andere regels weg. Hoe tellen alle regels mee, elk met een eigen gewicht?"),
            Mistake("fixed", wrong=_S_FIXED, state="almost",
                    en="Right for 22 °C. But `{call}` gives {got}, and it should give {want}: your code divides by 0.9, the sum of the strengths at 22 °C only. Which sum changes with the strengths?",
                    nl="Goed voor 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn: je code deelt door 0,9, de som van de sterktes bij 22 °C alleen. Welke som verandert met de sterktes?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: every speed times its strength, and the sum of that divided by the sum of the strengths.",
                      "nl": "Vervang de twee keer `...`: elke snelheid keer de sterkte, en de som daarvan gedeeld door de som van de sterktes."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(strengths, speeds)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(strengths, speeds)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `weighted` every speed times its strength, and do you divide the sum of `weighted` by the sum of `strengths`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `weighted` elke snelheid keer de sterkte, en deel je de som van `weighted` door de som van `strengths`?"},
            "almost": {"en": "Right for 22 °C. But `{call}` gives {got}, and it should give {want}. Does your function work for any strengths?",
                       "nl": "Goed voor 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke sterktes?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: at 22 °C the fan runs at 61 / 0.9, about 67.8 %, between medium and fast, and nearer to medium, whose rule fires harder. In the picture, the speed climbs smoothly from 10 % to 90 % as it gets warmer.",
                        "nl": "Goed: bij 22 °C draait de ventilator op 61 / 0,9, ongeveer 67,8 %, tussen middel en snel, en dichter bij middel: de regel voor mild vuurt harder. In de afbeelding klimt de snelheid geleidelijk van 10 % naar 90 % als het warmer wordt."},
        },
    ),
}

CASES = [
    ("cut", _U_START, "empty", None),
    ("cut", _U, "correct", None),
    ("cut", _U_BELOW, "wrong", "below"),
    ("cut", _U_SCALE, "wrong", "scale"),
    ("cut", _U_FLAT, "wrong", "flat"),
    ("cut", _U_FIXED, "almost", "fixed"),
    ("cut", "def cut(shape, strength):\n    return np.minimum(shape, strength)\n", "correct", None),
    ("cut", "def cut(shape, strength):\n    shape[shape > strength] = strength\n    return shape\n", "correct", None),
    ("cut", _U_START.replace("    ...  ", "    pass ").replace("return cut_shape", "return ..."), "wrong",
     "dots-left"),
    ("cut", _U.replace("= strength   #", "= 0   #"), "wrong", None),
    ("join", _J_START, "empty", None),
    ("join", _J, "correct", None),
    ("join", _J_MIN, "wrong", "min"),
    ("join", _J_SUM, "wrong", "sum"),
    ("join", _J_LAST, "wrong", "last"),
    ("join", _J_THREE, "error", None),
    ("join", "def join(cuts):\n    return np.max(np.array(cuts), axis=0)\n", "correct", None),
    ("join", "def join(cuts):\n    joined = cuts[0]\n    for c in cuts[1:]:\n        joined = np.maximum(joined, c)\n"
             "    return joined\n", "correct", None),
    ("sugeno", _S_START, "empty", None),
    ("sugeno", _S, "correct", None),
    ("sugeno", _S_NO_DIVIDE, "wrong", "no-divide"),
    ("sugeno", _S_COUNT, "wrong", "count"),
    ("sugeno", _S_PLAIN, "wrong", "plain"),
    ("sugeno", _S_STRONGEST, "wrong", "strongest"),
    ("sugeno", _S_FIXED, "almost", "fixed"),
    ("sugeno", "def sugeno(strengths, speeds):\n    return (strengths * speeds).sum() / strengths.sum()\n", "correct", None),
    ("sugeno", "def sugeno(strengths, speeds):\n    return np.average(speeds, weights=strengths)\n", "correct", None),
    ("sugeno", _S_START.replace("weighted = ...", "weighted = strengths * speeds"), "wrong", "dots-left"),
    ("sugeno", _S.replace("strengths * speeds", "strengths + speeds"), "wrong", None),
]
