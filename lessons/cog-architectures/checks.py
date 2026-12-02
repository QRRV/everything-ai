# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-architectures: fits says whether every condition of a production rule is in working
memory, and choose picks, of the rules that fit, the one with the highest score, the first one on a tie; with the
course's own fire, the two run a small production system that makes tea.

Sources, read for this lesson:
- Allen Newell, "You can't play 20 questions with nature and win: projective comments on the papers of this
  symposium" (May 1973), in W. G. Chase (ed.), Visual Information Processing, New York: Academic Press: "Science
  advances by playing twenty questions with nature."; "Unfortunately, the questions never seem to be really answered,
  the strategy does not seem to work."; "At the moment I know of only one model of the human control processes, that
  of production systems".
- Allen Newell, "Précis of Unified theories of cognition", Behavioral and Brain Sciences 15 (1992), 425-437, a summary
  of the book Unified Theories of Cognition (Harvard University Press, 1990): "The argument is made entirely by
  presenting an exemplar unified theory of cognition"; the exemplar is Soar, "a cognitive architecture, which is
  realized as a software system."
- John E. Laird, "Introduction to the Soar Cognitive Architecture" (arXiv:2205.03854, 2022): a cognitive architecture
  "attempts to embody a unified theory of cognition."; "Soar and ACT-R are the two oldest and most widely used
  cognitive architectures"; "rule-based systems where the processing cycle involves selecting and firing a single
  rule"; their study "led to the development of the Common Model of Cognition (Laird et al., 2017)".
- English Wikipedia, "Soar (cognitive architecture)": "originally created by John Laird, Allen Newell, and Paul
  Rosenbloom at Carnegie Mellon University"; "Since its beginnings in 1983 as John Laird's thesis"; "The knowledge in
  procedural memory is represented as if-then rules (sets of conditions and actions),"; "In contrast to most
  production systems, in Soar, all rules that match, fire in parallel."; "only a single operator can be selected at
  each step"; "In response to an impasse, a substate is created in working memory".
- English Wikipedia, "ACT-R": "a cognitive architecture mainly developed by John Robert Anderson and Christian Lebiere
  at Carnegie Mellon University."; "At each moment, an internal pattern matcher searches for a production that
  matches the current state of the buffers."; "Only one such production can be executed at a given moment."; "Thus,
  in ACT-R, cognition unfolds as a succession of production firings."; rules carry "quantitative properties relevant
  to their selection".
- John E. Laird, Christian Lebiere and Paul S. Rosenbloom, "A Standard Model of the Mind: Toward a Common
  Computational Framework across Artificial Intelligence, Cognitive Science, Neuroscience, and Robotics", AI Magazine
  38 (2017), 13-26, abstract on aitopics.org: the model "began as an initial consensus at the 2013 AAAI Fall
  Symposium on Integrated Cognition"; a "synthesis across three existing cognitive architectures: ACT-R, Sigma, and
  Soar"; it "spans key aspects of structure and processing, memory and content, learning, and perception and motor".
  The site of the 2018 AAAI symposium "A Common Model of Cognition" (sm.ict.usc.edu): "Earlier work on this topic was
  under the banner of A Standard Model of the Mind", "with a change of name that was itself driven by a community
  consensus".
- English Wikipedia, "Society of Mind": Marvin Minsky, The Society of Mind (New York: Simon & Schuster, 1986), "270
  self-contained essays which are divided into 30 general chapters"; a mind "as a vast society of individually simple
  processes known as agents."; "The power of intelligence stems from our vast diversity, not from any single, perfect
  principle." (The Society of Mind, p. 308).

The rules, facts and scores of the production system are made up for this lesson, and much simpler than the rules of
Soar or ACT-R: conditions without variables, one score for each rule, and a choice that takes the highest score and,
on a tie, the first rule in the list. Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-architectures"
LANGS = ("en", "nl")
# ======== the course's numbers ============================================================================================

# a made-up production system that makes tea: each rule has a name, the facts it needs in working memory ("if"), the
# facts it takes out of working memory ("remove") and puts in ("add"), and a score for the choice between rules that fit
RULES = [
    {"name": "fill kettle", "if": ["want tea", "kettle empty"], "remove": ["kettle empty"], "add": ["kettle full"],
     "score": 2},
    {"name": "boil water", "if": ["kettle full"], "remove": ["kettle full"], "add": ["water hot"], "score": 2},
    {"name": "get cup", "if": ["want tea", "cup in cupboard"], "remove": ["cup in cupboard"], "add": ["cup on table"],
     "score": 1},
    {"name": "pour tea", "if": ["water hot", "cup on table"], "remove": ["water hot", "want tea"], "add": ["tea"],
     "score": 3},
]
START = ["want tea", "kettle empty", "cup in cupboard"]   # working memory before the first cycle
LATER = ["want tea", "water hot", "cup on table"]         # working memory after three cycles
SCORES = {rule["name"]: rule["score"] for rule in RULES}
CYCLES = 6   # the most cycles a run of the production system takes


def fits(conditions, memory):
    """True when every condition is in working memory, so a rule with these conditions can fire."""
    for condition in conditions:
        if condition not in memory:
            return False
    return True


def choose(fitting, scores):
    """Of the names of the rules that fit, the one with the highest score; the first one on a tie; "none" when no
    rule fits."""
    best = "none"
    top = 0
    for name in fitting:
        if scores[name] > top:
            best = name
            top = scores[name]
    return best


def fire(rule, memory) -> list:
    """Working memory after the rule fires: its remove facts out, its add facts in, at the end."""
    return [fact for fact in memory if fact not in rule["remove"]] + [f for f in rule["add"] if f not in memory]


def run(rules, memory, chooser=None) -> tuple:
    """The production system, cycle by cycle: for each cycle, the names of the rules that fit and the rule the
    chooser picks; it stops when no rule fits, when the chooser picks no rule that fits, or after CYCLES cycles.
    Gives the cycles and working memory at the end."""
    chooser = chooser or choose
    cycles = []
    memory = list(memory)
    for _ in range(CYCLES):
        fitting = [rule["name"] for rule in rules if fits(rule["if"], memory)]
        if not fitting:
            break
        chosen = chooser(list(fitting), {rule["name"]: rule["score"] for rule in rules})
        cycles.append((fitting, chosen))
        if chosen not in fitting:
            break
        memory = fire(next(rule for rule in rules if rule["name"] == chosen), memory)
    return cycles, memory


def rescored(name: str, score: int) -> list:
    """The rules with one score changed."""
    return [rule | {"score": score} if rule["name"] == name else dict(rule) for rule in RULES]


def numbers() -> dict:
    """The numbers the text and the tests use."""
    cycles, end = run(RULES, START)
    cup_first, cup_end = run(rescored("get cup", 3), START)
    return {
        "fitting_start": [r["name"] for r in RULES if fits(r["if"], START)],
        "fitting_later": [r["name"] for r in RULES if fits(r["if"], LATER)],
        "order": [chosen for _, chosen in cycles],
        "cycles": cycles,
        "end": end,
        "cup_first": [chosen for _, chosen in cup_first],
        "cup_end": cup_end,
        "example": [(c, c in START) for c in RULES[0]["if"]],
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:520px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "panels": ["production system", "Common Model", "society of mind"],
        "memory": "working memory",
        "rules": "if-then rules",
        "steps": ["fit", "choose", "fire"],
        "parts": ["rules", "facts", "perception", "motor"],
        "alt": "Three small figures. Production system: working memory above, if-then rules below, an arrow down marked "
               "fit, the word choose, and an arrow up marked fire. Common Model: working memory in the middle, joined "
               "to rules, facts, perception and motor. Society of mind: nine small circles, each joined to a few others "
               "by lines.",
    },
    "nl": {
        "panels": ["productiesysteem", "Common Model", "society of mind"],
        "memory": "werkgeheugen",
        "rules": "als-danregels",
        "steps": ["passen", "kiezen", "vuren"],
        "parts": ["regels", "feiten", "waarneming", "motoriek"],
        "alt": "Drie kleine figuren. Productiesysteem: boven het werkgeheugen, onder de als-danregels, een pijl omlaag "
               "met passen, het woord kiezen, en een pijl omhoog met vuren. Common Model: het werkgeheugen in het "
               "midden, verbonden met regels, feiten, waarneming en motoriek. Society of mind: negen kleine cirkels, "
               "elk met lijnen verbonden met een paar andere.",
    },
}

# the small agents of the society of mind: where each sits in its panel, and which pairs are joined
_AGENTS = [(20, 20), (47, 15), (78, 22), (30, 42), (58, 38), (86, 46), (18, 66), (48, 64), (80, 70)]
_LINKS = [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (3, 6), (4, 7), (5, 8), (6, 7), (7, 8), (1, 3)]


def _arrow(x: float, y1: float, y2: float) -> str:
    """A vertical arrow in ink from y1 to y2, with its head at y2."""
    d = 4 if y2 > y1 else -4
    head = f"{x - 3:.1f},{y2 - d:.1f} {x + 3:.1f},{y2 - d:.1f} {x:.1f},{y2:.1f}"
    return _line(x, y1, x, y2 - d, "var(--ea-ink-2)", 1.2) + f'<polygon points="{head}" style="fill:var(--ea-ink-2)"/>'


def idea_picture(lang: str) -> str:
    """Three panels in ink: a production system, the parts of the Common Model, and a society of small agents."""
    w = IDEA_TEXT[_lang(lang)]
    parts = []
    for i, name in enumerate(w["panels"]):
        x0 = 4 + i * 108
        parts.append(_rect(x0, 6, 102, 80, "none", "var(--ea-line)", rx=4))
        parts.append(_t(x0 + 51, 97, name, 7.5, 600, "var(--ea-ink-2)", "middle"))
    # a production system: rules look at working memory, one is chosen, and its firing changes working memory
    x0 = 4
    parts.append(_rect(x0 + 10, 14, 82, 16, "none", "var(--ea-ink-2)", rx=2))
    parts.append(_t(x0 + 51, 25, w["memory"], 7, 400, "var(--ea-ink)", "middle"))
    parts.append(_rect(x0 + 10, 62, 82, 16, "none", "var(--ea-ink-2)", rx=2))
    parts.append(_t(x0 + 51, 73, w["rules"], 7, 400, "var(--ea-ink)", "middle"))
    parts.append(_arrow(x0 + 20, 31, 61))
    parts.append(_arrow(x0 + 82, 61, 31))
    fit, choose_, fire_ = w["steps"]
    parts.append(_t(x0 + 24, 44, fit, 6.5, 400, "var(--ea-ink-2)", "start"))
    parts.append(_t(x0 + 78, 44, fire_, 6.5, 400, "var(--ea-ink-2)", "end"))
    parts.append(_t(x0 + 51, 54, choose_, 6.5, 600, "var(--ea-ink)", "middle"))
    # the Common Model: working memory in the middle, joined to the other four parts
    x0 = 112
    parts.append(_rect(x0 + 19, 37, 64, 14, "none", "var(--ea-ink-2)", rx=2))
    parts.append(_t(x0 + 51, 46.5, w["memory"], 6.5, 600, "var(--ea-ink)", "middle"))
    for k, label in enumerate(w["parts"]):
        bx, by = x0 + (4 if k % 2 == 0 else 54), (12 if k < 2 else 63)
        parts.append(_rect(bx, by, 44, 13, "none", "var(--ea-line)", rx=2))
        parts.append(_t(bx + 22, by + 9, label, 6.5, 400, "var(--ea-ink)", "middle"))
        inner_y, wm_y = (by + 13, 37) if k < 2 else (by, 51)
        parts.append(_line(bx + 22, inner_y, x0 + (40 if k % 2 == 0 else 62), wm_y, "var(--ea-ink-2)", 1))
    # a society of mind: small agents, each joined to a few others
    x0 = 220
    for a, b in _LINKS:
        (xa, ya), (xb, yb) = _AGENTS[a], _AGENTS[b]
        parts.append(_line(x0 + xa, 6 + ya, x0 + xb, 6 + yb, "var(--ea-ink-3)", 0.9))
    for x, y in _AGENTS:
        parts.append(f'<circle cx="{x0 + x:.1f}" cy="{6 + y:.1f}" r="4.0" '
                     'style="fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:1.2"/>')
    return _svg(102, w["alt"], parts)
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


YOURS_TEXT = {
    "en": {
        "fits": {
            "title": "Your fits() on the rules for tea",
            "intro": "The four made-up rules for making tea, each with its conditions, and two working memories: at "
                     "the start, and after three cycles. Each answer is what your `fits` gives for the conditions of "
                     "the rule and that working memory.",
            "none": "Once your `fits` gives back `True` or `False` for every rule, the answers appear here.",
            "right": "Right: at the start, two rules fit, `fill kettle` and `get cup`; after three cycles, only "
                     "`pour tea`. Which of the two at the start should fire first?",
            "off": "Some answers differ from the course's, marked with a dashed box. Does your function give `False` "
                   "as soon as one condition is missing, and `True` only when all of them are there?",
        },
        "choose": {
            "title": "Your choose() runs the production system",
            "intro": "The production system for tea, run with your `choose`: in each cycle, the rules that fit with "
                     "their scores, and the rule your `choose` picks, which then fires. The run stops when no rule "
                     "fits, or when your `choose` picks no rule that fits.",
            "none": "Once your `choose` gives back a string for every cycle, the run appears here.",
            "right": "Right: four cycles, and then no rule fits, since the tea is made. Give `get cup` a score of 3: "
                     "which rule fires first, and is the tea still made?",
            "off": "Some choices differ from the course's, marked with a dashed box. Does your test keep the rule "
                   "with the highest score, and the first one on a tie?",
        },
        "head": ["rule", "conditions", "start", "later"],
        "memories": ["start: ", "later: "],
        "run_head": ["cycle", "rules that fit, with their scores", "your choice"],
        "done": "no rule fits: the run stops",
        "end": "working memory at the end: ",
        "alt_fits": "the answers your fits gives, at the start and later: {values}",
        "alt_choose": "the rules your choose picks, cycle by cycle: {values}",
    },
    "nl": {
        "fits": {
            "title": "Je fits() op de regels voor thee",
            "intro": "De vier verzonnen regels om thee te zetten, elk met de voorwaarden, en twee werkgeheugens: aan "
                     "het begin, en na drie cycli. Elk antwoord is wat je `fits` geeft voor de voorwaarden van de "
                     "regel en dat werkgeheugen.",
            "none": "Zodra je `fits` voor elke regel `True` of `False` teruggeeft, verschijnen hier de antwoorden.",
            "right": "Goed: aan het begin passen twee regels, `fill kettle` en `get cup`; na drie cycli alleen "
                     "`pour tea`. Welke van de twee hoort aan het begin als eerste te vuren?",
            "off": "Sommige antwoorden wijken af van de course; daar staat een gestippeld kader. Geeft je functie "
                   "`False` zodra er één voorwaarde ontbreekt, en `True` alleen als alle voorwaarden er zijn?",
        },
        "choose": {
            "title": "Je choose() laat het productiesysteem lopen",
            "intro": "Het productiesysteem voor thee, met je `choose`: in elke cyclus de regels die passen, met de "
                     "scores, en de regel die je `choose` kiest; deze regel vuurt daarna. De run stopt als er geen "
                     "regel past, of als je `choose` geen passende regel kiest.",
            "none": "Zodra je `choose` in elke cyclus een string teruggeeft, verschijnt hier de run.",
            "right": "Goed: vier cycli, en daarna past er geen regel meer, want de thee is klaar. Geef `get cup` een "
                     "score van 3: welke regel vuurt dan als eerste, en komt er nog steeds thee?",
            "off": "Sommige keuzes wijken af van de course; daar staat een gestippeld kader. Houdt je test de regel "
                   "met de hoogste score over, en bij een gelijke stand de eerste?",
        },
        "head": ["regel", "voorwaarden", "begin", "later"],
        "memories": ["begin: ", "later: "],
        "run_head": ["cyclus", "regels die passen, met de scores", "je keuze"],
        "done": "geen regel past: de run stopt",
        "end": "werkgeheugen aan het eind: ",
        "alt_fits": "de antwoorden die je fits geeft, aan het begin en later: {values}",
        "alt_choose": "de regels die je choose kiest, cyclus na cyclus: {values}",
    },
}


def _answer(value) -> str:
    """A value as the picture shows it: the learner's own string, cut short; anything else as its repr."""
    text_ = value if type(value) is str else repr(value)
    return text_ if len(text_) <= 12 else text_[:11] + "…"


def fits_svg(got: list, lang: str) -> tuple:
    """For every rule, its conditions and the learner's answer at the start and later; a dashed box where the course
    says otherwise."""
    words_ = YOURS_TEXT[lang]
    xs = [6, 70, 262, 306]
    parts, off = [], False
    for x, name in zip(xs, words_["head"]):
        parts.append(_t(x, 12, name, 7, 600, "var(--ea-ink-2)", "start" if x < 200 else "middle"))
    parts.append(_line(4, 17, 326, 17, "var(--ea-line)", 1))
    for i, rule in enumerate(RULES):
        y = 30 + i * 14
        parts.append(_t(6, y, rule["name"], 7, 400, "var(--ea-ink)", font=_MONO))
        parts.append(_t(70, y, " + ".join(rule["if"]), 6.5, 400, "var(--ea-ink-2)", font=_MONO))
        for k, memory in enumerate((START, LATER)):
            value, want = got[k][i], fits(rule["if"], memory)
            x = xs[2 + k]
            wrong = value != want
            if wrong:
                off = True
                parts.append(_rect(x - 18, y - 9, 36, 12, "none", "var(--ea-ink-3)", "2 1.5", 2))
            color = "var(--ea-loss-text)" if wrong else "var(--ea-pred)"
            parts.append(_t(x, y, _answer(value), 7, 700, color, "middle"))
    parts.append(_line(4, 86, 326, 86, "var(--ea-line)", 1))
    for k, memory in enumerate((START, LATER)):
        parts.append(_t(6, 98 + k * 11, words_["memories"][k] + ", ".join(memory), 6.5, 400, "var(--ea-ink-2)",
                        font=_MONO))
    values = "; ".join(f"{r['name']}: {_answer(a)}, {_answer(b)}" for r, a, b in zip(RULES, got[0], got[1]))
    return _svg(114, words_["alt_fits"].format(values=values), parts), off


def choose_svg(cycles: list, end: list, lang: str) -> tuple:
    """For every cycle of the run, the rules that fit with their scores and the learner's choice; a dashed box where
    the course would choose otherwise, and the working memory at the end."""
    words_ = YOURS_TEXT[lang]
    parts, off = [], False
    parts.append(_t(16, 12, words_["run_head"][0], 7, 600, "var(--ea-ink-2)", "middle"))
    parts.append(_t(34, 12, words_["run_head"][1], 7, 600, "var(--ea-ink-2)", "start"))
    parts.append(_t(276, 12, words_["run_head"][2], 7, 600, "var(--ea-ink-2)", "middle"))
    parts.append(_line(4, 17, 326, 17, "var(--ea-line)", 1))
    y = 30
    for n, (fitting, chosen) in enumerate(cycles):
        y = 30 + n * 14
        parts.append(_t(16, y, str(n + 1), 7, 400, "var(--ea-ink-2)", "middle"))
        listed = ", ".join(f"{name} {SCORES[name]}" for name in fitting)
        parts.append(_t(34, y, listed, 6.5, 400, "var(--ea-ink)", font=_MONO))
        wrong = chosen != choose(fitting, SCORES)
        if wrong:
            off = True
            parts.append(_rect(276 - 34, y - 9, 68, 12, "none", "var(--ea-ink-3)", "2 1.5", 2))
        color = "var(--ea-loss-text)" if wrong else "var(--ea-pred)"
        parts.append(_t(276, y, _answer(chosen), 7, 700, color, "middle", font=_MONO))
    y = 30 + len(cycles) * 14
    if not cycles or cycles[-1][1] in cycles[-1][0]:
        parts.append(_t(34, y, words_["done"], 6.5, 400, "var(--ea-ink-2)"))
        y += 14
    parts.append(_line(4, y - 6, 326, y - 6, "var(--ea-line)", 1))
    parts.append(_t(6, y + 6, words_["end"] + ", ".join(end), 6.5, 400, "var(--ea-ink-2)", font=_MONO))
    values = ", ".join(_answer(chosen) for _, chosen in cycles)
    return _svg(y + 12, words_["alt_choose"].format(values=values), parts), off


def fits_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["fits"]
    fn = _fn(seen)

    def run_():
        rows = []
        for memory in (START, LATER):
            row = []
            for rule in RULES:
                value = fn(copy.deepcopy(rule["if"]), copy.deepcopy(memory))
                if type(value) is not bool:
                    raise ValueError("not an answer")
                row.append(value)
            rows.append(row)
        return rows

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = fits_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def choose_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["choose"]
    fn = _fn(seen)

    def chooser(fitting, scores):
        value = fn(copy.deepcopy(fitting), copy.deepcopy(scores))
        if type(value) is not str:
            raise ValueError("not a name")
        return value

    def run_():
        return run(copy.deepcopy(RULES), list(START), chooser)

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not tuple:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = choose_svg(got[0], got[1], lang)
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

# ======== the exercises ===================================================================================================

# exercise 1: fits
_F_HEAD = ("def fits(conditions, memory):\n"
           "    for condition in conditions:\n")
_F_END = ("            return False\n"
          "    return True\n")


def _fg(fill: str) -> str:
    return _F_HEAD + f"        if {fill}:\n" + _F_END


_F_START = _fg("...")
_F = _fg("condition not in memory")
_F_PRESENT = _fg("condition in memory")
_F_LIST = _fg("conditions not in memory")
_F_OWN = _fg("condition not in conditions")
_F_FIRST = _fg("conditions[0] not in memory")

# exercise 2: choose
_K_HEAD = ("def choose(fitting, scores):\n"
           "    best = \"none\"\n"
           "    top = 0\n"
           "    for name in fitting:\n")
_K_END = ("            best = name\n"
          "            top = scores[name]\n"
          "    return best\n")


def _kg(fill: str) -> str:
    return _K_HEAD + f"        if {fill}:\n" + _K_END


_K_START = _kg("...")
_K = _kg("scores[name] > top")
_K_LAST = _kg("scores[name] > 0")
_K_NEVER = _kg("scores[name] < top")
_K_NAMES = _kg("name > best")
_K_TIE = _kg("scores[name] >= top")

EXERCISES = {
    "fits": FunctionBox(
        name="fits",
        function="fits",
        start=_F_START,
        solution=_F,
        visible=[(["want tea", "kettle empty"], ["want tea", "kettle empty", "cup in cupboard"]),
                 (["kettle full"], ["want tea", "kettle empty", "cup in cupboard"]),
                 (["water hot", "cup on table"], ["cup on table", "water hot", "want tea"])],
        hidden=[(["want tea", "cup on table"], ["want tea"]), ([], ["tea"]), ([], []), (["tea"], []),
                (["water hot", "cup on table"], ["want tea", "water hot", "cup in cupboard"]),
                (["want tea", "kettle empty"], ["kettle empty"]), (["want tea", "cup in cupboard"], START),
                (["kettle full", "want tea"], ["want tea", "kettle full"]), (["water hot", "cup on table"], LATER)],
        python_values=True,
        first=[_DOTS],
        picture=fits_picture,
        mistakes=[
            Mistake("present", wrong=_F_PRESENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function says the rule does not fit as soon as a condition is in working memory. Which conditions should stop the rule?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zegt dat de regel niet past zodra er een voorwaarde in het werkgeheugen staat. Welke voorwaarden horen de regel tegen te houden?"),
            Mistake("list", wrong=_F_LIST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test looks for the whole list `conditions` among the facts, and a list is never one of the facts. Which name holds the one condition the loop is at?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test zoekt de hele lijst `conditions` tussen de feiten, en een lijst is nooit een van de feiten. Welke naam bevat de ene voorwaarde waar de loop is?"),
            Mistake("own", wrong=_F_OWN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test looks for each condition in its own list, where it always is, so your function says every rule fits. Where should it look for the condition?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test zoekt elke voorwaarde in de eigen lijst, waar de voorwaarde altijd staat, dus zegt je functie dat elke regel past. Waar hoort de functie de voorwaarde te zoeken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a condition that is missing from working memory: `condition` is the condition the loop is at, and `memory` the list of facts.",
                      "nl": "Vervang de `...` door de test voor een voorwaarde die in het werkgeheugen ontbreekt: `condition` is de voorwaarde waar de loop is, en `memory` de lijst met feiten."},
            "arguments": {"en": "The check calls `{call}`, with a list of conditions and a list of facts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(conditions, memory)`?",
                          "nl": "De check roept `{call}` aan, met een lijst voorwaarden en een lijst feiten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(conditions, memory)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your test true exactly for a condition that is not in `memory`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je test precies waar voor een voorwaarde die niet in `memory` staat?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`: here, the first condition is in working memory and a later one is not. Does your test look at `condition`, the condition the loop is at?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier staat de eerste voorwaarde in het werkgeheugen en een latere niet. Kijkt je test naar `condition`, de voorwaarde waar de loop is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return True`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return True`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which rules fit at the start, and why does `boil water` not fit yet?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke regels passen aan het begin, en waarom past `boil water` nog niet?"},
        },
    ),
    "choose": FunctionBox(
        name="choose",
        function="choose",
        start=_K_START,
        solution=_K,
        visible=[(["fill kettle", "get cup"], {"fill kettle": 2, "get cup": 1}),
                 (["get cup", "pour tea"], {"get cup": 1, "pour tea": 3}),
                 ([], {"pour tea": 3})],
        hidden=[(["fill kettle", "boil water"], {"fill kettle": 2, "boil water": 2}), (["get cup"], SCORES),
                (["get cup", "boil water", "pour tea", "fill kettle"], SCORES), (["boil water", "get cup"], SCORES),
                (["a", "b", "c"], {"a": 1, "b": 5, "c": 2}), (["get cup", "fill kettle"], {"get cup": 3, "fill kettle": 2}),
                (["boil water", "fill kettle", "get cup"], {"boil water": 1, "fill kettle": 1, "get cup": 1}), ([], {})],
        python_values=True,
        first=[_DOTS],
        picture=choose_picture,
        mistakes=[
            Mistake("last", wrong=_K_LAST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test is true for every rule, so the last rule in the list wins, whatever its score. What should the score of `name` beat?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test is waar voor elke regel, dus wint de laatste regel van de lijst, met welke score ook. Wat hoort de score van `name` te verslaan?"),
            Mistake("never", wrong=_K_NEVER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test is never true here, so your function never keeps a rule. Should the score of `name` be smaller than `top`, or larger?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test is hier nooit waar, dus houdt je functie nooit een regel over. Hoort de score van `name` kleiner te zijn dan `top`, of groter?"),
            Mistake("names", wrong=_K_NAMES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test compares the names of the rules, letter by letter, not their scores. Which value holds the score of `name`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test vergelijkt de namen van de regels, letter voor letter, en niet de scores. Welke waarde bevat de score van `name`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a rule whose score beats the best so far: `scores` holds the score of each rule, and `top` the highest score so far.",
                      "nl": "Vervang de `...` door de test voor een regel met een score boven de beste tot nu toe: `scores` bevat de score van elke regel, en `top` de hoogste score tot nu toe."},
            "arguments": {"en": "The check calls `{call}`, with a list of names and a dictionary of scores, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(fitting, scores)`?",
                          "nl": "De check roept `{call}` aan, met een lijst namen en een dictionary met scores, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(fitting, scores)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your test true exactly when the score of `name` is larger than `top`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je test precies waar als de score van `name` groter is dan `top`?"},
            "almost": {"en": "Right for the cases the check shows first, where no two scores are the same. But `{call}` gives `{got}`, and it should give `{want}`: here, two rules have the same score, and the first one should win. Should a score equal to `top` take its place?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar geen twee scores gelijk zijn. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier hebben twee regels dezelfde score, en hoort de eerste te winnen. Hoort een score gelijk aan `top` de plaats in te nemen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return best`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return best`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: in the first cycle, two rules fit; which one fires, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in de eerste cyclus passen twee regels; welke vuurt er, en waarom?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["fits", "choose", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("fits", _F_START, "empty", None),
    ("fits", "", "empty", None),
    ("fits", _F, "correct", None),
    ("fits", _fg("not condition in memory"), "correct", None),
    ("fits", _F_PRESENT, "wrong", "present"),
    ("fits", _F_LIST, "wrong", "list"),
    ("fits", _F_OWN, "wrong", "own"),
    ("fits", _fg("False"), "wrong", "own"),
    ("fits", _F_FIRST, "almost", None),
    ("fits", _fg("condition == \"tea\""), "wrong", None),
    ("fits", _fg("condition not in memmory"), "error", None),
    ("fits", _F.replace("def fits(conditions, memory):", "def fits(conditions):"), "error", "arguments"),
    ("fits", _F.replace("    return True\n", "    if memory == \"!\":\n        return True\n"), "wrong", "unreached"),
    ("fits", _F.replace("            return False\n", "            answer = False\n").replace(
        "    return True\n", "    answer = True\n"), "wrong", "no-return"),
    ("fits", _F.replace("            return False\n", "            print(False)\n").replace(
        "    return True\n", "    print(True)\n"), "wrong", "prints"),
    ("fits", _F.replace("    for condition in conditions:\n", "    extra = ...\n    for condition in conditions:\n"),
     "wrong", "dots-left"),
    ("fits", "x = 1\n", "wrong", "no-function"),
    ("choose", _K_START, "empty", None),
    ("choose", "", "empty", None),
    ("choose", _K, "correct", None),
    ("choose", _kg("top < scores[name]"), "correct", None),
    ("choose", _K_LAST, "wrong", "last"),
    ("choose", _kg("name in scores"), "wrong", "last"),
    ("choose", _K_NEVER, "wrong", "never"),
    ("choose", _K_NAMES, "wrong", "names"),
    ("choose", _K_TIE, "almost", None),
    ("choose", _kg("scores[name] > 2"), "wrong", None),
    ("choose", _kg("score[name] > top"), "error", None),
    ("choose", _K.replace("def choose(fitting, scores):", "def choose(fitting):"), "error", "arguments"),
    ("choose", _K.replace("    return best\n", "    if top < 0:\n        return best\n"), "wrong", "unreached"),
    ("choose", _K.replace("    return best\n", "    answer = best\n"), "wrong", "no-return"),
    ("choose", _K.replace("    return best\n", "    print(best)\n"), "wrong", "prints"),
    ("choose", _K.replace("    top = 0\n", "    top = 0\n    extra = ...\n"), "wrong", "dots-left"),
    ("choose", "x = 1\n", "wrong", "no-function"),
]
