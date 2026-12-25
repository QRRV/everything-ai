# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-robots-at-work: where robots work today, in factories and warehouses.
A job needs a reach, a payload and floor space, and only some kinds of robot meet all three (fits). A line of robot
cells makes as many parts an hour as its slowest cell lets through (per_hour). A picker without robots walks along the
front of the warehouse and into every aisle with a shelf of the order (walked), and robots that bring the shelves to a
station keep a picker busy once there are enough of them. The figures of the idea, the slider over how long a robot's
trip takes, and the pictures of the learner's work."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as ROBOTS. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


class NamedDict(dict):
    """A dict that the check's messages write by its name, such as JOB. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


# --- the robots of the factory: one of each kind, with numbers in the range of real ones -------------------------------
# reach in m, payload in kg, floor in m²: the floor the robot cell takes, fence included where it has one.

ROBOTS = Named([
    {"name": "arm", "reach": 1.8, "payload": 20, "floor": 12},
    {"name": "scara", "reach": 0.6, "payload": 6, "floor": 4},
    {"name": "delta", "reach": 0.55, "payload": 3, "floor": 6},
    {"name": "gantry", "reach": 2.5, "payload": 50, "floor": 15},
    {"name": "cobot", "reach": 0.9, "payload": 10, "floor": 2},
], "ROBOTS")
JOB = NamedDict({"reach": 0.6, "payload": 5, "floor": 4}, "JOB")   # small parts into boxes at a table


# --- a line of four robot cells: the cycle time of each, in seconds ----------------------------------------------------

LINE = Named([45, 60, 50, 40], "LINE")


# --- the warehouse: the station at x = 0 on the front aisle, aisles every 3 m, shelves up to 15 m deep -------------------

AISLES = [2 + 3 * k for k in range(10)]   # x of each aisle, in m
DEPTH = 15                                # how deep the aisles go, in m
ORDER = Named([(17, 12), (5, 9), (26, 6), (11, 4)], "ORDER")   # (x, depth) of each shelf, in the order of the list


# --- the course's functions: the solutions of the exercises ------------------------------------------------------------

def fits(robots, job):
    names = []
    for robot in robots:
        if robot["reach"] >= job["reach"]:
            if robot["payload"] >= job["payload"]:
                if robot["floor"] <= job["floor"]:
                    names.append(robot["name"])
    return names


def per_hour(cycles):
    slowest = max(cycles)
    return 3600 / slowest


def walked(picks):
    far = 0
    meters = 0
    for x, depth in picks:
        far = max(far, x)
        meters = meters + 2 * depth
    return meters + 2 * far


# --- the station where robots bring the shelves: the worked example and the slider -------------------------------------

PICK = 6               # s the picker takes for one item: a shelf every 6 s, as Kiva aimed at in 2008
STATION_ROBOTS = 20    # robots that serve the station in the slider
EXAMPLE_TRIP = 120     # s for one robot to fetch a shelf and bring it back, in the worked example
EXAMPLE_ROBOTS = [1, 10, 20, 30]
TRIPS = tuple(range(60, 241, 20))   # the stops of the slider, in s
START_TRIP = 60


def station_rate(robots: int, trip: float, pick: float = PICK) -> float:
    """Picks an hour at a station: the robots bring robots * 3600 / trip shelves an hour, and the picker can take
    3600 / pick items an hour; the slower of the two decides."""
    return min(robots * 3600 / trip, 3600 / pick)


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    return {"fits": fits(ROBOTS, JOB), "per_hour": per_hour(LINE), "through": sum(LINE), "walked": walked(ORDER),
            "robots_needed": math.ceil(EXAMPLE_TRIP / PICK), "picker": 3600 / PICK,
            "longest_trip": max(t for t in TRIPS if station_rate(STATION_ROBOTS, t) >= 3600 / PICK)}


def example_lines() -> list:
    """What the worked example prints: robots, shelves an hour they bring, picks an hour, at a trip of 120 s."""
    picker = 3600 / PICK
    out = []
    for robots in EXAMPLE_ROBOTS:
        shelves = robots * 3600 / EXAMPLE_TRIP
        out.append(f"{robots} {round(shelves)} {round(min(shelves, picker))}")
    return out


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_CODE = "font-family:var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 3.05, 7.5, 0.2; a decimal comma in Dutch."""
    x = float(x)
    out = f"{round(x, digits) + 0.0:g}"
    out = "0" if out == "-0" else out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _plot(panels: list, alt: str, lang: str, height: int = 230) -> str:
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


def _arrow(x0, y0, x1, y1, role: str = "ink-3") -> str:
    """A line from (x0, y0) to (x1, y1) with a small head at the end."""
    n = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    a = (round(x1 - 7 * ux + 4 * uy, 1), round(y1 - 7 * uy - 4 * ux, 1))
    b = (round(x1 - 7 * ux - 4 * uy, 1), round(y1 - 7 * uy + 4 * ux, 1))
    return (f'<line x1="{round(x0, 1)}" y1="{round(y0, 1)}" x2="{round(x1 - 6 * ux, 1)}" y2="{round(y1 - 6 * uy, 1)}" '
            f'style="stroke:var(--ea-{role});stroke-width:1.4"/>'
            f'<polygon points="{round(x1, 1)},{round(y1, 1)} {a[0]},{a[1]} {b[0]},{b[1]}" style="fill:var(--ea-{role})"/>')


def _box(x, y, w_, h_, name: str, sub: str | None = None) -> str:
    out = (f'<rect x="{x}" y="{y}" width="{w_}" height="{h_}" rx="6" style="fill:var(--ea-page);'
           f'stroke:var(--ea-ink-3);stroke-width:1.4"/>')
    if sub:
        return (out + _text(x + w_ / 2, y + h_ / 2 - 2, name, 12, "ink", "middle", "600")
                + _text(x + w_ / 2, y + h_ / 2 + 12, sub, 11, "ink-3", "middle"))
    if "\n" in name:   # a name on two lines
        top, bottom = name.split("\n", 1)
        return (out + _text(x + w_ / 2, y + h_ / 2 - 3, top, 12, "ink", "middle", "600")
                + _text(x + w_ / 2, y + h_ / 2 + 11, bottom, 12, "ink", "middle", "600"))
    return out + _text(x + w_ / 2, y + h_ / 2 + 4, name, 12, "ink", "middle", "600")


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"kinds_alt": "Four kinds of industrial robot, drawn from the side: an arm with six joints, a SCARA robot, a gantry robot and a delta robot. Circles are joints that turn, rectangles joints that slide.",
           "arm": "arm, six joints", "scara": "SCARA", "gantry": "gantry", "delta": "delta",
           "kinds_key": "Circles: joints that turn. Rectangles: joints that slide. The arm has six joints; three are drawn.",
           "store_alt": "A warehouse from above, twice. Left: the picker walks from the station along the front and into the aisles to the shelves of an order. Right: robots carry the shelves to the picker at the station.",
           "walk": "the picker walks", "bring": "robots bring shelves",
           "store_key": "Dot: the picker. Dark squares: the shelves of one order. The line is the walk; the arrows are robots under shelves."},
    "nl": {"kinds_alt": "Vier soorten industriële robots, van opzij getekend: een arm met zes gewrichten, een SCARA-robot, een portaalrobot en een deltarobot. Cirkels zijn gewrichten om te draaien, rechthoeken gewrichten om te schuiven.",
           "arm": "arm, zes gewrichten", "scara": "SCARA", "gantry": "portaal", "delta": "delta",
           "kinds_key": "Cirkels: gewrichten om te draaien. Rechthoeken: gewrichten om te schuiven. De arm heeft zes gewrichten; er staan er drie getekend.",
           "store_alt": "Een magazijn van bovenaf, twee keer. Links: de orderpicker loopt vanaf het station langs de voorkant en de gangen in naar de schappen van een order. Rechts: robots brengen de schappen naar de orderpicker op het station.",
           "walk": "de orderpicker loopt", "bring": "robots brengen schappen",
           "store_key": "Stip: de orderpicker. Donkere vierkantjes: de schappen van één order. De lijn is de looproute; de pijlen zijn robots onder schappen."},
}


def _link(x0, y0, x1, y1) -> str:
    return (f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" style="stroke:var(--ea-ink-2);stroke-width:3;'
            f'stroke-linecap:round"/>')


def _turn(x, y) -> str:
    """A joint that turns."""
    return f'<circle cx="{x}" cy="{y}" r="4.5" style="fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:1.6"/>'


def _slide(x, y, w_, h_) -> str:
    """A joint that slides, centred on (x, y)."""
    return (f'<rect x="{x - w_ / 2}" y="{y - h_ / 2}" width="{w_}" height="{h_}" rx="1.5" style="fill:var(--ea-page);'
            f'stroke:var(--ea-ink);stroke-width:1.6"/>')


def _ground(x0, x1, y) -> str:
    return f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" style="stroke:var(--ea-ink-3);stroke-width:1.2"/>'


def _base(x, y, w_, h_) -> str:
    return (f'<rect x="{x}" y="{y}" width="{w_}" height="{h_}" style="fill:var(--ea-line);stroke:var(--ea-ink-3);'
            f'stroke-width:1"/>')


def _gripper(x, y) -> str:
    """Two short fingers that point down from (x, y)."""
    return (f'<path d="M{x - 6},{y + 9} L{x - 6},{y} L{x + 6},{y} L{x + 6},{y + 9}" style="fill:none;'
            f'stroke:var(--ea-ink-2);stroke-width:2.2;stroke-linejoin:round"/>')


def _arm(ox, oy) -> str:
    return (_ground(ox + 10, ox + 150, oy + 96) + _base(ox + 30, oy + 84, 30, 12)
            + _link(ox + 45, oy + 84, ox + 45, oy + 56) + _link(ox + 45, oy + 56, ox + 90, oy + 30)
            + _link(ox + 90, oy + 30, ox + 122, oy + 52) + _gripper(ox + 122, oy + 56)
            + _turn(ox + 45, oy + 84) + _turn(ox + 45, oy + 56) + _turn(ox + 90, oy + 30))


def _scara(ox, oy) -> str:
    return (_ground(ox + 10, ox + 150, oy + 96) + _base(ox + 28, oy + 84, 26, 12) + _link(ox + 41, oy + 84, ox + 41, oy + 34)
            + _link(ox + 41, oy + 34, ox + 86, oy + 34) + _link(ox + 86, oy + 34, ox + 124, oy + 34)
            + _link(ox + 124, oy + 34, ox + 124, oy + 64) + _gripper(ox + 124, oy + 68)
            + _turn(ox + 41, oy + 34) + _turn(ox + 86, oy + 34) + _slide(ox + 124, oy + 50, 9, 16))


def _gantry(ox, oy) -> str:
    return (_ground(ox + 10, ox + 150, oy + 96) + _link(ox + 22, oy + 96, ox + 22, oy + 26)
            + _link(ox + 138, oy + 96, ox + 138, oy + 26) + _link(ox + 22, oy + 26, ox + 138, oy + 26)
            + _link(ox + 84, oy + 26, ox + 84, oy + 66) + _gripper(ox + 84, oy + 70)
            + _slide(ox + 84, oy + 26, 18, 9) + _slide(ox + 84, oy + 48, 9, 16))


def _delta(ox, oy) -> str:
    return (_ground(ox + 10, ox + 150, oy + 96) + _base(ox + 40, oy + 16, 80, 8)
            + _link(ox + 52, oy + 24, ox + 46, oy + 50) + _link(ox + 46, oy + 50, ox + 72, oy + 74)
            + _link(ox + 108, oy + 24, ox + 114, oy + 50) + _link(ox + 114, oy + 50, ox + 88, oy + 74)
            + _link(ox + 72, oy + 74, ox + 88, oy + 74) + _gripper(ox + 80, oy + 76)
            + _turn(ox + 52, oy + 24) + _turn(ox + 108, oy + 24) + _turn(ox + 46, oy + 50) + _turn(ox + 114, oy + 50))


def kinds_html(lang: str) -> str:
    """Four kinds of industrial robot from the side, in a grid of two by two."""
    w = IDEA_TEXT[_lang(lang)]
    body = ""
    for (ox, oy), draw, name in (((0, 0), _arm, "arm"), ((170, 0), _scara, "scara"), ((0, 122), _gantry, "gantry"),
                                 ((170, 122), _delta, "delta")):
        body += draw(ox, oy) + _text(ox + 80, oy + 114, w[name], 12, "ink", "middle", "600")
    return _svg(330, 244, w["kinds_alt"], body) + _note(w["kinds_key"])


def _rack(x, y, w_, h_) -> str:
    return (f'<rect x="{x}" y="{y}" width="{w_}" height="{h_}" style="fill:var(--ea-line);stroke:var(--ea-ink-3);'
            f'stroke-width:0.8"/>')


def _order_shelf(x, y) -> str:
    return f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" style="fill:var(--ea-ink-2)"/>'


def _picker(x, y) -> str:
    """The picker: a dot with a short line for the way it faces."""
    return (f'<circle cx="{x}" cy="{y}" r="5" style="fill:var(--ea-ink)"/>'
            f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - 10}" style="stroke:var(--ea-ink);stroke-width:2"/>')


def warehouse_html(lang: str) -> str:
    """The same warehouse twice from above: a picker who walks to the shelves, and robots that bring them."""
    w = IDEA_TEXT[_lang(lang)]
    body = ""
    # left: aisles every 28 px, racks between them, the walk along the front and into two aisles
    for k in range(5):
        body += _rack(14 + 28 * k, 14, 16, 104)
    front = 132
    walk = [(16, front), (36, front), (36, 40), (36, front), (92, front), (92, 64), (92, front), (16, front)]
    path = " ".join(f"{x},{y}" for x, y in walk)
    body += (f'<polyline points="{path}" style="fill:none;stroke:var(--ea-ink);stroke-width:1.8;'
             f'stroke-linejoin:round"/>')
    body += _order_shelf(46, 40) + _order_shelf(102, 64) + _picker(16, front)
    body += _text(80, 158, w["walk"], 12, "ink", "middle", "600")
    # right: racks packed close, robots carry two shelves to the station
    for r in range(3):
        for c in range(5):
            body += _rack(186 + 26 * c, 14 + 26 * r, 20, 20)
    body += _order_shelf(196, 24) + _order_shelf(274, 50)
    body += _arrow(196, 32, 236, 118) + _arrow(274, 58, 252, 118)
    body += _picker(244, 140)
    body += _text(250, 158, w["bring"], 12, "ink", "middle", "600")
    return _svg(330, 166, w["store_alt"], body) + _note(w["store_key"])


# --- the slider: how long one robot takes to fetch a shelf and bring it back -------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "{t} s a trip", "x": "seconds a trip", "y": "picks an hour",
           "alt": "Picks an hour at a station with 20 robots and a picker who takes 6 s an item, for trips of 60 to 240 s; the line is solid up to {t} s.",
           "key": "Solid: picks an hour up to the trip of the slider. Dashed: longer trips. Gray line: 600, all the picker can take.",
           "busy": "**{t} s** a trip: 20 robots bring {s} shelves an hour, and the picker can take 600 items an hour. The picker takes 600 and never waits.",
           "waits": "**{t} s** a trip: 20 robots bring {s} shelves an hour, and the picker can take 600 items an hour. The picker takes {s} and waits for shelves {w}% of the time."},
    "nl": {"title": "{t} s per rit", "x": "seconden per rit", "y": "picks per uur",
           "alt": "Picks per uur op een station met 20 robots en een orderpicker van 6 s per item, voor ritten van 60 tot 240 s; de lijn is doorgetrokken tot {t} s.",
           "key": "Doorgetrokken: picks per uur tot de rit van de schuif. Gestreept: langere ritten. Grijze lijn: 600, het hoogste aantal van de orderpicker.",
           "busy": "**{t} s** per rit: 20 robots brengen {s} schappen per uur, en de orderpicker kan 600 items per uur pakken. De orderpicker pakt er 600 en wacht nooit.",
           "waits": "**{t} s** per rit: 20 robots brengen {s} schappen per uur, en de orderpicker kan 600 items per uur pakken. De orderpicker pakt er {s} en wacht {w}% van de tijd op schappen."},
}

_ALL_TRIPS = list(range(TRIPS[0], TRIPS[-1] + 1, 5))


def _trip(t) -> int:
    """The nearest stop of the slider; text, NaN and the like start over at the first stop."""
    try:
        t = float(t)
    except (TypeError, ValueError, OverflowError):
        t = START_TRIP
    if not math.isfinite(t):
        t = START_TRIP
    return min(TRIPS, key=lambda s: abs(s - t))


def trip_said(t, lang: str) -> str:
    t = _trip(t)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    shelves = STATION_ROBOTS * 3600 / t
    picker = 3600 / PICK
    if shelves >= picker:
        return w["busy"].format(t=t, s=num(shelves, lang, 0))
    return w["waits"].format(t=t, s=num(shelves, lang, 0), w=num(100 * (1 - shelves / picker), lang, 0))


def trip_frame(t, lang: str) -> tuple:
    t = _trip(t)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    rates = [station_rate(STATION_ROBOTS, s) for s in _ALL_TRIPS]
    upto = [s for s in _ALL_TRIPS if s <= t]
    p = chart.Panel(x=(TRIPS[0], TRIPS[-1]), y=(0.0, 800.0), title=w["title"].format(t=t), xlabel=w["x"],
                    ylabel=w["y"], xticks=[60, 120, 180, 240], yticks=[0, 200, 400, 600, 800])
    p.line([TRIPS[0], TRIPS[-1]], [3600 / PICK, 3600 / PICK], role="ink-3", width=0.8)
    p.line(_ALL_TRIPS, rates, role="ink-3", width=1.4, dashed=True)
    p.line(upto, rates[:len(upto)], role="ink", width=2.0)
    p.points([t], [station_rate(STATION_ROBOTS, t)], role="ink", r=4.5)
    body = _plot([p], w["alt"].format(t=t), lang, height=230) + _note(w["key"])
    return body, trip_said(t, lang)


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
    if not isinstance(v, (int, float)) or isinstance(v, bool):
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


def _shown(xs: list, low: float, high: float) -> list:
    """Numbers held inside the panel, so an odd answer still draws inside the picture."""
    return [min(max(float(x), low), high) for x in xs]



PICTURE_TEXT = {
    "en": {
        "fits": {
            "title": "Your robots for the job",
            "head": "The five robots of `ROBOTS` against `JOB`: a number in gray falls short of the job. The column “fits” is right; the column “yours” is your list (blue), with a mistake in purple.",
            "none": "Your function gives no list of names yet: your pick shows here when it does.",
            "odd": "Your `fits` gives {got}, and the job needs a list of names, such as `[\"cobot\"]`.",
            "same": "Your `fits` keeps {names}: they reach 0.6 m, lift 5 kg and stand on 4 m² of floor. The arm and the gantry lift more, and their fenced cells take 12 and 15 m².",
            "other": "Your `fits` gives {mine}, and the robots that meet all three numbers of the job are {right}.",
            "cols": ("robot", "reach", "payload", "floor", "fits", "yours"), "job": "job",
        },
        "per_hour": {
            "title": "Your parts an hour",
            "head": "The cycle time of each cell of `LINE` (bars), and the time between two parts that your answer means (blue): 3600 divided by your parts an hour.",
            "none": "Your function gives no number yet: the line shows here when it does.",
            "odd": "Your `per_hour` gives {got}, and the line needs a number of parts an hour.",
            "same": "Your `per_hour` gives 60 parts an hour: one part every 60 s, the cycle time of cell 2, the slowest. The other cells wait for cell 2 for part of every cycle.",
            "other": "Your `per_hour` gives {mine} parts an hour: one part every {c} s. The line makes 60 an hour: one part every 60 s, as fast as its slowest cell.",
            "x": "cell", "y": "seconds", "yours": "yours",
        },
        "walked": {
            "title": "Your walk through the warehouse",
            "head": "The warehouse from above, with the station at the bottom left and the four shelves of `ORDER` (dark). The line is the walk; below it, its length and the length your `walked` gives (blue).",
            "none": "Your function gives no number yet: your length shows here when it does.",
            "odd": "Your `walked` gives {got}, and the walk needs a number of meters.",
            "same": "Your `walked` gives 114 m: 52 m along the front to the aisle at 26 m and back, and 62 m into the four aisles and out again.",
            "other": "Your `walked` gives {mine} m, and the walk on the map is 114 m long.",
            "walk": "the walk", "yours": "yours",
        },
    },
    "nl": {
        "fits": {
            "title": "Jouw robots voor de klus",
            "head": "De vijf robots van `ROBOTS` naast `JOB`: een getal in grijs voldoet niet aan de klus. De kolom “past” is goed; de kolom “jij” is je lijst (blauw), met een fout in paars.",
            "none": "Je functie geeft nog geen lijst namen: je keuze verschijnt hier zodra je functie dat doet.",
            "odd": "Je `fits` geeft {got}, en de klus heeft een lijst namen nodig, zoals `[\"cobot\"]`.",
            "same": "Je `fits` houdt {names}: genoeg bereik voor 0,6 m, genoeg kracht voor 5 kg, en plek genoeg op 4 m² vloer. De arm en het portaal tillen meer, en nemen met een hek eromheen 12 en 15 m² vloer in.",
            "other": "Je `fits` geeft {mine}, en de robots met alle drie de getallen van de klus zijn {right}.",
            "cols": ("robot", "bereik", "last", "vloer", "past", "jij"), "job": "klus",
        },
        "per_hour": {
            "title": "Jouw onderdelen per uur",
            "head": "De cyclustijd van elke cel van `LINE` (balken), en de tijd tussen twee onderdelen volgens je antwoord (blauw): 3600 gedeeld door je onderdelen per uur.",
            "none": "Je functie geeft nog geen getal: de lijn verschijnt hier zodra je functie dat doet.",
            "odd": "Je `per_hour` geeft {got}, en de lijn heeft een aantal onderdelen per uur nodig.",
            "same": "Je `per_hour` geeft 60 onderdelen per uur: elke 60 s één onderdeel, de cyclustijd van cel 2, de traagste. De andere cellen wachten in elke cyclus een deel van de tijd op cel 2.",
            "other": "Je `per_hour` geeft {mine} onderdelen per uur: elke {c} s één onderdeel. De lijn maakt er 60 per uur: elke 60 s één, zo snel als de traagste cel.",
            "x": "cel", "y": "seconden", "yours": "jij",
        },
        "walked": {
            "title": "Jouw route door het magazijn",
            "head": "Het magazijn van bovenaf, met het station linksonder en de vier schappen van `ORDER` (donker). De lijn is de looproute; daaronder de lengte van de route en de lengte volgens jouw `walked` (blauw).",
            "none": "Je functie geeft nog geen getal: je lengte verschijnt hier zodra je functie dat doet.",
            "odd": "Je `walked` geeft {got}, en de route heeft een aantal meters nodig.",
            "same": "Je `walked` geeft 114 m: 52 m langs de voorkant naar de gang op 26 m en terug, en 62 m de vier gangen in en weer uit.",
            "other": "Je `walked` geeft {mine} m, en de route op de kaart is 114 m lang.",
            "walk": "de route", "yours": "jij",
        },
    },
}


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _names(names: list, lang: str) -> str:
    """`scara` and `cobot`, or `scara`, `delta` and `cobot`; nothing as an empty list."""
    if not names:
        return "`[]`"
    parts = [f"`{n}`" for n in names]
    word = " en " if lang == "nl" else " and "
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + word + parts[-1]


def _strings(v) -> bool:
    return isinstance(v, list) and all(isinstance(x, str) for x in v)


def _unit(x: float, unit: str, lang: str) -> str:
    return f"{num(x, lang)} {unit}"


def fits_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["fits"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn([dict(r) for r in ROBOTS], dict(JOB)))
    if _failed(mine):
        return _empty(w)
    if not _strings(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    right = fits(ROBOTS, JOB)
    xs = (6, 112, 166, 220, 268, 306)
    rows = 2 + len(ROBOTS)
    body = ""
    for x, col in zip(xs, w["cols"]):
        body += _text(x, 16, col, 11, "ink-3", "start" if x == xs[0] else "middle", "600")
    body += f'<line x1="2" y1="23" x2="328" y2="23" style="stroke:var(--ea-line);stroke-width:1"/>'
    keys = (("reach", "m", ">="), ("payload", "kg", ">="), ("floor", "m²", "<="))
    y = 40
    body += _text(xs[0], y, w["job"], 12, "ink", "start", "600")
    for x, (key, unit, how) in zip(xs[1:4], keys):
        body += _text(x, y, ("≥ " if how == ">=" else "≤ ") + _unit(JOB[key], unit, lang), 12, "ink", "middle", "600")
    for k, robot in enumerate(ROBOTS):
        y = 62 + 21 * k
        body += (f'<text x="{xs[0]}" y="{y}" style="font-size:12px;fill:var(--ea-ink);font-family:var(--ea-font-code)">'
                 f'{html.escape(robot["name"])}</text>')
        for x, (key, unit, how) in zip(xs[1:4], keys):
            ok = robot[key] >= JOB[key] if how == ">=" else robot[key] <= JOB[key]
            body += _text(x, y, _unit(robot[key], unit, lang), 12, "ink" if ok else "ink-3", "middle")
        fit_, chose = robot["name"] in right, robot["name"] in mine
        body += _text(xs[4], y, "✓" if fit_ else "–", 13, "ink", "middle", "600")
        role = "pred" if chose == fit_ else "loss"
        body += _text(xs[5], y, "✓" if chose else "–", 13, role, "middle", "600")
    svg = _svg(330, 62 + 21 * len(ROBOTS) - 8, w["head"], body)
    text_ = (w["same"].format(names=_names(right, lang)) if same_value(mine, right)
             else w["other"].format(mine=show_value(mine), right=_names(right, lang)))
    return yours.figure(w["title"], _note(w["head"]) + svg + _note(text_), alt=w["head"])


def per_hour_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["per_hour"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(list(LINE)))
    if _failed(mine):
        return _empty(w)
    if not _number(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    n = len(LINE)
    top = 80.0
    p = chart.Panel(x=(0.4, n + 0.6), y=(0.0, top), title=None, xlabel=w["x"], ylabel=w["y"],
                    xticks=list(range(1, n + 1)), yticks=[0, 20, 40, 60, 80])
    slowest = max(LINE)
    for k, c in enumerate(LINE):
        p.rect(k + 1 - 0.32, 0.0, k + 1 + 0.32, c, role="ink" if c == slowest else "ink-3", solid=c == slowest)
    every = 3600 / mine if mine > 0 else math.inf
    shown = min(max(every, 0.0), top) if math.isfinite(every) else top
    p.line([0.4, n + 0.6], [shown, shown], role="pred", width=2.0)
    p.text(n + 0.55, min(shown + 4, top - 2), w["yours"], role="pred", anchor="end")
    want = per_hour(LINE)
    text_ = (w["same"] if same_value(mine, want)
             else w["other"].format(mine=num(mine, lang, 1),
                                    c=num(every, lang, 1) if math.isfinite(every) else "∞"))
    return yours.figure(w["title"], _note(w["head"]) + _plot([p], w["head"], lang, height=210) + _note(text_),
                        alt=w["head"])


_SCALE = 10.0      # px a meter on the map
_LEFT = 12.0       # px left of x = 0
_FRONT = 166.0     # px of the front aisle, depth 0


def _map(x: float, depth: float) -> tuple:
    return round(_LEFT + _SCALE * x, 1), round(_FRONT - 9.6 * depth, 1)


def _route(picks) -> list:
    """The walk on the map: along the front, into each aisle with a shelf and out, and back to the station."""
    out = [(0, 0)]
    for x, depth in sorted(picks):
        out += [(x, 0), (x, depth), (x, 0)]
    return out + [(0, 0)]


def walked_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["walked"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn([tuple(p) for p in ORDER]))
    if _failed(mine):
        return _empty(w)
    if not _number(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    body = ""
    for a in AISLES:
        x0, y0 = _map(a + 0.6, DEPTH)
        x1, y1 = _map(a + 2.4, 1)
        if a + 2.4 <= 31:
            body += _rack(x0, y0, round(x1 - x0, 1), round(y1 - y0, 1))
    first = _map(AISLES[0] - 2.4, DEPTH)
    body += _rack(first[0], first[1], round(1.8 * _SCALE, 1), round(9.6 * (DEPTH - 1), 1))
    for x, depth in ORDER:
        sx, sy = _map(x + 0.9, depth)
        body += _order_shelf(sx, sy)
    pts = " ".join(f"{a},{b}" for a, b in (_map(x, d) for x, d in _route(ORDER)))
    body += (f'<polyline points="{pts}" style="fill:none;stroke:var(--ea-ink);stroke-width:1.8;'
             f'stroke-linejoin:round"/>')
    sx, sy = _map(0, 0)
    body += _picker(sx, sy)
    want = walked(ORDER)
    full = 150.0
    for k, (value, label, role) in enumerate(((want, w["walk"], "ink"), (mine, w["yours"], "pred"))):
        y = 192 + 22 * k
        length = 200 * min(max(value, 0.0), full) / full
        body += _text(4, y + 4, label, 11, "ink-2")
        body += (f'<rect x="64" y="{y - 6}" width="{round(length, 1)}" height="12" '
                 f'style="fill:var(--ea-{role})"/>')
        body += _text(326, y + 4, f"{num(value, lang, 1)} m", 11, role, "end")
    svg = _svg(330, 222, w["head"], body)
    text_ = w["same"] if same_value(mine, want) else w["other"].format(mine=num(mine, lang, 1))
    return yours.figure(w["title"], _note(w["head"]) + svg + _note(text_), alt=w["head"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["fits", "per_hour", "walked", "amr"]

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
    if isinstance(v, int):
        out = str(v)
        return out if len(out) <= 20 else out[:20] + "…"
    out = repr(round(v, 7) + 0.0) if abs(v) < 1e15 else f"{v:g}"
    return "0.0" if out == "-0.0" else out


def _runs(v: list) -> list:
    """The list as runs of equal numbers: [1.0, 1.0, 1.0, 0.0] gives [(1.0, 3), (0.0, 1)]."""
    out = []
    for x in v:
        if out and _number(x) and _number(out[-1][0]) and x == out[-1][0]:
            out[-1] = (x, out[-1][1] + 1)
        else:
            out.append((x, 1))
    return out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it, numbers rounded to seven decimals, and in a list to four; a long list with its
    first three and its last three items."""
    if depth > 4:
        return "…"
    if isinstance(v, (Named, NamedDict)):
        return v.name
    if isinstance(v, str):
        out = '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
        return out if len(out) <= 60 else out[:60] + "…"
    if isinstance(v, bool) or v is None:
        return "None" if v is None else repr(bool(v))
    if isinstance(v, int):
        return _short(v)
    if isinstance(v, float):
        return _short(v) if math.isfinite(v) else repr(v)
    if isinstance(v, tuple):
        inner = ", ".join(_code(x, depth + 1) for x in v[:8])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, dict):
        items = [f"{_code(k, depth + 1)}: {_code(x, depth + 1)}" for k, x in list(v.items())[:6]]
        return "{" + ", ".join(items) + (", …" if len(v) > 6 else "") + "}"
    if isinstance(v, list):
        items = [_code(round(x, 4) if isinstance(x, float) and math.isfinite(x) else x, depth + 1) for x in v]
        return "[" + ", ".join(items if len(v) <= 6 else items[:3] + ["…"] + items[-3:]) + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `["scara", "cobot"]`, `60.0`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _divide_by_list(e) -> bool:
    """The whole list where one cycle time belongs: `3600 / cycles`."""
    return isinstance(e, TypeError) and "unsupported operand" in str(e) and "'list'" in str(e)


# exercise 1: fits, the robots that meet a job's reach, payload and floor

FITS_CASES = [(ROBOTS, JOB), (ROBOTS, {"reach": 0.5, "payload": 2, "floor": 6}),
              (ROBOTS, {"reach": 1.5, "payload": 20, "floor": 20}), (ROBOTS, {"reach": 3.0, "payload": 1, "floor": 100}),
              (ROBOTS, {"reach": 0.9, "payload": 10, "floor": 2}),
              (Named([{"name": "big", "reach": 3.0, "payload": 100, "floor": 30},
                      {"name": "small", "reach": 0.7, "payload": 5, "floor": 1}], "TWO"), JOB)]
_F_START = ("def fits(robots, job):\n"
            "    # robots: a dict for each robot; job: the reach (m) and payload (kg) it needs, the floor (m²) it has\n"
            "    names = []\n"
            "    for robot in robots:\n"
            "        if robot[\"reach\"] >= job[\"reach\"]:\n"
            "            if ...:\n"
            "                if ...:\n"
            "                    names.append(robot[\"name\"])\n"
            "    return names\n")


def _f(payload: str = 'robot["payload"] >= job["payload"]', floor: str = 'robot["floor"] <= job["floor"]') -> str:
    return _F_START.replace("            if ...:\n", f"            if {payload}:\n", 1).replace(
        "                if ...:\n", f"                if {floor}:\n", 1)


_F = _f()
_F_FLOOR_UP = _f(floor='robot["floor"] >= job["floor"]')
_F_STRICT = _f(floor='robot["floor"] < job["floor"]')
_F_PAY_DOWN = _f(payload='robot["payload"] <= job["payload"]')


# exercise 2: per_hour, the parts an hour of a line of cells

PER_HOUR_CASES = [(LINE,), ([30],), ([12, 12, 12],), ([20, 90, 30],), ([7.5, 6],), ([60, 45],), ([36, 72, 72, 18],)]
_PH_START = ("def per_hour(cycles):\n"
             "    # cycles: the cycle time of each cell of the line, in seconds\n"
             "    slowest = ...\n"
             "    return ... / slowest\n")


def _ph(slowest: str = "max(cycles)", hour: str = "3600") -> str:
    return _PH_START.replace("    slowest = ...\n", f"    slowest = {slowest}\n", 1).replace(
        "    return ... / slowest\n", f"    return {hour} / slowest\n", 1)


_PH = _ph()
_PH_SUM = _ph(slowest="sum(cycles)")
_PH_MIN = _ph(slowest="min(cycles)")
_PH_MEAN = _ph(slowest="sum(cycles) / len(cycles)")
_PH_MINUTE = _ph(hour="60")
_PH_LIST = _ph(slowest="cycles")


# exercise 3: walked, the meters a picker walks for one order

WALKED_CASES = [(ORDER,), ([(2, 3)],), ([(2, 15)],), ([(8, 10), (20, 5), (14, 2)],), ([(2.5, 1.5), (4, 14.5)],),
                ([(29, 15)],), ([(2, 1), (5, 2), (8, 3), (11, 4), (14, 5), (17, 6)],)]
_W_START = ("def walked(picks):\n"
            "    # picks: the shelves of one order, (x, depth) in meters, one shelf in each aisle\n"
            "    far = 0\n"
            "    meters = 0\n"
            "    for x, depth in picks:\n"
            "        far = max(far, x)\n"
            "        meters = meters + ...\n"
            "    return meters + ...\n")


def _w(aisle: str = "2 * depth", front: str = "2 * far") -> str:
    return _W_START.replace("        meters = meters + ...\n", f"        meters = meters + {aisle}\n", 1).replace(
        "    return meters + ...\n", f"    return meters + {front}\n", 1)


_W = _w()
_W_ONCE_DEPTH = _w(aisle="depth")
_W_ONCE_FAR = _w(front="far")
_W_LAST = _w(front="2 * x")
_W_EACH = _w(aisle="2 * x + 2 * depth", front="0")


EXERCISES = {
    "fits": FunctionBox(
        name="fits",
        picture=fits_picture,
        function="fits",
        names={},
        start=_F_START,
        solution=_F,
        show=show_value,
        compare=same_value,
        visible=FITS_CASES[:1],
        hidden=FITS_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("floor-up", wrong=_F_FLOOR_UP,
                    en="`{call}` gives {got}, and it should give {want}: you keep robots whose cell takes at least the floor of the job. The job has 4 m² of floor: may a robot cell take more?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt robots met een cel van minstens de vloer van de klus. De klus heeft 4 m² vloer: mag een robotcel meer innemen?"),
            Mistake("floor-strict", wrong=_F_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: you leave out the robot whose cell takes exactly the 4 m² of the job. A cell of 4 m² fits on 4 m² of floor: which comparison keeps it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je laat de robot weg met een cel van precies de 4 m² van de klus. Een cel van 4 m² past op 4 m² vloer: welke vergelijking houdt de robot?"),
            Mistake("payload-down", wrong=_F_PAY_DOWN,
                    en="`{call}` gives {got}, and it should give {want}: you keep robots that lift at most the payload of the job. Parts of 5 kg need a robot that lifts at least 5 kg: which way does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt robots met een last van hoogstens de last van de klus. Onderdelen van 5 kg vragen om een robot voor minstens 5 kg: welke kant op gaat de vergelijking?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the payload of the robot and the floor of its cell, each against the job.",
                      "nl": "Vervang de twee keer `...`: de last van de robot en de vloer van de robotcel, elk naast de klus."},
            "arguments": {"en": "The check calls `{call}`, with a list of robots and a job, and the `def` line of your function has another number of names between its parentheses. Can you keep `(robots, job)`?",
                          "nl": "De check roept `{call}` aan, met een lijst robots en een klus, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(robots, job)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a robot need to lift at least the payload of the job, and may its cell take at most the floor of the job?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Moet een robot minstens de last van de klus tillen, en mag de robotcel hoogstens de vloer van de klus innemen?"},
            "almost": {"en": "Right for `JOB`. But `{call}` gives {got}, and it should give {want}. Does your function use the `robots` and `job` it gets?",
                       "nl": "Goed voor `JOB`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `robots` en `job` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of names. Does it still end with `return names`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst namen zijn. Eindigt je functie nog met `return names`?"},
            "correct": {"en": "Right: the SCARA robot and the cobot reach 0.6 m, lift 5 kg or more, and take at most 4 m² of floor. The arm and the gantry are strong enough, but need a fenced cell of 12 and 15 m²; the delta robot reaches too little. The check also tried jobs where a number is exactly the robot's own, a job no robot meets, a heavy job, and another list of robots.",
                        "nl": "Goed: de SCARA-robot en de cobot reiken 0,6 m, tillen 5 kg of meer, en nemen hoogstens 4 m² vloer in. De arm en het portaal zijn sterk genoeg, maar hebben een cel met een hek van 12 en 15 m² nodig; de deltarobot reikt niet ver genoeg. De check probeerde ook klussen met een getal precies gelijk aan het getal van een robot, een klus zonder passende robot, een zware klus, en een andere lijst robots."},
        },
    ),
    "per_hour": FunctionBox(
        name="per_hour",
        picture=per_hour_picture,
        function="per_hour",
        names={},
        start=_PH_START,
        solution=_PH,
        show=show_value,
        compare=same_value,
        visible=PER_HOUR_CASES[:1],
        hidden=PER_HOUR_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("whole-list", error=_divide_by_list,
                    en="With `{call}`, your function stops: you divide by the whole list `cycles`, and Python cannot divide by a list. Which one number of the list decides how often a part comes out?",
                    nl="Met `{call}` stopt je functie: je deelt door de hele lijst `cycles`, en Python kan niet door een lijst delen. Welk getal uit de lijst bepaalt hoe vaak er een onderdeel uit komt?"),
            Mistake("sum", wrong=_PH_SUM,
                    en="`{call}` gives {got}, and it should give {want}: you divide by the sum of the cycle times. That is how long one part takes to go through the whole line; the cells work at the same time, each on a part of its own. How often does a part come out at the end?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt door de som van de cyclustijden. Zo lang doet één onderdeel over de hele lijn; de cellen werken tegelijk, elk aan een eigen onderdeel. Hoe vaak komt er aan het eind een onderdeel uit?"),
            Mistake("min", wrong=_PH_MIN,
                    en="`{call}` gives {got}, and it should give {want}: you divide by the shortest cycle time. The fastest cell waits for the others: which cell decides how often a part comes out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt door de kortste cyclustijd. De snelste cel wacht op de andere cellen: welke cel bepaalt hoe vaak er een onderdeel uit komt?"),
            Mistake("mean", wrong=_PH_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: you divide by the mean cycle time. A part leaves a cell only when that cell is done with it: which cell holds the others up?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt door de gemiddelde cyclustijd. Een onderdeel gaat pas verder als de cel klaar is: welke cel houdt de andere cellen op?"),
            Mistake("minute", wrong=_PH_MINUTE,
                    en="`{call}` gives {got}, and it should give {want}: you give the parts a minute, 60 divided by the cycle time. How many seconds does an hour have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft de onderdelen per minuut, 60 gedeeld door de cyclustijd. Hoeveel seconden heeft een uur?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the cycle time that decides, and the seconds in an hour.",
                      "nl": "Vervang de twee keer `...`: de cyclustijd van de traagste cel, en de seconden in een uur."},
            "arguments": {"en": "The check calls `{call}`, with one list of cycle times, and the `def` line of your function has another number of names between its parentheses. Can you keep `(cycles)`?",
                          "nl": "De check roept `{call}` aan, met één lijst cyclustijden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(cycles)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you divide the seconds of an hour by the cycle time of the slowest cell?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deel je de seconden van een uur door de cyclustijd van de traagste cel?"},
            "almost": {"en": "Right for `LINE`. But `{call}` gives {got}, and it should give {want}. Does your function use the `cycles` it gets?",
                       "nl": "Goed voor `LINE`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `cycles` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number of parts an hour. Does it still end with a `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een aantal onderdelen per uur zijn. Eindigt je functie nog met een `return`-regel?"},
            "correct": {"en": "Right: cell 2 needs 60 s for each part, so one part comes out every 60 s, 3600 / 60 = 60 an hour, though the four cells together take 195 s for one part. The check also tried a line of one cell, three equal cells, a slow cell in the middle, cycle times with decimals, the slowest cell at the front, and two slowest cells.",
                        "nl": "Goed: cel 2 doet 60 s over elk onderdeel, en elke 60 s komt er één onderdeel uit, 3600 / 60 = 60 per uur, al doen de vier cellen samen 195 s over één onderdeel. De check probeerde ook een lijn van één cel, drie gelijke cellen, een trage cel in het midden, cyclustijden met decimalen, de traagste cel vooraan, en twee traagste cellen."},
        },
    ),
    "walked": FunctionBox(
        name="walked",
        picture=walked_picture,
        function="walked",
        names={},
        start=_W_START,
        solution=_W,
        show=show_value,
        compare=same_value,
        visible=WALKED_CASES[:1],
        hidden=WALKED_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("once-depth", wrong=_W_ONCE_DEPTH,
                    en="`{call}` gives {got}, and it should give {want}: you count each aisle once, `depth`. The picker walks into the aisle to the shelf and comes back out the same way: how many times `depth` is that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt elke gang één keer, `depth`. De orderpicker loopt de gang in naar het schap en langs dezelfde weg terug: hoeveel keer `depth` is dat?"),
            Mistake("once-far", wrong=_W_ONCE_FAR,
                    en="`{call}` gives {got}, and it should give {want}: you count the front once, `far`. The picker walks to the farthest aisle and back to the station: how far is that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de voorkant één keer, `far`. De orderpicker loopt naar de verste gang en terug naar het station: hoe ver is dat?"),
            Mistake("last-aisle", wrong=_W_LAST,
                    en="`{call}` gives {got}, and it should give {want}: you use `x`, the aisle of the last shelf of the list. The shelves of `ORDER` do not come in the order of the aisles: which name holds the farthest aisle?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gebruikt `x`, de gang van het laatste schap van de lijst. De schappen van `ORDER` staan niet op volgorde van de gangen: welke naam bevat de verste gang?"),
            Mistake("each", wrong=_W_EACH,
                    en="`{call}` gives {got}, and it should give {want}: the picker walks back to the station after every shelf, `2 * x` for each shelf. The picker takes all four items in one walk: which part of the walk goes in the loop, and which comes once at the end?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de orderpicker loopt na elk schap terug naar het station, `2 * x` voor elk schap. De orderpicker pakt alle vier de items in één ronde: welk deel van de route hoort in de loop, en welk deel komt één keer aan het eind?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the meters into one aisle and out again, and the meters along the front.",
                      "nl": "Vervang de twee keer `...`: de meters een gang in en weer uit, en de meters langs de voorkant."},
            "arguments": {"en": "The check calls `{call}`, with one list of shelves, and the `def` line of your function has another number of names between its parentheses. Can you keep `(picks)`?",
                          "nl": "De check roept `{call}` aan, met één lijst schappen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(picks)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each aisle add the way in and the way out, and the front the way to the farthest aisle and back?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke gang de weg erin en de weg eruit, en de voorkant de weg naar de verste gang en terug?"},
            "almost": {"en": "Right for `ORDER`. But `{call}` gives {got}, and it should give {want}. Does your function use the `picks` it gets?",
                       "nl": "Goed voor `ORDER`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `picks` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number of meters. Does it still end with a `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een aantal meters zijn. Eindigt je functie nog met een `return`-regel?"},
            "correct": {"en": "Right: 2 × 26 = 52 m along the front, and 2 × (12 + 9 + 6 + 4) = 62 m into the aisles and out, 114 m for four items. At 1.2 m/s, that is more than a minute and a half of walking for one order. The check also tried an order of one shelf, a shelf at the back of the first aisle, shelves out of the order of the aisles, depths with decimals, the farthest corner, and an order of six shelves.",
                        "nl": "Goed: 2 × 26 = 52 m langs de voorkant, en 2 × (12 + 9 + 6 + 4) = 62 m de gangen in en uit, 114 m voor vier items. Bij 1,2 m/s is dat meer dan anderhalve minuut lopen voor één order. De check probeerde ook een order van één schap, een schap achterin de eerste gang, schappen niet op volgorde van de gangen, diepten met decimalen, de verste hoek, en een order van zes schappen."},
        },
    ),
}

CASES = [
    ("fits", _F_START, "empty", None),
    ("fits", _F, "correct", None),
    ("fits", _F_FLOOR_UP, "wrong", "floor-up"),
    ("fits", _F_STRICT, "wrong", "floor-strict"),
    ("fits", _F_PAY_DOWN, "wrong", "payload-down"),
    ("fits", _f(floor="..."), "wrong", "dots-left"),
    ("fits", "def fits(robots, job):\n"
             "    return [r[\"name\"] for r in robots if r[\"reach\"] >= job[\"reach\"]\n"
             "            and r[\"payload\"] >= job[\"payload\"] and r[\"floor\"] <= job[\"floor\"]]\n", "correct", None),
    ("fits", "def fits(robots, job):\n    return [\"scara\", \"cobot\"]\n", "almost", None),
    ("per_hour", _PH_START, "empty", None),
    ("per_hour", _PH, "correct", None),
    ("per_hour", _PH_LIST, "error", "whole-list"),
    ("per_hour", _PH_SUM, "wrong", "sum"),
    ("per_hour", _PH_MIN, "wrong", "min"),
    ("per_hour", _PH_MEAN, "wrong", "mean"),
    ("per_hour", _PH_MINUTE, "wrong", "minute"),
    ("per_hour", _ph(hour="..."), "wrong", "dots-left"),
    ("per_hour", "def per_hour(cycles):\n    return 60 * 60 / max(cycles)\n", "correct", None),
    ("per_hour", "def per_hour(cycles):\n    return 60.0\n", "almost", None),
    ("walked", _W_START, "empty", None),
    ("walked", _W, "correct", None),
    ("walked", _W_ONCE_DEPTH, "wrong", "once-depth"),
    ("walked", _W_ONCE_FAR, "wrong", "once-far"),
    ("walked", _W_LAST, "wrong", "last-aisle"),
    ("walked", _W_EACH, "wrong", "each"),
    ("walked", _w(front="..."), "wrong", "dots-left"),
    ("walked", "def walked(picks):\n"
               "    far = max([x for x, depth in picks] + [0])\n"
               "    return 2 * far + 2 * sum(depth for x, depth in picks)\n", "correct", None),
    ("walked", "def walked(picks):\n    return 114\n", "almost", None),
]
