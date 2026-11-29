# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-connectionist-revival: neural networks come back in the 1980s, with Hopfield's network
and the PDP group, and win the prizes decades later. A small Hopfield network in NumPy: neurons that are 1 (on) or -1
(off), every neuron linked to every other; a function that stores a pattern in the weights, and a function that lets the
network settle from a damaged pattern into the stored one; and a choice about what the Nobel Prize in Physics 2024
was for.

Storing a pattern: the weight between two different neurons is the product of their values, 1 when they agree and -1
when they do not, and a neuron has no link to itself. Settling: each neuron in turn looks at the weighted sum of the
others, `np.dot(w[i], state)`, and becomes 1 when that sum is 0 or more, and -1 otherwise, until a whole round changes
nothing. With the plus and the cross of the lesson stored, a plus with its four corners switched on settles into the
plus."""
import html

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-connectionist-revival"
LANGS = ("en", "nl")


# ======== the patterns ===================================================================================================

def _pattern(rows: list) -> list:
    return [1 if c == "#" else -1 for row in rows for c in row]


PLUS = _pattern(["..#..", "..#..", "#####", "..#..", "..#.."])
CROSS = _pattern(["#...#", ".#.#.", "..#..", ".#.#.", "#...#"])
CORNERS = [0, 4, 20, 24]
NOISY = [-v if k in CORNERS else v for k, v in enumerate(PLUS)]       # the plus with its corners on: plus or cross?
NOISY_CROSS = [-v if k in (2, 12, 22) else v for k, v in enumerate(CROSS)]
SIX = [1, 1, 1, -1, -1, -1]                                           # the small pattern of the checks
SIDE = 5


def weights(pattern: list) -> np.ndarray:
    """The weights that store one pattern: the product of two values, and 0 between a neuron and itself."""
    n = len(pattern)
    w = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                w[i][j] = pattern[i] * pattern[j]
    return w


def store(patterns: list) -> np.ndarray:
    """The weights that store several patterns: the sum of the weights of each."""
    return sum(weights(p) for p in patterns)


def settle(patterns: list, state: list) -> list:
    """The state the network settles into from state, with the patterns stored, neuron after neuron, round after round."""
    w = store(patterns)
    state = list(state)
    changed = True
    while changed:
        changed = False
        for i in range(len(state)):
            new = 1 if np.dot(w[i], state) >= 0 else -1
            if new != state[i]:
                state[i] = new
                changed = True
    return state


def numbers() -> dict:
    """The numbers and outcomes the texts and tests rely on."""
    w = weights([1, -1, 1])
    return {"small": w.tolist(), "on": PLUS.count(1), "agree": int(np.dot(PLUS, CROSS)),
            "settles": settle([PLUS, CROSS], NOISY) == PLUS, "cross": settle([PLUS, CROSS], NOISY_CROSS) == CROSS,
            "six": settle([SIX], [1, -1, 1, -1, -1, -1]), "dark": settle([PLUS], [-1] * 25) == PLUS}


# ======== small pieces of pictures ========================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _grid(x0: float, y0: float, values: list, cell: float, kind: str = "state", wrong: set | None = None,
          self_k: int | None = None) -> list:
    """A 5 by 5 grid of cells from (x0, y0). kind "state": 1 is a cell in ink (on), -1 a cell like the page (off).
    kind "weights": 1 is orange, -1 a faint orange, anything else like the page; the cell self_k (the neuron itself)
    gets a dot. Cells in wrong get a dashed border in the color of mistakes."""
    wrong = wrong or set()
    parts = []
    for k, v in enumerate(values):
        x, y = x0 + (k % SIDE) * cell, y0 + (k // SIDE) * cell
        if kind == "weights":
            fill = {1: "var(--ea-param)", -1: "var(--ea-param-wash)"}.get(v, "var(--ea-page)")
        else:
            fill = "var(--ea-ink)" if v == 1 else "var(--ea-page)"
        parts.append(f'<rect x="{x + 0.5:.1f}" y="{y + 0.5:.1f}" width="{cell - 1:.1f}" height="{cell - 1:.1f}" rx="1.5" '
                     f'style="fill:{fill};stroke:var(--ea-line);stroke-width:0.8"/>')
        if k == self_k:
            parts.append(f'<circle cx="{x + cell / 2:.1f}" cy="{y + cell / 2:.1f}" r="1.6" style="fill:var(--ea-ink-3)"/>')
    for k in sorted(wrong):
        x, y = x0 + (k % SIDE) * cell, y0 + (k // SIDE) * cell
        parts.append(f'<rect x="{x + 1.5:.1f}" y="{y + 1.5:.1f}" width="{cell - 3:.1f}" height="{cell - 3:.1f}" rx="1.5" '
                     f'style="fill:none;stroke:var(--ea-loss);stroke-width:1.4;stroke-dasharray:2.5 2"/>')
    return parts


def _arrow(x1: float, y: float, x2: float) -> list:
    return [f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2 - 5:.1f}" y2="{y:.1f}" style="stroke:var(--ea-ink-2);stroke-width:1.3"/>',
            f'<polygon points="{x2:.1f},{y:.1f} {x2 - 6:.1f},{y - 3.5:.1f} {x2 - 6:.1f},{y + 3.5:.1f}" '
            f'style="fill:var(--ea-ink-2)"/>']


IDEA_TEXT = {
    "en": {"title": "A Hopfield network fills in what it remembers",
           "stored": "stored", "start": "start", "end": "settled",
           "rule": "each neuron in turn follows the weighted sum of the others",
           "alt": "Three grids of 5 by 5 cells. Left, the stored pattern: a plus. In the middle, the start: the same "
                  "plus with its four corners switched on as well. Right, where the network settles: the plus again, "
                  "with the corners off."},
    "nl": {"title": "Een Hopfield network vult aan wat het onthoudt",
           "stored": "opgeslagen", "start": "begin", "end": "tot rust",
           "rule": "elk neuron volgt om de beurt de gewogen som van de andere",
           "alt": "Drie roosters van 5 bij 5 vakjes. Links het opgeslagen patroon: een plus. In het midden het begin: "
                  "dezelfde plus, met ook de vier hoeken aan. Rechts waar het netwerk tot rust komt: weer de plus, "
                  "met de hoeken uit."},
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    cell, y0 = 14, 26
    xs = [10, 130, 250]
    parts = [_t(0, 14, w["title"], 13, 600)]
    for x, values, label in zip(xs, [PLUS, NOISY, settle([PLUS], NOISY)], ["stored", "start", "end"]):
        parts += _grid(x, y0, values, cell)
        parts.append(_t(x + 35, y0 + 5 * cell + 16, w[label], 11, 600, "var(--ea-ink)", "middle"))
    parts += _arrow(xs[0] + 78, y0 + 35, xs[1] - 8) + _arrow(xs[1] + 78, y0 + 35, xs[2] - 8)
    parts.append(_t(165, y0 + 5 * cell + 38, w["rule"], 10.5, 400, "var(--ea-ink-2)", "middle"))
    return _svg(y0 + 5 * cell + 46, w["alt"], parts)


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


def _square(got, n: int) -> list | None:
    """got as an n by n list of numbers, or None."""
    try:
        a = np.array(got, dtype=float)
    except (TypeError, ValueError):
        return None
    if a.shape != (n, n) or not np.all(np.isfinite(a)):
        return None
    return a.tolist()


def _states(got, n: int) -> list | None:
    """got as a list of n values 1 or -1, or None."""
    if not isinstance(got, (list, np.ndarray)) or len(got) != n:
        return None
    out = []
    for v in got:
        if isinstance(v, (bool, np.bool_)) or v not in (1, -1):
            return None
        out.append(int(v))
    return out


MIDDLE, CORNER = 12, 0   # the two neurons whose weights exercise 1's picture shows

YOURS_TEXT = {
    "en": {
        "weights": {"title": "What two neurons of your network remember",
                    "intro": "Your `weights` for the plus of the lesson. Each grid shows the weights of one neuron to all 25 neurons, each weight in the place of the neuron it goes to: orange is 1, faint orange is −1, and the dot is the neuron itself.",
                    "pattern": "the plus", "middle": "middle neuron", "corner": "corner neuron",
                    "none": "Your `weights` does not give back 25 rows of 25 numbers for the plus yet: the picture appears when it does.",
                    "right": "The middle neuron is on, so its weights look like the plus itself: 1 to every neuron that is on, −1 to every neuron that is off. The corner neuron is off, so its weights are the plus turned around. Each neuron keeps the whole pattern, seen from where it stands.",
                    "off": "{k} of the 50 weights in the two grids differ from what storing the plus gives; they have a dashed border.",
                    "alt": "Three grids of 5 by 5 cells: the plus, then the weights of the middle neuron, which look like the plus, then the weights of a corner neuron, which look like the plus turned around."},
        "settle": {"title": "Where your network settles",
                   "intro": "The network stores the plus and the cross of the lesson, and starts from the plus with its four corners on. On the right is where your `settle` ends:",
                   "plus": "stored", "cross": "stored", "start": "start", "yours": "yours",
                   "none": "Your `settle` does not give back 25 values of 1 or −1 yet: the picture appears when it does.",
                   "right": "Your network settles into the plus. The corners pull toward the cross, but most of the other neurons fit the plus, so the weighted sum switches each corner off.",
                   "off": "Your `settle` ends with {k} cells that differ from the plus; they have a dashed border.",
                   "alt": "Four grids of 5 by 5 cells: the stored plus, the stored cross, the start, which is the plus with its corners on, and the state where your function ends."},
    },
    "nl": {
        "weights": {"title": "Wat twee neuronen van je netwerk onthouden",
                    "intro": "Je `weights` voor de plus van de les. Elk rooster toont de weights van één neuron naar alle 25 neuronen, elke weight op de plek van het neuron waar de weight naartoe gaat: oranje is 1, vaag oranje is −1, en de stip is het neuron zelf.",
                    "pattern": "de plus", "middle": "middelste neuron", "corner": "hoekneuron",
                    "none": "Je `weights` geeft voor de plus nog geen 25 rijen van 25 getallen terug: de afbeelding verschijnt zodra dat zo is.",
                    "right": "Het middelste neuron staat aan, dus lijken de weights van dit neuron op de plus zelf: 1 naar elk neuron dat aan staat, −1 naar elk neuron dat uit staat. Het hoekneuron staat uit, dus zijn de weights van de hoek de plus omgedraaid. Elk neuron bewaart het hele patroon, gezien vanaf de eigen plek.",
                    "off": "{k} van de 50 weights in de twee roosters wijken af van wat het opslaan van de plus geeft; deze weights hebben een gestippelde rand.",
                    "alt": "Drie roosters van 5 bij 5 vakjes: de plus, dan de weights van het middelste neuron, precies in de vorm van de plus, en dan de weights van een hoekneuron, in de vorm van de omgedraaide plus."},
        "settle": {"title": "Waar je netwerk tot rust komt",
                   "intro": "Het netwerk slaat de plus en het kruis van de les op, en begint bij de plus met de vier hoeken aan. Rechts staat waar je `settle` eindigt:",
                   "plus": "opgeslagen", "cross": "opgeslagen", "start": "begin", "yours": "van jou",
                   "none": "Je `settle` geeft nog geen 25 waarden 1 of −1 terug: de afbeelding verschijnt zodra dat zo is.",
                   "right": "Je netwerk komt tot rust in de plus. De hoeken trekken richting het kruis, en toch passen de meeste andere neuronen bij de plus, dus zet de gewogen som elke hoek uit.",
                   "off": "Je `settle` eindigt met {k} vakjes die afwijken van de plus; deze vakjes hebben een gestippelde rand.",
                   "alt": "Vier roosters van 5 bij 5 vakjes: de opgeslagen plus, het opgeslagen kruis, het begin, de plus met de hoeken aan, en de stand waar je functie eindigt."},
    },
}


def weights_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["weights"]
    fn = _fn(seen)
    got = _call(lambda: fn(list(PLUS))) if fn is not None else None
    mine = _square(got, len(PLUS)) if got is not _STOPPED else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    right = weights(PLUS).tolist()
    cell, y0, xs = 14, 4, [10, 130, 250]
    parts = _grid(xs[0], y0, PLUS, cell)
    k_off = 0
    for x, neuron in zip(xs[1:], (MIDDLE, CORNER)):
        row = [int(v) if v in (1, -1, 0) else 2 for v in mine[neuron]]
        wrong = {j for j in range(len(PLUS)) if mine[neuron][j] != right[neuron][j]}
        k_off += len(wrong)
        parts += _grid(x, y0, row, cell, "weights", wrong, neuron)
    for x, key in zip(xs, ("pattern", "middle", "corner")):
        parts.append(_t(x + 35, y0 + 5 * cell + 16, w[key], 11, 600, "var(--ea-ink)", "middle"))
    svg = _svg(y0 + 5 * cell + 22, w["alt"], parts)
    said = _note(w["off"].format(k=k_off), _LOSS_UI) if k_off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def settle_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["settle"]
    fn = _fn(seen)
    got = _call(lambda: fn([list(PLUS), list(CROSS)], list(NOISY))) if fn is not None else None
    mine = _states(got, len(PLUS)) if got is not _STOPPED else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    right = settle([PLUS, CROSS], NOISY)
    wrong = {k for k in range(len(PLUS)) if mine[k] != right[k]}
    cell, y0, xs = 11, 4, [6, 89, 172, 269]
    parts = []
    for x, values, key in zip(xs, [PLUS, CROSS, NOISY, mine], ["plus", "cross", "start", "yours"]):
        parts += _grid(x, y0, values, cell, "state", wrong if key == "yours" else None)
        parts.append(_t(x + 27.5, y0 + 5 * cell + 15, w[key], 10.5, 600, "var(--ea-ink)", "middle"))
    parts += _arrow(xs[2] + 62, y0 + 27, xs[3] - 6)
    svg = _svg(y0 + 5 * cell + 21, w["alt"], parts)
    said = _note(w["off"].format(k=len(wrong)), _LOSS_UI) if wrong else _note(w["right"])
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


def _matrix(v) -> str:
    """A value for the messages: a matrix as nested lists, whole numbers without a decimal point."""
    try:
        a = np.array(v, dtype=float)
    except (TypeError, ValueError):
        return repr(v)
    if a.size and np.all(np.isfinite(a)) and np.all(a == np.round(a)):
        return repr(a.astype(int).tolist())
    return repr(np.round(a, 4).tolist())


# exercise 1: weights
_W_HEAD = ("import numpy as np\n"
           "\n"
           "def weights(pattern):\n"
           "    n = len(pattern)\n"
           "    w = np.zeros((n, n))\n"
           "    for i in range(n):\n"
           "        for j in range(n):\n"
           "            if i != j:\n")
_W_END = "    return w\n"


def _w(fill: str) -> str:
    return _W_HEAD + f"                w[i, j] = {fill}\n" + _W_END


_W_START = _w("...")
_W = _w("pattern[i] * pattern[j]")
_W_PLUS = _w("pattern[i] + pattern[j]")
_W_ONE = _w("pattern[i]")
_W_SELF = _w("pattern[i] * pattern[i]")

# exercise 2: settle
_S_HEAD = ("import numpy as np\n"
           "\n"
           "def settle(patterns, state):\n"
           "    n = len(state)\n"
           "    w = np.zeros((n, n))\n"
           "    for pattern in patterns:\n"
           "        w = w + weights(pattern)\n"
           "    changed = True\n"
           "    while changed:\n"
           "        changed = False\n"
           "        for i in range(n):\n"
           "            new = -1\n")
_S_END = ("                new = 1\n"
          "            if new != state[i]:\n"
          "                state[i] = new\n"
          "                changed = True\n"
          "    return state\n")


def _s(fill: str) -> str:
    return _S_HEAD + f"            if {fill} >= 0:\n" + _S_END


_S_START = _s("...")
_S = _s("np.dot(w[i], state)")
_S_ALL = _s("np.sum(state)")
_S_SUM = _s("np.sum(w[i])")
_S_ROW = _s("np.dot(w[i], w[i])")

EIGHT = [[1, 1, 1, 1, -1, -1, -1, -1], [1, -1, 1, -1, 1, -1, 1, -1]]   # two patterns of eight neurons that agree in half

EXERCISES = {
    "weights": FunctionBox(
        name="weights",
        function="weights",
        start=_W_START,
        solution=_W,
        visible=[([1, -1, 1],), ([1, 1, -1, -1],)],
        hidden=[(list(SIX),), ([-1, -1],), ([1],), ([1, -1, -1, 1, 1],), ([-1, 1, 1, 1, -1, -1],), (list(EIGHT[1]),)],
        show=_matrix,
        first=[_DOTS],
        picture=weights_picture,
        mistakes=[
            Mistake("plus", wrong=_W_PLUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you add the two values, so two neurons that are both off get −2, and two that disagree get 0. Which way of combining 1 and −1 gives 1 when they agree and −1 when they do not?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt de twee waarden op, dus krijgen twee neuronen die allebei uit staan −2, en twee neuronen met verschillende waarden 0. Welke manier om 1 en −1 te combineren geeft 1 bij twee gelijke waarden en −1 bij twee verschillende?"),
            Mistake("one", wrong=_W_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your weight looks only at neuron `i`, so the whole row of a neuron that is on is 1. Does the weight also depend on neuron `j`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je weight kijkt alleen naar neuron `i`, dus is de hele rij van een neuron dat aan staat 1. Hangt de weight ook af van neuron `j`?"),
            Mistake("self", wrong=_W_SELF,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you multiply the value of neuron `i` by itself, which is always 1. Which two neurons does the weight `w[i, j]` connect?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je vermenigvuldigt de waarde van neuron `i` met zichzelf, en dat is altijd 1. Welke twee neuronen verbindt de weight `w[i, j]`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the weight between neuron `i` and neuron `j`: 1 when their values in `pattern` agree, and −1 when they do not.",
                      "nl": "Vervang de `...` door de weight tussen neuron `i` en neuron `j`: 1 als de twee waarden in `pattern` gelijk zijn, en anders −1."},
            "arguments": {"en": "The check calls `{call}`, with one pattern, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(pattern)`?",
                          "nl": "De check roept `{call}` aan, met één patroon, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pattern)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your weight 1 when the values of neuron `i` and neuron `j` agree, and −1 when they differ?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je weight 1 als de waarden van neuron `i` en neuron `j` gelijk zijn, en anders −1?"},
            "almost": {"en": "Right for the patterns of the lesson. But `{call}` gives `{got}`, and it should give `{want}`. Does your weight use only `pattern`, `i` and `j`, and work for a pattern of any length?",
                       "nl": "Goed voor de patronen van de les. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je weight alleen `pattern`, `i` en `j`, en werkt het voor een patroon van elke lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return w`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return w`?"},
            "correct": {"en": "Right in all {n} cases. Each weight says whether two neurons agree in the pattern, so the whole pattern is spread over the connections. In the picture: what does the row of a neuron that is off look like?",
                        "nl": "Goed in alle {n} gevallen. Elke weight zegt of twee neuronen het eens zijn in het patroon, dus zit het hele patroon verspreid over de verbindingen. In de afbeelding: hoe ziet de rij van een neuron eruit dat uit staat?"},
        },
    ),
    "settle": FunctionBox(
        name="settle",
        function="settle",
        start=_S_START,
        solution=_S,
        names={"weights": weights},
        visible=[([list(SIX)], [1, -1, 1, -1, -1, -1])],
        hidden=[([list(SIX)], [1, 1, -1, -1, -1, -1]), ([list(SIX)], list(SIX)), ([list(SIX)], [-1, -1, -1, -1, -1, -1]),
                ([list(SIX)], [1, 1, 1, 1, 1, 1]), (EIGHT, [1, 1, 1, -1, -1, -1, -1, -1]),
                (EIGHT, [1, -1, 1, -1, 1, -1, 1, 1]), (EIGHT, [-1, 1, 1, 1, -1, -1, -1, -1])],
        first=[_DOTS],
        picture=settle_picture,
        mistakes=[
            Mistake("all", wrong=_S_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you add up the states of all neurons, without the weights, so every neuron follows the majority and the stored pattern plays no part. Where are the patterns kept?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de standen van alle neuronen op, zonder de weights, dus volgt elk neuron de meerderheid en speelt het opgeslagen patroon geen rol. Waar zitten de patronen?"),
            Mistake("sum", wrong=_S_SUM,
                    en="`{call}` gives {got}, and it should give {want}: you add up the weights of neuron `i` without the states of the other neurons, so the start plays no part. What should each weight be multiplied by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de weights van neuron `i` op zonder de stand van de andere neuronen, dus speelt het begin geen rol. Waarmee moet elke weight vermenigvuldigd worden?"),
            Mistake("row", wrong=_S_ROW,
                    en="`{call}` gives {got}, and it should give {want}: you multiply the row of neuron `i` by itself, which is never below 0, so every neuron switches on. The weights of neuron `i` should meet the values of which neurons?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vermenigvuldigt de rij van neuron `i` met zichzelf, en dat is nooit onder 0, dus gaat elk neuron aan. Met de waarden van welke neuronen moet je de weights van neuron `i` vermenigvuldigen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the weighted sum of neuron `i`: its weights to all neurons, times their states, added up.",
                      "nl": "Vervang de `...` door de gewogen som van neuron `i`: de weights van dit neuron naar alle neuronen, keer de stand van elk neuron, opgeteld."},
            "arguments": {"en": "The check calls `{call}`, with a list of patterns and a start, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(patterns, state)`?",
                          "nl": "De check roept `{call}` aan, met een lijst met patronen en een begin, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(patterns, state)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test take the weights of neuron `i`, times the states of all neurons, added up?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt je test de weights van neuron `i`, keer de stand van alle neuronen, opgeteld?"},
            "almost": {"en": "Right for the pattern of the lesson. But `{call}` gives {got}, and it should give {want}. Does your test use only `w`, `i` and `state`?",
                       "nl": "Goed voor het patroon van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je test alleen `w`, `i` en `state`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return state`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return state`?"},
            "slow": {"en": "Your `settle` is still not done after a few seconds: some neuron switches in every round, so `changed` never stays `False`. Does your test depend on the weights and the states of the other neurons?",
                     "nl": "Je `settle` is na een paar seconden nog niet klaar: in elke ronde gaat er een neuron om, dus blijft `changed` nooit `False`. Hangt je test af van de weights en de stand van de andere neuronen?"},
            "correct": {"en": "Right in all {n} cases. Neuron after neuron follows the weighted sum of the others, until a round changes nothing: the network has settled. In the picture: which pattern does a plus with its corners on settle into?",
                        "nl": "Goed in alle {n} gevallen. Neuron na neuron volgt de gewogen som van de andere, tot een ronde niets verandert: het netwerk is tot rust gekomen. In de afbeelding: in welk patroon komt een plus met de hoeken aan tot rust?"},
        },
    ),
}

# The lesson is done when these are correct. "prize" is the choice question at the end.
REQUIRED = ["weights", "settle", "prize"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("weights", _W_START, "empty", None),
    ("weights", "", "empty", None),
    ("weights", _W, "correct", None),
    ("weights", _w("pattern[j] * pattern[i]"), "correct", None),
    ("weights", _w("1 if pattern[i] == pattern[j] else -1"), "correct", None),
    ("weights", _W_PLUS, "wrong", "plus"),
    ("weights", _W_ONE, "wrong", "one"),
    ("weights", _W_SELF, "wrong", "self"),
    ("weights", _w("-pattern[i] * pattern[j]"), "wrong", None),
    ("weights", _w("pattern[i] * pattern[j] * (n < 5)"), "almost", None),
    ("weights", _w("pattern[i] * patern[j]"), "error", None),
    ("weights", _W.replace("def weights(pattern):", "def weights(pattern, n):"), "error", "arguments"),
    ("weights", _W.replace("    return w\n", ""), "wrong", "no-return"),
    ("weights", _W.replace("    return w\n", "    print(w)\n"), "wrong", "prints"),
    ("weights", _W.replace("    return w\n", "    extra = ...\n    return w\n"), "wrong", "dots-left"),
    ("weights", "x = 1\n", "wrong", "no-function"),
    ("settle", _S_START, "empty", None),
    ("settle", "", "empty", None),
    ("settle", _S, "correct", None),
    ("settle", _s("w[i] @ np.array(state)"), "correct", None),
    ("settle", _s("np.dot(state, w[i])"), "correct", None),
    ("settle", _S_ALL, "wrong", "all"),
    ("settle", _S_SUM, "wrong", "sum"),
    ("settle", _S_ROW, "wrong", "row"),
    ("settle", _s("state[i]"), "wrong", None),
    ("settle", _s("np.dot(w[i], state) * (n < 7)"), "almost", None),
    ("settle", _s("-state[i]"), "slow", None),
    ("settle", _s("np.dot(w[i], stat)"), "error", None),
    ("settle", _S.replace("def settle(patterns, state):", "def settle(state):"), "error", "arguments"),
    ("settle", _S.replace("    return state\n", ""), "wrong", "no-return"),
    ("settle", _S.replace("    return state\n", "    print(state)\n"), "wrong", "prints"),
    ("settle", _S.replace("    return state\n", "    extra = ...\n    return state\n"), "wrong", "dots-left"),
    ("settle", "x = 1\n", "wrong", "no-function"),
]
