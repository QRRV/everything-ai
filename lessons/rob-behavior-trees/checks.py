# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-behavior-trees: a robot vacuum in a room of 4 by 3 m, with its dock at the left wall. It
cleans the room row by row at 0.25 m/s, uses 1% of its battery every second it drives, and charges 5% a second at the
dock. Ten times a second, its control picks one task: clean, go to the dock, charge, or stand still. Two ways to pick
it: a finite-state machine (step) and a behavior tree, built from small blocks with sequence and fallback. The learner
writes step and sequence, and adds a pause block to the tree. The figures of the idea, the slider over the time of the
run and the pictures of the learner's work. Nothing here is random: every run gives the same."""
import contextlib
import html
import io
import math
from dataclasses import dataclass
from functools import lru_cache

from everything_ai import yours
from everything_ai.check import FunctionBox, Mistake, _as_code, _copy

LANGS = ("en", "nl")

# --- the room, the robot and its battery -------------------------------------------------------------------------------

W, H = 4.0, 3.0           # the room is 4 m wide (x) and 3 m deep (y)
DOCK = (0.2, 1.5)         # where the robot stands when it is at its dock, against the left wall
RADIUS = 0.15             # the robot is round, 30 cm across
SPEED = 0.25              # it drives at 0.25 m/s, to clean and to go to the dock
DT = 0.1                  # its control picks a task ten times a second
STEPS = 1500              # a run lasts 150 s
LOW = 20                  # battery in percent: below this, go back to the dock
FULL = 100                # battery in percent: charging ends here
DRAIN = 1                 # tenths of a percent a step of driving: 1% a second
CHARGE = 5                # tenths of a percent a step of charging at the dock: 5% a second
ROWS = tuple(round(0.3 + 0.3 * i, 1) for i in range(9))   # the rows it cleans, 0.3 m apart: as wide as the robot
PAUSES = ((30.0, 40.0), (95.0, 100.0))   # the pause button is pressed from 30 to 40 s and from 95 to 100 s
STATES = ("clean", "dock", "charge")
TASKS = ("clean", "dock", "charge", "still")


def _path() -> tuple:
    """The corners of the path that cleans the room: along each row, the even ones to the right and the odd ones back."""
    out = []
    for i, y in enumerate(ROWS):
        a, b = (0.3, 3.7) if i % 2 == 0 else (3.7, 0.3)
        out += [(a, y), (b, y)]
    return tuple(out)


PATH = _path()
_LEGS = tuple(math.dist(a, b) for a, b in zip(PATH, PATH[1:]))
TOTAL = sum(_LEGS)        # 33.0 m: 9 rows of 3.4 m and 8 steps of 0.3 m between them


def point_at(s: float) -> tuple:
    """The point s meters along the path."""
    for (a, b), d in zip(zip(PATH, PATH[1:]), _LEGS):
        if s <= d + 1e-12:
            t = s / d
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        s -= d
    return PATH[-1]


def _toward(p, q, step: float) -> tuple:
    d = math.dist(p, q)
    if d <= step + 1e-12:
        return q
    return (p[0] + (q[0] - p[0]) * step / d, p[1] + (q[1] - p[1]) * step / d)


def at_dock(pos) -> bool:
    return math.dist(pos, DOCK) < 1e-9


# --- the course's blocks, state machine and tree --------------------------------------------------------------------------

def needs_charge(robot):
    if robot["battery"] < LOW or (robot["at_dock"] and robot["battery"] < FULL):
        return "success"
    return "failure"


def go_to_dock(robot):
    if robot["at_dock"]:
        return "success"
    robot["task"] = "dock"
    return "running"


def charge(robot):
    if robot["battery"] >= FULL:
        return "success"
    robot["task"] = "charge"
    return "running"


def clean(robot):
    robot["task"] = "clean"
    return "running"


def paused(robot):
    if robot["paused"]:
        return "success"
    return "failure"


def stand_still(robot):
    robot["task"] = "still"
    return "running"


def sequence(children, robot):
    for child in children:
        result = child(robot)
        if result != "success":
            return result
    return "success"


def fallback(children, robot):
    for child in children:
        result = child(robot)
        if result != "failure":
            return result
    return "failure"


def recharge(robot):
    return sequence([needs_charge, go_to_dock, charge], robot)


def tree(robot):
    return fallback([recharge, clean], robot)


def pause(robot):
    return sequence([paused, stand_still], robot)


def tree_with_pause(robot):
    return fallback([pause, recharge, clean], robot)


def step(state, robot):
    if state == "clean" and robot["battery"] < LOW:
        return "dock"
    if state == "dock" and robot["at_dock"]:
        return "charge"
    if state == "charge" and robot["battery"] >= FULL:
        return "clean"
    return state


# --- a run ---------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Moment:
    """One tenth of a second of a run: the robot's place, its battery in percent, whether the pause button is pressed,
    the task its control picked, the state of a state machine (None for a tree), and the direction it last drove."""
    k: int
    pos: tuple
    battery: float
    paused: bool
    task: str | None
    state: str | None
    heading: float


@dataclass(frozen=True)
class Run:
    """The moments of a run, how it ended ("time", or "bad" when a state machine gave something that is not one of its
    states), and that value."""
    moments: tuple
    end: str
    bad: object = None


class _Bad(Exception):
    def __init__(self, value):
        super().__init__("not a state")
        self.value = value


def _pressed(t: float, pauses) -> bool:
    return any(a <= t + 1e-9 < b for a, b in pauses)


def run(decide, pauses=(), steps: int = STEPS) -> Run:
    """A run from the dock with a full battery. decide(robot, k) gives the task of step k, and a state machine's state
    after it, from the robot as a dict: its battery, whether it is at the dock and whether the pause button is pressed."""
    pos, tenths, s, heading = DOCK, 10 * FULL, 0.0, 0.0
    out = []
    for k in range(steps + 1):
        robot = {"battery": tenths / 10, "at_dock": at_dock(pos), "paused": _pressed(k * DT, pauses)}
        try:
            task, state = decide(dict(robot), k)
        except _Bad as bad:
            out.append(Moment(k, pos, tenths / 10, robot["paused"], None, None, heading))
            return Run(tuple(out), "bad", bad.value)
        task = task if task in TASKS else None
        out.append(Moment(k, pos, tenths / 10, robot["paused"], task, state, heading))
        if k == steps:
            break
        before = pos
        if task in ("clean", "dock") and tenths > 0:
            if task == "dock":
                if not at_dock(pos):
                    pos = _toward(pos, DOCK, SPEED * DT)
                    tenths -= DRAIN
            elif s < TOTAL:
                target = point_at(s)
                if math.dist(pos, target) > 1e-9:
                    pos = _toward(pos, target, SPEED * DT)
                else:
                    s = min(s + SPEED * DT, TOTAL)
                    pos = point_at(s)
                tenths -= DRAIN
        elif task == "charge" and at_dock(pos):
            tenths = min(tenths + CHARGE, 10 * FULL)
        if math.dist(before, pos) > 1e-9:
            heading = math.atan2(pos[1] - before[1], pos[0] - before[0])
    return Run(tuple(out), "time")


def by_machine(step_):
    """decide() for a run with a state machine: step_ moves the state, which starts at "clean", and the state is the
    task."""
    now = ["clean"]

    def decide(robot, k):
        state = step_(now[0], robot)
        if not isinstance(state, str) or state not in STATES:
            raise _Bad(state)
        now[0] = state
        return state, state
    return decide


def by_tree(tree_):
    """decide() for a run with a behavior tree: tree_ is ticked once a step, and its blocks set robot["task"]."""
    def decide(robot, k):
        tree_(robot)
        return robot.get("task"), None
    return decide


@lru_cache(maxsize=None)
def course_run(which: str = "tree") -> Run:
    """The course's runs: "tree" and "machine" give the same run; "pause" is the tree with the pause block, with the
    button pressed from 30 to 40 s and from 95 to 100 s."""
    if which == "machine":
        return run(by_machine(step))
    if which == "pause":
        return run(by_tree(tree_with_pause), PAUSES)
    return run(by_tree(tree))


def changes(moments) -> list:
    """(k, task) at the start and at every change of task."""
    out = []
    for m in moments:
        if not out or out[-1][1] != m.task:
            out.append((m.k, m.task))
    return out


def first_step(moments, task: str) -> int | None:
    return next((m.k for m in moments if m.task == task), None)


def last_move(moments) -> int | None:
    """The last step at which the robot is somewhere else than a step before, or None when it never moves."""
    last = None
    for a, b in zip(moments, moments[1:]):
        if math.dist(a.pos, b.pos) > 1e-9:
            last = b.k
    return last


def empty_step(moments) -> int | None:
    return next((m.k for m in moments if m.battery <= 0), None)


def switches(moments) -> int:
    return sum(1 for a, b in zip(moments, moments[1:]) if a.task != b.task)


def honored(moments, pauses=PAUSES) -> int:
    """In how many of the pauses the robot stands still from start to end."""
    out = 0
    for a, b in pauses:
        ms = [m for m in moments if a <= m.k * DT + 1e-9 < b]
        if ms and all(m.task == "still" for m in ms) and all(math.dist(ms[0].pos, m.pos) < 1e-9 for m in ms):
            out += 1
    return out


def same_run(mine: Run, theirs: Run) -> bool:
    return mine.end == theirs.end and len(mine.moments) == len(theirs.moments) and all(
        p.task == q.task and abs(p.battery - q.battery) < 1e-9 and math.dist(p.pos, q.pos) < 1e-6
        for p, q in zip(mine.moments, theirs.moments))


# --- words and numbers for the text --------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_CODE = "font-family:var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 4.66, 0.3, 6; a decimal comma in Dutch."""
    out = f"{round(float(x), digits) + 0.0:g}"
    out = "0" if out == "-0" else out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def one(x: float, lang: str) -> str:
    """A number with one decimal: 19.9, 7.0, 100.0."""
    out = f"{float(x):.1f}"
    return out.replace(".", ",") if lang == "nl" else out


def meters(x: float, lang: str) -> str:
    out = f"{float(x):.2f}"
    return out.replace(".", ",") if lang == "nl" else out


def seconds(k: int, lang: str) -> str:
    """The time of step k in seconds, with one decimal: 80.1, 93.0."""
    return one(k * DT, lang)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


ROLE = {"clean": "group-2", "dock": "group-1", "charge": "group-4", "still": "ink-3"}   # the color of each task
TASK_WORDS = {
    "en": {"clean": "clean", "dock": "go to the dock", "charge": "charge", "still": "stand still", None: "no task"},
    "nl": {"clean": "schoonmaken", "dock": "naar het laadstation", "charge": "laden", "still": "stilstaan",
           None: "geen taak"},
}
DOING = {
    "en": {"clean": "cleaning", "dock": "going to the dock", "charge": "charging", "still": "standing still",
           None: "without a task"},
    "nl": {"clean": "aan het schoonmaken", "dock": "op weg naar het laadstation", "charge": "aan het laden",
           "still": "stil", None: "zonder taak"},
}


def _svg(w_: float, h_: float, alt: str, body: str) -> str:
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{round(w_)}px)"><svg viewBox="0 0 {round(w_)} {round(h_)}" aria-hidden="true" '
            f'style="width:100%;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{body}'
            f'</svg></figure>')


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "",
          code: bool = False) -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    style += f";{_CODE}" if code else ""
    return f'<text x="{round(x, 1)}" y="{round(y, 1)}" style="{style}">{html.escape(s)}</text>'


def _title(s: str) -> str:
    return _text(4, 16, s, 13.5, "ink", weight="600")


# --- drawing: the battery over time, with the task under it -----------------------------------------------------------

_LEFT, _RIGHT, _PH = 34.0, 320.0, 104.0


def _tx(t: float) -> float:
    return round(_LEFT + (_RIGHT - _LEFT) * t / (STEPS * DT), 1)


def _by(b: float, top: float) -> float:
    return round(top + _PH * (1 - b / FULL), 1)


def _simplified(points) -> list:
    """The points without the ones in the middle of a straight stretch, so a long run stays a short drawing."""
    out = []
    for p in points:
        if len(out) >= 2:
            a, b = out[-2], out[-1]
            cross = (b[0] - a[0]) * (p[1] - b[1]) - (b[1] - a[1]) * (p[0] - b[0])
            dot = (b[0] - a[0]) * (p[0] - b[0]) + (b[1] - a[1]) * (p[1] - b[1])
            if abs(cross) < 1e-6 and dot >= 0:
                out[-1] = p
                continue
        if not out or p != out[-1]:
            out.append(p)
    return out


def _line(points, role: str, width: float = 2.0, dashed: bool = False, opacity: float = 1.0, cap: str = "round") -> str:
    pts = _simplified([(round(a, 1), round(b, 1)) for a, b in points])
    if len(pts) < 2:
        return ""
    dash = ";stroke-dasharray:4 3" if dashed else ""
    fade = f";stroke-opacity:{opacity}" if opacity < 1 else ""
    return (f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" style="fill:none;stroke:var(--ea-{role});'
            f'stroke-width:{width};stroke-linecap:{cap};stroke-linejoin:round{dash}{fade}"/>')


def _strip(moments, y: float, h: float = 12.0) -> str:
    """The task at every moment as a colored band: one rectangle for each stretch with the same task."""
    out = []
    parts = changes(moments)
    for i, (k, task) in enumerate(parts):
        nxt = parts[i + 1][0] if i + 1 < len(parts) else moments[-1].k + 1
        if task is None:
            continue
        x0, x1 = _tx(k * DT), _tx(min(nxt, STEPS) * DT)
        out.append(f'<rect x="{x0}" y="{y}" width="{max(round(x1 - x0, 1), 0.8)}" height="{h}" '
                   f'style="fill:var(--ea-{ROLE[task]})"/>')
    return "".join(out)


CHART_TEXT = {
    "en": {"battery": "battery in %", "pause": "pause", "time": "s"},
    "nl": {"battery": "batterij in %", "pause": "pauze", "time": "s"},
}


def run_svg(moments, lang: str, title: str, alt: str, role: str = "ink", course=None, pauses=(), legend=None) -> str:
    """The battery over the run as a line, the task of every moment in a band under it, and the legend of the tasks.
    With course, the course's battery dashed behind it; with pauses, the pauses shaded."""
    lang = _lang(lang)
    t = CHART_TEXT[lang]
    top = 44.0 if title else 22.0
    band = top + _PH + 6
    out = [_title(title) if title else "", _text(_LEFT, top - 8, t["battery"], 11, "ink-3")]
    for a, b in pauses:
        x0, x1 = _tx(a), _tx(b)
        out.append(f'<rect x="{x0}" y="{top}" width="{round(x1 - x0, 1)}" height="{round(_PH + 18, 1)}" '
                   f'style="fill:var(--ea-ink-3);fill-opacity:0.14"/>'
                   + _text((x0 + x1) / 2, top + 12, t["pause"], 11, "ink-2", "middle"))
    for b in (0, 50, 100):
        y = _by(b, top)
        out.append(f'<line x1="{_LEFT}" y1="{y}" x2="{_RIGHT}" y2="{y}" style="stroke:var(--ea-line);stroke-width:1"/>'
                   + _text(_LEFT - 5, y + 4, str(b), 11, "ink-3", "end"))
    y = _by(LOW, top)
    out.append(f'<line x1="{_LEFT}" y1="{y}" x2="{_RIGHT}" y2="{y}" style="stroke:var(--ea-ink-3);stroke-width:1;'
               f'stroke-dasharray:4 3"/>' + _text(_LEFT - 5, y + 4, str(LOW), 11, "ink-3", "end"))
    if course is not None:
        out.append(_line([(_tx(m.k * DT), _by(m.battery, top)) for m in course], "ink-3", 1.6, dashed=True))
    out.append(_line([(_tx(m.k * DT), _by(m.battery, top)) for m in moments], role, 2.2))
    out.append(_strip(moments, band))
    for s in range(0, 151, 30):
        last = s == STEPS // 10
        out.append(_text(326 if last else _tx(s), band + 26, f"{s} {t['time']}" if last else str(s), 11, "ink-3",
                         "end" if last else "middle"))
    tasks = legend if legend is not None else [x for x in TASKS if any(m.task == x for m in moments)]
    x, y = 8.0, band + 46
    for task in tasks:
        label = TASK_WORDS[lang][task]
        out.append(f'<rect x="{x}" y="{y - 9}" width="14" height="10" style="fill:var(--ea-{ROLE[task]})"/>'
                   + _text(x + 19, y, label, 11, "ink-2"))
        x += 19 + 5.9 * len(label) + 14
    return _svg(328, band + 54, alt, "".join(out))


# --- drawing: the room from above ----------------------------------------------------------------------------------------

_SCALE, _MX, _MY = 70.0, 26.0, 26.0   # pixels a meter, and the margins left and top


def _rx(x: float) -> float:
    return round(_MX + x * _SCALE, 1)


def _ry(y: float, top: float) -> float:
    return round(top + (H - y) * _SCALE, 1)


def room_svg(moments, k: int, lang: str, title: str, alt: str) -> str:
    """The room from above at step k: the floor cleaned so far, the trail in the color of each task, the dock and the
    robot."""
    lang = _lang(lang)
    top = 26.0 if title else 8.0
    out = [_title(title) if title else "",
           f'<rect x="{_rx(0)}" y="{_ry(H, top)}" width="{W * _SCALE}" height="{H * _SCALE}" style="fill:none;'
           f'stroke:var(--ea-data);stroke-width:3"/>']
    for m in range(0, 5):
        out.append(_text(_rx(m), _ry(0, top) + 15, num(m, lang), 11, "ink-3", "middle"))
    for m in range(0, 4):
        out.append(_text(_MX - 6, _ry(m, top) + 4, num(m, lang), 11, "ink-3", "end"))
    ms = moments[:k + 1]
    stretches, i = [], 0
    while i < len(ms):
        j = i
        while j + 1 < len(ms) and ms[j + 1].task == ms[i].task:
            j += 1
        stretches.append((ms[i].task, [m.pos for m in ms[i:min(j + 2, len(ms))]]))
        i = j + 1
    for task, pts in stretches:   # the floor it cleaned: a band as wide as the robot
        if task == "clean":
            out.append(_line([(_rx(a), _ry(b, top)) for a, b in pts], "group-2", round(2 * RADIUS * _SCALE, 1),
                             opacity=0.16, cap="butt"))
    for task, pts in stretches:
        if task in ("clean", "dock"):
            out.append(_line([(_rx(a), _ry(b, top)) for a, b in pts], ROLE[task], 1.8))
    dock_label = {"en": "dock", "nl": "laadstation"}[lang]
    out.append(f'<rect x="{_rx(0)}" y="{_ry(DOCK[1] + 0.22, top)}" width="5" height="{round(0.44 * _SCALE, 1)}" '
               f'style="fill:var(--ea-ink-2)"/>' + _text(_rx(0.08), _ry(DOCK[1] + 0.3, top), dock_label, 11, "ink-2"))
    m = ms[-1]
    x, y = m.pos
    role = ROLE.get(m.task, "ink-3") if m.task else "ink-3"
    cx, cy, r = _rx(x), _ry(y, top), round(RADIUS * _SCALE, 1)
    hx, hy = _rx(x + RADIUS * math.cos(m.heading)), _ry(y + RADIUS * math.sin(m.heading), top)
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:var(--ea-page);fill-opacity:0.8;stroke:var(--ea-{role});'
               f'stroke-width:2"/><line x1="{cx}" y1="{cy}" x2="{hx}" y2="{hy}" style="stroke:var(--ea-{role});'
               f'stroke-width:2;stroke-linecap:round"/>')
    return _svg(_rx(W) + 8, _ry(0, top) + 22, alt, "".join(out))


# --- drawing: the state machine and the tree ------------------------------------------------------------------------------

def _arrow_head(x, y, dx, dy, role: str = "ink-3") -> str:
    """A small arrow head at (x, y), pointing in the direction (dx, dy)."""
    n = math.hypot(dx, dy) or 1.0
    ux, uy = dx / n, dy / n
    a = (round(x - 7 * ux + 4 * uy, 1), round(y - 7 * uy - 4 * ux, 1))
    b = (round(x - 7 * ux - 4 * uy, 1), round(y - 7 * uy + 4 * ux, 1))
    return f'<polygon points="{x},{y} {a[0]},{a[1]} {b[0]},{b[1]}" style="fill:var(--ea-{role})"/>'


_BOX = {"clean": (4.0, 92.0), "dock": (120.0, 208.0), "charge": (236.0, 324.0)}


def machine_svg(lang: str, title: str, alt: str) -> str:
    """The state machine: three states in a row, the transitions between them with their tests, and where it starts."""
    top, h = 54.0, 30.0
    mid = top + h / 2
    out = [_title(title), _text(4, top - 8, "start", 11, "ink-3"),
           f'<line x1="48" y1="28" x2="48" y2="{top - 2}" style="stroke:var(--ea-ink-3);stroke-width:1.4"/>'
           + _arrow_head(48, top, 0, 1)]
    for state, (x0, x1) in _BOX.items():
        out.append(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{h}" rx="5" style="fill:var(--ea-page);'
                   f'stroke:var(--ea-{ROLE[state]});stroke-width:2"/>'
                   + _text((x0 + x1) / 2, mid + 4, state, 12, "ink", "middle", code=True))
    for a, b, test in (("clean", "dock", "battery < LOW"), ("dock", "charge", "at_dock")):
        x0, x1 = _BOX[a][1], _BOX[b][0]
        out.append(f'<line x1="{x0}" y1="{mid}" x2="{x1 - 2}" y2="{mid}" style="stroke:var(--ea-ink-3);stroke-width:1.4"/>'
                   + _arrow_head(x1, mid, 1, 0) + _text((x0 + x1) / 2, top - 8, test, 11, "ink-2", "middle", code=True))
    low = top + h + 24
    out.append(f'<polyline points="280,{top + h} 280,{low} 48,{low} 48,{top + h + 2}" style="fill:none;'
               f'stroke:var(--ea-ink-3);stroke-width:1.4"/>' + _arrow_head(48, top + h, 0, -1)
               + _text(164, low + 16, "battery >= FULL", 11, "ink-2", "middle", code=True))
    return _svg(328, low + 24, alt, "".join(out))


# the blocks of the tree: (kind, x of the middle, y of the top); kind "?" is a fallback, "→" a sequence
NODES = {
    "tree": ("?", 209.0, 30.0),
    "recharge": ("→", 129.0, 82.0),
    "clean": ("task", 290.0, 82.0),
    "needs_charge": ("condition", 50.0, 136.0),
    "go_to_dock": ("task", 148.0, 136.0),
    "charge": ("task", 228.0, 136.0),
}
EDGES = (("tree", "recharge"), ("tree", "clean"), ("recharge", "needs_charge"), ("recharge", "go_to_dock"),
         ("recharge", "charge"))
_NH = 22.0


def _width(name: str) -> float:
    kind = NODES[name][0]
    return _NH if kind in ("?", "→") else round(6.7 * len(name) + 14, 1)


def tick(robot) -> tuple:
    """What each block of the course's tree gives at one tick, for the blocks that are ticked, and the task it sets."""
    r = dict(robot)
    got = {}

    def leaf(name, fn):
        got[name] = fn(r)
        return got[name]

    def recharge_():
        for name, fn in (("needs_charge", needs_charge), ("go_to_dock", go_to_dock), ("charge", charge)):
            if leaf(name, fn) != "success":
                got["recharge"] = got[name]
                return got[name]
        got["recharge"] = "success"
        return "success"

    result = recharge_()
    if result == "failure":
        result = leaf("clean", clean)
    got["tree"] = result
    return got, r.get("task")


TREE_TEXT = {
    "en": {"legend": "?  fallback     →  sequence", "dashed": "dashed: not ticked"},
    "nl": {"legend": "?  fallback     →  sequence", "dashed": "gestreept: niet aan de beurt"},
}


def tree_svg(lang: str, title: str, alt: str, got: dict | None = None, task: str | None = None) -> str:
    """The behavior tree of the robot vacuum: the fallback at the top, the sequence recharge with its three blocks, and
    clean. With got, what each block gave at one tick: blocks that were not ticked are dashed, and the task the robot
    gets is filled in its color."""
    lang = _lang(lang)
    shift = 0.0 if title else -22.0
    out = [_title(title) if title else ""]
    for a, b in EDGES:
        _, xa, ya = NODES[a]
        _, xb, yb = NODES[b]
        style = "stroke:var(--ea-ink-3);stroke-width:1.3"
        if got is not None and b not in got:
            style += ";stroke-dasharray:3 3"
        out.append(f'<line x1="{xa}" y1="{ya + _NH + shift}" x2="{xb}" y2="{yb + shift}" style="{style}"/>')
    for name, (kind, x, y) in NODES.items():
        y += shift
        w = _width(name)
        ticked = got is None or name in got
        stroke = "ink-2" if ticked else "ink-3"
        dash = "" if ticked else ";stroke-dasharray:3 3"
        fill = "fill:var(--ea-page)"
        if got is not None and kind == "task" and name in got and task in TASKS and name == _TASK_BLOCK.get(task):
            stroke, fill = ROLE[task], f"fill:var(--ea-{ROLE[task]});fill-opacity:0.22"
        rx = 11 if kind == "condition" else 4
        out.append(f'<rect x="{round(x - w / 2, 1)}" y="{y}" width="{w}" height="{_NH}" rx="{rx}" style="{fill};'
                   f'stroke:var(--ea-{stroke});stroke-width:1.6{dash}"/>')
        if kind in ("?", "→"):
            out.append(_text(x, y + 16, kind, 13, "ink" if ticked else "ink-3", "middle", "600", code=True)
                       + _text(x + 15, y + 15, name, 11.5, "ink-2" if ticked else "ink-3", code=True))
            if got is not None and name in got:
                out.append(_text(x + 22 + 6.9 * len(name), y + 15, got[name], 11, "ink-2", code=True))
        else:
            out.append(_text(x, y + 15, name, 11, "ink" if ticked else "ink-3", "middle", code=True))
            if got is not None and name in got:
                out.append(_text(x, y + _NH + 14, got[name], 11, "ink-2", "middle", code=True))
    t = TREE_TEXT[lang]
    y = 136 + _NH + shift + (36 if got is not None else 22)
    out.append(_text(4, y, t["legend"], 11, "ink-2", code=True))
    if got is not None:
        out.append(_text(324, y, t["dashed"], 11, "ink-3", "end"))
    return _svg(328, y + 8, alt, "".join(out))


_TASK_BLOCK = {"clean": "clean", "dock": "go_to_dock", "charge": "charge"}


# --- the figures of the idea ---------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"machine": "A state machine with three states",
           "alt_machine": "A diagram with three boxes in a row, the states clean, dock and charge. An arrow marked start "
                          "points to clean. An arrow from clean to dock is marked battery < LOW, an arrow from dock to "
                          "charge is marked at_dock, and an arrow from charge back to clean, under the boxes, is marked "
                          "battery >= FULL.",
           "tree": "The same as a behavior tree",
           "alt_tree": "A tree. At the top, the fallback tree, drawn as a question mark. Its first child is the sequence "
                       "recharge, drawn as an arrow, with three children: needs_charge, go_to_dock and charge. Its second "
                       "child is clean.",
           "run": "150 s of the robot vacuum",
           "alt_run": "A chart of the battery over 150 s, with the task under it. The battery drops from 100% while the "
                      "robot cleans and goes below 20% at {low} s. On the way to the dock, it drops to {arrive}%; at the "
                      "dock, it climbs back to 100% by {full} s. Then it drops again while the robot drives back and "
                      "cleans on, to {end}% at 150 s."},
    "nl": {"machine": "Een state machine met drie states",
           "alt_machine": "Een schema met drie vakken op een rij, de states clean, dock en charge. Een pijl met start "
                          "wijst naar clean. Bij de pijl van clean naar dock staat battery < LOW, en bij de pijl van "
                          "dock naar charge staat at_dock. Onder de vakken loopt een pijl van charge terug naar clean, "
                          "met battery >= FULL.",
           "tree": "Hetzelfde als behavior tree",
           "alt_tree": "Een boom. Bovenaan de fallback tree, getekend als een vraagteken. Het eerste kind is de sequence "
                       "recharge, getekend als een pijl, met drie kinderen: needs_charge, go_to_dock en charge. Het tweede "
                       "kind is clean.",
           "run": "150 s robotstofzuiger",
           "alt_run": "Een grafiek van de batterij in 150 s, met de taak eronder. Eerst zakt de batterij vanaf 100% bij "
                      "het schoonmaken; op {low} s is de batterij onder 20%. Op weg naar het laadstation zakt de batterij "
                      "verder tot {arrive}%, en bij het laadstation stijgt de batterij tot {full} s weer naar 100%. "
                      "Daarna zakt de batterij opnieuw: de robot rijdt terug en maakt verder schoon, tot {end}% op 150 s."},
}


def facts(which: str = "tree") -> dict:
    """The moments of a run the text names: when the battery drops below LOW, when the robot reaches the dock and with
    how much, when it is full again, and its battery at the end."""
    ms = course_run(which).moments
    low = first_step(ms, "dock")
    dock = first_step(ms, "charge")
    full = next(m.k for m in ms if m.k > dock and m.task != "charge" and m.task != "still")
    return {"low": low, "dock": dock, "arrive": ms[dock].battery, "full": full, "end": ms[-1].battery,
            "at_low": ms[low].pos, "low_battery": ms[low].battery,
            "back": next(m.k for m in ms if m.k > full and math.dist(m.pos, ms[low].pos) < 1e-9)}


def machine_html(lang: str) -> str:
    """The figure of the state machine."""
    t = IDEA_TEXT[_lang(lang)]
    return machine_svg(_lang(lang), t["machine"], t["alt_machine"])


def tree_html(lang: str) -> str:
    """The figure of the behavior tree."""
    t = IDEA_TEXT[_lang(lang)]
    return tree_svg(_lang(lang), t["tree"], t["alt_tree"])


def run_html(lang: str) -> str:
    """The figure of the run that the state machine and the tree both give."""
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    f = facts()
    alt = t["alt_run"].format(low=seconds(f["low"], lang), arrive=one(f["arrive"], lang), full=seconds(f["full"], lang),
                              end=one(f["end"], lang))
    return run_svg(course_run("tree").moments, lang, t["run"], alt)


def idea_html(lang: str) -> str:
    """The figures of the idea: the state machine, the tree, and the run they both give."""
    return machine_html(lang) + tree_html(lang) + run_html(lang)


# --- the slider over the time of the run -----------------------------------------------------------------------------

TIMES = tuple(range(0, STEPS // 10 + 1))   # every second, from 0 to 150 s

EXPLORE_TEXT = {
    "en": {"room": "At {t} s",
           "alt_room": "The room from above, {t} s after the start: the floor cleaned so far, the trail, the dock at the "
                       "left wall, and the robot.",
           "tree": "The tick at {t} s",
           "alt_tree": "The behavior tree at {t} s, with what each block gives at this tick; the blocks that are not "
                       "ticked are dashed.",
           "head": "**{t} s**: the battery is at {b}%.",
           "clean": "{head} `needs_charge` fails: {why}. The sequence stops there and fails, so the fallback ticks "
                    "`clean`, which gives `\"running\"`: the robot cleans.",
           "dock": "{head} `needs_charge` succeeds: the battery is below 20%. `go_to_dock` gives `\"running\"`: the robot "
                   "drives to the dock. The sequence stops there and gives `\"running\"`, and so does the fallback: "
                   "`clean` is not ticked.",
           "charge": "{head} `needs_charge` succeeds: {why}. `go_to_dock` succeeds, since the robot is at the dock, and "
                     "`charge` gives `\"running\"`: 5% a second. `clean` is not ticked.",
           "why_low": "the battery is below 20%",
           "why_dock": "the robot is at the dock, and the battery is not full yet",
           "why_fine": "the battery is not below 20%, and the robot is not charging at the dock",
           "why_full": "the robot is at the dock, but the battery is full"},
    "nl": {"room": "Op {t} s",
           "alt_room": "De kamer van boven, {t} s na de start: de vloer tot nu toe schoongemaakt, het spoor, het "
                       "laadstation aan de linkermuur, en de robot.",
           "tree": "De tick op {t} s",
           "alt_tree": "De behavior tree op {t} s, met wat elk blok bij deze tick teruggeeft; de blokken buiten deze "
                       "tick zijn gestreept.",
           "head": "**{t} s**: de batterij staat op {b}%.",
           "clean": "{head} `needs_charge` faalt: {why}. De sequence stopt daar en faalt, en de fallback gaat verder "
                    "met `clean`: dat blok geeft `\"running\"`, en de robot maakt schoon.",
           "dock": "{head} `needs_charge` slaagt: de batterij is onder 20%. `go_to_dock` geeft `\"running\"`: de robot "
                   "rijdt naar het laadstation. De sequence stopt daar en geeft `\"running\"`, net als de fallback: "
                   "`clean` komt niet aan de beurt.",
           "charge": "{head} `needs_charge` slaagt: {why}. `go_to_dock` slaagt, want de robot staat bij het laadstation, "
                     "en `charge` geeft `\"running\"`: 5% per seconde. `clean` komt niet aan de beurt.",
           "why_low": "de batterij is onder 20%",
           "why_dock": "de robot staat bij het laadstation, en de batterij is nog niet vol",
           "why_fine": "de batterij is niet onder 20%, en de robot staat niet te laden bij het laadstation",
           "why_full": "de robot staat bij het laadstation, en de batterij is al vol"},
}


def _step_of(v) -> int:
    """The slider's value in seconds as a step of the run."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return 0
    if not math.isfinite(v):
        return 0
    return int(min(max(round(v), 0), STEPS // 10)) * 10


def robot_at(k: int) -> dict:
    """The dict the tree gets at step k of the course's run."""
    m = course_run("tree").moments[k]
    return {"battery": m.battery, "at_dock": at_dock(m.pos), "paused": m.paused}


def said(k: int, lang: str) -> str:
    """The sentence under the slider at step k."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    robot = robot_at(k)
    got, task = tick(robot)
    head = t["head"].format(t=seconds(k, lang), b=one(robot["battery"], lang))
    if task == "dock":
        return t["dock"].format(head=head)
    if task == "charge":
        why = t["why_low"] if robot["battery"] < LOW else t["why_dock"]
        return t["charge"].format(head=head, why=why)
    why = t["why_full"] if robot["at_dock"] else t["why_fine"]
    return t["clean"].format(head=head, why=why)


def time_frame(v, lang: str) -> tuple:
    """For the slider: the room at v seconds, the tick of the tree at that moment, and the sentence under them."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    k = _step_of(v)
    secs = seconds(k, lang)
    got, task = tick(robot_at(k))
    return (room_svg(course_run("tree").moments, k, lang, t["room"].format(t=secs), t["alt_room"].format(t=secs))
            + tree_svg(lang, t["tree"].format(t=secs), t["alt_tree"].format(t=secs), got, task), said(k, lang))


# --- the learner's function, safely --------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
RUN_SECONDS = 10      # what the learner's function gets for a whole run of 150 s


def _fn(shown):
    run_ = shown.mine
    if run_ is None:
        return None
    fn = run_.names.get(shown.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds_: float = RUN_SECONDS):
    """make() within a time limit, with what it prints thrown away; _SLOW when the time runs out, _STOPPED when it
    stops with an error."""
    from everything_ai.check import Timeout, with_time_limit
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return with_time_limit(make, max(seconds_, 0.05))
    except Timeout:
        return _SLOW
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


# --- the pictures under the checks ---------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "step": {
            "title": "Your state machine drives the robot vacuum",
            "head": "The robot for 150 s with your `step` as its state machine: its battery in blue, its state under it; "
                    "dashed, the course's battery where yours differs.",
            "same": "Right: with your `step`, the robot cleans until {low} s, reaches the dock with {arrive}% at {dock} s, "
                    "is full again at {full} s, and cleans on."},
        "sequence": {
            "title": "Your sequence in the tree",
            "head": "The robot for 150 s with the course's tree and your `sequence` in `recharge`: its battery in blue, "
                    "its task under it; dashed, the course's battery where yours differs.",
            "same": "Right: with your `sequence`, the tree sends the robot to the dock at {low} s and charges it there "
                    "until {full} s, step for step as the state machine did."},
        "tree": {
            "title": "Your tree with the pause button",
            "head": "The robot for 150 s with your `tree`, and the pause button pressed from 30 to 40 s and from 95 to "
                    "100 s: its battery in blue, its task under it; dashed, the course's battery where yours differs.",
            "same": "Right: the robot stands still in both pauses, the second one on its way to the dock, and goes on "
                    "with its task after each.",
            "pauses": "Your robot stands still in {n} of the 2 pauses."},
        "still": "Your robot does not move from the dock in 150 s.",
        "flip": "From {t} s on, your robot switches its task again and again, {n} times in 150 s.",
        "empty": "Your robot's battery is empty at {t} s, {where}: it cannot drive any further.",
        "stays": "From {t} s on, your robot stays {where}, {doing}, with {b}% in its battery at 150 s.",
        "differs": "Your robot's run differs from the course's: at 150 s, its battery is at {b}%, the course's at {want}%.",
        "bad": "At {t} s, your `step` gives {v}, which is not one of the states `\"clean\"`, `\"dock\"` and "
               "`\"charge\"`: the run stops there.",
        "none": "Your `{name}` stops with an error or takes too long: there is nothing to draw yet.",
        "at_dock": "at the dock",
        "away": "{d} m from the dock",
        "in_state": "in the state `\"{s}\"`",
    },
    "nl": {
        "step": {
            "title": "Je state machine bestuurt de robotstofzuiger",
            "head": "De robot 150 s lang met jouw `step` als state machine: de batterij in blauw, de state eronder; "
                    "gestreept de batterij van de course als jouw batterij verschilt.",
            "same": "Goed: met jouw `step` maakt de robot schoon tot {low} s, is op {dock} s bij het laadstation met "
                    "{arrive}%, is op {full} s weer vol, en maakt verder schoon."},
        "sequence": {
            "title": "Je sequence in de boom",
            "head": "De robot 150 s lang met de boom van de course en jouw `sequence` in `recharge`: de batterij in "
                    "blauw, de taak eronder; gestreept de batterij van de course als jouw batterij verschilt.",
            "same": "Goed: met jouw `sequence` stuurt de boom de robot op {low} s naar het laadstation en laadt de "
                    "robot daar tot {full} s, stap voor stap net als de state machine."},
        "tree": {
            "title": "Je boom met de pauzeknop",
            "head": "De robot 150 s lang met jouw `tree`, en de pauzeknop ingedrukt van 30 tot 40 s en van 95 tot 100 s: "
                    "de batterij in blauw, de taak eronder; gestreept de batterij van de course als jouw batterij "
                    "verschilt.",
            "same": "Goed: de robot staat stil in allebei de pauzes, de tweede op weg naar het laadstation, en gaat na "
                    "elke pauze verder met de taak.",
            "pauses": "Je robot staat stil in {n} van de 2 pauzes."},
        "still": "Je robot komt in 150 s niet weg bij het laadstation.",
        "flip": "Vanaf {t} s wisselt je robot steeds opnieuw van taak, {n} keer in 150 s.",
        "empty": "De batterij van je robot is op {t} s leeg, {where}: de robot kan niet verder.",
        "stays": "Vanaf {t} s blijft je robot {where}, {doing}, met {b}% in de batterij op 150 s.",
        "differs": "Je robot rijdt anders dan de robot van de course: op 150 s staat de batterij op {b}%, bij de "
                   "course op {want}%.",
        "bad": "Op {t} s geeft je `step` {v}, en dat is geen van de states `\"clean\"`, `\"dock\"` en `\"charge\"`: de "
               "rit stopt daar.",
        "none": "Je `{name}` stopt met een fout of duurt te lang: er valt nog niets te tekenen.",
        "at_dock": "bij het laadstation",
        "away": "{d} m van het laadstation",
        "in_state": "in de state `\"{s}\"`",
    },
}


def _where(m, lang: str) -> str:
    a = PICTURE_TEXT[lang]
    return a["at_dock"] if at_dock(m.pos) else a["away"].format(d=meters(math.dist(m.pos, DOCK), lang))


def _flip_start(moments) -> int | None:
    """The first step from which the task changes at least 5 times in 10 steps, or None."""
    ks = [b.k for a, b in zip(moments, moments[1:]) if a.task != b.task]
    for i in range(len(ks) - 4):
        if ks[i + 4] - ks[i] <= 10:
            return ks[i]
    return None


def _short(v) -> str:
    out = _as_code(v) if isinstance(v, (str, list, dict)) or v is None else repr(v)
    return out if len(out) <= 40 else out[:40] + "…"


def say_run(mine: Run, course: Run, lang: str, name: str, say_same: str) -> str:
    """The sentence under a picture: what is wrong with the learner's run, or that it is right."""
    a = PICTURE_TEXT[lang]
    ms = mine.moments
    if mine.end == "bad":
        return a["bad"].format(t=seconds(ms[-1].k, lang), v=f"`{_short(mine.bad)}`")
    if same_run(mine, course):
        return say_same
    if last_move(ms) is None:
        return a["still"]
    flip = _flip_start(ms)
    if flip is not None:
        out = a["flip"].format(t=seconds(flip, lang), n=switches(ms))
        e = empty_step(ms)
        return out + (" " + a["empty"].format(t=seconds(e, lang), where=_where(ms[e], lang)) if e is not None else "")
    e = empty_step(ms)
    if e is not None:
        return a["empty"].format(t=seconds(e, lang), where=_where(ms[e], lang))
    last = last_move(ms)
    if last < STEPS - 10 and not (name == "tree" and ms[-1].task == "still"):
        m = ms[-1]
        doing = a["in_state"].format(s=m.state) if m.state else DOING[lang][m.task]
        return a["stays"].format(t=seconds(last, lang), where=_where(m, lang), doing=doing, b=one(m.battery, lang))
    if name == "tree":
        return a["tree"]["pauses"].format(n=honored(ms))
    return a["differs"].format(b=one(ms[-1].battery, lang), want=one(course.moments[-1].battery, lang))


def _picture(shown, name: str, make, which: str, pauses=()) -> str:
    """A run with the learner's function: the battery in blue, the course's dashed where it differs, the task under it,
    and a sentence."""
    lang = _lang(shown.lang)
    a = PICTURE_TEXT[lang]
    w = a[name]
    fn = _fn(shown)
    got = None if fn is None else _call(lambda: make(fn))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(a["none"].format(name=name)), alt=w["title"])
    course = course_run(which)
    f = facts(which)
    same = w["same"].format(low=seconds(f["low"], lang), arrive=one(f["arrive"], lang), dock=seconds(f["dock"], lang),
                            full=seconds(f["full"], lang))
    say = say_run(got, course, lang, name, same)
    body = run_svg(got.moments, lang, "", w["title"], role="pred",
                   course=None if same_run(got, course) else course.moments, pauses=pauses,
                   legend=[x for x in TASKS if x != "still" or pauses])
    return yours.figure(w["title"], _note(w["head"]) + body + _note(say), alt=w["title"])


def step_picture(shown) -> str:
    return _picture(shown, "step", lambda fn: run(by_machine(fn)), "machine")


def sequence_picture(shown) -> str:
    def make(fn):
        def recharge_(robot):
            return fn([needs_charge, go_to_dock, charge], robot)

        def tree_(robot):
            return fallback([recharge_, clean], robot)
        return run(by_tree(tree_))
    return _picture(shown, "sequence", make, "tree")


def tree_picture(shown) -> str:
    return _picture(shown, "tree", lambda fn: run(by_tree(fn), PAUSES), "pause", PAUSES)


# --- the exercises -------------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "remember" is the choice question at the end.
REQUIRED = ["step", "sequence", "tree", "remember"]


class Block:
    """A block of the tree that the check hands to the learner's sequence: it calls the course's block, and shows its
    name in the check's messages, as in the lesson's code."""

    def __init__(self, fn):
        self.fn = fn
        self.__name__ = fn.__name__

    def __call__(self, robot):
        return self.fn(robot)

    def __repr__(self) -> str:
        return self.__name__


B_NEEDS, B_DOCK, B_CHARGE = Block(needs_charge), Block(go_to_dock), Block(charge)
B_PAUSED, B_STILL = Block(paused), Block(stand_still)


class TreeBox(FunctionBox):
    """A FunctionBox for tree: each case is a robot; the check ticks the learner's tree once, and compares the task the
    robot gets, robot["task"]."""

    def _run(self, fn, case):
        robot = _copy(case[0])
        fn(robot)
        return robot.get("task") if isinstance(robot, dict) else None


def show_value(v) -> str:
    """A value a function gave, for the check's messages: as code, as the lesson writes it."""
    return f"`{_short(v)}`"


def show_task(v):
    """A task for the check's messages: the string as code, or no task at all."""
    if v is None:
        return {"en": "no task", "nl": "geen taak"}
    return show_value(v)


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: step, at the dock with an almost empty battery first, then every state with readings that do and do not
# move it on
STEP_CASES = [
    ("dock", {"battery": 7.0, "at_dock": True}),
    ("clean", {"battery": 50.0, "at_dock": False}),
    ("clean", {"battery": 19.9, "at_dock": False}),
    ("dock", {"battery": 12.0, "at_dock": False}),
    ("charge", {"battery": 60.0, "at_dock": True}),
    ("charge", {"battery": 100.0, "at_dock": True}),
    ("clean", {"battery": 100.0, "at_dock": True}),
    ("dock", {"battery": 100.0, "at_dock": False}),
    ("charge", {"battery": 99.5, "at_dock": True}),
]
_STEP_START = ("LOW = 20     # battery in percent: below this, go back to the dock\n"
               "FULL = 100   # battery in percent: charging ends here\n\n\n"
               "def step(state, robot):\n"
               "    if state == \"clean\" and robot[\"battery\"] < LOW:\n"
               "        return \"dock\"\n"
               "    if state == \"dock\" and ...:\n"
               "        return ...\n"
               "    if state == ... and robot[\"battery\"] >= FULL:\n"
               "        return \"clean\"\n"
               "    return state\n")


def _st(test: str = 'robot["at_dock"]', to: str = '"charge"', ends: str = '"charge"') -> str:
    out = _STEP_START.replace('state == "dock" and ...:', f'state == "dock" and {test}:')
    out = out.replace("        return ...\n", f"        return {to}\n")
    return out.replace("if state == ... and", f"if state == {ends} and")


_ST = _st()
_ST_LOW = _st(test='robot["battery"] < LOW')
_ST_NOT = _st(test='not robot["at_dock"]')
_ST_TO_CLEAN = _st(to='"clean"')
_ST_STAY = _st(to='"dock"')
_ST_ENDS_DOCK = _st(ends='"dock"')
_ST_ENDS_CLEAN = _st(ends='"clean"')

# exercise 2: sequence, on the way to the dock first, then a battery that is fine, charging at the dock, done charging,
# no children, one child, and the pause blocks
SEQUENCE_CASES = [
    ([B_NEEDS, B_DOCK, B_CHARGE], {"battery": 15.0, "at_dock": False}),
    ([B_NEEDS, B_DOCK, B_CHARGE], {"battery": 60.0, "at_dock": False}),
    ([B_NEEDS, B_DOCK, B_CHARGE], {"battery": 40.0, "at_dock": True}),
    ([B_DOCK, B_CHARGE], {"battery": 100.0, "at_dock": True}),
    ([B_NEEDS, B_DOCK, B_CHARGE], {"battery": 100.0, "at_dock": True}),
    ([], {"battery": 50.0, "at_dock": False}),
    ([B_DOCK], {"battery": 50.0, "at_dock": False}),
    ([B_PAUSED, B_STILL], {"battery": 50.0, "at_dock": False, "paused": True}),
    ([B_PAUSED, B_STILL], {"battery": 50.0, "at_dock": False, "paused": False}),
]
_SEQUENCE_START = ("def sequence(children, robot):\n"
                   "    for child in children:\n"
                   "        result = child(robot)\n"
                   "        if ...:\n"
                   "            return ...\n"
                   "    return \"success\"\n")


def _sq(test: str = 'result != "success"', value: str = "result") -> str:
    return _SEQUENCE_START.replace("if ...:", f"if {test}:").replace("return ...", f"return {value}")


_SQ = _sq()
_SQ_FAILURE_ONLY = _sq(test='result == "failure"')
_SQ_RETURN_FAILURE = _sq(value='"failure"')
_SQ_SUCCESS_STOP = _sq(test='result == "success"')
_SQ_FALLBACK = _sq(test='result != "failure"')
_SQ_RUNNING_ONLY = _sq(test='result == "running"')

# exercise 3: the tree with the pause block, pressed on the way to the dock first, then while cleaning, not pressed,
# while charging, and charged
TREE_CASES = [
    ({"battery": 15.0, "at_dock": False, "paused": True},),
    ({"battery": 50.0, "at_dock": False, "paused": True},),
    ({"battery": 50.0, "at_dock": False, "paused": False},),
    ({"battery": 15.0, "at_dock": False, "paused": False},),
    ({"battery": 40.0, "at_dock": True, "paused": False},),
    ({"battery": 40.0, "at_dock": True, "paused": True},),
    ({"battery": 100.0, "at_dock": True, "paused": False},),
]
_TREE_START = ("def pause(robot):\n"
               "    return sequence([..., ...], robot)\n\n\n"
               "def tree(robot):\n"
               "    return fallback([recharge, clean], robot)\n")


def _tr(blocks: str = "paused, stand_still", order: str = "pause, recharge, clean") -> str:
    return (_TREE_START.replace("[..., ...]", f"[{blocks}]")
            .replace("fallback([recharge, clean], robot)", f"fallback([{order}], robot)"))


_TR = _tr()
_TR_NOT_ADDED = _tr(order="recharge, clean")
_TR_LAST = _tr(order="recharge, clean, pause")
_TR_MIDDLE = _tr(order="recharge, pause, clean")
_TR_SWAPPED = _tr(blocks="stand_still, paused")
_TR_CLEAN_FIRST = _tr(order="pause, clean, recharge")

TREE_NAMES = {"sequence": sequence, "fallback": fallback, "paused": paused, "stand_still": stand_still,
              "recharge": recharge, "clean": clean}


EXERCISES = {
    "step": FunctionBox(
        name="step",
        picture=step_picture,
        function="step",
        names={},
        show=show_value,
        start=_STEP_START,
        solution=_ST,
        visible=STEP_CASES[:1],
        hidden=STEP_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("dock-low", wrong=_ST_LOW,
                    en="`{call}` gives {got}, and it should give {want}. Your test moves `\"dock\"` on while the battery is low, even before the robot reaches the dock: it starts to charge where it is, and charging works only at the dock. Which value in `robot` says that the robot is at the dock?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je test laat `\"dock\"` doorgaan zolang de batterij bijna leeg is, ook als de robot nog niet bij het laadstation is: de robot gaat dan laden op de plek waar de robot staat, en laden werkt alleen bij het laadstation. Welke waarde in `robot` zegt of de robot bij het laadstation is?"),
            Mistake("not-at-dock", wrong=_ST_NOT,
                    en="`{call}` gives {got}, and it should give {want}. Your test is true while the robot is not at the dock yet: it switches to charging on its way there, far from the dock. The robot should charge once `robot[\"at_dock\"]` is `True`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je test is waar zolang de robot nog niet bij het laadstation is: de robot gaat dan onderweg al laden, ver van het laadstation. De robot moet pas laden als `robot[\"at_dock\"]` `True` is."),
            Mistake("to-clean", wrong=_ST_TO_CLEAN,
                    en="`{call}` gives {got}, and it should give {want}. At the dock, your machine goes back to `\"clean\"` with an almost empty battery, and from there straight back to `\"dock\"`: the robot never charges. After `\"dock\"` comes `\"charge\"`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Bij het laadstation gaat je machine terug naar `\"clean\"` met een bijna lege batterij, en van daar meteen weer naar `\"dock\"`: de robot laadt nooit. Na `\"dock\"` komt `\"charge\"`."),
            Mistake("stay-dock", wrong=_ST_STAY,
                    en="`{call}` gives {got}, and it should give {want}. At the dock, your machine stays in `\"dock\"`: the robot stands at the dock and never charges. After `\"dock\"` comes `\"charge\"`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Bij het laadstation blijft je machine in `\"dock\"`: de robot staat bij het laadstation en laadt nooit. Na `\"dock\"` komt `\"charge\"`."),
            Mistake("ends-dock", wrong=_ST_ENDS_DOCK,
                    en="`{call}` gives {got}, and it should give {want}. Your third test looks for the state `\"dock\"`, and no test ever moves the robot out of `\"charge\"`: it stays at the dock with a full battery. Which state ends when the battery is full?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je derde test kijkt naar de state `\"dock\"`, en geen test haalt de robot ooit uit `\"charge\"`: de robot blijft bij het laadstation met een volle batterij. Welke state eindigt als de batterij vol is?"),
            Mistake("ends-clean", wrong=_ST_ENDS_CLEAN,
                    en="`{call}` gives {got}, and it should give {want}. Your third test looks for the state `\"clean\"`, and goes on to `\"clean\"`: nothing changes, and no test ever moves the robot out of `\"charge\"`. Which state ends when the battery is full?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je derde test kijkt naar de state `\"clean\"`, en gaat dan naar `\"clean\"`: er verandert niets, en geen test haalt de robot ooit uit `\"charge\"`. Welke state eindigt als de batterij vol is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the test that ends `\"dock\"`, the state that comes after `\"dock\"`, and the state that ends when the battery is full.",
                      "nl": "Vervang de drie keer `...`: de test waarmee `\"dock\"` eindigt, de state na `\"dock\"`, en de state waaruit de robot bij een volle batterij vertrekt."},
            "arguments": {"en": "The check calls `{call}`, with a state and a dict, and the `def` line of your function has another number of names between its parentheses. Can you keep `(state, robot)`?",
                          "nl": "De check roept `{call}` aan, met een state en een dict, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(state, robot)` houden?"},
            "no_return": {"en": "With `{call}`, your `step` gives `None`. Does every way through it end in a `return`? The last line, `return state`, keeps the state when no test is true.",
                          "nl": "Met `{call}` geeft je `step` `None`. Eindigt elke weg door je functie bij een `return`? Met `return state` houdt de laatste regel de state als geen enkele test waar is."},
            "unreached": {"en": "With `{call}`, your `step` gives `None`. Does each `return` in it give a state, and does every way through it end in a `return`?",
                          "nl": "Met `{call}` geeft je `step` `None`. Geeft elke `return` een state, en eindigt elke weg door je functie bij een `return`?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. From `\"dock\"`, the robot goes to `\"charge\"` once it is at the dock, and `\"charge\"` ends when the battery is full: do your test and your two states say that?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vanuit `\"dock\"` gaat de robot naar `\"charge\"` zodra de robot bij het laadstation is, en `\"charge\"` eindigt bij een volle batterij: zeggen je test en je twee states dat?"},
            "almost": {"en": "Right for `step(\"dock\", {{\"battery\": 7.0, \"at_dock\": True}})`. But `{call}` gives {got}, and it should give {want}. Does your function use the `state` and the `robot` it gets?",
                       "nl": "Goed voor `step(\"dock\", {{\"battery\": 7.0, \"at_dock\": True}})`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `state` en de `robot` uit de aanroep?"},
            "correct": {"en": "Right: at the dock with 7.0%, the machine goes from `\"dock\"` to `\"charge\"`. With 60.0% in `\"charge\"`, it stays there, and at 100.0% it goes back to `\"clean\"`.",
                        "nl": "Goed: bij het laadstation met 7,0% gaat de machine van `\"dock\"` naar `\"charge\"`. Met 60,0% in `\"charge\"` blijft de machine daar, en bij 100,0% gaat de machine terug naar `\"clean\"`."},
        },
    ),
    "sequence": FunctionBox(
        name="sequence",
        picture=sequence_picture,
        function="sequence",
        names={},
        show=show_value,
        start=_SEQUENCE_START,
        solution=_SQ,
        visible=SEQUENCE_CASES[:1],
        hidden=SEQUENCE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("failure-only", wrong=_SQ_FAILURE_ONLY,
                    en="`{call}` gives {got}, and it should give {want}. Your sequence goes on after a child that gives `\"running\"`: on the way to the dock, it ticks `charge` too, and the robot stands still far from the dock. A sequence stops at the first child that does not succeed.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je sequence gaat door na een kind met `\"running\"`: op weg naar het laadstation krijgt `charge` dan ook een tick, en de robot staat stil, ver van het laadstation. Een sequence stopt bij het eerste kind zonder `\"success\"`."),
            Mistake("return-failure", wrong=_SQ_RETURN_FAILURE,
                    en="`{call}` gives {got}, and it should give {want}. Your sequence gives `\"failure\"` when a child is still running: the fallback above it then tries `clean`, and the robot cleans on until its battery is empty. Give back what the child gave: its `result`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je sequence geeft `\"failure\"` als een kind nog bezig is: de fallback erboven probeert dan `clean`, en de robot maakt schoon tot de batterij leeg is. Geef terug wat het kind gaf: het `result`."),
            Mistake("success-stop", wrong=_SQ_SUCCESS_STOP,
                    en="`{call}` gives {got}, and it should give {want}. Your sequence stops at the first child that succeeds. A sequence goes on while its children succeed, and stops at the first that does not: one that fails, or one that is still running.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je sequence stopt bij het eerste kind met `\"success\"`. Een sequence gaat door zolang de kinderen slagen, en stopt bij het eerste kind dat niet slaagt: een kind met `\"failure\"`, of een kind dat nog bezig is."),
            Mistake("fallback", wrong=_SQ_FALLBACK,
                    en="`{call}` gives {got}, and it should give {want}. This is the test of `fallback`, which stops at the first child that does not fail. A sequence stops at the first child that does not succeed.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Dit is de test van `fallback`: een fallback stopt bij het eerste kind zonder `\"failure\"`. Een sequence stopt bij het eerste kind zonder `\"success\"`."),
            Mistake("running-only", wrong=_SQ_RUNNING_ONLY,
                    en="`{call}` gives {got}, and it should give {want}. Your sequence goes on after a child that fails: with a battery that is not low, it still sends the robot to the dock. A sequence stops at the first child that does not succeed: one that fails, or one that is still running.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je sequence gaat door na een kind met `\"failure\"`: met meer dan 20% in de batterij stuurt je sequence de robot toch naar het laadstation. Een sequence stopt bij het eerste kind zonder `\"success\"`: een kind met `\"failure\"`, of een kind dat nog bezig is."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test for a `result` that is not `\"success\"`, and what the sequence gives back then.",
                      "nl": "Vervang de twee keer `...`: de test of een `result` niet `\"success\"` is, en wat de sequence dan teruggeeft."},
            "arguments": {"en": "The check calls `{call}`, with a list of blocks and a dict, and the `def` line of your function has another number of names between its parentheses. Can you keep `(children, robot)`?",
                          "nl": "De check roept `{call}` aan, met een lijst met blokken en een dict, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(children, robot)` houden?"},
            "no_return": {"en": "With `{call}`, your `sequence` gives `None`. Does every way through it end in a `return`?",
                          "nl": "Met `{call}` geeft je `sequence` `None`. Eindigt elke weg door je functie bij een `return`?"},
            "unreached": {"en": "With `{call}`, your `sequence` gives `None`. Does each `return` in it give a value, such as the `result` of a child?",
                          "nl": "Met `{call}` geeft je `sequence` `None`. Geeft elke `return` een waarde, zoals het `result` van een kind?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. A sequence ticks its children in turn, and gives back the `result` of the first child that does not give `\"success\"`; when all succeed, it gives `\"success\"`.",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Een sequence geeft de kinderen één voor één een tick, en geeft het `result` terug van het eerste kind zonder `\"success\"`; als alle kinderen slagen, geeft de sequence `\"success\"`."},
            "almost": {"en": "Right for `sequence([needs_charge, go_to_dock, charge], {{\"battery\": 15.0, \"at_dock\": False}})`. But `{call}` gives {got}, and it should give {want}. Does your function tick the `children` and use the `robot` it gets?",
                       "nl": "Goed voor `sequence([needs_charge, go_to_dock, charge], {{\"battery\": 15.0, \"at_dock\": False}})`. Maar `{call}` geeft {got}, en het moet {want} zijn. Geeft je functie de `children` een tick, met de `robot` uit de aanroep?"},
            "correct": {"en": "Right: with 15.0%, `needs_charge` succeeds and `go_to_dock` gives `\"running\"`, so the sequence stops there and gives `\"running\"`; `charge` is not ticked.",
                        "nl": "Goed: met 15,0% slaagt `needs_charge` en geeft `go_to_dock` `\"running\"`; de sequence stopt daar en geeft `\"running\"`, en `charge` komt niet aan de beurt."},
        },
    ),
    "tree": TreeBox(
        name="tree",
        picture=tree_picture,
        function="tree",
        names=TREE_NAMES,
        start=_TREE_START,
        solution=_TR,
        show=show_task,
        collect=lambda v: v,   # the task is what counts; with collect, a tree that sets no task gets the text no_return
        visible=TREE_CASES[:1],
        hidden=TREE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("never-ticked", wrong=_TR_NOT_ADDED,
                    en="`{call}` gives the robot the task {got}, and it should get {want}. Is `pause` in the list of `tree`, before `clean`? `clean` always gives `\"running\"`, so the fallback never gets to a block after it.",
                    nl="`{call}` geeft de robot de taak {got}, en het moet {want} zijn. Staat `pause` in de lijst van `tree`, en komt `pause` eerder dan `clean`? `clean` geeft altijd `\"running\"`, en de fallback komt nooit bij een blok na `clean`."),
            Mistake("middle", wrong=_TR_MIDDLE,
                    en="`{call}` gives the robot the task {got}, and it should get {want}. Your `pause` comes after `recharge`: while the robot goes to the dock or charges, `recharge` gives `\"running\"`, and the fallback never gets to `pause`. The button should work at any moment: put `pause` first.",
                    nl="`{call}` geeft de robot de taak {got}, en het moet {want} zijn. Je `pause` komt na `recharge`: zolang de robot naar het laadstation rijdt of laadt, geeft `recharge` `\"running\"`, en komt de fallback nooit bij `pause`. De knop moet altijd werken: zet `pause` vooraan."),
            Mistake("swapped", wrong=_TR_SWAPPED,
                    en="`{call}` gives the robot the task {got}, and it should get {want}. `stand_still` comes first in your `pause`, and always gives `\"running\"`: the robot never moves, pressed or not. Test `paused` first.",
                    nl="`{call}` geeft de robot de taak {got}, en het moet {want} zijn. In je `pause` komt `stand_still` eerst, en dat blok geeft altijd `\"running\"`: de robot komt nooit van de plek, ingedrukt of niet. Test eerst `paused`."),
            Mistake("clean-first", wrong=_TR_CLEAN_FIRST,
                    en="`{call}` gives the robot the task {got}, and it should get {want}. `clean` comes before `recharge` in your tree: `clean` always gives `\"running\"`, so `recharge` never gets its turn, and the battery runs empty.",
                    nl="`{call}` geeft de robot de taak {got}, en het moet {want} zijn. In je boom komt `clean` eerder dan `recharge`: `clean` geeft altijd `\"running\"`, en `recharge` komt nooit aan de beurt; de batterij raakt leeg."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...` in `pause`, and add `pause` to the list of `tree`.",
                      "nl": "Vervang de twee keer `...` in `pause`, en zet `pause` in de lijst van `tree`."},
            "arguments": {"en": "The check calls `{call}`, with one dict, and the `def` line of your `tree` has another number of names between its parentheses. Can you keep `(robot)`?",
                          "nl": "De check roept `{call}` aan, met één dict, en de `def`-regel van je `tree` heeft een ander aantal namen tussen de haakjes. Kun je `(robot)` houden?"},
            "no_return": {"en": "With `{call}`, no block of your tree gives the robot a task. Does each way through your tree reach a block such as `clean` or `stand_still`?",
                          "nl": "Met `{call}` geeft geen enkel blok van je boom de robot een taak. Komt elke weg door je boom bij een blok zoals `clean` of `stand_still`?"},
            "wrong": {"en": "`{call}` gives the robot the task {got}, and it should get {want}. While the button is pressed, `pause` should win at any moment: does it come first in the fallback, with `paused` before `stand_still`?",
                      "nl": "`{call}` geeft de robot de taak {got}, en het moet {want} zijn. `pause` moet altijd winnen zolang de knop is ingedrukt: komt `pause` eerst in de fallback, met `paused` eerder dan `stand_still`?"},
            "almost": {"en": "Right for `tree({{\"battery\": 15.0, \"at_dock\": False, \"paused\": True}})`. But `{call}` gives the robot the task {got}, and it should get {want}. Does your tree use the `robot` it gets?",
                       "nl": "Goed voor `tree({{\"battery\": 15.0, \"at_dock\": False, \"paused\": True}})`. Maar `{call}` geeft de robot de taak {got}, en het moet {want} zijn. Gebruikt je boom de `robot` uit de aanroep?"},
            "correct": {"en": "Right: with the button pressed, `paused` succeeds and `stand_still` gives the robot the task `\"still\"`, even on its way to the dock with 15.0%: `recharge` and `clean` do not get a turn. Without the button, the tree does what it did before.",
                        "nl": "Goed: met de knop ingedrukt slaagt `paused` en geeft `stand_still` de robot de taak `\"still\"`, ook op weg naar het laadstation met 15,0%: `recharge` en `clean` komen niet aan de beurt. Zonder de knop doet de boom wat de boom eerst deed."},
        },
    ),
}

CASES = [
    ("step", _STEP_START, "empty", None),
    ("step", _ST, "correct", None),
    ("step", _ST_LOW, "wrong", "dock-low"),
    ("step", _ST_NOT, "wrong", "not-at-dock"),
    ("step", _ST_TO_CLEAN, "wrong", "to-clean"),
    ("step", _ST_STAY, "wrong", "stay-dock"),
    ("step", _ST_ENDS_DOCK, "wrong", "ends-dock"),
    ("step", _ST_ENDS_CLEAN, "wrong", "ends-clean"),
    ("step", _st(to="..."), "wrong", "dots-left"),
    ("step", _st(test='robot["at_dock"] == True'), "correct", None),
    ("step", _st(test="robot['at_dock']", to="'charge'", ends="'charge'"), "correct", None),
    ("sequence", _SEQUENCE_START, "empty", None),
    ("sequence", _SQ, "correct", None),
    ("sequence", _SQ_FAILURE_ONLY, "wrong", "failure-only"),
    ("sequence", _sq(test='result == "failure"', value='"failure"'), "wrong", "failure-only"),
    ("sequence", _SQ_RETURN_FAILURE, "wrong", "return-failure"),
    ("sequence", _SQ_SUCCESS_STOP, "wrong", "success-stop"),
    ("sequence", _sq(test='result == "success"', value='"success"'), "wrong", "success-stop"),
    ("sequence", _SQ_FALLBACK, "wrong", "fallback"),
    ("sequence", _SQ_RUNNING_ONLY, "wrong", "running-only"),
    ("sequence", _sq(value="..."), "wrong", "dots-left"),
    ("sequence", _sq(test='not result == "success"'), "correct", None),
    ("sequence", _sq(test='result == "failure" or result == "running"'), "correct", None),
    ("tree", _TREE_START, "empty", None),
    ("tree", _TR, "correct", None),
    ("tree", _TR_NOT_ADDED, "wrong", "never-ticked"),
    ("tree", _TR_LAST, "wrong", "never-ticked"),
    ("tree", _TR_MIDDLE, "wrong", "middle"),
    ("tree", _TR_SWAPPED, "wrong", "swapped"),
    ("tree", _TR_CLEAN_FIRST, "wrong", "clean-first"),
    ("tree", _tr(blocks="..., stand_still"), "wrong", "dots-left"),
    ("tree", _tr(order="pause, recharge, clean").replace("    return fallback([pause, recharge, clean], robot)",
                                                          "    return fallback([pause, recharge, clean], robot)  # pause first"),
     "correct", None),
]
