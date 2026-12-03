# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-exposure-and-starters: exposure gives the exposure of each made-up job, the mean of the
scores of its tasks; rank_of gives the place of a job when an index lists the jobs from high to low; gap gives, for
one age group, the mean change in jobs with high exposure minus the mean change in jobs with low exposure.

Sources, read on 3 December 2026.
- Carl Benedikt Frey and Michael A. Osborne, The Future of Employment: How Susceptible Are Jobs to Computerisation?,
  Oxford Martin School, September 17, 2013,
  https://www.oxfordmartin.ox.ac.uk/publications/the-future-of-employment: "estimate the probability of
  computerisation for 702 detailed occupations"; "about 47 percent of total US employment is at risk".
- Tyna Eloundou, Sam Manning, Pamela Mishkin and Daniel Rock, GPTs are GPTs: An Early Look at the Labor Market Impact
  Potential of Large Language Models, arXiv:2303.10130, first version 17 March 2023, fifth version 21 August 2023,
  https://arxiv.org/abs/2303.10130: "around 80% of the U.S. workforce could have at least 10% of their work tasks
  affected by the introduction of LLMs"; "approximately 19% of workers may see at least 50% of their tasks impacted";
  a task counts as exposed when access to a large language model "would reduce the time required for a human to
  perform a specific DWA or complete a task by at least 50 percent"; "We obtained human annotations by applying the
  rubric to each O*NET Detailed Worker Activity (DWA)", and GPT-4 applied the same rubric.
- Anthropic, Introducing the Anthropic Economic Index, 10 February 2025,
  https://www.anthropic.com/news/the-anthropic-economic-index, with Kunal Handa and others, Which Economic Tasks are
  Performed with AI? Evidence from Millions of Claude Conversations, arXiv:2503.04761, 11 February 2025,
  https://arxiv.org/abs/2503.04761: "AI usage primarily concentrates in software development and writing tasks";
  "approximately 36% of occupations using AI for at least a quarter of their associated tasks"; "only approximately 4%
  of jobs used AI for at least 75% of tasks"; "with 57% of tasks being augmented and 43% of tasks being automated".
- Erik Brynjolfsson, Bharat Chandar and Ruyu Chen, Canaries in the Coal Mine? Six Facts about the Recent Employment
  Effects of Artificial Intelligence, Stanford Digital Economy Lab, first documented in August 2025, revised 12 August
  2026, https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/, on payroll data of ADP covering
  millions of US workers: "employment of young workers (ages 22–25) in AI-exposed occupations now stands 19% below
  where it would be"; earlier estimates: "(a 13% relative decline as of July 2025 data; 16% as of September 2025
  data)"; the exposed occupations include ones "such as software development and customer service"; in those
  occupations "every older age group had grown, by as much as 11% for workers aged 35–40"; "The declines are
  concentrated where AI is used to automate work"; "we do not find this same pattern in jobs where AI is used to
  complement workers".

The tasks, scores and jobs, the automation risks, and the changes in jobs per age group are made up by the course:
they show the ideas of the sources, not their measurements. The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

import pandas as pd   # here, so the first import of pandas never counts against the time limit of a check

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake


LESSON = "soc-exposure-and-starters"
LANGS = ("en", "nl")

# made-up tasks of six made-up jobs, each scored for exposure: 1 when a large language model alone could halve the
# time the task takes, 0.5 when it could with extra software around it, and 0 when it could not
_TASK_ROWS = [
    ("bookkeeper", "enter invoices", 1.0), ("bookkeeper", "match bank statements", 1.0),
    ("bookkeeper", "prepare tax forms", 0.5), ("bookkeeper", "answer client questions", 0.5),
    ("bookkeeper", "check receipts", 0.5),
    ("cashier", "scan items", 0.0), ("cashier", "take payments", 0.0), ("cashier", "answer product questions", 0.5),
    ("cashier", "count the till", 0.0), ("cashier", "write the shift report", 1.0),
    ("nurse", "give medicine", 0.0), ("nurse", "care for patients", 0.0), ("nurse", "write care notes", 0.5),
    ("nurse", "plan shifts", 0.5), ("nurse", "talk with families", 0.0),
    ("programmer", "write code", 1.0), ("programmer", "fix bugs", 0.5), ("programmer", "write documentation", 1.0),
    ("programmer", "review code", 0.5), ("programmer", "meet with users", 0.0),
    ("truck driver", "drive the route", 0.0), ("truck driver", "load and unload", 0.0),
    ("truck driver", "plan the route", 1.0), ("truck driver", "fill in the logbook", 1.0),
    ("truck driver", "talk with customers", 0.0),
    ("writer", "draft texts", 1.0), ("writer", "edit texts", 1.0), ("writer", "research a topic", 1.0),
    ("writer", "interview people", 0.0), ("writer", "pitch ideas", 1.0),
]
TASKS = pd.DataFrame(_TASK_ROWS, columns=["job", "task", "score"])
# a second made-up table, with fewer tasks per job
SHORT_TASKS = pd.DataFrame([("chef", "cook dishes", 0.0), ("chef", "plan the menu", 0.5), ("chef", "order food", 0.0),
                            ("editor", "edit texts", 1.0), ("editor", "pick stories", 0.5)],
                           columns=["job", "task", "score"])
JOBS = sorted(set(TASKS["job"]))   # sorted by name, as groupby sorts them
# a made-up automation risk of each job, in the spirit of Frey and Osborne: the chance that machines take over the job
RISK = {"bookkeeper": 0.9, "cashier": 0.95, "nurse": 0.05, "programmer": 0.5, "truck driver": 0.8, "writer": 0.1}
# made-up changes in the number of workers, in percent, from late 2022 to mid 2025, for each age group in three jobs
# with high exposure and three jobs with low exposure
AGES = ["22-25", "26-30", "31-34", "35-40"]
_CHANGES = {"22-25": ([-12, -8, -7], [4, 6, 5]), "26-30": ([-3, 0, 0], [3, 4, 5]),
            "31-34": ([2, 3, 1], [3, 5, 4]), "35-40": ([8, 6, 7], [5, 6, 4])}
_HIGH = ["programmer", "support agent", "writer"]
_LOW = ["cook", "electrician", "nurse"]
STARTERS = pd.DataFrame(
    [(age, job, "high", change) for age in AGES for job, change in zip(_HIGH, _CHANGES[age][0])]
    + [(age, job, "low", change) for age in AGES for job, change in zip(_LOW, _CHANGES[age][1])],
    columns=["age", "job", "exposure", "change"]).sort_values(["age", "exposure", "job"], ignore_index=True)


def exposure(tasks):
    """The exposure of each job: the mean of the scores of its tasks, rounded to 2 decimals, as a dict."""
    per_job = tasks.groupby("job")["score"].mean()
    return dict(per_job.round(2))


def rank_of(index, job):
    """The place of job when the index lists the jobs from high to low: 1 plus the number of jobs above it."""
    place = 1
    for other in index:
        if index[other] > index[job]:
            place = place + 1
    return place


def gap(table, age):
    """For one age group: the mean change in jobs with high exposure minus the mean change in jobs with low exposure."""
    rows = table[table["age"] == age]
    means = rows.groupby("exposure")["change"].mean()
    return round(means["high"] - means["low"], 1)


EXPOSURE = {job: float(v) for job, v in exposure(TASKS).items()}


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "exposure": EXPOSURE,
        "mean_score": float(TASKS["score"].mean()),
        "risk_ranks": {job: rank_of(RISK, job) for job in JOBS},
        "exposure_ranks": {job: rank_of(EXPOSURE, job) for job in JOBS},
        "gaps": {age: float(gap(STARTERS, age)) for age in AGES},
        "means": {age: {k: float(v) for k, v in STARTERS[STARTERS["age"] == age].groupby("exposure")["change"].mean().items()}
                  for age in AGES},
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
        "title": "From tasks to a job, and who feels it first",
        "top": "A made-up bookkeeper: the score of each task",
        "tasks": {"enter invoices": "enter invoices", "match bank statements": "match bank statements",
                  "prepare tax forms": "prepare tax forms", "answer client questions": "answer client questions",
                  "check receipts": "check receipts"},
        "mean": "exposure: the mean of the scores, {v}",
        "bottom": "Made-up change in workers, in %, by age and exposure",
        "high": "high exposure",
        "low": "low exposure",
        "age": "ages {a}",
        "sources": ["Scores: after Eloundou, Manning, Mishkin and Rock (2023)",
                    "Ages: after Brynjolfsson, Chandar and Chen (2025, 2026)"],
        "alt": "Two charts. On top, the five tasks of a made-up bookkeeper with their scores, {rows}; the exposure is "
               "the mean of the scores, {mean}. Below, the made-up change in the number of workers in jobs with high "
               "and low exposure: for ages 22-25 {young_high} and {young_low}, for ages 35-40 {old_high} and "
               "{old_low}.",
    },
    "nl": {
        "title": "Van taken naar een baan, en wie het eerst merkt",
        "top": "Een verzonnen boekhouder: de score van elke taak",
        "tasks": {"enter invoices": "facturen invoeren", "match bank statements": "bankafschriften afstemmen",
                  "prepare tax forms": "belastingaangiftes voorbereiden",
                  "answer client questions": "vragen van klanten beantwoorden",
                  "check receipts": "bonnetjes nakijken"},
        "mean": "blootstelling: het gemiddelde van de scores, {v}",
        "bottom": "Verzonnen verandering in werkenden, in %, naar leeftijd en blootstelling",
        "high": "hoge blootstelling",
        "low": "lage blootstelling",
        "age": "{a} jaar",
        "sources": ["Scores: naar Eloundou, Manning, Mishkin en Rock (2023)",
                    "Leeftijden: naar Brynjolfsson, Chandar en Chen (2025, 2026)"],
        "alt": "Twee grafieken. Boven de vijf taken van een verzonnen boekhouder met de scores, {rows}; de "
               "blootstelling is het gemiddelde van de scores, {mean}. Onder de verzonnen verandering in het aantal "
               "werkenden in banen met een hoge en een lage blootstelling: bij 22 tot en met 25 jaar {young_high} en "
               "{young_low}, bij 35 tot en met 40 jaar {old_high} en {old_low}.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text of the lesson writes it, with a decimal comma in Dutch."""
    text_ = f"{v:g}" if v >= 0 else "−" + f"{-v:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def idea_picture(lang: str) -> str:
    """Two small charts in ink only: the tasks of the made-up bookkeeper with their scores and its exposure, and the
    made-up mean change in workers in jobs with high and low exposure for the youngest and an older age group."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(8, 32, w["top"], 8.5, 600, ink2)]
    rows = TASKS[TASKS["job"] == "bookkeeper"]
    for k, (task, score) in enumerate(zip(rows["task"], rows["score"])):
        y = 46 + 15 * k
        parts += [_t(8, y + 3, w["tasks"][task], 8, 500, ink2),
                  _rect(176, y - 5, 10, 10, "none", ink3, rx=1.5),
                  _rect(176, y - 5 + 10 * (1 - score), 10, 10 * score, ink3, "none", rx=1.5),
                  _t(194, y + 3, _num(score, lang), 8, 600, ink)]
    mean = exposure(TASKS)["bookkeeper"]
    parts += [_line(8, 121, 230, 121, ink3, 0.8), _t(8, 133, w["mean"].format(v=_num(mean, lang)), 8.5, 700, ink),
              _t(8, 158, w["bottom"], 8.5, 600, ink2)]
    zero, px = 200.0, 3.6
    parts.append(_line(40, zero, 300, zero, ink3, 0.8))
    means = numbers()["means"]
    for k, age in enumerate(("22-25", "35-40")):
        cx = 110 + 120 * k
        for j, group in enumerate(("high", "low")):
            v = means[age][group]
            x = cx - 30 + 32 * j
            top = zero - max(v, 0) * px
            parts.append(_rect(x, top, 28, abs(v) * px, ink2 if group == "high" else "none", ink2, rx=1.5))
            label_y = top - 4 if v >= 0 else zero + abs(v) * px + 10
            parts.append(_t(x + 14, label_y, _num(v, lang), 8, 600, ink, "middle"))
        parts.append(_t(cx + 2, 254, w["age"].format(a=age), 8, 600, ink2, "middle"))
    parts += [_rect(40, 263, 9, 9, ink2, ink2, rx=1.5), _t(53, 271, w["high"], 8, 500, ink2),
              _rect(160, 263, 9, 9, "none", ink2, rx=1.5), _t(173, 271, w["low"], 8, 500, ink2),
              _line(8, 282, 322, 282, ink3, 0.8),
              _t(8, 295, w["sources"][0], 8, 500, ink3), _t(8, 306, w["sources"][1], 8, 500, ink3)]
    alt = w["alt"].format(
        rows=", ".join(f"{w['tasks'][t]} {_num(s, lang)}" for t, s in zip(rows["task"], rows["score"])),
        mean=_num(mean, lang), young_high=_num(means["22-25"]["high"], lang),
        young_low=_num(means["22-25"]["low"], lang), old_high=_num(means["35-40"]["high"], lang),
        old_low=_num(means["35-40"]["low"], lang))
    return _svg(314, alt, parts)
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
        "yours": {"exposure": "your exposure", "rank_of": "your rank_of", "gap": "your gap"},
        "alt": {"exposure": "For each made-up job, the scores of its five tasks and the exposure your exposure gives: "
                            "{rows}.",
                "rank_of": "The place of each made-up job under the made-up automation risk and under the exposure, "
                           "as your rank_of gives it: {rows}.",
                "gap": "For each age group, the gap your gap gives between jobs with high and low exposure: {rows}."},
        "exposure": {
            "title": "Your exposure, job by job",
            "intro": "For each made-up job, the scores of its five tasks as squares, full for 1 and half for 0.5, "
                     "then a bar as long as the exposure your exposure(C.TASKS) gives, with a gray line at the "
                     "course's answer.",
            "none": "No picture yet: once your function gives a number for each job, it appears here.",
            "keys": "No picture yet: the keys of your dict are not the six jobs of C.TASKS. Does your code group the "
                    "rows by `job`?",
            "right": "Right: the writer comes out highest, at 0.8, and the nurse lowest, at 0.2. Exposure says how "
                     "many tasks a model could speed up, not whether the job goes away.",
            "sum": "Your numbers are the sums of the scores, above 1 for most jobs. Which number per group gives the "
                   "average score?",
            "max": "Your numbers are the highest score of each job: one exposed task makes the whole job exposed. "
                   "Which number per group gives the average score?",
            "tasks": "Every job gets 5, the number of its tasks. Which number per group gives the average score?",
            "off": "Some numbers differ from the course. Does your code take the mean score of the tasks of each "
                   "job?",
            "elsewhere": "Right for C.TASKS, but not in every case of the check. What if a job has fewer than five "
                         "tasks?",
            "count": "right for {n} of 6 jobs",
        },
        "rank_of": {
            "title": "Your rank_of, two lists side by side",
            "intro": "On the left, the six made-up jobs in the order of the made-up automation risk, on the right in "
                     "the order of the exposure, with the place your rank_of gives in each cell. A line joins the two "
                     "places of a job.",
            "none": "No picture yet: once your function gives a whole number for each job, it appears here.",
            "right": "Right: the cashier is first in automation risk but fifth in exposure, and the writer goes from "
                     "fifth to first. Two indices, two different lists.",
            "below": "Your places count from the bottom: the lowest value gets place 1. Should a job above it push it "
                     "down?",
            "self": "Every place is one too high: your condition counts the job itself. Does a job push itself down?",
            "names": "Your places follow the names from A to Z, not the values. Where does the value of a job stand?",
            "fixed": "Your places count the values above 0.5, whatever the job. Which value should the other jobs "
                     "beat?",
            "off": "Some places differ from the course. Does your condition count the jobs with a higher value?",
            "elsewhere": "Right for these two indices, but not in every case of the check. Where does a job end up "
                         "when it ties with another?",
            "risk": "automation risk",
            "exposure": "exposure",
            "count": "right for {n} of 12 places",
        },
        "gap": {
            "title": "Your gap, age group by age group",
            "intro": "A bar for each age group, as long as the gap your gap(C.STARTERS, age) gives: the mean change "
                     "in jobs with high exposure minus the mean change in jobs with low exposure, in percentage "
                     "points, with a gray line at the course's answer.",
            "none": "No picture yet: once your function gives a number for each age group, it appears here.",
            "right": "Right: workers aged 22-25 in exposed jobs fell 14 points behind, those aged 26-30 fell 5 points "
                     "behind, and at 35-40 exposed jobs grew 2 points more. In these made-up numbers, the change "
                     "shows first among starters.",
            "opposite": "Every gap has the wrong sign: your code takes the low group minus the high group. Which group "
                        "comes first?",
            "high": "Your bars show the mean change in jobs with high exposure alone. What do you subtract?",
            "low": "Your bars show the mean change in jobs with low exposure alone. Where is the mean of the high "
                   "group?",
            "ratio": "Your bars show the high group divided by the low group. Which sign gives the difference?",
            "fixed": "Your code subtracts 5 in every age group. Where is the mean of the low group?",
            "order": "All your gaps are at or below zero: your code always subtracts the larger mean. What should the "
                     "gap be at 35-40, where exposed jobs grew more?",
            "off": "Some gaps differ from the course. Does your code take the mean of the high group minus the mean "
                   "of the low group?",
            "elsewhere": "Right for C.STARTERS, but not in every case of the check. Does your code use the table it "
                         "gets?",
            "head": "gap in percentage points",
            "count": "right for {n} of 4 age groups",
        },
    },
    "nl": {
        "yours": {"exposure": "jouw exposure", "rank_of": "jouw rank_of", "gap": "jouw gap"},
        "alt": {"exposure": "Voor elke verzonnen baan de scores van de vijf taken en de blootstelling uit jouw "
                            "exposure: {rows}.",
                "rank_of": "De plaats van elke verzonnen baan bij het verzonnen automatiseringsrisico en bij de "
                           "blootstelling, volgens jouw rank_of: {rows}.",
                "gap": "Voor elke leeftijdsgroep de kloof uit jouw gap tussen banen met een hoge en een lage "
                       "blootstelling: {rows}."},
        "exposure": {
            "title": "Jouw exposure, baan voor baan",
            "intro": "Voor elke verzonnen baan de scores van de vijf taken als vierkantjes, vol bij 1 en half bij "
                     "0,5, en dan een balk zo lang als de blootstelling uit jouw exposure(C.TASKS), met een grijze "
                     "lijn bij het antwoord van de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elke baan een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "keys": "Nog geen afbeelding: de keys van je dict zijn niet de zes banen van C.TASKS. Groepeert je code "
                    "de rijen op `job`?",
            "right": "Goed: `writer` komt het hoogst uit, op 0,8, en `nurse` het laagst, op 0,2. Blootstelling zegt "
                     "hoeveel taken een model sneller kan maken, en niet of de baan verdwijnt.",
            "sum": "Je getallen zijn de sommen van de scores, boven 1 bij de meeste banen. Welk getal per groep geeft "
                   "de gemiddelde score?",
            "max": "Je getallen zijn de hoogste score van elke baan: één blootgestelde taak maakt de hele baan "
                   "blootgesteld. Welk getal per groep geeft de gemiddelde score?",
            "tasks": "Elke baan krijgt 5, het aantal taken. Welk getal per groep geeft de gemiddelde score?",
            "off": "Sommige getallen wijken af van de course. Neemt je code de gemiddelde score van de taken van elke "
                   "baan?",
            "elsewhere": "Goed voor C.TASKS, maar niet in elk geval van de check. Wat als een baan minder dan vijf "
                         "taken heeft?",
            "count": "goed voor {n} van de 6 banen",
        },
        "rank_of": {
            "title": "Jouw rank_of, twee lijsten naast elkaar",
            "intro": "Links de zes verzonnen banen in de volgorde van het verzonnen automatiseringsrisico, rechts in "
                     "de volgorde van de blootstelling, met in elke cel de plaats uit jouw rank_of. Een lijn verbindt "
                     "de twee plaatsen van een baan.",
            "none": "Nog geen afbeelding: zodra je functie voor elke baan een heel getal geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: `cashier` staat eerste bij het automatiseringsrisico en vijfde bij de blootstelling, en "
                     "`writer` gaat van vijfde naar eerste. Twee indexen, twee verschillende lijsten.",
            "below": "Je plaatsen tellen vanaf de onderkant: de laagste waarde krijgt plaats 1. Moet een baan erboven "
                     "deze baan lager zetten?",
            "self": "Elke plaats is één te hoog: je voorwaarde telt de baan zelf mee. Zet een baan zichzelf lager?",
            "names": "Je plaatsen volgen de namen van A tot Z, en niet de waarden. Waar staat de waarde van een baan?",
            "fixed": "Je plaatsen tellen de waarden boven 0,5, welke baan het ook is. Welke waarde moeten de andere "
                     "banen overtreffen?",
            "off": "Sommige plaatsen wijken af van de course. Telt je voorwaarde de banen met een hogere waarde?",
            "elsewhere": "Goed voor deze twee indexen, maar niet in elk geval van de check. Waar komt een baan terecht "
                         "met dezelfde waarde als een andere baan?",
            "risk": "automatiseringsrisico",
            "exposure": "blootstelling",
            "count": "goed voor {n} van de 12 plaatsen",
        },
        "gap": {
            "title": "Jouw gap, leeftijdsgroep voor leeftijdsgroep",
            "intro": "Een balk voor elke leeftijdsgroep, zo lang als de kloof uit jouw gap(C.STARTERS, age): de "
                     "gemiddelde verandering in banen met een hoge blootstelling min de gemiddelde verandering in "
                     "banen met een lage blootstelling, in procentpunten, met een grijze lijn bij het antwoord van de "
                     "course.",
            "none": "Nog geen afbeelding: zodra je functie voor elke leeftijdsgroep een getal geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: werkenden van 22 tot en met 25 jaar in blootgestelde banen raakten 14 punten achter, van "
                     "26 tot en met 30 jaar 5 punten, en bij 35 tot en met 40 jaar groeiden blootgestelde banen 2 "
                     "punten meer. In deze verzonnen getallen is de verandering het eerst zichtbaar bij starters.",
            "opposite": "Elke kloof heeft het verkeerde teken: je code neemt de lage groep min de hoge groep. Welke "
                        "groep komt eerst?",
            "high": "Je balken tonen alleen de gemiddelde verandering in banen met een hoge blootstelling. Wat trek "
                    "je ervan af?",
            "low": "Je balken tonen alleen de gemiddelde verandering in banen met een lage blootstelling. Waar staat "
                   "het gemiddelde van de hoge groep?",
            "ratio": "Je balken tonen de hoge groep gedeeld door de lage groep. Welk teken geeft het verschil?",
            "fixed": "Je code trekt in elke leeftijdsgroep 5 af. Waar staat het gemiddelde van de lage groep?",
            "order": "Al je kloven liggen op of onder nul: je code trekt altijd het grootste gemiddelde af. Wat hoort "
                     "de kloof te zijn bij 35 tot en met 40 jaar, waar blootgestelde banen meer groeiden?",
            "off": "Sommige kloven wijken af van de course. Neemt je code het gemiddelde van de hoge groep min het "
                   "gemiddelde van de lage groep?",
            "elsewhere": "Goed voor C.STARTERS, maar niet in elk geval van de check. Gebruikt je code de meegegeven "
                         "tabel?",
            "head": "kloof in procentpunten",
            "count": "goed voor {n} van de 4 leeftijdsgroepen",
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


def _scores(job: str) -> list:
    """The scores of the tasks of a job of TASKS, in their order."""
    return [float(s) for s in TASKS[TASKS["job"] == job]["score"]]


_XB, _XW = 172.0, 112.0   # exposure: where the bars start, and the length of an exposure of 1


def exposure_picture(seen) -> str:
    """For each made-up job, from the most exposed down, the scores of its tasks as small squares and a bar as long
    as the learner's exposure, with a gray line at the course's answer and the learner's number in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["exposure"]
    fn = _fn(seen)
    got = _call(lambda: fn(TASKS.copy())) if fn else None
    if type(got) is not dict:
        return _none(w)
    if sorted(str(k) for k in got) != JOBS or set(got) != set(JOBS):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["keys"], _LOSS_UI), alt=w["title"])
    if not all(_number(got[j]) for j in JOBS):
        return _none(w)
    got = {j: _py(got[j]) for j in JOBS}
    pred, loss, ink, ink2, ink3 = _COLORS
    want = exposure(TASKS)
    order = sorted(JOBS, key=lambda j: -want[j])
    good = {j: check.same_value(got[j], want[j]) for j in JOBS}
    off = not all(good.values())
    parts = [_line(_XB, 35, _XB, 32 + 18 * len(order), ink3, 0.8)]
    for value in (0, 0.5, 1):
        parts.append(_t(_XB + value * _XW, 30, _written(value).replace(".", ",") if lang == "nl" else _written(value),
                        8, 500, ink3, "middle"))
    alt_rows = []
    for r, job in enumerate(order):
        y = 44 + 18 * r
        parts.append(_t(8, y + 3, job, 8.5, 600, ink2, font=_MONO))
        for k, score in enumerate(_scores(job)):
            x = 84 + 16 * k
            parts.append(_rect(x, y - 5, 10, 10, "none", ink3, rx=1.5))
            if score > 0:
                parts.append(_rect(x, y - 5 + 10 * (1 - score), 10, 10 * score, "var(--ea-ink-3)", "none", rx=1.5))
        length = min(max(got[job], 0), 1.15) * _XW
        parts += [_rect(_XB, y - 5, length, 10, "var(--ea-pred-wash)" if good[job] else "var(--ea-loss-wash)",
                        pred if good[job] else loss, rx=2),
                  _line(_XB + want[job] * _XW, y - 8, _XB + want[job] * _XW, y + 8, ink3, 1.6)]
        parts += _number_cell(296, y - 5.5, _cut(_written(got[job])), good[job], 28)
        alt_rows.append(f"{job} {got[job]:g}")
    height = _foot(w, parts, 44 + 18 * len(order) + 4, sum(good.values()), off, [])
    if off:
        mine = [got[j] for j in JOBS]
        key = _which(mine, {"sum": [sum(_scores(j)) for j in JOBS], "max": [max(_scores(j)) for j in JOBS],
                            "tasks": [len(_scores(j)) for j in JOBS]})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, exposure):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("exposure", lang, parts, height, off, alt_rows, note)


_RL, _RR = 132.0, 196.0   # rank_of: the left edge of the cells of the left list, and of the right list


def _places(index: dict, beats) -> dict:
    """rank_of for every job of the index, with beats(other, job, index) in the place of the condition."""
    return {job: 1 + sum(1 for other in index if beats(other, job, index)) for job in index}


def rank_of_picture(seen) -> str:
    """Two lists of the six made-up jobs, by the made-up automation risk on the left and by the exposure on the right,
    each job at the course's place, with the learner's place in its cell and a line between its two places."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["rank_of"]
    fn = _fn(seen)
    indices = {"risk": RISK, "exposure": EXPOSURE}
    got = _call(lambda: {k: {j: fn(dict(ix), j) for j in JOBS} for k, ix in indices.items()}) if fn else None
    if type(got) is not dict or not all(type(_py(v)) is int for r in got.values() for v in r.values()):
        return _none(w)
    got = {k: {j: _py(v) for j, v in r.items()} for k, r in got.items()}
    pred, loss, ink, ink2, ink3 = _COLORS
    want = {k: {j: rank_of(ix, j) for j in JOBS} for k, ix in indices.items()}
    good = {k: {j: got[k][j] == want[k][j] for j in JOBS} for k in indices}
    off = not all(all(r.values()) for r in good.values())

    def y_of(place: int) -> float:
        return 48 + 18 * (place - 1)
    parts = [_t(_RL + 10, 32, w["risk"], 8.5, 700, ink2, "end"), _t(_RR + 10, 32, w["exposure"], 8.5, 700, ink2)]
    alt_rows = []
    for job in JOBS:
        y1, y2 = y_of(want["risk"][job]), y_of(want["exposure"][job])
        parts += [_line(_RL + 20, y1, _RR, y2, ink3, 1.0),
                  _t(_RL - 6, y1 + 3, job, 8.5, 600, ink2, "end", font=_MONO),
                  _t(_RR + 26, y2 + 3, job, 8.5, 600, ink2, font=_MONO)]
        parts += _number_cell(_RL, y1 - 5.5, _cut(str(got["risk"][job])), good["risk"][job], 20)
        parts += _number_cell(_RR, y2 - 5.5, _cut(str(got["exposure"][job])), good["exposure"][job], 20)
        alt_rows.append(f"{job} {got['risk'][job]} {got['exposure'][job]}")
    right_ = sum(sum(r.values()) for r in good.values())
    height = _foot(w, parts, y_of(len(JOBS)) + 14, right_, off, [])
    if off:
        def each(beats) -> list:
            return [_places(ix, beats)[j] for ix in indices.values() for j in JOBS]
        mine = [got[k][j] for k in indices for j in JOBS]
        key = _which(mine, {"below": each(lambda o, j, ix: ix[o] < ix[j]), "self": each(lambda o, j, ix: ix[o] >= ix[j]),
                            "names": each(lambda o, j, ix: o > j), "fixed": each(lambda o, j, ix: ix[o] > 0.5)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, rank_of):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("rank_of", lang, parts, height, off, alt_rows, note)


_GZ, _GPX = 66.0, 4.0   # gap: the height of the zero line, and the pixels for one percentage point


def _gp_y(value: float) -> float:
    return _GZ - min(max(value, -17), 5) * _GPX


def _gaps(subtract) -> list:
    """gap for each age group of STARTERS, with subtract(high, low) in the place of the difference."""
    out = []
    for age in AGES:
        means = STARTERS[STARTERS["age"] == age].groupby("exposure")["change"].mean()
        out.append(round(float(subtract(means["high"], means["low"])), 1))
    return out


def gap_picture(seen) -> str:
    """A bar for each age group, as long as the learner's gap, from a zero line, with a gray line at the course's
    answer and the learner's number below."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["gap"]
    fn = _fn(seen)
    got = _call(lambda: [fn(STARTERS.copy(), age) for age in AGES]) if fn else None
    if type(got) is not list or len(got) != len(AGES) or not all(_number(g) for g in got):
        return _none(w)
    got = [_py(g) for g in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [gap(STARTERS, age) for age in AGES]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(8, 32, w["head"], 8, 700, ink2)]
    for value in (0, -5, -10, -15):
        parts += [_t(30, _gp_y(value) + 3, str(value).replace("-", "−"), 8, 500, ink3, "end"),
                  _line(36, _gp_y(value), 312, _gp_y(value), ink3, 0.8 if value == 0 else 0.6,
                        "" if value == 0 else "2 2")]
    bottom = _gp_y(-17)
    alt_rows = []
    for k, age in enumerate(AGES):
        cx = 74 + 69 * k
        end = _gp_y(got[k])
        parts += [_rect(cx - 17, min(end, _GZ), 34, abs(_GZ - end), "var(--ea-pred-wash)" if good[k]
                        else "var(--ea-loss-wash)", pred if good[k] else loss, rx=2),
                  _line(cx - 22, _gp_y(want[k]), cx + 22, _gp_y(want[k]), ink3, 1.6),
                  _t(cx, bottom + 12, age, 8, 600, ink2, "middle")]
        parts += _number_cell(cx - 17, bottom + 17, _cut(_written(got[k])), good[k], 34)
        alt_rows.append(f"{age} {got[k]:g}")
    height = _foot(w, parts, bottom + 38, sum(good), off, [])
    if off:
        key = _which(got, {"opposite": _gaps(lambda h, lo: lo - h), "high": _gaps(lambda h, lo: h),
                           "low": _gaps(lambda h, lo: lo), "ratio": _gaps(lambda h, lo: h / lo),
                           "fixed": _gaps(lambda h, lo: h - 5), "order": _gaps(lambda h, lo: min(h, lo) - max(h, lo))})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, gap):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("gap", lang, parts, height, off, alt_rows, note)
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


_TASKS = Named(TASKS, "C.TASKS")
_STARTERS = Named(STARTERS, "C.STARTERS")
_EXPOSURE = Named(EXPOSURE, "C.EXPOSURE")
_RISK = Named(RISK, "C.RISK")


def _ex(fill: str) -> str:
    return f"def exposure(tasks):\n    per_job = {fill}\n    return dict(per_job.round(2))\n"


_EX_START = _ex("...")
_EX = _ex('tasks.groupby("job")["score"].mean()')
_EX_FIVE = _ex('tasks.groupby("job")["score"].sum() / 5')
_EX_SUM = _ex('tasks.groupby("job")["score"].sum()')
_EX_MAX = _ex('tasks.groupby("job")["score"].max()')
_EX_COUNT = _ex('tasks.groupby("job")["score"].count()')
_EX_TASK = _ex('tasks.groupby("task")["score"].mean()')
_EX_ALL = _ex('tasks["score"].mean()')
_EX_SWAPPED = _ex('tasks.groupby("score")["job"].mean()')
_EX_NAME = _ex('tasks.groupby(job)["score"].mean()')
_EX_BRACKETS = _ex('tasks.groupby["job"]["score"].mean()')


def _rk(fill: str) -> str:
    return ("def rank_of(index, job):\n    place = 1\n    for other in index:\n"
            f"        if {fill}:\n            place = place + 1\n    return place\n")


_RK_START = _rk("...")
_RK = _rk("index[other] > index[job]")
_RK_TIES = _rk("other != job and index[other] >= index[job]")
_RK_BELOW = _rk("index[other] < index[job]")
_RK_SELF = _rk("index[other] >= index[job]")
_RK_NAMES = _rk("other > job")
_RK_FIXED = _rk("index[other] > 0.5")
_RK_VALUE = _rk("index[other] > job")
_RK_QUOTED = _rk('index["other"] > index[job]')


def _gp(fill: str) -> str:
    return ('def gap(table, age):\n    rows = table[table["age"] == age]\n'
            '    means = rows.groupby("exposure")["change"].mean()\n'
            f"    return round({fill}, 1)\n")


_GP_START = _gp("...")
_GP = _gp('means["high"] - means["low"]')
_GP_ORDER = _gp("means.min() - means.max()")
_GP_OPPOSITE = _gp('means["low"] - means["high"]')
_GP_HIGH = _gp('means["high"]')
_GP_LOW = _gp('means["low"]')
_GP_RATIO = _gp('means["high"] / means["low"]')
_GP_FIXED = _gp('means["high"] - 5')
_GP_NAME = _gp("means[high] - means[low]")
_GP_POSITION = _gp("means[0] - means[1]")

# The cases the check shows first: exposure on the six jobs with five tasks each, rank_of on two jobs without ties,
# and gap on the two youngest age groups, where exposed jobs did worse. The hidden cases hold tables with fewer
# tasks per job, ties and a single job, and the older age groups, where exposed jobs did as well or better.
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


_TEXT_MISTAKE = {
    "en": "`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of text, and Python "
          "takes any text that is not empty as true. What happens without the quotes?",
    "nl": "`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk tekst, en "
          "Python ziet elke tekst met inhoud als waar. Wat gebeurt er zonder de aanhalingstekens?",
}


EXERCISES = {
    "exposure": FunctionBox(
        name="exposure",
        function="exposure",
        start=_EX_START,
        solution=_EX,
        visible=[(_TASKS,)],
        hidden=[(Named(SHORT_TASKS, "C.SHORT_TASKS"),), (Named(TASKS.head(10), "C.TASKS.head(10)"),),
                (Named(TASKS.tail(7), "C.TASKS.tail(7)"),)],
        show=_shown,
        first=[_DOTS],
        picture=exposure_picture,
        mistakes=[
            Mistake("sum", wrong=_EX_SUM,
                    en="`{call}` gives {got}, and it should give {want}: `sum` adds up the scores of the tasks, like "
                       "3.5 for five tasks, and an exposure lies between 0 and 1. Which number per group gives the "
                       "average score?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `sum` telt de scores van de taken op, zoals 3,5 "
                       "bij vijf taken, en een blootstelling ligt tussen 0 en 1. Welk getal per groep geeft de "
                       "gemiddelde score?"),
            Mistake("max", wrong=_EX_MAX,
                    en="`{call}` gives {got}, and it should give {want}: `max` gives the highest score of each job, so "
                       "one exposed task makes the whole job exposed. Which number per group gives the average score?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `max` geeft de hoogste score van elke baan, en "
                       "zo maakt één blootgestelde taak de hele baan blootgesteld. Welk getal per groep geeft de "
                       "gemiddelde score?"),
            Mistake("count", wrong=_EX_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: `count` counts the tasks of each job, and "
                       "not their scores. Which number per group gives the average score?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `count` telt de taken van elke baan, en niet "
                       "de scores. Welk getal per groep geeft de gemiddelde score?"),
            Mistake("task", wrong=_EX_TASK,
                    en="`{call}` gives {got}, and it should give {want}: your code groups by `task`, so each task "
                       "becomes a group of its own. Which column holds the job of a task?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code groepeert op `task`, en zo wordt elke "
                       "taak een eigen groep. Welke kolom bevat de baan van een taak?"),
            Mistake("all", error=_type_error("not iterable"),
                    en="With `{call}`, your function stops with a `TypeError`: the mean of the whole column `score` "
                       "is one number for the whole table, and `dict` needs a number for each job. Which method "
                       "splits the rows into groups first?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: het gemiddelde van de hele kolom `score` "
                       "is één getal voor de hele tabel, en `dict` vraagt een getal voor elke baan. Welke methode "
                       "verdeelt de rijen eerst in groepen?"),
            Mistake("swapped", error=_type_error("does not support operation 'mean'"),
                    en="With `{call}`, your function stops with a `TypeError`: you take the mean of `job`, a column of "
                       "names, and names have no mean. Which column goes in `groupby`, and which between the square "
                       "brackets?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je neemt het gemiddelde van `job`, een "
                       "kolom met namen, en namen hebben geen gemiddelde. Welke kolom hoort in `groupby`, en welke "
                       "tussen de vierkante haken?"),
            Mistake("name", error=_name_error(("job", "score")),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python does not know "
                       "`job` and `score` as names. How do you write the name of a column?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens kent Python de "
                       "namen `job` en `score` niet. Hoe schrijf je de naam van een kolom?"),
            Mistake("brackets", error=_type_error("not subscriptable"),
                    en="With `{call}`, your function stops with a `TypeError`: `groupby` is a method, and square "
                       "brackets right after it do not call it. Which brackets call a method?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `groupby` is een methode, en vierkante "
                       "haken direct erachter roepen deze methode niet aan. Met welke haakjes roep je een methode "
                       "aan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the mean score of the tasks of each job: group the rows by "
                            "`job`, then take the mean of `score`.",
                      "nl": "Vervang de `...` door de gemiddelde score van de taken van elke baan: groepeer de rijen "
                            "op `job`, en neem dan het gemiddelde van `score`."},
            "arguments": _args_text("tasks", {"en": "a table of tasks", "nl": "een tabel met taken"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your code group the rows by `job` "
                            "and take the mean of `score` in each group?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groepeert je code de rijen op `job`, en "
                            "neemt je code het gemiddelde van `score` in elke groep?"},
            "almost": {"en": "Right for the case the check shows first, where every job has five tasks. But "
                             "`{call}` gives {got}, and it should give {want}. What if a job has fewer tasks?",
                       "nl": "Goed voor het geval dat de check als eerste laat zien, met vijf taken voor elke baan. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Wat als een baan minder taken "
                             "heeft?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which job has the highest exposure, and which "
                              "of its tasks keep it from 1?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke baan heeft de hoogste blootstelling, "
                              "en welke taken houden deze baan onder 1?"},
        },
    ),
    "rank_of": FunctionBox(
        name="rank_of",
        function="rank_of",
        start=_RK_START,
        solution=_RK,
        visible=[(_EXPOSURE, "programmer"), (_RISK, "programmer")],
        hidden=[(_EXPOSURE, "writer"), (_EXPOSURE, "nurse"), (_RISK, "cashier"), (_RISK, "writer"),
                (_named({"a": 0.5, "b": 0.5, "c": 0.2}), "b"), (_named({"a": 0.5, "b": 0.5, "c": 0.2}), "c"),
                (_named({"x": 0.3}), "x")],
        show=_shown,
        first=[_DOTS],
        picture=rank_of_picture,
        mistakes=[
            Mistake("below", wrong=_RK_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your condition counts the jobs below `job`, "
                       "so you count from the bottom of the list. Should a job above it push it down, or a job below "
                       "it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde telt de banen onder `job`, en zo "
                       "tel je vanaf de onderkant van de lijst. Moet een baan erboven deze baan lager zetten, of een "
                       "baan eronder?"),
            Mistake("self", wrong=_RK_SELF,
                    en="`{call}` gives {got}, and it should give {want}: with `>=`, your condition holds for `job` "
                       "itself too, so every place comes out one too high. Does a job push itself down?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>=` klopt je voorwaarde ook voor `job` "
                       "zelf, en zo komt elke plaats één te hoog uit. Zet een baan zichzelf lager?"),
            Mistake("names", wrong=_RK_NAMES,
                    en="`{call}` gives {got}, and it should give {want}: your condition compares the names of the "
                       "jobs, from A to Z, and not their values. Where does the value of a job stand?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde vergelijkt de namen van de banen, "
                       "van A tot Z, en niet de waarden. Waar staat de waarde van een baan?"),
            Mistake("fixed", wrong=_RK_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your condition compares each value with 0.5, "
                       "whatever the job. Which value should the other jobs beat?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde vergelijkt elke waarde met 0,5, "
                       "welke baan de check ook vraagt. Welke waarde moeten de andere banen overtreffen?"),
            Mistake("value", error=_type_error("'>'", "'float'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `job` is the name of a job, a piece of "
                       "text, and Python cannot compare a number with text. Where is the value of `job`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `job` is de naam van een baan, een stuk "
                       "tekst, en Python kan een getal niet vergelijken met tekst. Waar staat de waarde van `job`?"),
            Mistake("quoted", error=_key_error(("other",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"other\"` with quotes is the word "
                       "*other*, and the keys of the index are the names of jobs. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"other\"` met aanhalingstekens is het "
                       "woord *other*, en de keys van de index zijn namen van banen. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the value of `other` in the index is higher than "
                            "the value of `job`.",
                      "nl": "Vervang de `...` door een voorwaarde: de waarde van `other` in de index is hoger dan de "
                            "waarde van `job`."},
            "arguments": _args_text("index, job", {"en": "an index and the name of a job",
                                                   "nl": "een index en de naam van een baan"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when the value "
                            "of `other` is higher than the value of `job`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als de waarde van "
                            "`other` hoger is dan de waarde van `job`?"},
            "almost": {"en": "Right for the cases the check shows first, where no two jobs have the same value. But "
                             "`{call}` gives {got}, and it should give {want}. Should a job with the same value as "
                             "`job` push it down a place?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder twee banen met dezelfde "
                             "waarde. Alleen geeft `{call}` {got}, en het moet {want} zijn. Moet een baan met dezelfde "
                             "waarde als `job` deze baan een plaats lager zetten?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which jobs swap places between the two "
                              "indices?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke banen ruilen van plaats tussen de "
                              "twee indexen?"},
        },
    ),
    "gap": FunctionBox(
        name="gap",
        function="gap",
        start=_GP_START,
        solution=_GP,
        visible=[(_STARTERS, "22-25"), (_STARTERS, "26-30")],
        hidden=[(_STARTERS, "31-34"), (_STARTERS, "35-40"), (Named(STARTERS.head(4), "C.STARTERS.head(4)"), "22-25")],
        show=_shown,
        first=[_DOTS],
        picture=gap_picture,
        mistakes=[
            Mistake("opposite", wrong=_GP_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: your gap is the mean of `\"low\"` minus the "
                       "mean of `\"high\"`, so its sign is turned around. Which group comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kloof is het gemiddelde van `\"low\"` min "
                       "het gemiddelde van `\"high\"`, en zo staat het teken omgekeerd. Welke groep komt eerst?"),
            Mistake("high", wrong=_GP_HIGH,
                    en="`{call}` gives {got}, and it should give {want}: your code gives the mean change in jobs with "
                       "high exposure, without the jobs with low exposure to compare with. What do you subtract?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code geeft de gemiddelde verandering in "
                       "banen met een hoge blootstelling, zonder de banen met een lage blootstelling als vergelijking. "
                       "Wat trek je ervan af?"),
            Mistake("low", wrong=_GP_LOW,
                    en="`{call}` gives {got}, and it should give {want}: your code gives the mean change in jobs with "
                       "low exposure alone. Where is the mean of the jobs with high exposure?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code geeft alleen de gemiddelde verandering "
                       "in banen met een lage blootstelling. Waar staat het gemiddelde van de banen met een hoge "
                       "blootstelling?"),
            Mistake("ratio", wrong=_GP_RATIO,
                    en="`{call}` gives {got}, and it should give {want}: `/` gives how many times as large one mean is "
                       "as the other, and a mean can be below zero. Which sign gives the difference?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `/` geeft hoeveel keer zo groot het ene "
                       "gemiddelde is als het andere, en een gemiddelde kan onder nul liggen. Welk teken geeft het "
                       "verschil?"),
            Mistake("fixed", wrong=_GP_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your code always subtracts 5, the mean of the "
                       "low group in the first case, whatever the age group. Where is the mean of the low group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code trekt altijd 5 af, het gemiddelde van "
                       "de lage groep in het eerste geval, welke leeftijdsgroep de check ook vraagt. Waar staat het "
                       "gemiddelde van de lage groep?"),
            Mistake("name", error=_name_error(("high", "low")),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python does not know "
                       "`high` and `low` as names. How do you write a row label that is a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens kent Python de "
                       "namen `high` en `low` niet. Hoe schrijf je een rijlabel van tekst?"),
            Mistake("position", error=_key_error((0, 1)),
                    en="With `{call}`, your function stops with a `KeyError`: the row labels of `means` are "
                       "`\"high\"` and `\"low\"`, and not 0 and 1. Which label do you look up?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: de rijlabels van `means` zijn `\"high\"` en "
                       "`\"low\"`, en geen 0 en 1. Welk label zoek je op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the mean change in jobs with high exposure minus the mean change "
                            "in jobs with low exposure.",
                      "nl": "Vervang de `...` door de gemiddelde verandering in banen met een hoge blootstelling min "
                            "de gemiddelde verandering in banen met een lage blootstelling."},
            "arguments": _args_text("table, age", {"en": "a table and an age group",
                                                   "nl": "een tabel en een leeftijdsgroep"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your code take the mean of the "
                            "group `\"high\"` minus the mean of the group `\"low\"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt je code het gemiddelde van de groep "
                            "`\"high\"` min het gemiddelde van de groep `\"low\"`?"},
            "almost": {"en": "Right for the two youngest age groups, where jobs with high exposure did worse. But "
                             "`{call}` gives {got}, and it should give {want}. What should the gap be when jobs with "
                             "high exposure grew more?",
                       "nl": "Goed voor de twee jongste leeftijdsgroepen, waar banen met een hoge blootstelling "
                             "slechter liepen. Alleen geeft `{call}` {got}, en het moet {want} zijn. Wat hoort de "
                             "kloof te zijn als banen met een hoge blootstelling meer groeiden?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which age groups is the gap below zero, "
                              "and where does it turn around?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke leeftijdsgroepen ligt de kloof "
                              "onder nul, en waar draait de kloof om?"},
        },
    ),
}

REQUIRED = ["exposure", "rank_of", "gap", "recall"]

CASES = [
    ("exposure", _EX_START, "empty", None),
    ("exposure", "", "empty", None),
    ("exposure", _EX, "correct", None),
    ("exposure", _ex('tasks.groupby("job")["score"].agg("mean")'), "correct", None),
    ("exposure", _ex("tasks.groupby(\"job\").score.mean()"), "correct", None),
    ("exposure", _EX_FIVE, "almost", None),
    ("exposure", _EX_SUM, "wrong", "sum"),
    ("exposure", _EX_MAX, "wrong", "max"),
    ("exposure", _EX_COUNT, "wrong", "count"),
    ("exposure", _EX_TASK, "wrong", "task"),
    ("exposure", _ex('tasks.groupby("job")["score"].median()'), "wrong", None),
    ("exposure", _EX_ALL, "error", "all"),
    ("exposure", _EX_SWAPPED, "error", "swapped"),
    ("exposure", _EX_NAME, "error", "name"),
    ("exposure", _EX_BRACKETS, "error", "brackets"),
    ("exposure", _ex('tasks.groupby("job")["score"].mean())'), "error", None),
    ("exposure", _EX.replace("def exposure(tasks):", "def exposure():"), "error", "arguments"),
    ("exposure", _EX.replace("    return dict(per_job.round(2))\n", "    answer = dict(per_job.round(2))\n"), "wrong",
     "no-return"),
    ("exposure", _EX.replace("    return dict(per_job.round(2))\n", "    print(dict(per_job.round(2)))\n"), "wrong",
     "prints"),
    ("exposure", _EX + "    more = ...\n", "wrong", "dots-left"),
    ("exposure", "x = 1\n", "wrong", "no-function"),
    ("rank_of", _RK_START, "empty", None),
    ("rank_of", "", "empty", None),
    ("rank_of", _RK, "correct", None),
    ("rank_of", _rk("index[job] < index[other]"), "correct", None),
    ("rank_of", _rk("not index[other] <= index[job]"), "correct", None),
    ("rank_of", _RK_TIES, "almost", None),
    ("rank_of", _RK_BELOW, "wrong", "below"),
    ("rank_of", _RK_SELF, "wrong", "self"),
    ("rank_of", _RK_NAMES, "wrong", "names"),
    ("rank_of", _RK_FIXED, "wrong", "fixed"),
    ("rank_of", _rk("index[other] <= index[job]"), "wrong", None),
    ("rank_of", _RK_VALUE, "error", "value"),
    ("rank_of", _RK_QUOTED, "error", "quoted"),
    ("rank_of", _rk("index[others] > index[job]"), "error", None),
    ("rank_of", _rk("index[other] > index[job])"), "error", None),
    ("rank_of", _RK.replace("def rank_of(index, job):", "def rank_of(index):"), "error", "arguments"),
    ("rank_of", _RK.replace("    return place\n", "    answer = place\n"), "wrong", "no-return"),
    ("rank_of", _RK.replace("    return place\n", "    print(place)\n"), "wrong", "prints"),
    ("rank_of", _RK + "    more = ...\n", "wrong", "dots-left"),
    ("rank_of", "x = 1\n", "wrong", "no-function"),
    ("gap", _GP_START, "empty", None),
    ("gap", "", "empty", None),
    ("gap", _GP, "correct", None),
    ("gap", _gp('-(means["low"] - means["high"])'), "correct", None),
    ("gap", _gp('means.loc["high"] - means.loc["low"]'), "correct", None),
    ("gap", _GP_ORDER, "almost", None),
    ("gap", _GP_OPPOSITE, "wrong", "opposite"),
    ("gap", _GP_HIGH, "wrong", "high"),
    ("gap", _GP_LOW, "wrong", "low"),
    ("gap", _GP_RATIO, "wrong", "ratio"),
    ("gap", _GP_FIXED, "wrong", "fixed"),
    ("gap", _gp('means["high"] + means["low"]'), "wrong", None),
    ("gap", _GP_NAME, "error", "name"),
    ("gap", _GP_POSITION, "error", "position"),
    ("gap", _gp('means["hight"] - means["low"]'), "error", None),
    ("gap", _gp('means["high"] - means["low"])'), "error", None),
    ("gap", _GP.replace("def gap(table, age):", "def gap(table):"), "error", "arguments"),
    ("gap", _GP.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("gap", _GP.replace("    return round(", "    print(round(").replace(", 1)\n", ", 1))\n"), "wrong", "prints"),
    ("gap", _GP + "    more = ...\n", "wrong", "dots-left"),
    ("gap", "x = 1\n", "wrong", "no-function"),
]
