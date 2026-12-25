# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-drones: drones, flying robots at work. How long a multirotor flies on its battery, where
the power to hover grows faster than the mass it lifts (flight_minutes), how far apart the lanes of a mapping flight
lie for a camera at a height with an overlap between the photos (lane_spacing), and how long the flight over a whole
field takes (survey_minutes). The figures of the idea, the slider over the wind, and the pictures of the learner's
work. The drone, its camera and the field are made up."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import yours
from everything_ai.check import FunctionBox, Mistake, same_value as same_outcome

LANGS = ("en", "nl")


# --- the made-up drone, its camera and the field -------------------------------------------------------------------------

DRONE_KG = 1.5      # the drone with its battery and camera
HOVER_W = 150       # watts it needs to hover with that mass
BATTERY_WH = 100    # the energy of its battery, in watt-hours
RESERVE = 0.2       # the part of the battery it keeps for the way back and the landing

SENSOR_MM = 13.2    # the width of the camera's sensor
FOCAL_MM = 8.8      # the focal length of its lens: the camera sees a strip 1.5 times as wide as its height
ALTITUDE = 80       # meters above the field
SIDE_OVERLAP = 0.7  # the photos of two lanes next to each other share 70% of their width

FIELD_W = 1000      # the field across the lanes, in meters
FIELD_L = 600       # the field along the lanes
SPEED = 10          # meters per second through the air


def flight_minutes(battery_wh, mass):
    """Minutes of flight on a battery: the usable energy over the power to hover, which grows with the mass to the
    power 1.5."""
    power = HOVER_W * (mass / DRONE_KG) ** 1.5
    return battery_wh * (1 - RESERVE) / power * 60


def lane_spacing(altitude, overlap):
    """Meters between two lanes: the width of a photo on the ground, minus the part two photos share."""
    footprint = altitude * SENSOR_MM / FOCAL_MM
    return footprint * (1 - overlap)


def survey_minutes(field_w, field_l, spacing, speed):
    """Minutes to fly a field in lanes: every lane along the length, and a hop of one spacing between two lanes."""
    lanes = math.ceil(field_w / spacing)
    path = lanes * field_l + (lanes - 1) * spacing
    return path / speed / 60


FLIGHT = flight_minutes(BATTERY_WH, DRONE_KG)                 # 32 minutes with nothing on board
SPACING = lane_spacing(ALTITUDE, SIDE_OVERLAP)                # 36 m
SURVEY = survey_minutes(FIELD_W, FIELD_L, SPACING, SPEED)    # 29.6 minutes: one battery, just
PAYLOADS = (0.0, 0.25, 0.5, 1.0)                              # the parcels of the first picture, in kg
PARCEL = 0.5                                                  # the parcel of the guess


# --- the slider: the wind along the lanes -------------------------------------------------------------------------------

WINDS = tuple(range(0, 9))   # meters per second
START_WIND = 0


def survey_in_wind(wind) -> float:
    """Minutes over the field of the lesson with a wind along the lanes: half of the lanes into the wind, half with it,
    and the hops between them across it. The drone keeps its speed through the air, so the battery lasts as long."""
    lanes = math.ceil(FIELD_W / SPACING)
    into, along = (lanes + 1) // 2, lanes // 2
    seconds = into * FIELD_L / (SPEED - wind) + along * FIELD_L / (SPEED + wind)
    seconds += (lanes - 1) * SPACING / math.sqrt(SPEED ** 2 - wind ** 2)
    return seconds / 60


def batteries(minutes) -> int:
    """How many batteries a flight of so many minutes takes."""
    return math.ceil(minutes / FLIGHT - 1e-9)


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    with_parcel = flight_minutes(BATTERY_WH, DRONE_KG + PARCEL)
    return {"flight": round(FLIGHT, 4), "parcel": round(with_parcel, 2),
            "power_parcel": round(HOVER_W * ((DRONE_KG + PARCEL) / DRONE_KG) ** 1.5, 1),
            "proportional": round(FLIGHT * DRONE_KG / (DRONE_KG + PARCEL), 2),
            "payloads": [round(flight_minutes(BATTERY_WH, DRONE_KG + p), 2) for p in PAYLOADS],
            "footprint": round(ALTITUDE * SENSOR_MM / FOCAL_MM, 4), "spacing": round(SPACING, 4),
            "lanes": math.ceil(FIELD_W / SPACING), "path": round((math.ceil(FIELD_W / SPACING) - 1) * SPACING
                                                                 + math.ceil(FIELD_W / SPACING) * FIELD_L, 4),
            "survey": round(SURVEY, 2), "hectares": FIELD_W * FIELD_L // 10_000,
            "wind": {w: (round(survey_in_wind(w), 1), batteries(survey_in_wind(w))) for w in WINDS},
            "turn": min(w for w in WINDS if batteries(survey_in_wind(w)) > 1)}


def example_lines() -> list:
    """What the worked example prints: the minutes on the battery, the power with a battery twice as big, and the
    minutes with it."""
    power = 150 * (2.1 / 1.5) ** 1.5
    return [str(100 * 0.8 / 150 * 60), str(round(power)), str(round(200 * 0.8 / power * 60, 1))]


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


# --- the figures of the idea ---------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"rotors_alt": "Three drones with four rotors, seen from above. Two rotors turn clockwise and two the other way, so the body does not spin. Hover: all four rotors turn equally fast. Forward: the two rear rotors turn faster, the drone tips forward and flies forward. Turn: the two rotors that turn clockwise go faster, and the body turns the other way.",
           "rotors": ["Hover", "Forward", "Turn"],
           "rotors_key": "Filled: a rotor that turns fast. Dashed: a rotor that turns slower. The curved arrows show which way each rotor turns.",
           "survey_alt": "A mapping flight. Left, from the side: the camera at 80 m sees a strip of 120 m on the ground, 1.5 times its height, as the sensor of 13.2 mm is 1.5 times the focal length of 8.8 mm. Right, from above: the field in lanes, with the photos of two lanes next to each other overlapping by 70%.",
           "side": "From the side", "top": "From above", "height": "80 m", "strip": "120 m",
           "lens": "sensor 13.2 mm, lens 8.8 mm", "overlap": "70% shared",
           "survey_key": "Lanes 36 m apart: 30% of the 120 m strip is new in each lane. Made up."},
    "nl": {"rotors_alt": "Drie drones met vier rotors, van bovenaf. Twee rotors draaien met de klok mee en twee de andere kant op, en het lijf draait niet rond. Zweven: alle vier de rotors draaien even snel. Vooruit: de twee achterste rotors draaien sneller, de drone kantelt naar voren en vliegt vooruit. Draaien: de twee rotors met de klok mee gaan sneller, en het lijf draait de andere kant op.",
           "rotors": ["Zweven", "Vooruit", "Draaien"],
           "rotors_key": "Gevuld: een snel draaiende rotor. Gestreept: een rotor met een lagere snelheid. De gebogen pijlen tonen hoe elke rotor draait.",
           "survey_alt": "Een vlucht om een kaart te maken. Links, van opzij: de camera op 80 m ziet een strook van 120 m op de grond, 1,5 keer de hoogte, want de sensor van 13,2 mm is 1,5 keer de brandpuntsafstand van 8,8 mm. Rechts, van bovenaf: het veld in banen, met de foto's van twee banen naast elkaar met 70% overlap.",
           "side": "Van opzij", "top": "Van bovenaf", "height": "80 m", "strip": "120 m",
           "lens": "sensor 13,2 mm, lens 8,8 mm", "overlap": "70% gedeeld",
           "survey_key": "Banen 36 m uit elkaar: in elke baan is 30% van de strook van 120 m nieuw. Verzonnen."},
}


def _spin(cx: float, cy: float, r: float, clockwise: bool) -> str:
    """A curved arrow around a rotor, a quarter of a circle, with its head where the rotor turns to."""
    a0, a1 = (math.radians(200), math.radians(110)) if clockwise else (math.radians(-20), math.radians(70))
    x0, y0 = cx + r * math.cos(a0), cy - r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
    sweep = 1 if clockwise else 0
    body = (f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 {sweep} {x1:.1f},{y1:.1f}" '
            f'style="fill:none;stroke:var(--ea-ink-3);stroke-width:1"/>')
    tangent = a1 - math.pi / 2 if clockwise else a1 + math.pi / 2
    for side in (-1, 1):
        a = tangent + math.pi + side * 0.5
        body += _line(x1, y1, x1 + 5 * math.cos(a), y1 - 5 * math.sin(a), "ink-3")
    return body


def _quad(cx: float, cy: float, fast: set) -> str:
    """A drone from above, the nose up: rotors 0 front left, 1 front right, 2 rear right, 3 rear left. Rotors 0 and 2
    turn clockwise. A rotor in `fast` is filled."""
    body = ""
    spots = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for dx, dy in spots[:2]:
        body += _line(cx + 22 * dx, cy + 22 * dy, cx - 22 * dx, cy - 22 * dy, "ink-2", width=2)
    body += _box(cx - 8, cy - 8, cx + 8, cy + 8, "page", "ink")
    body += _line(cx, cy - 8, cx, cy - 15, "ink", width=2)
    for k, (dx, dy) in enumerate(spots):
        x, y = cx + 22 * dx, cy + 22 * dy
        body += _dot(x, y, 9, "ink" if k in fast else "", "ink" if k not in fast else "")
        body += _spin(x, y, 13, clockwise=k in (0, 2))
    return body


def rotors_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body = ""
    for k, (label, fast) in enumerate(zip(w["rotors"], ({0, 1, 2, 3}, {2, 3}, {0, 2}))):
        cx = 55 + k * 110
        body += _quad(cx, 58, fast)
        body += _text(cx, 120, label, 11, "ink", "middle", weight="1")
    body += _arrow(202, 76, math.pi / 2, 30, "ink-2", width=1.4)   # forward: the drone tips and flies to the top
    body += _spin(275, 58, 42, clockwise=False)                     # turn: the body turns the other way
    return _svg(330, 130, w["rotors_alt"], body) + _note(w["rotors_key"])


def survey_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body = _text(6, 12, w["side"], 11, "ink-2", weight="1") + _text(176, 12, w["top"], 11, "ink-2", weight="1")
    # from the side: the camera at 80 m, its view down to a strip of 120 m, at 1 px per meter
    cx, top, ground = 75, 34, 114
    body += _line(10, ground, 150, ground, "ink-2", width=1.4)
    pts = f"{cx},{top} {cx - 60},{ground} {cx + 60},{ground}"
    body += f'<polygon points="{pts}" style="fill:var(--ea-inset);stroke:var(--ea-ink-3);stroke-width:1"/>'
    body += _box(cx - 6, top - 6, cx + 6, top, "ink", "ink")
    body += _line(cx + 66, top, cx + 66, ground, "ink-3") + _text(cx + 70, (top + ground) / 2 + 4, w["height"], 11, "ink-2")
    body += _text(cx, ground + 15, w["strip"], 11, "ink-2", "middle")
    body += _text(6, ground + 32, w["lens"], 11, "ink-3")
    # from above: a field, five lanes, the photos of lanes 2 and 3 as strips that overlap
    x0, y0, fw, fh, per = 176, 22, 144, 100, 1.2   # 1.2 px per meter of a lane's spacing
    body += _box(x0, y0, x0 + fw, y0 + fh, "", "ink-2")
    sp = 36 * per * 0.66
    lanes = [x0 + sp / 2 + k * sp for k in range(int(fw // sp) + 1) if sp / 2 + k * sp < fw]
    strip = 120 * per * 0.66
    for k, x in enumerate(lanes[1:3]):
        body += _box(x - strip / 2, y0 + 4 + 6 * k, x + strip / 2, y0 + fh - 4 - 6 * k, "", "ink-3", dashed=True)
    path = []
    for k, x in enumerate(lanes):
        ys = (y0 + fh - 6, y0 + 6) if k % 2 == 0 else (y0 + 6, y0 + fh - 6)
        path += [f"{x:.1f},{ys[0]:.1f}", f"{x:.1f},{ys[1]:.1f}"]
    body += f'<polyline points="{" ".join(path)}" style="fill:none;stroke:var(--ea-ink);stroke-width:1.4"/>'
    body += _text(x0 + fw, y0 + fh + 15, w["overlap"], 11, "ink-3", "end")
    return _svg(330, ground + 40, w["survey_alt"], body) + _note(w["survey_key"])


# --- the slider: the wind along the lanes --------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "Wind {w} m/s along the lanes",
           "minutes": "{m} min over the field", "battery": "one battery: {b} min",
           "alt": "The field of the lesson in 28 lanes, with a wind of {w} m/s blowing down along them. The flight takes {m} minutes, and one battery lasts {b}: {n}.",
           "key": "Thick: lanes into the wind. Thin: lanes with the wind. Below, the minutes over the field against batteries of {b} minutes each.",
           "key_calm": "Without wind, every lane takes as long. Below, the minutes over the field against batteries of {b} minutes each.",
           "one": "one battery", "more": "{n} batteries",
           "said_calm": "**No wind**: the flight over the field takes {m} minutes, and one battery of {b} minutes is enough, with a little to spare.",
           "said_one": "**{w} m/s**: the lanes into the wind take longer than the lanes with it give back: {m} minutes, still one battery.",
           "said_more": "**{w} m/s**: {m} minutes over the field, and one battery lasts {b}: the drone has to land for a fresh battery, {n} in all."},
    "nl": {"title": "Wind {w} m/s langs de banen",
           "minutes": "{m} min over het veld", "battery": "één accu: {b} min",
           "alt": "Het veld van de les in 28 banen, met een wind van {w} m/s langs de banen. De vlucht duurt {m} minuten, en één accu houdt het {b} minuten vol: {n}.",
           "key": "Dik: banen tegen de wind in. Dun: banen met de wind mee. Onder: de minuten over het veld naast accu's van elk {b} minuten.",
           "key_calm": "Zonder wind duurt elke baan even lang. Onder: de minuten over het veld naast accu's van elk {b} minuten.",
           "one": "één accu", "more": "{n} accu's",
           "said_calm": "**Geen wind**: de vlucht over het veld duurt {m} minuten, en één accu van {b} minuten is genoeg, met een beetje over.",
           "said_one": "**{w} m/s**: de banen tegen de wind in kosten meer dan de banen met de wind mee terugwinnen: {m} minuten, nog steeds één accu.",
           "said_more": "**{w} m/s**: {m} minuten over het veld, en één accu houdt het {b} minuten vol: de drone moet landen voor een volle accu, {n} in totaal."},
}


def _wind(v) -> int:
    """A wind on the slider: a whole number from 0 to 8 m/s; anything else as the nearest such number, or 0."""
    try:
        v = float(v)
    except (TypeError, ValueError):
        return START_WIND
    if not math.isfinite(v):
        return START_WIND
    return int(min(max(round(v), WINDS[0]), WINDS[-1]))


def wind_said(v, lang: str) -> str:
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    w = _wind(v)
    m = survey_in_wind(w)
    n = batteries(m)
    key = "said_calm" if w == 0 else "said_one" if n == 1 else "said_more"
    count = t["one"] if n == 1 else t["more"].format(n=n)
    return t[key].format(w=w, m=num(m, lang, 1), b=num(FLIGHT, lang), n=count)


def wind_frame(v, lang: str):
    """The picture and the sentence under it for a wind along the lanes."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    w = _wind(v)
    m = survey_in_wind(w)
    n = batteries(m)
    count = t["one"] if n == 1 else t["more"].format(n=n)
    body = _text(6, 13, t["title"].format(w=w), 11, "ink", weight="1")
    x0, y0, per = 14, 26, 0.27   # px per meter: the field of 1000 by 600 m is 270 by 162 px
    fw, fh = FIELD_W * per, FIELD_L * per
    body += _box(x0, y0, x0 + fw, y0 + fh, "", "ink-2")
    lanes = math.ceil(FIELD_W / SPACING)
    for k in range(lanes):
        x = x0 + (SPACING / 2 + k * SPACING) * per
        into = k % 2 == 0   # the wind blows down the picture: lane 1 flies up, into it
        body += _line(x, y0 + 4, x, y0 + fh - 4, "ink" if into or w == 0 else "ink-3", width=2 if into and w else 1)
    for k in range(3):
        if w:
            body += _arrow(x0 + fw + 14, y0 + 20 + k * 50, -math.pi / 2, 10 + 3 * w, "ink-2", width=1.4)
    # below: the minutes against batteries
    yb, minute = y0 + fh + 22, 270 / 90
    for k in range(3):
        a, b = x0 + k * FLIGHT * minute, x0 + (k + 1) * FLIGHT * minute
        body += _box(a, yb - 7, min(b, x0 + 270), yb + 7, "", "ink-3", dashed=True)
    body += _box(x0, yb - 4, x0 + min(m, 90) * minute, yb + 4, "ink")
    body += _text(x0, yb + 22, t["minutes"].format(m=num(m, lang, 1)), 11, "ink-2")
    body += _text(x0 + 270, yb + 22, t["battery"].format(b=num(FLIGHT, lang)), 11, "ink-3", "end")
    alt = t["alt"].format(w=w, m=num(m, lang, 1), b=num(FLIGHT, lang), n=count)
    svg = _svg(330, yb + 30, alt, body) + _note(t["key_calm" if w == 0 else "key"].format(b=num(FLIGHT, lang)))
    return svg, wind_said(w, lang)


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
        "flight_minutes": {
            "title": "Your flight times",
            "head": "Minutes of flight by your `flight_minutes` on the battery of the lesson, for the drone alone and with a parcel (blue), and the right minutes (dashed).",
            "none": "Your function gives no number yet: your flight times show here when it does.",
            "odd": "Your `flight_minutes` gives {got} with the 0.5 kg parcel, and a flight time is one number, such as `20.78`.",
            "same": "Your `flight_minutes` gives 20.78 minutes with the 0.5 kg parcel: a third more mass takes more than a third off the 32 minutes, as the power grows with the mass to the power 1.5.",
            "other": "Your `flight_minutes` gives {mine} with the 0.5 kg parcel, and the drone of 2 kg flies 20.78 minutes: 80 Wh at 230.9 W.",
            "almost": "Your `flight_minutes` gives 20.78 with the 0.5 kg parcel, the right time, but not for every mass: the purple number is the right one.",
            "rows": ["drone alone", "+ 0.25 kg", "+ 0.5 kg", "+ 1 kg"], "right": "right: {v}", "unit": "minutes"},
        "lane_spacing": {
            "title": "Your lanes",
            "head": "The first 300 m of the field from above, with the lanes 80 m up at 70% overlap where your `lane_spacing` puts them (blue), the right lanes (dashed), and the strip that one photo of the first lane covers.",
            "none": "Your function gives no number yet: your lanes show here when it does.",
            "odd": "Your `lane_spacing` gives {got} for 80 m and 70%, and a spacing is one number of meters, such as `36.0`.",
            "same": "Your `lane_spacing` gives 36.0 m: a photo from 80 m covers 120 m, and the next lane adds 30% of that. At 100 m with 60% overlap, the lanes would lie 60 m apart.",
            "other": "Your `lane_spacing` gives {mine} m, and the lanes lie 36 m apart: the strip of 120 m, of which 30% is new.",
            "almost": "Your `lane_spacing` gives 36.0 m for 80 m and 70%, the right spacing, but not for another height or overlap. Does your function use the `altitude` and `overlap` it gets?",
            "yours": "yours: {v} m", "right": "right: {v} m", "photo": "one photo: 120 m", "few": "lanes too close or too far apart to draw"},
        "survey_minutes": {
            "title": "Your flight over the field",
            "head": "The minutes your `survey_minutes` gives for the field of the lesson in lanes 36 m apart (blue), against batteries of 32 minutes each (dashed boxes).",
            "none": "Your function gives no number yet: your flight shows here when it does.",
            "odd": "Your `survey_minutes` gives {got} for the field, and a flight time is one number, such as `29.62`.",
            "same": "Your `survey_minutes` gives 29.62 minutes: 28 lanes of 600 m and 27 hops of 36 m, 17.8 km at 10 m/s. One battery of 32 minutes is enough, with 2.4 minutes to spare.",
            "other": "Your `survey_minutes` gives {mine} minutes for the field, and the flight takes 29.62: 28 lanes of 600 m and 27 hops of 36 m, 17,772 m at 10 m/s.",
            "almost": "Your `survey_minutes` gives 29.62 minutes for the field of the lesson, the right time, but not for another field. Does your function use the `field_w`, `field_l`, `spacing` and `speed` it gets?",
            "yours": "yours: {v} min", "right": "right: {v} min", "battery": "battery {k}"},
    },
    "nl": {
        "flight_minutes": {
            "title": "Jouw vliegtijden",
            "head": "Minuten vliegen volgens jouw `flight_minutes` op de accu van de les, voor de drone zonder lading en met een pakket (blauw), en de goede minuten (gestreept).",
            "none": "Je functie geeft nog geen getal: je vliegtijden verschijnen hier zodra je functie dat doet.",
            "odd": "Je `flight_minutes` geeft {got} met het pakket van 0,5 kg, en een vliegtijd is één getal, zoals `20.78`.",
            "same": "Je `flight_minutes` geeft 20,78 minuten met het pakket van 0,5 kg: een derde meer massa haalt meer dan een derde van de 32 minuten af, want het vermogen groeit met de massa tot de macht 1,5.",
            "other": "Je `flight_minutes` geeft {mine} met het pakket van 0,5 kg, en de drone van 2 kg vliegt 20,78 minuten: 80 Wh bij 230,9 W.",
            "almost": "Je `flight_minutes` geeft 20,78 met het pakket van 0,5 kg, de goede tijd, en niet bij elke massa: het paarse getal is de goede tijd.",
            "rows": ["zonder lading", "+ 0,25 kg", "+ 0,5 kg", "+ 1 kg"], "right": "goed: {v}", "unit": "minuten"},
        "lane_spacing": {
            "title": "Jouw banen",
            "head": "De eerste 300 m van het veld van bovenaf, met de banen op 80 m hoogte bij 70% overlap op de plek van jouw `lane_spacing` (blauw), de goede banen (gestreept), en de strook van één foto van de eerste baan.",
            "none": "Je functie geeft nog geen getal: je banen verschijnen hier zodra je functie dat doet.",
            "odd": "Je `lane_spacing` geeft {got} voor 80 m en 70%, en een afstand tussen banen is één getal in meters, zoals `36.0`.",
            "same": "Je `lane_spacing` geeft 36,0 m: een foto van 80 m hoogte beslaat 120 m, en de volgende baan voegt 30% daarvan toe. Op 100 m met 60% overlap liggen de banen 60 m uit elkaar.",
            "other": "Je `lane_spacing` geeft {mine} m, en de banen liggen 36 m uit elkaar: de strook van 120 m, met 30% nieuw.",
            "almost": "Je `lane_spacing` geeft 36,0 m voor 80 m en 70%, de goede afstand, en niet voor een andere hoogte of overlap. Gebruikt je functie de `altitude` en `overlap` uit de aanroep?",
            "yours": "jouw: {v} m", "right": "goed: {v} m", "photo": "één foto: 120 m", "few": "banen te dicht bij elkaar of te ver uit elkaar om te tekenen"},
        "survey_minutes": {
            "title": "Jouw vlucht over het veld",
            "head": "De minuten volgens jouw `survey_minutes` voor het veld van de les in banen 36 m uit elkaar (blauw), naast accu's van elk 32 minuten (gestreepte vakken).",
            "none": "Je functie geeft nog geen getal: je vlucht verschijnt hier zodra je functie dat doet.",
            "odd": "Je `survey_minutes` geeft {got} voor het veld, en een vliegtijd is één getal, zoals `29.62`.",
            "same": "Je `survey_minutes` geeft 29,62 minuten: 28 banen van 600 m en 27 stukjes van 36 m ertussen, 17,8 km bij 10 m/s. Eén accu van 32 minuten is genoeg, met 2,4 minuten over.",
            "other": "Je `survey_minutes` geeft {mine} minuten voor het veld, en de vlucht duurt 29,62: 28 banen van 600 m en 27 stukjes van 36 m, 17.772 m bij 10 m/s.",
            "almost": "Je `survey_minutes` geeft 29,62 minuten voor het veld van de les, de goede tijd, en niet voor een ander veld. Gebruikt je functie de `field_w`, `field_l`, `spacing` en `speed` uit de aanroep?",
            "yours": "jouw: {v} min", "right": "goed: {v} min", "battery": "accu {k}"},
    },
}

TOP_MINUTES = 40   # the minute axis of the first picture runs from 0 to 40


def _plain(v):
    """A NumPy number, or an array with no axes, as the Python number it holds; anything else as it is."""
    if isinstance(v, np.generic) or isinstance(v, np.ndarray) and v.ndim == 0:
        return v.item()
    return v


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _mine_row(x0: float, per: float, y: float, label: str, value, want: float, w: dict, lang: str) -> str:
    """One row: the right minutes as a dashed box, the learner's as a blue bar in it, and the right value in purple
    under the label when they differ."""
    body = _text(10, y + 4, label, 11, "ink-2")
    body += _box(x0, y - 8, x0 + per * want, y + 8, "", "ink-3", dashed=True)
    if _number(value) and 0 <= value <= TOP_MINUTES * 1.1:
        body += _box(x0, y - 5, x0 + per * float(value), y + 5, "pred")
        body += _text(x0 + per * float(value) + 4, y + 4, num(value, lang, 1), 11, "pred")
    else:
        body += _text(x0 + per * TOP_MINUTES + 6, y + 4, "?", 11, "pred", weight="1")
    if not same_value(value, want):
        body += _text(10, y + 18, w["right"].format(v=num(want, lang)), 11, "loss", weight="1")
    return body


def flight_minutes_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["flight_minutes"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    masses = [DRONE_KG + p for p in PAYLOADS]
    mine = _call(lambda: [_plain(fn(BATTERY_WH, m)) for m in masses])
    if _failed(mine):
        return _empty(w)
    got = mine[2]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    wants = [flight_minutes(BATTERY_WH, m) for m in masses]
    x0, per = 100, 5
    body = ""
    for v in range(0, TOP_MINUTES + 1, 10):
        x = x0 + per * v
        body += _line(x, 6, x, 150, "line")
        body += _text(x, 164, num(v, lang), 11, "ink-3", "middle")
    body += _text(x0 + per * TOP_MINUTES, 178, w["unit"], 11, "ink-3", "end")
    for k, (label, value, want) in enumerate(zip(w["rows"], mine, wants)):
        body += _mine_row(x0, per, 20 + k * 36, label, value, want, w, lang)
    right = all(same_value(v, want) for v, want in zip(mine, wants))
    text_ = w["same"] if right else w["almost"] if same_value(got, wants[2]) else w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, 186, w["head"], body) + _note(text_), alt=w["head"])


def lane_spacing_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["lane_spacing"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [_plain(fn(ALTITUDE, SIDE_OVERLAP)), _plain(fn(100, 0.6)), _plain(fn(50, 0.0))])
    if _failed(mine):
        return _empty(w)
    got = mine[0]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    want = SPACING
    x0, y0, per, h = 15, 30, 1.0, 110   # 1 px per meter
    footprint = ALTITUDE * SENSOR_MM / FOCAL_MM
    first = footprint / 2   # the photo of the first lane starts at the edge of the field
    body = _box(x0, y0, x0 + footprint * per, y0 + h, "inset")
    body += _box(x0, y0, x0 + 300 * per, y0 + h, "", "ink-2")
    body += _line(x0, y0 - 7, x0 + footprint * per, y0 - 7, "ink-3", width=1)
    body += _line(x0, y0 - 11, x0, y0 - 3, "ink-3", width=1) + _line(x0 + footprint * per, y0 - 11, x0 + footprint * per, y0 - 3, "ink-3", width=1)
    body += _text(x0 + footprint * per / 2, y0 - 13, w["photo"], 11, "ink-2", "middle")
    right = same_value(got, want)
    if not right:
        k = 0
        while first + k * want < 299:
            x = x0 + (first + k * want) * per
            body += _line(x, y0 + 4, x, y0 + h - 4, "ink-3", dashed=True, width=1.4)
            k += 1
    if 3 <= got <= 300:
        k = 0
        while first + k * got < 299:
            x = x0 + (first + k * got) * per
            body += _line(x, y0 + 4, x, y0 + h - 4, "pred", width=2)
            k += 1
    else:
        body += _text(x0 + 150, y0 + h / 2 + 4, w["few"], 11, "pred", "middle")
    for v in range(0, 301, 100):
        body += _text(x0 + v * per, y0 + h + 15, f"{v} m", 11, "ink-3", "middle" if 0 < v < 300 else "start" if v == 0 else "end")
    y1 = y0 + h + 34
    body += _text(x0, y1, w["yours"].format(v=num(got, lang, 1)), 11, "pred", weight="1")
    if not right:
        body += _text(x0 + 150, y1, w["right"].format(v=num(want, lang, 1)), 11, "loss", weight="1")
    each = same_value(mine[1], lane_spacing(100, 0.6)) and same_value(mine[2], lane_spacing(50, 0.0))
    text_ = (w["same"] if each else w["almost"]) if right else w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, y1 + 8, w["head"], body) + _note(text_), alt=w["head"])


def survey_minutes_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["survey_minutes"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [_plain(fn(FIELD_W, FIELD_L, SPACING, SPEED)), _plain(fn(500, 400, 45.0, 8))])
    if _failed(mine):
        return _empty(w)
    got = mine[0]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    want = SURVEY
    x0, minute, y = 10, 300 / 96, 40   # three batteries of 32 minutes across 300 px
    body = ""
    for k in range(3):
        a = x0 + k * FLIGHT * minute
        body += _box(a, y - 12, a + FLIGHT * minute, y + 12, "", "ink-3", dashed=True)
        body += _text(a + 4, y - 17, w["battery"].format(k=k + 1), 11, "ink-3")
    right = same_value(got, want)
    if not right:
        body += _line(x0 + want * minute, y - 16, x0 + want * minute, y + 16, "ink-3", dashed=True, width=1.4)
    if 0 <= got <= 96:
        body += _box(x0, y - 6, x0 + got * minute, y + 6, "pred")
    else:
        body += _text(x0 + 300, y + 30, "?", 11, "pred", "end", weight="1")
    y1 = y + 34
    body += _text(x0, y1, w["yours"].format(v=num(got, lang)), 11, "pred", weight="1")
    if not right:
        body += _text(x0 + 160, y1, w["right"].format(v=num(want, lang)), 11, "loss", weight="1")
    other_field = same_value(mine[1], survey_minutes(500, 400, 45.0, 8))
    text_ = (w["same"] if other_field else w["almost"]) if right else w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, y1 + 8, w["head"], body) + _note(text_), alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["flight_minutes", "lane_spacing", "survey_minutes", "multirotor"]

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




# exercise 1: flight_minutes, how long the drone flies on its battery with a mass on board

FLIGHT_CASES = [(100, 2.0), (100, 1.5), (100, 2.5), (200, 2.1), (50, 1.5), (300, 6.0)]
_FM_START = ("def flight_minutes(battery_wh, mass):\n"
             "    # battery_wh: the energy of the battery in Wh; mass: everything the rotors lift, in kg\n"
             "    power = ...     # watts to hover: HOVER_W at DRONE_KG, growing with the mass to the power 1.5\n"
             "    return ...      # minutes on the part of the battery that may be used\n")


def _fm(power: str = "HOVER_W * (mass / DRONE_KG) ** 1.5",
        minutes: str = "battery_wh * (1 - RESERVE) / power * 60") -> str:
    out = _FM_START.replace(
        "    power = ...     # watts to hover: HOVER_W at DRONE_KG, growing with the mass to the power 1.5\n",
        f"    power = {power}\n", 1)
    return out.replace("    return ...      # minutes on the part of the battery that may be used\n",
                       f"    return {minutes}\n", 1)


_FM = _fm()
_FM_LINEAR = _fm(power="HOVER_W * mass / DRONE_KG")
_FM_SAME = _fm(power="HOVER_W")
_FM_NO_RESERVE = _fm(minutes="battery_wh / power * 60")
_FM_RESERVE = _fm(minutes="battery_wh * RESERVE / power * 60")
_FM_HOURS = _fm(minutes="battery_wh * (1 - RESERVE) / power")


# exercise 2: lane_spacing, how far apart the lanes of a mapping flight lie

SPACING_CASES = [(80, 0.7), (100, 0.6), (50, 0.8), (80, 0.0), (120, 0.75), (40, 0.5)]
_LS_START = ("def lane_spacing(altitude, overlap):\n"
             "    # altitude: meters above the ground; overlap: the part of a photo the next lane shares, 0.7 for 70%\n"
             "    footprint = ...     # meters of ground across one photo\n"
             "    return ...          # meters from one lane to the next\n")


def _ls(footprint: str = "altitude * SENSOR_MM / FOCAL_MM", spacing: str = "footprint * (1 - overlap)") -> str:
    out = _LS_START.replace("    footprint = ...     # meters of ground across one photo\n",
                            f"    footprint = {footprint}\n", 1)
    return out.replace("    return ...          # meters from one lane to the next\n", f"    return {spacing}\n", 1)


_LS = _ls()
_LS_TIMES = _ls(spacing="footprint * overlap")
_LS_NO_OVERLAP = _ls(spacing="footprint")
_LS_SWAPPED = _ls(footprint="altitude * FOCAL_MM / SENSOR_MM")
_LS_ALTITUDE = _ls(footprint="altitude")


# exercise 3: survey_minutes, the flight over a whole field

SURVEY_CASES = [(1000, 600, 36.0, 10), (500, 400, 45.0, 8), (100, 300, 50.0, 10), (360, 600, 36.0, 12),
                (40, 100, 60.0, 5), (1000, 600, 60.0, 10)]
_SM_START = ("def survey_minutes(field_w, field_l, spacing, speed):\n"
             "    # field_w and field_l: width and length of the field in m; spacing: m between lanes; speed: m/s\n"
             "    lanes = math.ceil(field_w / spacing)   # enough lanes to cover the whole width\n"
             "    path = ...       # every lane along the length, and a hop of one spacing between two lanes\n"
             "    return ...       # the minutes to fly the path\n")


def _sm(path: str = "lanes * field_l + (lanes - 1) * spacing", minutes: str = "path / speed / 60") -> str:
    out = _SM_START.replace(
        "    path = ...       # every lane along the length, and a hop of one spacing between two lanes\n",
        f"    path = {path}\n", 1)
    return out.replace("    return ...       # the minutes to fly the path\n", f"    return {minutes}\n", 1)


_SM = _sm()
_SM_NO_HOPS = _sm(path="lanes * field_l")
_SM_ALL_HOPS = _sm(path="lanes * (field_l + spacing)")
_SM_SECONDS = _sm(minutes="path / speed")
_SM_ONE_LANE = _sm(path="field_l + (lanes - 1) * spacing")
_SM_TIMES = _sm(minutes="path * speed / 60")


EXERCISES = {
    "flight_minutes": FunctionBox(
        name="flight_minutes",
        picture=flight_minutes_picture,
        function="flight_minutes",
        names={"HOVER_W": HOVER_W, "DRONE_KG": DRONE_KG, "RESERVE": RESERVE},
        start=_FM_START,
        solution=_FM,
        show=show_value,
        compare=same_outcome,
        visible=FLIGHT_CASES[:1],
        hidden=FLIGHT_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("linear", wrong=_FM_LINEAR,
                    en="`{call}` gives {got}, and it should give {want}: `HOVER_W * mass / DRONE_KG` makes the power grow just as fast as the mass. To hover, the power grows with the mass to the power 1.5: how do you write a power in Python?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `HOVER_W * mass / DRONE_KG` laat het vermogen even snel groeien als de massa. Om te zweven groeit het vermogen met de massa tot de macht 1,5: hoe schrijf je een macht in Python?"),
            Mistake("same-power", wrong=_FM_SAME,
                    en="`{call}` gives {got}, and it should give {want}: with `power = HOVER_W`, the drone needs as much power with a parcel as without one. How does `mass` come into the power?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `power = HOVER_W` heeft de drone met een pakket even veel vermogen nodig als zonder. Hoe komt `mass` in het vermogen?"),
            Mistake("no-reserve", wrong=_FM_NO_RESERVE,
                    en="`{call}` gives {got}, and it should give {want}: this flies the battery empty. The drone keeps `RESERVE` of it, a fifth: which part of `battery_wh` may it use?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo vliegt de drone de accu leeg. De drone houdt `RESERVE` over, een vijfde: welk deel van `battery_wh` mag de drone gebruiken?"),
            Mistake("reserve-only", wrong=_FM_RESERVE,
                    en="`{call}` gives {got}, and it should give {want}: `battery_wh * RESERVE` is the part the drone keeps, a fifth. It flies on the rest: what is the rest of 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `battery_wh * RESERVE` is het deel dat de drone overhoudt, een vijfde. De drone vliegt op de rest: wat is de rest van 1?"),
            Mistake("hours", wrong=_FM_HOURS,
                    en="`{call}` gives {got}, and it should give {want}: watt-hours over watts gives hours. How many minutes are in an hour?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: wattuur gedeeld door watt geeft uren. Hoeveel minuten zitten er in een uur?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the power to hover with this mass, and the minutes the usable energy lasts at that power.",
                      "nl": "Vervang de twee keer `...`: het vermogen om met deze massa te zweven, en de minuten dat de bruikbare energie het bij dat vermogen volhoudt."},
            "arguments": {"en": "The check calls `{call}`, with a battery and a mass, and the `def` line of your function has another number of names between its parentheses. Can you keep `(battery_wh, mass)`?",
                          "nl": "De check roept `{call}` aan, met een accu en een massa, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(battery_wh, mass)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `power` grow with `(mass / DRONE_KG) ** 1.5`, and does the `return` line turn the usable watt-hours over the power into minutes?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `power` met `(mass / DRONE_KG) ** 1.5`, en maakt de `return`-regel van de bruikbare wattuur gedeeld door het vermogen minuten?"},
            "almost": {"en": "Right for the drone with the 0.5 kg parcel. But `{call}` gives {got}, and it should give {want}. Does your function use the `battery_wh` and `mass` it gets?",
                       "nl": "Goed voor de drone met het pakket van 0,5 kg. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `battery_wh` en `mass` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give minutes. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moeten minuten zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: with the 0.5 kg parcel, the drone of 2 kg needs 230.9 W and flies 20.78 minutes, where it flew 32 without. The check also tried the drone alone, a battery twice as big that weighs 0.6 kg more (38.6 minutes, not 64), and a large drone of 6 kg.",
                        "nl": "Goed: met het pakket van 0,5 kg heeft de drone van 2 kg 230,9 W nodig en vliegt 20,78 minuten, waar de drone zonder pakket 32 minuten vloog. De check probeerde ook de drone zonder lading, een twee keer zo grote accu met 0,6 kg extra (38,6 minuten, geen 64), en een grote drone van 6 kg."},
        },
    ),
    "lane_spacing": FunctionBox(
        name="lane_spacing",
        picture=lane_spacing_picture,
        function="lane_spacing",
        names={"SENSOR_MM": SENSOR_MM, "FOCAL_MM": FOCAL_MM},
        start=_LS_START,
        solution=_LS,
        show=show_value,
        compare=same_outcome,
        visible=SPACING_CASES[:1],
        hidden=SPACING_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("times-overlap", wrong=_LS_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: `footprint * overlap` is the part two photos share. The next lane moves on by the part that is new: what is left of the photo?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `footprint * overlap` is het deel dat twee foto's delen. De volgende baan schuift op met het nieuwe deel: wat blijft er over van de foto?"),
            Mistake("no-overlap", wrong=_LS_NO_OVERLAP,
                    en="`{call}` gives {got}, and it should give {want}: lanes a whole photo apart only touch, and share nothing. How much does the next lane move on with an `overlap` of 0.7?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: banen een hele foto uit elkaar raken elkaar net, en delen niets. Hoeveel schuift de volgende baan op bij een `overlap` van 0,7?"),
            Mistake("swapped", wrong=_LS_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: `FOCAL_MM / SENSOR_MM` makes the photo narrower than the height. The sensor is 1.5 times the focal length, and the strip on the ground 1.5 times the height: which goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `FOCAL_MM / SENSOR_MM` maakt de foto smaller dan de hoogte. De sensor is 1,5 keer de brandpuntsafstand, en de strook op de grond 1,5 keer de hoogte: welke staat bovenaan?"),
            Mistake("altitude", wrong=_LS_ALTITUDE,
                    en="`{call}` gives {got}, and it should give {want}: `footprint = altitude` makes the photo as wide as the height. How much wider does the lens make it, with `SENSOR_MM` and `FOCAL_MM`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `footprint = altitude` maakt de foto even breed als de hoogte. Hoeveel breder maakt de lens de foto, met `SENSOR_MM` en `FOCAL_MM`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the width of a photo on the ground, and the part of it that is new in the next lane.",
                      "nl": "Vervang de twee keer `...`: de breedte van een foto op de grond, en het deel daarvan dat nieuw is in de volgende baan."},
            "arguments": {"en": "The check calls `{call}`, with a height and an overlap, and the `def` line of your function has another number of names between its parentheses. Can you keep `(altitude, overlap)`?",
                          "nl": "De check roept `{call}` aan, met een hoogte en een overlap, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(altitude, overlap)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `footprint` the height times `SENSOR_MM / FOCAL_MM`, and does the `return` line keep the part `1 - overlap` of it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `footprint` de hoogte keer `SENSOR_MM / FOCAL_MM`, en houdt de `return`-regel het deel `1 - overlap` daarvan over?"},
            "almost": {"en": "Right for 80 m and 70%. But `{call}` gives {got}, and it should give {want}. Does your function use the `altitude` and `overlap` it gets?",
                       "nl": "Goed voor 80 m en 70%. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `altitude` en `overlap` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give meters. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moeten meters zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: from 80 m, a photo covers 120 m of ground, and with 70% overlap the lanes lie 36 m apart. The check also tried 100 m with 60% (60 m), no overlap at all (the whole photo), and 120 m with 75%.",
                        "nl": "Goed: van 80 m hoogte beslaat een foto 120 m grond, en met 70% overlap liggen de banen 36 m uit elkaar. De check probeerde ook 100 m met 60% (60 m), helemaal geen overlap (de hele foto), en 120 m met 75%."},
        },
    ),
    "survey_minutes": FunctionBox(
        name="survey_minutes",
        picture=survey_minutes_picture,
        function="survey_minutes",
        names={"math": math},
        start=_SM_START,
        solution=_SM,
        show=show_value,
        compare=same_outcome,
        visible=SURVEY_CASES[:1],
        hidden=SURVEY_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-hops", wrong=_SM_NO_HOPS,
                    en="`{call}` gives {got}, and it should give {want}: the lanes alone, and the drone also flies from the end of one lane to the start of the next. How many hops of `spacing` are there between `lanes` lanes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: alleen de banen, en de drone vliegt ook van het eind van de ene baan naar het begin van de volgende. Hoeveel stukjes van `spacing` liggen er tussen `lanes` banen?"),
            Mistake("all-hops", wrong=_SM_ALL_HOPS,
                    en="`{call}` gives {got}, and it should give {want}: one hop after every lane, also after the last. After the last lane the flight is over: how many hops are there between `lanes` lanes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: na elke baan een stukje naar de volgende, ook na de laatste. Na de laatste baan is de vlucht klaar: hoeveel stukjes liggen er tussen `lanes` banen?"),
            Mistake("one-lane", wrong=_SM_ONE_LANE,
                    en="`{call}` gives {got}, and it should give {want}: `field_l` once is one lane, and the drone flies every lane along the whole length. How many times does it fly `field_l`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `field_l` één keer is één baan, en de drone vliegt elke baan over de hele lengte. Hoe vaak vliegt de drone `field_l`?"),
            Mistake("seconds", wrong=_SM_SECONDS,
                    en="`{call}` gives {got}, and it should give {want}: meters over meters per second gives seconds. How many seconds are in a minute?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: meters gedeeld door meters per seconde geeft seconden. Hoeveel seconden zitten er in een minuut?"),
            Mistake("times-speed", wrong=_SM_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: `path * speed` grows when the drone flies faster, and a faster drone is done sooner. Time is distance over speed: which way round?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `path * speed` groeit als de drone harder vliegt, en een snellere drone is eerder klaar. Tijd is afstand gedeeld door snelheid: welke kant op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the meters of the whole path, and the minutes to fly it at `speed`.",
                      "nl": "Vervang de twee keer `...`: de meters van het hele pad, en de minuten om het pad te vliegen met `speed`."},
            "arguments": {"en": "The check calls `{call}`, with the width and length of a field, a spacing and a speed, and the `def` line of your function has another number of names between its parentheses. Can you keep `(field_w, field_l, spacing, speed)`?",
                          "nl": "De check roept `{call}` aan, met de breedte en lengte van een veld, een afstand tussen banen en een snelheid, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(field_w, field_l, spacing, speed)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `path` every lane along `field_l` plus `lanes - 1` hops of `spacing`, and does the `return` line turn meters at `speed` into minutes?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `path` elke baan over `field_l` plus `lanes - 1` stukjes van `spacing`, en maakt de `return`-regel van meters bij `speed` minuten?"},
            "almost": {"en": "Right for the field of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function use the `field_w`, `field_l`, `spacing` and `speed` it gets?",
                       "nl": "Goed voor het veld van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `field_w`, `field_l`, `spacing` en `speed` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give minutes. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moeten minuten zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: 28 lanes of 600 m and 27 hops of 36 m make 17,772 m, 29.62 minutes at 10 m/s: one battery of 32 minutes, with 2.4 to spare. The check also tried a smaller field, a field narrower than one lane, and lanes 60 m apart.",
                        "nl": "Goed: 28 banen van 600 m en 27 stukjes van 36 m maken 17.772 m, 29,62 minuten bij 10 m/s: één accu van 32 minuten, met 2,4 minuten over. De check probeerde ook een kleiner veld, een veld smaller dan één baan, en banen 60 m uit elkaar."},
        },
    ),
}


CASES = [
    ("flight_minutes", _FM_START, "empty", None),
    ("flight_minutes", _FM, "correct", None),
    ("flight_minutes", _FM_LINEAR, "wrong", "linear"),
    ("flight_minutes", _FM_SAME, "wrong", "same-power"),
    ("flight_minutes", _FM_NO_RESERVE, "wrong", "no-reserve"),
    ("flight_minutes", _FM_RESERVE, "wrong", "reserve-only"),
    ("flight_minutes", _FM_HOURS, "wrong", "hours"),
    ("flight_minutes", _fm(minutes="..."), "wrong", "dots-left"),
    ("flight_minutes", "def flight_minutes(battery_wh, mass):\n"
                       "    return 60 * 0.8 * battery_wh / (150 * (mass / 1.5) ** 1.5)\n", "correct", None),
    ("flight_minutes", _fm(power="HOVER_W * (mass / DRONE_KG) ** (3 / 2)"), "correct", None),
    ("flight_minutes", "def flight_minutes(battery_wh, mass):\n    return 20.7846097\n", "almost", None),
    ("lane_spacing", _LS_START, "empty", None),
    ("lane_spacing", _LS, "correct", None),
    ("lane_spacing", _LS_TIMES, "wrong", "times-overlap"),
    ("lane_spacing", _LS_NO_OVERLAP, "wrong", "no-overlap"),
    ("lane_spacing", _LS_SWAPPED, "wrong", "swapped"),
    ("lane_spacing", _LS_ALTITUDE, "wrong", "altitude"),
    ("lane_spacing", _ls(spacing="..."), "wrong", "dots-left"),
    ("lane_spacing", "def lane_spacing(altitude, overlap):\n    return 1.5 * altitude * (1 - overlap)\n", "correct", None),
    ("lane_spacing", "def lane_spacing(altitude, overlap):\n    return 36.0\n", "almost", None),
    ("survey_minutes", _SM_START, "empty", None),
    ("survey_minutes", _SM, "correct", None),
    ("survey_minutes", _SM_NO_HOPS, "wrong", "no-hops"),
    ("survey_minutes", _SM_ALL_HOPS, "wrong", "all-hops"),
    ("survey_minutes", _SM_ONE_LANE, "wrong", "one-lane"),
    ("survey_minutes", _SM_SECONDS, "wrong", "seconds"),
    ("survey_minutes", _SM_TIMES, "wrong", "times-speed"),
    ("survey_minutes", _sm(minutes="..."), "wrong", "dots-left"),
    ("survey_minutes", _sm(path="lanes * field_l + spacing * (lanes - 1)", minutes="path / (speed * 60)"), "correct", None),
    ("survey_minutes", "def survey_minutes(field_w, field_l, spacing, speed):\n    return 29.62\n", "almost", None),
]
