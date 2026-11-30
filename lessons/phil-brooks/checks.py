# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-brooks: Rodney Brooks built robots from levels of simple behaviors that each go from the
sensors to the motors, instead of from functional slices with a model of the world in the middle; a higher level can
take over from a lower one, and the lower levels keep running. The learner writes avoid, the lowest level of the
course's mowing robot, which turns when the cell ahead is blocked, and subsume, which gives the action of the highest
level that says something. The course's second level, mow, steers toward long grass: the grass shows the robot where
it has been, so it needs no map. The pictures show the garden after 60 steps with the learner's avoid alone, and with
avoid and mow combined by the learner's subsume. And a choice: what did Dreyfus say Brooks's robots still miss?

Sources, read on 30 November 2026: R. A. Brooks, "A Robust Layered Control System For A Mobile Robot", IEEE Journal of
Robotics and Automation RA-2 (1986), 14-23: "The usual approach to building control systems for such robots is to
decompose the problem into a series (roughly) of functional units."; "we have decided to use task-achieving behaviors
as our primary decomposition of the problem."; the levels of competence "0) Avoid contact with objects (whether the
objects move or are stationary).", "1) Wander aimlessly around without hitting things.", "2) "Explore" the world by
seeing places in the distance that look reachable and heading for them." and "3) Build a map of the environment and
plan routes from one place to another."; "This is the mechanism by which higher level layers subsume the role of lower
levels."; "it suppresses the usual input and provides a replacement."; "Lower levels that have been well debugged
continue to run when higher levels are added.". R. A. Brooks, "Intelligence without representation", Artificial
Intelligence 47 (1991), 139-159, received September 1987: "When we examine very simple level intelligence we find that
explicit representations and models of the world simply get in the way."; "It turns out to be better to use the world
as its own model."; "Representation is the wrong unit of abstraction in building the bulkiest parts of intelligent
systems."; "Layers are combined through mechanisms we call suppression (whence the name subsumption architecture) and
inhibition."; the robot Allen, whose lowest layer makes it avoid hitting objects and whose next layer "makes the robot
wander about, when not busy avoiding objects."; "A Creature must cope appropriately and in a timely fashion with
changes in its dynamic environment."; the parable of researchers on artificial flight who spend a few hours in the
passenger cabin of a Boeing 747. H. L. Dreyfus, "Why Heideggerian AI Failed and How Fixing it Would Require Making it
More Heideggerian", Philosophical Psychology 20 (2007), 247-268: a talk at the MIT AI Lab in March 1986; Brooks's
approach "is an important advance", but the robots "respond only to fixed features of the environment, not to context
or changing significance" and so "finesse rather than solve the frame problem." The garden, the flower bed, the level mow and the 60 steps are the course's own
example. Every value a learner's code gives back is shown through html.escape."""
import ast
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-brooks"
LANGS = ("en", "nl")

# ======== the garden ======================================================================================================

WIDTH, HEIGHT = 8, 6
BED = [(2, 3), (3, 3), (4, 3)]   # a flower bed in the garden: the robot cannot drive there
START = (0, 0, "E")   # the top-left corner, facing east
STEPS = 60
MOVES = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}
RIGHT = {"N": "E", "E": "S", "S": "W", "W": "N"}
LEFT = {"N": "W", "W": "S", "S": "E", "E": "N"}


def avoid(sensors):
    if sensors["ahead"] == "blocked":
        return "turn"
    return "forward"


def mow(sensors):
    if sensors["ahead"] != "long":
        if sensors["left"] == "long":
            return "left"
        if sensors["right"] == "long":
            return "right"
    return ""


def subsume(proposals):
    action = ""
    for proposal in proposals:
        if proposal != "":
            action = proposal
    return action


def garden(bed=None) -> dict:
    """Every cell of the garden outside the flower bed, with its grass: all long at the start."""
    bed = BED if bed is None else bed
    return {(x, y): "long" for y in range(HEIGHT) for x in range(WIDTH) if (x, y) not in bed}


def sense(grass: dict, x: int, y: int, heading: str) -> dict:
    """What the robot's three sensors see: the cell ahead, to the left and to the right; "blocked" outside the garden
    and on the bed."""
    seen = {}
    for name, way in (("ahead", heading), ("left", LEFT[heading]), ("right", RIGHT[heading])):
        dx, dy = MOVES[way]
        seen[name] = grass.get((x + dx, y + dy), "blocked")
    return seen


def drive(layers: list, choose=subsume, steps: int = STEPS, bed=None) -> dict:
    """The robot in the garden: at each step every level proposes an action from the sensors, choose picks one, and
    the robot does it. "forward" into a blocked cell is a bump: the robot stays. Anything else than "forward", "turn",
    "left" or "right" leaves the robot where it is."""
    grass = garden(bed)
    x, y, heading = START
    grass[(x, y)] = "cut"
    path, bumps = [(x, y)], []
    for _ in range(steps):
        action = choose([layer(sense(grass, x, y, heading)) for layer in layers])
        if action == "forward":
            dx, dy = MOVES[heading]
            if (x + dx, y + dy) in grass:
                x, y = x + dx, y + dy
                grass[(x, y)] = "cut"
                path.append((x, y))
            else:
                bumps.append((x, y, heading))
        elif action in ("turn", "right"):
            heading = RIGHT[heading]
        elif action == "left":
            heading = LEFT[heading]
    return {"grass": grass, "path": path, "bumps": bumps, "end": (x, y, heading),
            "cut": sum(v == "cut" for v in grass.values())}


def numbers() -> dict:
    alone, both = drive([avoid]), drive([avoid, mow])
    square = [(3, 2), (4, 2), (3, 3), (4, 3)]
    return {"cells": len(garden()), "alone": alone["cut"], "both": both["cut"], "bumps": len(alone["bumps"]) + len(both["bumps"]),
            "square_cells": len(garden(square)), "square": drive([avoid, mow], bed=square)["cut"],
            "first_full": next(n for n in range(STEPS + 1) if drive([avoid, mow], steps=n)["cut"] == len(garden()))}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_MONO = "var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", font: str = "") -> str:
    family = f"font-family:{font};" if font else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{family}font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "", rx: float = 3) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{rx:.0f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)", width: float = 1.2) -> str:
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}"/>')


def _head(x: float, y: float, way: str, size: float = 4.0, fill: str = "var(--ea-ink-2)") -> str:
    """An arrowhead with its tip at (x, y), pointing north, east, south or west."""
    dx, dy = MOVES[way]
    bx, by = x - dx * size * 1.6, y - dy * size * 1.6   # the middle of the back of the head
    px, py = -dy * size, dx * size
    return (f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{fill}"/>')


IDEA_TEXT = {
    "en": {
        "slices": "In slices: the usual approach", "levels": "In levels: Brooks",
        "boxes": ["perceive", "model", "plan", "act"], "sensors": "sensors", "motors": "motors",
        "bars": ["2  explore", "1  wander", "0  avoid"], "over": ["can take", "over"],
        "alt": "Two ways to build a robot's control. Above, in slices: from the sensors through perceive, model, plan and act to the motors, with a model of the world in the middle. Below, in levels: avoid, wander and explore, each from the sensors to the motors, where a higher level can take over from a lower one.",
    },
    "nl": {
        "slices": "In plakken: de gebruikelijke aanpak", "levels": "In niveaus: Brooks",
        "boxes": ["waarnemen", "model", "plannen", "uitvoeren"], "sensors": "sensoren", "motors": "motoren",
        "bars": ["2  verkennen", "1  rondzwerven", "0  ontwijken"], "over": ["kan", "overnemen"],
        "alt": "Twee manieren om de besturing van een robot te bouwen. Boven, in plakken: van de sensoren via waarnemen, model, plannen en uitvoeren naar de motoren, met een model van de wereld in het midden. Onder, in niveaus: ontwijken, rondzwerven en verkennen, elk van de sensoren naar de motoren, waarbij een hoger niveau het kan overnemen van een lager niveau.",
    },
}


def _flow(y: float, w: dict, right: float = 326.0) -> list:
    """The line from the sensors to the motors above a panel."""
    parts = [_t(4, y + 4, w["sensors"], 10, 400, "var(--ea-data-text)"),
             _t(right, y + 4, w["motors"], 10, 400, "var(--ea-ink-2)", "end")]
    return parts + [_line(58, y, right - 52, y, "var(--ea-ink-3)"), _head(right - 48, y, "E", 3.5, "var(--ea-ink-3)")]


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    parts = [_t(4, 12, w["slices"], 10.5, 600, "var(--ea-ink-2)")] + _flow(26, w)
    bw, gap, top = 74.0, 8.0, 36.0
    for k, label in enumerate(w["boxes"]):
        x = 4 + k * (bw + gap)
        model = k == 1
        parts.append(_rect(x, top, bw, 24, "var(--ea-data-wash)" if model else "var(--ea-inset)",
                           "var(--ea-data)" if model else "var(--ea-line)"))
        parts.append(_t(x + bw / 2, top + 16, label, 10.5, 600, "var(--ea-ink)", "middle"))
        if k:
            parts += [_line(x - gap + 1, top + 12, x - 3, top + 12), _head(x - 1, top + 12, "E", 2.6)]
    parts.append(_t(4, 84, w["levels"], 10.5, 600, "var(--ea-ink-2)"))
    parts += _flow(98, w)
    bx, bw2, bh, top2, step = 4.0, 240.0, 20.0, 108.0, 26.0
    for k, label in enumerate(w["bars"]):
        y = top2 + k * step
        parts.append(_rect(bx, y, bw2, bh, "var(--ea-inset)", "var(--ea-line)"))
        parts.append(_t(bx + 8, y + 14, label, 10.5, 600, "var(--ea-ink)"))
        if k < len(w["bars"]) - 1:
            x = bx + bw2 + 10
            parts += [_line(bx + bw2, y + bh / 2, x, y + bh / 2), _line(x, y + bh / 2, x, y + step + bh / 2 - 6),
                      _head(x, y + step + bh / 2 - 2, "S", 3.2), _line(x - 4, y + step + bh / 2 - 2, bx + bw2 + 1, y + step + bh / 2 - 2)]
    parts.append(_t(bx + bw2 + 20, top2 + step + 4, w["over"][0], 10, 400, "var(--ea-ink-2)"))
    parts.append(_t(bx + bw2 + 20, top2 + step + 16, w["over"][1], 10, 400, "var(--ea-ink-2)"))
    return _svg(top2 + 3 * step, w["alt"], parts)


_STOPPED = object()   # what _call gives for a function that stopped with an error
PICTURE_SECONDS = 3   # what the learner's function gets for each picture


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make_):
    """make_() within a time limit; _STOPPED when it stops with an error or runs out of time."""
    try:
        return check.with_time_limit(make_, PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


def _text(fn):
    """The learner's function, made to give back a text or stop: an action is a text such as "turn"."""
    def mine(x):
        got = fn(x)
        if type(got) is not str:
            raise TypeError("not a text")
        return got
    return mine


YOURS_TEXT = {
    "en": {
        "avoid": {
            "title": "Your level 0 in the garden",
            "intro": "The garden after 60 steps with only your `avoid`, from the top-left corner: long grass, cut grass and the flower bed as in the key below it. The line is the robot's path, and the triangle the robot at the end.",
            "none": "Your `avoid` does not give back an action yet: a text such as `\"turn\"` or `\"forward\"`. The picture appears when it does.",
            "right": "Right: with only level 0, the robot drives along the edge, round and round, and cuts {k} of the {n} cells. It never bumps into anything, and it never leaves the edge.",
            "off": "A purple cell differs from the course's garden after 60 steps. Does your `avoid` turn when the cell ahead is blocked, and drive on otherwise?",
        },
        "subsume": {
            "title": "Both levels with your subsume",
            "intro": "The garden after 60 steps with level 0, `avoid`, and level 1, `mow`, combined by your `subsume`: long grass, cut grass and the flower bed as in the key below it. The line is the robot's path.",
            "none": "Your `subsume` does not give back an action yet: a text such as `\"turn\"`, or `\"\"` when no level says something. The picture appears when it does.",
            "right": "Right: level 1 steers to long grass whenever the cell ahead is cut or blocked, and the robot has cut all {n} cells after {k} steps. It has no map: the grass shows where the robot has been.",
            "off": "A purple cell differs from the course's garden with both levels. Does the highest level that says something get its way?",
        },
        "cut": "cut", "bumps": "bumps", "steps": "steps", "of": "of",
        "keys": ["long grass", "cut", "flower bed"],
        "alt": "A garden of 8 by 6 cells with a flower bed of 3 cells, after {s} steps from the top-left corner: {k} of the {n} grass cells are cut, and the robot bumped {b} times. A purple cell differs from the course's garden.",
    },
    "nl": {
        "avoid": {
            "title": "Jouw niveau 0 in de tuin",
            "intro": "De tuin na 60 stappen met alleen je `avoid`, vanaf de hoek linksboven: lang gras, gemaaid gras en het bloemperk zoals in de legenda eronder. De lijn is de route van de robot, en de driehoek de robot aan het eind.",
            "none": "Je `avoid` geeft nog geen handeling terug: een tekst zoals `\"turn\"` of `\"forward\"`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: met alleen niveau 0 rijdt de robot langs de rand, rond en rond, en maait {k} van de {n} cellen. De robot botst nergens tegenaan en komt nooit los van de rand.",
            "off": "Een paarse cel verschilt van de tuin van de course na 60 stappen. Draait je `avoid` als de cel vooruit geblokkeerd is, en rijdt je `avoid` anders door?",
        },
        "subsume": {
            "title": "Beide niveaus met jouw subsume",
            "intro": "De tuin na 60 stappen met niveau 0, `avoid`, en niveau 1, `mow`, samengevoegd door je `subsume`: lang gras, gemaaid gras en het bloemperk zoals in de legenda eronder. De lijn is de route van de robot.",
            "none": "Je `subsume` geeft nog geen handeling terug: een tekst zoals `\"turn\"`, of `\"\"` als geen enkel niveau iets zegt. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: niveau 1 stuurt naar lang gras zodra de cel vooruit gemaaid of geblokkeerd is, en na {k} stappen heeft de robot alle {n} cellen gemaaid. Een kaart heeft de robot niet: het gras laat zien waar de robot geweest is.",
            "off": "Een paarse cel verschilt van de tuin van de course met beide niveaus. Wint het hoogste niveau dat iets zegt?",
        },
        "cut": "gemaaid", "bumps": "botsingen", "steps": "stappen", "of": "van",
        "keys": ["lang gras", "gemaaid", "bloemperk"],
        "alt": "Een tuin van 8 bij 6 cellen met een bloemperk van 3 cellen, na {s} stappen vanaf de hoek linksboven: {k} van de {n} cellen met gras zijn gemaaid, en de robot botste {b} keer. Een paarse cel verschilt van de tuin van de course.",
    },
}

_GX, _GY, _CS = 4.0, 4.0, 25.0   # the garden: left, top, cell size


def _center(x: int, y: int) -> tuple:
    return _GX + x * _CS + _CS / 2, _GY + y * _CS + _CS / 2


def _blades(cx: float, cy: float, scale: float = 1.0) -> list:
    """Three short strokes: long grass."""
    return [_line(cx + dx * scale, cy + 4 * scale, cx + (dx + lean) * scale, cy - 4 * scale, "var(--ea-ink-3)", 1)
            for dx, lean in ((-5, -1), (0, 0), (5, 1))]


def garden_svg(run: dict, course: dict, w: dict) -> tuple:
    """The garden after a run: cut and long grass, the bed, the path, the bumps and the robot; a cell that differs from
    the course's run is outlined in purple. Gives the svg and the number of cells that differ."""
    parts, off = [], 0
    for y in range(HEIGHT):
        for x in range(WIDTH):
            px, py = _GX + x * _CS, _GY + y * _CS
            if (x, y) not in run["grass"]:
                parts.append(_rect(px + 1, py + 1, _CS - 2, _CS - 2, "var(--ea-ink-3)", "none"))
                continue
            cut = run["grass"][(x, y)] == "cut"
            differs = cut != (course["grass"][(x, y)] == "cut")
            off += differs
            fill, stroke = ("var(--ea-data-wash)", "var(--ea-data)") if cut else ("var(--ea-inset)", "var(--ea-line)")
            if differs:
                stroke = "var(--ea-loss)"
            parts.append(_rect(px + 1, py + 1, _CS - 2, _CS - 2, fill, stroke, "3 2" if differs else ""))
            if not cut:
                parts += _blades(px + _CS / 2, py + _CS / 2)
    points = " ".join(f"{cx:.1f},{cy:.1f}" for cx, cy in (_center(x, y) for x, y in run["path"]))
    if len(run["path"]) > 1:
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:var(--ea-data);stroke-width:1.4;'
                     f'stroke-linejoin:round"/>')
    for x, y, way in set(run["bumps"]):
        cx, cy = _center(x, y)
        dx, dy = MOVES[way]
        ex, ey = cx + dx * (_CS / 2 - 2), cy + dy * (_CS / 2 - 2)
        parts.append(_line(ex - dy * 7, ey - dx * 7, ex + dy * 7, ey + dx * 7, "var(--ea-loss)", 3))
    x, y, way = run["end"]
    cx, cy = _center(x, y)
    parts.append(_head(cx + MOVES[way][0] * 7, cy + MOVES[way][1] * 7, way, 5.0, "var(--ea-ink)"))
    right = _GX + WIDTH * _CS + 14
    stats = [(w["cut"], f'{run["cut"]} {w["of"]} {len(run["grass"])}', "var(--ea-ink)"),
             (w["bumps"], str(len(run["bumps"])), "var(--ea-loss-text)" if run["bumps"] else "var(--ea-ink)"),
             (w["steps"], str(STEPS), "var(--ea-ink)")]
    for k, (label, value, ink) in enumerate(stats):
        y0 = _GY + 12 + k * 40
        parts += [_t(right, y0, label, 10.5, 400, "var(--ea-ink-2)"), _t(right, y0 + 18, value, 15, 600, ink)]
    ky = _GY + HEIGHT * _CS + 14
    kx = _GX
    for label, fill, stroke in zip(w["keys"], ("var(--ea-inset)", "var(--ea-data-wash)", "var(--ea-ink-3)"),
                                   ("var(--ea-line)", "var(--ea-data)", "none")):
        parts += [_rect(kx, ky - 9, 12, 12, fill, stroke), _t(kx + 17, ky + 1, label, 10, 400, "var(--ea-ink-2)")]
        if fill == "var(--ea-inset)":
            parts += _blades(kx + 6, ky - 3, 0.5)
        kx += 30 + 6.2 * len(label)
    alt = w["alt"].format(s=STEPS, k=run["cut"], n=len(run["grass"]), b=len(run["bumps"]))
    return _svg(ky + 8, alt, parts), off


def avoid_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["avoid"], YOURS_TEXT[lang]
    fn = _fn(seen)
    run = _STOPPED if fn is None else _call(lambda: drive([_text(fn)]))
    if type(run) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    svg, off = garden_svg(run, drive([avoid]), words)
    said = _note(w["right"].format(k=f["alone"], n=f["cells"])) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def subsume_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["subsume"], YOURS_TEXT[lang]
    fn = _fn(seen)
    run = _STOPPED if fn is None else _call(lambda: drive([avoid, mow], choose=_text(fn)))
    if type(run) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    svg, off = garden_svg(run, drive([avoid, mow]), words)
    said = _note(w["right"].format(k=f["first_full"], n=f["cells"])) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Can you replace it with your own code?",
                nl="Er staat nog een `...` in je code. Kun je de `...` vervangen door je eigen code?")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: avoid
_A_HEAD = "def avoid(sensors):\n"
_A_TAIL = ('        return "turn"\n'
           '    return "forward"\n')


def _a(fill: str) -> str:
    return _A_HEAD + f"    if {fill}:\n" + _A_TAIL


_A_START = _a("...")
_A = _a('sensors["ahead"] == "blocked"')
_A_LONG = _a('sensors["ahead"] == "long"')
_A_FLIP = _a('sensors["ahead"] != "blocked"')
_A_SIDE = _a('sensors["right"] == "blocked"')

# exercise 2: subsume
_S_HEAD = ("def subsume(proposals):\n"
           '    action = ""\n'
           "    for proposal in proposals:\n")
_S_TAIL = ("            action = proposal\n"
           "    return action\n")


def _s(fill: str) -> str:
    return _S_HEAD + f"        if {fill}:\n" + _S_TAIL


_S_START = _s("...")
_S = _s('proposal != ""')
_S_FLIP = _s('proposal == ""')
_S_FIRST = _s('action == ""')
_S_LAST = _s("True")


def _seen(ahead: str, left: str, right: str) -> dict:
    return {"ahead": ahead, "left": left, "right": right}


EXERCISES = {
    "avoid": FunctionBox(
        name="avoid",
        function="avoid",
        start=_A_START,
        solution=_A,
        visible=[(_seen("blocked", "long", "cut"),), (_seen("long", "blocked", "blocked"),)],
        hidden=[(_seen("cut", "long", "long"),), (_seen("blocked", "blocked", "blocked"),), (_seen("long", "cut", "blocked"),),
                (_seen("blocked", "cut", "long"),), (sense(garden(), *START),), (_seen("cut", "blocked", "cut"),)],
        first=[_DOTS],
        picture=avoid_picture,
        mistakes=[
            Mistake("long", wrong=_A_LONG,
                    en="`{call}` gives {got}, and it should give {want}: your robot turns at long grass and drives on into what is blocked. Which value of the sensor ahead means the robot cannot go there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot draait bij lang gras en rijdt door tegen wat geblokkeerd is. Welke waarde van de sensor vooruit betekent dat de robot er niet heen kan?"),
            Mistake("flip", wrong=_A_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your robot turns when the way is free and drives on when it is blocked. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot draait als de weg vrij is en rijdt door als de weg geblokkeerd is. Welke kant op gaat de vergelijking?"),
            Mistake("side", wrong=_A_SIDE,
                    en="`{call}` gives {got}, and it should give {want}: your robot looks to the right, and drives on into whatever is ahead. Which sensor sees the cell the robot drives into?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot kijkt naar rechts, en rijdt door tegen wat er vooruit is. Welke sensor ziet de cel waar de robot in rijdt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for turning: the cell ahead is blocked.",
                      "nl": "Vervang de `...` door de voorwaarde om te draaien: de cel vooruit is geblokkeerd."},
            "arguments": {"en": "The check calls `{call}`, with what the three sensors see, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(sensors)`?",
                          "nl": "De check roept `{call}` aan, met wat de drie sensoren zien, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(sensors)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your robot turn exactly when the cell ahead is blocked?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Draait je robot precies als de cel vooruit geblokkeerd is?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition look only at the sensor ahead?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Kijkt je voorwaarde alleen naar de sensor vooruit?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return \"forward\"`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return \"forward\"`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which cells does level 0 alone never reach?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke cellen haalt niveau 0 alleen nooit?"},
        },
    ),
    "subsume": FunctionBox(
        name="subsume",
        function="subsume",
        start=_S_START,
        solution=_S,
        visible=[(["forward", ""],), (["turn", "left"],)],
        hidden=[([],), (["", ""],), (["forward", "", ""],), (["turn", "", "right"],), (["", "left"],),
                (["forward", "left", ""],), (["", "", "turn"],)],
        first=[_DOTS],
        picture=subsume_picture,
        mistakes=[
            Mistake("flip", wrong=_S_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your `subsume` keeps the levels that say nothing. Which proposals should be able to take over?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `subsume` bewaart de niveaus die niets zeggen. Welke voorstellen moeten het kunnen overnemen?"),
            Mistake("first", wrong=_S_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: your `subsume` keeps the first level that says something, the lowest. In Brooks's design, which level takes over?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `subsume` houdt het eerste niveau dat iets zegt, het laagste. Welk niveau neemt het over in het ontwerp van Brooks?"),
            Mistake("last", wrong=_S_LAST,
                    en="`{call}` gives {got}, and it should give {want}: your `subsume` takes the last proposal, even when it is `\"\"`, and the robot then stands still. When should a level take over?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `subsume` neemt het laatste voorstel, ook als dat `\"\"` is, en dan staat de robot stil. Wanneer moet een niveau het overnemen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for taking over: the level says something.",
                      "nl": "Vervang de `...` door de voorwaarde om het over te nemen: het niveau zegt iets."},
            "arguments": {"en": "The check calls `{call}`, with one list of proposals, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(proposals)`?",
                          "nl": "De check roept `{call}` aan, met één lijst voorstellen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(proposals)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every proposal that is not `\"\"` take over from the ones before it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt elk voorstel dat niet `\"\"` is het over van de eerdere voorstellen?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for any number of levels?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elk aantal niveaus?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return action`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return action`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many cells has the robot cut now, without a map?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel cellen heeft de robot nu gemaaid, zonder kaart?"},
        },
    ),
}

# The lesson is done when these are correct. "critique" is the choice question at the end.
REQUIRED = ["avoid", "subsume", "critique"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("avoid", _A_START, "empty", None),
    ("avoid", "", "empty", None),
    ("avoid", _A, "correct", None),
    ("avoid", _a('"blocked" == sensors["ahead"]'), "correct", None),
    ("avoid", _a('sensors["ahead"] not in ("long", "cut")'), "correct", None),
    ("avoid", _a('sensors.get("ahead") == "blocked"'), "correct", None),
    ("avoid", _A_LONG, "wrong", "long"),
    ("avoid", _A_FLIP, "wrong", "flip"),
    ("avoid", _A_SIDE, "wrong", "side"),
    ("avoid", _a('sensors["ahead"] == "cut"'), "wrong", None),
    ("avoid", _a('sensors["ahead"] == "blocked" and sensors["left"] != "cut"'), "almost", None),
    ("avoid", _a('sensor["ahead"] == "blocked"'), "error", None),
    ("avoid", _A.replace("def avoid(sensors):", "def avoid():"), "error", "arguments"),
    ("avoid", _A.replace('    return "forward"\n', '    if sensors == 0:\n        return "forward"\n'), "wrong", "unreached"),
    ("avoid", _A.replace('return "turn"', 'action = "turn"').replace('    return "forward"\n', '    action = "forward"\n'),
     "wrong", "no-return"),
    ("avoid", _A.replace('    return "forward"\n', '    print("forward")\n'), "wrong", "prints"),
    ("avoid", _A.replace('    return "forward"\n', '    extra = ...\n    return "forward"\n'), "wrong", "dots-left"),
    ("avoid", "x = 1\n", "wrong", "no-function"),
    ("subsume", _S_START, "empty", None),
    ("subsume", "", "empty", None),
    ("subsume", _S, "correct", None),
    ("subsume", _s("proposal"), "correct", None),
    ("subsume", _s("len(proposal) > 0"), "correct", None),
    ("subsume", _S_FLIP, "wrong", "flip"),
    ("subsume", _S_FIRST, "wrong", "first"),
    ("subsume", _S_LAST, "wrong", "last"),
    ("subsume", _s('proposal == "left"'), "wrong", None),
    ("subsume", _s('proposal != "" and len(proposals) < 3'), "almost", None),
    ("subsume", _s('proposl != ""'), "error", None),
    ("subsume", _S.replace("def subsume(proposals):", "def subsume():"), "error", "arguments"),
    ("subsume", _S.replace("    return action\n", "    if action == 0:\n        return action\n"), "wrong", "unreached"),
    ("subsume", _S.replace("    return action\n", "    result = action\n"), "wrong", "no-return"),
    ("subsume", _S.replace("    return action\n", "    print(action)\n"), "wrong", "prints"),
    ("subsume", _S.replace("    return action\n", "    extra = ...\n    return action\n"), "wrong", "dots-left"),
    ("subsume", "x = 1\n", "wrong", "no-function"),
]
