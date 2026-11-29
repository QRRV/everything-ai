# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-golden-years: the golden years of AI, Lisp, microworlds and SHRDLU. A blocks world as a
dictionary that says for each block what it stands on, another block or "table"; a function that tells whether
anything stands on a block; a function that tells whether a move can be made, the way SHRDLU refused what its world
did not allow; and a choice about why a microworld made a program look clever.

A block can be moved when nothing stands on it, and only onto the table, which always has room, or onto a block that
nothing stands on."""
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-golden-years"
LANGS = ("en", "nl")


# ======== the blocks world ================================================================================================

TABLE = "table"
WORLD = {"A": "table", "B": "table", "C": "A"}                  # the world of the lesson: C stands on A
TOWER = {"A": "table", "B": "A", "C": "B"}                      # three blocks in one stack
PICTURE_WORLD = {"A": "table", "B": "A", "C": "B", "D": "table", "E": "D", "F": "table"}   # exercise 1's picture


def is_clear(world: dict, block: str) -> bool:
    """True when nothing stands on block."""
    for other in world:
        if world[other] == block:
            return False
    return True


def can_put(world: dict, block: str, target: str) -> bool:
    """True when block can be put on target: block is clear, and target is the table or a clear block."""
    if block == target or not is_clear(world, block):
        return False
    return target == TABLE or is_clear(world, target)


def stacks(world: dict) -> list:
    """The stacks of a world in which each block holds at most one block, each from the table up."""
    out = []
    for block in world:
        if world[block] == TABLE:
            stack = [block]
            while not is_clear(world, stack[-1]):
                stack.append(next(b for b in world if world[b] == stack[-1]))
            out.append(stack)
    return out


def moves(world: dict) -> list:
    """The moves of a world that the picture of exercise 2 asks about: (block, target), in the order of the grid,
    with None for a move the check leaves out (a block onto itself, or onto what it already stands on)."""
    targets = [TABLE] + list(world)
    return [[(b, t) if b != t and world[b] != t else None for t in targets] for b in world]


def facts() -> dict:
    """The numbers and outcomes the texts and tests rely on."""
    world = dict(WORLD)
    on_table = [b for b in world if world[b] == TABLE]
    world["C"] = "B"
    allowed = [cell for row in moves(WORLD) for cell in row if cell and can_put(WORLD, *cell)]
    return {"clear": {b: is_clear(PICTURE_WORLD, b) for b in PICTURE_WORLD},
            "stacks": stacks(PICTURE_WORLD), "allowed": allowed,
            "example": (on_table, world)}


# ======== small pieces of pictures ========================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_CODE = "var(--ea-font-code)"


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


def _world(world: dict, x0: float, floor: float, size: float, gap: float, marks: dict | None = None) -> list:
    """The blocks of world as squares in stacks on a table line at height floor, from x0. marks: for some blocks a
    small word under the letter and whether that word is wrong, as (word, wrong)."""
    marks = marks or {}
    parts = []
    piles = stacks(world)
    right = x0 + len(piles) * size + (len(piles) - 1) * gap
    parts.append(f'<line x1="{x0 - 10:.1f}" y1="{floor:.1f}" x2="{right + 10:.1f}" y2="{floor:.1f}" '
                 f'style="stroke:var(--ea-ink);stroke-width:2"/>')
    for k, pile in enumerate(piles):
        x = x0 + k * (size + gap)
        for level, block in enumerate(pile):
            y = floor - (level + 1) * size
            word, wrong = marks.get(block, ("", False))
            fill = "var(--ea-inset)" if word else "var(--ea-page)"
            stroke = ("stroke:var(--ea-loss);stroke-width:1.6;stroke-dasharray:4 3" if wrong
                      else "stroke:var(--ea-ink);stroke-width:1.2")
            parts.append(f'<rect x="{x:.1f}" y="{y + 1:.1f}" width="{size:.1f}" height="{size - 2:.1f}" rx="3" '
                         f'style="fill:{fill};{stroke}"/>')
            parts.append(_t(x + size / 2, y + (size / 2 + 2 if not word else size / 2 - 2), block, 13, 600,
                            "var(--ea-ink)", "middle", _CODE))
            if word:
                parts.append(_t(x + size / 2, y + size / 2 + 11, word, 9.5, 600,
                                "var(--ea-loss-text)" if wrong else "var(--ea-ink-2)", "middle"))
    return parts


IDEA_TEXT = {
    "en": {"title": "A blocks world, and the same world as a dictionary",
           "table": "the table", "rule": "each block: what it stands on",
           "alt": "Three blocks on a table: block C stands on block A, and block B stands on the table by itself. Next "
                  "to it, the same world as a Python dictionary, which says that A and B stand on the table and that C "
                  "stands on A."},
    "nl": {"title": "Een blokkenwereld, en dezelfde als dictionary",
           "table": "de tafel", "rule": "per blok: waar het op staat",
           "alt": "Drie blokken op een tafel: blok C staat op blok A, en blok B staat alleen op de tafel. Ernaast "
                  "dezelfde wereld als dictionary in Python, met A en B op de tafel en C op A."},
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    parts = [_t(0, 14, w["title"], 13, 600)]
    floor = 124
    parts += _world(WORLD, 26, floor, 40, 22)
    parts.append(_t(67, floor + 18, w["table"], 11, 400, "var(--ea-ink-2)", "middle"))
    lines = [(0, "world = {")] + [(1, f'"{b}": "{WORLD[b]}",') for b in WORLD] + [(0, "}")]
    for k, (indent, line) in enumerate(lines):   # an SVG text keeps no spaces in front, so the indent is a shift
        parts.append(_t(176 + 28 * indent, 46 + k * 17, line, 11.5, 400, "var(--ea-ink)", "start", _CODE))
    parts.append(_t(176, 46 + len(lines) * 17 + 6, w["rule"], 10.5, 400, "var(--ea-ink-2)"))
    return _svg(floor + 26, w["alt"], parts)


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


def _truths(got, n: int) -> list | None:
    """got as a list of n values `True` or `False`, or None."""
    if not isinstance(got, list) or len(got) != n or not all(isinstance(v, bool) for v in got):
        return None
    return list(got)


YOURS_TEXT = {
    "en": {
        "clear": {"title": "Which blocks your function calls clear",
                  "intro": "Six blocks in three stacks. A block that your `is_clear` calls clear has the word clear on it:",
                  "word": "clear",
                  "none": "Your `is_clear` does not give `True` or `False` for each block yet: the picture appears when it does.",
                  "right": "Only the three blocks at the top, `C`, `E` and `F`, are clear: those are the only blocks a robot arm could pick up. `A` and `B` are stuck under the blocks on top of them.",
                  "yes": "Your `is_clear` calls `{block}` clear, and `{top}` stands on it.",
                  "no": "Your `is_clear` says `{block}` is not clear, and nothing stands on it.",
                  "alt": "Six blocks in three stacks on a table: A, B and C from the bottom up, D and E, and F alone. The blocks your function calls clear have the word clear on them."},
        "put": {"title": "Which moves your function allows",
                "intro": "The world of the exercise. Each cell is your `can_put` for one move: the block of the row onto the target of the column. A dash is a move the check leaves out: a block onto itself, or onto what it already stands on.",
                "put": "put {block}", "on": "on", "yes": "yes", "no": "no", "table": "the table",
                "none": "Your `can_put` does not give `True` or `False` for each move yet: the picture appears when it does.",
                "right": "Only three moves can be made: `B` onto `C`, and `C` onto the table or onto `B`. `A` is stuck under `C`, and nothing can go onto `A` before `C` is moved.",
                "off": "Your `can_put` says {got} to `{block}` onto {target}, and it should say {want}.",
                "alt": "Block C stands on block A, and block B stands on the table. Below, a grid with a row for each block and a column for each target, the table and the three blocks, with yes or no for each move."},
    },
    "nl": {
        "clear": {"title": "Welke blokken je functie vrij noemt",
                  "intro": "Zes blokken in drie stapels. Een blok dat je `is_clear` vrij noemt heeft het woord vrij erop:",
                  "word": "vrij",
                  "none": "Je `is_clear` geeft nog niet voor elk blok `True` of `False`: de afbeelding verschijnt zodra dat zo is.",
                  "right": "Vrij zijn alleen de drie bovenste blokken: `C`, `E` en `F`. Alleen deze blokken kan een robotarm oppakken. `A` en `B` zitten vast onder de blokken erbovenop.",
                  "yes": "Je `is_clear` noemt `{block}` vrij, en `{top}` staat erop.",
                  "no": "Je `is_clear` zegt dat `{block}` niet vrij is, en er staat niets op.",
                  "alt": "Zes blokken in drie stapels op een tafel: A, B en C van onder naar boven, D en E, en F alleen. De blokken die je functie vrij noemt hebben het woord vrij erop."},
        "put": {"title": "Welke zetten je functie toestaat",
                "intro": "De wereld van de oefening. Elk vakje is je `can_put` voor één zet: het blok van de rij op het doel van de kolom. Een streepje is een zet die de check overslaat: een blok op zichzelf, of op wat er al onder staat.",
                "put": "zet {block}", "on": "op", "yes": "ja", "no": "nee", "table": "de tafel",
                "none": "Je `can_put` geeft nog niet voor elke zet `True` of `False`: de afbeelding verschijnt zodra dat zo is.",
                "right": "Er zijn maar drie zetten mogelijk: `B` op `C`, en `C` op de tafel of op `B`. `A` zit vast onder `C`, en er kan niets op `A` voordat `C` weg is.",
                "off": "Je `can_put` zegt {got} tegen `{block}` op {target}, en het moet {want} zijn.",
                "alt": "Blok C staat op blok A, en blok B staat op de tafel. Daaronder een rooster met een rij voor elk blok en een kolom voor elk doel, de tafel en de drie blokken, met ja of nee voor elke zet."},
    },
}


def clear_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["clear"]
    fn = _fn(seen)
    blocks = list(PICTURE_WORLD)
    got = _call(lambda: [fn(dict(PICTURE_WORLD), b) for b in blocks]) if fn is not None else None
    values = _truths(got, len(blocks)) if got is not _STOPPED else None
    if values is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    marks, off = {}, []
    for block, mine in zip(blocks, values):
        right = is_clear(PICTURE_WORLD, block)
        wrong = mine != right
        if mine or wrong:
            marks[block] = (w["word"] if mine else "", wrong)
        if wrong and mine:
            top = next(b for b in PICTURE_WORLD if PICTURE_WORLD[b] == block)
            off.append(w["yes"].format(block=block, top=top))
        elif wrong:
            off.append(w["no"].format(block=block))
    floor = 136
    svg = _svg(floor + 8, w["alt"], _world(PICTURE_WORLD, 70, floor, 42, 28, marks))
    said = _note(" ".join(off), _LOSS_UI) if off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def _target(target: str, lang: str) -> str:
    """How the texts under the picture of exercise 2 name a target: the table in words, a block as code."""
    return YOURS_TEXT[lang]["put"]["table"] if target == TABLE else f"`{target}`"


def put_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["put"]
    fn = _fn(seen)
    cells = [cell for row in moves(WORLD) for cell in row if cell]
    got = _call(lambda: [fn(dict(WORLD), b, t) for b, t in cells]) if fn is not None else None
    values = _truths(got, len(cells)) if got is not _STOPPED else None
    if values is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    said_by = dict(zip(cells, values))
    floor = 70
    parts = _world(WORLD, 20, floor, 30, 16)
    targets = [TABLE] + list(WORLD)
    x0, col, top, row = 70, 64, floor + 28, 26
    parts.append(_t(x0 - 8, top, w["on"], 11, 400, "var(--ea-ink-2)", "end"))
    for k, target in enumerate(targets):
        parts.append(_t(x0 + k * col + col / 2, top, f'"{target}"', 11.5, 600, "var(--ea-ink)", "middle", _CODE))
    off = []
    for r, (block, line) in enumerate(zip(WORLD, moves(WORLD))):
        y = top + 10 + r * row
        parts.append(_t(0, y + 17, w["put"].format(block=block), 11.5, 600, "var(--ea-ink)"))
        for k, cell in enumerate(line):
            x = x0 + k * col
            if cell is None:
                parts.append(_t(x + col / 2, y + 17, "–", 12, 400, "var(--ea-ink-3)", "middle"))
                continue
            mine, right = said_by[cell], can_put(WORLD, *cell)
            word = w["yes"] if mine else w["no"]
            if mine != right:
                parts.append(f'<rect x="{x + 6:.1f}" y="{y + 2:.1f}" width="{col - 12:.1f}" height="{row - 4:.1f}" '
                             f'rx="3" style="fill:none;stroke:var(--ea-loss);stroke-width:1.2;stroke-dasharray:3 3"/>')
                off.append(w["off"].format(got=word, block=block, target=_target(cell[1], lang),
                                           want=w["yes"] if right else w["no"]))
            parts.append(_t(x + col / 2, y + 17, word, 12, 600 if mine else 400,
                            "var(--ea-loss-text)" if mine != right else ("var(--ea-ink)" if mine else "var(--ea-ink-2)"),
                            "middle"))
    svg = _svg(top + 10 + len(WORLD) * row + 4, w["alt"], parts)
    said = _note(" ".join(off), _LOSS_UI) if off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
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

# exercise 1: is_clear
_C_HEAD = ("def is_clear(world, block):\n"
           "    for other in world:\n")
_C_END = ("            return False\n"
          "    return True\n")


def _c(test: str) -> str:
    return _C_HEAD + f"        if {test}:\n" + _C_END


_C_START = _c("...")
_C = _c("world[other] == block")
_C_ITSELF = _c("other == block")
_C_UNDER = _c("world[block] == other")
_C_NOT = _c("world[other] != block")

# exercise 2: can_put
_P_HEAD = ("def can_put(world, block, target):\n"
           "    if block == target or not is_clear(world, block):\n"
           "        return False\n")


def _p(answer: str) -> str:
    return _P_HEAD + f"    return {answer}\n"


_P_START = _p("...")
_P = _p('target == "table" or is_clear(world, target)')
_P_TABLE = _p("is_clear(world, target)")
_P_ONLY_TABLE = _p('target == "table"')
_P_ANYTHING = _p("True")
_P_REVERSED = _p('target == "table" or not is_clear(world, target)')

EXERCISES = {
    "clear": FunctionBox(
        name="clear",
        function="is_clear",
        start=_C_START,
        solution=_C,
        visible=[(WORLD, "A"), (WORLD, "C")],
        hidden=[(WORLD, "B"), (TOWER, "A"), (TOWER, "B"), (TOWER, "C"), ({"A": "table"}, "A"), (WORLD, "table"),
                (PICTURE_WORLD, "D"), (PICTURE_WORLD, "F")],
        first=[_DOTS],
        picture=clear_picture,
        mistakes=[
            Mistake("itself", wrong=_C_ITSELF,
                    en="`{call}` gives {got}, and it should give {want}: your test asks whether `other` is `block` itself, so every block finds itself in the world and is never clear. What does `other` stand on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test vraagt of `other` het blok `block` zelf is, dus vindt elk blok zichzelf in de wereld, en is geen enkel blok vrij. Waar staat `other` op?"),
            Mistake("under", wrong=_C_UNDER,
                    en="`{call}` gives {got}, and it should give {want}: your test looks at what `block` stands on, and not at what stands on `block`. Which way round should the dictionary be read?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test kijkt waar `block` op staat, en niet wat er op `block` staat. Van welke kant lees je de dictionary?"),
            Mistake("not", wrong=_C_NOT,
                    en="`{call}` gives {got}, and it should give {want}: your test is true for the first block that does not stand on `block`, so the loop stops there with `False`. Which comparison finds a block that does stand on it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test is waar bij het eerste blok dat niet op `block` staat, dus stopt de loop daar met `False`. Welke vergelijking vindt een blok dat er wel op staat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is `True` when `other` stands on `block`.",
                      "nl": "Vervang de `...` door een test die `True` is als `other` op `block` staat."},
            "arguments": {"en": "The check calls `{call}`, with a world and a block, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(world, block)`?",
                          "nl": "De check roept `{call}` aan, met een wereld en een blok, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(world, block)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test look up what `other` stands on, and compare that with `block`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zoekt je test op waar `other` op staat, en vergelijkt je test dat met `block`?"},
            "almost": {"en": "Right for the world of the lesson. But `{call}` gives {got}, and it should give {want}. Does your test use `world`, `other` and `block`, and no fixed names of blocks?",
                       "nl": "Goed voor de wereld van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je test `world`, `other` en `block`, en geen vaste namen van blokken?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still have `return False` in the loop and `return True` under it?",
                          "nl": "Met `{call}` geeft je functie niets terug. Staat er nog `return False` in de loop en `return True` eronder?"},
            "correct": {"en": "Right in all {n} cases. The loop stops at the first block that stands on `block`; only when it finds none does the function reach `return True`. In the picture: which blocks could a robot arm pick up?",
                        "nl": "Goed in alle {n} gevallen. De loop stopt bij het eerste blok dat op `block` staat; pas als de loop er geen vindt, komt de functie bij `return True`. In de afbeelding: welke blokken kan een robotarm oppakken?"},
        },
    ),
    "put": FunctionBox(
        name="put",
        function="can_put",
        start=_P_START,
        solution=_P,
        names={"is_clear": is_clear},
        visible=[(WORLD, "C", "table"), (WORLD, "C", "B"), (WORLD, "B", "A")],
        hidden=[(TOWER, "B", "table"), (WORLD, "B", "C"), (WORLD, "A", "B"), (WORLD, "B", "B"), (TOWER, "C", "table"),
                (TOWER, "A", "C"), (TOWER, "C", "A"), ({"A": "table", "B": "table"}, "A", "B"),
                (PICTURE_WORLD, "F", "C"), (PICTURE_WORLD, "E", "B")],
        first=[_DOTS],
        picture=put_picture,
        mistakes=[
            Mistake("table", wrong=_P_TABLE,
                    en="`{call}` gives {got}, and it should give {want}: your function asks `is_clear` about the table too, and blocks stand on the table, so the table is never clear. Which target always has room?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vraagt `is_clear` ook naar de tafel, en er staan blokken op de tafel, dus is de tafel nooit vrij. Welk doel heeft altijd plaats?"),
            Mistake("only-table", wrong=_P_ONLY_TABLE,
                    en="`{call}` gives {got}, and it should give {want}: your function allows only moves onto the table, so no block can ever go on top of another. When can a block go onto another block?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie staat alleen zetten op de tafel toe, dus kan er nooit een blok op een ander blok. Wanneer kan een blok op een ander blok?"),
            Mistake("anything", wrong=_P_ANYTHING,
                    en="`{call}` gives {got}, and it should give {want}: your function allows a block onto a block that something already stands on. What should it ask about the target?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie zet een blok op een blok waar al iets op staat. Wat moet je functie over het doel vragen?"),
            Mistake("reversed", wrong=_P_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your function allows a block onto a target that is covered, and refuses a target that is clear. Which way round should the test on the target be?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie staat een blok toe op een doel waar al iets op staat, en weigert een doel dat vrij is. Hoe moet de test op het doel om?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is `True` when `target` has room for a block.",
                      "nl": "Vervang de `...` door een test die `True` is als er op `target` plaats is voor een blok."},
            "arguments": {"en": "The check calls `{call}`, with a world, a block and a target, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(world, block, target)`?",
                          "nl": "De check roept `{call}` aan, met een wereld, een blok en een doel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(world, block, target)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your answer `True` when `target` is the table, or a block that nothing stands on?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je antwoord `True` als `target` de tafel is, of een blok waar niets op staat?"},
            "almost": {"en": "Right for the three moves of the lesson. But `{call}` gives {got}, and it should give {want}. Does your test ask `is_clear` about `target`, and use no fixed names of blocks?",
                       "nl": "Goed voor de drie zetten van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Vraagt je test `is_clear` naar `target`, zonder vaste namen van blokken?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a line that starts with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een regel die met `return` begint?"},
            "correct": {"en": "Right in all {n} cases. Your function refuses what the world does not allow, as SHRDLU did. In the picture: how many moves are left for block `A`, and why?",
                        "nl": "Goed in alle {n} gevallen. Je functie weigert wat de wereld niet toestaat, zoals SHRDLU deed. In de afbeelding: hoeveel zetten zijn er over voor blok `A`, en waarom?"},
        },
    ),
}

# The lesson is done when these are correct. "small" is the choice question at the end.
REQUIRED = ["clear", "put", "small"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("clear", _C_START, "empty", None),
    ("clear", "", "empty", None),
    ("clear", _C, "correct", None),
    ("clear", _c("block == world[other]"), "correct", None),
    ("clear", _c("world[other] == block and other != block"), "correct", None),
    ("clear", _C_ITSELF, "wrong", "itself"),
    ("clear", _C_UNDER, "wrong", "under"),
    ("clear", _C_NOT, "wrong", "not"),
    ("clear", _c("world[other] == other"), "wrong", None),
    ("clear", _c('world[other] == block and other == "C"'), "almost", None),
    ("clear", _c("world[othr] == block"), "error", None),
    ("clear", _C.replace("def is_clear(world, block):", "def is_clear(world):"), "error", "arguments"),
    ("clear", _C.replace("            return False\n", "            found = other\n").replace("    return True\n", ""),
     "wrong", "no-return"),
    ("clear", _C.replace("    return True\n", "    print(True)\n"), "wrong", "prints"),
    ("clear", _C.replace("    return True\n", "    extra = ...\n    return True\n"), "wrong", "dots-left"),
    ("clear", "x = 1\n", "wrong", "no-function"),
    ("put", _P_START, "empty", None),
    ("put", "", "empty", None),
    ("put", _P, "correct", None),
    ("put", _p('is_clear(world, target) or target == "table"'), "correct", None),
    ("put", _p('is_clear(world, target) or "table" == target'), "correct", None),
    ("put", _P_TABLE, "wrong", "table"),
    ("put", _P_ONLY_TABLE, "wrong", "only-table"),
    ("put", _P_ANYTHING, "wrong", "anything"),
    ("put", _P_REVERSED, "wrong", "reversed"),
    ("put", _p('target != "table"'), "wrong", None),
    ("put", _p('target == "table" or target == "B"'), "almost", None),
    ("put", _p('target == "table" or is_clear(world, targt)'), "error", None),
    ("put", _P.replace("def can_put(world, block, target):", "def can_put(world, block):"), "error", "arguments"),
    ("put", _P.replace("        return False\n", "        answer = False\n").replace("    return target", "    answer = target"),
     "wrong", "no-return"),
    ("put", _P.replace('    return target == "table" or is_clear(world, target)\n',
                       '    print(target == "table" or is_clear(world, target))\n'), "wrong", "prints"),
    ("put", _P.replace("    return target", "    extra = ...\n    return target"), "wrong", "dots-left"),
    ("put", "x = 1\n", "wrong", "no-function"),
]
