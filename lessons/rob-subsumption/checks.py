# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-subsumption: a round robot of 30 cm across in a room of 4 by 3 m with a box of 50 by 50 cm.
It has three distance sensors, left, ahead and right, each the smallest distance along 7 rays in a cone, up to 2 m.
Its control is three behaviors stacked in levels: wander (level 0) always drives straight ahead, follow_wall (level 1)
keeps a wall on the right, and avoid (level 2) turns left on the spot when something is close ahead. Each level reads
the sensors and proposes a pair of speeds (v, w) or None; subsume drives the proposal of the highest level that has
one. The learner writes avoid, subsume and follow_wall. The figures of the idea, the slider over the time of the run
and the pictures of the learner's work. Nothing here is random: every run gives the same."""
import contextlib
import html
import io
import math
import re
from dataclasses import dataclass
from functools import lru_cache

import numpy as np

from everything_ai import yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the room, the robot and its sensors -------------------------------------------------------------------------------

W, H = 4.0, 3.0               # the room is 4 m wide (x) and 3 m deep (y)
BOX = (2.2, 1.2, 2.7, 1.7)    # (x0, y0, x1, y1): a box of 50 by 50 cm
RADIUS = 0.15                 # the robot is round, 30 cm across, the size of a robot vacuum
DT = 0.1                      # the robot reads its sensors and picks its speeds ten times a second
STEPS = 600                   # a run lasts 60 s
START = (0.8, 0.8, 0.3)       # x, y and heading in radians
REACH = 2.0                   # a sensor sees up to 2 m
CONES = (("left", 90.0, 15.0), ("ahead", 0.0, 30.0), ("right", -90.0, 15.0))   # name, middle and half width in degrees
RAYS = 7                      # every cone is 7 rays, from one edge to the other

CRUISE = 0.3                  # wander: straight ahead at 0.3 m/s
NEAR, TURN = 0.4, 1.5         # avoid: closer than 0.4 m ahead, turn left on the spot at 1.5 rad/s
FAR, WIDE, CLOSE = 0.8, 0.45, 0.3   # follow_wall: a wall within 0.8 m on the right, kept between 0.3 and 0.45 m
SPEED, BEND = 0.25, 0.4       # along the wall at 0.25 m/s, steering at 0.4 rad/s


def _segments() -> list:
    """The walls of the room and the sides of the box, as pairs of end points."""
    out = [((0.0, 0.0), (W, 0.0)), ((W, 0.0), (W, H)), ((W, H), (0.0, H)), ((0.0, H), (0.0, 0.0))]
    x0, y0, x1, y1 = BOX
    return out + [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]


SEGMENTS = _segments()
_A = np.array([a for a, _ in SEGMENTS], float)
_E = np.array([[b[0] - a[0], b[1] - a[1]] for a, b in SEGMENTS], float)
_OFFSETS = np.radians([middle - half + 2 * half * i / (RAYS - 1) for _, middle, half in CONES for i in range(RAYS)])


def rays(pose) -> np.ndarray:
    """The distance along each of the 21 rays to the nearest wall or side of the box, up to REACH."""
    x, y, heading = pose
    a = heading + _OFFSETS
    dx, dy = np.cos(a)[:, None], np.sin(a)[:, None]
    den = dx * _E[:, 1] - dy * _E[:, 0]
    ok = np.abs(den) > 1e-12
    den = np.where(ok, den, 1.0)
    ax, ay = _A[:, 0] - x, _A[:, 1] - y
    t = (ax * _E[:, 1] - ay * _E[:, 0]) / den
    u = (ax * dy - ay * dx) / den
    hit = ok & (t >= 0) & (u >= 0) & (u <= 1)
    return np.minimum(np.where(hit, t, np.inf).min(axis=1), REACH)


def sense(pose) -> dict:
    """What the three sensors read: the smallest distance of the rays of each cone, rounded to centimeters."""
    d = rays(pose)
    return {name: round(float(d[i * RAYS:(i + 1) * RAYS].min()), 2) for i, (name, _, _) in enumerate(CONES)}


def _clearance(x: float, y: float, segments=(_A, _E)) -> float:
    """The distance from the point (x, y) to the nearest wall or side of the box."""
    a, e = segments
    p = np.array([x, y]) - a
    t = np.clip((p * e).sum(1) / (e * e).sum(1), 0, 1)
    return float(np.hypot(*(p - t[:, None] * e).T).min())


_BOX_SIDES = (_A[4:], _E[4:])


def clearance(x: float, y: float) -> float:
    return _clearance(x, y)


# --- the course's three levels and subsume ------------------------------------------------------------------------------

def wander(seen):
    return (CRUISE, 0.0)


def follow_wall(seen):
    right = seen["right"]
    if right > FAR:
        return None
    if right > WIDE:
        return (SPEED, -BEND)
    if right < CLOSE:
        return (SPEED, BEND)
    return (SPEED, 0.0)


def avoid(seen):
    if seen["ahead"] < NEAR:
        return (0.0, TURN)
    return None


def subsume(proposals):
    action = (0.0, 0.0)
    for proposal in proposals:
        if proposal is not None:
            action = proposal
    return action


@dataclass(frozen=True)
class Moment:
    """One tenth of a second of a run: the pose, what the sensors read, what each level proposed, the pair of speeds
    the robot drives, and the number of the level it comes from (-1: none, or the robot hit something)."""
    k: int
    pose: tuple
    seen: dict
    proposals: tuple
    action: tuple
    level: int


def _proposal(value):
    """A proposal as a pair of finite floats, or None; anything else stops the run."""
    if value is None:
        return None
    v, w = value
    v, w = float(v), float(w)
    if not (math.isfinite(v) and math.isfinite(w)):
        raise ValueError("not a pair of finite speeds")
    return (v, w)


def run(levels, numbers=None, subsume_=subsume, steps: int = STEPS) -> tuple:
    """A run of the robot from START with the levels, from the lowest to the highest; numbers gives the level number of
    each (0, 1, 2 by default). Ends after `steps` steps ("time") or when the robot's edge touches a wall or the box
    ("crash"), or when subsume_ gives None ("none"). Gives (moments, end)."""
    numbers = tuple(range(len(levels))) if numbers is None else tuple(numbers)
    pose = START
    out = []
    for k in range(steps + 1):
        seen = sense(pose)
        proposals = tuple(_proposal(f(dict(seen))) for f in levels)
        action = _proposal(subsume_(list(proposals)))
        if action is None:   # only a learner's subsume can give None: the robot has nothing to drive, and the run ends
            out.append(Moment(k, pose, seen, proposals, (0.0, 0.0), -1))
            return out, "none"
        level = max((numbers[i] for i, p in enumerate(proposals) if p is not None and p == action), default=-1)
        out.append(Moment(k, pose, seen, proposals, action, level))
        if k == steps:
            return out, "time"
        v, w = action
        x, y, heading = pose
        pose = (x + v * math.cos(heading) * DT, y + v * math.sin(heading) * DT, heading + w * DT)
        if clearance(pose[0], pose[1]) < RADIUS:
            out.append(Moment(k + 1, pose, sense(pose), (), (0.0, 0.0), -1))
            return out, "crash"
    return out, "time"


LEVELS_ALL = ((wander, follow_wall, avoid), (0, 1, 2))
LEVELS_AVOID = ((wander, avoid), (0, 2))
LEVELS_WANDER = ((wander,), (0,))
LEVELS_SWAPPED = ((wander, avoid, follow_wall), (0, 2, 1))


@lru_cache(maxsize=None)
def course_run(which: str = "all") -> tuple:
    """The course's runs: "all" three levels, "avoid" (levels 0 and 2), "wander" alone, and "swapped" (follow_wall on
    top of avoid)."""
    levels, numbers = {"all": LEVELS_ALL, "avoid": LEVELS_AVOID, "wander": LEVELS_WANDER,
                       "swapped": LEVELS_SWAPPED}[which]
    return run(levels, numbers)


def trail_length(moments) -> float:
    return float(sum(math.hypot(b.pose[0] - a.pose[0], b.pose[1] - a.pose[1]) for a, b in zip(moments, moments[1:])))


def share(moments, level: int) -> float:
    """The part of the run in which the robot drives the proposal of this level."""
    ms = moments[:-1]
    return sum(1 for m in ms if m.level == level) / max(len(ms), 1)


def turns(moments) -> int:
    """How many times avoid turned the robot away: the stretches of moments in which level 2 wins."""
    return sum(1 for a, b in zip([None] + list(moments), moments) if b.level == 2 and (a is None or a.level != 2))


def edge_gap(moments) -> float:
    """The smallest distance from the robot's edge to a wall or the box along the run."""
    return min(clearance(m.pose[0], m.pose[1]) for m in moments) - RADIUS


def hit_box(pose) -> bool:
    return _clearance(pose[0], pose[1], _BOX_SIDES) < RADIUS + 1e-9


def stop_step(moments) -> int | None:
    """The step from which the robot no longer moves until the end, or None when it moves until the end."""
    last = None
    for a, b in zip(moments, moments[1:]):
        if math.hypot(b.pose[0] - a.pose[0], b.pose[1] - a.pose[1]) > 1e-9:
            last = b.k
    if last is None:
        return 0
    return None if last >= moments[-1].k - 10 else last


# --- words and numbers for the text ------------------------------------------------------------------------------------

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


def length(x: float, lang: str) -> str:
    """The length of a trail in meters, with one decimal: 16.0, 14.0."""
    out = f"{float(x):.1f}"
    return out.replace(".", ",") if lang == "nl" else out


def seconds(k: int, lang: str) -> str:
    """The time of step k in seconds, with one decimal: 4.0, 12.9."""
    out = f"{k * DT:.1f}"
    return out.replace(".", ",") if lang == "nl" else out


def percent(x: float) -> str:
    return f"{round(100 * x)}%"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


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


ROOM = _View(0.0, 0.0, W, H, 70)    # the room of the slider and the pictures: 280 by 210 px
SMALL = _View(0.0, 0.0, W, H, 60)   # the three runs of the idea: 240 by 180 px
_HALO = "paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"
_ROLE = {0: "group-1", 1: "group-2", 2: "group-3"}   # the color of each level


def _room(v: _View) -> str:
    """The walls of the room as a thick outline and the box filled in."""
    x0, y0, x1, y1 = BOX
    return (f'<rect x="{v.x(0.0)}" y="{v.y(H)}" width="{v.width}" height="{v.height}" style="fill:none;'
            f'stroke:var(--ea-data);stroke-width:3"/>'
            f'<rect x="{v.x(x0)}" y="{v.y(y1)}" width="{round((x1 - x0) * v.scale, 1)}" '
            f'height="{round((y1 - y0) * v.scale, 1)}" style="fill:var(--ea-data)"/>')


def _poly(points, v: _View, role: str, width: float = 2.0, dashed: bool = False) -> str:
    pts = [(v.x(p[0]), v.y(p[1])) for p in points if math.isfinite(p[0]) and math.isfinite(p[1])]
    if len(pts) < 2:
        return ""
    dash = ";stroke-dasharray:4 3" if dashed else ""
    return (f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" style="fill:none;stroke:var(--ea-{role});'
            f'stroke-width:{width};stroke-linecap:round;stroke-linejoin:round{dash}"/>')


def _turn_dot(pose, v: _View) -> str:
    return f'<circle cx="{v.x(pose[0])}" cy="{v.y(pose[1])}" r="3.2" style="fill:var(--ea-group-3)"/>'


def _trail_by_level(moments, v: _View) -> str:
    """The trail in the color of the level that drives each stretch; a dot where avoid turns the robot on the spot."""
    out, dots = [], []
    i = 0
    while i < len(moments) - 1:
        level = moments[i].level
        j = i
        while j < len(moments) - 1 and moments[j].level == level:
            j += 1
        if level == 2:
            dots.append(_turn_dot(moments[i].pose, v))
        else:
            out.append(_poly([m.pose for m in moments[i:j + 1]], v, _ROLE.get(level, "ink-3"), 2.2))
        i = j
    return "".join(out + dots)


def _robot(pose, v: _View, role: str = "ink-2") -> str:
    """The robot from above: a disc of its radius with a line in the direction it faces; purple when it hit something."""
    x, y, heading = pose
    cx, cy, r = v.x(x), v.y(y), round(RADIUS * v.scale, 1)
    fill = "var(--ea-loss-wash)" if role == "loss" else "var(--ea-page)"
    hx, hy = v.x(x + RADIUS * math.cos(heading)), v.y(y + RADIUS * math.sin(heading))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{fill};fill-opacity:0.7;stroke:var(--ea-{role});'
            f'stroke-width:2"/><line x1="{cx}" y1="{cy}" x2="{hx}" y2="{hy}" style="stroke:var(--ea-{role});'
            f'stroke-width:2;stroke-linecap:round"/>')


def _cones(pose, seen: dict, v: _View) -> str:
    """The three cones of the sensors, each as far as its sensor reads."""
    x, y, heading = pose
    out = []
    for name, middle, half in CONES:
        d = seen[name]
        a0, a1 = heading + math.radians(middle - half), heading + math.radians(middle + half)
        pts = [(v.x(x), v.y(y))] + [(v.x(x + d * math.cos(a0 + (a1 - a0) * i / 12)),
                                     v.y(y + d * math.sin(a0 + (a1 - a0) * i / 12))) for i in range(13)]
        out.append(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" style="fill:var(--ea-ink-3);'
                   f'fill-opacity:0.16;stroke:var(--ea-ink-3);stroke-width:0.8;stroke-opacity:0.7"/>')
    return "".join(out)


def _ticks(v: _View, lang: str) -> str:
    """The meters along the bottom and the left side."""
    out = []
    for m in range(int(v.x0), int(v.x1) + 1):
        out.append(f'<text x="{v.x(m)}" y="{round(v.top + v.height + 15, 1)}" style="font-size:11px;fill:var(--ea-ink-3);'
                   f'text-anchor:middle">{num(m, lang)}</text>')
    for m in range(int(v.y0), int(v.y1) + 1):
        out.append(f'<text x="{v.left - 6}" y="{v.y(m) + 4}" style="font-size:11px;fill:var(--ea-ink-3);'
                   f'text-anchor:end">{num(m, lang)}</text>')
    return "".join(out)


LEGEND = {"en": ("wander", "follow the wall", "avoid"), "nl": ("rondrijden", "muur volgen", "ontwijken")}


def _legend(v: _View, lang: str, levels=(0, 1, 2)) -> str:
    """Which color is which level, in a row under the room."""
    y = round(v.top + v.height + 36, 1)
    x = 8.0
    out = []
    for level in levels:
        label = LEGEND[lang][level]
        if level == 2:
            out.append(f'<circle cx="{x + 8}" cy="{y - 4}" r="3.2" style="fill:var(--ea-group-3)"/>')
        else:
            out.append(f'<line x1="{x}" y1="{y - 4}" x2="{x + 16}" y2="{y - 4}" style="stroke:var(--ea-{_ROLE[level]});'
                       f'stroke-width:2.4;stroke-linecap:round"/>')
        out.append(f'<text x="{x + 21}" y="{y}" style="font-size:11px;fill:var(--ea-ink-2)">{html.escape(label)}</text>')
        x += 21 + 5.8 * len(label) + 14
    return "".join(out)


def view_svg(v: _View, title: str, alt: str, lang: str, layers: str, legend: str = "") -> str:
    """The room from above in a figure of its own: the floor with its meters, the title, the layers, and the legend."""
    w_ = round(v.left + v.width + 8)
    h_ = round(v.top + v.height + (46 if legend else 24))
    head = (f'<text x="{v.left}" y="16" style="font-size:13.5px;font-weight:600;fill:var(--ea-ink)">{html.escape(title)}'
            f'</text>' if title else "")
    floor = (f'<rect x="{v.left}" y="{v.top}" width="{v.width}" height="{v.height}" style="fill:none;'
             f'stroke:var(--ea-line);stroke-width:1"/>')
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{w_}px)"><svg viewBox="0 0 {w_} {h_}" aria-hidden="true" style="width:100%;height:auto;'
            f'font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{head}{floor}{_ticks(v, lang)}'
            f'{_room(v)}{layers}{legend}</svg></figure>')


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"stack": "Three levels, one robot", "sensors": "sensors", "wheels": "wheels",
           "levels": (("0 wander", "drive straight ahead"), ("1 follow the wall", "keep a wall on the right"),
                      ("2 avoid", "ahead < 0.4 m: turn left")),
           "rule": "The highest level that proposes something wins.",
           "alt_stack": "A diagram. On the left, the sensors; in the middle, three levels stacked: level 0 wander at "
                        "the bottom, drive straight ahead; level 1 follow the wall, keep a wall on the right; level 2 "
                        "avoid at the top, turn left when something is closer than 0.4 m ahead. Each level reads the "
                        "sensors and sends its proposal to the right, where the highest level that proposes something "
                        "wins and drives the wheels.",
           "wander": "Level 0 alone", "avoid": "Levels 0 and 2", "all": "All three levels",
           "alt_wander": "The room from above with the box. From the start, the trail of wander runs straight to the "
                         "box and ends after {t} s at the purple disc: the robot hit the box.",
           "alt_avoid": "The room from above. With avoid on top of wander, the trail runs in straight lines from wall to "
                        "wall; each blue dot is a turn on the spot, {n} in all. After 60 s, along {m} m, the robot has "
                        "touched nothing.",
           "alt_all": "The room from above. With all three levels, the trail runs to the box, along its left side, up "
                      "to the wall at the top, and then along the walls of the room, almost once around, in the green "
                      "of follow the wall. After 60 s, along {m} m, the robot has touched nothing."},
    "nl": {"stack": "Drie niveaus, één robot", "sensors": "sensoren", "wheels": "wielen",
           "levels": (("0 rondrijden", "rijd rechtdoor"), ("1 de muur volgen", "houd een muur rechts"),
                      ("2 ontwijken", "voor < 0,4 m: draai links")),
           "rule": "Het hoogste niveau met een voorstel wint.",
           "alt_stack": "Een schema. Links de sensoren; in het midden drie niveaus op elkaar: onderaan niveau 0, "
                        "rondrijden, rijd rechtdoor; niveau 1, de muur volgen, houd een muur rechts; bovenaan niveau 2, "
                        "ontwijken, draai links als er iets dichter dan 0,4 m voor de robot is. Elk niveau leest de "
                        "sensoren en stuurt het voorstel naar rechts, waar het hoogste niveau met een voorstel wint en "
                        "de wielen aanstuurt.",
           "wander": "Alleen niveau 0", "avoid": "Niveau 0 en 2", "all": "Alle drie de niveaus",
           "alt_wander": "De kamer van boven met de doos. Vanaf de start loopt het spoor van rondrijden recht naar de "
                         "doos en eindigt na {t} s bij de paarse schijf: de robot is tegen de doos gebotst.",
           "alt_avoid": "De kamer van boven. Met ontwijken boven rondrijden loopt het spoor in rechte lijnen van muur "
                        "naar muur; elke blauwe stip is een draai op de plek, {n} in totaal. Na 60 s en {m} m heeft de "
                        "robot niets geraakt.",
           "alt_all": "De kamer van boven. Met alle drie de niveaus loopt het spoor naar de doos, langs de linkerkant "
                      "van de doos, omhoog naar de muur bovenaan, en dan langs de muren van de kamer, bijna één keer rond, "
                      "in het groen van de muur volgen. Na 60 s en {m} m heeft de robot niets geraakt."},
}


def stack_html(lang: str) -> str:
    """The diagram of the three levels: sensors on the left, the levels stacked in the middle, the highest proposal
    driving the wheels on the right."""
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    w_, h_ = 328, 206
    bx, bw, bh, gap, top = 84.0, 160.0, 40.0, 12.0, 30.0
    ys = {2: top, 1: top + bh + gap, 0: top + 2 * (bh + gap)}
    mid = top + 1.5 * bh + gap
    bar = 262.0
    out = [f'<text x="4" y="16" style="font-size:13.5px;font-weight:600;fill:var(--ea-ink)">{html.escape(t["stack"])}'
           f'</text>',
           f'<rect x="4" y="{mid - 17}" width="58" height="34" rx="4" style="fill:var(--ea-inset);stroke:var(--ea-line)"/>'
           f'<text x="33" y="{mid + 4}" style="font-size:11.5px;fill:var(--ea-ink);text-anchor:middle">'
           f'{html.escape(t["sensors"])}</text>',
           f'<rect x="280" y="{mid - 17}" width="46" height="34" rx="4" style="fill:var(--ea-inset);stroke:var(--ea-line)"/>'
           f'<text x="303" y="{mid + 4}" style="font-size:11.5px;fill:var(--ea-ink);text-anchor:middle">'
           f'{html.escape(t["wheels"])}</text>',
           f'<line x1="{bar}" y1="{ys[2] + bh / 2}" x2="{bar}" y2="{ys[0] + bh / 2}" style="stroke:var(--ea-ink-3);'
           f'stroke-width:2.4;stroke-linecap:round"/>',
           f'<line x1="{bar}" y1="{mid}" x2="276" y2="{mid}" style="stroke:var(--ea-ink-3);stroke-width:1.6"/>'
           f'<polygon points="280,{mid} 274,{mid - 4} 274,{mid + 4}" style="fill:var(--ea-ink-3)"/>']
    for level in (2, 1, 0):
        y = ys[level]
        name, rule = t["levels"][level]
        role = _ROLE[level]
        out.append(f'<line x1="62" y1="{mid}" x2="{bx}" y2="{y + bh / 2}" style="stroke:var(--ea-ink-3);stroke-width:1.2"/>'
                   f'<line x1="{bx + bw}" y1="{y + bh / 2}" x2="{bar}" y2="{y + bh / 2}" style="stroke:var(--ea-{role});'
                   f'stroke-width:{2.6 if level == 2 else 1.6}"/>'
                   f'<rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="4" style="fill:var(--ea-page);'
                   f'stroke:var(--ea-{role});stroke-width:1.8"/>'
                   f'<rect x="{bx}" y="{y}" width="6" height="{bh}" rx="2" style="fill:var(--ea-{role})"/>'
                   f'<text x="{bx + 14}" y="{y + 16}" style="font-size:12px;font-weight:600;fill:var(--ea-ink)">'
                   f'{html.escape(name)}</text>'
                   f'<text x="{bx + 14}" y="{y + 32}" style="font-size:11px;fill:var(--ea-ink-2)">{html.escape(rule)}'
                   f'</text>')
    out.append(f'<text x="4" y="{h_ - 8}" style="font-size:11.5px;fill:var(--ea-ink-2)">{html.escape(t["rule"])}'
               f'</text>')
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(t["alt_stack"])}" style="margin:0.25rem 0 '
            f'0.5rem;max-width:min(100%,{w_}px)"><svg viewBox="0 0 {w_} {h_}" aria-hidden="true" style="width:100%;'
            f'height:auto;font-family:var(--ea-font-ui)">{"".join(out)}</svg></figure>')


def _end_robot(moments, end: str, v: _View) -> str:
    return _robot(moments[-1].pose, v, "loss" if end == "crash" else "ink-2")


def idea_html(lang: str) -> str:
    """The figures of the idea: the diagram of the levels, and the runs of level 0 alone, of levels 0 and 2, and of all
    three."""
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    out = [stack_html(lang)]
    ms, end = course_run("wander")
    out.append(view_svg(SMALL, t["wander"], t["alt_wander"].format(t=seconds(ms[-1].k, lang)), lang,
                        _trail_by_level(ms, SMALL) + _end_robot(ms, end, SMALL), _legend(SMALL, lang, (0,))))
    ms, end = course_run("avoid")
    out.append(view_svg(SMALL, t["avoid"], t["alt_avoid"].format(n=turns(ms), m=length(trail_length(ms), lang)), lang,
                        _trail_by_level(ms, SMALL) + _end_robot(ms, end, SMALL), _legend(SMALL, lang, (0, 2))))
    ms, end = course_run("all")
    out.append(view_svg(SMALL, t["all"], t["alt_all"].format(m=length(trail_length(ms), lang)), lang,
                        _trail_by_level(ms, SMALL) + _end_robot(ms, end, SMALL), _legend(SMALL, lang)))
    return "".join(out)


# --- the slider over the time of the run -------------------------------------------------------------------------------

TIMES = tuple(round(k * DT, 1) for k in range(0, STEPS + 1, 5))   # every half second, from 0 to 60 s

EXPLORE_TEXT = {
    "en": {"title": "At {t} s",
           "alt": "The room from above, {t} s after the start: the trail so far in the color of the level that drove "
                  "it, the robot, and the cones of its three sensors, each as far as it reads.",
           "head": "**{t} s**: the sensors read left {l} m, ahead {a} m, right {r} m.",
           "avoid": "{head} Something is closer than 0.4 m ahead: level 2, avoid, turns the robot left on the spot, "
                    "and overrides the two levels below it.",
           "follow": "{head} Nothing is closer than 0.4 m ahead, so avoid has nothing to say. On the right, something "
                     "is within 0.8 m: level 1, follow the wall, {how}, and overrides wander.",
           "wander": "{head} Nothing is closer than 0.4 m ahead, and nothing is within 0.8 m on the right: avoid and "
                     "follow the wall have nothing to say, and level 0, wander, drives straight ahead.",
           "toward": "steers right, toward it", "away": "steers left, away from it",
           "along": "drives straight on beside it"},
    "nl": {"title": "Op {t} s",
           "alt": "De kamer van boven, {t} s na de start: het spoor tot nu toe in de kleur van het niveau dat de robot "
                  "reed, de robot, en de kegels van de drie sensoren, elk zo ver als de sensor meet.",
           "head": "**{t} s**: de sensoren meten links {l} m, voor {a} m, rechts {r} m.",
           "avoid": "{head} Er is iets dichter dan 0,4 m voor de robot: niveau 2, ontwijken, draait de robot op de "
                    "plek naar links, en gaat boven de twee niveaus eronder.",
           "follow": "{head} Er is niets dichter dan 0,4 m voor de robot, en ontwijken heeft niets te zeggen. Rechts is "
                     "iets binnen 0,8 m: niveau 1, de muur volgen, {how}, en gaat boven rondrijden.",
           "wander": "{head} Er is niets dichter dan 0,4 m voor de robot, en rechts is niets binnen 0,8 m: ontwijken "
                     "en de muur volgen hebben niets te zeggen, en niveau 0, rondrijden, rijdt rechtdoor.",
           "toward": "stuurt naar rechts, ernaartoe", "away": "stuurt naar links, ervandaan",
           "along": "rijdt er rechtdoor langs"},
}


def _step_of(v) -> int:
    """The slider's value in seconds as the nearest step of the slider."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return 0
    if not math.isfinite(v):
        return 0
    k = round(v / DT / 5) * 5
    return int(min(max(k, 0), STEPS))


def said(k: int, lang: str) -> str:
    """The sentence under the slider at step k."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    m = course_run("all")[0][k]
    s = m.seen
    head = t["head"].format(t=seconds(k, lang), l=meters(s["left"], lang), a=meters(s["ahead"], lang),
                            r=meters(s["right"], lang))
    if m.level == 2:
        return t["avoid"].format(head=head)
    if m.level == 1:
        w = m.action[1]
        how = t["toward"] if w < 0 else t["away"] if w > 0 else t["along"]
        return t["follow"].format(head=head, how=how)
    return t["wander"].format(head=head)


def time_frame(v, lang: str) -> tuple:
    """For the slider: the run with all three levels at v seconds, and the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    k = _step_of(v)
    ms = course_run("all")[0]
    m = ms[k]
    layers = _trail_by_level(ms[:k + 1], ROOM) + _cones(m.pose, m.seen, ROOM) + _robot(m.pose, ROOM, _ROLE[m.level])
    secs = seconds(k, lang)
    return (view_svg(ROOM, t["title"].format(t=secs), t["alt"].format(t=secs), lang, layers, _legend(ROOM, lang)),
            said(k, lang))


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
RUN_SECONDS = 10      # what the learner's function gets for a whole run of 60 s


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


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "avoid": {
            "title": "Your avoid above wander",
            "head": "The robot for 60 s with two levels: the course's `wander`, and your `avoid` on top. Your trail in "
                    "blue; dashed, the course's trail where yours differs.",
            "same": "Right: with your `avoid`, the robot turns away {n} times and touches nothing in 60 s, along {m} m.",
            "differs": "Your robot touches nothing in 60 s, along {m} m, and turns away {n} times. The course's turns "
                       "away {want} times."},
        "subsume": {
            "title": "Your subsume with the three levels",
            "head": "The robot for 60 s with the course's three levels and your `subsume`. Your trail in blue; dashed, "
                    "the course's trail where yours differs.",
            "same": "Right: with your `subsume`, the robot drives almost once around the room along the walls, and "
                    "touches nothing in 60 s, along {m} m.",
            "differs": "Your robot touches nothing in 60 s, along {m} m, but its trail differs from the course's."},
        "follow_wall": {
            "title": "Your follow_wall between wander and avoid",
            "head": "The robot for 60 s with the course's `wander` and `avoid`, and your `follow_wall` between them. "
                    "Your trail in blue; dashed, the course's trail where yours differs.",
            "same": "Right: with your `follow_wall`, level 1 drives {p} of the time, and the robot's edge stays at "
                    "least {gap} m from the walls and the box, in 60 s along {m} m.",
            "differs": "Your robot touches nothing in 60 s, along {m} m, but its trail differs from the course's."},
        "crash_box": "Your robot hits the box after {t} s: the purple disc.",
        "crash_wall": "Your robot hits a wall after {t} s: the purple disc.",
        "stopped": "Your robot stops after {t} s and stays put.",
        "still": "Your robot does not move from the start.",
        "gave_none": "At {t} s, your `subsume` gives `None`: the robot has no pair of speeds to drive, and the run "
                     "stops there.",
        "none": "Your `{name}` stops with an error, takes too long or gives something other than `None` or a pair of "
                "speeds: there is nothing to draw yet.",
    },
    "nl": {
        "avoid": {
            "title": "Je avoid boven wander",
            "head": "De robot 60 s lang met twee niveaus: `wander` van de course, en jouw `avoid` erboven. Je spoor in "
                    "blauw; gestreept het spoor van de course als jouw spoor verschilt.",
            "same": "Goed: met jouw `avoid` draait de robot {n} keer weg en raakt in 60 s niets, over {m} m.",
            "differs": "Je robot raakt in 60 s niets, over {m} m, en draait {n} keer weg. De robot van de course draait "
                       "{want} keer weg."},
        "subsume": {
            "title": "Je subsume met de drie niveaus",
            "head": "De robot 60 s lang met de drie niveaus van de course en jouw `subsume`. Je spoor in blauw; "
                    "gestreept het spoor van de course als jouw spoor verschilt.",
            "same": "Goed: met jouw `subsume` rijdt de robot bijna één keer de kamer rond langs de muren, en raakt in "
                    "60 s niets, over {m} m.",
            "differs": "Je robot raakt in 60 s niets, over {m} m, en rijdt anders dan de robot van de course."},
        "follow_wall": {
            "title": "Je follow_wall tussen wander en avoid",
            "head": "De robot 60 s lang met `wander` en `avoid` van de course, en jouw `follow_wall` ertussen. Je spoor "
                    "in blauw; gestreept het spoor van de course als jouw spoor verschilt.",
            "same": "Goed: met jouw `follow_wall` rijdt niveau 1 {p} van de tijd, en blijft de rand van de robot "
                    "minstens {gap} m van de muren en de doos, in 60 s over {m} m.",
            "differs": "Je robot raakt in 60 s niets, over {m} m, en rijdt anders dan de robot van de course."},
        "crash_box": "Je robot botst na {t} s tegen de doos: de paarse schijf.",
        "crash_wall": "Je robot botst na {t} s tegen een muur: de paarse schijf.",
        "stopped": "Je robot stopt na {t} s en blijft staan.",
        "still": "Je robot komt niet van de start af.",
        "gave_none": "Op {t} s geeft je `subsume` `None`: de robot heeft dan geen paar snelheden om te rijden, en de "
                     "rit stopt daar.",
        "none": "Je `{name}` stopt met een fout, duurt te lang of geeft iets anders dan `None` of een paar "
                "snelheden: er valt nog niets te tekenen.",
    },
}


def _same_trail(mine, theirs) -> bool:
    return len(mine) == len(theirs) and all(
        math.hypot(p.pose[0] - q.pose[0], p.pose[1] - q.pose[1]) < 1e-6 for p, q in zip(mine, theirs))


def _picture(shown, name: str, make, which: str, say_same) -> str:
    """A run with the learner's function: their trail in blue, the course's dashed where it differs, and a sentence."""
    lang = _lang(shown.lang)
    a = PICTURE_TEXT[lang]
    w = a[name]
    fn = _fn(shown)
    got = None if fn is None else _call(lambda: make(fn))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(a["none"].format(name=name)), alt=w["title"])
    moments, end = got
    course, _ = course_run(which)
    same = end == "time" and _same_trail(moments, course)
    layers = "" if same else _poly([m.pose for m in course], ROOM, "ink-3", 1.6, dashed=True)
    layers += _poly([m.pose for m in moments], ROOM, "pred", 2.0) + _end_robot(moments, end, ROOM)
    body = view_svg(ROOM, "", w["title"], lang, layers)
    k = stop_step(moments)
    if end == "none":
        say = a["gave_none"].format(t=seconds(moments[-1].k, lang))
    elif end == "crash":
        say = (a["crash_box"] if hit_box(moments[-1].pose) else a["crash_wall"]).format(t=seconds(moments[-1].k, lang))
    elif k == 0:
        say = a["still"]
    elif k is not None:
        say = a["stopped"].format(t=seconds(k, lang))
    elif same:
        say = say_same(w, moments, lang)
    else:
        say = w["differs"].format(m=length(trail_length(moments), lang), n=turns(moments),
                                  want=turns(course))
    return yours.figure(w["title"], _note(w["head"]) + body + _note(say), alt=w["title"])


def avoid_picture(shown) -> str:
    return _picture(shown, "avoid", lambda fn: run((wander, fn), (0, 2)), "avoid",
                    lambda w, ms, lang: w["same"].format(n=turns(ms), m=length(trail_length(ms), lang)))


def subsume_picture(shown) -> str:
    return _picture(shown, "subsume", lambda fn: run((wander, follow_wall, avoid), (0, 1, 2), subsume_=fn), "all",
                    lambda w, ms, lang: w["same"].format(m=length(trail_length(ms), lang)))


def follow_picture(shown) -> str:
    return _picture(shown, "follow_wall", lambda fn: run((wander, fn, avoid), (0, 1, 2)), "all",
                    lambda w, ms, lang: w["same"].format(p=percent(share(ms, 1)), gap=meters(edge_gap(ms), lang),
                                                         m=length(trail_length(ms), lang)))


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "order" is the choice question at the end.
REQUIRED = ["avoid", "subsume", "follow_wall", "order"]


def _short(v) -> str:
    out = repr(v)
    return out if len(out) <= 60 else out[:60] + "…"


def _g(x: float) -> str:
    """A number as code shows it, rounded to 3 decimals: 1.5, 0.25, 0."""
    out = f"{round(float(x), 3) + 0.0:g}"
    return "0" if out == "-0" else out


def show_proposal(v) -> dict:
    """A proposal in words, for the check's messages: the pair as code shows it, or None."""
    if v is None:
        return {"en": "`None`", "nl": "`None`"}
    try:
        a, b = v
        out = f"`({_g(a)}, {_g(b)})`"
        return {"en": out, "nl": out}
    except Exception:   # noqa: BLE001
        return {"en": f"`{_short(v)}`, not a pair of speeds", "nl": f"`{_short(v)}`, geen paar snelheden"}


def _as_pair(v):
    """A pair written as a list counts as the same pair as a tuple."""
    return tuple(v) if isinstance(v, list) and len(v) == 2 else v


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: avoid, with something close ahead first, then readings with nothing close ahead, close on one side, and
# just below and above NEAR
AVOID_CASES = [
    ({"left": 1.5, "ahead": 0.35, "right": 0.6},),
    ({"left": 0.9, "ahead": 1.2, "right": 0.4},),
    ({"left": 0.2, "ahead": 2.0, "right": 0.3},),
    ({"left": 2.0, "ahead": 0.1, "right": 2.0},),
    ({"left": 0.3, "ahead": 0.39, "right": 0.25},),
    ({"left": 1.0, "ahead": 0.41, "right": 0.1},),
]
_AVOID_START = ("NEAR = 0.4   # closer than this ahead in meters: turn away\n"
                "TURN = 1.5   # how fast to turn in rad/s\n\n\n"
                "def avoid(seen):\n"
                "    if ...:\n"
                "        return ...\n"
                "    return None\n")


def _av(test: str = 'seen["ahead"] < NEAR', pair: str = "(0.0, TURN)") -> str:
    return _AVOID_START.replace("if ...:", f"if {test}:").replace("return ...", f"return {pair}")


_AV = _av()
_AV_REVERSED = _av(test='seen["ahead"] > NEAR')
_AV_SWAPPED = _av(pair="(TURN, 0.0)")
_AV_RIGHT = _av(pair="(0.0, -TURN)")
_AV_LEFT_SENSOR = _av(test='seen["left"] < NEAR')
_AV_RIGHT_SENSOR = _av(test='seen["right"] < NEAR')
_AV_NEAR = _av(pair="(0.0, NEAR)")

# exercise 2: subsume, with all three levels proposing something first, then lists where a level has nothing to say,
# where none has, one level, no levels, and four levels
SUBSUME_CASES = [
    ([(0.3, 0.0), (0.25, -0.4), (0.0, 1.5)],),
    ([(0.3, 0.0), None, None],),
    ([(0.3, 0.0), (0.25, 0.4), None],),
    ([(0.3, 0.0), None, (0.0, 1.5)],),
    ([None, None, None],),
    ([(0.3, 0.0)],),
    ([],),
    ([(0.3, 0.0), (0.25, 0.0), None, (0.1, -0.5)],),
    ([None, (0.25, -0.4), None],),
]
_SUBSUME_START = ("def subsume(proposals):\n"
                  "    action = (0.0, 0.0)\n"
                  "    for proposal in proposals:\n"
                  "        if ...:\n"
                  "            action = ...\n"
                  "    return action\n")


def _su(test: str = "proposal is not None", value: str = "proposal") -> str:
    return _SUBSUME_START.replace("if ...:", f"if {test}:").replace("action = ...", f"action = {value}")


_SU = _su()
_SU_REVERSED = _su(test="proposal is None")
_SU_ALWAYS = _su(test="proposals")
_SU_LOWEST = _su(test="proposal is not None and action == (0.0, 0.0)")
_SU_SUM = _su(value="(action[0] + proposal[0], action[1] + proposal[1])")

# exercise 3: follow_wall, a wall a little too far on the right first, then no wall, too close, just right, and the
# edges of the bands
FOLLOW_CASES = [
    ({"left": 2.0, "ahead": 1.1, "right": 0.6},),
    ({"left": 1.0, "ahead": 1.5, "right": 1.5},),
    ({"left": 2.0, "ahead": 0.8, "right": 0.2},),
    ({"left": 0.7, "ahead": 2.0, "right": 0.35},),
    ({"left": 2.0, "ahead": 2.0, "right": 0.8},),
    ({"left": 2.0, "ahead": 0.5, "right": 0.45},),
    ({"left": 1.2, "ahead": 0.3, "right": 0.05},),
    ({"left": 0.1, "ahead": 0.1, "right": 0.81},),
]
_FOLLOW_START = ("FAR = 0.8     # no wall within this on the right: nothing to say\n"
                 "WIDE = 0.45   # further than this from the wall: steer toward it\n"
                 "CLOSE = 0.3   # closer than this: steer away from it\n"
                 "SPEED = 0.25  # along the wall in m/s\n"
                 "BEND = 0.4    # how fast to steer in rad/s\n\n\n"
                 "def follow_wall(seen):\n"
                 "    right = seen[\"right\"]\n"
                 "    if right > FAR:\n"
                 "        return ...\n"
                 "    if right > WIDE:\n"
                 "        return (SPEED, ...)\n"
                 "    if right < CLOSE:\n"
                 "        return (SPEED, ...)\n"
                 "    return (SPEED, 0.0)\n")


def _fw(far: str = "None", toward: str = "-BEND", away: str = "BEND") -> str:
    out = _FOLLOW_START.replace("        return ...\n", f"        return {far}\n", 1)
    out = out.replace("return (SPEED, ...)", f"return (SPEED, {toward})", 1)
    return out.replace("return (SPEED, ...)", f"return (SPEED, {away})", 1)


_FW = _fw()
_FW_STAND = _fw(far="(0.0, 0.0)")
_FW_STRAIGHT = _fw(far="(SPEED, 0.0)")
_FW_SWAPPED = _fw(toward="BEND", away="-BEND")
_FW_BOTH_TOWARD = _fw(away="-BEND")
_FW_BOTH_AWAY = _fw(toward="BEND")


EXERCISES = {
    "avoid": FunctionBox(
        name="avoid",
        picture=avoid_picture,
        function="avoid",
        names={},
        start=_AVOID_START,
        solution=_AV,
        show=show_proposal,
        collect=_as_pair,
        visible=AVOID_CASES[:1],
        hidden=AVOID_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("reversed", wrong=_AV_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}. Your `avoid` turns away when the way ahead is further than `NEAR`, and has nothing to say when something is close. Which way should the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `avoid` draait weg als de weg voor de robot verder is dan `NEAR`, en heeft niets te zeggen als er iets dichtbij is. Welke kant op moet de vergelijking?"),
            Mistake("swapped", wrong=_AV_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}. A pair is (v, ω): the speed forward first, then the turn rate. `(TURN, 0.0)` drives straight on at 1.5 m/s, toward what is ahead.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Een paar is (v, ω): eerst de snelheid vooruit, dan de draaisnelheid. `(TURN, 0.0)` rijdt met 1,5 m/s rechtdoor, op het obstakel af."),
            Mistake("turn-right", wrong=_AV_RIGHT,
                    en="`{call}` gives {got}, and it should give {want}. A negative turn rate turns the robot right. The wall the robot follows is on its right: turning right turns it toward that wall. `avoid` turns left, with a positive `TURN`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Een negatieve draaisnelheid draait de robot naar rechts. De robot volgt een muur aan de rechterkant: naar rechts draaien draait de robot naar de muur toe. `avoid` draait naar links, met een positieve `TURN`."),
            Mistake("left-sensor", wrong=_AV_LEFT_SENSOR,
                    en="`{call}` gives {got}, and it should give {want}. Your test reads `seen[\"left\"]`, the sensor on the left. `avoid` looks at what is ahead: `seen[\"ahead\"]`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je test leest `seen[\"left\"]`, de sensor links. `avoid` kijkt naar wat er voor de robot is: `seen[\"ahead\"]`."),
            Mistake("right-sensor", wrong=_AV_RIGHT_SENSOR,
                    en="`{call}` gives {got}, and it should give {want}. Your test reads `seen[\"right\"]`, the sensor on the right. `avoid` looks at what is ahead: `seen[\"ahead\"]`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je test leest `seen[\"right\"]`, de sensor rechts. `avoid` kijkt naar wat er voor de robot is: `seen[\"ahead\"]`."),
            Mistake("near", wrong=_AV_NEAR,
                    en="`{call}` gives {got}, and it should give {want}. `NEAR` is a distance in meters, for the test. The turn rate is `TURN`, in rad/s.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. `NEAR` is een afstand in meters, voor de test. De draaisnelheid is `TURN`, in rad/s."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test that something is closer than `NEAR` ahead, and the pair (v, ω) that turns the robot left on the spot.",
                      "nl": "Vervang de twee keer `...`: de test of er iets dichter dan `NEAR` voor de robot is, en het paar (v, ω) dat de robot op de plek naar links draait."},
            "arguments": {"en": "The check calls `{call}`, with one dict of readings, and the `def` line of your function has another number of names between its parentheses. Can you keep `(seen)`?",
                          "nl": "De check roept `{call}` aan, met één dict met metingen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(seen)` houden?"},
            "no_return": {"en": "With `{call}`, your `avoid` gives `None`, as if the way ahead were free. Here something is closer than `NEAR` ahead: is your test true for this reading?",
                          "nl": "Met `{call}` geeft je `avoid` `None`, alsof de weg voor de robot vrij is. Hier is iets dichter dan `NEAR` voor de robot: klopt je test voor deze meting?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test compare `seen[\"ahead\"]` with `NEAR`, and is the pair (v, ω) a speed of 0 and a turn rate of `TURN`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je test `seen[\"ahead\"]` met `NEAR`, en is het paar (v, ω) een snelheid van 0 en een draaisnelheid van `TURN`?"},
            "almost": {"en": "Right for `avoid({{\"left\": 1.5, \"ahead\": 0.35, \"right\": 0.6}})`. But `{call}` gives {got}, and it should give {want}. Does your function use the `seen` it gets?",
                       "nl": "Goed voor `avoid({{\"left\": 1.5, \"ahead\": 0.35, \"right\": 0.6}})`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `seen` uit de aanroep?"},
            "correct": {"en": "Right: 0.35 m ahead is closer than 0.4 m, so `avoid` proposes to turn left on the spot at 1.5 rad/s. With 1.2 m ahead, it has nothing to say.",
                        "nl": "Goed: 0,35 m voor de robot is dichter dan 0,4 m, en `avoid` stelt voor om op de plek naar links te draaien met 1,5 rad/s. Met 1,2 m voor de robot heeft `avoid` niets te zeggen."},
        },
    ),
    "subsume": FunctionBox(
        name="subsume",
        picture=subsume_picture,
        function="subsume",
        names={},
        start=_SUBSUME_START,
        solution=_SU,
        show=show_proposal,
        collect=_as_pair,
        visible=SUBSUME_CASES[:1],
        hidden=SUBSUME_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("reversed", wrong=_SU_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}. Your test keeps a proposal when it is `None`, and passes over the levels that do propose something. Which proposals should become the `action`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je test houdt een voorstel als het `None` is, en slaat elk niveau met een echt voorstel over. Welke voorstellen moeten de `action` worden?"),
            Mistake("always", wrong=_SU_ALWAYS,
                    en="`{call}` gives {got}, and it should give {want}. Your test looks at `proposals`, the whole list, and is true for every level: the highest level always wins, even when it has nothing to say. Test the one `proposal` of this round of the loop.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je test kijkt naar `proposals`, de hele lijst, en is waar voor elk niveau: het hoogste niveau wint dan altijd, ook als het niets te zeggen heeft. Test het ene `proposal` van deze ronde van de loop."),
            Mistake("lowest", wrong=_SU_LOWEST,
                    en="`{call}` gives {got}, and it should give {want}. Your `subsume` keeps the proposal of the lowest level and never lets a higher one replace it. In the subsumption architecture, a higher level overrides the levels below it.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je `subsume` houdt het voorstel van het laagste niveau, en laat een hoger niveau het nooit vervangen. In de subsumption architecture gaat een hoger niveau boven de niveaus eronder."),
            Mistake("sum", wrong=_SU_SUM,
                    en="`{call}` gives {got}, and it should give {want}. You add the proposals up: the robot then drives forward while avoid wants it to turn on the spot. In the subsumption architecture, the proposal of a higher level replaces the ones below it.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Je telt de voorstellen op: de robot rijdt dan vooruit terwijl ontwijken op de plek wil draaien. In de subsumption architecture vervangt het voorstel van een hoger niveau de voorstellen eronder."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test that a `proposal` is not `None`, and what `action` becomes then.",
                      "nl": "Vervang de twee keer `...`: de test of een `proposal` niet `None` is, en wat `action` dan wordt."},
            "arguments": {"en": "The check calls `{call}`, with one list of proposals, and the `def` line of your function has another number of names between its parentheses. Can you keep `(proposals)`?",
                          "nl": "De check roept `{call}` aan, met één lijst met voorstellen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(proposals)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your loop make every `proposal` that is not `None` the new `action`, so the last one, of the highest level, stays?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Maakt je loop elk `proposal` dat niet `None` is de nieuwe `action`, zodat het laatste, van het hoogste niveau, blijft?"},
            "almost": {"en": "Right for `subsume([(0.3, 0.0), (0.25, -0.4), (0.0, 1.5)])`. But `{call}` gives {got}, and it should give {want}. Does your function use the `proposals` it gets?",
                       "nl": "Goed voor `subsume([(0.3, 0.0), (0.25, -0.4), (0.0, 1.5)])`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `proposals` uit de aanroep?"},
            "correct": {"en": "Right: all three levels propose something, and the highest, avoid, wins: `(0.0, 1.5)`. With `[(0.3, 0.0), None, None]`, only wander has something to say, and the robot drives straight ahead.",
                        "nl": "Goed: alle drie de niveaus stellen iets voor, en het hoogste, ontwijken, wint: `(0.0, 1.5)`. Met `[(0.3, 0.0), None, None]` heeft alleen rondrijden iets te zeggen, en rijdt de robot rechtdoor."},
        },
    ),
    "follow_wall": FunctionBox(
        name="follow_wall",
        picture=follow_picture,
        function="follow_wall",
        names={},
        start=_FOLLOW_START,
        solution=_FW,
        show=show_proposal,
        collect=_as_pair,
        visible=FOLLOW_CASES[:1],
        hidden=FOLLOW_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("stand", wrong=_FW_STAND,
                    en="`{call}` gives {got}, and it should give {want}. Far from every wall, your `follow_wall` proposes `(0.0, 0.0)`: standing still is a proposal too, and it overrides wander. In open space, the robot stops. With nothing to say, a level gives `None`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Ver van elke muur stelt je `follow_wall` `(0.0, 0.0)` voor: stilstaan is ook een voorstel, en gaat boven rondrijden. In open ruimte stopt de robot. Met niets te zeggen geeft een niveau `None`."),
            Mistake("straight", wrong=_FW_STRAIGHT,
                    en="`{call}` gives {got}, and it should give {want}. Far from every wall, your `follow_wall` proposes to drive straight on: a proposal, so wander below it never gets its turn. With nothing to say, a level gives `None`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Ver van elke muur stelt je `follow_wall` voor om rechtdoor te rijden: een voorstel, en rondrijden eronder komt nooit aan de beurt. Met niets te zeggen geeft een niveau `None`."),
            Mistake("swapped", wrong=_FW_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}. A positive turn rate turns the robot left, away from a wall on the right. Your robot turns away when it is too far from the wall, and toward it when it is too close.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Een positieve draaisnelheid draait de robot naar links, van een muur rechts af. Je robot draait weg als de muur te ver is, en naar de muur toe als de muur te dichtbij is."),
            Mistake("both-toward", wrong=_FW_BOTH_TOWARD,
                    en="`{call}` gives {got}, and it should give {want}. Closer than `CLOSE`, your robot steers right, toward the wall, and gets closer still. Steer left, away from it: a positive turn rate.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Dichter dan `CLOSE` stuurt je robot naar rechts, naar de muur toe, en komt nog dichterbij. Stuur naar links, van de muur af: een positieve draaisnelheid."),
            Mistake("both-away", wrong=_FW_BOTH_AWAY,
                    en="`{call}` gives {got}, and it should give {want}. Further than `WIDE`, your robot steers left, away from the wall, and loses it. Steer right, toward it: a negative turn rate.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. Verder dan `WIDE` stuurt je robot naar links, van de muur af, en raakt de muur kwijt. Stuur naar rechts, naar de muur toe: een negatieve draaisnelheid."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: what the level gives with no wall within `FAR`, and the turn rates toward the wall and away from it.",
                      "nl": "Vervang de drie keer `...`: wat het niveau geeft zonder muur binnen `FAR`, en de draaisnelheden naar de muur toe en van de muur af."},
            "arguments": {"en": "The check calls `{call}`, with one dict of readings, and the `def` line of your function has another number of names between its parentheses. Can you keep `(seen)`?",
                          "nl": "De check roept `{call}` aan, met één dict met metingen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(seen)` houden?"},
            "no_return": {"en": "With `{call}`, your `follow_wall` gives `None`, as if no wall were near. Here a wall is within `FAR` on the right: which `return` does Python get to?",
                          "nl": "Met `{call}` geeft je `follow_wall` `None`, alsof er geen muur in de buurt is. Hier is een muur binnen `FAR` rechts: bij welke `return` komt Python?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Far from every wall, does the level give `None`? Toward a wall on the right is a negative turn rate, `-BEND`, and away from it a positive one, `BEND`.",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft het niveau `None` ver van elke muur? Naar een muur rechts toe is een negatieve draaisnelheid, `-BEND`, en van de muur af een positieve, `BEND`."},
            "almost": {"en": "Right for `follow_wall({{\"left\": 2.0, \"ahead\": 1.1, \"right\": 0.6}})`. But `{call}` gives {got}, and it should give {want}. Does your function use the `seen` it gets?",
                       "nl": "Goed voor `follow_wall({{\"left\": 2.0, \"ahead\": 1.1, \"right\": 0.6}})`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `seen` uit de aanroep?"},
            "correct": {"en": "Right: 0.6 m from the wall is further than 0.45 m, so the robot steers right, toward it, at 0.25 m/s. Far from every wall, `None` lets wander drive.",
                        "nl": "Goed: 0,6 m van de muur is verder dan 0,45 m, en de robot stuurt met 0,25 m/s naar rechts, naar de muur toe. Ver van elke muur laat `None` rondrijden aan het stuur."},
        },
    ),
}

CASES = [
    ("avoid", _AVOID_START, "empty", None),
    ("avoid", _AV, "correct", None),
    ("avoid", _AV_REVERSED, "wrong", "reversed"),
    ("avoid", _AV_SWAPPED, "wrong", "swapped"),
    ("avoid", _AV_RIGHT, "wrong", "turn-right"),
    ("avoid", _AV_LEFT_SENSOR, "wrong", "left-sensor"),
    ("avoid", _AV_RIGHT_SENSOR, "wrong", "right-sensor"),
    ("avoid", _AV_NEAR, "wrong", "near"),
    ("avoid", _av(pair="..."), "wrong", "dots-left"),
    ("avoid", _av(test='seen["ahead"] <= NEAR', pair="(0, TURN)"), "correct", None),
    ("avoid", _av(test='NEAR > seen["ahead"]', pair="[0.0, TURN]"), "correct", None),
    ("subsume", _SUBSUME_START, "empty", None),
    ("subsume", _SU, "correct", None),
    ("subsume", _SU_REVERSED, "wrong", "reversed"),
    ("subsume", _SU_ALWAYS, "wrong", "always"),
    ("subsume", _SU_LOWEST, "wrong", "lowest"),
    ("subsume", _SU_SUM, "wrong", "sum"),
    ("subsume", _su(value="..."), "wrong", "dots-left"),
    ("subsume", _su(test="proposal"), "correct", None),
    ("subsume", _su(test="proposal != None"), "correct", None),
    ("follow_wall", _FOLLOW_START, "empty", None),
    ("follow_wall", _FW, "correct", None),
    ("follow_wall", _FW_STAND, "wrong", "stand"),
    ("follow_wall", _FW_STRAIGHT, "wrong", "straight"),
    ("follow_wall", _FW_SWAPPED, "wrong", "swapped"),
    ("follow_wall", _FW_BOTH_TOWARD, "wrong", "both-toward"),
    ("follow_wall", _FW_BOTH_AWAY, "wrong", "both-away"),
    ("follow_wall", _fw(away="..."), "wrong", "dots-left"),
    ("follow_wall", _fw(toward="-1 * BEND", away="+BEND"), "correct", None),
]
