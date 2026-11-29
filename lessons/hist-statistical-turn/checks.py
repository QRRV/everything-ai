# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-statistical-turn: from the late 1980s on, AI turns from rules written by hand to
probabilities counted from data, in speech recognition at IBM, in translation from the Canadian Hansards, and in spam
filters that count words. The same small task done both ways: choosing between `then` and `than` from the word before
the gap, once with a rule written by hand, once by counting pairs in example sentences; and a choice about what the
quote "simple models and a lot of data" means.

The rule: `than` after `more`, after `less` and after every word that ends in `er`, `then` after every other word. The
counter: `than` when `than` came after the word more often than `then` in the examples, `then` otherwise, even for a
word it never saw. On 16 new sentences the rule makes 5 mistakes however many examples there are; the counter makes 7,
6, 4, 2 and 1 with 1, 2, 4, 8 and 16 example sentences per word."""
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-statistical-turn"
LANGS = ("en", "nl")
WORDS = ("then", "than")


# ======== the sentences ==================================================================================================
# Made by the course. Each holds one `then` or `than`, used the way it should be; the counter gets them in this order.

THAN = ["the tower is taller than the trees", "this box is more than enough", "the sun is bigger than the moon",
        "today is worse than yesterday", "it costs less than a euro", "we would walk rather than wait",
        "the train came later than planned", "a car is faster than a bike", "the bridge is older than the town",
        "we need more than one plan", "the river is wider than the road", "this soup is better than last week",
        "the hill was higher than we thought", "it took longer than an hour", "the tea is hotter than the milk",
        "the book is thicker than the map"]
THEN = ["we ate and then we slept", "it has rained ever since then", "see you later then",
        "let us go together then", "the game was over then", "just then the door opened",
        "we were small back then", "only then did the light go on", "first we read and then we write",
        "it was dark by then", "fine then we will wait", "and then the music stopped",
        "we will talk later then", "until then keep the door shut", "since then the road has been quiet",
        "the town was quiet back then"]
# 16 new sentences to measure with, 8 of each word; none of them is among the examples.
TEST = ["the wall is taller than the door", "it weighs more than a kilo", "the lake is bigger than the pond",
        "this road is worse than the old one", "it took less than a minute", "we chose to stay rather than leave",
        "the bus left later than usual", "the house is older than the tree",
        "we cooked and then we ate", "nothing has changed since then", "talk to you later then",
        "we will walk together then", "the storm was over then", "just then the phone rang",
        "we were very young then", "we can meet later then"]
SIZES = [1, 2, 4, 8, 16]   # example sentences per word that the counter of exercise 2's picture gets


def gap(sentence: str) -> tuple:
    """(the word before the gap, the word in it) of a sentence with one `then` or `than`."""
    words = sentence.split()
    for i in range(1, len(words)):
        if words[i] in WORDS:
            return (words[i - 1], words[i])
    raise ValueError(sentence)


class Counts(dict):
    """A dict of counted pairs that shows itself the way the lesson writes it, with double quotes."""

    def __repr__(self):
        return "{" + ", ".join(f'("{a}", "{b}"): {n}' for (a, b), n in self.items()) + "}"


def count_pairs(sentences: list) -> Counts:
    counts = Counts()
    for sentence in sentences:
        pair = gap(sentence)
        counts[pair] = counts.get(pair, 0) + 1
    return counts


def rule(before: str) -> str:
    if before == "more" or before == "less" or before[-2:] == "er":
        return "than"
    return "then"


def guess(before: str, counts: dict) -> str:
    if counts.get((before, "than"), 0) > counts.get((before, "then"), 0):
        return "than"
    return "then"


def examples(k: int) -> list:
    """The first k example sentences of each word."""
    return THAN[:k] + THEN[:k]


def missed(choose) -> list:
    """The gaps of the 16 new sentences that choose(before) gets wrong."""
    return [g for g in map(gap, TEST) if choose(g[0]) != g[1]]


def curve(guess_) -> list:
    """The mistakes on the 16 new sentences of guess_(before, counts), for each size in SIZES."""
    out = []
    for k in SIZES:
        counts = count_pairs(examples(k))
        out.append(len(missed(lambda before, c=counts: guess_(before, c))))
    return out


def numbers() -> dict:
    """The numbers the lesson names."""
    full = count_pairs(examples(16))
    return {"examples": len(THAN) + len(THEN), "test": len(TEST), "rule": len(missed(rule)), "curve": curve(guess),
            "later_then": full[("later", "then")], "later_than": full[("later", "than")]}


# ======== pictures ======================================================================================================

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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _listed(items: list, lang: str) -> str:
    """`a`, `b` and `c` in the lesson's language."""
    words = [f"`{x}`" for x in items]
    if len(words) < 2:
        return "".join(words)
    return ", ".join(words[:-1]) + (" and " if lang == "en" else " en ") + words[-1]


IDEA_TEXT = {
    "en": {"title": "Two ways to choose between then and than",
           "rules": "rules, written by hand", "counts": "counts, from examples", "else": "any other word",
           "ending": "…er", "rules_note": "a new case needs a new rule", "counts_note": "more text, better counts",
           "alt": "Left, four rules written by hand: than after more, after less and after a word ending in er, then "
                  "after any other word. Right, pairs counted in the 32 example sentences of the lesson, each with "
                  "an orange bar as long as its count: and then 3, more than 2, later then 2, later than 1, worse "
                  "than 1."},
    "nl": {"title": "Twee manieren om te kiezen",
           "rules": "regels, met de hand", "counts": "tellingen, uit voorbeelden", "else": "elk ander woord",
           "ending": "…er", "rules_note": "nieuw geval, nieuwe regel",
           "counts_note": "meer tekst, betere tellingen",
           "alt": "Links vier regels, met de hand geschreven: welk woord na welk woord komt. Rechts vijf paren uit "
                  "de 32 voorbeeldzinnen van de les, elk paar met een oranje balk zo lang als de telling, van 3 tot "
                  "1."},
}
SHOWN_PAIRS = [("and", "then"), ("more", "than"), ("later", "then"), ("later", "than"), ("worse", "than")]


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    counts = count_pairs(examples(16))
    parts = [_t(0, 14, w["title"], 13, 600)]
    parts.append(_t(0, 38, w["rules"], 11, 600, "var(--ea-ink-2)"))
    parts.append(_t(178, 38, w["counts"], 11, 600, "var(--ea-ink-2)"))
    parts.append(_line(168, 28, 168, 160, "var(--ea-line)"))
    rules = [("more", "than"), ("less", "than"), (w["ending"], "than"), (w["else"], "then")]
    for k, (left, right) in enumerate(rules):
        y = 60 + k * 22
        parts.append(_t(0, y, left, 11.5, 400, "var(--ea-ink)", font=_CODE))
        parts.append(_t(112, y, "→", 11.5, 400, "var(--ea-ink-3)"))
        parts.append(_t(128, y, right, 11.5, 600, "var(--ea-ink)", font=_CODE))
    unit = 18
    for k, (a, b) in enumerate(SHOWN_PAIRS):
        y = 60 + k * 19
        n = counts[(a, b)]
        parts.append(_t(178, y, f"{a} {b}", 11, 400, "var(--ea-ink)", font=_CODE))
        parts.append(f'<rect x="258" y="{y - 9:.1f}" width="{n * unit:.1f}" height="10" rx="1.5" '
                     f'style="fill:var(--ea-param)"/>')
        parts.append(_t(262 + n * unit, y, str(n), 10.5, 600, "var(--ea-ink-2)"))
    parts.append(_t(0, 160, w["rules_note"], 10.5, 400, "var(--ea-ink-2)"))
    parts.append(_t(178, 160, w["counts_note"], 10.5, 400, "var(--ea-ink-2)"))
    return _svg(168, w["alt"], parts)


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


def _picks(fn, gaps: list, counts: dict | None = None) -> list | None:
    """What fn picks for the word before each gap, or None when it stops or gives anything but `then` or `than`."""
    def make_():
        out = []
        for before, _ in gaps:
            got = fn(before) if counts is None else fn(before, Counts(counts))
            if not isinstance(got, str) or got not in WORDS:
                return None
            out.append(got)
        return out
    got = _call(make_)
    return None if got is _STOPPED else got


YOURS_TEXT = {
    "en": {
        "rule": {"title": "Your rule on 16 new sentences",
                 "intro": "Each row is the word before the gap, and the word your `rule` picks for it. On the left, the sentence had `than`; on the right, `then`. A wrong pick is purple, with a cross.",
                 "than": "in the sentence: than", "then": "in the sentence: then",
                 "none": "Your `rule` does not give back `\"then\"` or `\"than\"` for every word yet: the picture appears when it does.",
                 "right": "Your rule gets {right} of the {n} right. It misses `worse`, which takes `than` without ending in `er`, and {wrong_er}, which end in `er` and take `then`. Each of those needs one more rule, and the next sentence brings the next exception.",
                 "off": "Your rule gets {right} of the {n} right; the course's rule gets {course}.",
                 "alt": "Two columns of eight rows. Left, the sentences with than; right, the sentences with then. Each row shows the word before the gap and the word the rule picks; the wrong picks are marked."},
        "guess": {"title": "Your counter against the rule",
                  "intro": "The counter counts the pairs in the first 1, 2, 4, 8 and 16 example sentences of each word, and fills the gaps of the same 16 new sentences with your `guess`. The dots are its mistakes; the dashed line is the rule of Exercise 1, which stays the same however many examples there are.",
                  "mistakes": "mistakes", "per_word": "example sentences per word", "rule": "rule",
                  "none": "Your `guess` does not give back `\"then\"` or `\"than\"` for every gap yet: the picture appears when it does.",
                  "right": "With 1 or 2 sentences per word, the rule does better: the counter has never seen most of the words, and picks `then`. With 4 per word, the counter passes the rule, and with 16 it misses only `later than`: in the examples, `later` came twice before `then` and once before `than`.",
                  "off": "Your counter does not pick what the course's counter picks: it makes {mine} mistakes, and the course's counter makes {course}.",
                  "alt": "A chart of the mistakes on 16 new sentences. A dashed line shows the rule, the same for every number of examples. Dots show the counter, with its mistakes for 1, 2, 4, 8 and 16 example sentences per word."},
    },
    "nl": {
        "rule": {"title": "Je regel op 16 nieuwe zinnen",
                 "intro": "Elke rij is het woord voor het gat, en het woord dat je `rule` daar kiest. Links had de zin `than`, rechts `then`. Een verkeerde keuze is paars, met een kruisje.",
                 "than": "in de zin:", "then": "in de zin:",
                 "none": "Je `rule` geeft nog niet voor elk woord `\"then\"` of `\"than\"` terug: de afbeelding verschijnt zodra dat zo is.",
                 "right": "Je regel heeft er {right} van de {n} goed. De regel mist `worse`, dat `than` krijgt zonder op `er` te eindigen. De regel mist ook {wrong_er}: woorden op `er` met `then` erna. Elk geval vraagt nog een regel, en de volgende zin brengt de volgende uitzondering.",
                 "off": "Je regel heeft er {right} van de {n} goed; de regel van de course {course}.",
                 "alt": "Twee kolommen van acht rijen, één kolom per woord dat in de zinnen hoort. Elke rij toont het woord voor het gat en het woord dat de regel kiest; de verkeerde keuzes zijn gemarkeerd."},
        "guess": {"title": "Je teller tegen de regel",
                  "intro": "De teller telt de paren in de eerste 1, 2, 4, 8 en 16 voorbeeldzinnen van elk woord, en vult met je `guess` de gaten van dezelfde 16 nieuwe zinnen. De stippen zijn de fouten van de teller; de gestippelde lijn is de regel van oefening 1, en de regel blijft gelijk, hoeveel voorbeelden er ook zijn.",
                  "mistakes": "fouten", "per_word": "voorbeeldzinnen per woord", "rule": "regel",
                  "none": "Je `guess` geeft nog niet voor elk gat `\"then\"` of `\"than\"` terug: de afbeelding verschijnt zodra dat zo is.",
                  "right": "Met 1 of 2 zinnen per woord doet de regel het beter: de teller heeft de meeste woorden nooit gezien, en kiest `then`. Met 4 per woord gaat de teller de regel voorbij, en met 16 mist de teller alleen `later than`: in de voorbeelden kwam `later` twee keer voor `then` en één keer voor `than`.",
                  "off": "Je teller kiest niet wat de teller van de course kiest: je teller maakt {mine} fouten, en de teller van de course {course}.",
                  "alt": "Een grafiek van de fouten op 16 nieuwe zinnen. Een gestippelde lijn toont de regel, gelijk bij elk aantal voorbeelden. Stippen tonen de teller, met de fouten bij 1, 2, 4, 8 en 16 voorbeeldzinnen per woord."},
    },
}


def _joined(values: list, lang: str) -> str:
    """7, 6, 4, 2 and 1 in the lesson's language."""
    words = [str(v) for v in values]
    return ", ".join(words[:-1]) + (" and " if lang == "en" else " en ") + words[-1]


def rule_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["rule"]
    fn = _fn(seen)
    gaps = [gap(s) for s in TEST]
    mine = _picks(fn, gaps) if fn is not None else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts = []
    for col, word in enumerate(WORDS[::-1]):   # than on the left, then on the right
        x0 = col * 170
        head = w[word] if lang == "en" else f"{w[word]} {word}"
        parts.append(_t(x0, 14, head, 11, 600, "var(--ea-ink-2)"))
        rows = [(k, g) for k, g in enumerate(gaps) if g[1] == word]
        for r, (k, (before, right)) in enumerate(rows):
            y = 36 + r * 19
            wrong = mine[k] != right
            parts.append(_t(x0 + 72, y, before, 11.5, 400, "var(--ea-ink-2)", "end", _CODE))
            parts.append(_t(x0 + 80, y, mine[k], 11.5, 600, "var(--ea-loss-text)" if wrong else "var(--ea-ink)",
                            font=_CODE))
            parts.append(_t(x0 + 124, y, "✗" if wrong else "✓", 11.5, 600,
                            "var(--ea-loss)" if wrong else "var(--ea-ink-3)"))
    svg = _svg(36 + 7 * 19 + 8, w["alt"], parts)
    right_n = sum(mine[k] == g[1] for k, g in enumerate(gaps))
    if mine == [rule(g[0]) for g in gaps]:
        wrong_er = list(dict.fromkeys(g[0] for g in gaps if g[1] == "then" and rule(g[0]) == "than"))
        said = _note(w["right"].format(right=right_n, n=len(gaps), wrong_er=_listed(wrong_er, lang)))
    else:
        said = _note(w["off"].format(right=right_n, n=len(gaps), course=len(gaps) - len(missed(rule))), _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def guess_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["guess"]
    fn = _fn(seen)
    gaps = [gap(s) for s in TEST]
    mine, same = [], True
    for k in SIZES:
        counts = count_pairs(examples(k))
        picks = _picks(fn, gaps, counts) if fn is not None else None
        if picks is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        mine.append(sum(p != g[1] for p, g in zip(picks, gaps)))
        same = same and picks == [guess(before, counts) for before, _ in gaps]
    rule_n = len(missed(rule))
    top = max(8, max(mine))
    x0, x1, y0, y1 = 36, 318, 30, 150   # the plot area: mistakes 0 at y1, `top` at y0
    xs = [x0 + 10 + k * (x1 - x0 - 20) / (len(SIZES) - 1) for k in range(len(SIZES))]

    def y_of(v: float) -> float:
        return y1 - v * (y1 - y0) / top

    parts = [_t(0, 14, w["mistakes"], 11, 600, "var(--ea-ink-2)")]
    for v in range(0, top + 1, 2 if top <= 10 else 4):
        parts.append(_line(x0, y_of(v), x1, y_of(v), "var(--ea-line)", 0.6))
        parts.append(_t(x0 - 6, y_of(v) + 4, str(v), 10.5, 400, "var(--ea-ink-2)", "end"))
    for x, k in zip(xs, SIZES):
        parts.append(_t(x, y1 + 16, str(k), 10.5, 400, "var(--ea-ink-2)", "middle"))
    parts.append(_t((x0 + x1) / 2, y1 + 32, w["per_word"], 10.5, 400, "var(--ea-ink-2)", "middle"))
    parts.append(_line(x0, y_of(rule_n), x1, y_of(rule_n), "var(--ea-loss)", 1.4, "5 4"))
    parts.append(_t(x1, y_of(rule_n) - 6, f'{w["rule"]}: {rule_n}', 10.5, 600, "var(--ea-loss-text)", "end"))
    path = " ".join(f"{'M' if k == 0 else 'L'}{x:.1f},{y_of(v):.1f}" for k, (x, v) in enumerate(zip(xs, mine)))
    parts.append(f'<path d="{path}" style="fill:none;stroke:var(--ea-loss);stroke-width:1.6"/>')
    for x, v in zip(xs, mine):
        parts.append(f'<circle cx="{x:.1f}" cy="{y_of(v):.1f}" r="3.6" style="fill:var(--ea-loss)"/>')
        parts.append(_t(x + 7, y_of(v) - 6, str(v), 10.5, 600, "var(--ea-loss-text)"))
    svg = _svg(y1 + 40, w["alt"], parts)
    course = curve(guess)
    if same:
        said = _note(w["right"])
    else:
        said = _note(w["off"].format(mine=_joined(mine, lang), course=_joined(course, lang)), _LOSS_UI)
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

# exercise 1: rule
_R_HEAD = ("def rule(before):\n"
           "    if before == \"more\":\n"
           "        return \"than\"\n"
           "    if before == \"less\":\n"
           "        return \"than\"\n")
_R_END = ("        return \"than\"\n"
          "    return \"then\"\n")


def _r(fill: str) -> str:
    return _R_HEAD + f"    if {fill} == \"er\":\n" + _R_END


_R_START = _r("...")
_R = _r("before[-2:]")
_R_FIRST = _r("before[:2]")
_R_LAST = _r("before[-1:]")
_R_FROM = _r("before[2:]")

# exercise 2: guess
_G_HEAD = ("def guess(before, counts):\n"
           "    then_count = 0\n"
           "    if (before, \"then\") in counts:\n"
           "        then_count = counts[(before, \"then\")]\n"
           "    than_count = 0\n"
           "    if (before, \"than\") in counts:\n"
           "        than_count = counts[(before, \"than\")]\n")
_G_END = ("        return \"than\"\n"
          "    return \"then\"\n")


def _g(fill: str) -> str:
    return _G_HEAD + f"    if {fill}:\n" + _G_END


_G_START = _g("...")
_G = _g("than_count > then_count")
_G_FLIP = _g("then_count > than_count")
_G_TIE = _g("than_count >= then_count")
_G_SEEN = _g("than_count > 0")

SMALL = Counts({("taller", "than"): 2, ("and", "then"): 3, ("later", "then"): 2, ("later", "than"): 1})
OTHER = Counts({("later", "than"): 3, ("later", "then"): 1, ("more", "than"): 4, ("since", "then"): 2})

EXERCISES = {
    "rule": FunctionBox(
        name="rule",
        function="rule",
        start=_R_START,
        solution=_R,
        visible=[("taller",), ("and",)],
        hidden=[("more",), ("less",), ("bigger",), ("over",), ("era",), ("since",), ("worse",), ("rather",),
                ("later",), ("er",), ("go",)],
        first=[_DOTS],
        picture=rule_picture,
        mistakes=[
            Mistake("first-two", wrong=_R_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: you take the first two letters of `before`, so a word that starts with `er` gets `\"than\"`. Which side of the colon says where a slice starts?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt de eerste twee letters van `before`, dus krijgt een woord dat met `er` begint `\"than\"`. Welke kant van de dubbele punt zegt waar een slice begint?"),
            Mistake("last-one", wrong=_R_LAST,
                    en="`{call}` gives {got}, and it should give {want}: you take only the last letter of `before`, and one letter is never `\"er\"`. How many letters should the slice give?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt alleen de laatste letter van `before`, en één letter is nooit `\"er\"`. Hoeveel letters moet de slice geven?"),
            Mistake("from-two", wrong=_R_FROM,
                    en="`{call}` gives {got}, and it should give {want}: your slice starts at index 2 and goes on to the end, so it gives everything after the first two letters. How does a slice count from the end instead?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je slice begint bij index 2 en gaat door tot het eind, dus geeft de slice alles na de eerste twee letters. Hoe telt een slice vanaf het eind?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the last two letters of `before`, so that a word that ends in `er` gets `\"than\"`.",
                      "nl": "Vervang de `...` door de laatste twee letters van `before`, zodat een woord dat op `er` eindigt `\"than\"` krijgt."},
            "arguments": {"en": "The check calls `{call}`, with one word, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(before)`?",
                          "nl": "De check roept `{call}` aan, met één woord, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(before)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your third `if` compare the last two letters of `before` with `\"er\"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je derde `if` de laatste twee letters van `before` met `\"er\"`?"},
            "almost": {"en": "Right for the words of the lesson. But `{call}` gives {got}, and it should give {want}. Does your rule still give `\"than\"` after `more` and after `less`, and look only at the end of every other word?",
                       "nl": "Goed voor de woorden van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Geeft je regel nog `\"than\"` na `more` en na `less`, en kijkt de regel bij elk ander woord alleen naar het eind?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return \"then\"`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return \"then\"`?"},
            "correct": {"en": "Right in all {n} cases. Three lines of rules, and they cover `taller`, `bigger` and many more. In the picture: which words does your rule get wrong, and what would each of them need?",
                        "nl": "Goed in alle {n} gevallen. Drie regels, en samen dekken de regels `taller`, `bigger` en nog veel meer woorden. In de afbeelding: welke woorden heeft je regel fout, en wat zou elk van deze woorden nodig hebben?"},
        },
    ),
    "guess": FunctionBox(
        name="guess",
        function="guess",
        start=_G_START,
        solution=_G,
        visible=[("taller", SMALL), ("and", SMALL), ("later", SMALL), ("purple", SMALL)],
        hidden=[("later", OTHER), ("more", OTHER), ("since", OTHER), ("taller", OTHER),
                ("and", Counts())],
        first=[_DOTS],
        picture=guess_picture,
        mistakes=[
            Mistake("flipped", wrong=_G_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your test is true when `then` came more often, and then the function gives back `\"than\"`. Which count should be the bigger one for `\"than\"`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test is waar als `then` vaker kwam, en dan geeft de functie `\"than\"` terug. Welke telling moet de grootste zijn voor `\"than\"`?"),
            Mistake("tie", wrong=_G_TIE,
                    en="`{call}` gives {got}, and it should give {want}: when the two counts are equal, as for a word the counter never saw, your test is true and gives `\"than\"`. Which comparison is false when the two counts are equal?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: als de twee tellingen gelijk zijn, zoals bij een woord dat de teller nooit zag, is je test waar en geeft de functie `\"than\"`. Welke vergelijking is onwaar als de twee tellingen gelijk zijn?"),
            Mistake("seen", wrong=_G_SEEN,
                    en="`{call}` gives {got}, and it should give {want}: your test is true as soon as `than` came after the word once, even when `then` came more often. What should `than_count` be compared with?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test is waar zodra `than` één keer na het woord kwam, ook als `then` vaker kwam. Waarmee moet je `than_count` vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is true when `than_count` is bigger than `then_count`.",
                      "nl": "Vervang de `...` door een test die waar is als `than_count` groter is dan `then_count`."},
            "arguments": {"en": "The check calls `{call}`, with a word and the counts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(before, counts)`?",
                          "nl": "De check roept `{call}` aan, met een woord en de tellingen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(before, counts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your test true only when `than` came after `before` more often than `then`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je test alleen waar als `than` vaker na `before` kwam dan `then`?"},
            "almost": {"en": "Right for the counts of the lesson. But `{call}` gives {got}, and it should give {want}. Does your test use only `than_count` and `then_count`, and work for every word?",
                       "nl": "Goed voor de tellingen van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je test alleen `than_count` en `then_count`, en werkt de test voor elk woord?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return \"then\"`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return \"then\"`?"},
            "correct": {"en": "Right in all {n} cases. No rule about `er` anywhere: the counter picks whatever came more often in the examples. In the picture: from how many examples per word on does it beat the rule?",
                        "nl": "Goed in alle {n} gevallen. Nergens een regel over `er`: de teller kiest wat in de voorbeelden het vaakst kwam. In de afbeelding: vanaf hoeveel voorbeelden per woord wint de teller van de regel?"},
        },
    ),
}

# The lesson is done when these are correct. "data" is the choice question at the end.
REQUIRED = ["rule", "guess", "data"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("rule", _R_START, "empty", None),
    ("rule", "", "empty", None),
    ("rule", _R, "correct", None),
    ("rule", _r("before[len(before) - 2:]"), "correct", None),
    ("rule", _R_FIRST, "wrong", "first-two"),
    ("rule", _R_LAST, "wrong", "last-one"),
    ("rule", _R_FROM, "wrong", "from-two"),
    ("rule", _r("before"), "wrong", None),
    ("rule", _R.replace('if before == "less":', 'if before == "lesss":'), "almost", None),
    ("rule", _r("befor[-2:]"), "error", None),
    ("rule", _R.replace("def rule(before):", "def rule(before, counts):"), "error", "arguments"),
    ("rule", _R.replace('    return "then"\n', ""), "wrong", "unreached"),
    ("rule", _R.replace("return ", "word = "), "wrong", "no-return"),
    ("rule", _R.replace('    return "then"\n', '    print("then")\n'), "wrong", "prints"),
    ("rule", _R.replace('    return "then"\n', '    extra = ...\n    return "then"\n'), "wrong", "dots-left"),
    ("rule", "x = 1\n", "wrong", "no-function"),
    ("guess", _G_START, "empty", None),
    ("guess", "", "empty", None),
    ("guess", _G, "correct", None),
    ("guess", _g("then_count < than_count"), "correct", None),
    ("guess", _G_FLIP, "wrong", "flipped"),
    ("guess", _G_TIE, "wrong", "tie"),
    ("guess", _G_SEEN, "wrong", "seen"),
    ("guess", _g("than_count == then_count"), "wrong", None),
    ("guess", _g('than_count > then_count and before != "more"'), "almost", None),
    ("guess", _g("than_count > then_cont"), "error", None),
    ("guess", _G.replace("def guess(before, counts):", "def guess(before):"), "error", "arguments"),
    ("guess", _G.replace('    return "then"\n', ""), "wrong", "unreached"),
    ("guess", _G.replace("return ", "word = "), "wrong", "no-return"),
    ("guess", _G.replace('    return "then"\n', '    print("then")\n'), "wrong", "prints"),
    ("guess", _G.replace('    return "then"\n', '    extra = ...\n    return "then"\n'), "wrong", "dots-left"),
    ("guess", "x = 1\n", "wrong", "no-function"),
]
