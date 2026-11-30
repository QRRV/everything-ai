# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-physical-symbol-systems: Newell and Simon's physical symbol system hypothesis, that a
system which builds and changes structures of symbols has the necessary and sufficient means for general intelligent
action; computationalism, that the mind is a computational system; and Fodor's language of thought, a mental language
whose sentences are built from words. The course writes thoughts as lists of symbols in capitals, such as
["ADA", "LOVES", "BO"]. The worked example copies a thought and changes one symbol in the copy; the learner writes
rewrite, which replaces each symbol that has a rule by what the rule says, whatever the symbol means, and thoughts,
which builds every thought "A R B" with two different names from a list of names and a list of relations. The pictures
show three rewrites of one thought with the learner's rewrite, and a grid of the thoughts the learner's thoughts builds
from four names. And a choice: what follows about a human brain if the hypothesis is true?

Sources, read on 30 November 2026. A. Newell and H. A. Simon, "Computer Science as Empirical Inquiry: Symbols and
Search", Communications of the ACM 19 (3), March 1976, 113-126, the 1975 ACM Turing Award lecture: "A physical symbol
system has the necessary and sufficient means for general intelligent action."; necessary means that "any system that
exhibits general intelligence will prove upon analysis to be a physical symbol system."; sufficient means that "any
physical symbol system of sufficient size can be organized further to exhibit general intelligence."; "A physical
symbol system consists of a set of entities, called symbols, which are physical patterns"; expressions are "symbol
structures"; "processes of creation, modification, reproduction and destruction"; "This is an empirical hypothesis.";
"The hypothesis is an empirical generalization and not a theorem." Stanford Encyclopedia of Philosophy: M. Rescorla,
"The Language of Thought Hypothesis" (first published 28 May 2019, revised 16 October 2023): "The language of thought
hypothesis (LOTH) proposes that thinking occurs in a mental language."; "Often called Mentalese, the mental language
resembles spoken language in several key respects"; "The watershed was publication of Jerry Fodor's The Language of
Thought (1975)."; "complex linguistic expressions are built from simpler linguistic expressions"; "Modern proponents of
LOTH typically endorse the computational theory of mind (CTM), which claims that the mind is a computational system."
M. Rescorla, "The Computational Theory of Mind" (first published 16 October 2015): "Advances in computing raise the
prospect that the mind itself is a computational system"; "Computationalists are researchers who endorse CTM, at least
as applied to certain important mental processes."; "According to CCTM, the mind is a computational system similar in
important respects to a Turing machine"; "CCTM holds that the mind literally is a computing system."; "A Turing machine
is an abstract model of an idealized computing device with unlimited time and storage space at its disposal." The
thoughts, names, relations and rules are the course's own example. Every value a learner's code gives back is shown
through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-physical-symbol-systems"
LANGS = ("en", "nl")

# ======== the symbols, the thoughts and the rules ========================================================================

# A thought in the course's small language of thought: a list of symbols, written in capitals. A rule set says which
# symbol becomes which; a symbol without a rule stays as it is. BLORKS is a made-up symbol that means nothing.
THOUGHT = ["ADA", "LOVES", "BO"]
SWAP = {"ADA": "BO", "BO": "ADA"}
ENGLISH = {"ADA": "Ada", "LOVES": "loves", "BO": "Bo"}
NONSENSE = {"LOVES": "BLORKS"}
RULES = [SWAP, ENGLISH, NONSENSE]   # the three rule sets of the picture of rewrite

NAMES = ["ADA", "BO"]
RELATIONS = ["LOVES", "HELPS"]
FOUR = ["ADA", "BO", "CY", "DEE"]   # the four names of the picture of thoughts
SEES = ["SEES"]


def rewrite(expression, rules):
    new = []
    for symbol in expression:
        if symbol in rules:
            new.append(rules[symbol])
        else:
            new.append(symbol)
    return new


def thoughts(names, relations):
    made = []
    for a in names:
        for r in relations:
            for b in names:
                if a != b:
                    made.append(f"{a} {r} {b}")
    return made


def numbers() -> dict:
    return {"rewritten": [rewrite(THOUGHT, rules) for rules in RULES],
            "thoughts": thoughts(NAMES, RELATIONS),
            "four": len(thoughts(FOUR, SEES)),
            "thousand": 1000 * 999}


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
        "top": "a physical symbol system",
        "symbols": "symbols", "expression": "an expression",
        "processes": ["create", "copy", "modify", "destroy"],
        "gone": "(gone)",
        "alt": "A physical symbol system. Symbols: ADA, BO, LOVES, SEES. An expression built from them: ADA LOVES BO. Four processes work on expressions: create makes ADA SEES BO, copy makes ADA LOVES BO again, modify makes BO LOVES ADA, and destroy removes the expression.",
    },
    "nl": {
        "top": "een physical symbol system",
        "symbols": "symbolen", "expression": "een expressie",
        "processes": ["maken", "kopiëren", "wijzigen", "vernietigen"],
        "gone": "(weg)",
        "alt": "Een physical symbol system. Symbolen: ADA, BO, LOVES, SEES. Een expressie die daaruit gebouwd is: ADA LOVES BO. Vier processen werken op expressies: maken levert ADA SEES BO, kopiëren levert nog eens ADA LOVES BO, wijzigen levert BO LOVES ADA, en vernietigen haalt de expressie weg.",
    },
}

_IDEA_RESULTS = [["ADA", "SEES", "BO"], ["ADA", "LOVES", "BO"], ["BO", "LOVES", "ADA"], []]


def _symbols(x: float, y: float, symbols: list, stroke: str = "var(--ea-ink-2)", fill: str = "var(--ea-page)",
             ink: str = "var(--ea-ink)", dash: str = "", marks: list = None) -> tuple:
    """A row of symbol chips from x at height y; gives the parts and the x after the last chip. marks says, for each
    chip, whether it differs from the course (drawn purple and dashed)."""
    parts = []
    for k, symbol in enumerate(symbols):
        label = symbol if len(symbol) <= 9 else symbol[:8] + "…"
        width = 10 + 5.6 * len(label)
        off = bool(marks and marks[k])
        parts += [_rect(x, y, width, 17, fill, "var(--ea-loss)" if off else stroke, "3 2" if off else dash),
                  _t(x + width / 2, y + 12, label, 8.5, 400, "var(--ea-loss-text)" if off else ink, "middle", _MONO)]
        x += width + 4
    return parts, x


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    parts = [_t(165, 13, w["top"], 10.5, 600, "var(--ea-ink)", "middle"),
             _t(8, 36, w["symbols"], 9, 400, "var(--ea-ink-2)")]
    chips, _ = _symbols(96, 24, ["ADA", "BO", "LOVES", "SEES"])
    parts += chips + [_t(8, 64, w["expression"], 9, 400, "var(--ea-ink-2)"),
                      _rect(92, 49, 128, 25, "var(--ea-inset)", "var(--ea-ink)")]
    chips, _ = _symbols(96, 53, THOUGHT)
    parts += chips
    for k, (name, result) in enumerate(zip(w["processes"], _IDEA_RESULTS)):
        y = 88 + k * 24
        parts += [_line(8, y - 4, 322, y - 4, "var(--ea-line)", 1),
                  _t(8, y + 12, name, 9.5, 600, "var(--ea-ink)"),
                  _line(78, y + 8, 88, y + 8), _line(84, y + 5, 88, y + 8), _line(84, y + 11, 88, y + 8)]
        if result:
            chips, _ = _symbols(96, y, result)
            parts += chips
        else:
            parts.append(_t(96, y + 12, w["gone"], 9, 400, "var(--ea-ink-3)"))
    return _svg(88 + 4 * 24 + 2, w["alt"], parts)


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


def _listed(fn):
    """The learner's rewrite, made to give back a list of texts or stop."""
    def mine(expression, rules):
        got = fn(list(expression), dict(rules))
        if type(got) is not list or any(type(x) is not str for x in got):
            raise TypeError("not a list of texts")
        return got
    return mine


def _made(fn):
    """The learner's thoughts, made to give back a list of texts or stop."""
    def mine(names, relations):
        got = fn(list(names), list(relations))
        if type(got) is not list or any(type(x) is not str for x in got):
            raise TypeError("not a list of texts")
        return got
    return mine


YOURS_TEXT = {
    "en": {
        "rewrite": {
            "title": "Your rewrite and three sets of rules",
            "intro": "The thought `THOUGHT`, `[\"ADA\", \"LOVES\", \"BO\"]`, with three sets of rules: `SWAP`, `ENGLISH` and `NONSENSE`. For each, on the left the thought, and on the right what your `rewrite` gives.",
            "none": "Your `rewrite` does not give back a list of texts yet, such as `[\"BO\", \"LOVES\", \"ADA\"]`. The picture appears when it does.",
            "right": "Right: your `rewrite` only looks at the shape of each symbol and at the rules. It swaps the names, translates into English and puts in a made-up symbol just as easily: what a symbol means plays no part. For Newell and Simon, intelligence is built from processes like this one.",
            "off": "A purple symbol differs from the course. Does your `rewrite` add, for a symbol with a rule, what the rule says, and the symbol itself otherwise?",
        },
        "thoughts": {
            "title": "The thoughts your thoughts builds from four names",
            "intro": "What your `thoughts` gives for `thoughts([\"ADA\", \"BO\", \"CY\", \"DEE\"], [\"SEES\"])`, as a grid: a filled cell means that the thought A SEES B is in your list, with A on the left and B at the top.",
            "none": "Your `thoughts` does not give back a list of texts yet, such as `[\"ADA SEES BO\"]`. The picture appears when it does.",
            "right": "Right: from four names and one relation, your `thoughts` builds all twelve. Every thought comes with its mirror image: if ADA SEES BO is in the list, BO SEES ADA is too. With 1,000 names, the same lines build 999,000 thoughts for each relation.",
            "off": "A purple cell or line differs from the course. Does your `thoughts` add each thought as one text: the first name, the relation and the second name, with a space between them?",
        },
        "labels": ["swap the names", "into English", "a made-up symbol"],
        "missing": "missing: {n}",
        "yes": "yes",
        "count": "your list: {n} thoughts, the course: {m}",
        "extra": "not in the course's list:",
        "more": "and {n} more",
        "alt_rewrite": "The thought ADA LOVES BO with three sets of rules, and what your rewrite gives: {rows}.",
        "alt_thoughts": "A grid of the thoughts A SEES B with four names; your list has {n} thoughts, of which {hit} are in the course's list of {m}.",
    },
    "nl": {
        "rewrite": {
            "title": "Jouw rewrite en drie sets regels",
            "intro": "De gedachte `THOUGHT`, `[\"ADA\", \"LOVES\", \"BO\"]`, met drie sets regels: `SWAP`, `ENGLISH` en `NONSENSE`. Bij elke set links de gedachte, en rechts wat je `rewrite` geeft.",
            "none": "Je `rewrite` geeft nog geen lijst met teksten terug, zoals `[\"BO\", \"LOVES\", \"ADA\"]`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: je `rewrite` kijkt alleen naar de vorm van elk symbool en naar de regels. Je `rewrite` wisselt de namen, vertaalt naar het Engels en zet er net zo makkelijk een verzonnen symbool in: de betekenis van een symbool speelt geen rol. Volgens Newell en Simon is intelligentie opgebouwd uit processen zoals dit.",
            "off": "Een paars symbool verschilt van de course. Zet je `rewrite` bij een symbool met een regel neer wat de regel zegt, en anders het symbool zelf?",
        },
        "thoughts": {
            "title": "De gedachten die je thoughts bouwt uit vier namen",
            "intro": "Wat je `thoughts` geeft voor `thoughts([\"ADA\", \"BO\", \"CY\", \"DEE\"], [\"SEES\"])`, als raster: een gevuld vakje betekent dat de gedachte A SEES B in je lijst staat, met A links en B bovenaan.",
            "none": "Je `thoughts` geeft nog geen lijst met teksten terug, zoals `[\"ADA SEES BO\"]`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: uit vier namen en één relatie bouwt je `thoughts` alle twaalf. Elke gedachte komt met het spiegelbeeld: staat ADA SEES BO in de lijst, dan staat BO SEES ADA er ook in. Met 1.000 namen bouwen dezelfde regels 999.000 gedachten per relatie.",
            "off": "Een paars vakje of een paarse regel verschilt van de course. Voegt je `thoughts` elke gedachte toe als één tekst: de eerste naam, de relatie en de tweede naam, met een spatie ertussen?",
        },
        "labels": ["namen wisselen", "naar het Engels", "een verzonnen symbool"],
        "missing": "ontbreekt: {n}",
        "yes": "ja",
        "count": "jouw lijst: {n} gedachten, de course: {m}",
        "extra": "niet in de lijst van de course:",
        "more": "en nog {n}",
        "alt_rewrite": "De gedachte ADA LOVES BO met drie sets regels, en wat je rewrite geeft: {rows}.",
        "alt_thoughts": "Een raster van de gedachten A SEES B met vier namen; je lijst heeft {n} gedachten, waarvan {hit} in de lijst van de course staan, met {m} gedachten.",
    },
}


def _rules_text(rules: dict) -> str:
    return "  ".join(f"{k}→{v}" for k, v in rules.items())


def rewrite_svg(said: list, w: dict) -> tuple:
    """For each rule set of RULES, the thought and the learner's rewrite of it; a symbol that differs from the course's
    is purple, and a missing one is counted. Gives the svg and the number of symbols that differ."""
    parts, off, rows = [], 0, []
    for k, (rules, got) in enumerate(zip(RULES, said)):
        y = 6 + k * 48
        if k:
            parts.append(_line(4, y - 4, 326, y - 4, "var(--ea-line)", 1))
        parts += [_t(8, y + 10, w["labels"][k], 9.5, 600, "var(--ea-ink)"),
                  _t(124, y + 10, _rules_text(rules), 8, 400, "var(--ea-ink-2)", "start", _MONO)]
        chips, x = _symbols(8, y + 18, THOUGHT)
        parts += chips + [_line(x + 2, y + 26.5, x + 14, y + 26.5), _line(x + 10, y + 23.5, x + 14, y + 26.5),
                          _line(x + 10, y + 29.5, x + 14, y + 26.5)]
        course = rewrite(THOUGHT, rules)
        shown = got[:5]
        marks = [j >= len(course) or s != course[j] for j, s in enumerate(shown)]
        chips, x2 = _symbols(x + 20, y + 18, shown, "var(--ea-data)", "var(--ea-data-wash)", "var(--ea-data-text)",
                             marks=marks)
        parts += chips
        wrong = sum(marks) + max(len(got) - 5, 0) + max(len(course) - len(got), 0)
        if len(got) > 5:
            parts.append(_t(x2, y + 30, "…", 10, 400, "var(--ea-loss-text)"))
        if len(got) < len(course):
            parts.append(_t(x2 + 2, y + 30, w["missing"].format(n=len(course) - len(got)), 8.5, 400, "var(--ea-loss-text)"))
        off += wrong
        rows.append(f'{w["labels"][k]}: {" ".join(got)}')
    return _svg(6 + len(RULES) * 48, w["alt_rewrite"].format(rows="; ".join(rows)), parts), off


def thoughts_svg(got: list, w: dict) -> tuple:
    """A grid of the thoughts A SEES B with the names of FOUR: a filled cell for a thought in the learner's list, a
    purple dashed cell for one that is missing; below, the count and the learner's texts that are not in the course's
    list. Gives the svg and the number of things that differ."""
    course = thoughts(FOUR, SEES)
    parts, off, seen_ = [], 0, []
    x0, y0, cw, ch = 70.0, 20.0, 44.0, 22.0
    for j, b in enumerate(FOUR):
        parts.append(_t(x0 + j * cw + cw / 2, 13, b, 8.5, 600, "var(--ea-ink)", "middle", _MONO))
    for i, a in enumerate(FOUR):
        y = y0 + i * ch
        parts.append(_t(60, y + 14, a, 8.5, 600, "var(--ea-ink)", "end", _MONO))
        for j, b in enumerate(FOUR):
            x = x0 + j * cw
            if a == b:
                parts.append(_t(x + cw / 2, y + 14, "—", 9, 400, "var(--ea-ink-3)", "middle"))
            elif f"{a} SEES {b}" in got:
                parts += [_rect(x + 3, y + 3, cw - 6, ch - 6, "var(--ea-data-wash)", "var(--ea-data)"),
                          _t(x + cw / 2, y + 14, w["yes"], 8.5, 400, "var(--ea-data-text)", "middle")]
            else:
                off += 1
                parts.append(_rect(x + 3, y + 3, cw - 6, ch - 6, "none", "var(--ea-loss)", "3 2"))
    y = y0 + len(FOUR) * ch + 18
    extra = []
    for item in got:
        if item not in course or item in seen_:
            extra.append(item)
        seen_.append(item)
    off += len(extra)
    differs = len(got) != len(course)
    parts.append(_t(8, y, w["count"].format(n=len(got), m=len(course)), 9, 400,
                    "var(--ea-loss-text)" if differs else "var(--ea-ink-2)"))
    if extra:
        y += 18
        parts.append(_t(8, y, w["extra"], 9, 400, "var(--ea-loss-text)"))
        for item in extra[:3]:
            y += 15
            label = item if len(item) <= 44 else item[:43] + "…"
            parts.append(_t(16, y, label, 8.5, 400, "var(--ea-loss-text)", "start", _MONO))
        if len(extra) > 3:
            y += 15
            parts.append(_t(16, y, w["more"].format(n=len(extra) - 3), 8.5, 400, "var(--ea-loss-text)"))
    hit = len([t for t in course if t in got])
    alt = w["alt_thoughts"].format(n=len(got), hit=hit, m=len(course))
    return _svg(y + 8, alt, parts), off


def rewrite_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["rewrite"], YOURS_TEXT[lang]
    fn = _fn(seen)
    said = _STOPPED if fn is None else _call(lambda: [_listed(fn)(THOUGHT, rules) for rules in RULES])
    if type(said) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = rewrite_svg(said, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def thoughts_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["thoughts"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: _made(fn)(FOUR, SEES))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = thoughts_svg(got, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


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

# exercise 1: rewrite
_R_HEAD = ("def rewrite(expression, rules):\n"
           "    new = []\n"
           "    for symbol in expression:\n"
           "        if symbol in rules:\n")
_R_TAIL = ("        else:\n"
           "            new.append(symbol)\n"
           "    return new\n")


def _rw(fill: str) -> str:
    return _R_HEAD + f"            new.append({fill})\n" + _R_TAIL


_R_START = _rw("...")
_R = _rw("rules[symbol]")
_R_SAME = _rw("symbol")
_R_WHOLE = _rw("rules")
_R_NESTED = _rw("[rules[symbol]]")

# exercise 2: thoughts
_H_HEAD = ("def thoughts(names, relations):\n"
           "    made = []\n"
           "    for a in names:\n"
           "        for r in relations:\n"
           "            for b in names:\n"
           "                if a != b:\n")
_H_TAIL = "    return made\n"


def _th(fill: str) -> str:
    return _H_HEAD + f"                    made.append({fill})\n" + _H_TAIL


_H_START = _th("...")
_H = _th('f"{a} {r} {b}"')
_H_LETTER = _th('f"{a} r {b}"')
_H_ORDER = _th('f"{r} {a} {b}"')
_H_GLUED = _th('f"{a}{r}{b}"')


class Named(list):
    """A list of the lesson's, written in the check's messages by its name."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return [copy.deepcopy(x, memo) for x in self]


class NamedDict(dict):
    """A dictionary of the lesson's, written in the check's messages by its name."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


_THOUGHT = Named(THOUGHT, "THOUGHT")
_SWAP, _ENGLISH, _NONSENSE = NamedDict(SWAP, "SWAP"), NamedDict(ENGLISH, "ENGLISH"), NamedDict(NONSENSE, "NONSENSE")
_NAMES, _RELATIONS = Named(NAMES, "NAMES"), Named(RELATIONS, "RELATIONS")

EXERCISES = {
    "rewrite": FunctionBox(
        name="rewrite",
        function="rewrite",
        start=_R_START,
        solution=_R,
        visible=[(_THOUGHT, _SWAP), (_THOUGHT, _ENGLISH)],
        hidden=[(_THOUGHT, _NONSENSE), (_THOUGHT, {}), ([], _SWAP), (["BO", "HELPS", "BO"], _SWAP),
                (_THOUGHT, {"ADA": "BO", "BO": "CY"}), (["X"], {"X": "Y", "Y": "Z"}),
                (["ADA", "SEES", "BO", "SEES", "ADA"], _SWAP), (["WHALES", "ARE", "MAMMALS"], {"ARE": "ARE NOT"})],
        first=[_DOTS],
        picture=rewrite_picture,
        mistakes=[
            Mistake("same", wrong=_R_SAME,
                    en="`{call}` gives {got}, and it should give {want}: your `rewrite` adds the old symbol again, even when it has a rule. What does the rule give for this symbol?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `rewrite` zet ook bij een symbool met een regel het oude symbool neer. Wat geeft de regel voor dit symbool?"),
            Mistake("whole", wrong=_R_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your `rewrite` adds the whole dictionary of rules. Which one value of `rules` belongs to this symbol?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `rewrite` zet de hele dictionary met regels neer. Welke ene waarde uit `rules` hoort bij dit symbool?"),
            Mistake("nested", wrong=_R_NESTED,
                    en="`{call}` gives {got}, and it should give {want}: your `rewrite` adds a list with the new symbol in it, so the expression gets lists inside. Can you add the new symbol itself?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `rewrite` zet een lijst met het nieuwe symbool neer, dus krijgt de expressie lijsten erin. Kun je het nieuwe symbool zelf toevoegen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what goes into the new expression for a symbol that has a rule: what the rule says for this symbol.",
                      "nl": "Vervang de `...` door wat er in de nieuwe expressie komt voor een symbool met een regel: wat de regel voor dit symbool zegt."},
            "arguments": {"en": "The check calls `{call}`, with an expression and a dictionary of rules, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(expression, rules)`?",
                          "nl": "De check roept `{call}` aan, met een expressie en een dictionary met regels, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(expression, rules)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `rewrite` add, for a symbol with a rule, what the rule says?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zet je `rewrite` bij een symbool met een regel neer wat de regel zegt?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your `rewrite` work for expressions of any length?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je `rewrite` voor expressies van elke lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return new`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return new`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: does your `rewrite` need to know what any symbol means?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: moet je `rewrite` weten wat een symbool betekent?"},
        },
    ),
    "thoughts": FunctionBox(
        name="thoughts",
        function="thoughts",
        start=_H_START,
        solution=_H,
        visible=[(_NAMES, _RELATIONS), (["ADA", "BO", "CY"], ["SEES"])],
        hidden=[([], ["SEES"]), (["ADA"], ["SEES"]), (_NAMES, []), (FOUR, ["SEES"]), (["CY", "ADA"], ["HELPS", "SEES", "LOVES"]),
                (["WHALES", "MAMMALS"], ["ARE"]), (FOUR, _RELATIONS)],
        first=[_DOTS],
        picture=thoughts_picture,
        mistakes=[
            Mistake("letter", wrong=_H_LETTER,
                    en="`{call}` gives {got}, and it should give {want}: your thoughts have the letter r where the relation should be. What makes an f-string fill in the value of `r`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gedachten hebben de letter r op de plek van de relatie. Waardoor vult een f-string de waarde van `r` in?"),
            Mistake("order", wrong=_H_ORDER,
                    en="`{call}` gives {got}, and it should give {want}: your thoughts begin with the relation. In which order do the first name, the relation and the second name come?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gedachten beginnen met de relatie. In welke volgorde komen de eerste naam, de relatie en de tweede naam?"),
            Mistake("glued", wrong=_H_GLUED,
                    en="`{call}` gives {got}, and it should give {want}: the symbols in your thoughts stick together. What comes between two symbols?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de symbolen in je gedachten plakken aan elkaar. Wat komt er tussen twee symbolen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the thought as one text: the first name, the relation and the second name, with a space between them.",
                      "nl": "Vervang de `...` door de gedachte als één tekst: de eerste naam, de relatie en de tweede naam, met een spatie ertussen."},
            "arguments": {"en": "The check calls `{call}`, with a list of names and a list of relations, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(names, relations)`?",
                          "nl": "De check roept `{call}` aan, met een lijst namen en een lijst relaties, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(names, relations)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each thought read like `\"ADA LOVES BO\"`: the first name, the relation and the second name, with a space between them?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Ziet elke gedachte eruit als `\"ADA LOVES BO\"`: de eerste naam, de relatie en de tweede naam, met een spatie ertussen?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your `thoughts` work for lists of any length?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je `thoughts` voor lijsten van elke lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return made`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return made`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which thought always comes with ADA SEES BO, and how many would 1,000 names give?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke gedachte komt altijd mee met ADA SEES BO, en hoeveel gedachten zouden 1.000 namen geven?"},
        },
    ),
}

# The lesson is done when these are correct. "brain" is the choice question at the end.
REQUIRED = ["rewrite", "thoughts", "brain"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("rewrite", _R_START, "empty", None),
    ("rewrite", "", "empty", None),
    ("rewrite", _R, "correct", None),
    ("rewrite", _rw("rules.get(symbol)"), "correct", None),
    ("rewrite", _rw("rules.get(symbol, symbol)"), "correct", None),
    ("rewrite", _rw("str(rules[symbol])"), "correct", None),
    ("rewrite", _R_SAME, "wrong", "same"),
    ("rewrite", _R_WHOLE, "wrong", "whole"),
    ("rewrite", _R_NESTED, "wrong", "nested"),
    ("rewrite", _rw("rules[expression[0]]"), "wrong", None),
    ("rewrite", _R.replace("        if symbol in rules:\n", "        if symbol in rules and len(new) < 3:\n"), "almost", None),
    ("rewrite", _rw("rules[symbols]"), "error", None),
    ("rewrite", _R.replace("def rewrite(expression, rules):", "def rewrite(expression):"), "error", "arguments"),
    ("rewrite", _R.replace("    return new\n", "    if new == 0:\n        return new\n"), "wrong", "unreached"),
    ("rewrite", _R.replace("    return new\n", "    result = new\n"), "wrong", "no-return"),
    ("rewrite", _R.replace("    return new\n", "    print(new)\n"), "wrong", "prints"),
    ("rewrite", _R.replace("    return new\n", "    extra = ...\n    return new\n"), "wrong", "dots-left"),
    ("rewrite", "x = 1\n", "wrong", "no-function"),
    ("thoughts", _H_START, "empty", None),
    ("thoughts", "", "empty", None),
    ("thoughts", _H, "correct", None),
    ("thoughts", _th('a + " " + r + " " + b'), "correct", None),
    ("thoughts", _th('f"{a} {r} {b}".strip()'), "correct", None),
    ("thoughts", _th('" ".join([a, r, b])'), "correct", None),
    ("thoughts", _H_LETTER, "wrong", "letter"),
    ("thoughts", _H_ORDER, "wrong", "order"),
    ("thoughts", _H_GLUED, "wrong", "glued"),
    ("thoughts", _th('f"{a} {r} {a}"'), "wrong", None),
    ("thoughts", _H.replace("                if a != b:\n", "                if a != b and len(made) < 6:\n"), "almost", None),
    ("thoughts", _th('a + " " + r + " " + c'), "error", None),
    ("thoughts", _H.replace("def thoughts(names, relations):", "def thoughts(names):"), "error", "arguments"),
    ("thoughts", _H.replace("    return made\n", "    if made == 0:\n        return made\n"), "wrong", "unreached"),
    ("thoughts", _H.replace("    return made\n", "    result = made\n"), "wrong", "no-return"),
    ("thoughts", _H.replace("    return made\n", "    print(made)\n"), "wrong", "prints"),
    ("thoughts", _H.replace("    return made\n", "    extra = ...\n    return made\n"), "wrong", "dots-left"),
    ("thoughts", "x = 1\n", "wrong", "no-function"),
]
