# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-pick-and-place: a gantry robot moves its gripper along x, y and z through a list of
waypoints, and carries a part from a tray on the table, over the wall of a box, into the box. The learner writes the
last three waypoints of one cycle (waypoints), checks whether a straight move passes through the wall (hits), and works
out how long one cycle takes (cycle_time). The figures of the idea, the slider over the time of one cycle, and the
pictures of the learner's work. Nothing here is random."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the setup, the robot and the course's functions --------------------------------------------------------------------

PART = (0.2, 0.1, 0.02)     # where the gripper closes around the part, in meters: x, y, and z above the table
SPOT = (0.8, 0.55, 0.07)    # where it opens again, in the box
SAFE = 0.22                 # the height the gripper moves across at
WALL = (0.5, 0.55, 0.18)    # the near side of the box: from x = 0.5 to 0.55 m, from the table up to 0.18 m
SPEED = 0.5                 # meters per second along a straight move
GRIP = 0.25                 # seconds to close the gripper, and seconds to open it
BLOCK = 0.04                # the part is a block of 4 cm, and the gripper holds it at its middle
FLOOR = 0.05                # the floor of the box, above the table
BOX = (0.5, 1.0)            # the box, from its near side to its far side
TABLE = (1.0, 0.6)          # the table, along x and along y
BEAM = 0.32                 # the beam of the gantry, above the table


def waypoints(part, spot, safe):
    """The six waypoints of one cycle: above the part, down to it, up, across to above the spot, down to it, up."""
    px, py, pz = part
    sx, sy, sz = spot
    return [(px, py, safe), (px, py, pz), (px, py, safe), (sx, sy, safe), (sx, sy, sz), (sx, sy, safe)]


POINTS = waypoints(PART, SPOT, SAFE)


def hits(a, b, wall):
    """Whether the straight move from a to b passes through the wall, checked at 101 points along it."""
    left, right, top = wall
    for i in range(101):
        s = i / 100
        x = a[0] + s * (b[0] - a[0])
        z = a[2] + s * (b[2] - a[2])
        if x > left and x < right and z < top:
            return True
    return False


def cycle_time(points, speed, grip):
    """The seconds one cycle takes: from the last waypoint, where the last cycle ended, through all of them in a
    straight line at speed, and the gripper closes once and opens once."""
    total = 2 * grip
    here = np.array(points[-1])
    for p in points:
        p = np.array(p)
        total = total + np.linalg.norm(p - here) / speed
        here = p
    return float(total)


def moves(points) -> list:
    """The straight moves of one cycle, as pairs of points: from the last waypoint to the first, then on in order."""
    pts = [tuple(float(v) for v in p) for p in points]
    return [(pts[i - 1], pts[i]) for i in range(len(pts))] if pts else []


STEPS = ("move", "move", "close", "move", "move", "move", "open", "move")   # the program of one cycle


def timeline(points=POINTS, speed: float = SPEED, grip: float = GRIP) -> list:
    """The cycle as steps (kind, start, end, from, to) in seconds; the gripper closes after the second waypoint and
    opens after the fifth."""
    out, t, here, k = [], 0.0, tuple(points[-1]), 0
    for kind in STEPS:
        if kind == "move":
            to = tuple(points[k])
            k += 1
            d = math.dist(here, to) / speed
            out.append(("move", t, t + d, here, to))
            t, here = t + d, to
        else:
            out.append((kind, t, t + grip, here, here))
            t += grip
    return out


def facts() -> dict:
    steps = timeline()
    across = math.dist(POINTS[2], POINTS[3])
    up_down = sum(math.dist(a, b) for a, b in moves(POINTS)) - 2 * across
    return {"cycle": cycle_time(POINTS, SPEED, GRIP), "per_hour": 3600 / cycle_time(POINTS, SPEED, GRIP),
            "across": across, "up_down": up_down, "length": 2 * across + up_down,
            "fast": cycle_time(POINTS, 1.0, GRIP), "steps": [round(s[2] - s[1], 6) for s in steps],
            "clear": SAFE - BLOCK / 2 - WALL[2]}


def example_lines() -> list:
    """What the worked example prints."""
    a, b = POINTS[2], POINTS[3]
    d = float(np.linalg.norm(np.array(b) - np.array(a)))
    return [f"{round(d, 2)} {round(d / 0.5, 2)}"] + [f"{i / 2} {round(a[0] + i / 2 * (b[0] - a[0]), 2)}" for i in range(3)]


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 4.9, 0.25, 2; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def sec(t: float, lang: str) -> str:
    """A time with one decimal, as the slider shows it: 3.0, 0.5."""
    out = f"{float(t):.1f}"
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _plot(panels: list, alt: str, lang: str, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _svg(w_: float, h_: float, alt: str, body: str) -> str:
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{round(w_)}px)"><svg viewBox="0 0 {round(w_)} {round(h_)}" aria-hidden="true" '
            f'style="width:100%;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{body}'
            f'</svg></figure>')


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "") -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    return f'<text x="{round(x, 1)}" y="{round(y, 1)}" style="{style}">{html.escape(s)}</text>'


def _line(x0, y0, x1, y1, role: str = "ink", width: float = 1.5, dashed: bool = False) -> str:
    dash = ";stroke-dasharray:5 4" if dashed else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" style="stroke:var(--ea-{role});'
            f'stroke-width:{width};stroke-linecap:round{dash}"/>')


def _rect(x0, y0, x1, y1, fill: str = "", stroke: str = "ink-3", width: float = 1.2, opacity: float = 1.0) -> str:
    x, y, w, h = min(x0, x1), min(y0, y1), abs(x1 - x0), abs(y1 - y0)
    f = f"fill:var(--ea-{fill});fill-opacity:{opacity}" if fill else "fill:none"
    s = f";stroke:var(--ea-{stroke});stroke-width:{width}" if stroke else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" style="{f}{s}"/>'


def _dot(x, y, role: str = "ink", r: float = 3.2, hollow: bool = False) -> str:
    style = (f"fill:var(--ea-page);stroke:var(--ea-{role});stroke-width:1.6" if hollow
             else f"fill:var(--ea-{role})")
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="{style}"/>'


# --- drawing: the setup from the side and from above ---------------------------------------------------------------------

W = 330
_X0, _SCALE = 32.0, 270.0     # x in meters to pixels: 32 + 270 x
_SIDE = 140.0                 # the table in the side view
_TOP = 354.0                  # y = 0 in the view from above
SIDE_H, SCENE_H = 158, 392    # the height of the side view alone, and of both views


def _x(x: float) -> float:
    return _X0 + _SCALE * x


def _z(z: float) -> float:
    return _SIDE - _SCALE * z


def _y(y: float) -> float:
    return _TOP - _SCALE * y


IDEA_TEXT = {
    "en": {"side": "From the side", "top": "From above", "wall": "wall", "box": "box", "part": "part",
           "scene": "The setup and one cycle",
           "alt_scene": "A gantry robot over a table, from the side and from above. On the left, a part on the table; "
                        "on the right, a box with its near side 18 cm high. The path of one cycle: up at the part, "
                        "across at 22 cm, down into the box and up again, with waypoints 1 to 6.",
           "key_scene": "The numbers are the waypoints: 1 and 3 above the part, 2 at the part, 4 and 6 above the "
                        "spot, 5 at the spot. The cycle starts at 6, where the last cycle ended.",
           "shortcut": "One move, checked at 21 points",
           "alt_shortcut": "The straight move from waypoint 2, at the part, to waypoint 4, above the spot, from the "
                           "side, with 21 points along it. The point at s = 0.55 lies inside the wall.",
           "inside": "s = 0.55: in the wall",
           "times": "Where the 4.9 s of one cycle go",
           "alt_times": "A bar for each step of the cycle, along a time axis from 0 to 5 s: the two moves across take "
                        "1.5 s each, the moves up and down 0.3 to 0.4 s, closing and opening the gripper 0.25 s each.",
           "rows": ("to 1, above", "to 2, down", "close", "to 3, up", "to 4, across", "to 5, down", "open",
                    "to 6, up"),
           "seconds": "time (s)"},
    "nl": {"side": "Van opzij", "top": "Van boven", "wall": "wand", "box": "doos", "part": "onderdeel",
           "scene": "De opstelling en één cyclus",
           "alt_scene": "Een portaalrobot boven een tafel, van opzij en van boven. Links een onderdeel op de tafel, "
                        "rechts een doos met een wand van 18 cm hoog aan de kant van de tafel. Het pad van één "
                        "cyclus: omhoog bij het onderdeel, opzij op 22 cm, omlaag de doos in en weer omhoog, met "
                        "waypoints 1 tot en met 6.",
           "key_scene": "De getallen zijn de waypoints: 1 en 3 boven het onderdeel, 2 bij het onderdeel, 4 en 6 boven "
                        "de plek in de doos, 5 op de plek. De cyclus begint bij 6, waar de vorige cyclus eindigde.",
           "shortcut": "Eén beweging, 21 controlepunten",
           "alt_shortcut": "De rechte beweging van waypoint 2, bij het onderdeel, naar waypoint 4, boven de plek, van "
                           "opzij, met 21 punten erlangs. Het punt bij s = 0,55 ligt in de wand.",
           "inside": "s = 0,55: in de wand",
           "times": "Waar de 4,9 s van één cyclus heen gaan",
           "alt_times": "Een balk per stap van de cyclus, langs een tijdas van 0 tot 5 s: de twee bewegingen opzij "
                        "duren elk 1,5 s, de bewegingen omhoog en omlaag 0,3 tot 0,4 s, en de grijper sluiten en "
                        "openen elk 0,25 s.",
           "rows": ("naar 1, boven", "naar 2, omlaag", "sluiten", "naar 3, omhoog", "naar 4, opzij",
                    "naar 5, omlaag", "openen", "naar 6, omhoog"),
           "seconds": "tijd (s)"},
}


def _ticks(lang: str, top: bool) -> str:
    """The scale along z beside the side view, and along y and x beside and below the view from above."""
    out = ""
    for z in (0.0, 0.1, 0.2, 0.3):
        out += _line(_x(-0.04), _z(z), _x(-0.025), _z(z), "axis", 1) + _text(_x(-0.05), _z(z) + 4, num(z, lang), 11,
                                                                            "ink-3", "end")
    out += _text(4, _z(0.355), "z (m)", 11, "ink-3", "start")
    if top:
        for y in (0.0, 0.2, 0.4, 0.6):
            out += _line(_x(-0.04), _y(y), _x(-0.025), _y(y), "axis", 1) + _text(_x(-0.05), _y(y) + 4, num(y, lang),
                                                                                11, "ink-3", "end")
        out += _text(4, _y(0.655), "y (m)", 11, "ink-3", "start")
        for x in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
            out += _text(_x(x), _y(0) + 16, num(x, lang), 11, "ink-3", "middle")
        out += _text(_x(0.5), _y(0) + 31, "x (m)", 11, "ink-3", "middle")
    return out


def _cell_side(lang: str, labels: bool = True) -> str:
    """The table, the box and the beam of the gantry, from the side."""
    w = IDEA_TEXT[lang]
    out = _line(_x(-0.03), _z(0), _x(1.03), _z(0), "ink-3", 1.6)
    out += _line(_x(-0.03), _z(BEAM), _x(1.03), _z(BEAM), "ink-3", 3)
    left, right, top = WALL
    out += _rect(_x(left), _z(0), _x(right), _z(top), "ink-3", "ink-3", 1.2, 0.45)
    out += _rect(_x(right), _z(0), _x(BOX[1] - 0.02), _z(FLOOR), "line", "ink-3", 1.0)
    out += _rect(_x(BOX[1] - 0.02), _z(0), _x(BOX[1]), _z(top), "line", "ink-3", 1.0)
    if labels:
        out += _text(_x(left) - 5, _z(0.09), w["wall"], 11, "ink-2", "end")
        out += _text(_x(0.66), _z(0.11), w["box"], 11, "ink-3", "middle")
    return out


def _cell_top(lang: str, labels: bool = True) -> str:
    """The table and the box from above; the near side of the box is the wall."""
    w = IDEA_TEXT[lang]
    out = _rect(_x(0), _y(0), _x(TABLE[0]), _y(TABLE[1]), "", "line", 1.4)
    out += _rect(_x(BOX[0]), _y(0), _x(BOX[1]), _y(TABLE[1]), "", "ink-3", 1.0)
    out += _rect(_x(WALL[0]), _y(0), _x(WALL[1]), _y(TABLE[1]), "ink-3", "ink-3", 1.0, 0.45)
    if labels:
        out += _text(_x(0.72), _y(0.25), w["box"], 11, "ink-3", "middle")
    return out


def _part_side(x: float, z: float) -> str:
    h = BLOCK / 2
    return _rect(_x(x - h), _z(z - h), _x(x + h), _z(z + h), "ink-2", "ink", 1.0)


def _part_top(x: float, y: float) -> str:
    h = BLOCK / 2
    return _rect(_x(x - h), _y(y - h), _x(x + h), _y(y + h), "ink-2", "ink", 1.0)


def _gripper_side(x: float, z: float, gap: float) -> str:
    """The carriage on the beam, the slide down to the gripper, and its two fingers, gap apart."""
    out = _rect(_x(x - 0.04), _z(BEAM) - 5, _x(x + 0.04), _z(BEAM) + 5, "page", "ink", 1.4)
    out += _line(_x(x), _z(BEAM) + 5, _x(x), _z(z + 0.035), "ink", 3)
    out += _line(_x(x - gap / 2 - 0.01), _z(z + 0.035), _x(x + gap / 2 + 0.01), _z(z + 0.035), "ink", 2.4)
    for side in (-1, 1):
        fx = _x(x + side * (gap / 2 + 0.006))
        out += _line(fx, _z(z + 0.035), fx, _z(z - 0.015), "ink", 2.4)
    return out


def _gripper_top(x: float, y: float) -> str:
    """The bridge of the gantry across the table at x, and the carriage on it at y."""
    out = _line(_x(x), _y(-0.03), _x(x), _y(TABLE[1] + 0.03), "ink-3", 3)
    return out + _rect(_x(x - 0.035), _y(y - 0.035), _x(x + 0.035), _y(y + 0.035), "", "ink", 1.6)


def _path(points, role: str, width: float, dashed: bool, top: bool = True) -> tuple:
    """The path through points, closed from the last back to the first, from the side and from above."""
    side = up = ""
    for a, b in moves(points):
        side += _line(_x(a[0]), _z(a[2]), _x(b[0]), _z(b[2]), role, width, dashed)
        if top:
            up += _line(_x(a[0]), _y(a[1]), _x(b[0]), _y(b[1]), role, width, dashed)
    return side, up


def _numbers(lang: str) -> str:
    """The numbers of the course's waypoints, from the side."""
    (px, _, pz), (sx, _, sz) = PART, SPOT
    out = _text(_x(px) - 7, _z(SAFE) - 6, "1", 12, "ink", "end", "b") + _text(_x(px) + 7, _z(SAFE) - 6, "3", 12,
                                                                              "ink", "start", "b")
    out += _text(_x(px) + 16, _z(pz) + 4, "2", 12, "ink", "start", "b")
    out += _text(_x(sx) - 7, _z(SAFE) - 6, "4", 12, "ink", "end", "b") + _text(_x(sx) + 7, _z(SAFE) - 6, "6", 12,
                                                                              "ink", "start", "b")
    out += _text(_x(sx) + 9, _z(sz) + 4, "5", 12, "ink", "start", "b")
    return out


def _views(lang: str, side: str, up: str, top: bool = True) -> str:
    w = IDEA_TEXT[lang]
    out = _text(4, 14, w["side"], 11, "ink-2", "start", "b") + side
    if top:
        out += _text(4, _y(TABLE[1]) - 30, w["top"], 11, "ink-2", "start", "b") + up
    return out + _ticks(lang, top)


def scene_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    side, up = _path(POINTS, "ink", 2.0, False)
    body = _views(lang, _cell_side(lang) + side + "".join(_dot(_x(p[0]), _z(p[2]), "ink") for p in POINTS)
                  + _part_side(PART[0], PART[2]) + _numbers(lang),
                  _cell_top(lang) + up + _part_top(PART[0], PART[1]) + _dot(_x(SPOT[0]), _y(SPOT[1]), "ink"))
    return (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2);'
            f'margin:0.6rem 0 0">{html.escape(w["scene"])}</div>' + _svg(W, SCENE_H, w["alt_scene"], body)
            + _note(w["key_scene"]))


def shortcut_html(lang: str) -> str:
    """The move from waypoint 2 to waypoint 4 from the side, with the 21 points s = 0, 0.05, ..., 1 along it."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    a, b = POINTS[1], POINTS[3]
    p = chart.Panel((0.1, 0.9), (0.0, 0.26), title=w["shortcut"], xticks=[0.2, 0.4, 0.6, 0.8], yticks=[0, 0.1, 0.2],
                    xlabel="x (m)", ylabel="z (m)")
    left, right, top = WALL
    p.rect(left, 0, right, top, "ink-3", solid=True)
    p.rect(right, 0, 0.9, FLOOR, "ink-3")
    p.line([a[0], b[0]], [a[2], b[2]], "ink-3", 1.4, dashed=True)
    xs = [a[0] + k / 20 * (b[0] - a[0]) for k in range(21)]
    zs = [a[2] + k / 20 * (b[2] - a[2]) for k in range(21)]
    inside = [k for k in range(21) if left < xs[k] < right and zs[k] < top]
    out = [k for k in range(21) if k not in inside]
    p.points([xs[k] for k in out], [zs[k] for k in out], "ink-2", r=3, hollow=True)
    p.points([xs[k] for k in inside], [zs[k] for k in inside], "ink", r=4.5)
    p.text(0.12, 0.215, w["inside"], "ink", anchor="start", halo=True)
    p.text(a[0] - 0.035, a[2] + 0.01, "2", "ink")
    p.text(b[0] + 0.035, b[2], "4", "ink")
    return _plot([p], w["alt_shortcut"], lang, height=round(80 + 256 * 0.26 / 0.8))


def times_html(lang: str) -> str:
    """A bar for each step of the cycle along the time axis: where the 4.9 s go."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    steps = timeline()
    x0, per, row, top = 112.0, 40.0, 21.0, 34.0
    out = _text(4, 16, w["times"], 11, "ink-2", "start", "b")
    for k in range(6):
        out += _line(x0 + per * k, top - 6, x0 + per * k, top + row * len(steps), "line", 1)
        out += _text(x0 + per * k, top + row * len(steps) + 16, num(k, lang), 11, "ink-3", "middle")
    out += _text(x0 + per * 2.5, top + row * len(steps) + 32, w["seconds"], 11, "ink-3", "middle")
    for i, (kind, t0, t1, _, _) in enumerate(steps):
        y = top + row * i
        grip = kind != "move"
        out += _text(x0 - 6, y + 14, w["rows"][i], 11, "ink-3" if grip else "ink-2", "end")
        out += _rect(x0 + per * t0, y + 4, x0 + per * t1, y + row - 3, "line" if grip else "ink-2",
                     "ink-3" if grip else "ink", 1.0)
        said = f"{num(t1 - t0, lang)} s"
        if t1 < 3.2:
            out += _text(x0 + per * t1 + 5, y + 14, said, 11, "ink-2", "start")
        else:
            out += _text(x0 + per * t0 - 5, y + 14, said, 11, "ink-2", "end")
    h = top + row * len(steps) + 40
    return _svg(W, h, w["alt_times"], out)


def idea_html(lang: str) -> str:
    """The figures of the idea, in the order the text shows them."""
    return scene_html(lang) + shortcut_html(lang) + times_html(lang)


# --- the slider over the time of one cycle -----------------------------------------------------------------------------

TIMES = tuple(k / 10 for k in range(50))   # the stops of the slider: 0.0 to 4.9 s
TIME = 3.0                                 # where it starts: carrying the part across

EXPLORE_TEXT = {
    "en": {"title": "After {t} s of 4.9", "alt": "The gantry robot after {t} s of its cycle, from the side and from "
                                                  "above: {step}.",
           "said": "**{t} s**: {step}, from {t0} to {t1} s. The gripper is at x = {x}, y = {y}, z = {z} m{held}.",
           "held": ", with the part",
           "steps": ("to above the part", "down to the part", "the gripper closes around the part",
                     "up again, with the part", "across, to above the spot", "down into the box",
                     "the gripper opens and lets go of the part", "up again, out of the box")},
    "nl": {"title": "Na {t} s van 4,9", "alt": "De portaalrobot na {t} s van de cyclus, van opzij en van boven: {step}.",
           "said": "**{t} s**: {step}, van {t0} tot {t1} s. De grijper staat op (x; y; z) = ({x}; {y}; {z}) m{held}.",
           "held": ", met het onderdeel",
           "steps": ("naar de plek boven het onderdeel", "omlaag naar het onderdeel", "de grijper sluit om het onderdeel",
                     "weer omhoog, met het onderdeel", "opzij, naar de plek boven de doos", "omlaag, de doos in",
                     "de grijper gaat open en laat het onderdeel los", "weer omhoog, uit de doos")},
}


def _stop(t) -> int:
    """The slider's value as whole tenths of a second from 0 to 49; something else gives where the slider starts."""
    try:
        v = float(t)
    except (TypeError, ValueError):
        return round(TIME * 10)
    if not math.isfinite(v):
        return round(TIME * 10)
    return min(max(round(v * 10), 0), len(TIMES) - 1)


def state(t: float) -> dict:
    """Where the gripper and the part are after t seconds of the cycle, how far the fingers are open, and which step
    of the cycle is going on."""
    steps = timeline()
    i = next((k for k, s in enumerate(steps) if t < s[2] - 1e-9), len(steps) - 1)
    kind, t0, t1, a, b = steps[i]
    f = min(max((t - t0) / (t1 - t0), 0.0), 1.0)
    at = tuple(a[j] + f * (b[j] - a[j]) for j in range(3))
    wide, shut = BLOCK + 0.03, BLOCK
    held = steps[2][2] <= t + 1e-9 and t < steps[6][1] - 1e-9
    gap = wide - f * (wide - shut) if kind == "close" else shut + f * (wide - shut) if kind == "open" else (
        shut if held else wide)
    part = at if held or kind == "open" else PART if t < steps[2][2] else SPOT
    return {"step": i, "t0": t0, "t1": t1, "at": at, "gap": gap, "part": part, "held": held}


def robot_svg(t: float, lang: str, alt: str) -> str:
    s = state(t)
    (x, y, z), (qx, qy, qz) = s["at"], s["part"]
    side, up = _path(POINTS, "ink-3", 1.3, True)
    body = _views(lang, _cell_side(lang, False) + side + _part_side(qx, qz) + _gripper_side(x, z, s["gap"]),
                  _cell_top(lang, False) + up + _part_top(qx, qy) + _gripper_top(x, y))
    return _svg(W, SCENE_H, alt, body)


def time_frame(t, lang: str) -> tuple:
    """What the slider shows after t seconds: the robot from the side and from above, and what it is doing."""
    lang = _lang(lang)
    k = _stop(t)
    t = TIMES[k]
    e = EXPLORE_TEXT[lang]
    s = state(t)
    step = e["steps"][s["step"]]
    shown = sec(t, lang)
    title = e["title"].format(t=shown)
    body = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">'
            f'{html.escape(title)}</div>' + robot_svg(t, lang, e["alt"].format(t=shown, step=step)))
    x, y, z = s["at"]
    said = e["said"].format(t=shown, step=step, t0=num(s["t0"], lang), t1=num(s["t1"], lang), x=num(x, lang),
                            y=num(y, lang), z=num(z, lang), held=e["held"] if s["held"] else "")
    return body, said


# --- what the pictures do with the learner's function ------------------------------------------------------------------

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


def as_points(v, most: int = 20):
    """v as a tuple of points of three finite floats, or None: a list or tuple of tuples, lists or NumPy arrays."""
    if isinstance(v, np.ndarray):
        if v.ndim != 2 or v.dtype == bool:
            return None
        v = list(v)
    if not isinstance(v, (list, tuple)) or len(v) > most:
        return None
    out = []
    for p in v:
        if isinstance(p, np.ndarray):
            if p.shape != (3,) or p.dtype == bool:
                return None
            p = list(p)
        if not isinstance(p, (list, tuple)) or len(p) != 3:
            return None
        q = tuple(_number(c) for c in p)
        if any(c is None for c in q):
            return None
        out.append(q)
    return tuple(out)


def same_points(got, want) -> bool:
    """The same points in the same order, as tuples, lists or arrays, with numbers within a millionth."""
    g, w = as_points(got, 1000), as_points(want, 1000)
    return (g is not None and w is not None and len(g) == len(w)
            and all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9) for p, q in zip(g, w) for a, b in zip(p, q)))


def _is_bool(v) -> bool:
    return isinstance(v, (bool, np.bool_))


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "points": {
            "title": "Your cycle",
            "head": "One cycle with your `waypoints`, from where the last cycle ended, from the side and from above. "
                    "Blue: yours; dashed: the course's. Purple: a move through the wall.",
            "same": "Right: six waypoints, and none of the moves of the cycle passes through the wall. The gripper "
                    "closes at waypoint 2 and opens at waypoint 5.",
            "hit1": "Your cycle differs from the course's, and 1 of its moves passes through the wall: in purple.",
            "hitn": "Your cycle differs from the course's, and {n} of its moves pass through the wall: in purple.",
            "other": "Your cycle differs from the course's, but none of its moves passes through the wall.",
            "off": "Part of your cycle lies outside the picture.",
            "none": "Your `waypoints` stops with an error, takes too long or gives something other than a list of "
                    "points with three numbers each: there is nothing to draw yet."},
        "hits": {
            "title": "Your wall check",
            "head": "Nine straight moves from the side, each checked with your `hits`. Solid: your check says the "
                    "move is clear; dashed: it says the move hits the wall.",
            "same": "Right: your check stops the three moves that pass through the wall, and lets the other six "
                    "through.",
            "other": "For {n} of the nine moves, marked with a circle, your check says something other than the "
                     "course's.",
            "none": "Your `hits` stops with an error, takes too long or gives something other than `True` or "
                    "`False`: there is nothing to draw yet."},
        "cycle": {
            "title": "Your cycle time",
            "head": "How long the cycle of the lesson takes at speeds from 0.2 to 1 m/s, with your `cycle_time`. "
                    "Blue: yours; dashed: the course's.",
            "same": "Right: at 0.5 m/s, one cycle takes 4.9 s, about 735 parts an hour. At 1 m/s, twice as fast, it "
                    "takes 2.7 s and not half: the moves take half as long, and the gripper still needs 0.5 s.",
            "other": "At 0.5 m/s, your cycle takes {t} s, and the course's 4.9 s.",
            "off": "Part of your line lies outside the picture.",
            "none": "Your `cycle_time` stops with an error, takes too long or gives something other than a number: "
                    "there is nothing to draw yet.",
            "speed": "speed (m/s)", "time": "cycle (s)"},
    },
    "nl": {
        "points": {
            "title": "Jouw cyclus",
            "head": "Eén cyclus met je `waypoints`, vanaf het punt waar de vorige cyclus eindigde, van opzij en van "
                    "boven. Blauw: de jouwe; gestreept: die van de course. Paars: een beweging door de wand.",
            "same": "Goed: zes waypoints, en geen enkele beweging van de cyclus gaat door de wand. De grijper sluit "
                    "bij waypoint 2 en gaat open bij waypoint 5.",
            "hit1": "Je cyclus wijkt af van de cyclus van de course, en 1 beweging gaat door de wand: in paars.",
            "hitn": "Je cyclus wijkt af van de cyclus van de course, en {n} bewegingen gaan door de wand: in paars.",
            "other": "Je cyclus wijkt af van de cyclus van de course, maar geen enkele beweging gaat door de wand.",
            "off": "Een deel van je cyclus valt buiten het plaatje.",
            "none": "Je `waypoints` stopt met een fout, duurt te lang of geeft iets anders dan een lijst punten met "
                    "elk drie getallen: er valt nog niets te tekenen."},
        "hits": {
            "title": "Jouw controle op de wand",
            "head": "Negen rechte bewegingen van opzij, elk gecontroleerd met je `hits`. Doorgetrokken: volgens je "
                    "controle is de beweging vrij; gestreept: volgens je controle raakt de beweging de wand.",
            "same": "Goed: je controle houdt de drie bewegingen door de wand tegen, en laat de andere zes door.",
            "other": "Bij {n} van de negen bewegingen (met een cirkel erom) zegt je controle iets anders dan de "
                     "controle van de course.",
            "none": "Je `hits` stopt met een fout, duurt te lang of geeft iets anders dan `True` of `False`: er valt "
                    "nog niets te tekenen."},
        "cycle": {
            "title": "Jouw cyclustijd",
            "head": "Hoe lang de cyclus van de les duurt bij snelheden van 0,2 tot 1 m/s, met je `cycle_time`. "
                    "Blauw: de jouwe; gestreept: die van de course.",
            "same": "Goed: bij 0,5 m/s duurt één cyclus 4,9 s, ongeveer 735 onderdelen per uur. Bij 1 m/s (twee keer "
                    "zo snel) duurt de cyclus 2,7 s en niet de helft: de bewegingen duren half zo lang, en de grijper "
                    "heeft nog steeds 0,5 s nodig.",
            "other": "Bij 0,5 m/s duurt je cyclus {t} s, en de cyclus van de course 4,9 s.",
            "off": "Een deel van je lijn valt buiten het plaatje.",
            "none": "Je `cycle_time` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt "
                    "nog niets te tekenen.",
            "speed": "snelheid (m/s)", "time": "cyclus (s)"},
    },
}


def _fits(points) -> bool:
    return all(-0.05 <= x <= 1.05 and -0.05 <= y <= 0.65 and -0.02 <= z <= 0.36 for x, y, z in points)


def points_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["points"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: as_points(fn(PART, SPOT, SAFE)))
    if got is None or got is _STOPPED or got is _SLOW or not got:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    shown = [tuple(min(max(c, lo), hi) for c, lo, hi in zip(p, (-0.05, -0.05, -0.02), (1.05, 0.65, 0.36)))
             for p in got]
    side0, up0 = _path(POINTS, "ink-3", 1.4, True)
    side1, up1 = _path(shown, "pred", 2.4, False)
    bad = [(a, b) for a, b in moves(got) if hits(a, b, WALL)]
    side2 = "".join(_line(_x(a[0]), _z(a[2]), _x(b[0]), _z(b[2]), "loss", 2.8)
                    for (a, b), m in zip(moves(shown), moves(got)) if hits(m[0], m[1], WALL))
    dots_side = "".join(_dot(_x(p[0]), _z(p[2]), "pred", 3) for p in shown)
    dots_top = "".join(_dot(_x(p[0]), _y(p[1]), "pred", 3) for p in shown)
    body = _views(lang, _cell_side(lang, False) + side0 + side1 + side2 + dots_side,
                  _cell_top(lang, False) + up0 + up1 + dots_top)
    if same_points(got, POINTS):
        say = w["same"]
    elif bad:
        say = w["hit1"] if len(bad) == 1 else w["hitn"].format(n=len(bad))
    else:
        say = w["other"]
    if not _fits(got):
        say += " " + w["off"]
    out = head + _svg(W, SCENE_H, w["title"], body) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


# the nine moves of the picture of exercise 2: the six of the cycle that differ, and three more
TRIES = (
    (POINTS[2], POINTS[3]),                                # across at the safe height: clear
    (POINTS[0], POINTS[1]),                                # down to the part: clear
    (POINTS[3], POINTS[4]),                                # down into the box: clear
    (POINTS[1], POINTS[3]),                                # from the part straight to above the spot: hits
    (POINTS[4], POINTS[0]),                                # from the spot straight to above the part: hits
    ((0.3, 0.3, 0.12), (0.7, 0.3, 0.12)),                  # straight through: hits
    ((0.08, 0.3, 0.05), (0.42, 0.3, 0.15)),                # stops in front of the wall: clear
    ((0.36, 0.3, 0.3), (0.66, 0.3, 0.26)),                 # over the top: clear
    ((0.62, 0.3, 0.1), (0.95, 0.3, 0.12)),                 # inside the box: clear
)


def hits_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["hits"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [fn(a, b, WALL) for a, b in TRIES])
    if got is None or got is _STOPPED or got is _SLOW or not all(_is_bool(g) for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    side = _cell_side(lang, False)
    rings = ""
    wrong = 0
    for (a, b), g in zip(TRIES, got):
        side += _line(_x(a[0]), _z(a[2]), _x(b[0]), _z(b[2]), "pred", 2.2, bool(g))
        if bool(g) != hits(a, b, WALL):
            wrong += 1
            rings += _dot(_x((a[0] + b[0]) / 2), _z((a[2] + b[2]) / 2), "loss", 7, hollow=True)
    say = w["same"] if wrong == 0 else w["other"].format(n=wrong)
    body = _views(lang, side + rings, "", top=False)
    out = head + _svg(W, SIDE_H, w["title"], body) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


SPEEDS = tuple(round(0.2 + 0.05 * k, 2) for k in range(17))   # 0.2 to 1.0 m/s
_CYC_X, _CYC_Y = (0.2, 1.0), (0.0, 12.0)


def cycle_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["cycle"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [_number(fn(list(POINTS), v, GRIP)) for v in SPEEDS])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    p = chart.Panel(_CYC_X, _CYC_Y, xticks=[0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 4, 8, 12], xlabel=w["speed"],
                    ylabel=w["time"])
    want = [cycle_time(POINTS, v, GRIP) for v in SPEEDS]
    p.line(SPEEDS, want, "ink-3", 1.6, dashed=True)
    p.line(SPEEDS, [min(max(g, -1.0), 13.0) for g in got], "pred", 2.4)
    mine = got[SPEEDS.index(0.5)]
    if -1.0 <= mine <= 13.0:
        p.points([0.5], [mine], "pred", r=4)
    right = all(math.isclose(g, c, rel_tol=1e-6) for g, c in zip(got, want))
    say = w["same"] if right else w["other"].format(t=num(mine, lang))
    if any(not (_CYC_Y[0] <= g <= _CYC_Y[1]) for g in got):
        say += " " + w["off"]
    body = head + _plot([p], w["title"], lang, height=240) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["points", "hits", "cycle", "miss"]

_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _short(v: float) -> str:
    out = f"{round(float(v), 4) + 0.0:g}"
    return "0" if out == "-0" else out


def show_value(v) -> str:
    """A value the way code writes it, as code, with numbers rounded to four decimals: `4.9`, `True`,
    `[(0.2, 0.1, 0.22), (0.2, 0.1, 0.02)]`."""
    pts = as_points(v, 12)
    if pts is not None and pts and not isinstance(v, np.ndarray):
        out = "[" + ", ".join("(" + ", ".join(_short(c) for c in p) + ")" for p in pts) + "]"
    elif isinstance(v, (bool, np.bool_)) or v is None:
        out = repr(bool(v)) if v is not None else "None"
    elif isinstance(v, (int, float, np.integer, np.floating)):
        out = _short(v) if math.isfinite(float(v)) else repr(float(v))
    else:
        out = repr(v)
        out = out if len(out) <= 120 else out[:120] + "…"
    return "`" + out.replace("`", "'") + "`"


# exercise 1: waypoints, for the setup of the lesson first, then other parts, spots and heights
POINTS_CASES = [(PART, SPOT, SAFE), ((0.1, 0.5, 0.03), (0.9, 0.1, 0.12), 0.3), ((0.3, 0.3, 0.05), (0.7, 0.3, 0.02), 0.25),
                ((0.6, 0.2, 0.08), (0.15, 0.4, 0.04), 0.2), ((0.0, 0.0, 0.0), (1.0, 0.6, 0.1), 0.35),
                ((0.25, 0.45, 0.02), (0.75, 0.15, 0.06), 0.22)]
_P_START = ("def waypoints(part, spot, safe):\n"
            "    # part and spot: (x, y, z) where the gripper closes and where it opens\n"
            "    px, py, pz = part\n"
            "    sx, sy, sz = spot\n"
            "    return [\n"
            "        (px, py, safe),   # 1: above the part\n"
            "        (px, py, pz),     # 2: down to the part, the gripper closes here\n"
            "        (px, py, safe),   # 3: up again\n"
            "        ...,\n"
            "    ]\n")


def _p(*rest: str) -> str:
    return _P_START.replace("        ...,\n", "".join(f"        {r},\n" for r in rest))


_P = _p("(sx, sy, safe)", "(sx, sy, sz)", "(sx, sy, safe)")
_P_NO_ABOVE = _p("(sx, sy, sz)", "(sx, sy, safe)")
_P_NO_LEAVE = _p("(sx, sy, safe)", "(sx, sy, sz)")
_P_PART_XY = _p("(px, py, safe)", "(px, py, sz)", "(px, py, safe)")
_P_PART_Z = _p("(sx, sy, safe)", "(sx, sy, pz)", "(sx, sy, safe)")

# exercise 2: hits, the shortcut from the part to above the spot first, then other moves and walls
HITS_CASES = [((0.2, 0.1, 0.02), (0.8, 0.55, 0.22), WALL), ((0.2, 0.1, 0.22), (0.8, 0.55, 0.22), WALL),
              ((0.2, 0.1, 0.22), (0.8, 0.55, 0.07), WALL), ((0.8, 0.55, 0.07), (0.2, 0.1, 0.22), WALL),
              ((0.2, 0.1, 0.02), (0.2, 0.1, 0.22), WALL), ((0.3, 0.3, 0.1), (0.52, 0.3, 0.1), WALL),
              ((0.1, 0.3, 0.12), (0.9, 0.3, 0.12), (0.3, 0.32, 0.15)), ((0.6, 0.2, 0.1), (0.95, 0.4, 0.3), WALL),
              ((0.35, 0.3, 0.3), (0.7, 0.3, 0.19), WALL), ((0.0, 0.0, 0.1), (1.0, 0.6, 0.1), (0.7, 0.8, 0.2))]
_H_START = ("def hits(a, b, wall):\n"
            "    # a and b: (x, y, z) where the move starts and where it ends\n"
            "    # wall: from x = left to x = right, from the table up to z = top\n"
            "    left, right, top = wall\n"
            "    for i in range(101):\n"
            "        s = i / 100\n"
            "        x = ...\n"
            "        z = ...\n"
            "        if x > left and x < right and z < top:\n"
            "            return True\n"
            "    return False\n")


def _h(x: str = "a[0] + s * (b[0] - a[0])", z: str = "a[2] + s * (b[2] - a[2])") -> str:
    return _H_START.replace("x = ...", f"x = {x}").replace("z = ...", f"z = {z}")


_H = _h()
_H_NO_S = _h("a[0] + (b[0] - a[0])", "a[2] + (b[2] - a[2])")
_H_Y = _h(z="a[1] + s * (b[1] - a[1])")
_H_PLUS_B = _h("a[0] + s * b[0]", "a[2] + s * b[2]")

# exercise 3: cycle_time, the cycle of the lesson first, then faster, other cycles and other grippers
CYCLE_CASES = [(POINTS, 0.5, 0.25), (POINTS, 1.0, 0.25), (waypoints((0.1, 0.5, 0.03), (0.9, 0.1, 0.12), 0.3), 0.8, 0.4),
               ([(0.5, 0.3, 0.0), (0.5, 0.3, 0.2)], 0.4, 0.0), ([(0.4, 0.5, 0.1), (0.1, 0.1, 0.1)], 0.25, 0.1),
               (waypoints((0.0, 0.0, 0.0), (1.0, 0.6, 0.1), 0.35), 1.0, 0.0), ([(0.3, 0.3, 0.2)], 1.0, 0.5)]
_C_START = ("import numpy as np\n\n\n"
            "def cycle_time(points, speed, grip):\n"
            "    # a cycle starts where the last one ended: at the last waypoint\n"
            "    total = 2 * grip   # the gripper closes once and opens once\n"
            "    here = np.array(points[-1])\n"
            "    for p in points:\n"
            "        p = np.array(p)\n"
            "        total = total + ...\n"
            "        here = ...\n"
            "    return total\n")


def _c(step: str = "np.linalg.norm(p - here) / speed", here: str = "p") -> str:
    return _C_START.replace("total + ...", f"total + {step}").replace("here = ...", f"here = {here}")


_C = _c()
_C_FROM_START = _c(here="np.array(points[-1])")
_C_TIMES = _c("np.linalg.norm(p - here) * speed")
_C_NO_SPEED = _c("np.linalg.norm(p - here)")

EXERCISES = {
    "points": FunctionBox(
        name="points",
        picture=points_picture,
        function="waypoints",
        names={},
        start=_P_START,
        solution=_P,
        show=show_value,
        compare=same_points,
        visible=POINTS_CASES[:1],
        hidden=POINTS_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-above", wrong=_P_NO_ABOVE,
                    en="With `{call}`, your gripper goes from waypoint 3, above the part, straight to the spot in the box, at a slant: on the way, it passes through the wall. Which waypoint comes between above the part and the spot itself?",
                    nl="Met `{call}` gaat je grijper van waypoint 3, boven het onderdeel, schuin naar de plek in de doos: onderweg gaat de grijper door de wand. Welk waypoint komt er tussen boven het onderdeel en de plek zelf?"),
            Mistake("no-leave", wrong=_P_NO_LEAVE,
                    en="With `{call}`, your list ends at the spot, down in the box. The next cycle starts where this one ends, and its first move, from inside the box to above the next part, cuts through the wall. Where should the gripper be when a cycle ends?",
                    nl="Met `{call}` eindigt je lijst op de plek, onder in de doos. De volgende cyclus begint waar deze eindigt, en de eerste beweging (van binnen de doos naar boven het volgende onderdeel) gaat door de wand. Waar hoort de grijper aan het eind van een cyclus te zijn?"),
            Mistake("part-xy", wrong=_P_PART_XY,
                    en="With `{call}`, your last three waypoints use `px` and `py`: the robot puts the part back down where it picked it up, and not in the box. Which names hold the x and the y of the spot?",
                    nl="Met `{call}` gebruiken je laatste drie waypoints `px` en `py`: de robot zet het onderdeel terug waar het lag, en niet in de doos. In welke namen staan de x en de y van de plek?"),
            Mistake("part-z", wrong=_P_PART_Z,
                    en="With `{call}`, your gripper opens at `pz`, the height where it picked the part up, and not at `sz`, the height of the spot: in the box, it pushes the part into the floor. Which height belongs to the spot?",
                    nl="Met `{call}` gaat je grijper open op `pz`, de hoogte waar het onderdeel werd opgepakt, en niet op `sz`, de hoogte van de plek: in de doos duwt de grijper het onderdeel in de bodem. Welke hoogte hoort bij de plek?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the last three waypoints: across to above the spot, down to the spot, and up again.",
                      "nl": "Vervang de `...` door de laatste drie waypoints: opzij naar de plek boven de doos, omlaag naar de plek, en weer omhoog."},
            "arguments": {"en": "The check calls `{call}`, with a part, a spot and a height, and the `def` line of your function has another number of names between its parentheses. Can you keep `(part, spot, safe)`?",
                          "nl": "De check roept `{call}` aan, met een onderdeel, een plek en een hoogte, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(part, spot, safe)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. After waypoint 3, does your gripper go across at the height `safe`, down to the spot, and up again?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat je grijper na waypoint 3 opzij op de hoogte `safe`, omlaag naar de plek, en weer omhoog?"},
            "almost": {"en": "Right for the setup of the lesson. But `{call}` gives {got}, and it should give {want}. Do your waypoints use the `spot` and `safe` the function gets?",
                       "nl": "Goed voor de opstelling van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruiken je waypoints de `spot` en `safe` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of waypoints. Does it still start with `return [`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst waypoints zijn. Begint je functie nog met `return [`?"},
            "correct": {"en": "Right: six waypoints, and the gripper moves across only at 22 cm, above the wall of 18 cm. Twice the same pattern: above, down, up.",
                        "nl": "Goed: zes waypoints, en de grijper gaat alleen op 22 cm opzij, boven de wand van 18 cm. Twee keer hetzelfde patroon: erboven, omlaag, omhoog."},
        },
    ),
    "hits": FunctionBox(
        name="hits",
        picture=hits_picture,
        function="hits",
        names={},
        start=_H_START,
        solution=_H,
        show=show_value,
        visible=HITS_CASES[:1],
        hidden=HITS_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-s", wrong=_H_NO_S,
                    en="`{call}` gives {got}, and it should give {want}: your `x` and `z` leave out `s`, so all 101 points lie at the end of the move, `b`. Which number goes from 0 to 1 along the move?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `x` en `z` laten `s` weg, en dan liggen alle 101 punten aan het eind van de beweging, bij `b`. Welk getal loopt van 0 tot 1 langs de beweging?"),
            Mistake("y", wrong=_H_Y,
                    en="`{call}` gives {got}, and it should give {want}: your `z` takes `a[1]` and `b[1]`, which are y, how far back the points are. The height is the third number of a point: which index is that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `z` neemt `a[1]` en `b[1]`, en dat is y, hoe ver naar achteren de punten liggen. De hoogte is het derde getal van een punt: welke index is dat?"),
            Mistake("plus-b", wrong=_H_PLUS_B,
                    en="`{call}` gives {got}, and it should give {want}: your points add `s` times `b` to `a`, so at `s = 1` they end at `a + b`, and not at `b`. What do you add to `a` to get from `a` to `b`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je punten tellen `s` keer `b` op bij `a`, en eindigen bij `s = 1` dan in `a + b`, en niet in `b`. Wat tel je bij `a` op om van `a` naar `b` te komen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...` with the x and the z of the point at `s` along the move from `a` to `b`.",
                      "nl": "Vervang de twee keer `...` door de x en de z van het punt bij `s` langs de beweging van `a` naar `b`."},
            "arguments": {"en": "The check calls `{call}`, with two points and a wall, and the `def` line of your function has another number of names between its parentheses. Can you keep `(a, b, wall)`?",
                          "nl": "De check roept `{call}` aan, met twee punten en een wand, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(a, b, wall)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `x` the start `a[0]` plus `s` times the way from `a[0]` to `b[0]`, and `z` the same with index 2?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `x` het begin `a[0]` plus `s` keer de afstand van `a[0]` naar `b[0]`, en `z` hetzelfde met index 2?"},
            "almost": {"en": "Right for the shortcut of the lesson. But `{call}` gives {got}, and it should give {want}. Do your `x` and `z` use the `a` and `b` the function gets?",
                       "nl": "Goed voor de kortere weg van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruiken je `x` en `z` de `a` en `b` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give `True` or `False`. Does it still end with `return False`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet `True` of `False` zijn. Eindigt je functie nog met `return False`?"},
            "correct": {"en": "Right: the shortcut from the part straight to above the spot is in the wall at s = 0.55, at a height of 13 cm. The move across at 22 cm stays clear.",
                        "nl": "Goed: de kortere weg van het onderdeel recht naar boven de plek zit bij s = 0,55 in de wand, op 13 cm hoogte. De beweging opzij op 22 cm blijft vrij."},
        },
    ),
    "cycle": FunctionBox(
        name="cycle",
        picture=cycle_picture,
        function="cycle_time",
        names={},
        start=_C_START,
        solution=_C,
        show=show_value,
        visible=CYCLE_CASES[:1],
        hidden=CYCLE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("from-start", wrong=_C_FROM_START,
                    en="`{call}` gives {got}, and it should give {want}: your `here` stays at the last waypoint, so every move is measured from there, and not from the waypoint before it. Where is the gripper after a move to `p`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `here` blijft bij het laatste waypoint, en dan wordt elke beweging vanaf daar gemeten, en niet vanaf het vorige waypoint. Waar staat de grijper na een beweging naar `p`?"),
            Mistake("times-speed", wrong=_C_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: your moves multiply the distance by the `speed`, so a faster robot takes longer. Time is distance divided by speed: what do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bewegingen vermenigvuldigen de afstand met `speed`, en dan doet een snellere robot er langer over. Tijd is afstand gedeeld door snelheid: waardoor deel je?"),
            Mistake("no-speed", wrong=_C_NO_SPEED,
                    en="`{call}` gives {got}, and it should give {want}: your moves add meters to `total`, and the gripper adds seconds. At 0.5 m/s, a move of 1 m takes 2 s: what turns a distance into a time?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bewegingen tellen meters op bij `total`, en de grijper telt seconden. Bij 0,5 m/s duurt een beweging van 1 m 2 s: wat maakt van een afstand een tijd?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the seconds of the move from `here` to `p`, and where the gripper is after it.",
                      "nl": "Vervang de twee keer `...`: de seconden van de beweging van `here` naar `p`, en waar de grijper daarna staat."},
            "arguments": {"en": "The check calls `{call}`, with a list of waypoints, a speed and the time of the gripper, and the `def` line of your function has another number of names between its parentheses. Can you keep `(points, speed, grip)`?",
                          "nl": "De check roept `{call}` aan, met een lijst waypoints, een snelheid en de tijd van de grijper, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(points, speed, grip)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each move add `np.linalg.norm(p - here)` divided by `speed`, with `here` moved on to `p` after it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke beweging `np.linalg.norm(p - here)` gedeeld door `speed` op, en schuift `here` daarna door naar `p`?"},
            "almost": {"en": "Right for the cycle of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function use the `points`, `speed` and `grip` it gets?",
                       "nl": "Goed voor de cyclus van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `points`, `speed` en `grip` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return total`?"},
            "correct": {"en": "Right: one cycle takes 4.9 s, 2.2 m at 0.5 m/s and 0.5 s for the gripper. That is about 735 parts an hour.",
                        "nl": "Goed: één cyclus duurt 4,9 s, 2,2 m bij 0,5 m/s en 0,5 s voor de grijper. Dat is ongeveer 735 onderdelen per uur."},
        },
    ),
}

CASES = [
    ("points", _P_START, "empty", None),
    ("points", _P, "correct", None),
    ("points", _P_NO_ABOVE, "wrong", "no-above"),
    ("points", _P_NO_LEAVE, "wrong", "no-leave"),
    ("points", _P_PART_XY, "wrong", "part-xy"),
    ("points", _P_PART_Z, "wrong", "part-z"),
    ("points", _p("(sx, sy, safe)", "...", "(sx, sy, safe)"), "wrong", "dots-left"),
    ("points", "def waypoints(part, spot, safe):\n"
               "    above_part = [part[0], part[1], safe]\n"
               "    above_spot = [spot[0], spot[1], safe]\n"
               "    return [above_part, list(part), above_part, above_spot, list(spot), above_spot]\n", "correct", None),
    ("points", "def waypoints(part, spot, safe):\n"
               "    return [(0.2, 0.1, 0.22), (0.2, 0.1, 0.02), (0.2, 0.1, 0.22),\n"
               "            (0.8, 0.55, 0.22), (0.8, 0.55, 0.07), (0.8, 0.55, 0.22)]\n", "almost", None),
    ("hits", _H_START, "empty", None),
    ("hits", _H, "correct", None),
    ("hits", _H_NO_S, "wrong", "no-s"),
    ("hits", _H_Y, "wrong", "y"),
    ("hits", _H_PLUS_B, "wrong", "plus-b"),
    ("hits", _h(z="..."), "wrong", "dots-left"),
    ("hits", _h("b[0] + s * (a[0] - b[0])", "(1 - s) * a[2] + s * b[2]"), "correct", None),
    ("hits", "def hits(a, b, wall):\n    return True\n", "almost", None),
    ("cycle", _C_START, "empty", None),
    ("cycle", _C, "correct", None),
    ("cycle", _C_FROM_START, "wrong", "from-start"),
    ("cycle", _C_TIMES, "wrong", "times-speed"),
    ("cycle", _C_NO_SPEED, "wrong", "no-speed"),
    ("cycle", _c(here="..."), "wrong", "dots-left"),
    ("cycle", "import math\n\n\ndef cycle_time(points, speed, grip):\n"
              "    total = 2 * grip\n"
              "    for i in range(len(points)):\n"
              "        total = total + math.dist(points[i - 1], points[i]) / speed\n"
              "    return total\n", "correct", None),
    ("cycle", "def cycle_time(points, speed, grip):\n    return 4.9\n", "almost", None),
]
