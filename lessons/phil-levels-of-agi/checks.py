# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-levels-of-agi: Levels of AGI by Morris and others at Google DeepMind (2023), which rate a
system on two axes instead of one line: performance, how well it does a task compared with skilled adults, from
Emerging to Superhuman, and generality, on how many tasks it reaches a level, from narrow to general; six principles;
levels of autonomy apart from capability; and the comparison with levels of driving automation. The course gives six
systems a percentile of skilled adults on five non-physical tasks; the numbers are the course's own. The learner writes
level, which turns a percentile into the name of the highest level it reaches, and breadth, which gives the share of
tasks, in percent, on which a system reaches a bar. The pictures show the learner's level for eight percentiles, and
the six systems with the learner's breadth at each level and the place in the grid that follows from it. And a
choice: what follows from a high level for how much autonomy a system gets?

Sources, read on 30 November 2026. M. R. Morris, J. Sohl-Dickstein, N. Fiedel, T. Warkentin, A. Dafoe, A. Faust, C.
Farabet and S. Legg, "Levels of AGI: Operationalizing Progress on the Path to AGI", arXiv 2311.02462v1, 4 November 2023;
published as "Position: Levels of AGI for Operationalizing Progress on the Path to AGI", Proceedings of the 41st
International Conference on Machine Learning, PMLR 235, 2024, 36308-36321. Table 1: "Performance (rows) x Generality
(columns)"; narrow: "clearly scoped task or set of tasks"; general: "wide range of non-physical tasks, including
metacognitive tasks like learning new skills"; "Level 0: No AI"; "Level 1: Emerging", "equal to or somewhat better than
an unskilled human"; "Level 2: Competent", "at least 50th percentile of skilled adults"; "Level 3: Expert", "at least
90th percentile of skilled adults"; "Level 4: Virtuoso", "at least 99th percentile of skilled adults"; "Level 5:
Superhuman", "outperforms 100% of humans". Examples: calculator software and compilers (Level 0, narrow); SHRDLU
(Emerging Narrow AI); ChatGPT, Bard, Llama 2 and Gemini (Emerging AGI); Siri, Alexa and Google Assistant (Competent
Narrow AI); Grammarly (Expert Narrow AI); Deep Blue and AlphaGo (Virtuoso Narrow AI); AlphaFold, AlphaZero and
StockFish (Superhuman Narrow AI); Competent, Expert and Virtuoso AGI and "Artificial Superintelligence (ASI)": "not yet
achieved". Caption: "The assignment of example systems to cells is approximate. Unambiguous classification of AI
systems will require a standardized benchmark of tasks"; "The “Competent AGI” level, which has not been achieved by any
public systems at the time of writing, best corresponds to many prior conceptions of AGI". Section 4: "Performance
refers to the depth of an AI system’s capabilities, i.e., how it compares to human-level performance for a given
task."; "Generality refers to the breadth of an AI system’s capabilities, i.e., the range of tasks for which an AI
system reaches a target performance threshold."; "a Competent AGI must have performance at least at the 50th
percentile for skilled adult humans on most cognitive tasks, but may have Expert, Virtuoso, or even Superhuman
performance on a subset of tasks." Section 3, six principles: "Focus on Capabilities, not Processes."; "Focus on
Generality and Performance."; "Focus on Cognitive and Metacognitive, but not Physical, Tasks."; "Focus on Potential,
not Deployment."; "Focus on Ecological Validity."; "Focus on the Path to AGI, not a Single Endpoint."; "The majority of
definitions focus on what an AGI can accomplish, not on the mechanism by which it accomplishes tasks."; "We suggest that
the ability to perform physical tasks increases a system’s generality, but should not be considered a necessary
prerequisite to achieving AGI."; "Much as the adoption of a standard set of Levels of Driving Automation (SAE
International, 2021) allowed for clear discussions of policy and progress relating to autonomous vehicles, we posit
there is value in defining “Levels of AGI.”" On the models of the time: "exhibit “Competent” performance levels for some
tasks (e.g., short essay writing, simple coding), but are still at “Emerging” performance levels for most tasks (e.g.,
mathematical abilities, tasks involving factuality)." Table 2, levels of autonomy: "No AI", "AI as a Tool", "AI as a
Consultant", "AI as a Collaborator", "AI as an Expert", "AI as an Agent". The arXiv version of September 2025 calls
Level 4 "Exceptional AGI" instead of "Virtuoso AGI". The systems, tasks and percentiles are the course's own example.
Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-levels-of-agi"
LANGS = ("en", "nl")

# ======== the levels, the systems and the percentiles ===================================================================

# A percentile of skilled adults on each task: 50 is better than half of them, 100 better than all. 0 means the system
# does not do the task. The course uses this one scale for every level; the paper measures Emerging against unskilled
# people and Superhuman against all people. The numbers are made up to show the idea.
BARS = {"Emerging": 1, "Competent": 50, "Expert": 90, "Virtuoso": 99, "Superhuman": 100}
TASKS = ["write", "code", "math", "facts", "learn"]
SPELLER = {"write": 92, "code": 0, "math": 0, "facts": 0, "learn": 0}
MATH_PROGRAM = {"write": 0, "code": 0, "math": 100, "facts": 0, "learn": 0}
CHATBOT = {"write": 60, "code": 55, "math": 20, "facts": 30, "learn": 25}
IMAGINED = {"write": 80, "code": 70, "math": 60, "facts": 65, "learn": 40}
PERSON = {"write": 50, "code": 50, "math": 50, "facts": 50, "learn": 50}
SUPER = {"write": 100, "code": 100, "math": 100, "facts": 100, "learn": 100}
SYSTEMS = {"spell checker": SPELLER, "math program": MATH_PROGRAM, "chatbot": CHATBOT, "imagined system": IMAGINED,
           "skilled person": PERSON, "superintelligence": SUPER}
SAMPLE = [0, 25, 50, 75, 90, 95, 99, 100]   # the percentiles of the picture of level


def level(percentile, bars):
    best = "none"
    for name in bars:
        if percentile >= bars[name]:
            best = name
    return best


def breadth(percentiles, bar):
    count = 0
    for task in percentiles:
        if percentiles[task] >= bar:
            count = count + 1
    return 100 * count / len(percentiles)


def place(percentiles, share=breadth) -> list:
    """The cell of the grid: the highest level reached on more than half of the tasks, general; else the level of the
    best task, narrow. `share` is the breadth to use, the course's or the learner's."""
    general = "none"
    for name in BARS:
        if share(percentiles, BARS[name]) > 50:
            general = name
    if general != "none":
        return [general, "general"]
    return [level(max(percentiles.values()), BARS), "narrow"]


def numbers() -> dict:
    return {"levels": [level(p, BARS) for p in SAMPLE],
            "breadth": {name: [breadth(s, BARS[b]) for b in BARS] for name, s in SYSTEMS.items()},
            "places": {name: place(s) for name, s in SYSTEMS.items()}}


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
        "head": ["performance", "narrow", "general"],
        "levels": ["Level 0: No AI", "Level 1: Emerging", "Level 2: Competent", "Level 3: Expert", "Level 4: Virtuoso",
                   "Level 5: Superhuman"],
        "bars": ["", "unskilled person or a bit better", "50th percentile or higher", "90th percentile or higher",
                 "99th percentile or higher", "better than all people"],
        "narrow": [["calculator software"], ["SHRDLU"], ["Siri, Alexa"], ["Grammarly"], ["Deep Blue, AlphaGo"],
                   ["AlphaFold, AlphaZero,", "Stockfish"]],
        "general": [["Mechanical Turk"], ["ChatGPT, Bard,", "Llama 2, Gemini"], ["not yet achieved"],
                    ["not yet achieved"], ["not yet achieved"], ["ASI: not yet achieved"]],
        "alt": "A grid with six levels of performance as rows and two columns, narrow and general, with the examples of Morris and others. Level 0, No AI: calculator software; Mechanical Turk. Level 1, Emerging: SHRDLU; ChatGPT, Bard, Llama 2 and Gemini, Emerging AGI. Level 2, Competent, 50th percentile of skilled adults or higher: Siri and Alexa; Competent AGI not yet achieved. Level 3, Expert, 90th percentile: Grammarly; not yet achieved. Level 4, Virtuoso, 99th percentile: Deep Blue and AlphaGo; not yet achieved. Level 5, Superhuman, better than all people: AlphaFold, AlphaZero and Stockfish; artificial superintelligence not yet achieved.",
    },
    "nl": {
        "head": ["prestatie", "smal", "algemeen"],
        "levels": ["Niveau 0: geen AI", "Niveau 1: Emerging", "Niveau 2: Competent", "Niveau 3: Expert",
                   "Niveau 4: Virtuoso", "Niveau 5: Superhuman"],
        "bars": ["", "ongeoefend mens of iets beter", "50e percentiel of hoger", "90e percentiel of hoger",
                 "99e percentiel of hoger", "beter dan alle mensen"],
        "narrow": [["rekenmachinesoftware"], ["SHRDLU"], ["Siri, Alexa"], ["Grammarly"], ["Deep Blue, AlphaGo"],
                   ["AlphaFold, AlphaZero,", "Stockfish"]],
        "general": [["Mechanical Turk"], ["ChatGPT, Bard,", "Llama 2, Gemini"], ["nog niet bereikt"],
                    ["nog niet bereikt"], ["nog niet bereikt"], ["ASI: nog niet bereikt"]],
        "alt": "Een rooster met zes niveaus van prestatie als rijen en twee kolommen, smal en algemeen, met de voorbeelden van Morris en anderen. Niveau 0, geen AI: rekenmachinesoftware; Mechanical Turk. Niveau 1, Emerging: SHRDLU; ChatGPT, Bard, Llama 2 en Gemini, Emerging AGI. Niveau 2, Competent, 50e percentiel van vakkundige volwassenen of hoger: Siri en Alexa; Competent AGI nog niet bereikt. Niveau 3, Expert, 90e percentiel: Grammarly; nog niet bereikt. Niveau 4, Virtuoso, 99e percentiel: Deep Blue en AlphaGo; nog niet bereikt. Niveau 5, Superhuman, beter dan alle mensen: AlphaFold, AlphaZero en Stockfish; kunstmatige superintelligentie nog niet bereikt.",
    },
}


def idea_picture(lang: str) -> str:
    """The grid of Levels of AGI: a row for each level, a column for narrow and one for general, with the examples of
    the paper's table. The cells that are not yet achieved are pale and dashed."""
    w = IDEA_TEXT[_lang(lang)]
    parts, top, rh = [], 22.0, 30.0
    for k, (x, anchor) in enumerate([(8, "start"), (178, "middle"), (276, "middle")]):
        parts.append(_t(x, 14, w["head"][k], 9, 600, "var(--ea-ink-2)", anchor))
    for i in range(6):
        y = top + i * rh
        parts += [_t(8, y + 13, w["levels"][i], 8.5, 600, "var(--ea-ink)"),
                  _t(8, y + 24, w["bars"][i], 7.5, 400, "var(--ea-ink-2)")]
        for x0, lines in ((130, w["narrow"][i]), (228, w["general"][i])):
            empty = lines == w["general"][2] or (x0 == 228 and i == 5)
            parts.append(_rect(x0, y + 2, 96, rh - 4, "var(--ea-page)" if empty else "var(--ea-inset)",
                               "var(--ea-line)" if empty else "var(--ea-ink-3)", "3 2" if empty else ""))
            for j, line in enumerate(lines):
                yy = y + rh / 2 + 3 + (j - (len(lines) - 1) / 2) * 10
                parts.append(_t(x0 + 48, yy, line, 8, 400, "var(--ea-ink-3)" if empty else "var(--ea-ink)", "middle"))
    return _svg(top + 6 * rh + 4, w["alt"], parts)


YOURS_TEXT = {
    "en": {
        "level": {
            "title": "Your level() for eight percentiles",
            "intro": "Each row is a percentile of skilled adults, with a bar as long as the percentile and the marks of the course's levels at 50, 90, 99 and 100. On the right, what your `level` gives with `BARS`.",
            "none": "Your `level` does not give back a text yet, such as `\"Expert\"`. The picture appears when it does.",
            "right": "Right: your `level` gives the highest level each percentile reaches. 0 reaches no level at all, 49 is still Emerging, and exactly 50 is Competent: at least the 50th percentile. Only 100 is Superhuman, better than all skilled adults.",
            "off": "A purple label differs from the course. Does your `level` keep the last level whose bar the percentile reaches, the bar itself included?",
        },
        "breadth": {
            "title": "Your breadth() at each level for six systems",
            "intro": "Each row is one of the course's six systems, with your `breadth` at the bar of each level: the percentage of the five tasks at that level or higher. A cell is filled above 50. On the right, the place in the grid that follows: the highest level on more than half of the tasks, general, or else the level of the best task, narrow.",
            "none": "Your `breadth` does not give back a number yet, such as `40.0`. The picture appears when it does.",
            "right": "Right: the spell checker and the math program reach a high level on one task of five, so they are narrow: Expert and Superhuman. The chatbot does every task, but only two at Competent, so it is Emerging and general, where Morris and others put the chatbots of 2023. The imagined system and the skilled person are Competent and general, and only the superintelligence is Superhuman on every task.",
            "off": "A purple cell differs from the course. Does your `breadth` give the share of the tasks, in percent, that reach the bar?",
        },
        "names": {"spell checker": "spell checker", "math program": "math program", "chatbot": "chatbot",
                  "imagined system": "imagined system", "skilled person": "skilled person",
                  "superintelligence": "superintelligence"},
        "kinds": {"general": "general", "narrow": "narrow"},
        "percentile": "{p}th",
        "comma": False,
        "head_level": "level()",
        "head_place": "place",
        "alt_level": "Eight percentiles with what your level gives: {rows}.",
        "alt_breadth": "Six systems with your breadth at the bars of Emerging, Competent, Expert, Virtuoso and Superhuman, and their place: {rows}.",
    },
    "nl": {
        "level": {
            "title": "Jouw level() voor acht percentielen",
            "intro": "Elke rij is een percentiel van vakkundige volwassenen, met een staaf zo lang als het percentiel en de streepjes van de niveaus van de course bij 50, 90, 99 en 100. Rechts wat je `level` geeft met `BARS`.",
            "none": "Je `level` geeft nog geen tekst terug, zoals `\"Expert\"`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: je `level` geeft het hoogste niveau dat elk percentiel haalt. Bij 0 hoort geen niveau, 49 is nog Emerging, en precies 50 is Competent: minstens het 50e percentiel. Alleen 100 is Superhuman, beter dan alle vakkundige volwassenen.",
            "off": "Een paars label verschilt van de course. Houdt je `level` het laatste niveau bij waarvan het percentiel de grens haalt, de grens zelf meegeteld?",
        },
        "breadth": {
            "title": "Jouw breadth() bij elk niveau voor zes systemen",
            "intro": "Elke rij is een van de zes systemen van de course, met je `breadth` bij de grens van elk niveau: het percentage van de vijf taken op dat niveau of hoger. Een vakje is gevuld boven 50. Rechts de plek in het rooster: het hoogste niveau bij meer dan de helft van de taken, algemeen, of anders het niveau van de beste taak, smal.",
            "none": "Je `breadth` geeft nog geen getal terug, zoals `40.0`. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: de spellingcontrole en het rekenprogramma halen een hoog niveau bij één taak van de vijf: smal, op Expert en op Superhuman. De chatbot doet elke taak, met alleen twee op Competent: Emerging en algemeen, waar Morris en anderen de chatbots van 2023 plaatsten. Het bedachte systeem en de vakkundige mens zijn Competent en algemeen, en alleen de superintelligentie is Superhuman bij elke taak.",
            "off": "Een paars vakje verschilt van de course. Geeft je `breadth` het deel van de taken, in procenten, dat de grens haalt?",
        },
        "names": {"spell checker": "spellingcontrole", "math program": "rekenprogramma", "chatbot": "chatbot",
                  "imagined system": "bedacht systeem", "skilled person": "vakkundig mens",
                  "superintelligence": "superintelligentie"},
        "kinds": {"general": "algemeen", "narrow": "smal"},
        "percentile": "{p}e",
        "comma": True,
        "head_level": "level()",
        "head_place": "plek",
        "alt_level": "Acht percentielen met wat je level geeft: {rows}.",
        "alt_breadth": "Zes systemen met je breadth bij de grenzen van Emerging, Competent, Expert, Virtuoso en Superhuman, en de plek van elk systeem: {rows}.",
    },
}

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


def _texted(fn):
    """The learner's level, made to give back a text or stop."""
    def mine(percentile, bars):
        got = fn(percentile, dict(bars))
        if type(got) is not str:
            raise TypeError("not a text")
        return got
    return mine


def _numbered(fn):
    """The learner's breadth, made to give back a number or stop."""
    def mine(percentiles, bar):
        got = fn(dict(percentiles), bar)
        if type(got) not in (int, float) or got != got:
            raise TypeError("not a number")
        return got
    return mine


def _short(text_: str, n: int) -> str:
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def level_svg(got: list, w: dict) -> tuple:
    """Eight percentiles: a bar as long as the percentile with the marks of the levels, and the learner's level as a
    chip; a chip that differs from the course's level is purple. Gives the svg and the number of chips that differ."""
    parts, off, rows, x0, unit = [_t(318, 12, w["head_level"], 8.5, 600, "var(--ea-ink-2)", "end")], 0, [], 52.0, 1.6
    for i, p in enumerate(SAMPLE):
        y = 20 + i * 22
        parts += [_t(44, y + 13, w["percentile"].format(p=p), 8.5, 400, "var(--ea-ink)", "end"),
                  _rect(x0, y + 5, 100 * unit, 10, "none", "var(--ea-line)", rx=2),
                  _rect(x0, y + 5, p * unit, 10, "var(--ea-ink-3)", "none", rx=2)]
        for bar in list(BARS.values())[1:]:
            parts.append(_line(x0 + bar * unit, y + 3, x0 + bar * unit, y + 17, "var(--ea-ink)", 1))
        mine, course = got[i], level(p, BARS)
        bad = mine != course
        off += bad
        parts += [_rect(232, y + 2, 88, 17, "var(--ea-page)" if bad else "var(--ea-data-wash)",
                        "var(--ea-loss)" if bad else "var(--ea-data)", "3 2" if bad else ""),
                  _t(276, y + 14, _short(mine, 14), 8.5, 400, "var(--ea-loss-text)" if bad else "var(--ea-data-text)",
                     "middle", _MONO)]
        rows.append(f"{p}: {mine}")
    return _svg(20 + len(SAMPLE) * 22 + 4, w["alt_level"].format(rows="; ".join(rows)), parts), off


def _num(x, comma: bool) -> str:
    """A number in a cell: up to three digits, with a decimal comma in Dutch."""
    if not abs(x) < 10_000:
        return "…"
    text_ = f"{x:.3g}"
    return text_.replace(".", ",") if comma else text_


def breadth_svg(got: dict, w: dict) -> tuple:
    """The six systems: the learner's breadth at the bar of each level, filled above 50, and the place in the grid that
    follows from it; a cell or a place that differs from the course's is purple. Gives the svg and the number of cells
    and places that differ."""
    parts, off, rows, x0, cw = [], 0, [], 96.0, 28.0
    for j, name in enumerate(BARS):
        parts.append(_t(x0 + j * cw + cw / 2, 10 if j % 2 == 0 else 20, name, 7.5, 600, "var(--ea-ink)", "middle"))
    parts.append(_t(282, 20, w["head_place"], 7.5, 600, "var(--ea-ink-2)", "middle"))
    for i, (name, scores) in enumerate(SYSTEMS.items()):
        y = 26 + i * 22
        mine, course = got[name], [breadth(scores, b) for b in BARS.values()]
        parts.append(_t(8, y + 13, w["names"][name], 8.5, 400, "var(--ea-ink)"))
        for j in range(len(BARS)):
            x = x0 + j * cw
            bad = abs(mine[j] - course[j]) > 1e-6
            off += bad
            fill = "var(--ea-data-wash)" if mine[j] > 50 else "var(--ea-page)"
            parts += [_rect(x + 2, y + 2, cw - 4, 17, "var(--ea-page)" if bad else fill,
                            "var(--ea-loss)" if bad else ("var(--ea-data)" if mine[j] > 50 else "var(--ea-line)"),
                            "3 2" if bad else ""),
                      _t(x + cw / 2, y + 14, _num(mine[j], w["comma"]), 8, 400,
                         "var(--ea-loss-text)" if bad else "var(--ea-data-text)" if mine[j] > 50 else "var(--ea-ink-2)",
                         "middle")]
        cell = place(scores, lambda s, b, _m=mine: _m[list(BARS.values()).index(b)])
        bad = cell != place(scores)
        off += bad
        text_ = f'{cell[0]} {w["kinds"][cell[1]]}'
        parts += [_rect(238, y + 2, 88, 17, "var(--ea-page)" if bad else "var(--ea-inset)",
                        "var(--ea-loss)" if bad else "var(--ea-ink-3)", "3 2" if bad else ""),
                  _t(282, y + 14, _short(text_, 19), 7.5, 400, "var(--ea-loss-text)" if bad else "var(--ea-ink)",
                     "middle", _MONO)]
        rows.append(f'{w["names"][name]}: {" ".join(_num(x, w["comma"]) for x in mine)}, {text_}')
    return _svg(26 + len(SYSTEMS) * 22 + 4, w["alt_breadth"].format(rows="; ".join(rows)), parts), off


def level_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["level"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_texted(fn)(p, BARS) for p in SAMPLE])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = level_svg(got, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def breadth_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["breadth"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(
        lambda: {name: [_numbered(fn)(s, b) for b in BARS.values()] for name, s in SYSTEMS.items()})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = breadth_svg(got, words)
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

# exercise 1: level
_L_HEAD = ("def level(percentile, bars):\n"
           "    best = \"none\"\n"
           "    for name in bars:\n")
_L_TAIL = ("            best = name\n"
           "    return best\n")


def _le(fill: str) -> str:
    return _L_HEAD + f"        if {fill}:\n" + _L_TAIL


_L_START = _le("...")
_L = _le("percentile >= bars[name]")
_L_STRICT = _le("percentile > bars[name]")
_L_REVERSE = _le("percentile <= bars[name]")
_L_EQUAL = _le("percentile == bars[name]")

# exercise 2: breadth
_B_HEAD = ("def breadth(percentiles, bar):\n"
           "    count = 0\n"
           "    for task in percentiles:\n"
           "        if percentiles[task] >= bar:\n"
           "            count = count + 1\n")


def _br(fill: str) -> str:
    return _B_HEAD + f"    return {fill}\n"


_B_START = _br("...")
_B = _br("100 * count / len(percentiles)")
_B_FRACTION = _br("count / len(percentiles)")
_B_COUNT = _br("count")
_B_INVERTED = _br("100 * len(percentiles) / count")


class NamedDict(dict):
    """A dictionary of the lesson's, written in the check's messages by its name."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}



_BARS = NamedDict(BARS, "BARS")
_SPELLER, _CHATBOT, _IMAGINED = NamedDict(SPELLER, "SPELLER"), NamedDict(CHATBOT, "CHATBOT"), NamedDict(IMAGINED, "IMAGINED")
_MATH_PROGRAM, _PERSON, _SUPER = NamedDict(MATH_PROGRAM, "MATH_PROGRAM"), NamedDict(PERSON, "PERSON"), NamedDict(SUPER, "SUPER")

EXERCISES = {
    "level": FunctionBox(
        name="level",
        function="level",
        start=_L_START,
        solution=_L,
        visible=[(95, _BARS), (50, _BARS)],
        hidden=[(0, _BARS), (1, _BARS), (49, _BARS), (89.5, _BARS), (90, _BARS), (99, _BARS), (100, _BARS),
                (100, {"low": 0, "high": 80}), (70, {"pass": 60}), (30, {"pass": 60}), (5, {})],
        first=[_DOTS],
        picture=level_picture,
        mistakes=[
            Mistake("strict", wrong=_L_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: your `level` skips a level when the percentile is exactly at its bar. Does at least the 50th percentile include 50 itself?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `level` slaat een niveau over als het percentiel precies op de grens zit. Hoort 50 zelf bij minstens het 50e percentiel?"),
            Mistake("reverse", wrong=_L_REVERSE,
                    en="`{call}` gives {got}, and it should give {want}: your `level` keeps the levels whose bar is above the percentile. Which levels does a percentile reach?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `level` houdt de niveaus bij met een grens boven het percentiel. Welke niveaus haalt een percentiel?"),
            Mistake("equal", wrong=_L_EQUAL,
                    en="`{call}` gives {got}, and it should give {want}: your `level` only counts a level when the percentile is exactly its bar. Is 95 not at least 90?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `level` telt een niveau alleen als het percentiel precies de grens is. Is 95 niet minstens 90?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a level to count: the percentile is at least the bar of this level.",
                      "nl": "Vervang de `...` door de voorwaarde waaronder een niveau telt: het percentiel is minstens de grens van dit niveau."},
            "arguments": {"en": "The check calls `{call}`, with a percentile and a dictionary of bars, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(percentile, bars)`?",
                          "nl": "De check roept `{call}` aan, met een percentiel en een dictionary met grenzen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(percentile, bars)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `level` keep each level whose bar the percentile reaches?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt je `level` elk niveau bij waarvan het percentiel de grens haalt?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your `level` work for any percentile and any dictionary of bars?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je `level` voor elk percentiel en elke dictionary met grenzen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return best`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return best`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how far apart are the bars of the levels?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe ver liggen de grenzen van de niveaus uit elkaar?"},
        },
    ),
    "breadth": FunctionBox(
        name="breadth",
        function="breadth",
        start=_B_START,
        solution=_B,
        visible=[(_CHATBOT, 50), (_CHATBOT, 1)],
        hidden=[(_SPELLER, 90), (_SPELLER, 99), (_MATH_PROGRAM, 100), (_IMAGINED, 50), (_PERSON, 50), (_SUPER, 100),
                ({"a": 60, "b": 10, "c": 70}, 50), ({"only": 99}, 99), ({"a": 10, "b": 20}, 50)],
        first=[_DOTS],
        picture=breadth_picture,
        mistakes=[
            Mistake("fraction", wrong=_B_FRACTION,
                    en="`{call}` gives {got}, and it should give {want}: your `breadth` gives the share as a fraction. How do you turn a fraction into a percentage?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `breadth` geeft het deel als breuk. Hoe maak je van een breuk een percentage?"),
            Mistake("count", wrong=_B_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: your `breadth` gives the number of tasks, not the share. Of how many tasks is that a part?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `breadth` geeft het aantal taken, niet het deel. Van hoeveel taken is dat een deel?"),
            Mistake("inverted", wrong=_B_INVERTED,
                    en="`{call}` gives {got}, and it should give {want}: your `breadth` divides the number of tasks by `count`. Which number goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `breadth` deelt het aantal taken door `count`. Welk getal komt boven de streep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of the tasks that reach the bar, in percent: `count` out of the number of tasks.",
                      "nl": "Vervang de `...` door het deel van de taken dat de grens haalt, in procenten: `count` van het aantal taken."},
            "arguments": {"en": "The check calls `{call}`, with a dictionary of percentiles and a bar, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(percentiles, bar)`?",
                          "nl": "De check roept `{call}` aan, met een dictionary met percentielen en een grens, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(percentiles, bar)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `breadth` give `count` as a percentage of the number of tasks?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je `breadth` het getal `count` als percentage van het aantal taken?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your `breadth` work for any number of tasks?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je `breadth` voor elk aantal taken?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which system is general but only at the lowest level?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk systeem is algemeen, en toch op het onderste niveau?"},
        },
    ),
}

# The lesson is done when these are correct. "autonomy" is the choice question at the end.
REQUIRED = ["level", "breadth", "autonomy"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("level", _L_START, "empty", None),
    ("level", "", "empty", None),
    ("level", _L, "correct", None),
    ("level", _le("bars[name] <= percentile"), "correct", None),
    ("level", _le("not percentile < bars[name]"), "correct", None),
    ("level", _le("percentile - bars[name] >= 0"), "correct", None),
    ("level", _L_STRICT, "wrong", "strict"),
    ("level", _L_REVERSE, "wrong", "reverse"),
    ("level", _L_EQUAL, "wrong", "equal"),
    ("level", _le("percentile > bars[name] - 1"), "almost", None),
    ("level", _le("percentile >= 90"), "wrong", None),
    ("level", _le("percentile >= bars[percentile]"), "error", None),
    ("level", _L.replace("def level(percentile, bars):", "def level(percentile):"), "error", "arguments"),
    ("level", _L.replace("    return best\n", "    if best == 0:\n        return best\n"), "wrong", "unreached"),
    ("level", _L.replace("    return best\n", "    result = best\n"), "wrong", "no-return"),
    ("level", _L.replace("    return best\n", "    print(best)\n"), "wrong", "prints"),
    ("level", _L.replace("    return best\n", "    extra = ...\n    return best\n"), "wrong", "dots-left"),
    ("level", "x = 1\n", "wrong", "no-function"),
    ("breadth", _B_START, "empty", None),
    ("breadth", "", "empty", None),
    ("breadth", _B, "correct", None),
    ("breadth", _br("count / len(percentiles) * 100"), "correct", None),
    ("breadth", _br("count * 100 / len(percentiles)"), "correct", None),
    ("breadth", _br("100 * count / len(list(percentiles))"), "correct", None),
    ("breadth", _B_FRACTION, "wrong", "fraction"),
    ("breadth", _B_COUNT, "wrong", "count"),
    ("breadth", _B_INVERTED, "wrong", "inverted"),
    ("breadth", _br("100 * count / 5"), "almost", None),
    ("breadth", _br("100 * count"), "wrong", None),
    ("breadth", _br("100 * count / len(percentile)"), "error", None),
    ("breadth", _B.replace("def breadth(percentiles, bar):", "def breadth(percentiles):"), "error", "arguments"),
    ("breadth", _B.replace("    return 100", "    if count == -1:\n        return 100"), "wrong", "unreached"),
    ("breadth", _B.replace("    return 100", "    result = 100"), "wrong", "no-return"),
    ("breadth", _B.replace("    return 100 * count / len(percentiles)\n", "    print(100 * count / len(percentiles))\n"),
     "wrong", "prints"),
    ("breadth", _B.replace("    return 100", "    extra = ...\n    return 100"), "wrong", "dots-left"),
    ("breadth", "x = 1\n", "wrong", "no-function"),
]
