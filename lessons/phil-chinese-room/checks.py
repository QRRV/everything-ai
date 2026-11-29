# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-chinese-room: Searle's Chinese Room. Searle (1980) imagined a person who understands no
Chinese, locked in a room with a rule book in English: Chinese characters come in under the door, and the rule book
says which characters to pass back, so that to people outside the answers cannot be told from those of a Chinese
speaker. The argument is aimed at strong AI, the claim that a suitably programmed computer really is a mind and
understands, not at weak AI, computers as useful tools in psychology and other fields: syntax by itself is not enough
for semantics. Searle answered six replies. The learner builds the room as a table: room, which looks a question up
in a rule book, and agree_share, the share of a Chinese speaker's questions on which the room gives the speaker's
answer, which uses the course's own room. The pictures show the room, each question with the learner's answer and
what the symbols mean, and the speaker's questions with the learner's count. And a choice: Searle's answer to the
systems reply.

Sources, read on 29 November 2026: the Stanford Encyclopedia of Philosophy, "The Chinese Room Argument": "In 1980 John
Searle published 'Minds, Brains and Programs' in the journal The Behavioral and Brain Sciences", with comments from 27
researchers and Searle's replies; Chinese characters slipped under the door; "this leads those outside to mistakenly
suppose there is a Chinese speaker in the room"; weak AI, computers "merely useful in psychology, linguistics, and
other areas"; Pat Hayes "defined Cognitive Science as the ongoing research project of refuting Searle's argument";
the Internet Encyclopedia of Philosophy, "Chinese Room Argument": Behavioral and Brain Sciences 3, 417-424; strong AI,
"the appropriately programmed computer really is a mind" and "can be literally said to understand"; answers
"absolutely indistinguishable from those of Chinese speakers"; "I do not understand a word of the Chinese stories";
"Syntax by itself is neither constitutive of nor sufficient for semantics."; the six replies of the paper (systems,
robot, brain simulator, combination, other minds, many mansions) with Searle's answers, among them "zero times three
is naught"; the debate "has proven inconclusive". The rule book, the speaker's answers and their meanings are the
course's own, in plain Mandarin. Every value a learner's code gives back is shown through html.escape."""
import ast
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-chinese-room"
LANGS = ("en", "nl")

# ======== the room ========================================================================================================

class Named(dict):
    """A dict that shows itself by the name the lesson gives it, as the check writes the call: `C.RULEBOOK`."""

    def __init__(self, name: str, items: dict):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name


# The rule book of the room, made up by the course: for each question, in Chinese, the answer to pass back.
RULEBOOK = Named("C.RULEBOOK", {
    "你好吗？": "我很好，谢谢。",
    "你会说中文吗？": "会。",
    "今天天气怎么样？": "今天天气很好。",
    "你懂我的问题吗？": "懂。",
})
FALLBACK = "请再说一遍。"        # what the room passes back for a question the book does not have
UNKNOWN = "你叫什么名字？"        # a question the book does not have

# A Chinese speaker's answers to six questions: the four of the book, three with the book's answers and the weather
# with what the speaker sees outside today, and two new ones.
SPEAKER = Named("C.SPEAKER", {
    "你好吗？": "我很好，谢谢。",
    "你会说中文吗？": "会。",
    "今天天气怎么样？": "今天下雨。",
    "你懂我的问题吗？": "懂。",
    "你叫什么名字？": "我叫小明。",
    "你几岁？": "我十岁。",
})

# What the symbols mean: what the person in the room never sees.
MEANING = {
    "en": {"你好吗？": "How are you?", "我很好，谢谢。": "I am fine, thanks.", "你会说中文吗？": "Do you speak Chinese?",
           "会。": "I can.", "今天天气怎么样？": "How is the weather today?", "今天天气很好。": "The weather is very nice today.",
           "你懂我的问题吗？": "Do you understand my question?", "懂。": "I understand.",
           "请再说一遍。": "Please say that again.", "你叫什么名字？": "What is your name?", "我叫小明。": "My name is Xiaoming.",
           "你几岁？": "How old are you?", "我十岁。": "I am ten.", "今天下雨。": "It rains today."},
    "nl": {"你好吗？": "Hoe gaat het?", "我很好，谢谢。": "Heel goed, dank je.", "你会说中文吗？": "Spreek je Chinees?",
           "会。": "Dat kan ik.", "今天天气怎么样？": "Hoe is het weer vandaag?", "今天天气很好。": "Het weer is vandaag heel mooi.",
           "你懂我的问题吗？": "Begrijp je mijn vraag?", "懂。": "Ik begrijp het.",
           "请再说一遍。": "Zeg het nog eens, alsjeblieft.", "你叫什么名字？": "Hoe heet je?", "我叫小明。": "Ik heet Xiaoming.",
           "你几岁？": "Hoe oud ben je?", "我十岁。": "Ik ben tien.", "今天下雨。": "Vandaag regent het."},
}


def room(rulebook, question):
    """The person in the room: look the question up, by its shape alone, and pass back what the book says."""
    if question in rulebook:
        return rulebook[question]
    return FALLBACK


def agree_share(rulebook, speaker):
    """The share of the speaker's questions on which the room passes back the speaker's own answer."""
    same = 0
    for question in speaker:
        if room(rulebook, question) == speaker[question]:
            same = same + 1
    return same / len(speaker)


def numbers() -> dict:
    return {"book": len(RULEBOOK), "questions": len(SPEAKER), "share": agree_share(RULEBOOK, SPEAKER),
            "known": agree_share(RULEBOOK, {q: SPEAKER[q] for q in SPEAKER if q in RULEBOOK}),
            "same": [room(RULEBOOK, q) == SPEAKER[q] for q in SPEAKER],
            "answers": [room(RULEBOOK, q) for q in list(RULEBOOK) + [UNKNOWN]],
            "differs_in_book": [q for q in RULEBOOK if SPEAKER[q] != RULEBOOK[q]]}


# ======== the pictures ====================================================================================================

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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="2" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _arrow(x1: float, x2: float, y: float) -> list:
    """A short arrow from left to right."""
    return [_line(x1, y, x2 - 5, y, "var(--ea-ink-2)", 1.2),
            f'<polygon points="{x2:.1f},{y:.1f} {x2 - 6:.1f},{y - 3.5:.1f} {x2 - 6:.1f},{y + 3.5:.1f}" '
            f'style="fill:var(--ea-ink-2)"/>']


def _num(x: float, lang: str) -> str:
    out = str(int(x)) if x == int(x) else f"{x:.2f}".rstrip("0")
    return out.replace(".", ",") if lang == "nl" else out


def _shown(value, width: int = 12) -> str:
    """What the learner's function gave, short enough for one cell: a text as it is, anything else as Python shows it."""
    out = value if isinstance(value, str) else repr(value)
    return out if len(out) <= width else out[:width - 1] + "…"


IDEA_TEXT = {
    "en": {
        "in": "in", "out": "out", "book": "rule book", "person": "a person who", "reads": "reads no Chinese",
        "meaning": "what the symbols mean: never seen inside the room",
        "alt": "A question in Chinese goes into a dashed room. Inside are a rule book in English and a person who reads no Chinese. The answer comes out, in Chinese as well. Below, in gray, what the two mean: Do you speak Chinese? I can. The person inside never sees these meanings.",
    },
    "nl": {
        "in": "erin", "out": "eruit", "book": "regelboek", "person": "iemand die", "reads": "geen Chinees leest",
        "meaning": "wat de tekens betekenen: in de kamer nooit te zien",
        "alt": "Een vraag in het Chinees gaat een gestippelde kamer in. Binnen liggen een regelboek in het Engels en zit iemand die geen Chinees leest. Het antwoord komt eruit, ook in het Chinees. Daaronder in grijs wat de twee betekenen: Spreek je Chinees? Dat kan ik. De persoon binnen ziet deze betekenissen nooit.",
    },
}

_IDEA_Q = "你会说中文吗？"


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    answer = room(RULEBOOK, _IDEA_Q)
    parts = [_t(4, 14, w["in"], 10, 400, "var(--ea-ink-2)"),
             _t(326, 14, w["out"], 10, 400, "var(--ea-ink-2)", "end"),
             _t(4, 64, _IDEA_Q, 13, 600, "var(--ea-ink)"),
             *_arrow(100, 124, 60),
             _rect(126, 22, 132, 92, "none", "var(--ea-ink-3)", "4 3"),
             _rect(140, 34, 104, 26, "var(--ea-inset)", "var(--ea-ink-3)"),
             _t(192, 51, w["book"], 10.5, 600, "var(--ea-ink)", "middle"),
             _t(192, 84, w["person"], 10, 400, "var(--ea-ink-2)", "middle"),
             _t(192, 98, w["reads"], 10, 400, "var(--ea-ink-2)", "middle"),
             *_arrow(260, 286, 60),
             _t(326, 64, answer, 13, 600, "var(--ea-ink)", "end"),
             _t(4, 80, MEANING[lang][_IDEA_Q], 9.5, 400, "var(--ea-ink-2)"),
             _t(326, 80, MEANING[lang][answer], 9.5, 400, "var(--ea-ink-2)", "end"),
             _t(165, 136, w["meaning"], 10, 400, "var(--ea-ink-2)", "middle")]
    return _svg(144, w["alt"], parts)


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


def _number(x) -> bool:
    """A number the picture can show: an int or a float up to a million, not True or False, not nan."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and abs(x) <= 1e6


YOURS_TEXT = {
    "en": {
        "room": {
            "title": "Your room",
            "intro": "Your `room` with the course's rule book: each question that comes in, and what your function passes back. Below each row, in gray, what the symbols mean, which the room never sees.",
            "none": "Your `room` does not pass back an answer for every question yet: the picture appears when it does.",
            "right": "Your room answers the four questions of its book with the book's answers, and asks to hear the fifth again. Unless you read Chinese, you wrote it without knowing what any answer says: you are the person in Searle's room.",
            "off": "A purple answer differs from what the rule book says. Does your function pass back the answer that the book gives for this question?",
            "in": "in", "out": "out",
            "alt": "Five rows, one for each question that comes into the room: the question in Chinese, an arrow, and the answer your function passes back. Under each row, in gray, what the question and the answer mean. A purple answer differs from the rule book's.",
        },
        "agree_share": {
            "title": "Your test of the room",
            "intro": "A Chinese speaker's six questions and answers next to the room's answers. The mark in each row is what your `agree_share` gives for that one question: ✓ when the room gives the speaker's answer. At the bottom, your share for all six.",
            "none": "Your `agree_share` does not give back a number for every test yet: the picture appears when it does.",
            "right": "Your share is {s}. On three questions of its book, the room answers exactly as the speaker does. On the weather, the room says that the weather is very nice, while the speaker says that it rains: the room cannot look outside. And the two new questions give it away.",
            "off": "A purple mark or share differs from the course's. Do you count the questions on which the room's answer is the same as the speaker's?",
            "question": "question", "speaker": "speaker", "room": "room", "total": "your share: {s}",
            "alt": "Six rows, one for each of a Chinese speaker's questions: the question, the speaker's answer and the room's answer, all in Chinese, and a mark from your function. At the bottom, the share your function gives for all six; a purple mark or share differs from the course's.",
        },
    },
    "nl": {
        "room": {
            "title": "Jouw kamer",
            "intro": "Je `room` met het regelboek van de course: elke vraag die binnenkomt, en wat je functie teruggeeft. Onder elke rij in grijs wat de tekens betekenen; de kamer ziet dat nooit.",
            "none": "Je `room` geeft nog niet bij elke vraag een antwoord terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je kamer beantwoordt de vier vragen uit het boek met de antwoorden uit het boek, en vraagt bij de vijfde om een herhaling. Lees je geen Chinees, dan schreef je dit zonder te weten wat een antwoord zegt: jij bent de persoon in de kamer van Searle.",
            "off": "Een paars antwoord verschilt van wat het regelboek zegt. Geeft je functie het antwoord terug dat het boek bij deze vraag geeft?",
            "in": "erin", "out": "eruit",
            "alt": "Vijf rijen, een voor elke vraag die de kamer binnenkomt: de vraag in het Chinees, een pijl en het antwoord dat je functie teruggeeft. Onder elke rij in grijs wat de vraag en het antwoord betekenen. Een paars antwoord verschilt van het antwoord in het regelboek.",
        },
        "agree_share": {
            "title": "Jouw test van de kamer",
            "intro": "Zes vragen en antwoorden van iemand die Chinees spreekt, naast de antwoorden van de kamer. Het teken in elke rij is wat je `agree_share` voor alleen deze vraag geeft: ✓ als de kamer hetzelfde antwoord geeft als de spreker. Onderaan je aandeel voor alle zes.",
            "none": "Je `agree_share` geeft nog niet bij elke test een getal terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je aandeel is {s}. Bij drie vragen uit het boek antwoordt de kamer precies als de spreker. Over het weer zegt de kamer dat het heel mooi is, terwijl de spreker zegt dat het regent: de kamer kan niet naar buiten kijken. En de twee nieuwe vragen verraden de kamer ook.",
            "off": "Een paars teken of aandeel verschilt van de uitkomst van de course. Tel je de vragen waarbij het antwoord van de kamer gelijk is aan het antwoord van de spreker?",
            "question": "vraag", "speaker": "spreker", "room": "kamer", "total": "jouw aandeel: {s}",
            "alt": "Zes rijen, een voor elke vraag van iemand die Chinees spreekt: de vraag, het antwoord van de spreker en het antwoord van de kamer, alle drie in het Chinees, en een teken van je functie. Onderaan het aandeel dat je functie voor alle zes geeft; een paars teken of aandeel verschilt van de uitkomst van de course.",
        },
    },
}

QUESTIONS = list(RULEBOOK) + [UNKNOWN]   # what comes into the room in the first picture
_R_TOP, _R_ROW = 34, 34


def room_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["room"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(dict(RULEBOOK), q) for q in QUESTIONS])
    if type(got) is not list or any(v is None for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = [room(RULEBOOK, q) for q in QUESTIONS]
    wrong = [not (isinstance(a, str) and a == b) for a, b in zip(got, course)]
    parts = [_t(4, 14, w["in"], 10, 400, "var(--ea-ink-2)"), _t(170, 14, w["out"], 10, 400, "var(--ea-ink-2)"),
             _line(4, 20, 326, 20, "var(--ea-line)", 1)]
    for i, (q, a) in enumerate(zip(QUESTIONS, got)):
        y = _R_TOP + i * _R_ROW
        said = _shown(a)
        parts += [_t(4, y, q, 12, 400, "var(--ea-ink)"), *_arrow(140, 162, y - 4),
                  _t(170, y, said, 12, 600, "var(--ea-loss-text)" if wrong[i] else "var(--ea-ink)"),
                  _t(4, y + 14, MEANING[lang][q], 9.5, 400, "var(--ea-ink-2)"),
                  _t(170, y + 14, MEANING[lang].get(a, "?") if isinstance(a, str) else "?", 9.5, 400,
                     "var(--ea-loss-text)" if wrong[i] else "var(--ea-ink-2)")]
    svg = _svg(_R_TOP + len(QUESTIONS) * _R_ROW - 10, w["alt"], parts)
    said = _note(w["right"]) if not any(wrong) else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


_S_TOP, _S_ROW = 34, 24
_S_Q, _S_SPEAKER, _S_ROOM, _S_MARK = 4, 112, 206, 316


def agree_share_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["agree_share"]
    fn = _fn(seen)

    def make_():
        rows = [fn(dict(RULEBOOK), {q: SPEAKER[q]}) for q in SPEAKER]
        return rows + [fn(dict(RULEBOOK), dict(SPEAKER))]

    got = _STOPPED if fn is None else _call(make_)
    if type(got) is not list or not all(_number(v) for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    rows, total = got[:-1], got[-1]
    f = numbers()
    parts = [_t(_S_Q, 14, w["question"], 10, 400, "var(--ea-ink-2)"),
             _t(_S_SPEAKER, 14, w["speaker"], 10, 400, "var(--ea-ink-2)"),
             _t(_S_ROOM, 14, w["room"], 10, 400, "var(--ea-ink-2)"),
             _line(4, 20, 326, 20, "var(--ea-line)", 1)]
    wrong = []
    for i, (q, v) in enumerate(zip(SPEAKER, rows)):
        y = _S_TOP + i * _S_ROW
        want = 1 if f["same"][i] else 0
        off = abs(v - want) > 1e-9
        wrong.append(off)
        mark = "✓" if v == 1 else "–" if v == 0 else _num(v, lang)
        parts += [_t(_S_Q, y, q, 11, 400, "var(--ea-ink)"),
                  _t(_S_SPEAKER, y, SPEAKER[q], 11, 400, "var(--ea-ink)"),
                  _t(_S_ROOM, y, room(RULEBOOK, q), 11, 400, "var(--ea-ink)" if f["same"][i] else "var(--ea-ink-2)"),
                  _t(_S_MARK, y, mark, 12, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", "middle")]
    y = _S_TOP + len(SPEAKER) * _S_ROW
    total_off = abs(total - f["share"]) > 1e-9
    parts += [_line(4, y - 12, 326, y - 12, "var(--ea-line)", 1),
              _t(326, y + 6, w["total"].format(s=_num(total, lang)), 11, 600,
                 "var(--ea-loss-text)" if total_off else "var(--ea-ink)", "end")]
    svg = _svg(y + 14, w["alt"], parts)
    if not any(wrong) and not total_off:
        said = _note(w["right"].format(s=_num(total, lang)))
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

# exercise 1: room
_R_HEAD = ("def room(rulebook, question):\n"
           "    if question in rulebook:\n")
_R_TAIL = f'    return "{FALLBACK}"\n'


def _r(fill: str) -> str:
    return _R_HEAD + f"        return {fill}\n" + _R_TAIL


_R_START = _r("...")
_R = _r("rulebook[question]")
_R_ECHO = _r("question")
_R_BOOK = _r("rulebook")
_R_FIRST = _r("list(rulebook.values())[0]")

# the questions and answers of the speaker that the check shows first in exercise 2
SHOWN_SPEAKER = Named("C.SHOWN_SPEAKER", {q: SPEAKER[q] for q in ("你会说中文吗？", "你叫什么名字？", "今天天气怎么样？")})

# exercise 2: agree_share, with the course's own room
_A_HEAD = ("def agree_share(rulebook, speaker):\n"
           "    same = 0\n"
           "    for question in speaker:\n")
_A_TAIL = ("            same = same + 1\n"
           "    return same / len(speaker)\n")


def _a(fill: str) -> str:
    return _A_HEAD + f"        if {fill}:\n" + _A_TAIL


_A_START = _a("...")
_A = _a("room(rulebook, question) == speaker[question]")
_A_KEYS = _a("question in rulebook")
_A_AGAINST = _a("room(rulebook, question) != speaker[question]")
_A_SPEAKER = _a("room(speaker, question) == speaker[question]")

EXERCISES = {
    "room": FunctionBox(
        name="room",
        function="room",
        start=_R_START,
        solution=_R,
        visible=[(RULEBOOK, "你会说中文吗？"), (RULEBOOK, UNKNOWN)],
        hidden=[(RULEBOOK, q) for q in RULEBOOK] + [({"A": "B", "C": "D"}, "C"), ({}, "你好吗？")],
        first=[_DOTS],
        picture=room_picture,
        mistakes=[
            Mistake("echo", wrong=_R_ECHO,
                    en="`{call}` gives {got}, and it should give {want}: your room passes the question itself back. Where in the rule book is the answer that belongs to `question`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kamer geeft de vraag zelf terug. Waar in het regelboek staat het antwoord dat bij `question` hoort?"),
            Mistake("book", wrong=_R_BOOK,
                    en="`{call}` gives {got}, and it should give {want}: your room passes back the whole rule book. Which one value of the book belongs to this question?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kamer geeft het hele regelboek terug. Welke ene waarde uit het boek hoort bij deze vraag?"),
            Mistake("first", wrong=_R_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: your room passes back the first answer of the book, whatever the question. How do you look up the answer to this question?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kamer geeft het eerste antwoord uit het boek terug, wat de vraag ook is. Hoe zoek je het antwoord op deze vraag op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the answer that the rule book gives for `question`: a value of the dictionary `rulebook`.",
                      "nl": "Vervang de `...` door het antwoord dat het regelboek bij `question` geeft: een waarde uit de dictionary `rulebook`."},
            "arguments": {"en": "The check calls `{call}`, with a rule book and a question, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rulebook, question)`?",
                          "nl": "De check roept `{call}` aan, met een regelboek en een vraag, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rulebook, question)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your room pass back the value that `rulebook` has for the key `question`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je kamer de waarde van `rulebook` bij de key `question` terug?"},
            "almost": {"en": "Right for the questions the check shows first. But `{call}` gives {got}, and it should give {want}. Does your room look up every question in the book?",
                       "nl": "Goed voor de vragen die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Zoekt je kamer elke vraag op in het boek?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does the line with the `...` still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel met de `...` nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which answers does your room give, and do you know what they mean?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke antwoorden geeft je kamer, en weet je wat de antwoorden betekenen?"},
        },
    ),
    "agree_share": FunctionBox(
        name="agree_share",
        function="agree_share",
        start=_A_START,
        solution=_A,
        names={"room": room},
        visible=[(RULEBOOK, SHOWN_SPEAKER), (RULEBOOK, {"你好吗？": "我很好，谢谢。"})],
        hidden=[(RULEBOOK, SPEAKER), (RULEBOOK, {q: SPEAKER[q] for q in RULEBOOK}), (RULEBOOK, dict(RULEBOOK)),
                ({}, SPEAKER), ({"你几岁？": "我十岁。"}, {"你几岁？": "我十岁。", "你好吗？": "我很好，谢谢。"})],
        first=[_DOTS],
        picture=agree_share_picture,
        mistakes=[
            Mistake("keys", wrong=_A_KEYS,
                    en="`{call}` gives {got}, and it should give {want}: you count the questions the rule book has, whatever answer it gives. Does the room's answer also match the speaker's?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de vragen die in het regelboek staan, welk antwoord het boek ook geeft. Klopt het antwoord van de kamer ook met het antwoord van de spreker?"),
            Mistake("against", wrong=_A_AGAINST,
                    en="`{call}` gives {got}, and it should give {want}: you count the questions on which the room and the speaker differ. Should the two answers be the same, or different?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de vragen waarbij de kamer en de spreker verschillen. Moeten de twee antwoorden gelijk zijn, of verschillend?"),
            Mistake("speaker", wrong=_A_SPEAKER,
                    en="`{call}` gives {got}, and it should give {want}: you give `room` the speaker's answers as its rule book, so the room always agrees. Which book should the room look in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft `room` de antwoorden van de spreker als regelboek, dus is de kamer het altijd eens. In welk boek moet de kamer kijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a question on which the room gives the speaker's answer: what `room` passes back, compared with `speaker[question]`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een vraag waarbij de kamer het antwoord van de spreker geeft: wat `room` teruggeeft, vergeleken met `speaker[question]`."},
            "arguments": {"en": "The check calls `{call}`, with a rule book and the speaker's questions and answers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rulebook, speaker)`?",
                          "nl": "De check roept `{call}` aan, met een regelboek en de vragen en antwoorden van de spreker, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rulebook, speaker)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count the questions on which what `room` passes back is the same as `speaker[question]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je de vragen waarbij wat `room` teruggeeft gelijk is aan `speaker[question]`?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for every question of the speaker?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elke vraag van de spreker?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return same / len(speaker)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return same / len(speaker)`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: on which questions does the room answer like the speaker, and which questions give it away?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke vragen antwoordt de kamer als de spreker, en welke vragen verraden de kamer?"},
        },
    ),
}

# The lesson is done when these are correct. "reply" is the choice question at the end.
REQUIRED = ["room", "agree_share", "reply"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("room", _R_START, "empty", None),
    ("room", "", "empty", None),
    ("room", _R, "correct", None),
    ("room", _r("rulebook.get(question)"), "correct", None),
    ("room", _r("rulebook[question] + ''"), "correct", None),
    ("room", _R_ECHO, "wrong", "echo"),
    ("room", _R_BOOK, "wrong", "book"),
    ("room", _R_FIRST, "wrong", "first"),
    ("room", _r('"懂。"'), "wrong", None),
    ("room", _r('"会。"'), "almost", None),
    ("room", _r("rulebook[questions]"), "error", None),
    ("room", _R.replace("def room(rulebook, question):", "def room(rulebook):"), "error", "arguments"),
    ("room", _R_HEAD + "        if question == 5:\n            return rulebook[question]\n", "wrong", "unreached"),
    ("room", _R_HEAD + "        answer = rulebook[question]\n", "wrong", "no-return"),
    ("room", _R_HEAD + "        print(rulebook[question])\n", "wrong", "prints"),
    ("room", _R_HEAD + "        extra = ...\n        return rulebook[question]\n" + _R_TAIL, "wrong", "dots-left"),
    ("room", "x = 1\n", "wrong", "no-function"),
    ("agree_share", _A_START, "empty", None),
    ("agree_share", "", "empty", None),
    ("agree_share", _A, "correct", None),
    ("agree_share", _a("speaker[question] == room(rulebook, question)"), "correct", None),
    ("agree_share", _a("room(rulebook, question) == speaker.get(question)"), "correct", None),
    ("agree_share", _A_KEYS, "wrong", "keys"),
    ("agree_share", _A_AGAINST, "wrong", "against"),
    ("agree_share", _A_SPEAKER, "wrong", "speaker"),
    ("agree_share", _a("False"), "wrong", None),
    ("agree_share", _a("room(rulebook, question) == speaker[question] and len(speaker) < 4"), "almost", None),
    ("agree_share", _a("room(rulebook, question) == speakers[question]"), "error", None),
    ("agree_share", _A.replace("def agree_share(rulebook, speaker):", "def agree_share(rulebook):"), "error",
     "arguments"),
    ("agree_share", _A.replace("    return same / len(speaker)\n", "    if same > 99:\n        return same / len(speaker)\n"),
     "wrong", "unreached"),
    ("agree_share", _A.replace("    return same / len(speaker)\n", "    share = same / len(speaker)\n"), "wrong",
     "no-return"),
    ("agree_share", _A.replace("    return same / len(speaker)\n", "    print(same / len(speaker))\n"), "wrong", "prints"),
    ("agree_share", _A.replace("    return same / len(speaker)\n", "    extra = ...\n    return same / len(speaker)\n"),
     "wrong", "dots-left"),
    ("agree_share", "x = 1\n", "wrong", "no-function"),
]
