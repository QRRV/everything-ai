# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-cobot-safety: working next to a robot safely. Speed and separation monitoring keeps the
protective separation distance between robot and person (separation), the highest speed a robot may have at a
distance (allowed_speed), and power and force limiting caps the force of a contact on each body region (max_force).
The figures of the idea, the slider over the speed of the robot, and the pictures of the learner's work."""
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
    """A dict that the check's messages write by its name, such as LIMITS. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return {copy.deepcopy(k, memo): copy.deepcopy(v, memo) for k, v in self.items()}


# --- the numbers of the lesson -----------------------------------------------------------------------------------------
# Speed and separation monitoring as in ISO/TS 15066 (2016), clause 5.5.4: S_p = S_h + S_r + S_s + C + Z_d + Z_r, with
# a person walking at 1.6 m/s (ISO 13855), the robot moving at its own speed during its reaction time and braking evenly
# to a stop, and one margin for C, Z_d and Z_r together. The force limits are the quasi-static limits of ISO/TS 15066,
# Table A.2, for six body regions; a transient contact (a short bump) may be twice as hard, except on the head.

HUMAN = 1.6                         # m/s: the walking speed of a person in ISO 13855
REACH = 0.2                         # m: the margin for a hand that reaches in and for the errors of the sensors
TOP = 1.0                           # m/s: the top speed of the robot's tool
REACT = 0.1                         # s: the reaction time of the robot of the lesson (a scanner and the controller)
STOP_TIME = 0.4                     # s: its stopping time
PERSON = 1.2                        # m: where the person of the slider stands
LIMITS = NamedDict({"face": 65, "skull": 130, "chest": 140, "hand": 140, "upper arm": 150, "thigh": 220}, "LIMITS")
BUMP = NamedDict({"face": 1, "skull": 1, "chest": 2, "hand": 2, "upper arm": 2, "thigh": 2}, "BUMP")
ROBOTS = [(0.1, 0.3), (0.1, 0.4), (0.2, 0.5)]   # the reaction and stopping times of the worked example


def separation(v_robot, t_react, t_stop):
    """The protective separation distance in m: what the person walks while the robot reacts and stops, what the
    robot drives during its reaction time, its braking distance, and the margin."""
    walk = HUMAN * (t_react + t_stop)
    drive = v_robot * t_react
    brake = v_robot * t_stop / 2
    return walk + drive + brake + REACH


def allowed_speed(distance, t_react, t_stop):
    """The highest speed in m/s at which a robot can still stop in time for a person `distance` m away, between 0 and
    the top speed."""
    room = distance - HUMAN * (t_react + t_stop) - REACH
    speed = room / (t_react + t_stop / 2)
    return min(max(speed, 0.0), TOP)


def max_force(region, bump):
    """The highest force in N that a contact may have on a body region: the limit for a clamp, times BUMP for a short
    bump."""
    force = LIMITS[region]
    if bump:
        force = force * BUMP[region]
    return force


def parts(v_robot, t_react=REACT, t_stop=STOP_TIME) -> list:
    """The four parts of the protective separation distance: walk, drive, brake and margin, in m."""
    return [HUMAN * (t_react + t_stop), v_robot * t_react, v_robot * t_stop / 2, REACH]


# --- the slider: the speed of the robot --------------------------------------------------------------------------------

STOPS = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0)
START_SPEED = 1.0


def fits(v_robot) -> bool:
    """Whether the robot of the slider can stop in time for the person 1.2 m away."""
    return separation(v_robot, REACT, STOP_TIME) <= PERSON + 1e-9


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    return {"walk": round(HUMAN * (REACT + STOP_TIME), 4), "separation": round(separation(1.0, REACT, STOP_TIME), 4),
            "parts": [round(p, 4) for p in parts(1.0)], "still": round(separation(0.0, REACT, STOP_TIME), 4),
            "allowed": round(allowed_speed(1.15, REACT, STOP_TIME), 4),
            "stop_at": round(HUMAN * (REACT + STOP_TIME) + REACH, 4),
            "full_at": round(separation(TOP, REACT, STOP_TIME), 4),
            "face": max_force("face", True), "hand": max_force("hand", True),
            "fastest": max(v for v in STOPS if fits(v)),
            "slider": {v: round(separation(v, REACT, STOP_TIME), 2) for v in STOPS},
            "bump_speed": round(280 / math.sqrt(1 / (1 / 0.6 + 1 / 10) * 75_000), 2)}


def example_lines() -> list:
    """What the worked example prints: the reaction and stopping time, and how far the person walks meanwhile."""
    out = []
    for react, stop in ROBOTS:
        walk = 1.6 * (react + stop)
        out.append(f"{react} {stop} {round(walk, 2)}")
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

REGIONS = ["face", "skull", "chest", "hand", "upper arm", "thigh"]
PART_STYLE = [("ink-3", "", False), ("ink-2", "", False), ("inset", "ink-3", False), ("", "ink-3", True)]

IDEA_TEXT = {
    "en": {"parts_alt": "The protective separation distance of a robot at 1 m/s as a bar of four parts from the robot: 0.8 m that the person walks, 0.1 m that the robot drives on, 0.2 m of braking and a margin of 0.2 m, 1.3 m in all.",
           "parts": ["the person walks", "the robot drives on", "the robot brakes", "margin"],
           "robot": "robot", "meters": "meters from the robot", "total": "needed: {d} m",
           "parts_key": "A robot at 1 m/s with a reaction time of 0.1 s and a stopping time of 0.4 s, and a person who walks at 1.6 m/s.",
           "speed_alt": "The highest speed a robot may have at each distance to a person: 0 up to 1 m, then rising in a straight line to the top speed of 1 m/s at 1.3 m, and 1 m/s from there on.",
           "speed": "highest speed (m/s)", "distance": "distance to the person (m)",
           "zones": ["stop", "slow down", "full speed"],
           "speed_key": "The same robot: a reaction time of 0.1 s, a stopping time of 0.4 s and a top speed of 1 m/s.",
           "limits_alt": "The force limits of ISO/TS 15066 for six body regions: for a clamp, 65 N on the face, 130 N on the skull and forehead, 140 N on the chest and the hand, 150 N on the upper arm and 220 N on the thigh; a short bump may be twice as much, except on the face and the skull.",
           "regions": {"face": "face", "skull": "skull and forehead", "chest": "chest", "hand": "hand",
                       "upper arm": "upper arm", "thigh": "thigh"},
           "newtons": "newtons",
           "limits_key": "Filled: a clamp, when the body part cannot move away. Dashed: a short bump may go up to here. After ISO/TS 15066, Table A.2."},
    "nl": {"parts_alt": "De beschermende scheidingsafstand van een robot op 1 m/s als een balk van vier delen vanaf de robot: 0,8 m loopt de persoon, 0,1 m rijdt de robot door, 0,2 m remt de robot en 0,2 m marge, samen 1,3 m.",
           "parts": ["de persoon loopt", "de robot rijdt door", "de robot remt", "marge"],
           "robot": "robot", "meters": "meter vanaf de robot", "total": "nodig: {d} m",
           "parts_key": "Een robot op 1 m/s met een reactietijd van 0,1 s en een stoptijd van 0,4 s, en een persoon met een loopsnelheid van 1,6 m/s.",
           "speed_alt": "De hoogste snelheid van een robot bij elke afstand tot een persoon: 0 tot 1 m, dan in een rechte lijn omhoog tot de topsnelheid van 1 m/s bij 1,3 m, en vanaf daar 1 m/s.",
           "speed": "hoogste snelheid (m/s)", "distance": "afstand tot de persoon (m)",
           "zones": ["stoppen", "langzamer", "volle snelheid"],
           "speed_key": "Dezelfde robot: een reactietijd van 0,1 s, een stoptijd van 0,4 s en een topsnelheid van 1 m/s.",
           "limits_alt": "De krachtgrenzen van ISO/TS 15066 voor zes lichaamsdelen: bij klemmen 65 N op het gezicht, 130 N op schedel en voorhoofd, 140 N op de borst en de hand, 150 N op de bovenarm en 220 N op de dij; een korte stoot mag twee keer zo hard, behalve op het gezicht en de schedel.",
           "regions": {"face": "gezicht", "skull": "schedel en voorhoofd", "chest": "borst", "hand": "hand",
                       "upper arm": "bovenarm", "thigh": "dij"},
           "newtons": "newton",
           "limits_key": "Gevuld: klemmen, als het lichaamsdeel niet weg kan. Gestreept: tot hier mag een korte stoot gaan. Naar ISO/TS 15066, tabel A.2."},
}


def _parts_bar(v: float, x0: float, y: float, per_m: float, top: float, lang: str) -> str:
    """The robot, the four parts of the protective separation distance as a bar from it, and a line of meters."""
    w = IDEA_TEXT[lang]
    body = _box(x0 - 12, y - 2, x0 - 2, y + 20, "ink-2")
    at = 0.0
    for size, (fill, line, dashed) in zip(parts(v), PART_STYLE):
        a, b = min(at, top), min(at + size, top)
        body += _box(x0 + per_m * a, y, x0 + per_m * b, y + 18, fill, line, dashed)
        at += size
    body += _ticks(x0, y + 24, per_m, top, 0.5, w["meters"], lang)
    return body


def _legend(v: float, x: float, y: float, lang: str) -> str:
    w = IDEA_TEXT[lang]
    body = ""
    for k, (label, size, (fill, line, dashed)) in enumerate(zip(w["parts"], parts(v), PART_STYLE)):
        yk = y + k * 17
        body += _box(x, yk - 9, x + 16, yk + 1, fill, line or ("" if fill else "ink-3"), dashed)
        body += _text(x + 22, yk, f"{label}: {num(size, lang)} m", 11, "ink-2")
    return body


def parts_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0, per_m, top, y = 26, 190, 1.5, 22
    body = _text(x0 - 14, 12, w["robot"], 11, "ink-3")
    body += _parts_bar(1.0, x0, y, per_m, top, lang)
    body += _text(x0 + per_m * separation(1.0, REACT, STOP_TIME), y - 6, w["total"].format(d=num(1.3, lang)), 11,
                  "ink", "end", weight="1")
    body += _legend(1.0, x0, y + 74, lang)
    return _svg(330, y + 74 + 3 * 17 + 8, w["parts_alt"], body) + _note(w["parts_key"])


def speed_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0, per_m, y0, per_v, top = 34, 140, 146, 100, 2.0

    def px(d, v):
        return x0 + per_m * d, y0 - per_v * v

    body = _text(x0 - 26, 14, w["speed"], 11, "ink-3")
    body += _line(x0, y0, x0 + per_m * top, y0, "line", width=1.2)
    body += _line(x0, y0, x0, y0 - per_v * 1.15, "line", width=1.2)
    for v in (0.5, 1.0):
        body += _line(x0 - 4, px(0, v)[1], x0, px(0, v)[1], "line")
        body += _text(x0 - 7, px(0, v)[1] + 4, num(v, lang), 11, "ink-3", "end")
    stop_at = separation(0.0, REACT, STOP_TIME)
    full_at = separation(TOP, REACT, STOP_TIME)
    points = [(0.0, 0.0), (stop_at, 0.0), (full_at, TOP), (top, TOP)]
    path = " ".join(f"{'M' if i == 0 else 'L'}{px(d, v)[0]:.1f},{px(d, v)[1]:.1f}" for i, (d, v) in enumerate(points))
    body += f'<path d="{path}" style="fill:none;stroke:var(--ea-ink-2);stroke-width:2"/>'
    for d in (stop_at, full_at):
        body += _line(px(d, 0)[0], y0, px(d, 0)[0], px(d, TOP)[1], "ink-3", dashed=True)
    for label, (a, b) in zip(w["zones"], [(0.0, stop_at), (stop_at, full_at), (full_at, top)]):
        at = {0: y0 - 8, 1: px(0, TOP)[1] - 10, 2: px(0, TOP)[1] + 18}[w["zones"].index(label)]
        body += _text(px((a + b) / 2, 0)[0], at, label, 11, "ink-3", "middle")
    body += _ticks(x0, y0, per_m, top, 0.5, w["distance"], lang)
    return _svg(330, y0 + 36, w["speed_alt"], body) + _note(w["speed_key"])


def limits_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0, per_n, row, top = 118, 0.33, 22, 450
    body = ""
    for k, region in enumerate(REGIONS):
        y = 6 + k * row
        clamp = max_force(region, False)
        bump = max_force(region, True)
        body += _text(x0 - 8, y + 12, w["regions"][region], 11, "ink-2", "end")
        body += _box(x0, y + 3, x0 + per_n * clamp, y + 15, "ink-3")
        if bump > clamp:
            body += _box(x0 + per_n * clamp, y + 3, x0 + per_n * bump, y + 15, "", "ink-3", dashed=True)
        label = num(clamp, lang) if bump == clamp else f"{num(clamp, lang)} / {num(bump, lang)}"
        body += _text(x0 + per_n * bump + 5, y + 13, label, 11, "ink-2")
    base = 6 + len(REGIONS) * row + 2
    body += _ticks(x0, base, per_n, 400, 100, w["newtons"], lang)
    return _svg(330, base + 36, w["limits_alt"], body) + _note(w["limits_key"])


# --- the slider: the speed of the robot ----------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "{v} m/s: needs {d} m", "person": "person at {d} m",
           "alt": "A robot at {v} m/s needs {d} m to stop in time; the person stands 1.2 m away.",
           "key": "The robot of the lesson: a reaction time of 0.1 s and a stopping time of 0.4 s.",
           "fits": "**At {v} m/s**: the robot needs {d} m and stops in time for the person 1.2 m away.",
           "short": "**At {v} m/s**: the robot needs {d} m, more than the 1.2 m to the person: too fast."},
    "nl": {"title": "{v} m/s: {d} m nodig", "person": "persoon op {d} m",
           "alt": "Een robot op {v} m/s heeft {d} m nodig om op tijd te stoppen; de persoon staat op 1,2 m.",
           "key": "De robot van de les: een reactietijd van 0,1 s en een stoptijd van 0,4 s.",
           "fits": "**Op {v} m/s**: de robot heeft {d} m nodig en stopt op tijd voor de persoon op 1,2 m.",
           "short": "**Op {v} m/s**: de robot heeft {d} m nodig, meer dan de 1,2 m tot de persoon: te snel."},
}


def _speed(v) -> float:
    """The nearest stop of the slider; text, NaN and the like go to the stop the slider starts at."""
    try:
        v = float(v)
    except (TypeError, ValueError, OverflowError):
        v = START_SPEED
    if not math.isfinite(v):
        v = START_SPEED
    return min(STOPS, key=lambda s: abs(s - v))


def speed_said(v, lang: str) -> str:
    v = _speed(v)
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    d = num(separation(v, REACT, STOP_TIME), lang)
    return t["fits" if fits(v) else "short"].format(v=num(v, lang), d=d)


def speed_frame(v, lang: str) -> tuple:
    v = _speed(v)
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    x0, per_m, top, y = 26, 190, 1.5, 44
    d = separation(v, REACT, STOP_TIME)
    body = _text(10, 16, t["title"].format(v=num(v, lang), d=num(d, lang)), 12, "ink", weight="1")
    body += _parts_bar(v, x0, y, per_m, top, lang)
    px_ = x0 + per_m * PERSON
    body += _line(px_, y - 12, px_, y + 26, "ink", dashed=True, width=1.2)
    body += _dot(px_, y - 14, 4.5)
    body += _text(px_ - 8, y - 10, t["person"].format(d=num(PERSON, lang)), 11, "ink-2", "end")
    body += _legend(v, x0, y + 74, lang)
    alt = t["alt"].format(v=num(v, lang), d=num(d, lang))
    return _svg(330, y + 74 + 3 * 17 + 8, alt, body) + _note(t["key"]), speed_said(v, lang)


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
        "separation": {
            "title": "Your distances",
            "head": "The protective separation distance your `separation` gives at five speeds of the robot of the lesson, with a reaction time of 0.1 s and a stopping time of 0.4 s (blue), and the right one (dashed).",
            "none": "Your function gives no number yet: your distances show here when it does.",
            "odd": "Your `separation` gives {got} for 1 m/s, and a distance is one number, in meters, such as `1.5`.",
            "same": "Your `separation` gives `1.3` for 1 m/s: the person walks 0.8 m, the robot drives on 0.1 m and brakes over 0.2 m, and the margin is 0.2 m. Even standing still, the robot needs 1 m.",
            "other": "Your `separation` gives {mine} for 1 m/s, and the robot needs 1.3 m: 0.8 m of walking, 0.1 m of driving on, 0.2 m of braking and 0.2 m of margin.",
            "row": "{v} m/s", "right": "right: {d}", "meters": "meters"},
        "allowed_speed": {
            "title": "Your speeds",
            "head": "The highest speed your `allowed_speed` gives at each distance from 0.6 to 2 m, for a reaction time of 0.1 s and a stopping time of 0.4 s (blue), and the right one (dashed).",
            "none": "Your function gives no number yet: your speeds show here when it does.",
            "odd": "Your `allowed_speed` gives {got} at 1.15 m, and a speed is one number, in m/s, such as `0.5`.",
            "same": "Your `allowed_speed` gives `0.5` at 1.15 m: the robot may move at 0.5 m/s there. Closer than 1 m it stands still, and from 1.3 m on it may move at its top speed of 1 m/s.",
            "other": "Your `allowed_speed` gives {mine} at 1.15 m, and the robot may move at 0.5 m/s there: 0.15 m of room, divided by 0.1 + 0.4 / 2 = 0.3 s.",
            "speed": "speed (m/s)", "distance": "distance to the person (m)"},
        "max_force": {
            "title": "Your force limits",
            "head": "The highest force your `max_force` gives for a clamp (upper bar) and a short bump (lower bar) on six body regions (blue), and the limits of ISO/TS 15066 (dashed lines).",
            "none": "Your function gives no number yet: your limits show here when it does.",
            "odd": "Your `max_force` gives {got} for a bump on the face, and a force is one number, in newtons, such as `140`.",
            "same": "Your `max_force` gives `65` for a bump on the face: on the head, a bump may not be harder than a clamp. On the chest, the hand, the upper arm and the thigh, a bump may be twice as hard.",
            "other": "Your `max_force` gives {mine} for a bump on the face, and the limit is 65 N: on the face, a bump may not be harder than a clamp.",
            "right": "right: {f}", "newtons": "newtons"},
    },
    "nl": {
        "separation": {
            "title": "Jouw afstanden",
            "head": "De beschermende scheidingsafstand volgens jouw `separation` bij vijf snelheden van de robot van de les, met een reactietijd van 0,1 s en een stoptijd van 0,4 s (blauw), en de goede afstand (gestreept).",
            "none": "Je functie geeft nog geen getal: je afstanden verschijnen hier zodra je functie dat doet.",
            "odd": "Je `separation` geeft {got} voor 1 m/s, en een afstand is één getal, in meters, zoals `1.5`.",
            "same": "Je `separation` geeft `1.3` voor 1 m/s: de persoon loopt 0,8 m, de robot rijdt 0,1 m door en remt over 0,2 m, en de marge is 0,2 m. Ook stilstaand heeft de robot 1 m nodig.",
            "other": "Je `separation` geeft {mine} voor 1 m/s, en de robot heeft 1,3 m nodig: 0,8 m lopen, 0,1 m doorrijden, 0,2 m remmen en 0,2 m marge.",
            "row": "{v} m/s", "right": "goed: {d}", "meters": "meter"},
        "allowed_speed": {
            "title": "Jouw snelheden",
            "head": "De hoogste snelheid volgens jouw `allowed_speed` bij elke afstand van 0,6 tot 2 m, voor een reactietijd van 0,1 s en een stoptijd van 0,4 s (blauw), en de goede snelheid (gestreept).",
            "none": "Je functie geeft nog geen getal: je snelheden verschijnen hier zodra je functie dat doet.",
            "odd": "Je `allowed_speed` geeft {got} bij 1,15 m, en een snelheid is één getal, in m/s, zoals `0.5`.",
            "same": "Je `allowed_speed` geeft `0.5` bij 1,15 m: de robot mag daar 0,5 m/s gaan. Dichterbij dan 1 m staat de robot stil, en vanaf 1,3 m mag de robot de topsnelheid van 1 m/s halen.",
            "other": "Je `allowed_speed` geeft {mine} bij 1,15 m, en de robot mag daar 0,5 m/s gaan: 0,15 m ruimte, gedeeld door 0,1 + 0,4 / 2 = 0,3 s.",
            "speed": "snelheid (m/s)", "distance": "afstand tot de persoon (m)"},
        "max_force": {
            "title": "Jouw krachtgrenzen",
            "head": "De hoogste kracht volgens jouw `max_force` bij klemmen (bovenste balk) en bij een korte stoot (onderste balk) op zes lichaamsdelen (blauw), en de grenzen van ISO/TS 15066 (gestreepte lijnen).",
            "none": "Je functie geeft nog geen getal: je grenzen verschijnen hier zodra je functie dat doet.",
            "odd": "Je `max_force` geeft {got} voor een stoot op het gezicht, en een kracht is één getal, in newton, zoals `140`.",
            "same": "Je `max_force` geeft `65` voor een stoot op het gezicht: op het hoofd mag een stoot niet harder zijn dan klemmen. Op de borst, de hand, de bovenarm en de dij mag een stoot twee keer zo hard.",
            "other": "Je `max_force` geeft {mine} voor een stoot op het gezicht, en de grens is 65 N: op het gezicht mag een stoot niet harder zijn dan klemmen.",
            "right": "goed: {f}", "newtons": "newton"},
    },
}

SEPARATION_SPEEDS = [0.0, 0.25, 0.5, 0.75, 1.0]
DISTANCES = [round(0.6 + 0.05 * k, 2) for k in range(29)]   # 0.6 to 2.0 m


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _short_number(v, lang: str) -> str:
    """A number for a row of a picture: rounded, short; a huge or odd number as "?"."""
    if not _number(v) or abs(float(v)) >= 1e6:
        return "?"
    return num(float(v), lang)


def separation_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["separation"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [fn(v, REACT, STOP_TIME) for v in SEPARATION_SPEEDS])
    if _failed(mine):
        return _empty(w)
    got = mine[-1]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    x0, per_m, top, row = 62, 100, 1.6, 24
    body = ""
    for k, (v, value) in enumerate(zip(SEPARATION_SPEEDS, mine)):
        y = 6 + k * row
        want = separation(v, REACT, STOP_TIME)
        body += _text(x0 - 8, y + 12, w["row"].format(v=num(v, lang)), 11, "ink-2", "end")
        body += _box(x0, y + 1, x0 + per_m * want, y + 17, "", "ink-3", dashed=True)
        if _number(value):
            end = min(max(float(value), 0.0), top)
            body += _box(x0, y + 4, x0 + per_m * end, y + 14, "pred")
            body += _text(x0 + per_m * max(end, want) + 5, y + 13, _short_number(value, lang) + " m", 11, "pred",
                          weight="1")
        else:
            body += _text(x0 + per_m * want + 5, y + 13, "?", 11, "pred", weight="1")
        if not same_value(value, want):
            body += _text(326, y + 13, w["right"].format(d=num(want, lang)), 11, "loss", "end", weight="1")
    base = 6 + len(SEPARATION_SPEEDS) * row + 2
    body += _ticks(x0, base, per_m, top, 0.5, w["meters"], lang)
    text_ = w["same"] if same_value(got, separation(1.0, REACT, STOP_TIME)) else w["other"].format(
        mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, base + 36, w["head"], body) + _note(text_),
                        alt=w["head"])


def allowed_speed_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["allowed_speed"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [fn(d, REACT, STOP_TIME) for d in DISTANCES])
    if _failed(mine):
        return _empty(w)
    got = mine[DISTANCES.index(1.15)]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    x0, per_m, y0, per_v = 40, 200, 140, 100
    low, high = -0.1, 1.35

    def px(d, v):
        return x0 + per_m * (d - 0.6), y0 - per_v * (min(max(v, low), high))

    body = _text(x0 - 30, 12, w["speed"], 11, "ink-3")
    body += _line(x0, px(0, 0)[1], x0 + per_m * 1.4, px(0, 0)[1], "line", width=1.2)
    body += _line(x0, y0, x0, y0 - per_v * 1.15, "line", width=1.2)
    for v in (0.0, 0.5, 1.0):
        body += _line(x0 - 4, px(0.6, v)[1], x0, px(0.6, v)[1], "line")
        body += _text(x0 - 7, px(0.6, v)[1] + 4, num(v, lang), 11, "ink-3", "end")
    want = " ".join(f"{'M' if i == 0 else 'L'}{px(d, allowed_speed(d, REACT, STOP_TIME))[0]:.1f},"
                    f"{px(d, allowed_speed(d, REACT, STOP_TIME))[1]:.1f}" for i, d in enumerate(DISTANCES))
    body += f'<path d="{want}" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1.4;stroke-dasharray:4 3"/>'
    points = [(d, float(v)) for d, v in zip(DISTANCES, mine) if _number(v)]
    if len(points) > 1:
        path = " ".join(f"{'M' if i == 0 else 'L'}{px(d, v)[0]:.1f},{px(d, v)[1]:.1f}" for i, (d, v) in enumerate(points))
        body += f'<path d="{path}" style="fill:none;stroke:var(--ea-pred);stroke-width:2"/>'
    cx, cy = px(1.15, float(got))
    body += _dot(cx, cy, 4, "pred")
    for d in (0.6, 1.0, 1.5, 2.0):
        body += _line(px(d, 0)[0], y0, px(d, 0)[0], y0 + 4, "line")
        body += _text(px(d, 0)[0], y0 + 16, num(d, lang), 11, "ink-3", "middle")
    body += _text(x0 + per_m * 1.4, y0 + 30, w["distance"], 11, "ink-3", "end")
    text_ = w["same"] if same_value(got, allowed_speed(1.15, REACT, STOP_TIME)) else w["other"].format(
        mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, y0 + 36, w["head"], body)
                        + _note(text_), alt=w["head"])


def max_force_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["max_force"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: [(fn(r, False), fn(r, True)) for r in REGIONS])
    if _failed(mine):
        return _empty(w)
    got = mine[REGIONS.index("face")][1]
    if not _number(got):
        return _empty(w, w["odd"].format(got=show_value(got)))
    names = IDEA_TEXT[lang]["regions"]
    x0, per_n, row, top = 10, 0.6, 46, 480
    body = ""
    for k, (region, pair) in enumerate(zip(REGIONS, mine)):
        y = 6 + k * row
        body += _text(x0, y + 10, names[region], 11, "ink-2")
        wants = (max_force(region, False), max_force(region, True))
        for j, (value, want) in enumerate(zip(pair, wants)):
            yb = y + 16 + j * 13
            if _number(value):
                body += _box(x0, yb, x0 + per_n * min(max(float(value), 0.0), top), yb + 9, "pred")
            body += _line(x0 + per_n * want, yb - 2, x0 + per_n * want, yb + 11, "ink-3", dashed=True, width=1.6)
        if all(same_value(v, want) for v, want in zip(pair, wants)):
            body += _text(326, y + 10, " / ".join(_short_number(v, lang) for v in pair), 11, "pred", "end",
                          weight="1")
        else:
            body += _text(326, y + 10, w["right"].format(f=" / ".join(num(v, lang) for v in wants)), 11, "loss",
                          "end", weight="1")
    base = 6 + len(REGIONS) * row
    body += _ticks(x0, base, per_n, 400, 100, w["newtons"], lang)
    text_ = w["same"] if same_value(got, max_force("face", True)) else w["other"].format(mine=show_value(got))
    return yours.figure(w["title"], _note(w["head"]) + _svg(330, base + 36, w["head"], body) + _note(text_),
                        alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["separation", "allowed_speed", "max_force", "ssm"]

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


def _itself(name: str):
    """`drive = v_robot * drive`: a name used on its own line before it has a value."""
    return lambda e: isinstance(e, (UnboundLocalError, NameError)) and f"'{name}'" in str(e)


def _missing_key(key):
    """A key that LIMITS or BUMP does not have."""
    return lambda e: isinstance(e, KeyError) and str(e) == repr(key)


# exercise 1: separation, the protective separation distance

SEPARATION_CASES = [(1.0, 0.1, 0.4), (0.5, 0.1, 0.3), (0.0, 0.1, 0.4), (1.5, 0.05, 0.5), (0.25, 0.2, 0.2),
                    (1.0, 0.0, 0.4), (2.0, 0.1, 1.0)]
_SE_START = ("def separation(v_robot, t_react, t_stop):\n"
             "    # speeds in m/s and times in s; HUMAN: walking speed in m/s; REACH: margin in m\n"
             "    walk = HUMAN * (t_react + ...)\n"
             "    drive = v_robot * ...\n"
             "    brake = v_robot * t_stop / 2\n"
             "    return walk + drive + brake + REACH\n")


def _se(walk: str = "t_stop", drive: str = "t_react") -> str:
    return _SE_START.replace("    walk = HUMAN * (t_react + ...)\n", f"    walk = HUMAN * (t_react + {walk})\n", 1).replace(
        "    drive = v_robot * ...\n", f"    drive = v_robot * {drive}\n", 1)


_SE = _se()
_SE_WALK_REACT = _se(walk="t_react")
_SE_WALK_ZERO = _se(walk="0")
_SE_DRIVE_STOP = _se(drive="t_stop")
_SE_DRIVE_BOTH = _se(drive="(t_react + t_stop)")
_SE_ITSELF = _se(drive="drive")


# exercise 2: allowed_speed, the highest speed at a distance

SPEED_CASES = [(1.15, 0.1, 0.4), (2.0, 0.1, 0.4), (0.8, 0.1, 0.4), (1.0, 0.1, 0.3), (0.9, 0.05, 0.3), (1.3, 0.2, 0.4),
               (1.05, 0.0, 0.5)]
_AS_START = ("def allowed_speed(distance, t_react, t_stop):\n"
             "    # distance to the person in m and times in s; HUMAN, REACH and TOP as in exercise 1\n"
             "    room = distance - HUMAN * (t_react + t_stop) - REACH\n"
             "    speed = room / (... + ...)\n"
             "    return min(max(speed, 0.0), TOP)\n")


def _as(a: str = "t_react", b: str = "t_stop / 2") -> str:
    return _AS_START.replace("    speed = room / (... + ...)\n", f"    speed = room / ({a} + {b})\n", 1)


_AS = _as()
_AS_FULL = _as(b="t_stop")
_AS_NO_REACT = _as(a="0")
_AS_SWAPPED = _as(a="t_react / 2", b="t_stop")


# exercise 3: max_force, the highest force of a contact on a body region

FORCE_CASES = [("face", True), ("hand", True), ("hand", False), ("skull", True), ("chest", True), ("thigh", False),
               ("upper arm", True)]
_MF_START = ("def max_force(region, bump):\n"
             "    # region: a key of LIMITS, such as \"hand\"; bump: True for a short bump, False for a clamp\n"
             "    force = LIMITS[...]\n"
             "    if bump:\n"
             "        force = force * ...\n"
             "    return force\n")


def _mf(key: str = "region", times: str = "BUMP[region]") -> str:
    return _MF_START.replace("    force = LIMITS[...]\n", f"    force = LIMITS[{key}]\n", 1).replace(
        "        force = force * ...\n", f"        force = force * {times}\n", 1)


_MF = _mf()
_MF_TWO = _mf(times="2")
_MF_LIMITS = _mf(times="LIMITS[region]")
_MF_QUOTED = _mf(key='"region"')
_MF_BUMP_KEY = _mf(times="BUMP[bump]")
_MF_ITSELF = _mf(key="force")


EXERCISES = {
    "separation": FunctionBox(
        name="separation",
        picture=separation_picture,
        function="separation",
        names={"HUMAN": HUMAN, "REACH": REACH},
        start=_SE_START,
        solution=_SE,
        show=show_value,
        compare=same_value,
        visible=SEPARATION_CASES[:1],
        hidden=SEPARATION_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("drive-itself", error=_itself("drive"),
                    en="With `{call}`, your function stops: `drive = v_robot * drive` uses `drive` on the line that gives `drive` its value, and `drive` has no value yet. Which name holds the reaction time?",
                    nl="Met `{call}` stopt je functie: `drive = v_robot * drive` gebruikt `drive` al op de eigen regel van `drive`, en `drive` heeft nog geen waarde. Welke naam bevat de reactietijd?"),
            Mistake("walk-react", wrong=_SE_WALK_REACT,
                    en="`{call}` gives {got}, and it should give {want}: `t_react + t_react` counts the reaction time twice and leaves out the stopping time, and the person keeps walking while the robot brakes. Which time comes after the reaction time?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `t_react + t_react` telt de reactietijd twee keer en laat de stoptijd weg, en de persoon loopt door terwijl de robot remt. Welke tijd komt na de reactietijd?"),
            Mistake("walk-zero", wrong=_SE_WALK_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: with `t_react + 0`, the person stands still while the robot brakes, and a person keeps walking until the robot has stopped. How much time does the robot need to stop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `t_react + 0` staat de persoon stil terwijl de robot remt, en een persoon loopt door tot de robot stilstaat. Hoeveel tijd heeft de robot nodig om te stoppen?"),
            Mistake("drive-stop", wrong=_SE_DRIVE_STOP,
                    en="`{call}` gives {got}, and it should give {want}: `v_robot * t_stop` lets the robot drive on at full speed for the whole stopping time, and the line of `brake` already counts the stopping time, at half the speed. How long does the robot drive on before it starts to brake?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `v_robot * t_stop` laat de robot de hele stoptijd op volle snelheid doorrijden, en de regel van `brake` telt de stoptijd al, op halve snelheid. Hoe lang rijdt de robot door tot het remmen begint?"),
            Mistake("drive-both", wrong=_SE_DRIVE_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: `v_robot * (t_react + t_stop)` counts the stopping time twice, here at full speed and in `brake` at half the speed. How long does the robot drive at full speed?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `v_robot * (t_react + t_stop)` telt de stoptijd twee keer, hier op volle snelheid en in `brake` op halve snelheid. Hoe lang rijdt de robot op volle snelheid?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how long the person walks on, and how long the robot drives on before it starts to brake.",
                      "nl": "Vervang de twee keer `...`: hoe lang de persoon doorloopt, en hoe lang de robot doorrijdt tot het remmen begint."},
            "arguments": {"en": "The check calls `{call}`, with the speed of the robot, its reaction time and its stopping time, and the `def` line of your function has another number of names between its parentheses. Can you keep `(v_robot, t_react, t_stop)`?",
                          "nl": "De check roept `{call}` aan, met de snelheid, de reactietijd en de stoptijd van de robot, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(v_robot, t_react, t_stop)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the person walk on during the reaction time and the stopping time, and does the robot drive on at full speed during its reaction time only?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Loopt de persoon door tijdens de reactietijd en de stoptijd, en rijdt de robot alleen tijdens de reactietijd op volle snelheid door?"},
            "almost": {"en": "Right for 1 m/s. But `{call}` gives {got}, and it should give {want}. Does your function use the `v_robot`, `t_react` and `t_stop` it gets?",
                       "nl": "Goed voor 1 m/s. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `v_robot`, `t_react` en `t_stop` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a distance. Does it still end with the `return` line of the course?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een afstand zijn. Eindigt je functie nog met de `return`-regel van de course?"},
            "correct": {"en": "Right: at 1 m/s the robot needs 1.3 m, made of 0.8 m of walking by the person, 0.1 m of driving on, 0.2 m of braking and 0.2 m of margin. The check also tried a robot standing still, a slow and a fast robot, and other reaction and stopping times.",
                        "nl": "Goed: op 1 m/s heeft de robot 1,3 m nodig: 0,8 m lopen door de persoon, 0,1 m doorrijden, 0,2 m remmen en 0,2 m marge. De check probeerde ook een stilstaande robot, een langzame en een snelle robot, en andere reactietijden en stoptijden."},
        },
    ),
    "allowed_speed": FunctionBox(
        name="allowed_speed",
        picture=allowed_speed_picture,
        function="allowed_speed",
        names={"HUMAN": HUMAN, "REACH": REACH, "TOP": TOP},
        start=_AS_START,
        solution=_AS,
        show=show_value,
        compare=same_value,
        visible=SPEED_CASES[:1],
        hidden=SPEED_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("full-stop", wrong=_AS_FULL,
                    en="`{call}` gives {got}, and it should give {want}: dividing by `t_react + t_stop` counts the braking as if the robot kept its full speed, and while it brakes its speed goes down to 0, half of the full speed on average. How much of `t_stop` counts at full speed?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen door `t_react + t_stop` telt het remmen alsof de robot de volle snelheid houdt, en tijdens het remmen zakt de snelheid naar 0, gemiddeld de helft van de volle snelheid. Hoeveel van `t_stop` telt op volle snelheid?"),
            Mistake("no-react", wrong=_AS_NO_REACT,
                    en="`{call}` gives {got}, and it should give {want}: with `0 + t_stop / 2`, the robot starts to brake the moment the person comes close, and a robot first needs its reaction time to notice the person. Which time comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `0 + t_stop / 2` begint de robot te remmen op het moment dat de persoon dichtbij komt, en een robot heeft eerst de reactietijd nodig om de persoon op te merken. Welke tijd komt eerst?"),
            Mistake("swapped-half", wrong=_AS_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: `t_react / 2 + t_stop` halves the reaction time and keeps the whole stopping time, and it is the other way around: during the reaction time, the robot still drives at full speed. Which of the two times goes at half the speed?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `t_react / 2 + t_stop` halveert de reactietijd en houdt de hele stoptijd, en het is net andersom: tijdens de reactietijd rijdt de robot nog op volle snelheid. Welke van de twee tijden gaat op halve snelheid?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the two times in which the robot covers distance, the reaction time at full speed and the stopping time at half the speed.",
                      "nl": "Vervang de twee keer `...`: de twee tijden waarin de robot afstand aflegt, de reactietijd op volle snelheid en de stoptijd op halve snelheid."},
            "arguments": {"en": "The check calls `{call}`, with the distance to the person, the reaction time and the stopping time, and the `def` line of your function has another number of names between its parentheses. Can you keep `(distance, t_react, t_stop)`?",
                          "nl": "De check roept `{call}` aan, met de afstand tot de persoon, de reactietijd en de stoptijd, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(distance, t_react, t_stop)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `speed` the room left over, divided by the reaction time plus half the stopping time?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `speed` de overgebleven ruimte, gedeeld door de reactietijd plus de halve stoptijd?"},
            "almost": {"en": "Right for 1.15 m. But `{call}` gives {got}, and it should give {want}. Does your function use the `distance`, `t_react` and `t_stop` it gets, and does it keep the speed between 0 and `TOP`?",
                       "nl": "Goed voor 1,15 m. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `distance`, `t_react` en `t_stop` uit de aanroep, en houdt je functie de snelheid tussen 0 en `TOP`?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a speed. Does it still end with the `return` line of the course?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een snelheid zijn. Eindigt je functie nog met de `return`-regel van de course?"},
            "correct": {"en": "Right: at 1.15 m the robot may move at 0.5 m/s: 0.15 m of room, divided by 0.1 s plus half of 0.4 s. The check also tried a person far away, where the robot moves at its top speed of 1 m/s, a person too close, where the robot stands still, and other times.",
                        "nl": "Goed: op 1,15 m mag de robot 0,5 m/s gaan: 0,15 m ruimte, gedeeld door 0,1 s plus de helft van 0,4 s. De check probeerde ook een persoon ver weg, waar de robot de topsnelheid van 1 m/s haalt, een persoon te dichtbij, waar de robot stilstaat, en andere tijden."},
        },
    ),
    "max_force": FunctionBox(
        name="max_force",
        picture=max_force_picture,
        function="max_force",
        names={"LIMITS": LIMITS, "BUMP": BUMP},
        start=_MF_START,
        solution=_MF,
        show=show_value,
        compare=same_value,
        visible=FORCE_CASES[:1],
        hidden=FORCE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("force-itself", error=_itself("force"),
                    en="With `{call}`, your function stops: `LIMITS[force]` uses `force` on the line that gives `force` its value, and `force` has no value yet. Which name holds the body region?",
                    nl="Met `{call}` stopt je functie: `LIMITS[force]` gebruikt `force` al op de eigen regel van `force`, en `force` heeft nog geen waarde. Welke naam bevat het lichaamsdeel?"),
            Mistake("quoted", error=_missing_key("region"),
                    en="With `{call}`, your function stops: `LIMITS[\"region\"]` looks for the word `\"region\"` itself as a key, and the keys of `LIMITS` are regions such as `\"face\"` and `\"hand\"`. How do you use the name `region` without quotes?",
                    nl="Met `{call}` stopt je functie: `LIMITS[\"region\"]` zoekt het woord `\"region\"` zelf als key, en de keys van `LIMITS` zijn lichaamsdelen zoals `\"face\"` en `\"hand\"`. Hoe gebruik je de naam `region` zonder aanhalingstekens?"),
            Mistake("bump-key", error=_missing_key(True),
                    en="With `{call}`, your function stops: `BUMP[bump]` looks for `True` as a key, and the keys of `BUMP` are body regions. Which name holds the body region?",
                    nl="Met `{call}` stopt je functie: `BUMP[bump]` zoekt `True` als key, en de keys van `BUMP` zijn lichaamsdelen. Welke naam bevat het lichaamsdeel?"),
            Mistake("two", wrong=_MF_TWO,
                    en="`{call}` gives {got}, and it should give {want}: `force * 2` makes every bump twice as hard, and on the skull and the face a bump may not be harder than a clamp. Which dictionary holds the factor for each region?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `force * 2` maakt elke stoot twee keer zo hard, en op de schedel en het gezicht mag een stoot niet harder zijn dan klemmen. Welke dict bevat de factor per lichaamsdeel?"),
            Mistake("limits-twice", wrong=_MF_LIMITS,
                    en="`{call}` gives {got}, and it should give {want}: `force * LIMITS[region]` multiplies the limit by itself, which gives thousands of newtons. Which dictionary says how many times harder a bump may be?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `force * LIMITS[region]` vermenigvuldigt de grens met zichzelf, en dat geeft duizenden newton. Welke dict zegt hoeveel keer harder een stoot mag zijn?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the key that finds the limit of the region, and how many times harder a bump may be.",
                      "nl": "Vervang de twee keer `...`: de key voor de grens van het lichaamsdeel, en hoeveel keer harder een stoot mag zijn."},
            "arguments": {"en": "The check calls `{call}`, with a body region and `True` or `False`, and the `def` line of your function has another number of names between its parentheses. Can you keep `(region, bump)`?",
                          "nl": "De check roept `{call}` aan, met een lichaamsdeel en `True` of `False`, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(region, bump)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `force` start as the limit for a clamp on `region`, and does it go times the number in `BUMP` for that region when `bump` is `True`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Begint `force` met de grens voor klemmen op `region`, en gaat `force` keer het getal in `BUMP` voor dat lichaamsdeel als `bump` gelijk is aan `True`?"},
            "almost": {"en": "Right for a bump on the face. But `{call}` gives {got}, and it should give {want}. Does your function use the `region` and `bump` it gets?",
                       "nl": "Goed voor een stoot op het gezicht. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `region` en `bump` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a force. Does it still end with `return force`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een kracht zijn. Eindigt je functie nog met `return force`?"},
            "correct": {"en": "Right: a bump on the face may be at most 65 N, the same as a clamp, and on the hand a bump may be 280 N, twice the 140 N of a clamp. The check also tried a clamp on the hand and on the thigh, and bumps on the skull, the chest and the upper arm.",
                        "nl": "Goed: een stoot op het gezicht mag hoogstens 65 N zijn, net als klemmen, en op de hand mag een stoot 280 N zijn, twee keer de 140 N van klemmen. De check probeerde ook klemmen op de hand en op de dij, en stoten op de schedel, de borst en de bovenarm."},
        },
    ),
}


CASES = [
    ("separation", _SE_START, "empty", None),
    ("separation", _SE, "correct", None),
    ("separation", _SE_ITSELF, "error", "drive-itself"),
    ("separation", _SE_WALK_REACT, "wrong", "walk-react"),
    ("separation", _SE_WALK_ZERO, "wrong", "walk-zero"),
    ("separation", _SE_DRIVE_STOP, "wrong", "drive-stop"),
    ("separation", _SE_DRIVE_BOTH, "wrong", "drive-both"),
    ("separation", _se(drive="..."), "wrong", "dots-left"),
    ("separation", "def separation(v_robot, t_react, t_stop):\n"
                   "    return HUMAN * (t_react + t_stop) + v_robot * (t_react + t_stop / 2) + REACH\n", "correct", None),
    ("separation", "def separation(v_robot, t_react, t_stop):\n    return 1.3\n", "almost", None),
    ("allowed_speed", _AS_START, "empty", None),
    ("allowed_speed", _AS, "correct", None),
    ("allowed_speed", _AS_FULL, "wrong", "full-stop"),
    ("allowed_speed", _AS_NO_REACT, "wrong", "no-react"),
    ("allowed_speed", _AS_SWAPPED, "wrong", "swapped-half"),
    ("allowed_speed", _as(b="..."), "wrong", "dots-left"),
    ("allowed_speed", "def allowed_speed(distance, t_react, t_stop):\n"
                      "    room = distance - REACH - HUMAN * (t_react + t_stop)\n"
                      "    speed = room / (t_react + 0.5 * t_stop)\n"
                      "    if speed < 0:\n"
                      "        return 0.0\n"
                      "    if speed > TOP:\n"
                      "        return TOP\n"
                      "    return speed\n", "correct", None),
    ("allowed_speed", "def allowed_speed(distance, t_react, t_stop):\n    return 0.5\n", "almost", None),
    ("max_force", _MF_START, "empty", None),
    ("max_force", _MF, "correct", None),
    ("max_force", _MF_ITSELF, "error", "force-itself"),
    ("max_force", _MF_QUOTED, "error", "quoted"),
    ("max_force", _MF_BUMP_KEY, "error", "bump-key"),
    ("max_force", _MF_TWO, "wrong", "two"),
    ("max_force", _MF_LIMITS, "wrong", "limits-twice"),
    ("max_force", _mf(times="..."), "wrong", "dots-left"),
    ("max_force", "def max_force(region, bump):\n"
                  "    if bump:\n"
                  "        return LIMITS[region] * BUMP[region]\n"
                  "    return LIMITS[region]\n", "correct", None),
    ("max_force", "def max_force(region, bump):\n    return 65\n", "almost", None),
]
