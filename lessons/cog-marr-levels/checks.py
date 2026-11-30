# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-marr-levels: the course's own `add_columns` and `is_round`, the exercises with their
known mistakes, the idea picture of Marr's three levels for a cash register and a child, and the pictures of the
learner's column sums and of numbers that look round in decimal or in binary.

Sources, read on 30 November 2026. David Marr, "Vision" (1982), chapter 1, "The philosophy and the approach". Figure
1-4: "The three levels at which any machine carrying out an information-processing task must be understood."; the
levels "Computational theory", "Representation and algorithm" and "Hardware implementation", with the questions "What
is the goal of the computation, why is it appropriate, and what is the logic of the strategy by which it can be carried
out?", "How can this computational theory be implemented? In particular, what is the representation for the input and
output, and what is the algorithm for the transformation?" and "How can the representation and algorithm be realized
physically?". On the cash register: "The most abstract is the level of what the device does and why. What it does is
arithmetic, so our first task is to master the theory of addition."; "If you buy nothing, it should cost you nothing;";
"The order in which goods are presented to the cashier should not affect the total."; "If you buy an item and then
return it for a refund, your total expenditure should be zero."; "It is a mathematical theorem that these conditions
define the operation of addition, which is therefore the appropriate computation to use."; "If the first of our levels
specifies what and why, this second level specifies how."; "For addition, we might choose Arabic numerals for the
representations, and for the algorithm we could follow the usual rules about adding the least significant digits first
and "carrying" if the sum exceeds 9."; "Cash registers, whether mechanical or electronic, usually use this type of
representation and algorithm."; "even for a given fixed representation, there are often several possible algorithms
for carrying out the same process."; "the same algorithm may be implemented in quite different technologies."; "The
child who methodically adds two numbers from right to left, carrying a digit when necessary, may be using the same
algorithm that is implemented by the wires and transistors of the cash register in the neighborhood supermarket, but
the physical realization of the algorithm is quite different in these two cases."; "These three levels are coupled, but
only loosely."; "trying to understand perception by studying only neurons is like trying to understand bird flight by
studying only feathers: It just cannot be done. In order to understand bird flight, we have to understand
aerodynamics;"; "it is the top level, the level of computational theory, which is critically important from an
information-processing point of view."; "For far too long, a heuristic program for carrying out some task was held to
be a theory of that task, and the distinction between what a program did and how it did it was not taken seriously.";
"formulated together by Tomaso Poggio in Tubingen and myself (Marr and Poggio, 1977". On representation: "A
representation is a formal system for making explicit certain entities or types of information, together with a
specification of how the system does this."; "The binary numeral system's description of the number thirty-seven is
100101, and this description makes explicit the number's decomposition into powers of 2."; "In the Roman numeral
system, thirty-seven is represented as XXXVII."; "if one chooses the Arabic numeral representation, it is easy to
discover whether a number is a power of 10 but difficult to discover whether it is a power of 2. If one chooses the
binary representation, the situation is reversed."; "any particular representation makes certain information explicit
at the expense of information that is pushed into the background and may be quite hard to recover."; "It is easy to add, to subtract, and even to multiply if the Arabic or binary representations
are used, but it is not at all easy to do these things - especially multiplication - with Roman numerals." Table 1-1: the
primal sketch "Makes explicit important information about the two-dimensional image, primarily the intensity changes
there"; the 2½-D sketch "Makes explicit the orientation and rough depth of the visible surfaces"; the 3-D model
representation "Describes shapes and their spatial organization in an object-centered coordinate frame".
Shimon Edelman and Lucia M. Vaina, "David Marr", International Encyclopedia of the Social and Behavioral Sciences
(2001): Marr "joined the Artificial Intelligence Laboratory at the Massachusetts Institute of Technology" in
1973, and the department of psychology in 1977; "David Marr
died on November 17, 1980, in Cambridge, Massachusetts."; the book "was published posthumously, in 1982."; "Marr and
Poggio termed these two levels of understanding computational and algorithmic".
The digits stored from the right, the sums of the pictures and the numbers that look round are the course's own.
Every value a learner's code gives back is shown through html.escape."""
import ast
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-marr-levels"
LANGS = ("en", "nl")


# ======== the course's own functions ======================================================================================

# The sums of the picture, with the digits stored from the right: [7, 3] is 37. The shorter number gets zeros, so that
# both have as many columns: 995 + 5 is [5, 9, 9] and [5, 0, 0].
PICTURE_SUMS = [([7, 3], [8, 4]), ([5, 4], [4, 5]), ([5, 9, 9], [5, 0, 0])]
# The numbers of the picture of one_and_zeros, written in decimal and in binary.
PICTURE_NUMBERS = [1, 2, 8, 10, 16, 64, 100, 128, 1000, 1024]


def add_columns(a, b):
    """Column addition as Marr's child and cash register do it: the ones first, and a carry when a column's sum
    exceeds 9. The last entry is the last carry, 0 or 1."""
    digits = []
    carry = 0
    for i in range(len(a)):
        total = a[i] + b[i] + carry
        if total > 9:
            digits.append(total - 10)
            carry = 1
        else:
            digits.append(total)
            carry = 0
    digits.append(carry)
    return digits


def one_and_zeros(text):
    """True when the text is a 1 with only zeros after it: a power of 10 in decimal, a power of 2 in binary."""
    if text[0] != "1":
        return False
    for digit in text[1:]:
        if digit != "0":
            return False
    return True


def number_of(digits) -> int:
    """The number that a list of digits stored from the right stands for: [5, 8, 0] is 85."""
    value, place = 0, 1
    for digit in digits:
        value = value + digit * place
        place = place * 10
    return value


def written(digits) -> str:
    """A list of digits stored from the right, written the usual way round: [5, 8, 0] is "085"."""
    return "".join(str(digit) for digit in reversed(digits))


def numbers() -> dict:
    """The numbers the lesson's texts use."""
    return {
        "sum_37_48": add_columns([7, 3], [8, 4]),
        "sum_46_64": add_columns([6, 4], [4, 6]),
        "sum_45_54": add_columns([5, 4], [4, 5]),
        "sum_995_5": add_columns([5, 9, 9], [5, 0, 0]),
        "binary_37": format(37, "b"),
        "binary_1024": format(1024, "b"),
        "zeros_decimal": [n for n in PICTURE_NUMBERS if one_and_zeros(str(n))],
        "zeros_binary": [n for n in PICTURE_NUMBERS if one_and_zeros(format(n, "b"))],
        "prices": [3, 5, 2],
        "total": sum([3, 5, 2]),
        "total_other_order": sum([2, 5, 3]),
        "total_nothing": sum([]),
        "total_refund": sum([3, 5, 2, 4, -4]),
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




# the idea picture: Marr's three levels for a cash register and for a child with pencil and paper
IDEA_TEXT = {
    "en": {
        "columns": ["cash register", "child with pencil and paper"],
        "levels": [
            (["computational theory"], "what and why"),
            (["representation", "and algorithm"], "how"),
            (["hardware", "implementation"], "in what"),
        ],
        "theory": ["the same: addition", "buy nothing, pay nothing; in any order,", "the same total; a refund cancels the item"],
        "algorithm": ["the same: Arabic numerals,", "the ones first, and a carry when", "a column's sum exceeds 9"],
        "hardware": [["wires and", "transistors"], ["a brain, pencil", "and paper"]],
        "caption": "the same computation and algorithm, in different hardware",
        "alt": "Marr's three levels for a cash register and a child who adds with pencil and paper. Computational "
               "theory: both compute addition. Representation and algorithm: both use Arabic numerals, add the ones "
               "first and carry when a column's sum exceeds 9. Hardware implementation: wires and transistors, "
               "against a brain, pencil and paper.",
    },
    "nl": {
        "columns": ["kassa", "kind met pen en papier"],
        "levels": [
            (["computationele", "theorie"], "wat en waarom"),
            (["representatie", "en algoritme"], "hoe"),
            (["hardware-", "implementatie"], "waarin"),
        ],
        "theory": ["hetzelfde: optellen", "niets kopen kost niets; elke volgorde geeft", "hetzelfde totaal; terugbrengen heft de aankoop op"],
        "algorithm": ["hetzelfde: Arabische cijfers,", "eerst de eenheden, en 1 onthouden als", "een kolom samen boven 9 komt"],
        "hardware": [["draden en", "transistors"], ["hersenen, pen", "en papier"]],
        "caption": "dezelfde berekening en hetzelfde algoritme, in andere hardware",
        "alt": "De drie niveaus van Marr voor een kassa en voor een kind dat met pen en papier optelt. Computationele "
               "theorie: beide tellen op. Representatie en algoritme: beide gebruiken Arabische cijfers, tellen "
               "eerst de eenheden op en onthouden 1 als een kolom samen boven 9 komt. "
               "Hardware-implementatie: draden en transistors, tegenover hersenen, pen en papier.",
    },
}
_LX = 8.0                  # where the names of the levels begin
_CX0, _CX1 = 112.0, 322.0  # where the two columns begin and end
_GAP = 6.0


def _lines(x: float, y: float, lines: list, first_weight: int = 400, anchor: str = "start") -> list:
    """Short lines of text below each other, 10 apart; the first may be heavier."""
    return [_t(x, y + 10 * k, line, 7.5, first_weight if k == 0 else 400, "var(--ea-ink)", anchor)
            for k, line in enumerate(lines)]


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    half = (_CX1 - _CX0 - _GAP) / 2
    centers = (_CX0 + half / 2, _CX1 - half / 2)
    parts = [_t(centers[k], 12, w["columns"][k], 8.5, 600, "var(--ea-ink-2)", "middle") for k in (0, 1)]
    tops = (20.0, 64.0, 108.0)
    heights = (38.0, 38.0, 28.0)
    for (names, question), top, height in zip(w["levels"], tops, heights):
        parts += [_t(_LX, top + 11 + 10 * k, name, 8.5, 600, "var(--ea-ink)") for k, name in enumerate(names)]
        parts.append(_t(_LX, top + 11 + 10 * len(names), question, 7.5, 400, "var(--ea-ink-2)"))
    for key, top in (("theory", tops[0]), ("algorithm", tops[1])):
        parts.append(_rect(_CX0, top, _CX1 - _CX0, heights[0], "var(--ea-page)", "var(--ea-ink)"))
        parts += _lines((_CX0 + _CX1) / 2, top + 11, w[key], 600, "middle")
    for k in (0, 1):
        x = _CX0 if k == 0 else _CX1 - half
        parts.append(_rect(x, tops[2], half, heights[2], "var(--ea-inset)", "var(--ea-ink-2)"))
        parts += _lines(x + half / 2, tops[2] + 12, w["hardware"][k], 400, "middle")
    parts.append(_t((_CX0 + _CX1) / 2, 152, w["caption"], 7.5, 400, "var(--ea-ink-2)", "middle"))
    return _svg(160, w["alt"], parts)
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




# ======== the learner's own work ==========================================================================================

YOURS_TEXT = {
    "en": {
        "columns": {
            "title": "Your add_columns() at work",
            "intro": "Three sums written the usual way round, with the ones on the right. The bottom row of each is the list your `add_columns` gives back, read from the right, so its last entry, the last carry, stands in front.",
            "none": "Your `add_columns` does not give back a list of whole numbers yet. The picture appears when it does.",
            "right": "Right: in 995 + 5, each column passes its carry on to the next, and the last carry becomes the 1 of 1000. Which part of this did the computational theory decide, and which part the algorithm?",
            "off": "A purple digit differs from the course, and the gray row under it shows what the course gives. Does your loop carry exactly when the sum of a column, its carry included, is too large for one digit?",
            "should": "the course gives",
        },
        "zeros": {
            "title": "Your one_and_zeros() in decimal and in binary",
            "intro": "Ten numbers, each written in decimal with `str(n)` and in binary with `format(n, \"b\")`. A box marks each text for which your `one_and_zeros` gives `True`.",
            "none": "Your `one_and_zeros` does not give back `True` or `False` yet. The picture appears when it does.",
            "right": "Right: in decimal, your `one_and_zeros` finds 1, 10, 100 and 1000, the powers of 10; in binary, it finds 1, 2, 8, 16, 64, 128 and 1024, the powers of 2. Which representation would you pick to spot a power of 2?",
            "off": "A purple word differs from the course. Does your `one_and_zeros` give `False` as soon as a digit after the first 1 is not a zero?",
        },
        "head": ["decimal", "1 and zeros?", "binary", "1 and zeros?"],
        "yes": "yes",
        "no": "no",
        "alt_columns": "Three column sums: 37 + 48, 45 + 54 and 995 + 5; your add_columns gives {first}, {second} and {third}.",
        "alt_zeros": "Ten numbers in decimal and in binary; your one_and_zeros gives True for {decimal} in decimal and for {binary} in binary.",
        "nothing": "none",
    },
    "nl": {
        "columns": {
            "title": "Jouw add_columns() aan het werk",
            "intro": "Drie sommen op de gewone manier geschreven, met de eenheden rechts. De onderste rij van elke som is de lijst die je `add_columns` teruggeeft, van rechts gelezen; het laatste getal van de lijst, de laatste `carry`, staat dus vooraan.",
            "none": "Je `add_columns` geeft nog geen lijst met hele getallen terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: bij 995 + 5 geeft elke kolom een onthouden 1 door aan de volgende, en de laatste wordt de 1 van 1000. Welk deel hiervan legde de computationele theorie vast, en welk deel het algoritme?",
            "off": "Een paars cijfer verschilt van de course, en de grijze rij eronder laat zien wat de course geeft. Onthoudt je loop 1 precies wanneer de som van een kolom, met de onthouden 1 erbij, te groot is voor één cijfer?",
            "should": "de course geeft",
        },
        "zeros": {
            "title": "Jouw one_and_zeros() tientallig en binair",
            "intro": "Tien getallen, elk tientallig geschreven met `str(n)` en binair met `format(n, \"b\")`. Een kader staat om elke tekst waarvoor je `one_and_zeros` `True` geeft.",
            "none": "Je `one_and_zeros` geeft nog geen `True` of `False` terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: tientallig vindt je `one_and_zeros` 1, 10, 100 en 1000, de machten van 10; binair vindt de functie 1, 2, 8, 16, 64, 128 en 1024, de machten van 2. Welke representatie zou je kiezen om een macht van 2 te herkennen?",
            "off": "Een paars woord verschilt van de course. Geeft je `one_and_zeros` `False` zodra een cijfer na de eerste 1 geen nul is?",
        },
        "head": ["tientallig", "1 en nullen?", "binair", "1 en nullen?"],
        "yes": "ja",
        "no": "nee",
        "alt_columns": "Drie kolomsommen: 37 + 48, 45 + 54 en 995 + 5; je add_columns geeft {first}, {second} en {third}.",
        "alt_zeros": "Tien getallen tientallig en binair; je one_and_zeros geeft True voor {decimal} tientallig en voor {binary} binair.",
        "nothing": "geen",
    },
}


def _digit_list(got) -> list:
    """A list the learner gave back, checked: a list or tuple of whole numbers, not of bools or texts."""
    if not isinstance(got, (list, tuple)) or len(got) > 12:
        raise TypeError("not a short list")
    for x in got:
        if type(x) is bool or not isinstance(x, int):
            raise TypeError("not a whole number")
    return list(got)


def _truth(got) -> bool:
    if type(got) is not bool:
        raise TypeError("not True or False")
    return got


# the picture of add_columns: three sums in columns, the learner's row at the bottom
_SUM_W = 104.0    # the width of one sum
_PITCH = 13.0     # from one column to the next


def _column_row(right: float, y: float, entries: list, want: list, size: float = 11) -> list:
    """Entries stored from the right, drawn the usual way round, the first entry in the rightmost column. An entry
    that differs from want's at the same place is purple."""
    parts = []
    for k, entry in enumerate(entries):
        good = want is None or (k < len(want) and entry == want[k])
        parts.append(_t(right - k * _PITCH, y, str(entry), size if len(str(entry)) < 2 else size * 0.7,
                        400 if good else 700, "var(--ea-ink)" if good else "var(--ea-loss-text)", "middle", _MONO))
    return parts


def columns_svg(got: list, w: dict, lang: str) -> tuple:
    """The three sums of PICTURE_SUMS with the learner's result rows. Gives the svg and the number of sums that
    differ."""
    parts, off = [], 0
    for j, (a, b) in enumerate(PICTURE_SUMS):
        left = 6 + j * (_SUM_W + 4)
        right = left + _SUM_W - 12
        want = add_columns(a, b)
        mine = got[j]
        bad = mine != want
        off += bad
        title = f"{number_of(a)} + {number_of(b)}"
        parts.append(_t(left + _SUM_W / 2, 12, title, 9, 600, "var(--ea-ink-2)", "middle"))
        parts += _column_row(right, 32, a, None)
        parts += _column_row(right, 48, b, None)
        width = (max(len(want), len(mine), len(a)) - 1) * _PITCH + 14
        parts += [_t(right - (len(a) - 1) * _PITCH - 14, 48, "+", 11, 400, "var(--ea-ink-2)", "middle", _MONO),
                  _line(right + 7 - width, 54, right + 7, 54, "var(--ea-ink)", 1)]
        parts += _column_row(right, 70, mine, want)
        if bad:
            parts += [_t(right + 7, 86, w["should"], 7, 400, "var(--ea-ink-2)", "end")]
            parts += [_t(right - k * _PITCH, 98, str(d), 9, 400, "var(--ea-ink-2)", "middle", _MONO)
                      for k, d in enumerate(want)]
    height = 106 if off else 80
    alt = w["alt_columns"].format(first=html.escape(str(got[0])), second=html.escape(str(got[1])),
                                  third=html.escape(str(got[2])))
    return _svg(height, alt, parts), off


# the picture of one_and_zeros: ten numbers in decimal and in binary, with the learner's verdicts
_ZX = (12.0, 96.0, 150.0, 290.0)   # where the four columns are: decimal, its verdict, binary, its verdict


def zeros_svg(got: dict, w: dict, lang: str) -> tuple:
    """A row for each number of PICTURE_NUMBERS: its decimal text and its binary text, boxed where the learner's
    one_and_zeros gives True, and the learner's verdicts, purple where they differ from the course. Gives the svg
    and the number of verdicts that differ."""
    parts, off = [], 0
    anchors = ("start", "middle", "start", "middle")
    for k, head in enumerate(w["head"]):
        parts.append(_t(_ZX[k], 12, head, 7.5, 600, "var(--ea-ink-2)", anchors[k]))
    parts.append(_line(6, 17, 324, 17, "var(--ea-line)", 0.8))
    y = 30.0
    for n in PICTURE_NUMBERS:
        for text_, text_x, verdict_x in ((str(n), _ZX[0], _ZX[1]), (format(n, "b"), _ZX[2], _ZX[3])):
            mine, want = got[(n, text_)], one_and_zeros(text_)
            bad = mine != want
            off += bad
            if mine:
                parts.append(_rect(text_x - 3, y - 9, len(text_) * 5.6 + 6, 12, "var(--ea-inset)",
                                   "var(--ea-loss)" if bad else "var(--ea-ink-2)", "2 1.5" if bad else "", 2))
            parts += [_t(text_x, y, text_, 9, 400, "var(--ea-ink)", "start", _MONO),
                      _t(verdict_x, y, w["yes"] if mine else w["no"], 8, 700 if bad else 400,
                         "var(--ea-loss-text)" if bad else "var(--ea-ink)", "middle")]
        y += 14
    found = {lab: [str(n) for n in PICTURE_NUMBERS if got[(n, write(n))]]
             for lab, write in (("decimal", str), ("binary", lambda n: format(n, "b")))}
    alt = w["alt_zeros"].format(**{lab: ", ".join(found[lab]) or w["nothing"] for lab in found})
    return _svg(y - 4, alt, parts), off


def columns_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["columns"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_digit_list(fn(list(a), list(b))) for a, b in PICTURE_SUMS])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = columns_svg(got, words | {"should": w["should"]}, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def zeros_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["zeros"], YOURS_TEXT[lang]
    fn = _fn(seen)
    texts_ = [(n, t) for n in PICTURE_NUMBERS for t in (str(n), format(n, "b"))]
    got = _STOPPED if fn is None else _call(lambda: {key: _truth(fn(key[1])) for key in texts_})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = zeros_svg(got, words, lang)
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

# exercise 1: add_columns
_C_HEAD = ("def add_columns(a, b):\n"
           "    digits = []\n"
           "    carry = 0\n"
           "    for i in range(len(a)):\n"
           "        total = a[i] + b[i] + carry\n")
_C_TAIL = ("            digits.append(total - 10)\n"
           "            carry = 1\n"
           "        else:\n"
           "            digits.append(total)\n"
           "            carry = 0\n"
           "    digits.append(carry)\n"
           "    return digits\n")


def _co(fill: str) -> str:
    return _C_HEAD + f"        if {fill}:\n" + _C_TAIL


_C_START = _co("...")
_C = _co("total > 9")
_C_TEN = _co("total > 10")
_C_NINE = _co("total >= 9")
_C_CARRY = _co("carry > 9")

# exercise 2: one_and_zeros
_Z_HEAD = ("def one_and_zeros(text):\n"
           "    if text[0] != \"1\":\n"
           "        return False\n"
           "    for digit in text[1:]:\n")
_Z_TAIL = ("            return False\n"
           "    return True\n")


def _zo(fill: str) -> str:
    return _Z_HEAD + f"        if {fill}:\n" + _Z_TAIL


_Z_START = _zo("...")
_Z = _zo("digit != \"0\"")
_Z_INVERTED = _zo("digit == \"0\"")
_Z_ONE = _zo("digit != \"1\"")
_Z_TEXT = _zo("text != \"0\"")

EXERCISES = {
    "columns": FunctionBox(
        name="columns",
        function="add_columns",
        start=_C_START,
        solution=_C,
        visible=[([6, 4], [4, 6]), ([5, 4], [4, 5])],
        hidden=[([7, 3], [8, 4]), ([5, 9, 9], [5, 0, 0]), ([0], [0]), ([9], [9]), ([1, 2, 3], [4, 5, 6]),
                ([9, 9, 9, 9], [1, 0, 0, 0]), ([5], [5]), ([4, 4], [5, 5]), ([1, 0], [8, 0])],
        python_values=True,
        first=[_DOTS],
        picture=columns_picture,
        mistakes=[
            Mistake("ten", wrong=_C_TEN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: when a column adds up to exactly 10, your loop writes 10 in that column and carries nothing. Does 10 still fit in one digit?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: als een kolom samen precies 10 is, schrijft je loop 10 in de kolom en onthoudt niets. Past 10 nog in één cijfer?"),
            Mistake("nine", wrong=_C_NINE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loop also carries when a column adds up to 9, and writes −1 in that column. Which sums are too large for one digit?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je loop onthoudt ook 1 als een kolom samen 9 is, en schrijft dan −1 in de kolom. Welke sommen zijn te groot voor één cijfer?"),
            Mistake("carry", wrong=_C_CARRY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition looks at `carry`, which is only ever 0 or 1, so your loop never carries. Which name holds the sum of the column?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde kijkt naar `carry`, en `carry` is altijd 0 of 1, en je loop onthoudt dan nooit iets. Welke naam bevat de som van de kolom?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a carry: the sum of the column is too large for one digit.",
                      "nl": "Vervang de `...` door de voorwaarde om 1 te onthouden: de som van de kolom is te groot voor één cijfer."},
            "arguments": {"en": "The check calls `{call}`, with two lists of digits stored from the right, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(a, b)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten cijfers, van rechts opgeslagen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(a, b)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your loop carry exactly when the sum of a column is too large for one digit?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Onthoudt je loop 1 precies wanneer de som van een kolom te groot is voor één cijfer?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your condition count the carry of the column before, as in 995 + 5, where every column gets a carry?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je voorwaarde de onthouden 1 van de vorige kolom mee, zoals bij 995 + 5, waar elke kolom een 1 erbij krijgt?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return digits`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return digits`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: in which sum does one carry cause the next?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke som zorgt de ene onthouden 1 voor de volgende?"},
        },
    ),
    "zeros": FunctionBox(
        name="zeros",
        function="one_and_zeros",
        start=_Z_START,
        solution=_Z,
        visible=[("1000",), ("100101",)],
        hidden=[("1024",), ("1",), ("10",), ("2",), ("1100",), ("100000",), ("1020",), ("500",), ("10000000000",),
                ("11",), ("12",)],
        python_values=True,
        first=[_DOTS],
        picture=zeros_picture,
        mistakes=[
            Mistake("inverted", wrong=_Z_INVERTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loop stops at the first zero, so a 1 with only zeros after it gives `False`. Which digits should make it stop?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je loop stopt bij de eerste nul, en een 1 met alleen nullen erachter geeft dan `False`. Bij welke cijfers hoort de loop te stoppen?"),
            Mistake("one", wrong=_Z_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loop stops at every digit that is not a 1, zeros too. Which digit is the only one allowed after the first 1?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je loop stopt bij elk cijfer dat geen 1 is, ook bij een nul. Welk cijfer is als enige toegestaan na de eerste 1?"),
            Mistake("text", wrong=_Z_TEXT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition compares the whole `text` with a zero, not one digit. Which name holds the digit the loop is looking at?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde vergelijkt de hele `text` met een nul, niet één cijfer. Welke naam bevat het cijfer waar de loop naar kijkt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a digit that spoils the pattern: a digit that is not a zero.",
                      "nl": "Vervang de `...` door de voorwaarde voor een cijfer dat het patroon breekt: een cijfer dat geen nul is."},
            "arguments": {"en": "The check calls `{call}`, with one text of digits, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(text)`?",
                          "nl": "De check roept `{call}` aan, met één tekst van cijfers, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(text)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `one_and_zeros` give `False` as soon as a digit after the first is not a zero?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je `one_and_zeros` `False` zodra een cijfer na het eerste geen nul is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `one_and_zeros` work for decimal text too, such as 1024, whose digits are more than zeros and ones?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je `one_and_zeros` ook voor tientallige tekst, zoals 1024, met meer cijfers dan nullen en enen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return True`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return True`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which numbers are a 1 with zeros in binary, but not in decimal?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke getallen zijn binair een 1 met nullen, en tientallig niet?"},
        },
    ),
}

# The lesson is done when these are correct. "levels" is the choice question at the end.
REQUIRED = ["columns", "zeros", "levels"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("columns", _C_START, "empty", None),
    ("columns", "", "empty", None),
    ("columns", _C, "correct", None),
    ("columns", _co("total >= 10"), "correct", None),
    ("columns", _co("9 < total"), "correct", None),
    ("columns", _co("not total <= 9"), "correct", None),
    ("columns", _C_TEN, "wrong", "ten"),
    ("columns", _C_NINE, "wrong", "nine"),
    ("columns", _C_CARRY, "wrong", "carry"),
    ("columns", _co("a[i] + b[i] > 9"), "almost", None),
    ("columns", _co("total > 5"), "wrong", None),
    ("columns", _co("totl > 9"), "error", None),
    ("columns", _C.replace("def add_columns(a, b):", "def add_columns(a):"), "error", "arguments"),
    ("columns", _C.replace("    return digits\n", "    if carry == -1:\n        return digits\n"), "wrong", "unreached"),
    ("columns", _C.replace("    return digits\n", "    result = digits\n"), "wrong", "no-return"),
    ("columns", _C.replace("    return digits\n", "    print(digits)\n"), "wrong", "prints"),
    ("columns", _C.replace("    return digits\n", "    extra = ...\n    return digits\n"), "wrong", "dots-left"),
    ("columns", "x = 1\n", "wrong", "no-function"),
    ("zeros", _Z_START, "empty", None),
    ("zeros", "", "empty", None),
    ("zeros", _Z, "correct", None),
    ("zeros", _zo("not digit == \"0\""), "correct", None),
    ("zeros", _zo("\"0\" != digit"), "correct", None),
    ("zeros", _zo("digit > \"0\""), "correct", None),
    ("zeros", _Z_INVERTED, "wrong", "inverted"),
    ("zeros", _Z_ONE, "wrong", "one"),
    ("zeros", _Z_TEXT, "wrong", "text"),
    ("zeros", _zo("digit == \"1\""), "almost", None),
    ("zeros", _zo("digit < \"0\""), "wrong", None),
    ("zeros", _zo("digit != zero"), "error", None),
    ("zeros", _Z.replace("def one_and_zeros(text):", "def one_and_zeros(text, base):"), "error", "arguments"),
    ("zeros", _Z.replace("    return True\n", ""), "wrong", "unreached"),
    ("zeros", "def one_and_zeros(text):\n    result = text\n", "wrong", "no-return"),
    ("zeros", _Z.replace("    return True\n", "    print(True)\n"), "wrong", "prints"),
    ("zeros", _Z.replace("    return True\n", "    extra = ...\n    return True\n"), "wrong", "dots-left"),
    ("zeros", "x = 1\n", "wrong", "no-function"),
]
