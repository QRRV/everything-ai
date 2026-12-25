# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-car-sensors-maps: how a self-driving car knows where it is, with sensors and an HD map. A
lidar scan, seen from the car, turned and shifted to a pose on the map (to_map), how far the points then lie from the
nearest pole of the map (fit_error), and the pose of a list of guesses at which the scan fits best (best_pose): map
matching. The figures of the idea, the plane over the guessed position, and the pictures of the learner's work. The
street, its poles and the scan are made up."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import yours
from everything_ai.check import FunctionBox, Mistake, same_value as same_outcome

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(np.ndarray):
    """An array that the check's messages write by its name, such as SCAN. The learner's code gets a plain array."""

    def __repr__(self):
        return getattr(self, "name", None) or np.ndarray.__repr__(np.asarray(self))

    def __deepcopy__(self, memo):
        return np.array(self)


def named(v, name: str) -> Named:
    out = np.asarray(v, dtype=float).view(Named)
    out.name = name
    return out


def points_of(*rows) -> Named:
    """Points as rows, which the check's messages write as the code that makes them: np.array([[1.0, 0.0]])."""
    text = "np.array([" + ", ".join("[" + ", ".join(repr(float(v)) for v in row) + "]" for row in rows) + "])"
    return named(np.array(rows, dtype=float), text)


class NamedList(list):
    """A list that the check's messages write by its name, such as GUESSES. The learner's code gets a plain list."""

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return list(self)


# --- the made-up street of the lesson ----------------------------------------------------------------------------------

# The HD map: a straight street along x, with two lanes in the car's direction between curbs at y = -3.5 and 3.5, and
# poles (street lights and signs) on the sidewalks, at y = 5 and y = -5, in meters.
MAP = named([[3, 5], [10, 5], [21, 5], [27, 5], [36, 5],
             [6, -5], [14, -5], [24, -5], [31, -5], [39, -5]], "MAP")
CURB = 3.5
LENGTH = 40

# Where the car really is: x 18, y -1.5 (the right lane), turned 0.1 radians to the left. The lesson never says so
# until the learner finds it.
TRUE_POSE = (18.0, -1.5, 0.1)

# The first guess: x and y from GPS, 3.5 m off and in the other lane, and the heading from the compass.
GUESS = (20.5, 1.0, 0.2)

# What the lidar sees: the seven poles within 15 m, as rows (x, y) seen from the car, x forward and y to the left,
# rounded to centimeters, with a few centimeters of noise.
SCAN = named([[-7.29, 7.24], [3.62, 6.19], [9.63, 5.58], [-12.31, -2.29],
              [-4.32, -3.05], [5.59, -4.08], [12.59, -4.8]], "SCAN")
RANGE = 15


def rotation(heading):
    return np.array([[np.cos(heading), -np.sin(heading)],
                     [np.sin(heading), np.cos(heading)]])


def to_map(scan, pose):
    """The scan, seen from the car, on the map: turned by the heading of the pose and shifted to its x and y."""
    x, y, heading = pose
    R = rotation(heading)
    turned = scan @ R.T
    return turned + np.array([x, y])


def fit_error(points, landmarks):
    """How far the points lie from the map: for each point the distance to the nearest landmark, and their mean."""
    nearest = []
    for p in points:
        gaps = np.linalg.norm(landmarks - p, axis=1)
        nearest.append(gaps.min())
    return np.mean(nearest)


def best_pose(scan, landmarks, guesses):
    """The guess at which the scan, turned and shifted to it, fits the map best."""
    errors = []
    for pose in guesses:
        errors.append(fit_error(to_map(scan, pose), landmarks))
    return guesses[np.argmin(errors)]


AT_GUESS = named(to_map(SCAN, GUESS), "AT_GUESS")   # the scan on the map at the first guess: what exercise 1 gives

# The guesses of exercise 3: every half meter up to 3 m around the first guess, each way, and five headings.
STEPS_M = tuple(round(d * 0.5, 1) for d in range(-6, 7))
STEPS_TURN = (-0.2, -0.1, 0.0, 0.1, 0.2)
GUESSES = NamedList((round(GUESS[0] + dx, 2), round(GUESS[1] + dy, 2), round(GUESS[2] + dh, 2))
                    for dx in STEPS_M for dy in STEPS_M for dh in STEPS_TURN)
GUESSES.name = "GUESSES"


# --- the plane: drag the guessed position, with the heading already right ---------------------------------------------

XS = tuple(round(15 + 0.5 * i, 1) for i in range(13))     # 15 to 21 m
YS = tuple(round(-3.5 + 0.5 * i, 1) for i in range(11))   # -3.5 to 1.5 m
START_PLACE = (20.5, 1.0)
CLOSE = 0.5   # a point within half a meter of a pole counts as on it


def place_error(x, y) -> float:
    return float(fit_error(to_map(SCAN, (x, y, TRUE_POSE[2])), MAP))


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    near = [p for p in np.asarray(MAP) if np.linalg.norm(p - np.array(TRUE_POSE[:2])) <= RANGE]
    errors = sorted((float(fit_error(to_map(SCAN, g), MAP)), g) for g in GUESSES)
    return {"poles": len(MAP), "seen": len(near), "points": len(SCAN),
            "gps_off": round(math.dist(GUESS[:2], TRUE_POSE[:2]), 2),
            "error_guess": round(float(fit_error(AT_GUESS, MAP)), 2),
            "error_true": round(float(fit_error(to_map(SCAN, TRUE_POSE), MAP)), 3),
            "guesses": len(GUESSES),
            "best": best_pose(SCAN, MAP, GUESSES),
            "second": (round(errors[1][0], 2), errors[1][1]),
            "plane_start": round(place_error(*START_PLACE), 2),
            "plane_best": min(((round(place_error(x, y), 3), (x, y)) for x in XS for y in YS)),
            "far_turn": round(20 * 0.1, 1)}


def example_lines() -> list:
    """What the worked example prints: how far each scan point lands from its pole, as x and y, and as a distance."""
    poles = np.array([[10.0, 5.0], [14.0, -5.0]])
    seen = np.array([[-8.0, 6.5], [-4.0, -3.5]]) + np.array([18.5, -0.5])
    return [str(seen - poles), str(np.round(np.linalg.norm(seen - poles, axis=1), 2))]


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 5.75, 6, 0.25; a decimal comma in Dutch."""
    x = float(x)
    out = f"{round(x, digits) + 0.0:g}"
    out = "0" if out == "-0" else out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def big(n: int, lang: str) -> str:
    """A whole number with its thousands marked: 24,000 in English, 24.000 in Dutch."""
    out = f"{int(n):,}"
    return out.replace(",", ".") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(w_: float, h_: float, alt: str, body: str) -> str:
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{round(w_)}px)"><svg viewBox="0 0 {round(w_)} {round(h_)}" aria-hidden="true" '
            f'style="width:100%;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{body}'
            f'</svg></figure>')


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "") -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    return f'<text x="{round(x, 1)}" y="{round(y, 1)}" style="{style}">{html.escape(s)}</text>'


def _box(x0, y0, x1, y1, fill: str, line: str = "", dashed: bool = False) -> str:
    style = f"fill:var(--ea-{fill})" if fill else "fill:none"
    if line:
        style += f";stroke:var(--ea-{line});stroke-width:1"
        style += ";stroke-dasharray:4 3" if dashed else ""
    return (f'<rect x="{round(x0, 1)}" y="{round(y0, 1)}" width="{round(max(x1 - x0, 0), 1)}" '
            f'height="{round(y1 - y0, 1)}" style="{style}"/>')


def _dot(x, y, r: float, fill: str = "ink", line: str = "") -> str:
    style = f"fill:var(--ea-{fill})" if fill else "fill:none"
    style += f";stroke:var(--ea-{line});stroke-width:1.2" if line else ""
    style += ";stroke-dasharray:3 2" if line and not fill else ""
    return f'<circle cx="{round(x, 1)}" cy="{round(y, 1)}" r="{r}" style="{style}"/>'


def _line(x0, y0, x1, y1, role: str = "ink-3", dashed: bool = False, width: float = 1) -> str:
    style = f"stroke:var(--ea-{role});stroke-width:{width}"
    style += ";stroke-dasharray:4 3" if dashed else ""
    return f'<path d="M{round(x0, 1)},{round(y0, 1)}L{round(x1, 1)},{round(y1, 1)}" style="{style}"/>'


def _arrow(x, y, heading: float, length: float, role: str, width: float = 2, dashed: bool = False) -> str:
    """An arrow from (x, y) in the picture, `length` px long, in the direction `heading`: 0 to the right, π / 2 up."""
    c, s = math.cos(heading), math.sin(heading)
    x1, y1 = x + length * c, y - length * s
    head = ""
    for side in (-1, 1):
        a = heading + math.pi + side * 0.45
        head += _line(x1, y1, x1 + 7 * math.cos(a), y1 - 7 * math.sin(a), role, width=width)
    return _line(x, y, x1, y1, role, dashed, width) + head


def _ticks(x0: float, y0: float, per_m: float, top: float, step: float, label: str, lang: str) -> str:
    out = ""
    v = 0.0
    while v <= top + 1e-9:
        x = x0 + per_m * v
        out += _line(x, y0, x, y0 + 4)
        out += _text(x, y0 + 16, num(v, lang), 11, "ink-3", "middle")
        v += step
    return out + _text(x0 + per_m * top, y0 + 30, label, 11, "ink-3", "end")


# --- drawing the street ------------------------------------------------------------------------------------------------

PX = 8       # pixels per meter
MX0 = 5      # where x = 0 m of the map is in the picture
TOP_Y = 8    # the street is drawn from y = 8 m at the top
STREET_H = PX * 15   # down to y = -7 m


def _mx(x: float) -> float:
    return MX0 + PX * x


def _my(y: float, top: float) -> float:
    return top + PX * (TOP_Y - y)


def _street(top: float, poles: bool = True) -> str:
    """The HD map: the curbs, the line between the two lanes, and the poles as filled dots."""
    body = _line(_mx(0), _my(CURB, top), _mx(LENGTH), _my(CURB, top), "ink-3")
    body += _line(_mx(0), _my(-CURB, top), _mx(LENGTH), _my(-CURB, top), "ink-3")
    body += _line(_mx(0), _my(0, top), _mx(LENGTH), _my(0, top), "ink-3", dashed=True)
    if poles:
        for x, y in np.asarray(MAP):
            body += _dot(_mx(x), _my(y, top), 3.5, "ink")
    return body


def _ring(x, y, top: float, role: str, dashed: bool = False, r: float = 5.5) -> str:
    """A point of the scan: an open circle around where it lands on the map."""
    style = f"fill:none;stroke:var(--ea-{role});stroke-width:1.4" + (";stroke-dasharray:3 2" if dashed else "")
    return f'<circle cx="{round(_mx(x), 1)}" cy="{round(_my(y, top), 1)}" r="{r}" style="{style}"/>'


def _car(x: float, y: float, heading: float, top: float, role: str, dashed: bool = False) -> str:
    """The car seen from above, 4.5 m long and 1.8 m wide, with a line from its middle to its nose."""
    c, s = math.cos(heading), math.sin(heading)
    corners = [(-2.25, -0.9), (2.25, -0.9), (2.25, 0.9), (-2.25, 0.9)]
    pts = " ".join(f"{round(_mx(x + c * a - s * b), 1)},{round(_my(y + s * a + c * b, top), 1)}" for a, b in corners)
    style = f"fill:none;stroke:var(--ea-{role});stroke-width:1.5" + (";stroke-dasharray:4 3" if dashed else "")
    nose = _line(_mx(x), _my(y, top), _mx(x + c * 2.25), _my(y + s * 2.25, top), role, dashed, 1.5)
    return f'<polygon points="{pts}" style="{style}"/>' + nose


def _scan_on(pose, top: float, role: str, dashed: bool = False) -> str:
    return "".join(_ring(px_, py_, top, role, dashed) for px_, py_ in to_map(np.asarray(SCAN), pose))


def _gaps(points, top: float, role: str = "ink-3") -> str:
    """A thin line from each point to the nearest pole."""
    body = ""
    poles = np.asarray(MAP)
    for p in np.asarray(points):
        q = poles[int(np.argmin(np.linalg.norm(poles - p, axis=1)))]
        body += _line(_mx(p[0]), _my(p[1], top), _mx(q[0]), _my(q[1], top), role)
    return body


def _meters(top: float, lang: str) -> str:
    """Marks along the bottom of the street every 10 m."""
    body = ""
    for v in range(0, LENGTH + 1, 10):
        anchor = "start" if v == 0 else "end" if v == LENGTH else "middle"
        body += _line(_mx(v), top + STREET_H, _mx(v), top + STREET_H + 4)
        body += _text(_mx(v) - (2 if v == LENGTH else 0), top + STREET_H + 15, f"{v} m", 11, "ink-3", anchor)
    return body


def one(x: float, lang: str) -> str:
    """A number with one decimal: 20.5, 1.0, −1.5; a decimal comma in Dutch."""
    out = f"{float(x) + 0.0:.1f}".replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"sensors_alt": "Three sensors of a self-driving car, seen from above. The camera looks ahead in a wide wedge: good at color, signs and traffic lights, weak at distance, in the dark and in glare. The radar looks far ahead in a narrow beam: good at speed, even in fog and rain, weak at shape. The lidar measures points all around: good at distance, to centimeters, weak at color and in heavy rain and snow.",
           "sensors": [("camera", "good: color, signs, traffic lights", "weak: distance, dark, glare"),
                       ("radar", "good: speed, even in fog and rain", "weak: shape and size"),
                       ("lidar", "good: distance all around, to cm", "weak: color, heavy rain and snow")],
           "sensors_key": "Each sensor seen from above, from a car driving to the right.",
           "match_alt": "Map matching in three panels. One: the HD map of a straight street, with two curbs, a dashed line between two lanes and ten poles. Two: the lidar scan, seven points seen from the car, which sits in the middle and points to the right. Three: the scan placed on the map. Dashed, at the GPS guess, the points lie meters away from the poles; solid, turned and shifted to the right place, every point lies on a pole.",
           "panels": ["The HD map: curbs, lanes and poles", "The lidar scan, seen from the car",
                      "The scan on the map"],
           "match_key": "Filled dots: poles on the map. Open circles: points of the scan. Dashed: placed at the GPS guess; solid: turned and shifted until the points lie on the poles. Made up."},
    "nl": {"sensors_alt": "Drie sensoren van een zelfrijdende auto, van bovenaf. De camera kijkt vooruit in een brede wig: goed in kleur, borden en verkeerslichten, zwak in afstand, in het donker en bij tegenlicht. De radar kijkt ver vooruit in een smalle bundel: goed in snelheid, ook in mist en regen, zwak in vorm. De lidar meet punten rondom: goed in afstand, tot op centimeters, zwak in kleur en bij zware regen en sneeuw.",
           "sensors": [("camera", "goed: kleur, borden, verkeerslichten", "zwak: afstand, donker, tegenlicht"),
                       ("radar", "goed: snelheid, ook in mist en regen", "zwak: vorm en grootte"),
                       ("lidar", "goed: afstand rondom, tot op cm", "zwak: kleur, zware regen en sneeuw")],
           "sensors_key": "Elke sensor van bovenaf, op een auto met de neus naar rechts.",
           "match_alt": "Map matching in drie stukken. Eén: de HD map van een rechte straat, met twee stoepranden, een gestreepte lijn tussen twee rijstroken en tien palen. Twee: de lidarscan, zeven punten gezien vanuit de auto in het midden, met de neus naar rechts. Drie: de scan op de kaart. Gestreept, op de gok van GPS, liggen de punten meters van de palen; doorgetrokken, gedraaid en verschoven naar de goede plek, ligt elk punt op een paal.",
           "panels": ["De HD map: stoepranden, rijstroken en palen", "De lidarscan, gezien vanuit de auto",
                      "De scan op de kaart"],
           "match_key": "Gevulde stippen: palen op de kaart. Open cirkels: punten van de scan. Gestreept: geplaatst op de gok van GPS; doorgetrokken: gedraaid en verschoven tot de punten op de palen liggen. Verzonnen."},
}


def sensors_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body = ""
    for k, (name, good, weak) in enumerate(w["sensors"]):
        y = 8 + k * 54
        cy = y + 22
        body += f'<rect x="10" y="{cy - 6}" width="22" height="12" rx="2" style="fill:none;stroke:var(--ea-ink);stroke-width:1.4"/>'
        if k == 0:
            pts = f"33,{cy} 78,{cy - 24} 78,{cy + 24}"
            body += f'<polygon points="{pts}" style="fill:none;stroke:var(--ea-ink-2);stroke-width:1.2"/>'
        elif k == 1:
            pts = f"33,{cy} 86,{cy - 5} 86,{cy + 5}"
            body += f'<polygon points="{pts}" style="fill:none;stroke:var(--ea-ink-2);stroke-width:1.2"/>'
        else:
            for j in range(16):
                a = 2 * math.pi * j / 16
                body += _dot(21 + 26 * math.cos(a), cy - 22 * math.sin(a), 1.8, "ink-2")
        body += _text(96, y + 12, name, 11, "ink", weight="1")
        body += _text(96, y + 27, good, 11, "ink-2")
        body += _text(96, y + 41, weak, 11, "ink-3")
    return _svg(330, 8 + 3 * 54, w["sensors_alt"], body) + _note(w["sensors_key"])


def match_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body = ""
    step = STREET_H + 26
    for k, label in enumerate(w["panels"]):
        top = 18 + k * step
        body += _text(6, top - 6, f"{k + 1}. {label}", 11, "ink-2", weight="1")
        if k == 0:
            body += _street(top)
        elif k == 1:
            cx = 20.0
            for sx, sy in np.asarray(SCAN):
                body += _line(_mx(cx), _my(0, top), _mx(cx + sx), _my(sy, top), "line")
                body += _ring(cx + sx, sy, top, "ink")
            body += _car(cx, 0, 0, top, "ink-2")
        else:
            body += _street(top)
            body += _scan_on(GUESS, top, "ink-3", dashed=True) + _car(*GUESS, top, "ink-3", dashed=True)
            body += _scan_on(TRUE_POSE, top, "ink") + _car(*TRUE_POSE, top, "ink-2")
    return _svg(330, 18 + 3 * step - 14, w["match_alt"], body) + _note(w["match_key"])


# --- the plane: drag the guessed position ------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "Guess: x {x} m, y {y} m, heading 0.1",
           "error": "points on average {e} m from the nearest pole",
           "alt": "The scan placed at x {x} m, y {y} m, turned 0.1 radians: the points lie on average {e} m from the nearest pole.",
           "key": "Filled dots: poles on the map. Open circles: the scan, placed at the guess. Thin lines: from each point to the nearest pole.",
           "said_far": "At x {x}, y {y}, the points lie on average **{e} m** from the nearest pole: the guess is off.",
           "said_near": "At x {x}, y {y}, the points lie on average **{e} m** from the nearest pole: close, but not yet on them.",
           "said_on": "At x {x}, y {y}, the points lie on average **{e} m** from the nearest pole: every point is on a pole, and this is where the car is."},
    "nl": {"title": "Gok: x {x} m, y {y} m, koers 0,1",
           "error": "punten gemiddeld {e} m van de dichtstbijzijnde paal",
           "alt": "De scan geplaatst op x {x} m, y {y} m, 0,1 radiaal gedraaid: de punten liggen gemiddeld {e} m van de dichtstbijzijnde paal.",
           "key": "Gevulde stippen: palen op de kaart. Open cirkels: de scan, geplaatst op de gok. Dunne lijnen: van elk punt naar de dichtstbijzijnde paal.",
           "said_far": "Op x {x}, y {y} liggen de punten gemiddeld **{e} m** van de dichtstbijzijnde paal: de gok zit ernaast.",
           "said_near": "Op x {x}, y {y} liggen de punten gemiddeld **{e} m** van de dichtstbijzijnde paal: dichtbij, maar nog niet erop.",
           "said_on": "Op x {x}, y {y} liggen de punten gemiddeld **{e} m** van de dichtstbijzijnde paal: elk punt ligt op een paal, en hier staat de auto."},
}


def place_frame(x, y, lang: str):
    """The picture and the sentence under it for the guessed position (x, y), with the heading already right."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    x, y = float(x), float(y)
    pose = (x, y, TRUE_POSE[2])
    e = place_error(x, y)
    xs, ys, es = one(x, lang), one(y, lang), num(e, lang, 2)
    top = 24
    body = _text(6, 13, w["title"].format(x=xs, y=ys), 11, "ink", weight="1")
    body += _street(top) + _gaps(to_map(np.asarray(SCAN), pose), top)
    body += _scan_on(pose, top, "ink-2") + _car(*pose, top, "ink-2")
    body += _meters(top, lang)
    body += _text(6, top + STREET_H + 32, w["error"].format(e=es), 11, "ink-2")
    svg = _svg(330, top + STREET_H + 38, w["alt"].format(x=xs, y=ys, e=es), body) + _note(w["key"])
    said = w["said_on"] if e < 0.1 else w["said_near"] if e <= 1.0 else w["said_far"]
    return svg, said.format(x=xs, y=ys, e=es)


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


def _failed(got) -> bool:
    return got is _STOPPED or got is _SLOW


def _number(v) -> bool:
    """A real number the pictures can draw: an int or float, finite, and not True or False."""
    if not isinstance(v, (int, float, np.integer, np.floating)) or isinstance(v, (bool, np.bool_)):
        return False
    try:
        return math.isfinite(v)
    except OverflowError:   # an int too large for a float
        return False


def same_value(got, want) -> bool:
    """The same numbers, to a billionth, in the same order; a list and a tuple of the same numbers count as the same.
    True and False are not numbers here."""
    if isinstance(want, (list, tuple)):
        return (isinstance(got, (list, tuple)) and len(got) == len(want)
                and all(same_value(g, w) for g, w in zip(got, want)))
    if _number(want):
        return _number(got) and abs(got - want) <= 1e-9 * max(1.0, abs(want))
    return type(got) is type(want) and got == want


def _numbers(v) -> bool:
    return isinstance(v, (list, tuple)) and len(v) > 0 and all(_number(x) for x in v)





PICTURE_TEXT = {
    "en": {
        "to_map": {
            "title": "Your scan on the map",
            "head": "The poles of the map (filled) and the seven points of `SCAN` where your `to_map` puts them for the first guess, `GUESS` (blue); dashed, where they belong for that guess.",
            "none": "Your function gives no points yet: they show here when it does.",
            "odd": "Your `to_map` gives {got}, and it should give the seven points as rows (x, y): an array with the shape `(7, 2)`.",
            "same": "Your `to_map` puts the scan where the first guess says. The points lie about 3.6 m from the poles: GPS put the car 3.5 m off, in the other lane. Exercise 3 finds where the scan fits.",
            "other": "Your points (blue) are not where the first guess puts them (dashed): turned by 0.2 radians, to the left, and then shifted by 20.5 m and 1 m.",
            "almost": "Your points are right for the first guess, but for another pose they land somewhere else than they should. Does your function use the `pose` it gets?",
            "guess": "first guess"},
        "fit_error": {
            "title": "Your distances to the map",
            "head": "The scan at the first guess (open), the poles of the map (filled), and around each point a purple circle as wide as the distance your `fit_error` gives for that point alone; dashed, the right distance.",
            "none": "Your function gives no number yet: the distances show here when it does.",
            "odd": "Your `fit_error` gives {got} for `AT_GUESS`, and a fit error is one number, such as `3.62`.",
            "same": "Your `fit_error` gives 3.62 for `AT_GUESS`: each circle just reaches the nearest pole, and on average the points lie 3.62 m from the map. At the right pose that drops to 0.03 m.",
            "other": "Your `fit_error` gives {mine} for `AT_GUESS`, and the points lie on average 3.62 m from the nearest pole. Where a purple circle passes a pole or stops short of it, the distance of that point is off.",
            "almost": "Your `fit_error` gives 3.62 for all the points together, the right mean, but not for each point alone: a purple circle should just reach the nearest pole.",
            "mean": "yours: {v} m", "right": "right: {v} m"},
        "best_pose": {
            "title": "Your best pose",
            "head": "The poles of the map (filled), the first guess (dashed car), and the scan at the pose your `best_pose` picks out of `GUESSES` (blue), with a purple line from each point to the nearest pole.",
            "none": "Your function gives no pose yet: it shows here when it does.",
            "odd": "Your `best_pose` gives {got}, and it should give one of the guesses: a pose `(x, y, heading)`, such as `(20.5, 1.0, 0.2)`.",
            "same": "Your `best_pose` picks (18.0, −1.5, 0.1): the points lie on average 0.03 m from the poles, where the first guess was 3.62 m off. The car is in the right lane, 2.5 m behind where GPS put it.",
            "other": "Your `best_pose` picks {mine}, and there the points lie on average {e} m from the poles. Another guess fits better (dashed): 0.03 m.",
            "almost": "Your `best_pose` picks the right pose out of `GUESSES`, but not out of other lists of guesses. Does your function look at the `guesses` it gets?",
            "pose": "x {x} m, y {y} m, heading {h}", "right": "best: {v}"},
    },
    "nl": {
        "to_map": {
            "title": "Jouw scan op de kaart",
            "head": "De palen van de kaart (gevuld) en de zeven punten van `SCAN` op de plek van jouw `to_map` bij de eerste gok, `GUESS` (blauw); gestreept, de goede plek bij deze gok.",
            "none": "Je functie geeft nog geen punten: de punten verschijnen hier zodra je functie punten geeft.",
            "odd": "Je `to_map` geeft {got}, en het moeten de zeven punten zijn als rijen (x, y): een array met de vorm `(7, 2)`.",
            "same": "Je `to_map` zet de scan neer waar de eerste gok zegt. De punten liggen zo'n 3,6 m van de palen: GPS zette de auto 3,5 m verkeerd, op de andere rijstrook. Oefening 3 zoekt waar de scan past.",
            "other": "Je punten (blauw) staan niet op de plek van de eerste gok (gestreept): gedraaid met 0,2 radiaal, naar links, en dan verschoven met 20,5 m en 1 m.",
            "almost": "Je punten kloppen voor de eerste gok, en bij een andere pose komen de punten op een verkeerde plek terecht. Gebruikt je functie de `pose` uit de aanroep?",
            "guess": "eerste gok"},
        "fit_error": {
            "title": "Jouw afstanden tot de kaart",
            "head": "De scan bij de eerste gok (open), de palen van de kaart (gevuld), en om elk punt een paarse cirkel zo wijd als de afstand volgens jouw `fit_error` voor dat punt alleen; gestreept, de goede afstand.",
            "none": "Je functie geeft nog geen getal: de afstanden verschijnen hier zodra je functie dat doet.",
            "odd": "Je `fit_error` geeft {got} voor `AT_GUESS`, en een pasfout is één getal, zoals `3.62`.",
            "same": "Je `fit_error` geeft 3,62 voor `AT_GUESS`: elke cirkel reikt net tot de dichtstbijzijnde paal, en gemiddeld liggen de punten 3,62 m van de kaart. Bij de goede pose zakt dat tot 0,03 m.",
            "other": "Je `fit_error` geeft {mine} voor `AT_GUESS`, en de punten liggen gemiddeld 3,62 m van de dichtstbijzijnde paal. Gaat een paarse cirkel voorbij een paal of komt de cirkel er niet bij, dan klopt de afstand van dat punt niet.",
            "almost": "Je `fit_error` geeft 3,62 voor alle punten samen, het goede gemiddelde, en niet voor elk punt apart: een paarse cirkel hoort net tot de dichtstbijzijnde paal te reiken.",
            "mean": "jouw: {v} m", "right": "goed: {v} m"},
        "best_pose": {
            "title": "Jouw beste pose",
            "head": "De palen van de kaart (gevuld), de eerste gok (gestreepte auto), en de scan bij de keuze van jouw `best_pose` uit `GUESSES` (blauw), met een paarse lijn van elk punt naar de dichtstbijzijnde paal.",
            "none": "Je functie geeft nog geen pose: de pose verschijnt hier zodra je functie er een geeft.",
            "odd": "Je `best_pose` geeft {got}, en het moet een van de gokken zijn: een pose `(x, y, heading)`, zoals `(20.5, 1.0, 0.2)`.",
            "same": "Je `best_pose` kiest (18,0, −1,5, 0,1): de punten liggen gemiddeld 0,03 m van de palen, bij de eerste gok was dat 3,62 m. De auto rijdt op de rechterrijstrook, 2,5 m achter de plek van GPS.",
            "other": "Je `best_pose` kiest {mine}, en daar liggen de punten gemiddeld {e} m van de palen. Een andere gok past beter (gestreept): 0,03 m.",
            "almost": "Je `best_pose` kiest de goede pose uit `GUESSES`, en niet uit andere lijsten met gokken. Kijkt je functie naar de `guesses` uit de aanroep?",
            "pose": "x {x} m, y {y} m, koers {h}", "right": "beste: {v}"},
    },
}

OTHER_POSE = (10.0, 0.5, -0.3)                              # a second pose the to_map picture tries without drawing it
FEW_GUESSES = [GUESS, (19.0, 0.0, 0.1)]                     # and a short list the best_pose picture tries: the second fits better


def _plain(v):
    """A NumPy number, or an array with no axes, as the Python number it holds; anything else as it is."""
    if isinstance(v, np.generic) or isinstance(v, np.ndarray) and v.ndim == 0:
        return v.item()
    return v


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _points(v, n: int) -> bool:
    """n points as rows (x, y), finite numbers, as an array or a list of lists."""
    try:
        a = np.asarray(v, dtype=float)
    except (TypeError, ValueError, OverflowError):
        return False
    return a.shape == (n, 2) and bool(np.all(np.isfinite(a)))


def _same_points(got, want) -> bool:
    return _points(got, len(want)) and bool(np.allclose(np.asarray(got, dtype=float), want, rtol=1e-6, atol=1e-9))


def _pose(v) -> bool:
    return (isinstance(v, (tuple, list)) and len(v) == 3 and all(_number(_plain(x)) for x in v)
            and all(abs(float(_plain(x))) < 1e6 for x in v))


def to_map_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["to_map"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    scan = np.asarray(SCAN)
    mine = _call(lambda: (fn(scan.copy(), GUESS), fn(scan.copy(), OTHER_POSE)))
    if _failed(mine):
        return _empty(w)
    got, other = mine
    if not _points(got, len(scan)):
        return _empty(w, w["odd"].format(got=show_value(got)))
    want = to_map(scan, GUESS)
    top = 18
    body = _street(top) + _car(*GUESS, top, "ink-3", dashed=True)
    right = _same_points(got, want)
    if not right:
        body += "".join(_ring(x, y, top, "ink-3", dashed=True) for x, y in want)
    for x, y in np.asarray(got, dtype=float):
        if -2 <= x <= LENGTH + 2 and -9 <= y <= 10:
            body += _ring(x, y, top, "pred")
    body += _meters(top, lang)
    text_ = (w["same"] if _same_points(other, to_map(scan, OTHER_POSE)) else w["almost"]) if right else w["other"]
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, top + STREET_H + 22, w["head"], body) + _note(text_),
                        alt=w["head"])


def fit_error_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["fit_error"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    points, poles = np.asarray(AT_GUESS), np.asarray(MAP)
    mine = _call(lambda: [_plain(fn(points.copy(), poles.copy()))]
                 + [_plain(fn(points[i:i + 1].copy(), poles.copy())) for i in range(len(points))])
    if _failed(mine):
        return _empty(w)
    got, each = mine[0], mine[1:]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    wants = [float(fit_error(points[i:i + 1], poles)) for i in range(len(points))]
    want = float(fit_error(points, poles))
    top = 18
    body = _street(top)
    for (x, y), r_mine, r_want in zip(points, each, wants):
        body += _ring(x, y, top, "ink-2", r=3.5)
        if not same_value(r_mine, r_want):
            body += (f'<circle cx="{round(_mx(x), 1)}" cy="{round(_my(y, top), 1)}" r="{round(PX * r_want, 1)}" '
                     f'style="fill:none;stroke:var(--ea-ink-3);stroke-width:1;stroke-dasharray:4 3"/>')
        if _number(r_mine) and 0 < r_mine <= 20:
            body += (f'<circle cx="{round(_mx(x), 1)}" cy="{round(_my(y, top), 1)}" r="{round(PX * r_mine, 1)}" '
                     f'style="fill:none;stroke:var(--ea-loss);stroke-width:1.4"/>')
    body += _meters(top, lang)
    y0 = top + STREET_H + 34
    body += _text(6, y0, w["mean"].format(v=num(got, lang)), 11, "loss", weight="1")
    if not same_value(got, want):
        body += _text(120, y0, w["right"].format(v=num(want, lang)), 11, "ink-3")
    right = same_value(got, want)
    each_right = all(same_value(a, b) for a, b in zip(each, wants))
    text_ = w["same"] if right and each_right else w["almost"] if right else w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, y0 + 8, w["head"], body) + _note(text_), alt=w["head"])


def best_pose_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["best_pose"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    scan, poles = np.asarray(SCAN), np.asarray(MAP)
    mine = _call(lambda: (fn(scan.copy(), poles.copy(), list(GUESSES)), fn(scan.copy(), poles.copy(), list(FEW_GUESSES))))
    if _failed(mine):
        return _empty(w)
    got, few = mine
    if not _pose(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    pose = tuple(float(_plain(v)) for v in got)
    want = best_pose(scan, poles, GUESSES)
    right = same_outcome(tuple(pose), tuple(want))
    top = 18
    body = _street(top)
    if right:
        body += _car(*GUESS, top, "ink-3", dashed=True)
    else:
        body += _scan_on(want, top, "ink-3", dashed=True) + _car(*want, top, "ink-3", dashed=True)
    placed = to_map(scan, pose)
    if all(-4 <= x <= LENGTH + 4 and -10 <= y <= 11 for x, y in placed):
        body += _gaps(placed, top, "loss")
        body += "".join(_ring(x, y, top, "pred") for x, y in placed)
    if -2 <= pose[0] <= LENGTH + 2 and -8 <= pose[1] <= 9:
        body += _car(*pose, top, "pred")
    body += _meters(top, lang)
    y0 = top + STREET_H + 34
    body += _text(6, y0, w["pose"].format(x=one(pose[0], lang), y=one(pose[1], lang), h=one(pose[2], lang)),
                  11, "pred", weight="1")
    e = float(fit_error(placed, poles))
    few_right = _pose(few) and same_outcome(tuple(float(_plain(v)) for v in few), FEW_GUESSES[1])
    text_ = (w["same"] if few_right else w["almost"]) if right else w["other"].format(mine=show_value(tuple(pose)),
                                                                                         e=num(e, lang))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, y0 + 8, w["head"], body) + _note(text_), alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["to_map", "fit_error", "best_pose", "light"]

_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _short(v) -> str:
    """A number as Python writes it, a float rounded to seven decimals: 2, 0.10435, 1.0435."""
    if isinstance(v, (int, np.integer)):
        out = str(int(v))
        return out if len(out) <= 20 else out[:20] + "…"
    v = float(v)
    out = repr(round(v, 7) + 0.0) if abs(v) < 1e15 else f"{v:g}"
    return "0.0" if out == "-0.0" else out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it, numbers rounded to seven decimals, and in a list to four; a long list with its
    first three and its last three items."""
    if depth > 4:
        return "…"
    if isinstance(v, Named):
        return repr(v)
    if isinstance(v, np.ndarray):
        return _code(v.item(), depth) if v.ndim == 0 else "array(" + _code(v.tolist(), depth + 1) + ")"
    if isinstance(v, str):
        out = '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
        return out if len(out) <= 60 else out[:60] + "…"
    if isinstance(v, (bool, np.bool_)) or v is None:
        return "None" if v is None else repr(bool(v))
    if isinstance(v, (int, np.integer)):
        return _short(v)
    if isinstance(v, (float, np.floating)):
        return _short(v) if math.isfinite(v) else repr(float(v))
    if isinstance(v, tuple):
        inner = ", ".join(_code(round(float(x), 4) if isinstance(x, (float, np.floating)) and math.isfinite(x) else x,
                                depth + 1) for x in v[:8])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, dict):
        items = [f"{_code(k, depth + 1)}: {_code(x, depth + 1)}" for k, x in list(v.items())[:6]]
        return "{" + ", ".join(items) + (", …" if len(v) > 6 else "") + "}"
    if isinstance(v, (list, set)):
        v = list(v) if isinstance(v, list) else sorted(v, key=repr)
        shown = v if len(v) <= 6 else v[:3] + v[-3:]
        items = [_code(round(float(x), 4) if isinstance(x, (float, np.floating)) and math.isfinite(x) else x, depth + 1)
                 for x in shown]
        return "[" + ", ".join(items if len(v) <= 6 else items[:3] + ["…"] + items[3:]) + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `1.3`, `LIMITS`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"



# exercise 1: to_map, the scan from the car onto the map

MAP_CASES = [(SCAN, GUESS),
             (points_of((2.0, 0.0), (0.0, 1.0)), (3.0, -1.0, 0.5)),
             (points_of((1.0, 0.0), (0.0, 2.0)), (0.0, 0.0, 0.0)),
             (points_of((1.0, 0.0)), (5.0, 2.0, 0.0)),
             (points_of((-8.0, 6.5), (-4.0, -3.5)), (18.5, -0.5, 0.0)),
             (SCAN, OTHER_POSE)]
_TM_START = ("def to_map(scan, pose):\n"
             "    # scan: points (x, y) as rows, seen from the car; pose: (x, y, heading) of the car on the map\n"
             "    x, y, heading = pose\n"
             "    R = np.array([[np.cos(heading), -np.sin(heading)],\n"
             "                  [np.sin(heading), np.cos(heading)]])\n"
             "    turned = ...\n"
             "    return turned + ...\n")


def _tm(turned: str = "scan @ R.T", shift: str = "np.array([x, y])", sign: str = "+") -> str:
    out = _TM_START.replace("    turned = ...\n", f"    turned = {turned}\n", 1)
    return out.replace("    return turned + ...\n", f"    return turned {sign} {shift}\n", 1)


_TM = _tm()
_TM_WRONG_WAY = _tm(turned="scan @ R")
_TM_NO_TURN = _tm(turned="scan")
_TM_MINUS = _tm(sign="-")
_TM_SWAPPED = _tm(shift="np.array([y, x])")


# exercise 2: fit_error, how far the points lie from the nearest landmark

FIT_CASES = [(AT_GUESS, MAP),
             (points_of((0.0, 0.0)), points_of((3.0, 4.0))),
             (points_of((0.0, 0.0), (10.0, 0.0)), points_of((1.0, 0.0), (10.0, 2.0))),
             (points_of((1.0, 1.0)), points_of((1.0, 1.0), (5.0, 5.0))),
             (points_of((0.0, 0.0), (0.0, 4.0)), points_of((0.0, 1.0))),
             (points_of((10.5, 6.0), (14.5, -4.0)), points_of((10.0, 5.0), (14.0, -5.0), (20.0, 0.0)))]
_FE_START = ("def fit_error(points, landmarks):\n"
             "    # points and landmarks: rows (x, y) on the map\n"
             "    nearest = []\n"
             "    for p in points:\n"
             "        gaps = ...                # the distance from p to every landmark\n"
             "        nearest.append(...)       # the smallest of those distances\n"
             "    return np.mean(nearest)\n")


def _fe(gaps: str = "np.linalg.norm(landmarks - p, axis=1)", pick: str = "gaps.min()") -> str:
    out = _FE_START.replace("        gaps = ...                # the distance from p to every landmark\n",
                            f"        gaps = {gaps}\n", 1)
    return out.replace("        nearest.append(...)       # the smallest of those distances\n",
                       f"        nearest.append({pick})\n", 1)


_FE = _fe()
_FE_NO_AXIS = _fe(gaps="np.linalg.norm(landmarks - p)")
_FE_SQUARED = _fe(gaps="np.sum((landmarks - p) ** 2, axis=1)")
_FE_LARGEST = _fe(pick="gaps.max()")
_FE_FIRST = _fe(pick="gaps[0]")


# exercise 3: best_pose, the guess at which the scan fits best

POSE_CASES = [(SCAN, MAP, GUESSES),
              (SCAN, MAP, [TRUE_POSE, GUESS]),
              (SCAN, MAP, [GUESS, (19.0, 0.0, 0.1), (18.0, -1.5, 0.0)]),
              (points_of((1.0, 0.0)), points_of((5.0, 2.0)), [(0.0, 0.0, 0.0), (4.0, 2.0, 0.0), (4.0, 2.0, 1.0)]),
              (points_of((2.0, 0.0)), points_of((0.0, 2.0)), [(0.0, 0.0, 0.0), (0.0, 0.0, 1.5), (0.0, 0.0, 3.0)])]
_BP_START = ("def best_pose(scan, landmarks, guesses):\n"
             "    # guesses: a list of poses (x, y, heading) to try\n"
             "    errors = []\n"
             "    for pose in guesses:\n"
             "        errors.append(...)        # how far the scan, put on the map at this pose, lies from the landmarks\n"
             "    return guesses[...]           # the pose with the smallest error\n")


def _bp(error: str = "fit_error(to_map(scan, pose), landmarks)", place: str = "np.argmin(errors)") -> str:
    out = _BP_START.replace(
        "        errors.append(...)        # how far the scan, put on the map at this pose, lies from the landmarks\n",
        f"        errors.append({error})\n", 1)
    return out.replace("    return guesses[...]           # the pose with the smallest error\n",
                       f"    return guesses[{place}]\n", 1)


_BP = _bp()
_BP_LARGEST = _bp(place="np.argmax(errors)")
_BP_NOT_PLACED = _bp(error="fit_error(scan, landmarks)")


EXERCISES = {
    "to_map": FunctionBox(
        name="to_map",
        picture=to_map_picture,
        function="to_map",
        names={"np": np},
        start=_TM_START,
        solution=_TM,
        show=show_value,
        compare=same_outcome,
        visible=MAP_CASES[:1],
        hidden=MAP_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("wrong-way", wrong=_TM_WRONG_WAY,
                    en="`{call}` gives {got}, and it should give {want}: `scan @ R` turns the points the other way, by minus the heading. With the points as rows, which matrix turns every row by the heading?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `scan @ R` draait de punten de andere kant op, met min de koers. Met de punten als rijen: welke matrix draait elke rij met de koers?"),
            Mistake("no-turn", wrong=_TM_NO_TURN,
                    en="`{call}` gives {got}, and it should give {want}: `turned = scan` leaves the points as the car sees them, and the car stands turned on the map. What turns every row with `R`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `turned = scan` laat elk punt staan zoals de lidar het punt ziet, en de auto staat gedraaid op de kaart. Wat draait elke rij met `R`?"),
            Mistake("minus", wrong=_TM_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: subtracting `x` and `y` shifts the points the wrong way. The car stands at (x, y) on the map: what do you add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `x` en `y` aftrekken schuift de punten de verkeerde kant op. De auto staat op (x, y) op de kaart: wat tel je op?"),
            Mistake("swapped", wrong=_TM_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: `np.array([y, x])` shifts the points by y along the street and by x across it. In which order are the coordinates of a point?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.array([y, x])` schuift de punten y langs de straat en x dwars over de straat. In welke volgorde staan de coördinaten van een punt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the scan turned with `R`, and the place of the car to add.",
                      "nl": "Vervang de twee keer `...`: de scan gedraaid met `R`, en de plek van de auto om op te tellen."},
            "arguments": {"en": "The check calls `{call}`, with a scan and a pose, and the `def` line of your function has another number of names between its parentheses. Can you keep `(scan, pose)`?",
                          "nl": "De check roept `{call}` aan, met een scan en een pose, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(scan, pose)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `turned` turn every row with `R.T`, and does the `return` line add `np.array([x, y])`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Draait `turned` elke rij met `R.T`, en telt de `return`-regel `np.array([x, y])` op?"},
            "almost": {"en": "Right for `SCAN` at `GUESS`. But `{call}` gives {got}, and it should give {want}. Does your function use the `scan` and `pose` it gets?",
                       "nl": "Goed voor `SCAN` bij `GUESS`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `scan` en `pose` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give the points on the map. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moeten de punten op de kaart zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: turned by the heading, then shifted to the place of the car. At the first guess, the scan lands about 3.6 m from the poles of the map. The check also tried a pose without a turn, a single point, the two poles of the worked example, and a pose turned to the right.",
                        "nl": "Goed: gedraaid met de koers, dan verschoven naar de plek van de auto. Bij de eerste gok komt de scan zo'n 3,6 m van de palen van de kaart terecht. De check probeerde ook een pose zonder draai, één enkel punt, de twee palen van het uitgewerkte voorbeeld, en een pose met een draai naar rechts."},
        },
    ),
    "fit_error": FunctionBox(
        name="fit_error",
        picture=fit_error_picture,
        function="fit_error",
        names={"np": np},
        start=_FE_START,
        solution=_FE,
        show=show_value,
        compare=same_outcome,
        visible=FIT_CASES[:1],
        hidden=FIT_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-axis", wrong=_FE_NO_AXIS,
                    en="`{call}` gives {got}, and it should give {want}: without `axis=1`, `np.linalg.norm` gives one length for all the rows together. What gives one distance per landmark?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zonder `axis=1` geeft `np.linalg.norm` één lengte voor alle rijen samen. Wat geeft één afstand per punt van de kaart?"),
            Mistake("squared", wrong=_FE_SQUARED,
                    en="`{call}` gives {got}, and it should give {want}: `np.sum((landmarks - p) ** 2, axis=1)` gives the squared distances, without the square root. Which function gives the distance itself?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.sum((landmarks - p) ** 2, axis=1)` geeft de afstanden in het kwadraat, zonder de wortel. Welke functie geeft de afstand zelf?"),
            Mistake("largest", wrong=_FE_LARGEST,
                    en="`{call}` gives {got}, and it should give {want}: `gaps.max()` takes the landmark farthest away. A point belongs with the landmark it lies closest to: which method gives the smallest number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `gaps.max()` neemt het punt van de kaart dat het verst weg ligt. Een punt hoort bij het punt van de kaart dat het dichtst bij ligt: welke methode geeft het kleinste getal?"),
            Mistake("first", wrong=_FE_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: `gaps[0]` is the distance to the first landmark only, whichever is nearest. Which method gives the smallest of all the distances?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `gaps[0]` is alleen de afstand tot het eerste punt van de kaart, welk punt ook het dichtst bij ligt. Welke methode geeft de kleinste van alle afstanden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the distances from `p` to every landmark, and the smallest of them.",
                      "nl": "Vervang de twee keer `...`: de afstanden van `p` tot elk punt van de kaart, en de kleinste afstand."},
            "arguments": {"en": "The check calls `{call}`, with points and landmarks, and the `def` line of your function has another number of names between its parentheses. Can you keep `(points, landmarks)`?",
                          "nl": "De check roept `{call}` aan, met punten en punten van de kaart, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(points, landmarks)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `gaps` hold one distance per landmark, with `axis=1`, and does `nearest` get the smallest of them with `.min()`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `gaps` één afstand per punt van de kaart, met `axis=1`, en krijgt `nearest` de kleinste afstand met `.min()`?"},
            "almost": {"en": "Right for `AT_GUESS` and `MAP`. But `{call}` gives {got}, and it should give {want}. Does your function use the `points` and `landmarks` it gets?",
                       "nl": "Goed voor `AT_GUESS` en `MAP`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `points` en `landmarks` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a distance. Does it still end with `return np.mean(nearest)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een afstand zijn. Eindigt je functie nog met `return np.mean(nearest)`?"},
            "correct": {"en": "Right: at the first guess, the points lie on average 3.62 m from the nearest pole. The check also tried a single point 5 m from a single landmark, a point right on a landmark, and the two poles of the worked example, 1.12 m off each.",
                        "nl": "Goed: bij de eerste gok liggen de punten gemiddeld 3,62 m van de dichtstbijzijnde paal. De check probeerde ook één punt op 5 m van één enkel punt van de kaart, een punt precies op een punt van de kaart, en de twee palen van het uitgewerkte voorbeeld, elk 1,12 m ernaast."},
        },
    ),
    "best_pose": FunctionBox(
        name="best_pose",
        picture=best_pose_picture,
        function="best_pose",
        names={"np": np, "to_map": to_map, "fit_error": fit_error},
        start=_BP_START,
        solution=_BP,
        show=show_value,
        compare=same_outcome,
        visible=POSE_CASES[:1],
        hidden=POSE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("largest", wrong=_BP_LARGEST,
                    en="`{call}` gives {got}, and it should give {want}: `np.argmax(errors)` picks the guess that fits worst. Which function gives the place of the smallest error?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.argmax(errors)` kiest de slechtst passende gok. Welke functie geeft de plek van de kleinste fout?"),
            Mistake("not-placed", wrong=_BP_NOT_PLACED,
                    en="`{call}` gives {got}, the first guess of the list: every guess got the same error. Each error should come from the scan put on the map at that pose: which function of exercise 1 does that?",
                    nl="`{call}` geeft {got}, de eerste gok van de lijst: elke gok kreeg dezelfde fout. Elke fout hoort te komen van de scan, op de kaart gezet bij deze pose: welke functie van oefening 1 doet dat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the fit error of the scan at each pose, and the place of the smallest error.",
                      "nl": "Vervang de twee keer `...`: de pasfout van de scan bij elke pose, en de plek van de kleinste fout."},
            "arguments": {"en": "The check calls `{call}`, with a scan, the landmarks and a list of guesses, and the `def` line of your function has another number of names between its parentheses. Can you keep `(scan, landmarks, guesses)`?",
                          "nl": "De check roept `{call}` aan, met een scan, de punten van de kaart en een lijst met gokken, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(scan, landmarks, guesses)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each error come from `fit_error(to_map(scan, pose), landmarks)`, and does the `return` line take the place `np.argmin(errors)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Komt elke fout van `fit_error(to_map(scan, pose), landmarks)`, en neemt de `return`-regel de plek `np.argmin(errors)`?"},
            "almost": {"en": "Right for `GUESSES`. But `{call}` gives {got}, and it should give {want}. Does your function look at the `guesses` it gets?",
                       "nl": "Goed voor `GUESSES`. Maar `{call}` geeft {got}, en het moet {want} zijn. Kijkt je functie naar de `guesses` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a pose. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een pose zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: of the 845 guesses, `(18.0, -1.5, 0.1)` fits best, with the points on average 0.03 m from the poles. The car is in the right lane, 2.5 m behind where GPS put it. The check also tried short lists in another order, and a turn of 1.5 radians that puts a point right on a landmark.",
                        "nl": "Goed: van de 845 gokken past `(18.0, -1.5, 0.1)` het best, met de punten gemiddeld 0,03 m van de palen. De auto rijdt op de rechterrijstrook, 2,5 m achter de plek van GPS. De check probeerde ook korte lijsten in een andere volgorde, en een draai van 1,5 radiaal, waarmee een punt precies op een punt van de kaart komt."},
        },
    ),
}


CASES = [
    ("to_map", _TM_START, "empty", None),
    ("to_map", _TM, "correct", None),
    ("to_map", _TM_WRONG_WAY, "wrong", "wrong-way"),
    ("to_map", _TM_NO_TURN, "wrong", "no-turn"),
    ("to_map", _TM_MINUS, "wrong", "minus"),
    ("to_map", _TM_SWAPPED, "wrong", "swapped"),
    ("to_map", _tm(shift="..."), "wrong", "dots-left"),
    ("to_map", _tm(turned="(R @ scan.T).T", shift="[x, y]"), "correct", None),
    ("to_map", _TM_START.replace("    x, y, heading = pose\n", "    x, y, heading = 20.5, 1.0, 0.2\n", 1)
     .replace("    turned = ...\n", "    turned = scan @ R.T\n", 1)
     .replace("    return turned + ...\n", "    return turned + np.array([x, y])\n", 1), "almost", None),
    ("fit_error", _FE_START, "empty", None),
    ("fit_error", _FE, "correct", None),
    ("fit_error", _FE_NO_AXIS, "wrong", "no-axis"),
    ("fit_error", _FE_SQUARED, "wrong", "squared"),
    ("fit_error", _FE_LARGEST, "wrong", "largest"),
    ("fit_error", _FE_FIRST, "wrong", "first"),
    ("fit_error", _fe(pick="..."), "wrong", "dots-left"),
    ("fit_error", _fe(gaps="np.sqrt(np.sum((landmarks - p) ** 2, axis=1))", pick="np.min(gaps)"), "correct", None),
    ("fit_error", "def fit_error(points, landmarks):\n    return 3.6219949895919425\n", "almost", None),
    ("best_pose", _BP_START, "empty", None),
    ("best_pose", _BP, "correct", None),
    ("best_pose", _BP_LARGEST, "wrong", "largest"),
    ("best_pose", _BP_NOT_PLACED, "wrong", "not-placed"),
    ("best_pose", _bp(place="..."), "wrong", "dots-left"),
    ("best_pose", "def best_pose(scan, landmarks, guesses):\n"
                  "    errors = [fit_error(to_map(scan, g), landmarks) for g in guesses]\n"
                  "    return guesses[errors.index(min(errors))]\n", "correct", None),
    ("best_pose", "def best_pose(scan, landmarks, guesses):\n    return (18.0, -1.5, 0.1)\n", "almost", None),
]
