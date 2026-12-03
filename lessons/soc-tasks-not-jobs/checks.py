# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-tasks-not-jobs: hours_of gives the weekly hours of the tasks of a made-up job that carry
one label, automate, augment or human; hours_after gives the weekly hours a job still needs once AI takes over the
automate tasks and makes the augment tasks a number of times faster; polarized says whether a made-up change in the
employment shares of low-, middle- and high-paying jobs has the pattern of job polarization.

Sources, read on 3 December 2026.
- David H. Autor, Frank Levy and Richard J. Murnane, The Skill Content of Recent Technological Change: An Empirical
  Exploration, NBER Working Paper 8337, June 2001, https://www.nber.org/papers/w8337; published in the Quarterly Journal
  of Economics 118(4), November 2003, 1279-1333: "computer capital (1) substitutes for a limited and well-defined set of
  human activities", "those involving routine (repetitive) cognitive and manual tasks", and "complements activities
  involving non-routine problem solving and interactive tasks"; data from 1960 to 1998.
- David Autor, Why Are There Still So Many Jobs? The History and Future of Workplace Automation, Journal of Economic
  Perspectives 29(3), 2015, 3-30, https://doi.org/10.1257/jep.29.3.3 (abstract at
  https://econpapers.repec.org/RePEc:aea:jecper:v:29:y:2015:i:3:p:3-30): "Automation does indeed substitute for
  labor—as it is typically intended to do."; "automation also complements labor, raises output in ways that leads to
  higher demand for labor"; computers do routine, codifiable tasks while "amplifying the comparative advantage of
  workers in supplying problem-solving skills, adaptability, and creativity"; the polarization of the labor market may
  not continue far into the future.
- Daron Acemoglu and Pascual Restrepo, Automation and New Tasks: How Technology Displaces and Reinstates Labor, Journal
  of Economic Perspectives 33(2), Spring 2019, 3-30, https://www.aeaweb.org/doi/10.1257/jep.33.2.3 (NBER Working Paper
  25684, March 2019, the same abstract): automation "shifts the task content of production against labor because of a
  displacement effect"; new tasks change it "in favor of labor because of a reinstatement effect"; "The effects of
  automation are counterbalanced by the creation of new tasks in which labor has a comparative advantage."; for the
  last three decades they find "an acceleration in the displacement effect, especially in manufacturing".
- David Autor, Caroline Chin, Anna M. Salomons and Bryan Seegmiller, New Frontiers: The Origins and Content of New
  Work, 1940-2018, NBER Working Paper 30389, August 2022, https://www.nber.org/papers/w30389; Quarterly Journal of
  Economics 139(3), 2024, 1399-1465: "the majority of current employment is in new job specialties introduced after
  1940"; of augmentation and automation innovations, "the former boosts occupational labor demand while the latter
  depresses it". MIT News, Peter Dizikes, 1 April 2024,
  https://news.mit.edu/2024/does-technology-help-or-hurt-employment-0401: "about 60 percent of jobs in the U.S.
  represent new types of work, which have been created since 1940"; David Autor: "You can think of automation as a
  machine that takes a job's inputs and does it for the worker", and "We think of augmentation as a technology that
  increases the variety of things that people can do".
- Maarten Goos, Alan Manning and Anna Salomons, Explaining Job Polarization: Routine-Biased Technological Change and
  Offshoring, American Economic Review 104(8), 2014, 2509-26, https://doi.org/10.1257/aer.104.8.2509 (abstract at
  https://econpapers.repec.org/RePEc:aea:aecrev:v:104:y:2014:i:8:p:2509-26): "This paper documents the pervasiveness of
  job polarization in 16 Western European countries over the period 1993-2010." Their CEP Discussion Paper 1026,
  November 2010, https://cep.lse.ac.uk/pubs/download/dp1026.pdf, with data for 1993-2006: "the share of high-paying
  occupations increases relative to the middling occupations in all countries but Portugal", and the share of
  low-paying occupations does so "in all countries".
- International Labour Organization, Generative AI likely to augment rather than destroy jobs, news of 21 August
  2023, https://www.ilo.org/resource/news/generative-ai-likely-augment-rather-destroy-jobs: generative AI is "more
  likely to augment than destroy jobs", by "automating some tasks rather than taking over a role entirely"; "Clerical
  work was found to be the category with the greatest technological exposure"; for automation, "5.5 per cent of total
  employment in high-income countries is potentially exposed", against "some 0.4 per cent of employment" in
  low-income countries. Paweł Gmyrek, Janine Berg and David Bescond, Generative AI and Jobs: A global analysis of
  potential effects on job quantity and quality, ILO Working Paper 96, 21 August 2023,
  https://www.ilo.org/publications/generative-ai-and-jobs-global-analysis-potential-effects-job-quantity-and: "its
  main effect is likely to augment rather than automate jobs".

The five jobs, their tasks and weekly hours, the labels automate, augment and human, and the six countries with their
changes in employment shares are made up by the course: they show the ideas of the sources, not their measurements.
The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake
LESSON = "soc-tasks-not-jobs"
LANGS = ("en", "nl")

# ======== the data and the course's functions ===========================================================================

KINDS = ["automate", "augment", "human"]
JOBS = {
    "translator": [
        {"task": "translate first drafts", "hours": 16, "ai": "augment"},
        {"task": "check terms and style", "hours": 8, "ai": "augment"},
        {"task": "send invoices", "hours": 2, "ai": "automate"},
        {"task": "format files", "hours": 4, "ai": "automate"},
        {"task": "talk with clients", "hours": 6, "ai": "human"},
        {"task": "find new clients", "hours": 4, "ai": "human"},
    ],
    "bookkeeper": [
        {"task": "enter receipts", "hours": 10, "ai": "automate"},
        {"task": "match bank lines", "hours": 8, "ai": "automate"},
        {"task": "prepare tax returns", "hours": 8, "ai": "augment"},
        {"task": "answer client questions", "hours": 6, "ai": "augment"},
        {"task": "advise on choices", "hours": 4, "ai": "human"},
    ],
    "nurse": [
        {"task": "care for patients", "hours": 20, "ai": "human"},
        {"task": "write care notes", "hours": 6, "ai": "augment"},
        {"task": "check medicines", "hours": 4, "ai": "augment"},
        {"task": "plan shifts", "hours": 2, "ai": "automate"},
        {"task": "talk with families", "hours": 4, "ai": "human"},
    ],
    "teacher": [
        {"task": "teach classes", "hours": 20, "ai": "human"},
        {"task": "prepare lessons", "hours": 8, "ai": "augment"},
        {"task": "grade tests", "hours": 6, "ai": "augment"},
        {"task": "keep attendance", "hours": 2, "ai": "automate"},
        {"task": "meet parents", "hours": 4, "ai": "human"},
    ],
    "support agent": [
        {"task": "answer simple questions", "hours": 14, "ai": "automate"},
        {"task": "solve hard cases", "hours": 10, "ai": "augment"},
        {"task": "log calls", "hours": 4, "ai": "automate"},
        {"task": "calm upset callers", "hours": 4, "ai": "human"},
    ],
}
SPEEDUP = 2   # in the picture of hours_after: AI makes each augment task twice as fast
GROUPS = ["low", "middle", "high"]
# changes in the share of employment of low-, middle- and high-paying jobs, in percentage points, made up by the course
CHANGES = {
    "A": {"low": 3.0, "middle": -7.5, "high": 4.5},
    "B": {"low": 2.5, "middle": -1.0, "high": -1.5},
    "C": {"low": 1.5, "middle": -4.0, "high": 2.5},
    "D": {"low": -1.0, "middle": -2.0, "high": 3.0},
    "E": {"low": 2.0, "middle": -2.0, "high": 0.0},
    "F": {"low": 0.5, "middle": 1.0, "high": -1.5},
}


def hours_of(tasks, kind):
    total = 0
    for task in tasks:
        if task["ai"] == kind:
            total = total + task["hours"]
    return total


def hours_after(tasks, speedup):
    total = 0
    for task in tasks:
        if task["ai"] == "human":
            total = total + task["hours"]
        if task["ai"] == "augment":
            total = total + task["hours"] / speedup
    return total


def polarized(change):
    if change["middle"] >= 0:
        return False
    for group in ["low", "high"]:
        if change[group] <= 0:
            return False
    return True


def week(tasks) -> int:
    """All the weekly hours of a job."""
    return sum(task["hours"] for task in tasks)


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "jobs": len(JOBS),
        "tasks": sum(len(t) for t in JOBS.values()),
        "weeks": {j: week(t) for j, t in JOBS.items()},
        "by_kind": {j: {k: hours_of(t, k) for k in KINDS} for j, t in JOBS.items()},
        "all_hours": sum(week(t) for t in JOBS.values()),
        "all_by_kind": {k: sum(hours_of(t, k) for t in JOBS.values()) for k in KINDS},
        "after": {j: hours_after(t, SPEEDUP) for j, t in JOBS.items()},
        "all_after": sum(hours_after(t, SPEEDUP) for t in JOBS.values()),
        "freed": {j: round(100 * (week(t) - hours_after(t, SPEEDUP)) / week(t)) for j, t in JOBS.items()},
        "polarized": {c: polarized(v) for c, v in CHANGES.items()},
        "sums": {c: sum(v.values()) for c, v in CHANGES.items()},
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
        "title": "A job is a bundle of tasks",
        "caption": "The week of the made-up translator, task by task",
        "heads": ["task", "hours per week", "AI"],
        "tasks": {t["task"]: t["task"] for t in JOBS["translator"]},
        "hours": "{h} h",
        "labels": {"automate": "AI takes over", "augment": "AI helps", "human": "people"},
        "note": "Filled: the hours still worked, with AI twice as fast where it helps",
        "total": "A week of {a} hours; with AI: {b} hours",
        "sources": ["Task view: Autor, Levy and Murnane (2003)",
                    "Automation and new tasks: Acemoglu and Restrepo (2019)"],
        "alt": "The week of the made-up translator as a bar for each task, with its hours and what AI does with it: "
               "{rows}. With AI twice as fast where it helps, {b} of the {a} hours are still worked. Task view after "
               "Autor, Levy and Murnane.",
    },
    "nl": {
        "title": "Een beroep is een bundel taken",
        "caption": "De week van de verzonnen vertaler, taak voor taak",
        "heads": ["taak", "uren per week", "AI"],
        "tasks": {"translate first drafts": "eerste versies vertalen", "check terms and style": "termen en stijl nakijken",
                  "send invoices": "facturen sturen", "format files": "bestanden opmaken",
                  "talk with clients": "met klanten praten", "find new clients": "nieuwe klanten zoeken"},
        "hours": "{h} uur",
        "labels": {"automate": "AI neemt over", "augment": "AI helpt", "human": "mensenwerk"},
        "note": "Gevuld: de resterende uren werk, met AI twee keer zo snel bij hulp",
        "total": "Een week van {a} uur; met AI: {b} uur",
        "sources": ["Taakbenadering: Autor, Levy en Murnane (2003)",
                    "Automatisering en nieuwe taken: Acemoglu en Restrepo (2019)"],
        "alt": "De week van de verzonnen vertaler als een balk voor elke taak, met de uren en wat AI met de taak doet: "
               "{rows}. Met AI twee keer zo snel bij hulp blijven {b} van de {a} uur werk over. Taakbenadering naar "
               "Autor, Levy en Murnane.",
    },
}
_IX0, _IPX = 124.0, 5.5   # the idea picture: where the bars start, and the pixels for an hour


def idea_picture(lang: str) -> str:
    """The week of the made-up translator: a bar for each task, filled for the hours still worked with AI twice as
    fast where it helps, in ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    tasks = JOBS["translator"]
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(8, 27, w["caption"], 8.5, 500, ink2),
             _t(8, 44, w["heads"][0], 8, 700, ink2), _t(_IX0, 44, w["heads"][1], 8, 700, ink2),
             _t(248, 44, w["heads"][2], 8, 700, ink2)]
    y0, row = 52.0, 20.0
    rows = []
    for r, task in enumerate(tasks):
        y = y0 + r * row
        h = task["hours"]
        left = {"automate": 0, "augment": h / SPEEDUP, "human": h}[task["ai"]]
        parts += [_t(8, y + 9, w["tasks"][task["task"]], 8.5, 500, ink),
                  _rect(_IX0, y + 2, h * _IPX, 9, "var(--ea-inset)", ink3, rx=2)]
        if left:
            parts.append(_rect(_IX0, y + 2, left * _IPX, 9, ink3, ink3, rx=2))
        parts += [_t(_IX0 + h * _IPX + 4, y + 9.5, w["hours"].format(h=h), 8, 500, ink2),
                  _t(248, y + 9.5, w["labels"][task["ai"]], 8, 600, ink2)]
        rows.append(f'{w["tasks"][task["task"]]} {w["hours"].format(h=h)} {w["labels"][task["ai"]]}')
    y = y0 + len(tasks) * row
    a, b = week(tasks), hours_after(tasks, SPEEDUP)
    parts += [_t(8, y + 6, w["note"], 8, 500, ink3), _line(8, y + 13, 322, y + 13, ink3, 0.8),
              _t(8, y + 27, w["total"].format(a=a, b=f"{b:g}"), 9, 700, ink),
              _t(8, y + 42, w["sources"][0], 8, 500, ink3), _t(8, y + 52, w["sources"][1], 8, 500, ink3)]
    alt = w["alt"].format(rows="; ".join(rows), a=a, b=f"{b:g}")
    return _svg(y + 60, alt, parts)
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
        "yours": {"hours_of": "your hours_of", "hours_after": "your hours_after", "polarized": "your polarized"},
        "alt": {"hours_of": "The hours of each made-up job by label, as your hours_of gives them: {rows}.",
                "hours_after": "The hours each made-up job still needs with AI twice as fast where it helps, as your "
                               "hours_after gives them: {rows}.",
                "polarized": "For each made-up country, the change in the shares of low-, middle- and high-paying "
                             "jobs, and whether your polarized says polarized: {rows}."},
        "hours_of": {
            "title": "Your hours_of, job by job",
            "intro": "A row for each made-up job, with the hours your hours_of(tasks, kind) gives for each label, and "
                     "a bar of the week made of those hours. A dashed outline marks a number that differs from the "
                     "course.",
            "none": "No picture yet: once your function gives a number for each job and label, it appears here.",
            "right": "Right: of the 184 hours of the five jobs, AI could take over 46 and help with 72, and 66 stay "
                     "the work of people. No job is all one label.",
            "fixed": "Every label gets the hours of the automate tasks. Does your condition use `kind`?",
            "opposite": "Each number holds the hours of the other labels. Which tasks carry the label `kind`?",
            "never": "Every number is 0: your condition never holds. Which value of `task` holds the label?",
            "always": "Every number is the whole week: your condition always holds. Does it compare the label with "
                      "`kind`?",
            "off": "Some numbers differ from the course. Does your function add up the hours of the tasks with the "
                   "label `kind`, and only those?",
            "elsewhere": "Right for these jobs, but not in every case of the check. Does your function work for any "
                         "list of tasks and any label?",
            "heads": ["job", "hours per week, by label", "week"],
            "count": "right for {n} of 15 numbers",
        },
        "hours_after": {
            "title": "Your hours_after, job by job",
            "intro": "A row for each made-up job, with AI twice as fast where it helps: the outline is the week now, "
                     "the bar the hours your hours_after(tasks, 2) gives, and the gray line the course's answer.",
            "none": "No picture yet: once your function gives a number for each job, it appears here.",
            "right": "Right: with AI twice as fast where it helps, the five jobs need 102 of their 184 hours. The "
                     "bookkeeper and the support agent keep less than a third of the week; the nurse keeps more "
                     "than three quarters.",
            "slower": "Every job grows: times `speedup` makes the augment tasks take longer. What happens to the hours "
                      "of a task that goes twice as fast?",
            "same": "The augment tasks keep all their hours, as if the AI does not help. Where does `speedup` come in?",
            "gone": "The augment tasks are gone, as if the AI took them over. Does the person still do them, faster?",
            "minus": "Each augment task loses the same few hours, long or short. How long does 16 hours take at twice "
                     "the speed?",
            "upside": "The augment tasks shrink to almost nothing: the division is upside down. Which number goes on "
                      "top?",
            "off": "Some bars differ from the course. Does an augment task count for its hours divided by `speedup`?",
            "elsewhere": "Right for twice as fast, but not in every case of the check. Does your function use "
                         "`speedup`, for any speedup?",
            "heads": ["job", "hours per week: now and with AI", "hours"],
            "of": "{a} h now",
            "count": "right for {n} of 5 jobs",
        },
        "polarized": {
            "title": "Your polarized, country by country",
            "intro": "A row for each made-up country, with the change in the shares of low-, middle- and high-paying "
                     "jobs, in percentage points, and the answer of your polarized(change) on the right.",
            "none": "No picture yet: once your function gives True or False for each country, it appears here.",
            "right": "Right: only A and C have the pattern. In B the high-paying share fell, in D the low-paying "
                     "share, in E the high-paying share stayed level, and in F the middle grew.",
            "below": "Country E counts as polarized, but its high-paying share did not grow. Does a change of 0 "
                     "break the pattern?",
            "opposite": "Every country gets no: your condition stops at a group that grew, and in every country one "
                        "grew. Which groups break the pattern: those that grew, or those that did not?",
            "low": "Your function looks only at the low-paying jobs. Which name holds the group of each round?",
            "never": "Every country with a shrinking middle counts as polarized. Does your condition look at the "
                     "change of each group?",
            "off": "Some answers differ from the course. Does your function stop at a group whose share did not "
                   "grow?",
            "elsewhere": "Right for these countries, but not in every case of the check. Does your function work for "
                         "any change?",
            "heads": ["country", "change in share, in points", "polarized"],
            "groups": {"low": "low", "middle": "middle", "high": "high"},
            "yes": "yes",
            "no": "no",
            "count": "right for {n} of 6 countries",
        },
    },
    "nl": {
        "yours": {"hours_of": "jouw hours_of", "hours_after": "jouw hours_after", "polarized": "jouw polarized"},
        "alt": {"hours_of": "De uren van elk verzonnen beroep per label, volgens jouw hours_of: {rows}.",
                "hours_after": "De uren voor elk verzonnen beroep met AI twee keer zo snel bij hulp, volgens jouw "
                               "hours_after: {rows}.",
                "polarized": "Voor elk verzonnen land de verandering in het aandeel van slecht, middelmatig en goed "
                             "betaalde banen, en of jouw polarized gepolariseerd zegt: {rows}."},
        "hours_of": {
            "title": "Jouw hours_of, per beroep",
            "intro": "Een rij voor elk verzonnen beroep, met de uren van jouw hours_of(tasks, kind) voor elk label, en "
                     "een balk van de week uit deze uren. Een gestippelde rand markeert een getal met een andere "
                     "uitkomst dan bij de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elk beroep en label, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: van de 184 uur van de vijf beroepen zou AI er 46 kunnen overnemen en bij 72 kunnen helpen, "
                     "en 66 blijven mensenwerk. Bij geen enkel beroep hebben alle taken hetzelfde label.",
            "fixed": "Elk label krijgt de uren van de automate-taken. Gebruikt je voorwaarde `kind`?",
            "opposite": "Elk getal bevat de uren van de andere labels. Welke taken hebben het label `kind`?",
            "never": "Elk getal is 0: je voorwaarde klopt nooit. Welke waarde van `task` bevat het label?",
            "always": "Elk getal is de hele week: je voorwaarde klopt altijd. Vergelijkt je voorwaarde het label met "
                      "`kind`?",
            "off": "Sommige getallen wijken af van de course. Telt je functie de uren op van de taken met het label "
                   "`kind`, en alleen van deze taken?",
            "elsewhere": "Goed voor deze beroepen, alleen niet in elk geval van de check. Werkt je functie voor elke "
                         "lijst met taken en elk label?",
            "heads": ["beroep", "uren per week, per label", "week"],
            "count": "goed voor {n} van de 15 getallen",
        },
        "hours_after": {
            "title": "Jouw hours_after, per beroep",
            "intro": "Een rij voor elk verzonnen beroep, met AI twee keer zo snel bij hulp: de rand is de week nu, de "
                     "balk het aantal uren van jouw hours_after(tasks, 2), en de grijze lijn het antwoord van de "
                     "course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elk beroep, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: met AI twee keer zo snel bij hulp hebben de vijf beroepen 102 van de 184 uur nodig. De "
                     "boekhouder en de supportmedewerker houden minder dan een derde van de week over; de "
                     "verpleegkundige meer dan driekwart.",
            "slower": "Elk beroep groeit: keer `speedup` maakt de augment-taken langer. Wat gebeurt er met de uren van "
                      "een taak als de taak twee keer zo snel gaat?",
            "same": "De augment-taken houden alle uren, alsof de AI niet helpt. Waar komt `speedup` in?",
            "gone": "De augment-taken zijn weg, alsof de AI de taken overnam. Doet de persoon de taken nog, alleen sneller?",
            "minus": "Elke augment-taak raakt evenveel uren kwijt, lang of kort. Hoe lang duurt 16 uur werk op dubbele "
                     "snelheid?",
            "upside": "De augment-taken krimpen tot bijna niets: de deling staat omgekeerd. Welk getal hoort "
                      "bovenaan?",
            "off": "Sommige balken wijken af van de course. Telt een augment-taak mee met de eigen uren gedeeld door "
                   "`speedup`?",
            "elsewhere": "Goed voor twee keer zo snel, alleen niet in elk geval van de check. Gebruikt je functie "
                         "`speedup`, voor elke snelheid?",
            "heads": ["beroep", "uren per week: nu en met AI", "uren"],
            "of": "nu {a} uur",
            "count": "goed voor {n} van de 5 beroepen",
        },
        "polarized": {
            "title": "Jouw polarized, per land",
            "intro": "Een rij voor elk verzonnen land, met de verandering in het aandeel van slecht, middelmatig en "
                     "goed betaalde banen, in procentpunten, en het antwoord van jouw polarized(change) rechts.",
            "none": "Nog geen afbeelding: zodra je functie True of False geeft voor elk land, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: alleen A en C tonen het patroon. In B daalde het aandeel goed betaalde banen, in D het "
                     "aandeel slecht betaalde, in E bleef het aandeel goed betaalde gelijk, en in F groeide het "
                     "midden.",
            "below": "Land E telt als gepolariseerd, terwijl het aandeel goed betaalde banen niet groeide. Breekt een "
                     "verandering van 0 het patroon?",
            "opposite": "Elk land krijgt nee: je voorwaarde stopt bij een groeiende groep, en in elk land groeide er "
                        "een. Welke groepen breken het patroon: groepen met groei, of groepen zonder groei?",
            "low": "Je functie kijkt alleen naar de slecht betaalde banen. Welke naam bevat de groep van elke ronde?",
            "never": "Elk land met een krimpend midden telt als gepolariseerd. Kijkt je voorwaarde naar de "
                     "verandering van elke groep?",
            "off": "Sommige antwoorden wijken af van de course. Stopt je functie bij een groep zonder groei van het "
                   "aandeel?",
            "elsewhere": "Goed voor deze landen, alleen niet in elk geval van de check. Werkt je functie voor elke "
                         "verandering?",
            "heads": ["land", "verandering van het aandeel, in punten", "gepolariseerd"],
            "groups": {"low": "slecht", "middle": "midden", "high": "goed"},
            "yes": "ja",
            "no": "nee",
            "count": "goed voor {n} van de 6 landen",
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
        if mine == rows:
            return key
    return "off"


_KIND_FILL = {"automate": "var(--ea-inset)", "augment": "var(--ea-line)", "human": "var(--ea-ink-3)"}
_HX, _HW = (124.0, 170.0, 216.0), 40.0   # hours_of: the left edges of the three number cells, and their width
_HB0, _HPX = 124.0, 4.4                  # hours_of: where the bar of the week starts, and the pixels for an hour


def hours_of_picture(seen) -> str:
    """A row for each made-up job, with the learner's hours for each label, a bar of the week made of those hours,
    and the whole week as the course counts it."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["hours_of"]
    fn = _fn(seen)
    jobs = list(JOBS)
    got = _call(lambda: [[fn(copy.deepcopy(JOBS[j]), k) for k in KINDS] for j in jobs]) if fn else None
    if type(got) is not list or len(got) != len(jobs) or not all(
            type(r) is list and len(r) == len(KINDS) and all(_number(v) for v in r) for r in got):
        return _none(w)
    got = [[_py(v) for v in r] for r in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [[hours_of(JOBS[j], k) for k in KINDS] for j in jobs]
    good = [[check.same_value(g, v) for g, v in zip(gr, wr)] for gr, wr in zip(got, want)]
    off = not all(all(r) for r in good)
    heads = w["heads"]
    parts = [_t(8, 44, heads[0], 8, 700, ink2), _t((_HX[0] + _HX[-1] + _HW) / 2, 30, heads[1], 8, 700, ink2, "middle"),
             _t(296, 44, heads[2], 8, 700, ink2, "middle")]
    for k, kind in enumerate(KINDS):
        parts.append(_t(_HX[k] + _HW / 2, 44, kind, 8, 700, ink3, "middle", font=_MONO))
    y0, row = 52.0, 28.0
    alt_rows = []
    for r, job in enumerate(jobs):
        y = y0 + r * row
        parts.append(_t(8, y + 9, job, 8.5, 600, ink2, font=_MONO))
        for k in range(len(KINDS)):
            parts += _number_cell(_HX[k], y + 1, _cut(f"{got[r][k]:g}"), good[r][k], _HW)
        parts.append(_t(296, y + 9.5, str(week(JOBS[job])), 8, 500, ink3, "middle"))
        x = _HB0
        for k, kind in enumerate(KINDS):
            width = min(max(got[r][k], 0) * _HPX, _HB0 + 40 * _HPX - x)
            if width > 0:
                parts.append(_rect(x, y + 16, width, 6, _KIND_FILL[kind], ink3, rx=1))
                x += width
        end = _HB0 + week(JOBS[job]) * _HPX
        parts.append(_line(end, y + 14, end, y + 24, ink2, 1.4))
        alt_rows.append(f"{job} " + ", ".join(f"{kind} {v:g}" for kind, v in zip(KINDS, got[r])))
    y = y0 + len(jobs) * row
    for k, kind in enumerate(KINDS):
        parts += [_rect(_HB0 + 62 * k, y, 10, 6, _KIND_FILL[kind], ink3, rx=1),
                  _t(_HB0 + 62 * k + 14, y + 6, kind, 8, 500, ink3, font=_MONO)]
    height = _foot(w, parts, y + 14, sum(sum(r) for r in good), off, [])
    if off:
        weeks = [week(JOBS[j]) for j in jobs]
        key = _which(got, {"fixed": [[hours_of(JOBS[j], "automate")] * len(KINDS) for j in jobs],
                           "opposite": [[weeks[r] - v for v in want[r]] for r in range(len(jobs))],
                           "never": [[0] * len(KINDS) for _ in jobs],
                           "always": [[weeks[r]] * len(KINDS) for r in range(len(jobs))]})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, hours_of):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("hours_of", lang, parts, height, off, alt_rows, note)


_AX0, _AX1 = 112.0, 262.0   # hours_after: the left and the right end of a bar, 0 and 40 hours


def _ax(hours: float) -> float:
    return _AX0 + min(max(hours, 0), 40) / 40 * (_AX1 - _AX0)


def _after_with(tasks, augment) -> float:
    """The hours a job still needs when each augment task counts for augment(hours)."""
    return sum(t["hours"] if t["ai"] == "human" else augment(t["hours"]) if t["ai"] == "augment" else 0 for t in tasks)


def hours_after_picture(seen) -> str:
    """A row for each made-up job: the week now as an outline, the learner's hours with AI twice as fast where it
    helps as a bar, a gray line at the course's answer, and the learner's number on the right."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["hours_after"]
    fn = _fn(seen)
    jobs = list(JOBS)
    got = _call(lambda: [fn(copy.deepcopy(JOBS[j]), SPEEDUP) for j in jobs]) if fn else None
    if type(got) is not list or len(got) != len(jobs) or not all(_number(g) for g in got):
        return _none(w)
    got = [_py(g) for g in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [hours_after(JOBS[j], SPEEDUP) for j in jobs]
    good_ = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good_)
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t((_AX0 + _AX1) / 2, 40, heads[1], 8, 700, ink2, "middle"),
             _t(295, 40, heads[2], 8, 700, ink2, "middle")]
    y0, row = 48.0, 24.0
    alt_rows = []
    for r, job in enumerate(jobs):
        y = y0 + r * row
        hours = week(JOBS[job])
        parts += [_t(8, y + 9, job, 8.5, 600, ink2, font=_MONO), _t(8, y + 19, w["of"].format(a=hours), 8, 500, ink3),
                  _rect(_AX0, y + 5, _ax(hours) - _AX0, 10, "var(--ea-inset)", ink3, rx=2)]
        if got[r] > 0:
            parts.append(_rect(_AX0, y + 5, _ax(got[r]) - _AX0, 10, "var(--ea-pred-wash)" if good_[r]
                               else "var(--ea-loss-wash)", pred if good_[r] else loss, rx=2))
        parts.append(_line(_ax(want[r]), y + 2, _ax(want[r]), y + 18, ink3, 1.6))
        parts += _number_cell(278, y + 4.5, _cut(f"{got[r]:g}"), good_[r], 34)
        alt_rows.append(f"{job} {got[r]:g}")
    y = y0 + len(jobs) * row
    for value in (0, 20, 40):
        parts.append(_t(_ax(value), y + 4, str(value), 8, 500, ink3, "middle"))
    height = _foot(w, parts, y + 10, sum(good_), off, [])
    if off:
        def each(augment) -> list:
            return [_after_with(JOBS[j], augment) for j in jobs]
        key = _which(got, {"slower": each(lambda h: h * SPEEDUP), "same": each(lambda h: h),
                           "gone": each(lambda h: 0), "minus": each(lambda h: h - SPEEDUP),
                           "upside": each(lambda h: SPEEDUP / h)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, hours_after):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("hours_after", lang, parts, height, off, alt_rows, note)


_PC, _PPX = (128.0, 184.0, 240.0), 3.0   # polarized: the zero line of each group, and the pixels for a point


def _verdict(change, stop) -> bool:
    """polarized, with stop(change, group) as the condition in the loop."""
    if change["middle"] >= 0:
        return False
    for group in ["low", "high"]:
        if stop(change, group):
            return False
    return True


def polarized_picture(seen) -> str:
    """A row for each made-up country, with a small bar for the change of each group around its zero line, and the
    learner's answer on the right."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["polarized"]
    fn = _fn(seen)
    countries = list(CHANGES)
    got = _call(lambda: [fn(dict(CHANGES[c])) for c in countries]) if fn else None
    if type(got) is not list or len(got) != len(countries) or not all(isinstance(_py(g), bool) for g in got):
        return _none(w)
    got = [_py(g) for g in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [polarized(CHANGES[c]) for c in countries]
    good_ = [g == v for g, v in zip(got, want)]
    off = not all(good_)
    heads = w["heads"]
    parts = [_t(8, 44, heads[0], 8, 700, ink2), _t(_PC[1], 30, heads[1], 8, 700, ink2, "middle"),
             _t(294, 44, heads[2], 8, 700, ink2, "middle")]
    for k, group in enumerate(GROUPS):
        parts.append(_t(_PC[k], 44, w["groups"][group], 8, 700, ink3, "middle"))
    y0, row = 52.0, 26.0
    alt_rows = []
    for r, country in enumerate(countries):
        y = y0 + r * row
        parts.append(_t(8, y + 10, country, 9, 700, ink2, font=_MONO))
        for k, group in enumerate(GROUPS):
            v = CHANGES[country][group]
            x = _PC[k]
            parts.append(_line(x, y + 1, x, y + 11, ink3, 0.8))
            if v:
                parts.append(_rect(min(x, x + v * _PPX), y + 3, abs(v) * _PPX, 6, ink3, ink3, rx=1))
            shown = f"{v:+.1f}" if v else "0"
            parts.append(_t(x, y + 20, shown.replace(".", ",") if lang == "nl" else shown, 8, 500, ink3, "middle"))
        parts += _number_cell(274, y + 2, w["yes"] if got[r] else w["no"], good_[r], 40)
        alt_rows.append(f"{country} {w['yes'] if got[r] else w['no']}")
    height = _foot(w, parts, y0 + len(countries) * row, sum(good_), off, [])
    if off:
        def each(stop) -> list:
            return [_verdict(CHANGES[c], stop) for c in countries]
        key = _which(got, {"below": each(lambda ch, g: ch[g] < 0), "opposite": each(lambda ch, g: ch[g] > 0),
                           "low": each(lambda ch, g: ch["low"] <= 0), "never": each(lambda ch, g: False)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, polarized):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("polarized", lang, parts, height, off, alt_rows, note)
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
    return repr(value).replace("'", '"')


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))




def _job(name: str) -> Named:
    return Named(JOBS[name], f'C.JOBS["{name}"]')


def _change(country: str) -> Named:
    return Named(CHANGES[country], f'C.CHANGES["{country}"]')


_NO_TASKS = _named([])
_FLAT_LOW = _named({"low": 0.0, "middle": -1.0, "high": 1.0})


# exercise 1: hours_of, the weekly hours of the tasks with one label
def _ho(fill: str) -> str:
    return ("def hours_of(tasks, kind):\n    total = 0\n    for task in tasks:\n"
            f"        if {fill}:\n            total = total + task[\"hours\"]\n    return total\n")


_HO_START = _ho("...")
_HO = _ho('task["ai"] == kind')
_HO_FIXED = _ho('task["ai"] == "automate"')
_HO_OPPOSITE = _ho('task["ai"] != kind')
_HO_TASK = _ho('task["task"] == kind')
_HO_DICT = _ho("task == kind")
_HO_QUOTED = _ho('task["ai"] == "kind"')
_HO_KEY = _ho('task[ai] == kind')
_HO_LIST = _ho('tasks["ai"] == kind')
_HO_TEXT = _ho('"task[\'ai\'] == kind"')


# exercise 2: hours_after, the weekly hours a job still needs once AI takes over and helps
def _ha(fill: str) -> str:
    return ("def hours_after(tasks, speedup):\n    total = 0\n    for task in tasks:\n"
            "        if task[\"ai\"] == \"human\":\n            total = total + task[\"hours\"]\n"
            f"        if task[\"ai\"] == \"augment\":\n            total = total + {fill}\n    return total\n")


_HA_START = _ha("...")
_HA = _ha('task["hours"] / speedup')
_HA_TWO = _ha('task["hours"] / 2')
_HA_SLOWER = _ha('task["hours"] * speedup')
_HA_SAME = _ha('task["hours"]')
_HA_GONE = _ha("0")
_HA_MINUS = _ha('task["hours"] - speedup')
_HA_UPSIDE = _ha('speedup / task["hours"]')
_HA_SPEEDUP = _ha('task["hours"] / task["speedup"]')
_HA_LIST = _ha('tasks["hours"] / speedup')


# exercise 3: polarized, whether a change in employment shares has the pattern of job polarization
def _po(fill: str) -> str:
    return ("def polarized(change):\n    if change[\"middle\"] >= 0:\n        return False\n"
            f"    for group in [\"low\", \"high\"]:\n        if {fill}:\n            return False\n    return True\n")


_PO_START = _po("...")
_PO = _po("change[group] <= 0")
_PO_BELOW = _po("change[group] < 0")
_PO_OPPOSITE = _po("change[group] > 0")
_PO_LOW = _po('change["low"] <= 0')
_PO_KEY = _po('change["group"] <= 0')
_PO_NAME = _po("group <= 0")
_PO_DICT = _po("change <= 0")

# The visible cases of hours_of both count the automate tasks, so that a condition with "automate" written in it gives
# the same; the hidden cases count augment and human tasks too. The visible cases of hours_after both make the augment
# tasks twice as fast, so that dividing by 2 gives the same; the hidden cases add a speedup of 4, of 1 and of 2.5. The
# visible changes of polarized have no group that stayed level, so that < 0 gives the same as <= 0; the hidden cases add
# country E, whose high-paying share did not change, and a low-paying share that did not change.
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


def _quoted_if(got, text_) -> bool:
    """A condition in quotes: an if whose test is a piece of text."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(n, ast.If) and isinstance(n.test, ast.Constant) and isinstance(n.test.value, str)
               for n in ast.walk(tree))


EXERCISES = {
    "hours_of": FunctionBox(
        name="hours_of",
        function="hours_of",
        start=_HO_START,
        solution=_HO,
        visible=[(_job("translator"), "automate"), (_job("bookkeeper"), "automate")],
        hidden=[(_job("translator"), "augment"), (_job("nurse"), "human"), (_job("support agent"), "automate"),
                (_job("teacher"), "augment"), (_job("bookkeeper"), "human"), (_NO_TASKS, "augment")],
        show=_shown,
        first=[_DOTS],
        picture=hours_of_picture,
        mistakes=[
            Mistake("opposite", wrong=_HO_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: with `!=`, your function adds up the hours of "
                       "every task with another label. Which tasks carry the label `kind`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `!=` telt je functie de uren op van elke "
                       "taak met een ander label. Welke taken hebben het label `kind`?"),
            Mistake("text", matches=_quoted_if, en=_TEXT_MISTAKE["en"], nl=_TEXT_MISTAKE["nl"]),
            Mistake("never", wrong=_HO_TASK,
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so the total stays "
                       "0. `task` alone is the whole dict, `task[\"task\"]` the name of the task, and `\"kind\"` with "
                       "quotes the word kind. Which value of `task` holds the label?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, dus blijft het totaal "
                       "0. `task` alleen is de hele dict, `task[\"task\"]` de naam van de taak, en `\"kind\"` met "
                       "aanhalingstekens het woord kind. Welke waarde van `task` bevat het label?"),
            Mistake("always", wrong=_ho("True"),
                    en="`{call}` gives {got}, and it should give {want}: your condition always holds, so your function "
                       "adds up the hours of every task. Does it compare the label of the task with `kind`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt altijd, dus telt je functie "
                       "de uren van elke taak op. Vergelijkt je voorwaarde het label van de taak met `kind`?"),
            Mistake("key", error=_name_error(("ai",)),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads `ai` as a "
                       "name, and there is none. How do you write the key `\"ai\"`?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python `ai` als "
                       "een naam, en zo'n naam bestaat niet. Hoe schrijf je de key `\"ai\"`?"),
            Mistake("list", error=_type_error("list indices"),
                    en="With `{call}`, your function stops with a `TypeError`: `tasks` is the list of all tasks, and a "
                       "list has no keys. Which name holds one task at a time?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `tasks` is de lijst met alle taken, en een "
                       "lijst heeft geen keys. Welke naam bevat steeds één taak?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the label of `task` is `kind`.",
                      "nl": "Vervang de `...` door een voorwaarde: het label van `task` is `kind`."},
            "arguments": _args_text("tasks, kind", {"en": "a list of tasks and a label",
                                                    "nl": "een lijst met taken en een label"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for the tasks "
                            "with the label `kind`, and only for those?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor de taken met het "
                            "label `kind`, en alleen voor deze taken?"},
            "almost": {"en": "Right for the cases the check shows first, which both count the automate tasks. But "
                             "`{call}` gives {got}, and it should give {want}. Does your condition use `kind`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, allebei met de automate-taken. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je voorwaarde `kind`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which job has the most hours that AI could "
                              "take over, and which the fewest?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk beroep heeft de meeste uren voor "
                              "overname door AI, en welk de minste?"},
        },
    ),
    "hours_after": FunctionBox(
        name="hours_after",
        function="hours_after",
        start=_HA_START,
        solution=_HA,
        visible=[(_job("translator"), 2), (_job("bookkeeper"), 2)],
        hidden=[(_job("nurse"), 2.5), (_job("teacher"), 4), (_job("support agent"), 2), (_job("translator"), 1),
                (_NO_TASKS, 2)],
        show=_shown,
        first=[_DOTS],
        picture=hours_after_picture,
        mistakes=[
            Mistake("slower", wrong=_HA_SLOWER,
                    en="`{call}` gives {got}, and it should give {want}: times `speedup` makes an augment task take "
                       "longer, not less long. What do you do with the hours of a task that goes twice as fast?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: keer `speedup` maakt een augment-taak langer, en "
                       "niet korter. Wat doe je met de uren van een taak als de taak twee keer zo snel gaat?"),
            Mistake("same", wrong=_HA_SAME,
                    en="`{call}` gives {got}, and it should give {want}: an augment task keeps all its hours this way, "
                       "as if the AI does not help. Where does `speedup` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo houdt een augment-taak alle uren, alsof de AI "
                       "niet helpt. Waar komt `speedup` in?"),
            Mistake("gone", wrong=_HA_GONE,
                    en="`{call}` gives {got}, and it should give {want}: with 0, an augment task disappears, as if the "
                       "AI took it over. Does the person still do the task, only faster?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met 0 verdwijnt een augment-taak, alsof de AI "
                       "de taak overnam. Doet de persoon de taak nog steeds, alleen sneller?"),
            Mistake("minus", wrong=_HA_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: minus `speedup` takes off the same few hours "
                       "from each task, long or short. How many hours are left of 16 hours that go twice as fast?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: min `speedup` haalt van elke taak evenveel uren "
                       "af, lang of kort. Hoeveel uur blijft er over van 16 uur werk dat twee keer zo snel gaat?"),
            Mistake("upside", wrong=_HA_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: `speedup` divided by the hours turns the "
                       "division upside down. Which number goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `speedup` gedeeld door de uren draait de deling "
                       "om. Welk getal hoort bovenaan?"),
            Mistake("speedup", error=_key_error(("speedup",)),
                    en="With `{call}`, your function stops with a `KeyError`: a task has no key `\"speedup\"`; "
                       "`speedup` is the second argument of the function. How do you use it?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: een taak heeft geen key `\"speedup\"`; "
                       "`speedup` is het tweede argument van de functie. Hoe gebruik je dit argument?"),
            Mistake("list", error=_type_error("list indices"),
                    en="With `{call}`, your function stops with a `TypeError`: `tasks` is the list of all tasks, and a "
                       "list has no keys. Which name holds one task at a time?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `tasks` is de lijst met alle taken, en een "
                       "lijst heeft geen keys. Welke naam bevat steeds één taak?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the hours of `task`, divided by `speedup`.",
                      "nl": "Vervang de `...` door de uren van `task`, gedeeld door `speedup`."},
            "arguments": _args_text("tasks, speedup", {"en": "a list of tasks and a number",
                                                       "nl": "een lijst met taken en een getal"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does an augment task count for its "
                            "hours divided by `speedup`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt een augment-taak mee met de eigen uren "
                            "gedeeld door `speedup`?"},
            "almost": {"en": "Right for the cases the check shows first, which both make the augment tasks twice as "
                             "fast. But `{call}` gives {got}, and it should give {want}. Does your function use "
                             "`speedup`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, allebei met augment-taken op "
                             "dubbele snelheid. Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je "
                             "functie `speedup`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which job keeps the most of its week, and "
                              "why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk beroep houdt het meeste van de week "
                              "over, en waarom?"},
        },
    ),
    "polarized": FunctionBox(
        name="polarized",
        function="polarized",
        start=_PO_START,
        solution=_PO,
        visible=[(_change("A"),), (_change("B"),)],
        hidden=[(_change("C"),), (_change("D"),), (_change("E"),), (_change("F"),), (_FLAT_LOW,)],
        show=_shown,
        first=[_DOTS],
        picture=polarized_picture,
        mistakes=[
            Mistake("opposite", wrong=_PO_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: your condition stops at a group that grew, "
                       "so your function gives `False` for every country. Which groups break the pattern: the ones "
                       "that grew, or the ones that did not?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde stopt bij een groeiende groep, "
                       "en zo geeft je functie `False` voor elk land. Welke groepen breken het patroon: groepen met "
                       "groei, of groepen zonder groei?"),
            Mistake("low", wrong=_PO_LOW,
                    en="`{call}` gives {got}, and it should give {want}: `change[\"low\"]` looks at the low-paying "
                       "jobs twice, and never at the high-paying ones. Which name holds the group of each round?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `change[\"low\"]` kijkt twee keer naar de slecht "
                       "betaalde banen, en nooit naar de goed betaalde. Welke naam bevat de groep van elke ronde?"),
            Mistake("never", wrong=_po("False"),
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so every country "
                       "where the middle shrank counts as polarized. Does it look at the change of each group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, dus telt elk land met "
                       "een krimpend midden als gepolariseerd. Kijkt je voorwaarde naar de verandering van elke "
                       "groep?"),
            Mistake("key", error=_key_error(("group",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"group\"` with quotes is a key named "
                       "group, and the dict has none. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"group\"` met aanhalingstekens is een key "
                       "met precies dit woord als naam, en de dict heeft zo'n key niet. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("name", error=_type_error("'<='", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `group` is the name of a group, a piece "
                       "of text, and Python cannot compare text with a number. Where is the change of the group?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `group` is de naam van een groep, een stuk "
                       "tekst, en Python kan tekst niet vergelijken met een getal. Waar staat de verandering van de "
                       "groep?"),
            Mistake("dict", error=_type_error("'<='", "'dict'"),
                    en="With `{call}`, your function stops with a `TypeError`: `change` is the whole dict, and Python "
                       "cannot compare a dict with a number. Which value belongs to `group`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `change` is de hele dict, en Python kan een "
                       "dict niet vergelijken met een getal. Welke waarde hoort bij `group`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the share of `group` did not grow.",
                      "nl": "Vervang de `...` door een voorwaarde: het aandeel van `group` groeide niet."},
            "arguments": _args_text("change", {"en": "one dict of changes", "nl": "één dict met veranderingen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when the share "
                            "of `group` did not grow, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als het aandeel van "
                            "`group` niet groeide, en alleen dan?"},
            "almost": {"en": "Right for the cases the check shows first, where no group stayed level. But `{call}` "
                             "gives {got}, and it should give {want}. Did a share that stayed at 0 grow?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder groep met een gelijk "
                             "aandeel. Alleen geeft `{call}` {got}, en het moet {want} zijn. Groeide een aandeel met "
                             "verandering 0?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which countries show the pattern, and what "
                              "happened in the others?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke landen tonen het patroon, en wat "
                              "gebeurde er in de andere?"},
        },
    ),
}

REQUIRED = ["hours_of", "hours_after", "polarized", "recall"]

CASES = [
    ("hours_of", _HO_START, "empty", None),
    ("hours_of", "", "empty", None),
    ("hours_of", _HO, "correct", None),
    ("hours_of", _ho('kind == task["ai"]'), "correct", None),
    ("hours_of", _ho('not task["ai"] != kind'), "correct", None),
    ("hours_of", "def hours_of(tasks, kind):\n    total = 0\n    for task in tasks:\n        if task[\"ai\"] == kind:\n"
                 "            total += task[\"hours\"]\n    return total\n", "correct", None),
    ("hours_of", _HO_FIXED, "almost", None),
    ("hours_of", _HO_OPPOSITE, "wrong", "opposite"),
    ("hours_of", _HO_TEXT, "wrong", "text"),
    ("hours_of", _HO_TASK, "wrong", "never"),
    ("hours_of", _HO_DICT, "wrong", "never"),
    ("hours_of", _HO_QUOTED, "wrong", "never"),
    ("hours_of", _ho("True"), "wrong", "always"),
    ("hours_of", _HO_KEY, "error", "key"),
    ("hours_of", _HO_LIST, "error", "list"),
    ("hours_of", _ho('tsk["ai"] == kind'), "error", None),
    ("hours_of", _ho('task["ai"] == kind)'), "error", None),
    ("hours_of", _HO.replace("def hours_of(tasks, kind):", "def hours_of(tasks):"), "error", "arguments"),
    ("hours_of", _HO.replace("return total", "answer = total"), "wrong", "no-return"),
    ("hours_of", _HO.replace("return total", "print(total)"), "wrong", "prints"),
    ("hours_of", _HO + "    more = ...\n", "wrong", "dots-left"),
    ("hours_of", "x = 1\n", "wrong", "no-function"),
    ("hours_after", _HA_START, "empty", None),
    ("hours_after", "", "empty", None),
    ("hours_after", _HA, "correct", None),
    ("hours_after", _ha('task["hours"] * (1 / speedup)'), "correct", None),
    ("hours_after", _ha('(task["hours"] / speedup)'), "correct", None),
    ("hours_after", _HA_TWO, "almost", None),
    ("hours_after", _HA_SLOWER, "wrong", "slower"),
    ("hours_after", _HA_SAME, "wrong", "same"),
    ("hours_after", _HA_GONE, "wrong", "gone"),
    ("hours_after", _HA_MINUS, "wrong", "minus"),
    ("hours_after", _HA_UPSIDE, "wrong", "upside"),
    ("hours_after", _HA_SPEEDUP, "error", "speedup"),
    ("hours_after", _HA_LIST, "error", "list"),
    ("hours_after", _ha('task["hours"] / speedp'), "error", None),
    ("hours_after", _ha('task["hours"] / speedup)'), "error", None),
    ("hours_after", _HA.replace("def hours_after(tasks, speedup):", "def hours_after(tasks):"), "error", "arguments"),
    ("hours_after", _HA.replace("return total", "answer = total"), "wrong", "no-return"),
    ("hours_after", _HA.replace("return total", "print(total)"), "wrong", "prints"),
    ("hours_after", _HA + "    more = ...\n", "wrong", "dots-left"),
    ("hours_after", "x = 1\n", "wrong", "no-function"),
    ("polarized", _PO_START, "empty", None),
    ("polarized", "", "empty", None),
    ("polarized", _PO, "correct", None),
    ("polarized", _po("not change[group] > 0"), "correct", None),
    ("polarized", _po("0 >= change[group]"), "correct", None),
    ("polarized", _PO_BELOW, "almost", None),
    ("polarized", _PO_OPPOSITE, "wrong", "opposite"),
    ("polarized", _po("change[group] >= 0"), "wrong", "opposite"),
    ("polarized", _PO_LOW, "wrong", "low"),
    ("polarized", _po("False"), "wrong", "never"),
    ("polarized", _PO_KEY, "error", "key"),
    ("polarized", _PO_NAME, "error", "name"),
    ("polarized", _PO_DICT, "error", "dict"),
    ("polarized", _po("chnge[group] <= 0"), "error", None),
    ("polarized", _po("change[group] <= 0)"), "error", None),
    ("polarized", _PO.replace("def polarized(change):", "def polarized():"), "error", "arguments"),
    ("polarized", _PO.replace("    return True\n", "    answer = True\n"), "wrong", "unreached"),
    ("polarized", _PO.replace("    return True\n", "    print(True)\n"), "wrong", "prints"),
    ("polarized", _PO + "    more = ...\n", "wrong", "dots-left"),
    ("polarized", "x = 1\n", "wrong", "no-function"),
]
