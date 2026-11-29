# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-defining-ai-systems: what counts as an AI system in standards and law. The OECD's
definition (2019, updated in 2023) and the AI Act's, which follows it almost word for word: a machine-based system,
designed to operate with varying levels of autonomy, that may adapt after deployment, and that infers from the input
it receives how to generate outputs such as predictions, content, recommendations or decisions. Systems based on
rules defined solely by people fall outside; the capability to infer is the key part. The learner writes counts, the
definition as a function on a course-made table of six systems, in which adapting is a may and not a must; and agree,
the count with which a thermostat finds its own threshold in a log of 12 mornings, so that it infers the 19 °C that
another thermostat got from a person. The pictures show the six systems against the parts of the definition, the
learner's verdicts, and the thermostat's days and counts for each threshold. And a choice: whether a credit tool
that no longer changes after deployment counts.

Sources, read on 29 November 2026: OECD.AI, the explanation of the updated definition (29 November 2023): the
update of the definition in the OECD AI Principles of 22 May 2019, with "infers,
from the input it receives" and "content" added, "physical" for "real", explicit or implicit objectives, and
adaptiveness after deployment; the AI Act Service Desk of the European Commission, Article 3(1) of Regulation (EU)
2024/1689 and recital 12 (rules defined solely by natural persons to automatically execute operations fall outside,
"A key characteristic of AI systems is their capability to infer", machine learning approaches and logic- and
knowledge-based approaches); artificialintelligenceact.eu, the Dutch text of recital 12; Covington, Inside Privacy
(4 June 2025), on the Commission's guidelines on the definition of an AI system of February 2025 (groups that may
fall outside, such as basic data processing, classical heuristics, mathematical optimization and simple prediction
systems). The table of six systems and the log of 12 mornings are the course's own. Every value a learner's code
gives back is shown through html.escape."""
import ast
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-defining-ai-systems"
LANGS = ("en", "nl")

# ======== the table of systems ============================================================================================

# Six systems, made up by the course, with the three parts of the definition that tell them apart: machine-based,
# infers from its input how to produce its output, and adapts after it is put into use. Every machine in the table
# works with some autonomy and has outputs that reach the world, so those parts hold for all of them.
SYSTEMS = {
    "thermostat": {"machine": True, "infers": False, "adapts": False},    # on below 19 °C; a person set the 19
    "spreadsheet": {"machine": True, "infers": False, "adapts": False},   # adds up a column of numbers
    "spam_filter": {"machine": True, "infers": True, "adapts": False},    # learned from labeled mail; fixed in use
    "chatbot": {"machine": True, "infers": True, "adapts": False},        # generates text; weights fixed in use
    "music_app": {"machine": True, "infers": True, "adapts": True},       # keeps learning from the songs you skip
    "radiologist": {"machine": False, "infers": True, "adapts": True},    # a person who reads scans
}
PARTS = ["machine", "infers", "adapts"]


def counts(system):
    """The definition in short: a machine that infers. Adapting after it is put into use is a may, not a must."""
    return system["machine"] and system["infers"]


# ======== the thermostat that infers ======================================================================================

# A log of 12 mornings, made up by the course: the temperature in the room in °C, and whether a person switched the
# heating on by hand that day.
TEMPS = [12, 14, 15, 16, 17, 17, 18, 19, 20, 21, 22, 23]
ONS = [True, True, True, True, True, False, True, False, False, False, False, False]
SET_BY_A_PERSON = 19                 # the threshold a person set for the other thermostat
THRESHOLDS = list(range(13, 25))     # the thresholds the thermostat that infers tries


def switch(temp):
    """The thermostat with a rule a person set: on below 19 °C."""
    return temp < SET_BY_A_PERSON


def agree(temps, ons, threshold):
    """On how many days the rule "on below the threshold" does what the person did."""
    right = 0
    for i in range(len(temps)):
        on = temps[i] < threshold
        if on == ons[i]:
            right = right + 1
    return right


def fit(temps, ons, count=agree):
    """The thermostat that infers: the threshold on which the most days agree, the lowest one on a tie."""
    best, most = None, None
    for t in THRESHOLDS:
        n = count(list(temps), list(ons), t)
        if most is None or n > most:
            best, most = t, n
    return best


def numbers() -> dict:
    found = fit(TEMPS, ONS)
    return {"counting": [name for name in SYSTEMS if counts(SYSTEMS[name])],
            "agrees": [agree(TEMPS, ONS, t) for t in THRESHOLDS], "found": found, "most": agree(TEMPS, ONS, found),
            "days": len(TEMPS), "on_days": sum(ONS),
            "wrong_days": [i for i in range(len(TEMPS)) if (TEMPS[i] < found) != ONS[i]],
            "same_as_switch": all(switch(t) == (t < found) for t in range(0, 40))}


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


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "var(--ea-page)", width: float = 1.2,
         dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


SYSTEM_NAMES = {
    "en": {"thermostat": "thermostat", "spreadsheet": "spreadsheet", "spam_filter": "spam filter",
           "chatbot": "chatbot", "music_app": "music app", "radiologist": "radiologist"},
    "nl": {"thermostat": "thermostaat", "spreadsheet": "spreadsheet", "spam_filter": "spamfilter",
           "chatbot": "chatbot", "music_app": "muziekapp", "radiologist": "radioloog"},
}

IDEA_TEXT = {
    "en": {
        "machine": "machine", "infers": "infers", "adapts": "adapts", "counts": "AI system?",
        "must": "must", "may": "may",
        "yes": "yes", "no": "no",
        "note": "adapting is a may, not a must",
        "alt": "A table with a row for each of six systems: a thermostat, a spreadsheet, a spam filter, a chatbot, a music app and a radiologist. The columns are three parts of the definition: machine-based and infers, which must hold, and adapts after it is put into use, which only may. The last column says whether the system is an AI system: yes for the spam filter, the chatbot and the music app, no for the thermostat and the spreadsheet, which infer nothing, and no for the radiologist, a person.",
    },
    "nl": {
        "machine": "machine", "infers": "afleiden", "adapts": "aanpassen", "counts": "AI-systeem?",
        "must": "moet", "may": "mag",
        "yes": "ja", "no": "nee",
        "note": "zich aanpassen mag, maar hoeft niet",
        "alt": "Een tabel met een rij voor elk van zes systemen: een thermostaat, een spreadsheet, een spamfilter, een chatbot, een muziekapp en een radioloog. De kolommen zijn drie delen van de definitie: een machine zijn en afleiden, wat moet, en zich na het inzetten aanpassen, wat alleen mag. De laatste kolom zegt of het systeem een AI-systeem is: ja voor het spamfilter, de chatbot en de muziekapp, nee voor de thermostaat en de spreadsheet, omdat deze twee niets afleiden, en nee voor de radioloog, een mens.",
    },
}

# the table: a column of names, then three parts of the definition and the verdict
_T_MACHINE, _T_INFERS, _T_ADAPTS, _T_VERDICT = 130, 180, 234, 296
_T_TOP, _T_ROW = 58, 22


def _ty(i: int) -> float:
    return _T_TOP + i * _T_ROW


def _table(lang: str, verdict_head: str, verdicts: list, wrong: list) -> list:
    """The parts of the table that the idea and the learner's picture share, with one verdict per system."""
    w = IDEA_TEXT[lang]
    last = _ty(len(SYSTEMS) - 1)
    parts = [_rect(_T_ADAPTS - 31, 4, 62, last + 12 - 4, "none", "var(--ea-ink-3)", "3 3")]
    heads = ((_T_MACHINE, w["machine"], w["must"]), (_T_INFERS, w["infers"], w["must"]),
             (_T_ADAPTS, w["adapts"], w["may"]), (_T_VERDICT, verdict_head, ""))
    for x, top, sub in heads:
        parts.append(_t(x, 18, top, 10, 600, "var(--ea-ink)", "middle"))
        if sub:
            parts.append(_t(x, 31, sub, 9.5, 400, "var(--ea-ink-2)", "middle"))
    parts.append(_line(4, 39, 326, 39, "var(--ea-line)", 1))
    for i, name in enumerate(SYSTEMS):
        y = _ty(i)
        parts.append(_t(4, y + 4, SYSTEM_NAMES[lang][name], 11, 400, "var(--ea-ink)"))
        for x, part in ((_T_MACHINE, "machine"), (_T_INFERS, "infers"), (_T_ADAPTS, "adapts")):
            held = SYSTEMS[name][part]
            color = "var(--ea-ink-3)" if not held else "var(--ea-ink-2)" if part == "adapts" else "var(--ea-ink)"
            parts.append(_t(x, y + 4, "✓" if held else "–", 12, 600 if held else 400, color, "middle"))
        said = w["yes"] if verdicts[i] else w["no"]
        if wrong[i]:
            parts += [_rect(_T_VERDICT - 19, y - 9, 38, 18, "none", "var(--ea-loss)", "2 2"),
                      _t(_T_VERDICT, y + 4, said, 10.5, 600, "var(--ea-loss-text)", "middle")]
        else:
            parts.append(_t(_T_VERDICT, y + 4, said, 10.5, 600 if verdicts[i] else 400,
                            "var(--ea-ink)" if verdicts[i] else "var(--ea-ink-2)", "middle"))
    return parts


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    verdicts = [counts(SYSTEMS[name]) for name in SYSTEMS]
    parts = _table(lang, w["counts"], verdicts, [False] * len(SYSTEMS))
    parts.append(_t(_T_ADAPTS, _ty(len(SYSTEMS)) + 2, w["note"], 10, 400, "var(--ea-ink-2)", "middle"))
    return _svg(_ty(len(SYSTEMS)) + 10, w["alt"], parts)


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


def _count(x) -> bool:
    """A whole number of days from 0 up to a million, also as a float such as 3.0; not True or False."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and 0 <= x <= 1e6 and x == int(x)


YOURS_TEXT = {
    "en": {
        "counts": {
            "title": "Your definition",
            "intro": "Your `counts` on the course's six systems: which parts of the definition each one has, and what your function says.",
            "none": "Your `counts` does not give back `True` or `False` for every system yet: the picture appears when it does.",
            "right": "Your function says yes for {n} of the 6 systems: the machines that infer, whether they adapt or not. The radiologist infers too, but is a person.",
            "off": "A purple verdict differs from the course's. Which parts of the definition must hold, and which one only may?",
            "yours": "yours",
            "alt": "A table with a row for each of six systems and three parts of the definition: machine-based, infers and adapts. The last column says what your function counts as an AI system; a purple verdict differs from the course's.",
        },
        "agree": {
            "title": "Your thermostat that infers",
            "intro": "Your `agree` on the log of 12 mornings. At the top, each day at its temperature: a full dot when the heating was switched on by hand, an open dot when it stayed off. Below, a bar for each threshold, at the place where it switches, as high as the number of days your `agree` counts. The orange line is the threshold with the most days, the one the thermostat keeps.",
            "none": "Your `agree` does not give back a whole number of days for every threshold yet: the picture appears when it does.",
            "right": "Your thermostat finds {t} °C in the log, with {n} of the 12 days in agreement: the threshold that a person set for the other thermostat. The dashed ring marks the one day on which even this threshold disagrees with the log.",
            "off": "A purple bar is a count that differs from the course's. Do you count the days on which `on` is the same as `ons[i]`?",
            "on": "on", "off_row": "off",
            "below": "on below {t} °C",
            "days": "days that agree, for each threshold",
            "alt": "Twelve dots on a temperature scale from 11 to 24 °C, one for each morning in the log: a row of full dots for days when the heating was switched on by hand, and a row of open dots for days when it stayed off. Below them, a bar for each threshold from 13 to 24 °C, as high as the number of days your function counts. An orange dashed line marks the threshold with the most days.",
        },
    },
    "nl": {
        "counts": {
            "title": "Jouw definitie",
            "intro": "Jouw `counts` op de zes systemen van de course: welke delen van de definitie elk systeem heeft, en wat je functie zegt.",
            "none": "Je `counts` geeft nog niet voor elk systeem `True` of `False` terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je functie zegt ja bij {n} van de 6 systemen: de machines die afleiden, met of zonder aanpassen. De radioloog leidt ook af, maar is een mens.",
            "off": "Een paars antwoord verschilt van het antwoord van de course. Welke delen van de definitie moeten kloppen, en welk deel mag alleen?",
            "yours": "jij",
            "alt": "Een tabel met een rij voor elk van zes systemen en drie delen van de definitie: een machine zijn, afleiden en zich aanpassen. De laatste kolom zegt wat je functie als AI-systeem telt; een paars antwoord verschilt van het antwoord van de course.",
        },
        "agree": {
            "title": "Jouw thermostaat die afleidt",
            "intro": "Jouw `agree` op het logboek van 12 ochtenden. Bovenaan elke dag bij de temperatuur: een volle stip als de verwarming met de hand aan ging, een open stip als de verwarming uit bleef. Daaronder een balk voor elke drempel, op de plek waar de drempel schakelt, zo hoog als het aantal dagen dat je `agree` telt. De oranje lijn is de drempel met de meeste dagen: de drempel die de thermostaat houdt.",
            "none": "Je `agree` geeft nog niet voor elke drempel een heel aantal dagen terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je thermostaat vindt {t} °C in het logboek, met {n} van de 12 dagen die kloppen: dezelfde drempel die iemand voor de andere thermostaat instelde. De gestippelde ring geeft de ene dag aan waarop zelfs deze drempel niet met het logboek klopt.",
            "off": "Een paarse balk is een telling die verschilt van de telling van de course. Tel je de dagen waarop `on` gelijk is aan `ons[i]`?",
            "on": "aan", "off_row": "uit",
            "below": "aan onder {t} °C",
            "days": "dagen die kloppen, per drempel",
            "alt": "Twaalf stippen op een temperatuurschaal van 11 tot 24 °C, een voor elke ochtend in het logboek: een rij volle stippen voor dagen waarop de verwarming met de hand aan ging, en een rij open stippen voor dagen waarop de verwarming uit bleef. Daaronder een balk voor elke drempel van 13 tot 24 °C, zo hoog als het aantal dagen dat je functie telt. Een oranje gestippelde lijn geeft de drempel met de meeste dagen aan.",
        },
    },
}


def counts_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["counts"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(dict(SYSTEMS[name])) for name in SYSTEMS])
    if type(got) is not list or not all(type(v) is bool for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = [counts(SYSTEMS[name]) for name in SYSTEMS]
    wrong = [a != b for a, b in zip(got, course)]
    svg = _svg(_ty(len(SYSTEMS)) - 6, w["alt"], _table(lang, w["yours"], got, wrong))
    said = _note(w["right"].format(n=sum(course))) if not any(wrong) else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# the thermostat picture: 11 to 24 °C from left to right
_AX0, _AX1, _T_LO, _T_HI = 40, 300, 11, 24
_ROW_ON, _ROW_OFF, _AXIS = 36, 58, 72
_BASE, _PER_DAY = 178, 6


def _ax(temp: float) -> float:
    return _AX0 + (min(max(temp, _T_LO), _T_HI) - _T_LO) * (_AX1 - _AX0) / (_T_HI - _T_LO)


def agree_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["agree"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(list(TEMPS), list(ONS), t) for t in THRESHOLDS])
    if type(got) is not list or not all(_count(v) for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    mine = [int(v) for v in got]
    f = numbers()
    found = THRESHOLDS[mine.index(max(mine))]
    x = _ax(found - 0.5)
    anchor = "start" if x < 180 else "end"
    parts = [_t(4, _ROW_ON + 4, w["on"], 10, 400, "var(--ea-ink-2)"),
             _t(4, _ROW_OFF + 4, w["off_row"], 10, 400, "var(--ea-ink-2)"),
             _line(_AX0, _AXIS, _AX1, _AXIS, "var(--ea-ink-3)", 1),
             _line(_AX0, _BASE, _AX1, _BASE, "var(--ea-ink-3)", 1),
             _t(_AX1, _BASE + 14, w["days"], 10, 400, "var(--ea-ink-2)", "end")]
    for temp in range(12, 25, 2):
        parts += [_line(_ax(temp), _AXIS - 3, _ax(temp), _AXIS + 3, "var(--ea-ink-3)", 1),
                  _t(_ax(temp), _AXIS + 14, str(temp), 10, 400, "var(--ea-ink-2)", "middle")]
    parts.append(_t(_AX1 + 10, _AXIS + 14, "°C", 10, 400, "var(--ea-ink-2)"))
    scale = min(_PER_DAY, (_BASE - _AXIS - 30) / max(max(mine), 1))
    for t, n, want in zip(THRESHOLDS, mine, f["agrees"]):
        same = n == want
        fill = "var(--ea-loss)" if not same else "var(--ea-param)" if t == found else "var(--ea-ink-3)"
        parts.append(_rect(_ax(t - 0.5) - 7, _BASE - n * scale, 14, n * scale, fill))
        if t == found:
            parts.append(_t(_ax(t - 0.5), _BASE - n * scale - 4, str(n), 10, 600,
                            "var(--ea-param-text)" if same else "var(--ea-loss-text)", "middle"))
    parts += [_line(x, 22, x, _AXIS + 4, "var(--ea-param)", 1.6, "4 3"),
              _t(x + (5 if anchor == "start" else -5), 16, w["below"].format(t=found), 10, 600, "var(--ea-param-text)",
                 anchor)]
    for i, (temp, on) in enumerate(zip(TEMPS, ONS)):
        y = _ROW_ON if on else _ROW_OFF
        parts.append(_dot(_ax(temp), y, 5, "var(--ea-ink)" if on else "var(--ea-page)", "var(--ea-ink)", 1.4))
        if (temp < found) != on:
            parts.append(_dot(_ax(temp), y, 9, "none", "var(--ea-loss)", 1.2, "2 2"))
    svg = _svg(_BASE + 20, w["alt"], parts)
    if mine == f["agrees"]:
        said = _note(w["right"].format(t=found, n=max(mine)))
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

# the two systems the check shows first: a spam filter that does not change once in use, and a radiologist
SHOWN_FILTER = {"machine": True, "infers": True, "adapts": False}
SHOWN_PERSON = {"machine": False, "infers": True, "adapts": True}

# exercise 1: counts
_S_HEAD = "def counts(system):\n"


def _s(fill: str) -> str:
    return _S_HEAD + f"    return {fill}\n"


_S_START = _s("...")
_S = _s('system["machine"] and system["infers"]')
_S_ADAPTS = _s('system["machine"] and system["infers"] and system["adapts"]')
_S_EITHER = _s('system["machine"] or system["infers"]')
_S_PERSON = _s('system["infers"]')

# the days the check shows first
SHOWN_TEMPS = [16, 18, 20]
SHOWN_ONS = [True, True, False]

# exercise 2: agree
_A_HEAD = ("def agree(temps, ons, threshold):\n"
           "    right = 0\n"
           "    for i in range(len(temps)):\n"
           "        on = temps[i] < threshold\n")
_A_TAIL = ("            right = right + 1\n"
           "    return right\n")


def _a(fill: str) -> str:
    return _A_HEAD + f"        if {fill}:\n" + _A_TAIL


_A_START = _a("...")
_A = _a("on == ons[i]")
_A_ON = _a("on")
_A_ONS = _a("ons[i]")
_A_AGAINST = _a("on != ons[i]")

EXERCISES = {
    "counts": FunctionBox(
        name="counts",
        function="counts",
        start=_S_START,
        solution=_S,
        visible=[(dict(SHOWN_FILTER),), (dict(SHOWN_PERSON),)],
        hidden=[(dict(SYSTEMS[name]),) for name in SYSTEMS]
               + [({"machine": True, "infers": False, "adapts": True},),
                  ({"machine": False, "infers": False, "adapts": False},)],
        first=[_DOTS],
        picture=counts_picture,
        mistakes=[
            Mistake("adapts", wrong=_S_ADAPTS,
                    en="`{call}` gives {got}, and it should give {want}: you also ask that the system adapts after it is put into use. The definition says it may adapt. Is a may also a must?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vraagt ook dat het systeem zich na het inzetten aanpast. De definitie zegt dat het zich mag aanpassen. Is mogen ook moeten?"),
            Mistake("either", wrong=_S_EITHER,
                    en="`{call}` gives {got}, and it should give {want}: with `or`, one of the two parts is enough. Should a system be a machine and infer, or is one of the two enough?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `or` is één van de twee delen genoeg. Moet een systeem een machine zijn en afleiden, of is één van de twee genoeg?"),
            Mistake("person", wrong=_S_PERSON,
                    en="`{call}` gives {got}, and it should give {want}: a radiologist infers too, but is a person. Which part of the definition says that an AI system is a machine?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een radioloog leidt ook af, maar is een mens. Welk deel van de definitie zegt dat een AI-systeem een machine is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what must hold for an AI system: a condition with `system[\"machine\"]` and `system[\"infers\"]`.",
                      "nl": "Vervang de `...` door wat moet kloppen voor een AI-systeem: een voorwaarde met `system[\"machine\"]` en `system[\"infers\"]`."},
            "arguments": {"en": "The check calls `{call}`, with one system, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(system)`?",
                          "nl": "De check roept `{call}` aan, met één systeem, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(system)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Which parts of the definition must hold, and which one only may?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Welke delen van de definitie moeten kloppen, en welk deel mag alleen?"},
            "almost": {"en": "Right for the two systems the check shows first. But `{call}` gives {got}, and it should give {want}. Do you look at the parts that must hold, `\"machine\"` and `\"infers\"`?",
                       "nl": "Goed voor de twee systemen die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Kijk je naar de delen die moeten kloppen, `\"machine\"` en `\"infers\"`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which systems count, and which part keeps the radiologist out?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke systemen tellen mee, en welk deel houdt de radioloog buiten?"},
        },
    ),
    "agree": FunctionBox(
        name="agree",
        function="agree",
        start=_A_START,
        solution=_A,
        visible=[(list(SHOWN_TEMPS), list(SHOWN_ONS), 19), (list(SHOWN_TEMPS), list(SHOWN_ONS), 17)],
        hidden=[(list(TEMPS), list(ONS), 19), (list(TEMPS), list(ONS), 13), (list(TEMPS), list(ONS), 24),
                ([], [], 19), ([20, 10], [False, True], 15), ([20, 10], [True, False], 15)],
        first=[_DOTS],
        picture=agree_picture,
        mistakes=[
            Mistake("on", wrong=_A_ON,
                    en="`{call}` gives {got}, and it should give {want}: you count the days on which the rule would switch the heating on. Did the person do the same on those days? Where does `ons[i]` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de dagen waarop de regel de verwarming aan zou zetten. Deed de persoon op deze dagen hetzelfde? Waar komt `ons[i]` in je code voor?"),
            Mistake("ons", wrong=_A_ONS,
                    en="`{call}` gives {got}, and it should give {want}: you count the days on which the person switched the heating on, whatever the threshold. Where does `on`, what the rule does, come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de dagen waarop de persoon de verwarming aanzette, wat de drempel ook is. Waar komt `on`, wat de regel doet, in je code voor?"),
            Mistake("against", wrong=_A_AGAINST,
                    en="`{call}` gives {got}, and it should give {want}: you count the days on which the rule and the person differ. Should `on` and `ons[i]` be the same, or different?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de dagen waarop de regel en de persoon verschillen. Moeten `on` en `ons[i]` gelijk zijn, of verschillend?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a day on which the rule agrees with the log: `on` compared with `ons[i]`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een dag waarop de regel met het logboek klopt: `on` vergeleken met `ons[i]`."},
            "arguments": {"en": "The check calls `{call}`, with two lists and a threshold, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(temps, ons, threshold)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten en een drempel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(temps, ons, threshold)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count the days on which `on`, what the rule does, is the same as `ons[i]`, what the person did?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je de dagen waarop `on`, wat de regel doet, gelijk is aan `ons[i]`, wat de persoon deed?"},
            "almost": {"en": "Right for the days the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for every day of a longer log?",
                       "nl": "Goed voor de dagen die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke dag van een langer logboek?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return right`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return right`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which threshold does the thermostat find, and where did the other thermostat get the same number?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke drempel vindt de thermostaat, en waar haalde de andere thermostaat hetzelfde getal vandaan?"},
        },
    ),
}

# The lesson is done when these are correct. "loan" is the choice question at the end.
REQUIRED = ["counts", "agree", "loan"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("counts", _S_START, "empty", None),
    ("counts", "", "empty", None),
    ("counts", _S, "correct", None),
    ("counts", _s('system["infers"] and system["machine"]'), "correct", None),
    ("counts", _s('system["machine"] == True and system["infers"] == True'), "correct", None),
    ("counts", _S_ADAPTS, "wrong", "adapts"),
    ("counts", _S_EITHER, "wrong", "either"),
    ("counts", _S_PERSON, "wrong", "person"),
    ("counts", _s('system["adapts"]'), "wrong", None),
    ("counts", _s('not system["adapts"]'), "almost", None),
    ("counts", _s('system["machines"] and system["infers"]'), "error", None),
    ("counts", _S.replace("def counts(system):", "def counts(system, law):"), "error", "arguments"),
    ("counts", _S.replace("    return ", "    if system == 5:\n        return "), "wrong", "unreached"),
    ("counts", _S.replace("    return ", "    verdict = "), "wrong", "no-return"),
    ("counts", _s('print(system["machine"] and system["infers"])'), "wrong", "prints"),
    ("counts", _S_HEAD + "    extra = ...\n" + _S[len(_S_HEAD):], "wrong", "dots-left"),
    ("counts", "x = 1\n", "wrong", "no-function"),
    ("agree", _A_START, "empty", None),
    ("agree", "", "empty", None),
    ("agree", _A, "correct", None),
    ("agree", _a("ons[i] == on"), "correct", None),
    ("agree", _a("(temps[i] < threshold) == ons[i]"), "correct", None),
    ("agree", _A_ON, "wrong", "on"),
    ("agree", _A_ONS, "wrong", "ons"),
    ("agree", _A_AGAINST, "wrong", "against"),
    ("agree", _a("True"), "wrong", None),
    ("agree", _a("on == ons[i] and i < 3"), "almost", None),
    ("agree", _a("on == ons[j]"), "error", None),
    ("agree", _A.replace("def agree(temps, ons, threshold):", "def agree(temps, ons):"), "error", "arguments"),
    ("agree", _A.replace("    return right\n", "    if right > 99:\n        return right\n"), "wrong", "unreached"),
    ("agree", _A.replace("    return right\n", "    total = right\n"), "wrong", "no-return"),
    ("agree", _A.replace("    return right\n", "    print(right)\n"), "wrong", "prints"),
    ("agree", _A.replace("    return right\n", "    extra = ...\n    return right\n"), "wrong", "dots-left"),
    ("agree", "x = 1\n", "wrong", "no-function"),
]
