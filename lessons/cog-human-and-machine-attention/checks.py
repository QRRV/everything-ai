# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-human-and-machine-attention: looks counts how many items a search looks at, one after
another, before it finds a target defined by two features, and blend gives the weighted average that attention in a
transformer computes over all inputs at once.

Sources, read for this lesson:
- English Wikipedia, "Feature integration theory": "Feature integration theory is a theory of attention developed in
  1980 by Anne Treisman and Garry Gelade"; in the first stage, "different parts of the brain automatically gather
  information about basic features"; in the second, "a subject combines individual features of an object to perceive
  the whole object"; "Feature searches can be performed fast and pre-attentively for targets defined by only one
  feature"; "conjunction searches occur with the combination of two or more features and are identified serially.";
  "Conjunction search is much slower than feature search and requires conscious attention and effort."; reference:
  Anne Treisman and Garry Gelade, "A feature-integration theory of attention", Cognitive Psychology 12 (1980), 97-136.
- "5.4. Feature Integration Theory", in Chapter 5: Attention of an open textbook on sensation and perception
  (pressbooks.cuny.edu/sensationandperception/chapter/feature-integration-theory): "Treisman proposed that visual
  processing occurs in two distinct stages."; "processed automatically and in parallel across the visual field";
  "Reaction time remains constant regardless of the number of distractors"; "Reaction time increases with more
  distractors because focused attention is required to bind features together"; "leading to slower, serial processing
  as items are examined one at a time".
- Vaswani, Shazeer, Parmar and others, "Attention Is All You Need" (arXiv 1706.03762, version 7): "An attention
  function can be described as mapping a query and a set of key-value pairs to an output, where the query, keys,
  values, and output are all vectors."; "The output is computed as a weighted sum of the values, where the weight
  assigned to each value is computed by a compatibility function of the query with the corresponding key."

looks is a model of a search that looks at one item after another and stops at the target: it counts looks, not
milliseconds, and says nothing about how long a look takes. The displays of big and small Xs and Os, and the values
and weights of blend, are made up for this lesson; the displays use size as the first feature so that color keeps its
role in the course. Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-human-and-machine-attention"
LANGS = ("en", "nl")
# ======== the course's numbers ============================================================================================

# an item of a display is two letters: its size, "b" big or "s" small, and its shape, "X", "O" or "T"
SIZE_NAMES = {"b": "big", "s": "small"}
SHAPES = {"X": "X", "O": "O", "T": "T"}
COUNTS = [4, 8, 12, 16, 20]   # the numbers of items in the displays of the picture of looks
# made-up values of four inputs, with the weights a query gives them: mixed, and all on one input
VALUES = [0, 4, 6, 10]
WEIGHTS = [0.1, 0.2, 0.6, 0.1]
SPOT = [0.0, 0.0, 1.0, 0.0]


def looks(items, size, shape):
    """How many items a search looks at, one after another, until it finds the item with this size and this shape;
    every item when the target is absent."""
    n = 0
    for item in items:
        n = n + 1
        if item[0] == size and item[1] == shape:
            return n
    return n


def blend(values, weights):
    """The weighted average of the values, each counted with its own weight, all at once."""
    total = 0
    for k in range(len(values)):
        total = total + weights[k] * values[k]
    return total


def display(count: int, place):
    """A made-up display of count items for the target sO, a small O: small Xs and big Os in turn, with the target at
    place, or without the target when place is None."""
    others = ["sX" if k % 2 == 0 else "bO" for k in range(count - (place is not None))]
    return others if place is None else others[:place] + ["sO"] + others[place:]


def searched(fn) -> dict:
    """For every number of items in COUNTS, what fn gives on average with the target at each place, and without it."""
    out = {}
    for count in COUNTS:
        present = [fn(display(count, p), "s", "O") for p in range(count)]
        out[count] = (sum(present) / count, fn(display(count, None), "s", "O"))
    return out


def numbers() -> dict:
    """The numbers the text and the tests use."""
    items = ["sX", "bO", "bX", "sO"]
    return {
        "example": [(item[0] == "b", item[1] == "X") for item in items[:3]],
        "looks": looks(items, "b", "X"),
        "searched": searched(looks),
        "mixed": blend(VALUES, WEIGHTS),
        "spot": blend(VALUES, SPOT),
        "plain": sum(VALUES) / len(VALUES),
    }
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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)", width: float = 1.2,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


IDEA_TEXT = {
    "en": {
        "panels": ["one feature", "two features", "transformer"],
        "alt": "Three small figures. One feature: a big X among small Xs. Two features: a big X among big Os and "
               "small Xs. Transformer: four inputs in a row, each joined to one output above them by a line, the "
               "thicker the line, the larger the weight of that input.",
    },
    "nl": {
        "panels": ["één eigenschap", "twee eigenschappen", "transformer"],
        "alt": "Drie kleine figuren. Eén eigenschap: een grote X tussen kleine X'en. Twee eigenschappen: een grote "
               "X tussen grote O's en kleine X'en. Transformer: vier inputs op een rij, elk met een lijn verbonden "
               "met één output erboven; hoe dikker de lijn, hoe groter de weight van deze input.",
    },
}


def _item(code: str, x: float, y: float) -> str:
    """An item of a display with its middle at (x, y), in ink: big or small; X two crossing lines, O a ring, T a T."""
    r, color = (5.5 if code[0] == "b" else 2.8), "var(--ea-ink)"
    if code[1] == "X":
        return (_line(x - r, y - r, x + r, y + r, color, 1.5) + _line(x - r, y + r, x + r, y - r, color, 1.5))
    if code[1] == "O":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:none;stroke:{color};stroke-width:1.5"/>'
    return _line(x - r, y - r, x + r, y - r, color, 1.5) + _line(x, y - r, x, y + r, color, 1.5)


_FEATURE = ["sX", "sX", "sX", "sX", "sX", "bX", "sX", "sX", "sX"]
_CONJUNCTION = ["bO", "sX", "bO", "sX", "bO", "sX", "bX", "bO", "sX"]


def idea_picture(lang: str) -> str:
    """Three panels in ink: a search on one feature, a search on two features, and attention in a transformer."""
    w = IDEA_TEXT[_lang(lang)]
    parts = []
    for i, name in enumerate(w["panels"]):
        x0 = 4 + i * 108
        parts.append(_rect(x0, 6, 102, 76, "none", "var(--ea-line)", rx=4))
        parts.append(_t(x0 + 51, 96, name, 7.5, 600, "var(--ea-ink-2)", "middle"))
        if i < 2:
            grid = _FEATURE if i == 0 else _CONJUNCTION
            for k, code in enumerate(grid):
                parts.append(_item(code, x0 + 27 + (k % 3) * 24, 22 + (k // 3) * 22))
        else:
            out_x, out_y = x0 + 51, 22
            for k, weight in enumerate(WEIGHTS):
                x = x0 + 18 + k * 22
                parts.append(_line(x, 64, out_x, out_y + 5, "var(--ea-ink-2)", round(0.6 + 6 * weight, 2)))
                parts.append(f'<circle cx="{x:.1f}" cy="68.0" r="4.0" style="fill:var(--ea-ink)"/>')
            parts.append(f'<circle cx="{out_x:.1f}" cy="{out_y:.1f}" r="5.0" '
                         'style="fill:none;stroke:var(--ea-ink);stroke-width:1.5"/>')
    return _svg(102, w["alt"], parts)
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


YOURS_TEXT = {
    "en": {
        "looks": {
            "title": "Your looks() on displays of 4 to 20 items",
            "intro": "Made-up displays of small Xs and big Os, with the target, a small O, at every place in turn, "
                     "and once without it. A filled dot is what your `looks` gives on average with the target, a "
                     "ring what it gives without.",
            "none": "Once your `looks` gives back a whole number of looks for every display, the dots appear here.",
            "right": "Right: with the target, your search looks at about half the items on average, and without it, "
                     "at all of them. With every extra item, the search takes longer: how would a search on one "
                     "feature look here?",
            "off": "Some answers differ from the course's, marked with a dashed box. Does your `if` stop at the item "
                   "with both the size and the shape of the target, and only there?",
        },
        "blend": {
            "title": "Your blend() of four values",
            "intro": "The made-up values 0, 4, 6 and 10, each with its weight: the bigger the dot, the larger the "
                     "weight. The marker under each line is what your `blend` gives.",
            "none": "Once your `blend` gives back a number for both rows, the markers appear here.",
            "right": "Right: with mixed weights, every value counts, and the result lies between them; with all the "
                     "weight on one value, the result is that value. Which of the two is more like a spotlight?",
            "off": "Some results differ from the course's, marked with a dashed box. Does every value count with its "
                   "own weight?",
        },
        "present": "with the target",
        "absent": "without",
        "items": "items in the display",
        "axis_looks": "looks",
        "mixed": "mixed",
        "spot": "all on one",
        "result": "blend: {v}",
        "alt_looks": "looks on average with the target and without, per number of items: {values}",
        "alt_blend": "blend of 0, 4, 6 and 10 with mixed weights and with all the weight on 6: {values}",
    },
    "nl": {
        "looks": {
            "title": "Je looks() op beelden van 4 tot 20 items",
            "intro": "Verzonnen beelden van kleine X'en en grote O's, met het doel, een kleine O, om de beurt op "
                     "elke plek, en één keer zonder doel. Een gevulde stip is wat je `looks` gemiddeld geeft met het "
                     "doel, een ring wat je functie geeft zonder.",
            "none": "Zodra je `looks` voor elk beeld een heel aantal blikken teruggeeft, verschijnen hier de stippen.",
            "right": "Goed: met het doel bekijkt je zoektocht gemiddeld ongeveer de helft van de items, en zonder doel "
                     "alle items. Met elk extra item duurt het zoeken langer: hoe zou zoeken op één eigenschap er hier "
                     "uitzien?",
            "off": "Sommige antwoorden wijken af van de course; daar staat een gestippeld kader. Stopt je `if` bij "
                   "het item met zowel de grootte als de vorm van het doel, en alleen daar?",
        },
        "blend": {
            "title": "Je blend() van vier waarden",
            "intro": "De verzonnen waarden 0, 4, 6 en 10, elk met een weight: hoe groter de stip, hoe groter de "
                     "weight. Het teken onder elke lijn is wat je `blend` geeft.",
            "none": "Zodra je `blend` voor beide rijen een getal teruggeeft, verschijnen hier de tekens.",
            "right": "Goed: met gemengde weights telt elke waarde mee, en ligt de uitkomst tussen de waarden in; met "
                     "alle weight op één waarde is de uitkomst precies deze waarde. Welke van de twee lijkt meer op een "
                     "spotlight?",
            "off": "Sommige uitkomsten wijken af van de course; daar staat een gestippeld kader. Telt elke waarde mee "
                   "met de eigen weight?",
        },
        "present": "met het doel",
        "absent": "zonder",
        "items": "items in het beeld",
        "axis_looks": "blikken",
        "mixed": "gemengd",
        "spot": "alles op één",
        "result": "blend: {v}",
        "alt_looks": "looks gemiddeld met het doel en zonder, per aantal items: {values}",
        "alt_blend": "blend van 0, 4, 6 en 10 met gemengde weights en met alle weight op 6: {values}",
    },
}


def _num(x: float, lang: str) -> str:
    """A number with at most two decimals, with a decimal comma in Dutch."""
    out = f"{x:.2f}".rstrip("0").rstrip(".")
    return out.replace(".", ",") if lang == "nl" else out


def _marker(x: float, y: float, filled: bool) -> str:
    style = "fill:var(--ea-pred)" if filled else "fill:none;stroke:var(--ea-pred);stroke-width:1.4"
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" style="{style}"/>'


def _gx(count: float) -> float:
    return 46 + (count - 4) * 15


def _gy(n: float) -> float:
    return 112 - n * 4.5


def looks_svg(got: dict, lang: str) -> tuple:
    """Per number of items, the learner's looks on average with the target (a filled dot) and without (a ring); a
    dashed box where the course says otherwise."""
    words_ = YOURS_TEXT[lang]
    course = searched(looks)
    parts = [_marker(160, 10, True) + _t(168, 13, words_["present"], 7, 400, "var(--ea-ink-2)"),
             _marker(250, 10, False) + _t(258, 13, words_["absent"], 7, 400, "var(--ea-ink-2)")]
    parts.append(_line(_gx(4) - 10, _gy(0), _gx(20) + 10, _gy(0), "var(--ea-ink-3)", 1))
    parts.append(_line(_gx(4) - 10, _gy(0), _gx(4) - 10, _gy(20), "var(--ea-ink-3)", 1))
    for n in (0, 10, 20):
        parts.append(_t(_gx(4) - 14, _gy(n) + 2.5, str(n), 6.5, 400, "var(--ea-ink-2)", "end"))
    parts.append(_t(_gx(4) - 14, _gy(20) - 8, words_["axis_looks"], 6.5, 400, "var(--ea-ink-2)", "end"))
    off = False
    for count in COUNTS:
        parts.append(_t(_gx(count), _gy(0) + 10, str(count), 6.5, 400, "var(--ea-ink-2)", "middle"))
        for k, filled in ((0, True), (1, False)):
            y = _gy(min(got[count][k], 24))
            if not math.isclose(got[count][k], course[count][k]):
                off = True
                parts.append(_rect(_gx(count) - 6.5, y - 6.5, 13, 13, "none", "var(--ea-ink-3)", "2 1.5", 2))
            parts.append(_marker(_gx(count), y, filled))
    parts.append(_t(_gx(12), _gy(0) + 20, words_["items"], 6.5, 400, "var(--ea-ink-2)", "middle"))
    values = "; ".join(f"{count}: {_num(got[count][0], lang)}, {_num(got[count][1], lang)}" for count in COUNTS)
    return _svg(140, words_["alt_looks"].format(values=html.escape(values)), parts), off


def _bx(v: float) -> float:
    return 40 + v * 26


def blend_svg(got: list, lang: str) -> tuple:
    """Two rows, mixed weights and all the weight on one value: the values as dots as big as their weights, and the
    learner's blend as a marker; a dashed box where the course says otherwise."""
    words_ = YOURS_TEXT[lang]
    parts, off = [], False
    for row, (name, weights) in enumerate((("mixed", WEIGHTS), ("spot", SPOT))):
        y = 30 + row * 50
        parts.append(_t(4, y - 18, words_[name], 7, 600, "var(--ea-ink-2)"))
        parts.append(_line(_bx(-0.5), y, _bx(10.5), y, "var(--ea-ink-3)", 1))
        for v, w in zip(VALUES, weights):
            parts.append(_line(_bx(v), y - 3, _bx(v), y + 3, "var(--ea-ink-3)", 1))
            if w > 0:
                parts.append(f'<circle cx="{_bx(v):.1f}" cy="{y:.1f}" r="{1.5 + 6 * math.sqrt(w):.1f}" '
                             'style="fill:var(--ea-ink);fill-opacity:0.35"/>')
            parts.append(_t(_bx(v), y - 9, str(v), 6.5, 400, "var(--ea-ink-2)", "middle"))
        value = got[row]
        x = _bx(min(max(value, -0.5), 10.5))
        want = blend(VALUES, weights)
        row_off = not math.isclose(value, want, abs_tol=1e-9)
        if row_off:
            off = True
            parts.append(_rect(x - 6, y + 6, 12, 12, "none", "var(--ea-ink-3)", "2 1.5", 2))
        parts.append(f'<polygon points="{x:.1f},{y + 8:.1f} {x + 4.5:.1f},{y + 15:.1f} {x - 4.5:.1f},{y + 15:.1f}" '
                     'style="fill:var(--ea-pred)"/>')
        color = "var(--ea-loss-text)" if row_off else "var(--ea-pred)"
        parts.append(_t(326, y - 18, words_["result"].format(v=_num(value, lang)), 7.5, 700, color, "end"))
    values = ", ".join(_num(v, lang) for v in got)
    return _svg(102, words_["alt_blend"].format(values=html.escape(values)), parts), off


def _whole(value, items) -> int:
    """value when it is a whole number of looks from 0 up to the number of items; a ValueError otherwise."""
    if type(value) is not int or value < 0 or value > len(items):
        raise ValueError("not a number of looks")
    return value


def looks_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["looks"]
    fn = _fn(seen)

    def run_():
        def counted(items, size, shape):
            return _whole(fn(list(items), size, shape), items)
        return searched(counted)

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = looks_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def blend_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["blend"]
    fn = _fn(seen)

    def run_():
        out = []
        for weights in (WEIGHTS, SPOT):
            value = fn(list(VALUES), list(weights))
            if type(value) not in (int, float) or not math.isfinite(value):
                raise ValueError("not a number")
            out.append(float(value))
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = blend_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])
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

# ======== the exercises ===================================================================================================

# exercise 1: looks
_L_HEAD = ("def looks(items, size, shape):\n"
           "    n = 0\n"
           "    for item in items:\n"
           "        n = n + 1\n")
_L_END = ("            return n\n"
          "    return n\n")


def _lg(fill: str) -> str:
    return _L_HEAD + f"        if {fill}:\n" + _L_END


_L_START = _lg("...")
_L = _lg("item[0] == size and item[1] == shape")
_L_SIZE = _lg("item[0] == size")
_L_SHAPE = _lg("item[1] == shape")
_L_SWAPPED = _lg("item[0] == shape and item[1] == size")
_L_EITHER = _lg("item[0] == size or item[1] == shape")
_L_FIXED = _lg('item == "bX"')

# exercise 2: blend
_B_HEAD = ("def blend(values, weights):\n"
           "    total = 0\n"
           "    for k in range(len(values)):\n")
_B_END = "    return total\n"


def _bg(fill: str) -> str:
    return _B_HEAD + f"        total = total + {fill}\n" + _B_END


_B_START = _bg("...")
_B = _bg("weights[k] * values[k]")
_B_SUM = _bg("values[k]")
_B_WEIGHTS = _bg("weights[k]")
_B_PLUS = _bg("weights[k] + values[k]")
_B_FIRST = _bg("weights[k] * values[0]")
_B_PLAIN = _bg("values[k] / len(values)")

EXERCISES = {
    "looks": FunctionBox(
        name="looks",
        function="looks",
        start=_L_START,
        solution=_L,
        visible=[(["sX", "bO", "bX", "sO"], "b", "X"), (["bX", "sX", "bO"], "b", "X"),
                 (["bO", "sX", "bO", "sX"], "b", "X")],
        hidden=[(display(8, 5), "s", "O"), (display(12, None), "s", "O"), ([], "b", "X"),
                (["sO", "bO", "sX", "bX"], "s", "O"), (["bX", "bO", "sX", "sO"], "s", "O"),
                (["sX", "bO", "sO", "bT"], "b", "T"), (["bT", "sX", "sT", "bX"], "s", "T"), (["bX"], "b", "X")],
        python_values=True,
        first=[_DOTS],
        picture=looks_picture,
        mistakes=[
            Mistake("size", wrong=_L_SIZE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your search stops at the first item with the target's size, but an O of that size has it too. One feature is not enough here: which second test does the target need?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je zoektocht stopt bij het eerste item met de grootte van het doel, maar ook een O kan deze grootte hebben. Eén eigenschap is hier niet genoeg: welke tweede test heeft het doel nodig?"),
            Mistake("shape", wrong=_L_SHAPE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your search stops at the first item with the target's shape, but an X of another size has that shape too. One feature is not enough here: which second test does the target need?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je zoektocht stopt bij het eerste item met de vorm van het doel, maar ook een X van een andere grootte heeft deze vorm. Eén eigenschap is hier niet genoeg: welke tweede test heeft het doel nodig?"),
            Mistake("swapped", wrong=_L_SWAPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your search never stops, because it compares the size with `item[1]` and the shape with `item[0]`. Which letter of an item holds its size?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je zoektocht stopt nooit, want je vergelijkt de grootte met `item[1]` en de vorm met `item[0]`. Welke letter van een item geeft de grootte?"),
            Mistake("either", wrong=_L_EITHER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your search stops at an item that matches the size or the shape, one of the two. The target has both: which word joins two tests that must both be true?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je zoektocht stopt bij een item met de grootte of de vorm, één van de twee. Het doel heeft allebei: welk woord verbindt twee tests die allebei waar moeten zijn?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for the target: `item[0]` is `size`, and `item[1]` is `shape`.",
                      "nl": "Vervang de `...` door de test voor het doel: `item[0]` is `size`, en `item[1]` is `shape`."},
            "arguments": {"en": "The check calls `{call}`, with a display, a size and a shape, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(items, size, shape)`?",
                          "nl": "De check roept `{call}` aan, met een beeld, een grootte en een vorm, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(items, size, shape)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your search stop exactly at the first item with both the size and the shape of the target?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Stopt je zoektocht precies bij het eerste item met zowel de grootte als de vorm van het doel?"},
            "almost": {"en": "Right for the cases the check shows first, where the target is always a big X. But `{call}` gives `{got}`, and it should give `{want}`: here, the search is for another target. Do you compare with `size` and `shape`, the target the call gives?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar het doel steeds een grote X is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier zoekt de check een ander doel. Vergelijk je met `size` en `shape`, het doel dat de aanroep meegeeft?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return n`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return n`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many more looks does every extra item cost on average?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel blikken extra kost elk extra item gemiddeld?"},
        },
    ),
    "blend": FunctionBox(
        name="blend",
        function="blend",
        start=_B_START,
        solution=_B,
        visible=[([2, 4], [0.5, 0.5]), ([1, 5, 9], [0.0, 1.0, 0.0]), ([0, 6, 3], [0.25, 0.25, 0.5])],
        hidden=[([0, 10], [0.9, 0.1]), (VALUES, WEIGHTS), (VALUES, SPOT), ([7], [1.0]), ([], []), ([-2, 2], [0.75, 0.25]),
                ([1, 2, 3, 4], [0.0, 0.0, 0.0, 1.0]), ([3, 9], [0.5, 0.5])],
        python_values=True,
        first=[_DOTS],
        picture=blend_picture,
        mistakes=[
            Mistake("sum", wrong=_B_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you add up the values themselves, so the weights play no part. How much should each value count?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt de waarden zelf op, dus doen de weights niet mee. Hoeveel hoort elke waarde mee te tellen?"),
            Mistake("weights", wrong=_B_WEIGHTS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you add up the weights, which come to 1, and the values play no part. What should each weight be multiplied by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt de weights op, samen precies 1, dus doen de waarden niet mee. Waarmee hoort elke weight vermenigvuldigd te worden?"),
            Mistake("plus", wrong=_B_PLUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you add each weight to its value. In a weighted average, a weight says how much a value counts: which operation does that?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt elke weight op bij de waarde. In een gewogen gemiddelde zegt een weight hoeveel een waarde meetelt: welk rekenteken doet dat?"),
            Mistake("first", wrong=_B_FIRST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: every weight multiplies `values[0]`, the first value. Which value belongs to `weights[k]`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elke weight vermenigvuldigt `values[0]`, de eerste waarde. Welke waarde hoort bij `weights[k]`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what place `k` adds to the total: `values[k]` counted with its weight, `weights[k]`.",
                      "nl": "Vervang de `...` door wat plek `k` bij het totaal optelt: `values[k]`, meegeteld met de weight, `weights[k]`."},
            "arguments": {"en": "The check calls `{call}`, with a list of values and a list of weights, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(values, weights)`?",
                          "nl": "De check roept `{call}` aan, met een lijst waarden en een lijst weights, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(values, weights)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does every value add itself to the total multiplied by its own weight?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt elke waarde zichzelf bij het totaal op, vermenigvuldigd met de eigen weight?"},
            "almost": {"en": "Right for the cases the check shows first, where the plain average happens to give the same answer. But `{call}` gives `{got}`, and it should give `{want}`: here, the weights are not equal. Does each value count with its own weight?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar het gewone gemiddelde toevallig hetzelfde antwoord geeft. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier zijn de weights niet gelijk. Telt elke waarde mee met de eigen weight?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return total`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where does your result land when all the weight is on one value?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar komt je uitkomst als alle weight op één waarde ligt?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["looks", "blend", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("looks", _L_START, "empty", None),
    ("looks", "", "empty", None),
    ("looks", _L, "correct", None),
    ("looks", _lg("item == size + shape"), "correct", None),
    ("looks", _lg("item[1] == shape and item[0] == size"), "correct", None),
    ("looks", _L_SIZE, "wrong", "size"),
    ("looks", _L_SHAPE, "wrong", "shape"),
    ("looks", _L_SWAPPED, "wrong", "swapped"),
    ("looks", _L_EITHER, "wrong", "either"),
    ("looks", _L_FIXED, "almost", None),
    ("looks", _lg('item[0] == "s" and item[1] == shape'), "wrong", None),
    ("looks", _lg("itm[0] == size and item[1] == shape"), "error", None),
    ("looks", _L.replace("def looks(items, size, shape):", "def looks(items, target):"), "error", "arguments"),
    ("looks", _L[:-len("    return n\n")] + "    if n < 0:\n        return n\n", "wrong", "unreached"),
    ("looks", _L.replace("return n", "result = n"), "wrong", "no-return"),
    ("looks", _L[:-len("    return n\n")] + "    print(n)\n", "wrong", "prints"),
    ("looks", _L.replace("    n = 0\n", "    n = 0\n    extra = ...\n"), "wrong", "dots-left"),
    ("looks", "x = 1\n", "wrong", "no-function"),
    ("blend", _B_START, "empty", None),
    ("blend", "", "empty", None),
    ("blend", _B, "correct", None),
    ("blend", _bg("values[k] * weights[k]"), "correct", None),
    ("blend", _B_SUM, "wrong", "sum"),
    ("blend", _B_WEIGHTS, "wrong", "weights"),
    ("blend", _B_PLUS, "wrong", "plus"),
    ("blend", _B_FIRST, "wrong", "first"),
    ("blend", _B_PLAIN, "almost", None),
    ("blend", _bg("weights[k] * values[k] * 2"), "wrong", None),
    ("blend", _bg("weights[k] * valus[k]"), "error", None),
    ("blend", _B.replace("def blend(values, weights):", "def blend(values):"), "error", "arguments"),
    ("blend", _B.replace("    return total\n", "    if total < -100:\n        return total\n"), "wrong", "unreached"),
    ("blend", _B.replace("    return total\n", "    result = total\n"), "wrong", "no-return"),
    ("blend", _B.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("blend", _B.replace("    total = 0\n", "    total = 0\n    extra = ...\n"), "wrong", "dots-left"),
    ("blend", "x = 1\n", "wrong", "no-function"),
]
