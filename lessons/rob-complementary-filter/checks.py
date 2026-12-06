# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-complementary-filter: a robot that balances on two wheels estimates how far it tilts from
a gyroscope, which is smooth but drifts once you add it up, and an accelerometer, which never drifts but shakes. The
learner writes one step of a complementary filter (blend) and runs it over all readings (estimate); nine situations are
sorted by the sensor to trust. The figures of the gyroscope added up and of the accelerometer, the slider over the
blend factor alpha, and the pictures of the learner's estimates. The readings come from a fixed seed: every run draws
the same."""
import contextlib
import copy
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the robot, its sensors and the course's functions ----------------------------------------------------------------

DT = 0.01            # 100 readings per second
SECONDS = 10
STEPS = 1000         # SECONDS / DT
ALPHA = 0.98         # the share of the gyroscope in every step
BIAS = 0.5           # the gyroscope reads 0.5 degrees per second too much
GYRO_NOISE = 0.3     # degrees per second
ACCEL_NOISE = 3.0    # degrees: the accelerometer shakes with every bump
SEED = 7
ALPHAS = (0.0, 0.5, 0.8, 0.9, 0.95, 0.98, 0.99, 0.995, 0.999, 1.0)   # the stops of the slider
START_ALPHA = 0.5


def true_tilt(t: float) -> float:
    """How far the robot tilts at time t, in degrees: it rocks 10 degrees forward and back, once every 5 seconds."""
    return 10 * math.sin(2 * math.pi * t / 5)


def _make_readings() -> tuple:
    """The true tilt after every step, and the (rate, accel) pair the two sensors give in that step."""
    rng = np.random.default_rng(SEED)
    tilt = [true_tilt(k * DT) for k in range(STEPS + 1)]
    gyro = rng.normal(0, GYRO_NOISE, STEPS)
    accel = rng.normal(0, ACCEL_NOISE, STEPS)
    readings = []
    for k in range(STEPS):
        rate = (tilt[k + 1] - tilt[k]) / DT + BIAS + gyro[k]
        readings.append((round(float(rate), 3), round(float(tilt[k + 1] + accel[k]), 3)))
    return tilt[1:], readings


TRUTH, READINGS = _make_readings()
TIMES = [round((k + 1) * DT, 2) for k in range(STEPS)]


def blend(angle, rate, accel):
    """One step of the complementary filter: add up the gyroscope, then pull the result a little to the accelerometer."""
    gyro_angle = angle + rate * DT
    return ALPHA * gyro_angle + (1 - ALPHA) * accel


def estimate(readings) -> list:
    """The estimate after every (rate, accel) pair, from a robot that starts upright."""
    angle = 0.0
    angles = []
    for rate, accel in readings:
        angle = blend(angle, rate, accel)
        angles.append(angle)
    return angles


def filtered(alpha: float, readings=None) -> list:
    """The complementary filter with another alpha: 0 is the accelerometer alone, 1 the gyroscope added up alone."""
    angle = 0.0
    angles = []
    for rate, accel in READINGS if readings is None else readings:
        angle = alpha * (angle + rate * DT) + (1 - alpha) * accel
        angles.append(angle)
    return angles


def mean_off(angles) -> float:
    """How far the angles are from the true tilt, on average, in degrees."""
    return float(np.mean(np.abs(np.array(angles) - np.array(TRUTH))))


def end_off(angles) -> float:
    """How far the last angle is from the true tilt, in degrees."""
    return abs(angles[-1] - TRUTH[-1])


def steady_off(alpha: float = ALPHA, bias: float = BIAS) -> float:
    """Where a filter on a robot that stands still settles when its gyroscope reads `bias` too much: the error each step
    adds and the pull back to the accelerometer balance at alpha * bias * DT / (1 - alpha)."""
    return alpha * bias * DT / (1 - alpha)


def example_lines() -> list:
    """What the worked example prints."""
    return ["10.2", "10.256"]


# --- words and numbers -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 0.25, 0.5, 2; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 230) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


_X = (0, 10)
_Y = (-20, 20)


def _panel(title: str, w: dict) -> chart.Panel:
    return chart.Panel(_X, _Y, title=title, xticks=[0, 2, 4, 6, 8, 10], yticks=[-20, -10, 0, 10, 20],
                       xlabel=w["x"], ylabel=w["y"])


def _readings(p: chart.Panel) -> None:
    """Every fourth reading of the accelerometer as a small gray dot, so the lines on top stay visible."""
    p.points(TIMES[3::4], [a for _, a in READINGS][3::4], "data", 1.4)


def _clipped(values) -> list:
    """Values held inside the panel, so a wild estimate stays a line at the edge."""
    return [min(max(v, _Y[0] - 1), _Y[1] + 1) for v in values]


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"gyro": "Gyroscope, added up", "accel": "Accelerometer", "x": "time (s)", "y": "tilt (°)",
           "truth": "true tilt", "off": "{off}° off",
           "alt_gyro": "The tilt of a robot that rocks 10° forward and back, dashed, and the angle its gyroscope gives when "
                       "you add up its readings: smooth, but it drifts upward and is {off}° off after 10 seconds.",
           "alt_accel": "The same true tilt, dashed, and the angle the accelerometer reads from the direction of "
                        "gravity: it never drifts, but it shakes a few degrees up and down with every reading."},
    "nl": {"gyro": "Gyroscoop, opgeteld", "accel": "Versnellingsmeter", "x": "tijd (s)", "y": "kanteling (°)",
           "truth": "echte kanteling", "off": "{off}° ernaast",
           "alt_gyro": "De kanteling van een wiegende robot, 10° naar voren en achteren, gestreept, en de hoek uit de "
                       "opgetelde metingen van de gyroscoop: glad, en toch loopt de hoek omhoog weg en zit na 10 seconden "
                       "{off}° ernaast.",
           "alt_accel": "Dezelfde echte kanteling, gestreept, en de hoek van de versnellingsmeter uit de richting van de "
                        "zwaartekracht: de hoek loopt nooit weg, maar schudt bij elke meting een paar graden op en neer."},
}


def idea_html(lang: str) -> str:
    """The figures of the idea: the gyroscope added up drifts away from the true tilt, and the accelerometer shakes
    around it."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    gyro = filtered(1.0)
    off = num(end_off(gyro), lang, 1)
    p = _panel(w["gyro"], w)
    p.line(TIMES, TRUTH, "ink-3", 1.4, dashed=True)
    p.line(TIMES, gyro, "ink", 2.0)
    p.line([10, 10], [TRUTH[-1], gyro[-1]], "loss", 2.6)
    p.text(9.8, 17, w["off"].format(off=off), "loss", anchor="end", halo=True)   # above the curves, by the gap
    q = _panel(w["accel"], w)
    _readings(q)
    q.line(TIMES, TRUTH, "ink", 1.8, dashed=True)
    q.text(0.3, 17, w["truth"], "ink", anchor="start", halo=True)
    return (_svg([p], w["alt_gyro"].format(off=off), lang) + _svg([q], w["alt_accel"], lang))


# --- the slider over alpha ---------------------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "α = {a}", "panel": "Complementary filter", "x": "time (s)", "y": "tilt (°)",
           "alt": "The true tilt of the robot, dashed, the shaky readings of the accelerometer as gray dots, and the estimate "
                  "of a complementary filter with α = {a}, on average {mean}° off.",
           "said": "**α = {a}**: the estimate is on average {mean}° off the true tilt, and {end}° off after 10 seconds.",
           "accel": " With α = 0, the filter is the accelerometer alone.",
           "gyro": " With α = 1, the filter is the gyroscope added up alone: it drifts."},
    "nl": {"title": "α = {a}", "panel": "Complementary filter", "x": "tijd (s)", "y": "kanteling (°)",
           "alt": "De echte kanteling van de robot, gestreept, de schuddende metingen van de versnellingsmeter als grijze stippen, "
                  "en de schatting van een complementary filter met α = {a}, gemiddeld {mean}° ernaast.",
           "said": "**α = {a}**: de schatting zit gemiddeld {mean}° naast de echte kanteling, en na 10 seconden {end}°.",
           "accel": " Met α = 0 is het filter de versnellingsmeter alleen.",
           "gyro": " Met α = 1 is het filter de opgetelde gyroscoop alleen: de schatting loopt weg."},
}


def alpha_frame(a, lang: str) -> tuple:
    """For the slider: the estimate of the filter with blend factor a beside the true tilt and the accelerometer, and
    the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    try:
        a = float(a)
    except (TypeError, ValueError):
        a = START_ALPHA
    a = min(ALPHAS, key=lambda v: abs(v - a)) if math.isfinite(a) else START_ALPHA
    angles = filtered(a)
    shown = num(a, lang, 3)
    mean, end = num(mean_off(angles), lang), num(end_off(angles), lang)
    p = _panel(t["panel"], t)
    _readings(p)
    p.line(TIMES, TRUTH, "ink-3", 1.4, dashed=True)
    p.line(TIMES, angles, "ink", 2.2)
    said = t["said"].format(a=shown, mean=mean, end=end)
    said += t["accel"] if a == 0 else t["gyro"] if a == 1 else ""
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(a=shown))}</div>')
    body = title + _svg([p], t["alt"].format(a=shown, mean=mean), lang, height=250)
    return body, said


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together
MOST_ANGLES = 5000    # a picture reads at most this many of the learner's angles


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


def _number(v):
    """v as a finite float, or None; True and False are not numbers here."""
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        out = float(v)
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) and abs(out) < 1e12 else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "blend": {
            "title": "Your blend",
            "head": "Your `blend`, 1000 times in a row on the readings of the rocking robot: blue is your estimate, "
                    "dashed the true tilt, gray dots the accelerometer.",
            "same": "Right: your estimate follows the true tilt, on average {mean}° off.",
            "other": "Your estimate is on average {mean}° off the true tilt, and the course's {want}°.",
            "none": "Your `blend` stops with an error, takes too long or gives something other than a number: there is "
                    "nothing to draw yet."},
        "estimate": {
            "title": "Your estimate",
            "head": "Your `estimate` on the 1000 readings of the rocking robot: blue is your estimate, dashed the true "
                    "tilt, gray dots the accelerometer.",
            "same": "Right: your estimate follows the true tilt, on average {mean}° off.",
            "count": "Your list has {got} angles, and the course's has {want}.",
            "other": "Your estimate is on average {mean}° off the true tilt, and the course's {want}°.",
            "none": "Your `estimate` stops with an error, takes too long or gives something other than a list of "
                    "numbers: there is nothing to draw yet."},
    },
    "nl": {
        "blend": {
            "title": "Je mengstap",
            "head": "Je `blend`, 1000 keer achter elkaar op de metingen van de wiegende robot: blauw is je schatting, "
                    "gestreept de echte kanteling, grijze stippen de versnellingsmeter.",
            "same": "Goed: je schatting volgt de echte kanteling, gemiddeld {mean}° ernaast.",
            "other": "Je schatting zit gemiddeld {mean}° naast de echte kanteling, en de schatting van de course {want}°.",
            "none": "Je `blend` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog niets "
                    "te tekenen."},
        "estimate": {
            "title": "Je schatting",
            "head": "Je `estimate` op de 1000 metingen van de wiegende robot: blauw is je schatting, gestreept de echte "
                    "kanteling, grijze stippen de versnellingsmeter.",
            "same": "Goed: je schatting volgt de echte kanteling, gemiddeld {mean}° ernaast.",
            "count": "Je lijst heeft {got} hoeken, en de lijst van de course {want}.",
            "other": "Je schatting zit gemiddeld {mean}° naast de echte kanteling, en de schatting van de course {want}°.",
            "none": "Je `estimate` stopt met een fout, duurt te lang of geeft iets anders dan een lijst getallen: er valt "
                    "nog niets te tekenen."},
    },
}


def _estimate_body(w: dict, mine: list, say: str, lang: str) -> str:
    """The accelerometer as gray dots, the true tilt dashed and the learner's estimate in blue on one panel."""
    p = chart.Panel(_X, _Y, xticks=[0, 2, 4, 6, 8, 10], yticks=[-20, -10, 0, 10, 20],
                    xlabel=IDEA_TEXT[lang]["x"], ylabel=IDEA_TEXT[lang]["y"])
    _readings(p)
    p.line(TIMES, TRUTH, "ink-3", 1.4, dashed=True)
    p.line(TIMES[:len(mine)], _clipped(mine), "pred", 2.2)
    return _note(w["head"]) + _svg([p], w["title"], lang) + _note(say)


def _say(w: dict, mine: list, lang: str) -> str:
    course = estimate(READINGS)
    if len(mine) == len(course) and all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-6) for a, b in zip(mine, course)):
        return w["same"].format(mean=num(mean_off(mine), lang))
    return w["other"].format(mean=num(mean_off(mine), lang), want=num(mean_off(course), lang))


def blend_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["blend"]
    fn = _fn(seen)

    def run():
        angle, out = 0.0, []
        for rate, accel in READINGS:
            angle = _number(fn(angle, rate, accel))
            if angle is None:
                return None
            out.append(angle)
        return out

    got = None if fn is None else _call(run)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    return yours.figure(w["title"], _estimate_body(w, got, _say(w, got, lang), lang), alt=w["title"])


def estimate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["estimate"]
    fn = _fn(seen)

    def run():
        out = fn(copy.deepcopy(READINGS))
        if not isinstance(out, (list, tuple)) or not out:
            return None
        angles = [_number(a) for a in list(out)[:MOST_ANGLES]]
        return None if any(a is None for a in angles) else angles

    got = None if fn is None else _call(run)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    if len(got) != STEPS:
        say = w["count"].format(got=len(got), want=STEPS)
        return yours.figure(w["title"], _estimate_body(w, got[:STEPS], say, lang), alt=w["title"])
    return yours.figure(w["title"], _estimate_body(w, got, _say(w, got, lang), lang), alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "alpha" is the choice question at the end.
REQUIRED = ["blend", "estimate", "trust", "alpha"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _short(v: float) -> str:
    out = f"{round(float(v), 4) + 0.0:g}"
    return "0" if out == "-0" else out


def _numeric(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_))


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to four decimals: 0.53, and a list of angles as
    [0.98, 1.9404, 2.1016]."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(bool(v)) if v is not None else "None"
    if _numeric(v):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if isinstance(v, (tuple, list)) and all(_numeric(x) for x in v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(float(x)) for x in v[:6])
        inner += ", …" if len(v) > 6 else ""
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 3: nine situations by the sensor to trust
_FAST = {"en": "Is this a change of the tilt over less than a second?",
         "nl": "Is dit een verandering van de kanteling binnen een seconde?"}
_SLOW_NUDGE = {"en": "Which sensor knows the tilt itself, not only how fast it changes?",
               "nl": "Welke sensor kent de kanteling zelf, en niet alleen hoe snel de kanteling verandert?"}
_NEITHER = {"en": "Does gravity look any different to the robot when this changes?",
            "nl": "Ziet de zwaartekracht er voor de robot anders uit als dit verandert?"}

TRUST_SORT = Sort(
    name="trust",
    groups={
        "gyro": {"en": "Trust the gyroscope", "nl": "Vertrouw de gyroscoop"},
        "accel": {"en": "Trust the accelerometer", "nl": "Vertrouw de versnellingsmeter"},
        "neither": {"en": "Neither of the two", "nl": "Geen van beide"},
    },
    items={
        "tip": {"en": "**Quick tip.** The robot tips 10° forward in a tenth of a second.",
                "nl": "**Snelle kanteling.** De robot kantelt in een tiende seconde 10° naar voren."},
        "cable": {"en": "**Cable on the floor.** A wheel rolls over a cable, and the robot shakes for a moment.",
                  "nl": "**Kabel op de vloer.** Een wiel rolt over een kabel, en de robot schudt even."},
        "hum": {"en": "**Motor hum.** The motors make the body shake fifty times per second.",
                "nl": "**Brommende motoren.** De motoren laten de romp vijftig keer per seconde trillen."},
        "hour": {"en": "**After an hour.** The gyroscope has added up its small error for an hour.",
                 "nl": "**Na een uur.** De gyroscoop telt al een uur een kleine fout op."},
        "start": {"en": "**Switched on.** The robot starts up and does not know its tilt yet.",
                  "nl": "**Net aan.** De robot start op en kent de eigen kanteling nog niet."},
        "ramp": {"en": "**Long ramp.** The robot stands still for a minute on a ramp of 5°.",
                 "nl": "**Lange helling.** De robot staat een minuut stil op een helling van 5°."},
        "north": {"en": "**Facing north.** Which way the robot faces around the vertical axis, after an hour.",
                  "nl": "**Naar het noorden.** Welke kant de robot op kijkt om de verticale as, na een uur."},
        "room": {"en": "**Spot in the room.** Where on the floor the robot stands.",
                 "nl": "**Plek in de kamer.** Waar op de vloer de robot staat."},
        "speed": {"en": "**Driving speed.** How fast the robot drives, after a minute of driving.",
                  "nl": "**Rijsnelheid.** Hoe snel de robot rijdt, na een minuut rijden."},
    },
    solution={"tip": "gyro", "cable": "gyro", "hum": "gyro", "hour": "accel", "start": "accel", "ramp": "accel",
              "north": "neither", "room": "neither", "speed": "neither"},
    nudge={"tip": _FAST, "cable": _FAST, "hum": _FAST, "hour": _SLOW_NUDGE, "start": _SLOW_NUDGE,
           "ramp": _SLOW_NUDGE, "north": _NEITHER, "room": _NEITHER, "speed": _NEITHER},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the nine situations again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de negen situaties opnieuw uit."},
        "empty": {"en": "Give each of the nine situations the sensor the robot should trust.",
                  "nl": "Geef bij elk van de negen situaties aan welke sensor de robot moet vertrouwen."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. Over less than a second, the gyroscope is smooth and the accelerometer shakes with every bump. Over minutes, the gyroscope drifts and the accelerometer still knows where gravity is. Which way the robot faces, where it is and how fast it drives change nothing about gravity, and the gyroscope drifts on them: these need other sensors.",
                    "nl": "Alle {n} kloppen. Binnen een seconde is de gyroscoop glad en schudt de versnellingsmeter bij elke hobbel. Over minuten loopt de gyroscoop weg en weet de versnellingsmeter nog steeds waar de zwaartekracht is. De kijkrichting van de robot, de plek en de snelheid veranderen niets aan de zwaartekracht, en de gyroscoop loopt erop weg: deze dingen vragen om andere sensoren."},
    },
)

# exercise 1: blend, first from upright with a fast gyroscope, then other angles
B_CASES = [(_Val("0.0", 0.0), _Val("50.0", 50.0), _Val("2.0", 2.0)),
           (_Val("10.0", 10.0), _Val("20.0", 20.0), _Val("13.0", 13.0)),
           (_Val("-5.0", -5.0), _Val("0.0", 0.0), _Val("5.0", 5.0)),
           (_Val("3.0", 3.0), _Val("-100.0", -100.0), _Val("0.0", 0.0)),
           (_Val("0.0", 0.0), _Val("0.0", 0.0), _Val("0.0", 0.0)),
           (_Val("20.0", 20.0), _Val("10.0", 10.0), _Val("-20.0", -20.0)),
           (_Val("1.5", 1.5), _Val("0.5", 0.5), _Val("1.5", 1.5))]
_B_START = ("def blend(angle, rate, accel):\n"
            "    # angle: the last estimate in degrees; rate: the gyroscope in degrees per second\n"
            "    # accel: the angle the accelerometer gives, in degrees\n"
            "    gyro_angle = ...\n"
            "    return ...\n")


def _b(gyro: str = "angle + rate * DT", out: str = "ALPHA * gyro_angle + (1 - ALPHA) * accel") -> str:
    return _B_START.replace("gyro_angle = ...", f"gyro_angle = {gyro}").replace("return ...", f"return {out}")


_B = _b()
_B_SWAP = _b(out="ALPHA * accel + (1 - ALPHA) * gyro_angle")
_B_NO_DT = _b(gyro="angle + rate")
_B_RATE = _b(gyro="rate * DT")
_B_HALF = _b(out="(gyro_angle + accel) / 2")

# exercise 2: estimate, a drive of three readings first, then other readings
_RUN = [(100.0, 0.0), (100.0, 0.0), (0.0, 10.0)]
E_CASES = [(_Val("[(100.0, 0.0), (100.0, 0.0), (0.0, 10.0)]", _RUN),),
           (_Val("[]", []),),
           (_Val("[(0.0, 5.0)]", [(0.0, 5.0)]),),
           (_Val("[(0.5, 0.0)] * 4", [(0.5, 0.0)] * 4),),
           (_Val("[(-200.0, 1.0), (50.0, -1.0)]", [(-200.0, 1.0), (50.0, -1.0)]),),
           (_Val("[(0.0, 10.0)] * 6", [(0.0, 10.0)] * 6),),
           (_Val("READINGS[:5]", READINGS[:5]),)]
_E_START = ("def estimate(readings):\n"
            "    # readings: one (rate, accel) pair for every time step\n"
            "    angle = 0.0\n"
            "    angles = []\n"
            "    for rate, accel in readings:\n"
            "        angle = ...\n"
            "        angles.append(...)\n"
            "    return angles\n")


def _e(angle: str = "blend(angle, rate, accel)", append: str = "angle") -> str:
    return _E_START.replace("angle = ...", f"angle = {angle}").replace("angles.append(...)", f"angles.append({append})")


_E = _e()
_E_RESTART = _e(angle="blend(0.0, rate, accel)")
_E_SWAP = _e(angle="blend(angle, accel, rate)")
_E_ACCEL = _e(append="accel")

_NAMES = {"ALPHA": ALPHA, "DT": DT}

EXERCISES = {
    "trust": TRUST_SORT,
    "blend": FunctionBox(
        name="blend",
        picture=blend_picture,
        function="blend",
        names=dict(_NAMES),
        start=_B_START,
        solution=_B,
        show=_show,
        visible=B_CASES[:1],
        hidden=B_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swap", wrong=_B_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: your filter gives the accelerometer 98% and the gyroscope 2%. Which of the two should get `ALPHA`, the large share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je filter geeft de versnellingsmeter 98% en de gyroscoop 2%. Welke van de twee krijgt `ALPHA`, het grote deel?"),
            Mistake("no-dt", wrong=_B_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}: your `gyro_angle` adds a whole second of turning in every step. One step lasts `DT` seconds: what do you multiply the `rate` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `gyro_angle` telt in elke stap een hele seconde draaien op. Eén stap duurt `DT` seconden: waarmee vermenigvuldig je de `rate`?"),
            Mistake("rate", wrong=_B_RATE,
                    en="`{call}` gives {got}, and it should give {want}: your `gyro_angle` is only the turn of this step. The gyroscope says how much the tilt changed: from which angle does it change?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `gyro_angle` is alleen de draai van deze stap. De gyroscoop zegt hoeveel de kanteling veranderde: vanaf welke hoek?"),
            Mistake("half", wrong=_B_HALF,
                    en="`{call}` gives {got}, and it should give {want}: your filter takes the plain average of the two angles, and the shaking of the accelerometer comes through for half. How large a share should the gyroscope get?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je filter neemt het gewone gemiddelde van de twee hoeken, en het schudden van de versnellingsmeter komt voor de helft door. Hoe groot is het deel van de gyroscoop?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the angle from the gyroscope, and the blend of the two angles.",
                      "nl": "Vervang de twee keer `...`: de hoek uit de gyroscoop, en de mix van de twee hoeken."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(angle, rate, accel)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(angle, rate, accel)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `gyro_angle` the old angle plus the `rate` times `DT`, and does the result take `ALPHA` of it and `1 - ALPHA` of `accel`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `gyro_angle` de oude hoek plus de `rate` keer `DT`, en neemt de uitkomst `ALPHA` daarvan en `1 - ALPHA` van `accel`?"},
            "almost": {"en": "Right for `blend(0.0, 50.0, 2.0)`. But `{call}` gives {got}, and it should give {want}. Does your function use the three numbers it gets?",
                       "nl": "Goed voor `blend(0.0, 50.0, 2.0)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de drie getallen uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with a `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met een `return`-regel?"},
            "correct": {"en": "Right: from upright, 50 degrees per second for 0.01 s is 0.5°, and 0.98 · 0.5 + 0.02 · 2 = 0.53°. The picture runs your `blend` on all 1000 readings of the rocking robot.",
                        "nl": "Goed: vanaf rechtop is 50 graden per seconde gedurende 0,01 s 0,5°, en 0,98 · 0,5 + 0,02 · 2 = 0,53°. Het plaatje laat je `blend` alle 1000 metingen van de wiegende robot doorlopen."},
        },
    ),
    "estimate": FunctionBox(
        name="estimate",
        picture=estimate_picture,
        function="estimate",
        names={"blend": blend, "READINGS": READINGS},
        start=_E_START,
        solution=_E,
        show=_show,
        visible=E_CASES[:1],
        hidden=E_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("restart", wrong=_E_RESTART,
                    en="`{call}` gives {got}, and it should give {want}: every step of yours starts again from upright. The filter builds on its last estimate: which angle goes into the next step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk van je stappen begint weer bij rechtop. Het filter bouwt voort op de vorige schatting: welke hoek gaat de volgende stap in?"),
            Mistake("swap", wrong=_E_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: your `blend` gets the gyroscope and the accelerometer the wrong way round. In which order does `blend` take them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `blend` krijgt de gyroscoop en de versnellingsmeter in de verkeerde volgorde. In welke volgorde neemt `blend` de twee?"),
            Mistake("accel", wrong=_E_ACCEL,
                    en="`{call}` gives {got}, and it should give {want}: your list keeps the readings of the accelerometer, with all their shaking. Which angle do you append after each step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bewaart de metingen van de versnellingsmeter, met al het schudden. Welke hoek voeg je na elke stap toe?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the new estimate after each step, and what goes into the list.",
                      "nl": "Vervang de twee keer `...`: de nieuwe schatting na elke stap, en wat er in de lijst komt."},
            "arguments": {"en": "The check calls `{call}`, with one list, and the `def` line of your function has another number of names between its parentheses. Can you keep `(readings)`?",
                          "nl": "De check roept `{call}` aan, met één lijst, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(readings)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every step call `blend` with the last estimate and the two readings of this step, and append the new estimate to `angles`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Roept elke stap `blend` aan met de vorige schatting en de twee metingen van deze stap, en voegt elke stap de nieuwe schatting toe aan `angles`?"},
            "almost": {"en": "Right for the three readings. But `{call}` gives {got}, and it should give {want}. Does your function use the `readings` it gets?",
                       "nl": "Goed voor de drie metingen. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `readings` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of angles. Does it still end with `return angles`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst hoeken zijn. Eindigt je functie nog met `return angles`?"},
            "correct": {"en": "Right: two steps of the gyroscope at 100 degrees per second give 0.98° and 1.94°, and the third step pulls 2% of the way to the accelerometer's 10°: 2.1°. Each estimate builds on the one before.",
                        "nl": "Goed: twee stappen van de gyroscoop op 100 graden per seconde geven 0,98° en 1,94°, en de derde stap trekt 2% van de weg naar de 10° van de versnellingsmeter: 2,1°. Elke schatting bouwt voort op de vorige."},
        },
    ),
}

_RIGHT = dict(TRUST_SORT.solution)

CASES = [
    ("trust", {}, "empty", None),
    ("trust", _RIGHT, "correct", None),
    ("trust", {"tip": "gyro", "hour": "accel"}, "wrong", "unfinished"),
    ("trust", {**_RIGHT, "cable": "accel"}, "wrong", "wrong:cable"),
    ("trust", {**_RIGHT, "hum": "neither"}, "wrong", "wrong:hum"),
    ("trust", {**_RIGHT, "start": "gyro"}, "wrong", "wrong:start"),
    ("trust", {**_RIGHT, "ramp": "neither"}, "wrong", "wrong:ramp"),
    ("trust", {**_RIGHT, "north": "gyro"}, "wrong", "wrong:north"),
    ("trust", {**_RIGHT, "speed": "accel"}, "wrong", "wrong:speed"),
    ("blend", _B_START, "empty", None),
    ("blend", _B, "correct", None),
    ("blend", _B_SWAP, "wrong", "swap"),
    ("blend", _B_NO_DT, "wrong", "no-dt"),
    ("blend", _B_RATE, "wrong", "rate"),
    ("blend", _B_HALF, "wrong", "half"),
    ("blend", _b(out="ALPHA * gyro_angle + (1 - ALPHA) * ..."), "wrong", "dots-left"),
    ("blend", "def blend(angle, rate, accel):\n    return 0.98 * angle + 0.0098 * rate + 0.02 * accel\n",
     "correct", None),
    ("blend", "def blend(angle, rate, accel):\n    return 0.53\n", "almost", None),
    ("estimate", _E_START, "empty", None),
    ("estimate", _E, "correct", None),
    ("estimate", _E_RESTART, "wrong", "restart"),
    ("estimate", _E_SWAP, "wrong", "swap"),
    ("estimate", _E_ACCEL, "wrong", "accel"),
    ("estimate", _e(append="..."), "wrong", "dots-left"),
    ("estimate", "def estimate(readings):\n    out = []\n    for pair in readings:\n"
                 "        out.append(blend(out[-1] if out else 0.0, *pair))\n    return out\n", "correct", None),
    ("estimate", "def estimate(readings):\n    return [0.98, 1.9404, 2.101592]\n", "almost", None),
]
