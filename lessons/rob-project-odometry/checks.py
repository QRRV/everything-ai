# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-project-odometry: the first step of the project robot, in work/projects/robot/. The course
gives a simulated robot on two wheels, project/robot/sim.py, whose right wheel is 1% smaller than the program thinks
and whose wheels slip a little by chance. The learner writes the odometry (update), a loop that drives the robot along
a course and collects the estimated poses (drive), and a function that says how far an estimate is off (off). The
figure of one lap with the true path next to the estimate, the pictures of the learner's functions, and the report,
which drives the learner's robot one to five laps. The slip comes from a random generator with a fixed seed, so every
number here is the same on every run."""
import contextlib
import copy
import functools
import html
import io
import math
from pathlib import Path

import numpy as np

from everything_ai import chart, projects, yours
from everything_ai.check import FunctionBox, Mistake, run_code

LANGS = ("en", "nl")
LESSON = "rob-project-odometry"
projects.provide(LESSON)   # robot/sim.py, which the lesson gives, even when only the checks are loaded
projects.builds_on(("robot", "odometry", LESSON, "update"))   # drive imports the odometry of exercise 1

# --- the robot the course puts in the project, and the course's functions ----------------------------------------------

_SIM_TEXT = (Path(__file__).parent / "project" / "robot" / "sim.py").read_text(encoding="utf-8")
_SIM: dict = {"__name__": "course_robot_sim"}
exec(compile(_SIM_TEXT, "robot/sim.py", "exec"), _SIM)   # noqa: S102   the course's own file
new_robot, move = _SIM["new_robot"], _SIM["move"]
METERS_PER_TICK, WIDTH, DT, SMALLER, SLIP = (_SIM[k] for k in ("METERS_PER_TICK", "WIDTH", "DT", "SMALLER", "SLIP"))
LAP = _SIM["LAP"]
START = (0.0, 0.0, 0.0)
STEPS = sum(n for _, _, n in LAP)   # time steps in one lap: 1,600
LAP_METERS = 6                      # 2 + 1 + 2 + 1 meters straight ahead; the turns are on the spot
LAPS = (1, 2, 3, 4, 5)
CALIBRATED = 0.00099                # meters per tick of the right wheel, once it is measured: 1% less


def update(pose, left_ticks, right_ticks, right_per_tick=METERS_PER_TICK):
    """The pose (x, y, heading) after a reading of the encoders: the distance along the old heading, then the turn.
    right_per_tick is what a tick of the right wheel is worth: the course's lesson uses the same for both wheels."""
    x, y, heading = pose
    left = left_ticks * METERS_PER_TICK
    right = right_ticks * right_per_tick
    distance = (left + right) / 2
    turn = (right - left) / WIDTH
    return (float(x + distance * np.cos(heading)), float(y + distance * np.sin(heading)), float(heading + turn))


def drive_with(move_, update_, robot, commands) -> list:
    """Every pose of the odometry while `robot` drives `commands`, with these functions for moving and updating."""
    pose = START
    poses = [pose]
    for left_speed, right_speed, steps in commands:
        for _ in range(steps):
            left_ticks, right_ticks = move_(robot, left_speed, right_speed)
            pose = update_(pose, left_ticks, right_ticks)
            poses.append(pose)
    return poses


def drive(robot, commands) -> list:
    return drive_with(move, update, robot, commands)


def truth_with(sim: dict, commands, seed: int = 0) -> list:
    """Every true pose of a robot of `sim` with this seed while it drives `commands`."""
    robot = sim["new_robot"](seed)
    poses = [tuple(robot["pose"])]
    for left_speed, right_speed, steps in commands:
        for _ in range(steps):
            sim["move"](robot, left_speed, right_speed)
            poses.append(tuple(robot["pose"]))
    return poses


def off(estimate, truth):
    """How far an estimate is off: the meters between the two points, and how many degrees further to the left the
    estimate faces than the robot."""
    x, y, heading = estimate
    true_x, true_y, true_heading = truth
    meters = float(np.linalg.norm([x - true_x, y - true_y]))
    degrees = float((heading - true_heading) * 180 / np.pi)
    return (meters, degrees)


@functools.lru_cache(maxsize=None)
def five_laps(right_per_tick: float = METERS_PER_TICK) -> tuple:
    """Five laps of new_robot(0): the ticks of every step, the poses of the odometry and the true poses."""
    robot = new_robot(0)
    pose = START
    ticks, estimate, truth = [], [START], [robot["pose"]]
    for left_speed, right_speed, steps in LAP * 5:
        for _ in range(steps):
            left_ticks, right_ticks = move(robot, left_speed, right_speed)
            ticks.append((left_ticks, right_ticks))
            pose = update(pose, left_ticks, right_ticks, right_per_tick)
            estimate.append(pose)
            truth.append(robot["pose"])
    return tuple(ticks), tuple(estimate), tuple(truth)


def lap_end(laps: int, right_per_tick: float = METERS_PER_TICK) -> tuple:
    """The estimate and the truth at the end of `laps` laps."""
    _, estimate, truth = five_laps(right_per_tick)
    return estimate[STEPS * laps], truth[STEPS * laps]


def lap_off(laps: int, right_per_tick: float = METERS_PER_TICK) -> tuple:
    return off(*lap_end(laps, right_per_tick))


def example_lines() -> list:
    """What the worked example prints: the ticks of three steps straight ahead, then where the robot really is."""
    robot = new_robot()
    out = [str(move(robot, 0.5, 0.5)) for _ in range(3)]
    x, y, heading = robot["pose"]
    return out + [f"{round(x, 4)} {round(heading, 4)}"]


# --- words and drawing -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem"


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


def thousands(n: int, lang: str) -> str:
    """A whole number with thousands separators: 1,601; in Dutch none below 10000, so 1601, and 25.000 above."""
    if lang == "nl":
        return str(n) if abs(n) < 10_000 else f"{n:,}".replace(",", ".")
    return f"{n:,}"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, height: int) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _robot(p: chart.Panel, pose, role: str = "ink", size: float = 0.12) -> None:
    """A small robot on panel p: a dot where it is, and a short line in the direction it faces."""
    x, y, heading = pose
    p.line([x, x + size * math.cos(heading)], [y, y + size * math.sin(heading)], role, 2.6)
    p.points([x], [y], role, r=4.5)


def _thin(poses, most: int = 700) -> list:
    """At most `most` of the poses, evenly spread, the first and the last among them: enough for a smooth path."""
    poses = list(poses)
    if len(poses) <= most:
        return poses
    k = math.ceil(len(poses) / most)
    return poses[::k] + ([poses[-1]] if (len(poses) - 1) % k else [])


def _ticks_for(lo: float, hi: float) -> list:
    """Round numbers for an axis from lo to hi, at most six of them: steps of 1, 2 or 5 times a power of ten."""
    mag = 10 ** math.floor(math.log10(max(hi - lo, 1e-9) / 5))
    for step in (mag, 2 * mag, 5 * mag, 10 * mag):   # the last always gives at most six
        first, last = math.ceil(lo / step - 1e-9), math.floor(hi / step + 1e-9)
        if last - first + 1 <= 6:
            break
    return [round(k * step, 10) + 0.0 for k in range(first, last + 1)]


MOST_HEIGHT = 380   # px: a taller path is drawn with a wider x range instead


def _frame(paths) -> tuple:
    """x and y ranges that hold every point of the paths, with a margin, one meter as long along y as along x, and
    the panel's height in px."""
    xs = [a[0] for path in paths for a in path]
    ys = [a[1] for path in paths for a in path]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    span = max(x1 - x0, y1 - y0, 1.0)
    pad = 0.12 * span
    x0, x1, y0, y1 = x0 - pad, x1 + pad, y0 - pad, y1 + pad
    if (x1 - x0) < 1.0:
        mid = (x0 + x1) / 2
        x0, x1 = mid - 0.5, mid + 0.5
    height = round(258 * (y1 - y0) / (x1 - x0)) + 80
    if height > MOST_HEIGHT:   # a tall path: widen x so the panel stays at most MOST_HEIGHT px
        wide = 258 * (y1 - y0) / (MOST_HEIGHT - 80)
        mid = (x0 + x1) / 2
        x0, x1 = mid - wide / 2, mid + wide / 2
        height = MOST_HEIGHT
    if height < 180:            # a flat path: make y taller
        tall = (180 - 80) * (x1 - x0) / 258
        mid = (y0 + y1) / 2
        y0, y1 = mid - tall / 2, mid + tall / 2
        height = 180
    return (x0, x1), (y0, y1), height


def _xy(path) -> tuple:
    return [a[0] for a in path], [a[1] for a in path]


# --- the figure of the idea --------------------------------------------------------------------------------------------

_IDEA_X, _IDEA_Y = (-0.4, 2.5), (-0.45, 1.55)

IDEA_TEXT = {
    "en": {"title": "One lap, right wheel 1% smaller", "x": "x (m)", "y": "y (m)", "estimate": "odometry",
           "truth": "true path", "start": "start", "off": "{m} m",
           "alt": "The lap of the simulated robot, seen from above: 2 meters along x, a quarter turn to the left, 1 meter "
                  "along y, a quarter turn, and back. The odometry, dashed, draws a neat rectangle and ends at the start. "
                  "The true path curves a little to the right on every straight and ends at (−0.12, 0.38); a purple "
                  "line of 0.4 meters joins the two ends."},
    "nl": {"title": "Eén rondje, rechterwiel 1% kleiner", "x": "x (m)", "y": "y (m)", "estimate": "odometry",
           "truth": "echte pad", "start": "start", "off": "{m} m",
           "alt": "Het rondje van de gesimuleerde robot, van bovenaf gezien: 2 meter langs x, een kwartslag naar links, "
                  "1 meter langs y, een kwartslag, en terug. De gestreepte odometry tekent een keurige rechthoek en "
                  "eindigt bij de start. Het echte pad buigt op elk recht stuk een beetje naar rechts af en eindigt op "
                  "(−0,12; 0,38); een paarse lijn van 0,4 meter verbindt de twee eindpunten."},
}


def idea_html(lang: str) -> str:
    """One lap of new_robot(0): the estimate of the course's odometry, dashed, and the true path, with the error
    between their ends in purple."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    _, estimate, truth = five_laps()
    est, real = _thin(estimate[:STEPS + 1]), _thin(truth[:STEPS + 1])
    end_e, end_t = estimate[STEPS], truth[STEPS]
    p = chart.Panel(_IDEA_X, _IDEA_Y, title=w["title"], xticks=[0, 1, 2], yticks=[0, 1], xlabel=w["x"], ylabel=w["y"])
    p.line(*_xy(est), "ink-3", 1.8, dashed=True)
    p.line(*_xy(real), "ink", 2.0)
    p.line([end_e[0], end_t[0]], [end_e[1], end_t[1]], "loss", 2.6)
    _robot(p, end_e, "ink-3")
    _robot(p, end_t)
    p.text(1.0, 0.13, w["estimate"], "ink-3", halo=True)
    p.text(1.15, 1.38, w["truth"], "ink", halo=True)
    p.text(0.08, -0.25, w["start"], "ink-3")
    p.text(-0.25, 0.2, w["off"].format(m=num(math.dist(end_e[:2], end_t[:2]), lang, 1)), "loss", halo=True)
    height = round(258 * (_IDEA_Y[1] - _IDEA_Y[0]) / (_IDEA_X[1] - _IDEA_X[0])) + 80
    return _svg([p], w["alt"], lang, height)


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together
REPORT_SECONDS = 6    # what the learner's drive gets for five laps in the report
MOST_POSES = 25_000   # a drive of the report may give at most this many poses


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


FARTHEST = 1e9   # a number further from 0 than this cannot be drawn: it counts as no number


def _number(v):
    """v as a float within FARTHEST of 0, or None; True and False are not numbers here."""
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        out = float(v)
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) and abs(out) <= FARTHEST else None


def _numbers(v, n: int):
    """v as n finite floats, or None."""
    if not isinstance(v, (tuple, list)) or len(v) != n:
        return None
    out = [_number(x) for x in v]
    return None if any(x is None for x in out) else tuple(out)


def _poses(v, most: int = MOST_POSES):
    """v as a list of poses of three finite floats, or None."""
    if not isinstance(v, (list, tuple)) or not v or len(v) > most:
        return None
    out = [_numbers(a, 3) for a in v]
    return None if any(a is None for a in out) else out


def _close(a, b) -> bool:
    return all(math.isclose(x, y, rel_tol=1e-6, abs_tol=1e-6) for x, y in zip(a, b))


def _same_path(a, b) -> bool:
    return len(a) == len(b) and all(_close(p, q) for p, q in zip(a, b))


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "update": {
            "title": "Your odometry on one lap",
            "head": "The ticks of one lap of the robot, 1,600 readings, through your `update`. Blue: your poses; "
                    "dashed: the course's.",
            "same": "Right: your odometry follows the ticks of the whole lap and ends at {end}, back where it thinks "
                    "the robot started.",
            "other": "Your poses differ most from the course's at pose {i}: yours is at {end}, and the course's at "
                     "{want}.",
            "none": "Your `update` stops with an error, takes too long or gives something other than three numbers: "
                    "there is nothing to draw yet."},
        "drive": {
            "title": "Your drive, one lap",
            "head": "Your `drive` with `new_robot(0)` along `LAP`. Blue: your odometry; thin line: where the robot "
                    "really went; purple: how far apart the ends are.",
            "same": "Right: your odometry ends at {end}, back at the start by its own count, and the robot itself "
                    "stopped at {real}, {m} m away.",
            "count": "Your list has {got} poses, and the course's has {want}: the start and one for every time step.",
            "other": "Your odometry differs most from the course's at pose {i}: yours is at {end}, and the course's at "
                     "{want}.",
            "none": "Your `drive` stops with an error, takes too long or gives something other than a list of poses: "
                    "there is nothing to draw yet."},
        "off": {
            "title": "Your off after one to five laps",
            "head": "Your `off` on the estimate and the truth at the end of 1, 2, 3, 4 and 5 laps. Purple: your "
                    "meters; dashed: the course's.",
            "same": "Right: {m1} m and {d1}° after one lap, {m5} m and {d5}° after five. The error grows with every "
                    "lap.",
            "other": "Your `off` gives {m1} m and {d1}° for one lap, and the course's {w1} m and {wd1}°.",
            "high": "Part of your line lies outside the picture.",
            "laps": "laps", "meters": "off (m)",
            "none": "Your `off` stops with an error, takes too long or gives something other than two numbers: there "
                    "is nothing to draw yet."},
    },
    "nl": {
        "update": {
            "title": "Je odometry op één rondje",
            "head": "De ticks van één rondje van de robot, 1600 metingen, door je `update`. Blauw: je poses; "
                    "gestreept: de poses van de course.",
            "same": "Goed: je odometry volgt de ticks van het hele rondje en eindigt op {end}, terug bij de plek "
                    "waar de robot volgens je odometry begon.",
            "other": "Je poses wijken het meest af van de poses van de course bij pose {i}: je pose staat op {end}, en "
                     "de pose van de course op {want}.",
            "none": "Je `update` stopt met een fout, duurt te lang of geeft iets anders dan drie getallen: er valt "
                    "nog niets te tekenen."},
        "drive": {
            "title": "Je rit, één rondje",
            "head": "Je `drive` met `new_robot(0)` langs `LAP`. Blauw: je odometry; dunne lijn: waar de robot echt "
                    "reed; paars: hoe ver de eindpunten uit elkaar liggen.",
            "same": "Goed: je odometry eindigt op {end}, terug bij de start volgens de eigen telling, en de robot "
                    "zelf stopte op {real}, {m} m verderop.",
            "count": "Je lijst heeft {got} poses, en de lijst van de course {want}: de start en één voor elke "
                     "tijdstap.",
            "other": "Je odometry wijkt het meest af van de odometry van de course bij pose {i}: je pose staat op "
                     "{end}, en de pose van de course op {want}.",
            "none": "Je `drive` stopt met een fout, duurt te lang of geeft iets anders dan een lijst poses: er valt "
                    "nog niets te tekenen."},
        "off": {
            "title": "Je off na één tot vijf rondjes",
            "head": "Je `off` op de schatting en de echte plek aan het eind van 1, 2, 3, 4 en 5 rondjes. Paars: je "
                    "meters; gestreept: de meters van de course.",
            "same": "Goed: {m1} m en {d1}° na één rondje, {m5} m en {d5}° na vijf. De fout groeit met elk rondje.",
            "other": "Je `off` geeft {m1} m en {d1}° voor één rondje, en de off van de course {w1} m en {wd1}°.",
            "high": "Een deel van je lijn valt buiten het plaatje.",
            "laps": "rondjes", "meters": "ernaast (m)",
            "none": "Je `off` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt nog "
                    "niets te tekenen."},
    },
}


def _differ(w: dict, got: list, course, lang: str) -> str:
    """Where two paths of the same length lie furthest apart: the number of that pose, and both poses there."""
    i = max(range(len(got)), key=lambda k: math.dist(got[k][:2], course[k][:2]))
    return w["other"].format(i=thousands(i, lang), end=pair(*got[i][:2], lang), want=pair(*course[i][:2], lang))


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def update_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["update"]
    fn = _fn(seen)
    ticks, estimate, _ = five_laps()

    def run():
        poses = [START]
        for left_ticks, right_ticks in ticks[:STEPS]:
            nxt = _numbers(fn(poses[-1], left_ticks, right_ticks), 3)
            if nxt is None:
                return None
            poses.append(nxt)
        return poses

    got = None if fn is None else _call(run)
    if got is None or got is _STOPPED or got is _SLOW:
        return _none(w)
    course = estimate[:STEPS + 1]
    say = w["same"].format(end=pair(*got[-1][:2], lang)) if _same_path(got, course) else _differ(w, got, course, lang)
    (x0, x1), (y0, y1), height = _frame([got, course])
    p = chart.Panel((x0, x1), (y0, y1), xticks=_ticks_for(x0, x1), yticks=_ticks_for(y0, y1), xlabel="x (m)",
                    ylabel="y (m)")
    p.line(*_xy(_thin(course)), "ink-3", 1.6, dashed=True)
    p.line(*_xy(_thin(got)), "pred", 2.4)
    _robot(p, got[-1], "pred")
    body = _note(w["head"]) + _svg([p], w["title"], lang, height) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def drive_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["drive"]
    fn = _fn(seen)
    _, estimate, truth = five_laps()
    got = None if fn is None else _call(lambda: _poses(fn(new_robot(0), copy.deepcopy(LAP))))
    if got is None or got is _STOPPED or got is _SLOW:
        return _none(w)
    course, real = estimate[:STEPS + 1], truth[:STEPS + 1]
    if _same_path(got, course):
        say = w["same"].format(end=pair(*got[-1][:2], lang), real=pair(*real[-1][:2], lang),
                               m=num(math.dist(got[-1][:2], real[-1][:2]), lang, 1))
    elif len(got) != len(course):
        say = w["count"].format(got=thousands(len(got), lang), want=thousands(len(course), lang))
    else:
        say = _differ(w, got, course, lang)
    (x0, x1), (y0, y1), height = _frame([got, real])
    p = chart.Panel((x0, x1), (y0, y1), xticks=_ticks_for(x0, x1), yticks=_ticks_for(y0, y1), xlabel="x (m)",
                    ylabel="y (m)")
    p.line(*_xy(_thin(real)), "ink", 1.8)
    p.line(*_xy(_thin(got)), "pred", 2.4)
    p.line([got[-1][0], real[-1][0]], [got[-1][1], real[-1][1]], "loss", 2.6)
    _robot(p, real[-1])
    _robot(p, got[-1], "pred")
    body = _note(w["head"]) + _svg([p], w["title"], lang, height) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def off_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["off"]
    fn = _fn(seen)
    ends = [lap_end(k) for k in LAPS]
    got = None if fn is None else _call(lambda: [_numbers(fn(e, t), 2) for e, t in ends])
    if not isinstance(got, list) or any(g is None for g in got):
        return _none(w)
    course = [off(e, t) for e, t in ends]
    mine = [g[0] for g in got]
    if all(_close(g, c) for g, c in zip(got, course)):
        say = w["same"].format(m1=num(got[0][0], lang), d1=num(got[0][1], lang, 1), m5=num(got[4][0], lang),
                               d5=num(got[4][1], lang, 1))
    else:
        say = w["other"].format(m1=num(got[0][0], lang), d1=num(got[0][1], lang, 1), w1=num(course[0][0], lang),
                                wd1=num(course[0][1], lang, 1))
    top = 2.0
    if max(mine) > top or min(mine) < 0:
        say += " " + w["high"]
    p = chart.Panel((0.5, 5.5), (0, top), xticks=list(LAPS), yticks=[0, 0.5, 1, 1.5, 2], xlabel=w["laps"],
                    ylabel=w["meters"])
    p.line(list(LAPS), [c[0] for c in course], "ink-3", 1.6, dashed=True)
    shown = [(k, m) for k, m in zip(LAPS, mine) if 0 <= m <= top]
    p.line(list(LAPS), [min(max(m, -0.05), top + 0.05) for m in mine], "loss", 2.4)
    if shown:
        p.points([k for k, _ in shown], [m for _, m in shown], "loss", r=4)
    body = _note(w["head"]) + _svg([p], w["title"], lang, 230) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- what your project can do now --------------------------------------------------------------------------------------

LAP_CHOICES = {"en": {"1 lap": 1, "2 laps": 2, "3 laps": 3, "4 laps": 4, "5 laps": 5},
               "nl": {"1 rondje": 1, "2 rondjes": 2, "3 rondjes": 3, "4 rondjes": 4, "5 rondjes": 5}}
LAP_START = {"en": "1 lap", "nl": "1 rondje"}


def _commands_ok(v) -> bool:
    """A course the report can drive: a list of (left speed, right speed, steps), at most 5,000 steps a lap."""
    try:
        return (isinstance(v, (list, tuple)) and len(v) > 0
                and all(len(c) == 3 and _number(c[0]) is not None and _number(c[1]) is not None
                        and isinstance(c[2], int) and not isinstance(c[2], bool) and c[2] >= 0 for c in v)
                and 0 < sum(c[2] for c in v) <= 5_000)
    except TypeError:
        return False


def project_parts() -> dict:
    """The robot of robot/sim.py, the drive of robot/drive.py and the off of robot/measure.py when they are there and
    work, else the course's: a dict with which of drive and off are yours, and the files the course cannot use."""
    out = {"sim": _SIM, "drive": None, "off": off, "yours": [], "broken": []}
    if (projects.folder() / "robot" / "sim.py").exists():
        got = run_code("from robot import sim")
        mod = got.names.get("sim")
        names = vars(mod) if got.error is None and mod is not None else {}
        if callable(names.get("new_robot")) and callable(names.get("move")) and _commands_ok(names.get("LAP")):
            out["sim"] = names
        else:
            out["broken"].append("work/projects/robot/sim.py")
    for module, name in (("drive", "drive"), ("measure", "off")):
        if not (projects.folder() / "robot" / f"{module}.py").exists():
            continue
        got = run_code(f"from robot.{module} import {name}")
        fn = got.names.get(name)
        if got.error is None and callable(fn):
            out[name] = fn
            out["yours"].append(name)
        else:
            out["broken"].append(f"work/projects/robot/{module}.py")
    return out


REPORT_TEXT = {
    "en": {"title": "Your robot drives",
           "alt": "Your robot's lap seen from above: in blue the path your odometry estimates, a thin line where the "
                  "robot really went, and a purple line between the two ends.",
           "said": "After {laps}, {meters} m of driving: your odometry ends at {end}, and the robot at {real}. "
                   "`off` says {m} m and {d}°.",
           "laps": {1: "1 lap", 2: "2 laps", 3: "3 laps", 4: "4 laps", 5: "5 laps"},
           "both": "Your `drive` from `work/projects/robot/drive.py`, with your `off` from "
                   "`work/projects/robot/measure.py`.",
           "drive": "Your `drive` from `work/projects/robot/drive.py`, with the course's off: your `off` is not in "
                    "your project yet.",
           "off": "The course's drive, since your `drive` is not in your project yet, with your `off` from "
                  "`work/projects/robot/measure.py`.",
           "none": "The course's drive and the course's off: your `drive` and your `off` are not in your project yet.",
           "broken": "The course cannot use {files}, so it uses its own version instead. What does the check of that "
                     "exercise say?",
           "stopped": "Your `drive` stopped with an error, took too long or gave no list of poses, so this path comes "
                      "from the course's drive.",
           "off_stopped": "Your `off` stopped with an error or gave no two numbers, so these numbers come from the "
                          "course's off.",
           "x": "x (m)", "y": "y (m)"},
    "nl": {"title": "Je robot rijdt",
           "alt": "Het rondje van je robot van bovenaf: in blauw het pad volgens je odometry, een dunne lijn waar de "
                  "robot echt reed, en een paarse lijn tussen de twee eindpunten.",
           "said": "Na {laps}, {meters} m rijden: je odometry eindigt op {end}, en de robot op {real}. `off` zegt "
                   "{m} m en {d}°.",
           "laps": {1: "1 rondje", 2: "2 rondjes", 3: "3 rondjes", 4: "4 rondjes", 5: "5 rondjes"},
           "both": "Je `drive` uit `work/projects/robot/drive.py`, met je `off` uit `work/projects/robot/measure.py`.",
           "drive": "Je `drive` uit `work/projects/robot/drive.py`, met de off van de course: je `off` staat nog niet "
                    "in je project.",
           "off": "De drive van de course, want je `drive` staat nog niet in je project, met je `off` uit "
                  "`work/projects/robot/measure.py`.",
           "none": "De drive en de off van de course: je `drive` en je `off` staan nog niet in je project.",
           "broken": "De course kan {files} niet gebruiken, en gebruikt in plaats daarvan de eigen versie. Wat zegt "
                     "de check van deze oefening?",
           "stopped": "Je `drive` stopte met een fout, duurde te lang of gaf geen lijst poses, en dit pad komt van de "
                      "drive van de course.",
           "off_stopped": "Je `off` stopte met een fout of gaf geen twee getallen, en deze getallen komen van de off "
                          "van de course.",
           "x": "x (m)", "y": "y (m)"},
}


def report(lang: str, laps=1) -> str:
    """The project's robot driven `laps` times along its lap by the project's drive, the true path next to the
    estimate, and how far off the end is by the project's off."""
    lang = _lang(lang)
    w = REPORT_TEXT[lang]
    laps = laps if laps in LAPS else 1
    parts = project_parts()
    sim = parts["sim"]
    commands = list(sim["LAP"]) * laps
    real = _call(lambda: truth_with(sim, commands), REPORT_SECONDS)
    if not isinstance(real, list):   # the project's robot stopped: the course's robot instead
        sim = _SIM
        commands = list(LAP) * laps
        real = truth_with(sim, commands)
        if "work/projects/robot/sim.py" not in parts["broken"]:
            parts["broken"].append("work/projects/robot/sim.py")
    stopped = False
    got = None
    if parts["drive"] is not None:
        got = _call(lambda: _poses(parts["drive"](sim["new_robot"](0), copy.deepcopy(commands))), REPORT_SECONDS)
        if not isinstance(got, list):
            stopped, got = True, None
    if got is None:
        got = drive_with(sim["move"], update, sim["new_robot"](0), commands)
    numbers = _call(lambda: _numbers(parts["off"](tuple(got[-1]), tuple(real[-1])), 2))
    off_stopped = not isinstance(numbers, tuple)
    if off_stopped:
        numbers = off(got[-1], real[-1])
    (x0, x1), (y0, y1), height = _frame([got, real])
    p = chart.Panel((x0, x1), (y0, y1), xticks=_ticks_for(x0, x1), yticks=_ticks_for(y0, y1), xlabel=w["x"],
                    ylabel=w["y"])
    p.line(*_xy(_thin(real)), "ink", 1.8)
    p.line(*_xy(_thin(got)), "pred", 2.4)
    p.line([got[-1][0], real[-1][0]], [got[-1][1], real[-1][1]], "loss", 2.6)
    _robot(p, real[-1])
    _robot(p, got[-1], "pred")
    step = _number(sim.get("DT")) or DT
    meters = sum(abs(float(left) + float(right)) / 2 * step * n for left, right, n in commands)   # turns: 0
    said = w["said"].format(laps=w["laps"][laps], meters=num(meters, lang), end=pair(*got[-1][:2], lang),
                            real=pair(*real[-1][:2], lang), m=num(numbers[0], lang), d=num(numbers[1], lang, 1))
    body = _svg([p], w["alt"], lang, height) + _note(said)
    which = {("drive", "off"): "both", ("drive",): "drive", ("off",): "off", (): "none"}[
        tuple(m for m in ("drive", "off") if m in parts["yours"])]
    body += _note(w[which])
    if parts["broken"]:
        body += _note(w["broken"].format(files=", ".join(f"`{f}`" for f in parts["broken"])), _LOSS_UI)
    if stopped:
        body += _note(w["stopped"], _LOSS_UI)
    if off_stopped:
        body += _note(w["off_stopped"], _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "calibrate" is the choice question at the end.
REQUIRED = ["update", "drive", "off", "calibrate"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


def _short(v: float) -> str:
    out = f"{round(float(v), 4) + 0.0:g}"
    return "0" if out == "-0" else out


def _numeric(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_))


def _flat(v) -> bool:
    return isinstance(v, (tuple, list)) and len(v) <= 6 and all(_numeric(x) for x in v)


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to four decimals: a pose as (0.11, 0, 0.1), and a list of
    poses as [(0, 0, 0), (0.005, 0, 0)], with a long list cut in the middle."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(bool(v)) if v is not None else "None"
    if _numeric(v):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if _flat(v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(float(x)) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, list) and all(_flat(x) for x in v):
        shown = [_show(x) for x in v]
        if len(v) > 6:
            shown = shown[:3] + ["…"] + shown[-1:]
        return f"[{', '.join(shown)}]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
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

_NO_SIM = Mistake(
    "no-sim", error=lambda e: isinstance(e, ImportError) or (   # a robot/sim.py that Python cannot read
        isinstance(e, SyntaxError) and str(getattr(e, "filename", "") or "").endswith("sim.py")),
    en="Python cannot import a module of your project. The first lines import `sim`, the robot the course put in your project, with `from robot import`; are those lines still the same as at the start of the box? Then the file `work/projects/robot/sim.py` is gone or changed. The course puts the file back when you open the lesson again while it is gone; can you delete a changed one and open the lesson again?",
    nl="Python kan een module van je project niet importeren. De eerste regels importeren `sim`, de robot van de course in je project, met `from robot import`; staan deze regels er nog zoals aan het begin van het vak? Dan is het bestand `work/projects/robot/sim.py` weg of veranderd. De course zet het bestand terug als je de les opnieuw opent terwijl het bestand weg is; kun je een veranderd bestand verwijderen en de les opnieuw openen?")

# exercise 1: update, from the origin first, then a robot facing along y, a turn to the right, a turn on the spot and a
# robot facing almost backward
U_CASES = [((0.0, 0.0, 0.0), 100, 120),
           ((1.0, 2.0, 1.5708), 50, 50),
           ((0.5, -0.3, 1.0), 120, 80),
           ((0.0, 0.0, 0.0), -30, 30),
           ((2.0, 1.0, 3.0), 200, 180)]
_U_START = ("import numpy as np\n\n"
            "from robot import sim\n\n\n"
            "def update(pose, left_ticks, right_ticks):\n"
            "    # pose: (x, y, heading); the ticks of both wheels since the last reading\n"
            "    x, y, heading = pose\n"
            "    left = left_ticks * sim.METERS_PER_TICK\n"
            "    right = right_ticks * sim.METERS_PER_TICK\n"
            "    distance = (left + right) / 2\n"
            "    turn = (right - left) / sim.WIDTH\n"
            "    x = ...\n"
            "    y = ...\n"
            "    return (x, y, heading + turn)\n")


def _u(x: str = "x + distance * np.cos(heading)", y: str = "y + distance * np.sin(heading)") -> str:
    return _U_START.replace("x = ...", f"x = {x}").replace("y = ...", f"y = {y}")


_U = _u()
_U_NEW = _u("x + distance * np.cos(heading + turn)", "y + distance * np.sin(heading + turn)")
_U_MIDDLE = _u("x + distance * np.cos(heading + turn / 2)", "y + distance * np.sin(heading + turn / 2)")
_U_SWAP = _u("x + distance * np.sin(heading)", "y + distance * np.cos(heading)")
_U_FROM_ZERO = _u("distance * np.cos(heading)", "distance * np.sin(heading)")

# exercise 2: drive, three steps straight ahead first, then a turn on the spot, a curve to the left, a curve to the
# right, a course without commands and the whole lap
D_CASES = [(_Val("new_robot(0)", new_robot(0)), [(0.5, 0.5, 3)]),
           (_Val("new_robot(0)", new_robot(0)), [(0.5, 0.5, 3), (-0.157, 0.157, 4)]),
           (_Val("new_robot(1)", new_robot(1)), [(0.3, 0.6, 20)]),
           (_Val("new_robot(2)", new_robot(2)), [(0.6, 0.3, 20)]),
           (_Val("new_robot(0)", new_robot(0)), []),
           (_Val("new_robot(0)", new_robot(0)), _Val("LAP", LAP))]
_D_START = ("from robot import odometry, sim\n\n\n"
            "def drive(robot, commands):\n"
            "    # commands: a (left_speed, right_speed, steps) tuple for every part of the course\n"
            "    pose = (0.0, 0.0, 0.0)\n"
            "    poses = [pose]\n"
            "    for left_speed, right_speed, steps in commands:\n"
            "        for _ in range(steps):\n"
            "            left_ticks, right_ticks = ...\n"
            "            pose = ...\n"
            "            poses.append(pose)\n"
            "    return poses\n")


def _d(ticks: str = "sim.move(robot, left_speed, right_speed)",
       pose: str = "odometry.update(pose, left_ticks, right_ticks)") -> str:
    return _D_START.replace("left_ticks, right_ticks = ...", f"left_ticks, right_ticks = {ticks}").replace(
        "pose = ...", f"pose = {pose}")


_D = _d()
_D_RESTART = _d(pose="odometry.update((0.0, 0.0, 0.0), left_ticks, right_ticks)")
_D_SWAP = _d(pose="odometry.update(pose, right_ticks, left_ticks)")
_D_SPEEDS = _d(pose="odometry.update(pose, left_speed, right_speed)")

# exercise 3: off, a pair of poses first, then the end of one lap, two equal poses, the end of the first straight, a
# 3-4-5 triangle with the estimate turned less, and two points that face the same way
O_CASES = [((1.0, 2.0, 0.5), (1.3, 2.4, 0.3)),
           ((-0.002, 0.003, 6.28), (-0.123, 0.385, 5.908)),
           ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
           ((2.0, 0.0, 0.0), (1.985, -0.124, -0.116)),
           ((0.0, 0.0, 1.0), (3.0, 4.0, 1.5)),
           ((-1.0, -1.0, 0.0), (2.0, 3.0, 0.0))]
_O_START = ("import numpy as np\n\n\n"
            "def off(estimate, truth):\n"
            "    # estimate and truth: two poses (x, y, heading)\n"
            "    x, y, heading = estimate\n"
            "    true_x, true_y, true_heading = truth\n"
            "    meters = ...\n"
            "    degrees = ...\n"
            "    return (meters, degrees)\n")


def _o(meters: str = "np.linalg.norm([x - true_x, y - true_y])",
       degrees: str = "(heading - true_heading) * 180 / np.pi") -> str:
    return _O_START.replace("meters = ...", f"meters = {meters}").replace("degrees = ...", f"degrees = {degrees}")


_O = _o()
_O_SQUARES = _o(meters="(x - true_x) ** 2 + (y - true_y) ** 2")
_O_X_ONLY = _o(meters="x - true_x")
_O_RADIANS = _o(degrees="heading - true_heading")
_O_FLIP = _o(degrees="(true_heading - heading) * 180 / np.pi")


def _name_error(e) -> bool:
    return isinstance(e, NameError) and any(f"'{n}'" in str(e) for n in ("move", "update", "METERS_PER_TICK", "WIDTH"))


_KEPT = {"en": "Your `{name}` is right. You changed `{{saved}}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
         "nl": "Je `{name}` klopt. Je hebt `{{saved}}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."}


def _kept(name: str) -> dict:
    return {lang: text_.format(name=name) for lang, text_ in _KEPT.items()}


EXERCISES = {
    "update": FunctionBox(
        name="update",
        picture=update_picture,
        function="update",
        names={},
        start=_U_START,
        solution=_U,
        show=_show,
        visible=U_CASES[:1],
        hidden=U_CASES[1:],
        first=[_DOTS],
        save_as=("robot", "odometry"),
        mistakes=[
            Mistake("new-heading", wrong=_U_NEW,
                    en="`{call}` gives {got}, and it should give {want}: your step goes along the new heading, `heading + turn`. Your odometry moves the robot along the heading it had when the reading began, and turns it afterward. Which angle goes into `np.cos` and `np.sin`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stap gaat langs de nieuwe koers, `heading + turn`. Je odometry verplaatst de robot langs de koers aan het begin van de meting, en draait de robot pas daarna. Welke hoek hoort in `np.cos` en `np.sin`?"),
            Mistake("middle", wrong=_U_MIDDLE,
                    en="`{call}` gives {got}, and it should give {want}: your step goes along the heading halfway through the turn. On a curve that is a little more exact, a good thought; your project uses the heading at the start of the reading, as the odometry of the course does. Which angle goes into `np.cos` and `np.sin` then?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stap gaat langs de koers halverwege de draai. In een bocht is dat iets beter, een goede gedachte; je project gebruikt de koers aan het begin van de meting, net als de odometry van de course. Welke hoek hoort dan in `np.cos` en `np.sin`?"),
            Mistake("swap", wrong=_U_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: a robot that faces along the x axis, with heading 0, moves along y in your code. Which of `np.cos` and `np.sin` belongs to `x`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een robot met koers 0, in de richting van de x-as, beweegt in je code langs y. Welke van `np.cos` en `np.sin` hoort bij `x`?"),
            Mistake("from-zero", wrong=_U_FROM_ZERO, state="almost",
                    en="Almost: right for a robot that starts at (0, 0). But `{call}` gives {got}, and it should give {want}: your robot jumps back to near the origin. Does the new `x` start from the old `x`?",
                    nl="Bijna: goed voor een robot met start in (0, 0). Maar `{call}` geeft {got}, en het moet {want} zijn: je robot springt terug naar de buurt van de oorsprong. Begint de nieuwe `x` bij de oude `x`?"),
            Mistake("no-module", error=_name_error,
                    en="Python does not know `METERS_PER_TICK` or `WIDTH` by themselves here: the first lines import the module `sim`, so the numbers are `sim.METERS_PER_TICK` and `sim.WIDTH`. Is that how your code writes them?",
                    nl="Python kent `METERS_PER_TICK` en `WIDTH` hier niet los: de eerste regels importeren de module `sim`, en de getallen heten `sim.METERS_PER_TICK` en `sim.WIDTH`. Schrijft je code de getallen zo?"),
            _NO_SIM,
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `x` grow by `distance` times the cosine of `heading`, and `y` by `distance` times its sine?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `x` met `distance` keer de cosinus van `heading`, en `y` met `distance` keer de sinus?"},
            "almost": {"en": "Right for the reading the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function work for any pose?",
                       "nl": "Goed voor de meting van het begin. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke pose?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a pose. Does it still end with `return (x, y, heading + turn)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een pose zijn. Eindigt je functie nog met `return (x, y, heading + turn)`?"},
            "empty": {"en": "Replace the two `...` with the new `x` and the new `y`: the old value plus `distance` along the `heading`.",
                      "nl": "Vervang de twee `...` door de nieuwe `x` en de nieuwe `y`: de oude waarde plus `distance` langs de `heading`."},
            "correct": {"en": "Right in all {n} cases. Your `update` is now in your project, as `{saved}`. In the picture: where does your odometry think the lap ends?",
                        "nl": "Goed in alle {n} gevallen. Je `update` staat nu in je project, als `{saved}`. In de afbeelding: waar eindigt het rondje volgens je odometry?"},
            "kept": _kept("update"),
        },
    ),
    "drive": FunctionBox(
        name="drive",
        picture=drive_picture,
        function="drive",
        names={},
        start=_D_START,
        solution=_D,
        show=_show,
        visible=D_CASES[:1],
        hidden=D_CASES[1:],
        first=[_DOTS],
        save_as=("robot", "drive"),
        mistakes=[
            Mistake("restart", wrong=_D_RESTART,
                    en="`{call}` gives {got}, and it should give {want}: every pose of yours lies one step from the start. Does `odometry.update` get the last pose, or `(0.0, 0.0, 0.0)` again?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke pose van je ligt één stap van de start. Krijgt `odometry.update` de laatste pose, of weer `(0.0, 0.0, 0.0)`?"),
            Mistake("speeds", wrong=_D_SPEEDS,
                    en="`{call}` gives {got}, and it should give {want}: your poses barely move. `odometry.update` takes the ticks of the step, and `left_speed` and `right_speed` are meters per second. Which two names hold what `sim.move` gave back?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je poses komen nauwelijks vooruit. `odometry.update` neemt de ticks van de stap, en `left_speed` en `right_speed` zijn meters per seconde. Welke twee namen bevatten wat `sim.move` teruggaf?"),
            Mistake("swap", wrong=_D_SWAP, state="almost",
                    en="Almost: right for a robot that drives straight ahead. But `{call}` gives {got}, and it should give {want}: your robot turns to the right where the course's turns to the left. Are the left and the right in the same order in `sim.move` and in `odometry.update`?",
                    nl="Bijna: goed voor een rit rechtdoor. Maar `{call}` geeft {got}, en het moet {want} zijn: je robot draait naar rechts waar de robot van de course naar links draait. Staan links en rechts in dezelfde volgorde in `sim.move` en in `odometry.update`?"),
            Mistake("no-module", error=_name_error,
                    en="Python does not know `move` or `update` by themselves here: the first line imports the modules `odometry` and `sim`, so the functions are `odometry.update` and `sim.move`. Is that how your code calls them?",
                    nl="Python kent `move` en `update` hier niet los: de eerste regel importeert de modules `odometry` en `sim`, en de functies heten `odometry.update` en `sim.move`. Roept je code de functies zo aan?"),
            _NO_SIM,
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every time step take the ticks from `sim.move(robot, left_speed, right_speed)` and give them to `odometry.update` with the last pose?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt elke tijdstap de ticks uit `sim.move(robot, left_speed, right_speed)`, en geeft elke tijdstap de ticks met de laatste pose aan `odometry.update`?"},
            "almost": {"en": "Right for the drive the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function work for any course?",
                       "nl": "Goed voor de rit van het begin. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk parcours?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of poses. Does it still end with `return poses`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst poses zijn. Eindigt je functie nog met `return poses`?"},
            "empty": {"en": "Replace the two `...`: the ticks that `sim.move` gives for this step, and the next pose from `odometry.update`.",
                      "nl": "Vervang de twee `...`: de ticks van `sim.move` voor deze stap, en de volgende pose uit `odometry.update`."},
            "correct": {"en": "Right in all {n} cases. Your `drive` is now in your project, as `{saved}`. In the picture: how far is the robot from where its odometry says it is?",
                        "nl": "Goed in alle {n} gevallen. Je `drive` staat nu in je project, als `{saved}`. In de afbeelding: hoe ver staat de robot van de plek volgens de odometry?"},
            "kept": _kept("drive"),
        },
    ),
    "off": FunctionBox(
        name="off",
        picture=off_picture,
        function="off",
        names={},
        start=_O_START,
        solution=_O,
        show=_show,
        visible=O_CASES[:1],
        hidden=O_CASES[1:],
        first=[_DOTS],
        save_as=("robot", "measure"),
        mistakes=[
            Mistake("squares", wrong=_O_SQUARES,
                    en="`{call}` gives {got}, and it should give {want}: the sum of the squares of the differences, without the square root. Which function gives the length of a vector in one go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de som van de kwadraten van de verschillen, zonder de wortel. Welke functie geeft in één keer de lengte van een vector?"),
            Mistake("x-only", wrong=_O_X_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: your distance only looks at x. How long is the line from one point to the other, with the differences in x and in y?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je afstand kijkt alleen naar x. Hoe lang is de lijn van het ene punt naar het andere, met de verschillen in x en in y?"),
            Mistake("radians", wrong=_O_RADIANS,
                    en="`{call}` gives {got}, and it should give {want}: your angle is still in radians. What does `180 / np.pi` do?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je hoek staat nog in radialen. Wat doet `180 / np.pi`?"),
            Mistake("flip", wrong=_O_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: the right size, with the wrong sign. `degrees` says how much further to the left the estimate faces than the robot. Which heading comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de goede grootte, met het verkeerde teken. `degrees` zegt hoeveel verder naar links de schatting kijkt dan de robot. Welke koers komt eerst?"),
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `meters` the length of the vector from one point to the other, and `degrees` the difference of the headings times `180 / np.pi`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `meters` de lengte van de vector van het ene punt naar het andere, en `degrees` het verschil van de koersen keer `180 / np.pi`?"},
            "almost": {"en": "Right for the two poses the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function work for any two poses?",
                       "nl": "Goed voor de twee poses van het begin. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke twee poses?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two numbers. Does it still end with `return (meters, degrees)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee getallen zijn. Eindigt je functie nog met `return (meters, degrees)`?"},
            "empty": {"en": "Replace the two `...`: `meters`, the distance between the two points, and `degrees`, the difference of the headings in degrees.",
                      "nl": "Vervang de twee `...`: `meters`, de afstand tussen de twee punten, en `degrees`, het verschil van de koersen in graden."},
            "correct": {"en": "Right in all {n} cases. Your `off` is now in your project, as `{saved}`. In the picture: how does the error grow with the laps?",
                        "nl": "Goed in alle {n} gevallen. Je `off` staat nu in je project, als `{saved}`. In de afbeelding: hoe groeit de fout met de rondjes?"},
            "kept": _kept("off"),
        },
    ),
}

CASES = [
    ("update", _U, "correct", None),
    ("update", _U_START, "empty", None),
    ("update", _U_START.replace("x = ...", "x = x + distance * np.cos(heading)"), "wrong", "dots-left"),
    ("update", _U_NEW, "wrong", "new-heading"),
    ("update", _U_MIDDLE, "wrong", "middle"),
    ("update", _U_SWAP, "wrong", "swap"),
    ("update", _U_FROM_ZERO, "almost", "from-zero"),
    ("update", _U.replace("sim.METERS_PER_TICK", "METERS_PER_TICK"), "error", "no-module"),
    ("update", _U.replace("from robot import sim", "from robot import simulator"), "error", "no-sim"),
    ("update", _u("x + distance * math.cos(heading)", "y + distance * math.sin(heading)").replace(
        "import numpy as np", "import math"), "correct", None),
    ("update", _U.replace("    x = x + distance", "    x += distance").replace("    y = y + distance", "    y += distance"),
     "correct", None),
    ("drive", _D, "correct", None),
    ("drive", _D_START, "empty", None),
    ("drive", _D_START.replace("pose = ...", "pose = odometry.update(pose, left_ticks, right_ticks)"), "wrong",
     "dots-left"),
    ("drive", _D_RESTART, "wrong", "restart"),
    ("drive", _D_SPEEDS, "wrong", "speeds"),
    ("drive", _D_SWAP, "almost", "swap"),
    ("drive", _d(ticks="sim.move(robot, right_speed, left_speed)"), "almost", "swap"),
    ("drive", _d(ticks="move(robot, left_speed, right_speed)"), "error", "no-module"),
    ("drive", _D.replace("from robot import odometry, sim", "from robot import odometer, sim"), "error", "no-sim"),
    ("drive", _D.replace("from robot import odometry, sim", "from robot.odometry import update\nfrom robot.sim import move")
     .replace("sim.move(", "move(").replace("odometry.update(", "update("), "correct", None),
    ("off", _O, "correct", None),
    ("off", _O_START, "empty", None),
    ("off", _O_START.replace("meters = ...", "meters = np.linalg.norm([x - true_x, y - true_y])"), "wrong", "dots-left"),
    ("off", _O_SQUARES, "wrong", "squares"),
    ("off", _O_X_ONLY, "wrong", "x-only"),
    ("off", _O_RADIANS, "wrong", "radians"),
    ("off", _O_FLIP, "wrong", "flip"),
    ("off", _o(meters="((x - true_x) ** 2 + (y - true_y) ** 2) ** 0.5"), "correct", None),
    ("off", _o(degrees="np.degrees(heading - true_heading)"), "correct", None),
]
