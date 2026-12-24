# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-navigation-stack: the room of rob-grid-planning, with a box on the floor that the map does
not have. A round robot of 0.2 m radius drives from the start to a goal behind the wide door. The global planner is A*
on the grid closed where the costmap is within SAFE of an obstacle; the costmap gives every cell the distance to the
nearest lidar point, and takes in the points of the box once they are within 1 m; the local planner is the Dynamic
Window Approach, ten times a second. The learner writes the arc of a pair of speeds (arc), the costmap (costmap) and
the choice of the local planner (choose). The figures of the idea, the slider over the time of the drive and the
pictures of the learner's work. Nothing here is random: every run gives the same."""
import contextlib
import html
import importlib.util
import io
import math
import re
import zlib
from dataclasses import dataclass
from functools import lru_cache

import numpy as np

from everything_ai import paths, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


def _lesson_checks(lesson_id: str):
    """The checks of an earlier lesson, loaded once for this module."""
    spec = importlib.util.spec_from_file_location(f"everything_ai_checks_{lesson_id.replace('-', '_')}_for_nav_stack",
                                                  paths.LESSONS / lesson_id / "checks.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


GP = _lesson_checks("rob-grid-planning")   # the room, its 809 lidar points, A* and the drawing of the room
CELL, ROWS, COLS = GP.CELL, GP.ROWS, GP.COLS

# --- the robot, the box and the course's functions ---------------------------------------------------------------------

RADIUS = 0.2          # the robot is round, 40 cm across
SAFE = 0.28           # an arc that comes this close to a point counts as a crash: the radius plus 8 cm, since the
                      # costmap knows each distance only at the middle of a 10 cm cell, up to 7 cm from the robot
CAP = 0.5             # clearance beyond 0.5 m earns nothing more
DT = 0.1              # the local planner chooses ten times a second
STEPS = 10            # an arc looks 10 steps of DT ahead: 1 s
V_MAX, W_MAX = 0.4, 1.5      # top speed in m/s, top turn rate in rad/s
V_STEP, W_STEP = 0.1, 0.5    # how much the speed and the turn rate can change in DT: the dynamic window
CARROT = 0.6          # the local goal lies 0.6 m further along the route
SEE = 1.0             # the costmap takes in lidar points within 1 m
REPLAN = 10           # the global planner plans again every 10 steps: once a second
START = (1.05, 1.05, 0.0)    # x, y and heading: the middle of cell (10, 10), facing along x
START_CELL = (10, 10)
GOAL = (32, 48)       # the cell of the goal behind the wide door: x 4.85 m, y 3.25 m
BOX = (1.9, 1.8, 2.2, 2.1)   # (x0, y0, x1, y1): a box of 30 by 30 cm the map does not have
ARCS = 55             # the window tries 5 speeds and 11 turn rates


def box_points() -> np.ndarray:
    """The lidar points on the sides of the box, every 3 cm, kept 1 mm from the edges of the cells as in the room."""
    x0, y0, x1, y1 = BOX
    n = round((x1 - x0) / 0.03)
    pts = [(x0 + i * 0.03, y) for i in range(n + 1) for y in (y0, y1)]
    pts += [(x, y0 + i * 0.03) for i in range(1, n) for x in (x0, x1)]
    return np.array([(GP._clear(x), GP._clear(y)) for x, y in pts])


BOX_POINTS = box_points()
POINTS = np.vstack([GP.POINTS, BOX_POINTS])   # what the lidar sees once the whole box is in view: 849 points


def arc(pose, v, w):
    """The poses of the robot for the next STEPS steps of DT at speed v and turn rate w: Euler steps."""
    x, y, heading = pose
    poses = []
    for _ in range(STEPS):
        x = x + v * np.cos(heading) * DT
        y = y + v * np.sin(heading) * DT
        heading = heading + w * DT
        poses.append((float(x), float(y), float(heading)))
    return poses


def costmap(points):
    """For every cell, the distance in meters from its middle to the nearest point."""
    points = np.asarray(points, dtype=float)
    dist = np.zeros((ROWS, COLS))
    for r in range(ROWS):
        for c in range(COLS):
            center = ((c + 0.5) * CELL, (r + 0.5) * CELL)
            dist[r, c] = np.min(np.linalg.norm(points - center, axis=1))
    return dist


_CX, _CY = np.meshgrid((np.arange(COLS) + 0.5) * CELL, (np.arange(ROWS) + 0.5) * CELL)


@lru_cache(maxsize=64)
def _costmap_of(key: bytes) -> np.ndarray:
    """The costmap of the room's points and the points of the box in the mask `key`, all at once with NumPy."""
    seen = np.frombuffer(key, dtype=bool)
    pts = np.vstack([GP.POINTS, BOX_POINTS[seen]])
    best = np.full((ROWS, COLS), np.inf)
    for i in range(0, len(pts), 128):
        p = pts[i:i + 128]
        d = np.hypot(_CX[..., None] - p[:, 0], _CY[..., None] - p[:, 1]).min(axis=2)
        best = np.minimum(best, d)
    best.setflags(write=False)
    return best


def seen_costmap(seen) -> np.ndarray:
    return _costmap_of(np.asarray(seen, dtype=bool).tobytes())


DIST = seen_costmap(np.ones(len(BOX_POINTS), bool))   # the costmap with the whole box in it


def window(v, w):
    """The pairs of speeds the robot can reach within DT from v and w: 5 speeds and 11 turn rates."""
    v_low, v_high = max(0.0, v - V_STEP), min(V_MAX, v + V_STEP)
    w_low, w_high = max(-W_MAX, w - W_STEP), min(W_MAX, w + W_STEP)
    return [(v_low + i * (v_high - v_low) / 4, w_low + j * (w_high - w_low) / 10) for i in range(5) for j in range(11)]


def _clearance(poses, dist) -> float:
    clear = 1000.0
    for x, y, _ in poses:
        clear = min(clear, dist[int(y / CELL), int(x / CELL)])
    return float(clear)


def _toward(poses, carrot) -> float:
    x, y, heading = poses[-1]
    dx, dy = carrot[0] - x, carrot[1] - y
    return float((np.cos(heading) * dx + np.sin(heading) * dy) / np.linalg.norm([dx, dy]))


def score(toward, clear, v) -> float:
    """The score of a safe arc: toward the local goal, clearance up to CAP, and speed."""
    return toward + min(clear, CAP) + v / V_MAX


def choose(pose, v, w, carrot, dist):
    """The Dynamic Window Approach: the pair of speeds in the window with the best score, among the arcs that stay
    further than SAFE from every obstacle; (0.0, 0.0) when no arc is safe."""
    best, best_score = (0.0, 0.0), -1000.0
    for v_try, w_try in window(v, w):
        poses = arc(pose, v_try, w_try)
        clear = _clearance(poses, dist)
        if clear > SAFE:
            s = score(_toward(poses, carrot), clear, v_try)
            if s > best_score:
                best, best_score = (v_try, w_try), s
    return best


def fan(pose, v, w, carrot, dist) -> list:
    """Every arc of the window at a moment: (poses, safe, score), for the pictures."""
    out = []
    for v_try, w_try in window(v, w):
        poses = arc(pose, v_try, w_try)
        clear = _clearance(poses, dist)
        safe = clear > SAFE
        out.append((poses, safe, score(_toward(poses, carrot), clear, v_try) if safe else None))
    return out


def centers(cells) -> list:
    return [((c[1] + 0.5) * CELL, (c[0] + 0.5) * CELL) for c in cells]


def route_on(dist, cell) -> list | None:
    """The global planner: A* from a cell to GOAL on the grid closed where dist is at most SAFE."""
    path = GP.astar((dist <= SAFE).astype(int), cell, GOAL)
    return None if path is None else centers(path)


def carrot_of(route, x, y) -> tuple:
    """The local goal: the point of the route CARROT further on from the point of the route nearest the robot."""
    i = int(np.argmin([math.hypot(px - x, py - y) for px, py in route]))
    d, j = 0.0, i
    while j + 1 < len(route) and d < CARROT:
        d += math.hypot(route[j + 1][0] - route[j][0], route[j + 1][1] - route[j][1])
        j += 1
    return route[j]


@dataclass(frozen=True)
class Moment:
    k: int               # the step: k * DT seconds after the start
    pose: tuple
    v: float
    w: float
    route: tuple         # the global route at this moment, as points
    carrot: tuple
    seen: bytes          # the points of the box in the costmap, as a mask
    best: tuple | None   # the pair of speeds the local planner chose, None at the end


GOAL_XY = ((GOAL[1] + 0.5) * CELL, (GOAL[0] + 0.5) * CELL)


def drive(replan: bool = True, choose_=choose, steps: int = 300) -> tuple:
    """The robot drives from START: every step, the costmap takes in the points of the box within SEE, the global
    planner plans again when it got new points and once a second (with replan), and the local planner chooses a pair
    of speeds for the next DT. Gives the moments and how it ended: "goal", "crash" (the robot within RADIUS of a
    point), "stopped" (ten seconds without moving 1 cm) or "time"."""
    seen = np.zeros(len(BOX_POINTS), bool)
    dist = seen_costmap(seen)
    route = route_on(dist, START_CELL)
    pose, v, w = START, 0.0, 0.0
    moments, still = [], 0
    for k in range(steps):
        near = np.hypot(BOX_POINTS[:, 0] - pose[0], BOX_POINTS[:, 1] - pose[1]) <= SEE
        new = bool((near & ~seen).any())
        if new:
            seen = seen | near
            dist = seen_costmap(seen)
        if replan and seen.any() and (new or k % REPLAN == 0):
            here = (int(pose[1] / CELL), int(pose[0] / CELL))
            fresh = route_on(dist, here)
            route = fresh if fresh is not None else route
        car = carrot_of(route, pose[0], pose[1])
        best = choose_(pose, v, w, car, dist)
        best = (float(best[0]), float(best[1]))
        moments.append(Moment(k, pose, v, w, tuple(route), car, seen.tobytes(), best))
        v, w = best
        before = pose
        pose = arc(pose, v, w)[0]
        if np.min(np.hypot(POINTS[:, 0] - pose[0], POINTS[:, 1] - pose[1])) < RADIUS:
            moments.append(Moment(k + 1, pose, v, w, tuple(route), car, seen.tobytes(), None))
            return moments, "crash"
        if math.hypot(pose[0] - GOAL_XY[0], pose[1] - GOAL_XY[1]) < 0.1:
            moments.append(Moment(k + 1, pose, v, w, tuple(route), car, seen.tobytes(), None))
            return moments, "goal"
        still = still + 1 if math.hypot(pose[0] - before[0], pose[1] - before[1]) < 1e-3 else 0
        if still >= 100:
            moments.append(Moment(k + 1, pose, v, w, tuple(route), car, seen.tobytes(), None))
            return moments, "stopped"
    moments.append(Moment(steps, pose, v, w, tuple(route), moments[-1].carrot, seen.tobytes(), None))
    return moments, "time"


@lru_cache(maxsize=None)
def course_drive(replan: bool = True) -> tuple:
    return drive(replan)


def trail_length(moments) -> float:
    pts = [m.pose for m in moments]
    return float(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])))


def nearest(moments, points) -> float:
    """How close the middle of the robot came to any of the points, in meters."""
    return float(min(np.min(np.hypot(points[:, 0] - m.pose[0], points[:, 1] - m.pose[1])) for m in moments))


def stop_step(moments) -> int:
    """The step from which the robot no longer moves."""
    last = moments[-1].pose
    return next(m.k for m in moments if math.hypot(m.pose[0] - last[0], m.pose[1] - last[1]) < 1e-3)


def first_seen(moments) -> int:
    return next(m.k for m in moments if any(np.frombuffer(m.seen, bool)))


# --- words and numbers for the text ------------------------------------------------------------------------------------

_UI = GP._UI
_lang, num, meters, _marked, _note = GP._lang, GP.num, GP.meters, GP._marked, GP._note


def seconds(k: int, lang: str) -> str:
    """The time of step k in seconds, with one decimal: 4.0, 12.9."""
    out = f"{k * DT:.1f}"
    return out.replace(".", ",") if lang == "nl" else out


def route_length(route) -> float:
    return float(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(route, route[1:])))


def door_of(route) -> str | None:
    """Which door a route goes through: "narrow", "wide" or None."""
    for (x0, y0), (x1, y1) in zip(route, route[1:]):
        if min(x0, x1) <= 3.05 <= max(x0, x1):
            y = y0 if x1 == x0 else y0 + (3.05 - x0) / (x1 - x0) * (y1 - y0)
            return "narrow" if y < 2.0 else "wide"
    return None


# --- drawing: the room from above, in meters ----------------------------------------------------------------------------

@dataclass(frozen=True)
class _View:
    """Which part of the room a picture shows, in meters, and how many pixels a meter is."""
    x0: float
    y0: float
    x1: float
    y1: float
    scale: float
    left: float = 26
    top: float = 26

    def x(self, xm: float) -> float:
        return round(self.left + (xm - self.x0) * self.scale, 1)

    def y(self, ym: float) -> float:
        return round(self.top + (self.y1 - ym) * self.scale, 1)

    @property
    def width(self) -> float:
        return round((self.x1 - self.x0) * self.scale, 1)

    @property
    def height(self) -> float:
        return round((self.y1 - self.y0) * self.scale, 1)


ROOM = _View(0.0, 0.0, 6.0, 4.0, 48)          # the whole room: 288 by 192 px
NEAR_BOX = _View(1.2, 1.0, 2.4, 2.2, 190)      # around the box: 228 by 228 px
NEAR_START = _View(0.8, 0.6, 1.6, 1.5, 270)    # around the start, for the arcs: 216 by 243 px
_HALO = "paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"


def _cells(mask, style: str, v: _View) -> str:
    """The cells of a mask inside the view as rectangles, one per run along a row."""
    c0, c1 = round(v.x0 / CELL), round(v.x1 / CELL)
    r0, r1 = round(v.y0 / CELL), round(v.y1 / CELL)
    part = np.asarray(mask)[r0:r1, c0:c1]
    side = round(CELL * v.scale, 2)
    return "".join(f'<rect x="{v.x((c0 + a) * CELL)}" y="{v.y((r0 + r + 1) * CELL)}" width="{round((b - a) * side, 2)}" '
                   f'height="{side}" style="{style}" shape-rendering="crispEdges"/>' for r, a, b in GP._runs(part))


BOX_CELLS = GP.occupancy(BOX_POINTS) == 1


def _seen_mask(seen) -> np.ndarray:
    return np.frombuffer(seen, bool) if isinstance(seen, bytes) else np.asarray(seen, bool)


def _obstacles(v: _View, seen) -> str:
    """The walls and the cabinet as the map has them, the seen part of the box, and the box as a dashed outline as long
    as the costmap does not have all of it."""
    seen = _seen_mask(seen)
    out = _cells(GP.GRID == 1, "fill:var(--ea-data)", v)
    if seen.any():
        out += _cells(GP.occupancy(BOX_POINTS[seen]) == 1, "fill:var(--ea-data)", v)
    if not seen.all():
        x0, y0, x1, y1 = BOX
        out += (f'<rect x="{v.x(x0)}" y="{v.y(y1)}" width="{round((x1 - x0) * v.scale, 1)}" '
                f'height="{round((y1 - y0) * v.scale, 1)}" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1.4;'
                f'stroke-dasharray:3 2"/>')
    return out


def _cost(v: _View, dist, role: str = "data") -> str:
    """The costmap as two shades: the cells within SAFE of an obstacle, closed to the global planner, and lighter the
    cells within CAP, where an arc still earns less for its clearance."""
    dist = np.asarray(dist)
    return (_cells((dist <= SAFE), f"fill:var(--ea-{role}-wash)", v)
            + _cells((dist > SAFE) & (dist <= CAP), f"fill:var(--ea-{role}-wash);fill-opacity:0.45", v))


def _poly(points, v: _View, role: str, width: float = 2.0, dashed: bool = False, opacity: float = 1.0) -> str:
    pts = [(v.x(p[0]), v.y(p[1])) for p in points if math.isfinite(p[0]) and math.isfinite(p[1])]
    if len(pts) < 2:
        return ""
    dash = ";stroke-dasharray:4 3" if dashed else ""
    fade = f";stroke-opacity:{opacity}" if opacity < 1 else ""
    return (f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" style="fill:none;stroke:var(--ea-{role});'
            f'stroke-width:{width};stroke-linecap:round;stroke-linejoin:round{dash}{fade}"/>')


def _robot(pose, v: _View, role: str = "ink-2") -> str:
    """The robot from above: a disc of its radius, light inside, with a line from its middle in the direction it
    faces; purple when it hit something."""
    x, y, heading = pose
    cx, cy, r = v.x(x), v.y(y), round(RADIUS * v.scale, 1)
    fill = "var(--ea-loss-wash)" if role == "loss" else "var(--ea-page)"
    hx, hy = v.x(x + RADIUS * math.cos(heading)), v.y(y + RADIUS * math.sin(heading))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{fill};fill-opacity:0.6;stroke:var(--ea-{role});'
            f'stroke-width:1.6"/><line x1="{cx}" y1="{cy}" x2="{hx}" y2="{hy}" style="stroke:var(--ea-{role});'
            f'stroke-width:1.6;stroke-linecap:round"/>')


def _carrot(point, v: _View) -> str:
    """The local goal on the route: a small ring."""
    return (f'<circle cx="{v.x(point[0])}" cy="{v.y(point[1])}" r="3.4" style="fill:var(--ea-page);stroke:var(--ea-ink);'
            f'stroke-width:1.4"/>')


def _ends(v: _View, w: dict) -> str:
    """The start as a dot and the goal as a dashed ring, each with its name."""
    sx, sy = v.x(START[0]), v.y(START[1])
    gx, gy = v.x(GOAL_XY[0]), v.y(GOAL_XY[1])
    return (f'<circle cx="{sx}" cy="{sy}" r="3.6" style="fill:var(--ea-ink)"/>'
            f'<text x="{sx}" y="{sy + 17}" style="font-size:11px;fill:var(--ea-ink-2);text-anchor:middle;{_HALO}">'
            f'{html.escape(w["start"])}</text>'
            f'<circle cx="{gx}" cy="{gy}" r="5.5" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1.6;'
            f'stroke-dasharray:3 2"/>'
            f'<text x="{gx}" y="{gy - 10}" style="font-size:11px;fill:var(--ea-ink-2);text-anchor:middle;{_HALO}">'
            f'{html.escape(w["goal"])}</text>')


def _fan(arcs, pose, v: _View, chosen=None, role: str = "ink", safe_too: bool = True) -> str:
    """The arcs of the window: the rejected ones in purple, the safe ones thin and light, the chosen one on top."""
    out = []
    for poses, safe, _ in arcs:
        line = [pose[:2]] + [p[:2] for p in poses]
        if not safe:
            out.append(_poly(line, v, "loss", 1.0, opacity=0.75))
        elif safe_too:
            out.append(_poly(line, v, "ink-3", 0.9, opacity=0.8))
    if chosen is not None:
        out.append(_poly([pose[:2]] + [p[:2] for p in chosen], v, role, 2.4))
    return "".join(out)


def _ticks(v: _View, lang: str) -> str:
    """The meters along the bottom and the left side: every meter for the room, every half meter up close."""
    step = 1.0 if v.x1 - v.x0 > 3 else 0.5
    out = [f'<rect x="{v.left}" y="{v.top}" width="{v.width}" height="{v.height}" style="fill:none;stroke:var(--ea-line);'
           f'stroke-width:1"/>']
    m = math.ceil(v.x0 / step - 1e-9) * step
    while m <= v.x1 + 1e-9:
        out.append(f'<text x="{v.x(m)}" y="{round(v.top + v.height + 15, 1)}" style="font-size:11px;fill:var(--ea-ink-3);'
                   f'text-anchor:middle">{num(m, lang)}</text>')
        m += step
    m = math.ceil(v.y0 / step - 1e-9) * step
    while m <= v.y1 + 1e-9:
        out.append(f'<text x="{v.left - 6}" y="{v.y(m) + 4}" style="font-size:11px;fill:var(--ea-ink-3);'
                   f'text-anchor:end">{num(m, lang)}</text>')
        m += step
    return "".join(out)


def view_svg(v: _View, title: str, alt: str, lang: str, layers: str) -> str:
    """A part of the room from above in a figure of its own: the floor with its meters, the title, and the layers,
    cut off at the edge of the view."""
    W, H = round(v.left + v.width + 8), round(v.top + v.height + 24)
    head = (f'<text x="{v.left}" y="16" style="font-size:13.5px;font-weight:600;fill:var(--ea-ink)">{html.escape(title)}'
            f'</text>' if title else "")
    clip = f"ea-nav-{zlib.crc32(repr((v, title, alt, layers[:200])).encode()):08x}"
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{W}px)"><svg viewBox="0 0 {W} {H}" aria-hidden="true" style="width:100%;height:auto;'
            f'font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{head}{_ticks(v, lang)}'
            f'<clipPath id="{clip}"><rect x="{v.left}" y="{v.top}" width="{v.width}" height="{v.height}"/></clipPath>'
            f'<g clip-path="url(#{clip})">{layers}</g></svg></figure>')


# --- the figures of the idea -------------------------------------------------------------------------------------------

FAN_STEP = 16         # the moment of the second figure: 1.6 s into the drive without a new plan, in front of the box

IDEA_TEXT = {
    "en": {"map": "The route on the map", "fan": "55 arcs at {t} s", "two": "Without and with a new plan",
           "start": "start", "goal": "goal",
           "alt_map": "The room from above with the costmap of the map: a dark band within 0.28 m of every wall and of "
                      "the cabinet, a lighter band up to 0.5 m. The box is a dashed square, since the map does not have "
                      "it. The global route runs diagonally from the start, straight through the box, to the wide door "
                      "and the goal: {m} m.",
           "alt_fan": "The box up close, with the robot in front of it {t} s into the drive. Of its 55 arcs of one second, "
                      "{bad} run into the band within 0.28 m of the box and are drawn in purple; the arc the local planner "
                      "chooses is drawn thick, slower than before.",
           "alt_two": "The room with the whole box in the costmap. Without a new plan, the purple trail ends in front of "
                      "the box after {m_local} m, and the robot stands still there. With a new plan once a second, the "
                      "trail goes below the box, through the narrow door and up to the goal: {m_replan} m in {t} s."},
    "nl": {"map": "De route op de kaart", "fan": "55 bogen op {t} s", "two": "Zonder en met een nieuw plan",
           "start": "start", "goal": "doel",
           "alt_map": "De kamer van boven met de costmap van de kaart: een donkere band tot 0,28 m van elke muur en van de "
                      "kast, een lichtere band tot 0,5 m. De doos is een gestreept vierkant, want de kaart kent de doos "
                      "niet. De globale route loopt schuin vanaf de start, dwars door de doos, naar de brede deur en het "
                      "doel: {m} m.",
           "alt_fan": "De doos van dichtbij, met de robot voor de doos op {t} s. Van de 55 bogen van een seconde "
                      "lopen er {bad} de band tot 0,28 m van de doos in: paars getekend. De boog van de local planner "
                      "is dik getekend, langzamer dan eerst.",
           "alt_two": "De kamer met de hele doos in de costmap. Zonder nieuw plan eindigt het paarse spoor na {m_local} m "
                      "voor de doos, en staat de robot daar stil. Met een nieuw plan elke seconde loopt het spoor onder de "
                      "doos langs, door de smalle deur en omhoog naar het doel: {m_replan} m in {t} s."},
}


def _fan_at(m: Moment) -> list:
    return fan(m.pose, m.v, m.w, m.carrot, seen_costmap(_seen_mask(m.seen)))


def idea_html(lang: str) -> str:
    """The figures of the idea: the global route on the map, the arcs of the local planner at one moment, and the two
    drives."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    replan, _ = course_drive(True)
    local, _ = course_drive(False)
    none = np.zeros(len(BOX_POINTS), bool)
    first = replan[0]
    one = view_svg(ROOM, w["map"], w["alt_map"].format(m=meters(route_length(first.route), lang)), lang,
                   _cost(ROOM, seen_costmap(none)) + _obstacles(ROOM, none)
                   + _poly(first.route, ROOM, "ink-3", 1.8, dashed=True) + _ends(ROOM, w))
    m = local[FAN_STEP]
    arcs = _fan_at(m)
    chosen = arc(m.pose, *m.best)
    bad = sum(1 for a in arcs if not a[1])
    secs = seconds(FAN_STEP, lang)
    two = view_svg(NEAR_BOX, w["fan"].format(t=secs), w["alt_fan"].format(bad=bad, t=secs), lang,
                   _cost(NEAR_BOX, seen_costmap(_seen_mask(m.seen))) + _obstacles(NEAR_BOX, m.seen)
                   + _poly(m.route, NEAR_BOX, "ink-3", 1.6, dashed=True) + _robot(m.pose, NEAR_BOX)
                   + _fan(arcs, m.pose, NEAR_BOX, chosen) + _carrot(m.carrot, NEAR_BOX))
    three = view_svg(ROOM, w["two"], w["alt_two"].format(m_local=meters(trail_length(local), lang),
                                                         m_replan=meters(trail_length(replan), lang),
                                                         t=seconds(replan[-1].k, lang)), lang,
                     _cost(ROOM, DIST) + _obstacles(ROOM, replan[-1].seen)
                     + _poly([p.pose for p in replan], ROOM, "ink", 2.0)
                     + _poly([p.pose for p in local], ROOM, "loss", 2.0) + _robot(local[-1].pose, ROOM, "loss")
                     + _ends(ROOM, w))
    return one + two + three


# --- the slider over the time of the drive ----------------------------------------------------------------------------

def _slider_steps() -> list:
    last = course_drive(True)[0][-1].k
    return sorted(set(list(range(0, last, 5)) + [last]))


TIMES = tuple(round(k * DT, 1) for k in _slider_steps())

EXPLORE_TEXT = {
    "en": {"title": "{t} s into the drive", "start": "start", "goal": "goal",
           "alt": "The room from above, {t} s into the drive: the costmap, the global route dashed, the trail of the "
                  "robot so far, the robot, and the arcs the local planner tries at this moment, the rejected ones in "
                  "purple.",
           "head": "**{t} s**",
           "begin": "{head}: the robot stands still. The map does not have the box, and the global route runs "
                    "straight through it. The speed can grow by 0.1 m/s per step: the local planner takes {v} m/s.",
           "map": "{head}: the map does not have the box, and the global route runs straight through it. The robot "
                  "{move}.",
           "seen": "{head}: the lidar has seen the box, within 1 m. Its points are in the costmap now, and the global "
                   "planner planned a new route: below the box and through the narrow door.",
           "drive": "{head}: the robot {move}. {bad} of the 55 arcs come within 0.28 m of {where}.",
           "safe": "{head}: the robot {move}. All 55 arcs stay further than 0.28 m from every obstacle.",
           "slow": "{head}: the robot slows down to {v} m/s: a faster arc would end past the goal, facing away from it.",
           "goal_reached": "{head}: the robot reaches the goal, after {m} m.",
           "straight": "drives straight ahead at {v} m/s", "left": "drives at {v} m/s and turns left at {w} rad/s",
           "right": "drives at {v} m/s and turns right at {w} rad/s",
           "box": "the box", "door": "the posts of the narrow door", "other": "an obstacle"},
    "nl": {"title": "{t} s na de start", "start": "start", "goal": "doel",
           "alt": "De kamer van boven, {t} s na de start: de costmap, de globale route gestreept, het spoor van de robot "
                  "tot nu toe, de robot, en de bogen van de local planner op dit moment, de afgewezen bogen in "
                  "paars.",
           "head": "**{t} s**",
           "begin": "{head}: de robot staat stil. De kaart kent de doos niet, en de globale route loopt er dwars "
                    "doorheen. De snelheid kan per stap 0,1 m/s groeien: de local planner neemt {v} m/s.",
           "map": "{head}: de kaart kent de doos niet, en de globale route loopt er dwars doorheen. De robot "
                  "{move}.",
           "seen": "{head}: de lidar heeft de doos gezien, binnen 1 m. De punten van de doos staan nu in de costmap, "
                   "en de global planner heeft een nieuwe route gepland: onder de doos langs en door de smalle deur.",
           "drive": "{head}: de robot {move}. Van de 55 bogen komen er {bad} binnen 0,28 m van {where}.",
           "safe": "{head}: de robot {move}. Alle 55 bogen blijven verder dan 0,28 m van elk obstakel.",
           "slow": "{head}: de robot remt af tot {v} m/s: een snellere boog zou voorbij het doel eindigen, met de "
                   "voorkant van het doel af.",
           "goal_reached": "{head}: de robot is bij het doel, na {m} m.",
           "straight": "rijdt rechtdoor met {v} m/s", "left": "rijdt {v} m/s en draait {w} rad/s naar links",
           "right": "rijdt {v} m/s en draait {w} rad/s naar rechts",
           "box": "de doos", "door": "de posten van de smalle deur", "other": "een obstakel"},
}


def _step_of(v) -> int:
    """The slider's value in seconds as the nearest step of the slider."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return 0
    if not math.isfinite(v):
        return 0
    return min(_slider_steps(), key=lambda k: abs(k * DT - v))


def _move(t: dict, v: float, w: float, lang: str) -> str:
    if abs(w) < 0.005:
        return t["straight"].format(v=num(v, lang))
    return t["left" if w > 0 else "right"].format(v=num(v, lang), w=num(abs(w), lang))


def _where(t: dict, arcs) -> str:
    """What the rejected arcs come close to: the box, the posts of the narrow door, or another obstacle."""
    poses = np.array([p[:2] for poses, safe, _ in arcs if not safe for p in poses])
    near = np.hypot(POINTS[:, 0][:, None] - poses[:, 0], POINTS[:, 1][:, None] - poses[:, 1]).min(axis=1) <= SAFE + CELL
    if near[len(GP.POINTS):].any():
        return t["box"]
    hit = POINTS[:len(GP.POINTS)][near[:len(GP.POINTS)]]
    if len(hit) and np.all(np.abs(hit[:, 0] - 3.05) < 0.1) and np.all(hit[:, 1] < 2.0):
        return t["door"]
    return t["other"]


def said(k: int, lang: str) -> str:
    """The sentence under the slider at step k."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    moments, _ = course_drive(True)
    m = moments[k]
    head = t["head"].format(t=seconds(k, lang))
    if m.best is None:
        return t["goal_reached"].format(head=head, m=meters(trail_length(moments), lang))
    if k == 0:
        return t["begin"].format(head=head, v=num(m.best[0], lang))
    move = _move(t, m.best[0], m.best[1], lang)
    seen_now = _seen_mask(m.seen).any()
    seen_before = _seen_mask(moments[max(k - 5, 0)].seen).any()
    if not seen_now:
        return t["map"].format(head=head, move=move)
    if not seen_before:
        return t["seen"].format(head=head)
    if m.best[0] < V_MAX - 1e-9 and math.hypot(m.pose[0] - GOAL_XY[0], m.pose[1] - GOAL_XY[1]) < 0.5:
        return t["slow"].format(head=head, v=num(m.best[0], lang))
    arcs = _fan_at(m)
    bad = sum(1 for a in arcs if not a[1])
    if bad:
        return t["drive"].format(head=head, move=move, bad=bad, where=_where(t, arcs))
    return t["safe"].format(head=head, move=move)


def time_frame(v, lang: str) -> tuple:
    """For the slider: the drive with a new plan once a second, at v seconds, and the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    k = _step_of(v)
    moments, _ = course_drive(True)
    m = moments[k]
    layers = (_cost(ROOM, seen_costmap(_seen_mask(m.seen))) + _obstacles(ROOM, m.seen)
              + _poly(m.route, ROOM, "ink-3", 1.6, dashed=True) + _poly([p.pose for p in moments[:k + 1]], ROOM, "ink"))
    if m.best is not None:
        layers += _fan(_fan_at(m), m.pose, ROOM, arc(m.pose, *m.best), safe_too=False) + _carrot(m.carrot, ROOM)
    layers += _robot(m.pose, ROOM) + _ends(ROOM, t)
    secs = seconds(k, lang)
    return view_svg(ROOM, t["title"].format(t=secs), t["alt"].format(t=secs), lang, layers), said(k, lang)


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED, _SLOW = GP._STOPPED, GP._SLOW
PICTURE_SECONDS = 3   # what the learner's function gets for one picture
DRIVE_SECONDS = 10    # and for a whole drive with their local planner


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds_: float = PICTURE_SECONDS):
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


def _as_poses(value):
    """The learner's arc as a list of (x, y, heading) of finite floats, or None."""
    if not isinstance(value, (list, tuple)) or not 0 < len(value) <= 1000:
        return None
    out = []
    for p in value:
        try:
            x, y, h = (float(c) for c in p)
        except Exception:   # noqa: BLE001
            return None
        if not all(math.isfinite(c) for c in (x, y, h)):
            return None
        out.append((x, y, h))
    return out


def _as_map(value):
    """The learner's costmap as a float array of 40 rows and 60 columns of finite numbers, or None."""
    try:
        a = np.asarray(value)
        if a.shape != (ROWS, COLS) or a.dtype == object:
            return None
        a = a.astype(float)
    except Exception:   # noqa: BLE001
        return None
    return a if np.all(np.isfinite(a)) else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

ARC_V = (0.1, 0.2, 0.3, 0.4)           # the arcs of the first picture: 4 speeds
ARC_W = (-1.5, -0.75, 0.0, 0.75, 1.5)  # and 5 turn rates, from the start

PICTURE_TEXT = {
    "en": {
        "arc": {
            "title": "Your arcs",
            "head": "Your `arc` from the start, for 4 speeds from 0.1 to 0.4 m/s and 5 turn rates from −1.5 to 1.5 rad/s: "
                    "20 arcs of one second in blue. Dashed, the course's arcs where yours differ.",
            "same": "Right: your 20 arcs match the course's. Straight ahead at 0.4 m/s, the robot gets 0.40 m in one "
                    "second; at 1.5 rad/s, it turns 1.5 rad, 86°.",
            "other": "Your arcs end elsewhere than the course's for {n} of the 20 pairs of speeds.",
            "none": "Your `arc` stops with an error, takes too long or gives something other than a list of poses "
                    "(x, y, heading): there is nothing to draw yet."},
        "costmap": {
            "title": "Your costmap",
            "head": "Your `costmap(POINTS)`: in blue, the cells within 0.28 m of a point, and lighter, the cells within "
                    "0.5 m. Purple: cells where your band and the course's differ.",
            "same": "Right: {n} of the 2400 cells lie within 0.28 m of a point. The global planner keeps the robot's "
                    "middle out of them.",
            "other": "Your costmap differs from the course's in {n} of the 2400 cells, by up to {d} m.",
            "none": "Your `costmap` stops with an error, takes too long or gives something other than a grid of 40 "
                    "rows and 60 columns of numbers: there is nothing to draw yet."},
        "choose": {
            "title": "A drive with your local planner",
            "head": "The whole drive with your `choose` as the local planner, the course's global planner and a new "
                    "plan once a second: your trail in blue. Dashed, the course's trail where yours differs.",
            "same": "Right: your local planner brings the robot to the goal in {t} s, along {m} m, and the edge of "
                    "the robot stays at least {gap} m from the box.",
            "goal": "Your local planner brings the robot to the goal in {t} s, along {m} m. The course's takes {want} s.",
            "crash": "Your robot hits an obstacle after {t} s: the purple disc. Does `choose` score only the arcs "
                     "that stay further than `SAFE` from every obstacle?",
            "stopped": "Your robot stops after {t} s and stays put, {m} m from the goal.",
            "still": "Your robot does not move from the start.",
            "time": "After {t} s, your robot is still {m} m from the goal.",
            "none": "Your `choose` stops with an error, takes too long or gives something other than a pair of "
                    "speeds: there is nothing to draw yet."},
        "start": "start", "goal": "goal",
    },
    "nl": {
        "arc": {
            "title": "Je bogen",
            "head": "Je `arc` vanaf de start, voor 4 snelheden van 0,1 tot 0,4 m/s en 5 draaisnelheden van −1,5 tot "
                    "1,5 rad/s: 20 bogen van een seconde in blauw. Gestreept de bogen van de course als jouw bogen "
                    "verschillen.",
            "same": "Goed: je 20 bogen vallen samen met de bogen van de course. Rechtdoor met 0,4 m/s komt de robot in een "
                    "seconde 0,40 m ver; met 1,5 rad/s draait de robot 1,5 rad, 86°.",
            "other": "Je bogen eindigen op een andere plek dan de bogen van de course, voor {n} van de 20 paren snelheden.",
            "none": "Je `arc` stopt met een fout, duurt te lang of geeft iets anders dan een lijst poses "
                    "(x, y, richting): er valt nog niets te tekenen."},
        "costmap": {
            "title": "Je costmap",
            "head": "Je `costmap(POINTS)`: in blauw de cellen tot 0,28 m van een punt, en lichter de cellen tot 0,5 m. "
                    "Paars: cellen in een andere band dan in de costmap van de course.",
            "same": "Goed: {n} van de 2400 cellen liggen binnen 0,28 m van een punt. De global planner houdt het "
                    "midden van de robot daaruit.",
            "other": "Je costmap verschilt van de costmap van de course in {n} van de 2400 cellen, tot {d} m.",
            "none": "Je `costmap` stopt met een fout, duurt te lang of geeft iets anders dan een raster van 40 rijen en "
                    "60 kolommen met getallen: er valt nog niets te tekenen."},
        "choose": {
            "title": "Een rit met jouw local planner",
            "head": "De hele rit met jouw `choose` als local planner, de global planner van de course en elke seconde "
                    "een nieuw plan: je spoor in blauw. Gestreept het spoor van de course als jouw spoor verschilt.",
            "same": "Goed: je local planner brengt de robot in {t} s naar het doel, over {m} m, en de rand van de "
                    "robot blijft minstens {gap} m van de doos.",
            "goal": "Je local planner brengt de robot in {t} s naar het doel, over {m} m. De course doet er {want} s "
                    "over.",
            "crash": "Je robot botst na {t} s tegen een obstakel: de paarse schijf. Geeft `choose` alleen een score "
                     "aan de bogen verder dan `SAFE` van elk obstakel?",
            "stopped": "Je robot stopt na {t} s en blijft staan, {m} m van het doel.",
            "still": "Je robot komt niet van de start af.",
            "time": "Na {t} s is je robot nog {m} m van het doel.",
            "none": "Je `choose` stopt met een fout, duurt te lang of geeft iets anders dan een paar snelheden: er "
                    "valt nog niets te tekenen."},
        "start": "start", "goal": "doel",
    },
}


def arc_picture(seen) -> str:
    lang = _lang(seen.lang)
    a = PICTURE_TEXT[lang]
    w = a["arc"]
    fn = _fn(seen)
    pairs = [(v, w_) for v in ARC_V for w_ in ARC_W]

    def make():
        return [_as_poses(fn(START, v, w_)) for v, w_ in pairs]
    got = None if fn is None else _call(make)
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    v_ = NEAR_START
    layers, differ = "", 0
    for (v, w_), mine in zip(pairs, got):
        want = arc(START, v, w_)
        if len(mine) != len(want) or any(not math.isclose(p, q, rel_tol=1e-6, abs_tol=1e-9)
                                         for a_, b_ in zip(mine, want) for p, q in zip(a_, b_)):
            differ += 1
            layers += _poly([START[:2]] + [p[:2] for p in want], v_, "ink-3", 1.4, dashed=True)
    layers = _robot(START, v_) + layers
    for mine in got:
        layers += _poly([START[:2]] + [p[:2] for p in mine], v_, "pred", 1.8)
        layers += f'<circle cx="{v_.x(mine[-1][0])}" cy="{v_.y(mine[-1][1])}" r="2.2" style="fill:var(--ea-pred)"/>'
    body = view_svg(v_, "", w["title"], lang, layers)
    say = w["same"] if differ == 0 else w["other"].format(n=differ)
    return yours.figure(w["title"], _note(w["head"]) + body + _note(say), alt=w["title"])


def _band(dist) -> np.ndarray:
    """Which band of the costmap each cell is in: 0 within SAFE, 1 within CAP, 2 beyond."""
    return np.where(dist <= SAFE, 0, np.where(dist <= CAP, 1, 2))


def costmap_picture(seen) -> str:
    lang = _lang(seen.lang)
    a = PICTURE_TEXT[lang]
    w = a["costmap"]
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: _as_map(fn(np.array(POINTS))))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    wrong = ~np.isclose(got, DIST, rtol=1e-6, atol=1e-9)
    other_band = _band(got) != _band(DIST)
    layers = (_cost(ROOM, got, "pred") + _cells(other_band, "fill:var(--ea-loss)", ROOM)
              + _obstacles(ROOM, np.ones(len(BOX_POINTS), bool)))
    body = view_svg(ROOM, "", w["title"], lang, layers)
    if not wrong.any():
        say = w["same"].format(n=int((DIST <= SAFE).sum()))
    else:
        say = w["other"].format(n=int(wrong.sum()), d=num(float(np.max(np.abs(got - DIST))), lang))
    return yours.figure(w["title"], _note(w["head"]) + body + _note(say), alt=w["title"])


def _pair(value) -> tuple:
    v, w = value
    v, w = float(v), float(w)
    if not (math.isfinite(v) and math.isfinite(w)):
        raise ValueError("not a pair of finite speeds")
    return v, w


def choose_picture(seen) -> str:
    lang = _lang(seen.lang)
    a = PICTURE_TEXT[lang]
    w = a["choose"]
    fn = _fn(seen)

    def mine(pose, v, w_, carrot, dist):
        return _pair(fn(pose, v, w_, carrot, dist))
    got = None if fn is None else _call(lambda: drive(True, choose_=mine), DRIVE_SECONDS)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    moments, end = got
    course, _ = course_drive(True)
    trail = [m.pose for m in moments]
    same = end == "goal" and len(moments) == len(course) and all(
        math.hypot(p.pose[0] - q.pose[0], p.pose[1] - q.pose[1]) < 1e-6 for p, q in zip(moments, course))
    layers = _cost(ROOM, DIST) + _obstacles(ROOM, moments[-1].seen)
    if not same:
        layers += _poly([m.pose for m in course], ROOM, "ink-3", 1.6, dashed=True)
    layers += _poly(trail, ROOM, "pred", 2.0) + _robot(trail[-1], ROOM, "loss" if end == "crash" else "ink-2")
    layers += _ends(ROOM, a)
    body = view_svg(ROOM, "", w["title"], lang, layers)
    t_ = seconds(moments[-1].k, lang)
    left = meters(math.hypot(trail[-1][0] - GOAL_XY[0], trail[-1][1] - GOAL_XY[1]), lang)
    if same:
        say = w["same"].format(t=t_, m=meters(trail_length(moments), lang),
                               gap=meters(nearest(moments, BOX_POINTS) - RADIUS, lang))
    elif end == "goal":
        say = w["goal"].format(t=t_, m=meters(trail_length(moments), lang), want=seconds(course[-1].k, lang))
    elif end == "crash":
        say = w["crash"].format(t=t_)
    elif end == "stopped":
        k = stop_step(moments)
        say = w["still"] if k == 0 else w["stopped"].format(t=seconds(k, lang), m=left)
    else:
        say = w["time"].format(t=t_, m=left)
    return yours.figure(w["title"], _note(w["head"]) + body + _note(say), alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "safe" is the choice question at the end.
REQUIRED = ["arc", "costmap", "choose", "safe"]

_named, _DOTS, _SAME_TEXTS = GP._named, GP._DOTS, GP._SAME_TEXTS


def _short(v) -> str:
    out = repr(v)
    return out if len(out) <= 60 else out[:60] + "…"


def _g(x: float) -> str:
    """A number as code shows it, rounded to 3 decimals: 1.442, 0.08, 0."""
    out = f"{round(float(x), 3) + 0.0:g}"
    return "0" if out == "-0" else out


def show_poses(v) -> dict:
    """An arc in words, for the check's messages: how many poses, and where it ends."""
    poses = _as_poses(v)
    if poses is None:
        return {"en": f"`{_short(v)}`, not a list of poses", "nl": f"`{_short(v)}`, geen lijst poses"}
    last = "(" + ", ".join(_g(c) for c in poses[-1]) + ")"
    if len(poses) == 1:
        return {"en": f"one pose, `{last}`", "nl": f"één pose, `{last}`"}
    return {"en": f"{len(poses)} poses, ending at `{last}`", "nl": f"{len(poses)} poses, tot `{last}`"}


def show_map(v) -> dict:
    """A costmap in words: its size and its smallest and largest distance."""
    try:
        a = np.asarray(v)
        if a.ndim == 2 and a.dtype != object and a.size > 0:
            a = a.astype(float)
            lo, hi = _g(np.min(a)), _g(np.max(a))
            return {"en": f"a grid of {a.shape[0]} rows and {a.shape[1]} columns, from {lo} to {hi}",
                    "nl": f"een raster van {a.shape[0]} rijen en {a.shape[1]} kolommen, van {lo.replace('.', ',')} tot "
                          f"{hi.replace('.', ',')}"}
    except Exception:   # noqa: BLE001
        pass
    return {"en": f"`{_short(v)}`, not a grid", "nl": f"`{_short(v)}`, geen raster"}


def show_pair(v) -> dict:
    """A choice of the local planner in words: the pair of speeds, as code shows it."""
    try:
        a, b = v
        out = f"`({_g(a)}, {_g(b)})`"
        return {"en": out, "nl": out}
    except Exception:   # noqa: BLE001
        return {"en": f"`{_short(v)}`, not a pair of speeds", "nl": f"`{_short(v)}`, geen paar snelheden"}


# exercise 1: arc, from the start first, then other poses and speeds, a turn on the spot and a straight line
ARC_CASES = [((1.05, 1.05, 0.0), 0.4, 0.5), ((2.85, 1.27, 0.06), 0.38, 0.08), ((0.0, 0.0, 1.57), 0.2, -1.0),
             ((1.0, 2.0, 3.0), 0.0, 0.5), ((3.0, 1.0, -0.5), 0.4, 0.0)]
_ARC_START = ("import numpy as np\n\n"
              "DT = 0.1     # one step lasts a tenth of a second\n"
              "STEPS = 10   # an arc looks one second ahead\n\n\n"
              "def arc(pose, v, w):\n"
              "    x, y, heading = pose\n"
              "    poses = []\n"
              "    for k in range(STEPS):\n"
              "        x = ...\n"
              "        y = ...\n"
              "        heading = ...\n"
              "        poses.append((x, y, heading))\n"
              "    return poses\n")


def _arc(x: str = "x + v * np.cos(heading) * DT", y: str = "y + v * np.sin(heading) * DT",
         heading: str = "heading + w * DT") -> str:
    out = _ARC_START.replace("x = ...", f"x = {x}").replace("y = ...", f"y = {y}")
    return out.replace("heading = ...", f"heading = {heading}")


_ARC = _arc()
_ARC_NO_DT = _arc("x + v * np.cos(heading)", "y + v * np.sin(heading)", "heading + w")
_ARC_SWAPPED = _arc("x + v * np.sin(heading) * DT", "y + v * np.cos(heading) * DT")
_ARC_TURN_V = _arc(heading="heading + v * DT")
_ARC_TURN_NO_DT = _arc(heading="heading + w")
_ARC_NO_V = _arc("x + np.cos(heading) * DT", "y + np.sin(heading) * DT")

# exercise 2: costmap, the points of the room and the box first, then a few points of their own
COST_CASES = [
    (_named(POINTS, "POINTS"),),
    (_named([[0.05, 0.05]], "np.array([[0.05, 0.05]])"),),
    (_named([[3.0, 2.0], [5.95, 0.05]], "np.array([[3.0, 2.0], [5.95, 0.05]])"),),
    (_named([[1.23, 2.47], [4.44, 1.17], [0.91, 3.08]], "np.array([[1.23, 2.47], [4.44, 1.17], [0.91, 3.08]])"),),
]
_COST_START = ("import numpy as np\n\n"
               "CELL = 0.1            # a cell is 10 by 10 cm\n"
               "ROWS, COLS = 40, 60   # the room is 4 m deep and 6 m wide\n\n\n"
               "def costmap(points):\n"
               "    dist = np.zeros((ROWS, COLS))\n"
               "    for r in range(ROWS):\n"
               "        for c in range(COLS):\n"
               "            center = ...\n"
               "            dist[r, c] = ...\n"
               "    return dist\n")


def _cost_code(center: str = "((c + 0.5) * CELL, (r + 0.5) * CELL)",
               value: str = "np.min(np.linalg.norm(points - center, axis=1))") -> str:
    return _COST_START.replace("center = ...", f"center = {center}").replace("] = ...", f"] = {value}")


_COST = _cost_code()
_COST_CORNER = _cost_code(center="(c * CELL, r * CELL)")
_COST_SWAPPED = _cost_code(center="((r + 0.5) * CELL, (c + 0.5) * CELL)")
_COST_CELLS = _cost_code(center="(c + 0.5, r + 0.5)")
_COST_AXIS0 = _cost_code(value="np.min(np.linalg.norm(points - center, axis=0))")
_COST_WHOLE = _cost_code(value="np.min(np.linalg.norm(points - center))")
_COST_MAX = _cost_code(value="np.max(np.linalg.norm(points - center, axis=1))")
_COST_SQUARED = _cost_code(value="np.min(np.sum((points - center) ** 2, axis=1))")

# exercise 3: choose, at moments of the drive: in front of the narrow door first, then at the start, along the box, in
# front of the box without a new plan, near the goal, and on a floor where every cell is 1 m from an obstacle
_DIST = _named(DIST, "dist")
CHOOSE_CASES = [
    ((2.84, 1.27, 0.08), 0.4, 0.0, (3.35, 1.55), _DIST),
    ((1.05, 1.05, 0.0), 0.0, 0.0, (1.55, 1.45), _DIST),
    ((1.26, 1.1, 0.44), 0.4, 0.2, (1.85, 1.15), _DIST),
    ((2.68, 1.25, 0.06), 0.4, 0.1, (3.25, 1.35), _DIST),
    ((3.1, 1.29, 0.14), 0.37, 0.2, (3.45, 1.65), _DIST),
    ((4.53, 2.94, 0.78), 0.4, -0.06, (4.85, 3.25), _DIST),
    ((1.63, 1.41, 0.85), 0.27, 0.1, (2.05, 1.95), _DIST),
    ((1.69, 1.48, 0.87), 0.17, 0.0, (2.15, 2.05), _DIST),
    ((1.76, 1.56, 0.85), 0.03, 0.0, (2.25, 2.15), _DIST),
    ((2.84, 1.27, 0.08), 0.4, 0.0, (3.35, 1.55), _named(np.ones((ROWS, COLS)), "np.ones((40, 60))")),
]
_CHOOSE_START = ("import numpy as np\n\n"
                 "SAFE = 0.28   # closer than this to an obstacle counts as a crash\n"
                 "CAP = 0.5     # clearance beyond this earns nothing more\n"
                 "V_MAX = 0.4   # the top speed in m/s\n\n\n"
                 "def choose(pose, v, w, carrot, dist):\n"
                 "    best, best_score = (0.0, 0.0), -1000.0\n"
                 "    for v_try, w_try in window(v, w):\n"
                 "        poses = arc(pose, v_try, w_try)\n"
                 "        clear = 1000.0\n"
                 "        for x, y, heading in poses:\n"
                 "            clear = ...\n"
                 "        if ...:\n"
                 "            x, y, heading = poses[-1]\n"
                 "            dx, dy = carrot[0] - x, carrot[1] - y\n"
                 "            toward = (np.cos(heading) * dx + np.sin(heading) * dy) / np.linalg.norm([dx, dy])\n"
                 "            score = ...\n"
                 "            if score > best_score:\n"
                 "                best, best_score = (v_try, w_try), score\n"
                 "    return best\n")


def _ch(clear: str = "min(clear, dist[int(y / CELL), int(x / CELL)])", safe: str = "clear > SAFE",
        score_: str = "toward + min(clear, CAP) + v_try / V_MAX") -> str:
    out = _CHOOSE_START.replace("clear = ...", f"clear = {clear}").replace("if ...:", f"if {safe}:")
    return out.replace("score = ...", f"score = {score_}")


_CH = _ch()
_CH_NO_REJECT = _ch(safe="clear >= 0")
_CH_RADIUS = _ch(safe="clear > 0.2")
_CH_REVERSED = _ch(safe="clear <= SAFE")
_CH_NO_SPEED = _ch(score_="toward + min(clear, CAP)")
_CH_NO_CAP = _ch(score_="toward + clear + v_try / V_MAX")
_CH_NO_HEADING = _ch(score_="min(clear, CAP) + v_try / V_MAX")
_CH_UNSCALED = _ch(score_="toward + min(clear, CAP) + v_try")
_CH_MAX = _ch(clear="max(clear, dist[int(y / CELL), int(x / CELL)])")
_CH_LAST = _ch(clear="dist[int(y / CELL), int(x / CELL)]")
_CH_SWAPPED = _ch(clear="min(clear, dist[int(x / CELL), int(y / CELL)])")
_SWAPPED_INDEX = r"dist\[\s*int\(\s*x\b"   # the row of the costmap taken from x


EXERCISES = {
    "arc": FunctionBox(
        name="arc",
        picture=arc_picture,
        function="arc",
        names={},
        start=_ARC_START,
        solution=_ARC,
        show=show_poses,
        visible=ARC_CASES[:1],
        hidden=ARC_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-dt", wrong=_ARC_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}. Without `DT`, every step moves the robot `v` meters and turns it `w` radians, as if a step lasted a whole second: the arc of one second becomes ten seconds long. Multiply each change by `DT`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Zonder `DT` rijdt de robot elke stap `v` meter en draait de robot `w` radialen, alsof een stap een hele seconde duurt: de boog van een seconde wordt tien seconden lang. Vermenigvuldig elke verandering met `DT`."),
            Mistake("swapped", wrong=_ARC_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}. Your `x` grows with the sine of the heading and your `y` with the cosine: at heading 0, the robot then drives sideways, along y. Facing along x, the cosine is 1: `x` takes `np.cos(heading)`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `x` groeit met de sinus van de richting en je `y` met de cosinus: bij richting 0 rijdt de robot dan zijwaarts, langs y. Kijkt de robot langs x, dan is de cosinus 1: `x` krijgt `np.cos(heading)`."),
            Mistake("turn-v", wrong=_ARC_TURN_V,
                    en="`{call}` gives {got}, and it should give {want}. Your heading changes by `v * DT`, the distance of the step. The turn rate is `w`, in radians per second.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je richting verandert met `v * DT`, de afstand van de stap. De draaisnelheid is `w`, in radialen per seconde."),
            Mistake("turn-no-dt", wrong=_ARC_TURN_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}. Your heading turns `w` radians every step, ten times as much as in a tenth of a second: `w` is in radians per second. Multiply by `DT`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je richting draait elke stap `w` radialen, tien keer zo veel als in een tiende seconde: `w` is in radialen per seconde. Vermenigvuldig met `DT`."),
            Mistake("no-v", wrong=_ARC_NO_V,
                    en="`{call}` gives {got}, and it should give {want}. Your robot moves `DT` meters every step, 10 cm, whatever its speed. The distance of a step is the speed `v` times `DT`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je robot rijdt elke stap `DT` meter, 10 cm, wat de snelheid ook is. De afstand van een stap is de snelheid `v` keer `DT`."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the new `x`, the new `y` and the new `heading` after one step of `DT`.",
                      "nl": "Vervang de drie keer `...`: de nieuwe `x`, de nieuwe `y` en de nieuwe `heading` na één stap van `DT`."},
            "arguments": {"en": "The check calls `{call}`, with a pose and two speeds, and the `def` line of your function has another number of names between its parentheses. Can you keep `(pose, v, w)`?",
                          "nl": "De check roept `{call}` aan, met een pose en twee snelheden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pose, v, w)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each step add `v * np.cos(heading) * DT` to `x`, `v * np.sin(heading) * DT` to `y`, and `w * DT` to `heading`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke stap `v * np.cos(heading) * DT` op bij `x`, `v * np.sin(heading) * DT` bij `y`, en `w * DT` bij `heading`?"},
            "almost": {"en": "Right for `arc((1.05, 1.05, 0.0), 0.4, 0.5)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `pose`, `v` and `w` it gets?",
                       "nl": "Goed voor `arc((1.05, 1.05, 0.0), 0.4, 0.5)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `pose`, `v` en `w` uit de aanroep?"},
            "correct": {"en": "Right: at 0.4 m/s and 0.5 rad/s, the robot ends one second later at (1.44, 1.14), turned 0.5 rad to the left: 40 cm along a gentle bend.",
                        "nl": "Goed: met 0,4 m/s en 0,5 rad/s staat de robot een seconde later op (1,44; 1,14), 0,5 rad naar links gedraaid: 40 cm langs een flauwe bocht."},
        },
    ),
    "costmap": FunctionBox(
        name="costmap",
        picture=costmap_picture,
        function="costmap",
        names={},
        start=_COST_START,
        solution=_COST,
        show=show_map,
        visible=COST_CASES[:1],
        hidden=COST_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("corner", wrong=_COST_CORNER,
                    en="`{call}` gives {got}, and it should give {want}. Your `center` is the lower left corner of the cell, not its middle: every distance is measured from a spot 7 cm off. The middle of cell (r, c) lies half a cell further along each side.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `center` is de hoek linksonder van de cel, niet het midden: elke afstand wordt gemeten vanaf een plek 7 cm ernaast. Het midden van cel (r, c) ligt langs elke kant een halve cel verder."),
            Mistake("swapped", wrong=_COST_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}. Your `center` takes x from the row and y from the column. The column `c` runs across the room, along x, and the row `r` runs along y: the point is (x, y), with x first.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `center` haalt x uit de rij en y uit de kolom. De kolom `c` loopt dwars door de kamer, langs x, en de rij `r` loopt langs y: het punt is (x, y), met x eerst."),
            Mistake("cells", wrong=_COST_CELLS,
                    en="`{call}` gives {got}, and it should give {want}. Your `center` is in cells, and the points are in meters: the middle of cell (10, 10) then lies at (10.5, 10.5), far outside the room. Multiply by `CELL`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `center` is in cellen, en de punten zijn in meters: het midden van cel (10, 10) ligt dan op (10,5; 10,5), ver buiten de kamer. Vermenigvuldig met `CELL`."),
            Mistake("axis0", wrong=_COST_AXIS0,
                    en="`{call}` gives {got}, and it should give {want}. With `axis=0`, `np.linalg.norm` takes the length of each column: one number for all the differences in x and one for all the differences in y, not a distance per point. `axis=1` takes each row, each point.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Met `axis=0` neemt `np.linalg.norm` de lengte van elke kolom: één getal voor alle verschillen in x en één voor alle verschillen in y, geen afstand per punt. `axis=1` neemt elke rij, elk punt."),
            Mistake("whole", wrong=_COST_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}. Without `axis`, `np.linalg.norm` gives one number for the whole array, as if all the points together were one long vector. `axis=1` gives the distance to each point, and `np.min` the smallest.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Zonder `axis` geeft `np.linalg.norm` één getal voor de hele array, alsof alle punten samen één lange vector zijn. `axis=1` geeft de afstand tot elk punt, en `np.min` de kleinste."),
            Mistake("farthest", wrong=_COST_MAX,
                    en="`{call}` gives {got}, and it should give {want}. `np.max` gives the distance to the farthest point. The costmap needs the nearest obstacle: `np.min`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. `np.max` geeft de afstand tot het verste punt. De costmap heeft het dichtstbijzijnde obstakel nodig: `np.min`."),
            Mistake("squared", wrong=_COST_SQUARED,
                    en="`{call}` gives {got}, and it should give {want}. Your distance is squared: a point 0.5 m away gives 0.25, and the local planner compares the costmap with distances in meters. Take the square root, or use `np.linalg.norm`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je afstand staat in het kwadraat: een punt op 0,5 m geeft 0,25, en de local planner vergelijkt de costmap met afstanden in meters. Neem de wortel, of gebruik `np.linalg.norm`."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the `center` of cell (r, c) in meters, and the distance from it to the nearest point.",
                      "nl": "Vervang de twee keer `...`: het midden `center` van cel (r, c) in meters, en de afstand vanaf dat midden tot het dichtstbijzijnde punt."},
            "arguments": {"en": "The check calls `{call}`, with one array, and the `def` line of your function has another number of names between its parentheses. Can you keep `(points)`?",
                          "nl": "De check roept `{call}` aan, met één array, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(points)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `center` the middle of the cell, half a cell in from its lower left corner, and is `dist[r, c]` the smallest of the distances from `center` to the points?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `center` het midden van de cel, een halve cel vanaf de hoek linksonder, en is `dist[r, c]` de kleinste van de afstanden van `center` tot de punten?"},
            "almost": {"en": "Right for `costmap(POINTS)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `points` it gets?",
                       "nl": "Goed voor `costmap(POINTS)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `points` uit de aanroep?"},
            "correct": {"en": "Right: the middle of the start cell lies 0.99 m from the nearest point, and 875 of the 2400 cells lie within 0.28 m of a point.",
                        "nl": "Goed: het midden van de startcel ligt 0,99 m van het dichtstbijzijnde punt, en 875 van de 2400 cellen liggen binnen 0,28 m van een punt."},
        },
    ),
    "choose": FunctionBox(
        name="choose",
        picture=choose_picture,
        function="choose",
        names={"window": window, "arc": arc, "CELL": CELL},
        start=_CHOOSE_START,
        solution=_CH,
        show=show_pair,
        visible=CHOOSE_CASES[:1],
        hidden=CHOOSE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped-index", syntax=_SWAPPED_INDEX,
                    en="With `{line}`, the row of the costmap comes from `x`. In `dist`, as in the grid of the room, the row goes along y and the column along x: take the row from `y` and the column from `x`.",
                    nl="Met `{line}` komt de rij van de costmap uit `x`. In `dist` loopt de rij langs y en de kolom langs x, net als in het raster van de kamer: haal de rij uit `y` en de kolom uit `x`."),
            Mistake("swapped-index", matches=lambda got, text: re.search(_SWAPPED_INDEX, text) is not None,
                    en="`{call}` gives {got}, and it should give {want}. In your line for `clear`, the row of `dist` comes from `x`. In the costmap, as in the grid of the room, the row goes along y and the column along x: take the row from `y` and the column from `x`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. In je regel voor `clear` komt de rij van `dist` uit `x`. In de costmap loopt de rij langs y en de kolom langs x, net als in het raster van de kamer: haal de rij uit `y` en de kolom uit `x`."),
            Mistake("no-reject", wrong=_CH_NO_REJECT,
                    en="`{call}` gives {got}, and it should give {want}. Your `choose` scores every arc, even when it runs within `SAFE` of an obstacle or straight into it: the robot crashes. Score an arc only when `clear` is more than `SAFE`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `choose` geeft elke boog een score, ook als de boog binnen `SAFE` van een obstakel komt of er recht in rijdt: de robot botst. Geef een boog alleen een score als `clear` groter is dan `SAFE`."),
            Mistake("radius", wrong=_CH_RADIUS,
                    en="`{call}` gives {got}, and it should give {want}. You score every arc that stays further than 0.2 m, the robot's radius. The costmap knows each distance at the middle of a cell, up to 7 cm from where the robot is: compare with `SAFE`, 0.28 m.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je geeft elke boog een score als de boog verder blijft dan 0,2 m, de straal van de robot. De costmap kent elke afstand in het midden van een cel, tot 7 cm van de plek van de robot: vergelijk met `SAFE`, 0,28 m."),
            Mistake("reversed", wrong=_CH_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}. You score the arcs that come within `SAFE` of an obstacle, and pass over the safe ones. Which arcs may the robot drive?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je geeft de bogen binnen `SAFE` van een obstakel een score, en slaat de veilige bogen over. Welke bogen mag de robot rijden?"),
            Mistake("no-speed", wrong=_CH_NO_SPEED,
                    en="`{call}` gives {got}, and it should give {want}. Your `score` leaves out the speed, so a slow arc scores as well as a fast one, and the robot creeps along. Add `v_try / V_MAX`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `score` laat de snelheid weg: een langzame boog scoort dan even goed als een snelle, en de robot kruipt. Tel `v_try / V_MAX` erbij op."),
            Mistake("no-cap", wrong=_CH_NO_CAP,
                    en="`{call}` gives {got}, and it should give {want}. Without `min(clear, CAP)`, an arc far from everything earns more and more for its clearance, and the robot steers to the middle of open space, away from its route. Clearance beyond `CAP` earns nothing more.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Zonder `min(clear, CAP)` verdient een boog ver van alles steeds meer voor de ruimte eromheen, en stuurt de robot naar het midden van open ruimte, weg van de route. Ruimte boven `CAP` levert niets meer op."),
            Mistake("no-heading", wrong=_CH_NO_HEADING,
                    en="`{call}` gives {got}, and it should give {want}. Your `score` leaves out `toward`, so it does not matter where an arc ends: the robot drives fast and safely, and not to its goal.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `score` laat `toward` weg: het maakt dan niet uit waar een boog eindigt, en de robot rijdt snel en veilig, en niet naar het doel."),
            Mistake("unscaled", wrong=_CH_UNSCALED,
                    en="`{call}` gives {got}, and it should give {want}. You add `v_try` in m/s, at most 0.4, and the other two parts go up to 1 and 0.5: speed then counts for less than heading and clearance. Divide by `V_MAX`, so the speed counts from 0 to 1 too.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je telt `v_try` op in m/s, hooguit 0,4, en de andere twee delen gaan tot 1 en 0,5: snelheid telt dan minder mee dan richting en ruimte. Deel door `V_MAX`, zodat ook de snelheid van 0 tot 1 telt."),
            Mistake("max", wrong=_CH_MAX,
                    en="`{call}` gives {got}, and it should give {want}. With `max`, `clear` stays `1000.0`, the value it starts with, so every arc counts as safe. `clear` should end as the smallest distance along the arc: `min`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Met `max` blijft `clear` op `1000.0`, de beginwaarde, en telt elke boog als veilig. `clear` moet eindigen als de kleinste afstand langs de boog: `min`."),
            Mistake("last", wrong=_CH_LAST,
                    en="`{call}` gives {got}, and it should give {want}. Your `clear` is the distance at the last pose of the arc only. An arc can end in open space and pass an obstacle on the way: keep the smallest distance over all the poses, with `min`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `clear` is alleen de afstand bij de laatste pose van de boog. Een boog kan in open ruimte eindigen en onderweg langs een obstakel scheren: houd de kleinste afstand over alle poses, met `min`."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the smallest distance `clear` along the arc, the test that the arc stays further than `SAFE` from every obstacle, and the `score` of a safe arc.",
                      "nl": "Vervang de drie keer `...`: de kleinste afstand `clear` langs de boog, de test of de boog verder dan `SAFE` van elk obstakel blijft, en de `score` van een veilige boog."},
            "arguments": {"en": "The check calls `{call}`, with a pose, two speeds, a local goal and a costmap, and the `def` line of your function has another number of names between its parentheses. Can you keep `(pose, v, w, carrot, dist)`?",
                          "nl": "De check roept `{call}` aan, met een pose, twee snelheden, een lokaal doel en een costmap, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pose, v, w, carrot, dist)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `clear` the smallest of the distances at the poses, do you score an arc only when `clear` is more than `SAFE`, and is `score` the sum of `toward`, `min(clear, CAP)` and `v_try / V_MAX`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `clear` de kleinste van de afstanden bij de poses, geef je een boog alleen een score als `clear` groter is dan `SAFE`, en is `score` de som van `toward`, `min(clear, CAP)` en `v_try / V_MAX`?"},
            "almost": {"en": "Right for `choose((2.84, 1.27, 0.08), 0.4, 0.0, (3.35, 1.55), dist)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `pose`, `v`, `w`, `carrot` and `dist` it gets?",
                       "nl": "Goed voor `choose((2.84, 1.27, 0.08), 0.4, 0.0, (3.35, 1.55), dist)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `pose`, `v`, `w`, `carrot` en `dist` uit de aanroep?"},
            "correct": {"en": "Right: in front of the narrow door, 25 of the 55 arcs come within 0.28 m of its posts, and your local planner drives straight ahead at 0.375 m/s, a little slower than before.",
                        "nl": "Goed: voor de smalle deur komen 25 van de 55 bogen binnen 0,28 m van de posten, en je local planner rijdt rechtdoor met 0,375 m/s, iets langzamer dan eerst."},
        },
    ),
}

CASES = [
    ("arc", _ARC_START, "empty", None),
    ("arc", _ARC, "correct", None),
    ("arc", _ARC_NO_DT, "wrong", "no-dt"),
    ("arc", _ARC_SWAPPED, "wrong", "swapped"),
    ("arc", _ARC_TURN_V, "wrong", "turn-v"),
    ("arc", _ARC_TURN_NO_DT, "wrong", "turn-no-dt"),
    ("arc", _ARC_NO_V, "wrong", "no-v"),
    ("arc", _arc(heading="..."), "wrong", "dots-left"),
    ("arc", _arc("x + DT * v * np.cos(heading)", "y + DT * v * np.sin(heading)", "heading + DT * w"), "correct", None),
    ("arc", "import math\n\n" + _arc("x + v * math.cos(heading) * DT", "y + v * math.sin(heading) * DT"), "correct", None),
    ("costmap", _COST_START, "empty", None),
    ("costmap", _COST, "correct", None),
    ("costmap", _COST_CORNER, "wrong", "corner"),
    ("costmap", _COST_SWAPPED, "wrong", "swapped"),
    ("costmap", _COST_CELLS, "wrong", "cells"),
    ("costmap", _COST_AXIS0, "wrong", "axis0"),
    ("costmap", _COST_WHOLE, "wrong", "whole"),
    ("costmap", _COST_MAX, "wrong", "farthest"),
    ("costmap", _COST_SQUARED, "wrong", "squared"),
    ("costmap", _cost_code(value="..."), "wrong", "dots-left"),
    ("costmap", _cost_code(center="np.array([(c + 0.5) * CELL, (r + 0.5) * CELL])",
                           value="np.sqrt(np.min(np.sum((points - center) ** 2, axis=1)))"), "correct", None),
    ("choose", _CHOOSE_START, "empty", None),
    ("choose", _CH, "correct", None),
    ("choose", _CH_NO_REJECT, "wrong", "no-reject"),
    ("choose", _CH_RADIUS, "wrong", "radius"),
    ("choose", _CH_REVERSED, "wrong", "reversed"),
    ("choose", _CH_NO_SPEED, "wrong", "no-speed"),
    ("choose", _CH_NO_CAP, "wrong", "no-cap"),
    ("choose", _CH_NO_HEADING, "wrong", "no-heading"),
    ("choose", _CH_UNSCALED, "wrong", "unscaled"),
    ("choose", _CH_MAX, "wrong", "max"),
    ("choose", _CH_LAST, "wrong", "last"),
    ("choose", _CH_SWAPPED, "wrong", "swapped-index"),
    ("choose", _ch(score_="..."), "wrong", "dots-left"),
    ("choose", _ch(safe="clear >= SAFE", score_="v_try / V_MAX + min(clear, CAP) + toward"), "correct", None),
    ("choose", _ch(clear="min(clear, dist[int(y / CELL)][int(x / CELL)])", safe="not clear <= SAFE"), "correct", None),
]
