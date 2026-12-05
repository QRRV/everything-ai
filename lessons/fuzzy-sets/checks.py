# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson fuzzy-sets: a sharp edge (warm from 25 °C) beside a fuzzy set that gives every temperature a
degree of membership, 0 at 18 °C or colder, 1 at 28 °C or warmer and a straight line in between, and a simulated
forecast for tomorrow beside it, where the share of forecasts that reach the edge is a probability; warm,
warm_all and chance_of_warm, the functions the learner writes, and their pictures.

The forecast for tomorrow is 22 °C with a spread of 3 °C: 1,000 temperatures from a normal distribution with seed 5,
rounded to half a degree. The simulated month has 31 days around 21 °C with a spread of 4 °C, seed 9, rounded to a
tenth of a degree. The code and the pictures are the course's own."""
import ast
import contextlib
import copy
import functools
import html
import io
import math

import numpy as np

from everything_ai import chart, check, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

LANGS = ("en", "nl")

# --- warm, sharp and fuzzy ---------------------------------------------------------------------------------------------

EDGE = 25                                   # the sharp edge: warm from 25 °C
LOW, HIGH = 18, 28                          # the fuzzy set warm: 0 at LOW or colder, 1 at HIGH or warmer
WEEK = (14, 19, 22, 24.9, 25, 27, 31)       # the visible case of exercise 2
CENTER = 22                                 # the forecast for tomorrow, °C
SPREAD = 3                                  # its spread in exercises 3, °C
SPREADS = (0, 0.5, 1, 2, 3, 4, 5)           # the spreads of the block where the learner sets the spread
SEED = 5                                    # the seed of every forecast
FORECASTS = 1000                            # temperatures in every forecast
MONTH_SEED = 9                              # the seed of the simulated month in the picture of exercise 2


def warm(t):
    """The course's solution of exercise 1: how warm the temperature t is, from 0 to 1."""
    if t <= 18:
        return 0.0
    if t >= 28:
        return 1.0
    return (t - 18) / 10


def warm_all(temps):
    """The course's solution of exercise 2: how warm every temperature of the array is, all at once."""
    degrees = (temps - 18) / 10
    degrees[degrees < 0] = 0
    degrees[degrees > 1] = 1
    return degrees


def chance_of_warm(forecast, edge):
    """The course's solution of exercise 3: the share of the forecasts that reach the edge."""
    reached = forecast >= edge
    return reached.mean()


@functools.cache
def _normal() -> tuple:
    return tuple(float(v) for v in np.random.default_rng(SEED).standard_normal(FORECASTS))


def forecast_for(spread: float) -> np.ndarray:
    """FORECASTS temperatures for tomorrow around CENTER with the given spread, rounded to half a degree."""
    return np.round((CENTER + spread * np.array(_normal())) * 2) / 2


@functools.cache
def month() -> tuple:
    """31 simulated days around 21 °C, rounded to a tenth of a degree."""
    return tuple(float(v) for v in np.round(np.random.default_rng(MONTH_SEED).normal(21, 4, 31), 1))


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
    "en": {"temp": "temperature (°C)", "degree": "how warm", "sharp": "sharp", "fuzzy": "fuzzy", "day": "day",
           "chance": "chance", "forecasts": "forecasts"},
    "nl": {"temp": "temperatuur (°C)", "degree": "hoe warm", "sharp": "scherp", "fuzzy": "fuzzy", "day": "dag",
           "chance": "kans", "forecasts": "voorspellingen"},
}


def _temp_panel(lang: str, ylabel: str | None = None) -> chart.Panel:
    w = WORDS[lang]
    return chart.Panel((8, 34), (-0.08, 1.12), xlabel=w["temp"], ylabel=ylabel or w["degree"],
                       xticks=[10, 15, 20, 25, 30], yticks=[0, 0.5, 1])


IDEA_TEXT = {
    "en": {"title": "Warm, sharp and fuzzy",
           "alt": "A dashed gray step that jumps from 0 to 1 at 25 °C, and a blue line that climbs from 0 at 18 °C to 1 at 28 °C; dots at 22, 24.9 and 25 °C on both.",
           "note": "Dashed: the sharp edge, warm from 25 °C, so 24.9 °C counts as 0 and 25 °C as 1. Blue: the fuzzy set warm, from 0 at 18 °C to 1 at 28 °C, so 22 °C is warm to degree 0.40, 24.9 °C to 0.69 and 25 °C to 0.70."},
    "nl": {"title": "Warm, scherp en fuzzy",
           "alt": "Een gestreepte grijze trap met een sprong van 0 naar 1 bij 25 °C, en een blauwe lijn van 0 bij 18 °C naar 1 bij 28 °C; punten bij 22, 24,9 en 25 °C op beide.",
           "note": "Gestreept: de scherpe grens, warm vanaf 25 °C, met 0 voor 24,9 °C en 1 voor 25 °C. Blauw: de fuzzy verzameling warm, van 0 bij 18 °C tot 1 bij 28 °C: 22 °C is warm in graad 0,40, 24,9 °C in graad 0,69 en 25 °C in graad 0,70."},
}

SHOWN = (22, 24.9, 25)   # the temperatures with a dot in the picture of the idea


def _sharp_line(p: chart.Panel) -> None:
    p.line([8, EDGE, EDGE, 34], [0, 0, 1, 1], "ink-3", 1.6, dashed=True)


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t, w = IDEA_TEXT[lang], WORDS[lang]
    p = _temp_panel(lang)
    _sharp_line(p)
    p.line([8, LOW, HIGH, 34], [0, 0, 1, 1], "pred", 2.4)
    p.points(list(SHOWN), [1.0 if s >= EDGE else 0.0 for s in SHOWN], "ink-3", r=4.0, hollow=True)
    p.points(list(SHOWN), [warm(s) for s in SHOWN], "pred", r=4.6)
    p.text(9, 1.04, w["sharp"], "ink-2", anchor="start")
    p.text(29, 0.86, w["fuzzy"], "pred", anchor="start")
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


def _degrees_of(fn, temps) -> list | None:
    """The learner's warm_all of an array, as a list of finite floats of the same length, or None."""
    try:
        got = fn(np.array(temps, dtype=float))
        values = [_finite(v) for v in np.asarray(got, dtype=float).ravel()]
    except Exception:   # noqa: BLE001
        return None
    return values if len(values) == len(temps) and None not in values else None


def _clipped(v: float) -> float:
    return min(max(v, -0.06), 1.1)


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "warm": {"title": "Your warm from 8 to 34 °C",
                 "alt": "A blue line: how warm your function finds every temperature from 8 to 34 °C; a dashed gray step at 25 °C for the sharp edge, and a dot at 22 °C.",
                 "head": "Blue: your `warm(t)` for every temperature. Dashed: the sharp edge at 25 °C.",
                 "say": "Your `warm(22)` gives {a}, `warm(24.9)` gives {b} and `warm(25)` gives {c}.",
                 "smooth": "From 24.9 °C to 25 °C your line hardly moves, while the sharp edge jumps from 0 to 1.",
                 "none": "Your `warm` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "warm_all": {"title": "Your warm_all for a month",
                     "alt": "31 blue bars, one per day of a simulated month: how warm your warm_all finds that day; a gray mark above the days that the sharp edge calls warm.",
                     "head": "Each bar is one day of a simulated month: its height is your `warm_all` of that day's temperature. A gray mark on top: warm by the sharp edge, 25 °C or more.",
                     "say": "Your degrees: {zero} days not warm at all, {one} fully warm and {mid} in between. The sharp edge calls {sharp} days warm and {cool} not.",
                     "none": "Your `warm_all` stops with an error, takes too long or gives no array of numbers: there is nothing to draw yet."},
        "chance_of_warm": {"title": "Your chance_of_warm for every edge",
                           "alt": "Gray bars: how often each temperature comes up in 1,000 forecasts for tomorrow. An orange line: the chance that your chance_of_warm gives for every edge from 10 to 34 °C, with a dot at 25 °C.",
                           "head": "Gray: how often each temperature comes up in the 1,000 forecasts for tomorrow. Orange: your `chance_of_warm(forecast, edge)` for every edge.",
                           "say": "Your chance that tomorrow reaches 25 °C: {a}. For 22 °C: {b}.",
                           "none": "Your `chance_of_warm` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
    },
    "nl": {
        "warm": {"title": "Je warm van 8 tot 34 °C",
                 "alt": "Een blauwe lijn: hoe warm je functie elke temperatuur van 8 tot 34 °C vindt; een gestreepte grijze trap bij 25 °C voor de scherpe grens, en een punt bij 22 °C.",
                 "head": "Blauw: je `warm(t)` voor elke temperatuur. Gestreept: de scherpe grens bij 25 °C.",
                 "say": "Je `warm(22)` geeft {a}, `warm(24.9)` geeft {b} en `warm(25)` geeft {c}.",
                 "smooth": "Van 24,9 °C naar 25 °C beweegt je lijn bijna niet, terwijl de scherpe grens van 0 naar 1 springt.",
                 "none": "Je `warm` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "warm_all": {"title": "Je warm_all voor een maand",
                     "alt": "31 blauwe staven, één per dag van een gesimuleerde maand: hoe warm je warm_all elke dag vindt; een grijs streepje boven de dagen met warm volgens de scherpe grens.",
                     "head": "Elke staaf is één dag van een gesimuleerde maand: de hoogte is je `warm_all` van de temperatuur van deze dag. Een grijs streepje erboven: warm volgens de scherpe grens, 25 °C of meer.",
                     "say": "Je graden: {zero} dagen helemaal niet warm, {one} helemaal warm en {mid} ertussenin. De scherpe grens noemt {sharp} dagen warm en {cool} niet.",
                     "none": "Je `warm_all` stopt met een fout, duurt te lang of geeft geen array met getallen: er valt nog niets te tekenen."},
        "chance_of_warm": {"title": "Je chance_of_warm voor elke grens",
                           "alt": "Grijze staven: hoe vaak elke temperatuur voorkomt in 1.000 voorspellingen voor morgen. Een oranje lijn: de kans volgens je chance_of_warm voor elke grens van 10 tot 34 °C, met een punt bij 25 °C.",
                           "head": "Grijs: hoe vaak elke temperatuur voorkomt in de 1.000 voorspellingen voor morgen. Oranje: je `chance_of_warm(forecast, edge)` voor elke grens.",
                           "say": "Je kans dat het morgen 25 °C haalt: {a}. Voor 22 °C: {b}.",
                           "none": "Je `chance_of_warm` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


CURVE = tuple(8 + k * 0.25 for k in range(105))   # 8 to 34 °C in steps of a quarter degree


def warm_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["warm"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(t)) for t in CURVE])
    at = _call(lambda: [_finite(fn(t)) for t in SHOWN])
    if not isinstance(got, list) or None in got or not isinstance(at, list) or None in at:
        return _none(w, head)
    p = _temp_panel(lang)
    _sharp_line(p)
    p.line(list(CURVE), [_clipped(v) for v in got], "pred", 2.4)
    p.points([SHOWN[0]], [_clipped(at[0])], "pred", r=4.6)
    say = w["say"].format(a=number(at[0], lang), b=number(at[1], lang), c=number(at[2], lang))
    if abs(at[2] - at[1]) < 0.05:
        say += " " + w["smooth"]
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def warm_all_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["warm_all"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    days = month()
    got = _call(lambda: _degrees_of(fn, days))
    if not isinstance(got, list):
        return _none(w, head)
    p = chart.Panel((0.3, len(days) + 0.7), (-0.08, 1.22), xlabel=WORDS[lang]["day"], ylabel=WORDS[lang]["degree"],
                    xticks=[1, 10, 20, 31], yticks=[0, 0.5, 1])
    for k, (t, d) in enumerate(zip(days, got), 1):
        if d > 0:
            p.rect(k - 0.36, 0, k + 0.36, _clipped(d), "pred", solid=True)
        if t >= EDGE:
            p.line([k - 0.36, k + 0.36], [1.16, 1.16], "ink-3", 2.4)
    zero = sum(d <= 1e-9 for d in got)
    one = sum(abs(d - 1) <= 1e-9 for d in got)
    sharp = sum(t >= EDGE for t in days)
    say = w["say"].format(zero=zero, one=one, mid=len(got) - zero - one, sharp=sharp, cool=len(days) - sharp)
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


EDGES = tuple(10 + k * 0.5 for k in range(49))   # the edges in the picture of exercise 3: 10 to 34 °C


def _histogram(p: chart.Panel, forecast, top: float = 0.9, split: float | None = None) -> None:
    """Gray bars of half a degree: how often each temperature comes up, the highest bar at `top`; from `split` on,
    orange."""
    values, counts = np.unique(np.asarray(forecast), return_counts=True)
    biggest = counts.max()
    for v, c in zip(values, counts):
        if 8 <= v <= 34:
            role = "param" if split is not None and v >= split else "data"
            p.rect(v - 0.22, 0, v + 0.22, top * c / biggest, role, solid=True)


def chance_of_warm_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["chance_of_warm"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    forecast = forecast_for(SPREAD)
    got = _call(lambda: [_finite(fn(forecast.copy(), e)) for e in EDGES])
    at = _call(lambda: [_finite(fn(forecast.copy(), e)) for e in (EDGE, CENTER)])
    if not isinstance(got, list) or None in got or not isinstance(at, list) or None in at:
        return _none(w, head)
    p = _temp_panel(lang, WORDS[lang]["chance"])
    _histogram(p, forecast, 0.6)
    p.line(list(EDGES), [_clipped(v) for v in got], "param", 2.4)
    p.points([EDGE], [_clipped(at[0])], "param", r=4.6)
    say = w["say"].format(a=number(at[0], lang), b=number(at[1], lang))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


# --- the block where the learner sets the spread of the forecast -----------------------------------------------------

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


def _spread(v) -> float:
    """A slider's value as one of SPREADS; the one of the exercises for anything else."""
    x = _finite(v)
    if x is None:
        return SPREAD
    return min(SPREADS, key=lambda s: abs(s - x))


EXPLORE_TEXT = {
    "en": {"title": "Tomorrow with a spread of {s} °C",
           "alt": "Bars: how often each temperature comes up in 1,000 forecasts for tomorrow, gray below 25 °C and orange from 25 °C on, with a dashed line at the sharp edge.",
           "head": "1,000 forecasts for tomorrow around 22 °C. Orange: the forecasts that reach the sharp edge of 25 °C.",
           "chance": "Chance that tomorrow is warm by the sharp edge: {c}.",
           "degree": "Degree to which 22 °C is warm: {d}, at every spread.",
           "middle": "Tomorrow's own degree lies between {a} and {b} for the middle half of the forecasts.",
           "course": "Worked out with the course's functions; once your `warm_all` and `chance_of_warm` pass their checks, the picture uses yours.",
           "yours": "Worked out with your `warm_all` and `chance_of_warm`."},
    "nl": {"title": "Morgen met een spreiding van {s} °C",
           "alt": "Staven: hoe vaak elke temperatuur voorkomt in 1.000 voorspellingen voor morgen, grijs onder 25 °C en oranje vanaf 25 °C, met een gestreepte lijn bij de scherpe grens.",
           "head": "1.000 voorspellingen voor morgen rond 22 °C. Oranje: de voorspellingen met minstens de scherpe grens van 25 °C.",
           "chance": "Kans dat het morgen warm is volgens de scherpe grens: {c}.",
           "degree": "Graad waarin 22 °C warm is: {d}, bij elke spreiding.",
           "middle": "De graad van morgen zelf ligt tussen {a} en {b} voor de middelste helft van de voorspellingen.",
           "course": "Berekend met de functies van de course. Komen je eigen `warm_all` en `chance_of_warm` door de check, dan gebruikt de afbeelding je eigen functies.",
           "yours": "Berekend met je `warm_all` en `chance_of_warm`."},
}


def explore_html(spread, lang: str, warm_fn=None, chance_fn=None) -> str:
    """The forecast for tomorrow with the chosen spread: how often each temperature comes up, the chance that tomorrow
    reaches the sharp edge, and the degree to which 22 °C is warm, with the learner's functions where both pass their
    checks and work."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    s = _spread(spread)
    forecast = forecast_for(s)
    numbers = None
    if warm_fn is not None and chance_fn is not None:
        def make():
            degrees = _degrees_of(warm_fn, forecast.tolist())
            here = _degrees_of(warm_fn, [CENTER])
            c = _finite(chance_fn(forecast.copy(), EDGE))
            return None if degrees is None or here is None or c is None else (c, here[0], degrees)
        got = _call(make)
        numbers = got if isinstance(got, tuple) else None
    mine = numbers is not None
    if numbers is None:
        numbers = (float(chance_of_warm(forecast, EDGE)), warm(CENTER), warm_all(forecast.copy()).tolist())
    c, d, degrees = numbers
    p = chart.Panel((8, 34), (0, 1.0), xlabel=WORDS[lang]["temp"], ylabel=WORDS[lang]["forecasts"],
                    xticks=[10, 15, 20, 25, 30], yticks=[])
    _histogram(p, forecast, 0.9, EDGE)
    p.line([EDGE, EDGE], [0, 1.0], "ink-3", 1.4, dashed=True)
    lo, hi = np.percentile(np.array(degrees), [25, 75])
    words = " ".join([w["chance"].format(c=number(c, lang)), w["degree"].format(d=number(d, lang)),
                      w["middle"].format(a=number(float(lo), lang), b=number(float(hi), lang))])
    shown = number(s, lang, 1).replace(",0", "").replace(".0", "")
    body = (_note(w["head"]) + _svg([p], w["alt"], lang) + _note(words)
            + _note(w["yours"] if mine else w["course"]))
    title = w["title"].format(s=shown)
    return yours.figure(title, body, alt=title)


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["warm", "warm_all", "chance_of_warm", "degree", "vague"]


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

# exercise 1: warm. 22 °C, then cold, the two ends, just past 18 °C, both sides of the sharp edge, hot, and a half degree
WARM_CASES = [(22,), (10,), (18,), (19,), (24.9,), (25,), (28,), (31,), (23.5,)]
_W_START = ("def warm(t):\n"
            "    if t <= 18:     # 18 °C or colder: not warm at all\n"
            "        return 0.0\n"
            "    if ...:         # 28 °C or warmer: fully warm\n"
            "        return 1.0\n"
            "    return ...      # in between: a straight line from 0 at 18 °C to 1 at 28 °C\n")
_W = _W_START.replace("if ...:", "if t >= 28:").replace("return ...", "return (t - 18) / 10")
_W_EDGE = _W.replace("if t >= 28:", "if t >= 25:")
_W_LOW = _W.replace("if t >= 28:", "if t >= 18:")
_W_SHIFT = _W.replace("(t - 18) / 10", "t / 10")
_W_WIDTH = _W.replace("(t - 18) / 10", "(t - 18) / 28")
_W_REVERSED = _W.replace("(t - 18) / 10", "(28 - t) / 10")

# exercise 2: warm_all. A week, then one value, whole numbers, the two ends, a table of two rows, and np.arange
_ARRAY = "np.array([14, 19, 22, 24.9, 25, 27, 31])"
ALL_CASES = [(_Val(_ARRAY, np.array(WEEK, dtype=float)),), (_Val("np.array([23.5])", np.array([23.5])),),
             (_Val("np.array([10, 20, 30])", np.array([10, 20, 30])),),
             (_Val("np.array([18.0, 28.0])", np.array([18.0, 28.0])),),
             (_Val("np.array([[12, 22], [26, 35]])", np.array([[12, 22], [26, 35]])),),
             (_Val("np.arange(16, 33, 4)", np.arange(16, 33, 4)),)]
_A_START = ("def warm_all(temps):\n"
            "    degrees = (temps - 18) / 10   # the straight line, for every temperature at once\n"
            "    degrees[...] = 0              # below 0: not warm at all\n"
            "    degrees[...] = 1              # above 1: fully warm\n"
            "    return degrees\n")
_A = (_A_START.replace("degrees[...] = 0", "degrees[degrees < 0] = 0")
      .replace("degrees[...] = 1", "degrees[degrees > 1] = 1"))
_A_SWAP = _A.replace("degrees[degrees < 0] = 0", "degrees[degrees < 0] = 1").replace("degrees[degrees > 1] = 1",
                                                                                     "degrees[degrees > 1] = 0")
_A_TEMPS = _A.replace("degrees[degrees < 0]", "degrees[temps < 0]").replace("degrees[degrees > 1]", "degrees[temps > 1]")
_A_SHARP = _A.replace("degrees[degrees < 0] = 0", "degrees[degrees < 0.7] = 0").replace("degrees[degrees > 1] = 1",
                                                                                        "degrees[degrees >= 0.7] = 1")
_A_ENDS = _A.replace("degrees[degrees < 0] = 0", "degrees[0] = 0").replace("degrees[degrees > 1] = 1",
                                                                           "degrees[-1] = 1")

# exercise 3: chance_of_warm. The forecast at the sharp edge, then at 22 °C and 30 °C, forecasts on the edge itself, half
# above, and none above
_FORECAST = _Val("forecast", forecast_for(SPREAD))
CHANCE_CASES = [(_FORECAST, 25), (_FORECAST, 22), (_FORECAST, 30),
                (_Val("np.array([20.0, 25.0, 30.0, 25.0])", np.array([20.0, 25.0, 30.0, 25.0])), 25),
                (_Val("np.array([24.5, 26.0])", np.array([24.5, 26.0])), 25),
                (_Val("np.array([19.0, 21.0])", np.array([19.0, 21.0])), 25)]
_C_START = ("def chance_of_warm(forecast, edge):\n"
            "    reached = ...   # True for every forecast at or above the edge\n"
            "    return ...      # the share of True: the chance that tomorrow is warm\n")
_C = _C_START.replace("reached = ...", "reached = forecast >= edge").replace("return ...", "return reached.mean()")
_C_ABOVE = _C.replace("forecast >= edge", "forecast > edge")
_C_BELOW = _C.replace("forecast >= edge", "forecast < edge")
_C_COUNT = _C.replace("reached.mean()", "reached.sum()")
_C_FIXED = _C.replace("forecast >= edge", "forecast >= 25")

EXERCISES = {
    "warm": FunctionBox(
        name="warm",
        picture=warm_picture,
        function="warm",
        start=_W_START,
        solution=_W,
        show=_show,
        visible=WARM_CASES[:1],
        hidden=WARM_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("edge", wrong=_W_EDGE, state="almost",
                    en="Right for 22 °C. But `{call}` gives {got}, and it should give {want}: your function is fully warm from 25 °C on, so the line jumps there after all. Where does the straight line reach 1?",
                    nl="Goed voor 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn: je functie is helemaal warm vanaf 25 °C, en daar springt de lijn alsnog. Waar komt de rechte lijn bij 1?"),
            Mistake("low", wrong=_W_LOW,
                    en="`{call}` gives {got}, and it should give {want}: everything above 18 °C counts as fully warm, so the straight line never gets a turn. From which temperature on is it fully warm?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: alles boven 18 °C telt als helemaal warm, en de rechte lijn komt nooit aan de beurt. Vanaf welke temperatuur is het helemaal warm?"),
            Mistake("shift", wrong=_W_SHIFT,
                    en="`{call}` gives {got}, and it should give {want}: `t / 10` starts at 0 °C, not at 18 °C. How far above 18 °C is the temperature?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `t / 10` begint bij 0 °C, en niet bij 18 °C. Hoe ver boven 18 °C ligt de temperatuur?"),
            Mistake("width", wrong=_W_WIDTH,
                    en="`{call}` gives {got}, and it should give {want}: divided by 28, the line would reach 1 only at 46 °C. The line goes from 18 °C to 28 °C; how many degrees is that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: gedeeld door 28 komt de lijn pas bij 46 °C op 1. De lijn loopt van 18 °C tot 28 °C; hoeveel graden is dat?"),
            Mistake("reversed", wrong=_W_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your line goes down, so warmer becomes less warm. At 18 °C the line is 0 and at 28 °C it is 1; what do you take away from `t`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijn gaat omlaag, en warmer wordt minder warm. Bij 18 °C is de lijn 0 en bij 28 °C is de lijn 1; wat haal je van `t` af?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test for 28 °C or warmer, and the straight line in between.",
                      "nl": "Vervang de twee keer `...`: de test voor 28 °C of warmer, en de rechte lijn ertussen."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(t)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(t)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your function 1 from 28 °C on, and does the line in between start at 0 at 18 °C?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je functie 1 vanaf 28 °C, en begint de lijn ertussen bij 0 bij 18 °C?"},
            "almost": {"en": "Right for 22 °C. But `{call}` gives {got}, and it should give {want}. Does your function work for every temperature, also below 18 °C and above 28 °C?",
                       "nl": "Goed voor 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke temperatuur, ook onder 18 °C en boven 28 °C?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does every way through it end with a `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt elke weg door je functie met een `return`-regel?"},
            "correct": {"en": "Right: 22 °C is warm to degree 0.4, 24.9 °C to 0.69 and 25 °C to 0.7, with 0 at 18 °C or colder and 1 at 28 °C or warmer. In the picture, your line climbs without a jump.",
                        "nl": "Goed: 22 °C is warm in graad 0,4, 24,9 °C in graad 0,69 en 25 °C in graad 0,7, met 0 bij 18 °C of kouder en 1 bij 28 °C of warmer. In de afbeelding klimt je lijn zonder sprong."},
        },
    ),
    "warm_all": FunctionBox(
        name="warm_all",
        picture=warm_all_picture,
        function="warm_all",
        start=_A_START,
        solution=_A,
        show=_show,
        visible=ALL_CASES[:1],
        hidden=ALL_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swap", wrong=_A_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: below 0 becomes 1 and above 1 becomes 0, so 14 °C is fully warm and 31 °C not at all. Which value belongs to the coldest temperatures?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: onder 0 wordt 1 en boven 1 wordt 0, en 14 °C is dan helemaal warm en 31 °C helemaal niet. Welke waarde hoort bij de koudste temperaturen?"),
            Mistake("temps", wrong=_A_TEMPS,
                    en="`{call}` gives {got}, and it should give {want}: your masks compare the temperatures with 0 and 1, and every temperature above 1 °C becomes 1. Which array holds the values that may not go below 0 or above 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je boolean masks vergelijken de temperaturen met 0 en 1, en elke temperatuur boven 1 °C wordt 1. In welke array mag geen waarde onder 0 of boven 1 komen?"),
            Mistake("sharp", wrong=_A_SHARP,
                    en="`{call}` gives {got}, and it should give {want}: only 0 and 1 are left, so this is the sharp edge at 25 °C again. Only what lies below 0 or above 1 should change; which masks pick exactly that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: er blijven alleen 0 en 1 over, en dat is weer de scherpe grens bij 25 °C. Alleen wat onder 0 of boven 1 ligt mag veranderen; welke boolean masks kiezen precies dat?"),
            Mistake("ends", wrong=_A_ENDS, state="almost",
                    en="Right for the week. But `{call}` gives {got}, and it should give {want}: your function changes the first and the last value, whatever they are. Not every array starts cold and ends hot; how do you pick every value below 0, wherever it is?",
                    nl="Goed voor de week. Maar `{call}` geeft {got}, en het moet {want} zijn: je functie verandert de eerste en de laatste waarde, wat deze waarden ook zijn. Niet elke array begint koud en eindigt warm; hoe kies je elke waarde onder 0, waar deze waarde ook staat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: a mask for the values below 0, and one for the values above 1.",
                      "nl": "Vervang de twee keer `...`: een boolean mask voor de waarden onder 0, en een voor de waarden boven 1."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(temps)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(temps)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do your masks pick the values of `degrees` below 0 and above 1?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Kiezen je boolean masks de waarden van `degrees` onder 0 en boven 1?"},
            "almost": {"en": "Right for the week. But `{call}` gives {got}, and it should give {want}. Does your function work for any array of temperatures, of any length and shape?",
                       "nl": "Goed voor de week. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke array met temperaturen, van elke lengte en vorm?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give an array. Does it still end with `return degrees`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een array zijn. Eindigt je functie nog met `return degrees`?"},
            "correct": {"en": "Right: the week becomes 0, 0.1, 0.4, 0.69, 0.7, 0.9 and 1, all at once, and a table of two rows works just as well. In the picture, most days of the month are warm to some degree.",
                        "nl": "Goed: de week wordt 0, 0,1, 0,4, 0,69, 0,7, 0,9 en 1, allemaal tegelijk, en een tabel van twee rijen werkt net zo goed. In de afbeelding zijn de meeste dagen van de maand in enige graad warm."},
        },
    ),
    "chance_of_warm": FunctionBox(
        name="chance_of_warm",
        picture=chance_of_warm_picture,
        function="chance_of_warm",
        start=_C_START,
        solution=_C,
        show=_show,
        visible=CHANCE_CASES[:1],
        hidden=CHANCE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("above", wrong=_C_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: the forecasts of exactly 25 °C do not count. Warm by the sharp edge is 25 °C or more; which comparison lets 25 °C in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de voorspellingen van precies 25 °C tellen niet mee. Warm volgens de scherpe grens is 25 °C of meer; welke vergelijking laat 25 °C toe?"),
            Mistake("below", wrong=_C_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: the share of forecasts below the edge, the chance that tomorrow is not warm. Which side of the edge do you need?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het aandeel voorspellingen onder de grens, de kans dat het morgen niet warm is. Welke kant van de grens heb je nodig?"),
            Mistake("count", wrong=_C_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: the number of forecasts that reach the edge, not their share. A chance lies between 0 and 1; which method of an array gives the share of `True`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het aantal voorspellingen dat de grens haalt, en niet het aandeel. Een kans ligt tussen 0 en 1; welke methode van een array geeft het aandeel `True`?"),
            Mistake("fixed", wrong=_C_FIXED, state="almost",
                    en="Right for 25 °C. But `{call}` gives {got}, and it should give {want}: your function compares with 25 every time, whatever `edge` is. Which name holds the edge of this call?",
                    nl="Goed voor 25 °C. Maar `{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt elke keer met 25, wat `edge` ook is. Welke naam bevat de grens van deze aanroep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the forecasts at or above `edge`, and the share of `True` among them.",
                      "nl": "Vervang de twee keer `...`: de voorspellingen op of boven `edge`, en het aandeel `True` daarin."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(forecast, edge)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(forecast, edge)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `reached` `True` for every forecast at or above `edge`, and does your function give the share of `True`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `reached` `True` voor elke voorspelling op of boven `edge`, en geeft je functie het aandeel `True`?"},
            "almost": {"en": "Right for 25 °C. But `{call}` gives {got}, and it should give {want}. Does your function work for any forecast and any edge?",
                       "nl": "Goed voor 25 °C. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke voorspelling en elke grens?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: 176 of the 1,000 forecasts reach 25 °C, so the chance that tomorrow is warm by the sharp edge is about 0.18. In the picture, your chance falls from 1 to 0 as the edge goes up.",
                        "nl": "Goed: 176 van de 1.000 voorspellingen halen 25 °C, en de kans dat het morgen warm is volgens de scherpe grens is ongeveer 0,18. In de afbeelding daalt je kans van 1 naar 0 naarmate de grens hoger ligt."},
        },
    ),
}

CASES = [
    ("warm", _W_START, "empty", None),
    ("warm", _W, "correct", None),
    ("warm", _W_EDGE, "almost", "edge"),
    ("warm", _W_LOW, "wrong", "low"),
    ("warm", _W_SHIFT, "wrong", "shift"),
    ("warm", _W_WIDTH, "wrong", "width"),
    ("warm", _W_REVERSED, "wrong", "reversed"),
    ("warm", _W.replace("if t >= 28:", "if t > 28:"), "correct", None),
    ("warm", "def warm(t):\n    return min(max((t - 18) / 10, 0), 1)\n", "correct", None),
    ("warm", _W_START.replace("if ...:", "if t >= 28:"), "wrong", "dots-left"),
    ("warm", "def warm(t):\n    return (t - 18) / 10\n", "almost", None),
    ("warm", _W.replace("(t - 18) / 10", "(t - 18) / 5"), "wrong", None),
    ("warm_all", _A_START, "empty", None),
    ("warm_all", _A, "correct", None),
    ("warm_all", _A_SWAP, "wrong", "swap"),
    ("warm_all", _A_TEMPS, "wrong", "temps"),
    ("warm_all", _A_SHARP, "wrong", "sharp"),
    ("warm_all", _A_ENDS, "almost", "ends"),
    ("warm_all", _A.replace("degrees[degrees < 0]", "degrees[temps < 18]").replace("degrees[degrees > 1]",
                                                                                    "degrees[temps > 28]"),
     "correct", None),
    ("warm_all", "import numpy as np\n\n\ndef warm_all(temps):\n    return np.clip((temps - 18) / 10, 0, 1)\n", "correct",
     None),
    ("warm_all", "def warm_all(temps):\n    return [min(max((t - 18) / 10, 0), 1) for t in temps]\n", "error", None),
    ("warm_all", _A.replace("degrees[degrees > 1] = 1", "degrees[degrees > 1] = 0.9"), "wrong", None),
    ("chance_of_warm", _C_START, "empty", None),
    ("chance_of_warm", _C, "correct", None),
    ("chance_of_warm", _C_ABOVE, "wrong", "above"),
    ("chance_of_warm", _C_BELOW, "wrong", "below"),
    ("chance_of_warm", _C_COUNT, "wrong", "count"),
    ("chance_of_warm", _C_FIXED, "almost", "fixed"),
    ("chance_of_warm", _C.replace("reached.mean()", "reached.sum() / len(forecast)"), "correct", None),
    ("chance_of_warm", "import numpy as np\n\n\ndef chance_of_warm(forecast, edge):\n    return np.mean(forecast >= edge)\n",
     "correct", None),
    ("chance_of_warm", "def chance_of_warm(forecast, edge):\n    return 0.176\n", "almost", None),
    ("chance_of_warm", _C.replace("reached.mean()", "reached.mean() * 100"), "wrong", None),
]
