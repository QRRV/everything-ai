# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson math-coordinates-rotation: a small house of five corners, one corner at the origin of a
coordinate frame, which the lesson moves, scales and turns; and a robot vacuum at (2, 1) in a room, facing 30 degrees
counterclockwise from the x-axis, which sees two points in its own frame. rotation, turn_and_move and frame_matrix,
the functions the learner writes, the pictures of what they do to the house and to the two points, the figures of the
idea and the slider over the angle. Nothing here is random."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the shapes and the course's functions -----------------------------------------------------------------------------


def _fixed(a) -> np.ndarray:
    a = np.array(a, dtype=float)
    a.flags.writeable = False
    return a


HOUSE = _fixed([[0, 0], [2, 0], [2, 1.5], [1, 2.5], [0, 1.5]])   # one corner per row: x, then y
MOVE = _fixed([3, 1])                    # the translation vector of the idea and the worked example
SCALE = _fixed([[1.5, 0], [0, 0.5]])     # x times 1.5, y times 0.5
QUARTER = _fixed([[0, -1], [1, 0]])      # a quarter turn counterclockwise: (1, 0) goes to (0, 1), (0, 1) to (-1, 0)
ROBOT = (2.0, 1.0, math.pi / 6)          # the robot vacuum: where it stands in the room, in m, and the angle it faces
SEES = _fixed([[2, 0], [1, 1]])          # a and b in the robot's own frame: 2 m ahead; 1 m ahead and 1 m to its left


def rotation(theta):
    """The 2 by 2 matrix that turns a point by theta radians, counterclockwise."""
    c = np.cos(theta)
    s = np.sin(theta)
    return np.array([[c, -s], [s, c]])


def turn_and_move(points, theta, t):
    """Every row of points turned by theta around the origin, then moved by t."""
    return points @ rotation(theta).T + t


def frame_matrix(x, y, theta):
    """The 3 by 3 matrix that turns by theta and then moves by (x, y): the frame of something at (x, y), turned by
    theta, in homogeneous coordinates."""
    c = np.cos(theta)
    s = np.sin(theta)
    return np.array([[c, -s, x], [s, c, y], [0.0, 0.0, 1.0]])


def to_room(matrix, points) -> np.ndarray:
    """Points of a frame, one per row, with a 1 added and multiplied by the matrix of that frame: all three numbers of
    each, in the frame around it."""
    points = np.asarray(points, dtype=float)
    return np.hstack([points, np.ones((len(points), 1))]) @ np.asarray(matrix, dtype=float).T


ROOM = to_room(frame_matrix(*ROBOT), SEES)[:, :2]   # a and b in the room: (3.73, 2.00) and (2.37, 2.37)
TURNED = HOUSE @ QUARTER.T                           # the house after a quarter turn


def example_values() -> dict:
    """What the worked example prints, as numbers."""
    theta = 30 * np.pi / 180
    T = np.array([[0.0, -1.0, 3.0], [1.0, 0.0, 1.0], [0.0, 0.0, 1.0]])
    return {"moved": HOUSE + MOVE, "scaled": HOUSE @ SCALE, "turned": TURNED,
            "angle": [round(theta, 3), round(np.cos(theta), 3), round(np.sin(theta), 3)],
            "lengths": np.linalg.norm(HOUSE, axis=1), "lengths_turned": np.linalg.norm(TURNED, axis=1),
            "homogeneous": T @ np.array([2.0, 0.0, 1.0])}


# --- words and drawing -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def number(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text: a decimal comma in Dutch, and a real minus sign."""
    out = f"{x + 0.0:.{digits}f}".replace("-", "−")
    out = out[1:] if out.startswith("−") and set(out[1:]) <= set("0.") else out   # no "−0.00"
    return out.replace(".", ",") if lang == "nl" else out


def pair(x: float, y: float, lang: str, digits: int = 2) -> str:
    """A point for the text: (3.73, 2.00), and in Dutch (3,73; 2,00), where a comma is already a decimal comma."""
    sep = "; " if lang == "nl" and digits > 0 else ", "
    return f"({number(x, lang, digits)}{sep}{number(y, lang, digits)})"


def code_number(x: float) -> str:
    """A number as code shows it, with two decimals and never -0.00."""
    out = f"{x + 0.0:.2f}"
    return "0.00" if out == "-0.00" else out


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _height(x: tuple, y: tuple, width: int) -> int:
    """The height of a panel `width` wide on which one unit along x is as long as one unit along y, so a turned shape
    keeps its shape: 72 px of the width and 80 px of the height go to the axes and the title."""
    return round((width - 72) * (y[1] - y[0]) / (x[1] - x[0])) + 80


def _plane(x: tuple, y: tuple, title: str = "", xticks=None, yticks=None, xlabel: str = "", ylabel: str = "") -> chart.Panel:
    """A panel of the plane with the two axes through the origin as thin lines."""
    p = chart.Panel(x, y, title=title, xticks=xticks, yticks=yticks, xlabel=xlabel, ylabel=ylabel)
    if x[0] < 0 < x[1]:
        p.line([0, 0], list(y), "axis", 1.0)
    if y[0] < 0 < y[1]:
        p.line(list(x), [0, 0], "axis", 1.0)
    return p


def _shape(p: chart.Panel, pts, role: str, width: float = 2.2, dashed: bool = False, dots: bool = True) -> None:
    """A closed shape through the rows of pts."""
    pts = np.asarray(pts, dtype=float)
    p.line(list(pts[:, 0]) + [pts[0, 0]], list(pts[:, 1]) + [pts[0, 1]], role, width, dashed)
    if dots:
        p.points(pts[:, 0], pts[:, 1], role, r=3.2)


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"titles": ["Move by t = (3, 1)", "Scale by 1.5 and 0.5", "Turn by 90 degrees"],
           "alt": "Three charts of the same small house with five corners, dashed where it starts, with one corner at the "
                  "origin. Left: the house moved 3 to the right and 1 up. Middle: the house 1.5 times as wide and half "
                  "as high. Right: the house turned a quarter turn counterclockwise around the origin, so that it "
                  "stands to the left of the y-axis."},
    "nl": {"titles": ["Verschuiven met t = (3, 1)", "Schalen met 1,5 en 0,5", "Draaien over 90 graden"],
           "alt": "Drie grafieken van hetzelfde huisje met vijf hoekpunten, gestreept waar het begint, met één hoekpunt "
                  "in de oorsprong. Links: het huisje 3 naar rechts en 1 omhoog verschoven. Midden: het huisje 1,5 keer "
                  "zo breed en half zo hoog. Rechts: het huisje een kwartslag tegen de klok in gedraaid om de "
                  "oorsprong, links van de y-as."},
}

_IDEA_X, _IDEA_Y = (-3.0, 5.5), (-0.5, 4.0)


def moves_html(lang: str) -> str:
    """The house moved, scaled and turned, each beside where it starts."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    panels = []
    for title, pts in zip(w["titles"], (HOUSE + MOVE, HOUSE @ SCALE, TURNED)):
        p = _plane(_IDEA_X, _IDEA_Y, title, xticks=[-2, 0, 2, 4], yticks=[0, 2, 4])
        _shape(p, HOUSE, "ink-3", 1.6, dashed=True, dots=False)
        _shape(p, pts, "ink")
        panels.append(p)
    return _svg(panels, w["alt"], lang, height=_height(_IDEA_X, _IDEA_Y, 330))


ROBOT_TEXT = {
    "en": {"title": "A robot vacuum in a room", "forward": "forward", "left": "left", "x": "x (m)", "y": "y (m)",
           "alt": "A room seen from above, with x and y in meters. A robot vacuum stands at (2, 1) and faces 30 degrees "
                  "counterclockwise from the x-axis; two short arrows show its own axes, forward and left. It sees "
                  "point a 2 m straight ahead, which is (3.73, 2.00) in the room, and point b 1 m ahead and 1 m to its "
                  "left, which is (2.37, 2.37) in the room."},
    "nl": {"title": "Een robotstofzuiger in een kamer", "forward": "vooruit", "left": "links", "x": "x (m)",
           "y": "y (m)",
           "alt": "Een kamer van bovenaf, met x en y in meter. Een robotstofzuiger staat op (2, 1), met de voorkant 30 "
                  "graden tegen de klok in vanaf de x-as; twee korte pijlen tonen het eigen assenstelsel van de robot, "
                  "vooruit en links. De robot ziet punt a 2 m recht vooruit, op (3,73; 2,00) in de kamer, en punt b 1 m "
                  "vooruit en 1 m naar links, op (2,37; 2,37) in de kamer."},
}

_ROOM_X, _ROOM_Y = (-0.4, 4.6), (-0.4, 3.1)


def _room(lang: str, title: str) -> chart.Panel:
    """The room, with the robot vacuum as a ring and its own two axes as short arrows."""
    w = ROBOT_TEXT[lang]
    x, y, theta = ROBOT
    c, s = math.cos(theta), math.sin(theta)
    p = chart.Panel(_ROOM_X, _ROOM_Y, title=title, xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2, 3], xlabel=w["x"],
                    ylabel=w["y"])
    p.points([x], [y], "ink", r=10, hollow=True)
    p.arrow(x, y, x + 0.8 * c, y + 0.8 * s, "ink-2", 2.0)
    p.arrow(x, y, x - 0.8 * s, y + 0.8 * c, "ink-2", 2.0)
    p.text(x + 0.8 * c + 0.45, y + 0.8 * s - 0.4, w["forward"], "ink-2")
    p.text(x - 0.95 * s - 0.35, y + 0.95 * c - 0.05, w["left"], "ink-2")
    return p


def robot_html(lang: str) -> str:
    """The room, the robot and the two points it sees, at their place in the room."""
    lang = _lang(lang)
    w = ROBOT_TEXT[lang]
    p = _room(lang, w["title"])
    x, y, _ = ROBOT
    for (a, b), name, dx, dy in zip(ROOM, ("a", "b"), (0.22, -0.2), (0.2, 0.22)):
        p.line([x, a], [y, b], "ink-3", 1.4, dashed=True)
        p.text(a + dx, b + dy, name, "ink")
    p.points(ROOM[:, 0], ROOM[:, 1], "data", r=5)
    return _svg([p], w["alt"], lang, height=_height(_ROOM_X, _ROOM_Y, 330))


# --- the slider over the angle -----------------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"circle": "The circle of radius 1", "house": "The house, turned by θ", "cos": "cos θ", "sin": "sin θ",
           "alt": "Left: the circle of radius 1, with an arrow from the origin at {deg} degrees to the point (cos θ, sin θ). "
                  "Right: the house turned by {deg} degrees around the origin, dashed where it starts.",
           "said": "**{deg} degrees** is {deg} · π / 180 = {rad} radians. cos θ = {c} and sin θ = {s}, the point on the "
                   "circle, so `R = [[{cc}, {ms}], [{ss}, {cc}]]`. The corner (2, 0) of the house goes to {pt}: twice "
                   "the first column of `R`."},
    "nl": {"circle": "De cirkel met straal 1", "house": "Het huisje, gedraaid over θ", "cos": "cos θ", "sin": "sin θ",
           "alt": "Links: de cirkel met straal 1, met een pijl vanuit de oorsprong onder {deg} graden naar het punt "
                  "(cos θ, sin θ). Rechts: het huisje gedraaid over {deg} graden om de oorsprong, gestreept waar het "
                  "begint.",
           "said": "**{deg} graden** is {deg} · π / 180 = {rad} radialen. cos θ = {c} en sin θ = {s}, het punt op de "
                   "cirkel, en `R = [[{cc}, {ms}], [{ss}, {cc}]]`. Het hoekpunt (2, 0) van het huisje komt op {pt}: "
                   "twee keer de eerste kolom van `R`."},
}

_CIRCLE = (-1.6, 1.6)
_TURN = (-3.2, 3.2)


def turn_frame(deg, lang: str) -> tuple:
    """For the slider: the circle with the point at the angle, the house turned by it, and the sentence under them."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    try:
        deg = float(deg)
    except (TypeError, ValueError):
        deg = 0.0
    deg = deg if math.isfinite(deg) else 0.0
    theta = deg * math.pi / 180
    c, s = math.cos(theta), math.sin(theta)
    left = _plane(_CIRCLE, _CIRCLE, w["circle"], xticks=[-1, 0, 1], yticks=[-1, 0, 1])
    t = np.linspace(0, 2 * math.pi, 121)
    left.line(np.cos(t), np.sin(t), "ink-3", 1.2, dashed=True)
    if abs(c) > 0.05:
        left.line([0, c], [0, 0], "ink-2", 3.0)
    if abs(c) >= 0.3:   # the word on the other side of the x-axis than the arrow, clear of the small arc
        left.text(math.copysign(max(abs(c) / 2, 0.5), c), -0.24 if s >= 0 else 0.24, w["cos"], "ink-2")
    if abs(s) > 0.05:
        left.line([c, c], [0, s], "ink-2", 2.0, dashed=True)
    if abs(s) >= 0.3:
        left.text(c + (0.45 if c >= 0 else -0.45), s / 2, w["sin"], "ink-2")
    if theta % (2 * math.pi) > 0.05:
        arc = np.linspace(0, theta % (2 * math.pi), 40)
        left.line(0.18 * np.cos(arc), 0.18 * np.sin(arc), "ink-2", 1.4)
    left.arrow(0, 0, c, s, "ink", 2.2)
    right = _plane(_TURN, _TURN, w["house"], xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-3, -2, -1, 0, 1, 2, 3])
    turned = HOUSE @ rotation(theta).T
    _shape(right, HOUSE, "ink-3", 1.6, dashed=True, dots=False)
    _shape(right, turned, "ink")
    right.points([turned[1, 0]], [turned[1, 1]], "ink", r=6, hollow=True)   # the corner (2, 0)
    deg_text = f"{deg:g}"
    said = w["said"].format(deg=deg_text, rad=number(theta, lang, 3), c=number(c, lang), s=number(s, lang),
                            cc=code_number(c), ms=code_number(-s), ss=code_number(s),
                            pt=pair(2 * c, 2 * s, lang))
    svg = chart.figure([left, right], alt=w["alt"].format(deg=deg_text), width=300, height=_height(_CIRCLE, _CIRCLE, 300))
    return svg, said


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


def _numbers(v, shape: tuple):
    """v as a float array of this shape with only finite numbers, or None; True and False are not numbers here."""
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        a = np.array(v, dtype=float)
    except Exception:   # noqa: BLE001
        return None
    if a.shape != shape or not np.isfinite(a).all():
        return None
    return a


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "rotation": {
            "title": "Your rotation, on the house",
            "alt": "The house in gray where it starts, the house turned by the matrix your function gives for a quarter turn, and dashed where a quarter turn counterclockwise puts it.",
            "head": "Gray: the house. Blue: the house turned by your `rotation(np.pi / 2)`. Dashed: where a quarter turn counterclockwise puts it.",
            "same": "Your matrix turns the house a quarter turn counterclockwise around the origin, and every corner keeps its distance to the origin.",
            "other": "Your matrix does not put the house where a quarter turn counterclockwise puts it.",
            "stretch": "It also moves the corner (2, 1.5) from {a} to {b} away from the origin: a rotation keeps every distance to the origin.",
            "none": "Your `rotation` stops with an error, takes too long or gives something other than a 2 by 2 matrix of numbers: there is nothing to draw yet."},
        "turn-and-move": {
            "title": "Your turn and move, on the house",
            "alt": "The house in gray where it starts, what your function makes of it, and dashed where a quarter turn and then a move by (3, 1) put it.",
            "head": "Gray: `HOUSE`. Blue: what your `turn_and_move` makes of it, with a quarter turn and `t` = (3, 1). Dashed: a quarter turn, then a move by (3, 1).",
            "same": "Right: the house turned a quarter turn around the origin, then moved 3 to the right and 1 up.",
            "other": "Your house does not land where a quarter turn and then a move by (3, 1) put it.",
            "none": "Your `turn_and_move` stops with an error, takes too long or gives something other than 5 rows of 2 numbers: there is nothing to draw yet."},
        "frame-matrix": {
            "title": "Your matrix, on what the robot sees",
            "alt": "The room from above with the robot vacuum at (2, 1), facing 30 degrees. Gray rings: where the points a and b are in the room. Blue dots: where your matrix puts them.",
            "head": "The robot vacuum at (2, 1), facing 30 degrees, sees a at (2, 0) and b at (1, 1) in its own frame. Blue: where your `frame_matrix(2.0, 1.0, np.pi / 6)` puts them in the room. Gray rings: where they are.",
            "same": "Your matrix puts a at {a} and b at {b} in the room: right, 2 m straight ahead of the robot, and 1 m ahead and 1 m to its left.",
            "place": "Your matrix puts a at {a} and b at {b}, the right places in the room.",
            "other": "Your matrix puts a at {a} and b at {b}; in the room, they are at (3.73, 2.00) and (2.37, 2.37).",
            "third": "The third number of each point comes out as {w}, and it should stay 1, so that a next matrix can move the point again.",
            "none": "Your `frame_matrix` stops with an error, takes too long or gives something other than a 3 by 3 matrix of numbers: there is nothing to draw yet."},
    },
    "nl": {
        "rotation": {
            "title": "Je rotatie, op het huisje",
            "alt": "Het huisje in grijs waar het begint, het huisje gedraaid met de matrix van je functie voor een kwartslag, en gestreept waar een kwartslag tegen de klok in het neerzet.",
            "head": "Grijs: het huisje. Blauw: het huisje gedraaid met je `rotation(np.pi / 2)`. Gestreept: waar een kwartslag tegen de klok in het neerzet.",
            "same": "Je matrix draait het huisje een kwartslag tegen de klok in om de oorsprong, en elk hoekpunt houdt dezelfde afstand tot de oorsprong.",
            "other": "Je matrix zet het huisje niet neer waar een kwartslag tegen de klok in het neerzet.",
            "stretch": "Ook verandert de afstand van het hoekpunt (2; 1,5) tot de oorsprong van {a} in {b}: een rotatie laat elke afstand tot de oorsprong gelijk.",
            "none": "Je `rotation` stopt met een fout, duurt te lang of geeft iets anders dan een matrix van 2 bij 2 getallen: er valt nog niets te tekenen."},
        "turn-and-move": {
            "title": "Je draaiing en verschuiving, op het huisje",
            "alt": "Het huisje in grijs waar het begint, wat je functie ervan maakt, en gestreept waar een kwartslag en dan een verschuiving met (3, 1) het neerzetten.",
            "head": "Grijs: `HOUSE`. Blauw: wat je `turn_and_move` ervan maakt, met een kwartslag en `t` = (3, 1). Gestreept: een kwartslag, dan een verschuiving met (3, 1).",
            "same": "Goed: het huisje draait een kwartslag om de oorsprong en schuift dan 3 naar rechts en 1 omhoog.",
            "other": "Je huisje komt niet uit waar een kwartslag en dan een verschuiving met (3, 1) het neerzetten.",
            "none": "Je `turn_and_move` stopt met een fout, duurt te lang of geeft iets anders dan 5 rijen van 2 getallen: er valt nog niets te tekenen."},
        "frame-matrix": {
            "title": "Je matrix, op wat de robot ziet",
            "alt": "De kamer van bovenaf met de robotstofzuiger op (2, 1), met de voorkant op 30 graden. Grijze ringen: waar de punten a en b in de kamer liggen. Blauwe stippen: waar je matrix de punten neerzet.",
            "head": "De robotstofzuiger staat op (2, 1), met de voorkant op 30 graden, en ziet a op (2, 0) en b op (1, 1) in het eigen assenstelsel. Blauw: waar je `frame_matrix(2.0, 1.0, np.pi / 6)` de punten in de kamer neerzet. Grijze ringen: waar de punten echt liggen.",
            "same": "Je matrix zet a op {a} en b op {b} in de kamer: goed, 2 m recht voor de robot, en 1 m vooruit en 1 m naar links.",
            "place": "Je matrix zet a op {a} en b op {b}, de goede plekken in de kamer.",
            "other": "Je matrix zet a op {a} en b op {b}; in de kamer liggen de punten op (3,73; 2,00) en (2,37; 2,37).",
            "third": "Het derde getal van elk punt wordt {w}, en het hoort 1 te blijven, zodat een volgende matrix het punt opnieuw kan verschuiven.",
            "none": "Je `frame_matrix` stopt met een fout, duurt te lang of geeft iets anders dan een matrix van 3 bij 3 getallen: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])


def _fit(groups, width: int = 330) -> tuple:
    """Ranges around these shapes and the origin, one unit as long along x as along y, and the height that gives;
    the part of the chart that holds the shapes is between 150 and 270 px high."""
    pts = np.concatenate([np.asarray(g, dtype=float).reshape(-1, 2) for g in groups] + [np.zeros((1, 2))])
    x0, y0 = pts.min(axis=0)
    x1, y1 = pts.max(axis=0)
    pad = 0.12 * max(x1 - x0, y1 - y0, 1.0)
    x0, x1, y0, y1 = x0 - pad, x1 + pad, y0 - pad, y1 + pad
    inner = width - 72
    unit = inner / (x1 - x0)
    high = (y1 - y0) * unit
    if high > 270:            # too high: wider along x
        unit = 270 / (y1 - y0)
        extra = inner / unit - (x1 - x0)
        x0, x1 = x0 - extra / 2, x1 + extra / 2
    elif high < 150:          # too flat: higher along y
        extra = 150 / unit - (y1 - y0)
        y0, y1 = y0 - extra / 2, y1 + extra / 2
    return (x0, x1), (y0, y1), _height((x0, x1), (y0, y1), width)


def _house_picture(w: dict, lang: str, got, right) -> str:
    """The house in gray, the learner's shape in blue and the right one dashed, on one chart."""
    near = [g for g in (got,) if np.abs(g).max() <= 20]   # a shape far away would shrink the rest to a dot
    x, y, h = _fit([HOUSE, right] + near)
    p = _plane(x, y)
    _shape(p, HOUSE, "data", 1.6)
    _shape(p, got, "pred")
    _shape(p, right, "ink-3", 2.0, dashed=True, dots=False)
    return _svg([p], w["alt"], lang, height=h)


def rotation_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["rotation"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    got = _call(lambda: _numbers(fn(math.pi / 2), (2, 2)))
    if not isinstance(got, np.ndarray):
        return _none(w, head)
    want = rotation(math.pi / 2)
    mine, right = HOUSE @ got.T, HOUSE @ want.T
    say = w["same" if np.allclose(got, want, atol=1e-6) else "other"]
    far = float(np.linalg.norm(mine[2]))
    if abs(far - 2.5) > 1e-3:
        say += " " + w["stretch"].format(a=number(2.5, lang), b=number(far, lang))
    return yours.figure(w["title"], head + _house_picture(w, lang, mine, right) + _note(say), alt=w["title"])


def turn_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["turn-and-move"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    got = _call(lambda: _numbers(fn(np.array(HOUSE), math.pi / 2, np.array(MOVE)), (5, 2)))
    if not isinstance(got, np.ndarray):
        return _none(w, head)
    right = turn_and_move(HOUSE, math.pi / 2, MOVE)
    say = w["same" if np.allclose(got, right, atol=1e-6) else "other"]
    return yours.figure(w["title"], head + _house_picture(w, lang, got, right) + _note(say), alt=w["title"])


def frame_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["frame-matrix"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    got = _call(lambda: _numbers(fn(*ROBOT), (3, 3)))
    if not isinstance(got, np.ndarray):
        return _none(w, head)
    seen_ = to_room(got, SEES)
    where, third = seen_[:, :2], seen_[:, 2]
    p = _room(lang, "")
    p.points(ROOM[:, 0], ROOM[:, 1], "ink-3", r=8, hollow=True)
    p.points(where[:, 0], where[:, 1], "pred", r=4.5)
    for (a, b), name in zip(where, ("a", "b")):
        p.text(a + 0.25, b + 0.22, name, "pred")
    ones = np.allclose(third, 1, atol=1e-6)
    key = ("same" if ones else "place") if np.allclose(where, ROOM, atol=1e-6) else "other"
    say = w[key].format(a=pair(*where[0], lang), b=pair(*where[1], lang))
    if not ones:
        shown = number(third[0], lang) if math.isclose(third[0], third[1], abs_tol=1e-6) else (
            f"{number(third[0], lang)} {'en' if lang == 'nl' else 'and'} {number(third[1], lang)}")
        say += " " + w["third"].format(w=shown)
    body = head + _svg([p], w["alt"], lang, height=_height(_ROOM_X, _ROOM_Y, 330)) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "chain" is the choice question at the end.
REQUIRED = ["rotation", "turn-and-move", "frame-matrix", "chain"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        v = self.value
        return np.array(v) if isinstance(v, np.ndarray) else v


def _plain_number(v: float) -> str:
    return repr(float(v))


def _arr(rows) -> _Val:
    """A small float array as the lessons write it: np.array([[1.0, 0.0]])."""
    a = np.array(rows, dtype=float)
    if a.ndim == 1:
        shown = "[" + ", ".join(_plain_number(v) for v in a) + "]"
    else:
        shown = "[" + ", ".join("[" + ", ".join(_plain_number(v) for v in row) + "]" for row in a) + "]"
    return _Val(f"np.array({shown})", a)


def _angle(shown: str, value: float) -> _Val:
    return _Val(shown, value)


def _short(v: float) -> str:
    out = f"{round(float(v), 3) + 0.0:g}"
    return "0" if out == "-0" else out


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to three decimals: a matrix as rows of numbers."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(v if v is None else bool(v))
    try:
        a = np.array(v, dtype=float)
    except Exception:   # noqa: BLE001
        out = repr(v)
        return out if len(out) <= 120 else out[:120] + "…"
    if a.ndim == 0:
        return _short(a)
    if a.ndim == 1 and a.size <= 9:
        return "[" + ", ".join(_short(x) for x in a) + "]"
    if a.ndim == 2 and a.size <= 12:
        return "[" + ", ".join("[" + ", ".join(_short(x) for x in row) + "]" for row in a) + "]"
    return f"an array of shape {a.shape}"


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: rotation, at a quarter turn, then at other angles, among them none at all and more than a full turn
R_CASES = [(_angle("np.pi / 2", math.pi / 2),), (_angle("np.pi / 6", math.pi / 6),), (_angle("np.pi", math.pi),),
           (_angle("-np.pi / 4", -math.pi / 4),), (_angle("0.0", 0.0),), (_angle("2.5", 2.5),), (_angle("7.0", 7.0),)]
_R_START = ("import numpy as np\n\n\n"
            "def rotation(theta):\n"
            "    # the 2 by 2 matrix that turns a point by theta radians, counterclockwise\n"
            "    c = ...   # the cosine of theta\n"
            "    s = ...   # the sine of theta\n"
            "    return np.array([[c, ...],\n"
            "                     [..., c]])\n")


def _r(c: str = "np.cos(theta)", s: str = "np.sin(theta)", top: str = "-s", bottom: str = "s") -> str:
    return (_R_START.replace("c = ...  ", f"c = {c}").replace("s = ...  ", f"s = {s}")
            .replace("[[c, ...]", f"[[c, {top}]").replace("[..., c]", f"[{bottom}, c]"))


_R = _r()
_R_CLOCKWISE = _r(top="s", bottom="-s")
_R_SWAPPED = _r(c="np.sin(theta)", s="np.cos(theta)")
_R_DEGREES = _r(c="np.cos(theta * np.pi / 180)", s="np.sin(theta * np.pi / 180)")
_R_NO_MINUS = _r(top="s", bottom="s")

# exercise 2: the house with a quarter turn and the move of the idea, then other points, angles and moves; one case
# has two points, where rotation(theta) @ points works but gives the wrong points
T_CASES = [(_Val("HOUSE", HOUSE), _angle("np.pi / 2", math.pi / 2), _arr([3.0, 1.0])),
           (_Val("HOUSE", HOUSE), _angle("np.pi / 6", math.pi / 6), _arr([0.0, 0.0])),
           (_arr([[1.0, 0.0]]), _angle("np.pi", math.pi), _arr([2.0, -1.0])),
           (_arr([[2.0, 1.0], [-1.0, 3.0]]), _angle("-np.pi / 3", -math.pi / 3), _arr([0.5, 0.5])),
           (_arr([[0.0, 0.0], [1.0, 1.0], [3.0, -2.0]]), _angle("2.0", 2.0), _arr([-1.0, 4.0])),
           (_Val("HOUSE", HOUSE), _angle("0.0", 0.0), _arr([3.0, 1.0]))]
_T_START = ("def turn_and_move(points, theta, t):\n"
            "    # points has one point per row: turn every point by theta, then move it by t\n"
            "    turned = ...\n"
            "    return ...\n")


def _t(turned: str = "points @ rotation(theta).T", back: str = "turned + t") -> str:
    return _T_START.replace("turned = ...", f"turned = {turned}").replace("return ...", f"return {back}")


_T = _t()
_T_NO_T = _t(turned="points @ rotation(theta)")
_T_MOVE_FIRST = _t(turned="(points + t) @ rotation(theta).T", back="turned")
_T_NO_MOVE = _t(back="turned")
_T_MINUS = _t(back="turned - t")
_T_MATRIX_FIRST = _t(turned="rotation(theta) @ points")

# exercise 3: the robot of the lesson, then other places and angles
F_CASES = [(_Val("2.0", 2.0), _Val("1.0", 1.0), _angle("np.pi / 6", math.pi / 6)),
           (_Val("0.0", 0.0), _Val("0.0", 0.0), _angle("0.0", 0.0)),
           (_Val("-1.0", -1.0), _Val("3.0", 3.0), _angle("np.pi / 2", math.pi / 2)),
           (_Val("4.0", 4.0), _Val("0.5", 0.5), _angle("np.pi", math.pi)),
           (_Val("0.5", 0.5), _Val("-2.0", -2.0), _angle("2.5", 2.5)),
           (_Val("2.0", 2.0), _Val("1.0", 1.0), _angle("0.0", 0.0))]
_F_START = ("import numpy as np\n\n\n"
            "def frame_matrix(x, y, theta):\n"
            "    # turn by theta, then move by (x, y), in one 3 by 3 matrix\n"
            "    c = np.cos(theta)\n"
            "    s = np.sin(theta)\n"
            "    return np.array([[c, -s, ...],\n"
            "                     [s, c, ...],\n"
            "                     [..., ..., ...]])\n")


def _f(first: str = "x", second: str = "y", last: str = "0, 0, 1", under: tuple = ("c, -s", "s, c")) -> str:
    return (_F_START.replace("[[c, -s, ...]", f"[[{under[0]}, {first}]").replace("[s, c, ...]", f"[{under[1]}, {second}]")
            .replace("[..., ..., ...]", f"[{last}]"))


_F = _f()
_F_BOTTOM = _f(first="0", second="0", last="x, y, 1")
_F_ZEROS = _f(last="0, 0, 0")
_F_ONES = _f(last="1, 1, 1")
_F_SWAPPED = _f(first="y", second="x")
_F_CLOCKWISE = _f(under=("c, s", "-s, c"))

EXERCISES = {
    "rotation": FunctionBox(
        name="rotation",
        picture=rotation_picture,
        function="rotation",
        names={},
        start=_R_START,
        solution=_R,
        show=_show,
        visible=R_CASES[:1],
        hidden=R_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("clockwise", wrong=_R_CLOCKWISE,
                    en="`{call}` gives {got}, and it should give {want}: your matrix turns the other way, clockwise, because the minus sign stands in front of the wrong `s`. Where does the point (1, 0) go after a turn counterclockwise, and which column of the matrix says that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je matrix draait de andere kant op, met de klok mee, omdat het minteken voor de verkeerde `s` staat. Waar komt het punt (1, 0) na een draaiing tegen de klok in, en welke kolom van de matrix zegt dat?"),
            Mistake("swapped", wrong=_R_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your `c` holds the sine and your `s` the cosine. At an angle of 0, a rotation turns nothing: which of the two is 1 there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `c` bevat de sinus en je `s` de cosinus. Bij een hoek van 0 draait een rotatie niets: welke van de twee is daar 1?"),
            Mistake("degrees", wrong=_R_DEGREES,
                    en="`{call}` gives {got}, and it should give {want}: your function reads `theta` as degrees, so `np.pi / 2` turns by only 1.57 degrees. `theta` is already in radians, and `np.cos` and `np.sin` take radians: does `theta` need changing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie leest `theta` als graden, en `np.pi / 2` draait dan 1,57 graden, geen kwartslag. `theta` staat al in radialen, en `np.cos` en `np.sin` werken met radialen: moet `theta` nog veranderen?"),
            Mistake("no-minus", wrong=_R_NO_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: your matrix has no minus sign, so it flips the house over instead of turning it. Where does the point (0, 1) go after a quarter turn counterclockwise?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je matrix heeft geen minteken, en klapt het huisje dan om in plaats van het te draaien. Waar komt het punt (0, 1) na een kwartslag tegen de klok in?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the four `...`: `c` and `s` with `np.cos` and `np.sin` of `theta`, and the two places in the matrix where a sine goes, one with a minus sign.",
                      "nl": "Vervang de vier keer `...`: `c` en `s` door `np.cos` en `np.sin` van `theta`, en de twee plekken in de matrix waar een sinus komt, één met een minteken."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(theta)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(theta)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the first column (cos θ, sin θ), where the point (1, 0) goes, and the second column (−sin θ, cos θ), where the point (0, 1) goes?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de eerste kolom (cos θ, sin θ), waar het punt (1, 0) heen gaat, en de tweede kolom (−sin θ, cos θ), waar het punt (0, 1) heen gaat?"},
            "almost": {"en": "Right for `np.pi / 2`. But `{call}` gives {got}, and it should give {want}. Does your matrix use the cosine and the sine of the `theta` it gets?",
                       "nl": "Goed voor `np.pi / 2`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je matrix de cosinus en de sinus van de `theta` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a matrix. Does it still end with `return np.array(...)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een matrix zijn. Eindigt je functie nog met `return np.array(...)`?"},
            "correct": {"en": "Right: `rotation(np.pi / 2)` is [[0, −1], [1, 0]], the quarter turn of the worked example, and your function turns by any other angle too, also by more than a full turn.",
                        "nl": "Goed: `rotation(np.pi / 2)` is [[0, −1], [1, 0]], de kwartslag uit het uitgewerkte voorbeeld, en je functie draait ook over elke andere hoek, zelfs over meer dan een hele slag."},
        },
    ),
    "turn-and-move": FunctionBox(
        name="turn-and-move",
        picture=turn_picture,
        function="turn_and_move",
        names={"rotation": rotation},
        start=_T_START,
        solution=_T,
        show=_show,
        visible=T_CASES[:1],
        hidden=T_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("matrix-first", error=lambda e: isinstance(e, ValueError) and "matmul" in str(e),
                    en="With `{call}`, your function stops: `rotation(theta) @ points` puts a 2 by 2 matrix in front of 5 rows of 2 numbers, and those shapes do not fit. Each point is a row: which product turns every row, with the transpose of `rotation(theta)`?",
                    nl="Met `{call}` stopt je functie: `rotation(theta) @ points` zet een matrix van 2 bij 2 voor 5 rijen van 2 getallen, en zulke shapes passen niet. Elk punt is een rij: welk product draait elke rij, met de getransponeerde van `rotation(theta)`?"),
            Mistake("no-transpose", wrong=_T_NO_T,
                    en="`{call}` gives {got}, and it should give {want}: `points @ rotation(theta)` turns every point the other way, clockwise. For one point `p`, a turn is `rotation(theta) @ p`; with the points as rows, which matrix goes on the right?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `points @ rotation(theta)` draait elk punt de andere kant op, met de klok mee. Voor één punt `p` is een draaiing `rotation(theta) @ p`; welke matrix komt rechts als de punten rijen zijn?"),
            Mistake("move-first", wrong=_T_MOVE_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: you move the points first and turn them after, so the move gets turned too, as in the guess. Which comes first: turning or moving?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verschuift de punten eerst en draait daarna, en de verschuiving draait dan mee, net als bij de gok. Wat komt eerst: draaien of verschuiven?"),
            Mistake("no-move", wrong=_T_NO_MOVE,
                    en="`{call}` gives {got}, and it should give {want}: your points are turned, but not moved. What do you add to every row to move it by `t`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je punten zijn gedraaid, maar niet verschoven. Wat tel je bij elke rij op om de rij met `t` te verschuiven?"),
            Mistake("minus", wrong=_T_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: you subtract `t`, so the house goes the other way, 3 to the left and 1 down. Which sign moves it by `t`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je trekt `t` af, en het huisje gaat dan de andere kant op, 3 naar links en 1 omlaag. Welk teken verschuift het met `t`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: `turned` holds every row of `points` turned by `theta`, and the function gives back `turned` moved by `t`.",
                      "nl": "Vervang de twee keer `...`: in `turned` staat elke rij van `points` gedraaid over `theta`, en de functie geeft `turned` terug, verschoven met `t`."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(points, theta, t)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(points, theta, t)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `turned` the product of `points` and the transpose of `rotation(theta)`, and do you add `t` after turning?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `turned` het product van `points` en de getransponeerde van `rotation(theta)`, en tel je `t` op na het draaien?"},
            "almost": {"en": "Right for the house. But `{call}` gives {got}, and it should give {want}. Does your function use the `points`, `theta` and `t` it gets?",
                       "nl": "Goed voor het huisje. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `points`, `theta` en `t` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give the points. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet de punten zijn. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right: the house turns a quarter turn around the origin, and broadcasting then adds (3, 1) to every corner. Your function works for any number of points, angle and move.",
                        "nl": "Goed: het huisje draait een kwartslag om de oorsprong, en broadcasting telt daarna (3, 1) op bij elk hoekpunt. Je functie werkt voor elk aantal punten, elke hoek en elke verschuiving."},
        },
    ),
    "frame-matrix": FunctionBox(
        name="frame-matrix",
        picture=frame_picture,
        function="frame_matrix",
        names={},
        start=_F_START,
        solution=_F,
        show=_show,
        visible=F_CASES[:1],
        hidden=F_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("bottom-row", wrong=_F_BOTTOM,
                    en="`{call}` gives {got}, and it should give {want}: `x` and `y` stand in the bottom row. The matrix multiplies a column (px, py, 1), and only the last column meets that 1: where must `x` and `y` go to be added?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `x` en `y` staan in de onderste rij. De matrix vermenigvuldigt een kolom (px, py, 1), en alleen de laatste kolom komt de 1 tegen: waar moeten `x` en `y` staan om opgeteld te worden?"),
            Mistake("zeros", wrong=_F_ZEROS,
                    en="`{call}` gives {got}, and it should give {want}: your bottom row is all zeros, so the 1 of every point becomes 0, and a next matrix can no longer move it. Which bottom row keeps the third number 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je onderste rij is helemaal 0, en de 1 van elk punt wordt dan 0, zodat een volgende matrix het punt niet meer kan verschuiven. Welke onderste rij houdt het derde getal op 1?"),
            Mistake("ones", wrong=_F_ONES,
                    en="`{call}` gives {got}, and it should give {want}: your bottom row is all ones, so the third number of a point becomes px + py + 1. Which bottom row keeps it at 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je onderste rij is helemaal 1, en het derde getal van een punt wordt dan px + py + 1. Welke onderste rij houdt het op 1?"),
            Mistake("swapped", wrong=_F_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: `x` and `y` are swapped. The first row makes the new x of a point: which of the two belongs there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `x` en `y` zijn verwisseld. De eerste rij maakt de nieuwe x van een punt: welke van de twee hoort daar?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the five `...`: the last column gets `x` and `y` and a 1, and the bottom row keeps the third number of every point 1.",
                      "nl": "Vervang de vijf keer `...`: de laatste kolom krijgt `x` en `y` en een 1, en de onderste rij houdt het derde getal van elk punt op 1."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(x, y, theta)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x, y, theta)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the last column (`x`, `y`, 1), and the bottom row (0, 0, 1)?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de laatste kolom (`x`, `y`, 1), en de onderste rij (0, 0, 1)?"},
            "almost": {"en": "Right for the robot of the lesson. But `{call}` gives {got}, and it should give {want}. Does your matrix use the `x`, `y` and `theta` it gets?",
                       "nl": "Goed voor de robot uit de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je matrix de `x`, `y` en `theta` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a matrix. Does it still end with `return np.array(...)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een matrix zijn. Eindigt je functie nog met `return np.array(...)`?"},
            "correct": {"en": "Right: your matrix turns by 30 degrees and moves by (2, 1) in one multiplication, and puts the two points the robot sees at (3.73, 2.00) and (2.37, 2.37) in the room.",
                        "nl": "Goed: je matrix draait over 30 graden en verschuift met (2, 1) in één vermenigvuldiging, en zet a en b, de punten in het zicht van de robot, op (3,73; 2,00) en (2,37; 2,37) in de kamer."},
        },
    ),
}

CASES = [
    ("rotation", _R_START, "empty", None),
    ("rotation", _R, "correct", None),
    ("rotation", _R_CLOCKWISE, "wrong", "clockwise"),
    ("rotation", _R_SWAPPED, "wrong", "swapped"),
    ("rotation", _R_DEGREES, "wrong", "degrees"),
    ("rotation", _R_NO_MINUS, "wrong", "no-minus"),
    ("rotation", _r(top="-s", bottom="..."), "wrong", "dots-left"),
    ("rotation", "import numpy as np\n\n\ndef rotation(theta):\n"
                 "    return np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])\n", "correct", None),
    ("rotation", "def rotation(theta):\n    return [[0.0, -1.0], [1.0, 0.0]]\n", "almost", None),
    ("turn-and-move", _T_START, "empty", None),
    ("turn-and-move", _T, "correct", None),
    ("turn-and-move", _T_MATRIX_FIRST, "error", "matrix-first"),
    ("turn-and-move", _T_NO_T, "wrong", "no-transpose"),
    ("turn-and-move", _T_MOVE_FIRST, "wrong", "move-first"),
    ("turn-and-move", _T_NO_MOVE, "wrong", "no-move"),
    ("turn-and-move", _T_MINUS, "wrong", "minus"),
    ("turn-and-move", _T_START.replace("turned = ...", "turned = points @ rotation(theta).T"), "wrong", "dots-left"),
    ("turn-and-move", "def turn_and_move(points, theta, t):\n    return (rotation(theta) @ points.T).T + t\n", "correct", None),
    ("turn-and-move", "def turn_and_move(points, theta, t):\n"
                      "    return " + repr([[float(a), float(b)] for a, b in turn_and_move(HOUSE, math.pi / 2, MOVE)]) + "\n",
     "almost", None),
    ("frame-matrix", _F_START, "empty", None),
    ("frame-matrix", _F, "correct", None),
    ("frame-matrix", _F_BOTTOM, "wrong", "bottom-row"),
    ("frame-matrix", _F_ZEROS, "wrong", "zeros"),
    ("frame-matrix", _F_ONES, "wrong", "ones"),
    ("frame-matrix", _F_SWAPPED, "wrong", "swapped"),
    ("frame-matrix", _F_CLOCKWISE, "wrong", None),
    ("frame-matrix", _f(last="..., ..., 1"), "wrong", "dots-left"),
    ("frame-matrix", "import numpy as np\n\n\ndef frame_matrix(x, y, theta):\n"
                     "    turn = np.array([[np.cos(theta), -np.sin(theta), 0], [np.sin(theta), np.cos(theta), 0], [0, 0, 1]])\n"
                     "    move = np.array([[1, 0, x], [0, 1, y], [0, 0, 1]])\n"
                     "    return move @ turn\n", "correct", None),
    ("frame-matrix", "def frame_matrix(x, y, theta):\n"
                     "    return " + repr([[round(float(v), 15) for v in row] for row in frame_matrix(*ROBOT)]) + "\n",
     "almost", None),
]
