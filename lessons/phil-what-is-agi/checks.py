# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-what-is-agi: narrow AI, good at some tasks; artificial general intelligence (AGI), which
would match people on most tasks; superintelligence, which would surpass them; tests proposed for AGI, such as Nilsson's
employment test and the coffee test after Wozniak; and the informal word AI-complete. The course gives six systems a
score on six tasks, as a percentage of a skilled person, so 100 is a skilled person's level; the numbers are the
course's own. The learner writes matched, which lists the tasks on which a system reaches a level, and kind, which
calls a system "super" when it reaches twice the level on every task, "general" when it reaches the level on more than
half of the tasks, and "narrow" otherwise. The pictures show the six systems on the six tasks with the learner's
matched, and the six systems with the learner's kind. And a choice: what does it mean that a problem is AI-complete?

Sources, read on 30 November 2026. N. J. Nilsson, "Human-Level Artificial Intelligence? Be Serious!", AI Magazine 26
(4), Winter 2005, 68-75: "I suggest we replace the Turing test by something I will call the “employment test.” To pass
the employment test, AI programs must be able to perform the jobs ordinarily performed by humans. Progress toward
human-level AI could then be measured by the fraction of these jobs that can be acceptably performed by machines.";
"Machines exhibiting true human-level intelligence should be able to do many of the things humans are able to do."
P. Moon, "Three Minutes With Steve Wozniak", PC World, July 2007, Wozniak: "Every one of these robots will kind of do
one thing well, but we never will see a robot that makes a cup of coffee, never."; "You can't program these things,
you have to learn it, and you have to watch how other people make coffee." S. Adams, I. Arel, J. Bach, R. Coop, R.
Furlan, B. Goertzel and others, "Mapping the Landscape of Human-Level Artificial General Intelligence", AI Magazine,
2012: "Steve Wozniak of Apple Computer fame expressed doubt that there would ever be a robot that could walk into an
unfamiliar house and make a cup of coffee"; "Note that the Wozniak Test is a single, special case of Nils Nilsson's
general ”Employment Test” for Human-Level AI". N. Bostrom, "How Long Before Superintelligence?", International Journal
of Futures Studies 2, 1998: "By a “superintelligence” we mean an intellect that is much smarter than the best human
brains in practically every field, including scientific creativity, general wisdom and social skills." OpenAI
Charter, 9 April 2018: "highly autonomous systems that outperform humans at most economically valuable work". S. Legg
and M. Hutter, "A Collection of Definitions of Intelligence", 2007: "Intelligence measures an agent’s ability to
achieve goals in a wide range of environments." The Jargon File, entry AI-complete: "Used to describe problems or
subproblems in AI, to indicate that the solution presupposes a solution to the ‘strong AI problem’ (that is, the
synthesis of a human-level intelligence)."; "Examples of AI-complete problems are ‘The Vision Problem’ (building a
system that can see as well as a human) and ‘The Natural Language Problem’ (building a system that can understand and
speak a natural language as well as a human)." J. C. Mallery, "Thinking About Foreign Policy: Finding an Appropriate
Role for Artificially Intelligent Computers", 1988, credits the term AI-complete to Fanya S. Montalvo, "By analogy to
NP-completeness in complexity theory". The systems, tasks and scores are the course's own example. Every value a
learner's code gives back is shown through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-what-is-agi"
LANGS = ("en", "nl")

# ======== the systems, the tasks and the scores ==========================================================================

# Each system has a score on each task, as a percentage of a skilled person: 100 is a skilled person's level, 200 twice
# that. The numbers are made up to show the idea; the household robot and the superintelligence do not exist.
TASKS = ["chess", "translate", "drive", "cook", "write", "plan"]
LEVEL = 100
CHESS_PROGRAM = {"chess": 400, "translate": 0, "drive": 0, "cook": 0, "write": 0, "plan": 10}
CAR = {"chess": 0, "translate": 0, "drive": 110, "cook": 0, "write": 0, "plan": 40}
CHATBOT = {"chess": 70, "translate": 110, "drive": 0, "cook": 30, "write": 105, "plan": 100}
ROBOT = {"chess": 100, "translate": 100, "drive": 120, "cook": 110, "write": 90, "plan": 100}
PERSON = {"chess": 100, "translate": 100, "drive": 100, "cook": 100, "write": 100, "plan": 100}
SUPER = {"chess": 900, "translate": 300, "drive": 250, "cook": 220, "write": 400, "plan": 500}
SYSTEMS = {"chess program": CHESS_PROGRAM, "self-driving car": CAR, "chatbot": CHATBOT, "household robot": ROBOT,
           "skilled person": PERSON, "superintelligence": SUPER}


def matched(scores, level):
    tasks = []
    for task in scores:
        if scores[task] >= level:
            tasks.append(task)
    return tasks


def kind(scores, level):
    above = 0
    far = 0
    for task in scores:
        if scores[task] >= level:
            above = above + 1
        if scores[task] >= 2 * level:
            far = far + 1
    if far == len(scores):
        return "super"
    if above * 2 > len(scores):
        return "general"
    return "narrow"


def numbers() -> dict:
    return {"matched": {name: matched(s, LEVEL) for name, s in SYSTEMS.items()},
            "kinds": {name: kind(s, LEVEL) for name, s in SYSTEMS.items()},
            "chatbot": len(matched(CHATBOT, LEVEL))}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:450px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "kinds": ["narrow AI", "AGI", "superintelligence"],
        "examples": ["a chess program", "imagined", "imagined"],
        "level": "a skilled person",
        "alt": "Three systems with a bar for each of six tasks: chess, translate, drive, cook, write and plan. A dashed line marks a skilled person's level. Narrow AI: a chess program, far above the line at chess and below it everywhere else. AGI, imagined: around the line on every task. Superintelligence, imagined: far above the line on every task.",
    },
    "nl": {
        "kinds": ["smalle AI", "AGI", "superintelligentie"],
        "examples": ["een schaakprogramma", "bedacht", "bedacht"],
        "level": "een geoefend mens",
        "alt": "Drie systemen met een staaf voor elk van zes taken: schaken, vertalen, rijden, koken, schrijven en plannen. Een gestippelde lijn geeft het niveau van een geoefend mens aan. Smalle AI: een schaakprogramma, ver boven de lijn bij schaken en overal anders eronder. AGI, bedacht: rond de lijn bij elke taak. Superintelligentie, bedacht: ver boven de lijn bij elke taak.",
    },
}

_CAP = 250   # the highest score a bar of the idea picture shows


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    parts, base, unit = [], 100.0, 0.36   # 100 is 36 px
    for k, scores in enumerate([CHESS_PROGRAM, ROBOT, SUPER]):
        x0 = 8 + k * 108
        for j, task in enumerate(TASKS):
            h = min(scores[task], _CAP) * unit
            parts.append(_rect(x0 + 4 + j * 15, base - h, 11, h, "var(--ea-ink-2)", "none", rx=1))
        parts += [_line(x0, base - LEVEL * unit, x0 + 96, base - LEVEL * unit, "var(--ea-ink)", 1, "3 2"),
                  _line(x0, base, x0 + 96, base, "var(--ea-axis)", 1),
                  _t(x0 + 48, base + 16, w["kinds"][k], 10, 600, "var(--ea-ink)", "middle"),
                  _t(x0 + 48, base + 30, w["examples"][k], 8.5, 400, "var(--ea-ink-2)", "middle")]
    parts.append(_t(104, base - LEVEL * unit - 4, w["level"], 8, 400, "var(--ea-ink-2)", "end"))
    return _svg(base + 38, w["alt"], parts)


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
    """The learner's matched, made to give back a list of texts or stop."""
    def mine(scores, level):
        got = fn(dict(scores), level)
        if type(got) is not list or any(type(x) is not str for x in got):
            raise TypeError("not a list of texts")
        return got
    return mine


def _texted(fn):
    """The learner's kind, made to give back a text or stop."""
    def mine(scores, level):
        got = fn(dict(scores), level)
        if type(got) is not str:
            raise TypeError("not a text")
        return got
    return mine


YOURS_TEXT = {
    "en": {
        "matched": {
            "title": "Your matched() for six systems",
            "intro": "Each row is one of the course's six systems, with its score on each task: 100 is a skilled person's level. A filled cell is a task in the list your `matched` gives with `level` 100; on the right, how many tasks that is.",
            "none": "Your `matched` does not give back a list of texts yet, such as `[\"chess\"]`. The picture appears when it does.",
            "right": "Right: your `matched` finds the tasks at a skilled person's level. The chess program and the car each reach one, the chatbot three of six, the household robot five, the person and the superintelligence all six. Narrow systems have short lists; a general one would have a long list.",
            "off": "A purple cell differs from the course: dashed is a task missing from your list, solid one that should not be in it. Does your `matched` add each task whose score is at least `level`, 100 included?",
        },
        "kind": {
            "title": "Your kind() for six systems",
            "intro": "Each row is one of the course's six systems. A cell is lightly filled where the score is at least 100, a skilled person's level, and solid where it is at least 200. On the right, what your `kind` gives with `level` 100.",
            "none": "Your `kind` does not give back a text yet, such as `\"narrow\"`. The picture appears when it does.",
            "right": "Right: by the course's rule, the household robot and the person are general, the superintelligence is super, and the other three are narrow. The chatbot reaches the level on three of six tasks, exactly half: with one task more, it would be general. Where the line lies is a choice.",
            "off": "A purple label differs from the course. Does your `kind` give \"general\" when the system reaches the level on more than half of its tasks?",
        },
        "names": {"chess program": "chess program", "self-driving car": "self-driving car", "chatbot": "chatbot",
                  "household robot": "household robot", "skilled person": "skilled person",
                  "superintelligence": "superintelligence"},
        "tasks": ["chess", "translate", "drive", "cook", "write", "plan"],
        "count": "{n}",
        "head_kind": "kind()",
        "alt_matched": "Six systems on six tasks, with the tasks your matched lists: {rows}.",
        "alt_kind": "Six systems with what your kind gives: {rows}.",
    },
    "nl": {
        "matched": {
            "title": "Jouw matched() voor zes systemen",
            "intro": "Elke rij is een van de zes systemen van de course, met de score bij elke taak: 100 is het niveau van een geoefend mens. Een gevuld vakje is een taak in de lijst die je `matched` geeft met `level` 100; rechts het aantal taken.",
            "none": "Je `matched` geeft nog geen lijst met teksten terug, zoals `[\"chess\"]`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: je `matched` vindt de taken op het niveau van een geoefend mens. Het schaakprogramma en de auto halen er elk één, de chatbot drie van de zes, de huishoudrobot vijf, de mens en de superintelligentie alle zes. Smalle systemen hebben korte lijsten; een algemeen systeem zou een lange lijst hebben.",
            "off": "Een paars vakje verschilt van de course: gestippeld is een taak die in je lijst ontbreekt, dicht een taak die er niet in hoort. Voegt je `matched` elke taak toe met een score van minstens `level`, 100 ook?",
        },
        "kind": {
            "title": "Jouw kind() voor zes systemen",
            "intro": "Elke rij is een van de zes systemen van de course. Een vakje is licht gevuld bij een score van minstens 100, het niveau van een geoefend mens, en helemaal gevuld bij minstens 200. Rechts wat je `kind` geeft met `level` 100.",
            "none": "Je `kind` geeft nog geen tekst terug, zoals `\"narrow\"`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: volgens de regel van de course zijn de huishoudrobot en de mens algemeen, is de superintelligentie super, en zijn de andere drie smal. De chatbot haalt het niveau bij drie van de zes taken, precies de helft: met één taak meer zou de chatbot algemeen zijn. De plek van de lijn is een keuze.",
            "off": "Een paars label verschilt van de course. Geeft je `kind` de tekst \"general\" als het systeem het niveau haalt bij meer dan de helft van de taken?",
        },
        "names": {"chess program": "schaakprogramma", "self-driving car": "zelfrijdende auto", "chatbot": "chatbot",
                  "household robot": "huishoudrobot", "skilled person": "geoefend mens",
                  "superintelligence": "superintelligentie"},
        "tasks": ["schaken", "vertalen", "rijden", "koken", "schrijven", "plannen"],
        "count": "{n}",
        "head_kind": "kind()",
        "alt_matched": "Zes systemen bij zes taken, met de taken die je matched noemt: {rows}.",
        "alt_kind": "Zes systemen met wat je kind geeft: {rows}.",
    },
}

_X0, _CW, _RH = 96.0, 34.0, 20.0   # the first cell, the width of a cell and the height of a row


def _short(text_: str, n: int) -> str:
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def matched_svg(got: dict, w: dict) -> tuple:
    """The six systems on the six tasks: each cell with its score, filled when the task is in the learner's list for the
    system; a cell that differs from the course's list is purple. Gives the svg and the number of cells that differ."""
    parts, off, rows = [], 0, []
    for j, label in enumerate(w["tasks"]):
        parts.append(_t(_X0 + j * _CW + _CW / 2, 10 if j % 2 == 0 else 21, label, 8, 600, "var(--ea-ink)", "middle"))
    for i, (name, scores) in enumerate(SYSTEMS.items()):
        y = 28 + i * _RH
        mine, course = got[name], matched(scores, LEVEL)
        parts.append(_t(8, y + 12, w["names"][name], 8.5, 400, "var(--ea-ink)"))
        for j, task in enumerate(TASKS):
            x = _X0 + j * _CW
            inside, should = task in mine, task in course
            if inside and should:
                parts += [_rect(x + 2, y + 1, _CW - 4, _RH - 4, "var(--ea-data-wash)", "var(--ea-data)"),
                          _t(x + _CW / 2, y + 12, str(scores[task]), 8, 400, "var(--ea-data-text)", "middle")]
            elif inside or should:
                off += 1
                parts += [_rect(x + 2, y + 1, _CW - 4, _RH - 4, "var(--ea-page)", "var(--ea-loss)", "" if inside else "3 2"),
                          _t(x + _CW / 2, y + 12, str(scores[task]), 8, 400, "var(--ea-loss-text)", "middle")]
            else:
                parts.append(_t(x + _CW / 2, y + 12, str(scores[task]), 8, 400, "var(--ea-ink-3)", "middle"))
        extra = [t for t in mine if t not in TASKS]
        off += len(extra) + (len(mine) != len(set(mine)))
        n = len(mine)
        parts.append(_t(322, y + 12, _short(w["count"].format(n=n), 5), 9, 600,
                        "var(--ea-loss-text)" if n != len(course) else "var(--ea-ink)", "end"))
        rows.append(f'{w["names"][name]}: {", ".join(mine) if mine else "-"}')
    return _svg(28 + len(SYSTEMS) * _RH + 4, w["alt_matched"].format(rows="; ".join(rows)), parts), off


def kind_svg(got: dict, w: dict) -> tuple:
    """The six systems: a cell for each task, lightly filled from the level and solid from twice the level, and the learner's
    kind as a chip; a chip that differs from the course's kind is purple. Gives the svg and the number of chips that
    differ."""
    parts, off, rows = [_t(318, 12, w["head_kind"], 8.5, 600, "var(--ea-ink-2)", "end")], 0, []
    for i, (name, scores) in enumerate(SYSTEMS.items()):
        y = 20 + i * 24
        parts.append(_t(8, y + 13, w["names"][name], 8.5, 400, "var(--ea-ink)"))
        for j, task in enumerate(TASKS):
            x = 104 + j * 18
            if scores[task] >= 2 * LEVEL:
                parts.append(_rect(x, y + 3, 14, 14, "var(--ea-data)", "var(--ea-data)", rx=2))
            elif scores[task] >= LEVEL:
                parts.append(_rect(x, y + 3, 14, 14, "var(--ea-data-wash)", "var(--ea-data)", rx=2))
            else:
                parts.append(_rect(x, y + 3, 14, 14, "none", "var(--ea-line)", rx=2))
        mine, course = got[name], kind(scores, LEVEL)
        bad = mine != course
        off += bad
        label = _short(mine, 13)
        parts += [_rect(230, y + 1, 90, 18, "var(--ea-page)" if bad else "var(--ea-data-wash)",
                        "var(--ea-loss)" if bad else "var(--ea-data)", "3 2" if bad else ""),
                  _t(275, y + 14, label, 9, 400, "var(--ea-loss-text)" if bad else "var(--ea-data-text)", "middle", _MONO)]
        rows.append(f'{w["names"][name]}: {mine}')
    return _svg(20 + len(SYSTEMS) * 24 + 4, w["alt_kind"].format(rows="; ".join(rows)), parts), off


def matched_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["matched"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: {name: _listed(fn)(s, LEVEL) for name, s in SYSTEMS.items()})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = matched_svg(got, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def kind_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["kind"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: {name: _texted(fn)(s, LEVEL) for name, s in SYSTEMS.items()})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = kind_svg(got, words)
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

# exercise 1: matched
_M_HEAD = ("def matched(scores, level):\n"
           "    tasks = []\n"
           "    for task in scores:\n")
_M_TAIL = ("            tasks.append(task)\n"
           "    return tasks\n")


def _ma(fill: str) -> str:
    return _M_HEAD + f"        if {fill}:\n" + _M_TAIL


_M_START = _ma("...")
_M = _ma("scores[task] >= level")
_M_STRICT = _ma("scores[task] > level")
_M_BELOW = _ma("scores[task] < level")
_M_FAR = _ma("scores[task] >= 2 * level")

# exercise 2: kind
_K_HEAD = ("def kind(scores, level):\n"
           "    above = 0\n"
           "    far = 0\n"
           "    for task in scores:\n"
           "        if scores[task] >= level:\n"
           "            above = above + 1\n"
           "        if scores[task] >= 2 * level:\n"
           "            far = far + 1\n"
           "    if far == len(scores):\n"
           "        return \"super\"\n")
_K_TAIL = ("        return \"general\"\n"
           "    return \"narrow\"\n")


def _ki(fill: str) -> str:
    return _K_HEAD + f"    if {fill}:\n" + _K_TAIL


_K_START = _ki("...")
_K = _ki("above * 2 > len(scores)")
_K_ANY = _ki("above > 0")
_K_ALL = _ki("above == len(scores)")
_K_HALF = _ki("above * 2 >= len(scores)")


class NamedDict(dict):
    """A dictionary of the lesson's, written in the check's messages by its name."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


_CHESS_PROGRAM, _CAR, _CHATBOT = NamedDict(CHESS_PROGRAM, "CHESS_PROGRAM"), NamedDict(CAR, "CAR"), NamedDict(CHATBOT, "CHATBOT")
_ROBOT, _PERSON, _SUPER = NamedDict(ROBOT, "ROBOT"), NamedDict(PERSON, "PERSON"), NamedDict(SUPER, "SUPER")

EXERCISES = {
    "matched": FunctionBox(
        name="matched",
        function="matched",
        start=_M_START,
        solution=_M,
        visible=[(_CHESS_PROGRAM, 100), (_CHATBOT, 100)],
        hidden=[(_CAR, 100), (_ROBOT, 100), (_PERSON, 100), (_SUPER, 100), (_SUPER, 300), (_CHATBOT, 50), ({}, 100),
                ({"see": 80, "hear": 120, "walk": 95}, 90), ({"chess": 100}, 100)],
        first=[_DOTS],
        picture=matched_picture,
        mistakes=[
            Mistake("strict", wrong=_M_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: your `matched` leaves out a task with a score exactly at `level`. Does a skilled person's own level count as reaching it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `matched` laat een taak weg met een score van precies `level`. Telt het niveau van een geoefend mens zelf mee?"),
            Mistake("below", wrong=_M_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your `matched` lists the tasks below `level`. Which tasks does a system reach the level on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `matched` noemt de taken onder `level`. Bij welke taken haalt een systeem het niveau?"),
            Mistake("far", wrong=_M_FAR,
                    en="`{call}` gives {got}, and it should give {want}: your `matched` asks for twice the level. What score is enough to match a skilled person?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `matched` vraagt om twee keer het niveau. Welke score is genoeg om een geoefend mens bij te houden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a task to go into the list: the system's score on this task is at least `level`.",
                      "nl": "Vervang de `...` door de voorwaarde waaronder een taak in de lijst komt: de score van het systeem bij deze taak is minstens `level`."},
            "arguments": {"en": "The check calls `{call}`, with a dictionary of scores and a level, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(scores, level)`?",
                          "nl": "De check roept `{call}` aan, met een dictionary met scores en een niveau, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(scores, level)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `matched` add each task whose score is at least `level`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Voegt je `matched` elke taak toe met een score van minstens `level`?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your `matched` work for any dictionary and any level?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je `matched` voor elke dictionary en elk niveau?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return tasks`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return tasks`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which systems have a short list, and which a long one?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke systemen hebben een korte lijst, en welke een lange?"},
        },
    ),
    "kind": FunctionBox(
        name="kind",
        function="kind",
        start=_K_START,
        solution=_K,
        visible=[(_CHATBOT, 100), (_ROBOT, 100)],
        hidden=[(_CHESS_PROGRAM, 100), (_CAR, 100), (_PERSON, 100), (_SUPER, 100), (_CHATBOT, 50), (_PERSON, 50),
                (_ROBOT, 110), ({"see": 80, "hear": 120, "walk": 95}, 90), ({"chess": 100}, 100), ({"chess": 90}, 100)],
        first=[_DOTS],
        picture=kind_picture,
        mistakes=[
            Mistake("any", wrong=_K_ANY,
                    en="`{call}` gives {got}, and it should give {want}: your `kind` calls a system general as soon as it reaches the level on one task. On how many of its tasks should a general system reach it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `kind` noemt een systeem algemeen zodra het systeem het niveau bij één taak haalt. Bij hoeveel van de taken hoort een algemeen systeem het niveau te halen?"),
            Mistake("all", wrong=_K_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `kind` asks for every task. Is more than half not enough?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `kind` vraagt om elke taak. Is meer dan de helft niet genoeg?"),
            Mistake("half", wrong=_K_HALF,
                    en="`{call}` gives {got}, and it should give {want}: your `kind` already calls exactly half general. Is half of the tasks more than half?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `kind` noemt precies de helft al algemeen. Is de helft van de taken meer dan de helft?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for \"general\": the system reaches the level on more than half of its tasks.",
                      "nl": "Vervang de `...` door de voorwaarde voor \"general\": het systeem haalt het niveau bij meer dan de helft van de taken."},
            "arguments": {"en": "The check calls `{call}`, with a dictionary of scores and a level, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(scores, level)`?",
                          "nl": "De check roept `{call}` aan, met een dictionary met scores en een niveau, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(scores, level)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `kind` give \"general\" when `above` is more than half of the number of tasks?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je `kind` de tekst \"general\" als `above` meer is dan de helft van het aantal taken?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your `kind` work for any number of tasks?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je `kind` voor elk aantal taken?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return \"narrow\"`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return \"narrow\"`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how close is the chatbot to the line, and who drew that line?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe dicht zit de chatbot bij de lijn, en wie koos waar de lijn ligt?"},
        },
    ),
}

# The lesson is done when these are correct. "complete" is the choice question at the end.
REQUIRED = ["matched", "kind", "complete"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("matched", _M_START, "empty", None),
    ("matched", "", "empty", None),
    ("matched", _M, "correct", None),
    ("matched", _ma("level <= scores[task]"), "correct", None),
    ("matched", _ma("not scores[task] < level"), "correct", None),
    ("matched", _ma("scores[task] - level >= 0"), "correct", None),
    ("matched", _M_STRICT, "wrong", "strict"),
    ("matched", _M_BELOW, "wrong", "below"),
    ("matched", _M_FAR, "wrong", "far"),
    ("matched", _ma("scores[task] >= 100"), "almost", None),
    ("matched", _ma("scores[task] != 0"), "wrong", None),
    ("matched", _ma("scores[tasks] >= level"), "error", None),
    ("matched", _M.replace("def matched(scores, level):", "def matched(scores):"), "error", "arguments"),
    ("matched", _M.replace("    return tasks\n", "    if tasks == 0:\n        return tasks\n"), "wrong", "unreached"),
    ("matched", _M.replace("    return tasks\n", "    result = tasks\n"), "wrong", "no-return"),
    ("matched", _M.replace("    return tasks\n", "    print(tasks)\n"), "wrong", "prints"),
    ("matched", _M.replace("    return tasks\n", "    extra = ...\n    return tasks\n"), "wrong", "dots-left"),
    ("matched", "x = 1\n", "wrong", "no-function"),
    ("kind", _K_START, "empty", None),
    ("kind", "", "empty", None),
    ("kind", _K, "correct", None),
    ("kind", _ki("above > len(scores) / 2"), "correct", None),
    ("kind", _ki("len(scores) < 2 * above"), "correct", None),
    ("kind", _ki("above > len(scores) - above"), "correct", None),
    ("kind", _K_ANY, "wrong", "any"),
    ("kind", _K_ALL, "wrong", "all"),
    ("kind", _K_HALF, "wrong", "half"),
    ("kind", _ki("above > 3"), "almost", None),
    ("kind", _ki("far > 0"), "wrong", None),
    ("kind", _ki("above * 2 > len(score)"), "error", None),
    ("kind", _K.replace("def kind(scores, level):", "def kind(scores):"), "error", "arguments"),
    ("kind", _K.replace("    return \"narrow\"\n", "    if above == -1:\n        return \"narrow\"\n"), "wrong", "unreached"),
    ("kind", _K.replace("return \"super\"", "result = \"super\"").replace("return \"general\"", "result = \"general\"")
     .replace("return \"narrow\"", "result = \"narrow\""), "wrong", "no-return"),
    ("kind", _K.replace("    return \"narrow\"\n", "    print(\"narrow\")\n"), "wrong", "prints"),
    ("kind", _K.replace("    return \"narrow\"\n", "    extra = ...\n    return \"narrow\"\n"), "wrong", "dots-left"),
    ("kind", "x = 1\n", "wrong", "no-function"),
]
