# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-before-computers: thinking machines before computers. "If p, then q" as a function of
two values that are True or False, with its truth table; "all A are B" as a function of two lists with one value per
thing, on four shapes (a square, a long rectangle, a kite and a circle); two forms of a syllogism, tried in every
small world of things that are A or not, B or not and C or not; and a choice about what Church and Turing showed in
1936.

A small world holds some of the eight kinds of things (A or not, B or not, C or not): 256 worlds. A form is valid
when its conclusion is true in every world in which its premises are true."""
import html
import itertools

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-before-computers"
LANGS = ("en", "nl")


class _NamedList(list):
    """A list that the check shows as `C.SQUARES`, and that a learner's function gets as a plain copy."""

    def __init__(self, name: str, values):
        super().__init__(values)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return list(self)


# ======== the four shapes and the logic ===================================================================================

# one value per shape, in the order: a square, a long rectangle, a kite, a circle
SQUARES = _NamedList("C.SQUARES", [True, False, False, False])
RECTANGLES = _NamedList("C.RECTANGLES", [True, True, False, False])
CORNERS = _NamedList("C.CORNERS", [True, True, True, False])   # has four corners


def implies(p: bool, q: bool) -> bool:
    """If p, then q: broken only when p is true and q is false."""
    return not (p and not q)


def all_are(a: list, b: list) -> bool:
    """All A are B: no thing is A and not B."""
    for k in range(len(a)):
        if a[k] and not b[k]:
            return False
    return True


# the kinds of things: A or not, B or not, C or not
KINDS = [list(kind) for kind in itertools.product([False, True], repeat=3)]

# two forms of a syllogism: (premise 1, premise 2, conclusion), each "all X are Y" with X and Y as 0 (A), 1 (B), 2 (C)
FORMS = {
    "valid": ((0, 1), (1, 2), (0, 2)),     # All A are B. All B are C. So all A are C.
    "invalid": ((0, 2), (1, 2), (0, 1)),   # All A are C. All B are C. So all A are B.
}


def worlds() -> list:
    """Every small world: for each of the 256 choices of kinds, the three lists of A, B and C, one value per thing."""
    out = []
    for mask in range(2 ** len(KINDS)):
        things = [kind for i, kind in enumerate(KINDS) if mask >> i & 1]
        out.append([[thing[j] for thing in things] for j in range(3)])
    return out


def tried(fn, form: str) -> list:
    """For each world in which both premises are true by fn: whether the conclusion is true there too."""
    first, second, then = FORMS[form]
    out = []
    for world in worlds():
        if fn(list(world[first[0]]), list(world[first[1]])) and fn(list(world[second[0]]), list(world[second[1]])):
            out.append(fn(list(world[then[0]]), list(world[then[1]])))
    return out


def facts() -> dict:
    """The numbers the texts give, worked out from the logic and the shapes."""
    return {
        "table": [[p, q, implies(p, q)] for p in (False, True) for q in (False, True)],
        "kept": sum(implies(p, q) for p in (False, True) for q in (False, True)),
        "shapes": {"squares-rectangles": all_are(SQUARES, RECTANGLES), "rectangles-squares": all_are(RECTANGLES, SQUARES),
                   "corners-rectangles": all_are(CORNERS, RECTANGLES), "rectangles-corners": all_are(RECTANGLES, CORNERS)},
        "worlds": len(worlds()),
        "valid": (len(tried(all_are, "valid")), tried(all_are, "valid").count(False)),
        "invalid": (len(tried(all_are, "invalid")), tried(all_are, "invalid").count(False)),
    }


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


IDEA_TEXT = {
    "en": {"title": "Reasoning by rules, before computers",
           "rows": [("about 350 BCE", "Aristotle", "rules for reasoning: the syllogism"),
                    ("about 1305", "Ramon Llull", "turning paper discs that combine ideas"),
                    ("1685", "Gottfried Wilhelm Leibniz", "“Let us calculate”"),
                    ("1837", "Charles Babbage", "the Analytical Engine, on paper"),
                    ("1843", "Ada Lovelace", "a first program for the engine"),
                    ("1854", "George Boole", "an algebra of true and false"),
                    ("1928", "Hilbert and Ackermann", "can a procedure decide every statement?"),
                    ("1936", "Church and Turing", "no: no procedure decides them all")],
           "alt": "A timeline from about 350 BCE to 1936. About 350 BCE, Aristotle: rules for reasoning, the syllogism. "
                  "About 1305, Ramon Llull: turning paper discs that combine ideas. 1685, Leibniz: let us calculate. "
                  "1837, Babbage: the Analytical Engine, on paper. 1843, Ada Lovelace: a first program for the engine. "
                  "1854, Boole: an algebra of true and false. 1928, Hilbert and Ackermann: can a procedure decide every "
                  "statement? 1936, Church and Turing: no procedure decides them all."},
    "nl": {"title": "Redeneren met regels, nog zonder computers",
           "rows": [("ca. 350 v.Chr.", "Aristoteles", "regels voor redeneren: het syllogisme"),
                    ("ca. 1305", "Ramon Llull", "draaiende schijven van papier"),
                    ("1685", "Gottfried Wilhelm Leibniz", "‘Laten we rekenen’"),
                    ("1837", "Charles Babbage", "de Analytical Engine, op papier"),
                    ("1843", "Ada Lovelace", "een eerste programma voor de machine"),
                    ("1854", "George Boole", "een algebra van waar en onwaar"),
                    ("1928", "Hilbert en Ackermann", "beslist een procedure elke uitspraak?"),
                    ("1936", "Church en Turing", "nee: geen procedure beslist alles")],
           "alt": "Een tijdlijn van ongeveer 350 voor Christus tot 1936. Rond 350 voor Christus, Aristoteles: regels voor "
                  "redeneren, het syllogisme. Rond 1305, Ramon Llull: draaiende schijven van papier. 1685, Leibniz: "
                  "laten we rekenen. 1837, Babbage: de Analytical Engine, op papier. 1843, Ada Lovelace: een eerste "
                  "programma voor de machine. 1854, Boole: een algebra van waar en onwaar. 1928, Hilbert en Ackermann: "
                  "beslist een procedure elke uitspraak? 1936, Church en Turing: geen procedure beslist alles."},
}

_ROW = 34   # the height of one row of the timeline


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    top, x_year, x_dot, x_text = 34, 84, 94, 106
    parts = [_t(0, 15, w["title"], 14, 600)]
    n = len(w["rows"])
    # the line through the dots; dashed for the long gap between the first two
    parts.append(f'<line x1="{x_dot}" y1="{top + 5}" x2="{x_dot}" y2="{top + _ROW + 5}" '
                 f'style="stroke:var(--ea-ink-3);stroke-width:1.5;stroke-dasharray:3 4"/>')
    parts.append(f'<line x1="{x_dot}" y1="{top + _ROW + 5}" x2="{x_dot}" y2="{top + (n - 1) * _ROW + 5}" '
                 f'style="stroke:var(--ea-ink-3);stroke-width:1.5"/>')
    for k, (year, who, what) in enumerate(w["rows"]):
        y = top + k * _ROW
        parts.append(f'<circle cx="{x_dot}" cy="{y + 5}" r="4" style="fill:var(--ea-page);stroke:var(--ea-ink);'
                     f'stroke-width:1.5"/>')
        parts.append(_t(x_year, y + 9, year, 11, 400, "var(--ea-ink-2)", "end"))
        parts.append(_t(x_text, y + 9, who, 12, 600))
        parts.append(_t(x_text, y + 24, what, 11, 400, "var(--ea-ink-2)"))
    return _svg(top + n * _ROW - 4, w["alt"], parts)


# ======== the pictures of the learner's work =============================================================================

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


def _bools(got, n: int) -> list | None:
    """got as a list of n values that are each True or False, or None."""
    if not isinstance(got, list) or len(got) != n or not all(isinstance(v, bool) for v in got):
        return None
    return list(got)


_ROWS = [(False, False), (False, True), (True, False), (True, True)]   # the rows of the truth table
_MAX_SQUARES = 64   # at most this many worlds in a row of the picture of exercise 2

YOURS_TEXT = {
    "en": {
        "implies": {"title": "The truth table of your implies",
                    "intro": "`p`: you pay by card. `q`: you type your PIN. The last column is what your `implies(p, q)` gives:",
                    "none": "Your `implies` does not give `True` or `False` for each of the four rows yet: the picture "
                            "appears when it does.",
                    "head": ["p", "q", "implies(p, q)", "example"],
                    "examples": ["cash, no PIN", "cash, PIN", "card, no PIN", "card, PIN"],
                    "right": "Your table matches \"if p, then q\": false in one row, card and no PIN, and true in the other three.",
                    "off": "In the row `p = {p}`, `q = {q}`, your `implies` gives `{got}`, and \"if p, then q\" is `{want}` there.",
                    "alt": "A truth table with four rows, for p and q each False or True, with the value your function "
                           "gives in the third column; a value that differs from if p then q is marked."},
        "all": {"title": "Two forms, tried in every small world",
                "intro": "A thing is A or not, B or not, and C or not: 8 kinds of things. A small world holds some of "
                         "the kinds, which makes 256 worlds. A square for each world in which your `all_are` finds both "
                         "premises true, filled in color when it finds the conclusion false there:",
                "none": "Your `all_are` does not give `True` or `False` for every small world yet: the picture appears "
                        "when it does.",
                "forms": {"valid": "All A are B. All B are C. So all A are C.",
                          "invalid": "All A are C. All B are C. So all A are B."},
                "count": "{n} worlds with true premises, {bad} with a false conclusion",
                "more": "{n} more are not drawn",
                "right": "The first form has no world with true premises and a false conclusion: it is valid. The second "
                         "has 16: in those worlds, something is A and C but not B. That form is not valid.",
                "off": "For \"{form}\" your `all_are` finds {n} worlds with true premises and {bad} with a false "
                       "conclusion; the rule finds {wn} and {wb}.",
                "alt": "Two rows of squares, one per form of reasoning: a square for each small world in which both "
                       "premises are true, filled in color when the conclusion is false there."},
    },
    "nl": {
        "implies": {"title": "De waarheidstabel van je implies",
                    "intro": "`p`: je betaalt met je pas. `q`: je typt je pincode. De laatste kolom is wat je `implies(p, q)` geeft:",
                    "none": "Je `implies` geeft nog niet `True` of `False` voor elk van de vier rijen: de afbeelding "
                            "verschijnt zodra dat zo is.",
                    "head": ["p", "q", "implies(p, q)", "voorbeeld"],
                    "examples": ["contant, geen pin", "contant, pin", "pas, geen pin", "pas, pin"],
                    "right": "Je tabel klopt met ‘als p, dan q’: onwaar in één rij, pas zonder pincode, en waar in de andere drie.",
                    "off": "In de rij `p = {p}`, `q = {q}` geeft je `implies` `{got}`, en ‘als p, dan q’ is daar `{want}`.",
                    "alt": "Een waarheidstabel met vier rijen, één voor elke combinatie van waar en onwaar voor p en q, met "
                           "in de derde kolom wat je functie geeft; een afwijkende waarde is gemarkeerd."},
        "all": {"title": "Twee vormen, geprobeerd in elke kleine wereld",
                "intro": "Een ding is A of niet, B of niet, en C of niet: 8 soorten dingen. Een kleine wereld bevat een "
                         "deel van de soorten, en zo zijn er 256 werelden. Een vierkantje voor elke wereld waarin je "
                         "`all_are` beide premissen waar vindt, gekleurd als je functie de conclusie daar onwaar vindt:",
                "none": "Je `all_are` geeft nog niet `True` of `False` voor elke kleine wereld: de afbeelding verschijnt "
                        "zodra dat zo is.",
                "forms": {"valid": "Alle A zijn B. Alle B zijn C. Dus: alle A zijn C.",
                          "invalid": "Alle A zijn C. Alle B zijn C. Dus: alle A zijn B."},
                "count": "{n} werelden met ware premissen, {bad} met een onware conclusie",
                "more": "nog {n} zijn niet getekend",
                "right": "De eerste vorm heeft geen wereld met ware premissen en een onware conclusie: de vorm is geldig. "
                         "De tweede heeft er 16: in deze werelden is een ding A en C, maar geen B. Deze vorm is niet geldig.",
                "off": "Bij ‘{form}’ vindt je `all_are` {n} werelden met ware premissen en {bad} met een onware "
                       "conclusie; de regel vindt er {wn} en {wb}.",
                "alt": "Twee rijen vierkantjes, één per vorm van redeneren: een vierkantje voor elke kleine wereld waarin "
                       "beide premissen waar zijn, gekleurd als de conclusie daar onwaar is."},
    },
}


def implies_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["implies"]
    fn = _fn(seen)
    got = _call(lambda: [fn(p, q) for p, q in _ROWS]) if fn is not None else None
    values = _bools(got, 4) if got is not _STOPPED else None
    if values is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    xs = [0, 52, 104, 214]   # where the four columns start
    head, row = 26, 26
    parts = [f'<line x1="0" y1="{head - 7}" x2="330" y2="{head - 7}" style="stroke:var(--ea-line);stroke-width:1"/>']
    for x, label in zip(xs, w["head"]):
        font = _CODE if x < 200 else ""
        parts.append(_t(x + 6, 12, label, 11.5, 600, "var(--ea-ink-2)", "start", font))
    off = []
    for k, ((p, q), mine) in enumerate(zip(_ROWS, values)):
        y = head + k * row
        want = implies(p, q)
        wrong = mine is not want
        if wrong:
            parts.append(f'<rect x="{xs[2]}" y="{y - 4}" width="{xs[3] - xs[2] - 6}" height="{row - 4}" rx="3" '
                         f'style="fill:var(--ea-loss-wash);stroke:var(--ea-loss);stroke-width:1"/>')
            off.append(w["off"].format(p=p, q=q, got=mine, want=want))
        parts.append(_t(xs[0] + 6, y + 13, str(p), 12, 400, "var(--ea-ink)", "start", _CODE))
        parts.append(_t(xs[1] + 6, y + 13, str(q), 12, 400, "var(--ea-ink)", "start", _CODE))
        parts.append(_t(xs[2] + 6, y + 13, str(mine), 12, 600, "var(--ea-loss-text)" if wrong else "var(--ea-ink)",
                        "start", _CODE))
        parts.append(_t(xs[3] + 6, y + 13, w["examples"][k], 11.5, 400, "var(--ea-ink-2)"))
    svg = _svg(head + 4 * row, w["alt"], parts)
    said = _note(" ".join(off), _LOSS_UI) if off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def all_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["all"]
    fn = _fn(seen)

    def strict(a, b):
        """fn(a, b), as long as it gives True or False: a premise that gives something else stops the picture."""
        value = fn(a, b)
        if not isinstance(value, bool):
            raise TypeError("not True or False")
        return value

    got = _call(lambda: {form: tried(strict, form) for form in FORMS}) if fn is not None else None
    if not isinstance(got, dict) or any(_bools(got[form], len(got[form])) is None for form in FORMS):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    size, gap, per_row = 12, 4, 16
    parts = []
    off = []
    y = 0
    for form in FORMS:
        found = got[form]
        want = tried(all_are, form)
        parts.append(_t(0, y + 13, w["forms"][form], 12, 600))
        y += 22
        shown = found[:_MAX_SQUARES]
        for k, conclusion in enumerate(shown):
            x, yy = (k % per_row) * (size + gap), y + (k // per_row) * (size + gap)
            style = ("fill:var(--ea-page);stroke:var(--ea-ink-3);stroke-width:1" if conclusion
                     else "fill:var(--ea-loss);stroke:var(--ea-loss);stroke-width:1")
            parts.append(f'<rect x="{x}" y="{yy}" width="{size}" height="{size}" rx="2" style="{style}"/>')
        rows = max(1, -(-len(shown) // per_row))
        y += rows * (size + gap) + 10
        parts.append(_t(0, y, w["count"].format(n=len(found), bad=found.count(False)), 11, 400, "var(--ea-ink-2)"))
        if len(found) > _MAX_SQUARES:
            y += 15
            parts.append(_t(0, y, w["more"].format(n=len(found) - _MAX_SQUARES), 11, 400, "var(--ea-ink-2)"))
        y += 22
        if (len(found), found.count(False)) != (len(want), want.count(False)):
            off.append(w["off"].format(form=w["forms"][form], n=len(found), bad=found.count(False), wn=len(want),
                                       wb=want.count(False)))
    svg = _svg(y - 8, w["alt"], parts)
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

# exercise 1: implies
_I_HEAD = "def implies(p, q):\n"
_I_END = "    return not broken\n"


def _i(expression: str) -> str:
    return _I_HEAD + f"    broken = {expression}\n" + _I_END


_I_START = _i("...")
_I = _i("p and not q")
_I_AND = _i("p and q")
_I_REVERSED = _i("q and not p")
_I_ONLY_Q = _i("not q")

# exercise 2: all_are
_A_HEAD = ("def all_are(a, b):\n"
           "    for k in range(len(a)):\n")
_A_END = "            return False\n    return True\n"


def _a(test: str) -> str:
    return _A_HEAD + f"        if {test}:\n" + _A_END


_A_START = _a("...")
_A = _a("a[k] and not b[k]")
_A_BOTH = _a("a[k] and b[k]")
_A_REVERSED = _a("b[k] and not a[k]")
_A_ONLY_B = _a("not b[k]")

EXERCISES = {
    "implies": FunctionBox(
        name="implies",
        function="implies",
        start=_I_START,
        solution=_I,
        visible=[(True, False), (False, False)],
        hidden=[(False, True), (True, True)],
        first=[_DOTS],
        picture=implies_picture,
        mistakes=[
            Mistake("and", wrong=_I_AND,
                    en="`{call}` gives {got}, and it should give {want}: your `broken` is true when `p` and `q` are both true, and then the promise is kept. In which row is it broken?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `broken` is waar als `p` en `q` allebei waar zijn, en dan wordt de belofte gehouden. In welke rij wordt de belofte gebroken?"),
            Mistake("reversed", wrong=_I_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your `broken` is true when `q` is true and `p` is false, and then nothing was promised. Which of the two has to be true for a broken promise, and which false?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `broken` is waar als `q` waar is en `p` onwaar, en dan was er niets beloofd. Welke van de twee moet waar zijn voor een gebroken belofte, en welke onwaar?"),
            Mistake("only-q", wrong=_I_ONLY_Q,
                    en="`{call}` gives {got}, and it should give {want}: with `p` false, nothing was promised, so nothing can be broken. Does `broken` look at `p` too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `p` onwaar was er niets beloofd, dus kan er niets gebroken worden. Kijkt `broken` ook naar `p`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a value that is `True` only when the promise is broken.",
                      "nl": "Vervang de `...` door een waarde die alleen `True` is als de belofte gebroken wordt."},
            "arguments": {"en": "The check calls `{call}`, with two values that are each `True` or `False`, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(p, q)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden die elk `True` of `False` zijn, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p, q)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `broken` true when `p` is true and `q` is false, and false in the other three rows?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `broken` waar als `p` waar is en `q` onwaar, en onwaar in de andere drie rijen?"},
            "almost": {"en": "Right for `implies(True, False)` and `implies(False, False)`. But `{call}` gives {got}, and it should give {want}. Does `broken` use `p` and `q`, and not a fixed value?",
                       "nl": "Goed voor `implies(True, False)` en `implies(False, False)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt `broken` de waarden `p` en `q`, en geen vaste waarde?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return not broken`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return not broken`?"},
            "correct": {"en": "Right in all {n} rows. \"If p, then q\" is false in one row only: you pay by card and type no PIN. In the picture: in how many of the four rows is the promise kept?",
                        "nl": "Goed in alle {n} rijen. ‘Als p, dan q’ is in één rij onwaar: je betaalt met je pas en typt geen pincode. In de afbeelding: in hoeveel van de vier rijen wordt de belofte gehouden?"},
        },
    ),
    "all": FunctionBox(
        name="all",
        function="all_are",
        start=_A_START,
        solution=_A,
        visible=[(SQUARES, RECTANGLES)],
        hidden=[(RECTANGLES, SQUARES), (CORNERS, RECTANGLES), (RECTANGLES, CORNERS), ([], []), ([False], [False]),
                ([False, True, True], [False, True, False]), ([True, False], [True, False])],
        first=[_DOTS],
        picture=all_picture,
        mistakes=[
            Mistake("both", wrong=_A_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: the square is a square and a rectangle, and that agrees with the rule. Which thing breaks \"all A are B\": one that is A and B, or one that is A and not B?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het vierkant is een vierkant en een rechthoek, en dat klopt met de regel. Welk ding breekt ‘alle A zijn B’: een ding dat A en B is, of een ding dat A is en geen B?"),
            Mistake("reversed", wrong=_A_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your test finds the long rectangle, a rectangle that is not a square. That breaks \"all B are A\", the other way round. Which of `a[k]` and `b[k]` has to be true for a thing that breaks \"all A are B\"?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test vindt de lange rechthoek, een rechthoek die geen vierkant is. Zo'n rechthoek breekt ‘alle B zijn A’, andersom. Welke van `a[k]` en `b[k]` moet waar zijn voor een ding dat ‘alle A zijn B’ breekt?"),
            Mistake("only-b", wrong=_A_ONLY_B,
                    en="`{call}` gives {got}, and it should give {want}: your test finds the kite, which is not a rectangle, but not a square either. Does a thing that is not A matter for \"all A are B\"?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test vindt de vlieger, geen rechthoek, maar ook geen vierkant. Telt een ding dat geen A is mee voor ‘alle A zijn B’?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is `True` for a thing that breaks \"all A are B\".",
                      "nl": "Vervang de `...` door een test die `True` is voor een ding dat ‘alle A zijn B’ breekt."},
            "arguments": {"en": "The check calls `{call}`, with two lists of `True` and `False`, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(a, b)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten van `True` en `False`, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(a, b)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your test true for a thing that is A and not B, and only for such a thing?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je test waar voor een ding dat A is en geen B, en alleen voor zo'n ding?"},
            "almost": {"en": "Right for the four shapes. But `{call}` gives {got}, and it should give {want}. Does your test use `a[k]` and `b[k]`, and not fixed values?",
                       "nl": "Goed voor de vier vormen. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je test `a[k]` en `b[k]`, en geen vaste waarden?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return True`, under the loop?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return True`, onder de loop?"},
            "correct": {"en": "Right in all {n} cases. In the four shapes, all squares are rectangles, but not all rectangles are squares, and the kite has four corners without being a rectangle. In the picture: which of the two forms is valid?",
                        "nl": "Goed in alle {n} gevallen. Bij de vier vormen zijn alle vierkanten rechthoeken, maar niet alle rechthoeken vierkanten, en de vlieger heeft vier hoeken zonder een rechthoek te zijn. In de afbeelding: welke van de twee vormen is geldig?"},
        },
    ),
}

# The lesson is done when these are correct. "decide" is the choice question at the end.
REQUIRED = ["implies", "all", "decide"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("implies", _I_START, "empty", None),
    ("implies", "", "empty", None),
    ("implies", _I, "correct", None),
    ("implies", _i("not q and p"), "correct", None),
    ("implies", _i("p == True and q == False"), "correct", None),
    ("implies", _i("p and q == False"), "correct", None),
    ("implies", _I_AND, "wrong", "and"),
    ("implies", _I_REVERSED, "wrong", "reversed"),
    ("implies", _I_ONLY_Q, "wrong", "only-q"),
    ("implies", _i("q"), "wrong", None),
    ("implies", _i("p"), "almost", None),
    ("implies", _i("p and not qq"), "error", None),
    ("implies", _I.replace("def implies(p, q):", "def implies(p):"), "error", "arguments"),
    ("implies", _I.replace("    return not broken\n", ""), "wrong", "no-return"),
    ("implies", _I.replace("    return not broken\n", "    print(not broken)\n"), "wrong", "prints"),
    ("implies", _I.replace("    return not broken\n", "    extra = ...\n    return not broken\n"), "wrong", "dots-left"),
    ("implies", "x = 1\n", "wrong", "no-function"),
    ("all", _A_START, "empty", None),
    ("all", "", "empty", None),
    ("all", _A, "correct", None),
    ("all", _a("not b[k] and a[k]"), "correct", None),
    ("all", _a("a[k] == True and b[k] == False"), "correct", None),
    ("all", _a("a[k] and b[k] == False"), "correct", None),
    ("all", _A_BOTH, "wrong", "both"),
    ("all", _A_REVERSED, "wrong", "reversed"),
    ("all", _A_ONLY_B, "wrong", "only-b"),
    ("all", _a("a[k] != b[k]"), "wrong", None),
    ("all", _a("a[0] and not b[0]"), "almost", None),
    ("all", _a("a[k] and not c[k]"), "error", None),
    ("all", _A.replace("def all_are(a, b):", "def all_are(a):"), "error", "arguments"),
    ("all", _A.replace("    return True\n", ""), "wrong", "unreached"),
    ("all", _A.replace("return False", "found = False").replace("    return True\n", ""), "wrong", "no-return"),
    ("all", _A.replace("    return True\n", "    print(True)\n"), "wrong", "prints"),
    ("all", _A.replace("    return True\n", "    extra = ...\n    return True\n"), "wrong", "dots-left"),
    ("all", "x = 1\n", "wrong", "no-function"),
]
