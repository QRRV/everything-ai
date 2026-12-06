# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-odometry: a robot estimates where it is from the ticks of its two wheel encoders. The
learner turns the ticks of one step into a new pose (odometry_step), and adds up the steps of a whole drive
(track); nine causes of error are sorted by how they make the estimate drift. The figures of a lap made of steps and
of an error that grows with the distance, the slider over the meters driven with a right wheel that is 1% smaller
than the program thinks, and the pictures of the paths the learner's functions draw. Nothing here is random."""
import contextlib
import copy
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the robot and the course's functions ------------------------------------------------------------------------------

METERS_PER_TICK = 0.001   # a wheel with a circumference of 0.36 m and 360 ticks per turn: one tick is 1 mm
WIDTH = 0.2               # the distance between the two wheels, in meters
SMALLER = 0.01            # on the slider, the right wheel is 1% smaller than the program thinks
METERS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)   # the stops of the slider: how far the robot drives
START_METERS = 5
START = (0.0, 0.0, 0.0)   # every drive starts at the origin, facing along the x axis


def odometry_step(pose, left_ticks, right_ticks):
    """The pose (x, y, heading) after one step in which the wheels turned left_ticks and right_ticks."""
    x, y, heading = pose
    left = left_ticks * METERS_PER_TICK
    right = right_ticks * METERS_PER_TICK
    distance = (left + right) / 2
    turn = (right - left) / WIDTH
    return (float(x + distance * np.cos(heading)), float(y + distance * np.sin(heading)), float(heading + turn))


def track(ticks) -> list:
    """Every pose of a drive: the start, then one pose for each (left_ticks, right_ticks) pair in ticks."""
    pose = START
    poses = [pose]
    for left_ticks, right_ticks in ticks:
        pose = odometry_step(pose, left_ticks, right_ticks)
        poses.append(pose)
    return poses


def truth(meters, smaller: float = SMALLER) -> list:
    """The true poses of a robot that drives straight ahead by its odometry, in steps of 1 cm, while its right wheel
    is `smaller` (a fraction) smaller than the program thinks: the right wheel rolls that much less on every step."""
    pose = START
    poses = [pose]
    for _ in range(round(meters / 0.01)):
        pose = odometry_step(pose, 10, 10 * (1 - smaller))
        poses.append(pose)
    return poses


def off(meters, smaller: float = SMALLER) -> float:
    """How far the robot is from where its odometry says it is, after `meters` of driving straight ahead."""
    x, y, _ = truth(meters, smaller)[-1]
    return math.hypot(x - meters, y)


# the drives of the pictures: a square of 1 m with turns on the spot, and a lap of two straights and two half circles
SQUARE = ([(50, 50)] * 20 + [(-157, 157)]) * 4
LAP = [(50, 50)] * 20 + [(30, 60)] * 21 + [(50, 50)] * 20 + [(30, 60)] * 21


def example_lines() -> list:
    """What the worked example prints."""
    return ["0.28 -0.2", "0.476 -0.04"]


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


def pair(x: float, y: float, lang: str, digits: int = 2) -> str:
    """A point for the text: (0.43, 0.65), or (0,43; 0,65) in Dutch."""
    sep = "; " if lang == "nl" else ", "
    return f"({num(x, lang, digits)}{sep}{num(y, lang, digits)})"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _height(x: tuple, y: tuple) -> int:
    """The height of a panel 330 wide in which a meter is as long along y as along x."""
    return round(258 * (y[1] - y[0]) / (x[1] - x[0])) + 80


def _robot(p: chart.Panel, pose, role: str = "ink", size: float = 0.06) -> None:
    """A small robot on panel p: a dot where it is, and a short line in the direction it faces."""
    x, y, heading = pose
    p.line([x, x + size * math.cos(heading)], [y, y + size * math.sin(heading)], role, 2.6)
    p.points([x], [y], role, r=4.5)


# --- the figures of the idea -------------------------------------------------------------------------------------------

_LAP_X, _LAP_Y = (-0.5, 1.5), (-0.35, 0.95)

IDEA_TEXT = {
    "en": {"lap": "A lap of 83 steps", "error": "1% smaller right wheel", "x": "x (m)", "y": "y (m)",
           "driven": "driven (m)", "off": "off (m)", "start": "start",
           "alt_lap": "The poses a robot computes from the ticks of its wheels on one lap: a straight of 1 meter, a half "
                      "circle to the left, a straight back and a second half circle, with a dot for every step. The "
                      "last dot lies close to the start.",
           "alt_error": "How far a robot is from where its odometry says it is, against the meters it drove straight "
                        "ahead, when its right wheel is 1% smaller than the program thinks. The curve rises ever "
                        "faster: 0.1 meters after 2 meters, 0.62 after 5 and 2.48 after 10."},
    "nl": {"lap": "Een rondje van 83 stappen", "error": "Rechterwiel 1% kleiner", "x": "x (m)", "y": "y (m)",
           "driven": "gereden (m)", "off": "ernaast (m)", "start": "start",
           "alt_lap": "De poses van een robot, berekend uit de ticks van de wielen tijdens één rondje: een recht stuk "
                      "van 1 meter, een halve cirkel naar links, een recht stuk terug en een tweede halve cirkel, met "
                      "een stip voor elke stap. De laatste stip ligt dicht bij de start.",
           "alt_error": "Hoe ver een robot zit van de plek volgens de odometry, tegen het aantal meter rechtdoor, als "
                        "het rechterwiel 1% kleiner is dan het programma denkt. De kromme stijgt steeds sneller: 0,1 "
                        "meter na 2 meter, 0,62 na 5 en 2,48 na 10."},
}


def idea_html(lang: str) -> str:
    """The figures of the idea: the poses of a lap computed step by step from ticks, and how far the estimate is off
    against the meters driven, for a right wheel that is 1% smaller than the program thinks."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    poses = track(LAP)
    p = chart.Panel(_LAP_X, _LAP_Y, title=w["lap"], xticks=[-0.5, 0, 0.5, 1, 1.5], yticks=[0, 0.5],
                    xlabel=w["x"], ylabel=w["y"])
    p.line([a[0] for a in poses], [a[1] for a in poses], "ink-3", 1.2)
    p.points([a[0] for a in poses], [a[1] for a in poses], "ink", r=2.2)
    for k in (10, 30, 51, 71):
        _robot(p, poses[k], size=0.12)
    p.points([0.0], [0.0], "ink-3", r=6, hollow=True)
    p.text(0.0, -0.2, w["start"], "ink-3")
    meters = [m / 2 for m in range(21)]
    errors = [off(m) for m in meters]
    q = chart.Panel((0, 10), (0, 2.6), title=w["error"], xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2],
                    xlabel=w["driven"], ylabel=w["off"])
    q.line(meters, errors, "loss", 2.4)
    q.points([2, 5, 10], [off(2), off(5), off(10)], "loss", r=4)
    return (_svg([p], w["alt_lap"], lang, height=_height(_LAP_X, _LAP_Y))
            + _svg([q], w["alt_error"], lang, height=230))


# --- the slider over the meters driven ---------------------------------------------------------------------------------

_SLIDE_X, _SLIDE_Y = (-0.5, 10.5), (-3.0, 0.8)

EXPLORE_TEXT = {
    "en": {"title": "Driven: {m} m", "panel": "Right wheel 1% smaller", "x": "x (m)", "y": "y (m)",
           "estimate": "odometry", "truth": "true path",
           "alt": "After {m} meters, the odometry of the robot says it drove straight ahead to ({m}, 0); the true path "
                  "curves to the right, and a purple line joins the two ends.",
           "said": "**{m} m**: the odometry says {est}, and the robot is at {real}: {off} m off, after a turn of "
                   "{deg}° to the right."},
    "nl": {"title": "Gereden: {m} m", "panel": "Rechterwiel 1% kleiner", "x": "x (m)", "y": "y (m)",
           "estimate": "odometry", "truth": "echte pad",
           "alt": "Na {m} meter zegt de odometry van de robot dat de robot rechtdoor reed tot ({m}; 0); het echte pad "
                  "buigt naar rechts af, en een paarse lijn verbindt de twee eindpunten.",
           "said": "**{m} m**: volgens de odometry staat de robot op {est}, en in het echt op {real}: {off} m ernaast, "
                   "na een draai van {deg}° naar rechts."},
}


def drive_frame(m, lang: str) -> tuple:
    """For the slider: the straight line the odometry draws after m meters and the true path, with the error between
    their ends, and the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    try:
        m = float(m)
    except (TypeError, ValueError):
        m = START_METERS
    m = min(METERS, key=lambda v: abs(v - m)) if math.isfinite(m) else START_METERS
    real = truth(m)
    x, y, heading = real[-1]
    p = chart.Panel(_SLIDE_X, _SLIDE_Y, title=t["panel"], xticks=[0, 2, 4, 6, 8, 10], yticks=[-3, -2, -1, 0],
                    xlabel=t["x"], ylabel=t["y"])
    p.line([0, m], [0, 0], "ink-3", 1.6, dashed=True)
    p.line([a[0] for a in real], [a[1] for a in real], "ink", 2.2)
    p.line([m, x], [0, y], "loss", 2.4)
    _robot(p, (m, 0.0, 0.0), "ink-3", size=0.35)
    _robot(p, real[-1], size=0.35)
    p.text(0.2, 0.35, t["estimate"], "ink-3", anchor="start")
    p.text(0.2, -0.75, t["truth"], "ink", anchor="start")
    shown = num(m, lang)
    said = t["said"].format(m=shown, est=pair(m, 0, lang), real=pair(x, y, lang), off=num(off(m), lang),
                            deg=num(-math.degrees(heading), lang, 0))
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(m=shown))}</div>')
    body = title + _svg([p], t["alt"].format(m=shown), lang, height=_height(_SLIDE_X, _SLIDE_Y))
    return body, said


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together
MOST_POSES = 1000     # a picture draws at most this many of the learner's poses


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
    return out if math.isfinite(out) else None


def _numbers(v, n: int):
    """v as n finite floats, or None."""
    if not isinstance(v, (tuple, list)) or len(v) != n:
        return None
    out = [_number(x) for x in v]
    return None if any(x is None for x in out) else tuple(out)


# --- the pictures under the checks -------------------------------------------------------------------------------------

_PIC_X, _PIC_Y = (-0.45, 1.45), (-0.45, 1.45)

PICTURE_TEXT = {
    "en": {
        "odometry": {
            "title": "Your steps",
            "head": "A square of 1 m with a quarter turn on the spot at each corner, 84 steps, through your "
                    "`odometry_step`. Blue: your poses; dashed: the course's.",
            "same": "Right: your steps drive the square, and the last one ends where the first began.",
            "other": "Your steps end at {end}, and the course's at {want}.",
            "back": "Your steps come back to the start, but along a path of their own.",
            "off": "Part of your path lies outside the picture.",
            "none": "Your `odometry_step` stops with an error, takes too long or gives something other than three "
                    "numbers: there is nothing to draw yet."},
        "track": {
            "title": "Your drive",
            "head": "Your `track` on a lap of 82 steps: a straight, a half circle, a straight back and a second half "
                    "circle. Blue: your poses; dashed: the course's.",
            "same": "Right: your `track` follows the whole lap, 83 poses from the start back to it.",
            "count": "Your list has {got} poses, and the course's has {want}.",
            "other": "Your last pose is at {end}, and the course's at {want}.",
            "off": "Part of your path lies outside the picture.",
            "none": "Your `track` stops with an error, takes too long or gives something other than a list of poses "
                    "of three numbers: there is nothing to draw yet."},
    },
    "nl": {
        "odometry": {
            "title": "Je stappen",
            "head": "Een vierkant van 1 m met een kwartslag op de plek op elke hoek, 84 stappen, door je "
                    "`odometry_step`. Blauw: je poses; gestreept: de poses van de course.",
            "same": "Goed: je stappen rijden het vierkant, en de laatste eindigt waar de eerste begon.",
            "other": "Je stappen eindigen op {end}, en de stappen van de course op {want}.",
            "back": "Je stappen komen terug bij de start, maar langs een eigen pad.",
            "off": "Een deel van je pad valt buiten het plaatje.",
            "none": "Je `odometry_step` stopt met een fout, duurt te lang of geeft iets anders dan drie getallen: er "
                    "valt nog niets te tekenen."},
        "track": {
            "title": "Je rit",
            "head": "Je `track` op een rondje van 82 stappen: een recht stuk, een halve cirkel, een recht stuk terug "
                    "en een tweede halve cirkel. Blauw: je poses; gestreept: de poses van de course.",
            "same": "Goed: je `track` volgt het hele rondje, 83 poses van de start tot terug bij de start.",
            "count": "Je lijst heeft {got} poses, en de lijst van de course {want}.",
            "other": "Je laatste pose staat op {end}, en de laatste pose van de course op {want}.",
            "off": "Een deel van je pad valt buiten het plaatje.",
            "none": "Je `track` stopt met een fout, duurt te lang of geeft iets anders dan een lijst poses van drie "
                    "getallen: er valt nog niets te tekenen."},
    },
}


def _close(a, b) -> bool:
    return all(math.isclose(x, y, rel_tol=1e-6, abs_tol=1e-9) for x, y in zip(a, b))


def _paths_body(w: dict, mine: list, course: list, say: str, lang: str) -> str:
    """The course's poses dashed and the learner's in blue on one panel, with the head above and `say` below."""
    p = chart.Panel(_PIC_X, _PIC_Y, xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], xlabel="x (m)", ylabel="y (m)")
    p.line([a[0] for a in course], [a[1] for a in course], "ink-3", 1.4, dashed=True)
    p.line([a[0] for a in mine], [a[1] for a in mine], "pred", 2.4)
    p.points([mine[-1][0]], [mine[-1][1]], "pred", r=4)
    _robot(p, START, "ink-3")
    if any(not (_PIC_X[0] <= a[0] <= _PIC_X[1] and _PIC_Y[0] <= a[1] <= _PIC_Y[1]) for a in mine):
        say += " " + w["off"]
    return _note(w["head"]) + _svg([p], w["title"], lang, height=_height(_PIC_X, _PIC_Y)) + _note(say)


def odometry_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["odometry"]
    fn = _fn(seen)

    def drive():
        poses = [START]
        for left_ticks, right_ticks in SQUARE:
            nxt = _numbers(fn(tuple(poses[-1]), left_ticks, right_ticks), 3)
            if nxt is None:
                return None
            poses.append(nxt)
        return poses

    got = None if fn is None else _call(drive)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    course = track(SQUARE)
    if all(_close(a, b) for a, b in zip(got, course)):
        say = w["same"]
    elif math.dist(got[-1][:2], course[-1][:2]) < 0.01:
        say = w["back"]
    else:
        say = w["other"].format(end=pair(*got[-1][:2], lang), want=pair(*course[-1][:2], lang))
    return yours.figure(w["title"], _paths_body(w, got, course, say, lang), alt=w["title"])


def track_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["track"]
    fn = _fn(seen)

    def drive():
        out = fn(copy.deepcopy(LAP))
        if not isinstance(out, (list, tuple)) or not out:
            return None
        poses = [_numbers(a, 3) for a in list(out)[:MOST_POSES]]
        return None if any(a is None for a in poses) else poses

    got = None if fn is None else _call(drive)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    course = track(LAP)
    if len(got) == len(course) and all(_close(a, b) for a, b in zip(got, course)):
        say = w["same"]
    elif len(got) != len(course):
        say = w["count"].format(got=len(got), want=len(course))
    else:
        say = w["other"].format(end=pair(*got[-1][:2], lang), want=pair(*course[-1][:2], lang))
    return yours.figure(w["title"], _paths_body(w, got, course, say, lang), alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "fix" is the choice question at the end.
REQUIRED = ["odometry", "track", "errors", "fix"]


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
    """A value the way code writes it, with numbers rounded to four decimals: a pose as (0.11, 0, 0.1), and a list of
    poses as [(0, 0, 0), (1, 0, 0)]."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(bool(v)) if v is not None else "None"
    if _numeric(v):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if isinstance(v, (tuple, list)) and len(v) <= 6 and all(_numeric(x) for x in v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(float(x)) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, list) and all(isinstance(x, (tuple, list)) and len(x) <= 6 and all(_numeric(y) for y in x)
                                   for x in v):
        inner = ", ".join(_show(x) for x in v[:6]) + (", …" if len(v) > 6 else "")
        return f"[{inner}]"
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

# exercise 3: nine causes of error by how they make the estimate drift
_SAME = {"en": "Is this error there on every meter of every drive, in the same way?",
         "nl": "Zit deze fout in elke meter van elke rit, op dezelfde manier?"}
_CHANCE = {"en": "Does this happen on every meter, or now and then, by chance?",
           "nl": "Gebeurt dit in elke meter, of af en toe, bij toeval?"}
_BLIND = {"en": "Do the wheels turn while the robot moves here?",
          "nl": "Draaien de wielen terwijl de robot hier beweegt?"}

ERRORS_SORT = Sort(
    name="errors",
    groups={
        "same": {"en": "Same error every drive", "nl": "Elke rit dezelfde fout"},
        "chance": {"en": "By chance", "nl": "Bij toeval"},
        "blind": {"en": "Encoders count nothing", "nl": "Encoders tellen niets"},
    },
    items={
        "tire": {"en": "**Worn tire.** The left tire is worn, and its wheel is 2 mm smaller than the program thinks.",
                 "nl": "**Versleten band.** De linkerband is versleten, en het wiel is 2 mm kleiner dan het programma denkt."},
        "width": {"en": "**Wrong width.** The program uses 0.20 m between the wheels, and the real distance is 0.21 m.",
                  "nl": "**Verkeerde breedte.** Het programma rekent met 0,20 m tussen de wielen, en in het echt is het 0,21 m."},
        "encoder": {"en": "**New encoder.** The program counts 360 ticks per turn, and the new encoder gives 400.",
                    "nl": "**Nieuwe encoder.** Het programma rekent met 360 ticks per omwenteling, en de nieuwe encoder geeft er 400."},
        "wet": {"en": "**Wet tile.** A wheel spins for a moment on a wet spot on the floor.",
                "nl": "**Natte tegel.** Een wiel slipt even op een natte plek op de vloer."},
        "sill": {"en": "**Door sill.** The robot bumps over a door sill, and one wheel spins in the air for a moment.",
                 "nl": "**Drempel.** De robot hobbelt over een drempel, en één wiel draait even in de lucht."},
        "gravel": {"en": "**Gravel.** Loose stones on a path make the wheels slip now and then.",
                   "nl": "**Grind.** Losse steentjes op een pad laten de wielen af en toe slippen."},
        "carried": {"en": "**Carried.** Someone picks the robot up and puts it down in the next room.",
                    "nl": "**Gedragen.** Iemand tilt de robot op en zet de robot neer in de kamer ernaast."},
        "pushed": {"en": "**Pushed.** A rolling cart shoves the robot sideways while its wheels stand still.",
                   "nl": "**Geduwd.** Een rolkar duwt de robot opzij terwijl de wielen stilstaan."},
        "belt": {"en": "**Conveyor belt.** The robot stands still on a moving conveyor belt.",
                 "nl": "**Lopende band.** De robot staat stil op een lopende band."},
    },
    solution={"tire": "same", "width": "same", "encoder": "same", "wet": "chance", "sill": "chance",
              "gravel": "chance", "carried": "blind", "pushed": "blind", "belt": "blind"},
    nudge={"tire": _SAME, "width": _SAME, "encoder": _SAME, "wet": _CHANCE, "sill": _CHANCE, "gravel": _CHANCE,
           "carried": _BLIND, "pushed": _BLIND, "belt": _BLIND},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the nine causes again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de negen oorzaken opnieuw uit."},
        "empty": {"en": "Give each of the nine causes the way it makes the odometry go wrong.",
                  "nl": "Geef elk van de negen oorzaken de manier waarop de odometry de mist in gaat."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. A wheel, a width or an encoder that differs from what the program thinks gives the same error on every meter, and you can measure it once and correct it. Slip and bumps come by chance, and only a sensor that sees the world can catch them. When the wheels do not turn at all, the odometry does not notice that the robot moved.",
                    "nl": "Alle {n} kloppen. Een wiel, een breedte of een encoder anders dan het programma denkt geeft in elke meter dezelfde fout, en deze fout kun je één keer meten en verbeteren. Slippen en hobbels komen bij toeval, en alleen een sensor met zicht op de wereld vangt deze fouten op. Als de wielen helemaal niet draaien, merkt de odometry niet dat de robot bewoog."},
    },
)

# exercise 1: odometry_step, from the origin first, then other poses and ticks
O_CASES = [(_Val("(0.0, 0.0, 0.0)", (0.0, 0.0, 0.0)), _Val("100", 100), _Val("120", 120)),
           (_Val("(1.0, 2.0, np.pi / 2)", (1.0, 2.0, math.pi / 2)), _Val("200", 200), _Val("200", 200)),
           (_Val("(0.0, 0.0, 0.0)", (0.0, 0.0, 0.0)), _Val("-157", -157), _Val("157", 157)),
           (_Val("(0.5, -0.5, np.pi)", (0.5, -0.5, math.pi)), _Val("300", 300), _Val("260", 260)),
           (_Val("(0.0, 0.0, 1.0)", (0.0, 0.0, 1.0)), _Val("0", 0), _Val("0", 0)),
           (_Val("(2.0, 1.0, -np.pi / 2)", (2.0, 1.0, -math.pi / 2)), _Val("120", 120), _Val("100", 100)),
           (_Val("(0.0, 0.0, 0.0)", (0.0, 0.0, 0.0)), _Val("-50", -50), _Val("-50", -50))]
_O_START = ("import numpy as np\n\n\n"
            "def odometry_step(pose, left_ticks, right_ticks):\n"
            "    x, y, heading = pose\n"
            "    left = left_ticks * METERS_PER_TICK\n"
            "    right = right_ticks * METERS_PER_TICK\n"
            "    distance = ...\n"
            "    turn = ...\n"
            "    x = x + distance * np.cos(heading)\n"
            "    y = y + distance * np.sin(heading)\n"
            "    heading = heading + turn\n"
            "    return x, y, heading\n")


def _o(distance: str = "(left + right) / 2", turn: str = "(right - left) / WIDTH") -> str:
    return _O_START.replace("distance = ...", f"distance = {distance}").replace("turn = ...", f"turn = {turn}")


_O = _o()
_O_SUM = _o(distance="left + right")
_O_TICKS = _o(distance="(left_ticks + right_ticks) / 2")
_O_SWAP = _o(turn="(left - right) / WIDTH")
_O_NO_WIDTH = _o(turn="right - left")

# exercise 2: track, a drive of three steps first, then other drives
_RUN = [(1000, 1000), (-157, 157), (1000, 1000)]
T_CASES = [(_Val("[(1000, 1000), (-157, 157), (1000, 1000)]", _RUN),),
           (_Val("[]", []),),
           (_Val("[(100, 120)]", [(100, 120)]),),
           (_Val("[(500, 500), (500, 500)]", [(500, 500), (500, 500)]),),
           (_Val("[(-157, 157), (-157, 157), (-157, 157), (-157, 157)]", [(-157, 157)] * 4),),
           (_Val("[(300, 260), (200, 200)]", [(300, 260), (200, 200)]),),
           (_Val("[(0, 0), (-100, -100)]", [(0, 0), (-100, -100)]),)]
_T_START = ("def track(ticks):\n"
            "    # ticks: one (left_ticks, right_ticks) pair for every step\n"
            "    pose = (0.0, 0.0, 0.0)\n"
            "    poses = [pose]\n"
            "    for left_ticks, right_ticks in ticks:\n"
            "        pose = ...\n"
            "        poses.append(...)\n"
            "    return poses\n")


def _t(pose: str = "odometry_step(pose, left_ticks, right_ticks)", append: str = "pose") -> str:
    return _T_START.replace("pose = ...", f"pose = {pose}").replace("poses.append(...)", f"poses.append({append})")


_T = _t()
_T_RESTART = _t(pose="odometry_step((0.0, 0.0, 0.0), left_ticks, right_ticks)")
_T_SWAP = _t(pose="odometry_step(pose, right_ticks, left_ticks)")
_T_FIRST = _t(append="poses[0]")

_NAMES = {"METERS_PER_TICK": METERS_PER_TICK, "WIDTH": WIDTH}

EXERCISES = {
    "errors": ERRORS_SORT,
    "odometry": FunctionBox(
        name="odometry",
        picture=odometry_picture,
        function="odometry_step",
        names=dict(_NAMES),
        start=_O_START,
        solution=_O,
        show=_show,
        visible=O_CASES[:1],
        hidden=O_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("sum", wrong=_O_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your `distance` adds the two wheels. The middle of the robot goes as far as the two wheels on average: what do you do after adding them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `distance` telt de twee wielen op. Het midden van de robot komt even ver als de twee wielen gemiddeld: wat doe je na het optellen?"),
            Mistake("ticks", wrong=_O_TICKS,
                    en="`{call}` gives {got}, and it should give {want}: your `distance` averages the ticks, not the meters. Which two names hold the distances of the wheels in meters?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `distance` neemt het gemiddelde van de ticks, en niet van de meters. Welke twee namen bevatten de afstanden van de wielen in meter?"),
            Mistake("swap", wrong=_O_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: your `turn` turns the robot the wrong way. When the right wheel goes further, the robot turns left, the positive way: which wheel comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `turn` draait de robot de verkeerde kant op. Komt het rechterwiel verder, dan draait de robot naar links, de positieve kant op: welk wiel komt eerst?"),
            Mistake("no-width", wrong=_O_NO_WIDTH,
                    en="`{call}` gives {got}, and it should give {want}: your `turn` is a difference in meters, not an angle in radians. What do you divide that difference by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `turn` is een verschil in meter, en geen hoek in radialen. Waardoor deel je dit verschil?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how far the middle of the robot went, and how far it turned.",
                      "nl": "Vervang de twee keer `...`: hoe ver het midden van de robot ging, en hoe ver de robot draaide."},
            "arguments": {"en": "The check calls `{call}`, with a pose and two numbers of ticks, and the `def` line of your function has another number of names between its parentheses. Can you keep `(pose, left_ticks, right_ticks)`?",
                          "nl": "De check roept `{call}` aan, met een pose en twee aantallen ticks, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pose, left_ticks, right_ticks)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `distance` the average of `left` and `right`, and `turn` the right one minus the left one, divided by `WIDTH`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `distance` het gemiddelde van `left` en `right`, en `turn` het rechterwiel min het linker, gedeeld door `WIDTH`?"},
            "almost": {"en": "Right for 100 and 120 ticks from the origin. But `{call}` gives {got}, and it should give {want}. Does your function use the `pose` and the ticks it gets?",
                       "nl": "Goed voor 100 en 120 ticks vanaf de oorsprong. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `pose` en de ticks uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give three numbers. Does it still end with `return x, y, heading`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet drie getallen zijn. Eindigt je functie nog met `return x, y, heading`?"},
            "correct": {"en": "Right: 100 and 120 ticks are 0.1 and 0.12 m, the middle of the robot goes 0.11 m, and the robot turns (0.12 − 0.1) / 0.2 = 0.1 radians to the left. The picture puts 84 of your steps in a row: a square.",
                        "nl": "Goed: 100 en 120 ticks zijn 0,1 en 0,12 m, het midden van de robot gaat 0,11 m, en de robot draait (0,12 − 0,1) / 0,2 = 0,1 radiaal naar links. Het plaatje zet 84 van je stappen achter elkaar: een vierkant."},
        },
    ),
    "track": FunctionBox(
        name="track",
        picture=track_picture,
        function="track",
        names={"odometry_step": odometry_step},
        start=_T_START,
        solution=_T,
        show=_show,
        visible=T_CASES[:1],
        hidden=T_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("restart", wrong=_T_RESTART,
                    en="`{call}` gives {got}, and it should give {want}: every step of yours starts again from the origin. Dead reckoning builds on the pose before: which pose goes into the next step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk van je stappen begint weer bij de oorsprong. Gegist bestek bouwt voort op de vorige pose: welke pose gaat de volgende stap in?"),
            Mistake("swap", wrong=_T_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: your `track` turns the wrong way. In which order does `odometry_step` take the ticks of the two wheels?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `track` draait de verkeerde kant op. In welke volgorde krijgt `odometry_step` de ticks van de twee wielen?"),
            Mistake("first", wrong=_T_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: your list adds the start again on every step. Which pose do you append after each step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst krijgt bij elke stap opnieuw de start erbij. Welke pose voeg je na elke stap toe?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the new pose after each step, and what goes into the list.",
                      "nl": "Vervang de twee keer `...`: de nieuwe pose na elke stap, en wat er in de lijst komt."},
            "arguments": {"en": "The check calls `{call}`, with one list, and the `def` line of your function has another number of names between its parentheses. Can you keep `(ticks)`?",
                          "nl": "De check roept `{call}` aan, met één lijst, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(ticks)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every step call `odometry_step` with the pose of the step before, and append the new pose to `poses`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Roept elke stap `odometry_step` aan met de pose van de vorige stap, en voegt elke stap de nieuwe pose toe aan `poses`?"},
            "almost": {"en": "Right for the drive of three steps. But `{call}` gives {got}, and it should give {want}. Does your function use the `ticks` it gets?",
                       "nl": "Goed voor de rit van drie stappen. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `ticks` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of poses. Does it still end with `return poses`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst poses zijn. Eindigt je functie nog met `return poses`?"},
            "correct": {"en": "Right: 1 m straight ahead, a quarter turn on the spot, and 1 m along the y axis: the robot thinks it is at (1, 1), facing up. Each pose builds on the one before, so an error in one step stays in all the poses after it.",
                        "nl": "Goed: 1 m rechtdoor, een kwartslag op de plek, en 1 m langs de y-as: de robot denkt op (1; 1) te staan, met de neus omhoog. Elke pose bouwt voort op de vorige pose, en een fout in één stap blijft in alle poses daarna zitten."},
        },
    ),
}

_RIGHT = dict(ERRORS_SORT.solution)

CASES = [
    ("errors", {}, "empty", None),
    ("errors", _RIGHT, "correct", None),
    ("errors", {"tire": "same", "wet": "chance"}, "wrong", "unfinished"),
    ("errors", {**_RIGHT, "encoder": "chance"}, "wrong", "wrong:encoder"),
    ("errors", {**_RIGHT, "width": "blind"}, "wrong", "wrong:width"),
    ("errors", {**_RIGHT, "sill": "blind"}, "wrong", "wrong:sill"),
    ("errors", {**_RIGHT, "gravel": "same"}, "wrong", "wrong:gravel"),
    ("errors", {**_RIGHT, "pushed": "chance"}, "wrong", "wrong:pushed"),
    ("errors", {**_RIGHT, "belt": "chance"}, "wrong", "wrong:belt"),
    ("odometry", _O_START, "empty", None),
    ("odometry", _O, "correct", None),
    ("odometry", _O_SUM, "wrong", "sum"),
    ("odometry", _O_TICKS, "wrong", "ticks"),
    ("odometry", _O_SWAP, "wrong", "swap"),
    ("odometry", _O_NO_WIDTH, "wrong", "no-width"),
    ("odometry", _o(turn="(right - left) / ..."), "wrong", "dots-left"),
    ("odometry", "import math\n\n\ndef odometry_step(pose, left_ticks, right_ticks):\n    x, y, h = pose\n"
                 "    d = (left_ticks + right_ticks) / 2 * METERS_PER_TICK\n"
                 "    return x + d * math.cos(h), y + d * math.sin(h), h + (right_ticks - left_ticks) * 0.005\n",
     "correct", None),
    ("odometry", "def odometry_step(pose, left_ticks, right_ticks):\n    return 0.11, 0.0, 0.1\n", "almost", None),
    ("track", _T_START, "empty", None),
    ("track", _T, "correct", None),
    ("track", _T_RESTART, "wrong", "restart"),
    ("track", _T_SWAP, "wrong", "swap"),
    ("track", _T_FIRST, "wrong", "first"),
    ("track", _t(append="..."), "wrong", "dots-left"),
    ("track", "def track(ticks):\n    out = [(0.0, 0.0, 0.0)]\n    for pair in ticks:\n"
              "        out.append(odometry_step(out[-1], *pair))\n    return out\n", "correct", None),
    ("track", "def track(ticks):\n    return [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 0.0, 1.57), (1.0007963, 1.0, 1.57)]\n",
     "almost", None),
]
