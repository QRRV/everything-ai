# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-feedback: a cart on a straight track has to drive to a goal 1 m ahead. A motor pushes it,
at most 5 m/s² forward or backward, and friction slows it down the faster it drives. The learner writes on-off control
(on_off: full power toward the goal) and the control loop of proportional control (drive: measure, compare, push in
proportion to the control error, let the cart move); nine parts of three machines are sorted into measure, compare and
correct. The figures of on-off and proportional control, the slider over the gain, and the pictures of the learner's
carts. Nothing here is random: every run gives the same."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the cart and the course's functions -------------------------------------------------------------------------------

DT = 0.05            # 20 steps per second
SECONDS = 10
STEPS = 200          # SECONDS / DT
GOAL = 1.0           # the setpoint: 1 m ahead of where the cart starts
FRICTION = 2.0       # friction takes away 2 m/s² for every m/s the cart drives
MAX_PUSH = 5.0       # the most the motor can push, forward or backward, in m/s²
GAIN = 2.0           # the gain of proportional control in the exercise: 2 m/s² for every meter short
BAND = 0.05          # near the goal: within 5 cm
GAINS = (0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0)   # the stops of the slider
START_GAIN = 0.5


def cart_step(position, speed, push):
    """One time step of the cart: the motor pushes, at most MAX_PUSH either way, friction holds the cart back, and the
    cart moves on at its new speed."""
    push = max(-MAX_PUSH, min(MAX_PUSH, push))
    speed = speed + (push - FRICTION * speed) * DT
    position = position + speed * DT
    return position, speed


def on_off(position, goal):
    """On-off control: full power forward while the cart is short of the goal, full power backward once it is past."""
    error = goal - position
    if error > 0:
        return MAX_PUSH
    return -MAX_PUSH


def drive(gain):
    """Proportional control for STEPS steps: measure where the cart is, compare it with the goal, push gain times the
    control error, and let the cart move; the position after every step."""
    position, speed = 0.0, 0.0
    positions = []
    for _ in range(STEPS):
        push = gain * (GOAL - position)
        position, speed = cart_step(position, speed, push)
        positions.append(position)
    return positions


def run(controller) -> tuple:
    """The cart under a controller of its position, from standing still at 0: the position after every step, and the
    push the motor gave in that step."""
    position, speed = 0.0, 0.0
    positions, pushes = [], []
    for _ in range(STEPS):
        push = controller(position)
        pushes.append(max(-MAX_PUSH, min(MAX_PUSH, push)))
        position, speed = cart_step(position, speed, push)
        positions.append(position)
    return positions, pushes


def switching() -> tuple:
    """The cart under on-off control."""
    return run(lambda p: on_off(p, GOAL))


def past(positions) -> float:
    """How far the cart gets past the goal, in meters; below 0 when it never gets there."""
    return max(positions) - GOAL


def settled(positions):
    """The time from which the cart stays within 5 cm of the goal, in seconds; None when it is not there at the end."""
    far = [k for k, x in enumerate(positions) if abs(x - GOAL) > BAND]
    if not far:
        return DT
    if far[-1] == len(positions) - 1:
        return None
    return round((far[-1] + 2) * DT, 2)


def switches(pushes) -> int:
    """How often the push turns from forward to backward or back."""
    return sum(1 for a, b in zip(pushes, pushes[1:]) if a * b < 0)


def example_lines() -> list:
    """What the worked example prints."""
    return ["0.6", "1.2", "0.96", "0.448"]


TIMES = [round((k + 1) * DT, 2) for k in range(STEPS)]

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


def cm(meters: float, lang: str) -> str:
    """A distance in whole centimeters, or with one decimal below 10 cm: 29, 3.6."""
    return num(meters * 100, lang, 1 if abs(meters) < 0.1 else 0)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, height: int = 230) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


_X = (0, 10)
_Y = (0, 1.5)


def _panel(title: str, w: dict) -> chart.Panel:
    return chart.Panel(_X, _Y, title=title, xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1, 1.5],
                       xlabel=w["x"], ylabel=w["y"])


def _clipped(values) -> list:
    """Values held inside the panel, so a cart that drives away stays a line at the edge."""
    return [min(max(v, _Y[0] - 0.05), _Y[1] + 0.05) for v in values]


def _goal(p: chart.Panel, w: dict) -> None:
    """The goal as a dashed line, with its name above it at the right, clear of a cart that comes in from below."""
    p.line(_X, [GOAL, GOAL], "ink-3", 1.4, dashed=True)
    p.text(9.8, GOAL + 0.1, w["goal"], "ink-3", anchor="end", halo=True)


def _past(p: chart.Panel, positions, w: dict, lang: str) -> None:
    """How far the cart shoots past the goal, as a purple line at its farthest point, with the distance beside it."""
    over = past(positions)
    if over * 100 < 0.5:
        return
    k = positions.index(max(positions))
    p.line([TIMES[k], TIMES[k]], [GOAL, GOAL + over], "loss", 2.6)
    p.text(TIMES[k] + 0.3, min(GOAL + over, _Y[1]) + 0.08, w["past"].format(cm=cm(over, lang)), "loss", anchor="start",
           halo=True)


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"on_off": "On-off control", "proportional": "Proportional control, K = 2", "x": "time (s)",
           "y": "position (m)", "goal": "goal", "past": "{cm} cm past", "switches": "push turns around {n} times",
           "alt_on_off": "The position of a cart under on-off control over 10 seconds, with its goal at 1 m dashed: it "
                         "shoots {cm} cm past the goal, comes back, shoots past again, and keeps shaking around the "
                         "goal while its push turns around {n} times.",
           "alt_proportional": "The position of the same cart under proportional control with a gain of 2: it comes "
                               "in smoothly, shoots {cm} cm past the goal at most, and stands still at the goal after "
                               "a few seconds."},
    "nl": {"on_off": "Aan-uitregeling", "proportional": "Proportionele regeling, K = 2", "x": "tijd (s)",
           "y": "plek (m)", "goal": "doel", "past": "{cm} cm voorbij", "switches": "duw keert {n} keer om",
           "alt_on_off": "De plek van een karretje met aan-uitregeling over 10 seconden, met het doel op 1 m "
                         "gestreept: het karretje schiet {cm} cm voorbij het doel, komt terug, schiet weer voorbij, "
                         "en blijft rond het doel schudden terwijl de duw {n} keer omkeert.",
           "alt_proportional": "De plek van hetzelfde karretje met proportionele regeling en een versterking van 2: "
                               "het komt rustig aan, schiet hooguit {cm} cm voorbij het doel, en staat na een paar "
                               "seconden stil op het doel."},
}


def idea_html(lang: str) -> str:
    """The figures of the idea: on-off control shoots past the goal and keeps switching, proportional control comes in
    smoothly."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    hard, pushes = switching()
    n = switches(pushes)
    p = _panel(w["on_off"], w)
    _goal(p, w)
    p.line([0.0] + TIMES, [0.0] + hard, "ink", 2.0)
    _past(p, hard, w, lang)
    p.text(9.8, 0.25, w["switches"].format(n=n), "ink-3", anchor="end", halo=True)
    smooth = drive(GAIN)
    q = _panel(w["proportional"], w)
    _goal(q, w)
    q.line([0.0] + TIMES, [0.0] + smooth, "ink", 2.0)
    _past(q, smooth, w, lang)
    return (_svg([p], w["alt_on_off"].format(cm=cm(past(hard), lang), n=n), lang)
            + _svg([q], w["alt_proportional"].format(cm=cm(past(smooth), lang)), lang))


# --- the slider over the gain ------------------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "K = {k}", "panel": "Proportional control", "x": "time (s)", "y": "position (m)", "goal": "goal",
           "past": "{cm} cm past",
           "alt": "The position of the cart under proportional control with a gain of {k}, with its goal at 1 m dashed.",
           "settled": "**K = {k}**: the cart stays within 5 cm of the goal from {t} s on, and {over}.",
           "over": "shoots {cm} cm past it at most", "never": "never shoots past it",
           "short": "**K = {k}**: after 10 seconds, the cart is still {cm} cm short of the goal."},
    "nl": {"title": "K = {k}", "panel": "Proportionele regeling", "x": "tijd (s)", "y": "plek (m)", "goal": "doel",
           "past": "{cm} cm voorbij",
           "alt": "De plek van het karretje met proportionele regeling en een versterking van {k}, met het doel op 1 m "
                  "gestreept.",
           "settled": "**K = {k}**: het karretje blijft vanaf {t} s binnen 5 cm van het doel, en {over}.",
           "over": "schiet hooguit {cm} cm voorbij het doel", "never": "schiet nooit voorbij het doel",
           "short": "**K = {k}**: na 10 seconden staat het karretje nog {cm} cm voor het doel."},
}


def said(k: float, lang: str) -> str:
    """The sentence under the slider for the gain k."""
    t = EXPLORE_TEXT[_lang(lang)]
    positions = drive(k)
    shown = num(k, lang)
    t_in = settled(positions)
    if t_in is None:
        return t["short"].format(k=shown, cm=cm(GOAL - positions[-1], lang))
    over = past(positions)
    words = t["over"].format(cm=cm(over, lang)) if over * 100 >= 0.5 else t["never"]
    return t["settled"].format(k=shown, t=num(t_in, lang), over=words)


def gain_frame(k, lang: str) -> tuple:
    """For the slider: the path of the cart under proportional control with gain k, and the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    try:
        k = float(k)
    except (TypeError, ValueError):
        k = START_GAIN
    k = min(GAINS, key=lambda v: abs(v - k)) if math.isfinite(k) else START_GAIN
    positions = drive(k)
    shown = num(k, lang)
    p = _panel(t["panel"], t)
    _goal(p, t)
    p.line([0.0] + TIMES, [0.0] + positions, "ink", 2.2)
    _past(p, positions, t, lang)
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(k=shown))}</div>')
    body = title + _svg([p], t["alt"].format(k=shown), lang, height=240)
    return body, said(k, lang)


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together
MOST_POSITIONS = 5000   # a picture reads at most this many of the learner's positions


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
    if isinstance(v, bool):
        return None
    try:
        out = float(v)
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) and abs(out) < 1e12 else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "on_off": {
            "title": "Your on-off control",
            "head": "Your `on_off` drives the cart for 10 seconds: blue is where your cart is, dashed the goal.",
            "same": "Right: your cart shoots {cm} cm past the goal, and your push turns around {n} times.",
            "other": "After 10 seconds, your cart is {off} m from the goal, and the course's {want} m.",
            "none": "Your `on_off` stops with an error, takes too long or gives something other than a number: there "
                    "is nothing to draw yet."},
        "drive": {
            "title": "Your control loop",
            "head": "Your `drive(2.0)`, for 10 seconds: blue is where your cart is, dashed the goal.",
            "same": "Right: your cart stays within 5 cm of the goal from {t} s on, and shoots {cm} cm past it at most.",
            "count": "Your list has {got} positions, and the course's has {want}.",
            "other": "After 10 seconds, your cart is {off} m from the goal, and the course's {want} m.",
            "none": "Your `drive` stops with an error, takes too long or gives something other than a list of "
                    "numbers: there is nothing to draw yet."},
        "goal": "goal", "past": "{cm} cm past", "x": "time (s)", "y": "position (m)",
    },
    "nl": {
        "on_off": {
            "title": "Je aan-uitregeling",
            "head": "Je `on_off` stuurt het karretje 10 seconden: blauw is waar je karretje is, gestreept het doel.",
            "same": "Goed: je karretje schiet {cm} cm voorbij het doel, en je duw keert {n} keer om.",
            "other": "Na 10 seconden staat je karretje {off} m van het doel, en het karretje van de course {want} m.",
            "none": "Je `on_off` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog "
                    "niets te tekenen."},
        "drive": {
            "title": "Je regelkring",
            "head": "Je `drive(2.0)`, 10 seconden lang: blauw is waar je karretje is, gestreept het doel.",
            "same": "Goed: je karretje blijft vanaf {t} s binnen 5 cm van het doel, en schiet hooguit {cm} cm "
                    "voorbij.",
            "count": "Je lijst heeft {got} plekken, en de lijst van de course {want}.",
            "other": "Na 10 seconden staat je karretje {off} m van het doel, en het karretje van de course {want} m.",
            "none": "Je `drive` stopt met een fout, duurt te lang of geeft iets anders dan een lijst getallen: er "
                    "valt nog niets te tekenen."},
        "goal": "doel", "past": "{cm} cm voorbij", "x": "tijd (s)", "y": "plek (m)",
    },
}


def _path_body(w: dict, mine: list, say: str, lang: str) -> str:
    """The goal dashed and the learner's cart in blue on one panel."""
    a = PICTURE_TEXT[lang]
    p = chart.Panel(_X, _Y, xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1, 1.5], xlabel=a["x"], ylabel=a["y"])
    _goal(p, a)
    p.line([0.0] + TIMES[:len(mine)], [0.0] + _clipped(mine), "pred", 2.2)
    if all(_Y[0] <= x <= _Y[1] for x in mine):
        _past(p, mine, a, lang)
    return _note(w["head"]) + _svg([p], w["title"], lang) + _note(say)


def _same(mine: list, course: list) -> bool:
    return len(mine) == len(course) and all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-6)
                                            for a, b in zip(mine, course))


def _other(w: dict, mine: list, course: list, lang: str) -> str:
    return w["other"].format(off=num(abs(mine[-1] - GOAL), lang), want=num(abs(course[-1] - GOAL), lang))


def on_off_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["on_off"]
    fn = _fn(seen)

    def go():
        position, speed = 0.0, 0.0
        positions, pushes = [], []
        for _ in range(STEPS):
            push = _number(fn(position, GOAL))
            if push is None:
                return None
            pushes.append(max(-MAX_PUSH, min(MAX_PUSH, push)))
            position, speed = cart_step(position, speed, push)
            positions.append(position)
        return positions, pushes

    got = None if fn is None else _call(go)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    mine, pushes = got
    course, _ = switching()
    if _same(mine, course):
        say = w["same"].format(cm=cm(past(mine), lang), n=switches(pushes))
    else:
        say = _other(w, mine, course, lang)
    return yours.figure(w["title"], _path_body(w, mine, say, lang), alt=w["title"])


def drive_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["drive"]
    fn = _fn(seen)

    def go():
        out = fn(GAIN)
        if not isinstance(out, (list, tuple)) or not out:
            return None
        positions = [_number(x) for x in list(out)[:MOST_POSITIONS]]
        return None if any(x is None for x in positions) else positions

    got = None if fn is None else _call(go)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    course = drive(GAIN)
    if len(got) != STEPS:
        say = w["count"].format(got=len(got), want=STEPS)
        return yours.figure(w["title"], _path_body(w, got[:STEPS], say, lang), alt=w["title"])
    if _same(got, course):
        say = w["same"].format(t=num(settled(got), lang), cm=cm(past(got), lang))
    else:
        say = _other(w, got, course, lang)
    return yours.figure(w["title"], _path_body(w, got, say, lang), alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "stronger" is the choice question at the end.
REQUIRED = ["on_off", "drive", "loop", "stronger"]


def _short(v: float) -> str:
    out = f"{round(float(v), 4) + 0.0:g}"
    return "0" if out == "-0" else out


def _numeric(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to four decimals: 5.0 as 5, and a list of positions as
    [0.005, 0.0145, …]."""
    if isinstance(v, bool) or v is None:
        return repr(v)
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

# exercise 3: nine parts of three machines, by the part of the loop they are
_MEASURE = {"en": "Does this read something from the world, or work with a number that is already there?",
            "nl": "Leest dit iets af uit de wereld, of rekent dit met een getal dat er al is?"}
_COMPARE = {"en": "Is this the difference between what is and what should be?",
            "nl": "Is dit het verschil tussen wat er is en wat er hoort te zijn?"}
_CORRECT = {"en": "Does this change what the machine does?",
            "nl": "Verandert dit wat de machine doet?"}

LOOP_SORT = Sort(
    name="loop",
    groups={
        "measure": {"en": "Measure", "nl": "Meten"},
        "compare": {"en": "Compare", "nl": "Vergelijken"},
        "correct": {"en": "Correct", "nl": "Bijsturen"},
    },
    items={
        "thermometer": {"en": "**Room thermometer.** A thermostat reads 19 °C in the living room.",
                        "nl": "**Kamerthermometer.** Een thermostaat leest 19 °C af in de woonkamer."},
        "cold": {"en": "**Two degrees short.** The thermostat is set to 21 °C: 21 − 19 = 2.",
                 "nl": "**Twee graden te koud.** De thermostaat staat op 21 °C: 21 − 19 = 2."},
        "heating": {"en": "**Heating on.** The thermostat switches the boiler on until the room is warm enough.",
                    "nl": "**Verwarming aan.** De thermostaat zet de ketel aan tot de kamer warm genoeg is."},
        "speedometer": {"en": "**Speedometer.** A car on cruise control reads its speed from its wheels: 95 km/h.",
                        "nl": "**Snelheidsmeter.** Een auto op cruisecontrol leest de snelheid af aan de wielen: 95 km/u."},
        "slow": {"en": "**Five too slow.** The cruise control is set to 100 km/h, and the car drives 5 km/h less.",
                 "nl": "**Vijf te langzaam.** De cruisecontrol staat op 100 km/u, en de auto rijdt 5 km/u minder."},
        "throttle": {"en": "**More throttle.** The engine gets more fuel, more for a larger gap.",
                     "nl": "**Meer gas.** De motor krijgt meer brandstof, meer bij een groter verschil."},
        "camera": {"en": "**Camera image.** A robot vacuum sees its charging dock in its camera.",
                   "nl": "**Camerabeeld.** Een robotstofzuiger ziet het laadstation in het camerabeeld."},
        "course": {"en": "**Off course.** The dock should be straight ahead, and is 10° to the left.",
                   "nl": "**Uit koers.** Het laadstation hoort recht vooruit te liggen, en ligt 10° naar links."},
        "wheel": {"en": "**Faster right wheel.** The right wheel turns a little faster, and the robot swings left.",
                  "nl": "**Sneller rechterwiel.** Het rechterwiel draait iets sneller, en de robot zwenkt naar links."},
    },
    solution={"thermometer": "measure", "speedometer": "measure", "camera": "measure",
              "cold": "compare", "slow": "compare", "course": "compare",
              "heating": "correct", "throttle": "correct", "wheel": "correct"},
    nudge={"thermometer": _MEASURE, "speedometer": _MEASURE, "camera": _MEASURE,
           "cold": _COMPARE, "slow": _COMPARE, "course": _COMPARE,
           "heating": _CORRECT, "throttle": _CORRECT, "wheel": _CORRECT},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the nine parts again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de negen onderdelen opnieuw uit."},
        "empty": {"en": "Give each of the nine parts its place in the loop: measure, compare or correct.",
                  "nl": "Geef elk van de negen onderdelen een plek in de kring: meten, vergelijken of bijsturen."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. Each of the three machines measures, compares the measurement with what it should be, and corrects, over and over. The thermostat switches on and off, the cruise control gives more throttle for a larger gap, and the robot vacuum steers with the speeds of its two wheels.",
                    "nl": "Alle {n} kloppen. Elk van de drie machines meet en vergelijkt de meting met wat er hoort te zijn. Daarna stuurt de machine bij, steeds opnieuw. De thermostaat schakelt aan en uit, de cruisecontrol geeft meer gas bij een groter verschil, en de robotstofzuiger stuurt met de snelheden van de twee wielen."},
    },
)

# exercise 1: on_off, first from the start with the goal ahead, then other places and goals
O_CASES = [(0.0, 1.0), (1.5, 1.0), (0.99, 1.0), (-2.0, -1.0), (3.0, 2.0), (0.0, -0.5), (1.01, 1.0)]
_O_START = ("def on_off(position, goal):\n"
            "    # position and goal: in meters along the track\n"
            "    error = ...\n"
            "    if error > 0:\n"
            "        return MAX_PUSH\n"
            "    return ...\n")


def _o(error: str = "goal - position", back: str = "-MAX_PUSH") -> str:
    return (_O_START.replace("error = ...", f"error = {error}")
            .replace("    return ...", f"    return {back}"))


_O = _o()
_O_REVERSED = _o(error="position - goal")
_O_FORWARD = _o(back="MAX_PUSH")
_O_ZERO = _o(back="0")

# exercise 2: drive, the control loop with a gain of 2 first, then other gains
D_CASES = [(2.0,), (0.5,), (8.0,), (0.0,), (1.0,), (16.0,), (-1.0,)]
_D_START = ("def drive(gain):\n"
            "    # gain: how hard the cart pushes for every meter it is short of the goal\n"
            "    position, speed = 0.0, 0.0\n"
            "    positions = []\n"
            "    for _ in range(STEPS):\n"
            "        push = ...\n"
            "        position, speed = ...\n"
            "        positions.append(position)\n"
            "    return positions\n")


def _d(push: str = "gain * (GOAL - position)", step: str = "cart_step(position, speed, push)") -> str:
    return _D_START.replace("push = ...", f"push = {push}").replace("position, speed = ...", f"position, speed = {step}")


_D = _d()
_D_REVERSED = _d(push="gain * (position - GOAL)")
_D_NO_GOAL = _d(push="gain * position")
_D_BLIND = _d(push="gain")
_D_NO_SPEED = _d(step="cart_step(position, 0.0, push)")

EXERCISES = {
    "loop": LOOP_SORT,
    "on_off": FunctionBox(
        name="on_off",
        picture=on_off_picture,
        function="on_off",
        names={"MAX_PUSH": MAX_PUSH},
        start=_O_START,
        solution=_O,
        show=_show,
        visible=O_CASES[:1],
        hidden=O_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("reversed", wrong=_O_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: the cart is short of the goal, and your push drives it away. The control error is what is still missing: the goal minus where the cart is, or the other way round?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het karretje staat voor het doel, en je duw stuurt het weg. De regelfout is wat er nog ontbreekt: het doel min de plek van het karretje, of andersom?"),
            Mistake("forward", wrong=_O_FORWARD,
                    en="`{call}` gives {got}, and it should give {want}: the cart is past the goal, and your push still drives it forward. Which way should the motor push once the cart is past?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het karretje is voorbij het doel, en je duw stuurt het nog steeds vooruit. Welke kant op duwt de motor zodra het karretje voorbij is?"),
            Mistake("zero", wrong=_O_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: past the goal, your motor stops pushing, and the cart rolls on until friction stops it. On-off control pushes at full power either way: what is full power backward?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: voorbij het doel stopt je motor met duwen, en het karretje rolt door tot de wrijving het stopt. Aan-uitregeling duwt allebei de kanten op met volle kracht: wat is volle kracht achteruit?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the control error, and the push once the cart is past the goal.",
                      "nl": "Vervang de twee keer `...`: de regelfout, en de duw zodra het karretje voorbij het doel is."},
            "arguments": {"en": "The check calls `{call}`, with two numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(position, goal)`?",
                          "nl": "De check roept `{call}` aan, met twee getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(position, goal)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `error` the goal minus the position, and does the function give `MAX_PUSH` when the cart is short of the goal and `-MAX_PUSH` when it is past?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `error` het doel min de plek, en geeft de functie `MAX_PUSH` als het karretje voor het doel staat en `-MAX_PUSH` als het voorbij is?"},
            "almost": {"en": "Right for `on_off(0.0, 1.0)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `position` and the `goal` it gets?",
                       "nl": "Goed voor `on_off(0.0, 1.0)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `position` en het `goal` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with a `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met een `return`-regel?"},
            "correct": {"en": "Right: at 0 m with the goal at 1 m, the cart is 1 m short, and the motor pushes at full power forward: 5 m/s². The picture runs your `on_off` on the cart for 10 seconds.",
                        "nl": "Goed: op 0 m met het doel op 1 m staat het karretje 1 m voor het doel, en duwt de motor met volle kracht vooruit: 5 m/s². Het plaatje laat je `on_off` het karretje 10 seconden sturen."},
        },
    ),
    "drive": FunctionBox(
        name="drive",
        picture=drive_picture,
        function="drive",
        names={"cart_step": cart_step, "GOAL": GOAL, "STEPS": STEPS},
        start=_D_START,
        solution=_D,
        show=_show,
        visible=D_CASES[:1],
        hidden=D_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("reversed", wrong=_D_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your cart drives backward, away from the goal. The control error is the goal minus where the cart is: which one comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je karretje rijdt achteruit, weg van het doel. De regelfout is het doel min de plek van het karretje: welke van de twee komt eerst?"),
            Mistake("no-goal", wrong=_D_NO_GOAL,
                    en="`{call}` gives {got}, and it should give {want}: your push is the gain times the position, which is 0 at the start, and the cart never moves. The push should grow with how far the cart is from the goal: where does `GOAL` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je duw is de versterking keer de plek, en de plek is 0 bij de start: het karretje komt nooit in beweging. De duw hoort te groeien met de afstand tot het doel: waar komt `GOAL` erin?"),
            Mistake("blind", wrong=_D_BLIND,
                    en="`{call}` gives {got}, and it should give {want}: your push is the same in every step, whatever the cart does, and the cart drives on past the goal. Feedback control looks at where the cart is now: what should the push depend on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je duw is elke stap hetzelfde, wat het karretje ook doet, en het karretje rijdt door voorbij het doel. Terugkoppeling kijkt naar waar het karretje nu is: waar hoort de duw van af te hangen?"),
            Mistake("no-speed", wrong=_D_NO_SPEED,
                    en="`{call}` gives {got}, and it should give {want}: your cart starts every step from standing still, so it creeps toward the goal. The cart keeps the speed it had: which speed goes into `cart_step`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je karretje begint elke stap vanuit stilstand, en kruipt naar het doel. Het karretje houdt de snelheid van de vorige stap: welke snelheid gaat `cart_step` in?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the push of this step, and where the cart is after it.",
                      "nl": "Vervang de twee keer `...`: de duw van deze stap, en waar het karretje daarna is."},
            "arguments": {"en": "The check calls `{call}`, with one number, and the `def` line of your function has another number of names between its parentheses. Can you keep `(gain)`?",
                          "nl": "De check roept `{call}` aan, met één getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(gain)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the `push` the `gain` times the goal minus the position, and does `cart_step` get the position, the speed and the push of this step?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de `push` de `gain` keer het doel min de plek, en krijgt `cart_step` de plek, de snelheid en de duw van deze stap?"},
            "almost": {"en": "Right for `drive(2.0)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `gain` it gets?",
                       "nl": "Goed voor `drive(2.0)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `gain` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of positions. Does it still end with `return positions`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst plekken zijn. Eindigt je functie nog met `return positions`?"},
            "correct": {"en": "Right: in the first step, the cart is 1 m short and the motor pushes 2 m/s², and after 0.05 s the cart has moved 0.5 cm. Every push depends on where the cart is at that moment.",
                        "nl": "Goed: in de eerste stap staat het karretje 1 m voor het doel en duwt de motor 2 m/s², en na 0,05 s is het karretje 0,5 cm opgeschoven. Elke duw hangt af van waar het karretje op dat moment is."},
        },
    ),
}

_RIGHT = dict(LOOP_SORT.solution)

CASES = [
    ("loop", {}, "empty", None),
    ("loop", _RIGHT, "correct", None),
    ("loop", {"thermometer": "measure", "cold": "compare"}, "wrong", "unfinished"),
    ("loop", {**_RIGHT, "speedometer": "compare"}, "wrong", "wrong:speedometer"),
    ("loop", {**_RIGHT, "camera": "compare"}, "wrong", "wrong:camera"),
    ("loop", {**_RIGHT, "cold": "measure"}, "wrong", "wrong:cold"),
    ("loop", {**_RIGHT, "course": "correct"}, "wrong", "wrong:course"),
    ("loop", {**_RIGHT, "heating": "compare"}, "wrong", "wrong:heating"),
    ("loop", {**_RIGHT, "wheel": "measure"}, "wrong", "wrong:wheel"),
    ("on_off", _O_START, "empty", None),
    ("on_off", _O, "correct", None),
    ("on_off", _O_REVERSED, "wrong", "reversed"),
    ("on_off", _O_FORWARD, "wrong", "forward"),
    ("on_off", _O_ZERO, "wrong", "zero"),
    ("on_off", _o(back="..."), "wrong", "dots-left"),
    ("on_off", "def on_off(position, goal):\n    if position < goal:\n        return MAX_PUSH\n"
               "    return -MAX_PUSH\n", "correct", None),
    ("on_off", "def on_off(position, goal):\n    return MAX_PUSH if position < 1 else -MAX_PUSH\n", "almost", None),
    ("drive", _D_START, "empty", None),
    ("drive", _D, "correct", None),
    ("drive", _D_REVERSED, "wrong", "reversed"),
    ("drive", _D_NO_GOAL, "wrong", "no-goal"),
    ("drive", _D_BLIND, "wrong", "blind"),
    ("drive", _D_NO_SPEED, "wrong", "no-speed"),
    ("drive", _d(push="..."), "wrong", "dots-left"),
    ("drive", "def drive(gain):\n    x, v, out = 0.0, 0.0, []\n    while len(out) < STEPS:\n"
              "        x, v = cart_step(x, v, gain * GOAL - gain * x)\n        out.append(x)\n    return out\n",
     "correct", None),
    ("drive", "def drive(gain):\n    x, v, out = 0.0, 0.0, []\n    for _ in range(STEPS):\n"
              "        x, v = cart_step(x, v, 2.0 * (GOAL - x))\n        out.append(x)\n    return out\n",
     "almost", None),
]
