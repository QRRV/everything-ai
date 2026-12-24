# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-wheels: two more ways to roll, besides a differential drive. A car with Ackermann steering,
2.7 m between its axles and 1.6 m between its left and right wheels, turns its front wheels at most 35°: the learner
works out the radius of the circle the middle of its rear axle drives (turning_radius) and the angles of its two front
wheels (ackermann_angles). A robot on four mecanum wheels slides in any direction: the learner fills in the rows of the
rear wheels in the matrix that gives its four wheel speeds (wheel_speeds). The figures of the idea, the slider over the
direction of the mecanum robot, and the pictures of the learner's work. Nothing here is random."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the car, the mecanum robot and the course's functions -------------------------------------------------------------

WHEELBASE = 2.7    # meters between the front and the rear axle of the car
TRACK = 1.6        # meters between the left and the right wheels of the car
STEER = 35.0       # the largest steering angle of the car, in degrees
STREET = 10.0      # the street of the guess, in meters from curb to curb
HALF_LENGTH, HALF_WIDTH = 0.2, 0.15   # the mecanum robot: half the distance between its axles, and between its sides
K = 0.35           # HALF_LENGTH + HALF_WIDTH, in meters
SPEED = 0.5        # how fast the mecanum robot of the slider moves, in m/s
DIRECTIONS = tuple(range(0, 360, 15))   # the stops of the slider, in degrees from straight ahead, to the left positive
DIRECTION = 90     # where the slider starts: a slide to the left
ROWS = ((1, -1, -K), (1, 1, K), (1, 1, -K), (1, -1, K))   # front left, front right, rear left, rear right
WHEELS = ("fl", "fr", "rl", "rr")


def turning_radius(wheelbase, steer):
    """The radius of the circle the middle of the rear axle drives, in meters, at a steering angle in degrees."""
    return float(wheelbase / np.tan(np.radians(steer)))


def ackermann_angles(radius, wheelbase, track):
    """The angles of the inner and the outer front wheel, in degrees, so that both axles point at the center of a turn
    with the given radius."""
    inner = np.degrees(np.arctan(wheelbase / (radius - track / 2)))
    outer = np.degrees(np.arctan(wheelbase / (radius + track / 2)))
    return float(inner), float(outer)


def wheel_speeds(vx, vy, omega):
    """The speeds of the four mecanum wheels, in m/s along the floor, for a motion of vx forward and vy to the left,
    in m/s, and a turn of omega radians per second to the left."""
    return np.array(ROWS, dtype=float) @ np.array([vx, vy, omega], dtype=float)


def motion(speeds) -> tuple:
    """How the robot moves with four wheel speeds: (vx, vy, omega). For speeds that wheel_speeds gives, the motion they
    came from; for any other four, the motion that fits them best, as the wheels slip on their rollers."""
    w = [float(x) for x in speeds]
    return (sum(w) / 4, (-w[0] + w[1] + w[2] - w[3]) / 4, (-w[0] + w[1] - w[2] + w[3]) / (4 * K))


def outer_radius(radius, wheelbase=WHEELBASE, track=TRACK) -> float:
    """How far the outer front wheel is from the center of a turn of the given radius."""
    return math.hypot(radius + track / 2, wheelbase)


def crossing(angle, side: int, wheelbase=WHEELBASE, track=TRACK):
    """Where the axle of a front wheel turned by angle degrees crosses the line of the rear axle, in meters to the left
    of the middle of the car; side -1 for the left wheel and +1 for the right one. None when the axle runs parallel to
    the rear axle."""
    a = math.radians(angle)
    if not math.isfinite(a) or abs(math.sin(a)) < 2e-4:
        return None
    return -side * track / 2 + wheelbase / math.tan(a)


def facts() -> dict:
    """The numbers of the text: the car at its tightest turn, and at a radius of 5 m."""
    r = turning_radius(WHEELBASE, STEER)
    inner, outer = ackermann_angles(r, WHEELBASE, TRACK)
    five = ackermann_angles(5.0, WHEELBASE, TRACK)
    return {"radius": r, "inner": inner, "outer": outer, "outer_radius": outer_radius(r),
            "across": 2 * outer_radius(r), "front": WHEELBASE / math.sin(math.radians(STEER)),
            "r20": turning_radius(WHEELBASE, 20.0), "r30": turning_radius(WHEELBASE, 30.0),
            "five_inner": five[0], "five_outer": five[1],
            "five_same": math.degrees(math.atan(WHEELBASE / 5.0))}


def example_lines() -> list:
    """What the worked example prints."""
    return ["1.0", "45.0", "[0.4 0.2]"]


# --- words and numbers -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 3.86, 0.5, 2; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def deg(x: float, lang: str) -> str:
    """An angle with one decimal: 41.5°, 25.0°."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{x:.1f}"
    out = "0.0" if out == "-0.0" else out.replace("-", "−")
    return (out.replace(".", ",") if lang == "nl" else out) + "°"


def _point(x: float, y: float, lang: str) -> str:
    """A point the way the text writes it: (−1.2, 0.6), in Dutch (−1,2; 0,6)."""
    return f"({num(x, lang)}; {num(y, lang)})" if lang == "nl" else f"({num(x, lang)}, {num(y, lang)})"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _plot(panels: list, alt: str, lang: str, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _height(x: tuple, y: tuple) -> int:
    """The height of a panel 330 wide in which a meter is as long along y as along x."""
    return round(256 * (y[1] - y[0]) / (x[1] - x[0])) + 80


def _arc(cx: float, cy: float, r: float, a0: float, a1: float, n: int = 72) -> tuple:
    """The points of an arc around (cx, cy) from angle a0 to a1, in degrees."""
    ts = [math.radians(a0 + (a1 - a0) * k / n) for k in range(n + 1)]
    return [cx + r * math.cos(t) for t in ts], [cy + r * math.sin(t) for t in ts]


# --- drawing: the car from above, facing up ----------------------------------------------------------------------------

def _wheel(p: chart.Panel, x: float, y: float, angle: float, role: str, width: float, half: float = 0.33) -> None:
    """A wheel seen from above as a short thick line, turned angle degrees to the left."""
    a = math.radians(angle)
    dx, dy = -math.sin(a) * half, math.cos(a) * half
    p.line([x - dx, x + dx], [y - dy, y + dy], role, width)


def _car(p: chart.Panel, inner, outer, wheel_width: float = 5.0, front_role: str = "ink") -> None:
    """The car from above, facing up, the middle of its rear axle at the origin: its body, its rear wheels, and its
    front wheels turned for a turn to the left, the left one by inner and the right one by outer degrees."""
    p.line([-0.9, 0.9, 0.9, -0.9, -0.9], [-0.7, -0.7, 3.4, 3.4, -0.7], "ink-2", 1.4)
    for x in (-TRACK / 2, TRACK / 2):
        _wheel(p, x, 0.0, 0.0, "ink", wheel_width)
    if inner is not None:
        _wheel(p, -TRACK / 2, WHEELBASE, inner, front_role, wheel_width)
        _wheel(p, TRACK / 2, WHEELBASE, outer, front_role, wheel_width)


IDEA_TEXT = {
    "en": {"car": "As tight as it turns: 35°", "center": "center", "radius": "3.86 m", "x": "x (m)", "y": "y (m)",
           "uturn": "A U-turn in a street of 10 m", "rear": "rear axle", "outer": "outer front wheel", "street": "10 m",
           "wheels": "Three kinds of wheel, from above",
           "names": (("ordinary wheel", "only rolls", "forward and back"), ("omni wheel", "rolls forward,",
                                                                            "slides sideways"),
                     ("mecanum wheel", "pushes at 45°,", "free across it")),
           "key": "Solid: where the motor pushes the wheel. Dashed: where the wheel moves freely, on its rollers. The "
                  "lines inside the omni and the mecanum wheel are the rollers that touch the floor.",
           "alt_car": "The car from above, facing up, with its front wheels turned to the left: the left one by "
                      "41.5 degrees and the right one by 30.1. Dashed lines along the axles of all four wheels meet at "
                      "one center, 3.86 meters to the left of the middle of the rear axle, and the middle of the rear "
                      "axle drives a circle around it.",
           "alt_uturn": "A street of 10 meters from curb to curb, and the car at its right curb, facing up. Turning "
                        "as tight as it can, the middle of its rear axle drives a half circle with a radius of 3.86 "
                        "meters, and its outer front wheel a half circle with a radius of 5.38 meters, which crosses "
                        "the far curb.",
           "alt_wheels": "Three wheels from above. An ordinary wheel only rolls forward and back. An omni wheel rolls "
                         "forward and slides sideways on rollers along its rim. A mecanum wheel has its rollers at 45 "
                         "degrees: it pushes forward and to the right, and rolls freely across that direction."},
    "nl": {"car": "Zo krap als het kan: 35°", "center": "middelpunt", "radius": "3,86 m", "x": "x (m)", "y": "y (m)",
           "uturn": "Keren in een straat van 10 m", "rear": "achteras", "outer": "buitenste voorwiel",
           "street": "10 m", "wheels": "Drie soorten wielen, van boven",
           "names": (("gewoon wiel", "rolt alleen", "voor- en achteruit"), ("omniwiel", "rolt vooruit,",
                                                                          "schuift opzij"),
                     ("mecanumwiel", "duwt onder 45°,", "rolt vrij dwars")),
           "key": "Doorgetrokken: waar de motor het wiel heen duwt. Gestreept: waar het wiel vrij beweegt, op de "
                  "rolletjes. De streepjes in het omniwiel en het mecanumwiel zijn de rolletjes op de vloer.",
           "alt_car": "De auto van boven, met de neus omhoog en de voorwielen naar links gedraaid: het linker 41,5 "
                      "graden en het rechter 30,1. Gestreepte lijnen langs de assen van alle vier de wielen komen "
                      "samen in één middelpunt, 3,86 meter links van het midden van de achteras, en het midden van de "
                      "achteras rijdt een cirkel om dit punt.",
           "alt_uturn": "Een straat van 10 meter van stoeprand tot stoeprand, en de auto aan de rechter stoeprand, "
                        "met de neus omhoog. In de krapste bocht rijdt het midden van de achteras een halve "
                        "cirkel met een straal van 3,86 meter, en het buitenste voorwiel een halve cirkel met een "
                        "straal van 5,38 meter, over de stoeprand aan de overkant.",
           "alt_wheels": "Drie wielen van boven. Een gewoon wiel rolt alleen vooruit en achteruit. Een omniwiel rolt "
                         "vooruit en schuift opzij op rolletjes langs de rand. Een mecanumwiel heeft de rolletjes "
                         "onder 45 graden: het wiel duwt naar voren en naar rechts, en rolt daar dwars op vrij."},
}

_CAR_X, _CAR_Y = (-4.6, 1.4), (-0.9, 3.9)
_TURN_X, _TURN_Y = (-10.2, 2.2), (-3.4, 6.2)
CURBS = (1.0, 1.0 - STREET)   # the right and the left curb of the street of the guess


def car_html(lang: str) -> str:
    """The car at its tightest turn: the axles of its four wheels meet at the center on the line of the rear axle."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    f = facts()
    r = f["radius"]
    p = chart.Panel(_CAR_X, _CAR_Y, title=w["car"], xticks=[-4, -3, -2, -1, 0, 1], yticks=[0, 1, 2, 3],
                    xlabel=w["x"], ylabel=w["y"])
    xs, ys = _arc(-r, 0.0, r, 0, 75)
    p.line(xs, ys, "ink-3", 1.4)
    p.line([-r, TRACK / 2], [0, 0], "ink-3", 1.2, dashed=True)
    for x in (-TRACK / 2, 0.0, TRACK / 2):
        p.line([-r, x], [0, WHEELBASE], "ink-3", 1.2, dashed=True)
    p.line([0, 0], [0, WHEELBASE], "ink-3", 1.2, dashed=True)
    _car(p, f["inner"], f["outer"])
    _wheel(p, 0.0, WHEELBASE, STEER, "ink-3", 2.0, half=0.28)
    p.points([-r], [0], "ink", r=4.5)
    p.text(-r + 0.15, -0.5, w["center"], "ink-2", halo=True)
    p.text(-r / 2, 0.3, w["radius"], "ink-2", halo=True)
    p.text(-0.8, 3.65, deg(f["inner"], lang), "ink", halo=True)
    p.text(0.8, 3.65, deg(f["outer"], lang), "ink", halo=True)
    return _plot([p], w["alt_car"], lang, height=_height(_CAR_X, _CAR_Y))


def uturn_html(lang: str) -> str:
    """The U-turn of the guess: the half circles of the middle of the rear axle and of the outer front wheel, in a
    street of 10 m."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    f = facts()
    r, big = f["radius"], f["outer_radius"]
    p = chart.Panel(_TURN_X, _TURN_Y, title=w["uturn"], xticks=[-10, -8, -6, -4, -2, 0, 2], yticks=[-2, 0, 2, 4, 6],
                    xlabel=w["x"], ylabel=w["y"])
    for x in CURBS:
        p.line([x, x], [_TURN_Y[0], _TURN_Y[1]], "ink-2", 2.4)
    mid = (CURBS[0] + CURBS[1]) / 2
    p.arrow(mid, -2.95, CURBS[0], -2.95, "ink-3", 1.4)
    p.arrow(mid, -2.95, CURBS[1], -2.95, "ink-3", 1.4)
    p.text(mid, -2.45, w["street"], "ink-2", halo=True)
    xs, ys = _arc(-r, 0.0, r, 0, 180)
    p.line(xs, ys, "ink-3", 1.6, dashed=True)
    start = math.degrees(math.atan2(WHEELBASE, r + TRACK / 2))
    xs, ys = _arc(-r, 0.0, big, start, start + 180)
    p.line(xs, ys, "ink", 2.2)
    p.points([-r], [0], "ink-3", r=3.5)
    _car(p, f["inner"], f["outer"], wheel_width=3.2)
    p.text(-r, r - 0.55, w["rear"], "ink-2", halo=True)
    p.text(-r, big + 0.45, w["outer"], "ink", halo=True)
    return _plot([p], w["alt_uturn"], lang, height=_height(_TURN_X, _TURN_Y))


# --- drawing: wheels and the mecanum robot in plain SVG ----------------------------------------------------------------

def _svg(w_: float, h_: float, alt: str, body: str) -> str:
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{round(w_)}px)"><svg viewBox="0 0 {round(w_)} {round(h_)}" aria-hidden="true" '
            f'style="width:100%;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{body}'
            f'</svg></figure>')


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "") -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    return f'<text x="{round(x, 1)}" y="{round(y, 1)}" style="{style}">{html.escape(s)}</text>'


def _arrow(x0, y0, x1, y1, role: str = "ink", width: float = 2.2, dashed: bool = False, both: bool = False) -> str:
    """A line from (x0, y0) to (x1, y1) with a head at the end, and with both, one at the start too."""
    size = math.hypot(x1 - x0, y1 - y0)
    if size < 1:
        return ""
    ux, uy = (x1 - x0) / size, (y1 - y0) / size
    head = min(8.0, size * 0.5)
    dash = ";stroke-dasharray:4 3" if dashed else ""

    def tip(x, y, sx, sy):
        bx, by = x - sx * head, y - sy * head
        return (f'<polygon points="{x:.1f},{y:.1f} {bx - sy * head * 0.5:.1f},{by + sx * head * 0.5:.1f} '
                f'{bx + sy * head * 0.5:.1f},{by - sx * head * 0.5:.1f}" style="fill:var(--ea-{role})"/>'), bx, by

    end, bx1, by1 = tip(x1, y1, ux, uy)
    out, bx0, by0 = "", x0, y0
    if both:
        out, bx0, by0 = tip(x0, y0, -ux, -uy)
    return (f'<line x1="{bx0:.1f}" y1="{by0:.1f}" x2="{bx1:.1f}" y2="{by1:.1f}" style="stroke:var(--ea-{role});'
            f'stroke-width:{width};stroke-linecap:round{dash}"/>' + out + end)


def _rollers(cx: float, cy: float, kind: str, length: float, step: float) -> str:
    """The rollers on the floor of a wheel around (cx, cy): "omni" along the wheel, "/" or "\\" at 45°."""
    out = []
    n = max(1, int(length // step))
    for k in range(n):
        y = cy - (n - 1) * step / 2 + k * step
        if kind == "omni":
            x0, y0, x1, y1 = cx, y - step * 0.32, cx, y + step * 0.32
        else:
            d = step * 0.3
            x0, y0, x1, y1 = (cx - d, y + d, cx + d, y - d) if kind == "/" else (cx - d, y - d, cx + d, y + d)
        out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" style="stroke:var(--ea-ink-2);'
                   f'stroke-width:2.4;stroke-linecap:round"/>')
    return "".join(out)


def wheels_html(lang: str) -> str:
    """An ordinary wheel, an omni wheel and a mecanum wheel from above, with where each pushes and where it moves
    freely."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    out = [_text(4, 16, w["wheels"], 13.5, "ink", weight="600")]
    for i, (kind, lines) in enumerate(zip(("plain", "omni", "/"), w["names"])):
        cx, cy = 55 + 110 * i, 92
        out.append(f'<rect x="{cx - 15}" y="{cy - 38}" width="30" height="76" rx="6" style="fill:var(--ea-page);'
                   f'stroke:var(--ea-ink-2);stroke-width:1.6"/>')
        if kind == "plain":
            for k in range(7):
                y = cy - 30 + 10 * k
                out.append(f'<line x1="{cx - 11}" y1="{y}" x2="{cx + 11}" y2="{y}" style="stroke:var(--ea-line);'
                           f'stroke-width:1.4"/>')
            out.append(_arrow(cx, cy + 20, cx, cy - 56, "ink", 2.4))
        elif kind == "omni":
            out.append(_rollers(cx, cy, "omni", 72, 18))
            out.append(_arrow(cx, cy + 20, cx, cy - 56, "ink", 2.4))
            out.append(_arrow(cx - 42, cy, cx + 42, cy, "ink-3", 1.8, dashed=True, both=True))
        else:
            out.append(_rollers(cx, cy, "/", 72, 18))
            out.append(_arrow(cx - 14, cy + 14, cx + 36, cy - 36, "ink", 2.4))
            out.append(_arrow(cx - 30, cy - 30, cx + 30, cy + 30, "ink-3", 1.8, dashed=True, both=True))
        for k, line in enumerate(lines):
            out.append(_text(cx, 160 + 15 * k, line, 12 if k == 0 else 11, "ink" if k == 0 else "ink-2", "middle",
                             weight="600" if k == 0 else ""))
    return _svg(330, 200, w["alt_wheels"], "".join(out)) + _note(w["key"])


def idea_html(lang: str) -> str:
    """The figures of the idea, in the order the text shows them."""
    return car_html(lang) + uturn_html(lang) + wheels_html(lang)


# --- the slider over the direction of the mecanum robot ---------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "Direction: {a}, at 0.5 m/s", "front": "front",
           "alt": "The mecanum robot from above, facing up, moving at {a} from straight ahead, counterclockwise. The "
                  "arrows beside its wheels show their speeds: front left {fl}, front right {fr}, rear left {rl} and "
                  "rear right {rr} meters per second.",
           "said": "**{a}**: front left {fl}, front right {fr}, rear left {rl} and rear right {rr} m/s.",
           "ahead": " All four wheels turn forward equally fast: the robot drives straight ahead.",
           "back": " All four wheels turn backward equally fast: the robot drives straight back.",
           "left": " The front left and the rear right wheel turn backward, the other two forward: the robot slides to "
                   "the left without turning.",
           "right": " The front left and the rear right wheel turn forward, the other two backward: the robot slides to "
                    "the right without turning.",
           "still": " Two wheels stand still, and the other two push the robot along their rollers, at 45° to its "
                    "heading.",
           "other": " The two wheels on each diagonal turn equally fast: the front left with the rear right, and the "
                    "front right with the rear left."},
    "nl": {"title": "Richting: {a}, op 0,5 m/s", "front": "voorkant",
           "alt": "De mecanumrobot van boven, met de neus omhoog, op weg in een richting van {a} vanaf rechtdoor, "
                  "tegen de klok in. De pijlen naast de wielen geven de snelheden: linksvoor {fl}, rechtsvoor {fr}, "
                  "linksachter {rl} en rechtsachter {rr} meter per seconde.",
           "said": "**{a}**: linksvoor {fl}, rechtsvoor {fr}, linksachter {rl} en rechtsachter {rr} m/s.",
           "ahead": " Alle vier de wielen draaien even snel vooruit: de robot rijdt rechtdoor.",
           "back": " Alle vier de wielen draaien even snel achteruit: de robot rijdt recht achteruit.",
           "left": " Linksvoor en rechtsachter draaien achteruit, de andere twee vooruit: de robot schuift naar links "
                   "zonder te draaien.",
           "right": " Linksvoor en rechtsachter draaien vooruit, de andere twee achteruit: de robot schuift naar rechts "
                    "zonder te draaien.",
           "still": " Twee wielen staan stil, en de andere twee duwen de robot langs de rolletjes, onder 45° met de "
                    "koers.",
           "other": " De twee wielen op elke diagonaal draaien even snel: linksvoor met rechtsachter, en rechtsvoor "
                    "met linksachter."},
}

_FLOOR = {"fl": "/", "fr": "\\", "rl": "\\", "rr": "/"}   # the rollers on the floor of each wheel, seen from above


def robot_svg(speeds, lang: str, alt: str, direction=None, role: str = "ink") -> str:
    """The mecanum robot from above, facing up: its four wheels with their rollers on the floor, the speed of each
    wheel as an arrow beside it, and with direction, an arrow in the direction it moves."""
    lang = _lang(lang)
    cx, cy, dx, dy = 165.0, 132.0, 45.0, 60.0
    out = [f'<rect x="{cx - 34}" y="{cy - 80}" width="68" height="160" rx="8" style="fill:var(--ea-page);'
           f'stroke:var(--ea-ink-2);stroke-width:1.6"/>',
           _text(cx, cy - 88, EXPLORE_TEXT[lang]["front"], 11, "ink-3", "middle")]
    for key, (sx, sy), s in zip(WHEELS, ((-1, -1), (1, -1), (-1, 1), (1, 1)), speeds):
        x, y = cx + sx * dx, cy + sy * dy
        out.append(f'<rect x="{x - 9}" y="{y - 22}" width="18" height="44" rx="4" style="fill:var(--ea-page);'
                   f'stroke:var(--ea-ink-2);stroke-width:1.4"/>' + _rollers(x, y, _FLOOR[key], 40, 13))
        ax = x + sx * 27
        length = 34 * max(-1.2, min(1.2, s / 0.71))
        if abs(length) >= 2:
            out.append(_arrow(ax, y, ax, y - length, role, 2.4))
        else:
            out.append(f'<circle cx="{ax:.1f}" cy="{y:.1f}" r="2.5" style="fill:var(--ea-{role})"/>')
        out.append(_text(ax + sx * 10, y + 4, num(s, lang), 12, role, "start" if sx > 0 else "end"))
    if direction is not None:
        a = math.radians(direction)
        out.append(_arrow(cx, cy, cx - 66 * math.sin(a), cy - 66 * math.cos(a), "ink", 3.0))
        out.append(f'<circle cx="{cx}" cy="{cy}" r="4" style="fill:var(--ea-page);stroke:var(--ea-ink);'
                   f'stroke-width:1.8"/>')
    return _svg(330, 238, alt, "".join(out))


def _stop(a) -> int:
    """The stop of the slider nearest to a, and DIRECTION for anything that is not a number."""
    try:
        a = float(a)
    except (TypeError, ValueError):
        return DIRECTION
    if not math.isfinite(a):
        return DIRECTION
    a = a % 360
    return min(DIRECTIONS + (360,), key=lambda v: abs(v - a)) % 360


def _kind(a: int) -> str:
    return {0: "ahead", 180: "back", 90: "left", 270: "right", 45: "still", 135: "still", 225: "still",
            315: "still"}.get(a, "other")


def direction_frame(a, lang: str) -> tuple:
    """For the slider: the mecanum robot moving at SPEED in the direction a, in degrees from straight ahead, with the
    speeds of its four wheels, and the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    a = _stop(a)
    r = math.radians(a)
    speeds = [float(s) for s in wheel_speeds(SPEED * math.cos(r), SPEED * math.sin(r), 0.0)]
    words = {k: num(s, lang) for k, s in zip(WHEELS, speeds)}
    angle = deg(a, lang).replace(",0°", "°").replace(".0°", "°")
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(a=angle))}</div>')
    body = title + robot_svg(speeds, lang, t["alt"].format(a=angle, **words), direction=a)
    return body, t["said"].format(a=angle, **words) + t[_kind(a)]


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
    """v as n finite floats, or None: a tuple, a list or a NumPy array of n numbers."""
    if isinstance(v, np.ndarray):
        if v.shape != (n,) or v.dtype == bool:
            return None
        v = list(v)
    if not isinstance(v, (tuple, list)) or len(v) != n:
        return None
    out = [_number(x) for x in v]
    return None if any(x is None for x in out) else tuple(out)


# --- the pictures under the checks -------------------------------------------------------------------------------------

ANGLES = (35.0, 30.0, 20.0)   # the steering angles the picture of exercise 1 drives
LEGS = ((0.3, 0.0, 0.0), (0.0, 0.3, 0.0), (0.0, 0.0, math.pi / 4), (0.3, 0.0, 0.0))   # the route of exercise 3
LEG_SECONDS, ROUTE_DT = 2.0, 0.05
START = (0.0, 0.0, math.pi / 2)   # the mecanum robot starts at the origin, facing up

PICTURE_TEXT = {
    "en": {
        "radius": {
            "title": "Your turning circles",
            "head": "The half circle that the middle of the rear axle drives in a U-turn, from the origin facing up, at "
                    "a steering angle of 35°, 30° and 20°, with your `turning_radius`. Blue: yours; dashed: the "
                    "course's.",
            "same": "Right: at 35°, the middle of the rear axle drives a circle with a radius of 3.86 m, at 30° one of "
                    "4.68 m and at 20° one of 7.42 m. The smaller the steering angle, the wider the turn.",
            "other": "Your circles differ: at 35°, your radius is {r} m, and the course's 3.86 m.",
            "off": "Part of your circles lies outside the picture.",
            "none": "Your `turning_radius` stops with an error, takes too long or gives something other than a number: "
                    "there is nothing to draw yet."},
        "angles": {
            "title": "Your front wheels",
            "head": "The car from above at a turn with a radius of 5 m, with its front wheels at the angles your "
                    "`ackermann_angles` gives, and their axles drawn on to the line of the rear axle. Blue: yours; "
                    "dashed: the course's, which meet at the center.",
            "same": "Right: the inner wheel turns 32.7° and the outer one 25.0°, and both axles meet the line of the "
                    "rear axle at the center, 5 m to the left of the middle of the car.",
            "other": "Your wheels turn {a} and {b}: their axles cross the line of the rear axle {p} and {q} to the "
                     "left of the middle of the car, and not both at 5 m.",
            "parallel": "Your wheels turn {a} and {b}: an axle at 0° runs parallel to the rear axle and never meets its line.",
            "meters": "{d} m",
            "off": "Part of your axles lies outside the picture.",
            "none": "Your `ackermann_angles` stops with an error, takes too long or gives something other than two "
                    "numbers: there is nothing to draw yet."},
        "wheels": {
            "title": "Your wheel speeds",
            "head": "The mecanum robot drives four parts of two seconds each with the wheel speeds your `wheel_speeds` "
                    "gives: forward, a slide to the left, a quarter turn to the left, and forward again. Blue: yours; "
                    "dashed: the course's.",
            "same": "Right: your robot drives 0.6 m forward, slides 0.6 m to the left, turns a quarter turn on the spot "
                    "and drives 0.6 m forward, to (−1.2, 0.6).",
            "other": "Your robot ends at {at} after turning {t} in all, and the course's at (−1.2, 0.6) after turning "
                     "90°. The first part where yours goes another way: {leg}.",
            "legs": ("driving forward", "the slide to the left", "the quarter turn", "driving forward again"),
            "off": "Part of your route lies outside the picture.",
            "none": "Your `wheel_speeds` stops with an error, takes too long or gives something other than four "
                    "numbers: there is nothing to draw yet."},
    },
    "nl": {
        "radius": {
            "title": "Je draaicirkels",
            "head": "De halve cirkel van het midden van de achteras bij het keren, vanaf de oorsprong met de neus "
                    "omhoog, bij een stuurhoek van 35°, 30° en 20°, met je `turning_radius`. Blauw: de jouwe; "
                    "gestreept: die van de course.",
            "same": "Goed: bij 35° rijdt het midden van de achteras een cirkel met een straal van 3,86 m, bij 30° een "
                    "van 4,68 m en bij 20° een van 7,42 m. Hoe kleiner de stuurhoek, hoe wijder de bocht.",
            "other": "Je cirkels wijken af: bij 35° is je straal {r} m, en de straal van de course 3,86 m.",
            "off": "Een deel van je cirkels valt buiten het plaatje.",
            "none": "Je `turning_radius` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt "
                    "nog niets te tekenen."},
        "angles": {
            "title": "Je voorwielen",
            "head": "De auto van boven in een bocht met een straal van 5 m, met de voorwielen onder de hoeken uit je "
                    "`ackermann_angles`, en de assen doorgetrokken tot de lijn van de achteras. Blauw: de jouwe; "
                    "gestreept: de assen van de course, door het middelpunt.",
            "same": "Goed: het binnenste wiel draait 32,7° en het buitenste 25,0°, en beide assen raken de lijn van de "
                    "achteras in het middelpunt, 5 m links van het midden van de auto.",
            "other": "Je wielen draaien {a} en {b}: de assen kruisen de lijn van de achteras {p} en {q} links van het "
                     "midden van de auto, en niet allebei op 5 m.",
            "parallel": "Je wielen draaien {a} en {b}: een as onder 0° loopt evenwijdig aan de achteras en raakt de lijn nooit.",
            "meters": "op {d} m",
            "off": "Een deel van je assen valt buiten het plaatje.",
            "none": "Je `ackermann_angles` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: "
                    "er valt nog niets te tekenen."},
        "wheels": {
            "title": "Je wielsnelheden",
            "head": "De mecanumrobot rijdt vier stukken van twee seconden met de wielsnelheden uit je `wheel_speeds`: "
                    "vooruit, opzij naar links, een kwartslag naar links, en weer vooruit. Blauw: de jouwe; "
                    "gestreept: die van de course.",
            "same": "Goed: je robot rijdt 0,6 m vooruit, schuift 0,6 m naar links, draait een kwartslag op de plek en "
                    "rijdt 0,6 m vooruit, naar (−1,2; 0,6).",
            "other": "Je robot eindigt op {at} na in totaal {t} te draaien, en de robot van de course op (−1,2; 0,6) "
                     "na 90°. Het eerste stuk waar de jouwe een andere kant op gaat: {leg}.",
            "legs": ("vooruit", "opzij naar links", "de kwartslag", "weer vooruit"),
            "off": "Een deel van je route valt buiten het plaatje.",
            "none": "Je `wheel_speeds` stopt met een fout, duurt te lang of geeft iets anders dan vier getallen: er "
                    "valt nog niets te tekenen."},
    },
}

_RAD_X, _RAD_Y = (-15.5, 1.5), (-1.0, 8.5)


def _inside(xs, ys, box_x, box_y) -> bool:
    return all(box_x[0] <= a <= box_x[1] and box_y[0] <= b <= box_y[1] for a, b in zip(xs, ys))


def _half_circle(r: float) -> tuple:
    """The U-turn of the middle of the rear axle on a circle of radius r: from the origin facing up, to the left."""
    return _arc(-r, 0.0, r, 0, 180)


def radius_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["radius"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [_number(fn(WHEELBASE, a)) for a in ANGLES])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    p = chart.Panel(_RAD_X, _RAD_Y, xticks=[-15, -10, -5, 0], yticks=[0, 2, 4, 6, 8], xlabel="x (m)",
                    ylabel="y (m)")
    off = False
    for a in ANGLES:
        xs, ys = _half_circle(turning_radius(WHEELBASE, a))
        p.line(xs, ys, "ink-3", 1.4, dashed=True)
    for a, r in zip(ANGLES, got):
        if abs(r) > 100:
            off = True
            continue
        xs, ys = _half_circle(r)
        p.line(xs, ys, "pred", 2.4)
        off = off or not _inside(xs, ys, _RAD_X, _RAD_Y)
    for a in ANGLES:
        r = turning_radius(WHEELBASE, a)
        p.text(-2 * r, -0.6, deg(a, lang).replace(",0°", "°").replace(".0°", "°"), "ink-3", halo=True)
    p.points([0], [0], "ink-3", r=4, hollow=True)
    right = all(math.isclose(g, turning_radius(WHEELBASE, a), rel_tol=1e-6) for g, a in zip(got, ANGLES))
    say = w["same"] if right else w["other"].format(r=num(got[0], lang))
    if off:
        say += " " + w["off"]
    body = head + _plot([p], w["title"], lang, height=_height(_RAD_X, _RAD_Y)) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


_ANG_X, _ANG_Y = (-6.6, 1.6), (-0.9, 3.9)


def _axle_line(p: chart.Panel, side: int, angle: float, role: str, width: float, dashed: bool) -> None:
    """The axle of a front wheel, from the wheel to where it crosses the line of the rear axle, or to the edge."""
    x0 = side * TRACK / 2
    d = crossing(angle, side)
    if d is None:
        p.line([x0, _ANG_X[0]], [WHEELBASE, WHEELBASE], role, width, dashed=dashed)
        return
    p.line([x0, -d], [WHEELBASE, 0.0], role, width, dashed=dashed)


def angles_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["angles"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: _numbers(fn(5.0, WHEELBASE, TRACK), 2))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    inner, outer = got
    want = ackermann_angles(5.0, WHEELBASE, TRACK)
    p = chart.Panel(_ANG_X, _ANG_Y, xticks=[-6, -4, -2, 0], yticks=[0, 1, 2, 3], xlabel="x (m)", ylabel="y (m)")
    p.line([_ANG_X[0], TRACK / 2], [0, 0], "ink-3", 1.2)
    for side, a in ((-1, want[0]), (1, want[1])):
        _axle_line(p, side, a, "ink-3", 1.2, True)
    for side, a in ((-1, inner), (1, outer)):
        _axle_line(p, side, a, "pred", 1.6, False)
    _car(p, None, None)
    for side, a in ((-1, inner), (1, outer)):
        _wheel(p, side * TRACK / 2, WHEELBASE, a, "pred", 5.0)
    ds = [crossing(inner, -1), crossing(outer, 1)]
    p.points([-d for d in ds if d is not None and abs(d) < 50], [0.0 for d in ds if d is not None and abs(d) < 50],
             "pred", r=4)
    p.points([-5.0], [0.0], "ink-3", r=4.5, hollow=True)
    right = all(math.isclose(g, v, rel_tol=1e-6) for g, v in zip(got, want))
    off = any(d is None or not (-_ANG_X[1] <= d <= -_ANG_X[0]) for d in ds)
    if right:
        say = w["same"]
    else:
        if any(d is None for d in ds):
            say = w["parallel"].format(a=deg(inner, lang), b=deg(outer, lang))
        else:
            at = [w["meters"].format(d=num(d, lang)) for d in ds]
            say = w["other"].format(a=deg(inner, lang), b=deg(outer, lang), p=at[0], q=at[1])
    if off:
        say += " " + w["off"]
    body = head + _plot([p], w["title"], lang, height=_height(_ANG_X, _ANG_Y)) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def route(speeds_of, start=START) -> list:
    """The poses (x, y, heading) of the mecanum robot along LEGS, with the four wheel speeds speeds_of gives for each
    part: one list of poses for each part, from Euler steps of ROUTE_DT. None if a pose stops being a number."""
    n = round(LEG_SECONDS / ROUTE_DT)
    legs, pose = [], start
    for leg, speeds in zip(LEGS, speeds_of):
        vx, vy, omega = motion(speeds)
        poses = [pose]
        for _ in range(n):
            x, y, h = poses[-1]
            nxt = (x + (vx * math.cos(h) - vy * math.sin(h)) * ROUTE_DT,
                   y + (vx * math.sin(h) + vy * math.cos(h)) * ROUTE_DT, h + omega * ROUTE_DT)
            if not all(math.isfinite(c) and abs(c) < 1e6 for c in nxt):
                return None
            poses.append(nxt)
        legs.append(poses)
        pose = poses[-1]
    return legs


def _outline(p: chart.Panel, pose, role: str, width: float, dashed: bool = False) -> None:
    """The mecanum robot as a small rectangle at pose, with a short line in the direction it faces."""
    x, y, h = pose
    f, s = (math.cos(h), math.sin(h)), (-math.sin(h), math.cos(h))
    corners = [(x + a * 0.15 * f[0] + b * 0.11 * s[0], y + a * 0.15 * f[1] + b * 0.11 * s[1])
               for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1), (1, 1))]
    p.line([c[0] for c in corners], [c[1] for c in corners], role, width, dashed=dashed)
    p.line([x, x + 0.13 * f[0]], [y, y + 0.13 * f[1]], role, width + 0.6)


_ROUTE_X, _ROUTE_Y = (-1.6, 0.5), (-0.35, 1.0)


def _same_leg(a: list, b: list) -> bool:
    return all(math.isclose(u, v, rel_tol=1e-6, abs_tol=1e-9) for pa, pb in zip(a, b) for u, v in zip(pa, pb))


def wheels_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["wheels"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [_numbers(fn(*leg), 4) for leg in LEGS])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    mine = route(got)
    if mine is None:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    course = route([wheel_speeds(*leg) for leg in LEGS])
    p = chart.Panel(_ROUTE_X, _ROUTE_Y, xticks=[-1.5, -1, -0.5, 0, 0.5], yticks=[0, 0.5, 1], xlabel="x (m)",
                    ylabel="y (m)")
    for poses in course:
        p.line([a[0] for a in poses], [a[1] for a in poses], "ink-3", 1.4, dashed=True)
        _outline(p, poses[-1], "ink-3", 1.2, dashed=True)
    _outline(p, START, "ink-3", 1.2)
    off = False
    for poses in mine:
        xs, ys = [a[0] for a in poses], [a[1] for a in poses]
        p.line(xs, ys, "pred", 2.4)
        _outline(p, poses[-1], "pred", 1.8)
        off = off or not _inside(xs, ys, _ROUTE_X, _ROUTE_Y)
    end, turned = mine[-1][-1], math.degrees(mine[-1][-1][2] - START[2])
    right = all(_same_leg(a, b) for a, b in zip(mine, course))
    if right:
        say = w["same"]
    else:
        first = next((i for i, (a, b) in enumerate(zip(mine, course)) if not _same_leg(a, b)), 0)
        say = w["other"].format(at=_point(end[0], end[1], lang), t=deg(turned, lang), leg=w["legs"][first])
    if off:
        say += " " + w["off"]
    body = head + _plot([p], w["title"], lang, height=_height(_ROUTE_X, _ROUTE_Y)) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "gap" is the choice question at the end.
REQUIRED = ["radius", "angles", "wheels", "gap"]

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
    """A value the way code writes it, as code, with numbers rounded to four decimals: `3.856`, `(32.7352, 24.9628)`,
    `[-0.3, 0.3, 0.3, -0.3]`."""
    if isinstance(v, np.ndarray) and v.ndim == 1 and v.dtype != bool and len(v) <= 6:
        v = [float(x) for x in v]
    if isinstance(v, (bool, np.bool_)) or v is None:
        out = repr(bool(v)) if v is not None else "None"
    elif isinstance(v, (int, float, np.integer, np.floating)):
        out = _short(v) if math.isfinite(float(v)) else repr(float(v))
    elif isinstance(v, (tuple, list)) and len(v) <= 6 and all(
            isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, (bool, np.bool_)) for x in v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(float(x)) for x in v)
        out = f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    else:
        out = repr(v)
        out = out if len(out) <= 120 else out[:120] + "…"
    return "`" + out.replace("`", "'") + "`"


# exercise 1: turning_radius, for the car of the guess first, then other cars
RADIUS_CASES = [(2.7, 35.0), (2.7, 20.0), (2.7, 30.0), (3.0, 25.0), (0.4, 45.0), (2.5, 10.0), (1.0, 60.0)]
_R_START = ("import numpy as np\n\n\n"
            "def turning_radius(wheelbase, steer):\n"
            "    # steer: the steering angle, in degrees\n"
            "    return ...\n")


def _r(body: str = "wheelbase / np.tan(np.radians(steer))") -> str:
    return _R_START.replace("return ...", f"return {body}")


_R = _r()
_R_NO_RADIANS = _r("wheelbase / np.tan(steer)")
_R_SIN = _r("wheelbase / np.sin(np.radians(steer))")
_R_TIMES = _r("wheelbase * np.tan(np.radians(steer))")
_R_DEGREES = _r("wheelbase / np.tan(np.degrees(steer))")

# exercise 2: ackermann_angles, at a radius of 5 m first, then other turns and cars
ANGLES_CASES = [(5.0, 2.7, 1.6), (3.856, 2.7, 1.6), (10.0, 2.7, 1.6), (8.0, 2.7, 1.6), (4.0, 3.0, 1.5),
                (1.0, 0.4, 0.3), (20.0, 2.5, 1.6)]
_A_START = ("import numpy as np\n\n\n"
            "def ackermann_angles(radius, wheelbase, track):\n"
            "    # both angles in degrees\n"
            "    inner = ...\n"
            "    outer = ...\n"
            "    return inner, outer\n")


def _a(inner: str = "np.degrees(np.arctan(wheelbase / (radius - track / 2)))",
       outer: str = "np.degrees(np.arctan(wheelbase / (radius + track / 2)))") -> str:
    return _A_START.replace("inner = ...", f"inner = {inner}").replace("outer = ...", f"outer = {outer}")


_A = _a()
_A_SWAPPED = _a(inner="np.degrees(np.arctan(wheelbase / (radius + track / 2)))",
                outer="np.degrees(np.arctan(wheelbase / (radius - track / 2)))")
_A_SAME = _a(inner="np.degrees(np.arctan(wheelbase / radius))", outer="np.degrees(np.arctan(wheelbase / radius))")
_A_RADIANS = _a(inner="np.arctan(wheelbase / (radius - track / 2))", outer="np.arctan(wheelbase / (radius + track / 2))")
_A_FULL = _a(inner="np.degrees(np.arctan(wheelbase / (radius - track)))",
             outer="np.degrees(np.arctan(wheelbase / (radius + track)))")

# exercise 3: wheel_speeds, a slide to the left first, then other motions; a turn on the spot comes early
WHEELS_CASES = [(0.0, 0.3, 0.0), (0.0, 0.0, 1.0), (0.3, 0.0, 0.0), (0.3, 0.3, 0.0), (0.2, -0.1, 0.5),
                (-0.2, 0.0, 0.0), (0.0, -0.3, 0.0), (0.1, 0.2, -0.4)]
_W_START = ("import numpy as np\n\n\n"
            "def wheel_speeds(vx, vy, omega):\n"
            "    # one row for each wheel: front left, front right, rear left, rear right\n"
            "    M = np.array([\n"
            "        [1, -1, -K],\n"
            "        [1, 1, K],\n"
            "        [...],\n"
            "        [...],\n"
            "    ])\n"
            "    return M @ np.array([vx, vy, omega])\n")


def _w(rear_left: str = "1, 1, -K", rear_right: str = "1, -1, K") -> str:
    return _W_START.replace("[...],\n        [...]", f"[{rear_left}],\n        [{rear_right}]")


_W = _w()
_W_COPIED = _w("1, -1, -K", "1, 1, K")
_W_TURN = _w("1, 1, K", "1, -1, -K")
_W_SWAPPED = _w("1, -1, K", "1, 1, -K")
_W_NO_K = _w("1, 1, -1", "1, -1, 1")

EXERCISES = {
    "radius": FunctionBox(
        name="radius",
        picture=radius_picture,
        function="turning_radius",
        names={},
        start=_R_START,
        solution=_R,
        show=show_value,
        visible=RADIUS_CASES[:1],
        hidden=RADIUS_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-radians", wrong=_R_NO_RADIANS,
                    en="`{call}` gives {got}, and it should give {want}: your `np.tan` gets the angle in degrees, and it works in radians. 35 radians is more than five whole turns. Which function turns degrees into radians?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `np.tan` krijgt de hoek in graden, en `np.tan` rekent in radialen. 35 radialen is meer dan vijf hele rondjes. Welke functie zet graden om in radialen?"),
            Mistake("sin", wrong=_R_SIN,
                    en="`{call}` gives {got}, and it should give {want}: your radius divides by the sine. That gives the distance from the center to the middle of the front axle, the long side of the triangle. The radius runs along the rear axle, next to the angle: which of sine, cosine and tangent has the side across from the angle over the side next to it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je straal deelt door de sinus. Dat geeft de afstand van het middelpunt tot het midden van de vooras, de lange zijde van de driehoek. De straal loopt langs de achteras, naast de hoek: welke van sinus, cosinus en tangens deelt de zijde tegenover de hoek door de zijde ernaast?"),
            Mistake("times", wrong=_R_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: your radius multiplies by the tangent, so a larger steering angle gives a wider circle. The tangent is the wheelbase over the radius: do you multiply or divide to get the radius?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je straal vermenigvuldigt met de tangens, en dan geeft een grotere stuurhoek een wijdere cirkel. De tangens is de wielbasis gedeeld door de straal: vermenigvuldig of deel je om de straal te krijgen?"),
            Mistake("degrees", wrong=_R_DEGREES,
                    en="`{call}` gives {got}, and it should give {want}: your radius turns `steer` with `np.degrees`, which turns radians into degrees, and `steer` is in degrees already. Which of the two turns degrees into radians?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je straal zet `steer` om met `np.degrees`, en `np.degrees` zet radialen om in graden, terwijl `steer` al in graden staat. Welke van de twee zet graden om in radialen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the radius: the wheelbase divided by the tangent of the steering angle.",
                      "nl": "Vervang de `...` door de straal: de wielbasis gedeeld door de tangens van de stuurhoek."},
            "arguments": {"en": "The check calls `{call}`, with a wheelbase and a steering angle, and the `def` line of your function has another number of names between its parentheses. Can you keep `(wheelbase, steer)`?",
                          "nl": "De check roept `{call}` aan, met een wielbasis en een stuurhoek, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(wheelbase, steer)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function divide `wheelbase` by `np.tan` of the angle in radians?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je functie `wheelbase` door `np.tan` van de hoek in radialen?"},
            "almost": {"en": "Right for the car of the guess. But `{call}` gives {got}, and it should give {want}. Does your function use the `wheelbase` and `steer` it gets?",
                       "nl": "Goed voor de auto van de gok. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `wheelbase` en `steer` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still start its last line with `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right: at 35°, the middle of the rear axle of the car drives a circle with a radius of 3.86 m. At 20°, the circle has a radius of 7.42 m: the smaller the steering angle, the wider the turn.",
                        "nl": "Goed: bij 35° rijdt het midden van de achteras van de auto een cirkel met een straal van 3,86 m. Bij 20° heeft de cirkel een straal van 7,42 m: hoe kleiner de stuurhoek, hoe wijder de bocht."},
        },
    ),
    "angles": FunctionBox(
        name="angles",
        picture=angles_picture,
        function="ackermann_angles",
        names={},
        start=_A_START,
        solution=_A,
        show=show_value,
        visible=ANGLES_CASES[:1],
        hidden=ANGLES_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_A_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your `inner` is smaller than your `outer`. The inner wheel is closer to the center, so it turns more: which of the two is `radius - track / 2` from the center?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `inner` is kleiner dan je `outer`. Het binnenste wiel staat dichter bij het middelpunt en draait verder: welke van de twee staat `radius - track / 2` van het middelpunt?"),
            Mistake("same", wrong=_A_SAME,
                    en="`{call}` gives {got}, and it should give {want}: your two wheels turn equally far, as if both sat in the middle of the front axle. Then their axles point at two different centers, and the tires scrub. How far is each wheel from the middle of the car?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je twee wielen draaien even ver, alsof allebei in het midden van de vooras staan. Dan wijzen de assen naar twee verschillende middelpunten, en de banden schuren. Hoe ver staat elk wiel van het midden van de auto?"),
            Mistake("radians", wrong=_A_RADIANS,
                    en="`{call}` gives {got}, and it should give {want}: your angles are in radians, since `np.arctan` gives radians. The check wants degrees: which function turns radians into degrees?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je hoeken staan in radialen, want `np.arctan` geeft radialen. De check wil graden: welke functie zet radialen om in graden?"),
            Mistake("full-track", wrong=_A_FULL,
                    en="`{call}` gives {got}, and it should give {want}: your wheels sit a whole `track` from the middle of the car. The track is the distance from the left wheel to the right one: how far is one wheel from the middle?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je wielen staan een hele `track` van het midden van de auto. De spoorbreedte is de afstand van het linkerwiel tot het rechter: hoe ver staat één wiel van het midden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the angle of the inner and of the outer front wheel, in degrees.",
                      "nl": "Vervang de twee keer `...`: de hoek van het binnenste en van het buitenste voorwiel, in graden."},
            "arguments": {"en": "The check calls `{call}`, with a radius, a wheelbase and a track, and the `def` line of your function has another number of names between its parentheses. Can you keep `(radius, wheelbase, track)`?",
                          "nl": "De check roept `{call}` aan, met een straal, een wielbasis en een spoorbreedte, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(radius, wheelbase, track)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `inner` the arctangent of `wheelbase / (radius - track / 2)`, and `outer` the same with `+`, both turned into degrees?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `inner` de arctangens van `wheelbase / (radius - track / 2)`, en `outer` hetzelfde met `+`, allebei omgezet in graden?"},
            "almost": {"en": "Right for a radius of 5 m. But `{call}` gives {got}, and it should give {want}. Does your function use the `radius`, `wheelbase` and `track` it gets?",
                       "nl": "Goed voor een straal van 5 m. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `radius`, `wheelbase` en `track` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two angles. Does it still end with `return inner, outer`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee hoeken zijn. Eindigt je functie nog met `return inner, outer`?"},
            "correct": {"en": "Right: at a radius of 5 m, the inner front wheel turns 32.7° and the outer one 25.0°, and both axles point at the center. At the tightest turn of the car (3.86 m), the inner wheel turns 41.5° and the outer one 30.1°.",
                        "nl": "Goed: bij een straal van 5 m draait het binnenste voorwiel 32,7° en het buitenste 25,0°, en beide assen wijzen naar het middelpunt. In de krapste bocht van de auto (3,86 m) draait het binnenste wiel 41,5° en het buitenste 30,1°."},
        },
    ),
    "wheels": FunctionBox(
        name="wheels",
        picture=wheels_picture,
        function="wheel_speeds",
        names={"K": K},
        start=_W_START,
        solution=_W,
        show=show_value,
        visible=WHEELS_CASES[:1],
        hidden=WHEELS_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("copied", wrong=_W_COPIED,
                    en="`{call}` gives {got}, and it should give {want}: your rear wheels do what the front wheels do. In a slide to the left, the robot turns instead: its left wheels go backward and its right wheels forward. The rear left wheel pushes forward and to the left: which front wheel pushes that way too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je achterwielen doen wat de voorwielen doen. Bij opzij schuiven naar links draait de robot dan: de linkerwielen gaan achteruit en de rechterwielen vooruit. Het wiel linksachter duwt naar voren en naar links: welk voorwiel duwt ook zo?"),
            Mistake("turn-sign", wrong=_W_TURN,
                    en="`{call}` gives {got}, and it should give {want}: in a turn, your rear wheels go the wrong way. To turn left, the wheels on the left turn backward and the wheels on the right forward, as in a differential drive: which sign does `K` get on the left?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij een draai gaan je achterwielen de verkeerde kant op. Voor een draai naar links draaien de wielen links achteruit en de wielen rechts vooruit, net als bij een differential drive: welk teken krijgt `K` aan de linkerkant?"),
            Mistake("swapped", wrong=_W_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your rows of the rear left and the rear right wheel are swapped. The rows go front left, front right, rear left, rear right: which pushes forward and to the left, and which side is it on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je rijen van het wiel linksachter en rechtsachter staan omgewisseld. De rijen gaan linksvoor, rechtsvoor, linksachter, rechtsachter: welk wiel duwt naar voren en naar links, en aan welke kant staat het?"),
            Mistake("no-k", wrong=_W_NO_K,
                    en="`{call}` gives {got}, and it should give {want}: your rear wheels turn at `omega` itself, and the front ones at `K` times `omega`. For a turn, every wheel needs `K` times `omega`, with its own sign: what goes in the last place of each rear row?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je achterwielen draaien met `omega` zelf, en de voorwielen met `K` keer `omega`. Bij een draai heeft elk wiel `K` keer `omega` nodig, met het eigen teken: wat hoort er op de laatste plek van elke achterste rij?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...` with the rows of the rear left and the rear right wheel, three numbers each.",
                      "nl": "Vervang de twee keer `...` door de rijen van het wiel linksachter en rechtsachter, elk drie getallen."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(vx, vy, omega)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(vx, vy, omega)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each rear row start with `1`, get `1` or `-1` for `vy` by the way the wheel pushes, and `-K` on the left and `K` on the right?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Begint elke achterste rij met `1`, krijgt `vy` een `1` of `-1` naar de kant waar het wiel heen duwt, en `-K` links en `K` rechts?"},
            "almost": {"en": "Right for the slide to the left. But `{call}` gives {got}, and it should give {want}. Does your matrix still have four rows of three numbers, and does your function use the `vx`, `vy` and `omega` it gets?",
                       "nl": "Goed voor opzij schuiven naar links. Maar `{call}` geeft {got}, en het moet {want} zijn. Heeft je matrix nog vier rijen van drie getallen, en gebruikt je functie de `vx`, `vy` en `omega` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give four speeds. Does it still end with `return M @ np.array([vx, vy, omega])`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet vier snelheden zijn. Eindigt je functie nog met `return M @ np.array([vx, vy, omega])`?"},
            "correct": {"en": "Right: to slide to the left at 0.3 m/s, the front left and the rear right wheel turn backward at 0.3 m/s, and the other two forward. To turn on the spot at 1 radian per second, the left wheels turn backward at 0.35 m/s and the right ones forward.",
                        "nl": "Goed: om op 0,3 m/s naar links te schuiven, draaien linksvoor en rechtsachter op 0,3 m/s achteruit, en de andere twee vooruit. Voor een draai op de plek van 1 radiaal per seconde draaien de linkerwielen op 0,35 m/s achteruit en de rechterwielen vooruit."},
        },
    ),
}

CASES = [
    ("radius", _R_START, "empty", None),
    ("radius", _R, "correct", None),
    ("radius", _R_NO_RADIANS, "wrong", "no-radians"),
    ("radius", _R_SIN, "wrong", "sin"),
    ("radius", _R_TIMES, "wrong", "times"),
    ("radius", _R_DEGREES, "wrong", "degrees"),
    ("radius", _r("wheelbase / ..."), "wrong", "dots-left"),
    ("radius", "import math\n\n\ndef turning_radius(wheelbase, steer):\n"
               "    return wheelbase * math.cos(math.radians(steer)) / math.sin(math.radians(steer))\n", "correct", None),
    ("radius", "def turning_radius(wheelbase, steer):\n    return 3.856\n", "almost", None),
    ("angles", _A_START, "empty", None),
    ("angles", _A, "correct", None),
    ("angles", _A_SWAPPED, "wrong", "swapped"),
    ("angles", _A_SAME, "wrong", "same"),
    ("angles", _A_RADIANS, "wrong", "radians"),
    ("angles", _A_FULL, "wrong", "full-track"),
    ("angles", _a(outer="..."), "wrong", "dots-left"),
    ("angles", "import math\n\n\ndef ackermann_angles(radius, wheelbase, track):\n"
               "    half = track / 2\n"
               "    return (math.degrees(math.atan2(wheelbase, radius - half)),\n"
               "            math.degrees(math.atan2(wheelbase, radius + half)))\n", "correct", None),
    ("angles", "def ackermann_angles(radius, wheelbase, track):\n    return 32.7352, 24.9628\n", "almost", None),
    ("wheels", _W_START, "empty", None),
    ("wheels", _W, "correct", None),
    ("wheels", _W_COPIED, "wrong", "copied"),
    ("wheels", _W_TURN, "wrong", "turn-sign"),
    ("wheels", _W_SWAPPED, "wrong", "swapped"),
    ("wheels", _W_NO_K, "wrong", "no-k"),
    ("wheels", _w(rear_right="1, -1, ..."), "wrong", "dots-left"),
    ("wheels", "def wheel_speeds(vx, vy, omega):\n"
               "    return [vx - vy - K * omega, vx + vy + K * omega, vx + vy - K * omega, vx - vy + K * omega]\n",
     "correct", None),
    ("wheels", "def wheel_speeds(vx, vy, omega):\n    return [-0.3, 0.3, 0.3, -0.3]\n", "almost", None),
]
