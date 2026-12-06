# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson math-euler-steps: a cup of coffee at 90 °C in a room at 20 °C cools by 0.1 times the
difference per minute, dT/dt = -0.1 * (T - 20), with the exact curve T = 20 + 70 * e^(-0.1 t); bacteria that grow by
0.5 times their number per hour, and a medicine that leaves the blood at 0.2 times its amount per hour. cooling, euler
and error_after, the functions the learner writes, the pictures of what they do, the figures of the idea and the
slider over the time step. Nothing here is random."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the coffee and the course's functions -----------------------------------------------------------------------------

K = 0.1          # how fast the coffee cools: 0.1 times the difference with the room, per minute
ROOM = 20.0      # the temperature of the room, in °C
START = 90.0     # the coffee at the start, in °C
MINUTES = 10     # error_after compares after this many minutes
DTS = (0.5, 1, 2, 5, 10, 15, 20, 25)   # the stops of the slider, in minutes
ERROR_DTS = (0.1, 0.25, 0.5, 1, 2, 5)  # the time steps of the picture under error_after


def cooling(T):
    """How fast the coffee cools at temperature T, in degrees per minute: dT/dt = -0.1 * (T - 20)."""
    return -0.1 * (T - 20.0)


def growth(P):
    """Bacteria that grow by 0.5 times their number per hour: dP/dt = 0.5 * P."""
    return 0.5 * P


def decay(M):
    """A medicine that leaves the blood at 0.2 times its amount per hour: dM/dt = -0.2 * M."""
    return -0.2 * M


def euler(rate, start, dt, steps):
    """start, then the value after every Euler step of dt: steps + 1 values in all."""
    value = start
    values = [start]
    for i in range(steps):
        value = value + rate(value) * dt
        values.append(value)
    return values


def exact(t):
    """The exact temperature of the coffee after t minutes, for one number or an array."""
    return ROOM + (START - ROOM) * np.exp(-K * np.asarray(t, dtype=float))


def error_after(dt):
    """How far Euler steps of dt minutes end below the exact curve after 10 minutes."""
    steps = round(10 / dt)
    euler_end = euler(cooling, 90.0, dt, steps)[-1]
    exact_end = 20 + 70 * np.exp(-0.1 * 10)
    return exact_end - euler_end


def example_values() -> dict:
    """What the worked example prints, as numbers: the times, the Euler steps of 2 minutes and the exact curve."""
    t = np.arange(0, 11, 2)
    return {"t": t.tolist(), "euler": np.round(euler(cooling, START, 2.0, 5), 2).tolist(),
            "exact": np.round(exact(t), 2).tolist()}


# --- words and drawing -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def number(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, with at most `digits` decimals and no zeros at the end: a decimal comma in Dutch, and a
    real minus sign."""
    out = f"{float(x) + 0.0:.{digits}f}"
    if "." in out:
        out = out.rstrip("0").rstrip(".")
    out = "0" if out in ("-0", "") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _times(dt: float, minutes: float) -> np.ndarray:
    return np.arange(0, math.floor(minutes / dt + 1e-9) + 1) * dt


# --- the figures of the idea -------------------------------------------------------------------------------------------

STEPS_TEXT = {
    "en": {"title": "Coffee, in steps of 5 minutes", "x": "minutes", "y": "°C", "exact": "exact", "room": "room",
           "first": "−7 °C per minute × 5 minutes",
           "alt": "The temperature of a cup of coffee over 30 minutes. A dashed curve, the exact solution, falls from 90 "
                  "°C toward the room at 20 °C, fast at first and then slower. Euler steps of 5 minutes, dots joined by "
                  "straight lines, go from 90 to 55, 37.5, 28.75 and on toward 20, each step along the slope at its "
                  "start, and stay below the curve."},
    "nl": {"title": "Koffie, in stappen van 5 minuten", "x": "minuten", "y": "°C", "exact": "exact", "room": "kamer",
           "first": "−7 °C per minuut × 5 minuten",
           "alt": "De temperatuur van een kop koffie over 30 minuten. De exacte oplossing daalt als gestreepte kromme "
                  "van 90 °C naar de kamer van 20 °C, eerst snel en daarna langzamer. Stappen van Euler van 5 minuten, "
                  "punten verbonden met rechte lijnen, gaan van 90 naar 55, dan 37,5 en 28,75, en verder naar 20, elke stap "
                  "langs de helling bij het begin van de stap, en blijven onder de kromme."},
}


def _coffee_panel(title: str, x: tuple, y: tuple, w: dict, xticks, yticks) -> chart.Panel:
    """A chart of the coffee over time, with the room as a thin line and the exact curve dashed."""
    p = chart.Panel(x, y, title=title, xticks=xticks, yticks=yticks, xlabel=w["x"], ylabel=w["y"])
    p.line(list(x), [ROOM, ROOM], "axis", 1.0)
    t = np.linspace(x[0], x[1], 121)
    p.line(t, exact(t), "ink-3", 1.6, dashed=True)
    return p


def steps_html(lang: str) -> str:
    """Euler steps of 5 minutes beside the exact curve, with the first step named."""
    lang = _lang(lang)
    w = STEPS_TEXT[lang]
    p = _coffee_panel(w["title"], (0, 30), (0, 100), w, [0, 5, 10, 15, 20, 25, 30], [0, 20, 40, 60, 80, 100])
    t = _times(5, 30)
    v = euler(cooling, START, 5.0, len(t) - 1)
    p.line(t, v, "ink", 2.0)
    p.points(t, v, "ink", r=3.4)
    p.text(5.8, 66, w["first"], "ink-2", anchor="start")
    p.text(12.5, 52, w["exact"], "ink-3", anchor="start")
    p.text(29.5, 13, w["room"], "ink-3", anchor="end")
    return _svg([p], w["alt"], lang, height=250)


KINDS_TEXT = {
    "en": {"titles": ["Grows: dP/dt = 0.5 · P", "Decays: dM/dt = −0.2 · M", "To 20: dT/dt = −0.1 · (T − 20)"],
           "x": ["hours", "hours", "minutes"],
           "alt": "Three charts, each with a dashed exact curve and Euler steps as dots. Left: bacteria grow from 100, "
                  "faster and faster, to about 740 after 4 hours; steps of half an hour stay below, at 596. Middle: a "
                  "medicine falls from 100 toward 0, slower and slower; steps of 1 hour end at 10.7 after 10 hours, "
                  "the exact curve at 13.5. Right: the coffee falls from 90 toward 20; steps of 2 minutes follow it "
                  "closely."},
    "nl": {"titles": ["Groei: dP/dt = 0,5 · P", "Afname: dM/dt = −0,2 · M", "Naar 20: dT/dt = −0,1 · (T − 20)"],
           "x": ["uur", "uur", "minuten"],
           "alt": "Drie grafieken, elk met een gestreepte exacte kromme en stappen van Euler als punten. Links: "
                  "bacteriën groeien van 100, steeds sneller, tot ongeveer 740 na 4 uur; stappen van een half uur "
                  "blijven eronder, op 596. Midden: een medicijn zakt van 100 naar 0, steeds langzamer; stappen van 1 uur "
                  "eindigen na 10 uur op 10,7, de exacte kromme op 13,5. Rechts: de koffie zakt van 90 naar 20; stappen "
                  "van 2 minuten volgen de kromme op de voet."},
}

KINDS = (   # rate, start, time step, steps, the exact curve, the ranges and the ticks
    (growth, 100.0, 0.5, 8, lambda t: 100 * np.exp(0.5 * t), (0, 4), (0, 800), [0, 1, 2, 3, 4], [0, 200, 400, 600, 800]),
    (decay, 100.0, 1.0, 10, lambda t: 100 * np.exp(-0.2 * t), (0, 10), (0, 100), [0, 5, 10], [0, 50, 100]),
    (cooling, START, 2.0, 15, exact, (0, 30), (0, 100), [0, 10, 20, 30], [0, 20, 40, 60, 80, 100]),
)


def kinds_html(lang: str) -> str:
    """Growth, decay and the pull toward a target, each in Euler steps beside its exact curve."""
    lang = _lang(lang)
    w = KINDS_TEXT[lang]
    panels = []
    for (rate, start, dt, steps, curve, x, y, xt, yt), title, xlabel in zip(KINDS, w["titles"], w["x"]):
        p = chart.Panel(x, y, title=title, xticks=xt, yticks=yt, xlabel=xlabel)
        t = np.linspace(x[0], x[1], 121)
        p.line(t, curve(t), "ink-3", 1.6, dashed=True)
        ts = np.arange(steps + 1) * dt
        v = euler(rate, start, dt, steps)
        p.line(ts, v, "ink", 1.8)
        p.points(ts, v, "ink", r=3.0)
        panels.append(p)
    return _svg(panels, w["alt"], lang, width=300, height=230)


# --- the slider over the time step -------------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "The coffee over an hour", "x": "minutes", "y": "°C", "room": "room",
           "alt": "The coffee over an hour: the exact curve falls from 90 °C toward 20 °C, and Euler steps of {dt} "
                  "minutes as dots joined by straight lines.",
           "follow": "**dt = {dt} {unit}**: every step goes {dt} {unit} along the slope at its start. After 10 minutes, "
                     "{n} steps, the steps give {e10} °C and the exact curve {x10} °C: {gap} too low.",
           "land": "**dt = 10 minutes**: the first step goes from 90 °C straight to 20 °C, −7 °C per minute for 10 "
                   "minutes, and stays there, since the slope at 20 °C is 0. The exact curve is still at {x10} °C.",
           "swing": "**dt = {dt} minutes**: the first step overshoots, from 90 °C to {a} °C, colder than the room. The "
                    "next step goes back up to {b} °C: the steps swing around 20 °C, a little less every step.",
           "forever": "**dt = {dt} minutes**: from 90 °C to {a} °C and back to {b} °C, again and again: the steps "
                      "swing forever, while the coffee itself just cools.",
           "off": "**dt = {dt} minutes**: from 90 °C to {a} °C, then to {b} °C, further from 20 °C every step. With "
                  "steps this large, Euler's method runs off."},
    "nl": {"title": "De koffie over een uur", "x": "minuten", "y": "°C", "room": "kamer",
           "alt": "De koffie over een uur: de exacte kromme daalt van 90 °C naar 20 °C, met stappen van Euler van {dt} "
                  "minuten als punten verbonden met rechte lijnen.",
           "follow": "**dt = {dt} {unit}**: elke stap gaat {dt} {unit} langs de helling bij het begin van de stap. "
                     "Na 10 minuten, {n} stappen, geven de stappen {e10} °C en de exacte kromme {x10} °C: {gap} te "
                     "weinig.",
           "land": "**dt = 10 minuten**: de eerste stap gaat van 90 °C in één keer naar 20 °C, −7 °C per minuut, 10 "
                   "minuten lang, en blijft daar, want bij 20 °C is de helling 0. De exacte kromme zit nog op {x10} °C.",
           "swing": "**dt = {dt} minuten**: de eerste stap schiet door, van 90 °C naar {a} °C, kouder dan de kamer. De "
                    "volgende stap gaat weer omhoog, naar {b} °C: de stappen slingeren om 20 °C heen, elke stap een "
                    "beetje minder.",
           "forever": "**dt = {dt} minuten**: van 90 °C naar {a} °C en terug naar {b} °C, steeds weer: de stappen "
                      "blijven eeuwig slingeren, terwijl de koffie zelf gewoon afkoelt.",
           "off": "**dt = {dt} minuten**: van 90 °C naar {a} °C, dan naar {b} °C, elke stap verder van 20 °C af. Met "
                  "zulke grote stappen loopt de methode van Euler weg."},
}

_EX_X, _EX_Y = (0, 60), (-60, 120)


def steps_frame(dt, lang: str) -> tuple:
    """For the slider: the coffee over an hour in Euler steps of dt minutes, and the sentence under it."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    try:
        dt = float(dt)
    except (TypeError, ValueError):
        dt = 2.0
    dt = dt if math.isfinite(dt) and 0.05 <= dt <= 60 else 2.0
    p = _coffee_panel(w["title"], _EX_X, _EX_Y, w, [0, 10, 20, 30, 40, 50, 60], [-40, 0, 40, 80, 120])
    p.text(1.5, 6, w["room"], "ink-3", anchor="start")
    t = _times(dt, 60)
    v = np.array(euler(cooling, START, dt, len(t) - 1))
    p.line(t, v, "ink", 2.0)
    inside = (v >= _EX_Y[0]) & (v <= _EX_Y[1])
    p.points(t[inside], v[inside], "ink", r=3.2 if dt >= 2 else 2.2)
    for tt, vv in zip(t[~inside], v[~inside]):   # a step off the chart: a ring at its edge, with its value beside it
        edge = _EX_Y[1] if vv > 0 else _EX_Y[0]
        p.points([tt], [edge], "ink", r=4.5, hollow=True)
        x_, anchor = (tt + 4, "start") if tt + 14 <= _EX_X[1] else (_EX_X[1] - 1, "end")
        p.text(x_, edge - 13 if vv > 0 else edge + 13, f"{number(vv, lang, 1)} °C", "ink", anchor=anchor, halo=True)
    shown = number(dt, lang)
    f = 1 - K * dt
    a, b = (number(x, lang, 2) for x in euler(cooling, START, dt, 2)[1:])
    x10 = number(float(exact(10)), lang)
    if f > 1e-9:
        n = round(10 / dt)
        e10 = euler(cooling, START, dt, n)[-1]
        unit = {"en": ("minute", "minutes"), "nl": ("minuut", "minuten")}[lang][dt != 1]
        said = w["follow"].format(dt=shown, unit=unit, n=n, e10=number(e10, lang), x10=x10,
                                  gap=number(float(exact(10)) - e10, lang) + " °C")
    elif f > -1e-9:
        said = w["land"].format(x10=x10)
    elif f > -1 + 1e-9:
        said = w["swing"].format(dt=shown, a=a, b=b)
    elif f > -1 - 1e-9:
        said = w["forever"].format(dt=shown, a=a, b=b)
    else:
        said = w["off"].format(dt=shown, a=a, b=b)
    svg = chart.figure([p], alt=w["alt"].format(dt=shown), width=330, height=280)
    return svg, said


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


def _number(v):
    """v as a finite float, or None; True and False are not numbers here."""
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        x = float(v)
    except Exception:   # noqa: BLE001
        return None
    return x if math.isfinite(x) else None


def _numbers(v):
    """v as a list of finite floats, or None."""
    if isinstance(v, (bool, np.bool_, str, bytes)):
        return None
    try:
        a = np.array(v, dtype=float)
    except Exception:   # noqa: BLE001
        return None
    if a.ndim != 1 or a.size == 0 or not np.isfinite(a).all():
        return None
    return a.tolist()


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "cooling": {
            "title": "Your rate, on the coffee",
            "x": "minutes", "y": "°C",
            "head": "Dashed: the coffee with the course's `cooling`. Blue: with yours. Both in Euler steps of 1 minute, for 30 minutes.",
            "same": "Your `cooling(90.0)` gives −7 degrees per minute, and `cooling(20.0)` gives 0: the coffee cools toward the room, fast at first and then slower, to 44.41 °C after 10 minutes.",
            "other": "With your `cooling`, the coffee is at {t10} °C after 10 minutes, and with the course's at 44.41 °C. Your `cooling(90.0)` gives {r90}, and it should give −7.",
            "off": "Part of your coffee is outside this picture.",
            "none": "Your `cooling` stops with an error, takes too long or gives something other than a number: there is nothing to draw yet."},
        "euler": {
            "title": "Your Euler steps, on the coffee",
            "x": "minutes", "y": "°C",
            "head": "Blue: your `euler(cooling, 90.0, 2.0, 15)`, a dot every 2 minutes. Rings: the right steps. Dashed: the exact curve.",
            "same": "Your steps follow the exact curve, a little below it: {e10} °C after 10 minutes against {x10} °C exact, and {e30} °C after 30 minutes against {x30} °C.",
            "other": "Your list has {n} values and ends at {end}; the right list has 16 values and ends at {right}.",
            "off": "Part of your steps is outside this picture.",
            "none": "Your `euler` stops with an error, takes too long or gives something other than a list of numbers: there is nothing to draw yet."},
        "error-after": {
            "title": "Your error, for six time steps",
            "x": "dt (minutes)", "y": "°C",
            "head": "Blue: your `error_after(dt)` for six time steps, from 0.1 to 5 minutes. Rings: the right errors.",
            "same": "Halve the step and the error is about halved: 2.81 °C at 2 minutes, 1.34 °C at 1 minute, 0.66 °C at half a minute and 0.13 °C at a tenth.",
            "other": "Your `error_after(1.0)` gives {got}, and it should give 1.34: the exact 45.75 °C minus the 44.41 °C of 10 steps of 1 minute.",
            "off": "Part of your errors is outside this picture.",
            "none": "Your `error_after` stops with an error, takes too long or gives something other than a number: there is nothing to draw yet."},
    },
    "nl": {
        "cooling": {
            "title": "Je snelheid, op de koffie",
            "x": "minuten", "y": "°C",
            "head": "Gestreept: de koffie met de `cooling` van de course. Blauw: met de jouwe. Allebei in stappen van Euler van 1 minuut, 30 minuten lang.",
            "same": "Je `cooling(90.0)` geeft −7 graden per minuut, en `cooling(20.0)` geeft 0: de koffie koelt af naar de kamer, eerst snel en daarna langzamer, tot 44,41 °C na 10 minuten.",
            "other": "Met je `cooling` is de koffie na 10 minuten {t10} °C, en met de versie van de course 44,41 °C. Je `cooling(90.0)` geeft {r90}, en het moet −7 zijn.",
            "off": "Een deel van je koffie valt buiten dit plaatje.",
            "none": "Je `cooling` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog niets te tekenen."},
        "euler": {
            "title": "Je Euler-stappen, op de koffie",
            "x": "minuten", "y": "°C",
            "head": "Blauw: je `euler(cooling, 90.0, 2.0, 15)`, een punt om de 2 minuten. Ringen: de goede stappen. Gestreept: de exacte kromme.",
            "same": "Je stappen volgen de exacte kromme, net eronder: {e10} °C na 10 minuten tegen exact {x10} °C, en {e30} °C na 30 minuten tegen {x30} °C.",
            "other": "Je lijst heeft {n} waarden en eindigt op {end}; de goede lijst heeft 16 waarden en eindigt op {right}.",
            "off": "Een deel van je stappen valt buiten dit plaatje.",
            "none": "Je `euler` stopt met een fout, duurt te lang of geeft iets anders dan een lijst getallen: er valt nog niets te tekenen."},
        "error-after": {
            "title": "Je fout, voor zes tijdstappen",
            "x": "dt (minuten)", "y": "°C",
            "head": "Blauw: je `error_after(dt)` voor zes tijdstappen, van 0,1 tot 5 minuten. Ringen: de goede fouten.",
            "same": "Halveer de stap, en de fout halveert ongeveer mee: 2,81 °C bij 2 minuten, 1,34 °C bij 1 minuut, 0,66 °C bij een halve minuut en 0,13 °C bij een tiende.",
            "other": "Je `error_after(1.0)` geeft {got}, en het moet 1,34 zijn: de exacte 45,75 °C min de 44,41 °C van 10 stappen van 1 minuut.",
            "off": "Een deel van je fouten valt buiten dit plaatje.",
            "none": "Je `error_after` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])


def _time_panel(w: dict, x: tuple, y: tuple, xticks, yticks) -> chart.Panel:
    p = chart.Panel(x, y, xticks=xticks, yticks=yticks, xlabel=w["x"], ylabel=w["y"])
    p.line(list(x), [ROOM, ROOM], "axis", 1.0)
    return p


def cooling_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["cooling"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    mine = _call(lambda: _numbers(euler(lambda T: float(fn(float(T))), START, 1.0, 30)))
    r90 = _call(lambda: _number(fn(90.0)))
    if not isinstance(mine, list) or not isinstance(r90, float):
        return _none(w, head)
    right = euler(cooling, START, 1.0, 30)
    t = np.arange(31)
    p = _time_panel(w, (0, 30), (0, 120), [0, 10, 20, 30], [0, 20, 40, 60, 80, 100, 120])
    p.line(t, right, "ink-3", 1.6, dashed=True)
    mine_ = np.array(mine)
    p.line(t, mine_, "pred", 2.0)
    inside = (mine_ >= 0) & (mine_ <= 120)
    p.points(t[inside], mine_[inside], "pred", r=2.6)
    same = np.allclose(mine_, right, atol=1e-6) and math.isclose(r90, -7.0, abs_tol=1e-9)
    say = w["same"] if same else w["other"].format(t10=number(mine_[10], lang), r90=number(r90, lang, 3))
    if not inside.all():
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=230) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def euler_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["euler"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    got = _call(lambda: _numbers(fn(cooling, 90.0, 2.0, 15)))
    if not isinstance(got, list):
        return _none(w, head)
    right = euler(cooling, START, 2.0, 15)
    p = _time_panel(w, (0, 30), (0, 100), [0, 10, 20, 30], [0, 20, 40, 60, 80, 100])
    tt = np.linspace(0, 30, 121)
    p.line(tt, exact(tt), "ink-3", 1.6, dashed=True)
    t_right = np.arange(16) * 2.0
    p.points(t_right, right, "ink-3", r=5.0, hollow=True)
    mine = np.array(got)
    t_mine = np.arange(len(mine)) * 2.0
    inside = (mine >= 0) & (mine <= 100) & (t_mine <= 30)
    p.line(t_mine[t_mine <= 30], mine[t_mine <= 30], "pred", 1.6)
    p.points(t_mine[inside], mine[inside], "pred", r=3.0)
    if len(mine) == len(right) and np.allclose(mine, right, atol=1e-6):
        say = w["same"].format(e10=number(right[5], lang), x10=number(float(exact(10)), lang),
                               e30=number(right[15], lang), x30=number(float(exact(30)), lang))
    else:
        say = w["other"].format(n=len(mine), end=number(mine[-1], lang), right=number(right[-1], lang))
    if not inside.all():
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=230) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def error_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["error-after"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_number(fn(float(dt))) for dt in ERROR_DTS])
    if not isinstance(got, list) or any(g is None for g in got):
        return _none(w, head)
    right = [error_after(dt) for dt in ERROR_DTS]
    p = chart.Panel((0, 5.5), (0, 10), xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 2, 4, 6, 8, 10], xlabel=w["x"],
                    ylabel=w["y"])
    p.points(ERROR_DTS, right, "ink-3", r=5.5, hollow=True)
    mine = np.array(got)
    inside = (mine >= 0) & (mine <= 10)
    p.points(np.array(ERROR_DTS)[inside], mine[inside], "pred", r=3.4)
    if not inside.all():   # an error off the chart: an open blue mark at its edge
        p.points(np.array(ERROR_DTS)[~inside], np.clip(mine[~inside], 0, 10), "pred", r=3.4, hollow=True)
    if np.allclose(mine, right, atol=1e-6):
        say = w["same"]
    else:
        say = w["other"].format(got=number(mine[ERROR_DTS.index(1)], lang))
    if not inside.all():
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=230) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "too-big" is the choice question at the end.
REQUIRED = ["cooling", "euler", "error-after", "too-big"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return self.value


def _num(v: float) -> _Val:
    return _Val(repr(float(v)), float(v))


def _short(v: float) -> str:
    out = f"{round(float(v), 2) + 0.0:.2f}".rstrip("0").rstrip(".")
    return "0" if out in ("-0", "") else out


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to two decimals; a long list with its start and its end."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(v if v is None else bool(v))
    try:
        a = np.array(v, dtype=float)
    except Exception:   # noqa: BLE001
        out = repr(v)
        return out if len(out) <= 120 else out[:120] + "…"
    if a.ndim == 0:
        return _short(a)
    if a.ndim == 1 and a.size <= 8:
        return "[" + ", ".join(_short(x) for x in a) + "]"
    if a.ndim == 1:
        return "[" + ", ".join(_short(x) for x in a[:4]) + ", …, " + ", ".join(_short(x) for x in a[-2:]) + "]"
    return f"an array of shape {a.shape}"


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: cooling, at the start of the coffee, then at other temperatures, among them the room and a cold drink
C_CASES = [(_num(90.0),), (_num(20.0),), (_num(10.0),), (_num(45.75),), (_num(100.0),), (_num(-5.0),)]
_C_START = ("def cooling(T):\n"
            "    # how fast the coffee cools at temperature T, in degrees per minute\n"
            "    return ...\n")


def _c(body: str = "-0.1 * (T - 20.0)") -> str:
    return _C_START.replace("return ...", f"return {body}")


_C = _c()
_C_SIGN = _c("0.1 * (T - 20.0)")
_C_NO_ROOM = _c("-0.1 * T")
_C_BRACKETS = _c("-0.1 * T - 20.0")
_C_NO_K = _c("-(T - 20.0)")

# exercise 2: euler, the worked example first, then other equations, time steps and numbers of steps
E_CASES = [(_Val("cooling", cooling), _num(90.0), _num(2.0), _Val("5", 5)),
           (_Val("cooling", cooling), _num(90.0), _num(1.0), _Val("10", 10)),
           (_Val("growth", growth), _num(100.0), _num(0.5), _Val("4", 4)),
           (_Val("decay", decay), _num(100.0), _num(1.0), _Val("3", 3)),
           (_Val("cooling", cooling), _num(10.0), _num(5.0), _Val("2", 2)),
           (_Val("cooling", cooling), _num(90.0), _num(15.0), _Val("3", 3)),
           (_Val("growth", growth), _num(100.0), _num(0.5), _Val("0", 0))]
_E_START = ("def euler(rate, start, dt, steps):\n"
            "    # start, then the value after every step: steps + 1 values in all\n"
            "    value = start\n"
            "    values = [start]\n"
            "    for i in range(steps):\n"
            "        value = ...\n"
            "        values.append(...)\n"
            "    return values\n")


def _e(update: str = "value + rate(value) * dt", kept: str = "value") -> str:
    return _E_START.replace("value = ...", f"value = {update}").replace("append(...)", f"append({kept})")


_E = _e()
_E_NO_DT = _e("value + rate(value)")
_E_START_RATE = _e("value + rate(start) * dt")
_E_MINUS = _e("value - rate(value) * dt")
_E_CHANGE = _e("rate(value) * dt")
_E_RATE_KEPT = _e(kept="rate(value)")

# exercise 3: error_after, at 1 minute, then at larger and smaller time steps
A_CASES = [(_num(1.0),), (_num(0.5),), (_num(2.0),), (_num(0.1),), (_num(5.0),), (_num(10.0),), (_num(0.25),)]
_A_START = ("import numpy as np\n\n\n"
            "def error_after(dt):\n"
            "    # how far Euler steps of dt minutes end below the exact curve, after 10 minutes\n"
            "    steps = ...\n"
            "    euler_end = euler(cooling, 90.0, dt, steps)[-1]\n"
            "    exact_end = ...\n"
            "    return exact_end - euler_end\n")


def _a(steps: str = "round(10 / dt)", exact_: str = "20 + 70 * np.exp(-0.1 * 10)", back: str = "exact_end - euler_end") -> str:
    return (_A_START.replace("steps = ...", f"steps = {steps}").replace("exact_end = ...", f"exact_end = {exact_}")
            .replace("return exact_end - euler_end", f"return {back}"))


_A = _a()
_A_TEN = _a(steps="10")
_A_TIMES = _a(steps="round(10 * dt)")
_A_FLOAT = _a(steps="10 / dt")
_A_ONE_MINUTE = _a(exact_="20 + 70 * np.exp(-0.1)")
_A_NO_ROOM = _a(exact_="70 * np.exp(-0.1 * 10)")
_A_PLUS = _a(exact_="20 + 70 * np.exp(0.1 * 10)")
_A_SWAPPED = _a(back="euler_end - exact_end")

EXERCISES = {
    "cooling": FunctionBox(
        name="cooling",
        picture=cooling_picture,
        function="cooling",
        names={},
        start=_C_START,
        solution=_C,
        show=_show,
        visible=C_CASES[:1],
        hidden=C_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("sign", wrong=_C_SIGN,
                    en="`{call}` gives {got}, and it should give {want}: with your sign, coffee warmer than the room gets warmer still. At 90 °C the coffee should lose heat: should the rate be positive or negative there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met jouw teken wordt hete koffie nog heter. Bij 90 °C moet de koffie afkoelen: hoort de snelheid daar positief of negatief te zijn?"),
            Mistake("no-room", wrong=_C_NO_ROOM,
                    en="`{call}` gives {got}, and it should give {want}: your coffee cools toward 0 °C, as if the room were freezing. The cooling depends on how much warmer the coffee is than the room: what do you subtract from `T`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je koffie koelt af naar 0 °C, alsof het in de kamer vriest. Het afkoelen hangt af van hoeveel warmer de koffie is dan de kamer: wat trek je van `T` af?"),
            Mistake("brackets", wrong=_C_BRACKETS,
                    en="`{call}` gives {got}, and it should give {want}: Python multiplies before it subtracts, so your code takes 0.1 times `T` and then subtracts 20. Which part should be multiplied by −0.1, and how do you keep it together?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Python vermenigvuldigt eerst en trekt pas daarna af, en je code neemt dan 0,1 keer `T` en trekt er 20 van af. Welk deel moet keer −0,1, en hoe houd je dat deel bij elkaar?"),
            Mistake("no-k", wrong=_C_NO_K,
                    en="`{call}` gives {got}, and it should give {want}: without the 0.1, the coffee would lose the whole difference with the room every minute. What does the 0.1 per minute in the equation say?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zonder de 0,1 koelt de koffie elke minuut het hele verschil met de kamer af. Wat zegt de 0,1 per minuut in de vergelijking?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` after `return` with the rate of change: −0.1 times how much warmer `T` is than the room, 20 °C.",
                      "nl": "Vervang de `...` na `return` door de snelheid van verandering: −0,1 keer hoeveel warmer `T` is dan de kamer, 20 °C."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(T)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(T)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your rate −0.1 times `T` minus 20, with brackets around `T - 20.0`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je snelheid −0,1 keer `T` min 20, met haakjes om `T - 20.0`?"},
            "almost": {"en": "Right for 90 °C. But `{call}` gives {got}, and it should give {want}. Does your function use the `T` it gets?",
                       "nl": "Goed voor 90 °C. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `T` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return`?"},
            "correct": {"en": "Right: at 90 °C the coffee cools by 7 degrees per minute, at 20 °C not at all, and a drink at 10 °C warms up by 1 degree per minute. That is a differential equation as a Python function.",
                        "nl": "Goed: bij 90 °C koelt de koffie 7 graden per minuut af, bij 20 °C helemaal niet, en een drankje van 10 °C warmt 1 graad per minuut op. Een differentiaalvergelijking als functie in Python."},
        },
    ),
    "euler": FunctionBox(
        name="euler",
        picture=euler_picture,
        function="euler",
        names={"cooling": cooling, "growth": growth, "decay": decay},
        start=_E_START,
        solution=_E,
        show=_show,
        visible=E_CASES[:1],
        hidden=E_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-dt", wrong=_E_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}: every step adds the rate itself, as if each step lasted one unit of time. The rate is per minute, and a step lasts `dt` minutes: what do you multiply the rate by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke stap telt de snelheid zelf op, alsof elke stap één tijdseenheid duurt. De snelheid is per minuut, en een stap duurt `dt` minuten: waarmee vermenigvuldig je de snelheid?"),
            Mistake("start-rate", wrong=_E_START_RATE,
                    en="`{call}` gives {got}, and it should give {want}: every step uses the rate at `start`, so the steps go on in one straight line, past the room. Euler's method looks again after every step: the rate at which value?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke stap gebruikt de snelheid bij `start`, en de stappen gaan dan in één rechte lijn door, voorbij de kamer. De methode van Euler kijkt na elke stap opnieuw: naar de snelheid bij welke waarde?"),
            Mistake("minus", wrong=_E_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: you subtract the change, so the steps go the other way, and hot coffee heats up. The rate already has its sign: does a step add or subtract `rate(value) * dt`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je trekt de verandering af, en de stappen gaan dan de andere kant op: hete koffie wordt heter. De snelheid heeft al een teken: telt een stap `rate(value) * dt` op of trekt een stap het af?"),
            Mistake("change", wrong=_E_CHANGE,
                    en="`{call}` gives {got}, and it should give {want}: `value` becomes the change of one step, not the new value. The new value is the old one plus the change: what do you add `rate(value) * dt` to?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `value` wordt de verandering van één stap, niet de nieuwe waarde. De nieuwe waarde is de oude plus de verandering: waar tel je `rate(value) * dt` bij op?"),
            Mistake("rate-kept", wrong=_E_RATE_KEPT,
                    en="`{call}` gives {got}, and it should give {want}: your list keeps the rate after every step, not the value. Which name holds the new value after the step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bewaart na elke stap de snelheid, niet de waarde. Welke naam bevat na de stap de nieuwe waarde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the new `value` is the old one plus `rate(value)` times `dt`, and the list keeps that new value.",
                      "nl": "Vervang de twee keer `...`: de nieuwe `value` is de oude plus `rate(value)` keer `dt`, en de lijst bewaart de nieuwe waarde."},
            "arguments": {"en": "The check calls `{call}`, with four values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(rate, start, dt, steps)`?",
                          "nl": "De check roept `{call}` aan, met vier waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rate, start, dt, steps)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every step add `rate(value) * dt` to `value`, and does the list get `steps + 1` values, `start` first?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke stap `rate(value) * dt` op bij `value`, en krijgt de lijst `steps + 1` waarden, met `start` vooraan?"},
            "almost": {"en": "Right for the coffee of the worked example. But `{call}` gives {got}, and it should give {want}. Does your function use the `rate`, `start`, `dt` and `steps` it gets?",
                       "nl": "Goed voor de koffie uit het uitgewerkte voorbeeld. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `rate`, `start`, `dt` en `steps` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list. Does it still end with `return values`, outside the loop?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst zijn. Eindigt je functie nog met `return values`, buiten de loop?"},
            "correct": {"en": "Right: your loop gives the steps of the worked example, 90, 76, 64.8, 55.84, 48.67 and 42.94, and works for growth, decay and steps that overshoot just as well.",
                        "nl": "Goed: je loop geeft de stappen uit het uitgewerkte voorbeeld, 90; 76; 64,8; 55,84; 48,67 en 42,94, en werkt net zo goed voor groei, afname en doorschietende stappen."},
        },
    ),
    "error-after": FunctionBox(
        name="error-after",
        picture=error_picture,
        function="error_after",
        names={"euler": euler, "cooling": cooling},
        start=_A_START,
        solution=_A,
        show=_show,
        visible=A_CASES[:1],
        hidden=A_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("steps-float", error=lambda e: isinstance(e, TypeError) and "integer" in str(e),
                    en="With `{call}`, your function stops: `10 / dt` is a float, such as `10.0`, and `range` in `euler` needs a whole number. Which function of Python rounds a number to a whole one?",
                    nl="Met `{call}` stopt je functie: `10 / dt` is een float, zoals `10.0`, en `range` in `euler` heeft een geheel getal nodig. Welke functie van Python rondt een getal af op een geheel getal?"),
            Mistake("steps-ten", wrong=_A_TEN,
                    en="`{call}` gives {got}, and it should give {want}: you always take 10 steps, which make 10 minutes only when `dt` is 1. How many steps of `dt` minutes make 10 minutes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je zet altijd 10 stappen, en dat is alleen bij een `dt` van 1 samen 10 minuten. Hoeveel stappen van `dt` minuten maken samen 10 minuten?"),
            Mistake("steps-times", wrong=_A_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: `10 * dt` steps of `dt` minutes last `10 * dt * dt` minutes. How many steps of `dt` minutes make 10 minutes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `10 * dt` stappen van `dt` minuten duren samen `10 * dt * dt` minuten. Hoeveel stappen van `dt` minuten maken samen 10 minuten?"),
            Mistake("one-minute", wrong=_A_ONE_MINUTE,
                    en="`{call}` gives {got}, and it should give {want}: your exact value is the coffee after 1 minute, 83.34 °C. The exact curve is 20 + 70 · e^(−0.1 · t): what is `t` after 10 minutes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je exacte waarde is de koffie na 1 minuut, 83,34 °C. De exacte kromme is 20 + 70 · e^(−0,1 · t): wat is `t` na 10 minuten?"),
            Mistake("no-room", wrong=_A_NO_ROOM,
                    en="`{call}` gives {got}, and it should give {want}: your exact value, 25.75 °C, leaves out the room. The difference with the room shrinks; what do you add to get the temperature?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je exacte waarde, 25,75 °C, laat de kamer weg. Het verschil met de kamer krimpt; wat tel je erbij op voor de temperatuur?"),
            Mistake("plus", wrong=_A_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: without the minus sign in the exponent, your exact coffee heats up to 210 °C. Which sign makes e to the power shrink over time?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zonder het minteken in de exponent warmt je exacte koffie op tot 210 °C. Welk teken laat de e-macht krimpen in de tijd?"),
            Mistake("swapped", wrong=_A_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: you subtract the other way round. The steps end below the exact curve, so the error the check wants is positive: which one goes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je trekt andersom af. De stappen eindigen onder de exacte kromme, en de fout van de check is positief: welke van de twee komt eerst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: `steps` is how many steps of `dt` minutes make 10 minutes, a whole number, and `exact_end` is the exact curve after 10 minutes.",
                      "nl": "Vervang de twee keer `...`: `steps` is het aantal stappen van `dt` minuten in 10 minuten, een geheel getal, en `exact_end` is de exacte kromme na 10 minuten."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(dt)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(dt)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `steps` equal to `round(10 / dt)`, and `exact_end` equal to 20 + 70 · e^(−0.1 · 10)?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `steps` gelijk aan `round(10 / dt)`, en `exact_end` gelijk aan 20 + 70 · e^(−0,1 · 10)?"},
            "almost": {"en": "Right for 1 minute. But `{call}` gives {got}, and it should give {want}. Does your function use the `dt` it gets, for the number of steps too?",
                       "nl": "Goed voor 1 minuut. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `dt` uit de aanroep, ook voor het aantal stappen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return exact_end - euler_end`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return exact_end - euler_end`?"},
            "correct": {"en": "Right: steps of 1 minute end 1.34 °C below the exact 45.75 °C, steps of half a minute 0.66 °C, and steps of a tenth 0.13 °C. Half the step, about half the error.",
                        "nl": "Goed: stappen van 1 minuut eindigen 1,34 °C onder de exacte 45,75 °C, stappen van een halve minuut 0,66 °C, en stappen van een tiende 0,13 °C. Halve stap, ongeveer halve fout."},
        },
    ),
}

CASES = [
    ("cooling", _C_START, "empty", None),
    ("cooling", _C, "correct", None),
    ("cooling", _C_SIGN, "wrong", "sign"),
    ("cooling", _C_NO_ROOM, "wrong", "no-room"),
    ("cooling", _C_BRACKETS, "wrong", "brackets"),
    ("cooling", _C_NO_K, "wrong", "no-k"),
    ("cooling", _c("-0.1 * (T - ...)"), "wrong", "dots-left"),
    ("cooling", "def cooling(T):\n    return 0.1 * (20 - T)\n", "correct", None),
    ("cooling", "def cooling(T):\n    return -7.0\n", "almost", None),
    ("euler", _E_START, "empty", None),
    ("euler", _E, "correct", None),
    ("euler", _E_NO_DT, "wrong", "no-dt"),
    ("euler", _E_START_RATE, "wrong", "start-rate"),
    ("euler", _E_MINUS, "wrong", "minus"),
    ("euler", _E_CHANGE, "wrong", "change"),
    ("euler", _E_RATE_KEPT, "wrong", "rate-kept"),
    ("euler", _E_START.replace("value = ...", "value = value + rate(value) * dt"), "wrong", "dots-left"),
    ("euler", "def euler(rate, start, dt, steps):\n    values = [start]\n    for i in range(steps):\n"
              "        values.append(values[-1] + rate(values[-1]) * dt)\n    return values\n", "correct", None),
    ("euler", "def euler(rate, start, dt, steps):\n    return " + repr([float(v) for v in euler(cooling, 90.0, 2.0, 5)]) + "\n",
     "almost", None),
    ("error-after", _A_START, "empty", None),
    ("error-after", _A, "correct", None),
    ("error-after", _A_FLOAT, "error", "steps-float"),
    ("error-after", _A_TEN, "wrong", "steps-ten"),
    ("error-after", _A_TIMES, "wrong", "steps-times"),
    ("error-after", _A_ONE_MINUTE, "wrong", "one-minute"),
    ("error-after", _A_NO_ROOM, "wrong", "no-room"),
    ("error-after", _A_PLUS, "wrong", "plus"),
    ("error-after", _A_SWAPPED, "wrong", "swapped"),
    ("error-after", _a(exact_="20 + 70 * ..."), "wrong", "dots-left"),
    ("error-after", _a(steps="int(10 / dt)", exact_="20 + 70 * np.exp(-1.0)"), "correct", None),
    ("error-after", "def error_after(dt):\n    return " + repr(float(error_after(1.0))) + "\n", "almost", None),
]
