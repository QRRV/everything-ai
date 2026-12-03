# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-productivity-studies: effect gives the effect of AI in percent, the mean of a group with AI
against the mean of a group without; effect_by_level gives that effect for the made-up agents of one experience level;
points gives the difference in the share of correct answers between consultants with and without AI, in percentage
points.

Sources, read on 3 December 2026.
- Erik Brynjolfsson, Danielle Li and Lindsey R. Raymond, Generative AI at Work, NBER Working Paper 31161, April 2023,
  revised November 2023, https://www.nber.org/papers/w31161; The Quarterly Journal of Economics 140(2), 2025, pages
  889-942: "using data from 5,179 customer support agents."; "Access to the tool increases productivity, as measured
  by issues resolved per hour, by 14% on average"; "including a 34% improvement for novice and low-skilled workers";
  "but with minimal impact on experienced and highly skilled workers."; "We provide suggestive evidence that the AI
  model disseminates the best practices of more able workers"; "and helps newer workers move down the experience
  curve."
- Fabrizio Dell'Acqua, Edward McFowland III, Ethan Mollick, Hila Lifshitz-Assaf, Katherine C. Kellogg, Saran
  Rajendran, Lisa Krayer, François Candelon and Karim R. Lakhani, Navigating the Jagged Technological Frontier: Field
  Experimental Evidence of the Effects of AI on Knowledge Worker Productivity and Quality, Harvard Business School
  Working Paper 24-013, 22 September 2023,
  https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf: "In our study conducted with Boston
  Consulting Group, a global management consulting firm,"; "The pre-registered experiment involved 758 consultants
  comprising about 7% of the individual contributor-level consultants at the company."; "the capabilities of AI
  create a “jagged technological frontier” where some tasks are easily done by AI,"; "they completed 12.2% more tasks
  on average, and completed tasks"; "25.1% more quickly), and produced significantly higher quality results (more than
  40% higher quality compared to a control group)."; for a task outside the frontier, consultants using AI "were 19
  percentage points less likely to produce correct solutions compared to those without AI."; the bottom half by skill
  "exhibited the most substantial surge in performance, 43%, compared to the top-half-skill subjects, 17%."
- METR (Joel Becker, Nate Rush, Elizabeth Barnes and David Rein), Measuring the Impact of Early-2025 AI on Experienced
  Open-Source Developer Productivity, 10 July 2025,
  https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/, and arXiv:2507.09089, version 2 of 25 July
  2025, https://arxiv.org/abs/2507.09089: "16 developers with moderate AI experience complete 246 tasks in mature
  projects"; "Each task is randomly assigned to allow or disallow usage of early 2025 AI tools."; "developers
  forecast that allowing AI will reduce completion time by 24%."; "developers estimate that allowing AI reduced
  completion time by 20%."; "When developers are allowed to use AI tools, they take 19% longer to complete issues";
  "primarily Cursor Pro with Claude 3.5/3.7 Sonnet—frontier models at the time of the study"; "We view this result as
  a snapshot of early-2025 AI capabilities in one relevant setting"; the page now adds: "These results are out of
  date." and "In February 2026, we published new data on the productivity impact of late-2025 AI tools."

The agents, their numbers per hour and the answers of the consultants are made up by the course: they show the ideas
of the sources, not their measurements. The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

import numpy as np
import pandas as pd   # here, so the first import of pandas never counts against the time limit of a check

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake
LESSON = "soc-productivity-studies"
LANGS = ("en", "nl")

# made-up support centers: for each, the issues resolved per hour by each agent with an AI assistant, and by each agent
# without one; north and south are symmetric, so their median equals their mean, and east has one very fast agent
CENTERS = {
    "north": ([1.88, 2.08, 2.18, 2.28, 2.28, 2.38, 2.48, 2.68], [1.5, 1.7, 1.8, 1.9, 2.0, 2.0, 2.1, 2.2, 2.3, 2.5]),
    "south": ([3.06, 3.36, 3.66], [3.0, 3.0, 3.2, 3.4, 3.4]),
    "east": ([1.0, 1.2, 1.4, 4.0], [1.0, 1.1, 1.2]),
}
WITH_AI, WITHOUT = CENTERS["north"]
# a made-up center where agents with AI resolved fewer issues
SLOW_AI, SLOW = [1.8, 1.9, 2.0, 2.1], [2.0, 2.1, 2.2, 2.3, 2.4]
# made-up agents at three levels of experience, in a group with an AI assistant or in the control group without one
LEVELS = ["novice", "middle", "experienced"]
_RESOLVED = {
    ("novice", "ai"): [1.81, 2.01, 2.21], ("novice", "control"): [1.4, 1.5, 1.6, 1.5],
    ("middle", "ai"): [2.6, 2.8, 3.0, 2.8], ("middle", "control"): [2.3, 2.5, 2.7],
    ("experienced", "ai"): [2.93, 3.03, 3.13], ("experienced", "control"): [2.9, 3.0, 3.1],
}
AGENTS = pd.DataFrame([(level, group, v) for (level, group), values in _RESOLVED.items() for v in values],
                      columns=["level", "group", "resolved"])
# made-up answers of consultants, 1 for a correct solution and 0 for a wrong one, on a task inside the jagged
# frontier and on a task outside it, with AI and without
INSIDE_AI, INSIDE = [1, 1, 1, 0, 1, 1, 1, 1, 1, 1], [1, 0, 1, 1, 0, 1, 1, 0, 1, 1]
OUTSIDE_AI, OUTSIDE = [0, 1, 1, 0, 1, 0, 1, 1, 0, 1], [1, 1, 0, 1, 1, 1, 1, 0, 1, 1]


def effect(with_ai, without):
    """The effect of AI in percent: the mean of the group with AI against the mean of the group without, rounded to 1
    decimal."""
    gain = np.mean(with_ai) / np.mean(without) - 1
    return round(100 * gain, 1)


def effect_by_level(table, level):
    """The effect of AI in percent for the agents of one level of experience."""
    rows = table[table["level"] == level]
    means = rows.groupby("group")["resolved"].mean()
    return round(100 * (means["ai"] / means["control"] - 1), 1)


def points(with_ai, without):
    """The difference in the share of correct answers, with AI minus without, in percentage points."""
    diff = np.mean(with_ai) - np.mean(without)
    return round(100 * diff, 1)


def _means(table, level) -> dict:
    rows = table[table["level"] == level]
    return {k: round(float(v), 2) for k, v in rows.groupby("group")["resolved"].mean().items()}


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "effects": {name: float(effect(*pair)) for name, pair in CENTERS.items()},
        "medians": {name: float(round(100 * (np.median(a) / np.median(b) - 1), 1)) for name, (a, b) in CENTERS.items()},
        "means": {name: (round(float(np.mean(a)), 2), round(float(np.mean(b)), 2)) for name, (a, b) in CENTERS.items()},
        "slow": float(effect(SLOW_AI, SLOW)),
        "levels": {level: float(effect_by_level(AGENTS, level)) for level in LEVELS},
        "level_means": {level: _means(AGENTS, level) for level in LEVELS},
        "all_agents": float(round(100 * (AGENTS[AGENTS["group"] == "ai"]["resolved"].mean()
                                         / AGENTS[AGENTS["group"] == "control"]["resolved"].mean() - 1), 1)),
        "inside": float(points(INSIDE_AI, INSIDE)),
        "outside": float(points(OUTSIDE_AI, OUTSIDE)),
        "shares": {k: float(np.mean(v)) for k, v in
                   {"inside_ai": INSIDE_AI, "inside": INSIDE, "outside_ai": OUTSIDE_AI, "outside": OUTSIDE}.items()},
    }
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
        "title": "Three experiments, three answers",
        "panels": [
            {"head": "Customer support: issues resolved per hour",
             "rows": [("all agents", 14, "+14%"), ("novice and low-skilled", 34, "+34%"),
                      ("experienced and highly skilled", 0, "minimal")]},
            {"head": "Consultants: inside and outside the frontier",
             "rows": [("inside: speed", 25.1, "25.1% faster"), ("inside: quality", 40, "over 40% better"),
                      ("outside: correct", -19, "19 points less")]},
            {"head": "Experienced developers: time per task",
             "rows": [("expected before", -24, "24% faster"), ("felt afterwards", -20, "20% faster"),
                      ("measured", 19, "19% slower")]},
        ],
        "sources": ["Brynjolfsson, Li and Raymond (2023); Dell'Acqua and others (2023);",
                    "METR (2025). Bars to the right: more output, or more time per task."],
        "alt": "Three small charts of reported numbers. Customer support: issues resolved per hour rose 14 percent for "
               "all agents and 34 percent for novice and low-skilled agents, with minimal change for experienced and "
               "highly skilled agents. Consultants: on a task inside the frontier 25.1 percent faster and more than "
               "40 percent better quality, on a task outside it 19 percentage points less often correct. Experienced "
               "developers expected to be 24 percent faster with AI and felt 20 percent faster afterwards, but took "
               "19 percent longer per task.",
    },
    "nl": {
        "title": "Drie experimenten, drie antwoorden",
        "panels": [
            {"head": "Klantenservice: opgeloste vragen per uur",
             "rows": [("alle medewerkers", 14, "+14%"), ("beginners en minder vaardig", 34, "+34%"),
                      ("ervaren en zeer vaardig", 0, "minimaal")]},
            {"head": "Consultants: binnen en buiten de frontier",
             "rows": [("binnen: snelheid", 25.1, "25,1% sneller"), ("binnen: kwaliteit", 40, "ruim 40% beter"),
                      ("buiten: goed", -19, "19 procentpunt minder")]},
            {"head": "Ervaren ontwikkelaars: tijd per taak",
             "rows": [("verwacht vooraf", -24, "24% sneller"), ("gevoel achteraf", -20, "20% sneller"),
                      ("gemeten", 19, "19% trager")]},
        ],
        "sources": ["Brynjolfsson, Li en Raymond (2023); Dell'Acqua en anderen (2023);",
                    "METR (2025). Balken naar rechts: meer werk, of meer tijd per taak."],
        "alt": "Drie kleine grafieken met gemelde getallen. Klantenservice: het aantal opgeloste vragen per uur steeg "
               "met 14 procent voor alle medewerkers en met 34 procent voor beginners en minder vaardige "
               "medewerkers, met een minimale verandering voor ervaren en zeer vaardige medewerkers. Consultants: bij "
               "een taak binnen de frontier 25,1 procent sneller en ruim 40 procent betere kwaliteit, bij een taak "
               "erbuiten 19 procentpunt minder vaak goed. Ervaren ontwikkelaars verwachtten 24 procent sneller te "
               "zijn met AI en voelden zich achteraf 20 procent sneller, en deden toch 19 procent langer over een "
               "taak.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text of the lesson writes it, with a decimal comma in Dutch and a real minus sign."""
    text_ = f"{v:g}" if v >= 0 else "−" + f"{-v:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


_IZ, _IPX = 186.0, 1.7   # the idea picture: the zero line of every panel, and the pixels for one percent


def idea_picture(lang: str) -> str:
    """Three small charts in ink only, of the numbers the three studies report: a bar per number from a zero line,
    to the right for more output or more time per task, with the number as the study gives it to the right of the
    zero line."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink)]
    y = 36
    for panel in w["panels"]:
        parts.append(_t(8, y, panel["head"], 8.5, 700, ink2))
        top = y + 6
        for k, (label, value, shown) in enumerate(panel["rows"]):
            ry = top + 6 + 15 * k
            end = _IZ + value * _IPX
            parts += [_t(8, ry + 3, label, 8, 500, ink2),
                      _rect(min(_IZ, end), ry - 4, max(abs(end - _IZ), 1.5), 8, ink3, "none", rx=1.5)]
            parts.append(_t(max(end, _IZ) + 4, ry + 3, shown, 8, 600, ink))
        parts.append(_line(_IZ, top, _IZ, top + 6 + 15 * len(panel["rows"]) - 6, ink3, 0.9))
        y = top + 6 + 15 * len(panel["rows"]) + 10
    parts += [_line(8, y - 6, 322, y - 6, ink3, 0.8),
              _t(8, y + 6, w["sources"][0], 8, 500, ink3), _t(8, y + 17, w["sources"][1], 8, 500, ink3)]
    return _svg(y + 24, w["alt"], parts)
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


# ======== the pictures of the learner's functions =======================================================================

YOURS_TEXT = {
    "en": {
        "yours": {"effect": "your effect", "effect_by_level": "your effect_by_level", "points": "your points"},
        "alt": {"effect": "For each made-up support center, the issues resolved per hour by each agent with and "
                          "without AI, with the means, and the effect in percent your effect gives: {rows}.",
                "effect_by_level": "For each level of experience, the effect of AI in percent your effect_by_level "
                                   "gives: {rows}.",
                "points": "For a task inside and a task outside the frontier, the answers of the made-up consultants "
                          "with and without AI, and the difference in percentage points your points gives: {rows}."},
        "effect": {
            "title": "Your effect, center by center",
            "intro": "For three made-up support centers, a dot for each agent at the issues it resolves per hour, "
                     "with AI and without, and a gray line at the mean of each group. The cell on the right holds the "
                     "effect in percent your effect gives for the center.",
            "none": "No picture yet: once your function gives a number for each center, it appears here.",
            "right": "Right: with AI, agents resolve 14 percent more issues per hour in the north, and 5 percent more "
                     "in the south. In the east, one very fast agent pulls the mean with AI up to 1.9, while the middle "
                     "agent resolves 1.3. The mean counts every issue resolved, so it fits the work a team gets done; "
                     "the dots show how much one agent weighs.",
            "median": "Your numbers follow the middle agent of each group, the median. In the east, one very fast "
                      "agent resolves 4 issues per hour: does the mean count those issues?",
            "swapped": "Your numbers measure the group without AI against the group with AI. Which group is the base "
                       "to compare with?",
            "ratio": "Your numbers are around 100, the whole ratio. What do you subtract to keep only the change?",
            "difference": "Your numbers are the difference in issues per hour, times 100. By what do you divide to get "
                          "a share?",
            "sum": "Your numbers compare the sums, and the groups differ in size. Which number of a group does not "
                   "grow with its size?",
            "hundred": "Your numbers are 100 times too large: the `return` line already multiplies by 100. Which part "
                       "should stay a share?",
            "off": "Some numbers differ from the course. Does your code divide the mean with AI by the mean without "
                   "AI, and subtract 1?",
            "elsewhere": "Right for these three centers, but not in every case of the check. Does your code use the "
                         "lists it gets?",
            "with": "with AI",
            "without": "without",
            "axis": "issues resolved per hour",
            "head": "effect in %",
            "centers": {"north": "north", "south": "south", "east": "east"},
            "count": "right for {n} of 3 centers",
        },
        "effect_by_level": {
            "title": "Your effect_by_level, level by level",
            "intro": "For each level of experience, the mean number of issues resolved per hour in the control group "
                     "and with AI, then a bar as long as the effect your effect_by_level(C.AGENTS, level) gives, with "
                     "a gray line at the course's answer.",
            "none": "No picture yet: once your function gives a number for each level, it appears here.",
            "right": "Right: novices gain 34 percent, middle agents 12, and experienced agents 1. Without AI, the "
                     "experienced agents resolve 1.5 issues per hour more than the novices; with AI, 1.02 more. The gap "
                     "narrows: skill leveling.",
            "fixed": "Every level gets the effect of the novices. Does your code use the level it gets?",
            "other": "Your bars show the effect of the other levels together. Which sign keeps the rows of this "
                     "level?",
            "all": "Every level gets the effect of all agents together, 17 percent. How do you keep only the rows of "
                   "one level?",
            "off": "Some numbers differ from the course. Does your code keep the rows of one level, then compare the "
                   "mean with AI with the mean of the control group?",
            "elsewhere": "Right for C.AGENTS, but not in every case of the check. Does your code use the table it "
                         "gets?",
            "means": "{control} → {ai} per hour",
            "head": "effect in %",
            "count": "right for {n} of 3 levels",
        },
        "points": {
            "title": "Your points, inside and outside the frontier",
            "intro": "For a task inside the frontier and a task outside it, a square for each made-up consultant, "
                     "filled for a correct solution, with AI and without. The bar on the right is as long as the "
                     "difference your points gives, in percentage points, with a gray line at the course's answer.",
            "none": "No picture yet: once your function gives a number for each task, it appears here.",
            "right": "Right: inside the frontier, 9 of 10 consultants with AI are correct against 7 of 10 without, 20 "
                     "points more. Outside the frontier, 6 against 8, 20 points fewer. The same tool helps on one task "
                     "and hurts on the other.",
            "relative": "Your numbers are changes in percent of the share without AI. Which sign gives a difference "
                        "in percentage points?",
            "swapped": "Your numbers have the wrong sign: your code takes the share without AI minus the share with "
                       "AI. Which group comes first?",
            "sums": "Your numbers are differences in counts, times 100. Which function of NumPy gives the share of "
                    "ones?",
            "one_mean": "Your numbers are the share correct with AI alone. What do you subtract?",
            "abs": "Your numbers are never below zero, and outside the frontier, AI makes the answers worse. What "
                   "should the sign say?",
            "off": "Some numbers differ from the course. Does your code take the mean with AI minus the mean without "
                   "AI?",
            "elsewhere": "Right for these two tasks, but not in every case of the check. What if the groups differ "
                         "in size?",
            "inside": "inside the frontier",
            "outside": "outside the frontier",
            "with": "with AI",
            "without": "without",
            "share": "{k} of {n}",
            "head": "points",
            "count": "right for {n} of 2 tasks",
        },
    },
    "nl": {
        "yours": {"effect": "jouw effect", "effect_by_level": "jouw effect_by_level", "points": "jouw points"},
        "alt": {"effect": "Voor elk verzonnen klantenservicecentrum de opgeloste vragen per uur van elke medewerker "
                          "met en zonder AI, met de gemiddelden, en het effect in procent uit jouw effect: {rows}.",
                "effect_by_level": "Voor elk ervaringsniveau het effect van AI in procent uit jouw effect_by_level: "
                                   "{rows}.",
                "points": "Voor een taak binnen en een taak buiten de frontier de antwoorden van de verzonnen "
                          "consultants met en zonder AI, en het verschil in procentpunten uit jouw points: {rows}."},
        "effect": {
            "title": "Jouw effect, centrum voor centrum",
            "intro": "Voor drie verzonnen klantenservicecentra een stip voor elke medewerker bij het aantal opgeloste "
                     "vragen per uur, met AI en zonder, en een grijze lijn bij het gemiddelde van elke groep. Het vakje "
                     "rechts bevat het effect in procent uit jouw effect voor het centrum.",
            "none": "Nog geen afbeelding: zodra je functie voor elk centrum een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: met AI lossen medewerkers in het noorden 14 procent meer vragen per uur op, en in het "
                     "zuiden 5 procent meer. In het oosten trekt één heel snelle medewerker het gemiddelde met AI "
                     "omhoog naar 1,9, terwijl de middelste medewerker 1,3 vragen oplost. Het gemiddelde telt elke "
                     "opgeloste vraag mee, en past zo bij het werk van een heel team; de stippen laten zien hoe zwaar "
                     "één medewerker weegt.",
            "median": "Je getallen volgen de middelste medewerker van elke groep, de mediaan. In het oosten lost één "
                      "heel snelle medewerker 4 vragen per uur op: telt het gemiddelde deze vragen mee?",
            "swapped": "Je getallen meten de groep zonder AI af aan de groep met AI. Welke groep is de basis voor de "
                       "vergelijking?",
            "ratio": "Je getallen liggen rond 100, de hele verhouding. Wat trek je eraf om alleen de verandering te "
                     "houden?",
            "difference": "Je getallen zijn het verschil in vragen per uur, keer 100. Waardoor deel je om een deel te "
                          "krijgen?",
            "sum": "Je getallen vergelijken de sommen, en de groepen verschillen in grootte. Welk getal van een groep "
                   "groeit niet mee met de grootte?",
            "hundred": "Je getallen zijn 100 keer te groot: de `return`-regel vermenigvuldigt al met 100. Welk deel "
                       "moet een aandeel blijven?",
            "off": "Een paar getallen wijken af van de course. Deelt je code het gemiddelde met AI door het "
                   "gemiddelde zonder AI, en trekt je code er 1 van af?",
            "elsewhere": "Goed voor deze drie centra, alleen niet in elk geval van de check. Gebruikt je code de "
                         "lijsten van de aanroep?",
            "with": "met AI",
            "without": "zonder",
            "axis": "opgeloste vragen per uur",
            "head": "effect in %",
            "centers": {"north": "noord", "south": "zuid", "east": "oost"},
            "count": "goed bij {n} van 3 centra",
        },
        "effect_by_level": {
            "title": "Jouw effect_by_level, niveau voor niveau",
            "intro": "Voor elk ervaringsniveau het gemiddelde aantal opgeloste vragen per uur in de controlegroep en "
                     "met AI, en dan een balk zo lang als het effect uit jouw effect_by_level(C.AGENTS, level), met "
                     "een grijze lijn bij het antwoord van de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elk niveau een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: beginners winnen 34 procent, de middengroep 12, en ervaren medewerkers 1. Zonder AI lossen "
                     "de ervaren medewerkers 1,5 vraag per uur meer op dan de beginners; met AI nog 1,02 meer. De "
                     "kloof wordt kleiner: skill leveling.",
            "fixed": "Elk niveau krijgt het effect van de beginners. Gebruikt je code het niveau van de aanroep?",
            "other": "Je balken tonen het effect van de andere niveaus samen. Welk teken houdt de rijen van dit "
                     "niveau?",
            "all": "Elk niveau krijgt het effect van alle medewerkers samen, 17 procent. Hoe houd je alleen de rijen "
                   "van één niveau?",
            "off": "Een paar getallen wijken af van de course. Houdt je code de rijen van één niveau, en vergelijkt je "
                   "code dan het gemiddelde met AI met het gemiddelde van de controlegroep?",
            "elsewhere": "Goed voor C.AGENTS, alleen niet in elk geval van de check. Gebruikt je code de tabel van de "
                         "aanroep?",
            "means": "{control} → {ai} per uur",
            "head": "effect in %",
            "count": "goed bij {n} van 3 niveaus",
        },
        "points": {
            "title": "Jouw points, binnen en buiten de frontier",
            "intro": "Voor een taak binnen de frontier en een taak erbuiten een vierkantje voor elke verzonnen "
                     "consultant, gevuld bij een goede oplossing, met AI en zonder. De balk rechts is zo lang als het "
                     "verschil uit jouw points, in procentpunten, met een grijze lijn bij het antwoord van de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elke taak een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: binnen de frontier hebben 9 van de 10 consultants met AI het goed, tegen 7 van de 10 "
                     "zonder, 20 procentpunt meer. Buiten de frontier is het 6 tegen 8, 20 procentpunt minder. "
                     "Hetzelfde hulpmiddel helpt bij de ene taak en schaadt bij de andere.",
            "relative": "Je getallen zijn veranderingen in procent van het aandeel zonder AI. Welk teken geeft een "
                        "verschil in procentpunten?",
            "swapped": "Je getallen hebben het verkeerde teken: je code neemt het aandeel zonder AI min het aandeel "
                       "met AI. Welke groep komt eerst?",
            "sums": "Je getallen zijn verschillen in aantallen, keer 100. Welke functie van NumPy geeft het aandeel "
                    "enen?",
            "one_mean": "Je getallen zijn alleen het aandeel goed met AI. Wat trek je ervan af?",
            "abs": "Je getallen komen nooit onder nul, en buiten de frontier maakt AI de antwoorden slechter. Wat "
                   "hoort het teken te zeggen?",
            "off": "Een paar getallen wijken af van de course. Neemt je code het gemiddelde met AI min het gemiddelde "
                   "zonder AI?",
            "elsewhere": "Goed voor deze twee taken, alleen niet in elk geval van de check. Wat als de groepen "
                         "verschillen in grootte?",
            "inside": "binnen de frontier",
            "outside": "buiten de frontier",
            "with": "met AI",
            "without": "zonder",
            "share": "{k} van {n}",
            "head": "procentpunt",
            "count": "goed bij {n} van 2 taken",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a value as Python prints it, a float with its decimal point. Text with a backtick or a
    brace goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    text_ = _written(_py(v)) if isinstance(_py(v), (dict, list, tuple, set, frozenset, float)) else check._as_value(_py(v))
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(check.same_value(_py(g), course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _number_cell(x: float, y: float, text_: str, good: bool, w: float = 24.0) -> list:
    """The learner's value in a cell, in the colors of a model's answer: blue when right, purple with a dashed
    outline when it differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = [_rect(x, y, w, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss, rx=2),
           _t(x + w / 2, y + 8.5, text_, 8, 700, _PRED_TEXT if good else _COLORS[1], "middle")]
    if not good:
        out.append(_rect(x - 2, y - 2, w + 4, 15, "none", ink, "2 1.5", rx=3))
    return out


def _cut(text_: str, n: int = 6) -> str:
    """A value of the learner's in a small cell: at most n characters, cut with an ellipsis."""
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def _wrap(text_: str, width: int = 64, lines: int = 2) -> list:
    """text_ in lines of at most `width` characters, broken at spaces; at most `lines` lines, the last one cut with
    an ellipsis when more is left."""
    out, line = [], ""
    for word in text_.split(" "):
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    out.append(line)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][:width - 1] + "…"
    return [x[:width] for x in out]


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(str(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])




def _poly(points: list, stroke: str, width: float = 1.2) -> str:
    """A line through points, as a polyline without fill."""
    coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{coords}" style="fill:none;stroke:{stroke};stroke-width:{width}"/>'


def _dot(x: float, y: float, good: bool, r: float = 3.0) -> list:
    """A value of the learner's as a dot: blue when right, purple with a dashed ring when it differs from the
    course's."""
    pred, loss, ink = _COLORS[0], _COLORS[1], _COLORS[2]
    out = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{pred if good else "var(--ea-loss-wash)"};'
           f'stroke:{pred if good else loss};stroke-width:1.2"/>']
    if not good:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 2.5:.1f}" style="fill:none;stroke:{ink};'
                   f'stroke-width:1;stroke-dasharray:2 1.5"/>')
    return out


def _number(v) -> bool:
    """True for a finite number that is not True or False."""
    v = _py(v)
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if len(mine) == len(rows) and all(check.same_value(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _two(v: float, lang: str) -> str:
    """A number of the data with 2 decimals, with a decimal comma in Dutch."""
    text_ = f"{v:.2f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _learner(v) -> str:
    """A value of the learner's in a cell, with its decimal point in both languages."""
    return _cut(_written(v))


def _numbers_of(seen, cases: list):
    """The learner's function on each case, as a list of plain numbers, or None."""
    fn = _fn(seen)
    if fn is None:
        return None, None
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(got) is not list or len(got) != len(cases) or not all(_number(g) for g in got):
        return fn, None
    return fn, [_py(g) for g in got]


_EX0, _EX1, _EV0, _EV1 = 82.0, 262.0, 1.0, 4.0   # effect: the axis from 1 to 4 issues per hour


def _ex_x(v: float) -> float:
    return _EX0 + (min(max(v, _EV0 - 0.1), _EV1 + 0.1) - _EV0) / (_EV1 - _EV0) * (_EX1 - _EX0)


def _effects(gain) -> list:
    """effect for each center of CENTERS, with gain(with_ai, without) in the place of the course's gain."""
    return [round(float(100 * gain(np.array(a, dtype=float), np.array(b, dtype=float))), 1) for a, b in CENTERS.values()]


def _strip(parts: list, values: list, y: float) -> None:
    """A dot for each value on the axis of effect, with a gray line at the mean; equal values stack upward."""
    seen_ = {}
    for v in values:
        k = seen_.get(v, 0)
        seen_[v] = k + 1
        parts.append(f'<circle cx="{_ex_x(v):.1f}" cy="{y - 4.2 * k:.1f}" r="2.4" style="fill:var(--ea-ink-2);'
                     f'stroke:none"/>')
    m = float(np.mean(values))
    parts.append(_line(_ex_x(m), y - 7, _ex_x(m), y + 6, _COLORS[4], 1.8))


def effect_picture(seen) -> str:
    """For each made-up center, the agents with and without AI as dots on an axis of issues per hour, with a gray line
    at each mean, and the learner's effect in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["effect"]
    cases = [tuple(pair) for pair in CENTERS.values()]
    fn, got = _numbers_of(seen, cases)
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [effect(*c) for c in cases]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t((_EX0 + _EX1) / 2, 30, w["axis"], 8, 600, ink2, "middle"), _t(322, 30, w["head"], 8, 600, ink2, "end")]
    for v in (1, 2, 3, 4):
        parts.append(_t(_ex_x(v), 42, str(v), 8, 500, ink3, "middle"))
    alt_rows = []
    for k, (name, (a, b)) in enumerate(CENTERS.items()):
        y = 62 + 46 * k
        parts += [_line(_EX0, y - 12, _EX1, y - 12, ink3, 0.5, "2 2"),
                  _t(8, y + 2, w["centers"][name], 9, 700, ink),
                  _t(_EX0 - 6, y - 1, w["with"], 8, 500, ink2, "end"),
                  _t(_EX0 - 6, y + 17, w["without"], 8, 500, ink2, "end")]
        _strip(parts, a, y - 4)
        _strip(parts, b, y + 14)
        parts += _number_cell(284, y + 0.5, _learner(got[k]), good[k], 36)
        alt_rows.append(f"{w['centers'][name]} {got[k]:g}")
    height = _foot(w, parts, 62 + 46 * len(CENTERS) - 14, sum(good), off, [])
    if off:
        key = _which(got, {
            "median": [round(float(100 * (np.median(a) / np.median(b) - 1)), 1) for a, b in cases],
            "swapped": _effects(lambda a, b: b.mean() / a.mean() - 1),
            "ratio": _effects(lambda a, b: a.mean() / b.mean()),
            "difference": _effects(lambda a, b: a.mean() - b.mean()),
            "sum": _effects(lambda a, b: a.sum() / b.sum() - 1),
            "hundred": _effects(lambda a, b: (a.mean() / b.mean() - 1) * 100)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, effect):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("effect", lang, parts, height, off, alt_rows, note)


_LB, _LPX = 176.0, 2.6   # effect_by_level: where the bars start, and the pixels for one percent


def _level_effects(pick) -> list:
    """effect_by_level for each level, with pick(level) giving the rows in the place of the course's."""
    out = []
    for level in LEVELS:
        means = pick(level).groupby("group")["resolved"].mean()
        out.append(round(float(100 * (means["ai"] / means["control"] - 1)), 1))
    return out


def effect_by_level_picture(seen) -> str:
    """For each level, the mean issues per hour without and with AI, and a bar as long as the learner's effect, with a
    gray line at the course's answer and the learner's number in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["effect_by_level"]
    fn, got = _numbers_of(seen, [(AGENTS, level) for level in LEVELS])
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [effect_by_level(AGENTS, level) for level in LEVELS]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(_LB, 30, w["head"], 8, 600, ink2)]
    for v in (0, 10, 20, 30, 40):
        parts += [_t(_LB + v * _LPX, 42, str(v), 8, 500, ink3, "middle"),
                  _line(_LB + v * _LPX, 46, _LB + v * _LPX, 46 + 22 * len(LEVELS), ink3, 0.8 if v == 0 else 0.5,
                        "" if v == 0 else "2 2")]
    alt_rows = []
    for k, level in enumerate(LEVELS):
        y = 58 + 22 * k
        means = _means(AGENTS, level)
        length = min(max(got[k], 0), 44) * _LPX
        parts += [_t(8, y - 1, level, 8.5, 600, ink2, font=_MONO),
                  _t(8, y + 9, w["means"].format(control=_two(means["control"], lang), ai=_two(means["ai"], lang)),
                     8, 500, ink3),
                  _rect(_LB, y - 5, length, 10, "var(--ea-pred-wash)" if good[k] else "var(--ea-loss-wash)",
                        pred if good[k] else loss, rx=2),
                  _line(_LB + want[k] * _LPX, y - 8, _LB + want[k] * _LPX, y + 8, ink3, 1.6)]
        parts += _number_cell(290, y - 5.5, _learner(got[k]), good[k], 32)
        alt_rows.append(f"{level} {got[k]:g}")
    height = _foot(w, parts, 58 + 22 * len(LEVELS) - 2, sum(good), off, [])
    if off:
        key = _which(got, {"fixed": _level_effects(lambda lv: AGENTS[AGENTS["level"] == "novice"]),
                           "other": _level_effects(lambda lv: AGENTS[AGENTS["level"] != lv]),
                           "all": _level_effects(lambda lv: AGENTS)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, effect_by_level):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("effect_by_level", lang, parts, height, off, alt_rows, note)


_PZ, _PPX = 268.0, 1.25   # points: the zero line of the bars, and the pixels for one percentage point


def _point_values(diff) -> list:
    """points for the two tasks, with diff(with_ai, without) in the place of the course's difference."""
    return [round(float(100 * diff(np.array(a, dtype=float), np.array(b, dtype=float))), 1)
            for a, b in ((INSIDE_AI, INSIDE), (OUTSIDE_AI, OUTSIDE))]


def points_picture(seen) -> str:
    """For the task inside and the task outside the frontier, a square for each made-up consultant, filled when
    correct, and a bar from a zero line as long as the learner's difference, with a gray line at the course's
    answer and the learner's number in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["points"]
    cases = [(INSIDE_AI, INSIDE), (OUTSIDE_AI, OUTSIDE)]
    fn, got = _numbers_of(seen, cases)
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [points(*c) for c in cases]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(_PZ, 30, w["head"], 8, 600, ink2, "middle")]
    for v in (-40, 0, 40):
        parts.append(_t(_PZ + v * _PPX, 42, _num(v, lang), 8, 500, ink3, "middle"))
    alt_rows = []
    for k, (name, (a, b)) in enumerate(zip(("inside", "outside"), cases)):
        top = 58 + 50 * k
        parts.append(_t(8, top, w[name], 9, 700, ink))
        for j, (label, answers) in enumerate(((w["with"], a), (w["without"], b))):
            y = top + 10 + 14 * j
            parts.append(_t(8, y + 8, label, 8, 500, ink2))
            for i, ok in enumerate(answers):
                parts.append(_rect(56 + 11.5 * i, y, 9, 9, ink3 if ok else "none", ink3, rx=1.5))
            parts.append(_t(176, y + 8, w["share"].format(k=sum(answers), n=len(answers)), 8, 600, ink2))
        mid = top + 21
        end = _PZ + min(max(got[k], -48), 48) * _PPX
        parts += [_line(_PZ, top + 6, _PZ, top + 36, ink3, 0.8),
                  _rect(min(_PZ, end), mid - 5, abs(end - _PZ), 10,
                        "var(--ea-pred-wash)" if good[k] else "var(--ea-loss-wash)", pred if good[k] else loss, rx=2),
                  _line(_PZ + want[k] * _PPX, mid - 8, _PZ + want[k] * _PPX, mid + 8, ink3, 1.6)]
        parts += _number_cell(_PZ - 18, top + 31, _learner(got[k]), good[k], 36)
        alt_rows.append(f"{w[name]} {got[k]:g}")
    height = _foot(w, parts, 58 + 50 * len(cases) - 2, sum(good), off, [])
    if off:
        key = _which(got, {"relative": _point_values(lambda a, b: a.mean() / b.mean() - 1),
                           "swapped": _point_values(lambda a, b: b.mean() - a.mean()),
                           "sums": _point_values(lambda a, b: a.sum() - b.sum()),
                           "one_mean": _point_values(lambda a, b: a.mean()),
                           "abs": _point_values(lambda a, b: abs(a.mean() - b.mean()))})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, points):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("points", lang, parts, height, off, alt_rows, note)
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

# ======== the exercises ===============================================================================================

class Named:
    """A list or dict of the lesson's, written in the check's messages by its name, such as C.BOARD; the learner's
    function gets its own plain copy."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _written(value) -> str:
    """A value as Python writes it, with double quotes, and the names of a set from A to Z, so that a message reads
    the same in every run."""
    if isinstance(value, (set, frozenset)):
        return "{" + ", ".join(_written(v) for v in sorted(value)) + "}" if value else "set()"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{_written(k)}: {_written(v)}" for k, v in value.items()) + "}"
    if isinstance(value, list):
        return "[" + ", ".join(_written(v) for v in value) + "]"
    if isinstance(value, tuple):
        return "(" + ", ".join(_written(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    return repr(_py(value)).replace("'", '"')


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_WITH_AI = Named(WITH_AI, "C.WITH_AI")
_WITHOUT = Named(WITHOUT, "C.WITHOUT")
_AGENTS = Named(AGENTS, "C.AGENTS")
_INSIDE_AI = Named(INSIDE_AI, "C.INSIDE_AI")
_INSIDE = Named(INSIDE, "C.INSIDE")
_OUTSIDE_AI = Named(OUTSIDE_AI, "C.OUTSIDE_AI")
_OUTSIDE = Named(OUTSIDE, "C.OUTSIDE")


_NP = "import numpy as np\n\n\n"


def _ef(fill: str) -> str:
    return f"{_NP}def effect(with_ai, without):\n    gain = {fill}\n    return round(100 * gain, 1)\n"


_EF_START = _ef("...")
_EF = _ef("np.mean(with_ai) / np.mean(without) - 1")
_EF_MEDIAN = _ef("np.median(with_ai) / np.median(without) - 1")
_EF_SWAPPED = _ef("np.mean(without) / np.mean(with_ai) - 1")
_EF_RATIO = _ef("np.mean(with_ai) / np.mean(without)")
_EF_DIFFERENCE = _ef("np.mean(with_ai) - np.mean(without)")
_EF_SUM = _ef("sum(with_ai) / sum(without) - 1")
_EF_HUNDRED = _ef("(np.mean(with_ai) / np.mean(without) - 1) * 100")
_EF_METHOD = _ef("with_ai.mean() / without.mean() - 1")
_EF_BARE = _ef("mean(with_ai) / mean(without) - 1")
_EF_LISTS = _ef("np.mean(with_ai - without)")


def _lv(fill: str) -> str:
    return ("def effect_by_level(table, level):\n"
            f"    rows = {fill}\n"
            '    means = rows.groupby("group")["resolved"].mean()\n'
            '    return round(100 * (means["ai"] / means["control"] - 1), 1)\n')


_LV_START = _lv("...")
_LV = _lv('table[table["level"] == level]')
_LV_FIXED = _lv('table[table["level"] == "novice"]')
_LV_OTHER = _lv('table[table["level"] != level]')
_LV_ALL = _lv("table")
_LV_MASK = _lv('table["level"] == level')
_LV_COLUMN = _lv("table[level]")
_LV_QUOTED = _lv('table[table["level"] == "level"]')


def _pt(fill: str) -> str:
    return f"{_NP}def points(with_ai, without):\n    diff = {fill}\n    return round(100 * diff, 1)\n"


_PT_START = _pt("...")
_PT = _pt("np.mean(with_ai) - np.mean(without)")
_PT_ONE_SIZE = _pt("(sum(with_ai) - sum(without)) / len(with_ai)")
_PT_RELATIVE = _pt("np.mean(with_ai) / np.mean(without) - 1")
_PT_SWAPPED = _pt("np.mean(without) - np.mean(with_ai)")
_PT_SUMS = _pt("sum(with_ai) - sum(without)")
_PT_ONE_MEAN = _pt("np.mean(with_ai)")
_PT_ABS = _pt("abs(np.mean(with_ai) - np.mean(without))")
_PT_LISTS = _pt("np.mean(with_ai - without)")
_PT_METHOD = _pt("with_ai.mean() - without.mean()")

# The cases the check shows first: effect on two made-up centers whose lists are symmetric, so that their median
# equals their mean; effect_by_level on the novices; points on a task inside and a task outside the frontier, with
# groups of the same size. The hidden cases hold a center with one very fast agent, a center where AI made agents
# slower, the other levels, and groups of different sizes.
def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a key the dict does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _type_error(*parts: str):
    """A test on a TypeError whose message holds all of parts, such as 'set' and 'str'."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and all(p in str(e) for p in parts)
    return test


def _attr_error(name: str):
    """A test on an AttributeError for the attribute name, such as a method a list does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, AttributeError) and f"'{name}'" in str(e)
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a key written without its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and getattr(e, "name", None) in names
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_LIST_MINUS = {
    "en": "With `{call}`, your function stops with a `TypeError`: Python cannot subtract one list from another, and the "
          "two groups do not even have the same size. Which one number of each group do you compare?",
    "nl": "Met `{call}` stopt je functie met een `TypeError`: Python kan een lijst niet van een andere lijst aftrekken, "
          "en de twee groepen zijn niet eens even groot. Welk ene getal van elke groep vergelijk je?",
}
_LIST_METHOD = {
    "en": "With `{call}`, your function stops with an `AttributeError`: `with_ai` is a list, and a list has no method "
          "`mean`; an array of NumPy has one. Which function of NumPy gets the list?",
    "nl": "Met `{call}` stopt je functie met een `AttributeError`: `with_ai` is een lijst, en een lijst heeft geen "
          "methode `mean`; een array van NumPy heeft deze methode wel. Welke functie van NumPy krijgt de lijst?",
}

EXERCISES = {
    "effect": FunctionBox(
        name="effect",
        function="effect",
        start=_EF_START,
        solution=_EF,
        visible=[(_WITH_AI, _WITHOUT), (_named(CENTERS["south"][0]), _named(CENTERS["south"][1]))],
        hidden=[(_named(CENTERS["east"][0]), _named(CENTERS["east"][1])), (_named(SLOW_AI), _named(SLOW)),
                (_named([2.0, 2.5, 3.0]), _named([2.0, 2.5, 3.0, 2.5]))],
        show=_shown,
        first=[_DOTS],
        picture=effect_picture,
        mistakes=[
            Mistake("swapped", wrong=_EF_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: you divide the mean without AI by the mean "
                       "with AI, so you measure the group without AI against the group with AI. Which group is the "
                       "base to compare with?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt het gemiddelde zonder AI door het "
                       "gemiddelde met AI, en zo meet je de groep zonder AI af aan de groep met AI. Welke groep is de "
                       "basis voor de vergelijking?"),
            Mistake("ratio", wrong=_EF_RATIO,
                    en="`{call}` gives {got}, and it should give {want}: a ratio of 1.14 means 14 percent more, and "
                       "your code keeps the 1 of the ratio. What do you subtract to keep only the change?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een verhouding van 1,14 betekent 14 procent "
                       "meer, en je code houdt de 1 van de verhouding. Wat trek je eraf om alleen de verandering te "
                       "houden?"),
            Mistake("difference", wrong=_EF_DIFFERENCE,
                    en="`{call}` gives {got}, and it should give {want}: the difference of the two means is a number "
                       "of issues per hour, not a share of the mean without AI. By what do you divide to get a share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het verschil van de twee gemiddelden is een "
                       "aantal vragen per uur, geen deel van het gemiddelde zonder AI. Waardoor deel je om een deel te "
                       "krijgen?"),
            Mistake("sum", wrong=_EF_SUM,
                    en="`{call}` gives {got}, and it should give {want}: `sum` adds up all agents of a group, and the "
                       "two groups have a different number of agents. Which number of a group does not grow with its "
                       "size?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `sum` telt alle medewerkers van een groep op, "
                       "en de twee groepen hebben een ander aantal medewerkers. Welk getal van een groep groeit niet "
                       "mee met de grootte?"),
            Mistake("hundred", wrong=_EF_HUNDRED,
                    en="`{call}` gives {got}, and it should give {want}: the `return` line already multiplies by 100, "
                       "and your code does it a second time. Which part should stay a share, such as 0.14?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de `return`-regel vermenigvuldigt al met 100, "
                       "en je code doet het nog een keer. Welk deel moet een aandeel blijven, zoals 0,14?"),
            Mistake("method", error=_attr_error("mean"), en=_LIST_METHOD["en"], nl=_LIST_METHOD["nl"]),
            Mistake("bare", error=_name_error(("mean",)),
                    en="With `{call}`, your function stops with a `NameError`: Python does not know `mean` on its own. "
                       "Which name, with a dot after it, holds the functions of NumPy?",
                    nl="Met `{call}` stopt je functie met een `NameError`: Python kent `mean` niet als losse naam. "
                       "Welke naam met een punt erachter geeft toegang tot de functies van NumPy?"),
            Mistake("lists", error=_type_error("unsupported operand", "list"), en=_LIST_MINUS["en"],
                    nl=_LIST_MINUS["nl"]),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the mean of `with_ai` divided by the mean of `without`, minus 1.",
                      "nl": "Vervang de `...` door het gemiddelde van `with_ai` gedeeld door het gemiddelde van "
                            "`without`, min 1."},
            "arguments": _args_text("with_ai, without", {"en": "two lists of numbers",
                                                         "nl": "twee lijsten met getallen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your code divide the mean of "
                            "`with_ai` by the mean of `without`, and subtract 1?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je code het gemiddelde van "
                            "`with_ai` door het gemiddelde van `without`, en trekt je code er 1 van af?"},
            "almost": {"en": "Right for the cases the check shows first, where the middle agent of each group sits at "
                             "the mean. But `{call}` gives {got}, and it should give {want}. What if one agent is much "
                             "faster than the rest?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met de middelste medewerker van "
                             "elke groep precies op het gemiddelde. Alleen geeft `{call}` {got}, en het moet {want} "
                             "zijn. Wat als één medewerker veel sneller is dan de rest?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which center does AI help most, and how far "
                              "does one very fast agent pull the mean?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk centrum helpt AI het meest, en hoe "
                              "ver trekt één heel snelle medewerker het gemiddelde?"},
        },
    ),
    "effect_by_level": FunctionBox(
        name="effect_by_level",
        function="effect_by_level",
        start=_LV_START,
        solution=_LV,
        visible=[(_AGENTS, "novice")],
        hidden=[(_AGENTS, "middle"), (_AGENTS, "experienced"), (Named(AGENTS.head(7), "C.AGENTS.head(7)"), "novice")],
        show=_shown,
        first=[_DOTS],
        picture=effect_by_level_picture,
        mistakes=[
            Mistake("other", wrong=_LV_OTHER,
                    en="`{call}` gives {got}, and it should give {want}: with `!=`, your code keeps the rows of the "
                       "other levels. Which sign keeps the rows of this level?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `!=` houdt je code de rijen van de andere "
                       "niveaus. Welk teken houdt de rijen van dit niveau?"),
            Mistake("all", wrong=_LV_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your code keeps all rows, so every level "
                       "gets the effect of all agents together. How do you keep only the rows of one level?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code houdt alle rijen, en zo krijgt elk "
                       "niveau het effect van alle medewerkers samen. Hoe houd je alleen de rijen van één niveau?"),
            Mistake("mask", error=_key_error(("group",)),
                    en="With `{call}`, your function stops with a `KeyError`: `table[\"level\"] == level` gives a "
                       "column of `True` and `False`, without the columns `group` and `resolved`. From which table "
                       "do you pick rows with it?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `table[\"level\"] == level` geeft een kolom "
                       "met `True` en `False`, zonder de kolommen `group` en `resolved`. Uit welke tabel kies je "
                       "hiermee rijen?"),
            Mistake("column", error=_key_error(tuple(LEVELS)),
                    en="With `{call}`, your function stops with a `KeyError`: `table[level]` looks for a column with "
                       "the name of a level, such as `novice`, and the columns are `level`, `group` and `resolved`. "
                       "Which column holds the level of an agent?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `table[level]` zoekt een kolom met de naam "
                       "van een niveau, zoals `novice`, en de kolommen zijn `level`, `group` en `resolved`. Welke "
                       "kolom bevat het niveau van een medewerker?"),
            Mistake("quoted", error=_key_error(("ai",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"level\"` with quotes is the word "
                       "*level*, no agent has that level, and so `means` stays empty. What happens without the "
                       "quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"level\"` met aanhalingstekens is het "
                       "woord *level*, geen medewerker heeft dit niveau, en zo blijft `means` leeg. Wat gebeurt er "
                       "zonder de aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the rows of `table` in which the column `\"level\"` equals "
                            "`level`.",
                      "nl": "Vervang de `...` door de rijen van `table` waarin de kolom `\"level\"` gelijk is aan "
                            "`level`."},
            "arguments": _args_text("table, level", {"en": "a table and a level of experience",
                                                     "nl": "een tabel en een ervaringsniveau"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your code keep the rows in which "
                            "the column `\"level\"` equals `level`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt je code de rijen waarin de kolom "
                            "`\"level\"` gelijk is aan `level`?"},
            "almost": {"en": "Right for the case the check shows first, the novices. But `{call}` gives {got}, and it "
                             "should give {want}. Does your code use the level it gets?",
                       "nl": "Goed voor het geval dat de check als eerste laat zien, de beginners. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Gebruikt je code het niveau dat je functie "
                             "krijgt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which level gains most with AI, and what "
                              "happens to the gap between the newest agents and the most experienced ones?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk niveau wint het meest met AI, en wat "
                              "gebeurt er met de kloof tussen de nieuwste en de meest ervaren medewerkers?"},
        },
    ),
    "points": FunctionBox(
        name="points",
        function="points",
        start=_PT_START,
        solution=_PT,
        visible=[(_INSIDE_AI, _INSIDE), (_OUTSIDE_AI, _OUTSIDE)],
        hidden=[(_named([1, 1, 1, 0, 1, 1, 1, 1]), _named([1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1])),
                (_named([0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1]), _named([1, 1, 0, 1, 1, 0, 1, 1])),
                (_named([0, 0, 0]), _named([1, 1]))],
        show=_shown,
        first=[_DOTS],
        picture=points_picture,
        mistakes=[
            Mistake("relative", wrong=_PT_RELATIVE,
                    en="`{call}` gives {got}, and it should give {want}: dividing gives the change in percent of the "
                       "share without AI, and this exercise asks for the difference in percentage points. Which sign "
                       "gives a difference?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen geeft de verandering in procent van het "
                       "aandeel zonder AI, en deze opdracht vraagt het verschil in procentpunten. Welk teken geeft "
                       "een verschil?"),
            Mistake("swapped", wrong=_PT_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your code takes the share without AI minus "
                       "the share with AI, so the sign is turned around. Which group comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code neemt het aandeel zonder AI min het "
                       "aandeel met AI, en zo staat het teken omgekeerd. Welke groep komt eerst?"),
            Mistake("sums", wrong=_PT_SUMS,
                    en="`{call}` gives {got}, and it should give {want}: `sum` counts the correct answers, and a count "
                       "is not a share. Which function of NumPy gives the share of ones in a list?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `sum` telt de goede antwoorden, en een aantal "
                       "is geen aandeel. Welke functie van NumPy geeft het aandeel enen in een lijst?"),
            Mistake("one_mean", wrong=_PT_ONE_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: your code gives the share of correct answers "
                       "with AI alone, without the group to compare with. What do you subtract?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code geeft alleen het aandeel goede "
                       "antwoorden met AI, zonder de groep om mee te vergelijken. Wat trek je ervan af?"),
            Mistake("abs", wrong=_PT_ABS,
                    en="`{call}` gives {got}, and it should give {want}: `abs` drops the minus sign, and on a task "
                       "outside the frontier, AI makes the answers worse. What should the sign say?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `abs` haalt het minteken weg, en bij een taak "
                       "buiten de frontier maakt AI de antwoorden slechter. Wat hoort het teken te zeggen?"),
            Mistake("method", error=_attr_error("mean"), en=_LIST_METHOD["en"], nl=_LIST_METHOD["nl"]),
            Mistake("lists", error=_type_error("unsupported operand", "list"), en=_LIST_MINUS["en"],
                    nl=_LIST_MINUS["nl"]),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of correct answers with AI minus the share of correct "
                            "answers without AI.",
                      "nl": "Vervang de `...` door het aandeel goede antwoorden met AI min het aandeel goede "
                            "antwoorden zonder AI."},
            "arguments": _args_text("with_ai, without", {"en": "two lists of zeros and ones",
                                                         "nl": "twee lijsten met nullen en enen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your code take the mean of "
                            "`with_ai` minus the mean of `without`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt je code het gemiddelde van "
                            "`with_ai` min het gemiddelde van `without`?"},
            "almost": {"en": "Right for the cases the check shows first, where both groups have 10 consultants. But "
                             "`{call}` gives {got}, and it should give {want}. What if the groups differ in size?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met 10 consultants in beide "
                             "groepen. Alleen geeft `{call}` {got}, en het moet {want} zijn. Wat als de groepen "
                             "verschillen in grootte?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on which task does AI help, and on which does "
                              "it hurt?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke taak helpt AI, en bij welke "
                              "schaadt AI?"},
        },
    ),
}

REQUIRED = ["effect", "effect_by_level", "points", "recall"]

CASES = [
    ("effect", _EF_START, "empty", None),
    ("effect", "", "empty", None),
    ("effect", _EF, "correct", None),
    ("effect", _ef("(np.mean(with_ai) - np.mean(without)) / np.mean(without)"), "correct", None),
    ("effect", _ef("np.array(with_ai).mean() / np.array(without).mean() - 1"), "correct", None),
    ("effect", _ef("(sum(with_ai) / len(with_ai)) / (sum(without) / len(without)) - 1"), "correct", None),
    ("effect", _EF_MEDIAN, "almost", None),
    ("effect", _EF_SWAPPED, "wrong", "swapped"),
    ("effect", _EF_RATIO, "wrong", "ratio"),
    ("effect", _EF_DIFFERENCE, "wrong", "difference"),
    ("effect", _EF_SUM, "wrong", "sum"),
    ("effect", _EF_HUNDRED, "wrong", "hundred"),
    ("effect", _ef("np.mean(with_ai) / np.mean(without) + 1"), "wrong", None),
    ("effect", _EF_METHOD, "error", "method"),
    ("effect", _EF_BARE, "error", "bare"),
    ("effect", _EF_LISTS, "error", "lists"),
    ("effect", _ef("np.mean(with_ai) / np.mean(without) - 1)"), "error", None),
    ("effect", _EF.replace("def effect(with_ai, without):", "def effect(with_ai):"), "error", "arguments"),
    ("effect", _EF.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("effect", _EF.replace("    return round(", "    print(round(").replace(", 1)\n", ", 1))\n"), "wrong", "prints"),
    ("effect", _EF + "    more = ...\n", "wrong", "dots-left"),
    ("effect", "x = 1\n", "wrong", "no-function"),
    ("effect_by_level", _LV_START, "empty", None),
    ("effect_by_level", "", "empty", None),
    ("effect_by_level", _LV, "correct", None),
    ("effect_by_level", _lv("table[table.level == level]"), "correct", None),
    ("effect_by_level", _lv('table.loc[table["level"] == level]'), "correct", None),
    ("effect_by_level", _LV_FIXED, "almost", None),
    ("effect_by_level", _LV_OTHER, "wrong", "other"),
    ("effect_by_level", _LV_ALL, "wrong", "all"),
    ("effect_by_level", _lv('table[table["level"] != "novice"]'), "wrong", None),
    ("effect_by_level", _LV_MASK, "error", "mask"),
    ("effect_by_level", _LV_COLUMN, "error", "column"),
    ("effect_by_level", _lv("table[table[level] == level]"), "error", "column"),
    ("effect_by_level", _LV_QUOTED, "error", "quoted"),
    ("effect_by_level", _lv('table[table["levels"] == level]'), "error", None),
    ("effect_by_level", _lv('table[table["level"] == level'), "error", None),
    ("effect_by_level", _LV.replace("def effect_by_level(table, level):", "def effect_by_level(table):"), "error",
     "arguments"),
    ("effect_by_level", _LV.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("effect_by_level", _LV.replace("    return round(", "    print(round(").replace(", 1)\n", ", 1))\n"), "wrong",
     "prints"),
    ("effect_by_level", _LV + "    more = ...\n", "wrong", "dots-left"),
    ("effect_by_level", "x = 1\n", "wrong", "no-function"),
    ("points", _PT_START, "empty", None),
    ("points", "", "empty", None),
    ("points", _PT, "correct", None),
    ("points", _pt("sum(with_ai) / len(with_ai) - sum(without) / len(without)"), "correct", None),
    ("points", _pt("-(np.mean(without) - np.mean(with_ai))"), "correct", None),
    ("points", _PT_ONE_SIZE, "almost", None),
    ("points", _PT_RELATIVE, "wrong", "relative"),
    ("points", _PT_SWAPPED, "wrong", "swapped"),
    ("points", _PT_SUMS, "wrong", "sums"),
    ("points", _PT_ONE_MEAN, "wrong", "one_mean"),
    ("points", _PT_ABS, "wrong", "abs"),
    ("points", _pt("np.mean(with_ai) + np.mean(without)"), "wrong", None),
    ("points", _PT_METHOD, "error", "method"),
    ("points", _PT_LISTS, "error", "lists"),
    ("points", _pt("np.mean(with_ai) - np.mean(without))"), "error", None),
    ("points", _PT.replace("def points(with_ai, without):", "def points(with_ai):"), "error", "arguments"),
    ("points", _PT.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("points", _PT.replace("    return round(", "    print(round(").replace(", 1)\n", ", 1))\n"), "wrong", "prints"),
    ("points", _PT + "    more = ...\n", "wrong", "dots-left"),
    ("points", "x = 1\n", "wrong", "no-function"),
]
