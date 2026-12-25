# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-among-people: the distances people keep (the zones of Hall), where a robot looks, and
how human it looks (the uncanny valley of Mori). The zone of a distance (zone), the heading that faces a person
(facing), and the place to stop at a polite distance, facing the person (approach). The figures of the idea, the
slider over the distance to stop at, and the pictures of the learner's work."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as ZONES. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


# --- the zones of Hall and the scene of the lesson ---------------------------------------------------------------------
# Edward T. Hall, The Hidden Dimension (1966): intimate up to 18 inches, personal up to 4 feet, social up to 12 feet,
# public from 12 feet on (its close phase up to 25 feet), here in meters. Each edge belongs to the next zone, the farther
# one.

ZONES = Named([("intimate", 0.46), ("personal", 1.2), ("social", 3.7)], "ZONES")
FAR = 7.6                           # where the close phase of the public zone ends, in meters: the bar of the figure
ROBOT = (1.0, 0.5)                  # the robot of the exercises, (x, y) in meters
PERSON = (3.0, 2.0)                 # the person: 2 m to the right and 1.5 m up, 2.5 m away
STOP = 1.2                          # the distance to stop at: the edge of the social zone
PEOPLE = [(0.3, 0.2), (1.0, 0.6), (2.4, 1.8), (6.0, 0.0)]   # the people of the worked example, the robot at (0, 0)


def zone(distance):
    """The zone of Hall that a distance in meters falls in: intimate, personal, social or public."""
    for name, edge in ZONES:
        if distance < edge:
            return name
    return "public"


def facing(robot, person):
    """The heading in radians at which a robot at (x, y) faces a person at (x, y): 0 to the right, π / 2 up."""
    dx = person[0] - robot[0]
    dy = person[1] - robot[1]
    return float(np.arctan2(dy, dx))


def approach(robot, person, stop):
    """Where a robot at (x, y) stops on the straight line to a person, `stop` meters from the person, and the heading
    that faces the person there: (x, y, heading). A robot closer than `stop` backs away along that line."""
    dx = person[0] - robot[0]
    dy = person[1] - robot[1]
    gap = float(np.linalg.norm([dx, dy]))
    go = gap - stop
    return robot[0] + go * dx / gap, robot[1] + go * dy / gap, float(np.arctan2(dy, dx))


# --- the slider: the distance at which the robot stops ------------------------------------------------------------------

STOPS = (0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.6, 2.0, 2.5, 3.0, 3.5, 4.0)
START_STOP = 0.6
SLIDER_START = 5.0                  # the robot starts 5 m from the person


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    gaps = [round(float(np.linalg.norm(p)), 2) for p in PEOPLE]
    return {"gaps": gaps, "zones": [zone(g) for g in gaps], "visible": zone(1.5),
            "facing": round(facing(ROBOT, PERSON), 4), "degrees": round(math.degrees(facing(ROBOT, PERSON)), 1),
            "gap": round(float(np.linalg.norm(np.subtract(PERSON, ROBOT))), 2),
            "approach": tuple(round(v, 4) for v in approach(ROBOT, PERSON, STOP)),
            "slider": {s: zone(s) for s in STOPS}}


def example_lines() -> list:
    """What the worked example prints: where each person stands, the distance rounded, and whether it is under 1.2."""
    out = []
    for x, y in PEOPLE:
        gap = np.linalg.norm([x, y])
        out.append(f"{x} {y} {round(gap, 2)} {gap < 1.2}")
    return out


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
    "en": {"zones_alt": "The four zones of Hall as bars on a line of meters from a person: intimate up to 0.46 m, personal up to 1.2 m, social up to 3.7 m, and public from 3.7 m on.",
           "zones": ["intimate: up to 0.46 m", "personal: up to 1.2 m", "social: up to 3.7 m", "public: from 3.7 m"],
           "meters": "meters from the person",
           "zones_key": "The zones of Hall for adults in the northeastern United States, 1966. Dot: the person. Dashed: the public zone goes on. The distances change with culture, person and place.",
           "valley_alt": "A sketch of the uncanny valley of Mori: as a robot looks more human, people like it more, from an industrial robot to a toy robot, until a sharp dip just before it looks fully human, at a prosthetic hand, and a steep climb to a healthy person.",
           "likeness": "how human it looks", "liking": "how much people like it",
           "points": ["industrial robot", "toy robot", "prosthetic hand", "healthy person"],
           "valley": "the valley",
           "valley_key": "After the first figure in the essay of Mori, 1970: an idea, not a measured curve. Mori later called it an intuition."},
    "nl": {"zones_alt": "De vier zones van Hall als balken op een lijn van meters vanaf een persoon: intiem tot 0,46 m, persoonlijk tot 1,2 m, sociaal tot 3,7 m, en publiek vanaf 3,7 m.",
           "zones": ["intiem: tot 0,46 m", "persoonlijk: tot 1,2 m", "sociaal: tot 3,7 m", "publiek: vanaf 3,7 m"],
           "meters": "meter vanaf de persoon",
           "zones_key": "De zones van Hall voor volwassenen in het noordoosten van de Verenigde Staten, 1966. Stip: de persoon. Gestreept: de publieke zone loopt door. De afstanden verschillen per cultuur, persoon en plek.",
           "valley_alt": "Een schets van de uncanny valley van Mori: hoe menselijker een robot eruitziet, hoe meer mensen de robot mogen, van een industriële robot tot een speelgoedrobot, tot een diepe dip vlak voor echte gelijkenis, bij een prothesehand, en een steile klim tot een gezond mens.",
           "likeness": "hoe menselijk het eruitziet", "liking": "hoe sympathiek mensen het vinden",
           "points": ["industriële robot", "speelgoedrobot", "prothesehand", "gezond mens"],
           "valley": "de vallei",
           "valley_key": "Naar de eerste figuur in het essay van Mori, 1970: een idee, geen gemeten kromme. Mori noemde het later een intuïtie."},
}

ZONE_ENDS = [(0.0, 0.46), (0.46, 1.2), (1.2, 3.7), (3.7, FAR)]


def zones_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0, per_m, top, row = 146, 21, 8, 24
    body = ""
    for k, (label, (a, b)) in enumerate(zip(w["zones"], ZONE_ENDS)):
        y = 6 + k * row
        body += _text(x0 - 8, y + 12, label, 11, "ink-2", "end")
        body += _box(x0 + per_m * a, y + 3, x0 + per_m * b, y + 15, "ink-3")
        if b == FAR:
            body += _box(x0 + per_m * b, y + 3, x0 + per_m * top, y + 15, "", "ink-3", dashed=True)
    base = 6 + 4 * row + 2
    body += _dot(x0, base, 3.5)
    body += _ticks(x0, base, per_m, top, 2, w["meters"], lang)
    return _svg(330, base + 36, w["zones_alt"], body) + _note(w["zones_key"])


def _liking(x: float) -> float:
    """The shape of the sketch: a slow climb to a first hill at 70% likeness, a dip to -0.6 at 87%, a steep climb."""
    if x <= 70:
        return 0.6 * x / 70
    if x <= 87:
        return 0.6 - 1.2 * ((x - 70) / 17) ** 2
    return -0.6 + 1.6 * ((x - 87) / 13) ** 1.5


VALLEY_POINTS = [(8, "start", 0, 18), (55, "middle", 0, -12), (87, "end", -8, 4), (100, "end", -10, 4)]


def valley_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0, width, ytop, height = 14, 300, 34, 130

    def px(x, y):
        return x0 + width * x / 100, ytop + height * (1.05 - y) / 1.8

    zero = px(0, 0)[1]
    body = _text(x0, 14, w["liking"], 11, "ink-3")
    body += _line(x0, zero, x0 + width, zero, "line", width=1.2)
    body += _line(x0, ytop - 6, x0, ytop + height, "line", width=1.2)
    path = " ".join(f"{'M' if i == 0 else 'L'}{px(x, _liking(x))[0]:.1f},{px(x, _liking(x))[1]:.1f}"
                    for i, x in enumerate(v / 2 for v in range(0, 201)))
    body += f'<path d="{path}" style="fill:none;stroke:var(--ea-ink-2);stroke-width:1.8"/>'
    for (x, anchor, dx, dy), label in zip(VALLEY_POINTS, w["points"]):
        cx, cy = px(x, _liking(x))
        body += _dot(cx, cy, 3.5)
        body += _text(cx + dx, cy + dy, label, 11, "ink-2", anchor)
    cx, cy = px(87, _liking(87))
    body += _text(cx + 4, cy + 20, w["valley"], 11, "ink-3", "middle")
    body += _text(x0 + 4, ytop + height + 16, w["likeness"] + " →", 11, "ink-3")
    return _svg(330, ytop + height + 22, w["valley_alt"], body) + _note(w["valley_key"])


# --- the slider: the distance at which the robot stops ------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "stop at {d} m: the {zone} zone", "meters": "meters from the person",
           "zones": {"intimate": "intimate", "personal": "personal", "social": "social", "public": "public"},
           "names": {"intimate": "intimate", "personal": "personal", "social": "social", "public": "public"},
           "alt": "A robot drives from 5 m away to a person and stops at {d} m, in the {zone} zone of Hall.",
           "key": "Filled dot: the person. Arrow: the robot, facing the person. Dashed: the way it drove from 5 m.",
           "said": {"intimate": "**Stop at {d} m**: the intimate zone, which people keep for the people closest to them. A robot this close is too close.",
                    "personal": "**Stop at {d} m**: the personal zone, for friends and family. For a robot a person does not know, that is close.",
                    "social": "**Stop at {d} m**: the social zone, the distance for talking with people one does not know well, as at a counter.",
                    "public": "**Stop at {d} m**: the public zone, the distance between a speaker and an audience: too far for a talk."}},
    "nl": {"title": "stop op {d} m: de {zone} zone", "meters": "meter vanaf de persoon",
           "zones": {"intimate": "intieme", "personal": "persoonlijke", "social": "sociale", "public": "publieke"},
           "names": {"intimate": "intiem", "personal": "persoonlijk", "social": "sociaal", "public": "publiek"},
           "alt": "Een robot rijdt van 5 m afstand naar een persoon en stopt op {d} m, in de {zone} zone van Hall.",
           "key": "Gevulde stip: de persoon. Pijl: de robot, met de neus naar de persoon. Gestreept: de weg vanaf 5 m.",
           "said": {"intimate": "**Stop op {d} m**: de intieme zone, voor de mensen het dichtst bij iemand. Een robot zo dichtbij is te dichtbij.",
                    "personal": "**Stop op {d} m**: de persoonlijke zone, voor vrienden en familie. Voor een onbekende robot is dat dichtbij.",
                    "social": "**Stop op {d} m**: de sociale zone, de afstand voor een gesprek met mensen zonder een goede band, zoals aan een balie.",
                    "public": "**Stop op {d} m**: de publieke zone, de afstand tussen een spreker en het publiek: te ver voor een gesprek."}},
}


def _stop(d) -> float:
    """The nearest stop of the slider; text, NaN and the like go to the stop the slider starts at."""
    try:
        d = float(d)
    except (TypeError, ValueError, OverflowError):
        d = START_STOP
    if not math.isfinite(d):
        d = START_STOP
    return min(STOPS, key=lambda s: abs(s - d))


def stop_said(d, lang: str) -> str:
    d = _stop(d)
    lang = _lang(lang)
    return EXPLORE_TEXT[lang]["said"][zone(d)].format(d=num(d, lang))


def _strip(x0: float, y: float, per_m: float, top: float, lang: str) -> str:
    """The four zones as bands on a line of meters from the person, with their names under them."""
    names = EXPLORE_TEXT[lang]["names"]
    body = ""
    for (a, b), (name, _) in zip(ZONE_ENDS, ZONES + [("public", FAR)]):
        a, b = min(a, top), min(b, top)
        body += _box(x0 + per_m * a, y, x0 + per_m * b, y + 18, "inset" if name in ("personal", "public") else "",
                     "line")
    for name, at, dy in (("intimate", 0.0, 32), ("personal", 0.83, 46), ("social", 2.45, 32), ("public", 4.4, 32)):
        anchor = "start" if name == "intimate" else "middle"
        body += _text(x0 + per_m * at, y + 18 + dy - 18, names[name], 11, "ink-3", anchor)
    return body


def stop_frame(d, lang: str) -> tuple:
    d = _stop(d)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    x0, per_m, top, y = 18, 58, 5.2, 30
    name = w["zones"][zone(d)]
    body = _text(10, 16, w["title"].format(d=num(d, lang), zone=name), 12, "ink", weight="1")
    body += _strip(x0, y, per_m, top, lang)
    body += _line(x0 + per_m * SLIDER_START, y + 9, x0 + per_m * d, y + 9, "ink-3", dashed=True, width=1.4)
    body += _dot(x0 + per_m * SLIDER_START, y + 9, 3, "", "ink-3")
    body += _arrow(x0 + per_m * d + 16, y + 9, math.pi, 16, "ink", width=2.2)
    body += _dot(x0, y + 9, 5)
    body += _ticks(x0, y + 58, per_m, 5, 1, w["meters"], lang)
    alt = w["alt"].format(d=num(d, lang), zone=name)
    return _svg(330, y + 94, alt, body) + _note(w["key"]), stop_said(d, lang)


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
        "zone": {
            "title": "Your zones",
            "head": "The zones of Hall, with the distance of the check, 1.5 m, and the four people of the worked example (blue dots), and the zone your `zone` gives for each.",
            "none": "Your function gives nothing yet: its zones show here when it does.",
            "odd": "Your `zone` gives {got} for 1.5 m, and a zone is a name, such as `\"personal\"`.",
            "same": "Your `zone` gives `\"social\"` for 1.5 m: a robot that stops there keeps the distance of people who do not know each other well. The people of the worked example stand in the four zones, one in each.",
            "other": "Your `zone` gives {mine} for 1.5 m, and 1.5 m is in the social zone, from 1.2 to 3.7 m.",
            "row": "{d} m", "hall": "Hall: {zone}", "meters": "meters from the person"},
        "facing": {
            "title": "Your heading",
            "head": "The robot at `(1.0, 0.5)` and the person at `(3.0, 2.0)`, seen from above, the heading your `facing` gives (blue arrow), and the straight line to the person (dashed).",
            "none": "Your function gives no number yet: your heading shows here when it does.",
            "odd": "Your `facing` gives {got}, and a heading is one number, in radians, such as `0.5`.",
            "same": "Your `facing` gives `0.6435`: 0.6435 radians is 36.9 degrees to the left of the x-axis, the direction of 2 m to the right and 1.5 m up. The robot looks at the person.",
            "other": "Your `facing` gives {mine}, and the person is 2 m to the right and 1.5 m up: a heading of 0.6435 radians, 36.9 degrees.",
            "robot": "robot", "person": "person"},
        "approach": {
            "title": "Your stop",
            "head": "The robot starts at `(1.0, 0.5)`, seen from above, and stops 1.2 m from the person at `(3.0, 2.0)` (dashed circle): the way and the pose your `approach` gives (blue), and the right place to stop (dashed).",
            "none": "Your function gives no pose yet: where your robot stops shows here when it does.",
            "odd": "Your `approach` gives {got}, and a pose is three numbers: x, y and the heading, such as `(1.0, 0.5, 0.2)`.",
            "same": "Your `approach` gives `(2.04, 1.28, 0.6435)`: the robot drives 1.3 of the 2.5 m and stops 1.2 m from the person, at the edge of the social zone, facing the person.",
            "other": "Your `approach` gives {mine}: the robot stops {gap} m from the person, and it should stop 1.2 m away, at `(2.04, 1.28)`, with a heading of 0.6435.",
            "gap": "1.2 m", "outside": "your stop is outside the picture", "robot": "robot", "person": "person"},
    },
    "nl": {
        "zone": {
            "title": "Jouw zones",
            "head": "De zones van Hall, met de afstand van de check, 1,5 m, en de vier mensen uit het uitgewerkte voorbeeld (blauwe stippen), en de zone volgens jouw `zone` voor elke afstand.",
            "none": "Je functie geeft nog niets: de zones verschijnen hier zodra je functie dat doet.",
            "odd": "Je `zone` geeft {got} voor 1,5 m, en een zone is een naam, zoals `\"personal\"`.",
            "same": "Je `zone` geeft `\"social\"` voor 1,5 m: een robot met een stop op deze afstand houdt de afstand van mensen zonder een goede band. De mensen uit het uitgewerkte voorbeeld staan in de vier zones, in elke zone één.",
            "other": "Je `zone` geeft {mine} voor 1,5 m, en 1,5 m ligt in de sociale zone, van 1,2 tot 3,7 m.",
            "row": "{d} m", "hall": "Hall: {zone}", "meters": "meter vanaf de persoon"},
        "facing": {
            "title": "Jouw koers",
            "head": "De robot op `(1.0, 0.5)` en de persoon op `(3.0, 2.0)`, van bovenaf gezien, de koers volgens jouw `facing` (blauwe pijl) en de rechte lijn naar de persoon (gestreept).",
            "none": "Je functie geeft nog geen getal: je koers verschijnt hier zodra je functie dat doet.",
            "odd": "Je `facing` geeft {got}, en een koers is één getal, in radialen, zoals `0.5`.",
            "same": "Je `facing` geeft `0.6435`: 0,6435 radialen is 36,9 graden links van de x-as, de richting van 2 m naar rechts en 1,5 m omhoog. De robot kijkt naar de persoon.",
            "other": "Je `facing` geeft {mine}, en de persoon staat 2 m naar rechts en 1,5 m omhoog: een koers van 0,6435 radialen, 36,9 graden.",
            "robot": "robot", "person": "persoon"},
        "approach": {
            "title": "Jouw stop",
            "head": "De robot begint op `(1.0, 0.5)`, van bovenaf gezien, en stopt op 1,2 m van de persoon op `(3.0, 2.0)` (gestreepte cirkel): de weg en de pose volgens jouw `approach` (blauw), en de goede plek om te stoppen (gestreept).",
            "none": "Je functie geeft nog geen pose: de plek van je robot verschijnt hier zodra je functie dat doet.",
            "odd": "Je `approach` geeft {got}, en een pose bestaat uit drie getallen: x, y en de koers, zoals `(1.0, 0.5, 0.2)`.",
            "same": "Je `approach` geeft `(2.04, 1.28, 0.6435)`: de robot rijdt 1,3 van de 2,5 m en stopt op 1,2 m van de persoon, aan de rand van de sociale zone, met de neus naar de persoon.",
            "other": "Je `approach` geeft {mine}: de robot stopt op {gap} m van de persoon, en hoort op 1,2 m te stoppen, op `(2.04, 1.28)`, met een koers van 0,6435.",
            "gap": "1,2 m", "outside": "je stop valt buiten het plaatje", "robot": "robot", "person": "persoon"},
    },
}

ZONE_PROBES = [0.36, 1.17, 1.5, 3.0, 6.0]   # the four people of the worked example, and the 1.5 m of the check


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _row_value(got) -> str:
    """What a row of the zone picture shows of the learner's answer: a name or a number, kept short; else a "?"."""
    if isinstance(got, str) or got is None or (_number(got) and math.isfinite(float(got))):
        out = show_value(got).strip("`")
        return out if len(out) <= 22 else out[:21] + "…"
    return "?"


def zone_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["zone"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [fn(d) for d in ZONE_PROBES])
    if _failed(mine):
        return _empty(w)
    x0, per_m, top, y = 18, 46, 6.6, 6
    body = _strip(x0, y, per_m, top, lang)
    for d in ZONE_PROBES:
        body += _dot(x0 + per_m * d, y + 9, 3.5, "pred")
    body += _ticks(x0, y + 58, per_m, 6, 1, w["meters"], lang)
    names = EXPLORE_TEXT[lang]["names"]
    for k, (d, got) in enumerate(zip(ZONE_PROBES, mine)):
        yr = y + 112 + k * 18
        body += _text(10, yr, w["row"].format(d=num(d, lang)), 11, "ink-2")
        body += _text(70, yr, _row_value(got), 11, "pred", weight="1")
        if not same_value(got, zone(d)):
            body += _text(326, yr, w["hall"].format(zone=names[zone(d)]), 11, "loss", "end", weight="1")
    got = mine[ZONE_PROBES.index(1.5)]
    if isinstance(got, str) or got is None:
        text_ = w["same"] if same_value(got, zone(1.5)) else w["other"].format(mine=show_value(got))
    else:
        text_ = w["odd"].format(got=show_value(got))
    height = y + 112 + len(ZONE_PROBES) * 18
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, height, w["head"], body) + _note(text_), alt=w["head"])


# the room of the pictures of facing and approach, seen from above: x from -0.6 to 4.4 m, y from -0.6 to 3.3 m

ROOM = (-0.6, 4.4, -0.6, 3.3)
PER_M = 62


def _px(x: float, y: float) -> tuple:
    return 10 + PER_M * (x - ROOM[0]), 6 + PER_M * (ROOM[3] - y)


def _inside(x: float, y: float) -> bool:
    return ROOM[0] <= x <= ROOM[1] and ROOM[2] <= y <= ROOM[3]


def _room(lang: str) -> str:
    body = ""
    for gx in range(0, 5):
        a, b = _px(gx, ROOM[2]), _px(gx, ROOM[3])
        body += _line(a[0], a[1], b[0], b[1], "line")
        body += _text(a[0], a[1] + 14, num(gx, lang), 11, "ink-3", "middle")
    for gy in range(0, 4):
        a, b = _px(ROOM[0], gy), _px(ROOM[1], gy)
        body += _line(a[0], a[1], b[0], b[1], "line")
        body += _text(a[0] + 3, a[1] - 3, num(gy, lang), 11, "ink-3")
    return body


def _people(w: dict) -> str:
    rx, ry = _px(*ROBOT)
    px_, py_ = _px(*PERSON)
    body = _dot(rx, ry, 5.5, "ink-2")
    body += _text(rx - 10, ry + 4, w["robot"], 11, "ink-2", "end")
    body += _dot(px_, py_, 5.5, "ink")
    body += _text(px_ + 10, py_ - 6, w["person"], 11, "ink-2")
    return body


def facing_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["facing"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(ROBOT, PERSON))
    if _failed(mine):
        return _empty(w)
    if not _number(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    rx, ry = _px(*ROBOT)
    px_, py_ = _px(*PERSON)
    body = _room(lang)
    body += _line(rx, ry, px_, py_, "ink-3", dashed=True, width=1.4)
    body += _people(w)
    body += _arrow(rx, ry, float(mine), 1.2 * PER_M, "pred", width=2.4)
    text_ = w["same"] if same_value(mine, facing(ROBOT, PERSON)) else w["other"].format(mine=show_value(mine))
    height = _px(0, ROOM[2])[1] + 20
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, height, w["head"], body) + _note(text_), alt=w["head"])


def approach_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["approach"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(ROBOT, PERSON, STOP))
    if _failed(mine):
        return _empty(w)
    if not (isinstance(mine, (list, tuple)) and len(mine) == 3 and all(_number(v) for v in mine)):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = approach(ROBOT, PERSON, STOP)
    rx, ry = _px(*ROBOT)
    px_, py_ = _px(*PERSON)
    body = _room(lang)
    body += f'<circle cx="{px_:.1f}" cy="{py_:.1f}" r="{STOP * PER_M:.1f}" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1;stroke-dasharray:4 3"/>'
    body += _line(px_, py_, px_, py_ + STOP * PER_M, "ink-3")
    body += _text(px_ + 5, py_ + STOP * PER_M / 2 + 12, w["gap"], 11, "ink-3")
    body += _people(w)
    wx, wy = _px(want[0], want[1])
    body += _dot(wx, wy, 8, "", "ink-3")
    x, y, heading = (float(v) for v in mine)
    if _inside(x, y):
        mx, my = _px(x, y)
        body += _line(rx, ry, mx, my, "pred", width=2)
        body += _dot(mx, my, 4, "pred")
        body += _arrow(mx, my, heading, 0.6 * PER_M, "pred", width=2.4)
    else:
        body += _text(326, 20, w["outside"], 11, "loss", "end", weight="1")
    if same_value(mine, want):
        text_ = w["same"]
    else:
        gap = float(np.hypot(PERSON[0] - x, PERSON[1] - y))
        text_ = w["other"].format(mine=show_value(mine), gap=num(gap, lang) if gap < 1e6 else "?")
    height = _px(0, ROOM[2])[1] + 20
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, height, w["head"], body) + _note(text_), alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["zone", "facing", "approach", "design"]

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
        return v.name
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
    """A value the way code writes it, as code: `"social"`, `(2.04, 1.28, 0.6435)`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _str_compared(e) -> bool:
    """A distance compared with the name of a zone."""
    return isinstance(e, TypeError) and "'str'" in str(e)


def _go_itself(e) -> bool:
    """`go = gap - go`: go used on its own line before it has a value."""
    return isinstance(e, (UnboundLocalError, NameError)) and "go" in str(e)


# exercise 1: zone, the zone of Hall that a distance falls in

ZONE_CASES = [(1.5,), (0.3,), (0.46,), (1.2,), (3.7,), (10.0,), (0.8,)]
_Z_START = ("def zone(distance):\n"
            "    # distance: meters from the person; ZONES: (name, edge) of each zone, such as (\"personal\", 1.2)\n"
            "    for name, edge in ZONES:\n"
            "        if distance < ...:\n"
            "            return ...\n"
            "    return \"public\"\n")


def _z(edge: str = "edge", back: str = "name", how: str = "<") -> str:
    return _Z_START.replace("        if distance < ...:\n", f"        if distance {how} {edge}:\n", 1).replace(
        "            return ...\n", f"            return {back}\n", 1)


_Z = _z()
_Z_GREATER = _z(how=">")
_Z_EDGE = _z(back="edge")
_Z_DISTANCE = _z(back="distance")
_Z_NAME = _z(edge="name")


# exercise 2: facing, the heading at which the robot faces the person

FACING_CASES = [((1.0, 0.5), (3.0, 2.0)), ((0.0, 0.0), (0.0, 2.0)), ((0.0, 0.0), (-1.0, 0.0)), ((2.0, 2.0), (2.0, 0.5)),
                ((0.0, 0.0), (1.0, -1.0)), ((-1.0, 3.0), (-4.0, -1.0)), ((0.5, 1.5), (4.0, 1.5))]
_FA_START = ("import numpy as np\n\n\n"
             "def facing(robot, person):\n"
             "    # robot and person: (x, y) in meters, such as (1.0, 0.5)\n"
             "    dx = person[0] - robot[0]\n"
             "    dy = person[1] - ...\n"
             "    return np.arctan2(..., dx)\n")


def _fa(dy: str = "robot[1]", first: str = "dy") -> str:
    return _FA_START.replace("    dy = person[1] - ...\n", f"    dy = person[1] - {dy}\n", 1).replace(
        "    return np.arctan2(..., dx)\n", f"    return np.arctan2({first}, dx)\n", 1)


_FA = _fa()
_FA_ROBOT_X = _fa(dy="robot[0]")
_FA_ZERO = _fa(dy="person[1]")
_FA_DX = _fa(first="dx")


# exercise 3: approach, where the robot stops at a polite distance, facing the person

APPROACH_CASES = [((1.0, 0.5), (3.0, 2.0), 1.2), ((0.0, 0.0), (5.0, 0.0), 1.2), ((0.0, 0.0), (0.0, 3.0), 0.5),
                  ((0.0, 0.0), (0.6, 0.8), 1.2), ((2.0, 1.0), (-1.0, -3.0), 2.0), ((0.0, 0.0), (4.0, 3.0), 5.0),
                  ((1.0, 1.0), (1.0, 4.0), 0.46)]
_AP_START = ("import numpy as np\n\n\n"
             "def approach(robot, person, stop):\n"
             "    # robot and person: (x, y) in meters; stop: the distance to keep, in meters\n"
             "    dx = person[0] - robot[0]\n"
             "    dy = person[1] - robot[1]\n"
             "    gap = np.linalg.norm([dx, dy])\n"
             "    go = ... - ...\n"
             "    return robot[0] + go * dx / gap, robot[1] + go * dy / gap, np.arctan2(dy, dx)\n")


def _ap(first: str = "gap", second: str = "stop") -> str:
    return _AP_START.replace("    go = ... - ...\n", f"    go = {first} - {second}\n", 1)


_AP = _ap()
_AP_STILL = _ap(second="gap")
_AP_BACK = _ap(first="stop", second="gap")
_AP_ITSELF = _ap(second="go")
_AP_DX = _ap(first="dx")


EXERCISES = {
    "zone": FunctionBox(
        name="zone",
        picture=zone_picture,
        function="zone",
        names={"ZONES": ZONES},
        start=_Z_START,
        solution=_Z,
        show=show_value,
        compare=same_value,
        visible=ZONE_CASES[:1],
        hidden=ZONE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("name-compared", error=_str_compared,
                    en="With `{call}`, your function stops: `distance < name` compares a distance with the name of a zone, such as `\"intimate\"`. Which name holds the edge of the zone?",
                    nl="Met `{call}` stopt je functie: `distance < name` vergelijkt een afstand met de naam van een zone, zoals `\"intimate\"`. Welke naam bevat de grens van de zone?"),
            Mistake("greater", wrong=_Z_GREATER,
                    en="`{call}` gives {got}, and it should give {want}: with `distance > edge`, the first zone whose edge is under the distance wins, and 1.5 m is more than 0.46 m, so every distance past 0.46 m comes out intimate. Is a distance in a zone when it is under the edge, or over it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `distance > edge` wint de eerste zone met een grens onder de afstand, en 1,5 m is meer dan 0,46 m, en zo komt elke afstand boven 0,46 m in de intieme zone. Ligt een afstand in een zone als de afstand onder de grens blijft, of erboven?"),
            Mistake("edge", wrong=_Z_EDGE,
                    en="`{call}` gives {got}, and it should give {want}: your function gives back the edge of the zone, a number, and the check asks for its name. Which of the two, `name` or `edge`, says which zone it is?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de grens van de zone terug, een getal, en de check vraagt de naam. Wat zegt welke zone het is: `name` of `edge`?"),
            Mistake("distance", wrong=_Z_DISTANCE,
                    en="`{call}` gives {got}, and it should give {want}: your function gives back the distance it got, and the check asks for the name of its zone. Which name holds the name of the zone?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de afstand uit de aanroep terug, en de check vraagt de naam van de zone. Welke naam bevat de naam van de zone?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what the distance has to be under, and what the function gives back.",
                      "nl": "Vervang de twee keer `...`: waar de afstand onder moet blijven, en wat de functie teruggeeft."},
            "arguments": {"en": "The check calls `{call}`, with one distance, and the `def` line of your function has another number of names between its parentheses. Can you keep `(distance)`?",
                          "nl": "De check roept `{call}` aan, met één afstand, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(distance)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function give the `name` of the first zone whose `edge` is bigger than the distance?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je functie de `name` van de eerste zone met een `edge` boven de afstand?"},
            "almost": {"en": "Right for 1.5 m. But `{call}` gives {got}, and it should give {want}. Does a distance exactly at an edge go to the next zone, with `<`, and does your function use the `distance` it gets?",
                       "nl": "Goed voor 1,5 m. Maar `{call}` geeft {got}, en het moet {want} zijn. Valt een afstand precies op een grens in de volgende zone, met `<`, en gebruikt je functie de `distance` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give the name of a zone. Does it still end with `return \"public\"`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet de naam van een zone zijn. Eindigt je functie nog met `return \"public\"`?"},
            "correct": {"en": "Right: 1.5 m is in the social zone, from 1.2 to 3.7 m, the distance of people who do not know each other well. The check also tried a distance in each zone, and the edges at 0.46, 1.2 and 3.7 m, which each belong to the next zone.",
                        "nl": "Goed: 1,5 m ligt in de sociale zone, van 1,2 tot 3,7 m, de afstand tussen mensen zonder een goede band. De check probeerde ook een afstand in elke zone, en de grenzen op 0,46 m, 1,2 m en 3,7 m: elke grens hoort bij de volgende zone."},
        },
    ),
    "facing": FunctionBox(
        name="facing",
        picture=facing_picture,
        function="facing",
        names={},
        start=_FA_START,
        solution=_FA,
        show=show_value,
        compare=same_value,
        visible=FACING_CASES[:1],
        hidden=FACING_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("robot-x", wrong=_FA_ROBOT_X,
                    en="`{call}` gives {got}, and it should give {want}: `person[1] - robot[0]` takes the x of the robot from the y of the person. Which number of `robot` is its y?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `person[1] - robot[0]` trekt de x van de robot af van de y van de persoon. Welk getal van `robot` is de y?"),
            Mistake("dy-zero", wrong=_FA_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: `person[1] - person[1]` is always 0, so the robot looks straight to the right, wherever the person stands. What does `dy` take from the y of the person?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `person[1] - person[1]` is altijd 0, en zo kijkt de robot altijd recht naar rechts, waar de persoon ook staat. Wat trekt `dy` af van de y van de persoon?"),
            Mistake("dx-twice", wrong=_FA_DX,
                    en="`{call}` gives {got}, and it should give {want}: `np.arctan2(dx, dx)` gets the same difference twice, so the robot looks at 45 or −135 degrees, wherever the person stands. Which difference says how far up the person is?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `np.arctan2(dx, dx)` krijgt twee keer hetzelfde verschil, en zo kijkt de robot naar 45 of −135 graden, waar de persoon ook staat. Welk verschil zegt hoe ver de persoon omhoog staat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what `dy` takes from `person[1]`, and which difference goes first in `np.arctan2`.",
                      "nl": "Vervang de twee keer `...`: wat `dy` van `person[1]` aftrekt, en welk verschil eerst komt in `np.arctan2`."},
            "arguments": {"en": "The check calls `{call}`, with the place of the robot and the place of the person, and the `def` line of your function has another number of names between its parentheses. Can you keep `(robot, person)`?",
                          "nl": "De check roept `{call}` aan, met de plek van de robot en de plek van de persoon, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(robot, person)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `dy` how far the person is above the robot, and does `np.arctan2` get `dy` first and `dx` second?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `dy` hoe ver de persoon boven de robot staat, en krijgt `np.arctan2` eerst `dy` en dan `dx`?"},
            "almost": {"en": "Right for the person of the picture. But `{call}` gives {got}, and it should give {want}. Does your function use the `robot` and `person` it gets?",
                       "nl": "Goed voor de persoon in het plaatje. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `robot` en `person` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a heading. Does it still end with `return np.arctan2(dy, dx)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een koers zijn. Eindigt je functie nog met `return np.arctan2(dy, dx)`?"},
            "correct": {"en": "Right: the person is 2 m to the right and 1.5 m up, a heading of 0.6435 radians, 36.9 degrees. The check also tried people straight up, to the left, straight down, to the right, to the lower right and to the lower left of the robot, where the heading is negative or close to π.",
                        "nl": "Goed: de persoon staat 2 m naar rechts en 1,5 m omhoog, een koers van 0,6435 radialen, 36,9 graden. De check probeerde ook mensen recht boven, links, recht onder, rechts, rechtsonder en linksonder de robot, met een negatieve koers of een koers dicht bij π."},
        },
    ),
    "approach": FunctionBox(
        name="approach",
        picture=approach_picture,
        function="approach",
        names={},
        start=_AP_START,
        solution=_AP,
        show=show_value,
        compare=same_value,
        visible=APPROACH_CASES[:1],
        hidden=APPROACH_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("go-itself", error=_go_itself,
                    en="With `{call}`, your function stops: `go = gap - go` uses `go` on the line that gives `go` its value, and `go` has no value yet. Which name holds the distance to keep?",
                    nl="Met `{call}` stopt je functie: `go = gap - go` gebruikt `go` al op de eigen regel van `go`, en `go` heeft nog geen waarde. Welke naam bevat de afstand om te houden?"),
            Mistake("still", wrong=_AP_STILL,
                    en="`{call}` gives {got}, and it should give {want}: `gap - gap` is always 0, so the robot stays where it is and only turns. Which distance comes off `gap`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `gap - gap` is altijd 0, en zo blijft de robot staan en draait alleen. Welke afstand gaat er van `gap` af?"),
            Mistake("backward", wrong=_AP_BACK,
                    en="`{call}` gives {got}, and it should give {want}: `stop - gap` is negative when the person is farther away than `stop`, so the robot drives away from the person. Which of the two is bigger when the robot starts far away?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `stop - gap` is negatief als de persoon verder weg staat dan `stop`, en zo rijdt de robot van de persoon weg. Welke van de twee is groter als de robot ver weg begint?"),
            Mistake("dx-only", wrong=_AP_DX,
                    en="`{call}` gives {got}, and it should give {want}: `dx` is only how far the person is to the right, and the robot drives along the straight line to the person. Which name holds the whole distance to the person?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `dx` is alleen hoe ver de persoon naar rechts staat, en de robot rijdt over de rechte lijn naar de persoon. Welke naam bevat de hele afstand tot de persoon?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how far the robot drives, from the distance to the person and the distance to keep.",
                      "nl": "Vervang de twee keer `...`: hoe ver de robot rijdt, uit de afstand tot de persoon en de afstand om te houden."},
            "arguments": {"en": "The check calls `{call}`, with the place of the robot, the place of the person and the distance to keep, and the `def` line of your function has another number of names between its parentheses. Can you keep `(robot, person, stop)`?",
                          "nl": "De check roept `{call}` aan, met de plek van de robot, de plek van de persoon en de afstand om te houden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(robot, person, stop)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the robot drive the distance to the person minus the distance to keep: `gap` minus `stop`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Rijdt de robot de afstand tot de persoon min de afstand om te houden: `gap` min `stop`?"},
            "almost": {"en": "Right for the robot of the picture. But `{call}` gives {got}, and it should give {want}. Does your function use the `stop` it gets, and does a robot that is closer than `stop` back away?",
                       "nl": "Goed voor de robot in het plaatje. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `stop` uit de aanroep, en rijdt een robot dichterbij dan `stop` achteruit?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a pose. Does it still end with the `return` line of the course?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een pose zijn. Eindigt je functie nog met de `return`-regel van de course?"},
            "correct": {"en": "Right: the person is 2.5 m away, so the robot drives 1.3 m and stops at (2.04, 1.28), 1.2 m from the person, facing the person at 0.6435 radians. The check also tried other people and distances, a robot that is exactly at the distance to keep and stays, and a robot that is closer than the distance to keep and backs away.",
                        "nl": "Goed: de persoon staat 2,5 m verderop, en de robot rijdt 1,3 m en stopt op (2,04; 1,28), op 1,2 m van de persoon, met een koers van 0,6435 radialen naar de persoon. De check probeerde ook andere mensen en afstanden, een robot op precies de goede afstand (de robot blijft staan) en een robot dichterbij dan de afstand om te houden (de robot rijdt achteruit)."},
        },
    ),
}


CASES = [
    ("zone", _Z_START, "empty", None),
    ("zone", _Z, "correct", None),
    ("zone", _Z_NAME, "error", "name-compared"),
    ("zone", _Z_GREATER, "wrong", "greater"),
    ("zone", _Z_EDGE, "wrong", "edge"),
    ("zone", _Z_DISTANCE, "wrong", "distance"),
    ("zone", _z(back="..."), "wrong", "dots-left"),
    ("zone", _z(how="<="), "almost", None),
    ("zone", "def zone(distance):\n"
             "    if distance < 0.46:\n"
             "        return \"intimate\"\n"
             "    if distance < 1.2:\n"
             "        return \"personal\"\n"
             "    if distance < 3.7:\n"
             "        return \"social\"\n"
             "    return \"public\"\n", "correct", None),
    ("zone", "def zone(distance):\n    return \"social\"\n", "almost", None),
    ("facing", _FA_START, "empty", None),
    ("facing", _FA, "correct", None),
    ("facing", _FA_ROBOT_X, "wrong", "robot-x"),
    ("facing", _FA_ZERO, "wrong", "dy-zero"),
    ("facing", _FA_DX, "wrong", "dx-twice"),
    ("facing", _fa(first="..."), "wrong", "dots-left"),
    ("facing", "import math\n\n\ndef facing(robot, person):\n"
               "    return math.atan2(person[1] - robot[1], person[0] - robot[0])\n", "correct", None),
    ("facing", "def facing(robot, person):\n    return 0.6435011087932844\n", "almost", None),
    ("approach", _AP_START, "empty", None),
    ("approach", _AP, "correct", None),
    ("approach", _AP_ITSELF, "error", "go-itself"),
    ("approach", _AP_STILL, "wrong", "still"),
    ("approach", _AP_BACK, "wrong", "backward"),
    ("approach", _AP_DX, "wrong", "dx-only"),
    ("approach", _ap(second="..."), "wrong", "dots-left"),
    ("approach", "import numpy as np\n\n\ndef approach(robot, person, stop):\n"
                 "    d = np.array(person) - np.array(robot)\n"
                 "    gap = np.linalg.norm(d)\n"
                 "    x, y = np.array(robot) + (gap - stop) * d / gap\n"
                 "    return x, y, np.arctan2(d[1], d[0])\n", "correct", None),
    ("approach", "import numpy as np\n\n\ndef approach(robot, person, stop):\n"
                 "    return 2.04, 1.28, np.arctan2(1.5, 2.0)\n", "almost", None),
]
