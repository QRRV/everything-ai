# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-ai-tutors: stage_means gives the mean score of each group of a made-up class in the
practice problems or in the exam; vs_control gives the change of each group's mean against the control group, in
percent; median gives the middle value of a list of made-up test scores.

Sources, read on 3 December 2026.
- Hamsa Bastani, Osbert Bastani, Alp Sungu, Haosen Ge, Özge Kabakcı and Rei Mariman, Generative AI without guardrails
  can harm learning: Evidence from high school mathematics, Proceedings of the National Academy of Sciences 122(26),
  e2422633122, 2025; abstract at https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html, also
  https://chibe.upenn.edu/publications/generative-ai-without-guardrails-can-harm-learning-evidence-from-high-school-mathematics:
  "nearly a thousand high school math students"; "having GPT-4 access while solving problems significantly improves
  performance"; "48% improvement in grades for GPT Base and 127% for GPT Tutor."; "actually perform worse than those
  who never had access (17% reduction in grades for GPT Base)."; "unfettered access to GPT-4 can harm educational
  outcomes"; "students attempt to use GPT-4 as a “crutch” during practice problem sessions."; "These negative learning
  effects are largely mitigated by the safeguards in GPT Tutor."
- Knowledge at Wharton, an article on the study of 27 August 2024,
  https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education: the study ran in
  Turkey; a chat interface "similar to ChatGPT-4"; the tutor version "includes teacher input and is designed to
  guide students with hints rather than directly giving answers.";
  "performed 17% worse than the control group."; "scored about the same on the exam as the control group.";
  "students who used AI assistance were overly optimistic about their learning capabilities".
- Gregory Kestin, Kelly Miller, Anna Klales, Timothy Milbourne and Gregorio Ponti, AI tutoring outperforms in-class
  active learning: an RCT introducing a novel research-based design in an authentic educational setting, Scientific
  Reports, 2025, https://doi.org/10.1038/s41598-025-97652-6; preprint of 14 May 2024 at
  https://www.researchsquare.com/article/rs-4243877/latest: "a large undergraduate physics course (N = 194) at Harvard
  University"; "students learn more than twice as much in less time when using an AI tutor, compared with the active
  learning class."; median scores out of 5 of 2.75 before the lessons, 4.5 after the AI lesson and 3.5 after the
  lesson in class; "The median time on task for students in the AI group was 49 minutes."; "83% of students reported
  that the AI tutor's explanations were as good as, or better than, those from human instructors in the class.";
  "facilitating active learning," "managing cognitive load," "promoting a growth mindset,"; "an AI tutor should not
  replace in-person teaching"; "instructors should avoid using AI in situations where students are likely to use it
  as a crutch to circumvent critical thinking."
- Harvard Gazette, an article on the study of September 2024,
  https://news.harvard.edu/gazette/story/2024/09/professor-tailored-ai-tutor-to-physics-course-engagement-doubled/:
  "AI tutors shouldn't replace in-person instruction, but help all students better prepare for it."

The course works out the gains itself: 4.5 minus 2.75 is 1.75 points with the AI tutor, 3.5 minus 2.75 is 0.75
points in class, and 1.75 divided by 0.75 is about 2.3. The classes, the students, their scores and the test scores
are made up by the course: they show the ideas of the sources, not their measurements; the means of the made-up
class give the 48, 127 and 17 percent of Bastani and others. The pictures show the learner's values with
html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-ai-tutors"
LANGS = ("en", "nl")

# a made-up math class in three groups of 10 students: for each student, the score on the practice problems (with
# the group's help) and on the exam (without any help), out of 100
GROUPS = {
    "control": [(25, 45), (30, 50), (35, 55), (38, 58), (40, 60), (40, 60), (42, 62), (45, 65), (50, 70), (55, 75)],
    "chatbot": [(45, 35), (50, 40), (55, 45), (58, 48), (60, 50), (60, 50), (62, 52), (64, 55), (66, 60), (72, 65)],
    "tutor": [(80, 46), (84, 50), (88, 54), (90, 58), (91, 60), (92, 60), (93, 62), (95, 66), (97, 69), (98, 75)],
}
# made-up test scores of a physics lesson, out of 5: before the lesson, and after it with an AI tutor or in class
PRE = [3.0, 1.5, 2.5, 4.0, 2.0, 3.5, 2.5, 3.5]
AI_POST = [5.0, 3.0, 4.5, 5.0, 3.5, 4.0, 5.0, 4.5]
CLASS_POST = [3.5, 2.0, 4.5, 3.0, 5.0, 2.5, 3.5, 4.5]
TESTS = {"pre": PRE, "ai": AI_POST, "class": CLASS_POST}


def stage_means(groups, stage):
    """The mean score of each group in one stage: 0 for the practice problems, 1 for the exam."""
    means = {}
    for name, students in groups.items():
        total = 0
        for student in students:
            total += student[stage]
        means[name] = round(total / len(students), 1)
    return means


def vs_control(means, control):
    """The change of each group's mean against the control group's, in percent, rounded to a whole number."""
    base = means[control]
    changes = {}
    for name, mean in means.items():
        change = (mean - base) / base
        changes[name] = round(100 * change)
    return changes


def median(values):
    """The middle value once the values are sorted; with an even number of values, halfway between the two middle
    values."""
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


MEANS = {"practice": stage_means(GROUPS, 0), "exam": stage_means(GROUPS, 1)}


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    medians = {k: median(v) for k, v in TESTS.items()}
    gains = {k: medians[k] - medians["pre"] for k in ("ai", "class")}
    return {
        "means": MEANS,
        "changes": {stage: vs_control(MEANS[stage], "control") for stage in MEANS},
        "medians": medians,
        "gains": gains,
        "ratio": round(gains["ai"] / gains["class"], 2),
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
        "title": "Help while you practice, then a test without it",
        "sub_a": "High school math, grades against the control group",
        "rows_a": [("chatbot, practice", "+48%"), ("chatbot, exam", "−17%"), ("tutor, practice", "+127%"),
                   ("tutor, exam", "about 0")],
        "sub_b": "Physics, median test score out of 5",
        "rows_b": [("before the lesson", "2.75"), ("after the class", "3.5"), ("after the AI tutor", "4.5")],
        "sum": "1.75 / 0.75 = about 2.3 times the gain (the course's sum)",
        "sources": ["Bastani and others (2025); Kestin and others (2025).",
                    "The exam and the tests after the lessons: without AI."],
        "alt": "Above, four bars for high school math, against the control group: with a plain chatbot, grades on the "
               "practice problems rose by 48 percent and fell by 17 percent on the exam without it; with a tutor that "
               "gives hints, practice grades rose by 127 percent and the exam stayed about the same. Below, the median "
               "physics test score out of 5: 2.75 before the lesson, 3.5 after the lesson in class, a gain of 0.75, "
               "and 4.5 after the AI tutor, a gain of 1.75, about 2.3 times as much.",
    },
    "nl": {
        "title": "Hulp bij het oefenen, daarna een toets zonder hulp",
        "sub_a": "Wiskunde op school, cijfers tegenover de controlegroep",
        "rows_a": [("chatbot, oefenen", "+48%"), ("chatbot, toets", "−17%"), ("tutor, oefenen", "+127%"),
                   ("tutor, toets", "ongeveer 0")],
        "sub_b": "Natuurkunde, mediaan van de testscore, van de 5",
        "rows_b": [("vooraf", "2,75"), ("na het college", "3,5"), ("na de AI-tutor", "4,5")],
        "sum": "1,75 / 0,75 = ongeveer 2,3 keer de winst (som van de course)",
        "sources": ["Bastani en anderen (2025); Kestin en anderen (2025).",
                    "De toets en de tests na de lessen: zonder AI."],
        "alt": "Boven vier balken voor wiskunde op de middelbare school, tegenover de controlegroep: met een gewone "
               "chatbot stegen de cijfers bij het oefenen met 48 procent en daalden de cijfers bij de toets zonder "
               "chatbot met 17 procent; met een tutor met hints stegen de cijfers bij het oefenen met 127 procent en "
               "bleef de toets ongeveer gelijk. Daaronder de mediaan van een natuurkundetest, van de 5: 2,75 vooraf, "
               "3,5 na het college, een winst van 0,75, en 4,5 na de AI-tutor, een winst van 1,75, "
               "ongeveer 2,3 keer zo veel.",
    },
}


def idea_picture(lang: str) -> str:
    """Ink only: four bars for the change of the grades against the control group in practice and on the exam, with
    a plain chatbot and with a tutor, and the median physics score before a lesson and after it in class or with an
    AI tutor, with the gains."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(8, 30, w["sub_a"], 8.5, 600, ink2)]
    zero, px = 150.0, 0.9
    for k, ((label, value), v) in enumerate(zip(w["rows_a"], (48, -17, 127, 0))):
        y = 46 + 14 * k
        start, end = sorted((zero, zero + v * px))
        parts += [_t(8, y + 3, label, 8.5, 500, ink),
                  _rect(start, y - 4.5, max(end - start, 1.2), 9, "var(--ea-inset)", ink2, rx=1),
                  _t(end + 4 if v >= 0 else start - 4, y + 3, value, 8.5, 700, ink, "start" if v >= 0 else "end")]
    parts += [_line(zero, 38, zero, 96, ink3, 0.8), _line(8, 104, 322, 104, ink3, 0.6),
              _t(8, 118, w["sub_b"], 8.5, 600, ink2)]
    x0, ppx = 130.0, 36.0
    for v in range(6):
        parts += [_t(x0 + v * ppx, 130, str(v), 8, 500, ink3, "middle"),
                  _line(x0 + v * ppx, 134, x0 + v * ppx, 178, ink3, 0.5, "2 2")]
    pre = x0 + 2.75 * ppx
    for k, ((label, value), v) in enumerate(zip(w["rows_b"], (2.75, 3.5, 4.5))):
        y = 144 + 14 * k
        x = x0 + v * ppx
        parts.append(_t(8, y + 3, label, 8.5, 500, ink))
        if k:
            parts.append(_line(pre, y, x, y, ink2, 1.4))
        parts += [_rect(x - 3, y - 3, 6, 6, "var(--ea-ink)", "none", rx=3),
                  _t(x + 6, y + 3, value, 8.5, 700, ink)]
    parts += [_line(pre, 138, pre, 178, ink2, 0.8, "3 2"), _t(8, 194, w["sum"], 8.5, 700, ink),
              _line(8, 202, 322, 202, ink3, 0.8),
              _t(8, 214, w["sources"][0], 8, 500, ink3), _t(8, 225, w["sources"][1], 8, 500, ink3)]
    return _svg(232, w["alt"], parts)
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
        "yours": {"stage_means": "your stage_means", "vs_control": "your vs_control", "median": "your median"},
        "alt": {"stage_means": "For each group of the made-up class, the scores of its students on the practice "
                               "problems and on the exam, and the means your stage_means gives: {rows}.",
                "vs_control": "For the practice problems and the exam, the change of each group against the control "
                              "group, in percent, as your vs_control gives it: {rows}.",
                "median": "For the made-up physics test before the lessons and the tests after them, the scores and "
                          "the medians your median gives: {rows}."},
        "stage_means": {
            "title": "Your stage_means, group by group",
            "intro": "For each group of `C.GROUPS`, a dot for each student's score, on the practice problems and on "
                     "the exam. The gray line is the course's mean; the colored line and the cell are what your "
                     "`stage_means` gives.",
            "none": "No picture yet: once your function gives a dict with a number for each group, it appears here.",
            "right": "Right: with the chatbot, the practice mean rises from 40 to 59.2, and with the tutor to 90.8. "
                     "But on the exam, without help, the chatbot group scores 50, below the control group's 60, and "
                     "the tutor group scores 60.",
            "groups": "Your means are about three times too high: you divide by the number of groups, `3`, not by the "
                      "10 students of each group. Which list holds the students?",
            "pair": "Your means are five times too high: you divide by `len(student)`, which is `2` for one pair of "
                    "scores. Which list holds all students of the group?",
            "sum": "Your numbers are the totals of the groups, far above 100. What do you divide the total by?",
            "last": "Each of your numbers is the score of the last student of the group. Which name holds all scores "
                    "added up?",
            "off": "Some cells differ from the course's means. Does your code divide the total of each group by its "
                   "number of students?",
            "elsewhere": "Right for these groups of 10, but not for every case of the check: one has groups of other "
                         "sizes. Does your code count the students of each group?",
            "head": "score out of 100",
            "legend": ["practice", "exam"],
            "extra": "Your dict also holds: {names}",
            "count": "right for {n} of 6 means",
        },
        "vs_control": {
            "title": "Your vs_control, against the control group",
            "intro": "For the practice problems and for the exam, a bar for each group as long as the change your "
                     "`vs_control(C.MEANS[...], \"control\")` gives, in percent. The gray line is the course's change.",
            "none": "No picture yet: once your function gives a dict with a number for each group, it appears here.",
            "right": "Right: in practice, the chatbot group scores 48 percent above the control group, and the tutor "
                     "group 127 percent. On the exam without help, the chatbot group scores 17 percent below it, and "
                     "the tutor group the same.",
            "flip": "Your bars point the wrong way: the chatbot group lies above the control group in practice, but "
                    "your change is negative. Which mean comes first in the subtraction?",
            "ratio": "Your bars all start from 100: each mean as a percentage of the control group's. What do you "
                     "subtract first?",
            "own": "Your changes are too small: you divide by each group's own mean. Which mean is the change measured "
                   "against?",
            "points": "Your bars run far off the chart: differences in points times 100. What do you divide the "
                      "difference by?",
            "off": "Some bars differ from the course's changes. Does your code divide the difference between `mean` "
                   "and `base` by `base`?",
            "elsewhere": "Right for these means, but not for every case of the check: one has another control group. "
                         "Does your code use `base`, the mean of the control group of each call?",
            "head": "change against the control group, in percent",
            "legend": ["practice", "exam"],
            "extra": "Your dict also holds: {names}",
            "count": "right for {n} of 6 changes",
        },
        "median": {
            "title": "Your median, test by test",
            "intro": "For the made-up physics test before the lessons, and the tests after the lesson with the AI "
                     "tutor and after the lesson in class, a dot for each score. The gray line is the course's "
                     "median; the colored line and the cell are what your `median` gives.",
            "none": "No picture yet: once your function gives a number for each list of scores, it appears here.",
            "right": "Right: the medians are 2.75 before, 4.5 after the AI tutor and 3.5 after the lesson in class. "
                     "From 2.75, the AI tutor's group gains 1.75 points, and the class 0.75: more than twice as much.",
            "upper": "Your medians lie a bit high: you give the upper of the two middle values. What lies halfway "
                     "between the two?",
            "lower": "Your medians lie a bit low: you give the lower of the two middle values. What lies halfway "
                     "between the two?",
            "unsorted": "Your medians come from the lists in the order they came in. Which name holds the sorted "
                        "values?",
            "mean": "Your numbers are the means of the scores, not their middle values. Which values sit in the "
                    "middle of the sorted list?",
            "shift": "Your medians use the two values right above the middle. With 8 values, which places hold the "
                     "middle two?",
            "off": "Some medians differ from the course's. Does your code give the value halfway between the two "
                   "middle values of the sorted list?",
            "elsewhere": "Right for these lists of 8 scores, but not for every case of the check: one has 6 values. "
                         "Does your code use `middle`?",
            "head": "score out of 5",
            "legend": ["before", "AI tutor", "in class"],
            "gains": "gain from the median before: AI tutor {ai}, in class {cls}",
            "count": "right for {n} of 3 medians",
        },
    },
    "nl": {
        "yours": {"stage_means": "jouw stage_means", "vs_control": "jouw vs_control", "median": "jouw median"},
        "alt": {"stage_means": "Voor elke groep van de verzonnen school de scores van de leerlingen bij het oefenen en "
                               "bij de toets, en de gemiddelden van jouw stage_means: {rows}.",
                "vs_control": "Voor het oefenen en de toets de verandering van elke groep ten opzichte van de "
                              "controlegroep, in procenten, volgens jouw vs_control: {rows}.",
                "median": "Voor de verzonnen natuurkundetest vooraf en de tests na de lessen de scores en de "
                          "medianen van jouw median: {rows}."},
        "stage_means": {
            "title": "Jouw stage_means, groep voor groep",
            "intro": "Voor elke groep in `C.GROUPS` een stip voor de score van elke leerling, bij het oefenen en bij "
                     "de toets. De grijze lijn is het gemiddelde van de course; de gekleurde lijn en het vakje komen "
                     "van jouw `stage_means`.",
            "none": "Nog geen afbeelding: zodra je functie een dict met een getal voor elke groep geeft, verschijnt "
                    "de afbeelding hier.",
            "right": "Goed: met de chatbot stijgt het gemiddelde bij het oefenen van 40 naar 59,2, en met de tutor "
                     "naar 90,8. Alleen scoort de chatbotgroep bij de toets zonder hulp 50, onder de 60 van de "
                     "controlegroep, en de tutorgroep 60.",
            "groups": "Je gemiddelden zijn ongeveer drie keer te hoog: je deelt door het aantal groepen, `3`, niet "
                      "door de 10 leerlingen van elke groep. Welke lijst bevat de leerlingen?",
            "pair": "Je gemiddelden zijn vijf keer te hoog: je deelt door `len(student)`, gelijk aan `2` voor één "
                    "paar scores. Welke lijst bevat alle leerlingen van de groep?",
            "sum": "Je getallen zijn de totalen van de groepen, ver boven 100. Waardoor deel je het totaal?",
            "last": "Elk getal is de score van de laatste leerling van de groep. Welke naam bevat alle scores bij "
                    "elkaar opgeteld?",
            "off": "Sommige vakjes verschillen van de gemiddelden van de course. Deelt je code het totaal van elke "
                   "groep door het aantal leerlingen?",
            "elsewhere": "Goed voor deze groepen van 10, alleen niet voor elk geval van de check: een geval heeft "
                         "groepen van een andere grootte. Telt je code de leerlingen van elke groep?",
            "head": "score van de 100",
            "legend": ["oefenen", "toets"],
            "extra": "Je dict bevat ook: {names}",
            "count": "goed voor {n} van de 6 gemiddelden",
        },
        "vs_control": {
            "title": "Jouw vs_control, ten opzichte van de controlegroep",
            "intro": "Voor het oefenen en voor de toets een balk voor elke groep zo lang als de verandering van jouw "
                     "`vs_control(C.MEANS[...], \"control\")`, in procenten. De grijze lijn is de verandering van de "
                     "course.",
            "none": "Nog geen afbeelding: zodra je functie een dict met een getal voor elke groep geeft, verschijnt "
                    "de afbeelding hier.",
            "right": "Goed: bij het oefenen scoort de chatbotgroep 48 procent boven de controlegroep, en de "
                     "tutorgroep 127 procent. Bij de toets zonder hulp scoort de chatbotgroep 17 procent lager, en de "
                     "tutorgroep even hoog.",
            "flip": "Je balken wijzen de verkeerde kant op: de chatbotgroep ligt bij het oefenen boven de "
                    "controlegroep, met bij jou een negatieve verandering. Welk gemiddelde komt eerst in het verschil?",
            "ratio": "Je balken beginnen allemaal bij 100: elk gemiddelde als percentage van het gemiddelde van de "
                     "controlegroep. Wat trek je eerst af?",
            "own": "Je veranderingen zijn te klein: je deelt door het eigen gemiddelde van elke groep. Ten opzichte "
                   "van welk gemiddelde meet je de verandering?",
            "points": "Je balken lopen ver buiten de grafiek: verschillen in punten keer 100. Waardoor deel je het "
                      "verschil?",
            "off": "Sommige balken verschillen van de veranderingen van de course. Deelt je code het verschil tussen "
                   "`mean` en `base` door `base`?",
            "elsewhere": "Goed voor deze gemiddelden, alleen niet voor elk geval van de check: een geval heeft een "
                         "andere controlegroep. Gebruikt je code `base`, het gemiddelde van de controlegroep van elke "
                         "aanroep?",
            "head": "verandering ten opzichte van de controlegroep, in procenten",
            "legend": ["oefenen", "toets"],
            "extra": "Je dict bevat ook: {names}",
            "count": "goed voor {n} van de 6 veranderingen",
        },
        "median": {
            "title": "Jouw median, test voor test",
            "intro": "Voor de verzonnen natuurkundetest vooraf, en de tests na de les met de AI-tutor en "
                     "na het college, een stip voor elke score. De grijze lijn is de mediaan van de course; de "
                     "gekleurde lijn en het vakje komen van jouw `median`.",
            "none": "Nog geen afbeelding: zodra je functie voor elke lijst met scores een getal geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: de medianen zijn 2,75 vooraf, 4,5 na de AI-tutor en 3,5 na het college. Vanaf 2,75 "
                     "wint de groep van de AI-tutor 1,75 punt, en het college 0,75: meer dan twee keer zo veel.",
            "upper": "Je medianen liggen iets te hoog: je geeft de bovenste van de twee middelste waarden. Wat ligt "
                     "halverwege de twee?",
            "lower": "Je medianen liggen iets onder de mediaan van de course: je geeft de onderste van de twee middelste waarden. Wat ligt "
                     "halverwege de twee?",
            "unsorted": "Je medianen komen uit de lijsten in de oorspronkelijke volgorde. Welke naam bevat de "
                        "gesorteerde waarden?",
            "mean": "Je getallen zijn de gemiddelden van de scores, niet de middelste waarden. Welke waarden staan in "
                    "het midden van de gesorteerde lijst?",
            "shift": "Je medianen gebruiken de twee waarden net boven het midden. Op welke plaatsen staan bij 8 "
                     "waarden de twee middelste?",
            "off": "Sommige medianen verschillen van de medianen van de course. Geeft je code de waarde halverwege de "
                   "twee middelste waarden van de gesorteerde lijst?",
            "elsewhere": "Goed voor deze lijsten van 8 scores, alleen niet voor elk geval van de check: een geval "
                         "heeft 6 waarden. Gebruikt je code `middle`?",
            "head": "score van de 5",
            "legend": ["vooraf", "AI-tutor", "college"],
            "gains": "winst vanaf de mediaan vooraf: AI-tutor {ai}, college {cls}",
            "count": "goed voor {n} van de 3 medianen",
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


def _learner(v) -> str:
    """A value of the learner's in a cell, with its decimal point in both languages."""
    return _cut(_written(v))


def _mark(x: float, y: float, good: bool, half: float = 10.0) -> str:
    """The learner's answer as a short upright line, blue when right and purple when it differs from the course."""
    return _line(x, y - half, x, y + half, _COLORS[0] if good else _COLORS[1], 2.2)


def _dot(x: float, y: float) -> str:
    """One student's score as a small open circle, in ink: data the learner does not change."""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.1" style="fill:none;stroke:var(--ea-ink-3);'
            f'stroke-width:0.9"></circle>')


def _dicts_of(seen, calls: list, keys: list):
    """The learner's function on each call, each a dict with a number for every key: the function, the numbers in
    the order of the calls and the keys or None, and the keys the course does not know."""
    fn = _fn(seen)
    if fn is None:
        return None, None, []
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in calls])
    if type(got) is not list or not all(isinstance(g, dict) and all(k in g and _number(g[k]) for k in keys)
                                        for g in got):
        return fn, None, []
    extra = sorted({str(k) for g in got for k in g if k not in keys})
    return fn, [_py(g[k]) for g in got for k in keys], extra


_MX, _MPX = 118.0, 1.6   # stage_means: where the axis starts, and the pixels for a point out of 100


def _means_variant(mean) -> list:
    """stage_means on C.GROUPS for the practice and the exam, with mean(total, students) in the place of the course's
    mean, in the order of the picture: each group with its practice and its exam."""
    out = []
    for students in GROUPS.values():
        for stage in (0, 1):
            total = sum(s[stage] for s in students)
            out.append(round(mean(total, students, stage), 1))
    return out


def stage_means_picture(seen) -> str:
    """For each group of the made-up class, the scores of its students on the practice problems and on the exam as
    dots, the course's mean as a gray line, and the learner's mean as a colored line and in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["stage_means"]
    fn, got, extra = _dicts_of(seen, [(GROUPS, 0), (GROUPS, 1)], list(GROUPS))
    if got is None:
        return _none(w)
    got = [got[k + 3 * s] for k in range(len(GROUPS)) for s in (0, 1)]   # each group with its two stages
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [MEANS[stage][name] for name in GROUPS for stage in ("practice", "exam")]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good) or bool(extra)
    parts = [_t(8, 30, w["head"], 8, 600, ink2)]
    bottom = 46 + 15 * 3 * len(GROUPS)
    for v in (0, 50, 100):
        parts += [_t(_MX + v * _MPX, 42, str(v), 8, 500, ink3, "middle"),
                  _line(_MX + v * _MPX, 46, _MX + v * _MPX, bottom, ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2")]
    alt_rows, y, k = [], 46, 0
    for name, students in GROUPS.items():
        y += 15
        parts.append(_t(8, y + 3, name, 8.5, 700, ink, font=_MONO))
        for stage in (0, 1):
            y += 15
            parts.append(_t(16, y + 3, w["legend"][stage], 8, 500, ink2))
            parts += [_dot(_MX + s[stage] * _MPX, y) for s in students]
            mark = _MX + min(max(got[k], 0), 105) * _MPX
            parts += [_line(_MX + want[k] * _MPX, y - 7, _MX + want[k] * _MPX, y + 7, ink3, 1.6),
                      _mark(mark, y, good[k], 7)]
            parts += _number_cell(292, y - 5.5, _learner(got[k]), good[k], 30)
            alt_rows.append(f"{name} {w['legend'][stage]} {_written(got[k])}")
            k += 1
    height = _foot(w, parts, bottom + 10, sum(good), off, extra)
    if off:
        key = _which(got, {"groups": _means_variant(lambda t, s, st: t / len(GROUPS)),
                           "pair": _means_variant(lambda t, s, st: t / 2),
                           "sum": _means_variant(lambda t, s, st: t),
                           "last": _means_variant(lambda t, s, st: s[-1][st])})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, stage_means):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("stage_means", lang, parts, height, off, alt_rows, note)


_ZX, _ZPX = 150.0, 0.8   # vs_control: where 0 percent lies, and the pixels for one percent


def _changes_variant(change) -> list:
    """vs_control on the practice and the exam means of C.MEANS, with change(mean, base) in the place of the
    course's change, in the order of the picture."""
    return [round(100 * change(MEANS[stage][name], MEANS[stage]["control"])) for stage in MEANS for name in GROUPS]


def vs_control_picture(seen) -> str:
    """For the practice problems and the exam, a bar for each group as long as the learner's change against the
    control group, with the course's change as a gray line and the learner's number in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["vs_control"]
    fn, got, extra = _dicts_of(seen, [(MEANS["practice"], "control"), (MEANS["exam"], "control")], list(GROUPS))
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [vs_control(MEANS[stage], "control")[name] for stage in MEANS for name in GROUPS]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good) or bool(extra)
    parts = [_t(8, 30, w["head"], 8, 600, ink2)]
    bottom = 46 + 15 * 2 * (len(GROUPS) + 1)
    for v in (-50, 0, 50, 100, 150):
        parts += [_t(_ZX + v * _ZPX, 42, f"{v:+d}" if v else "0", 8, 500, ink3, "middle"),
                  _line(_ZX + v * _ZPX, 46, _ZX + v * _ZPX, bottom, ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2")]
    alt_rows, y, k = [], 46, 0
    for j, stage in enumerate(MEANS):
        y += 15
        parts.append(_t(8, y + 3, w["legend"][j], 8.5, 700, ink))
        for name in GROUPS:
            y += 15
            value = min(max(got[k], -60), 160)
            start, end = sorted((_ZX, _ZX + value * _ZPX))
            parts += [_t(16, y + 3, name, 8, 500, ink2, font=_MONO),
                      _rect(start, y - 4.5, max(end - start, 0.8), 9,
                            "var(--ea-pred-wash)" if good[k] else "var(--ea-loss-wash)", pred if good[k] else loss, rx=1),
                      _line(_ZX + want[k] * _ZPX, y - 7, _ZX + want[k] * _ZPX, y + 7, ink3, 1.6)]
            parts += _number_cell(292, y - 5.5, _learner(got[k]), good[k], 30)
            alt_rows.append(f"{w['legend'][j]}, {name}: {_written(got[k])}")
            k += 1
    height = _foot(w, parts, bottom + 10, sum(good), off, extra)
    if off:
        key = _which(got, {"flip": _changes_variant(lambda m, b: (b - m) / b),
                           "ratio": _changes_variant(lambda m, b: m / b),
                           "own": _changes_variant(lambda m, b: (m - b) / m),
                           "points": _changes_variant(lambda m, b: m - b)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, vs_control):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("vs_control", lang, parts, height, off, alt_rows, note)


_DX, _DPX = 118.0, 32.0   # median: where the axis starts, and the pixels for a point out of 5


def _median_variant(middle) -> list:
    """median of each list of C.TESTS, with middle(ordered, values, m) in the place of the course's middle value."""
    return [middle(sorted(v), v, len(v) // 2) for v in TESTS.values()]


def median_picture(seen) -> str:
    """For the test before the lessons and the tests after them, the scores as dots, the course's median as a gray
    line, and the learner's median as a colored line and in a cell, with the gains it gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["median"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(copy.deepcopy(v)) for v in TESTS.values()])
    if type(got) is not list or not all(_number(g) for g in got):
        return _none(w)
    got = [_py(g) for g in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [median(v) for v in TESTS.values()]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(8, 30, w["head"], 8, 600, ink2)]
    bottom = 50 + 24 * len(TESTS)
    for v in range(6):
        parts += [_t(_DX + v * _DPX, 42, str(v), 8, 500, ink3, "middle"),
                  _line(_DX + v * _DPX, 46, _DX + v * _DPX, bottom, ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2")]
    alt_rows = []
    for k, (label, values) in enumerate(zip(w["legend"], TESTS.values())):
        y = 64 + 24 * k
        parts.append(_t(8, y + 3, label, 8, 600, ink2))
        seen_at = {}
        for v in values:   # equal scores stack upward
            n = seen_at.get(v, 0)
            seen_at[v] = n + 1
            parts.append(_dot(_DX + v * _DPX, y + 4 - 4.6 * n))
        mark = _DX + min(max(got[k], 0), 5.3) * _DPX
        parts += [_line(_DX + want[k] * _DPX, y - 9, _DX + want[k] * _DPX, y + 8, ink3, 1.6),
                  _mark(mark, y, good[k], 9)]
        parts += _number_cell(292, y - 5.5, _learner(got[k]), good[k], 30)
        alt_rows.append(f"{label} {_written(got[k])}")
    gains = w["gains"].format(ai=_learner(round(got[1] - got[0], 2)), cls=_learner(round(got[2] - got[0], 2)))
    parts.append(_t(8, bottom + 12, gains, 8.5, 600, ink2))
    height = _foot(w, parts, bottom + 20, sum(good), off, [])
    if off:
        key = _which(got, {"upper": _median_variant(lambda o, v, m: o[m]),
                           "lower": _median_variant(lambda o, v, m: o[m - 1]),
                           "unsorted": _median_variant(lambda o, v, m: (v[m - 1] + v[m]) / 2),
                           "mean": _median_variant(lambda o, v, m: sum(o) / len(o)),
                           "shift": _median_variant(lambda o, v, m: (o[m] + o[m + 1]) / 2)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, median):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("median", lang, parts, height, off, alt_rows, note)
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


_GROUPS = Named(GROUPS, "C.GROUPS")
_MEANS = {stage: Named(means, f'C.MEANS["{stage}"]') for stage, means in MEANS.items()}
_PRE, _AI_POST, _CLASS_POST = Named(PRE, "C.PRE"), Named(AI_POST, "C.AI_POST"), Named(CLASS_POST, "C.CLASS_POST")


def _sm(fill: str) -> str:
    return ("def stage_means(groups, stage):\n    means = {}\n    for name, students in groups.items():\n"
            "        total = 0\n        for student in students:\n            total += student[stage]\n"
            f"        means[name] = round({fill}, 1)\n    return means\n")


_SM_START = _sm("...")
_SM = _sm("total / len(students)")
_SM_FIXED = _sm("total / 10")                # almost: the 10 students of each group of the course
_SM_GROUPS = _sm("total / len(groups)")
_SM_PAIR = _sm("total / len(student)")
_SM_SUM = _sm("total")
_SM_LAST = _sm("student[stage]")
_SM_LIST = _sm("total / students")
_SM_LEN = _sm("total / len(stage)")


def _vc(fill: str) -> str:
    return ("def vs_control(means, control):\n    base = means[control]\n    changes = {}\n"
            "    for name, mean in means.items():\n"
            f"        change = {fill}\n        changes[name] = round(100 * change)\n    return changes\n")


_VC_START = _vc("...")
_VC = _vc("(mean - base) / base")
_VC_FIXED = _vc("(mean - 40) / 40")          # almost: the control group's practice mean of the course
_VC_FLIP = _vc("(base - mean) / base")
_VC_RATIO = _vc("mean / base")
_VC_OWN = _vc("(mean - base) / mean")
_VC_POINTS = _vc("mean - base")
_VC_TEXT = _vc("(mean - control) / control")
_VC_DICT = _vc("(means - base) / base")


def _md(fill: str) -> str:
    return ("def median(values):\n    ordered = sorted(values)\n    middle = len(ordered) // 2\n"
            "    if len(ordered) % 2 == 1:\n        return ordered[middle]\n"
            f"    return {fill}\n")


_MD_START = _md("...")
_MD = _md("(ordered[middle - 1] + ordered[middle]) / 2")
_MD_FIXED = _md("(ordered[3] + ordered[4]) / 2")      # almost: the 8 scores of each list of the course
_MD_UPPER = _md("ordered[middle]")
_MD_LOWER = _md("ordered[middle - 1]")
_MD_SHIFT = _md("(ordered[middle] + ordered[middle + 1]) / 2")
_MD_UNSORTED = _md("(values[middle - 1] + values[middle]) / 2")
_MD_ORDER = _md("ordered[middle - 1] + ordered[middle] / 2")
_MD_MEAN = _md("sum(ordered) / len(ordered)")
_MD_SLASH = _md("(ordered[len(ordered) / 2 - 1] + ordered[len(ordered) / 2]) / 2")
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
EXERCISES = {
    "stage_means": FunctionBox(
        name="stage_means",
        function="stage_means",
        start=_SM_START,
        solution=_SM,
        visible=[(_GROUPS, 0), (_GROUPS, 1)],
        hidden=[(_named({"app": [(70, 50), (90, 60)]}), 0),
                (_named({"before": [(40, 50), (60, 70), (80, 90)], "after": [(50, 55)]}), 1), (_named({}), 0)],
        show=_shown,
        first=[_DOTS],
        picture=stage_means_picture,
        mistakes=[
            Mistake("groups", wrong=_SM_GROUPS,
                    en="`{call}` gives {got}, and it should give {want}: you divide by `len(groups)`, the number of "
                       "groups, not by the number of students in the group. Which list holds the students of one "
                       "group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt door `len(groups)`, het aantal "
                       "groepen, niet door het aantal leerlingen in de groep. Welke lijst bevat de leerlingen van één "
                       "groep?"),
            Mistake("pair", wrong=_SM_PAIR,
                    en="`{call}` gives {got}, and it should give {want}: `student` is one pair of scores, so "
                       "`len(student)` is `2`. Which list holds all the students of the group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `student` is één paar scores, met "
                       "`len(student)` gelijk aan `2`. Welke lijst bevat alle leerlingen van de groep?"),
            Mistake("sum", wrong=_SM_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your numbers are the totals of the groups, "
                       "not their means. What do you divide the total by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je getallen zijn de totalen van de groepen, "
                       "geen gemiddelden. Waardoor deel je het totaal?"),
            Mistake("last", wrong=_SM_LAST,
                    en="`{call}` gives {got}, and it should give {want}: each number is the score of the last student "
                       "of the group. Which name holds the scores of all students added up?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk getal is de score van de laatste leerling "
                       "van de groep. Welke naam bevat de opgetelde scores van alle leerlingen?"),
            Mistake("list", error=_type_error("'int' and 'list'"),
                    en="With `{call}`, your function stops with a `TypeError`: `students` is a list, and Python cannot "
                       "divide a number by a list. How do you get the number of students in the list?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `students` is een lijst, en Python kan een "
                       "getal niet door een lijst delen. Hoe krijg je het aantal leerlingen in de lijst?"),
            Mistake("len", error=_type_error("'int' has no len()"),
                    en="With `{call}`, your function stops with a `TypeError`: `stage` is a number, `0` or `1`, and a "
                       "number has no length. Whose length do you need?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `stage` is een getal, `0` of `1`, en een "
                       "getal heeft geen lengte. Van welke lijst heb je de lengte nodig?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the mean of the group: the total divided by the number of "
                            "students.",
                      "nl": "Vervang de `...` door het gemiddelde van de groep: het totaal gedeeld door het aantal "
                            "leerlingen."},
            "arguments": _args_text("groups, stage", {"en": "a dict of groups and a stage",
                                                      "nl": "een dict met groepen en een fase"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your code divide the total of each "
                            "group by the number of students in that group?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je code het totaal van elke groep "
                            "door het aantal leerlingen in deze groep?"},
            "almost": {"en": "Right for the cases the check shows first, with groups of 10 students. But `{call}` "
                             "gives {got}, and it should give {want}. Does your code count the students of each group?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met groepen van 10 leerlingen. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Telt je code de leerlingen van "
                             "elke groep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which group scores highest on the practice "
                              "problems, and which on the exam?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke groep scoort het hoogst bij het "
                              "oefenen, en welke bij de toets?"},
        },
    ),
    "vs_control": FunctionBox(
        name="vs_control",
        function="vs_control",
        start=_VC_START,
        solution=_VC,
        visible=[(_MEANS["practice"], "control"), (_named({"control": 40.0, "app": 50.0}), "control")],
        hidden=[(_MEANS["exam"], "control"), (_named({"lecture": 3.5, "tutor": 4.5}), "lecture"),
                (_named({"before": 50.0, "after": 75.0}), "before")],
        show=_shown,
        first=[_DOTS],
        picture=vs_control_picture,
        mistakes=[
            Mistake("flip", wrong=_VC_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your signs are turned around. A group above "
                       "the control group should get a positive change. Which mean comes first in the subtraction?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je tekens staan omgekeerd. Een groep boven de "
                       "controlegroep hoort een positieve verandering te krijgen. Welk gemiddelde komt eerst in het "
                       "verschil?"),
            Mistake("ratio", wrong=_VC_RATIO,
                    en="`{call}` gives {got}, and it should give {want}: your numbers are each mean as a percentage "
                       "of the control group's, with the control group at `100`. What do you subtract before you "
                       "divide?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je getallen zijn elk gemiddelde als percentage "
                       "van het gemiddelde van de controlegroep, met de controlegroep op `100`. Wat trek je af "
                       "voordat je deelt?"),
            Mistake("own", wrong=_VC_OWN,
                    en="`{call}` gives {got}, and it should give {want}: you divide the difference by each group's own "
                       "mean, not by the control group's. Which mean is the change measured against?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt het verschil door het eigen "
                       "gemiddelde van elke groep, niet door het gemiddelde van de controlegroep. Ten opzichte van "
                       "welk gemiddelde meet je de verandering?"),
            Mistake("points", wrong=_VC_POINTS,
                    en="`{call}` gives {got}, and it should give {want}: your numbers are differences in points times "
                       "100, since you do not divide by the control group's mean. What turns a difference into a "
                       "share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je getallen zijn verschillen in punten keer "
                       "100, zonder deling door het gemiddelde van de controlegroep. Wat maakt van een verschil een "
                       "aandeel?"),
            Mistake("text", error=_type_error("'float' and 'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `control` is the name of the control "
                       "group, text such as `\"control\"`, and Python cannot subtract text from a number. Which name "
                       "holds the control group's mean?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `control` is de naam van de controlegroep, "
                       "tekst zoals `\"control\"`, en Python kan geen tekst van een getal aftrekken. Welke naam bevat "
                       "het gemiddelde van de controlegroep?"),
            Mistake("dict", error=_type_error("'dict' and 'float'"),
                    en="With `{call}`, your function stops with a `TypeError`: `means` is the whole dict, and Python "
                       "cannot subtract a number from a dict. Which name does the `for` line give you for one mean?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `means` is de hele dict, en Python kan geen "
                       "getal van een dict aftrekken. Welke naam geeft de `for`-regel je voor één gemiddelde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the change of `mean` against `base`, as a share of `base`.",
                      "nl": "Vervang de `...` door de verandering van `mean` ten opzichte van `base`, als aandeel van "
                            "`base`."},
            "arguments": _args_text("means, control", {"en": "a dict of means and the name of the control group",
                                                       "nl": "een dict met gemiddelden en de naam van de "
                                                             "controlegroep"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your code divide the difference "
                            "between `mean` and `base` by `base`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je code het verschil tussen `mean` "
                            "en `base` door `base`?"},
            "almost": {"en": "Right for the cases the check shows first, with a control mean of 40. But `{call}` gives "
                             "{got}, and it should give {want}. Does your code use the `base` of each call?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met een gemiddelde van 40 voor "
                             "de controlegroep. Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je code "
                             "de `base` van elke aanroep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how much does the chatbot group gain in "
                              "practice, and what is left of it on the exam?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel wint de chatbotgroep bij het "
                              "oefenen, en wat blijft daarvan over bij de toets?"},
        },
    ),
    "median": FunctionBox(
        name="median",
        function="median",
        start=_MD_START,
        solution=_MD,
        visible=[(_PRE,), (_AI_POST,)],
        hidden=[(_CLASS_POST,), (_named([3, 1, 2]),), (_named([2.0, 4.0, 1.0, 3.0, 5.0, 6.0]),), (_named([7.5]),)],
        show=_shown,
        first=[_DOTS],
        picture=median_picture,
        mistakes=[
            Mistake("upper", wrong=_MD_UPPER,
                    en="`{call}` gives {got}, and it should give {want}: with an even number of values, you give only "
                       "the upper of the two middle values. What lies halfway between the two?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij een even aantal waarden geef je alleen de "
                       "bovenste van de twee middelste waarden. Wat ligt halverwege de twee?"),
            Mistake("lower", wrong=_MD_LOWER,
                    en="`{call}` gives {got}, and it should give {want}: with an even number of values, you give only "
                       "the lower of the two middle values. What lies halfway between the two?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij een even aantal waarden geef je alleen de "
                       "onderste van de twee middelste waarden. Wat ligt halverwege de twee?"),
            Mistake("shift", wrong=_MD_SHIFT,
                    en="`{call}` gives {got}, and it should give {want}: you take the two values right above the "
                       "middle. With 8 values, `middle` is `4`, and the middle two have the places `3` and `4`. "
                       "Which places do you need?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt de twee waarden net boven het midden. "
                       "Bij 8 waarden is `middle` gelijk aan `4`, en de twee middelste staan op de plaatsen `3` en "
                       "`4`. Welke plaatsen heb je nodig?"),
            Mistake("unsorted", wrong=_MD_UNSORTED,
                    en="`{call}` gives {got}, and it should give {want}: you take the middle values of `values`, the "
                       "list in the order it came in, not of the sorted list. Which name holds the sorted values?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt de middelste waarden van `values`, de "
                       "lijst in de oorspronkelijke volgorde, niet van de gesorteerde lijst. Welke naam bevat de "
                       "gesorteerde waarden?"),
            Mistake("order", wrong=_MD_ORDER,
                    en="`{call}` gives {got}, and it should give {want}: Python divides before it adds, so only the "
                       "second value is halved. Where do the parentheses go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Python deelt voordat het optelt, en zo wordt "
                       "alleen de tweede waarde gehalveerd. Waar horen de haakjes?"),
            Mistake("mean", wrong=_MD_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: your code gives the mean of all values, not "
                       "the middle value. Which values sit in the middle of the sorted list?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code geeft het gemiddelde van alle waarden, "
                       "niet de middelste waarde. Welke waarden staan in het midden van de gesorteerde lijst?"),
            Mistake("slash", error=_type_error("list indices must be integers"),
                    en="With `{call}`, your function stops with a `TypeError`: `/` always gives a float, such as "
                       "`4.0`, and a place in a list must be a whole number. Which name already holds the place of "
                       "the middle?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `/` geeft altijd een float, zoals `4.0`, en "
                       "een plaats in een lijst moet een geheel getal zijn. Welke naam bevat al de plaats van het "
                       "midden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the value halfway between the two middle values of `ordered`.",
                      "nl": "Vervang de `...` door de waarde halverwege de twee middelste waarden van `ordered`."},
            "arguments": _args_text("values", {"en": "a list of scores", "nl": "een lijst met scores"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. With an even number of values, does your "
                            "code give the value halfway between the two middle values of the sorted list?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je code bij een even aantal waarden "
                            "de waarde halverwege de twee middelste waarden van de gesorteerde lijst?"},
            "almost": {"en": "Right for the cases the check shows first, with lists of 8 scores. But `{call}` gives "
                             "{got}, and it should give {want}. Does your code use `middle`, the place it works out "
                             "for each list?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met lijsten van 8 scores. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je code `middle`, de "
                             "plaats voor elke lijst?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how far does each median after a lesson lie "
                              "above the median of the first test?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe ver ligt elke mediaan na een les "
                              "boven de mediaan van de eerste test?"},
        },
    ),
}

REQUIRED = ["stage_means", "vs_control", "median", "recall"]

CASES = [
    ("stage_means", _SM_START, "empty", None),
    ("stage_means", "", "empty", None),
    ("stage_means", _SM, "correct", None),
    ("stage_means", _sm("(total) / len(students)"), "correct", None),
    ("stage_means", _sm("sum(s[stage] for s in students) / len(students)"), "correct", None),
    ("stage_means", _SM_FIXED, "almost", None),
    ("stage_means", _SM_GROUPS, "wrong", "groups"),
    ("stage_means", _SM_PAIR, "wrong", "pair"),
    ("stage_means", _SM_SUM, "wrong", "sum"),
    ("stage_means", _SM_LAST, "wrong", "last"),
    ("stage_means", _sm("total / 3"), "wrong", None),
    ("stage_means", _SM_LIST, "error", "list"),
    ("stage_means", _SM_LEN, "error", "len"),
    ("stage_means", _sm("total / len(students"), "error", None),
    ("stage_means", _SM.replace("def stage_means(groups, stage):", "def stage_means(groups):"), "error", "arguments"),
    ("stage_means", _SM.replace("    return means\n", "    answer = means\n"), "wrong", "no-return"),
    ("stage_means", _SM.replace("    return means\n", "    print(means)\n"), "wrong", "prints"),
    ("stage_means", _SM + "    more = ...\n", "wrong", "dots-left"),
    ("stage_means", "x = 1\n", "wrong", "no-function"),
    ("vs_control", _VC_START, "empty", None),
    ("vs_control", "", "empty", None),
    ("vs_control", _VC, "correct", None),
    ("vs_control", _vc("mean / base - 1"), "correct", None),
    ("vs_control", _vc("(mean - base) / means[control]"), "correct", None),
    ("vs_control", _VC_FIXED, "almost", None),
    ("vs_control", _VC_FLIP, "wrong", "flip"),
    ("vs_control", _VC_RATIO, "wrong", "ratio"),
    ("vs_control", _VC_OWN, "wrong", "own"),
    ("vs_control", _VC_POINTS, "wrong", "points"),
    ("vs_control", _vc("(mean - base) / base / 2"), "wrong", None),
    ("vs_control", _VC_TEXT, "error", "text"),
    ("vs_control", _VC_DICT, "error", "dict"),
    ("vs_control", _vc("(mean - base /"), "error", None),
    ("vs_control", _VC.replace("def vs_control(means, control):", "def vs_control(means):"), "error", "arguments"),
    ("vs_control", _VC.replace("    return changes\n", "    answer = changes\n"), "wrong", "no-return"),
    ("vs_control", _VC.replace("    return changes\n", "    print(changes)\n"), "wrong", "prints"),
    ("vs_control", _VC + "    more = ...\n", "wrong", "dots-left"),
    ("vs_control", "x = 1\n", "wrong", "no-function"),
    ("median", _MD_START, "empty", None),
    ("median", "", "empty", None),
    ("median", _MD, "correct", None),
    ("median", _md("(ordered[middle] + ordered[middle - 1]) / 2"), "correct", None),
    ("median", _md("sum(ordered[middle - 1:middle + 1]) / 2"), "correct", None),
    ("median", _MD_FIXED, "almost", None),
    ("median", _MD_UPPER, "wrong", "upper"),
    ("median", _MD_LOWER, "wrong", "lower"),
    ("median", _MD_SHIFT, "wrong", "shift"),
    ("median", _MD_UNSORTED, "wrong", "unsorted"),
    ("median", _MD_ORDER, "wrong", "order"),
    ("median", _MD_MEAN, "wrong", "mean"),
    ("median", _md("ordered[0]"), "wrong", None),
    ("median", _MD_SLASH, "error", "slash"),
    ("median", _md("(ordered[middle - 1] + ordered[middle] / 2"), "error", None),
    ("median", _MD.replace("def median(values):", "def median():"), "error", "arguments"),
    ("median", _MD.replace("    return (ordered", "    answer = (ordered"), "wrong", "unreached"),
    ("median", _MD.replace("        return ordered[middle]\n", "        answer = ordered[middle]\n").replace(
        "    return (ordered", "    answer = (ordered"), "wrong", "no-return"),
    ("median", _MD.replace("    return (ordered[middle - 1] + ordered[middle]) / 2\n",
                           "    print((ordered[middle - 1] + ordered[middle]) / 2)\n"), "wrong", "prints"),
    ("median", _MD + "    more = ...\n", "wrong", "dots-left"),
    ("median", "x = 1\n", "wrong", "no-function"),
]
