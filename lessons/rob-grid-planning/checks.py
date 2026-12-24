# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-grid-planning: a room of 6 by 4 meters with a wall across it, a narrow door of 70 cm and a
wide door of 1.1 m in that wall, and a cabinet. The robot gathered 809 lidar points in the room. The learner turns them
into an occupancy grid of 10 cm cells (occupancy), grows every occupied cell by the robot's radius (inflate), and lets A*
find the shortest path with eight moves, a diagonal move costing the square root of two (astar). The figures of the
idea, the slider over the robot's radius and the pictures of the learner's work. Nothing here is random: the points
come from a fixed seed, and every run gives the same."""
import contextlib
import heapq
import html
import io
import math
from dataclasses import dataclass
from functools import lru_cache

import numpy as np

from everything_ai import yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the room, its lidar points and the course's functions -------------------------------------------------------------

CELL = 0.1           # a cell is 10 by 10 cm
ROWS, COLS = 40, 60  # the room is 4 m deep (y) and 6 m wide (x)
START = (10, 10)     # the cell (row, column) the robot starts in: x 1.05 m, y 1.05 m
GOAL = (7, 52)       # the cell of the goal: x 5.25 m, y 0.75 m, past the cabinet in the right half
RADIUS = 3           # the robot's radius in cells: 0.3 m, a round robot 60 cm across
RADII = (0, 1, 2, 3, 4, 5, 6)   # the radii of the slider, in cells: 0 to 0.6 m
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
NARROW = (0.8, 1.5)  # the narrow door in the wall across, from y to y: 70 cm
WIDE = (2.6, 3.7)    # the wide door: 1.1 m
WALLS = [            # (x0, y0, x1, y1) in meters, where the lidar sees a surface
    (0.05, 0.05, 5.95, 0.05), (0.05, 3.95, 5.95, 3.95), (0.05, 0.05, 0.05, 3.95), (5.95, 0.05, 5.95, 3.95),
    (3.05, 0.05, 3.05, 0.75), (3.05, 1.55, 3.05, 2.55), (3.05, 3.75, 3.05, 3.95),     # the wall across, two doors
    (4.05, 0.85, 4.55, 0.85), (4.05, 1.65, 4.55, 1.65), (4.05, 0.85, 4.05, 1.65), (4.55, 0.85, 4.55, 1.65),   # cabinet
]
CABINET = (4.05, 0.85, 4.55, 1.65)


def _clear(v: float) -> float:
    """v moved 3 mm when it lies within 2 mm of the edge of a cell, so that int(y / CELL), int(y * 10) and y // CELL
    always give the same cell."""
    k = v / CELL
    return round(v + 0.003, 3) if abs(k - round(k)) < 0.02 else v


def room_points(seed: int = 12) -> np.ndarray:
    """The lidar points of the room in the room's frame: every 3 cm along each surface, up to 1.5 cm off."""
    rng = np.random.default_rng(seed)
    out = []
    for x0, y0, x1, y1 in WALLS:
        n = max(2, int(math.dist((x0, y0), (x1, y1)) / 0.03) + 1)
        for t in np.linspace(0, 1, n):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            if x0 == x1:
                x += rng.uniform(-0.015, 0.015)
            else:
                y += rng.uniform(-0.015, 0.015)
            out.append((_clear(round(float(x), 3)), _clear(round(float(y), 3))))
    return np.array(out)


def occupancy(points):
    """An occupancy grid: 1 for every cell that holds at least one lidar point, 0 for the rest."""
    grid = np.zeros((ROWS, COLS), dtype=int)
    for x, y in points:
        row = int(y / CELL)
        col = int(x / CELL)
        grid[row, col] = 1
    return grid


def inflate(grid, radius):
    """Every occupied cell grown by `radius` cells: each cell within that distance of an occupied cell becomes 1."""
    rows, cols = grid.shape
    grown = grid.copy()
    for row in range(rows):
        for col in range(cols):
            if grid[row, col] == 1:
                for dr in range(-radius, radius + 1):
                    for dc in range(-radius, radius + 1):
                        r, c = row + dr, col + dc
                        if dr * dr + dc * dc <= radius * radius and 0 <= r < rows and 0 <= c < cols:
                            grown[r, c] = 1
    return grown


def h(cell, goal):
    """The straight-line distance from a cell to the goal, in cells."""
    return np.linalg.norm([goal[0] - cell[0], goal[1] - cell[1]])


def astar(grid, start, goal):
    """A* over the free cells with eight moves: a straight move costs 1, a diagonal move the square root of 2. The
    shortest path from start to goal as a list of cells, or None."""
    rows, cols = grid.shape
    frontier = [(h(start, goal), 0.0, [start])]
    done = set()
    while len(frontier) > 0:
        f, g, path = heapq.heappop(frontier)
        cell = path[-1]
        if cell == goal:
            return path
        if cell not in done:
            done.add(cell)
            for dr, dc in MOVES:
                nxt = (cell[0] + dr, cell[1] + dc)
                if 0 <= nxt[0] < rows and 0 <= nxt[1] < cols and grid[nxt[0], nxt[1]] == 0:
                    step = np.linalg.norm([dr, dc])
                    g_next = g + step
                    heapq.heappush(frontier, (g_next + h(nxt, goal), g_next, path + [nxt]))
    return None


def length(path) -> float:
    """The length of a path in meters: 10 cm for a straight move, 14 cm for a diagonal one."""
    return sum(math.dist(a, b) for a, b in zip(path, path[1:])) * CELL


POINTS = room_points()
GRID = occupancy(POINTS)
GROWN = inflate(GRID, RADIUS)


@lru_cache(maxsize=None)
def grown(radius: int) -> np.ndarray:
    return inflate(GRID, radius)


@lru_cache(maxsize=None)
def plan(radius: int):
    """The course's path for a robot of `radius` cells, from START to GOAL, or None."""
    return astar(grown(radius), START, GOAL)


def door(path) -> str | None:
    """Which door a path goes through: "narrow", "wide" or None."""
    if path is None:
        return None
    rows = [r for r, c in path if c == 30]
    return "narrow" if rows and rows[0] < 20 else "wide"


def example_lines() -> list:
    """What the worked example prints."""
    return ["7 30", "1.4142", "True False"]


# --- words and numbers -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 4.66, 0.3, 6; a decimal comma in Dutch."""
    out = f"{round(float(x), digits) + 0.0:g}"
    out = "0" if out == "-0" else out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def meters(x: float, lang: str) -> str:
    """A length in meters with two decimals: 4.66, 0.30."""
    out = f"{float(x):.2f}"
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


# --- drawing the room --------------------------------------------------------------------------------------------------

_PX = 5                # a cell of the whole room is 5 px: the room is 300 by 200 px
_L, _T = 26, 26        # where the room starts in its picture
_W, _H = 330, 250


def _x(col: float, px: float = _PX, left: float = _L, col0: float = 0) -> float:
    return round(left + (col - col0) * px, 1)


def _y(row: float, px: float = _PX, top: float = _T, row1: float = ROWS) -> float:
    """Row 0 is at the bottom, where y = 0: the picture has y going up, as the room's frame does."""
    return round(top + (row1 - row) * px, 1)


def _runs(mask) -> list:
    """The cells of a mask as runs along each row: (row, first column, last column + 1)."""
    out = []
    for r in range(mask.shape[0]):
        c = 0
        while c < mask.shape[1]:
            if mask[r, c]:
                c0 = c
                while c < mask.shape[1] and mask[r, c]:
                    c += 1
                out.append((r, c0, c))
            else:
                c += 1
    return out


def _cells(mask, fill: str, px: float = _PX, **at) -> str:
    """The cells of a mask as rectangles, one per run, without seams."""
    return "".join(f'<rect x="{_x(c0, px, **_cols(at))}" y="{_y(r + 1, px, **_rows(at))}" width="{round((c1 - c0) * px, 1)}" '
                   f'height="{px}" style="fill:{fill}" shape-rendering="crispEdges"/>' for r, c0, c1 in _runs(mask))


def _cols(at: dict) -> dict:
    return {k: v for k, v in at.items() if k in ("left", "col0")}


def _rows(at: dict) -> dict:
    return {k: v for k, v in at.items() if k in ("top", "row1")}


def _center(cell) -> tuple:
    return _x(cell[1] + 0.5), _y(cell[0] + 0.5)


def _line(path, role: str, width: float = 2.2, dashed: bool = False) -> str:
    pts = " ".join(f"{a},{b}" for a, b in (_center(c) for c in path))
    dash = ";stroke-dasharray:4 3" if dashed else ""
    return (f'<polyline points="{pts}" style="fill:none;stroke:var(--ea-{role});stroke-width:{width};'
            f'stroke-linecap:round;stroke-linejoin:round{dash}"/>')


def _disc(cell, radius: int, role: str) -> str:
    """The robot's body: a circle of its radius around the center of a cell, light inside with an outline; purple
    when it overlaps a wall."""
    cx, cy = _center(cell)
    fill = "var(--ea-loss-wash)" if role == "loss" else "var(--ea-page)"
    return (f'<circle cx="{cx}" cy="{cy}" r="{max(radius * _PX, 1.5)}" style="fill:{fill};fill-opacity:0.6;'
            f'stroke:var(--ea-{role});stroke-width:1.6"/>')


def _ends(w: dict) -> str:
    """The start as a dot, the goal as a dashed ring, each with its name."""
    sx, sy = _center(START)
    gx, gy = _center(GOAL)
    halo = "paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"
    return (f'<circle cx="{sx}" cy="{sy}" r="3.6" style="fill:var(--ea-ink)"/>'
            f'<text x="{sx}" y="{sy + 17}" style="font-size:11px;fill:var(--ea-ink-2);text-anchor:middle;{halo}">'
            f'{html.escape(w["start"])}</text>'
            f'<circle cx="{gx}" cy="{gy}" r="5.5" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1.6;'
            f'stroke-dasharray:3 2"/>'
            f'<text x="{gx}" y="{gy - 10}" style="font-size:11px;fill:var(--ea-ink-2);text-anchor:middle;{halo}">'
            f'{html.escape(w["goal"])}</text>')


def _frame(lang: str) -> str:
    """The outline of the floor and the meters along its sides."""
    out = [f'<rect x="{_L}" y="{_T}" width="{COLS * _PX}" height="{ROWS * _PX}" style="fill:none;stroke:var(--ea-line);'
           f'stroke-width:1"/>']
    for m in range(0, 7):
        out.append(f'<text x="{_x(m / CELL)}" y="{_T + ROWS * _PX + 15}" style="font-size:11px;fill:var(--ea-ink-3);'
                   f'text-anchor:middle">{m}</text>')
    for m in range(0, 5):
        out.append(f'<text x="{_L - 6}" y="{_y(m / CELL) + 4}" style="font-size:11px;fill:var(--ea-ink-3);'
                   f'text-anchor:end">{m}</text>')
    return "".join(out)


def room_svg(title: str, alt: str, lang: str, layers: str) -> str:
    """The room from above in a figure of its own: the floor with its meters, the title, and what `layers` draws."""
    head = (f'<text x="{_L}" y="16" style="font-size:13.5px;font-weight:600;fill:var(--ea-ink)">{html.escape(title)}'
            f'</text>' if title else "")
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{_W}px)"><svg viewBox="0 0 {_W} {_H}" aria-hidden="true" style="width:100%;height:auto;'
            f'font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{head}{_frame(lang)}{layers}</svg></figure>')


def _map(grid_, grown_=None, occupied: str = "var(--ea-data)", wash: str = "var(--ea-data-wash)") -> str:
    """The grown cells as a light wash, the occupied cells solid on top."""
    out = ""
    if grown_ is not None:
        out += _cells((grown_ == 1) & (grid_ == 0), wash)
    return out + _cells(grid_ == 1, occupied)


def _doors(w: dict, lang: str) -> str:
    """The width of each door, beside it."""
    halo = "paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"
    out = ""
    for (y0, y1), key in ((NARROW, "narrow"), (WIDE, "wide")):
        out += (f'<text x="{_x(31.6)}" y="{_y((y1 - 0.15) / CELL) + 4}" style="font-size:11px;fill:var(--ea-ink-2);'
                f'{halo}">{html.escape(w[key])}</text>')
    return out


# --- the figures of the idea -------------------------------------------------------------------------------------------

_ZOOM = (25, 37, 4, 19)   # columns 25 to 36 and rows 4 to 18: the narrow door and its posts
_ZPX = 14

IDEA_TEXT = {
    "en": {"zoom": "Points into cells", "point": "A* for a point", "robot": "Grown by the radius",
           "start": "start", "goal": "goal", "narrow": "70 cm", "wide": "1.1 m",
           "alt_zoom": "The narrow door up close, in cells of 10 cm: every lidar point is a dot, and each cell with at "
                       "least one dot is shaded. The posts of the door are a column of shaded cells, with 7 free cells "
                       "between them.",
           "alt_point": "The occupancy grid of the whole room, 6 by 4 meters, with the path A* finds for a robot without "
                        "width: {m} m through the narrow door. At the post of the door, the path runs through the cell "
                        "next to it, and a robot of 0.3 m radius, drawn there in purple, overlaps the post.",
           "alt_robot": "The same grid with every occupied cell grown by 3 cells, 0.3 m, as a light band around the walls "
                        "and the cabinet. The path A* finds is {m} m, and the robot drawn at the door fits between the "
                        "posts."},
    "nl": {"zoom": "Punten naar cellen", "point": "A* voor een punt", "robot": "Vergroot met de straal",
           "start": "start", "goal": "doel", "narrow": "70 cm", "wide": "1,1 m",
           "alt_zoom": "De smalle deur van dichtbij, in cellen van 10 cm: elk lidarpunt is een stip, en elke cel met "
                       "minstens één stip is gekleurd. De deurposten zijn een kolom gekleurde cellen, met 7 vrije cellen "
                       "ertussen.",
           "alt_point": "Het occupancy grid van de hele kamer, 6 bij 4 meter, met het pad dat A* vindt voor een robot "
                        "zonder breedte: {m} m door de smalle deur. Bij de deurpost loopt het pad door de cel ernaast, en "
                        "een robot met een straal van 0,3 m overlapt daar de post: de paarse schijf.",
           "alt_robot": "Hetzelfde raster met elke bezette cel vergroot met 3 cellen, 0,3 m, als lichte band langs de "
                        "muren en de kast. A* vindt een pad van {m} m, en de robot bij de deur past tussen de posten."},
}


def _zoom_svg(w: dict, lang: str) -> str:
    """The narrow door up close: grid lines, the shaded cells and every lidar point."""
    c0, c1, r0, r1 = _ZOOM
    left, top = 34, 26
    at = {"left": left, "col0": c0, "top": top, "row1": r1}
    width, height = (c1 - c0) * _ZPX, (r1 - r0) * _ZPX
    part = GRID[r0:r1, c0:c1]
    out = [_cells(part == 1, "var(--ea-data-wash)", _ZPX, left=left, col0=0, top=top, row1=r1 - r0)]
    for c in range(c0, c1 + 1):
        out.append(f'<line x1="{_x(c, _ZPX, left, c0)}" y1="{top}" x2="{_x(c, _ZPX, left, c0)}" y2="{top + height}" '
                   f'style="stroke:var(--ea-line);stroke-width:1"/>')
    for r in range(r0, r1 + 1):
        out.append(f'<line x1="{left}" y1="{_y(r, _ZPX, top, r1)}" x2="{left + width}" y2="{_y(r, _ZPX, top, r1)}" '
                   f'style="stroke:var(--ea-line);stroke-width:1"/>')
    for x, y in POINTS:
        col, row = x / CELL, y / CELL
        if c0 <= col < c1 and r0 <= row < r1:
            out.append(f'<circle cx="{_x(col, _ZPX, left, c0)}" cy="{_y(row, _ZPX, top, r1)}" r="1.8" '
                       f'style="fill:var(--ea-ink)"/>')
    for m in (2.5, 3.0, 3.5):
        out.append(f'<text x="{_x(m / CELL, _ZPX, left, c0)}" y="{top + height + 15}" style="font-size:11px;'
                   f'fill:var(--ea-ink-3);text-anchor:middle">{num(m, lang)}</text>')
    for m in (0.5, 1.0, 1.5):
        out.append(f'<text x="{left - 6}" y="{_y(m / CELL, _ZPX, top, r1) + 4}" style="font-size:11px;'
                   f'fill:var(--ea-ink-3);text-anchor:end">{num(m, lang)}</text>')
    head = f'<text x="{left}" y="16" style="font-size:13.5px;font-weight:600;fill:var(--ea-ink)">{html.escape(w["zoom"])}</text>'
    W, H = left + width + 8, top + height + 22
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(w["alt_zoom"])}" style="margin:0.25rem 0 '
            f'0.5rem;max-width:min(100%,{W}px)"><svg viewBox="0 0 {W} {H}" aria-hidden="true" style="width:100%;'
            f'height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{head}{"".join(out)}</svg>'
            f'</figure>')


def _at_door(path) -> tuple:
    """The cell where a path crosses the wall across the room."""
    return next(c for c in path if c[1] == 30)


def idea_html(lang: str) -> str:
    """The figures of the idea: points into cells, A* for a robot without width, and A* on the grown grid."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    point, robot = plan(0), plan(RADIUS)
    first = room_svg(w["point"], w["alt_point"].format(m=meters(length(point), lang)), lang,
                     _map(GRID) + _doors(w, lang) + _line(point, "ink") + _disc(_at_door(point), RADIUS, "loss")
                     + _ends(w))
    second = room_svg(w["robot"], w["alt_robot"].format(m=meters(length(robot), lang)), lang,
                      _map(GRID, grown(RADIUS)) + _line(robot, "ink") + _disc(_at_door(robot), RADIUS, "ink-2")
                      + _ends(w))
    return _zoom_svg(w, lang) + first + second


# --- the slider over the robot's radius --------------------------------------------------------------------------------

RADII_M = tuple(round(k * CELL, 1) for k in RADII)

EXPLORE_TEXT = {
    "en": {"title": "Robot radius {r} m", "start": "start", "goal": "goal",
           "alt": "The occupancy grid of the room with every occupied cell grown by {k} cells, and the path A* finds "
                  "for a robot of radius {r} m.",
           "head": "**{r} m**",
           "point": "{head}: a robot without width, a point. The path brushes past the post of the narrow door: {m} m.",
           "narrow": "{head}: the robot is {cm} cm across and fits through the narrow door of 70 cm. Its path is {m} m.",
           "wide": "{head}: the robot is {cm} cm across, too wide for the narrow door of 70 cm. It takes the wide door "
                   "of 1.1 m, a path of {m} m.",
           "none": "{head}: the robot is {cm} cm across, too wide for both doors. A\\* finds no path."},
    "nl": {"title": "Straal van de robot {r} m", "start": "start", "goal": "doel",
           "alt": "Het occupancy grid van de kamer met elke bezette cel vergroot met {k} cellen, en het pad dat A* vindt "
                  "voor een robot met een straal van {r} m.",
           "head": "**{r} m**",
           "point": "{head}: een robot zonder breedte, een punt. Het pad schampt langs de post van de smalle deur: {m} m.",
           "narrow": "{head}: de robot is {cm} cm breed en past door de smalle deur van 70 cm. Het pad is {m} m.",
           "wide": "{head}: de robot is {cm} cm breed, te breed voor de smalle deur van 70 cm. De robot neemt de brede "
                   "deur van 1,1 m, een pad van {m} m.",
           "none": "{head}: de robot is {cm} cm breed, te breed voor allebei de deuren. A\\* vindt geen pad."},
}


def _radius(v) -> int:
    """The slider's value in meters as a number of cells, the nearest radius of the slider."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return RADIUS
    if not math.isfinite(v):
        return RADIUS
    return min(RADII, key=lambda k: abs(k * CELL - v))


def said(k: int, lang: str) -> str:
    """The sentence under the slider for a robot of k cells."""
    t = EXPLORE_TEXT[_lang(lang)]
    path = plan(k)
    head = t["head"].format(r=num(k * CELL, lang))
    if k == 0:
        return t["point"].format(head=head, m=meters(length(path), lang))
    key = "none" if path is None else door(path)
    return t[key].format(head=head, cm=2 * k * 10, m=None if path is None else meters(length(path), lang))


def radius_frame(v, lang: str) -> tuple:
    """For the slider: the grown grid and the path for a robot of radius v meters, and the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    k = _radius(v)
    path = plan(k)
    layers = _map(GRID, grown(k))
    if path is not None:
        layers += _line(path, "ink")
    if k > 0:
        layers += _disc(START if path is None else _at_door(path), k, "ink-2")
    layers += _ends(t)
    r = num(k * CELL, lang)
    return room_svg(t["title"].format(r=r), t["alt"].format(k=k, r=r), lang, layers), said(k, lang)


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for one picture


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


def _grid(v):
    """v as a grid of 0 and 1 the size of the room, or None."""
    try:
        a = np.asarray(v)
        if a.shape != (ROWS, COLS) or a.dtype == object:
            return None
        a = a.astype(float)
    except Exception:   # noqa: BLE001
        return None
    if not np.all(np.isfinite(a)):
        return None
    return (a != 0).astype(int)


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "grid": {
            "title": "Your occupancy grid",
            "head": "Your `occupancy(POINTS)`: your occupied cells in blue, the 809 lidar points as dots.",
            "same": "Right: your {n} occupied cells hold all 809 points, and no cell is occupied without a point.",
            "other": "Occupied cells in your grid: {got}, in the course's: {want}. Points in a cell your grid leaves "
                     "free: {out} of 809.",
            "none": "Your `occupancy` stops with an error, takes too long or gives something other than a grid of 40 "
                    "rows and 60 columns: there is nothing to draw yet."},
        "inflate": {
            "title": "Your grown grid",
            "head": "Your `inflate(GRID, 3)`: the cells your grid adds in blue, the occupied cells of the room solid. "
                    "Purple: cells where yours and the course's differ.",
            "same": "Right: {n} cells are closed to the robot's center, and the narrow door keeps one free row.",
            "other": "Closed cells in your grid: {got}, in the course's: {want}; {extra} too many and {missing} too "
                     "few.",
            "none": "Your `inflate` stops with an error, takes too long or gives something other than a grid of 40 "
                    "rows and 60 columns: there is nothing to draw yet."},
        "astar": {
            "title": "Your path",
            "head": "Your `astar(GROWN, (10, 10), (7, 52))` in blue, on the grid grown by 3 cells; dashed, the "
                    "course's path when yours differs.",
            "same": "Right: your path is {m} m, the shortest through the narrow door.",
            "longer": "Your path is {m} m, and the shortest is {want} m.",
            "nothing": "Your `astar` finds no path, and the robot fits through the narrow door: the dashed path.",
            "bad": "Your list of cells is not a way from the start to the goal over free cells, one move at a time: the "
                   "purple dots are cells where it jumps or goes into a closed cell.",
            "none": "Your `astar` stops with an error, takes too long or gives something other than a list of cells or "
                    "`None`: there is nothing to draw yet."},
        "start": "start", "goal": "goal",
    },
    "nl": {
        "grid": {
            "title": "Je occupancy grid",
            "head": "Je `occupancy(POINTS)`: je bezette cellen in blauw, de 809 lidarpunten als stippen.",
            "same": "Goed: je {n} bezette cellen bevatten alle 809 punten, en geen cel is bezet zonder punt.",
            "other": "Bezette cellen in jouw raster: {got}, in het raster van de course: {want}. Punten in een cel met "
                     "een 0 in jouw raster: {out} van de 809.",
            "none": "Je `occupancy` stopt met een fout, duurt te lang of geeft iets anders dan een raster van 40 rijen en "
                    "60 kolommen: er valt nog niets te tekenen."},
        "inflate": {
            "title": "Je vergrote raster",
            "head": "Je `inflate(GRID, 3)`: de cellen van jouw raster rond de muren in blauw, de bezette cellen van de kamer "
                    "vol. Paars: cellen waar jouw raster en dat van de course verschillen.",
            "same": "Goed: {n} cellen zijn dicht voor het midden van de robot, en de smalle deur houdt één vrije rij.",
            "other": "Dichte cellen in jouw raster: {got}, in het raster van de course: {want}; {extra} te veel en "
                     "{missing} te weinig.",
            "none": "Je `inflate` stopt met een fout, duurt te lang of geeft iets anders dan een raster van 40 rijen en 60 "
                    "kolommen: er valt nog niets te tekenen."},
        "astar": {
            "title": "Je pad",
            "head": "Je `astar(GROWN, (10, 10), (7, 52))` in blauw, op het raster vergroot met 3 cellen; gestreept het "
                    "pad van de course als jouw pad verschilt.",
            "same": "Goed: je pad is {m} m, het kortste door de smalle deur.",
            "longer": "Je pad is {m} m, en het kortste is {want} m.",
            "nothing": "Je `astar` vindt geen pad, en de robot past door de smalle deur: het gestreepte pad.",
            "bad": "Je lijst cellen is geen weg van de start naar het doel over vrije cellen, één stap per keer: de "
                   "paarse stippen zijn cellen waar de lijst springt of in een dichte cel komt.",
            "none": "Je `astar` stopt met een fout, duurt te lang of geeft iets anders dan een lijst cellen of `None`: er "
                    "valt nog niets te tekenen."},
        "start": "start", "goal": "doel",
    },
}


def grid_picture(seen) -> str:
    lang = _lang(seen.lang)
    a = PICTURE_TEXT[lang]
    w = a["grid"]
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: _grid(fn(np.array(POINTS))))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    dots = "".join(f'<circle cx="{_x(x / CELL)}" cy="{_y(y / CELL)}" r="0.9" style="fill:var(--ea-ink)"/>'
                   for x, y in POINTS)
    body = room_svg("", w["title"], lang, _cells(got == 1, "var(--ea-pred)") + dots)
    if np.array_equal(got, GRID):
        say = w["same"].format(n=int(GRID.sum()))
    else:
        out = sum(1 for x, y in POINTS if got[int(y / CELL), int(x / CELL)] == 0)
        say = w["other"].format(got=int(got.sum()), want=int(GRID.sum()), out=out)
    return yours.figure(w["title"], _note(w["head"]) + body + _note(say), alt=w["title"])


def inflate_picture(seen) -> str:
    lang = _lang(seen.lang)
    a = PICTURE_TEXT[lang]
    w = a["inflate"]
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: _grid(fn(GRID.copy(), RADIUS)))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    want = grown(RADIUS)
    extra = (got == 1) & (want == 0)
    missing = (got == 0) & (want == 1)
    layers = (_cells((got == 1) & (GRID == 0) & ~extra, "var(--ea-pred-wash)") + _cells(extra, "var(--ea-loss-wash)")
              + _cells(missing, "var(--ea-loss)") + _cells(GRID == 1, "var(--ea-data)"))
    body = room_svg("", w["title"], lang, layers)
    if not extra.any() and not missing.any():
        say = w["same"].format(n=int(want.sum()))
    else:
        say = w["other"].format(got=int(got.sum()), want=int(want.sum()), extra=int(extra.sum()),
                                missing=int(missing.sum()))
    return yours.figure(w["title"], _note(w["head"]) + body + _note(say), alt=w["title"])


def _as_cells(value):
    """The learner's path as a list of (row, column) of whole numbers, or None when it is not a list of pairs."""
    if not isinstance(value, (list, tuple)) or len(value) > ROWS * COLS:
        return None
    out = []
    for c in value:
        try:
            r, k = c
            if isinstance(r, bool) or isinstance(k, bool) or int(r) != r or int(k) != k:
                return None
            out.append((int(r), int(k)))
        except Exception:   # noqa: BLE001
            return None
    return out


def _wrong_cells(grid_, start, goal, cells) -> list:
    """The cells of a path that break it: outside the grid, closed, or more than one move from the cell before; and
    the first and last cell when they are not the start and the goal."""
    rows, cols = grid_.shape
    bad = []
    for i, (r, c) in enumerate(cells):
        inside = 0 <= r < rows and 0 <= c < cols
        if not inside or grid_[r, c] != 0:
            bad.append((r, c))
        elif i > 0 and max(abs(r - cells[i - 1][0]), abs(c - cells[i - 1][1])) != 1:
            bad.append((r, c))
    if cells and cells[0] != tuple(start):
        bad.append(cells[0])
    if cells and cells[-1] != tuple(goal):
        bad.append(cells[-1])
    return bad


def astar_picture(seen) -> str:
    lang = _lang(seen.lang)
    a = PICTURE_TEXT[lang]
    w = a["astar"]
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: fn(GROWN.copy(), START, GOAL))
    cells = None if got is None or got is _STOPPED or got is _SLOW else _as_cells(got)
    if got is _STOPPED or got is _SLOW or (got is not None and cells is None) or fn is None:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    course = plan(RADIUS)
    layers = _map(GRID, GROWN)
    if cells is None:
        say = w["nothing"]
        layers += _line(course, "ink", 1.6, dashed=True)
    else:
        bad = [c for c in _wrong_cells(GROWN, START, GOAL, cells) if 0 <= c[0] < ROWS and 0 <= c[1] < COLS]
        shown = [c for c in cells if 0 <= c[0] < ROWS and 0 <= c[1] < COLS]
        same = not bad and len(cells) > 0 and abs(length(cells) - length(course)) < 1e-6
        if not same:
            layers += _line(course, "ink", 1.6, dashed=True)
        if len(shown) > 1:
            layers += _line(shown, "pred")
        layers += "".join(f'<circle cx="{_center(c)[0]}" cy="{_center(c)[1]}" r="3" style="fill:var(--ea-loss)"/>'
                          for c in bad[:200])
        if bad or not cells:
            say = w["bad"]
        elif same:
            say = w["same"].format(m=meters(length(cells), lang))
        else:
            say = w["longer"].format(m=meters(length(cells), lang), want=meters(length(course), lang))
    body = room_svg("", w["title"], lang, layers + _ends(a))
    return yours.figure(w["title"], _note(w["head"]) + body + _note(say), alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "no-path" is the choice question at the end.
REQUIRED = ["grid", "inflate", "astar", "no-path"]


class _Named(np.ndarray):
    """An array that a check message writes the way the lesson's code does, such as POINTS or
    np.array([[1.23, 2.47]]). The learner's code gets a plain copy."""
    name = ""

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return np.array(self)


def _named(values, name: str) -> np.ndarray:
    out = np.array(values).view(_Named)
    out.name = name
    return out


def _grid_words(v) -> dict:
    """A grid in words, for the check's messages: its size and how many cells are 1."""
    try:
        a = np.asarray(v)
        if a.ndim == 2 and a.dtype != object:
            n = int(np.count_nonzero(a))
            return {"en": f"a grid of {a.shape[0]} rows and {a.shape[1]} columns with {n} "
                          f"{'cell' if n == 1 else 'cells'} at 1",
                    "nl": f"een raster van {a.shape[0]} rijen en {a.shape[1]} kolommen met {n} "
                          f"{'cel' if n == 1 else 'cellen'} op 1"}
    except Exception:   # noqa: BLE001
        pass
    out = repr(v)
    out = out if len(out) <= 60 else out[:60] + "…"
    return {"en": f"`{out}`, not a grid", "nl": f"`{out}`, geen raster"}


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: occupancy, the points of the room first, then a few points of their own
O_CASES = [
    (_named(POINTS, "POINTS"),),
    (_named([[0.05, 0.05], [5.95, 3.95]], "np.array([[0.05, 0.05], [5.95, 3.95]])"),),
    (_named([[1.23, 2.47]], "np.array([[1.23, 2.47]])"),),
    (_named([[2.55, 0.35], [0.35, 0.35]], "np.array([[2.55, 0.35], [0.35, 0.35]])"),),
    (_named([[4.44, 1.17], [4.46, 1.13], [0.91, 3.08]], "np.array([[4.44, 1.17], [4.46, 1.13], [0.91, 3.08]])"),),
]
_O_START = ("import numpy as np\n\n\n"
            "def occupancy(points):\n"
            "    # points: one row (x, y) per lidar point, in meters\n"
            "    grid = np.zeros((ROWS, COLS), dtype=int)\n"
            "    for x, y in points:\n"
            "        row = ...\n"
            "        col = ...\n"
            "        grid[row, col] = 1\n"
            "    return grid\n")


def _o(row: str = "int(y / CELL)", col: str = "int(x / CELL)") -> str:
    return _O_START.replace("row = ...", f"row = {row}").replace("col = ...", f"col = {col}")


_O = _o()
_O_SWAPPED = _o("int(x / CELL)", "int(y / CELL)")
_O_ROUND = _o("round(y / CELL)", "round(x / CELL)")
_O_FLOAT = _o("y // CELL", "x // CELL")
_O_METERS = _o("int(y)", "int(x)")
_O_TIMES = _o("int(y * CELL)", "int(x * CELL)")

# exercise 2: inflate, the room's grid grown by the robot's radius first, then other radii and single points
_ONE = _named(occupancy([(2.55, 1.55)]), "occupancy(np.array([[2.55, 1.55]]))")
_CORNER = _named(occupancy([(0.05, 3.95)]), "occupancy(np.array([[0.05, 3.95]]))")
_GRID = _named(GRID, "GRID")
I_CASES = [(_GRID, 3), (_GRID, 0), (_GRID, 1), (_GRID, 5), (_ONE, 2), (_ONE, 3), (_CORNER, 2)]
_COND = "dr * dr + dc * dc <= radius * radius"
_I_START = ("def inflate(grid, radius):\n"
            "    # radius: how far the robot reaches from its center, in cells\n"
            "    rows, cols = grid.shape\n"
            "    grown = ...\n"
            "    for row in range(rows):\n"
            "        for col in range(cols):\n"
            "            if grid[row, col] == 1:\n"
            "                for dr in range(-radius, radius + 1):\n"
            "                    for dc in range(-radius, radius + 1):\n"
            "                        r, c = row + dr, col + dc\n"
            "                        if ... and 0 <= r < rows and 0 <= c < cols:\n"
            "                            grown[r, c] = 1\n"
            "    return grown\n")


def _i(grown_: str = "grid.copy()", cond: str = _COND) -> str:
    return _I_START.replace("grown = ...", f"grown = {grown_}").replace("if ... and", f"if {cond} and")


_I = _i()
_I_SAME = _i(grown_="grid")
_I_SQUARE = _i(cond="True")
_I_STRICT = _i(cond="dr * dr + dc * dc < radius * radius")
_I_DIAMOND = _i(cond="abs(dr) + abs(dc) <= radius")
_I_UNSQUARED = _i(cond="dr * dr + dc * dc <= radius")

# exercise 3: astar, the grown grid of the room first, then other grids, other ends, and a robot that does not fit
_GROWN = _named(GROWN, "GROWN")
A_CASES = [(_GROWN, START, GOAL), (_GRID, START, GOAL), (_named(grown(4), "inflate(GRID, 4)"), START, GOAL),
           (_named(grown(6), "inflate(GRID, 6)"), START, GOAL), (_GROWN, GOAL, START), (_GROWN, (30, 15), (30, 45)),
           (_GROWN, START, START), (_GRID, (20, 5), (33, 20))]
_A_START = ("import heapq\n\n"
            "import numpy as np\n\n"
            "MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1), ...]\n\n\n"
            "def h(cell, goal):\n"
            "    return np.linalg.norm([goal[0] - cell[0], goal[1] - cell[1]])\n\n\n"
            "def astar(grid, start, goal):\n"
            "    rows, cols = grid.shape\n"
            "    frontier = [(h(start, goal), 0.0, [start])]\n"
            "    done = set()\n"
            "    while len(frontier) > 0:\n"
            "        f, g, path = heapq.heappop(frontier)\n"
            "        cell = path[-1]\n"
            "        if cell == goal:\n"
            "            return path\n"
            "        if cell not in done:\n"
            "            done.add(cell)\n"
            "            for dr, dc in MOVES:\n"
            "                nxt = (cell[0] + dr, cell[1] + dc)\n"
            "                if 0 <= nxt[0] < rows and 0 <= nxt[1] < cols and grid[nxt[0], nxt[1]] == 0:\n"
            "                    step = ...\n"
            "                    g_next = ...\n"
            "                    heapq.heappush(frontier, (g_next + h(nxt, goal), g_next, path + [nxt]))\n"
            "    return None\n")
_DIAGONALS = "(-1, -1), (-1, 1), (1, -1), (1, 1)"


def _a(moves: str = _DIAGONALS, step: str = "np.linalg.norm([dr, dc])", g_next: str = "g + step") -> str:
    out = _A_START.replace("(0, 1), ...]", f"(0, 1), {moves}]" if moves else "(0, 1)]")
    return out.replace("step = ...", f"step = {step}").replace("g_next = ...", f"g_next = {g_next}")


_A = _a()
_A_FOUR = _a(moves="")
_A_STEP_ONE = _a(step="1")
_A_TWO = _a(step="abs(dr) + abs(dc)")
_A_NO_G = _a(g_next="step")


@dataclass(frozen=True)
class Way:
    """What astar gave back, judged: any shortest path is right, so the check compares lengths, not cells."""
    kind: str                    # "path"; "none": None, no path; "bad": not a way over free cells; "shape"
    meters: float | None = None  # the length of the path


def judge(grid, start, goal, value) -> Way:
    """What `astar(grid, start, goal)` gave back, judged."""
    if value is None:
        return Way("none")
    cells = _as_cells(value)
    if cells is None:
        return Way("shape")
    if not cells or _wrong_cells(np.asarray(grid), start, goal, cells):
        return Way("bad")
    return Way("path", round(length(cells), 9))


def same_way(a, b) -> bool:
    if not (isinstance(a, Way) and isinstance(b, Way)):
        return a == b
    if a.kind != b.kind:
        return False
    return a.kind != "path" or abs(a.meters - b.meters) < 1e-6


def show_way(way) -> dict:
    """A judged answer in words, for the check's messages."""
    if not isinstance(way, Way) or way.kind == "shape":
        return {"en": "something other than a list of cells or `None`", "nl": "iets anders dan een lijst cellen of `None`"}
    if way.kind == "bad":
        return {"en": "a list of cells that is not a way from `start` to `goal` over free cells, one move at a time",
                "nl": "een lijst cellen zonder weg van `start` naar `goal` over vrije cellen, één stap per keer"}
    if way.kind == "none":
        return {"en": "`None`, no path", "nl": "`None`, geen pad"}
    return {"en": f"a path of {meters(way.meters, 'en')} m", "nl": f"een pad van {meters(way.meters, 'nl')} m"}


@dataclass
class PlanBox(FunctionBox):
    """A planner in a code box. The check calls it on each grid and judges what it gives back (judge), so any shortest
    path is right, and a known mistake is known by the lengths it finds on every grid."""
    judge: object = None

    def _run(self, fn, case):
        return self.judge(*case, super()._run(fn, case))


EXERCISES = {
    "grid": FunctionBox(
        name="grid",
        picture=grid_picture,
        function="occupancy",
        names={"ROWS": ROWS, "COLS": COLS, "CELL": CELL},
        start=_O_START,
        solution=_O,
        show=_grid_words,
        visible=O_CASES[:1],
        hidden=O_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", syntax=r"^[ \t]*row[ \t]*=[^#\n]*\bx\b",
                    en="With `{line}`, the row comes from `x`. The row goes up the room, along y, and the column goes across, along x: a point at x = 5.9 m would need row 59, and the grid has 40 rows. Take the row from `y` and the column from `x`.",
                    nl="Met `{line}` komt de rij uit `x`. De rij loopt de kamer in, langs y, en de kolom loopt dwars, langs x: een punt op x = 5,9 m zou rij 59 nodig hebben, en het raster heeft 40 rijen. Haal de rij uit `y` en de kolom uit `x`."),
            Mistake("rounded", syntax=r"\bround\(",
                    en="With `{line}`, a point at y = 3.96 m rounds up to row 40, and the grid has rows 0 to 39. A cell holds every point from its lower edge up to its upper edge: cut off the decimals with `int`, and do not round.",
                    nl="Met `{line}` wordt een punt op y = 3,96 m afgerond naar rij 40, en het raster heeft rijen 0 tot en met 39. Een cel bevat elk punt van de onderrand tot de bovenrand: hak de decimalen eraf met `int`, en rond niet af."),
            Mistake("float-index", error=lambda e: isinstance(e, IndexError) and "only integers" in str(e),
                    en="Your row or column is a float, such as `7.0`, and NumPy only takes whole numbers between the square brackets. `y // CELL` keeps a float: wrap it in `int(...)`.",
                    nl="Je rij of kolom is een float, zoals `7.0`, en NumPy neemt tussen de vierkante haken alleen hele getallen. `y // CELL` houdt een float over: zet er `int(...)` omheen."),
            Mistake("meters", wrong=_O_METERS,
                    en="`{call}` gives {got}, and it should give {want}. Your row is the whole number of meters, so all the points of the room land in the first 4 rows and 6 columns. A cell is `CELL` meters: how many cells fit into `y` meters?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je rij is het hele aantal meters, en zo komen alle punten van de kamer in de eerste 4 rijen en 6 kolommen. Een cel is `CELL` meter: hoeveel cellen passen er in `y` meter?"),
            Mistake("times", wrong=_O_TIMES,
                    en="`{call}` gives {got}, and it should give {want}. `y * CELL` is a tenth of `y`, so every point lands in row 0, column 0. How many cells of `CELL` meters fit into `y` meters: times or divided by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. `y * CELL` is een tiende van `y`, en zo komt elk punt in rij 0, kolom 0. Hoeveel cellen van `CELL` meter passen er in `y` meter: keer of gedeeld door?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the row and the column of the cell that holds the point.",
                      "nl": "Vervang de twee keer `...`: de rij en de kolom van de cel waar het punt in ligt."},
            "arguments": {"en": "The check calls `{call}`, with one array, and the `def` line of your function has another number of names between its parentheses. Can you keep `(points)`?",
                          "nl": "De check roept `{call}` aan, met één array, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(points)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the row `y` divided by `CELL` and the column `x` divided by `CELL`, each cut to a whole number with `int`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de rij `y` gedeeld door `CELL` en de kolom `x` gedeeld door `CELL`, elk afgekapt tot een heel getal met `int`?"},
            "almost": {"en": "Right for `occupancy(POINTS)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `points` it gets?",
                       "nl": "Goed voor `occupancy(POINTS)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `points` uit de aanroep?"},
            "correct": {"en": "Right: the 809 points of the room fill 242 of the 2400 cells. The walls are a row or a column of occupied cells, and the narrow door is a gap of 7 free cells, 70 cm.",
                        "nl": "Goed: de 809 punten van de kamer vullen 242 van de 2400 cellen. De muren zijn een rij of een kolom bezette cellen, en de smalle deur is een opening van 7 vrije cellen, 70 cm."},
        },
    ),
    "inflate": FunctionBox(
        name="inflate",
        picture=inflate_picture,
        function="inflate",
        names={},
        start=_I_START,
        solution=_I,
        show=_grid_words,
        visible=I_CASES[:1],
        hidden=I_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("same-grid", wrong=_I_SAME,
                    en="`{call}` gives {got}, and it should give {want}. `grown = grid` makes no copy: both names are the same grid, so every cell you close counts as occupied when the loops get to it, and grows again. The walls spread through the whole room. `grid.copy()` makes a grid of its own.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. `grown = grid` maakt geen kopie: beide namen zijn hetzelfde raster, en elke gesloten cel telt als bezet zodra de loops erbij komen, en groeit weer. De muren groeien door de hele kamer. `grid.copy()` maakt een eigen raster."),
            Mistake("square", wrong=_I_SQUARE,
                    en="`{call}` gives {got}, and it should give {want}. You close every cell of the square around an occupied cell, and the robot is round: a cell 3 rows and 3 columns away lies 4.2 cells from the center, further than the radius. Which cells are within `radius` of the center?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je sluit elke cel van het vierkant rond een bezette cel, en de robot is rond: een cel 3 rijen en 3 kolommen verderop ligt 4,2 cellen van het midden, verder dan de straal. Welke cellen liggen binnen `radius` van het midden?"),
            Mistake("strict", wrong=_I_STRICT,
                    en="`{call}` gives {got}, and it should give {want}. With `<`, a cell exactly `radius` away stays free, such as the cell 3 columns to the side. The robot reaches that far too: use `<=`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Met `<` blijft een cel op precies `radius` afstand vrij, zoals de cel 3 kolommen opzij. Zo ver reikt de robot ook: gebruik `<=`."),
            Mistake("diamond", wrong=_I_DIAMOND,
                    en="`{call}` gives {got}, and it should give {want}. `abs(dr) + abs(dc)` counts the moves along the rows and columns, and your shape is a diamond: the cell 2 rows and 2 columns away stays free, at 2.8 cells from the center. Use the straight-line distance: Pythagoras.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. `abs(dr) + abs(dc)` telt de stappen langs de rijen en kolommen, en je vorm is een ruit: de cel 2 rijen en 2 kolommen verderop blijft vrij, op 2,8 cellen van het midden. Gebruik de afstand in een rechte lijn: Pythagoras."),
            Mistake("unsquared", wrong=_I_UNSQUARED,
                    en="`{call}` gives {got}, and it should give {want}. `dr * dr + dc * dc` is the distance squared, and you compare it with `radius` itself: with a radius of 3, your disc reaches only 1.7 cells. Square the radius too.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. `dr * dr + dc * dc` is de afstand in het kwadraat, en je vergelijkt dat kwadraat met `radius` zelf: met een straal van 3 reikt je schijf niet verder dan 1,7 cel. Neem ook de straal in het kwadraat."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: a copy of the grid, and the condition that a cell lies within `radius` of the occupied cell.",
                      "nl": "Vervang de twee keer `...`: een kopie van het raster, en de voorwaarde dat een cel binnen `radius` van de bezette cel ligt."},
            "arguments": {"en": "The check calls `{call}`, with a grid and a number, and the `def` line of your function has another number of names between its parentheses. Can you keep `(grid, radius)`?",
                          "nl": "De check roept `{call}` aan, met een raster en een getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(grid, radius)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `grown` start as a copy of `grid`, and do you close a cell when `dr * dr + dc * dc` is at most `radius * radius`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Begint `grown` als kopie van `grid`, en sluit je een cel als `dr * dr + dc * dc` hooguit `radius * radius` is?"},
            "almost": {"en": "Right for `inflate(GRID, 3)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `grid` and the `radius` it gets?",
                       "nl": "Goed voor `inflate(GRID, 3)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `grid` en de `radius` uit de aanroep?"},
            "correct": {"en": "Right: grown by 3 cells, 1040 of the 2400 cells are closed to the robot's center. In the narrow door of 7 cells, 3 close from each side, and one row stays free.",
                        "nl": "Goed: vergroot met 3 cellen zijn 1040 van de 2400 cellen dicht voor het midden van de robot. In de smalle deur van 7 cellen gaan er aan elke kant 3 dicht, en blijft er één rij vrij."},
        },
    ),
    "astar": PlanBox(
        name="astar",
        picture=astar_picture,
        function="astar",
        names={},
        start=_A_START,
        solution=_A,
        judge=judge,
        compare=same_way,
        show=show_way,
        visible=A_CASES[:1],
        hidden=A_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("four-moves", wrong=_A_FOUR,
                    en="`{call}` gives {got}, and it should give {want}. Your `MOVES` has only the four moves along the rows and columns, so the robot drives in steps, like a staircase, where it could drive diagonally. Add the four diagonal moves: one row and one column at once.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `MOVES` heeft alleen de vier stappen langs de rijen en kolommen, en zo rijdt de robot met trapjes waar schuin rijden kan. Voeg de vier schuine stappen toe: één rij en één kolom tegelijk."),
            Mistake("step-one", wrong=_A_STEP_ONE,
                    en="`{call}` gives {got}, and it should give {want}. Every move of yours costs 1, also a diagonal one, and a diagonal move is longer: 1.41 cells. For A\\*, a zigzag of diagonals then costs as little as a straight line. How long is the move (dr, dc)?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Bij jou kost elke stap 1, ook een schuine, en een schuine stap is langer: 1,41 cel. Voor A\\* kost een zigzag van schuine stappen dan even weinig als een rechte lijn. Hoe lang is de stap (dr, dc)?"),
            Mistake("two", wrong=_A_TWO,
                    en="`{call}` gives {got}, and it should give {want}. Your diagonal move costs 2, as if the robot went one row and then one column. It drives straight across the cell: by Pythagoras, that is the square root of 2, 1.41 cells.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je schuine stap kost 2, alsof de robot eerst een rij en dan een kolom rijdt. De robot rijdt recht door de cel: volgens Pythagoras is dat de wortel uit 2, 1,41 cel."),
            Mistake("no-g", wrong=_A_NO_G,
                    en="`{call}` gives {got}, and it should give {want}. Your `g_next` is only the last move, and forgets the length of the path so far: A\\* then picks paths by how close they end to the goal. The new path is `g` plus the move.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `g_next` is alleen de laatste stap, en vergeet de lengte van het pad tot nu toe: A\\* kiest dan paden op hoe dicht het eind bij het doel ligt. Het nieuwe pad is `g` plus de stap."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the four diagonal moves, the cost of a move, and the length of the new path.",
                      "nl": "Vervang de drie keer `...`: de vier schuine stappen, de kosten van een stap, en de lengte van het nieuwe pad."},
            "arguments": {"en": "The check calls `{call}`, with a grid and two cells, and the `def` line of your function has another number of names between its parentheses. Can you keep `(grid, start, goal)`?",
                          "nl": "De check roept `{call}` aan, met een raster en twee cellen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(grid, start, goal)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `MOVES` hold all eight moves, does `step` cost 1 straight and 1.41 diagonally, and is `g_next` the path so far plus the move?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Heeft `MOVES` alle acht stappen, kost `step` recht 1 en schuin 1,41, en is `g_next` het pad tot nu toe plus de stap?"},
            "almost": {"en": "Right for `astar(GROWN, (10, 10), (7, 52))`. But `{call}` gives {got}, and it should give {want}. Does your function use the `grid`, `start` and `goal` it gets?",
                       "nl": "Goed voor `astar(GROWN, (10, 10), (7, 52))`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `grid`, `start` en `goal` uit de aanroep?"},
            "correct": {"en": "Right: on the grown grid, your path is 4.66 m, through the narrow door. With the grid grown by 6 cells, both doors are closed, and your `astar` gives `None`.",
                        "nl": "Goed: op het vergrote raster is je pad 4,66 m, door de smalle deur. Met het raster vergroot met 6 cellen zijn beide deuren dicht, en geeft je `astar` `None`."},
        },
    ),
}

CASES = [
    ("grid", _O_START, "empty", None),
    ("grid", _O, "correct", None),
    ("grid", _O_SWAPPED, "error", "swapped"),
    ("grid", _O_ROUND, "error", "rounded"),
    ("grid", _O_FLOAT, "error", "float-index"),
    ("grid", _O_METERS, "wrong", "meters"),
    ("grid", _O_TIMES, "wrong", "times"),
    ("grid", _o(col="..."), "wrong", "dots-left"),
    ("grid", _o("int(y * 10)", "int(x * 10)"), "correct", None),
    ("grid", "import numpy as np\n\n\ndef occupancy(points):\n    grid = np.zeros((ROWS, COLS), dtype=int)\n"
             "    grid[1, 1] = 1\n    return grid\n", "wrong", None),
    ("inflate", _I_START, "empty", None),
    ("inflate", _I, "correct", None),
    ("inflate", _I_SAME, "wrong", "same-grid"),
    ("inflate", _I_SQUARE, "wrong", "square"),
    ("inflate", _I_STRICT, "wrong", "strict"),
    ("inflate", _I_DIAMOND, "wrong", "diamond"),
    ("inflate", _I_UNSQUARED, "wrong", "unsquared"),
    ("inflate", _i(grown_="..."), "wrong", "dots-left"),
    ("inflate", _i(grown_="grid + 0"), "correct", None),
    ("inflate", _i(cond="(dr ** 2 + dc ** 2) ** 0.5 <= radius"), "correct", None),
    ("astar", _A_START, "empty", None),
    ("astar", _A, "correct", None),
    ("astar", _A_FOUR, "wrong", "four-moves"),
    ("astar", _A_STEP_ONE, "wrong", "step-one"),
    ("astar", _A_TWO, "wrong", "two"),
    ("astar", _A_NO_G, "wrong", "no-g"),
    ("astar", _a(g_next="..."), "wrong", "dots-left"),
    ("astar", _a(moves="(1, 1), (1, -1), (-1, 1), (-1, -1)", step="(dr * dr + dc * dc) ** 0.5"), "correct", None),
    ("astar", _a(step="1.4142135623730951 if dr != 0 and dc != 0 else 1.0"), "correct", None),
]
