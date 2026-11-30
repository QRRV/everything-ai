# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-frame-problem: a system that reasons about actions must also know what an action does
not change. McCarthy and Hayes (1969) found that writing this down in logic takes a condition for each action and each
fact, and that a program can instead say only what an action changes and keep the rest. The course's blocks world
holds three blocks, A, B and C, with for each block what it stands on and its color: six facts. The learner writes
apply, the state after an action that copies every fact the action does not change, and frame_axioms, the number of
rules it takes to write those non-changes out. The pictures show the learner's states through a plan of three actions
and the learner's count for worlds of one to five blocks. And a choice: what does the wider frame problem of the
philosophers ask?

Sources, read on 30 November 2026: J. McCarthy and P. J. Hayes, "Some Philosophical Problems from the Standpoint of
Artificial Intelligence", in Machine Intelligence 4, ed. D. Michie and B. Meltzer, Edinburgh University Press (1969),
section "The Frame Problem" (www-formal.stanford.edu/jmc/mcchay69/node17.html): the telephone example; "In fact with n
actions and m fluents we might have to write down mn such conditions."; "the effect of an action is described by
telling which fluents are changed, all others being presumed unchanged."; and the unchanged variables follow "from the
general properties of assignment statements". M. Shanahan, "The Frame Problem", Stanford Encyclopedia of Philosophy
(revision of 8 February 2016, plato.stanford.edu/entries/frame-problem): the paint and move example; "These formulae
are called frame axioms."; "in a domain comprising M actions and N properties we will, in general, have to write out
almost MN frame axioms."; "This default assumption is known as the common sense law of inertia."; the Yale shooting
problem (Hanks and McDermott 1987); "the frame problem, in its technical guise, is more-or-less solved"; "how do we
account for our apparent ability to make decisions on the basis only of what is relevant to an ongoing situation
without having explicitly to consider all that is not relevant?"; Fodor (1983): "How … does the machine's program
determine which beliefs the robot ought to re-evaluate given that it has embarked upon some or other course of
action?". D. C. Dennett, "Cognitive Wheels: The Frame Problem of AI" (text at
cs.sfu.ca/~vaughan/teaching/415/papers/dennett-cognitivewheels.html): the robots R1, R1D1 and R2D1, the battery and
the bomb on one wagon, R1D1 deducing that pulling the wagon out would not change the color of the walls, "I'm busily
ignoring some thousands of implications I have determined to be irrelevant.", and "All these robots suffer from the
frame problem." Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-frame-problem"
LANGS = ("en", "nl")

# ======== the numbers =====================================================================================================

# The course's blocks world: for each block what it stands on, another block or "table", and its color.
COLORS = ["red", "blue", "green"]
START = {"A on": "table", "B on": "table", "C on": "A", "A color": "red", "B color": "blue", "C color": "green"}
# A plan of three actions, each with the one fact it changes.
PLAN = {"paint A blue": {"A color": "blue"}, "move C to table": {"C on": "table"}, "move B to C": {"B on": "C"}}
SIZES = [1, 2, 3, 4, 5]   # the worlds of exercise 2's picture: one to five blocks
PAIR = ({"paint": {"color": "blue"}, "move": {"place": "garden"}}, ["color", "place"])   # Shanahan's example


def apply(state, changes):
    new = {}
    for fact in state:
        if fact in changes:
            new[fact] = changes[fact]
        else:
            new[fact] = state[fact]
    return new


def frame_axioms(effects, facts):
    count = 0
    for action in effects:
        for fact in facts:
            if fact not in effects[action]:
                count = count + 1
    return count


def facts(n: int) -> list:
    """The facts of a world of n blocks: what each block stands on, and its color."""
    blocks = "ABCDE"[:n]
    return [f"{b} on" for b in blocks] + [f"{b} color" for b in blocks]


def actions(n: int) -> dict:
    """Every action in a world of n blocks, with the fact it changes: paint a block in a color, or move a block onto
    the table or onto another block. Whether a move can be made is left out: the count is about what an action
    changes."""
    blocks = "ABCDE"[:n]
    out = {}
    for b in blocks:
        for c in COLORS:
            out[f"paint {b} {c}"] = {f"{b} color": c}
        for target in ["table"] + [x for x in blocks if x != b]:
            out[f"move {b} to {target}"] = {f"{b} on": target}
    return out


def states(step=apply) -> list:
    """The state at the start and after each action of the plan."""
    out = [dict(START)]
    for changes in PLAN.values():
        out.append(step(out[-1], changes))
    return out


def numbers() -> dict:
    return {"states": states(), "pair": frame_axioms(*PAIR),
            "worlds": [[n, len(actions(n)), len(facts(n)), frame_axioms(actions(n), facts(n))] for n in SIZES]}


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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1) -> str:
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" style="stroke:{stroke};stroke-width:{width}"/>'


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="3" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _cell(x: float, y: float, w: float, h: float, value: str, kind: str) -> list:
    """One fact in a table: changed by the action, kept from before, unknown, or off (differs from the course)."""
    fill, stroke, ink, dash = {"changed": ("var(--ea-data-wash)", "var(--ea-data)", "var(--ea-ink)", ""),
                               "kept": ("var(--ea-inset)", "var(--ea-line)", "var(--ea-ink)", ""),
                               "unknown": ("none", "var(--ea-ink-3)", "var(--ea-ink-3)", "3 2"),
                               "off": ("none", "var(--ea-loss)", "var(--ea-loss-text)", "3 2")}[kind]
    return [_rect(x, y, w, h, fill, stroke, dash), _t(x + w / 2, y + h / 2 + 4, value, 10.5, 600, ink, "middle", _MONO)]


IDEA_TEXT = {
    "en": {
        "color": "color", "place": "place", "start": "start", "effects": "paint, effects only",
        "frames": "paint, with frame axioms",
        "alt": "A table with the color and the place of block A. At the start, A is red and at the house. After painting A blue, with only the effect of painting written down, the color is blue and the place is unknown, a question mark: nothing says that painting does not move a block. With frame axioms, the place stays house.",
    },
    "nl": {
        "color": "kleur", "place": "plaats", "start": "begin", "effects": "verven, alleen effecten",
        "frames": "verven, met frame axioms",
        "alt": "Een tabel met de kleur en de plaats van blok A. Aan het begin is A rood en staat A bij het huis. Na het blauw verven van A is de kleur blauw. Is alleen het effect van verven opgeschreven, dan is de plaats onbekend, een vraagteken: niets zegt dat verven een blok niet verplaatst. Met frame axioms blijft de plaats house.",
    },
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    x0, cw, top, rh = 150.0, 84.0, 24.0, 30.0
    parts = [_t(x0 + cw / 2, 15, w["color"], 10.5, 600, "var(--ea-ink-2)", "middle"),
             _t(x0 + cw * 1.5 + 4, 15, w["place"], 10.5, 600, "var(--ea-ink-2)", "middle")]
    rows = [(w["start"], ("red", "kept"), ("house", "kept")),
            (w["effects"], ("blue", "changed"), ("?", "unknown")),
            (w["frames"], ("blue", "changed"), ("house", "kept"))]
    for k, (label, color, place) in enumerate(rows):
        y = top + k * rh
        parts.append(_t(4, y + 16, label, 10.5, 600 if k else 400, "var(--ea-ink)"))
        parts += _cell(x0, y, cw - 4, rh - 6, *color) + _cell(x0 + cw + 4, y, cw - 4, rh - 6, *place)
    return _svg(top + 3 * rh, w["alt"], parts)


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


def _state(x):
    """The learner's state: a dictionary with the facts of the world as its keys; None when it is not one."""
    return x if type(x) is dict and list(x) == list(START) else None


def _shown(value) -> str:
    """A value of the learner's state as a short text for a cell."""
    text_ = "?" if value is None else str(value)
    return text_ if len(text_) <= 8 else text_[:7] + "…"


def _count(x):
    """The learner's count: a whole number from 0 to a million; None when it is not one."""
    return x if type(x) is int and 0 <= x <= 10 ** 6 else None


YOURS_TEXT = {
    "en": {
        "apply": {
            "title": "Your states through the plan",
            "start": "start",
            "intro": "What your `apply` gives for the course's blocks world, through a plan of three actions: paint A blue, move C to the table, move B onto C. A filled cell is the fact the action changes; a plain cell is a fact your function keeps.",
            "none": "Your `apply` does not give back a state yet: a dictionary with the same six facts as the start. The picture appears when it does.",
            "right": "Right: each action changes one fact, and the other five stay as they were. That one line in your function does the work of five frame axioms for every action.",
            "off": "A purple cell differs from the course's state. Does a fact that the action does not change keep its value from before?",
            "alt": "A table with the six facts of the blocks world in rows, what A, B and C stand on and their colors, and four columns: the start and the state after each of three actions. The fact an action changes is filled; the facts kept from before are plain. A purple cell differs from the course's state.",
        },
        "frame_axioms": {
            "title": "Your count of frame axioms",
            "intro": "What your `frame_axioms` gives for worlds of 1 to 5 blocks, where every block can be painted in 3 colors and moved onto the table or onto another block. The dashed outline is every action with every fact.",
            "none": "Your `frame_axioms` does not give back a whole number yet: the picture appears when it does.",
            "right": "Right: {k} frame axioms for {n} blocks, against {e} effects, one for each action. Each block adds facts and actions at once, so the frame axioms grow much faster than the world.",
            "off": "A purple bar differs from the course's count. Do you count each pair of an action and a fact that the action does not change?",
            "blocks": "blocks", "legend": "frame axioms", "all": "every action with every fact",
            "alt": "Bars for worlds of 1 to 5 blocks: the number of frame axioms, 4, 30, 90, 196 and 360 in the course's count, each inside a dashed outline for every action with every fact. A purple bar differs from the course's count.",
        },
    },
    "nl": {
        "apply": {
            "title": "Jouw wereld door het plan",
            "start": "begin",
            "intro": "Wat je `apply` geeft voor de blokkenwereld van de course, door een plan van drie handelingen: verf A blauw, zet C op de tafel, zet B op C. Een gevulde cel is het feit dat de handeling verandert; een kale cel is een feit dat je functie bewaart.",
            "none": "Je `apply` geeft nog geen stand van de wereld terug: een dictionary met dezelfde zes feiten als aan het begin. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: elke handeling verandert één feit, en de andere vijf blijven hetzelfde. Deze ene regel in je functie doet het werk van vijf frame axioms voor elke handeling.",
            "off": "Een paarse cel verschilt van de stand van de course. Houdt een feit dat de handeling niet verandert de oude waarde?",
            "alt": "Een tabel met de zes feiten van de blokkenwereld in rijen, waar A, B en C op staan en de kleur van elk blok, en vier kolommen: het begin en de stand na elk van drie handelingen. Het feit dat een handeling verandert is gevuld; de bewaarde feiten zijn kaal. Een paarse cel verschilt van de stand van de course.",
        },
        "frame_axioms": {
            "title": "Jouw telling van frame axioms",
            "intro": "Wat je `frame_axioms` geeft voor werelden van 1 tot 5 blokken, waarin elk blok in 3 kleuren geverfd kan worden en op de tafel of op een ander blok gezet. De gestippelde rand is elke handeling met elk feit.",
            "none": "Je `frame_axioms` geeft nog geen heel getal terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: {k} frame axioms bij {n} blokken, tegen {e} effecten, één per handeling. Elk blok voegt tegelijk feiten en handelingen toe, dus groeien de frame axioms veel sneller dan de wereld.",
            "off": "Een paarse staaf verschilt van de telling van de course. Tel je elk paar van een handeling en een feit dat de handeling niet verandert?",
            "blocks": "blokken", "legend": "frame axioms", "all": "elke handeling met elk feit",
            "alt": "Staven voor werelden van 1 tot 5 blokken: het aantal frame axioms, 4, 30, 90, 196 en 360 in de telling van de course, elk binnen een gestippelde rand voor elke handeling met elk feit. Een paarse staaf verschilt van de telling van de course.",
        },
    },
}

_X0, _CW, _TOP, _RH = 62.0, 66.0, 32.0, 24.0   # the table of exercise 1: first column, column width, top, row height


def apply_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["apply"]
    fn = _fn(seen)

    def run_():
        out = [dict(START)]
        for changes in PLAN.values():
            out.append(fn(copy.deepcopy(out[-1]), dict(changes)))
            if _state(out[-1]) is None:
                break
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list or len(got) != len(PLAN) + 1 or any(_state(s) is None for s in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = states()
    parts, wrong = [], 0
    names = [w["start"]] + list(PLAN)
    for c, name in enumerate(names):
        x = _X0 + c * _CW
        words = name.split()
        parts.append(_t(x + (_CW - 4) / 2, 10, " ".join(words[:2]), 9.5, 600, "var(--ea-ink-2)", "middle", _MONO))
        if len(words) > 2:
            parts.append(_t(x + (_CW - 4) / 2, 24, " ".join(words[2:]), 9.5, 600, "var(--ea-ink-2)", "middle", _MONO))
    for r, fact in enumerate(START):
        y = _TOP + r * _RH
        parts.append(_t(4, y + 14, fact, 10.5, 400, "var(--ea-ink)", "start", _MONO))
        for c, state in enumerate(got):
            changed = c > 0 and fact in list(PLAN.values())[c - 1]
            off = state[fact] != course[c][fact]
            wrong += off
            kind = "off" if off else "changed" if changed else "kept"
            parts += _cell(_X0 + c * _CW, y, _CW - 4, _RH - 4, _shown(state[fact]), kind)
    svg = _svg(_TOP + len(START) * _RH, w["alt"], parts)
    said = _note(w["right"]) if not wrong else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


_BX0, _BW, _BASE, _BH = 40.0, 56.0, 150.0, 110.0   # the bars of exercise 2: first bar, room per bar, base line, height


def frame_axioms_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["frame_axioms"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(copy.deepcopy(actions(n)), list(facts(n))) for n in SIZES])
    counts = [] if type(got) is not list else [_count(x) for x in got]
    if len(counts) != len(SIZES) or any(c is None for c in counts):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    top = max(len(actions(n)) * len(facts(n)) for n in SIZES)
    scale = _BH / max([top] + counts)
    parts = [_rect(4, 6, 12, 10, "var(--ea-ink-2)"), _t(20, 15, w["legend"], 10, 600, "var(--ea-ink)"),
             _rect(118, 6, 12, 10, "none", "var(--ea-ink-3)", "3 2"), _t(134, 15, w["all"], 10, 400, "var(--ea-ink-2)"),
             _line(_BX0 - 8, _BASE, _BX0 + _BW * len(SIZES), _BASE, "var(--ea-axis)", 1)]
    wrong = 0
    for k, (n, mine) in enumerate(zip(SIZES, counts)):
        x = _BX0 + k * _BW
        course = frame_axioms(actions(n), facts(n))
        off = mine != course
        wrong += off
        every = len(actions(n)) * len(facts(n)) * scale
        parts.append(_rect(x, _BASE - every, _BW - 16, every, "none", "var(--ea-ink-3)", "3 2"))
        h = max(mine * scale, 1.5)
        parts.append(_rect(x + 5, _BASE - h, _BW - 26, h, "var(--ea-loss)" if off else "var(--ea-ink-2)"))
        parts.append(_t(x + (_BW - 16) / 2, _BASE - max(every, h) - 4, str(mine), 10.5, 600,
                        "var(--ea-loss-text)" if off else "var(--ea-ink)", "middle"))
        parts.append(_t(x + (_BW - 16) / 2, _BASE + 14, str(n), 10.5, 400, "var(--ea-ink-2)", "middle"))
    parts.append(_t(4, _BASE + 14, w["blocks"], 10, 400, "var(--ea-ink-2)"))
    svg = _svg(_BASE + 22, w["alt"], parts)
    if not wrong:
        said = _note(w["right"].format(k=frame_axioms(actions(3), facts(3)), n=3, e=len(actions(3))))
    else:
        said = _note(w["off"], _LOSS_UI)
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

# exercise 1: apply
_A_HEAD = ("def apply(state, changes):\n"
           "    new = {}\n"
           "    for fact in state:\n"
           "        if fact in changes:\n"
           "            new[fact] = changes[fact]\n"
           "        else:\n")
_A_TAIL = "    return new\n"


def _a(fill: str) -> str:
    return _A_HEAD + f"            new[fact] = {fill}\n" + _A_TAIL


_A_START = _a("...")
_A = _a("state[fact]")
_A_NONE = _a("None")
_A_WHOLE = _a("state")
_A_NAME = _a("fact")

# exercise 2: frame_axioms
_X_HEAD = ("def frame_axioms(effects, facts):\n"
           "    count = 0\n"
           "    for action in effects:\n"
           "        for fact in facts:\n")
_X_TAIL = ("                count = count + 1\n"
           "    return count\n")


def _x(fill: str) -> str:
    return _X_HEAD + f"            if {fill}:\n" + _X_TAIL


_X_START = _x("...")
_X = _x("fact not in effects[action]")
_X_EFFECTS = _x("fact in effects[action]")
_X_ALL = _x("fact in facts")
_X_NONE = _x("fact not in facts")

_ROOM = {"A on": "table", "B on": "table", "C on": "A", "A color": "red"}

EXERCISES = {
    "apply": FunctionBox(
        name="apply",
        function="apply",
        start=_A_START,
        solution=_A,
        visible=[({"color": "red", "place": "house"}, {"color": "blue"}), (_ROOM, {"C on": "table"})],
        hidden=[({}, {}), ({"x": 1}, {}), ({"x": 1, "y": 2}, {"x": 3, "y": 4}), ({"lamp": "on", "door": "open"}, {"door": "closed"}),
                (dict(START), {"B on": "C"}), ({"A on": "B", "B on": "table", "A color": None}, {"A color": "red"})],
        first=[_DOTS],
        picture=apply_picture,
        mistakes=[
            Mistake("none", wrong=_A_NONE,
                    en="`{call}` gives {got}, and it should give {want}: every fact the action does not change becomes `None`, as if nobody knows it any more. That is the frame problem itself. What did the fact hold before the action?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk feit dat de handeling niet verandert wordt `None`, alsof niemand het nog weet. Dat is het frame problem zelf. Wat was de waarde van het feit voor de handeling?"),
            Mistake("whole", wrong=_A_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: a fact the action does not change gets the whole old state as its value. Which entry of `state` belongs to `fact`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een feit dat de handeling niet verandert krijgt de hele oude stand als waarde. Welke waarde in `state` hoort bij `fact`?"),
            Mistake("name", wrong=_A_NAME,
                    en="`{call}` gives {got}, and it should give {want}: a fact the action does not change gets its own name as its value. Where do you look up what the fact held?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een feit dat de handeling niet verandert krijgt de eigen naam als waarde. Waar zoek je op wat het feit was?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the value that `fact` held before the action.",
                      "nl": "Vervang de `...` door de waarde die `fact` had voor de handeling."},
            "arguments": {"en": "The check calls `{call}`, with a state and the changes of an action, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(state, changes)`?",
                          "nl": "De check roept `{call}` aan, met een stand van de wereld en de veranderingen van een handeling, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(state, changes)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a fact the action does not change keep its value from `state`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt een feit dat de handeling niet verandert de waarde uit `state`?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function keep the old value for any state?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Houdt je functie de oude waarde bij elke stand?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return new`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return new`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many facts does each action of the plan change?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel feiten verandert elke handeling van het plan?"},
        },
    ),
    "frame_axioms": FunctionBox(
        name="frame_axioms",
        function="frame_axioms",
        start=_X_START,
        solution=_X,
        visible=[PAIR, ({"paint A blue": {"A color": "blue"}, "move C to table": {"C on": "table"},
                         "move A to B": {"A on": "B"}}, ["A on", "C on", "A color", "C color"])],
        hidden=[({}, ["x"]), ({"a": {}}, []), ({"a": {}}, ["x", "y"]), ({"a": {"x": 1, "y": 2}}, ["x", "y", "z"]),
                (actions(1), facts(1)), (actions(2), facts(2)), ({"a": {"x": 1}, "b": {"x": 2}, "c": {"y": 3}}, ["x", "y"])],
        first=[_DOTS],
        picture=frame_axioms_picture,
        mistakes=[
            Mistake("effects", wrong=_X_EFFECTS,
                    en="`{call}` gives {got}, and it should give {want}: you count the facts an action changes, its effects. A frame axiom says that a fact stays the same: which facts does it need?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de feiten die een handeling verandert, de effecten. Een frame axiom zegt dat een feit hetzelfde blijft: welke feiten hebben er een nodig?"),
            Mistake("all", wrong=_X_ALL,
                    en="`{call}` gives {got}, and it should give {want}: `fact in facts` always holds, so you count every action with every fact. Which pairs need no frame axiom?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `fact in facts` klopt altijd, dus tel je elke handeling met elk feit. Welke paren hebben geen frame axiom nodig?"),
            Mistake("zero", wrong=_X_NONE,
                    en="`{call}` gives {got}, and it should give {want}: `fact not in facts` never holds, so you count nothing. Where are the facts that `action` changes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `fact not in facts` klopt nooit, dus tel je niets. Waar staan de feiten die `action` verandert?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a frame axiom: `action` does not change `fact`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een frame axiom: `action` verandert `fact` niet."},
            "arguments": {"en": "The check calls `{call}`, with the effects of the actions and a list of facts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(effects, facts)`?",
                          "nl": "De check roept `{call}` aan, met de effecten van de handelingen en een lijst feiten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(effects, facts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count each pair of an action and a fact the action does not change?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je elk paar van een handeling en een feit dat de handeling niet verandert?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for any world?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elke wereld?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return count`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return count`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how much faster than the number of blocks do the frame axioms grow?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel sneller dan het aantal blokken groeien de frame axioms?"},
        },
    ),
}

# The lesson is done when these are correct. "relevance" is the choice question at the end.
REQUIRED = ["apply", "frame_axioms", "relevance"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("apply", _A_START, "empty", None),
    ("apply", "", "empty", None),
    ("apply", _A, "correct", None),
    ("apply", _a("state.get(fact)"), "correct", None),
    ("apply", _a("dict(state)[fact]"), "correct", None),
    ("apply", _A_NONE, "wrong", "none"),
    ("apply", _A_WHOLE, "wrong", "whole"),
    ("apply", _A_NAME, "wrong", "name"),
    ("apply", _a('state[fact] if fact != "place" else "garden"'), "wrong", None),
    ("apply", _a("state[fact] if len(state) < 5 else None"), "almost", None),
    ("apply", _a("state[fakt]"), "error", None),
    ("apply", _A.replace("def apply(state, changes):", "def apply(state):"), "error", "arguments"),
    ("apply", _A.replace("    return new\n", "    if len(new) < 0:\n        return new\n"), "wrong", "unreached"),
    ("apply", _A.replace("    return new\n", "    after = new\n"), "wrong", "no-return"),
    ("apply", _A.replace("    return new\n", "    print(new)\n"), "wrong", "prints"),
    ("apply", _A.replace("    return new\n", "    extra = ...\n    return new\n"), "wrong", "dots-left"),
    ("apply", "x = 1\n", "wrong", "no-function"),
    ("frame_axioms", _X_START, "empty", None),
    ("frame_axioms", "", "empty", None),
    ("frame_axioms", _X, "correct", None),
    ("frame_axioms", _x("not fact in effects[action]"), "correct", None),
    ("frame_axioms", _x("fact not in list(effects[action])"), "correct", None),
    ("frame_axioms", _X_EFFECTS, "wrong", "effects"),
    ("frame_axioms", _X_ALL, "wrong", "all"),
    ("frame_axioms", _X_NONE, "wrong", "zero"),
    ("frame_axioms", _x('fact not in effects[action] and action != "paint"'), "wrong", None),
    ("frame_axioms", _x("fact not in effects[action] and len(effects) < 4"), "almost", None),
    ("frame_axioms", _x("fact not in effect[action]"), "error", None),
    ("frame_axioms", _X.replace("def frame_axioms(effects, facts):", "def frame_axioms(effects):"), "error", "arguments"),
    ("frame_axioms", _X.replace("    return count\n", "    if count < 0:\n        return count\n"), "wrong", "unreached"),
    ("frame_axioms", _X.replace("    return count\n", "    total = count\n"), "wrong", "no-return"),
    ("frame_axioms", _X.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("frame_axioms", _X.replace("    return count\n", "    extra = ...\n    return count\n"), "wrong", "dots-left"),
    ("frame_axioms", "x = 1\n", "wrong", "no-function"),
]
