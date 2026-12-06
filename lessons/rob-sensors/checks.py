# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-sensors: sensors that measure the robot itself and sensors that measure the world around
it, sorted by the learner; the ticks of a wheel encoder turned into meters, and a lidar scan of distances at angles
turned into a point cloud of x and y. The room the lidar scans, the figures, the slider over the angle between two rays
and the pictures of what the learner's functions do. Nothing here is random."""
import contextlib
import copy
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the wheel encoder -------------------------------------------------------------------------------------------------

TICKS_PER_TURN = 360   # ticks of the encoder for one turn of the wheel
RADIUS = 0.05          # the radius of the wheel, in m: once around it is 2 * pi * 0.05 = 0.314 m


def ticks_to_meters(ticks):
    """How far a wheel has rolled after this many ticks of its encoder, in m."""
    turns = ticks / TICKS_PER_TURN
    return turns * 2 * np.pi * RADIUS


# --- the room and the lidar --------------------------------------------------------------------------------------------

ROOM = (-1.5, 3.0, -1.2, 1.8)   # the walls in the robot's own frame: x from -1.5 to 3.0 m, y from -1.2 to 1.8 m
BOXES = {"cabinet": (1.7, 2.5, 0.9, 1.5),       # x from, x to, y from, y to, in m
         "leg": (1.15, 1.2, -0.62, -0.57)}      # the leg of a table, 5 cm square
STEPS = (1, 2, 5, 10, 20, 45)   # degrees between two rays, the stops of the slider
STEP = 10                        # the scan of the exercise: 36 rays
LEG_DISTANCE = math.hypot(1.175, -0.595)   # from the robot to the middle of the leg: 1.32 m


def _ray(angle: float) -> tuple:
    """The distance along a ray from the robot to the first wall or box it meets, and what that is."""
    c, s = math.cos(angle), math.sin(angle)
    x0, x1, y0, y1 = ROOM
    ts = [t for t in ((x1 / c if c > 1e-12 else None), (x0 / c if c < -1e-12 else None),
                      (y1 / s if s > 1e-12 else None), (y0 / s if s < -1e-12 else None)) if t is not None]
    best, what = min(ts), "wall"
    for name, (bx0, bx1, by0, by1) in BOXES.items():
        lo, hi, inside = -math.inf, math.inf, True
        for d, a0, a1 in ((c, bx0, bx1), (s, by0, by1)):
            if abs(d) < 1e-12:
                inside = inside and a0 <= 0 <= a1
                continue
            t0, t1 = sorted((a0 / d, a1 / d))
            lo, hi = max(lo, t0), min(hi, t1)
        if inside and lo <= hi and 0 < lo < best:
            best, what = lo, name
    return best, what


def scan(step: float = STEP) -> tuple:
    """One turn of the lidar with `step` degrees between two rays: the angles in radians from the robot's x-axis, the
    distances in m to the millimeter, and what each ray hit."""
    angles = np.radians(np.arange(0, 360, step))
    hits = [_ray(a) for a in angles]
    distances = np.round(np.array([d for d, _ in hits]), 3)
    return angles, distances, [w for _, w in hits]


SCANS = {step: scan(step) for step in STEPS}
ANGLES, DISTANCES = (a.copy() for a in SCANS[STEP][:2])
for _a in (ANGLES, DISTANCES):
    _a.flags.writeable = False


def scan_to_points(angles, distances):
    """A lidar scan as a point cloud: one row (x, y) per ray, in the robot's own frame."""
    x = distances * np.cos(angles)
    y = distances * np.sin(angles)
    return np.array([x, y]).T


def gap_cm(step: float) -> float:
    """How far apart two rays `step` degrees apart are at the distance of the table leg, in cm."""
    return 2 * math.pi * LEG_DISTANCE * step / 360 * 100


# --- the gyroscope -----------------------------------------------------------------------------------------------------

GYRO_DT = 0.1   # s between two readings
GYRO = np.round(np.array([(90.0 if 10 <= i < 20 else 0.0) + 1.5 * math.sin(2.3 * i) for i in range(30)]), 1)
GYRO.flags.writeable = False


def turned() -> float:
    """The angle the gyroscope's readings add up to, in degrees: each reading times the time between readings."""
    return float(np.sum(GYRO) * GYRO_DT)


def example_lines() -> list:
    """What the worked example prints."""
    return ["0.157", "0.0 2.0"]


# --- words and numbers -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text: a decimal comma in Dutch, and a real minus sign."""
    out = f"{x + 0.0:.{digits}f}".replace("-", "−")
    out = out[1:] if out.startswith("−") and set(out[1:]) <= set("0.") else out   # no "−0.00"
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


# --- the figure of the sensors on a robot ------------------------------------------------------------------------------

SENSORS_TEXT = {
    "en": {"itself": "measures itself", "world": "measures the world", "encoder": "wheel encoder", "imu": "IMU",
           "lidar": "lidar", "camera": "camera", "bump": "bump sensor", "front": "front",
           "alt": "A robot on two wheels seen from above, its front at the top. On the left, the sensors that measure "
                  "the robot itself: a wheel encoder on a wheel, and an IMU inside the robot. On the right, the sensors "
                  "that measure the world: a lidar on top, a camera at the front and a bump sensor in the front bumper."},
    "nl": {"itself": "meet de robot zelf", "world": "meet de wereld", "encoder": "wielencoder", "imu": "IMU",
           "lidar": "lidar", "camera": "camera", "bump": "botssensor", "front": "voorkant",
           "alt": "Een robot op twee wielen van bovenaf, met de voorkant boven. Links de sensoren voor de robot zelf: "
                  "een wielencoder op een wiel, en een IMU in de robot. Rechts de sensoren voor de wereld: een lidar "
                  "bovenop, een camera aan de voorkant en een botssensor in de bumper aan de voorkant."},
}

_INK = 'stroke="var(--ea-ink)" fill="none" stroke-linecap="round" stroke-linejoin="round"'
_LEAD = 'stroke="var(--ea-ink-3)" stroke-width="1.2"'


def sensors_html(lang: str) -> str:
    """A robot from above, with the sensors that measure itself on the left and those that measure the world on the
    right."""
    lang = _lang(lang)
    w = {k: html.escape(v) for k, v in SENSORS_TEXT[lang].items()}

    def label(x, y, words, anchor, head=False):
        style = "font-size:12px;fill:var(--ea-ink-3);font-weight:600" if head else "font-size:12px;fill:var(--ea-ink)"
        return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{style}">{words}</text>'

    body = (f'<path d="M122 66 Q165 44 208 66" {_INK} stroke-width="4"/>'
            f'<rect x="125" y="62" width="80" height="100" rx="10" fill="var(--ea-page)" stroke="var(--ea-ink)" '
            f'stroke-width="2.2"/>'
            f'<rect x="111" y="112" width="12" height="36" rx="3" {_INK} stroke-width="2.2"/>'
            f'<rect x="207" y="112" width="12" height="36" rx="3" {_INK} stroke-width="2.2"/>'
            f'<rect x="157" y="68" width="16" height="9" rx="2" {_INK} stroke-width="2"/>'
            f'<circle cx="165" cy="100" r="14" {_INK} stroke-width="2.2"/>'
            f'<circle cx="165" cy="100" r="4" fill="var(--ea-ink)"/>'
            f'<rect x="158" y="132" width="14" height="14" rx="2" {_INK} stroke-width="2"/>'
            f'<text x="165" y="36" text-anchor="middle" style="font-size:11px;fill:var(--ea-ink-3)">{w["front"]}</text>')
    leads = (f'<line x1="103" y1="126" x2="111" y2="126" {_LEAD}/>'
             f'<line x1="103" y1="176" x2="158" y2="142" {_LEAD}/>'
             f'<line x1="228" y1="100" x2="180" y2="100" {_LEAD}/>'
             f'<line x1="228" y1="73" x2="174" y2="73" {_LEAD}/>'
             f'<line x1="228" y1="46" x2="196" y2="55" {_LEAD}/>')
    labels = (label(5, 18, w["itself"], "start", True) + label(100, 130, w["encoder"], "end")
              + label(100, 180, w["imu"], "end") + label(325, 18, w["world"], "end", True)
              + label(232, 104, w["lidar"], "start") + label(232, 77, w["camera"], "start")
              + label(232, 50, w["bump"], "start"))
    return (f'<figure class="ea-figure" role="img" aria-label="{w["alt"]}" style="margin:0.25rem 0 0.75rem;'
            f'max-width:min(100%,330px)"><svg viewBox="0 0 330 196" aria-hidden="true" style="width:100%;height:auto;'
            f'font-family:var(--ea-font-ui)">{body}{leads}{labels}</svg></figure>')


# --- the figure of the gyroscope ---------------------------------------------------------------------------------------

GYRO_TEXT = {
    "en": {"title": "A gyroscope, 10 readings a second", "x": "s", "y": "°/s",
           "alt": "A chart of 30 readings of a gyroscope over 3 seconds, in degrees per second. For the first second "
                  "they stay near 0, for the second second near 90, and for the third near 0 again."},
    "nl": {"title": "Gyroscoop, 10 metingen per seconde", "x": "s", "y": "°/s",
           "alt": "Een grafiek van 30 metingen van een gyroscoop in 3 seconden, in graden per seconde. De eerste "
                  "seconde blijven de metingen bij 0, de tweede seconde bij 90, en de derde weer bij 0."},
}


def gyro_html(lang: str) -> str:
    lang = _lang(lang)
    w = GYRO_TEXT[lang]
    t = np.arange(len(GYRO)) * GYRO_DT
    p = chart.Panel((0, 3), (-20, 110), title=w["title"], xticks=[0, 1, 2, 3], yticks=[0, 45, 90], xlabel=w["x"],
                    ylabel=w["y"])
    p.line(t, GYRO, "data", 1.4)
    p.points(t, GYRO, "data", r=2.6)
    return _svg([p], w["alt"], lang, height=210)


# --- the room, for the slider and the picture --------------------------------------------------------------------------

ROOM_TEXT = {
    "en": {"cabinet": "cabinet", "leg": "table leg"},
    "nl": {"cabinet": "kast", "leg": "tafelpoot"},
}
_SCALE = 68


def _X(x: float) -> float:
    return round(12 + (x - ROOM[0]) * _SCALE, 1)


def _Y(y: float) -> float:
    return round(12 + (ROOM[3] - y) * _SCALE, 1)


def _inside(x: float, y: float, margin: float = 0.15) -> bool:
    return ROOM[0] - margin <= x <= ROOM[1] + margin and ROOM[2] - margin <= y <= ROOM[3] + margin


def room_svg(points, role: str, lang: str, alt: str, rays: bool = False) -> str:
    """The room from above with the robot at (0, 0) facing along x, and the points of a scan; with `rays`, a thin line
    from the robot to each point."""
    lang = _lang(lang)
    w = ROOM_TEXT[lang]
    x0, x1, y0, y1 = ROOM
    parts = [f'<rect x="{_X(x0)}" y="{_Y(y1)}" width="{_X(x1) - _X(x0)}" height="{_Y(y0) - _Y(y1)}" fill="none" '
             f'stroke="var(--ea-ink-3)" stroke-width="2"/>']
    for name, (bx0, bx1, by0, by1) in BOXES.items():
        look = ('fill="var(--ea-ink-3)"' if name == "leg"   # 5 cm is 3.4 px here: a small solid square
                else 'fill="none" stroke="var(--ea-ink-3)" stroke-width="1.4" stroke-dasharray="3 2"')
        parts.append(f'<rect x="{_X(bx0)}" y="{_Y(by1)}" width="{round(_X(bx1) - _X(bx0), 1)}" '
                     f'height="{round(_Y(by0) - _Y(by1), 1)}" {look}/>')
    parts.append(f'<text x="{_X(2.1)}" y="{_Y(1.2) + 4}" text-anchor="middle" style="font-size:11px;'
                 f'fill:var(--ea-ink-3)">{html.escape(w["cabinet"])}</text>')
    parts.append(f'<text x="{_X(1.26)}" y="{_Y(-0.72)}" text-anchor="start" style="font-size:11px;'
                 f'fill:var(--ea-ink-3)">{html.escape(w["leg"])}</text>')
    shown = [(float(x), float(y)) for x, y in points if _inside(float(x), float(y))]
    if rays:
        parts += [f'<line x1="{_X(0)}" y1="{_Y(0)}" x2="{_X(x)}" y2="{_Y(y)}" stroke="var(--ea-ink-3)" '
                  f'stroke-width="0.6" stroke-opacity="0.55"/>' for x, y in shown]
    r = 2.6 if len(shown) <= 72 else 1.8
    parts += [f'<circle cx="{_X(x)}" cy="{_Y(y)}" r="{r}" fill="var(--ea-{role})"/>' for x, y in shown]
    cx, cy = _X(0), _Y(0)
    parts.append(f'<polygon points="{cx + 9},{cy} {cx - 6},{cy - 6} {cx - 6},{cy + 6}" fill="var(--ea-ink)"/>')
    height = round(_Y(y0) + 12)
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,330px)"><svg viewBox="0 0 330 {height}" aria-hidden="true" style="width:100%;'
            f'height:auto;font-family:var(--ea-font-ui)">{"".join(parts)}</svg></figure>')


EXPLORE_TEXT = {
    "en": {"title": "{n} rays, {step}° apart",
           "alt": "The room from above with the robot near its middle, facing right, a cabinet in the top right and a "
                  "table leg below and in front of the robot. {n} rays go out from the robot, {step} degrees apart, "
                  "each ending in a gray point where it hit something.",
           "said": "**{step}°**: {n} rays, {c} of them on the cabinet. At {d} m from the robot, two rays {step}° apart "
                   "are {gap} cm apart, and the leg of the table is 5 cm wide.",
           "miss": " No ray hits the leg: for the robot, it is not there.",
           "hit": " {k} of the rays hit the leg."},
    "nl": {"title": "{n} stralen, {step}° uit elkaar",
           "alt": "De kamer van bovenaf met de robot bij het midden, met de neus naar rechts, een kast rechtsboven en "
                  "een tafelpoot schuin rechts onder de robot. Er gaan {n} stralen uit de robot, {step} graden uit "
                  "elkaar, elk met een grijs punt waar de straal iets raakte.",
           "said": "**{step}°**: {n} stralen, waarvan {c} op de kast. Op {d} m van de robot liggen twee stralen met "
                   "{step}° ertussen {gap} cm uit elkaar, en de tafelpoot is 5 cm breed.",
           "miss": " Geen enkele straal raakt de tafelpoot: voor de robot staat er niets.",
           "hit": " {k} van de stralen raken de tafelpoot."},
}


def rays_frame(step, lang: str) -> tuple:
    """For the slider: one turn of the lidar with `step` degrees between two rays, and the sentence under it."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    try:
        step = float(step)
    except (TypeError, ValueError):
        step = STEP
    step = min(STEPS, key=lambda v: abs(v - step)) if math.isfinite(step) else STEP
    angles, distances, what = SCANS[step]
    n = len(angles)
    points = scan_to_points(angles, distances)
    svg = room_svg(points, "data", lang, w["alt"].format(n=n, step=step), rays=True)
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(w["title"].format(n=n, step=step))}</div>')
    gap = gap_cm(step)
    said = w["said"].format(step=step, n=n, c=what.count("cabinet"), d=number(LEG_DISTANCE, lang, 1),
                            gap=number(gap, lang, 1) if gap < 20 else str(round(gap)))
    k = what.count("leg")
    said += w["hit"].format(k=k) if k else w["miss"]
    return title + svg, said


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
    """v as a finite float, or None."""
    try:
        out = float(np.asarray(v, dtype=float).reshape(()))
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "ticks": {
            "title": "Your encoder: ticks to meters",
            "head": "Your `ticks_to_meters` from 0 to 1800 ticks, five turns of the wheel. Blue: yours; dashed: once "
                    "around the wheel for every 360 ticks.",
            "x": "ticks", "y": "m",
            "same": "Right: 720 ticks are two turns, {m} m. Every 360 ticks, the robot rolls once around its wheel, "
                    "31.4 cm.",
            "other": "Your 720 ticks give {got} m, and two turns of the wheel are {want} m.",
            "off": "Part of your line lies outside this picture.",
            "none": "Your `ticks_to_meters` stops with an error, takes too long or gives something other than a "
                    "number: there is nothing to draw yet."},
        "points": {
            "title": "Your point cloud",
            "head": "Your `scan_to_points(ANGLES, DISTANCES)`: the 36 rays in the room, seen from above. Blue: your "
                    "points; the triangle is the robot, facing along x.",
            "same": "All 36 points lie where a ray hit a wall or the cabinet: the outline of the room, as the robot "
                    "sees it.",
            "other": "{n} of your 36 points lie where a ray hit something.",
            "off": "{k} of your points lie outside this picture.",
            "shape": "Your function gives an array of shape {shape}, and a point cloud has one row (x, y) per ray: "
                     "shape (36, 2).",
            "none": "Your `scan_to_points` stops with an error, takes too long or gives something other than numbers: "
                    "there is nothing to draw yet."},
    },
    "nl": {
        "ticks": {
            "title": "Je encoder: ticks naar meters",
            "head": "Je `ticks_to_meters` van 0 tot 1800 ticks, vijf omwentelingen van het wiel. Blauw: de jouwe; "
                    "gestreept: één omtrek van het wiel per 360 ticks.",
            "x": "ticks", "y": "m",
            "same": "Goed: 720 ticks zijn twee omwentelingen, {m} m. Elke 360 ticks rolt de robot één omtrek van het "
                    "wiel, 31,4 cm.",
            "other": "Je 720 ticks geven {got} m, en twee omwentelingen van het wiel zijn {want} m.",
            "off": "Een deel van je lijn ligt buiten dit plaatje.",
            "none": "Je `ticks_to_meters` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er "
                    "valt nog niets te tekenen."},
        "points": {
            "title": "Je point cloud",
            "head": "Je `scan_to_points(ANGLES, DISTANCES)`: de 36 stralen in de kamer, van bovenaf gezien. Blauw: je "
                    "punten; de driehoek is de robot, met de neus langs x.",
            "same": "Alle 36 punten liggen waar een straal een muur of de kast raakte: de omtrek van de kamer, zoals "
                    "de robot de kamer ziet.",
            "other": "{n} van je 36 punten liggen waar een straal iets raakte.",
            "off": "{k} van je punten liggen buiten dit plaatje.",
            "shape": "Je functie geeft een array met vorm {shape}, en een point cloud heeft één rij (x, y) per straal: "
                     "vorm (36, 2).",
            "none": "Je `scan_to_points` stopt met een fout, duurt te lang of geeft iets anders dan getallen: er valt "
                    "nog niets te tekenen."},
    },
}

_TICKS = list(range(0, 1801, 60))
_Y_TOP = 1.7


def ticks_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["ticks"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None
    if fn is not None:
        values = _call(lambda: [_number(fn(t)) for t in _TICKS])
        got = values if isinstance(values, list) and None not in values else None
    if got is None:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    p = chart.Panel((0, 1800), (0, _Y_TOP), xticks=[0, 360, 720, 1080, 1440, 1800], yticks=[0, 0.5, 1, 1.5],
                    xlabel=w["x"], ylabel=w["y"])
    p.line(_TICKS, [ticks_to_meters(t) for t in _TICKS], "ink-3", 1.6, dashed=True)
    inside = [(t, v) for t, v in zip(_TICKS, got) if -0.05 <= v <= _Y_TOP + 0.05]
    if len(inside) >= 2:
        p.line([t for t, _ in inside], [v for _, v in inside], "pred", 2.2)
    at = got[_TICKS.index(720)]
    if -0.05 <= at <= _Y_TOP + 0.05:
        p.points([720], [at], "pred", r=4)
    want = ticks_to_meters(720)
    if all(math.isclose(v, ticks_to_meters(t), rel_tol=1e-6, abs_tol=1e-9) for t, v in zip(_TICKS, got)):
        say = w["same"].format(m=number(want, lang, 3))
    else:
        say = w["other"].format(got=number(at, lang, 3), want=number(want, lang, 3))
    if len(inside) < len(got):
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=210) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def points_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["points"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: np.asarray(fn(ANGLES.copy(), DISTANCES.copy()), dtype=float))
    if not isinstance(got, np.ndarray) or got.size == 0 or not np.isfinite(got).all():
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    if got.shape != (len(ANGLES), 2):
        return yours.figure(w["title"], head + _note(w["shape"].format(shape=got.shape)), alt=w["title"])
    want = scan_to_points(ANGLES, DISTANCES)
    right = int(np.sum(np.hypot(*(got - want).T) < 0.02))
    off = sum(not _inside(x, y) for x, y in got)
    say = w["same"] if right == len(want) else w["other"].format(n=right)
    if off:
        say += " " + w["off"].format(k=off)
    body = head + room_svg(got, "pred", lang, w["title"]) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "standing" is the choice question at the end.
REQUIRED = ["kinds", "ticks", "points", "standing"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _short(v: float) -> str:
    out = f"{round(float(v), 3) + 0.0:g}"
    return "0" if out == "-0" else out


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to three decimals: an array as rows of numbers, a large
    array by its shape, in each language."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(v if v is None else bool(v))
    if isinstance(v, str):
        out = repr(v)
        return out if len(out) <= 120 else out[:120] + "…"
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
    return {"en": f"an array of shape {a.shape}", "nl": f"een array met vorm {a.shape}"}


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: sort ten sensors into the two kinds
_PART = {"en": "What does it measure: a part of the robot, or something outside it?",
         "nl": "Wat meet deze sensor: een deel van de robot, of iets buiten de robot?"}
_ACCEL = {"en": "Whose speeding up and tilting does it feel: the robot's own, or that of something around it?",
          "nl": "Van wie voelt deze sensor het optrekken en kantelen: van de robot zelf, of van iets in de buurt?"}
_BUMP = {"en": "What closes the switch: the robot by itself, or something it drives into?",
         "nl": "Wat sluit de schakelaar: de robot alleen, of iets waar de robot tegenaan rijdt?"}
_GPS = {"en": "Where do the signals it works with come from?", "nl": "Waar komen de signalen vandaan?"}

KINDS_SORT = Sort(
    name="kinds",
    groups={
        "pro": {"en": "Proprioceptive: measures the robot itself", "nl": "Proprioceptief: meet de robot zelf"},
        "ext": {"en": "Exteroceptive: measures the world around it", "nl": "Exteroceptief: meet de wereld rond de robot"},
    },
    items={
        "encoder": {"en": "**Wheel encoder.** Counts how far a wheel has turned, in ticks.",
                    "nl": "**Wielencoder.** Telt hoe ver een wiel gedraaid is, in ticks."},
        "lidar": {"en": "**Lidar.** Spins a laser around and measures the distance to whatever the light hits.",
                  "nl": "**Lidar.** Draait een laser rond en meet de afstand tot waar het licht op valt."},
        "gyro": {"en": "**Gyroscope.** Measures how fast the robot turns.",
                 "nl": "**Gyroscoop.** Meet hoe snel de robot draait."},
        "camera": {"en": "**Camera.** Takes 30 pictures a second of what is in front of the robot.",
                   "nl": "**Camera.** Maakt 30 beelden per seconde van wat er voor de robot ligt."},
        "accel": {"en": "**Accelerometer.** Measures how the robot speeds up, slows down and tilts.",
                  "nl": "**Versnellingsmeter.** Meet hoe de robot optrekt, afremt en kantelt."},
        "bump": {"en": "**Bump sensor.** A switch in the bumper that closes when the robot drives into something.",
                 "nl": "**Botssensor.** Een schakelaar in de bumper; de schakelaar sluit als de robot ergens tegenaan rijdt."},
        "joint": {"en": "**Joint angle sensor.** Sits in each joint of a robot arm and measures its angle.",
                  "nl": "**Hoeksensor.** Zit in elk gewricht van een robotarm en meet de hoek van het gewricht."},
        "gps": {"en": "**GPS receiver.** Works out where the robot is on Earth from the signals of satellites.",
                "nl": "**GPS-ontvanger.** Berekent uit de signalen van satellieten waar op aarde de robot is."},
        "battery": {"en": "**Battery meter.** Measures how much charge the battery has left.",
                    "nl": "**Accumeter.** Meet hoeveel lading de accu nog heeft."},
        "light": {"en": "**Light sensor.** Looks down at the floor and measures how dark it is, as on the line follower.",
                  "nl": "**Lichtsensor.** Kijkt omlaag naar de vloer en meet hoe donker de vloer is, net als bij de lijnvolger."},
    },
    solution={"encoder": "pro", "lidar": "ext", "gyro": "pro", "camera": "ext", "accel": "pro", "bump": "ext",
              "joint": "pro", "gps": "ext", "battery": "pro", "light": "ext"},
    nudge={"encoder": _PART, "lidar": _PART, "gyro": _PART, "camera": _PART, "accel": _ACCEL, "bump": _BUMP,
           "joint": _PART, "gps": _GPS, "battery": _PART, "light": _PART},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the ten sensors again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de tien sensoren opnieuw uit."},
        "empty": {"en": "Put each of the ten sensors in one of the two groups.",
                  "nl": "Zet elk van de tien sensoren in een van de twee groepen."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. The wheel encoder, gyroscope, accelerometer, joint angle sensor and battery meter measure the robot itself. The lidar, camera, bump sensor, GPS receiver and light sensor measure the world around it: the bump sensor only closes because something is in the way.",
                    "nl": "Alle {n} kloppen. De wielencoder, gyroscoop, versnellingsmeter, hoeksensor en accumeter meten de robot zelf. De lidar, camera, botssensor, GPS-ontvanger en lichtsensor meten de wereld rond de robot: de botssensor sluit alleen omdat er iets in de weg staat."},
    },
)

# exercise 2: ticks_to_meters, on 720 ticks first, then on other counts
T_CASES = [(_Val(str(t), t),) for t in (720, 0, 360, 90, 3600, -180, 1)]
_T_START = ("import numpy as np\n\n\n"
            "def ticks_to_meters(ticks):\n"
            "    # TICKS_PER_TURN ticks are one turn of the wheel, and one turn rolls the robot once around the wheel\n"
            "    turns = ...\n"
            "    return turns * ...\n")


def _t(turns: str = "ticks / TICKS_PER_TURN", around: str = "2 * np.pi * RADIUS") -> str:
    return _T_START.replace("turns = ...", f"turns = {turns}").replace("turns * ...", f"turns * {around}")


_T = _t()
_T_TIMES = _t(turns="ticks * TICKS_PER_TURN")
_T_HALF = _t(around="np.pi * RADIUS")
_T_RADIUS = _t(around="RADIUS")

# exercise 3: scan_to_points, on three rays first, then on the room and other scans
_THREE = (_Val("np.array([0.0, np.pi / 2, np.pi])", np.array([0.0, math.pi / 2, math.pi])),
          _Val("np.array([2.0, 1.0, 1.5])", np.array([2.0, 1.0, 1.5])))
P_CASES = [_THREE,
           (_Val("ANGLES", ANGLES), _Val("DISTANCES", DISTANCES)),
           (_Val("np.array([np.pi / 4])", np.array([math.pi / 4])), _Val("np.array([2.0])", np.array([2.0]))),
           (_Val("np.array([-np.pi / 2, 3 * np.pi / 4])", np.array([-math.pi / 2, 3 * math.pi / 4])),
            _Val("np.array([1.0, 0.5])", np.array([1.0, 0.5]))),
           (_Val("np.array([])", np.array([])), _Val("np.array([])", np.array([])))]
_P_START = ("import numpy as np\n\n\n"
            "def scan_to_points(angles, distances):\n"
            "    # angles in radians from the robot's x-axis, distances in m: one ray each\n"
            "    x = ...\n"
            "    y = ...\n"
            "    # one row (x, y) per ray\n"
            "    return ...\n")


def _p(x: str = "distances * np.cos(angles)", y: str = "distances * np.sin(angles)",
       back: str = "np.array([x, y]).T") -> str:
    return _P_START.replace("x = ...", f"x = {x}").replace("y = ...", f"y = {y}").replace("return ...", f"return {back}")


_P = _p()
_P_SWAPPED = _p(x="distances * np.sin(angles)", y="distances * np.cos(angles)")
_P_NO_DISTANCE = _p(x="np.cos(angles)", y="np.sin(angles)")
_P_ROWS = _p(back="np.array([x, y])")

EXERCISES = {
    "kinds": KINDS_SORT,
    "ticks": FunctionBox(
        name="ticks",
        picture=ticks_picture,
        function="ticks_to_meters",
        names={"TICKS_PER_TURN": TICKS_PER_TURN, "RADIUS": RADIUS},
        start=_T_START,
        solution=_T,
        show=_show,
        visible=T_CASES[:1],
        hidden=T_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("times", wrong=_T_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: `ticks * TICKS_PER_TURN` makes more turns of every tick. 360 ticks are one turn: what do you do with the ticks to count turns?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `ticks * TICKS_PER_TURN` maakt van elke tick meer omwentelingen. 360 ticks zijn één omwenteling: wat doe je met de ticks om omwentelingen te tellen?"),
            Mistake("half", wrong=_T_HALF,
                    en="`{call}` gives {got}, and it should give {want}: that is half of it. Once around a wheel with radius r is 2 · π · r: which factor is missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de helft. Eén omtrek van een wiel met straal r is 2 · π · r: welke factor ontbreekt?"),
            Mistake("radius", wrong=_T_RADIUS,
                    en="`{call}` gives {got}, and it should give {want}: one turn rolls the robot once around the wheel, not one radius. How long is once around a circle with radius r?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één omwenteling rolt de robot één omtrek van het wiel ver, geen straal. Hoe lang is de omtrek van een cirkel met straal r?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how many turns the ticks are, and how far one turn rolls the robot.",
                      "nl": "Vervang de twee keer `...`: hoeveel omwentelingen de ticks zijn, en hoe ver één omwenteling de robot rolt."},
            "arguments": {"en": "The check calls `{call}`, with one number, and the `def` line of your function has another number of names between its parentheses. Can you keep `(ticks)`?",
                          "nl": "De check roept `{call}` aan, met één getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(ticks)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Are `turns` the ticks divided by `TICKS_PER_TURN`, and does each turn roll the robot 2 · π · `RADIUS`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zijn `turns` de ticks gedeeld door `TICKS_PER_TURN`, en rolt elke omwenteling de robot 2 · π · `RADIUS` ver?"},
            "almost": {"en": "Right for 720 ticks. But `{call}` gives {got}, and it should give {want}. Does your function use the `ticks` it gets?",
                       "nl": "Goed voor 720 ticks. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `ticks` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return`?"},
            "correct": {"en": "Right: 720 ticks are 2 turns of a wheel 31.4 cm around, 0.628 m. Ticks counted backward give a negative distance, and 0 ticks give 0 m.",
                        "nl": "Goed: 720 ticks zijn 2 omwentelingen van een wiel met een omtrek van 31,4 cm, 0,628 m. Achteruit getelde ticks geven een negatieve afstand, en 0 ticks geven 0 m."},
        },
    ),
    "points": FunctionBox(
        name="points",
        picture=points_picture,
        function="scan_to_points",
        names={"ANGLES": ANGLES, "DISTANCES": DISTANCES},
        start=_P_START,
        solution=_P,
        show=_show,
        visible=P_CASES[:1],
        hidden=P_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_P_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your x uses the sine and your y the cosine, so every point is mirrored across the diagonal. Along which axis does a ray at angle 0 go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je x gebruikt de sinus en je y de cosinus, en elk punt is dan gespiegeld in de diagonaal. Langs welke as gaat een straal met hoek 0?"),
            Mistake("no-distance", wrong=_P_NO_DISTANCE,
                    en="`{call}` gives {got}, and it should give {want}: all your points lie 1 m from the robot. Where do the distances of the scan come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: al je punten liggen op 1 m van de robot. Waar komen de afstanden van de scan erin?"),
            Mistake("rows", wrong=_P_ROWS,
                    en="`{call}` gives {got}, and it should give {want}: one row with all the x and one with all the y. A point cloud has one row (x, y) per ray: what turns rows into columns?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één rij met alle x en één met alle y. Een point cloud heeft één rij (x, y) per straal: wat maakt van rijen kolommen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: x and y of each ray, and the array with one row (x, y) per ray.",
                      "nl": "Vervang de drie keer `...`: x en y van elke straal, en de array met één rij (x, y) per straal."},
            "arguments": {"en": "The check calls `{call}`, with two arrays, and the `def` line of your function has another number of names between its parentheses. Can you keep `(angles, distances)`?",
                          "nl": "De check roept `{call}` aan, met twee arrays, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(angles, distances)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is x the distance times the cosine of the angle, y the distance times the sine, and is there one row per ray?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is x de afstand keer de cosinus van de hoek, y de afstand keer de sinus, en is er één rij per straal?"},
            "almost": {"en": "Right for the three rays. But `{call}` gives {got}, and it should give {want}. Does your function use the `angles` and `distances` it gets?",
                       "nl": "Goed voor de drie stralen. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `angles` en `distances` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give an array. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een array zijn. Eindigt je functie nog met `return`?"},
            "correct": {"en": "Right: a ray at angle 0 lands on the x-axis, one at π / 2 on the y-axis, and the 36 rays of the room give its outline. With arrays, one line turns a whole scan into points.",
                        "nl": "Goed: een straal met hoek 0 komt op de x-as, een straal met hoek π / 2 op de y-as, en de 36 stralen in de kamer geven de omtrek van de kamer. Met arrays maakt één regel van een hele scan punten."},
        },
    ),
}

_RIGHT = dict(KINDS_SORT.solution)

CASES = [
    ("kinds", {}, "empty", None),
    ("kinds", _RIGHT, "correct", None),
    ("kinds", {"encoder": "pro", "lidar": "ext"}, "wrong", "unfinished"),
    ("kinds", {**_RIGHT, "accel": "ext"}, "wrong", "wrong:accel"),
    ("kinds", {**_RIGHT, "bump": "pro"}, "wrong", "wrong:bump"),
    ("kinds", {**_RIGHT, "gps": "pro"}, "wrong", "wrong:gps"),
    ("kinds", {**_RIGHT, "encoder": "ext"}, "wrong", "wrong:encoder"),
    ("kinds", {**_RIGHT, "light": "pro"}, "wrong", "wrong:light"),
    ("kinds", {**_RIGHT, "battery": "ext"}, "wrong", "wrong:battery"),
    ("ticks", _T_START, "empty", None),
    ("ticks", _T, "correct", None),
    ("ticks", _T_TIMES, "wrong", "times"),
    ("ticks", _T_HALF, "wrong", "half"),
    ("ticks", _T_RADIUS, "wrong", "radius"),
    ("ticks", _t(around="2 * ... * RADIUS"), "wrong", "dots-left"),
    ("ticks", "import math\n\n\ndef ticks_to_meters(ticks):\n    return ticks * 2 * math.pi * RADIUS / TICKS_PER_TURN\n",
     "correct", None),
    ("ticks", "def ticks_to_meters(ticks):\n    return 0.6283185307179586\n", "almost", None),
    ("points", _P_START, "empty", None),
    ("points", _P, "correct", None),
    ("points", _P_SWAPPED, "wrong", "swapped"),
    ("points", _P_NO_DISTANCE, "wrong", "no-distance"),
    ("points", _P_ROWS, "wrong", "rows"),
    ("points", _p(back="..."), "wrong", "dots-left"),
    ("points", "import numpy as np\n\n\ndef scan_to_points(angles, distances):\n"
               "    points = []\n    for a, d in zip(angles, distances):\n"
               "        points.append([d * np.cos(a), d * np.sin(a)])\n    return np.array(points).reshape(-1, 2)\n",
     "correct", None),
    ("points", "import numpy as np\n\n\ndef scan_to_points(angles, distances):\n"
               "    return np.array([[2.0, 0.0], [0.0, 1.0], [-1.5, 0.0]])\n", "almost", None),
]
