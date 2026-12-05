# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson fuzzy-control: Mamdani's shape becomes one number. The centroid takes the center of mass of
the shape, the mean of maximum the middle of its top. With rules, membership functions and a centroid, a fuzzy heater
keeps a simulated room at 20 °C, beside an on-off thermostat. centroid, mean_of_max and simulate, the functions the
learner writes, and their pictures.

The fan of the lesson fuzzy-inference gives the shapes of exercises 1 and 2: cold, mild and warm over the temperature,
and slow, medium and fast over the speed from 0 to 100 %. The heater has three rules over the same 0 to 100 %: if too
cold, then high; if right, then medium; if too warm, then low. Too cold is 1 at 16 °C or colder and 0 at 20 °C, right
a triangle from 16 °C over 20 °C to 24 °C, too warm 0 at 20 °C and 1 at 24 °C or warmer. The room loses a tenth of its
difference with the outside every step, and the heater adds 0.03 °C per percent of power. The code and the pictures
are the course's own."""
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

# --- the fan of fuzzy-inference, and its shapes ------------------------------------------------------------------------

SPEEDS = np.arange(0, 101)        # 0 to 100 %, in steps of 1 %: the speed of the fan, and the power of the heater
SLOW = np.clip((50 - SPEEDS) / 50, 0, 1)
MEDIUM = np.maximum(np.minimum((SPEEDS - 25) / 25, (75 - SPEEDS) / 25), 0)
FAST = np.clip((SPEEDS - 50) / 50, 0, 1)


def _cold(t: float) -> float:
    return max(min((16 - t) / 8, 1.0), 0.0)


def _mild(t: float) -> float:
    return max(min((t - 10) / 8, (26 - t) / 8), 0.0)


def _warm(t: float) -> float:
    return max(min((t - 18) / 10, 1.0), 0.0)


def fan_shape(t: float) -> np.ndarray:
    """Mamdani's shape of the fan at t: every output set cut off at its rule, joined with the maximum."""
    return np.maximum(np.maximum(np.minimum(SLOW, _cold(t)), np.minimum(MEDIUM, _mild(t))), np.minimum(FAST, _warm(t)))


def centroid(shape):
    """The course's solution of exercise 1: the center of mass of the shape."""
    weighted = shape * SPEEDS        # every speed times its degree
    return weighted.sum() / shape.sum()   # their sum divided by the sum of the degrees


def mean_of_max(shape):
    """The course's solution of exercise 2: the middle of the top of the shape."""
    top = shape == shape.max()       # True at every speed where the shape reaches its highest degree
    return SPEEDS[top].mean()        # the average of those speeds


# --- the heater and the room -------------------------------------------------------------------------------------------

TARGET = 20      # the temperature the room should have (°C)
OUTSIDE = 5      # the temperature outside (°C)
LEAK = 0.1       # the share of the difference with outside the room loses every step
HEAT = 0.03      # how many degrees the heater adds per percent of power, every step
START = 15       # the room starts at 15 °C
STEPS = 40       # the steps of the pictures under the checks
OUTSIDES = tuple(range(-5, 16))   # the outside temperatures of the block where the learner sets one
LONG = 60        # the steps of that block


def too_cold(t: float) -> float:
    return max(min((TARGET - t) / 4, 1.0), 0.0)


def right(t: float) -> float:
    return max(min((t - 16) / 4, (24 - t) / 4), 0.0)


def too_warm(t: float) -> float:
    return max(min((t - TARGET) / 4, 1.0), 0.0)


def heater_shape(t: float) -> np.ndarray:
    """Mamdani's shape of the heater at t: if too cold, then high; if right, then medium; if too warm, then low."""
    return np.maximum(np.maximum(np.minimum(FAST, too_cold(t)), np.minimum(MEDIUM, right(t))),
                      np.minimum(SLOW, too_warm(t)))


def fuzzy_heater(t: float) -> float:
    """The fuzzy controller: the power of the heater at t, the centroid of its shape."""
    return float(centroid(heater_shape(t)))


def on_off(t: float) -> float:
    """The on-off thermostat: full power below the target, none from the target on."""
    return 100.0 if t < TARGET else 0.0


def simulate(controller, start, steps):
    """The course's solution of exercise 3: the temperature of the room, step by step."""
    temps = [start]
    for k in range(steps):
        power = controller(temps[-1])    # how hard the heater works now, 0 to 100 %
        temps.append(temps[-1] + LEAK * (OUTSIDE - temps[-1]) + HEAT * power)
    return temps


def room(controller, start: float = START, steps: int = LONG, outside: float = OUTSIDE) -> list:
    """simulate with another temperature outside."""
    temps = [float(start)]
    for _ in range(steps):
        temps.append(temps[-1] + LEAK * (outside - temps[-1]) + HEAT * controller(temps[-1]))
    return temps


def half(t: float) -> float:
    """A heater that always works at half power."""
    return 50.0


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
    "en": {"speed": "speed of the fan (%)", "degree": "degree", "step": "step", "temp": "temperature (°C)",
           "centroid": "centroid", "mom": "mean of max", "fuzzy": "fuzzy", "on_off": "on-off", "target": "20 °C"},
    "nl": {"speed": "snelheid van de ventilator (%)", "degree": "graad", "step": "stap", "temp": "temperatuur (°C)",
           "centroid": "centroid", "mom": "midden van de top", "fuzzy": "fuzzy", "on_off": "aan-uit", "target": "20 °C"},
}


def _speed_panel(lang: str) -> chart.Panel:
    w = WORDS[lang]
    return chart.Panel((0, 100), (-0.06, 1.14), xlabel=w["speed"], ylabel=w["degree"], xticks=[0, 25, 50, 75, 100],
                       yticks=[0, 0.5, 1])


def _room_panel(lang: str, steps: int) -> chart.Panel:
    w = WORDS[lang]
    return chart.Panel((0, steps), (12, 26), xlabel=w["step"], ylabel=w["temp"], yticks=[15, 20, 25])


def _clipped(v: float, lo: float = -0.05, hi: float = 1.12) -> float:
    return min(max(v, lo), hi)


def _marker(p: chart.Panel, speed: float, words: str, y: float, dashed: bool = False, anchor: str = "middle") -> None:
    p.line([speed, speed], [-0.06, y - 0.08], "pred", 1.8, dashed=dashed)
    p.text(speed + 1.5 if anchor == "end" else speed, y, words, "ink-2", anchor=anchor)


IDEA_TEXT = {
    "en": {"title": "One number from the shape at 22 °C",
           "alt": "Mamdani's shape of the fan at 22 °C as a blue area over the speed from 0 to 100 %: a flat top at 0.5 from 38 to 62 % and a lower top at 0.4 from 70 to 100 %. A solid blue line at 63.8 %, the centroid, and a dashed one at 50 %, the middle of the top.",
           "note": "Blue: the joined shape of the fan at 22 °C. Solid line: the centroid, 63.8 %. Dashed: the mean of maximum, 50 %, the middle of the highest part only."},
    "nl": {"title": "Eén getal uit de vorm bij 22 °C",
           "alt": "De vorm van Mamdani voor de ventilator bij 22 °C als blauw vlak over de snelheid van 0 tot 100 %: een vlakke top op 0,5 van 38 tot 62 % en een lagere top op 0,4 van 70 tot 100 %. Een doorgetrokken blauwe lijn bij 63,8 %, de centroid, en een gestreepte bij 50 %, het midden van de top.",
           "note": "Blauw: de samengevoegde vorm van de ventilator bij 22 °C. Doorgetrokken lijn: de centroid, 63,8 %. Gestreept: het midden van de top, 50 %, alleen van het hoogste deel."},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t, w = IDEA_TEXT[lang], WORDS[lang]
    p = _speed_panel(lang)
    shape = fan_shape(22)
    p.area(list(SPEEDS), list(shape), "pred")
    p.line(list(SPEEDS), list(shape), "pred", 2.4)
    _marker(p, float(centroid(shape)), w["centroid"], 0.98)
    _marker(p, float(mean_of_max(shape)), w["mom"], 0.7, dashed=True, anchor="end")   # clear of the centroid line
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


def _temps(v, steps: int) -> list | None:
    """v as a list of steps + 1 finite temperatures, or None."""
    if not isinstance(v, (list, tuple, np.ndarray)):
        return None
    try:
        out = [_finite(x) for x in np.asarray(v, dtype=float).ravel()]
    except Exception:   # noqa: BLE001
        return None
    return out if len(out) == steps + 1 and None not in out else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "centroid": {"title": "Your centroid of the fan",
                     "alt": "Mamdani's shape of the fan at 22 °C as a blue area, with a blue line at your centroid.",
                     "head": "Blue: the joined shape of the fan at 22 °C, with a line at your `centroid` of it.",
                     "say": "Your centroid is {a} % at 22 °C and {b} % at 24 °C.",
                     "none": "Your `centroid` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "mean_of_max": {"title": "Your mean of maximum of the fan",
                        "alt": "Mamdani's shape of the fan at 22 °C as a blue area, with a dashed blue line at your mean of maximum.",
                        "head": "Blue: the joined shape of the fan at 22 °C, with a dashed line at your `mean_of_max` of it.",
                        "say": "Your mean of maximum is {a} % at 22 °C and {b} % at 24 °C.",
                        "none": "Your `mean_of_max` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "simulate": {"title": "Your simulate of the room",
                     "alt": "The temperature of the room over 40 steps from 15 °C: a blue line with the fuzzy heater and a dashed gray line with the on-off thermostat, both made with your simulate function, beside a dashed line at 20 °C.",
                     "head": "Your `simulate` from 15 °C for 40 steps. Blue: with `fuzzy_heater`. Dashed gray: with `on_off`.",
                     "say": "After 40 steps the fuzzy room is at {a} °C; the on-off room swings between {b} and {c} °C.",
                     "none": "Your `simulate` stops with an error, takes too long or gives no list of 41 temperatures: there is nothing to draw yet."},
    },
    "nl": {
        "centroid": {"title": "Je centroid van de ventilator",
                     "alt": "De vorm van Mamdani voor de ventilator bij 22 °C als blauw vlak, met een blauwe lijn bij je centroid.",
                     "head": "Blauw: de samengevoegde vorm van de ventilator bij 22 °C, met een lijn bij je `centroid` van deze vorm.",
                     "say": "Je centroid is {a} % bij 22 °C en {b} % bij 24 °C.",
                     "none": "Je `centroid` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "mean_of_max": {"title": "Je midden van de top van de ventilator",
                        "alt": "De vorm van Mamdani voor de ventilator bij 22 °C als blauw vlak, met een gestreepte blauwe lijn bij je midden van de top.",
                        "head": "Blauw: de samengevoegde vorm van de ventilator bij 22 °C, met een gestreepte lijn bij je `mean_of_max` van deze vorm.",
                        "say": "Je midden van de top is {a} % bij 22 °C en {b} % bij 24 °C.",
                        "none": "Je `mean_of_max` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "simulate": {"title": "Je simulatie van de kamer",
                     "alt": "De temperatuur van de kamer over 40 stappen vanaf 15 °C: een blauwe lijn met de fuzzy verwarming en een gestreepte grijze lijn met de aan-uitthermostaat, beide gemaakt met je eigen functie, naast een gestreepte lijn bij 20 °C.",
                     "head": "Je `simulate` vanaf 15 °C, 40 stappen lang. Blauw: met `fuzzy_heater`. Gestreept grijs: met `on_off`.",
                     "say": "Na 40 stappen is de fuzzy kamer {a} °C; de aan-uitkamer schommelt tussen {b} en {c} °C.",
                     "none": "Je `simulate` stopt met een fout, duurt te lang of geeft geen lijst met 41 temperaturen: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def _shape_picture(seen, key: str, dashed: bool) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang][key]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(fan_shape(t))) for t in (22, 24)])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    p = _speed_panel(lang)
    shape = fan_shape(22)
    p.area(list(SPEEDS), list(shape), "pred")
    p.line(list(SPEEDS), list(shape), "pred", 2.4)
    words = WORDS[lang]["centroid" if key == "centroid" else "mom"]
    _marker(p, _clipped(got[0], -2, 102), words, 0.98 if key == "centroid" else 0.7, dashed=dashed)
    say = w["say"].format(a=number(got[0], lang, 1), b=number(got[1], lang, 1))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def centroid_picture(seen) -> str:
    return _shape_picture(seen, "centroid", False)


def mean_of_max_picture(seen) -> str:
    return _shape_picture(seen, "mean_of_max", True)


def _room_lines(p: chart.Panel, fuzzy: list, onoff: list) -> None:
    steps = len(fuzzy) - 1
    p.line([0, steps], [TARGET, TARGET], "ink-3", 1.2, dashed=True)
    p.line(list(range(steps + 1)), [_clipped(v, 12.2, 25.8) for v in onoff], "ink-3", 1.8, dashed=True)
    p.line(list(range(steps + 1)), [_clipped(v, 12.2, 25.8) for v in fuzzy], "pred", 2.4)


def simulate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["simulate"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_temps(fn(ctrl, START, STEPS), STEPS) for ctrl in (fuzzy_heater, on_off)])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    fuzzy, onoff = got
    p = _room_panel(lang, STEPS)
    _room_lines(p, fuzzy, onoff)
    later = onoff[STEPS // 2:]
    say = w["say"].format(a=number(fuzzy[-1], lang, 1), b=number(min(later), lang, 1), c=number(max(later), lang, 1))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


# --- the block where the learner sets the temperature outside ------------------------------------------------------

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


def _outside(v) -> int:
    """A slider's value as one of OUTSIDES; OUTSIDE for anything else."""
    x = _finite(v)
    if x is None:
        return OUTSIDE
    return min(OUTSIDES, key=lambda s: abs(s - x))


EXPLORE_TEXT = {
    "en": {"title": "The room with {o} °C outside",
           "alt": "The temperature of the room over 60 steps from 15 °C, with the chosen temperature outside: a blue line with the fuzzy heater, a dashed gray line with the on-off thermostat, and a dashed line at 20 °C.",
           "head": "From 15 °C for 60 steps, with {o} °C outside. Blue: the fuzzy heater. Dashed gray: the on-off thermostat.",
           "say": "After 60 steps the fuzzy room is at {f} °C. The on-off room swings between {lo} and {hi} °C.",
           "course": "The fuzzy heater uses the course's centroid; once your `centroid` passes its check, it uses yours.",
           "yours": "The fuzzy heater uses your `centroid`."},
    "nl": {"title": "De kamer met {o} °C buiten",
           "alt": "De temperatuur van de kamer over 60 stappen vanaf 15 °C, met de gekozen temperatuur buiten: een blauwe lijn met de fuzzy verwarming, een gestreepte grijze lijn met de aan-uitthermostaat, en een gestreepte lijn bij 20 °C.",
           "head": "Vanaf 15 °C, 60 stappen lang, met {o} °C buiten. Blauw: de fuzzy verwarming. Gestreept grijs: de aan-uitthermostaat.",
           "say": "Na 60 stappen is de fuzzy kamer {f} °C. De aan-uitkamer schommelt tussen {lo} en {hi} °C.",
           "course": "De fuzzy verwarming gebruikt de centroid van de course. Komt je eigen `centroid` door de check, dan gebruikt de verwarming je eigen functie.",
           "yours": "De fuzzy verwarming gebruikt je `centroid`."},
}


def rooms_at(outside: float, centroid_fn=None) -> tuple:
    """The fuzzy room and the on-off room over LONG steps, and whether the learner's centroid made the fuzzy one."""
    if centroid_fn is not None:
        got = _call(lambda: _temps(room(lambda t: float(centroid_fn(heater_shape(t))), outside=outside), LONG))
        if isinstance(got, list):
            return got, room(on_off, outside=outside), True
    return room(fuzzy_heater, outside=outside), room(on_off, outside=outside), False


def explore_html(o, lang: str, centroid_fn=None) -> str:
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    o = _outside(o)
    fuzzy, onoff, mine = rooms_at(o, centroid_fn)
    p = _room_panel(lang, LONG)
    _room_lines(p, fuzzy, onoff)
    later = onoff[LONG // 2:]
    say = w["say"].format(f=number(fuzzy[-1], lang, 1), lo=number(min(later), lang, 1), hi=number(max(later), lang, 1))
    shown = number(o, lang, 0)
    body = (_note(w["head"].format(o=shown)) + _svg([p], w["alt"], lang) + _note(say)
            + _note(w["yours"] if mine else w["course"]))
    title = w["title"].format(o=shown)
    return yours.figure(title, body, alt=title)


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["centroid", "mean_of_max", "jump", "simulate", "swing"]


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
        if len(v) > 12:
            return "a list of " + str(len(v)) + " values that starts with " + _value(list(v[:4]))[:-1] + ", …]"
        inner = ", ".join(_value(x) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, (float, np.floating)):
        return repr(round(float(v), 6) + 0.0)
    if isinstance(v, np.integer):
        return repr(int(v))
    if isinstance(v, np.ndarray):
        if v.size <= 12:
            return "array(" + _value(v.round(6).tolist()) + ")"
        return "an array of " + str(v.size) + " numbers"
    return repr(v)


def _show(v):
    out = _value(v)
    return out if len(out) <= 300 else out[:300] + "…"


def _as_list(v):
    """Temperatures in a tuple or an array count as the same temperatures in a list."""
    if isinstance(v, (tuple, np.ndarray)):
        return [float(x) for x in np.asarray(v, dtype=float).ravel()]
    return v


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

_NAMES = {"np": np, "SPEEDS": SPEEDS}
_ROOM_NAMES = {"np": np, "OUTSIDE": OUTSIDE, "LEAK": LEAK, "HEAT": HEAT, "on_off": on_off,
               "fuzzy_heater": fuzzy_heater, "half": half}

# exercises 1 and 2: the shapes of the fan at 22 °C, then at 24, 12 and 26 °C, medium alone, and a flat shape
SHAPE_CASES = [(_Val("shape_22", fan_shape(22)),), (_Val("shape_24", fan_shape(24)),), (_Val("shape_12", fan_shape(12)),),
               (_Val("shape_26", fan_shape(26)),), (_Val("MEDIUM", MEDIUM),),
               (_Val("np.ones(101)", np.ones(101)),)]
_C_START = ("def centroid(shape):\n"
            "    weighted = ...   # every speed times its degree\n"
            "    return ...       # their sum divided by the sum of the degrees\n")
_C = (_C_START.replace("weighted = ...", "weighted = shape * SPEEDS")
      .replace("return ...      ", "return weighted.sum() / shape.sum()"))
_C_NO_DIVIDE = _C.replace("weighted.sum() / shape.sum()", "weighted.sum()")
_C_COUNT = _C.replace("weighted.sum() / shape.sum()", "weighted.sum() / len(shape)")
_C_PLAIN = _C.replace("weighted.sum() / shape.sum()", "SPEEDS.mean()")
_C_FIXED = _C.replace("weighted.sum() / shape.sum()", "weighted.sum() / 30.78")

_M_START = ("def mean_of_max(shape):\n"
            "    top = ...        # True at every speed where shape reaches its highest degree\n"
            "    return ...       # the average of the speeds where top is True\n")
_M = _M_START.replace("top = ...", "top = shape == shape.max()").replace("return ...      ", "return SPEEDS[top].mean()")
_M_FIRST = _M.replace("SPEEDS[top].mean()", "SPEEDS[shape.argmax()]")
_M_DEGREE = _M.replace("SPEEDS[top].mean()", "shape.max()")
_M_ALL = _M.replace("SPEEDS[top].mean()", "SPEEDS.mean()")
_M_SUPPORT = _M.replace("top = shape == shape.max()", "top = shape > 0")

# exercise 3: simulate. On-off from 15 °C for 3 steps, then from 22 °C, the fuzzy heater at 20 °C, half power from
# 5 °C, no steps at all, and the fuzzy heater from 15 °C for 10 steps
SIM_CASES = [(_Val("on_off", on_off), 15, 3), (_Val("on_off", on_off), 22, 2), (_Val("fuzzy_heater", fuzzy_heater), 20, 3),
             (_Val("half", half), 5, 2), (_Val("on_off", on_off), 15, 0), (_Val("fuzzy_heater", fuzzy_heater), 15, 10)]
_S_START = ("def simulate(controller, start, steps):\n"
            "    temps = [start]\n"
            "    for k in range(steps):\n"
            "        power = controller(temps[-1])   # how hard the heater works now, 0 to 100 %\n"
            "        ...                             # add the next temperature to temps\n"
            "    return temps\n")
_S = _S_START.replace("        ...                             # add the next temperature to temps\n",
                      "        temps.append(temps[-1] + LEAK * (OUTSIDE - temps[-1]) + HEAT * power)\n")
_S_SIGN = _S.replace("LEAK * (OUTSIDE - temps[-1])", "LEAK * (temps[-1] - OUTSIDE)")
_S_NO_HEAT = _S.replace(" + HEAT * power)", ")")
_S_NO_LEAK = _S.replace(" + LEAK * (OUTSIDE - temps[-1])", "")
_S_FULL = _S.replace("HEAT * power", "HEAT * 100")

EXERCISES = {
    "centroid": FunctionBox(
        name="centroid",
        picture=centroid_picture,
        function="centroid",
        names=_NAMES,
        start=_C_START,
        solution=_C,
        show=_show,
        visible=SHAPE_CASES[:1],
        hidden=SHAPE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-divide", wrong=_C_NO_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: the sum of the weighted speeds is not yet a speed, and grows with the size of the shape. What do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de som van de gewogen snelheden is nog geen snelheid, en groeit met de grootte van de vorm. Door welk getal deel je?"),
            Mistake("count", wrong=_C_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: dividing by the number of speeds counts speeds with degree 0 as well. A weighted average divides by the total weight; what is that here?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen door het aantal snelheden telt ook snelheden met graad 0 mee. Een gewogen gemiddelde deelt door het totale gewicht; wat is dat hier?"),
            Mistake("plain", wrong=_C_PLAIN,
                    en="`{call}` gives {got}, and it should give {want}: the plain average of all speeds is 50 for every shape. Where do the degrees of the shape come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gewone gemiddelde van alle snelheden is 50 voor elke vorm. Waar komen de graden van de vorm erbij?"),
            Mistake("fixed", wrong=_C_FIXED, state="almost",
                    en="Right for 22 °C. But `{call}` gives {got}, and it should give {want}: your code divides by 30.78, the sum of the degrees at 22 °C only. Which sum changes with the shape?",
                    nl="Goed voor 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn: je code deelt door 30,78, de som van de graden bij 22 °C alleen. Welke som verandert met de vorm?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: every speed times its degree, and the sum of that divided by the sum of the degrees.",
                      "nl": "Vervang de twee keer `...`: elke snelheid keer de graad, en de som daarvan gedeeld door de som van de graden."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(shape)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(shape)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `weighted` every speed in `SPEEDS` times its degree in `shape`, and do you divide the sum of `weighted` by the sum of `shape`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `weighted` elke snelheid in `SPEEDS` keer de graad in `shape`, en deel je de som van `weighted` door de som van `shape`?"},
            "almost": {"en": "Right for 22 °C. But `{call}` gives {got}, and it should give {want}. Does your function work for any shape?",
                       "nl": "Goed voor 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke vorm?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: the centroid of the shape at 22 °C is about 63.8 %, pulled from the top of medium toward the lower top of fast. At 24 °C it moves on to about 71.9 %.",
                        "nl": "Goed: de centroid van de vorm bij 22 °C is ongeveer 63,8 %, van de top van middel richting de lagere top van snel getrokken. Bij 24 °C schuift de centroid door naar ongeveer 71,9 %."},
        },
    ),
    "mean_of_max": FunctionBox(
        name="mean_of_max",
        picture=mean_of_max_picture,
        function="mean_of_max",
        names=_NAMES,
        start=_M_START,
        solution=_M,
        show=_show,
        visible=SHAPE_CASES[:1],
        hidden=SHAPE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("first", wrong=_M_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: `argmax` gives only the first speed of the top, its left edge. Which speeds lie on the top, and what is their middle?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `argmax` geeft alleen de eerste snelheid van de top, de linkerrand. Welke snelheden liggen op de top, en wat is het midden?"),
            Mistake("degree", wrong=_M_DEGREE,
                    en="`{call}` gives {got}, and it should give {want}: that is the height of the top, a degree, and not a speed. At which speeds is the shape that high?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de hoogte van de top, een graad, en geen snelheid. Bij welke snelheden is de vorm zo hoog?"),
            Mistake("all", wrong=_M_ALL, state="almost",
                    en="Right for 22 °C. But `{call}` gives {got}, and it should give {want}: your function gives 50 for every shape, the middle of all speeds. Which speeds does the boolean mask `top` pick?",
                    nl="Goed voor 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn: je functie geeft 50 voor elke vorm, het midden van alle snelheden. Welke snelheden kiest de boolean mask `top`?"),
            Mistake("support", wrong=_M_SUPPORT,
                    en="`{call}` gives {got}, and it should give {want}: `shape > 0` picks every speed with some degree, not only the top. Which comparison picks the speeds where the shape is highest?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `shape > 0` kiest elke snelheid met enige graad, en niet alleen de top. Welke vergelijking kiest de snelheden waar de vorm het hoogst is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: a boolean mask that is `True` where `shape` reaches its highest degree, and the average of the speeds where it is `True`.",
                      "nl": "Vervang de twee keer `...`: een boolean mask met `True` waar `shape` de hoogste graad haalt, en het gemiddelde van de snelheden met `True`."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(shape)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(shape)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `top` the boolean mask `shape == shape.max()`, and do you take the average of `SPEEDS[top]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `top` de boolean mask `shape == shape.max()`, en neem je het gemiddelde van `SPEEDS[top]`?"},
            "almost": {"en": "Right for 22 °C. But `{call}` gives {got}, and it should give {want}. Does your function work for any shape?",
                       "nl": "Goed voor 22 °C. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke vorm?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: at 22 °C the top is the flat top of medium, from 38 to 62 %, and its middle is 50 %. At 24 °C the top of fast is higher, and the answer jumps to 90 %.",
                        "nl": "Goed: bij 22 °C is de top de vlakke top van middel, van 38 tot 62 %, met het midden bij 50 %. Bij 24 °C is de top van snel hoger, en het antwoord springt naar 90 %."},
        },
    ),
    "simulate": FunctionBox(
        name="simulate",
        picture=simulate_picture,
        function="simulate",
        names=_ROOM_NAMES,
        start=_S_START,
        solution=_S,
        show=_show,
        collect=_as_list,
        visible=SIM_CASES[:1],
        hidden=SIM_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("sign", wrong=_S_SIGN,
                    en="`{call}` gives {got}, and it should give {want}: with `temps[-1] - OUTSIDE` the room gains heat from the cold outside. A warm room loses heat to the cold outside; which way round does the difference go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `temps[-1] - OUTSIDE` krijgt de kamer warmte van de kou buiten. Een warme kamer geeft warmte af aan de kou buiten; welke kant op gaat het verschil?"),
            Mistake("no-heat", wrong=_S_NO_HEAT,
                    en="`{call}` gives {got}, and it should give {want}: the heater adds nothing, so the room only cools. Where does `power` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de verwarming voegt niets toe, en de kamer koelt alleen af. Waar komt `power` erbij?"),
            Mistake("no-leak", wrong=_S_NO_LEAK,
                    en="`{call}` gives {got}, and it should give {want}: the room loses no heat to the outside, so every step only adds. What does `LEAK` do with the difference between inside and outside?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de kamer geeft geen warmte af aan buiten, en elke stap telt alleen op. Wat doet `LEAK` met het verschil tussen binnen en buiten?"),
            Mistake("full", wrong=_S_FULL, state="almost",
                    en="Right for the on-off thermostat from 15 °C. But `{call}` gives {got}, and it should give {want}: your heater always works at 100 %, whatever the controller says. Which name holds the power of this step?",
                    nl="Goed voor de aan-uitthermostaat vanaf 15 °C. Maar `{call}` geeft {got}, en het moet {want} zijn: je verwarming werkt altijd op 100 %, wat de controller ook zegt. Welke naam bevat het vermogen van deze stap?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a line that adds the next temperature to `temps`: the last temperature, plus `LEAK` times the difference with `OUTSIDE`, plus `HEAT` times `power`.",
                      "nl": "Vervang de `...` door een regel: voeg de volgende temperatuur toe aan `temps`, de laatste temperatuur plus `LEAK` keer het verschil met `OUTSIDE`, plus `HEAT` keer `power`."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(controller, start, steps)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(controller, start, steps)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every step add `temps[-1] + LEAK * (OUTSIDE - temps[-1]) + HEAT * power` to `temps`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Voegt elke stap `temps[-1] + LEAK * (OUTSIDE - temps[-1]) + HEAT * power` toe aan `temps`?"},
            "almost": {"en": "Right for the on-off thermostat from 15 °C. But `{call}` gives {got}, and it should give {want}. Does your function work for any controller and any start?",
                       "nl": "Goed voor de aan-uitthermostaat vanaf 15 °C. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke controller en elk begin?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of temperatures. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst met temperaturen zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: from 15 °C the on-off thermostat heats at full power to 17.0, 18.8 and 20.42 °C. In the picture, the fuzzy room creeps up to 20 °C and stays, while the on-off room keeps swinging around it.",
                        "nl": "Goed: vanaf 15 °C verwarmt de aan-uitthermostaat op vol vermogen naar 17,0, 18,8 en 20,42 °C. In de afbeelding kruipt de fuzzy kamer naar 20 °C en blijft daar, terwijl de aan-uitkamer eromheen blijft schommelen."},
        },
    ),
}

CASES = [
    ("centroid", _C_START, "empty", None),
    ("centroid", _C, "correct", None),
    ("centroid", _C_NO_DIVIDE, "wrong", "no-divide"),
    ("centroid", _C_COUNT, "wrong", "count"),
    ("centroid", _C_PLAIN, "wrong", "plain"),
    ("centroid", _C_FIXED, "almost", "fixed"),
    ("centroid", "def centroid(shape):\n    return (shape * SPEEDS).sum() / shape.sum()\n", "correct", None),
    ("centroid", "def centroid(shape):\n    return np.average(SPEEDS, weights=shape)\n", "correct", None),
    ("centroid", _C_START.replace("weighted = ...", "weighted = shape * SPEEDS"), "wrong", "dots-left"),
    ("centroid", _C.replace("shape * SPEEDS", "shape + SPEEDS"), "wrong", None),
    ("mean_of_max", _M_START, "empty", None),
    ("mean_of_max", _M, "correct", None),
    ("mean_of_max", _M_FIRST, "wrong", "first"),
    ("mean_of_max", _M_DEGREE, "wrong", "degree"),
    ("mean_of_max", _M_ALL, "almost", "all"),
    ("mean_of_max", _M_SUPPORT, "wrong", "support"),
    ("mean_of_max", "def mean_of_max(shape):\n    return SPEEDS[shape == shape.max()].mean()\n", "correct", None),
    ("mean_of_max", "def mean_of_max(shape):\n    top = np.isclose(shape, shape.max())\n    return np.mean(SPEEDS[top])\n",
     "correct", None),
    ("mean_of_max", _M_START.replace("top = ...", "top = shape == shape.max()"), "wrong", "dots-left"),
    ("simulate", _S_START, "empty", None),
    ("simulate", _S, "correct", None),
    ("simulate", _S_SIGN, "wrong", "sign"),
    ("simulate", _S_NO_HEAT, "wrong", "no-heat"),
    ("simulate", _S_NO_LEAK, "wrong", "no-leak"),
    ("simulate", _S_FULL, "almost", "full"),
    ("simulate", _S.replace("temps.append(temps[-1] + LEAK * (OUTSIDE - temps[-1]) + HEAT * power)",
                            "now = temps[-1]\n        temps.append(now - LEAK * (now - OUTSIDE) + HEAT * power)"), "correct", None),
    ("simulate", "def simulate(controller, start, steps):\n    temps = [start]\n    for k in range(steps):\n"
                 "        temps = temps + [temps[-1] * 0.9 + 0.5 + 0.03 * controller(temps[-1])]\n    return temps\n",
     "correct", None),
    ("simulate", _S.replace("temps.append(", "temps = (").replace("HEAT * power)", "HEAT * power)\n        temps = [temps]"),
     "wrong", None),
]
