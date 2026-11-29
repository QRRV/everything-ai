# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-turing-test-variants: what critics and successors made of Turing's test. Block (1981)
imagined Blockhead, a machine that has a sensible reply stored for every conversation of an hour and would pass the
test with "the intelligence of a toaster"; the Total Turing Test adds seeing and acting, the Lovelace test asks for
something the machine's makers cannot explain, the Loebner Prize ran restricted contests from 1991 to 2019, and a
CAPTCHA turns the test around, with a computer as the judge. The learner counts what Blockhead must store: replies,
the replies of a look-up tree up to a number of turns, and turns_to_pass, the turn after which the number of
conversations no longer fits in a given number of bytes. The pictures show the tree with the learner's counts and the
number of conversations on a log scale with the learner's answers. And a choice: a CAPTCHA.

Sources, read on 29 November 2026: Ned Block, "Psychologism and Behaviorism" (The Philosophical Review 90, 1981,
5-43, the author's copy at nedblock.us): typable strings "typed by a human typist one after another in an hour or
less"; the set of sensible strings "has a very large, but nonetheless finite, number of members"; it "could in
principle be listed by a very large and clever team working for a long time"; "This machine is a tree-searcher";
"But actually, the machine has the intelligence of a toaster."; "All the intelligence it exhibits is that of its
programmers."; "I conclude that the capacity to emit sensible responses is not sufficient for intelligence"; "whether
behavior is intelligent behavior is in part a matter of how it is produced"; the Wikipedia entry "Blockhead (thought
experiment)": Block did not name the machine. The Stanford Encyclopedia of Philosophy, "The Turing Test" (revision of
4 October 2021): the Total Turing Test and the Lovelace test, and the Loebner Prize entries "all easily detected by a
range of not-very-subtle lines of questioning". Bringsjord, Bello and Ferrucci, "Creativity, the Turing Test, and the
(Better) Lovelace Test", Minds and Machines 11 (2001), 3-27, named "in honor of Lady Lovelace", with its three
conditions as Riedl (arXiv 1410.6142, 2014) gives them, and Riedl's critique that it "is unbeatable". Von Ahn, Blum,
Hopper and Langford, "CAPTCHA: Using Hard AI Problems for Security", EUROCRYPT 2003: "an automated test that humans
can pass, but current computer programs can't pass"; the Wikipedia entry "CAPTCHA": the acronym, "sometimes described
as reverse Turing tests" "Because the test is administered by a computer", and Ye et al. (2018), whose program solved
all 11 text CAPTCHA schemes of popular websites. Stuart Shieber, "Lessons from a Restricted Turing Test" (revision of
15 April 1993): the first contest on November 8, 1991, at Boston's Computer Museum, ten judges, six programs, the
winner on "whimsical conversation" ranked human by five judges, and "the competition has no clear purpose"; the
Wikipedia entry "Loebner Prize": launched in 1990 by Hugh Loebner with the Cambridge Center for Behavioral Studies,
the last contest in 2019, two one-time prizes "never been awarded". The 1,000 messages a turn and the disks are the
course's own numbers. Every value a learner's code gives back is shown through html.escape."""
import ast
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-turing-test-variants"
LANGS = ("en", "nl")

# ======== the counts ======================================================================================================

MESSAGES = 1000          # the messages a judge can choose from at each turn: the course's own, far too few
TERABYTE = 10 ** 12      # bytes in a terabyte


class Power(int):
    """A power of 10 or another base, shown the way code writes it, `10 ** 13`, as the check writes the call."""

    def __new__(cls, base: int, exponent: int):
        out = super().__new__(cls, base ** exponent)
        out.base, out.exponent = base, exponent
        return out

    def __getnewargs__(self):
        return (self.base, self.exponent)

    def __repr__(self):
        return f"{self.base} ** {self.exponent}"


DISK = Power(10, 13)     # a disk of 10 terabytes, in bytes: one conversation a byte
DISKS = Power(10, 22)    # a billion such disks


def replies(choices, turns):
    """The replies a Blockhead stores for a test of `turns` turns: one for each way the conversation can have gone
    after each turn, when the judge chooses from `choices` messages at every turn."""
    total = 0
    paths = 1
    for turn in range(turns):
        paths = paths * choices
        total = total + paths
    return total


def turns_to_pass(choices, limit):
    """The first turn after which the number of conversations is larger than `limit`."""
    total = 1
    turns = 0
    while total <= limit:
        total = total * choices
        turns = turns + 1
    return turns


def numbers() -> dict:
    return {"example": [(t, MESSAGES ** t, len(str(MESSAGES ** t))) for t in range(1, 6)],
            "tree": [replies(3, t) for t in range(4)], "big": replies(MESSAGES, 5),
            "big_digits": len(str(replies(MESSAGES, 5))), "disk": turns_to_pass(MESSAGES, DISK),
            "disks": turns_to_pass(MESSAGES, DISKS), "disk_bytes": 10 * TERABYTE,
            "shown": [turns_to_pass(10, 1000), turns_to_pass(MESSAGES, DISK)]}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none") -> str:
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="2" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2"/>')


def _dot(x: float, y: float, r: float, fill: str = "var(--ea-ink)", stroke: str = "none", width: float = 1) -> str:
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}"/>')


def _arrow(x1: float, x2: float, y: float) -> list:
    """A short arrow from left to right."""
    return [_line(x1, y, x2 - 5, y, "var(--ea-ink-2)", 1.2),
            f'<polygon points="{x2:.1f},{y:.1f} {x2 - 6:.1f},{y - 3.5:.1f} {x2 - 6:.1f},{y + 3.5:.1f}" '
            f'style="fill:var(--ea-ink-2)"/>']


def _big(n: int, lang: str) -> str:
    """A whole number with thousands separators: a comma in English, a point in Dutch."""
    out = f"{n:,}"
    return out.replace(",", ".") if lang == "nl" else out


def _power(exponent: int) -> str:
    return "10" + str(exponent).translate(_SUP)


IDEA_TEXT = {
    "en": {
        "rows": [("Turing test", "a person", "a chat in writing", "a machine"),
                 ("Total Turing Test", "a person", "chat, sight and action", "a robot"),
                 ("Lovelace test", "its makers", "can they explain it?", "something new"),
                 ("CAPTCHA", "a computer", "a small puzzle", "you")],
        "judge": "who judges", "judged": "who or what is judged",
        "alt": "Four tests as four rows, each with who judges on the left, what is checked on the arrow, and who or what is judged on the right. Turing test: a person judges a machine by a chat in writing. Total Turing Test: a person judges a robot by chat, sight and action. Lovelace test: the makers ask whether they can explain something new that their machine made. CAPTCHA: a computer judges you by a small puzzle.",
    },
    "nl": {
        "rows": [("Turingtest", "een mens", "een chat op schrift", "een machine"),
                 ("Totale Turingtest", "een mens", "chat, zien en handelen", "een robot"),
                 ("Lovelacetest", "de makers", "is het te verklaren?", "iets nieuws"),
                 ("CAPTCHA", "een computer", "een kleine puzzel", "jij")],
        "judge": "wie beoordeelt", "judged": "wie of wat wordt beoordeeld",
        "alt": "Vier tests als vier rijen, elk met links wie beoordeelt, op de pijl wat er getest wordt en rechts wie of wat beoordeeld wordt. Turingtest: een mens beoordeelt een machine via een chat op schrift. Totale Turingtest: een mens beoordeelt een robot via chat, zien en handelen. Lovelacetest: de makers vragen zich af of iets nieuws van de machine te verklaren is. CAPTCHA: een computer beoordeelt jou via een kleine puzzel.",
    },
}

_ROW = 48


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = [_t(4, 12, w["judge"], 9.5, 400, "var(--ea-ink-2)"),
             _t(326, 12, w["judged"], 9.5, 400, "var(--ea-ink-2)", "end"),
             _line(4, 18, 326, 18, "var(--ea-line)", 1)]
    for i, (name, judge, what, judged) in enumerate(w["rows"]):
        y0 = 20 + i * _ROW
        parts += [_t(4, y0 + 13, name, 11.5, 600, "var(--ea-ink)"),
                  _rect(4, y0 + 19, 96, 22, "var(--ea-inset)", "var(--ea-ink-3)"),
                  _t(52, y0 + 34, judge, 10.5, 400, "var(--ea-ink)", "middle"),
                  _t(165, y0 + 27, what, 9.5, 400, "var(--ea-ink-2)", "middle"),
                  *_arrow(104, 226, y0 + 33),
                  _rect(230, y0 + 19, 96, 22, "var(--ea-inset)", "var(--ea-ink-3)"),
                  _t(278, y0 + 34, judged, 10.5, 400, "var(--ea-ink)", "middle")]
    return _svg(20 + len(w["rows"]) * _ROW, w["alt"], parts)


# ======== what the learner's function makes ==============================================================================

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


def _whole(x) -> bool:
    """A whole number the picture can show: an int, or a float without a fraction, not True or False."""
    return (isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and abs(x) < 1e300
            and float(x).is_integer())


def _shown(x, lang: str, room: int = 24) -> str:
    """A count as the picture writes it: with separators, or by its number of digits when it has more than `room`."""
    n = int(x)
    d = len(str(abs(n)))
    if d > room:
        return YOURS_TEXT[lang]["replies"]["short" if room < 10 else "digits"].format(d=d)
    return _big(n, lang)


YOURS_TEXT = {
    "en": {
        "replies": {
            "title": "Your look-up tree",
            "intro": "Blockhead's tree when the judge can choose from 3 messages at each turn: every dot is a way the conversation can have gone, with a reply stored for it. At the right, what your `replies(3, turns)` gives for the turns so far.",
            "none": "Your `replies` does not give back a whole number for every test yet: the picture appears when it does.",
            "right": "Right: 3, then 3 + 9 = 12, then 12 + 27 = 39 replies. With 1,000 messages and 5 turns, your function gives {n} replies. Almost all of them hang at the last turn.",
            "off": "A purple count differs from the number of dots up to that turn. Does `total` grow by the number of paths at each turn?",
            "turn": "turn", "count": "your count", "start": "start",
            "digits": "a number with {d} digits", "short": "{d} digits",
            "alt": "A tree that starts at one dot and splits into 3 at each turn: 3 dots after turn 1, 9 after turn 2 and 27 after turn 3. At the right of each turn, the number of replies your function counts up to that turn; a purple number differs from the number of dots so far.",
        },
        "turns_to_pass": {
            "title": "Your turns to pass",
            "intro": "The number of conversations with 1,000 messages a turn, on a log scale: every turn adds 3 to the exponent. The dashed lines are 10¹³ bytes, a disk of 10 terabytes, and 10²², a billion such disks, at one byte per conversation. A ring is what your `turns_to_pass(1000, limit)` gives for each line.",
            "none": "Your `turns_to_pass` does not give back a whole number for every test yet: the picture appears when it does.",
            "right": "Right: {a} turns pass one disk, and {b} turns pass a billion disks. The logarithm says the same: 13 / 3 is about 4.3 and 22 / 3 about 7.3, so turns 5 and 8 are the first to pass.",
            "off": "A purple ring is not at the first turn past its dashed line. Does your loop keep going as long as `total` is at most `limit`?",
            "turns": "turns", "count": "conversations, log scale",
            "alt": "A rising row of dots: the number of conversations after 0 to 10 turns, on a log scale from 10⁰ to 10³⁰. Two dashed lines mark 10¹³ and 10²² bytes. Rings mark the turns your function gives for each line; a purple ring is not at the first turn past its line.",
        },
    },
    "nl": {
        "replies": {
            "title": "Jouw opzoekboom",
            "intro": "De boom van Blockhead als de beoordelaar bij elke beurt uit 3 berichten kiest: elke stip is een manier waarop het gesprek kan zijn gegaan, met een opgeslagen antwoord erbij. Rechts wat je `replies(3, turns)` voor de beurten tot dan toe geeft.",
            "none": "Je `replies` geeft nog niet bij elke test een heel getal terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: 3, dan 3 + 9 = 12, dan 12 + 27 = 39 antwoorden. Met 1.000 berichten en 5 beurten geeft je functie {n} antwoorden. Bijna allemaal hangen deze antwoorden aan de laatste beurt.",
            "off": "Een paars getal verschilt van het aantal stippen tot en met deze beurt. Groeit `total` bij elke beurt met het aantal paden?",
            "turn": "beurt", "count": "jouw telling", "start": "begin",
            "digits": "een getal van {d} cijfers", "short": "{d} cijfers",
            "alt": "Een boom die met één stip begint en zich bij elke beurt in 3 splitst: 3 stippen na beurt 1, 9 na beurt 2 en 27 na beurt 3. Rechts naast elke beurt het aantal antwoorden dat je functie tot en met deze beurt telt; een paars getal verschilt van het aantal stippen tot dan toe.",
        },
        "turns_to_pass": {
            "title": "Jouw beurten tot het niet meer past",
            "intro": "Het aantal gesprekken bij 1.000 berichten per beurt, op een logschaal: elke beurt telt 3 op bij de exponent. De gestippelde lijnen zijn 10¹³ bytes, een schijf van 10 terabyte, en 10²², een miljard van deze schijven, met één byte per gesprek. Een ring is wat je `turns_to_pass(1000, limit)` bij elke lijn geeft.",
            "none": "Je `turns_to_pass` geeft nog niet bij elke test een heel getal terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: na {a} beurten past het niet meer op één schijf, en na {b} beurten niet meer op een miljard schijven. De logaritme zegt hetzelfde: 13 / 3 is ongeveer 4,3 en 22 / 3 ongeveer 7,3, dus zijn beurt 5 en beurt 8 de eerste erboven.",
            "off": "Een paarse ring staat niet bij de eerste beurt boven de gestippelde lijn. Gaat je loop door zolang `total` hoogstens `limit` is?",
            "turns": "beurten", "count": "gesprekken, logschaal",
            "alt": "Een stijgende rij stippen: het aantal gesprekken na 0 tot 10 beurten, op een logschaal van 10⁰ tot 10³⁰. Twee gestippelde lijnen markeren 10¹³ en 10²² bytes. Ringen markeren de beurten die je functie bij elke lijn geeft; een paarse ring staat niet bij de eerste beurt boven de lijn.",
        },
    },
}

_TREE = 3                              # messages a turn in the tree
_TX0, _TX1 = 40.0, 262.0               # where the tree is drawn
_TY = [32.0, 70.0, 108.0, 146.0]       # the height of each turn


def _tree_x(level: int, i: int) -> float:
    return _TX0 + (i + 0.5) * (_TX1 - _TX0) / _TREE ** level


def replies_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["replies"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(_TREE, t) for t in range(1, 4)] + [fn(MESSAGES, 5)])
    if type(got) is not list or not all(_whole(v) for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    counts, big = got[:3], got[3]
    want = [replies(_TREE, t) for t in range(1, 4)]
    parts = [_t(4, 12, w["turn"], 9.5, 400, "var(--ea-ink-2)"),
             _t(326, 12, w["count"], 9.5, 400, "var(--ea-ink-2)", "end"),
             _line(4, 18, 326, 18, "var(--ea-line)", 1),
             _t(4, _TY[0] + 3.5, w["start"], 10, 400, "var(--ea-ink-2)")]
    for level in range(1, 4):
        for i in range(_TREE ** level):
            parts.append(_line(_tree_x(level - 1, i // _TREE), _TY[level - 1], _tree_x(level, i), _TY[level],
                               "var(--ea-ink-3)", 1))
    radius = [4.0, 3.5, 3.0, 2.4]
    for level in range(4):
        parts += [_dot(_tree_x(level, i), _TY[level], radius[level]) for i in range(_TREE ** level)]
    wrong = []
    for level in range(1, 4):
        off = int(counts[level - 1]) != want[level - 1]
        wrong.append(off)
        parts += [_t(4, _TY[level] + 3.5, str(level), 10, 400, "var(--ea-ink-2)"),
                  _t(326, _TY[level] + 4, _shown(counts[level - 1], lang, 7), 11.5, 600,
                     "var(--ea-loss-text)" if off else "var(--ea-ink)", "end")]
    svg = _svg(_TY[-1] + 10, w["alt"], parts)
    big_off = int(big) != replies(MESSAGES, 5)
    if not any(wrong) and not big_off:
        said = _note(w["right"].format(n=_shown(big, lang)))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


_LX0, _LDX = 48.0, 25.6                # turns 0 to 10 along x
_LY0, _LDY = 160.0, 4.2                # exponents 0 to 30 along y
_LIMITS = (DISK, DISKS)


def _lx(turns: float) -> float:
    return _LX0 + turns * _LDX


def _ly(exponent: float) -> float:
    return _LY0 - exponent * _LDY


def turns_to_pass_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["turns_to_pass"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(MESSAGES, limit) for limit in _LIMITS])
    if type(got) is not list or not all(_whole(v) for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts = [_t(4, 14, w["count"], 9.5, 400, "var(--ea-ink-2)"),
             _line(_LX0, _LY0, _lx(10), _LY0, "var(--ea-axis)", 1), _line(_LX0, _LY0, _LX0, _ly(31), "var(--ea-axis)", 1)]
    for e in (0, 10, 20, 30):
        parts.append(_t(_LX0 - 9, _ly(e) + 3.5, _power(e), 10, 400, "var(--ea-ink-2)", "end"))
    for t in range(11):
        parts.append(_t(_lx(t), _LY0 + 14, str(t), 10, 400, "var(--ea-ink-2)", "middle"))
    parts.append(_t((_LX0 + _lx(10)) / 2, _LY0 + 30, w["turns"], 10, 400, "var(--ea-ink-2)", "middle"))
    for limit in _LIMITS:
        parts += [_line(_LX0, _ly(limit.exponent), _lx(10), _ly(limit.exponent), "var(--ea-ink-3)", 1, "4 3"),
                  _t(_lx(10) + 4, _ly(limit.exponent) + 3.5, _power(limit.exponent), 10, 400, "var(--ea-ink-2)")]
    for t in range(10):
        parts.append(_line(_lx(t), _ly(3 * t), _lx(t + 1), _ly(3 * t + 3), "var(--ea-ink-3)", 1))
    parts += [_dot(_lx(t), _ly(3 * t), 3) for t in range(11)]
    wrong = []
    for limit, v in zip(_LIMITS, got):
        off = int(v) != turns_to_pass(MESSAGES, limit)
        wrong.append(off)
        if 0 <= v <= 10:
            parts.append(_dot(_lx(v), _ly(3 * v), 7, "none", "var(--ea-loss)" if off else "var(--ea-ink)", 1.6))
    svg = _svg(_LY0 + 38, w["alt"], parts)
    if not any(wrong):
        said = _note(w["right"].format(a=int(got[0]), b=int(got[1])))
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

# exercise 1: replies
_R_HEAD = ("def replies(choices, turns):\n"
           "    total = 0\n"
           "    paths = 1\n"
           "    for turn in range(turns):\n"
           "        paths = paths * choices\n")
_R_TAIL = "    return total\n"


def _r(fill: str) -> str:
    return _R_HEAD + f"        total = {fill}\n" + _R_TAIL


_R_START = _r("...")
_R = _r("total + paths")
_R_LAST = _r("paths")
_R_CHOICES = _r("total + choices")
_R_TIMES = _r("total * paths")

# exercise 2: turns_to_pass
_T_HEAD = ("def turns_to_pass(choices, limit):\n"
           "    total = 1\n"
           "    turns = 0\n")
_T_TAIL = ("        total = total * choices\n"
           "        turns = turns + 1\n"
           "    return turns\n")


def _w(fill: str) -> str:
    return _T_HEAD + f"    while {fill}:\n" + _T_TAIL


_T_START = _w("...")
_T = _w("total <= limit")
_T_BELOW = _w("total < limit")
_T_FLIPPED = _w("total >= limit")
_T_AHEAD = _w("total * choices <= limit")

EXERCISES = {
    "replies": FunctionBox(
        name="replies",
        function="replies",
        start=_R_START,
        solution=_R,
        visible=[(3, 2), (2, 3)],
        hidden=[(3, 3), (MESSAGES, 5), (10, 0), (1, 7), (26, 4)],
        first=[_DOTS],
        picture=replies_picture,
        mistakes=[
            Mistake("last", wrong=_R_LAST,
                    en="`{call}` gives {got}, and it should give {want}: you count only the conversations after the last turn. Blockhead needs a reply after every turn: does `total` keep what it had?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt alleen de gesprekken na de laatste beurt. Blockhead heeft na elke beurt een antwoord nodig: houdt `total` wat er al in zat?"),
            Mistake("choices", wrong=_R_CHOICES,
                    en="`{call}` gives {got}, and it should give {want}: you add the number of messages at each turn. How many ways can the conversation have gone after this turn?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt bij elke beurt het aantal berichten op. Op hoeveel manieren kan het gesprek na deze beurt zijn gegaan?"),
            Mistake("times", wrong=_R_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: `total` starts at 0, and 0 times anything stays 0. Should the replies of a new turn be added, or multiplied?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `total` begint bij 0, en 0 keer iets blijft 0. Moeten de antwoorden van een nieuwe beurt erbij opgeteld worden, of ermee vermenigvuldigd?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what `total` becomes after this turn: the replies counted so far, plus the replies this turn needs.",
                      "nl": "Vervang de `...` door wat `total` na deze beurt wordt: de antwoorden tot nu toe, plus de antwoorden voor deze beurt."},
            "arguments": {"en": "The check calls `{call}`, with a number of messages and a number of turns, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(choices, turns)`?",
                          "nl": "De check roept `{call}` aan, met een aantal berichten en een aantal beurten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(choices, turns)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `total` grow at each turn by the number of ways the conversation can have gone, `paths`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `total` bij elke beurt met het aantal manieren waarop het gesprek kan zijn gegaan, `paths`?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your count hold for any number of messages and turns?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je telling bij elk aantal berichten en beurten?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return total`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: at which turn do most of the replies hang?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke beurt hangen de meeste antwoorden?"},
        },
    ),
    "turns_to_pass": FunctionBox(
        name="turns_to_pass",
        function="turns_to_pass",
        start=_T_START,
        solution=_T,
        visible=[(10, 1000), (MESSAGES, DISK)],
        hidden=[(MESSAGES, DISKS), (2, 1000), (10, 5), (3, 80), (MESSAGES, Power(10, 30))],
        first=[_DOTS],
        picture=turns_to_pass_picture,
        mistakes=[
            Mistake("below", wrong=_T_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your loop stops when `total` is exactly `limit`, and then it still fits. Should the loop go on when the two are equal?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loop stopt als `total` precies `limit` is, en dan past het nog. Moet de loop doorgaan als de twee gelijk zijn?"),
            Mistake("flipped", wrong=_T_FLIPPED,
                    en="`{call}` gives {got}, and it should give {want}: your loop runs while `total` is already past `limit`, so at the start it does not run at all. When should the loop keep going?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loop draait zolang `total` al boven `limit` ligt, dus draait de loop aan het begin helemaal niet. Wanneer moet de loop doorgaan?"),
            Mistake("ahead", wrong=_T_AHEAD,
                    en="`{call}` gives {got}, and it should give {want}: you look one turn ahead, so the turn that passes the limit is not counted. Should the condition look at `total` as it is now?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt één beurt vooruit, dus telt de beurt niet mee waarmee het aantal over de grens gaat. Moet de voorwaarde naar `total` kijken zoals het nu is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition of the `while` loop: keep going as long as `total` is at most `limit`.",
                      "nl": "Vervang de `...` door de voorwaarde van de `while`-loop: ga door zolang `total` hoogstens `limit` is."},
            "arguments": {"en": "The check calls `{call}`, with a number of messages and a number of bytes, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(choices, limit)`?",
                          "nl": "De check roept `{call}` aan, met een aantal berichten en een aantal bytes, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(choices, limit)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your loop keep going exactly as long as `total` is at most `limit`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat je loop precies zo lang door als `total` hoogstens `limit` is?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your loop stop only when the count has passed the limit?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Stopt je loop pas als het aantal over de grens is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return turns`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return turns`?"},
            "slow": {"en": "Your function is still not done after a few seconds. Does the condition of the `while` loop become false at some point?",
                     "nl": "Je functie is na een paar seconden nog niet klaar. Wordt de voorwaarde van de `while`-loop ooit onwaar?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many turns does it take to pass a billion disks?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: na hoeveel beurten past het niet meer op een miljard schijven?"},
        },
    ),
}

# The lesson is done when these are correct. "captcha" is the choice question at the end.
REQUIRED = ["replies", "turns_to_pass", "captcha"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("replies", _R_START, "empty", None),
    ("replies", "", "empty", None),
    ("replies", _R, "correct", None),
    ("replies", _r("paths + total"), "correct", None),
    ("replies", _r("total + choices ** (turn + 1)"), "correct", None),
    ("replies", _R_LAST, "wrong", "last"),
    ("replies", _R_CHOICES, "wrong", "choices"),
    ("replies", _R_TIMES, "wrong", "times"),
    ("replies", _r("total + 1"), "wrong", None),
    ("replies", _r("total + min(paths, 9)"), "almost", None),
    ("replies", _r("total + path"), "error", None),
    ("replies", _R.replace("def replies(choices, turns):", "def replies(choices):"), "error", "arguments"),
    ("replies", _R.replace(_R_TAIL, "    if total < 0:\n        return total\n"), "wrong", "unreached"),
    ("replies", _R.replace(_R_TAIL, "    answer = total\n"), "wrong", "no-return"),
    ("replies", _R.replace(_R_TAIL, "    print(total)\n"), "wrong", "prints"),
    ("replies", _R.replace(_R_TAIL, "    extra = ...\n" + _R_TAIL), "wrong", "dots-left"),
    ("replies", "x = 1\n", "wrong", "no-function"),
    ("turns_to_pass", _T_START, "empty", None),
    ("turns_to_pass", "", "empty", None),
    ("turns_to_pass", _T, "correct", None),
    ("turns_to_pass", _w("limit >= total"), "correct", None),
    ("turns_to_pass", _w("not total > limit"), "correct", None),
    ("turns_to_pass", _T_BELOW, "wrong", "below"),
    ("turns_to_pass", _T_FLIPPED, "wrong", "flipped"),
    ("turns_to_pass", _T_AHEAD, "wrong", "ahead"),
    ("turns_to_pass", _w("turns < 2"), "wrong", None),
    ("turns_to_pass", _w("total <= limit and turns < 6"), "almost", None),
    ("turns_to_pass", _w("total <= limits"), "error", None),
    ("turns_to_pass", _T.replace("def turns_to_pass(choices, limit):", "def turns_to_pass(choices):"), "error",
     "arguments"),
    ("turns_to_pass", _T.replace("    return turns\n", "    if turns > 99:\n        return turns\n"), "wrong", "unreached"),
    ("turns_to_pass", _T.replace("    return turns\n", "    answer = turns\n"), "wrong", "no-return"),
    ("turns_to_pass", _T.replace("    return turns\n", "    print(turns)\n"), "wrong", "prints"),
    ("turns_to_pass", _T.replace("    return turns\n", "    extra = ...\n    return turns\n"), "wrong", "dots-left"),
    ("turns_to_pass", "x = 1\n", "wrong", "no-function"),
]
