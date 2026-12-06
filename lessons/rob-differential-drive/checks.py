# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-differential-drive: how a robot with two driven wheels drives and turns. The learner turns
two wheel speeds into how fast the robot drives and turns (speeds), and moves its pose one Euler step forward (step);
nine pairs of wheel speeds are sorted by the path they drive. The figure of the robot seen from above and of three
paths, the slider over the speed of the right wheel, and the pictures of the paths the learner's functions drive.
Nothing here is random."""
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

WIDTH = 0.2        # the distance between the two wheels, in meters
DT = 0.1           # the time step of an Euler step, in seconds
LEFT = 0.2         # the speed of the left wheel on the slider, in m/s
RIGHT = 0.3        # where the slider over the right wheel starts
RIGHTS = (-0.2, -0.1, 0.0, 0.1, 0.2, 0.3, 0.4)   # the stops of the slider, in m/s
SECONDS = 8        # how long the robot of the slider drives
START = (0.0, 0.0, math.pi / 2)   # every path starts at the origin, facing up


def speeds(left, right):
    """How fast the robot drives (v, in m/s) and turns (omega, in radians per second) for two wheel speeds in m/s;
    turning left counts as positive."""
    return (left + right) / 2, (right - left) / WIDTH


def step(pose, left, right):
    """The pose (x, y, heading) one Euler step of DT seconds later, at the wheel speeds left and right."""
    x, y, heading = pose
    v, omega = speeds(left, right)
    return (float(x + v * np.cos(heading) * DT), float(y + v * np.sin(heading) * DT), float(heading + omega * DT))


def path(lefts, rights, start=START) -> list:
    """The poses from start on, one Euler step for every pair of wheel speeds in lefts and rights."""
    poses = [start]
    for left, right in zip(lefts, rights):
        poses.append(step(poses[-1], left, right))
    return poses


def steady(left, right, seconds) -> list:
    """The poses of a robot that keeps its wheel speeds for the given number of seconds."""
    n = round(seconds / DT)
    return path([left] * n, [right] * n)


def radius(left, right):
    """The radius of the circle the robot drives, or None for a straight line; 0 means turning on the spot."""
    v, omega = speeds(left, right)
    if abs(omega) < 1e-12:
        return None
    return abs(v / omega)


def spiral() -> list:
    """The spiral of the figure: the left wheel at 0.3 m/s, and the right wheel speeding up from 0.05 to 0.3 m/s in
    ten seconds, so a circle to the right opens up until the robot drives straight."""
    n = round(10 / DT)
    return path([0.3] * n, [0.05 + 0.25 * i / n for i in range(n)])


def example_lines() -> list:
    """What the worked example prints."""
    return ["0.2 1.0", "0.2 6.28"]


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

_TOP_X, _TOP_Y = (-0.5, 0.4), (-0.22, 0.48)
_PATHS_X, _PATHS_Y = (-1.15, 1.15), (-0.6, 1.1)
_STARTS = (-0.55, 0.0, 0.75)   # where the circle, the straight line and the spiral start, along x

IDEA_TEXT = {
    "en": {"top": "From above: 0.1 and 0.3 m/s", "left": "0.1 m/s", "right": "0.3 m/s", "center": "center",
           "paths": "Three paths of ten seconds", "line": "straight", "circle": "circle", "spiral": "spiral",
           "x": "x (m)", "y": "y (m)",
           "alt_top": "A robot seen from above, facing up, with its left wheel at 0.1 meters per second and its right "
                      "wheel at 0.3. The two arrows on the wheels grow with their speed, and the robot turns around a "
                      "point 0.2 meters to its left.",
           "alt_paths": "Three paths of ten seconds, each from its own start, facing up. Left 0.1 and right 0.3 "
                        "meters per second: a circle to the left with a radius of 0.2 meters. Both wheels at 0.1: a "
                        "straight line of 1 meter. Left 0.3 with the right wheel speeding up from 0.05 to 0.3: a curve "
                        "to the right that opens up until the robot drives straight."},
    "nl": {"top": "Van boven: 0,1 en 0,3 m/s", "left": "0,1 m/s", "right": "0,3 m/s", "center": "middelpunt",
           "paths": "Drie paden van tien seconden", "line": "recht", "circle": "cirkel", "spiral": "spiraal",
           "x": "x (m)", "y": "y (m)",
           "alt_top": "Een robot van boven gezien, met de neus omhoog, het linkerwiel op 0,1 meter per seconde en het "
                      "rechterwiel op 0,3. De twee pijlen op de wielen groeien met de snelheid, en de robot draait om "
                      "een punt 0,2 meter links van de robot.",
           "alt_paths": "Drie paden van tien seconden, elk vanaf een eigen start, met de neus omhoog. Links 0,1 en "
                        "rechts 0,3 meter per seconde: een cirkel naar links met een straal van 0,2 meter. Beide "
                        "wielen op 0,1: een rechte lijn van 1 meter. Links 0,3 en het rechterwiel dat versnelt van "
                        "0,05 naar 0,3: een bocht naar rechts, steeds wijder, tot de robot rechtdoor rijdt."},
}


def idea_html(lang: str) -> str:
    """The figures of the idea: the robot seen from above with its wheel speeds and the center of its turn, and three
    paths: a straight line, a circle and a spiral."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    p = chart.Panel(_TOP_X, _TOP_Y, title=w["top"], xticks=[-0.4, -0.2, 0, 0.2], yticks=[0, 0.2, 0.4],
                    xlabel=w["x"], ylabel=w["y"])
    turn = [k * 2 * math.pi / 90 for k in range(91)]
    p.line([-0.2 + 0.2 * math.cos(a) for a in turn], [0.2 * math.sin(a) for a in turn], "ink-3", 1.2, dashed=True)
    p.line([-0.2, 0.1], [0, 0], "ink-3", 1.2, dashed=True)
    body = [k * 2 * math.pi / 60 for k in range(61)]
    p.line([0.13 * math.cos(a) for a in body], [0.13 * math.sin(a) for a in body], "ink", 1.6)
    p.line([-0.1, -0.1], [-0.04, 0.04], "ink", 5)
    p.line([0.1, 0.1], [-0.04, 0.04], "ink", 5)
    p.arrow(-0.1, 0.05, -0.1, 0.15, "ink", 2.2)
    p.arrow(0.1, 0.05, 0.1, 0.35, "ink", 2.2)
    p.points([-0.2], [0], "ink", r=4)
    p.text(-0.1, 0.19, w["left"], "ink", halo=True)
    p.text(0.1, 0.39, w["right"], "ink", halo=True)
    p.text(-0.2, -0.1, w["center"], "ink-3", halo=True)
    q = chart.Panel(_PATHS_X, _PATHS_Y, title=w["paths"], xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0, 0.5, 1],
                    xlabel=w["x"], ylabel=w["y"])
    for dx, poses in zip(_STARTS, (steady(0.1, 0.3, 10), steady(0.1, 0.1, 10), spiral())):
        q.line([a[0] + dx for a in poses], [a[1] for a in poses], "ink", 2.2)
        _robot(q, (START[0] + dx, START[1], START[2]))
    q.text(_STARTS[0] - 0.2, -0.36, w["circle"], "ink-3")
    q.text(_STARTS[1] + 0.06, 0.95, w["line"], "ink-3", anchor="start")
    q.text(_STARTS[2] - 0.05, -0.5, w["spiral"], "ink-3")
    return (_svg([p], w["alt_top"], lang, height=_height(_TOP_X, _TOP_Y))
            + _svg([q], w["alt_paths"], lang, height=_height(_PATHS_X, _PATHS_Y)))


# --- the slider over the right wheel -----------------------------------------------------------------------------------

_SLIDE_X, _SLIDE_Y = (-1.1, 1.1), (-0.6, 1.8)

EXPLORE_TEXT = {
    "en": {"title": "Right wheel: {r} m/s", "panel": "Eight seconds, left at 0.2 m/s", "x": "x (m)", "y": "y (m)",
           "alt": "The path of the robot in eight seconds, from the origin facing up, with its left wheel at 0.2 and "
                  "its right wheel at {r} meters per second.",
           "said": "**{r} m/s**: v = {v} m/s and ω = {w} rad/s.",
           "line": " Both wheels turn equally fast: the robot drives straight ahead.",
           "left": " A circle to the left with a radius of {R} m.",
           "right": " A circle to the right with a radius of {R} m.",
           "pivot": " The right wheel stands still, and the robot circles around it: a radius of {R} m.",
           "spot": " The wheels turn equally fast in opposite directions: the robot turns on the spot."},
    "nl": {"title": "Rechterwiel: {r} m/s", "panel": "Acht seconden, links op 0,2 m/s", "x": "x (m)", "y": "y (m)",
           "alt": "Het pad van de robot in acht seconden, vanaf de oorsprong met de neus omhoog, met het linkerwiel op "
                  "0,2 en het rechterwiel op {r} meter per seconde.",
           "said": "**{r} m/s**: v = {v} m/s en ω = {w} rad/s.",
           "line": " Beide wielen draaien even snel: de robot rijdt rechtdoor.",
           "left": " Een cirkel naar links met een straal van {R} m.",
           "right": " Een cirkel naar rechts met een straal van {R} m.",
           "pivot": " Het rechterwiel staat stil, en de robot draait eromheen: een straal van {R} m.",
           "spot": " De wielen draaien even snel in tegengestelde richting: de robot draait op de plek."},
}


def kind(left, right) -> str:
    """Which path two wheel speeds drive: "line", "spot", "pivot", "left" or "right"."""
    v, omega = speeds(left, right)
    if abs(omega) < 1e-12:
        return "line"
    if abs(v) < 1e-12:
        return "spot"
    if abs(left) < 1e-12 or abs(right) < 1e-12:
        return "pivot"
    return "left" if omega > 0 else "right"


def right_frame(r, lang: str) -> tuple:
    """For the slider: the path of eight seconds with the left wheel at LEFT and the right wheel at r, and the sentence
    under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    try:
        r = float(r)
    except (TypeError, ValueError):
        r = RIGHT
    r = min(RIGHTS, key=lambda v: abs(v - r)) if math.isfinite(r) else RIGHT
    poses = steady(LEFT, r, SECONDS)
    p = chart.Panel(_SLIDE_X, _SLIDE_Y, title=t["panel"], xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-0.5, 0, 0.5, 1, 1.5],
                    xlabel=t["x"], ylabel=t["y"])
    p.line([a[0] for a in poses], [a[1] for a in poses], "ink", 2.2)
    p.points([START[0]], [START[1]], "ink-3", r=4.5, hollow=True)
    _robot(p, poses[-1], size=0.1)
    v, omega = speeds(LEFT, r)
    k = kind(LEFT, r)
    said = t["said"].format(r=num(r, lang), v=num(v, lang), w=num(omega, lang))
    said += t[k].format(R=num(radius(LEFT, r) or 0, lang, 3))
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(r=num(r, lang)))}</div>')
    body = title + _svg([p], t["alt"].format(r=num(r, lang)), lang, height=_height(_SLIDE_X, _SLIDE_Y))
    return body, said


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

PAIRS = ((0.1, 0.3), (0.3, 0.1), (0.2, 0.2))   # the wheel speeds the pictures drive, for six seconds each
_PIC_SECONDS = 6
_PIC_X, _PIC_Y = (-0.9, 0.9), (-0.45, 1.4)

PICTURE_TEXT = {
    "en": {
        "speeds": {
            "title": "Your speeds",
            "head": "Six seconds at the speeds your `speeds` gives, for left 0.1 and right 0.3, left 0.3 and right "
                    "0.1, and both 0.2. Blue: your paths; dashed: the course's.",
            "same": "Right: a circle of 0.2 m to the left, the same circle to the right, and a straight line of 1.2 m.",
            "other": "Your paths differ: for left 0.1 and right 0.3, yours gives v = {v} m/s and ω = {w} rad/s, and "
                     "the course's v = 0.2 m/s and ω = 1 rad/s.",
            "off": "Part of your paths lies outside the picture.",
            "none": "Your `speeds` stops with an error, takes too long or gives something other than two numbers: "
                    "there is nothing to draw yet."},
        "step": {
            "title": "Your steps",
            "head": "Sixty steps of your `step`, for left 0.1 and right 0.3, left 0.3 and right 0.1, and both 0.2. "
                    "Blue: your paths; dashed: the course's.",
            "same": "Right: your steps drive a circle of 0.2 m to the left, the same circle to the right, and a "
                    "straight line of 1.2 m.",
            "other": "Your paths differ: after sixty steps at left 0.1 and right 0.3, your robot is at ({x}, {y}), "
                     "and the course's at ({cx}, {cy}).",
            "off": "Part of your paths lies outside the picture.",
            "none": "Your `step` stops with an error, takes too long or gives something other than three numbers: "
                    "there is nothing to draw yet."},
    },
    "nl": {
        "speeds": {
            "title": "Je snelheden",
            "head": "Zes seconden op de snelheden uit je `speeds`, voor links 0,1 en rechts 0,3, links 0,3 en rechts "
                    "0,1, en beide 0,2. Blauw: je paden; gestreept: de paden van de course.",
            "same": "Goed: een cirkel van 0,2 m naar links, dezelfde cirkel naar rechts, en een rechte lijn van 1,2 m.",
            "other": "Je paden wijken af: voor links 0,1 en rechts 0,3 geeft het jouwe v = {v} m/s en ω = {w} rad/s, "
                     "en de course v = 0,2 m/s en ω = 1 rad/s.",
            "off": "Een deel van je paden valt buiten het plaatje.",
            "none": "Je `speeds` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt nog "
                    "niets te tekenen."},
        "step": {
            "title": "Je stappen",
            "head": "Zestig stappen van je `step`, voor links 0,1 en rechts 0,3, links 0,3 en rechts 0,1, en beide "
                    "0,2. Blauw: je paden; gestreept: de paden van de course.",
            "same": "Goed: je stappen rijden een cirkel van 0,2 m naar links, dezelfde cirkel naar rechts, en een "
                    "rechte lijn van 1,2 m.",
            "other": "Je paden wijken af: na zestig stappen op links 0,1 en rechts 0,3 staat je robot op ({x}; {y}), "
                     "en de robot van de course op ({cx}; {cy}).",
            "off": "Een deel van je paden valt buiten het plaatje.",
            "none": "Je `step` stopt met een fout, duurt te lang of geeft iets anders dan drie getallen: er valt nog "
                    "niets te tekenen."},
    },
}


def _paths_panel(mine: list, right: list):
    """A panel with the course's paths dashed and the learner's in blue; whether part of the learner's falls outside."""
    p = chart.Panel(_PIC_X, _PIC_Y, xticks=[-0.5, 0, 0.5], yticks=[0, 0.5, 1], xlabel="x (m)", ylabel="y (m)")
    for poses in right:
        p.line([a[0] for a in poses], [a[1] for a in poses], "ink-3", 1.4, dashed=True)
    off = False
    for poses in mine:
        p.line([a[0] for a in poses], [a[1] for a in poses], "pred", 2.4)
        off = off or any(not (_PIC_X[0] <= a[0] <= _PIC_X[1] and _PIC_Y[0] <= a[1] <= _PIC_Y[1]) for a in poses)
    _robot(p, START, "ink-3")
    return p, off


def _close(a, b) -> bool:
    return all(math.isclose(x, y, rel_tol=1e-6, abs_tol=1e-9) for x, y in zip(a, b))


def speeds_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["speeds"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [_numbers(fn(left, right), 2) for left, right in PAIRS])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    n = round(_PIC_SECONDS / DT)
    mine = []
    for v, omega in got:   # drive at the learner's v and omega, one Euler step at a time
        poses = [START]
        for _ in range(n):
            x, y, h = poses[-1]
            nxt = (x + v * math.cos(h) * DT, y + v * math.sin(h) * DT, h + omega * DT)
            if not all(math.isfinite(c) for c in nxt):
                break   # far beyond the picture: the rest of the path adds nothing
            poses.append(nxt)
        mine.append(poses)
    p, off = _paths_panel(mine, [steady(left, right, _PIC_SECONDS) for left, right in PAIRS])
    right = all(_close(g, speeds(left, right)) for g, (left, right) in zip(got, PAIRS))
    say = w["same"] if right else w["other"].format(v=num(got[0][0], lang, 3), w=num(got[0][1], lang, 3))
    if off:
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=_height(_PIC_X, _PIC_Y)) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def step_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["step"]
    head = _note(w["head"])
    fn = _fn(seen)
    n = round(_PIC_SECONDS / DT)

    def drive():
        out = []
        for left, right in PAIRS:
            poses = [START]
            for _ in range(n):
                nxt = _numbers(fn(tuple(poses[-1]), left, right), 3)
                if nxt is None:
                    return None
                poses.append(nxt)
            out.append(poses)
        return out

    got = None if fn is None else _call(drive)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    course = [steady(left, right, _PIC_SECONDS) for left, right in PAIRS]
    p, off = _paths_panel(got, course)
    right = all(_close(a, b) for mine, theirs in zip(got, course) for a, b in zip(mine, theirs))
    end, want = got[0][-1], course[0][-1]
    say = w["same"] if right else w["other"].format(x=num(end[0], lang), y=num(end[1], lang), cx=num(want[0], lang),
                                                    cy=num(want[1], lang))
    if off:
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=_height(_PIC_X, _PIC_Y)) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "sideways" is the choice question at the end.
REQUIRED = ["speeds", "step", "paths", "sideways"]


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


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to four decimals: a pair as (0.2, 1)."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(bool(v)) if v is not None else "None"
    if isinstance(v, (int, float, np.integer, np.floating)):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if isinstance(v, (tuple, list)) and len(v) <= 6 and all(
            isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, (bool, np.bool_)) for x in v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(float(x)) for x in v)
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

# exercise 3: nine pairs of wheel speeds by the path they drive
_LINE = {"en": "Both wheels at the same speed: what is their difference, and how fast does the robot turn then?",
         "nl": "Beide wielen even snel: wat is het verschil, en hoe snel draait de robot dan?"}
_SPOT = {"en": "The wheels turn equally fast in opposite directions: what is their average, and how far does the robot get?",
         "nl": "De wielen draaien even snel in tegengestelde richting: wat is het gemiddelde, en hoe ver komt de robot?"}
_CIRCLE = {"en": "The wheels differ, and their average is not zero: does the robot move forward while it turns?",
           "nl": "De wielen verschillen, en het gemiddelde is geen nul: rijdt de robot vooruit terwijl de robot draait?"}

PATHS_SORT = Sort(
    name="paths",
    groups={
        "line": {"en": "Straight line", "nl": "Rechte lijn"},
        "circle": {"en": "Circle", "nl": "Cirkel"},
        "spot": {"en": "Turn on the spot", "nl": "Draaien op de plek"},
    },
    items={
        "dock": {"en": "**Left 0.3, right 0.3.** The robot leaves its dock.",
                 "nl": "**Links 0,3 en rechts 0,3.** De robot verlaat het laadstation."},
        "back": {"en": "**Left −0.2, right −0.2.** The robot bumped into a chair.",
                 "nl": "**Links −0,2 en rechts −0,2.** De robot botste tegen een stoel."},
        "creep": {"en": "**Left 0.05, right 0.05.** The robot nears the top of a stair.",
                  "nl": "**Links 0,05 en rechts 0,05.** De robot nadert de bovenkant van een trap."},
        "lane": {"en": "**Left −0.2, right 0.2.** The robot is at the end of a lane.",
                 "nl": "**Links −0,2 en rechts 0,2.** De robot is aan het eind van een baan."},
        "call": {"en": "**Left 0.3, right −0.3.** The robot is called back.",
                 "nl": "**Links 0,3 en rechts −0,3.** De robot wordt teruggeroepen."},
        "search": {"en": "**Left −0.1, right 0.1.** The robot looks for its dock.",
                   "nl": "**Links −0,1 en rechts 0,1.** De robot zoekt het laadstation."},
        "leg": {"en": "**Left 0.1, right 0.3.** The robot cleans around a table leg.",
                "nl": "**Links 0,1 en rechts 0,3.** De robot maakt schoon rond een tafelpoot."},
        "wall": {"en": "**Left 0.3, right 0.1.** The robot follows a curved wall.",
                 "nl": "**Links 0,3 en rechts 0,1.** De robot volgt een gebogen muur."},
        "cable": {"en": "**Left 0, right 0.2.** The left wheel is stuck on a cable.",
                  "nl": "**Links 0 en rechts 0,2.** Het linkerwiel zit vast op een kabel."},
    },
    solution={"dock": "line", "back": "line", "creep": "line", "lane": "spot", "call": "spot", "search": "spot",
              "leg": "circle", "wall": "circle", "cable": "circle"},
    nudge={"dock": _LINE, "back": _LINE, "creep": _LINE, "lane": _SPOT, "call": _SPOT, "search": _SPOT,
           "leg": _CIRCLE, "wall": _CIRCLE, "cable": _CIRCLE},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the nine pairs again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de negen paren opnieuw uit."},
        "empty": {"en": "Give each of the nine pairs of wheel speeds the path it drives.",
                  "nl": "Geef elk van de negen paren wielsnelheden het pad dat de robot rijdt."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. Equal speeds drive a straight line, forward or backward. Equal speeds in opposite directions turn the robot on the spot. Any other pair drives a circle, even with one wheel standing still: then the robot circles around that wheel.",
                    "nl": "Alle {n} kloppen. Gelijke snelheden rijden een rechte lijn, vooruit of achteruit. Gelijke snelheden in tegengestelde richting draaien de robot op de plek. Elk ander paar rijdt een cirkel, ook met één wiel stil: dan draait de robot om dat wiel."},
    },
)

# exercise 1: speeds, for left 0.1 and right 0.3 first, then other pairs
S_CASES = [(_Val("0.1", 0.1), _Val("0.3", 0.3)), (_Val("0.2", 0.2), _Val("0.2", 0.2)),
           (_Val("-0.2", -0.2), _Val("0.2", 0.2)), (_Val("0.3", 0.3), _Val("0.1", 0.1)),
           (_Val("0", 0.0), _Val("0.2", 0.2)), (_Val("0.5", 0.5), _Val("0.4", 0.4)),
           (_Val("-0.1", -0.1), _Val("-0.1", -0.1))]
_S_START = ("def speeds(left, right):\n"
            "    # left and right: the speeds of the two wheels, in m/s\n"
            "    v = ...\n"
            "    omega = ...\n"
            "    return v, omega\n")


def _s(v: str = "(left + right) / 2", omega: str = "(right - left) / WIDTH") -> str:
    return _S_START.replace("v = ...", f"v = {v}").replace("omega = ...", f"omega = {omega}")


_S = _s()
_S_SUM = _s(v="left + right")
_S_SWAP = _s(omega="(left - right) / WIDTH")
_S_NO_WIDTH = _s(omega="right - left")
_S_TIMES = _s(omega="(right - left) * WIDTH")
_S_HALF = _s(omega="(right - left) / (WIDTH / 2)")

# exercise 2: step, facing up first, then other poses
_UP = _Val("(0.0, 0.0, np.pi / 2)", (0.0, 0.0, math.pi / 2))
T_CASES = [(_UP, _Val("0.1", 0.1), _Val("0.3", 0.3)),
           (_Val("(0.0, 0.0, 0.0)", (0.0, 0.0, 0.0)), _Val("0.2", 0.2), _Val("0.2", 0.2)),
           (_Val("(1.0, 2.0, np.pi)", (1.0, 2.0, math.pi)), _Val("0.3", 0.3), _Val("0.1", 0.1)),
           (_Val("(0.0, 0.0, 0.0)", (0.0, 0.0, 0.0)), _Val("-0.2", -0.2), _Val("0.2", 0.2)),
           (_Val("(0.5, -0.5, -np.pi / 2)", (0.5, -0.5, -math.pi / 2)), _Val("0.2", 0.2), _Val("0.2", 0.2)),
           (_Val("(0.0, 0.0, 1.0)", (0.0, 0.0, 1.0)), _Val("0", 0.0), _Val("0.2", 0.2)),
           (_Val("(2.0, 1.0, 0.5)", (2.0, 1.0, 0.5)), _Val("-0.1", -0.1), _Val("-0.1", -0.1))]
_T_START = ("import numpy as np\n\n\n"
            "def step(pose, left, right):\n"
            "    x, y, heading = pose\n"
            "    v = (left + right) / 2\n"
            "    omega = (right - left) / WIDTH\n"
            "    # one Euler step of DT seconds\n"
            "    x = x + ...\n"
            "    y = y + ...\n"
            "    heading = heading + ...\n"
            "    return x, y, heading\n")


def _t(x: str = "v * np.cos(heading) * DT", y: str = "v * np.sin(heading) * DT", h: str = "omega * DT") -> str:
    return (_T_START.replace("x = x + ...", f"x = x + {x}").replace("y = y + ...", f"y = y + {y}")
            .replace("heading = heading + ...", f"heading = heading + {h}"))


_T = _t()
_T_NO_DT = _t(x="v * np.cos(heading)", y="v * np.sin(heading)", h="omega")
_T_HEADING_DT = _t(h="omega")
_T_SIN_COS = _t(x="v * np.sin(heading) * DT", y="v * np.cos(heading) * DT")
_T_DEGREES = _t(x="v * np.cos(heading * np.pi / 180) * DT", y="v * np.sin(heading * np.pi / 180) * DT")

EXERCISES = {
    "paths": PATHS_SORT,
    "speeds": FunctionBox(
        name="speeds",
        picture=speeds_picture,
        function="speeds",
        names={"WIDTH": WIDTH},
        start=_S_START,
        solution=_S,
        show=_show,
        visible=S_CASES[:1],
        hidden=S_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("sum", wrong=_S_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your `v` adds the two wheel speeds. The middle of the robot moves as fast as the two wheels on average: what do you do after adding them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `v` telt de twee wielsnelheden op. Het midden van de robot gaat even snel als de twee wielen gemiddeld: wat doe je na het optellen?"),
            Mistake("swap", wrong=_S_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: your `omega` turns the robot the wrong way. With the right wheel faster, the robot turns left, and left counts as positive: which wheel comes first in the difference?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `omega` draait de robot de verkeerde kant op. Met het rechterwiel sneller draait de robot naar links, en links telt als positief: welk wiel komt eerst in het verschil?"),
            Mistake("no-width", wrong=_S_NO_WIDTH,
                    en="`{call}` gives {got}, and it should give {want}: your `omega` is the difference in m/s, not in radians per second. How far apart are the wheels, and what do you do with that distance?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `omega` is het verschil in m/s, en geen radialen per seconde. Hoe ver staan de wielen uit elkaar, en wat doe je met deze afstand?"),
            Mistake("times", wrong=_S_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: your `omega` multiplies by `WIDTH`. Wheels close together make the robot turn faster: do you multiply or divide by the distance between them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `omega` vermenigvuldigt met `WIDTH`. Wielen dicht bij elkaar laten de robot sneller draaien: vermenigvuldig of deel je door de afstand ertussen?"),
            Mistake("half", wrong=_S_HALF,
                    en="`{call}` gives {got}, and it should give {want}: your `omega` divides by half of `WIDTH`. The difference in speed is spread over the whole distance from one wheel to the other: which distance do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `omega` deelt door de helft van `WIDTH`. Het verschil in snelheid verdeelt zich over de hele afstand van het ene wiel tot het andere: door welke afstand deel je?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how fast the robot drives, and how fast it turns.",
                      "nl": "Vervang de twee keer `...`: hoe snel de robot rijdt, en hoe snel de robot draait."},
            "arguments": {"en": "The check calls `{call}`, with two speeds, and the `def` line of your function has another number of names between its parentheses. Can you keep `(left, right)`?",
                          "nl": "De check roept `{call}` aan, met twee snelheden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(left, right)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `v` the average of the two wheels, and `omega` the right wheel minus the left, divided by `WIDTH`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `v` het gemiddelde van de twee wielen, en `omega` het rechterwiel min het linker, gedeeld door `WIDTH`?"},
            "almost": {"en": "Right for left 0.1 and right 0.3. But `{call}` gives {got}, and it should give {want}. Does your function use the `left` and `right` it gets?",
                       "nl": "Goed voor links 0,1 en rechts 0,3. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `left` en `right` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two numbers. Does it still end with `return v, omega`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee getallen zijn. Eindigt je functie nog met `return v, omega`?"},
            "correct": {"en": "Right: at 0.1 and 0.3 m/s, the robot drives 0.2 m/s and turns 1 radian per second to the left, on a circle with a radius of 0.2 m. At 0.2 and 0.2, it turns 0 radians per second, and at −0.2 and 0.2, it drives 0 m/s: it turns on the spot.",
                        "nl": "Goed: op 0,1 en 0,3 m/s rijdt de robot 0,2 m/s en draait de robot 1 radiaal per seconde naar links, op een cirkel met een straal van 0,2 m. Op 0,2 en 0,2 draait de robot 0 radialen per seconde, en op −0,2 en 0,2 rijdt de robot 0 m/s: de robot draait op de plek."},
        },
    ),
    "step": FunctionBox(
        name="step",
        picture=step_picture,
        function="step",
        names={"WIDTH": WIDTH, "DT": DT},
        start=_T_START,
        solution=_T,
        show=_show,
        visible=T_CASES[:1],
        hidden=T_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-dt", wrong=_T_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}: your step moves the robot as far as it gets in a whole second. One step lasts `DT` seconds: what do you multiply each change by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stap verplaatst de robot zo ver als de robot in een hele seconde komt. Eén stap duurt `DT` seconden: waarmee vermenigvuldig je elke verandering?"),
            Mistake("heading-dt", wrong=_T_HEADING_DT,
                    en="`{call}` gives {got}, and it should give {want}: your `x` and `y` take a step of `DT`, and your `heading` turns as far as in a whole second. How far does the robot turn in `DT` seconds?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `x` en `y` zetten een stap van `DT`, en je `heading` draait zo ver als in een hele seconde. Hoe ver draait de robot in `DT` seconden?"),
            Mistake("sin-cos", wrong=_T_SIN_COS,
                    en="`{call}` gives {got}, and it should give {want}: your `x` and `y` swap the cosine and the sine. Facing up, at a heading of 90 degrees, which of `x` and `y` should change?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `x` en `y` verwisselen de cosinus en de sinus. Welke van `x` en `y` hoort te veranderen met de neus omhoog, bij een koers van 90 graden?"),
            Mistake("degrees", wrong=_T_DEGREES,
                    en="`{call}` gives {got}, and it should give {want}: your step turns `heading` from degrees into radians, and it is in radians already. What does `np.cos` get then?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stap zet `heading` om van graden in radialen, en `heading` staat al in radialen. Wat krijgt `np.cos` dan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: how far `x`, `y` and `heading` change in one step.",
                      "nl": "Vervang de drie keer `...`: hoe ver `x`, `y` en `heading` veranderen in één stap."},
            "arguments": {"en": "The check calls `{call}`, with a pose and two wheel speeds, and the `def` line of your function has another number of names between its parentheses. Can you keep `(pose, left, right)`?",
                          "nl": "De check roept `{call}` aan, met een pose en twee wielsnelheden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pose, left, right)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `x` change by `v * np.cos(heading) * DT`, `y` by the same with `np.sin`, and `heading` by `omega * DT`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Verandert `x` met `v * np.cos(heading) * DT`, `y` met hetzelfde met `np.sin`, en `heading` met `omega * DT`?"},
            "almost": {"en": "Right for the robot facing up. But `{call}` gives {got}, and it should give {want}. Does your function use the `pose`, `left` and `right` it gets?",
                       "nl": "Goed voor de robot met de neus omhoog. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `pose`, `left` en `right` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give three numbers. Does it still end with `return x, y, heading`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet drie getallen zijn. Eindigt je functie nog met `return x, y, heading`?"},
            "correct": {"en": "Right: facing up, the robot moves 0.02 m up in 0.1 s and turns 0.1 radians to the left. Sixty of your steps drive the circle of 0.2 m, as the picture shows.",
                        "nl": "Goed: met de neus omhoog gaat de robot in 0,1 s 0,02 m omhoog en draait de robot 0,1 radiaal naar links. Zestig van je stappen rijden de cirkel van 0,2 m, zoals het plaatje laat zien."},
        },
    ),
}

_RIGHT = dict(PATHS_SORT.solution)

CASES = [
    ("paths", {}, "empty", None),
    ("paths", _RIGHT, "correct", None),
    ("paths", {"dock": "line", "lane": "spot"}, "wrong", "unfinished"),
    ("paths", {**_RIGHT, "back": "spot"}, "wrong", "wrong:back"),
    ("paths", {**_RIGHT, "creep": "circle"}, "wrong", "wrong:creep"),
    ("paths", {**_RIGHT, "call": "circle"}, "wrong", "wrong:call"),
    ("paths", {**_RIGHT, "search": "line"}, "wrong", "wrong:search"),
    ("paths", {**_RIGHT, "cable": "spot"}, "wrong", "wrong:cable"),
    ("paths", {**_RIGHT, "wall": "line"}, "wrong", "wrong:wall"),
    ("speeds", _S_START, "empty", None),
    ("speeds", _S, "correct", None),
    ("speeds", _S_SUM, "wrong", "sum"),
    ("speeds", _S_SWAP, "wrong", "swap"),
    ("speeds", _S_NO_WIDTH, "wrong", "no-width"),
    ("speeds", _S_TIMES, "wrong", "times"),
    ("speeds", _S_HALF, "wrong", "half"),
    ("speeds", _s(omega="(right - left) / ..."), "wrong", "dots-left"),
    ("speeds", "def speeds(left, right):\n    return 0.5 * left + 0.5 * right, (right - left) * 5\n", "correct", None),
    ("speeds", "def speeds(left, right):\n    return 0.2, 1.0\n", "almost", None),
    ("step", _T_START, "empty", None),
    ("step", _T, "correct", None),
    ("step", _T_NO_DT, "wrong", "no-dt"),
    ("step", _T_HEADING_DT, "wrong", "heading-dt"),
    ("step", _T_SIN_COS, "wrong", "sin-cos"),
    ("step", _T_DEGREES, "wrong", "degrees"),
    ("step", _t(h="omega * ..."), "wrong", "dots-left"),
    ("step", "import math\n\n\ndef step(pose, left, right):\n    x, y, h = pose\n    v = (left + right) / 2\n"
             "    return x + v * math.cos(h) * DT, y + v * math.sin(h) * DT, h + (right - left) / WIDTH * DT\n",
     "correct", None),
    ("step", "def step(pose, left, right):\n    return 0.0, 0.02, 1.6707963267948966\n", "almost", None),
]
