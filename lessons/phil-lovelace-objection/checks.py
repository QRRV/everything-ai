# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-lovelace-objection: can a machine make something new? Ada Lovelace wrote in 1843 that
the Analytical Engine "has no pretensions whatever to originate anything"; Turing answered in 1950 that "Machines
take me by surprise with great frequency." The course's bigram model of lm-sampling writes 80 characters with seed
1843. Every pair of characters it writes comes from the plays, yet most longer pieces, and 8 of its 15 words, appear
nowhere in them. The learner writes new_share, the share of the pieces of n characters of a text that a training text does not contain,
and new_words, the words of a text that are not in a set of known words. The pictures show the learner's share for
pieces of 1 to 10 characters, and the model's words with the ones the learner's function calls new. And a choice:
is new enough to call it creative?

Sources, read on 30 November 2026: L. F. Menabrea, "Sketch of the Analytical Engine" (on the engine of Charles
Babbage), translated with notes by A. A. L. (Ada Lovelace), Scientific Memoirs 3, 666-731 (1843), at
psychclassics.yorku.ca/Lovelace/lovelace.htm: Note G, "The Analytical Engine has no pretensions whatever to
originate anything. It can do whatever we know how to order it to perform. It can follow analysis; but it has no
power of anticipating any analytical relations or truths. Its province is to assist us in making available what we
are already acquainted with." Note A: "the engine might compose elaborate and scientific pieces of music of any
degree of complexity or extent." A. M. Turing, "Computing Machinery and Intelligence", Mind 59 (236), 433-460 (1950),
section (6) on pp. 450-451, checked on two copies: "A variant of Lady Lovelace's objection states that a machine can
'never do anything really new'. This may be parried for a moment with the saw, 'There is nothing new under the
sun'."; "A better variant of the objection says that a machine can never 'take us by surprise'."; "Machines take me
by surprise with great frequency. This is largely because I do not do sufficient calculation to decide what to
expect them to do"; "the assumption that as soon as a fact is presented to a mind all consequences of that fact
spring into the mind simultaneously with it"; footnote: "Compare Lady Lovelace's statement (p.450), which does not
contain the word 'only'." Margaret Boden, "Can computer models help us to understand human creativity?", On the
Human, National Humanities Center (May 2010): creativity is "the ability to come up with ideas or artefacts that are
new, surprising, and valuable"; "P-creativity is coming up with a surprising, valuable idea that's new to the person
who comes up with it"; H-creative: "(so far as we know) no-one else has had it before"; the first way "involves
making unfamiliar combinations of familiar ideas". The text of the plays is data/tiny-shakespeare.txt (see
data/README.md). Every value a learner's code gives back is shown through html.escape."""
import ast
import functools
import html
import re

from everything_ai import check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-lovelace-objection"
LANGS = ("en", "nl")

# ======== the numbers =====================================================================================================

DATA = "data/tiny-shakespeare.txt"   # about 1.1 MB of plays by Shakespeare: see data/README.md
SEED = 1843                          # the year of Lovelace's notes
# What the course's bigram model of lm-sampling writes from "T", 80 characters with seed 1843 (the test checks it).
SAMPLE = "The somel fat.\nPE:\nHI pon\nYorckeit t phase leild HAs hororshthurstr d orisonor S"
LENGTHS = list(range(1, 11))         # the lengths of the pieces in the picture


@functools.cache
def plays() -> str:
    return (paths.ROOT / DATA).read_text(encoding="utf-8")


def words(text_: str) -> list:
    """The words of a text: its runs of letters, in lower case."""
    return re.findall(r"[a-z]+", text_.lower())


@functools.cache
def known() -> frozenset:
    """Every word of the plays."""
    return frozenset(words(plays()))


def new_share(text, training, n):
    new = 0
    total = 0
    for i in range(len(text) - n + 1):
        piece = text[i:i + n]
        total = total + 1
        if piece not in training:
            new = new + 1
    return new / total


def new_words(words_, known_):
    new = []
    for word in words_:
        if word not in known_:
            new.append(word)
    return new


@functools.cache
def _counts() -> tuple:
    """For each length in LENGTHS: (length, new pieces, all pieces) of SAMPLE against the plays."""
    out = []
    for n in LENGTHS:
        pieces = [SAMPLE[i:i + n] for i in range(len(SAMPLE) - n + 1)]
        out.append((n, sum(p not in plays() for p in pieces), len(pieces)))
    return tuple(out)


def numbers() -> dict:
    sample_words = words(SAMPLE)
    return {"counts": [list(c) for c in _counts()], "words": sample_words,
            "new": new_words(sample_words, known()), "known": len(known()),
            "example": ["York" in plays(), "Yorck" in plays(), "Yorckeit" in plays()],
            "pairs": [SAMPLE[i:i + 2] in plays() for i in range(len(SAMPLE) - 1)]}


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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none") -> str:
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="2" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2"/>')


IDEA_TEXT = {
    "en": {
        "word": "the whole word: in none of the plays", "pairs": "each pair of characters: in the plays",
        "found": "found",
        "alt": "The word Yorckeit, which the course's bigram model wrote with seed 1843, letter by letter. Above it, a bracket over the whole word: it is in none of the plays. Below it, its seven pairs of characters, Yo, or, rc, ck, ke, ei and it, each marked as found in the plays.",
    },
    "nl": {
        "word": "het hele woord: in geen van de toneelstukken", "pairs": "elk paar tekens: in de toneelstukken",
        "found": "gevonden",
        "alt": "Het woord Yorckeit, dat het bigram-model van de course met seed 1843 schreef, letter voor letter. Erboven een haak over het hele woord: het woord staat in geen van de toneelstukken. Eronder de zeven paren tekens, Yo, or, rc, ck, ke, ei en it, elk gemarkeerd als gevonden in de toneelstukken.",
    },
}

IDEA_WORD = "Yorckeit"
_CELL = 30.0                       # the width of a letter in the idea picture
_WX0 = (330 - _CELL * len(IDEA_WORD)) / 2


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    right = _WX0 + _CELL * len(IDEA_WORD)
    parts = [_t(165, 13, w["word"], 10.5, 600, "var(--ea-ink)", "middle"),
             _line(_WX0, 26, _WX0, 20, "var(--ea-ink-2)", 1.2), _line(_WX0, 20, right, 20, "var(--ea-ink-2)", 1.2),
             _line(right, 20, right, 26, "var(--ea-ink-2)", 1.2)]
    for k, ch in enumerate(IDEA_WORD):
        x = _WX0 + k * _CELL
        parts += [_rect(x + 1, 30, _CELL - 2, 30, "var(--ea-inset)", "var(--ea-ink-3)"),
                  _t(x + _CELL / 2, 51, ch, 17, 600, "var(--ea-ink)", "middle", _MONO)]
    for k in range(len(IDEA_WORD) - 1):
        x0, y = _WX0 + k * _CELL + 6, 70 + (k % 2) * 30
        pair = IDEA_WORD[k:k + 2]
        parts += [_line(x0, y, x0 + 2 * _CELL - 12, y, "var(--ea-data)", 3),
                  _t(x0 + _CELL - 6, y + 14, pair, 11, 400, "var(--ea-ink)", "middle", _MONO),
                  _t(x0 + _CELL - 6, y + 25, w["found"], 8.5, 400, "var(--ea-ink-2)", "middle")]
    parts.append(_t(165, 142, w["pairs"], 10.5, 600, "var(--ea-ink)", "middle"))
    return _svg(150, w["alt"], parts)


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


def _share(x):
    """The learner's share as a float from 0 to 1; None when it is not one."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return None
    x = float(x)
    return x if 0 <= x <= 1 else None


def _words_list(x):
    """The learner's words as a list of strings; None when it is not one."""
    if type(x) is not list or not all(isinstance(v, str) for v in x):
        return None
    return x


YOURS_TEXT = {
    "en": {
        "new_share": {
            "title": "Your share of new pieces",
            "intro": "What your `new_share` gives for the model's 80 characters against the plays, for pieces of 1 to 10 characters.",
            "none": "Your `new_share` does not give back a share from 0 to 1 for every length yet: the picture appears when it does.",
            "right": "Right: of the pieces of 1 and 2 characters, none is new, since the model only writes pairs it counted in the plays. Of the {p} pieces of 8 characters, all {p} are new.",
            "off": "A purple bar differs from the share of the pieces that the plays do not contain. Do you take every piece of `n` characters, one starting at each `i`?",
            "axis": "length of the piece, in characters", "share": "share of new pieces",
            "alt": "Bars for pieces of 1 to 10 characters of the model's text: the share of the pieces that the plays do not contain, as your function gives it. 0% for 1 and 2 characters, then rising quickly to 100% from 8 characters on. A purple bar differs from the course's share.",
        },
        "new_words": {
            "title": "Your new words",
            "intro": "The 15 words of the model's 80 characters. A framed word is one your `new_words` calls new: it is in none of the plays.",
            "none": "Your `new_words` does not give back a list of words yet: the picture appears when it does.",
            "right": "Right: {k} of the {n} words appear nowhere in the plays. One of them, phase, is an English word that the course's text of the plays never uses: new to the plays, not new to the world.",
            "off": "A purple word is framed when it should not be, or the other way round. Do you keep exactly the words that are not in `known`, each time they come by?",
            "summary": "new: {k} of {n} words",
            "alt": "The 15 words of the model's text, in a row that wraps. The words your function calls new are framed; a purple word differs from the course's answer.",
        },
    },
    "nl": {
        "new_share": {
            "title": "Jouw aandeel nieuwe stukjes",
            "intro": "Wat je `new_share` geeft voor de 80 tekens van het model, vergeleken met de toneelstukken, bij stukjes van 1 tot en met 10 tekens.",
            "none": "Je `new_share` geeft nog niet bij elke lengte een aandeel van 0 tot en met 1 terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: van de stukjes van 1 en 2 tekens is er geen nieuw, want het model schrijft alleen paren die het in de toneelstukken telde. Van de {p} stukjes van 8 tekens zijn alle {p} nieuw.",
            "off": "Een paarse balk verschilt van het aandeel van de stukjes dat niet in de toneelstukken staat. Neem je elk stukje van `n` tekens, één vanaf elke `i`?",
            "axis": "lengte van het stukje, in tekens", "share": "aandeel nieuwe stukjes",
            "alt": "Balken voor stukjes van 1 tot en met 10 tekens uit de tekst van het model: het aandeel van de stukjes dat niet in de toneelstukken staat, zoals je functie het geeft. 0% bij 1 en 2 tekens, daarna snel oplopend tot 100% vanaf 8 tekens. Een paarse balk verschilt van het aandeel van de course.",
        },
        "new_words": {
            "title": "Jouw nieuwe woorden",
            "intro": "De 15 woorden van de 80 tekens van het model. Een omkaderd woord noemt je `new_words` nieuw: het woord staat in geen van de toneelstukken.",
            "none": "Je `new_words` geeft nog geen lijst met woorden terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: {k} van de {n} woorden staan nergens in de toneelstukken. Daaronder is phase, een Engels woord dat in de tekst van de toneelstukken van de course nooit voorkomt: nieuw voor de toneelstukken, niet nieuw voor de wereld.",
            "off": "Een paars woord is omkaderd terwijl het dat niet hoort te zijn, of andersom. Bewaar je precies de woorden die niet in `known` staan, elke keer dat zo'n woord langskomt?",
            "summary": "nieuw: {k} van {n} woorden",
            "alt": "De 15 woorden van de tekst van het model, in een rij die doorloopt. Omkaderd zijn de woorden die je functie nieuw noemt; een paars woord verschilt van het antwoord van de course.",
        },
    },
}

_BX0, _BW = 36.0, 29.0             # the first bar of the share picture, and the room for each bar
_BBASE, _BTALL = 132.0, 96.0


def new_share_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["new_share"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(SAMPLE, plays(), n) for n in LENGTHS])
    shares = [] if type(got) is not list else [_share(x) for x in got]
    if len(shares) != len(LENGTHS) or any(s is None for s in shares):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts = [_line(_BX0 - 4, _BBASE, _BX0 + _BW * len(LENGTHS), _BBASE, "var(--ea-axis)", 1)]
    for share, label in ((0, "0%"), (0.5, "50%"), (1, "100%")):
        y = _BBASE - share * _BTALL
        parts += [_line(_BX0 - 4, y, _BX0 + _BW * len(LENGTHS), y, "var(--ea-line)", 1, "" if share == 0 else "2 3"),
                  _t(_BX0 - 7, y + 3.5, label, 9.5, 400, "var(--ea-ink-2)", "end")]
    wrong = 0
    for k, ((n, new, total), mine) in enumerate(zip(_counts(), shares)):
        x = _BX0 + k * _BW
        off = abs(mine - new / total) > 1e-9
        wrong += off
        h = mine * _BTALL
        parts += [_rect(x + 5, _BBASE - h, _BW - 10, h, "var(--ea-loss)" if off else "var(--ea-data)"),
                  _t(x + _BW / 2, _BBASE - h - 4, f"{round(100 * mine)}%", 8.5, 600,
                     "var(--ea-loss-text)" if off else "var(--ea-ink)", "middle"),
                  _t(x + _BW / 2, _BBASE + 13, str(n), 10, 400, "var(--ea-ink-2)", "middle")]
    parts += [_t(_BX0 + _BW * len(LENGTHS) / 2, _BBASE + 28, w["axis"], 10, 400, "var(--ea-ink-2)", "middle"),
              _t(4, 12, w["share"], 9.5, 400, "var(--ea-ink-2)")]
    svg = _svg(_BBASE + 34, w["alt"], parts)
    eight = _counts()[LENGTHS.index(8)][2]
    said = _note(w["right"].format(p=eight)) if not wrong else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


_CHAR_W = 7.2      # the width of one character of the code font at 12px, about
_CHIP_H = 24.0


def _chips(items: list) -> tuple:
    """Lay out words as chips in rows that wrap within 330: [(x, y, width, word)] and the height."""
    out, x, y = [], 4.0, 4.0
    for word in items:
        width = len(word) * _CHAR_W + 12
        if x + width > 326 and x > 4:
            x, y = 4.0, y + _CHIP_H + 6
        out.append((x, y, width, word))
        x += width + 6
    return out, y + _CHIP_H + 4


def new_words_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["new_words"]
    fn = _fn(seen)
    sample_words = words(SAMPLE)
    got = _STOPPED if fn is None else _call(lambda: fn(list(sample_words), known()))
    mine = None if got is _STOPPED else _words_list(got)
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = new_words(sample_words, known())
    chips, height = _chips(sample_words)
    parts = []
    for x, y, width, word in chips:
        framed = word in mine
        off = framed != (word in course)
        stroke = "var(--ea-loss)" if off else "var(--ea-ink)"
        if framed:
            parts.append(_rect(x, y, width, _CHIP_H, "var(--ea-data-wash)", stroke))
        elif off:
            parts.append(_rect(x, y, width, _CHIP_H, "none", stroke))
        ink = "var(--ea-loss-text)" if off else "var(--ea-ink)" if framed else "var(--ea-ink-2)"
        parts.append(_t(x + width / 2, y + 16, word, 12, 600 if framed else 400, ink, "middle", _MONO))
    parts.append(_t(4, height + 12, w["summary"].format(k=len(mine), n=len(sample_words)), 10.5, 600,
                    "var(--ea-ink)"))
    svg = _svg(height + 18, w["alt"], parts)
    if mine == course:
        said = _note(w["right"].format(k=len(course), n=len(sample_words)))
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

# exercise 1: new_share
_N_HEAD = ("def new_share(text, training, n):\n"
           "    new = 0\n"
           "    total = 0\n"
           "    for i in range(len(text) - n + 1):\n")
_N_TAIL = ("        total = total + 1\n"
           "        if piece not in training:\n"
           "            new = new + 1\n"
           "    return new / total\n")


def _n(fill: str) -> str:
    return _N_HEAD + f"        piece = {fill}\n" + _N_TAIL


_N_START = _n("...")
_N = _n("text[i:i + n]")
_N_FIRST = _n("text[0:n]")
_N_FIXED = _n("text[i:n]")
_N_SHORT = _n("text[i:i + n - 1]")

# exercise 2: new_words
class Words(set):
    """A set of words that shows itself sorted, the way code writes it, so a check message reads the same every time."""

    def __repr__(self):
        if not self:
            return "set()"
        return "{" + ", ".join('"' + w + '"' for w in sorted(self)) + "}"


_W_HEAD = ("def new_words(words, known):\n"
           "    new = []\n"
           "    for word in words:\n")
_W_TAIL = ("            new.append(word)\n"
           "    return new\n")


def _w(fill: str) -> str:
    return _W_HEAD + f"        if {fill}:\n" + _W_TAIL


_W_START = _w("...")
_W = _w("word not in known")
_W_OLD = _w("word in known")
_W_ONCE = _w("word not in new")
_W_MIXED = _w("word not in words")

EXERCISES = {
    "new_share": FunctionBox(
        name="new_share",
        function="new_share",
        start=_N_START,
        solution=_N,
        visible=[("chats", "the cat sat", 2), ("chats", "the cat sat", 1)],
        hidden=[("hello", "help", 3), ("abc", "xyz", 1), ("aaaa", "aa", 2), ("hello", "hello", 5),
                ("to be or not to be", "to be", 3), ("Yorckeit", "York, Yorick", 2)],
        first=[_DOTS],
        picture=new_share_picture,
        mistakes=[
            Mistake("first", wrong=_N_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: you take the first piece of the text every time. Should the piece start at `i`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt elke keer het eerste stukje van de tekst. Hoort het stukje niet bij `i` te beginnen?"),
            Mistake("fixed", wrong=_N_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your pieces end at `n` every time, so they get shorter and even empty. Where should a piece that starts at `i` end?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stukjes eindigen elke keer bij `n`, dus worden de stukjes korter en zelfs leeg. Waar hoort een stukje dat bij `i` begint te eindigen?"),
            Mistake("short", wrong=_N_SHORT,
                    en="`{call}` gives {got}, and it should give {want}: your pieces are one character too short. How many characters lie between `i` and `i + n`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stukjes zijn één teken te kort. Hoeveel tekens liggen er tussen `i` en `i + n`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the piece of `n` characters of `text` that starts at `i`.",
                      "nl": "Vervang de `...` door het stukje van `n` tekens van `text` dat bij `i` begint."},
            "arguments": {"en": "The check calls `{call}`, with a text, a training text and a length, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(text, training, n)`?",
                          "nl": "De check roept `{call}` aan, met een tekst, een trainingstekst en een lengte, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(text, training, n)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `piece` the `n` characters of `text` from position `i` on?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `piece` de `n` tekens van `text` vanaf plaats `i`?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your piece work for any text and any length?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je stukje bij elke tekst en elke lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return new / total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return new / total`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: from what length on is every piece of the model's text new?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: vanaf welke lengte is elk stukje van de tekst van het model nieuw?"},
        },
    ),
    "new_words": FunctionBox(
        name="new_words",
        function="new_words",
        start=_W_START,
        solution=_W,
        visible=[(["the", "cat", "zorp", "sat"], Words({"the", "cat", "sat", "on"})), (["blim", "the", "blim"], Words({"the"}))],
        hidden=[([], Words({"a"})), (["a", "b"], Words()), (["To", "to"], Words({"to"})),
                (["york", "yorckeit", "york"], Words({"york"})), (["phase", "the", "pon"], Words({"the", "a"})),
                (["a", "b", "c", "d", "e", "f"], Words({"a", "c", "e"}))],
        first=[_DOTS],
        picture=new_words_picture,
        mistakes=[
            Mistake("old", wrong=_W_OLD,
                    en="`{call}` gives {got}, and it should give {want}: you keep the words that are in `known`. Should a new word be in `known`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bewaart de woorden die in `known` staan. Hoort een nieuw woord in `known` te staan?"),
            Mistake("once", wrong=_W_ONCE,
                    en="`{call}` gives {got}, and it should give {want}: you keep each word once, whether `known` has it or not. Which set tells you whether a word is new?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt elk woord één keer over, of `known` het woord nu bevat of niet. Welke verzameling vertelt of een woord nieuw is?"),
            Mistake("mixed", wrong=_W_MIXED,
                    en="`{call}` gives {got}, and it should give {want}: every word of `words` is in `words`, so you keep none. Which set holds the words of the plays?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk woord van `words` staat in `words`, dus houd je er geen over. Welke verzameling bevat de woorden van de toneelstukken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a new word: `word` is not in `known`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een nieuw woord: `word` staat niet in `known`."},
            "arguments": {"en": "The check calls `{call}`, with a list of words and a set of known words, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(words, known)`?",
                          "nl": "De check roept `{call}` aan, met een lijst woorden en een verzameling bekende woorden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(words, known)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you keep exactly the words that are not in `known`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bewaar je precies de woorden die niet in `known` staan?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for any list of words?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elke lijst woorden?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return new`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return new`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which of the new words would you call creative?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke van de nieuwe woorden zou jij creatief noemen?"},
        },
    ),
}

# The lesson is done when these are correct. "creative" is the choice question at the end.
REQUIRED = ["new_share", "new_words", "creative"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("new_share", _N_START, "empty", None),
    ("new_share", "", "empty", None),
    ("new_share", _N, "correct", None),
    ("new_share", _n("text[i:n + i]"), "correct", None),
    ("new_share", _n("text[i:][:n]"), "correct", None),
    ("new_share", _N_FIRST, "wrong", "first"),
    ("new_share", _N_FIXED, "wrong", "fixed"),
    ("new_share", _N_SHORT, "wrong", "short"),
    ("new_share", _n("text[i:i + 2]"), "wrong", None),
    ("new_share", _n("text[i:i + n] if len(text) < 6 else text"), "almost", None),
    ("new_share", _n("txt[i:i + n]"), "error", None),
    ("new_share", _N.replace("def new_share(text, training, n):", "def new_share(text, n):"), "error", "arguments"),
    ("new_share", _N.replace("    return new / total\n", "    if total < 0:\n        return new / total\n"), "wrong",
     "unreached"),
    ("new_share", _N.replace("    return new / total\n", "    share = new / total\n"), "wrong", "no-return"),
    ("new_share", _N.replace("    return new / total\n", "    print(new / total)\n"), "wrong", "prints"),
    ("new_share", _N.replace("    return new / total\n", "    extra = ...\n    return new / total\n"), "wrong", "dots-left"),
    ("new_share", "x = 1\n", "wrong", "no-function"),
    ("new_words", _W_START, "empty", None),
    ("new_words", "", "empty", None),
    ("new_words", _W, "correct", None),
    ("new_words", _w("not word in known"), "correct", None),
    ("new_words", _w("(word in known) == False"), "correct", None),
    ("new_words", _W_OLD, "wrong", "old"),
    ("new_words", _W_ONCE, "wrong", "once"),
    ("new_words", _W_MIXED, "wrong", "mixed"),
    ("new_words", _w('word != "the"'), "wrong", None),
    ("new_words", _w("word not in known and len(words) < 5"), "almost", None),
    ("new_words", _w("word not in knwon"), "error", None),
    ("new_words", _W.replace("def new_words(words, known):", "def new_words(words):"), "error", "arguments"),
    ("new_words", _W.replace("    return new\n", "    if len(new) < 0:\n        return new\n"), "wrong", "unreached"),
    ("new_words", _W.replace("    return new\n", "    found = new\n"), "wrong", "no-return"),
    ("new_words", _W.replace("    return new\n", "    print(new)\n"), "wrong", "prints"),
    ("new_words", _W.replace("    return new\n", "    extra = ...\n    return new\n"), "wrong", "dots-left"),
    ("new_words", "x = 1\n", "wrong", "no-function"),
]
