# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-project-go-to-goal: the second step of the project robot, in work/projects/robot/. The
robot is the simulated one of the first step, robot/sim.py of rob-project-odometry, whose right wheel is 1% smaller
than the program thinks and whose wheels slip a little by chance; the odometry (update) and off come from that step.
The learner writes a controller that turns the robot toward a goal in proportion to the heading error and drives in
proportion to the distance (steer), a loop that drives the robot to one goal and stops when its odometry says it is
close (go_to), and a tour of goals one after another that notes how far the robot really is from each goal and how
far its own estimate is from the truth (tour). The slider over the turn gain, the figure of one round of goals, the
pictures of the learner's functions, and the report, which drives the learner's robot one to five rounds. The slip
comes from a random generator with a fixed seed, so every number here is the same on every run."""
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
LESSON = "rob-project-go-to-goal"
STEP_1 = "rob-project-odometry"
projects.provide(STEP_1)   # robot/sim.py, which the first step gives, even when that step was skipped
projects.builds_on(("robot", "odometry", STEP_1, "update"),   # go_to imports the learner's odometry
                   ("robot", "measure", STEP_1, "off"),       # tour imports the learner's off
                   ("robot", "controller", LESSON, "steer"),  # go_to imports the steer of exercise 1
                   ("robot", "navigate", LESSON, "go_to"))    # tour imports the go_to of exercise 2

# --- the robot of the project, and the course's functions ----------------------------------------------------------

_SIM_TEXT = (Path(__file__).parent.parent / STEP_1 / "project" / "robot" / "sim.py").read_text(encoding="utf-8")
_SIM: dict = {"__name__": "course_robot_sim"}
exec(compile(_SIM_TEXT, "robot/sim.py", "exec"), _SIM)   # noqa: S102   the course's own file
new_robot, move = _SIM["new_robot"], _SIM["move"]
METERS_PER_TICK, WIDTH, DT = (_SIM[k] for k in ("METERS_PER_TICK", "WIDTH", "DT"))
START = (0.0, 0.0, 0.0)
TURN_GAIN = 3.0     # radians per second of turning for every radian of heading error
DRIVE_GAIN = 1.0    # meters per second forward for every meter to the goal
TOP_SPEED = 0.5     # meters per second: the robot never drives forward faster
CLOSE = 0.05        # meters: close enough to stop
MOST_STEPS = 2000   # time steps: a drive to one goal stops after 20 seconds
GOALS = [(2.0, 0.0), (2.0, 1.0), (0.0, 1.0), (0.0, 0.0)]   # the corners of the lap of the first step
ROUNDS = (1, 2, 3, 4, 5)
CALIBRATED = 0.00099   # meters per tick of the right wheel, once it is measured: 1% less


def update(pose, left_ticks, right_ticks, right_per_tick=METERS_PER_TICK):
    """The odometry of the first step: the pose after a reading of the encoders. right_per_tick is what a tick of
    the right wheel is worth."""
    x, y, heading = pose
    left = left_ticks * METERS_PER_TICK
    right = right_ticks * right_per_tick
    distance = (left + right) / 2
    turn = (right - left) / WIDTH
    return (float(x + distance * np.cos(heading)), float(y + distance * np.sin(heading)), float(heading + turn))


def off(estimate, truth):
    """The off of the first step: meters between the two points, and degrees between the headings."""
    x, y, heading = estimate
    true_x, true_y, true_heading = truth
    return (float(np.linalg.norm([x - true_x, y - true_y])), float((heading - true_heading) * 180 / np.pi))


def steer(pose, goal, turn_gain=TURN_GAIN, top_speed=TOP_SPEED):
    """The speeds of the left and the right wheel that turn the robot toward the goal in proportion to the heading
    error, and drive it forward in proportion to the distance, at most top_speed."""
    x, y, heading = pose
    goal_x, goal_y = goal
    distance = np.linalg.norm([goal_x - x, goal_y - y])
    bearing = np.arctan2(goal_y - y, goal_x - x)
    error = np.arctan2(np.sin(bearing - heading), np.cos(bearing - heading))
    turn = turn_gain * error
    forward = min(DRIVE_GAIN * distance, top_speed)
    return (float(forward - turn * WIDTH / 2), float(forward + turn * WIDTH / 2))


def go_to_with(move_, steer_, update_, robot, pose, goal, close: float = CLOSE) -> list:
    """Every pose of the odometry while the robot drives from `pose` to `goal`, until the odometry says it is
    within `close` of the goal, or MOST_STEPS time steps have passed."""
    poses = [pose]
    for _ in range(MOST_STEPS):
        x, y, heading = pose
        if np.linalg.norm([goal[0] - x, goal[1] - y]) < close:
            return poses
        left_speed, right_speed = steer_(pose, goal)
        left_ticks, right_ticks = move_(robot, left_speed, right_speed)
        pose = update_(pose, left_ticks, right_ticks)
        poses.append(pose)
    return poses


def go_to(robot, pose, goal) -> list:
    return go_to_with(move, steer, update, robot, pose, goal)


def tour_with(go_to_, off_, robot, goals) -> list:
    """For every goal in turn: how far the robot really is from it once it stops, and how far its odometry is from
    where it really is."""
    pose = START
    log = []
    for goal in goals:
        poses = go_to_(robot, pose, goal)
        pose = poses[-1]
        true_x, true_y, _ = robot["pose"]
        log.append((float(np.linalg.norm([goal[0] - true_x, goal[1] - true_y])), float(off_(pose, robot["pose"])[0])))
    return log


def tour(robot, goals) -> list:
    return tour_with(go_to, off, robot, goals)


class _Track(dict):
    """A robot that keeps every pose it really reaches, in .path: sim.move writes robot["pose"] after every step."""

    def __init__(self, robot: dict):
        super().__init__(robot)
        self.path = [tuple(robot["pose"])]

    def __setitem__(self, key, value):
        super().__setitem__(key, value)
        if key == "pose":
            self.path.append(tuple(value))


@functools.lru_cache(maxsize=None)
def rounds_run(rounds: int = 5, turn_gain: float = TURN_GAIN, top_speed: float = TOP_SPEED, close: float = CLOSE,
               right_per_tick: float = METERS_PER_TICK) -> tuple:
    """`rounds` rounds of GOALS by new_robot(0) with these settings: the estimated path, the true path, and for every
    goal (missed, drift) as tour gives it."""
    robot = _Track(new_robot(0))
    pose = START
    estimate = [START]
    log = []
    for goal in GOALS * rounds:
        poses = go_to_with(move, lambda p, g: steer(p, g, turn_gain, top_speed),
                           lambda p, a, b: update(p, a, b, right_per_tick), robot, pose, goal, close)
        estimate += poses[1:]
        pose = poses[-1]
        true_x, true_y, _ = robot["pose"]
        log.append((float(np.linalg.norm([goal[0] - true_x, goal[1] - true_y])), off(pose, robot["pose"])[0]))
    return tuple(estimate), tuple(robot.path), tuple(log)


def round_end(rounds: int = 1, **settings) -> tuple:
    """How far the robot really is from its last goal, the start, after `rounds` rounds: (missed, drift)."""
    return rounds_run(rounds, **settings)[2][-1]


def first_leg() -> tuple:
    """The drive of new_robot(0) to the first goal: the estimated poses and the true poses."""
    robot = _Track(new_robot(0))
    poses = go_to(robot, START, GOALS[0])
    return poses, robot.path


FAR_AWAY = 1e4   # meters: a robot of the pictures this far from the origin stops driving


def glide(steer_, goal, start=START, steps: int = MOST_STEPS) -> tuple:
    """A robot without flaws, equal wheels and no slip, steered by steer_ from `start` to `goal`: its path, whether
    it came within CLOSE of the goal, and the fastest speed of a wheel on the way."""
    pose = start
    path = [pose]
    fastest = 0.0
    for _ in range(steps):
        x, y, heading = pose
        if math.dist((x, y), goal) < CLOSE:
            return path, True, fastest
        speeds = _numbers(steer_(pose, goal), 2)
        if speeds is None:
            return None
        left, right = speeds
        fastest = max(fastest, abs(left), abs(right))
        distance, turn = (left + right) / 2 * DT, (right - left) / WIDTH * DT
        pose = (x + distance * math.cos(heading), y + distance * math.sin(heading), heading + turn)
        path.append(pose)
        if abs(pose[0]) > FAR_AWAY or abs(pose[1]) > FAR_AWAY:   # gone: the drive ends here
            break
    return path, math.dist(pose[:2], goal) < CLOSE, fastest


def example_lines() -> list:
    """What the worked example prints: the bearing of a goal at (1, 1), the turn and the forward speed, and the
    speeds of both wheels."""
    bearing = np.arctan2(1.0, 1.0)
    turn = 3.0 * bearing
    forward = min(1.0 * np.linalg.norm([1.0, 1.0]), 0.5)
    return [str(round(bearing, 4)), f"{round(turn, 4)} {forward}",
            f"{round(forward - turn * 0.1, 4)} {round(forward + turn * 0.1, 4)}"]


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


def cm(meters: float, lang: str) -> str:
    """Meters as whole centimeters for the text: 0.467 is 47."""
    return num(round(float(meters) * 100), lang, 0)


def size(meters: float, lang: str) -> str:
    """A distance for the text: 47 cm below a meter, 1.82 m from a meter on."""
    meters = float(meters)
    return f"{cm(meters, lang)} cm" if abs(meters) < 0.995 else f"{num(meters, lang)} m"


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


def _goals(p: chart.Panel, goals) -> None:
    """The goals as open rings."""
    goals = list(dict.fromkeys(tuple(g) for g in goals))
    p.points([g[0] for g in goals], [g[1] for g in goals], "ink-3", r=7, hollow=True)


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


def _panel(paths, w: dict) -> tuple:
    (x0, x1), (y0, y1), height = _frame(paths)
    p = chart.Panel((x0, x1), (y0, y1), xticks=_ticks_for(x0, x1), yticks=_ticks_for(y0, y1), xlabel=w["x"],
                    ylabel=w["y"])
    return p, height


# --- the slider over the turn gain -------------------------------------------------------------------------------------

TURNS = (0.25, 0.5, 1, 2, 3, 5, 10, 20)
PLAY_GOAL = (-0.5, 1.0)
_PLAY_X, _PLAY_Y = (-2.0, 1.3), (-0.4, 2.6)

EXPLORE_TEXT = {
    "en": {"title": "Turn gain {k}", "x": "x (m)", "y": "y (m)", "goal": "goal", "start": "start",
           "alt": "Seen from above: a robot without flaws starts at the origin, facing along the x axis, and steers to "
                  "a goal at (−0.5, 1) with a turn gain of {k}.",
           "reached": "**Turn gain {k}**: the robot reaches the goal after {t} s, along a path of {m} m. The fastest "
                      "wheel turns at {v} m/s on the way.",
           "fast": "**Turn gain {k}**: the robot reaches the goal after {t} s, along a path of {m} m. But at the start "
                   "a wheel has to turn at {v} m/s, {times} times the top speed of 0.5 m/s.",
           "circles": "**Turn gain {k}**: after 20 seconds the robot still circles around the goal, {cm} cm away. It "
                      "turns too slowly for the speed it drives at."},
    "nl": {"title": "Draaiversterking {k}", "x": "x (m)", "y": "y (m)", "goal": "doel", "start": "start",
           "alt": "Van bovenaf: een robot zonder gebreken begint in de oorsprong, in de richting van de x-as, en "
                  "stuurt naar een doel op (−0,5; 1) met een draaiversterking van {k}.",
           "reached": "**Draaiversterking {k}**: de robot komt na {t} s bij het doel, over een pad van {m} m. Het "
                      "snelste wiel draait onderweg {v} m/s.",
           "fast": "**Draaiversterking {k}**: de robot komt na {t} s bij het doel, over een pad van {m} m. Maar bij de "
                   "start moet een wiel {v} m/s draaien, {times} keer de topsnelheid van 0,5 m/s.",
           "circles": "**Draaiversterking {k}**: na 20 seconden cirkelt de robot nog rond het doel, op {cm} cm afstand. "
                      "De robot draait te langzaam voor de snelheid waarmee de robot rijdt."},
}


@functools.lru_cache(maxsize=None)
def play(k: float) -> tuple:
    """The path of a robot without flaws to PLAY_GOAL with turn gain k, whether it got there, and its fastest wheel."""
    return glide(lambda p, g: steer(p, g, turn_gain=k), PLAY_GOAL)


def _length(path) -> float:
    return sum(math.dist(a[:2], b[:2]) for a, b in zip(path, path[1:]))


def said(k: float, lang: str) -> str:
    """The sentence under the slider for the turn gain k."""
    t = EXPLORE_TEXT[_lang(lang)]
    path, reached, fastest = play(k)
    shown = num(k, lang)
    if not reached:
        return t["circles"].format(k=shown, cm=cm(math.dist(path[-1][:2], PLAY_GOAL), lang))
    seconds, meters = num((len(path) - 1) * DT, lang), num(_length(path), lang)
    if fastest > 4 * TOP_SPEED:
        return t["fast"].format(k=shown, t=seconds, m=meters, v=num(fastest, lang), times=num(fastest / TOP_SPEED,
                                                                                            lang, 0))
    return t["reached"].format(k=shown, t=seconds, m=meters, v=num(fastest, lang))


def turn_frame(k, lang: str) -> tuple:
    """For the slider: the path of a robot without flaws to a goal behind it on the left, with turn gain k, and the
    sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    try:
        k = float(k)
    except (TypeError, ValueError):
        k = TURN_GAIN
    k = min(TURNS, key=lambda v: abs(v - k)) if math.isfinite(k) else TURN_GAIN
    path, _, _ = play(k)
    shown = num(k, lang)
    p = chart.Panel(_PLAY_X, _PLAY_Y, xticks=[-2, -1, 0, 1], yticks=[0, 1, 2], xlabel=t["x"], ylabel=t["y"])
    _goals(p, [PLAY_GOAL])
    p.text(PLAY_GOAL[0], PLAY_GOAL[1] + 0.17, t["goal"], "ink-3", halo=True)
    p.line(*_xy(_thin(path)), "ink", 2.2)
    _robot(p, START, "ink-3")
    _robot(p, path[-1])
    p.text(0.32, -0.25, t["start"], "ink-3")
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(k=shown))}</div>')
    height = round(258 * (_PLAY_Y[1] - _PLAY_Y[0]) / (_PLAY_X[1] - _PLAY_X[0])) + 80
    body = title + _svg([p], t["alt"].format(k=shown), lang, height)
    return body, said(k, lang)


# --- the figure of the idea --------------------------------------------------------------------------------------------

_IDEA_X, _IDEA_Y = (-0.45, 2.45), (-0.5, 1.5)

IDEA_TEXT = {
    "en": {"title": "One round of four goals", "x": "x (m)", "y": "y (m)", "estimate": "odometry",
           "truth": "true path", "missed": "{cm} cm",
           "alt": "Seen from above: the robot drives to four goals, open rings at (2, 0), (2, 1), (0, 1) and back at "
                  "(0, 0). The path of the odometry, dashed, reaches every ring. The true path, solid, drifts to the "
                  "right of it, and ends at {end}; a purple line of {cm} cm joins it to the last goal."},
    "nl": {"title": "Eén rondje langs vier doelen", "x": "x (m)", "y": "y (m)", "estimate": "odometry",
           "truth": "echte pad", "missed": "{cm} cm",
           "alt": "Van bovenaf: de robot rijdt naar vier doelen, open ringen op (2; 0), (2; 1), (0; 1) en terug op "
                  "(0; 0). Het gestreepte pad van de odometry komt bij elke ring. Het echte pad, doorgetrokken, drijft "
                  "naar rechts af en eindigt op {end}; een paarse lijn van {cm} cm verbindt dit eindpunt met het "
                  "laatste doel."},
}


def idea_html(lang: str) -> str:
    """One round of GOALS by new_robot(0): the estimate of the course's odometry, dashed, and the true path, with the
    distance from the true end to the last goal in purple."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    estimate, truth, log = rounds_run(1)
    end = truth[-1]
    missed = cm(log[-1][0], lang)
    p = chart.Panel(_IDEA_X, _IDEA_Y, title=w["title"], xticks=[0, 1, 2], yticks=[0, 1], xlabel=w["x"], ylabel=w["y"])
    _goals(p, GOALS)
    p.line(*_xy(_thin(estimate)), "ink-3", 1.8, dashed=True)
    p.line(*_xy(_thin(truth)), "ink", 2.0)
    p.line([GOALS[-1][0], end[0]], [GOALS[-1][1], end[1]], "loss", 2.6)
    _robot(p, end)
    p.text(1.0, 0.13, w["estimate"], "ink-3", halo=True)
    p.text(1.0, 1.32, w["truth"], "ink", halo=True)
    # inside the round, right of the purple line: the panel has no room on its left
    p.text(max(end[0], GOALS[-1][0]) + 0.08, (end[1] + GOALS[-1][1]) / 2, w["missed"].format(cm=missed), "loss",
           anchor="start", halo=True)
    height = round(258 * (_IDEA_Y[1] - _IDEA_Y[0]) / (_IDEA_X[1] - _IDEA_X[0])) + 80
    return _svg([p], w["alt"].format(end=pair(end[0], end[1], lang), cm=missed), lang, height)


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together
REPORT_SECONDS = 8    # what the learner's functions get for five rounds in the report
MOST_POSES = 25_000   # a drive may give at most this many poses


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


def _rows(v, n: int):
    """v as a list of n pairs of finite floats, or None."""
    if not isinstance(v, (list, tuple)) or len(v) != n:
        return None
    out = [_numbers(a, 2) for a in v]
    return None if any(a is None for a in out) else out


def _close(a, b) -> bool:
    return all(math.isclose(x, y, rel_tol=1e-6, abs_tol=1e-6) for x, y in zip(a, b))


def _same_path(a, b) -> bool:
    return len(a) == len(b) and all(_close(p, q) for p, q in zip(a, b))


# --- the pictures under the checks -------------------------------------------------------------------------------------

STEER_GOALS = [(1.0, 1.0), (-0.5, 1.0), (0.5, -1.0)]   # three goals for a robot without flaws, from the origin

PICTURE_TEXT = {
    "en": {
        "steer": {
            "title": "Your controller steers",
            "head": "A robot without flaws starts at the origin, facing along x, three times: once for each goal, the "
                    "open rings. Blue: the paths with your `steer`; dashed: with the course's.",
            "same": "Right: your controller brings the robot to all three goals, after {t1}, {t2} and {t3} seconds.",
            "some": "With your `steer`, the robot reaches {n} of the three goals within 20 seconds. The farthest miss "
                    "is the goal at {goal}: the robot ends {cm} cm away from it.",
            "other": "With your `steer`, the robot reaches all three goals, along paths that differ from the course's: "
                     "after {t1}, {t2} and {t3} seconds, and with the course's {w1}, {w2} and {w3}.",
            "none": "Your `steer` stops with an error, takes too long or gives something other than two numbers: there "
                    "is nothing to draw yet.",
            "x": "x (m)", "y": "y (m)"},
        "go_to": {
            "title": "Your robot drives to (2, 0)",
            "head": "Your `go_to` with `new_robot(0)` from the start to the goal at (2, 0), the open ring. Blue: your "
                    "odometry; thin line: where the robot really went.",
            "same": "Right: your robot stops after {n} time steps, {t} seconds, when its odometry says it is {e} cm from "
                    "the goal. It really is {r} cm from the goal.",
            "one": "Your list holds only the start: your robot stops before it moves. When should the loop stop?",
            "count": "Your list has {got} poses, and the course's has {want}: the start and one for every time step "
                     "until the odometry is within 5 cm of the goal.",
            "other": "Your odometry differs most from the course's at pose {i}: yours is at {end}, and the course's at "
                     "{want}.",
            "none": "Your `go_to` stops with an error, takes too long or gives something other than a list of poses: "
                    "there is nothing to draw yet.",
            "x": "x (m)", "y": "y (m)"},
        "tour": {
            "title": "Your tour, two rounds",
            "head": "Your `tour` with `new_robot(0)` along the four goals of `GOALS`, twice. Purple: how far your robot "
                    "really is from each goal; thin line: how far its odometry is from the truth; dashed: the course's "
                    "purple line.",
            "same": "Right: {m1} cm from the first goal, {m4} cm back at the start, and {m8} cm after the second round. "
                    "Every goal adds to the error.",
            "other": "Your `tour` gives {m1} cm for the first goal and {m8} cm for the last, and the course's {w1} cm "
                     "and {w8} cm.",
            "only_drift": "Your `missed` is the course's. Your `drift` gives {d8} for the last goal, and the course's "
                     "{w8}: how many meters is the odometry from the truth?",
            "count": "Your `tour` gives {got} rows for 8 goals, and should give one row for every goal.",
            "shape": "Every row of your `tour` should be two numbers, `missed` and `drift`, and your first row is "
                     "`{row}`.",
            "high": "Part of your line lies outside the picture.",
            "goal": "goal", "meters": "meters", "missed": "missed", "drift": "estimate off",
            "none": "Your `tour` stops with an error, takes too long or gives something other than a list of pairs of "
                    "numbers: there is nothing to draw yet."},
    },
    "nl": {
        "steer": {
            "title": "Je regelaar stuurt",
            "head": "Een robot zonder gebreken begint drie keer in de oorsprong, in de richting van x: één keer voor elk "
                    "doel, de open ringen. Blauw: de paden met je `steer`; gestreept: met de `steer` van de course.",
            "same": "Goed: je regelaar brengt de robot bij alle drie de doelen, na {t1}, {t2} en {t3} seconden.",
            "some": "Met je `steer` komt de robot binnen 20 seconden bij {n} van de drie doelen. Het verst ernaast is "
                    "het doel op {goal}: de robot eindigt {cm} cm van dit doel.",
            "other": "Met je `steer` komt de robot bij alle drie de doelen, maar over andere paden dan met de course: "
                     "na {t1}, {t2} en {t3} seconden, en met de course na {w1}, {w2} en {w3}.",
            "none": "Je `steer` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt nog "
                    "niets te tekenen.",
            "x": "x (m)", "y": "y (m)"},
        "go_to": {
            "title": "Je robot rijdt naar (2; 0)",
            "head": "Je `go_to` met `new_robot(0)` van de start naar het doel op (2; 0), de open ring. Blauw: je "
                    "odometry; dunne lijn: waar de robot echt reed.",
            "same": "Goed: je robot stopt na {n} tijdstappen, {t} seconden, als de odometry zegt dat de robot {e} cm "
                    "van het doel staat. Echt staat de robot {r} cm van het doel.",
            "one": "Je lijst bevat alleen de start: je robot stopt al voor de eerste stap. Wanneer hoort de loop te "
                   "stoppen?",
            "count": "Je lijst heeft {got} poses, en de lijst van de course {want}: de start en één voor elke tijdstap "
                     "tot de odometry binnen 5 cm van het doel is.",
            "other": "Je odometry wijkt het meest af van de odometry van de course bij pose {i}: je pose staat op "
                     "{end}, en de pose van de course op {want}.",
            "none": "Je `go_to` stopt met een fout, duurt te lang of geeft iets anders dan een lijst poses: er valt nog "
                    "niets te tekenen.",
            "x": "x (m)", "y": "y (m)"},
        "tour": {
            "title": "Je tocht, twee rondjes",
            "head": "Je `tour` met `new_robot(0)` langs de vier doelen van `GOALS`, twee keer. Paars: hoe ver je robot "
                    "echt van elk doel staat; dunne lijn: hoe ver de odometry van de echte plek ligt; gestreept: de "
                    "paarse lijn van de course.",
            "same": "Goed: {m1} cm van het eerste doel, {m4} cm terug bij de start, en {m8} cm na het tweede rondje. "
                    "Elk doel maakt de fout groter.",
            "other": "Je `tour` geeft {m1} cm voor het eerste doel en {m8} cm voor het laatste, en de `tour` van de "
                     "course {w1} cm en {w8} cm.",
            "only_drift": "Je `missed` klopt met de course. Je `drift` geeft {d8} voor het laatste doel, en de `drift` "
                     "van de course {w8}: hoeveel meter ligt de odometry van de echte plek?",
            "count": "Je `tour` geeft {got} rijen voor 8 doelen, en hoort één rij voor elk doel te geven.",
            "shape": "Elke rij van je `tour` hoort twee getallen te zijn, `missed` en `drift`, en je eerste rij is "
                     "`{row}`.",
            "high": "Een deel van je lijn valt buiten het plaatje.",
            "goal": "doel", "meters": "meter", "missed": "ernaast", "drift": "schatting ernaast",
            "none": "Je `tour` stopt met een fout, duurt te lang of geeft iets anders dan een lijst paren getallen: er "
                    "valt nog niets te tekenen."},
    },
}


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


@functools.lru_cache(maxsize=None)
def course_glides() -> tuple:
    return tuple(glide(steer, g) for g in STEER_GOALS)


def steer_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["steer"]
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [glide(fn, g) for g in STEER_GOALS])
    if not isinstance(got, list) or any(g is None for g in got):
        return _none(w)
    course = course_glides()
    times = [num((len(path) - 1) * DT, lang) for path, _, _ in got]
    wants = [num((len(path) - 1) * DT, lang) for path, _, _ in course]
    if all(_same_path(a[0], b[0]) for a, b in zip(got, course)):
        say = w["same"].format(t1=times[0], t2=times[1], t3=times[2])
    elif all(reached for _, reached, _ in got):
        say = w["other"].format(t1=times[0], t2=times[1], t3=times[2], w1=wants[0], w2=wants[1], w3=wants[2])
    else:
        misses = [math.dist(path[-1][:2], g) for (path, _, _), g in zip(got, STEER_GOALS)]
        k = max(range(3), key=lambda i: misses[i])
        say = w["some"].format(n=sum(1 for _, reached, _ in got if reached), goal=pair(*STEER_GOALS[k], lang),
                               cm=cm(misses[k], lang))
    paths = [path for path, _, _ in got] + [path for path, _, _ in course]
    p, height = _panel(paths, w)
    _goals(p, STEER_GOALS)
    for path, _, _ in course:
        p.line(*_xy(_thin(path, 300)), "ink-3", 1.6, dashed=True)
    for path, _, _ in got:
        p.line(*_xy(_thin(path, 300)), "pred", 2.4)
        _robot(p, path[-1], "pred", size=0.1)
    body = _note(w["head"]) + _svg([p], w["title"], lang, height) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def go_to_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["go_to"]
    fn = _fn(seen)
    goal = GOALS[0]

    def run():
        robot = _Track(new_robot(0))
        return _poses(fn(robot, START, goal)), robot.path

    got = None if fn is None else _call(run)
    if not isinstance(got, tuple) or got[0] is None:
        return _none(w)
    got, real = got
    course, _ = first_leg()
    if _same_path(got, course):
        end = got[-1]
        say = w["same"].format(n=thousands(len(got) - 1, lang), t=num((len(got) - 1) * DT, lang),
                               e=num(math.dist(end[:2], goal) * 100, lang, 1),
                               r=num(math.dist(real[-1][:2], goal) * 100, lang, 1))
    elif len(got) == 1:
        say = w["one"]
    elif len(got) != len(course):
        say = w["count"].format(got=thousands(len(got), lang), want=thousands(len(course), lang))
    else:
        i = max(range(len(got)), key=lambda k: math.dist(got[k][:2], course[k][:2]))
        say = w["other"].format(i=thousands(i, lang), end=pair(*got[i][:2], lang), want=pair(*course[i][:2], lang))
    p, height = _panel([got, real, [goal]], w)
    _goals(p, [goal])
    p.line(*_xy(_thin(real)), "ink", 1.8)
    p.line(*_xy(_thin(got)), "pred", 2.4)
    _robot(p, real[-1])
    _robot(p, got[-1], "pred")
    body = _note(w["head"]) + _svg([p], w["title"], lang, height) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def tour_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["tour"]
    fn = _fn(seen)
    n = len(GOALS) * 2
    got = None if fn is None else _call(lambda: fn(new_robot(0), GOALS * 2))
    if got is _STOPPED or got is _SLOW or got is None:
        return _none(w)
    rows = _rows(got, n)
    if rows is None:
        if isinstance(got, (list, tuple)) and len(got) != n:
            say = w["count"].format(got=thousands(len(got), lang))
        elif isinstance(got, (list, tuple)):
            say = w["shape"].format(row=_show(got[0]))
        else:
            return _none(w)
        return yours.figure(w["title"], _note(w["head"]) + _note(say, _LOSS_UI), alt=w["title"])
    course = list(rounds_run(2)[2])
    missed, drift = [r[0] for r in rows], [r[1] for r in rows]
    if all(_close(a, b) for a, b in zip(rows, course)):
        say = w["same"].format(m1=cm(missed[0], lang), m4=cm(missed[3], lang), m8=cm(missed[7], lang))
    elif all(_close(a[:1], b[:1]) for a, b in zip(rows, course)):   # missed is right, drift is not
        say = w["only_drift"].format(d8=num(drift[7], lang), w8=num(course[7][1], lang))
    else:
        say = w["other"].format(m1=cm(missed[0], lang), m8=cm(missed[7], lang), w1=cm(course[0][0], lang),
                                w8=cm(course[7][0], lang))
    top = 1.2
    if max(missed + drift) > top or min(missed + drift) < 0:
        say += " " + w["high"]
    ks = list(range(1, n + 1))
    p = chart.Panel((0.5, n + 2.6), (0, top), xticks=ks, yticks=[0, 0.2, 0.4, 0.6, 0.8, 1, 1.2], xlabel=w["goal"],
                    ylabel=w["meters"])
    p.line(ks, [c[0] for c in course], "ink-3", 1.6, dashed=True)
    p.line(ks, [min(max(d, -0.05), top + 0.05) for d in drift], "ink", 1.4)
    p.line(ks, [min(max(m, -0.05), top + 0.05) for m in missed], "loss", 2.4)
    shown = [(k, m) for k, m in zip(ks, missed) if 0 <= m <= top]
    if shown:
        p.points([k for k, _ in shown], [m for _, m in shown], "loss", r=4)
    if 0 <= missed[-1] <= top:
        p.text(n + 0.2, missed[-1], w["missed"], "loss", anchor="start", halo=True)
    if 0 <= drift[-1] <= top and abs(drift[-1] - missed[-1]) > 0.06:
        p.text(n + 0.2, drift[-1], w["drift"], "ink", anchor="start", halo=True)
    body = _note(w["head"]) + _svg([p], w["title"], lang, 240) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- what your project can do now --------------------------------------------------------------------------------------

ROUND_CHOICES = {"en": {"1 round": 1, "2 rounds": 2, "3 rounds": 3, "4 rounds": 4, "5 rounds": 5},
                 "nl": {"1 rondje": 1, "2 rondjes": 2, "3 rondjes": 3, "4 rondjes": 4, "5 rondjes": 5}}
ROUND_START = {"en": "1 round", "nl": "1 rondje"}


def project_parts() -> dict:
    """The robot of robot/sim.py, the go_to of robot/navigate.py and the tour of robot/tour.py when they are there
    and work, else the course's; which of steer, go_to and tour are yours, and the files the course cannot use. A
    module of the learner's that fails its contract gets the course's version in its place, as in the checks."""
    out = {"sim": _SIM, "go_to": None, "tour": None, "yours": [], "broken": []}
    if (projects.folder() / "robot" / "sim.py").exists():
        got = run_code("from robot import sim")
        mod = got.names.get("sim")
        names = vars(mod) if got.error is None and mod is not None else {}
        drives = callable(names.get("new_robot")) and callable(names.get("move")) and isinstance(
            _call(lambda: _numbers(names["move"](names["new_robot"](0), 0.1, 0.1), 2)), tuple)
        if drives:
            out["sim"] = names
        else:
            out["broken"].append("work/projects/robot/sim.py")
    if out["sim"] is _SIM and out["broken"]:
        return out   # the learner's modules import the broken robot: the course's functions all the way
    replaced = {module: st for package, module, st, _ in projects.stand_ins() if package == "robot"}
    for module in ("odometry", "measure", "controller", "navigate"):
        if replaced.get(module) == "broken":
            out["broken"].append(f"work/projects/robot/{module}.py")
    for module, name in (("controller", "steer"), ("navigate", "go_to")):
        if module not in replaced:
            out["yours"].append(name)
    # the learner's go_to, or the course's in its place, which steers with the learner's controller
    got = run_code("from robot.navigate import go_to")
    if got.error is None and callable(got.names.get("go_to")):
        out["go_to"] = got.names["go_to"]
    if (projects.folder() / "robot" / "tour.py").exists():
        got = run_code("from robot.tour import tour")
        fn = got.names.get("tour")
        if got.error is None and callable(fn):
            out["tour"] = fn
            out["yours"].append("tour")
        else:
            out["broken"].append("work/projects/robot/tour.py")
    return out


REPORT_TEXT = {
    "en": {"title": "Your robot drives to its goals",
           "alt": "Your robot's rounds seen from above: the goals as open rings, in blue the path your odometry "
                  "estimates, a thin line where the robot really went, and a purple line from the last goal to where "
                  "the robot really stopped.",
           "said": "After {rounds}, {n} goals: by its own odometry, your robot stopped within 5 cm of every goal. At "
                   "the last goal, the start, `tour` says it really stopped {m} away, and its odometry was {d} from "
                   "where it really was.",
           "rounds": {1: "1 round", 2: "2 rounds", 3: "3 rounds", 4: "4 rounds", 5: "5 rounds"},
           "parts": "Yours: {mine}. From the course: {course}.",
           "all": "Your `steer`, your `go_to` and your `tour`, from `work/projects/robot/`.",
           "nothing": "nothing yet",
           "broken": "The course cannot use {files}, so it uses its own version instead. What does the check of that "
                     "exercise say?",
           "stopped": "Your `go_to` stopped with an error, took too long or gave no list of poses, so this path comes "
                      "from the course's `go_to`.",
           "tour_stopped": "Your `tour` stopped with an error, took too long or gave no row for every goal, so these "
                           "numbers come from the course's `tour`.",
           "x": "x (m)", "y": "y (m)"},
    "nl": {"title": "Je robot rijdt naar de doelen",
           "alt": "De rondjes van je robot van bovenaf: de doelen als open ringen, in blauw het pad volgens je "
                  "odometry, een dunne lijn waar de robot echt reed, en een paarse lijn van het laatste doel naar de "
                  "echte plek waar de robot stopte.",
           "said": "Na {rounds}, {n} doelen: volgens de eigen odometry stopte je robot binnen 5 cm van elk doel. Bij "
                   "het laatste doel, de start, stopte de robot volgens `tour` echt {m} ernaast, en lag de "
                   "odometry {d} van de echte plek.",
           "rounds": {1: "1 rondje", 2: "2 rondjes", 3: "3 rondjes", 4: "4 rondjes", 5: "5 rondjes"},
           "parts": "Van jou: {mine}. Van de course: {course}.",
           "all": "Je `steer`, je `go_to` en je `tour`, uit `work/projects/robot/`.",
           "nothing": "nog niets",
           "broken": "De course kan {files} niet gebruiken, en gebruikt in plaats daarvan de eigen versie. Wat zegt "
                     "de check van deze oefening?",
           "stopped": "Je `go_to` stopte met een fout, duurde te lang of gaf geen lijst poses, en dit pad komt van de "
                      "`go_to` van de course.",
           "tour_stopped": "Je `tour` stopte met een fout, duurde te lang of gaf geen rij voor elk doel, en deze "
                           "getallen komen van de `tour` van de course.",
           "x": "x (m)", "y": "y (m)"},
}


def _drive_rounds(sim: dict, go_to_, goals: list):
    """The estimated path and the true path of a new robot of `sim` that drives to every goal with go_to_, or None
    when go_to_ stops, takes too long or gives no poses."""
    robot = _Track(sim["new_robot"](0))
    pose = START
    estimate = [START]
    for goal in goals:
        poses = _poses(go_to_(robot, pose, goal))
        if poses is None or len(estimate) + len(poses) > MOST_POSES:
            return None
        estimate += poses[1:]
        pose = poses[-1]
    return estimate, robot.path


def _course_go_to(sim: dict):
    return lambda robot, pose, goal: go_to_with(sim["move"], steer, update, robot, pose, goal)


def _listed(names: list, w: dict) -> str:
    return ", ".join(f"`{n}`" for n in names) or w["nothing"]


def report(lang: str, rounds=1) -> str:
    """The project's robot driven `rounds` times to the four goals by the project's go_to, the true path next to the
    estimate, and how far it really missed the last goal by the project's tour."""
    lang = _lang(lang)
    w = REPORT_TEXT[lang]
    rounds = rounds if rounds in ROUNDS else 1
    parts = project_parts()
    sim = parts["sim"]
    goals = list(GOALS) * rounds
    stopped = False
    drove = None
    go_to_ = parts["go_to"]
    if go_to_ is not None:
        drove = _call(lambda: _drive_rounds(sim, go_to_, goals), REPORT_SECONDS)
        if not isinstance(drove, tuple):
            stopped, drove, go_to_ = "go_to" in parts["yours"], None, None
    if drove is None:
        go_to_ = _course_go_to(sim)
        drove = _call(lambda: _drive_rounds(sim, go_to_, goals), REPORT_SECONDS)
    if not isinstance(drove, tuple):   # the project's robot stopped or gave no poses: the course's robot instead
        sim = _SIM
        go_to_ = _course_go_to(sim)
        drove = _drive_rounds(sim, go_to_, goals)
        if "work/projects/robot/sim.py" not in parts["broken"]:
            parts["broken"].append("work/projects/robot/sim.py")
    estimate, real = drove
    tour_stopped = False
    log = None
    if parts["tour"] is not None:
        log = _call(lambda: _rows(parts["tour"](sim["new_robot"](0), copy.deepcopy(goals)), len(goals)),
                    REPORT_SECONDS)
        if not isinstance(log, list):
            tour_stopped, log = True, None
    if log is None:   # the course's tour, with the go_to that drew the path
        log = _call(lambda: tour_with(go_to_, off, sim["new_robot"](0), goals), REPORT_SECONDS)
        if not isinstance(log, list):
            log = tour_with(_course_go_to(sim), off, sim["new_robot"](0), goals)
    p, height = _panel([estimate, real, goals], w)
    _goals(p, goals)
    p.line(*_xy(_thin(real)), "ink", 1.8)
    p.line(*_xy(_thin(estimate)), "pred", 2.4)
    p.line([goals[-1][0], real[-1][0]], [goals[-1][1], real[-1][1]], "loss", 2.6)
    _robot(p, real[-1])
    _robot(p, estimate[-1], "pred")
    said_ = w["said"].format(rounds=w["rounds"][rounds], n=len(goals), m=size(log[-1][0], lang),
                             d=size(log[-1][1], lang))
    body = _svg([p], w["alt"], lang, height) + _note(said_)
    mine = [n for n in ("steer", "go_to", "tour") if n in parts["yours"]]
    if len(mine) == 3:
        body += _note(w["all"])
    else:
        course_ = [n for n in ("steer", "go_to", "tour") if n not in mine]
        body += _note(w["parts"].format(mine=_listed(mine, w), course=_listed(course_, w)))
    if parts["broken"]:
        body += _note(w["broken"].format(files=", ".join(f"`{f}`" for f in parts["broken"])), _LOSS_UI)
    if stopped:
        body += _note(w["stopped"], _LOSS_UI)
    if tour_stopped:
        body += _note(w["tour_stopped"], _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "better" is the choice question at the end.
REQUIRED = ["steer", "go_to", "tour", "better"]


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
    poses as [(0, 0, 0), (0.005, 0, 0)], with a long list cut in the middle; a tuple inside a tuple too."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(bool(v)) if v is not None else "None"
    if _numeric(v):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if _flat(v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(float(x)) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, (list, tuple)) and all(_numeric(x) or isinstance(x, (list, tuple)) for x in v):
        shown = [_show(x) for x in v]
        if len(v) > 6:
            shown = shown[:3] + ["…"] + shown[-1:]
        return f"[{', '.join(shown)}]" if isinstance(v, list) else f"({', '.join(shown)})"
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
    en="Python cannot import a module of your project. The first lines import modules of `robot`, among them `sim`, the robot the course put in your project; are those lines still the same as at the start of the box? Then the file `work/projects/robot/sim.py` is gone or changed. The course puts the file back when you open the lesson again while it is gone; can you delete a changed one and open the lesson again?",
    nl="Python kan een module van je project niet importeren. De eerste regels importeren modules van `robot`, met daarbij `sim`, de robot van de course in je project; staan deze regels er nog zoals aan het begin van het vak? Dan is het bestand `work/projects/robot/sim.py` weg of veranderd. De course zet het bestand terug als je de les opnieuw opent terwijl het bestand weg is; kun je een veranderd bestand verwijderen en de les opnieuw openen?")


def _name_error(*names):
    return lambda e: isinstance(e, NameError) and any(f"'{n}'" in str(e) for n in names)


_KEPT = {"en": "Your `{name}` is right. You changed `{{saved}}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
         "nl": "Je `{name}` klopt. Je hebt `{{saved}}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."}


def _kept(name: str) -> dict:
    return {lang: text_.format(name=name) for lang, text_ in _KEPT.items()}


# exercise 1: steer, a goal ahead on the left first, then a goal behind a robot that faces the other way, a goal just
# ahead, a goal behind, a goal ahead on the right, and a robot that stands on its goal
S_CASES = [((0.0, 0.0, 0.0), (1.0, 1.0)),
           ((0.0, 0.0, 3.0), (-1.0, -0.2)),
           ((2.0, 1.0, 1.5708), (2.0, 1.1)),
           ((0.5, 0.5, 0.0), (0.0, 0.0)),
           ((1.0, -1.0, -0.5), (1.3, -0.6)),
           ((1.0, 1.0, 0.0), (1.0, 1.0))]
_S_START = ("import numpy as np\n\n"
            "from robot import sim\n\n"
            "TURN_GAIN = 3.0    # turning in radians per second for every radian of heading error\n"
            "DRIVE_GAIN = 1.0   # speed forward in meters per second for every meter to the goal\n"
            "TOP_SPEED = 0.5    # the robot never drives forward faster: meters per second\n\n\n"
            "def steer(pose, goal):\n"
            "    # pose: (x, y, heading) by the odometry; goal: (x, y)\n"
            "    x, y, heading = pose\n"
            "    goal_x, goal_y = goal\n"
            "    distance = np.linalg.norm([goal_x - x, goal_y - y])\n"
            "    bearing = np.arctan2(goal_y - y, goal_x - x)\n"
            "    error = np.arctan2(np.sin(bearing - heading), np.cos(bearing - heading))\n"
            "    turn = ...\n"
            "    forward = min(DRIVE_GAIN * distance, TOP_SPEED)\n"
            "    left = ...\n"
            "    right = ...\n"
            "    return (left, right)\n")


def _s(turn: str = "TURN_GAIN * error", left: str = "forward - turn * sim.WIDTH / 2",
       right: str = "forward + turn * sim.WIDTH / 2") -> str:
    return (_S_START.replace("turn = ...", f"turn = {turn}").replace("left = ...", f"left = {left}")
            .replace("right = ...", f"right = {right}"))


_S = _s()
_S_SWAP = _s(left="forward + turn * sim.WIDTH / 2", right="forward - turn * sim.WIDTH / 2")
_S_FLIP = _s(turn="-TURN_GAIN * error")
_S_BEARING = _s(turn="TURN_GAIN * bearing")
_S_NO_GAIN = _s(turn="error")
_S_WHOLE = _s(left="forward - turn * sim.WIDTH", right="forward + turn * sim.WIDTH")

# exercise 2: go_to, a goal straight ahead first, then a goal behind on the left, a robot that is already there, a
# goal on the left of a robot that does not start at the origin, and a goal too far away for 20 seconds
G_CASES = [(_Val("new_robot(0)", new_robot(0)), (0.0, 0.0, 0.0), (0.5, 0.0)),
           (_Val("new_robot(1)", new_robot(1)), (0.0, 0.0, 0.0), (-0.5, 1.0)),
           (_Val("new_robot(0)", new_robot(0)), (1.0, 1.0, 1.5708), (1.0, 1.02)),
           (_Val("new_robot(2)", new_robot(2)), (2.0, 0.0, 0.0), (2.0, 1.0)),
           (_Val("new_robot(0)", new_robot(0)), (0.0, 0.0, 0.0), (20.0, 0.0))]
_G_START = ("import numpy as np\n\n"
            "from robot import controller, odometry, sim\n\n"
            "CLOSE = 0.05        # meters: close enough to the goal to stop\n"
            "MOST_STEPS = 2000   # time steps: after 20 seconds the robot gives up\n\n\n"
            "def go_to(robot, pose, goal):\n"
            "    # pose: where the odometry says the robot is now; goal: (x, y)\n"
            "    poses = [pose]\n"
            "    for _ in range(MOST_STEPS):\n"
            "        x, y, heading = pose\n"
            "        distance = np.linalg.norm([goal[0] - x, goal[1] - y])\n"
            "        if ...:\n"
            "            return poses\n"
            "        left_speed, right_speed = ...\n"
            "        left_ticks, right_ticks = sim.move(robot, left_speed, right_speed)\n"
            "        pose = odometry.update(pose, left_ticks, right_ticks)\n"
            "        poses.append(pose)\n"
            "    return poses\n")


def _g(stop: str = "distance < CLOSE", speeds: str = "controller.steer(pose, goal)") -> str:
    return _G_START.replace("if ...:", f"if {stop}:").replace("left_speed, right_speed = ...",
                                                              f"left_speed, right_speed = {speeds}")


_G = _g()
_G_REVERSED = _g(stop="distance > CLOSE")
_G_NEVER = _g(stop="distance == CLOSE")
_G_TRUTH = _g(speeds='controller.steer(robot["pose"], goal)')
_G_ORDER = _g(speeds="controller.steer(goal, pose)")

# exercise 3: tour, two goals first, then the four goals of a round, one goal, no goals, and a goal there and back
GOALS_SHOWN = "[(2.0, 0.0), (2.0, 1.0), (0.0, 1.0), (0.0, 0.0)]"
T_CASES = [(_Val("new_robot(0)", new_robot(0)), [(0.5, 0.0), (0.5, 0.5)]),
           (_Val("new_robot(0)", new_robot(0)), _Val(GOALS_SHOWN, GOALS)),
           (_Val("new_robot(1)", new_robot(1)), [(1.0, 1.0)]),
           (_Val("new_robot(0)", new_robot(0)), []),
           (_Val("new_robot(2)", new_robot(2)), [(1.0, 0.0), (0.0, 0.0), (1.0, 0.0)])]
_T_START = ("import numpy as np\n\n"
            "from robot import measure, navigate\n\n\n"
            "def tour(robot, goals):\n"
            "    # goals: the (x, y) of every goal in the order the robot drives to them\n"
            "    pose = (0.0, 0.0, 0.0)\n"
            "    log = []\n"
            "    for goal in goals:\n"
            "        poses = navigate.go_to(robot, pose, goal)\n"
            "        pose = ...\n"
            "        true_x, true_y, true_heading = robot[\"pose\"]\n"
            "        missed = ...\n"
            "        drift = ...\n"
            "        log.append((missed, drift))\n"
            "    return log\n")


def _t(pose: str = "poses[-1]", missed: str = "np.linalg.norm([goal[0] - true_x, goal[1] - true_y])",
       drift: str = 'measure.off(pose, robot["pose"])[0]') -> str:
    return (_T_START.replace("pose = ...", f"pose = {pose}").replace("missed = ...", f"missed = {missed}")
            .replace("drift = ...", f"drift = {drift}"))


_T = _t()
_T_RESTART = _t(pose="poses[0]")
_T_ESTIMATE = _t(missed="np.linalg.norm([goal[0] - pose[0], goal[1] - pose[1]])")
_T_DEGREES = _t(drift='measure.off(pose, robot["pose"])[1]')
_T_PAIR = _t(drift='measure.off(pose, robot["pose"])')

EXERCISES = {
    "steer": FunctionBox(
        name="steer",
        picture=steer_picture,
        function="steer",
        names={},
        start=_S_START,
        solution=_S,
        show=_show,
        visible=S_CASES[:1],
        hidden=S_CASES[1:],
        first=[_DOTS],
        save_as=("robot", "controller"),
        mistakes=[
            Mistake("swap", wrong=_S_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: your robot turns away from the goal. A goal on the left gives a positive `error` and a positive `turn`, and to turn left the right wheel has to go faster. Which wheel gets `forward` plus a part of `turn`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot draait van het doel weg. Een doel aan de linkerkant geeft een positieve `error` en een positieve `turn`, en om naar links te draaien moet het rechterwiel sneller. Welk wiel krijgt `forward` plus een deel van `turn`?"),
            Mistake("bearing", wrong=_S_BEARING, state="almost",
                    en="Almost: right for a robot that faces along the x axis. But `{call}` gives {got}, and it should give {want}: your `turn` follows `bearing`, the direction of the goal from the robot, even when the goal already lies straight ahead of the robot. Which of the names says how far the goal lies beside the heading?",
                    nl="Bijna: goed voor een robot in de richting van de x-as. Maar `{call}` geeft {got}, en het moet {want} zijn: je `turn` volgt `bearing`, de richting van het doel vanaf de robot, ook als het doel al recht voor de robot ligt. Welke naam zegt hoe ver het doel naast de koers ligt?"),
            Mistake("no-gain", wrong=_S_NO_GAIN,
                    en="`{call}` gives {got}, and it should give {want}: your robot turns one radian per second for every radian of `error`. How much does `TURN_GAIN` say it should turn?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot draait één radiaal per seconde voor elke radiaal `error`. Hoeveel moet de robot volgens `TURN_GAIN` draaien?"),
            Mistake("whole-width", wrong=_S_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your robot turns twice as fast as `turn` says. Each wheel is `sim.WIDTH / 2` from the middle of the robot. What does `(right - left) / sim.WIDTH` give with your speeds?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot draait twee keer zo snel als `turn` zegt. Elk wiel staat `sim.WIDTH / 2` van het midden van de robot. Wat geeft `(right - left) / sim.WIDTH` met je snelheden?"),
            Mistake("no-module", error=_name_error("WIDTH"),
                    en="Python does not know `WIDTH` by itself here: the first lines import the module `sim`, so the width is `sim.WIDTH`. Is that how your code writes it?",
                    nl="Python kent `WIDTH` hier niet los: de eerste regels importeren de module `sim`, en de breedte heet `sim.WIDTH`. Schrijft je code de breedte zo?"),
            _NO_SIM,
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `turn` the heading error times `TURN_GAIN`, and do the wheels get `forward` minus and plus `turn` times half the width?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `turn` de koersfout keer `TURN_GAIN`, en krijgen de wielen `forward` min en plus `turn` keer de halve breedte?"},
            "almost": {"en": "Right for the pose the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function work for any pose and goal?",
                       "nl": "Goed voor de pose van het begin. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke pose en elk doel?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two speeds. Does it still end with `return (left, right)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee snelheden zijn. Eindigt je functie nog met `return (left, right)`?"},
            "empty": {"en": "Replace the three `...`: `turn`, from the heading error, and the speeds `left` and `right` of the two wheels.",
                      "nl": "Vervang de drie `...`: `turn`, uit de koersfout, en de snelheden `left` en `right` van de twee wielen."},
            "correct": {"en": "Right in all {n} cases. Your `steer` is now in your project, as `{saved}`. In the picture: which goal takes your robot the longest?",
                        "nl": "Goed in alle {n} gevallen. Je `steer` staat nu in je project, als `{saved}`. In de afbeelding: bij welk doel doet je robot er het langst over?"},
            "kept": _kept("steer"),
        },
    ),
    "go_to": FunctionBox(
        name="go_to",
        picture=go_to_picture,
        function="go_to",
        names={},
        start=_G_START,
        solution=_G,
        show=_show,
        visible=G_CASES[:1],
        hidden=G_CASES[1:],
        first=[_DOTS],
        save_as=("robot", "navigate"),
        mistakes=[
            Mistake("reversed", wrong=_G_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your robot stops at once, since the goal is still far away. The loop should stop when the robot is close. Which way round does the comparison of `distance` and `CLOSE` go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot stopt meteen, want het doel is nog ver weg. De loop hoort te stoppen als de robot dichtbij is. Welke kant op gaat de vergelijking van `distance` en `CLOSE`?"),
            Mistake("never", wrong=_G_NEVER,
                    en="`{call}` gives {got}, and it should give {want}: your robot never stops and drives on for 20 seconds. `distance` is never exactly 0.05. What should be true of `distance` for the robot to stop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot stopt nooit en rijdt 20 seconden door. `distance` is nooit precies 0,05. Wat moet er voor `distance` gelden om te stoppen?"),
            Mistake("truth", wrong=_G_TRUTH,
                    en="`{call}` gives {got}, and it should give {want}: your controller steers by `robot[\"pose\"]`, where the robot really is. A real robot never knows that; it only has its odometry. Which pose does the robot know?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regelaar stuurt op `robot[\"pose\"]`, de echte plek van de robot. Een echte robot weet deze plek nooit; de robot heeft alleen de odometry. Welke pose kent de robot?"),
            Mistake("order", error=lambda e: isinstance(e, ValueError) and "unpack" in str(e),
                    en="Python cannot unpack a value into names here: `controller.steer` unpacks its first argument into `x`, `y` and `heading`, and its second into `goal_x` and `goal_y`. In which order does your code give it `pose` and `goal`?",
                    nl="Python kan een waarde hier niet uitpakken in namen: `controller.steer` pakt het eerste argument uit in `x`, `y` en `heading`, en het tweede in `goal_x` en `goal_y`. In welke volgorde geeft je code `pose` en `goal` mee?"),
            Mistake("no-module", error=_name_error("steer", "move", "update"),
                    en="Python does not know `steer` by itself here: the first lines import the module `controller`, so your function is `controller.steer`. Is that how your code calls it?",
                    nl="Python kent `steer` hier niet los: de eerste regels importeren de module `controller`, en je functie heet `controller.steer`. Roept je code de functie zo aan?"),
            _NO_SIM,
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the loop stop as soon as `distance` is below `CLOSE`, and take the speeds of every step from `controller.steer(pose, goal)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Stopt de loop zodra `distance` onder `CLOSE` komt, en komen de snelheden van elke stap uit `controller.steer(pose, goal)`?"},
            "almost": {"en": "Right for the drive the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function work for any start and goal?",
                       "nl": "Goed voor de rit van het begin. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke start en elk doel?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of poses. Does it still end with `return poses`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst poses zijn. Eindigt je functie nog met `return poses`?"},
            "empty": {"en": "Replace the two `...`: when the loop stops, and the speeds that `controller.steer` gives for this pose.",
                      "nl": "Vervang de twee `...`: wanneer de loop stopt, en de snelheden van `controller.steer` voor deze pose."},
            "correct": {"en": "Right in all {n} cases. Your `go_to` is now in your project, as `{saved}`. In the picture: how far from the goal does your robot really stop?",
                        "nl": "Goed in alle {n} gevallen. Je `go_to` staat nu in je project, als `{saved}`. In de afbeelding: hoe ver van het doel stopt je robot echt?"},
            "kept": _kept("go_to"),
        },
    ),
    "tour": FunctionBox(
        name="tour",
        picture=tour_picture,
        function="tour",
        names={},
        start=_T_START,
        solution=_T,
        show=_show,
        visible=T_CASES[:1],
        hidden=T_CASES[1:],
        first=[_DOTS],
        save_as=("robot", "tour"),
        mistakes=[
            Mistake("restart", wrong=_T_RESTART,
                    en="`{call}` gives {got}, and it should give {want}: from the second goal on, your robot sets off with the pose it had before the drive. Which pose of `poses` says where the robot is once it stops?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: vanaf het tweede doel vertrekt je robot met de pose van voor de rit. Welke pose van `poses` zegt waar de robot staat als de robot stopt?"),
            Mistake("estimate", wrong=_T_ESTIMATE,
                    en="`{call}` gives {got}, and it should give {want}: your `missed` measures from the pose of the odometry, which always ends within 5 cm of the goal. How far is the robot really from the goal?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `missed` meet vanaf de pose van de odometry, en deze pose eindigt altijd binnen 5 cm van het doel. Hoe ver staat de robot echt van het doel?"),
            Mistake("degrees", wrong=_T_DEGREES,
                    en="`{call}` gives {got}, and it should give {want}: your `drift` is the difference of the headings in degrees, the second number `measure.off` gives back. Which of the two numbers is the distance in meters?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `drift` is het verschil van de koersen in graden, het tweede getal dat `measure.off` teruggeeft. Welk van de twee getallen is de afstand in meters?"),
            Mistake("pair", wrong=_T_PAIR,
                    en="`{call}` gives {got}, and it should give {want}: your `drift` is both numbers of `measure.off`, the meters and the degrees. The log keeps the meters only. How do you take the first number of a tuple?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `drift` bevat beide getallen van `measure.off`, de meters en de graden. Het logboek bewaart alleen de meters. Hoe neem je het eerste getal van een tuple?"),
            Mistake("no-module", error=_name_error("go_to", "off"),
                    en="Python does not know `go_to` or `off` by themselves here: the first lines import the modules `navigate` and `measure`, so the functions are `navigate.go_to` and `measure.off`. Is that how your code calls them?",
                    nl="Python kent `go_to` en `off` hier niet los: de eerste regels importeren de modules `navigate` en `measure`, en de functies heten `navigate.go_to` en `measure.off`. Roept je code de functies zo aan?"),
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every goal start from the last pose of the drive before it, and does the log get the meters from the true pose to the goal and from the odometry to the true pose?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Begint elk doel bij de laatste pose van de vorige rit, en krijgt het logboek de meters van de echte pose tot het doel en van de odometry tot de echte pose?"},
            "almost": {"en": "Right for the goals the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function work for any list of goals?",
                       "nl": "Goed voor de doelen van het begin. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke lijst doelen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list. Does it still end with `return log`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst zijn. Eindigt je functie nog met `return log`?"},
            "empty": {"en": "Replace the three `...`: the `pose` the robot stopped with, `missed` from the true pose to the goal, and `drift` from the odometry to the true pose.",
                      "nl": "Vervang de drie `...`: de `pose` waarmee de robot stopte, `missed` van de echte pose tot het doel, en `drift` van de odometry tot de echte pose."},
            "correct": {"en": "Right in all {n} cases. Your `tour` is now in your project, as `{saved}`. In the picture: how does the purple line grow from goal to goal?",
                        "nl": "Goed in alle {n} gevallen. Je `tour` staat nu in je project, als `{saved}`. In de afbeelding: hoe groeit de paarse lijn van doel tot doel?"},
            "kept": _kept("tour"),
        },
    ),
}

CASES = [
    ("steer", _S, "correct", None),
    ("steer", _S_START, "empty", None),
    ("steer", _S_START.replace("turn = ...", "turn = TURN_GAIN * error"), "wrong", "dots-left"),
    ("steer", _S_SWAP, "wrong", "swap"),
    ("steer", _S_FLIP, "wrong", "swap"),
    ("steer", _S_BEARING, "almost", "bearing"),
    ("steer", _S_NO_GAIN, "wrong", "no-gain"),
    ("steer", _S_WHOLE, "wrong", "whole-width"),
    ("steer", _S.replace("sim.WIDTH", "WIDTH"), "error", "no-module"),
    ("steer", _S.replace("from robot import sim", "from robot import simulator"), "error", "no-sim"),
    ("steer", _s(left="forward - turn * 0.1", right="forward + turn * 0.1"), "correct", None),
    ("steer", _s(left="forward - turn * sim.WIDTH * 0.5", right="turn * sim.WIDTH / 2 + forward"), "correct", None),
    ("go_to", _G, "correct", None),
    ("go_to", _G_START, "empty", None),
    ("go_to", _G_START.replace("if ...:", "if distance < CLOSE:"), "wrong", "dots-left"),
    ("go_to", _G_REVERSED, "wrong", "reversed"),
    ("go_to", _G_NEVER, "wrong", "never"),
    ("go_to", _G_TRUTH, "wrong", "truth"),
    ("go_to", _G_ORDER, "error", "order"),
    ("go_to", _g(speeds="steer(pose, goal)"), "error", "no-module"),
    ("go_to", _G.replace("from robot import controller, odometry, sim", "from robot import controller, odometer, sim"),
     "error", "no-sim"),
    ("go_to", _g(stop="distance <= CLOSE"), "correct", None),
    ("go_to", _G.replace("from robot import controller, odometry, sim",
                         "from robot import odometry, sim\nfrom robot.controller import steer")
     .replace("controller.steer(", "steer("), "correct", None),
    ("tour", _T, "correct", None),
    ("tour", _T_START, "empty", None),
    ("tour", _T_START.replace("pose = ...", "pose = poses[-1]"), "wrong", "dots-left"),
    ("tour", _T_RESTART, "wrong", "restart"),
    ("tour", _T_ESTIMATE, "wrong", "estimate"),
    ("tour", _T_DEGREES, "wrong", "degrees"),
    ("tour", _T_PAIR, "wrong", "pair"),
    ("tour", _t(drift='off(pose, robot["pose"])[0]'), "error", "no-module"),
    ("tour", _t(pose="poses[len(poses) - 1]", drift='measure.off(robot["pose"], pose)[0]'), "correct", None),
    ("tour", _t(missed="np.linalg.norm([true_x - goal[0], true_y - goal[1]])"), "correct", None),
]
