# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-robots-everywhere: robots outside the factory, in hospitals, on farms and in homes.
A robot vacuum cleans a room of cells. One drives in lanes, back and forth (lanes); another drives straight until it
bumps into a wall and then turns to a random new heading (bounce). The share of the floor a path has covered after
each step (covered) shows the difference, and so does the number of steps until the share reaches a goal (steps_to).
The figures of the idea, the slider over the steps driven, and the pictures of the learner's work."""
import contextlib
import html
import io
import math
import random

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as BOUNCE. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


# --- the room and the two robots ---------------------------------------------------------------------------------------
# A room of 10 by 8 cells, each about as wide as a robot vacuum, 30 cm: 3 by 2.4 m. A cell is (x, y), with (0, 0) the
# corner where both robots start. One step is one cell long.

WIDTH, DEPTH = 10, 8
SEED = 3          # the bouncing robot of the lesson: the headings it picks at the walls
STEPS = 240       # the steps of BOUNCE, the path the check gives covered
MOST = 400        # the steps the slider goes up to


def lanes(width, depth):
    """The cells of a robot that drives in lanes: along the first row, back along the next, and so on."""
    path = []
    for y in range(depth):
        xs = list(range(width))
        if y % 2 == 1:
            xs = xs[::-1]
        for x in xs:
            path.append((x, y))
    return path


def drive(width, depth, steps, seed=SEED) -> list:
    """Where a robot that bounces at random is after each step: it starts in the middle of cell (0, 0), drives one cell
    a step in a straight line, and at a wall turns to a random heading that keeps it in the room."""
    rng = random.Random(seed)
    x, y, heading = 0.5, 0.5, rng.uniform(0, math.pi / 2)
    out = [(x, y)]
    for _ in range(steps - 1):
        for _try in range(1000):
            if 0 <= x + math.cos(heading) < width and 0 <= y + math.sin(heading) < depth:
                break
            heading = rng.uniform(0, 2 * math.pi)
        else:   # no heading keeps it in the room: it stays where it is
            out.append((x, y))
            continue
        x, y = x + math.cos(heading), y + math.sin(heading)
        out.append((x, y))
    return out


def bounce(width, depth, steps, seed=SEED) -> list:
    """The cells of the robot that bounces at random: the cell under its middle after each step."""
    return [(int(x), int(y)) for x, y in drive(width, depth, steps, seed)]


def covered(path, width, depth):
    """The share of the room's cells a path has driven over, after each step."""
    seen = set()
    shares = []
    for cell in path:
        seen.add(cell)
        shares.append(len(seen) / (width * depth))
    return shares


def steps_to(shares, goal):
    """After how many steps the share first reaches the goal; None when it never does."""
    for i in range(len(shares)):
        if shares[i] >= goal:
            return i + 1
    return None


BOUNCE = Named(bounce(WIDTH, DEPTH, STEPS), "BOUNCE")
LANES = Named(lanes(WIDTH, DEPTH), "LANES")
SHARES = Named(covered(BOUNCE, WIDTH, DEPTH), "SHARES")
LANE_SHARES = Named(covered(LANES, WIDTH, DEPTH), "LANE_SHARES")
GOAL = 0.9

# the worked example: a room of 4 by 3 cells, and 12 steps of each robot
EXAMPLE_ROOM = (4, 3)
EXAMPLE_LANES = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (2, 1), (1, 1), (0, 1), (0, 2), (1, 2), (2, 2), (3, 2)]
EXAMPLE_BOUNCE = [(0, 0), (1, 1), (2, 2), (3, 1), (2, 0), (1, 1), (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (2, 1)]

# the slider: the steps driven
STOPS = tuple(range(10, MOST + 1, 10))
START_STEPS = 40
TRAIL = 30        # the last steps the rooms of the slider draw as a line

# the surgeon's hand and the instrument: 3 cm of hand is 1 cm of instrument, and the tremor is filtered out
SCALE = 3


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    full = covered(bounce(WIDTH, DEPTH, MOST), WIDTH, DEPTH)
    return {"cells": WIDTH * DEPTH, "lanes_done": len(LANES), "lanes_to_goal": steps_to(LANE_SHARES, GOAL),
            "bounce_at_80": round(full[79], 4), "bounce_cells_at_80": round(full[79] * WIDTH * DEPTH),
            "to_goal": steps_to(SHARES, GOAL), "at_240": round(SHARES[-1], 4), "to_all": steps_to(full, 1.0)}


def example_lines() -> list:
    """What the worked example prints: the robot, its steps, the cells it covered and the share."""
    w, d = EXAMPLE_ROOM
    out = []
    for name, path in (("lanes", EXAMPLE_LANES), ("bounce", EXAMPLE_BOUNCE)):
        cells = set(path)
        out.append(f"{name} {len(path)} {len(cells)} {round(len(cells) / (w * d), 2)}")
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


def _pct(share: float, lang: str) -> str:
    return f"{num(100 * share, lang, 0)}%"


# --- a room from above: the cells it covered, the last stretch of its path, and the robot ------------------------------

def _room(ox: float, oy: float, cell: float, width: int, depth: int, cells, points, fill: str = "line",
          line: str = "ink-2", robot: str = "ink") -> str:
    """The room with (0, 0) at the bottom left. `cells` are shaded, `points` (x, y) in cells are the line of the path,
    and the robot is a circle at the last point."""
    w_, h_ = width * cell, depth * cell

    def at(x, y):
        return round(ox + x * cell, 1), round(oy + h_ - y * cell, 1)

    out = (f'<rect x="{ox}" y="{oy}" width="{round(w_, 1)}" height="{round(h_, 1)}" style="fill:var(--ea-page);'
           f'stroke:var(--ea-ink-3);stroke-width:1.2"/>')
    shaded = sorted({(int(x), int(y)) for x, y in cells if 0 <= x < width and 0 <= y < depth})
    if shaded:
        d = "".join(f"M{at(x, y + 1)[0]},{at(x, y + 1)[1]}h{cell}v{cell}h-{cell}z" for x, y in shaded)
        out += f'<path d="{d}" style="fill:var(--ea-{fill})"/>'
    grid = "".join(f"M{at(x, 0)[0]},{oy}v{round(h_, 1)}" for x in range(1, width))
    grid += "".join(f"M{ox},{at(0, y)[1]}h{round(w_, 1)}" for y in range(1, depth))
    if grid:
        out += f'<path d="{grid}" style="fill:none;stroke:var(--ea-ink-3);stroke-width:0.4;stroke-opacity:0.5"/>'
    pts = [at(min(max(x, 0), width), min(max(y, 0), depth)) for x, y in points]
    if len(pts) > 1:
        out += (f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" style="fill:none;stroke:var(--ea-{line});'
                f'stroke-width:1.4;stroke-linejoin:round"/>')
    if pts:
        out += (f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="{round(cell * 0.38, 1)}" style="fill:var(--ea-page);'
                f'stroke:var(--ea-{robot});stroke-width:1.8"/>')
    return out


def _centers(path) -> list:
    return [(x + 0.5, y + 0.5) for x, y in path]


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"rooms_alt": "Two robot vacuums in the same room of 10 by 8 cells, after 80 steps each. The robot in lanes has covered all 80 cells; the robot that bounces at random has covered 52.",
           "lanes": "in lanes", "bounce": "bouncing at random", "of": "{n} of 80 cells",
           "rooms_key": "Gray cells: covered after 80 steps. The line is the path of the robot, from the corner at the bottom left; the circle is where it is now.",
           "hand_alt": "The path of a surgeon's hand, 3 cm long with a small fast tremor, and the path of the instrument, 1 cm long and steady.",
           "hand": "hand: 3 cm, with a tremor", "tool": "instrument: 1 cm",
           "hand_key": "At a scale of 3:1, the instrument moves a third of the way the hand moves, and the console filters out the fast tremor."},
    "nl": {"rooms_alt": "Twee stofzuigrobots in dezelfde kamer van 10 bij 8 cellen, na elk 80 stappen. De robot in banen heeft alle 80 cellen gedaan; de willekeurig botsende robot heeft er 52 gedaan.",
           "lanes": "in banen", "bounce": "willekeurig botsend", "of": "{n} van de 80 cellen",
           "rooms_key": "Grijze cellen: gedaan na 80 stappen. De lijn is de route van de robot, vanuit de hoek linksonder; de cirkel is waar de robot nu is.",
           "hand_alt": "De route van de hand van een chirurg, 3 cm lang met een kleine, snelle trilling, en de route van het instrument, 1 cm lang en rustig.",
           "hand": "hand: 3 cm, met een trilling", "tool": "instrument: 1 cm",
           "hand_key": "Bij een schaal van 3:1 beweegt het instrument een derde van de weg van de hand, en de console filtert de snelle trilling eruit."},
}


def rooms_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    cell = 14
    steps = 80
    lane_path = LANES[:steps]
    bounce_points = drive(WIDTH, DEPTH, steps)
    body = _text(80, 14, w["lanes"], 12, "ink", "middle", "600") + _text(250, 14, w["bounce"], 12, "ink", "middle", "600")
    body += _room(10, 22, cell, WIDTH, DEPTH, lane_path, _centers(lane_path))
    body += _room(180, 22, cell, WIDTH, DEPTH, BOUNCE[:steps], bounce_points)
    body += _text(80, 152, w["of"].format(n=len(set(lane_path))), 12, "ink-2", "middle")
    body += _text(250, 152, w["of"].format(n=len(set(BOUNCE[:steps]))), 12, "ink-2", "middle")
    return _svg(330, 160, w["rooms_alt"], body) + _note(w["rooms_key"])


def _hand(t: float) -> tuple:
    """The surgeon's hand at time t from 0 to 1, in cm: a slow arc of 3 cm, and a small fast tremor."""
    x = 3 * t
    y = 0.6 * math.sin(math.pi * t)
    return x, y + 0.08 * math.sin(2 * math.pi * 14 * t)


def surgery_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    px = 40   # px a cm
    ts = [k / 280 for k in range(281)]
    hand = [_hand(t) for t in ts]
    tool = [(3 * t / SCALE, 0.6 * math.sin(math.pi * t) / SCALE) for t in ts]

    def line(points, ox, oy):
        pts = " ".join(f"{round(ox + px * x, 1)},{round(oy - px * y, 1)}" for x, y in points)
        return f'<polyline points="{pts}" style="fill:none;stroke:var(--ea-ink);stroke-width:1.6;stroke-linejoin:round"/>'

    body = line(hand, 14, 70) + line(tool, 222, 70)
    body += _text(6, 96, w["hand"], 12, "ink-2", "start") + _text(242, 96, w["tool"], 12, "ink-2", "middle")
    # a ruler of 1 cm under each path
    for ox in (14, 222):
        body += (f'<path d="M{ox},{80}h{px}M{ox},{77}v6M{ox + px},{77}v6" style="fill:none;stroke:var(--ea-ink-3);'
                 f'stroke-width:1"/>')
    body += _text(14 + px / 2, 112, "1 cm", 11, "ink-3", "middle") + _text(222 + px / 2, 112, "1 cm", 11, "ink-3", "middle")
    return _svg(330, 118, w["hand_alt"], body) + _note(w["hand_key"])


# --- the slider: the steps the two robots have driven ------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "{t} steps", "x": "steps", "y": "% of the floor covered", "lanes": "lanes", "bounce": "bouncing",
           "alt": "The share of the floor two robot vacuums have covered after up to 400 steps, in lanes and bouncing at random, and the room of each after {t} steps.",
           "key": "Gray line: the robot in lanes. Dark line: the robot that bounces. Solid up to the steps of the slider. In the rooms, the line is the last 30 steps.",
           "during": "**{t} steps**: the robot in lanes has covered {a} of the 80 cells, and the bouncing robot {b}, {p}.",
           "after": "**{t} steps**: the robot in lanes was done after 80 steps; the bouncing robot has covered {b} of the 80 cells, {p}."},
    "nl": {"title": "{t} stappen", "x": "stappen", "y": "% van de vloer gedaan", "lanes": "banen", "bounce": "botsend",
           "alt": "Het deel van de vloer dat twee stofzuigrobots na tot 400 stappen gedaan hebben, in banen en willekeurig botsend, en de kamer van elke robot na {t} stappen.",
           "key": "Grijze lijn: de robot in banen. Donkere lijn: de botsende robot. Doorgetrokken tot de stappen van de schuif. In de kamers is de lijn de laatste 30 stappen.",
           "during": "**{t} stappen**: de robot in banen heeft {a} van de 80 cellen gedaan, en de botsende robot {b}, {p}.",
           "after": "**{t} stappen**: de robot in banen was na 80 stappen klaar; de botsende robot heeft {b} van de 80 cellen gedaan, {p}."},
}


def _steps(t) -> int:
    """The nearest stop of the slider; text, NaN and the like go to the stop the slider starts at."""
    try:
        t = float(t)
    except (TypeError, ValueError, OverflowError):
        t = START_STEPS
    if not math.isfinite(t):
        t = START_STEPS
    return min(STOPS, key=lambda s: abs(s - t))


_FULL = None


def _full() -> tuple:
    """The two robots over all the steps of the slider: the bouncing robot's points and cells, and both shares."""
    global _FULL
    if _FULL is None:
        points = drive(WIDTH, DEPTH, MOST)
        cells = [(int(x), int(y)) for x, y in points]
        lane_shares = covered(LANES, WIDTH, DEPTH)
        lane_shares += [lane_shares[-1]] * (MOST - len(lane_shares))
        _FULL = (points, cells, covered(cells, WIDTH, DEPTH), lane_shares)
    return _FULL


def steps_said(t, lang: str) -> str:
    t = _steps(t)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    _, cells, shares, lane_shares = _full()
    b = round(shares[t - 1] * WIDTH * DEPTH)
    key = "during" if t < len(LANES) else "after"
    return w[key].format(t=t, a=round(lane_shares[t - 1] * WIDTH * DEPTH), b=b, p=_pct(shares[t - 1], lang))


def steps_frame(t, lang: str) -> tuple:
    t = _steps(t)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    points, cells, shares, lane_shares = _full()
    xs = list(range(1, MOST + 1))
    p = chart.Panel(x=(0, MOST), y=(0.0, 100.0), title=w["title"].format(t=t), xlabel=w["x"], ylabel=w["y"],
                    xticks=[0, 100, 200, 300, 400], yticks=[0, 25, 50, 75, 100])
    for ys, role in ((lane_shares, "ink-3"), (shares, "ink")):
        pct = [100 * s for s in ys]
        p.line(xs, pct, role=role, width=1.2, dashed=True)
        p.line(xs[:t], pct[:t], role=role, width=2.2)
        p.points([t], [pct[t - 1]], role=role, r=4)
    p.text(60, 88, w["lanes"], role="ink-3", anchor="end")
    p.text(250, 80, w["bounce"], role="ink", anchor="start")
    cell = 14
    rooms = _room(10, 4, cell, WIDTH, DEPTH, LANES[:t], _centers(LANES[max(0, min(t, len(LANES)) - TRAIL):t]))
    rooms += _room(180, 4, cell, WIDTH, DEPTH, cells[:t], points[max(0, t - TRAIL):t])
    rooms += _text(80, 134, w["lanes"], 12, "ink-2", "middle") + _text(250, 134, w["bounce"], 12, "ink-2", "middle")
    alt = w["alt"].format(t=t)
    body = _plot([p], alt, lang, height=220) + _svg(330, 140, alt, rooms) + _note(w["key"])
    return body, steps_said(t, lang)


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


def _pairs(v) -> bool:
    """A list of cells (x, y), each two real numbers."""
    return (isinstance(v, (list, tuple)) and len(v) <= 100_000
            and all(isinstance(c, (list, tuple)) and len(c) == 2 and all(_number(a) for a in c) for c in v))


PICTURE_TEXT = {
    "en": {
        "lanes": {
            "title": "Your lanes through the room",
            "head": "The room of 10 by 8 cells from above, with the corner (0, 0) at the bottom left. The blue line is the path your `lanes(10, 8)` gives; gray cells it covers once, purple cells more than once, and white cells it misses. A purple dashed line is a jump.",
            "none": "Your function gives no list of cells yet: your path shows here when it does.",
            "odd": "Your `lanes` gives {got}, and the robot needs a list of cells, such as `[(0, 0), (1, 0)]`.",
            "same": "Your `lanes` drives 80 steps and covers each of the 80 cells once: along a row, one cell up at the wall, and back along the next row.",
            "base": "Your `lanes` drives {n} steps and covers {c} of the 80 cells.",
            "twice": "It drives over {r} cells more than once.",
            "out": "{o} of its cells lie outside the room.",
            "jumps": "{j} times it jumps to a cell that is not next to the one before, and a robot cannot jump.",
            "start": "It starts at {first}, and the robot stands in the corner `(0, 0)`.",
        },
        "covered": {
            "title": "Your share covered",
            "head": "The share of the floor the bouncing robot has covered after each of the 240 steps of `BOUNCE`: what your `covered` gives (blue) and the right share (dashed).",
            "none": "Your function gives no list of numbers yet: your line shows here when it does.",
            "odd": "Your `covered` gives {got}, and the robot needs a list of shares, one after each step, such as `[0.0125, 0.025]`.",
            "same": "Your `covered` rises fast at first and ever slower: 65% after 80 steps, 90% after 165 and 95% after 240. More and more steps land on cells the robot has already cleaned.",
            "other": "Your `covered` gives {first} after the first step and {last} after the last. With its first step the robot covers 1 of the 80 cells, 0.0125, and after step 240 it has covered 0.95.",
            "count": "Your `covered` gives {n} shares, and `BOUNCE` has 240 steps: one share after each step.",
            "x": "steps", "y": "% covered",
        },
        "steps_to": {
            "title": "Your steps to 90%",
            "head": "The share of the floor the bouncing robot has covered after each step (`SHARES`), the goal of 90% (thin line), and the steps your `steps_to` gives (blue) next to the right number (dashed).",
            "none": "Your function gives no number yet: your steps show here when it does.",
            "odd": "Your `steps_to` gives {got}, and the robot needs a number of steps, or `None`.",
            "same": "Your `steps_to` gives 165: after 165 steps the bouncing robot has covered 72 of the 80 cells, 90%. The robot in lanes gets there after 72 steps.",
            "other": "Your `steps_to` gives {mine}, and the bouncing robot first reaches 90% after 165 steps.",
            "at": "After step {mine}, it has covered {p}.",
            "never": "Your `steps_to` gives `None`, as if the robot never got to 90%. It does, after 165 steps.",
            "x": "steps", "y": "% covered", "yours": "yours",
        },
    },
    "nl": {
        "lanes": {
            "title": "Jouw banen door de kamer",
            "head": "De kamer van 10 bij 8 cellen van bovenaf, met de hoek (0, 0) linksonder. De blauwe lijn is de route volgens jouw `lanes(10, 8)`; grijze cellen komen één keer aan de beurt, paarse cellen vaker, en witte cellen niet. Een paarse stippellijn is een sprong.",
            "none": "Je functie geeft nog geen lijst cellen: je route verschijnt hier zodra je functie dat doet.",
            "odd": "Je `lanes` geeft {got}, en de robot heeft een lijst cellen nodig, zoals `[(0, 0), (1, 0)]`.",
            "same": "Je `lanes` rijdt 80 stappen en doet elk van de 80 cellen één keer: langs een rij, bij de muur één cel omhoog, en terug langs de volgende rij.",
            "base": "Je `lanes` rijdt {n} stappen en doet {c} van de 80 cellen.",
            "twice": "Over {r} cellen rijdt de robot vaker dan één keer.",
            "out": "{o} van de cellen liggen buiten de kamer.",
            "jumps": "{j} keer is de volgende cel geen buurcel van de vorige: de robot springt, en een robot kan niet springen.",
            "start": "De route begint bij {first}, en de robot staat in de hoek `(0, 0)`.",
        },
        "covered": {
            "title": "Jouw deel gedaan",
            "head": "Het deel van de vloer dat de botsende robot na elk van de 240 stappen van `BOUNCE` gedaan heeft: volgens jouw `covered` (blauw) en het goede deel (gestreept).",
            "none": "Je functie geeft nog geen lijst getallen: je lijn verschijnt hier zodra je functie dat doet.",
            "odd": "Je `covered` geeft {got}, en de robot heeft een lijst delen nodig, één na elke stap, zoals `[0.0125, 0.025]`.",
            "same": "Je `covered` stijgt eerst snel en daarna steeds langzamer: 65% na 80 stappen, 90% na 165 en 95% na 240. Steeds meer stappen komen op cellen waar de robot al geweest is.",
            "other": "Je `covered` geeft {first} na de eerste stap en {last} na de laatste. Met de eerste stap doet de robot 1 van de 80 cellen, 0,0125, en na stap 240 heeft de robot 0,95 gedaan.",
            "count": "Je `covered` geeft {n} delen, en `BOUNCE` heeft 240 stappen: één deel na elke stap.",
            "x": "stappen", "y": "% gedaan",
        },
        "steps_to": {
            "title": "Jouw stappen tot 90%",
            "head": "Het deel van de vloer dat de botsende robot na elke stap gedaan heeft (`SHARES`), het doel van 90% (dunne lijn), en de stappen volgens jouw `steps_to` (blauw) naast het goede aantal (gestreept).",
            "none": "Je functie geeft nog geen getal: je stappen verschijnen hier zodra je functie dat doet.",
            "odd": "Je `steps_to` geeft {got}, en de robot heeft een aantal stappen nodig, of `None`.",
            "same": "Je `steps_to` geeft 165: na 165 stappen heeft de botsende robot 72 van de 80 cellen gedaan, 90%. De robot in banen is daar na 72 stappen.",
            "other": "Je `steps_to` geeft {mine}, en de botsende robot haalt 90% voor het eerst na 165 stappen.",
            "at": "Na stap {mine} heeft de robot {p} gedaan.",
            "never": "Je `steps_to` geeft `None`, alsof de robot nooit op 90% kwam. Dat lukt wel, na 165 stappen.",
            "x": "stappen", "y": "% gedaan", "yours": "jij",
        },
    },
}


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def lanes_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["lanes"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(WIDTH, DEPTH))
    if _failed(mine):
        return _empty(w)
    if not _pairs(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    path = [(float(a), float(b)) for a, b in mine]
    cells = [(math.floor(a), math.floor(b)) for a, b in path]
    inside = [c for c in cells if 0 <= c[0] < WIDTH and 0 <= c[1] < DEPTH]
    counts = {}
    for c in inside:
        counts[c] = counts.get(c, 0) + 1
    jumps = [(p, q) for p, q in zip(cells, cells[1:]) if max(abs(p[0] - q[0]), abs(p[1] - q[1])) > 1]
    cell, ox, oy = 22, 55, 6
    shown = path[:400]
    body = _room(ox, oy, cell, WIDTH, DEPTH, [c for c, n in counts.items() if n == 1], [], fill="line", robot="pred")
    twice = [c for c, n in counts.items() if n > 1]
    if twice:
        d = "".join(f"M{ox + x * cell},{oy + (DEPTH - y - 1) * cell}h{cell}v{cell}h-{cell}z" for x, y in sorted(twice))
        body += f'<path d="{d}" style="fill:var(--ea-loss);fill-opacity:0.35"/>'

    def at(x, y):
        x, y = min(max(x, 0.0), WIDTH - 0.0), min(max(y, 0.0), DEPTH - 0.0)
        return round(ox + x * cell, 1), round(oy + (DEPTH - y) * cell, 1)

    pts = [at(a + 0.5, b + 0.5) for a, b in shown]
    segs, dashes = "", ""
    for (p, q), (a, b) in zip(zip(pts, pts[1:]), zip(shown, shown[1:])):
        jump = max(abs(math.floor(a[0]) - math.floor(b[0])), abs(math.floor(a[1]) - math.floor(b[1]))) > 1
        if jump:
            dashes += f"M{p[0]},{p[1]}L{q[0]},{q[1]}"
        else:
            segs += f"M{p[0]},{p[1]}L{q[0]},{q[1]}"
    if segs:
        body += f'<path d="{segs}" style="fill:none;stroke:var(--ea-pred);stroke-width:2;stroke-linecap:round"/>'
    if dashes:
        body += (f'<path d="{dashes}" style="fill:none;stroke:var(--ea-loss);stroke-width:1.6;'
                 f'stroke-dasharray:4 3"/>')
    if pts:
        body += (f'<circle cx="{pts[0][0]}" cy="{pts[0][1]}" r="5" style="fill:var(--ea-pred)"/>')
    svg = _svg(330, DEPTH * cell + 12, w["head"], body)
    if same_value(mine, lanes(WIDTH, DEPTH)):
        text_ = w["same"]
    else:
        parts = [w["base"].format(n=len(path), c=len(counts))]
        if twice:
            parts.append(w["twice"].format(r=len(twice)))
        if len(inside) < len(cells):
            parts.append(w["out"].format(o=len(cells) - len(inside)))
        if jumps:
            parts.append(w["jumps"].format(j=len(jumps)))
        if cells and cells[0] != (0, 0):
            parts.append(w["start"].format(first=show_value(tuple(mine[0]))))
        text_ = " ".join(parts)
    return yours.figure(w["title"], _note(w["head"]) + svg + _note(text_), alt=w["head"])


def covered_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["covered"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(list(BOUNCE), WIDTH, DEPTH))
    if _failed(mine):
        return _empty(w)
    if not _numbers(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = list(SHARES)
    p = chart.Panel(x=(0, STEPS), y=(0.0, 100.0), title=None, xlabel=w["x"], ylabel=w["y"],
                    xticks=[0, 80, 160, 240], yticks=[0, 25, 50, 75, 100])
    xs = list(range(1, STEPS + 1))
    p.line(xs, [100 * s for s in want], role="ink-3", width=1.6, dashed=True)
    head = mine[:STEPS]
    p.line(list(range(1, len(head) + 1)), _shown([100 * float(s) for s in head], 0.0, 100.0), role="pred", width=2.0)
    if same_value(mine, want):
        text_ = w["same"]
    elif len(mine) != STEPS:
        text_ = w["count"].format(n=len(mine))
    else:
        text_ = w["other"].format(first=show_value(mine[0]), last=show_value(mine[-1]))
    return yours.figure(w["title"], _note(w["head"]) + _plot([p], w["head"], lang, height=210) + _note(text_),
                        alt=w["head"])


def steps_to_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["steps_to"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(list(SHARES), GOAL))
    if _failed(mine):
        return _empty(w)
    if mine is not None and not _number(mine):
        return _empty(w, w["odd"].format(got=show_value(mine)))
    want = steps_to(SHARES, GOAL)
    p = chart.Panel(x=(0, STEPS), y=(0.0, 100.0), title=None, xlabel=w["x"], ylabel=w["y"],
                    xticks=[0, 80, 160, 240], yticks=[0, 25, 50, 75, 100])
    p.line([0, STEPS], [100 * GOAL, 100 * GOAL], role="ink-3", width=0.8)
    p.line(list(range(1, STEPS + 1)), [100 * s for s in SHARES], role="ink", width=1.8)
    p.line([want, want], [0, 100], role="ink-3", width=1.4, dashed=True)
    if mine is not None:
        x = min(max(float(mine), 0.0), float(STEPS))
        p.line([x, x], [0, 100], role="pred", width=2.0)
        left = x < STEPS / 2
        p.text(x + 4 if left else x - 4, 8, w["yours"], role="pred", anchor="start" if left else "end")
    if mine is None:
        text_ = w["never"]
    elif same_value(mine, want):
        text_ = w["same"]
    else:
        text_ = w["other"].format(mine=show_value(mine))
        if float(mine) == int(mine) and 1 <= mine <= STEPS:
            text_ += " " + w["at"].format(mine=show_value(int(mine)), p=_pct(SHARES[int(mine) - 1], lang))
    return yours.figure(w["title"], _note(w["head"]) + _plot([p], w["head"], lang, height=210) + _note(text_),
                        alt=w["head"])



# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["lanes", "covered", "steps_to", "field"]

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
    if isinstance(v, (list, set)):
        v = list(v) if isinstance(v, list) else sorted(v, key=repr)
        shown = v if len(v) <= 6 else v[:3] + v[-3:]
        items = [_code(round(x, 4) if isinstance(x, float) and math.isfinite(x) else x, depth + 1) for x in shown]
        return "[" + ", ".join(items if len(v) <= 6 else items[:3] + ["…"] + items[3:]) + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `[(0, 0), (1, 0)]`, `165`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _none_not_iterable(e) -> bool:
    """`xs = xs.reverse()`: reverse turns the list around and gives back None, which a for line cannot go through."""
    return isinstance(e, TypeError) and "NoneType" in str(e) and "iterable" in str(e)


def _unhashable(e) -> bool:
    """`seen.add(path)`: a list cannot go into a set."""
    return isinstance(e, TypeError) and "unhashable" in str(e)


# exercise 1: lanes, the cells of a robot that drives back and forth

LANES_CASES = [(WIDTH, DEPTH), (3, 2), (1, 1), (1, 5), (5, 1), (2, 3), (4, 4)]
_L_START = ("def lanes(width, depth):\n"
            "    # width, depth: the room in cells; the robot starts in the corner (0, 0)\n"
            "    path = []\n"
            "    for y in range(depth):\n"
            "        xs = list(range(width))\n"
            "        if y % 2 == 1:\n"
            "            xs = ...\n"
            "        for x in xs:\n"
            "            path.append(...)\n"
            "    return path\n")


def _l(turn: str = "xs[::-1]", cell: str = "(x, y)") -> str:
    return _L_START.replace("            xs = ...\n", f"            xs = {turn}\n", 1).replace(
        "            path.append(...)\n", f"            path.append({cell})\n", 1)


_L = _l()
_L_NO_TURN = _l(turn="list(range(width))")
_L_SWAPPED = _l(cell="(y, x)")
_L_SHIFTED = _l(turn="list(range(width, 0, -1))")
_L_REVERSE = _l(turn="xs.reverse()")


# exercise 2: covered, the share of the room a path has covered after each step

SMALL = Named(EXAMPLE_BOUNCE, "SMALL")
HALL = Named(bounce(5, 1, 12, seed=2), "HALL")
COVERED_CASES = [(BOUNCE, WIDTH, DEPTH), (LANES, WIDTH, DEPTH), ([], 3, 2), ([(0, 0), (0, 0), (1, 0)], 2, 2),
                 (SMALL, 4, 3), (HALL, 5, 1)]
_C_START = ("def covered(path, width, depth):\n"
            "    # path: the cell (x, y) of the robot after each step; width, depth: the room in cells\n"
            "    seen = set()\n"
            "    shares = []\n"
            "    for cell in path:\n"
            "        seen.add(...)\n"
            "        shares.append(...)\n"
            "    return shares\n")


def _c(add: str = "cell", share: str = "len(seen) / (width * depth)") -> str:
    return _C_START.replace("        seen.add(...)\n", f"        seen.add({add})\n", 1).replace(
        "        shares.append(...)\n", f"        shares.append({share})\n", 1)


_C = _c()
_C_STEPS = _c(share="(len(shares) + 1) / (width * depth)")
_C_COUNT = _c(share="len(seen)")
_C_ORDER = _c(share="len(seen) / width * depth")
_C_PATH = _c(share="len(seen) / len(path)")
_C_WHOLE = _c(add="path")


# exercise 3: steps_to, after how many steps the share first reaches a goal

STEPS_TO_CASES = [(SHARES, GOAL), (LANE_SHARES, 0.9), (LANE_SHARES, 1.0), (SHARES, 1.0), ([], 0.5),
                  ([0.5, 0.5, 1.0], 0.5), ([0.25, 0.5, 0.75], 0.6)]
_S_START = ("def steps_to(shares, goal):\n"
            "    # shares: the share covered after each step; goal: the share to reach, such as 0.9\n"
            "    for i in range(len(shares)):\n"
            "        if shares[i] >= ...:\n"
            "            return ...\n"
            "    return None\n")


def _s(goal: str = "goal", steps: str = "i + 1", how: str = ">=") -> str:
    return _S_START.replace("        if shares[i] >= ...:\n", f"        if shares[i] {how} {goal}:\n", 1).replace(
        "            return ...\n", f"            return {steps}\n", 1)


_S = _s()
_S_INDEX = _s(steps="i")
_S_STRICT = _s(how=">")
_S_SHARE = _s(steps="shares[i]")


EXERCISES = {
    "lanes": FunctionBox(
        name="lanes",
        picture=lanes_picture,
        function="lanes",
        names={},
        start=_L_START,
        solution=_L,
        show=show_value,
        compare=same_value,
        visible=LANES_CASES[:1],
        hidden=LANES_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("reverse-none", error=_none_not_iterable,
                    en="With `{call}`, your function stops: `xs.reverse()` turns the list around in its place and gives back `None`, so `xs` holds `None` and the `for` line has nothing to go through. A slice gives a new list the other way round: which slice is it?",
                    nl="Met `{call}` stopt je functie: `xs.reverse()` draait de lijst om op de eigen plek en geeft `None` terug, en dan staat er `None` in `xs` en heeft de `for`-regel niets om langs te gaan. Een slice geeft een nieuwe lijst in omgekeerde volgorde: welke slice is dat?"),
            Mistake("no-turn", wrong=_L_NO_TURN,
                    en="`{call}` gives {got}, and it should give {want}: every row goes from left to right. At the end of a row the robot stands at the right wall, and your next row starts at the left wall, 9 cells away. Which way should every second row go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke rij gaat van links naar rechts. Aan het eind van een rij staat de robot bij de rechtermuur, en je volgende rij begint bij de linkermuur, 9 cellen verderop. Welke kant op moet elke tweede rij?"),
            Mistake("swapped", wrong=_L_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your cells are `(y, x)`. The first number of a cell is how far along the row it is, `x`. Which number comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je cellen zijn `(y, x)`. Het eerste getal van een cel is hoe ver de cel langs de rij ligt, `x`. Welk getal komt eerst?"),
            Mistake("shifted", wrong=_L_SHIFTED,
                    en="`{call}` gives {got}, and it should give {want}: on the way back your row runs from `width` down to 1, and the cells of a row of 10 are 0 to 9. Which list gives the same cells as `xs`, in the other order?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: op de terugweg loopt je rij van `width` omlaag tot 1, en de cellen van een rij van 10 zijn 0 tot en met 9. Welke lijst geeft dezelfde cellen als `xs`, in omgekeerde volgorde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the row turned around, and the cell the robot is in.",
                      "nl": "Vervang de twee keer `...`: de omgedraaide rij, en de cel waar de robot is."},
            "arguments": {"en": "The check calls `{call}`, with the width and the depth of a room, and the `def` line of your function has another number of names between its parentheses. Can you keep `(width, depth)`?",
                          "nl": "De check roept `{call}` aan, met de breedte en de diepte van een kamer, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(width, depth)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every second row go the other way, and does each cell go into `path` as `(x, y)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat elke tweede rij de andere kant op, en komt elke cel in `path` als `(x, y)`?"},
            "almost": {"en": "Right for a room of 10 by 8. But `{call}` gives {got}, and it should give {want}. Does your function use the `width` and `depth` it gets?",
                       "nl": "Goed voor een kamer van 10 bij 8. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `width` en `depth` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of cells. Does it still end with `return path`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst cellen zijn. Eindigt je functie nog met `return path`?"},
            "correct": {"en": "Right: the robot drives along row 0 from left to right, goes one cell up at the wall, and drives row 1 from right to left: 80 steps for 80 cells, and every step lands on a new cell. The check also tried a room of one cell, rooms of one row and of one column, and rooms with an odd number of rows.",
                        "nl": "Goed: de robot rijdt rij 0 van links naar rechts, gaat bij de muur één cel omhoog, en rijdt rij 1 van rechts naar links: 80 stappen voor 80 cellen, en elke stap komt op een nieuwe cel. De check probeerde ook een kamer van één cel, kamers van één rij en van één kolom, en kamers met een oneven aantal rijen."},
        },
    ),
    "covered": FunctionBox(
        name="covered",
        picture=covered_picture,
        function="covered",
        names={},
        start=_C_START,
        solution=_C,
        show=show_value,
        compare=same_value,
        visible=COVERED_CASES[:1],
        hidden=COVERED_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("whole-path", error=_unhashable,
                    en="With `{call}`, your function stops: `seen.add(path)` tries to put the whole list in the set, and a set cannot hold a list. Which one cell has the robot just driven over?",
                    nl="Met `{call}` stopt je functie: `seen.add(path)` probeert de hele lijst in de set te stoppen, en een set kan geen lijst bevatten. Over welke ene cel is de robot net gereden?"),
            Mistake("steps", wrong=_C_STEPS,
                    en="`{call}` gives {got}, and it should give {want}: you count the steps, not the cells. When the robot drives over a cell for the second time, should the share grow?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de stappen, niet de cellen. Moet het deel groeien als de robot voor de tweede keer over een cel rijdt?"),
            Mistake("count", wrong=_C_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: those are numbers of cells, and a share is a part of the room, from 0 to 1. What do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn aantallen cellen, en een deel is een stuk van de kamer, van 0 tot 1. Waardoor deel je?"),
            Mistake("order", wrong=_C_ORDER,
                    en="`{call}` gives {got}, and it should give {want}: `len(seen) / width * depth` divides by `width` and then multiplies by `depth`. How do you make Python divide by the whole room at once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(seen) / width * depth` deelt door `width` en vermenigvuldigt daarna met `depth`. Hoe laat je Python in één keer door de hele kamer delen?"),
            Mistake("path", wrong=_C_PATH,
                    en="`{call}` gives {got}, and it should give {want}: you divide by the length of the whole path. The share is a part of the room: how many cells does the room have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt door de lengte van de hele route. Het deel is een stuk van de kamer: hoeveel cellen heeft de kamer?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the cell to remember, and the share of the room covered so far.",
                      "nl": "Vervang de twee keer `...`: de cel om te onthouden, en het deel van de kamer dat tot nu toe gedaan is."},
            "arguments": {"en": "The check calls `{call}`, with a path and the width and depth of the room, and the `def` line of your function has another number of names between its parentheses. Can you keep `(path, width, depth)`?",
                          "nl": "De check roept `{call}` aan, met een route en de breedte en diepte van de kamer, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(path, width, depth)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `seen` get each `cell`, and do you divide the number of cells in `seen` by all the cells of the room?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt `seen` elke `cell`, en deel je het aantal cellen in `seen` door alle cellen van de kamer?"},
            "almost": {"en": "Right for `BOUNCE`. But `{call}` gives {got}, and it should give {want}. Does your function use the `path`, `width` and `depth` it gets?",
                       "nl": "Goed voor `BOUNCE`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `path`, `width` en `depth` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of shares. Does it still end with `return shares`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst delen zijn. Eindigt je functie nog met `return shares`?"},
            "correct": {"en": "Right: a set keeps every cell once, so `len(seen)` counts the cells the robot has covered, and `width * depth` is all the cells of the room. The bouncing robot has 65% after 80 steps and 95% after 240. The check also tried the path in lanes, an empty path, a robot that stays on its cell, the small room of the worked example, and a hall of one row.",
                        "nl": "Goed: een set houdt elke cel één keer, en dan telt `len(seen)` de gedane cellen, en is `width * depth` het aantal cellen van de kamer. De botsende robot heeft 65% na 80 stappen en 95% na 240. De check probeerde ook de route in banen, een lege route, een robot op één plek, de kleine kamer van het uitgewerkte voorbeeld, en een gang van één rij."},
        },
    ),
    "steps_to": FunctionBox(
        name="steps_to",
        picture=steps_to_picture,
        function="steps_to",
        names={},
        start=_S_START,
        solution=_S,
        show=show_value,
        compare=same_value,
        visible=STEPS_TO_CASES[:1],
        hidden=STEPS_TO_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("index", wrong=_S_INDEX,
                    en="`{call}` gives {got}, and it should give {want}: you give back the place in the list. The list starts at place 0, after the first step: how many steps has the robot driven at place `i`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft de plek in de lijst terug. De lijst begint op plek 0, na de eerste stap: hoeveel stappen heeft de robot gereden op plek `i`?"),
            Mistake("strict", wrong=_S_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: you wait until the share is more than the goal. After 165 steps the share is exactly 0.9: does that reach the goal?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je wacht tot het deel groter is dan het doel. Na 165 stappen is het deel precies 0,9: haalt dat het doel?"),
            Mistake("share", wrong=_S_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: you give back the share itself. The function should say after how many steps: which number tells that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft het deel zelf terug. De functie moet zeggen na hoeveel stappen: welk getal vertelt dat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the goal, and the number of steps at place `i`.",
                      "nl": "Vervang de twee keer `...`: het doel, en het aantal stappen op plek `i`."},
            "arguments": {"en": "The check calls `{call}`, with a list of shares and a goal, and the `def` line of your function has another number of names between its parentheses. Can you keep `(shares, goal)`?",
                          "nl": "De check roept `{call}` aan, met een lijst delen en een doel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(shares, goal)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you give back the number of steps the first time the share reaches the goal? Place `i` of the list is step `i + 1` of the robot.",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geef je het aantal stappen terug zodra het deel voor het eerst het doel haalt? Plek `i` van de lijst is stap `i + 1` van de robot."},
            "almost": {"en": "Right for `SHARES`. But `{call}` gives {got}, and it should give {want}. Does your function use the `shares` and `goal` it gets?",
                       "nl": "Goed voor `SHARES`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `shares` en `goal` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number of steps. Does the `return` inside the `if` give the steps?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een aantal stappen zijn. Geeft de `return` binnen de `if` de stappen?"},
            "correct": {"en": "Right: the share first reaches 90% at place 164 of the list, after 165 steps. The robot in lanes gets there after 72 steps and is done after 80; the bouncing robot needs 377 steps for the last cell, more than the 240 of `SHARES`, so `steps_to(SHARES, 1.0)` gives `None`. The check also tried an empty list, a goal reached at the first step, and a goal between two shares.",
                        "nl": "Goed: het deel haalt 90% voor het eerst op plek 164 van de lijst, na 165 stappen. De robot in banen is daar na 72 stappen en is na 80 klaar; de botsende robot heeft 377 stappen nodig voor de laatste cel, meer dan de 240 van `SHARES`, en `steps_to(SHARES, 1.0)` geeft `None`. De check probeerde ook een lege lijst, een doel bij de eerste stap, en een doel tussen twee delen in."},
        },
    ),
}

CASES = [
    ("lanes", _L_START, "empty", None),
    ("lanes", _L, "correct", None),
    ("lanes", _L_NO_TURN, "wrong", "no-turn"),
    ("lanes", _L_SWAPPED, "wrong", "swapped"),
    ("lanes", _L_SHIFTED, "wrong", "shifted"),
    ("lanes", _L_REVERSE, "error", "reverse-none"),
    ("lanes", _l(cell="..."), "wrong", "dots-left"),
    ("lanes", "def lanes(width, depth):\n"
              "    path = []\n"
              "    for y in range(depth):\n"
              "        row = [(x, y) for x in range(width)]\n"
              "        path += row if y % 2 == 0 else row[::-1]\n"
              "    return path\n", "correct", None),
    ("lanes", "def lanes(width, depth):\n"
              "    return [(x if y % 2 == 0 else 9 - x, y) for y in range(8) for x in range(10)]\n", "almost", None),
    ("covered", _C_START, "empty", None),
    ("covered", _C, "correct", None),
    ("covered", _C_WHOLE, "error", "whole-path"),
    ("covered", _C_STEPS, "wrong", "steps"),
    ("covered", _C_COUNT, "wrong", "count"),
    ("covered", _C_ORDER, "wrong", "order"),
    ("covered", _C_PATH, "wrong", "path"),
    ("covered", _c(share="..."), "wrong", "dots-left"),
    ("covered", "def covered(path, width, depth):\n"
                "    return [len(set(path[:k + 1])) / (width * depth) for k in range(len(path))]\n", "correct", None),
    ("covered", "def covered(path, width, depth):\n"
                "    return [len(set(path[:k + 1])) / 80 for k in range(len(path))]\n", "almost", None),
    ("steps_to", _S_START, "empty", None),
    ("steps_to", _S, "correct", None),
    ("steps_to", _S_INDEX, "wrong", "index"),
    ("steps_to", _S_STRICT, "wrong", "strict"),
    ("steps_to", _S_SHARE, "wrong", "share"),
    ("steps_to", _s(steps="..."), "wrong", "dots-left"),
    ("steps_to", "def steps_to(shares, goal):\n"
                 "    for i, share in enumerate(shares, start=1):\n"
                 "        if share >= goal:\n"
                 "            return i\n", "correct", None),
    ("steps_to", "def steps_to(shares, goal):\n    return 165\n", "almost", None),
]
