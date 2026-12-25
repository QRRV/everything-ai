# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-driving-levels: who is driving? The levels of driving automation of SAE J3016. How many of
steering and speed a driver support feature does at the same time (support_level), the level of a feature from who
watches the road, who takes over and where it works (sae_level), and whether a feature may drive at this moment, inside
its operational design domain (inside_odd). The figures of the idea, the slider over the level, and the pictures of
the learner's work."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class NamedDict(dict):
    """A dict that the check's messages write by its name, such as ROBOTAXI. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return {copy.deepcopy(k, memo): copy.deepcopy(v, memo) for k, v in self.items()}


# --- the features of the lesson ----------------------------------------------------------------------------------------
# Each feature says, with True or False, whether the system steers for a stretch ("steers"), keeps or changes the speed
# for a stretch ("speed"), watches the road itself ("watches"), takes over itself when something goes wrong
# ("fallback"), and works on every road a person could drive ("everywhere"). The examples follow the graphic of SAE
# J3016 (2021): emergency braking and warnings are level 0, adaptive cruise control or lane centering level 1, both at
# the same time level 2, a traffic jam chauffeur level 3, a driverless taxi in a set area level 4.

KEYS = ("steers", "speed", "watches", "fallback", "everywhere")


def _feature(name: str, *on: str) -> NamedDict:
    return NamedDict({k: k in on for k in KEYS}, name)


EMERGENCY_BRAKING = _feature("EMERGENCY_BRAKING")
LANE_WARNING = _feature("LANE_WARNING")
ADAPTIVE_CRUISE = _feature("ADAPTIVE_CRUISE", "speed")
LANE_CENTERING = _feature("LANE_CENTERING", "steers")
HIGHWAY_ASSIST = _feature("HIGHWAY_ASSIST", "steers", "speed")
JAM_CHAUFFEUR = _feature("JAM_CHAUFFEUR", "steers", "speed", "watches")
ROBOTAXI = _feature("ROBOTAXI", "steers", "speed", "watches", "fallback")
DELIVERY_ROBOT = _feature("DELIVERY_ROBOT", "steers", "speed", "watches", "fallback")
DRIVERLESS_TRUCK = _feature("DRIVERLESS_TRUCK", "steers", "speed", "watches", "fallback")
EVERYWHERE_CAR = _feature("EVERYWHERE_CAR", "steers", "speed", "watches", "fallback", "everywhere")
SUPPORT = [EMERGENCY_BRAKING, LANE_WARNING, ADAPTIVE_CRUISE, LANE_CENTERING, HIGHWAY_ASSIST]
LADDER = [ADAPTIVE_CRUISE, HIGHWAY_ASSIST, JAM_CHAUFFEUR, ROBOTAXI, DELIVERY_ROBOT, DRIVERLESS_TRUCK, EVERYWHERE_CAR]
FEATURES = {f.name: f for f in SUPPORT + LADDER}

# The operational design domains of the lesson: the kind of road, the top speed in km/h, and how far one must be able
# to see, in m (fog makes it less). Made up, in the spirit of the traffic jam chauffeurs sold since 2021.
JAM_ODD = NamedDict({"road": "highway", "max_speed": 60, "min_sight": 150}, "JAM_ODD")
TAXI_ODD = NamedDict({"road": "city", "max_speed": 50, "min_sight": 100}, "TAXI_ODD")
TRUCK_ODD = NamedDict({"road": "highway", "max_speed": 100, "min_sight": 200}, "TRUCK_ODD")
SIDEWALK_ODD = NamedDict({"road": "sidewalk", "max_speed": 6, "min_sight": 30}, "SIDEWALK_ODD")
ODDS = {d.name: d for d in (JAM_ODD, TAXI_ODD, TRUCK_ODD, SIDEWALK_ODD)}

# A trip of 10 minutes, one moment per minute: road, speed in km/h, sight in m.
TRIP = [("city", 40, 500), ("highway", 90, 500), ("highway", 55, 500), ("highway", 30, 500), ("highway", 20, 300),
        ("highway", 25, 120), ("highway", 35, 400), ("highway", 60, 400), ("highway", 75, 400), ("city", 45, 400)]
TAKEOVER = 10            # s: how long a level 3 feature keeps driving after it asks the person to take over
SPEEDS = [30, 60, 130]   # km/h: the speeds of the worked example


def support_level(feature):
    """The level of a driver support feature: how many of steering and speed it does at the same time, 0, 1 or 2."""
    level = 0
    if feature["steers"]:
        level = level + 1
    if feature["speed"]:
        level = level + 1
    return level


def sae_level(feature):
    """The SAE level of a feature: 5 or 4 when it takes over itself, everywhere or in a set area; 3 when it watches
    the road but the person takes over; else the level of a driver support feature."""
    if feature["fallback"]:
        if feature["everywhere"]:
            return 5
        return 4
    if feature["watches"]:
        return 3
    return support_level(feature)


def inside_odd(odd, now):
    """Whether a feature may drive at this moment: the right kind of road, not too fast, and far enough to see."""
    if now["road"] != odd["road"]:
        return False
    if now["speed"] > odd["max_speed"]:
        return False
    if now["sight"] < odd["min_sight"]:
        return False
    return True


def moment(road: str, speed: float, sight: float) -> dict:
    return {"road": road, "speed": speed, "sight": sight}


# --- the slider: the level ---------------------------------------------------------------------------------------------

STOPS = (0, 1, 2, 3, 4, 5)
START_LEVEL = 0


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    return {"support": {f.name: support_level(f) for f in SUPPORT},
            "ladder": {f.name: sae_level(f) for f in LADDER},
            "takeover": {v: round(v / 3.6 * TAKEOVER) for v in SPEEDS},
            "trip_inside": sum(inside_odd(JAM_ODD, moment(*m)) for m in TRIP),
            "trip_minutes": [k + 1 for k, m in enumerate(TRIP) if inside_odd(JAM_ODD, moment(*m))],
            "visible_odd": inside_odd(JAM_ODD, moment("highway", 80, 400))}


def example_lines() -> list:
    """What the worked example prints: a speed in km/h and the meters a car drives in 10 seconds at that speed."""
    out = []
    for kmh in SPEEDS:
        ms = kmh / 3.6
        out.append(f"{kmh} {round(ms * 10)}")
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
    "en": {"levels_alt": "The levels as three questions from the top. Does the system itself take over when something goes wrong? Yes: level 5 when it works everywhere, level 4 in a set area. No: does the system watch the road? Yes: level 3. No: how many of steering and speed does it do at the same time? None, one or both: level 0, 1 or 2.",
           "questions": [["Does the system itself take over", "when something goes wrong?"],
                         ["Does the system watch the road?"],
                         ["How many of steering and speed", "does it do at the same time?"]],
           "yes": "yes", "no": "no", "level": "level",
           "first": ["everywhere", "set area"], "counts": ["none", "one", "both"],
           "levels_key": "Read from the top: the first yes gives the level. After SAE J3016.",
           "odd_alt": "The operational design domain of the traffic jam chauffeur of the lesson: only on the highway, from 0 to 60 km/h, and only when you can see at least 150 m.",
           "rows": ["road", "speed", "sight"], "roads": ["highway", "city", "sidewalk"],
           "kmh": "km/h", "m": "m",
           "odd_key": "The traffic jam chauffeur of the lesson: filled is inside its operational design domain, dashed outside it. Made up, in the spirit of the systems sold since 2021."},
    "nl": {"levels_alt": "De niveaus als drie vragen van boven naar beneden. Neemt het systeem zelf over als er iets misgaat? Ja: niveau 5 als het overal werkt, niveau 4 in een vast gebied. Nee: let het systeem zelf op de weg? Ja: niveau 3. Nee: hoeveel van sturen en snelheid doet het tegelijk? Geen, één of beide: niveau 0, 1 of 2.",
           "questions": [["Neemt het systeem zelf over", "als er iets misgaat?"],
                         ["Let het systeem zelf op de weg?"],
                         ["Hoeveel van sturen en snelheid", "doet het tegelijk?"]],
           "yes": "ja", "no": "nee", "level": "niveau",
           "first": ["overal", "vast gebied"], "counts": ["geen", "één", "beide"],
           "levels_key": "Lees van boven: het eerste ja geeft het niveau. Naar SAE J3016.",
           "odd_alt": "Het operational design domain van de filepiloot van de les: alleen op de snelweg, van 0 tot 60 km/u, en alleen bij een zicht van minstens 150 m.",
           "rows": ["weg", "snelheid", "zicht"], "roads": ["snelweg", "stad", "stoep"],
           "kmh": "km/u", "m": "m",
           "odd_key": "De filepiloot van de les: gevuld valt binnen het operational design domain, gestreept erbuiten. Verzonnen, naar het voorbeeld van echte filepiloten op de markt sinds 2021."},
}


def _badge(x, y, n, caption: str = "") -> str:
    """A level as a number in a circle, with a word under it."""
    body = _dot(x, y, 11, "", "ink-2").replace(";stroke-dasharray:3 2", "")
    body += _text(x, y + 4, str(n), 12, "ink", "middle", weight="1")
    if caption:
        body += _text(x, y + 26, caption, 11, "ink-3", "middle")
    return body


def levels_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    tops = [8, 84, 134]
    body = ""
    for k, (top, lines) in enumerate(zip(tops, w["questions"])):
        for j, line in enumerate(lines):
            body += _text(10, top + 14 + j * 15, line, 11, "ink", weight="" if j else "")
        if k < 2:
            nxt = tops[k + 1]
            arrow_top = top + 14 + 15 * (len(lines) - 1) + 8
            body += _arrow(20, arrow_top, -math.pi / 2, nxt - arrow_top - 2, "ink-3", width=1.2)
            body += _text(28, (arrow_top + nxt) / 2 + 4, w["no"], 11, "ink-3")
    # the answers on the right
    body += _text(196, tops[0] + 18, w["yes"] + ":", 11, "ink-3")
    body += _badge(236, tops[0] + 14, 5, w["first"][0]) + _badge(294, tops[0] + 14, 4, w["first"][1])
    body += _text(196, tops[1] + 18, w["yes"] + ":", 11, "ink-3")
    body += _badge(236, tops[1] + 14, 3)
    for n in range(3):
        body += _badge(220 + 40 * n, tops[2] + 18, n, w["counts"][n])
    return _svg(330, tops[2] + 54, w["levels_alt"], body) + _note(w["levels_key"])


def _scale(x0, y, per, top, step, low, high, unit: str, lang: str) -> str:
    """A scale from 0 to `top`, filled from `low` to `high` (inside), dashed elsewhere (outside)."""
    body = _box(x0, y, x0 + per * top, y + 14, "", "ink-3", dashed=True)
    body += _box(x0 + per * low, y, x0 + per * min(high, top), y + 14, "ink-3", "ink-2")
    v = 0
    while v <= top + 1e-9:
        x = x0 + per * v
        body += _line(x, y + 14, x, y + 18)
        body += _text(x, y + 29, num(v, lang), 11, "ink-3", "middle")
        v += step
    return body + _text(x0 + per * top + 4, y + 11, unit, 11, "ink-3")


def odd_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0 = 70
    body = ""
    for k, label in enumerate(w["rows"]):
        body += _text(10, 22 + k * 44, label, 11, "ink-2")
    for k, road in enumerate(w["roads"]):
        a = x0 + k * 76
        if k == 0:
            body += _box(a, 10, a + 68, 28, "ink-3", "ink-2")
            body += _text(a + 34, 23, road, 11, "page", "middle", weight="1")
        else:
            body += _box(a, 10, a + 68, 28, "", "ink-3", dashed=True)
            body += _text(a + 34, 23, road, 11, "ink-3", "middle")
    body += _scale(x0, 54, 1.6, 130, 30, 0, JAM_ODD["max_speed"], w["kmh"], lang)
    body += _scale(x0, 98, 0.44, 500, 100, JAM_ODD["min_sight"], 500, w["m"], lang)
    return _svg(330, 136, w["odd_alt"], body) + _note(w["odd_key"])


# --- the slider: the level ---------------------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"names": ["no driving automation", "driver assistance", "partial driving automation",
                     "conditional driving automation", "high driving automation", "full driving automation"],
           "title": "Level {n}: {name}", "you": "you", "system": "the system",
           "jobs": ["steering and speed", "watching the road", "taking over", "where it works"],
           "one": "one each", "nowhere": "no feature", "area": "set area", "everywhere": "everywhere",
           "ask": "when asked",
           "alt": "Level {n}, {name}: who does each of four jobs.",
           "key": "A filled dot: who does the job.",
           "said": ["**Level 0**: you drive. Warnings and emergency braking help for a moment, and take over nothing for a stretch.",
                    "**Level 1**: the system steers or keeps the speed, and you do the rest and watch the road.",
                    "**Level 2**: the system steers and keeps the speed, and you still drive: you watch the road all the time and step in at once.",
                    "**Level 3**: in its set area, the system drives and watches the road. You may look away, and you take over when it asks.",
                    "**Level 4**: in its set area, the system drives and takes over itself. Nobody needs to drive there.",
                    "**Level 5**: the system drives everywhere a person could drive. No car can do this yet."]},
    "nl": {"names": ["geen automatisering", "rijhulp", "gedeeltelijke automatisering",
                     "voorwaardelijke automatisering", "hoge automatisering", "volledige automatisering"],
           "title": "Niveau {n}: {name}", "you": "jij", "system": "het systeem",
           "jobs": ["sturen en snelheid", "op de weg letten", "overnemen", "waar het werkt"],
           "one": "elk één", "nowhere": "geen systeem", "area": "vast gebied", "everywhere": "overal",
           "ask": "op verzoek",
           "alt": "Niveau {n}, {name}: wie elk van vier taken doet.",
           "key": "Een gevulde stip: wie de taak doet.",
           "said": ["**Niveau 0**: jij rijdt. Waarschuwingen en noodremmen helpen even, en nemen nooit langere tijd iets over.",
                    "**Niveau 1**: het systeem stuurt of houdt de snelheid, en jij doet de rest en let op de weg.",
                    "**Niveau 2**: het systeem stuurt en houdt de snelheid, en jij rijdt nog steeds: jij let de hele tijd op de weg en grijpt meteen in.",
                    "**Niveau 3**: in het vaste gebied rijdt het systeem en let het op de weg. Jij mag wegkijken, en jij neemt over als het systeem erom vraagt.",
                    "**Niveau 4**: in het vaste gebied rijdt het systeem en neemt het zelf over. Daar hoeft niemand te rijden.",
                    "**Niveau 5**: het systeem rijdt overal waar een mens kan rijden. Geen auto kan dat nu."]},
}


def _level(v) -> int:
    """The nearest stop of the slider; text, NaN and the like go to the stop the slider starts at."""
    try:
        v = float(v)
    except (TypeError, ValueError, OverflowError):
        v = START_LEVEL
    if not math.isfinite(v):
        v = START_LEVEL
    return min(STOPS, key=lambda s: abs(s - v))


def level_said(v, lang: str) -> str:
    return EXPLORE_TEXT[_lang(lang)]["said"][_level(v)]


def who(n: int) -> list:
    """Who does each job at level n: "you", "system", "both" (one each) or, for where it works, a place."""
    drive = "you" if n == 0 else "both" if n == 1 else "system"
    watch = "you" if n <= 2 else "system"
    take = "you" if n <= 3 else "system"
    where = "nowhere" if n == 0 else "everywhere" if n == 5 else "area"
    return [drive, watch, take, where]


def level_frame(v, lang: str) -> tuple:
    n = _level(v)
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    cols = {"you": 190, "system": 272}
    body = _text(10, 16, t["title"].format(n=n, name=t["names"][n]), 12, "ink", weight="1")
    for key, x in cols.items():
        body += _text(x, 42, t[key], 11, "ink-3", "middle")
    for k, (job, done) in enumerate(zip(t["jobs"], who(n))):
        y = 64 + k * 26
        body += _text(10, y + 4, job, 11, "ink-2")
        if k < 3:
            for key, x in cols.items():
                on = done == key or done == "both"
                body += _dot(x, y, 6, "ink" if on else "", "" if on else "ink-3").replace(";stroke-dasharray:3 2", "")
            if done == "both":
                body += _text((cols["you"] + cols["system"]) / 2, y + 4, t["one"], 11, "ink-3", "middle")
            if k == 2 and n == 3:
                body += _text(cols["you"] - 12, y + 4, t["ask"], 11, "ink-3", "end")
        else:
            body += _text(cols["system"], y + 4, t[done], 11, "ink" if n else "ink-3", "middle", weight="1" if n else "")
    alt = t["alt"].format(n=n, name=t["names"][n])
    return _svg(330, 64 + 3 * 26 + 14, alt, body) + _note(t["key"]), level_said(n, lang)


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





FEATURE_NAMES = {
    "en": {"EMERGENCY_BRAKING": "emergency braking", "LANE_WARNING": "lane departure warning",
           "ADAPTIVE_CRUISE": "adaptive cruise control", "LANE_CENTERING": "lane centering",
           "HIGHWAY_ASSIST": "both at once", "JAM_CHAUFFEUR": "traffic jam chauffeur",
           "ROBOTAXI": "robotaxi in a city area", "DELIVERY_ROBOT": "delivery robot",
           "DRIVERLESS_TRUCK": "driverless truck", "EVERYWHERE_CAR": "car for every road"},
    "nl": {"EMERGENCY_BRAKING": "automatisch noodremmen", "LANE_WARNING": "rijstrookwaarschuwing",
           "ADAPTIVE_CRUISE": "adaptieve cruisecontrol", "LANE_CENTERING": "rijstrookcentrering",
           "HIGHWAY_ASSIST": "beide tegelijk", "JAM_CHAUFFEUR": "filepiloot",
           "ROBOTAXI": "robotaxi in een stadsgebied", "DELIVERY_ROBOT": "bezorgrobot",
           "DRIVERLESS_TRUCK": "zelfrijdende vrachtwagen", "EVERYWHERE_CAR": "auto voor elke weg"},
}

PICTURE_TEXT = {
    "en": {
        "support_level": {
            "title": "Your levels of driver support",
            "head": "The level your `support_level` gives for five features of a car (blue), and the right one (dashed circle).",
            "none": "Your function gives no number yet: your levels show here when it does.",
            "odd": "Your `support_level` gives {got} for `HIGHWAY_ASSIST`, and a level is a whole number, such as `1`.",
            "same": "Your `support_level` gives `2` for `HIGHWAY_ASSIST`: it steers and keeps the speed at the same time. Adaptive cruise control or lane centering alone is level 1, and a car with only emergency braking or a warning is level 0.",
            "other": "Your `support_level` gives {mine} for `HIGHWAY_ASSIST`, and it is level 2: the feature steers and keeps the speed at the same time.",
            "almost": "Your `support_level` gives `2` for `HIGHWAY_ASSIST`, the right level, but not for every feature: the purple number is the right one.",
            "right": "right: {n}", "level": "level"},
        "sae_level": {
            "title": "Your levels",
            "head": "The level your `sae_level` gives for seven vehicles (blue), and the right one (dashed circle).",
            "none": "Your function gives no number yet: your levels show here when it does.",
            "odd": "Your `sae_level` gives {got} for `ROBOTAXI`, and a level is a whole number, such as `4`.",
            "same": "Your `sae_level` gives `4` for `ROBOTAXI`: it takes over itself, but only in its set area. Only a car that could drive on every road would be level 5.",
            "other": "Your `sae_level` gives {mine} for `ROBOTAXI`, and it is level 4: it takes over itself, but only in its set area.",
            "almost": "Your `sae_level` gives `4` for `ROBOTAXI`, the right level, but not for every vehicle: the purple number is the right one.",
            "right": "right: {n}", "level": "level"},
        "inside_odd": {
            "title": "Your trip with the traffic jam chauffeur",
            "head": "A trip of 10 minutes, with the road, the speed in km/h and how far you can see in meters each minute. Blue: the minutes in which your `inside_odd` lets the traffic jam chauffeur of `JAM_ODD` drive; dashed: the right minutes.",
            "none": "Your function gives no answer yet: your trip shows here when it does.",
            "odd": "Your `inside_odd` gives {got} for minute 3 of the trip, and it should give `True` or `False`.",
            "same": "Your `inside_odd` lets the chauffeur drive in minutes 3, 4, 5, 7 and 8: on the highway, at most 60 km/h, with at least 150 m of sight. In minute 6, fog cuts the sight to 120 m, and the person has to drive.",
            "other": "Your `inside_odd` lets the chauffeur drive in {mine}, and the right minutes are 3, 4, 5, 7 and 8: on the highway, at most 60 km/h, with at least 150 m of sight.",
            "rows": ["road", "km/h", "sight", "drives"], "minute": "minute", "none_minutes": "no minute",
            "roads": {"city": "city", "highway": "highway", "sidewalk": "sidewalk"}},
    },
    "nl": {
        "support_level": {
            "title": "Jouw niveaus van rijhulp",
            "head": "Het niveau volgens jouw `support_level` voor vijf systemen van een auto (blauw), en het goede niveau (gestreepte cirkel).",
            "none": "Je functie geeft nog geen getal: je niveaus verschijnen hier zodra je functie dat doet.",
            "odd": "Je `support_level` geeft {got} voor `HIGHWAY_ASSIST`, en een niveau is een heel getal, zoals `1`.",
            "same": "Je `support_level` geeft `2` voor `HIGHWAY_ASSIST`: het systeem stuurt en houdt de snelheid tegelijk. Adaptieve cruisecontrol of rijstrookcentrering alleen is niveau 1, en een auto met alleen noodremmen of een waarschuwing is niveau 0.",
            "other": "Je `support_level` geeft {mine} voor `HIGHWAY_ASSIST`, en het is niveau 2: het systeem stuurt en houdt de snelheid tegelijk.",
            "almost": "Je `support_level` geeft `2` voor `HIGHWAY_ASSIST`, het goede niveau, maar niet voor elk systeem: het paarse getal is het goede niveau.",
            "right": "goed: {n}", "level": "niveau"},
        "sae_level": {
            "title": "Jouw niveaus",
            "head": "Het niveau volgens jouw `sae_level` voor zeven voertuigen (blauw), en het goede niveau (gestreepte cirkel).",
            "none": "Je functie geeft nog geen getal: je niveaus verschijnen hier zodra je functie dat doet.",
            "odd": "Je `sae_level` geeft {got} voor `ROBOTAXI`, en een niveau is een heel getal, zoals `4`.",
            "same": "Je `sae_level` geeft `4` voor `ROBOTAXI`: de robotaxi neemt zelf over, en dat kan alleen in het eigen vaste gebied. Alleen een auto voor elke weg zou niveau 5 zijn.",
            "other": "Je `sae_level` geeft {mine} voor `ROBOTAXI`, en het is niveau 4: de robotaxi neemt zelf over, en dat kan alleen in het eigen vaste gebied.",
            "almost": "Je `sae_level` geeft `4` voor `ROBOTAXI`, het goede niveau, maar niet voor elk voertuig: het paarse getal is het goede niveau.",
            "right": "goed: {n}", "level": "niveau"},
        "inside_odd": {
            "title": "Jouw rit met de filepiloot",
            "head": "Een rit van 10 minuten, met per minuut de weg, de snelheid in km/u en hoe ver je kunt kijken in meter. Blauw: de minuten waarin jouw `inside_odd` de filepiloot van `JAM_ODD` laat rijden; gestreept: de goede minuten.",
            "none": "Je functie geeft nog geen antwoord: je rit verschijnt hier zodra je functie dat doet.",
            "odd": "Je `inside_odd` geeft {got} voor minuut 3 van de rit, en het moet `True` of `False` zijn.",
            "same": "Je `inside_odd` laat de filepiloot rijden in minuut 3, 4, 5, 7 en 8: op de snelweg, hoogstens 60 km/u, met minstens 150 m zicht. In minuut 6 is er mist en nog 120 m zicht, en daar moet de mens rijden.",
            "other": "Je `inside_odd` laat de filepiloot rijden in {mine}, en de goede minuten zijn 3, 4, 5, 7 en 8: op de snelweg, hoogstens 60 km/u, met minstens 150 m zicht.",
            "rows": ["weg", "km/u", "zicht", "rijdt"], "minute": "minuut", "none_minutes": "geen enkele minuut",
            "roads": {"city": "stad", "highway": "snelweg", "sidewalk": "stoep"}},
    },
}


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _level_value(v) -> bool:
    """A level the pictures can place: a whole number from 0 to 5, an int or a float like 2.0, not True or False."""
    return _number(v) and float(v) == int(v) and 0 <= v <= 5


def _level_grid(features: list, mine: list, wants: list, top: int, w: dict, lang: str) -> tuple:
    """Rows of features, a column per level from 0 to `top`: the learner's level as a blue dot, the right one as a
    dashed circle, and "right: n" where they differ."""
    names = FEATURE_NAMES[lang]
    x0, step, row = 156, 24, 24
    body = _text(x0 - 12, 14, w["level"], 11, "ink-3", "end")
    for n in range(top + 1):
        body += _text(x0 + step * n, 14, str(n), 11, "ink-3", "middle")
    for k, (feature, value, want) in enumerate(zip(features, mine, wants)):
        y = 34 + k * row
        body += _text(x0 - 12, y + 4, names[feature.name], 11, "ink-2", "end")
        body += _line(x0 - 4, y, x0 + step * top + 4, y, "line")
        body += _dot(x0 + step * want, y, 8, "", "ink-3")
        if _level_value(value) and value <= top:
            body += _dot(x0 + step * int(value), y, 5, "pred")
        else:
            body += _text(x0 + step * top + 14, y + 4, "?", 11, "pred", weight="1")
        if not same_value(value, want):
            body += _text(326, y + 4, w["right"].format(n=want), 11, "loss", "end", weight="1")
    return body, 34 + len(features) * row - 6


def support_level_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["support_level"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [fn(f) for f in SUPPORT])
    if _failed(mine):
        return _empty(w)
    got = mine[SUPPORT.index(HIGHWAY_ASSIST)]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    wants = [support_level(f) for f in SUPPORT]
    body, h = _level_grid(SUPPORT, mine, wants, 2, w, lang)
    right = all(same_value(v, want) for v, want in zip(mine, wants))
    text_ = w["same"] if right else w["almost"] if same_value(got, 2) else w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, h, w["head"], body) + _note(text_), alt=w["head"])


def sae_level_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["sae_level"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [fn(f) for f in LADDER])
    if _failed(mine):
        return _empty(w)
    got = mine[LADDER.index(ROBOTAXI)]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    wants = [sae_level(f) for f in LADDER]
    body, h = _level_grid(LADDER, mine, wants, 5, w, lang)
    right = all(same_value(v, want) for v, want in zip(mine, wants))
    text_ = w["same"] if right else w["almost"] if same_value(got, 4) else w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, h, w["head"], body) + _note(text_), alt=w["head"])


def _minutes(ks: list, lang: str, w: dict) -> str:
    """Minutes as words: "minutes 4, 5 and 9", "minuut 4, 5 en 9"."""
    if not ks:
        return w["none_minutes"]
    word = {"en": ("minute", "minutes", "and"), "nl": ("minuut", "minuut", "en")}[lang]
    shown = [str(k) for k in ks]
    listed = shown[0] if len(shown) == 1 else ", ".join(shown[:-1]) + f" {word[2]} " + shown[-1]
    return f"{word[0] if len(ks) == 1 else word[1]} {listed}"


def inside_odd_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["inside_odd"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [fn(JAM_ODD, moment(*m)) for m in TRIP])
    if _failed(mine):
        return _empty(w)
    got = mine[2]
    if not isinstance(got, (bool, np.bool_)):
        return _empty(w, w["odd"].format(got=show_value(got)))
    wants = [inside_odd(JAM_ODD, moment(*m)) for m in TRIP]
    x0, cell = 50, 26
    body = ""
    for k in range(len(TRIP)):
        body += _text(x0 + cell * k + cell / 2, 12, str(k + 1), 11, "ink-3", "middle")
    for j, label in enumerate(w["rows"]):
        body += _text(8, 34 + j * 22, label, 11, "ink-2")
    # the road as stretches of the same kind
    start = 0
    for k in range(1, len(TRIP) + 1):
        if k == len(TRIP) or TRIP[k][0] != TRIP[start][0]:
            a, b = x0 + cell * start + 1, x0 + cell * k - 1
            body += _box(a, 20, b, 38, "", "ink-3")
            body += _text((a + b) / 2, 33, w["roads"][TRIP[start][0]], 11, "ink-2", "middle")
            start = k
    for k, (road, speed, sight) in enumerate(TRIP):
        xc = x0 + cell * k + cell / 2
        over = speed > JAM_ODD["max_speed"]
        body += _text(xc, 55, str(speed), 11, "ink" if over else "ink-3", "middle", weight="1" if over else "")
        fog = sight < JAM_ODD["min_sight"]
        body += _text(xc, 77, str(sight), 11, "ink" if fog else "ink-3", "middle", weight="1" if fog else "")
        a, b = x0 + cell * k + 2, x0 + cell * (k + 1) - 2
        if wants[k]:
            body += _box(a, 86, b, 106, "", "ink-3", dashed=True)
        value = mine[k]
        if value is True or (isinstance(value, np.bool_) and bool(value)):
            body += _box(a + 3, 89, b - 3, 103, "pred")
        elif not isinstance(value, (bool, np.bool_)):
            body += _text(xc, 101, "?", 11, "pred", "middle", weight="1")
        if not same_value(bool(value) if isinstance(value, np.bool_) else value, wants[k]):
            body += _text(xc, 122, "×", 12, "loss", "middle", weight="1")
    mine_ks = [k + 1 for k, v in enumerate(mine) if v is True or (isinstance(v, np.bool_) and bool(v))]
    right = all(same_value(bool(v) if isinstance(v, np.bool_) else v, want) for v, want in zip(mine, wants))
    text_ = w["same"] if right else w["other"].format(mine=_minutes(mine_ks, lang, w))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, 130, w["head"], body) + _note(text_), alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["support_level", "sae_level", "inside_odd", "manual"]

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
    if isinstance(v, NamedDict):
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
    """A value the way code writes it, as code: `1.3`, `LIMITS`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"




def _missing_key(key):
    """A key that a feature or an operational design domain does not have."""
    return lambda e: isinstance(e, KeyError) and str(e) == repr(key)


def _any_key(e) -> bool:
    return isinstance(e, KeyError)


def _bare(*names: str):
    """A key written as a name of its own, without the dict and the square brackets around it."""
    return lambda e: isinstance(e, NameError) and any(f"'{n}'" in str(e) for n in names)


# exercise 1: support_level, how many of steering and speed a feature does

SUPPORT_CASES = [(HIGHWAY_ASSIST,), (ADAPTIVE_CRUISE,), (EMERGENCY_BRAKING,), (LANE_CENTERING,), (LANE_WARNING,)]
_SL_START = ("def support_level(feature):\n"
             "    # feature: a dict with True or False under \"steers\" and \"speed\"\n"
             "    level = 0\n"
             "    if feature[\"steers\"]:\n"
             "        level = ...\n"
             "    if feature[\"speed\"]:\n"
             "        level = ...\n"
             "    return level\n")


def _sl(first: str = "level + 1", second: str = "level + 1") -> str:
    out = _SL_START.replace("        level = ...\n", f"        level = {first}\n", 1)
    return out.replace("        level = ...\n", f"        level = {second}\n", 1)


_SL = _sl()
_SL_ONE = _sl("1", "1")
_SL_ONE_TWO = _sl("1", "2")
_SL_DOUBLE = _sl("level + level", "level + level")


# exercise 2: sae_level, the level of a feature

LEVEL_CASES = [(ROBOTAXI,), (JAM_CHAUFFEUR,), (HIGHWAY_ASSIST,), (EVERYWHERE_CAR,), (ADAPTIVE_CRUISE,), (DELIVERY_ROBOT,),
               (EMERGENCY_BRAKING,), (DRIVERLESS_TRUCK,)]
_SA_START = ("def sae_level(feature):\n"
             "    # feature: True or False under \"steers\", \"speed\", \"watches\", \"fallback\" and \"everywhere\"\n"
             "    if feature[\"fallback\"]:\n"
             "        if ...:\n"
             "            return 5\n"
             "        return 4\n"
             "    if ...:\n"
             "        return 3\n"
             "    return support_level(feature)\n")


def _sa(inner: str = 'feature["everywhere"]', outer: str = 'feature["watches"]') -> str:
    out = _SA_START.replace("        if ...:\n", f"        if {inner}:\n", 1)
    return out.replace("    if ...:\n", f"    if {outer}:\n", 1)


_SA = _sa()
_SA_INNER_WATCHES = _sa(inner='feature["watches"]')
_SA_OUTER_EVERYWHERE = _sa(outer='feature["everywhere"]')
_SA_SWAPPED = _sa(inner='feature["watches"]', outer='feature["everywhere"]')
_SA_BARE = _sa(inner="everywhere", outer="watches")
_SA_KEY = _sa(inner='feature["everywhere"]', outer='feature["watch"]')


# exercise 3: inside_odd, whether a feature may drive now

INSIDE_CASES = [(JAM_ODD, moment("highway", 80, 400)), (JAM_ODD, moment("highway", 45, 400)),
                (JAM_ODD, moment("city", 30, 400)), (JAM_ODD, moment("highway", 60, 400)),
                (JAM_ODD, moment("highway", 40, 100)), (TAXI_ODD, moment("city", 40, 300)),
                (TAXI_ODD, moment("highway", 40, 300)), (TRUCK_ODD, moment("highway", 95, 300)),
                (SIDEWALK_ODD, moment("sidewalk", 5, 50)), (SIDEWALK_ODD, moment("sidewalk", 8, 50))]
_IO_START = ("def inside_odd(odd, now):\n"
             "    # odd: where a feature may drive; now: the road, the speed in km/h and the sight in m\n"
             "    if now[\"road\"] != ...:\n"
             "        return False\n"
             "    if now[\"speed\"] > ...:\n"
             "        return False\n"
             "    if now[\"sight\"] < odd[\"min_sight\"]:\n"
             "        return False\n"
             "    return True\n")


def _io(road: str = 'odd["road"]', speed: str = 'odd["max_speed"]') -> str:
    out = _IO_START.replace("    if now[\"road\"] != ...:\n", f"    if now[\"road\"] != {road}:\n", 1)
    return out.replace("    if now[\"speed\"] > ...:\n", f"    if now[\"speed\"] > {speed}:\n", 1)


_IO = _io()
_IO_ROAD_ITSELF = _io(road='now["road"]')
_IO_SPEED_ITSELF = _io(speed='now["speed"]')
_IO_FIXED = _io(road='"highway"', speed="60")
_IO_SPEED_KEY = _io(speed='odd["speed"]')
EXERCISES = {
    "support_level": FunctionBox(
        name="support_level",
        picture=support_level_picture,
        function="support_level",
        names={},
        start=_SL_START,
        solution=_SL,
        show=show_value,
        compare=same_value,
        visible=SUPPORT_CASES[:1],
        hidden=SUPPORT_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("set-one", wrong=_SL_ONE,
                    en="`{call}` gives {got}, and it should give {want}: `level = 1` sets the level to 1 on both lines, so steering and speed together still give 1. How do you add 1 to the level that is already there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `level = 1` zet het niveau op beide regels op 1, en dan geven sturen en snelheid samen nog steeds 1. Hoe tel je 1 op bij het niveau dat er al is?"),
            Mistake("speed-two", wrong=_SL_ONE_TWO,
                    en="`{call}` gives {got}, and it should give {want}: `level = 2` on the line of the speed makes adaptive cruise control level 2 on its own, and one of the two is level 1. How do you add 1 to the level that is already there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `level = 2` op de regel van de snelheid maakt adaptieve cruisecontrol alleen al niveau 2, en één van de twee is niveau 1. Hoe tel je 1 op bij het niveau dat er al is?"),
            Mistake("doubled", wrong=_SL_DOUBLE,
                    en="`{call}` gives {got}, and it should give {want}: `level + level` adds the level to itself, and the level starts at 0, so it stays 0. What should each of the two lines add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `level + level` telt het niveau bij zichzelf op, en het niveau begint op 0, en zo blijft het 0. Wat moet elk van de twee regels optellen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what the level becomes when the feature steers, and when it keeps the speed.",
                      "nl": "Vervang de twee keer `...`: wat het niveau wordt als het systeem stuurt, en als het de snelheid houdt."},
            "arguments": {"en": "The check calls `{call}`, with one feature, and the `def` line of your function has another number of names between its parentheses. Can you keep `(feature)`?",
                          "nl": "De check roept `{call}` aan, met één systeem, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(feature)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each of the two lines add 1 to `level` when the feature steers or keeps the speed?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elk van de twee regels 1 op bij `level` als het systeem stuurt of de snelheid houdt?"},
            "almost": {"en": "Right for `HIGHWAY_ASSIST`. But `{call}` gives {got}, and it should give {want}. Does your function look at the `feature` it gets?",
                       "nl": "Goed voor `HIGHWAY_ASSIST`. Maar `{call}` geeft {got}, en het moet {want} zijn. Kijkt je functie naar de `feature` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a level. Does it still end with `return level`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een niveau zijn. Eindigt je functie nog met `return level`?"},
            "correct": {"en": "Right: `HIGHWAY_ASSIST` steers and keeps the speed at the same time, level 2. The check also tried adaptive cruise control and lane centering, level 1 each, and emergency braking and a lane departure warning, which make a car level 0.",
                        "nl": "Goed: `HIGHWAY_ASSIST` stuurt en houdt de snelheid tegelijk, niveau 2. De check probeerde ook adaptieve cruisecontrol en rijstrookcentrering, elk niveau 1, en noodremmen en een rijstrookwaarschuwing, en daarmee is een auto niveau 0."},
        },
    ),
    "sae_level": FunctionBox(
        name="sae_level",
        picture=sae_level_picture,
        function="sae_level",
        names={"support_level": support_level},
        start=_SA_START,
        solution=_SA,
        show=show_value,
        compare=same_value,
        visible=LEVEL_CASES[:1],
        hidden=LEVEL_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("bare-name", error=_bare("everywhere", "watches"),
                    en="With `{call}`, your function stops: a name such as `everywhere` on its own is not known to Python. The answers sit in the dict `feature`, under keys in quotes. How do you read the value under the key `\"everywhere\"`?",
                    nl="Met `{call}` stopt je functie: een losse naam als `everywhere` kent Python niet. De antwoorden staan in de dict `feature`, onder keys tussen aanhalingstekens. Hoe lees je de waarde onder de key `\"everywhere\"`?"),
            Mistake("no-key", error=_any_key,
                    en="With `{call}`, your function stops: one of your keys is not a key of `feature`. The comment line names the five keys: `\"steers\"`, `\"speed\"`, `\"watches\"`, `\"fallback\"` and `\"everywhere\"`. Is each key spelled the same way?",
                    nl="Met `{call}` stopt je functie: een van je keys is geen key van `feature`. De commentaarregel noemt de vijf keys: `\"steers\"`, `\"speed\"`, `\"watches\"`, `\"fallback\"` en `\"everywhere\"`. Is elke key precies zo gespeld?"),
            Mistake("inner-watches", wrong=_SA_INNER_WATCHES,
                    en="`{call}` gives {got}, and it should give {want}: a feature that takes over itself also watches the road, so `feature[\"watches\"]` makes every one of them level 5. What tells level 5 apart from level 4?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een systeem dat zelf overneemt, let ook zelf op de weg, en dan maakt `feature[\"watches\"]` elk van deze systemen niveau 5. Wat onderscheidt niveau 5 van niveau 4?"),
            Mistake("outer-everywhere", wrong=_SA_OUTER_EVERYWHERE,
                    en="`{call}` gives {got}, and it should give {want}: the traffic jam chauffeur works only in a set area, so `feature[\"everywhere\"]` is `False` and it falls through to the driver support levels. What does a level 3 feature do that a level 2 feature does not?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de filepiloot werkt alleen in een vast gebied, en dan is `feature[\"everywhere\"]` gelijk aan `False` en zakt het systeem door naar de niveaus van rijhulp. Wat doet een systeem van niveau 3 wel, en een systeem van niveau 2 niet?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the question that tells level 5 from level 4, and the question that tells level 3 from the levels below.",
                      "nl": "Vervang de twee keer `...`: de vraag om niveau 5 van niveau 4 te scheiden, en de vraag om niveau 3 van de niveaus eronder te scheiden."},
            "arguments": {"en": "The check calls `{call}`, with one feature, and the `def` line of your function has another number of names between its parentheses. Can you keep `(feature)`?",
                          "nl": "De check roept `{call}` aan, met één systeem, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(feature)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the inner `if` ask whether the feature works everywhere, and the second `if` whether it watches the road?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt de binnenste `if` of het systeem overal werkt, en de tweede `if` of het systeem zelf op de weg let?"},
            "almost": {"en": "Right for `ROBOTAXI`. But `{call}` gives {got}, and it should give {want}. Does your function look at the `feature` it gets, and end with `return support_level(feature)`?",
                       "nl": "Goed voor `ROBOTAXI`. Maar `{call}` geeft {got}, en het moet {want} zijn. Kijkt je functie naar de `feature` uit de aanroep, en eindigt je functie met `return support_level(feature)`?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a level. Does it still end with `return support_level(feature)`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een niveau zijn. Eindigt je functie nog met `return support_level(feature)`?"},
            "correct": {"en": "Right: the robotaxi takes over itself, in a set area, level 4. The check also tried the traffic jam chauffeur, level 3, a delivery robot and a driverless truck, level 4 each, a car for every road, level 5, and three driver support features.",
                        "nl": "Goed: de robotaxi neemt zelf over, in een vast gebied, niveau 4. De check probeerde ook de filepiloot, niveau 3, een bezorgrobot en een zelfrijdende vrachtwagen, elk niveau 4, een auto voor elke weg, niveau 5, en drie systemen voor rijhulp."},
        },
    ),
    "inside_odd": FunctionBox(
        name="inside_odd",
        picture=inside_odd_picture,
        function="inside_odd",
        names={},
        start=_IO_START,
        solution=_IO,
        show=show_value,
        compare=same_value,
        visible=INSIDE_CASES[:1],
        hidden=INSIDE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("speed-key", error=_missing_key("speed"),
                    en="With `{call}`, your function stops: `odd[\"speed\"]` looks for the key `\"speed\"`, and the top speed in `odd` sits under `\"max_speed\"`. Which key holds the top speed?",
                    nl="Met `{call}` stopt je functie: `odd[\"speed\"]` zoekt de key `\"speed\"`, en de topsnelheid in `odd` staat onder `\"max_speed\"`. Welke key bevat de topsnelheid?"),
            Mistake("speed-itself", wrong=_IO_SPEED_ITSELF,
                    en="`{call}` gives {got}, and it should give {want}: `now[\"speed\"] > now[\"speed\"]` compares the speed with itself, which is never bigger, so the feature never stops for speed. Which dict holds the top speed of the feature?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `now[\"speed\"] > now[\"speed\"]` vergelijkt de snelheid met zichzelf, en zo is de snelheid nooit groter en stopt het systeem nooit door de snelheid. Welke dict bevat de topsnelheid van het systeem?"),
            Mistake("road-itself", wrong=_IO_ROAD_ITSELF,
                    en="`{call}` gives {got}, and it should give {want}: `now[\"road\"] != now[\"road\"]` compares the road with itself, which is never different, so the feature drives on every kind of road. Which dict says on which road the feature may drive?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `now[\"road\"] != now[\"road\"]` vergelijkt de weg met zichzelf, en zo is de weg nooit anders en rijdt het systeem op elk soort weg. Welke dict zegt op welke weg het systeem mag rijden?"),
            Mistake("fixed", wrong=_IO_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: `\"highway\"` and `60` hold for `JAM_ODD` only, and a robotaxi drives in the city up to 50 km/h. How does your function read the road and the top speed from `odd`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `\"highway\"` en `60` gelden alleen voor `JAM_ODD`, en een robotaxi rijdt in de stad tot 50 km/u. Hoe leest je functie de weg en de topsnelheid uit `odd`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the road and the top speed of the feature, both from `odd`.",
                      "nl": "Vervang de twee keer `...`: de weg en de topsnelheid van het systeem, allebei uit `odd`."},
            "arguments": {"en": "The check calls `{call}`, with a domain and a moment, and the `def` line of your function has another number of names between its parentheses. Can you keep `(odd, now)`?",
                          "nl": "De check roept `{call}` aan, met een domein en een moment, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(odd, now)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function compare the road of `now` with `odd[\"road\"]`, and the speed of `now` with `odd[\"max_speed\"]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je functie de weg van `now` met `odd[\"road\"]`, en de snelheid van `now` met `odd[\"max_speed\"]`?"},
            "almost": {"en": "Right for 80 km/h on the highway. But `{call}` gives {got}, and it should give {want}. Does your function read the road and the top speed from the `odd` it gets?",
                       "nl": "Goed voor 80 km/u op de snelweg. Maar `{call}` geeft {got}, en het moet {want} zijn. Leest je functie de weg en de topsnelheid uit de `odd` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give `True` or `False`. Does it still end with `return True`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet `True` of `False` zijn. Eindigt je functie nog met `return True`?"},
            "correct": {"en": "Right: at 80 km/h, the traffic jam chauffeur is too fast for its domain, and the person drives. The check also tried exactly 60 km/h (still inside), a moment of fog, a city street, and the domains of a robotaxi, a driverless truck and a delivery robot.",
                        "nl": "Goed: op 80 km/u is de filepiloot te snel voor het eigen domein, en de mens rijdt. De check probeerde ook precies 60 km/u (nog net binnen), een moment met mist, een straat in de stad, en de domeinen van een robotaxi, een zelfrijdende vrachtwagen en een bezorgrobot."},
        },
    ),
}


CASES = [
    ("support_level", _SL_START, "empty", None),
    ("support_level", _SL, "correct", None),
    ("support_level", _SL_ONE, "wrong", "set-one"),
    ("support_level", _SL_ONE_TWO, "wrong", "speed-two"),
    ("support_level", _SL_DOUBLE, "wrong", "doubled"),
    ("support_level", _sl(second="..."), "wrong", "dots-left"),
    ("support_level", "def support_level(feature):\n"
                      "    return int(feature[\"steers\"]) + int(feature[\"speed\"])\n", "correct", None),
    ("support_level", "def support_level(feature):\n    return 2\n", "almost", None),
    ("sae_level", _SA_START, "empty", None),
    ("sae_level", _SA, "correct", None),
    ("sae_level", _SA_BARE, "error", "bare-name"),
    ("sae_level", _SA_KEY, "error", "no-key"),
    ("sae_level", _SA_INNER_WATCHES, "wrong", "inner-watches"),
    ("sae_level", _SA_OUTER_EVERYWHERE, "wrong", "outer-everywhere"),
    ("sae_level", _sa(outer="..."), "wrong", "dots-left"),
    ("sae_level", "def sae_level(feature):\n"
                  "    if feature[\"fallback\"] and feature[\"everywhere\"]:\n"
                  "        return 5\n"
                  "    if feature[\"fallback\"]:\n"
                  "        return 4\n"
                  "    if feature[\"watches\"]:\n"
                  "        return 3\n"
                  "    return feature[\"steers\"] + feature[\"speed\"]\n", "correct", None),
    ("sae_level", "def sae_level(feature):\n    return 4\n", "almost", None),
    ("inside_odd", _IO_START, "empty", None),
    ("inside_odd", _IO, "correct", None),
    ("inside_odd", _IO_SPEED_KEY, "error", "speed-key"),
    ("inside_odd", _IO_SPEED_ITSELF, "wrong", "speed-itself"),
    ("inside_odd", _IO_ROAD_ITSELF, "wrong", "road-itself"),
    ("inside_odd", _IO_FIXED, "wrong", "fixed"),
    ("inside_odd", _io(speed="..."), "wrong", "dots-left"),
    ("inside_odd", "def inside_odd(odd, now):\n"
                   "    return (now[\"road\"] == odd[\"road\"] and now[\"speed\"] <= odd[\"max_speed\"]\n"
                   "            and now[\"sight\"] >= odd[\"min_sight\"])\n", "correct", None),
    ("inside_odd", "def inside_odd(odd, now):\n    return False\n", "almost", None),
]
