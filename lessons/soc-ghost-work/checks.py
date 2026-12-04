# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-ghost-work: hourly gives the pay per hour of a list of microtasks, over all the time the
tasks took; with_unpaid gives the pay per hour once the unpaid minutes for every paid hour count as working time; and
share_below gives the share of the workers whose pay per hour is below a minimum wage.

Sources, read on 4 December 2026. Amounts are written in words here: the lesson writes no dollar sign.
- Kotaro Hara, Abi Adams, Kristy Milland, Saiph Savage, Chris Callison-Burch and Jeffrey P. Bigham, A Data-Driven
  Analysis of Workers' Earnings on Amazon Mechanical Turk, CHI 2018, https://arxiv.org/abs/1712.05796 (version 2, 28
  December 2017): 3,808,020 records of tasks (HITs) by 2,676 workers, collected from September 2014 to January 2017;
  counting unpaid work, the mean and median hourly wages are 3.13 and 1.77 dollars (the abstract rounds the median to
  about 2 dollars); "there are 111 workers (4%) who earned more than" 7.25 dollars an hour, "the U.S. federal minimum
  wage"; the unpaid work is "time spent searching for tasks, working on tasks that are rejected, and working on tasks
  that are ultimately not submitted"; "The average requester pays more than" 11 dollars an hour, "although
  lower-paying requesters post much more work" (on average 11.58 dollars an hour, median 4.57).
- Janine Berg, Digital labour platforms: working conditions, World Economic Forum with VoxEU, 23 September 2020,
  https://www.weforum.org/stories/2020/09/digital-labour-platforms-working-conditions/ , on the ILO report Digital
  labour platforms and the future of work: Towards decent work in the online world (Janine Berg, Marianne Furrer,
  Ellie Harmon, Uma Rani and M. Six Silberman, 20 September 2018),
  https://www.ilo.org/publications/digital-labour-platforms-and-future-work-towards-decent-work-online-world : a
  survey of about 3,500 workers in 75 countries on five microtask platforms (Amazon Mechanical Turk, Clickworker,
  CrowdFlower, Microworkers and Prolific), in 2015 and 2017; average hourly earnings ranged between 2 and 6.5 dollars;
  "Workers spent an average of 20 minutes every hour performing unpaid work" (looking for work, unpaid qualification
  tests, vetting clients); "Nearly nine out of ten had had work rejected, for which they were not paid."; "For one
  out of every three workers, crowdwork was their main source of income."
- Billy Perrigo, TIME, 18 January 2023, https://time.com/6247678/openai-chatgpt-kenya-workers/ : workers of Sama in
  Nairobi labeled passages of text for OpenAI, so that a detector could learn to filter "violence, hate speech, and
  sexual abuse" out of ChatGPT; a take-home wage of between around 1.32 and 2 dollars per hour, depending on seniority
  and performance; OpenAI paid "an hourly rate of" 12.50 dollars to Sama, which Sama said "covers all costs"; three
  employees said they read and labeled "between 150 and 250 passages of text per nine-hour shift", and Sama said
  workers "were asked to label 70 text passages per nine hour shift, not up to 250"; OpenAI said "we take the mental
  health of our employees and those of our contractors very seriously"; Sama ended its work for OpenAI in February
  2022, "eight months earlier than agreed in the contracts."
- Carolyn E. Schmitt, Harvard Law School Today, 3 July 2019,
  https://hls.harvard.edu/today/the-hidden-labor-supporting-algorithms : Mary L. Gray, who wrote the book Ghost Work
  (2019) with Siddharth Suri, says that ghost work is "often sold as the magic button of the Internet, just working for
  you"; and on the work: "Being able to make a decision with a lot of pressure, we've always devalued that".

The tasks, the workers and their pay per hour in the data are made up for the lesson; the made-up wages have the
median and the mean of Hara and others, 1.77 and 3.13 dollars an hour, and one in 25 earns more than 7.25. The values
of the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-ghost-work"
LANGS = ("en", "nl")
# ======== the course's own functions and the lesson's data ===============================================================

# A made-up hour of microtasks of one worker: the pay of each task in dollars and the seconds it took. The task of 300
# seconds was rejected, so it paid nothing.
TASKS = [[0.10, 240], [0.05, 120], [0.30, 600], [0.02, 30], [0.00, 300], [0.15, 360], [0.04, 90], [0.60, 1260],
         [0.05, 150], [0.12, 240], [0.37, 210]]
# Three made-up workers for the picture of hourly: the hour above, a few long tasks, and many tiny ones
WORKERS = [TASKS, [[1.20, 1800], [0.00, 900], [0.90, 2700]],
           [[0.03, 40], [0.03, 45], [0.02, 30], [0.05, 60], [0.03, 35], [0.04, 50], [0.00, 120], [0.03, 40]]]
# The made-up pay per hour of 25 workers, in dollars, from low to high: the median is 1.77 and the mean 3.13, as in
# Hara and others, and one worker in 25 earns more than 7.25
WAGES = [0.40, 0.55, 0.70, 0.85, 0.95, 1.05, 1.15, 1.25, 1.35, 1.45, 1.55, 1.65, 1.77, 1.95, 2.20, 2.60, 3.10, 3.70,
         4.40, 5.20, 6.00, 6.60, 6.90, 7.00, 13.93]
FEDERAL_MINIMUM = 7.25                      # the federal minimum wage of the United States, dollars an hour
HARA_WORKERS, HARA_TASKS = 2676, 3_808_020  # workers and records of tasks in Hara and others
HARA_MEDIAN, HARA_MEAN = 1.77, 3.13         # dollars an hour, counting unpaid work
HARA_ABOVE = (111, 4)                       # workers, and percent of them, above the federal minimum wage
REQUESTER_MEAN, REQUESTER_MEDIAN = 11.58, 4.57   # what requesters paid per hour on average, and the median
ILO_WORKERS, ILO_COUNTRIES, ILO_UNPAID = 3500, 75, 20   # the ILO survey; unpaid minutes for every paid hour
ILO_EARNINGS = (2, 6.5)                     # the range of the average hourly earnings on five platforms, dollars
KENYA_PAY, SAMA_RATE = (1.32, 2.0), 12.50   # take-home pay per hour in Nairobi; what OpenAI paid Sama per hour
PASSAGES, SHIFT_HOURS = (150, 250, 70), 9   # passages per shift by three employees, and by Sama; hours of a shift


def hourly(tasks):
    earned = sum(pay for pay, seconds in tasks)
    hours = sum(seconds for pay, seconds in tasks) / 3600
    return earned / hours


def with_unpaid(earned, hours, unpaid):
    total = hours * (60 + unpaid) / 60
    return earned / total


def share_below(wages, minimum):
    low = [wage for wage in wages if wage < minimum]
    return len(low) / len(wages)


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    paid = [task for task in TASKS if task[0] > 0]
    return {
        "hourly": round(hourly(TASKS), 4),                                    # 1.8
        "earned": round(sum(t[0] for t in TASKS), 2), "seconds": sum(t[1] for t in TASKS),   # 1.8 dollars; 3600
        "without_rejected": round(sum(t[0] for t in paid) / (sum(t[1] for t in paid) / 3600), 4),   # 1.9636
        "workers": [round(hourly(w), 4) for w in WORKERS],                    # 1.8, 1.4, 1.9714
        "unpaid": [round(with_unpaid(3.6, 2, u), 4) for u in (0, 10, 20, 30, 40)],   # 1.8 .. 1.08
        "example_unpaid": round(with_unpaid(1.8, 1, 20), 4),                  # 1.35
        "below": {m: share_below(WAGES, m) for m in (2, 4, 7.25)},            # 0.56, 0.72, 0.96
        "median": sorted(WAGES)[12], "mean": round(sum(WAGES) / len(WAGES), 2),   # 1.77; 3.13
        "kenya_share": round(KENYA_PAY[1] / SAMA_RATE, 2),                    # 0.16
        "per_hour_passages": (round(PASSAGES[0] / SHIFT_HOURS, 1), round(PASSAGES[1] / SHIFT_HOURS, 1)),   # 16.7, 27.8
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
        "title": "What an hour of ghost work pays",
        "turk": "Amazon Mechanical Turk, 2014 to 2017",
        "turk_rows": ("median hourly wage", "mean hourly wage", "average requester"),
        "sama": "Sama in Nairobi, labeling for OpenAI",
        "sama_rows": ("take-home pay", "OpenAI paid Sama"),
        "range": "{a} to {b}",
        "minimum": "federal minimum {m}",
        "axis": "dollars an hour",
        "ilo": "Unpaid work for every paid hour (ILO)",
        "paid": "60 paid minutes",
        "unpaid": "20 unpaid minutes",
        "what": "looking for tasks, unpaid tests, checking requesters",
        "rejected": "Nearly 9 in 10 had work rejected, without pay.",
        "source": ("Hara and others (2018), 2,676 workers; TIME (2023);",
                   "ILO (2018), about 3,500 workers on five platforms."),
        "alt": "What an hour of ghost work pays, in dollars an hour. On Amazon Mechanical Turk, from 2014 to 2017, "
               "according to Hara and others: a median hourly wage of 1.77 dollars and a mean of 3.13, with unpaid "
               "work counted, while the average requester paid 11.58. At Sama in Nairobi, where workers labeled text "
               "for OpenAI, according to TIME: a take-home pay of 1.32 to 2.00 dollars an hour, while OpenAI paid Sama "
               "12.50. A line marks the federal minimum wage of the United States, 7.25 dollars an hour. Under it, "
               "from the ILO survey: for every 60 paid minutes, 20 unpaid minutes, looking for tasks, doing unpaid "
               "tests and checking requesters; and nearly 9 in 10 workers had work rejected, without pay.",
    },
    "nl": {
        "title": "Wat een uur ghost work oplevert",
        "turk": "Amazon Mechanical Turk, 2014 tot 2017",
        "turk_rows": ("mediaan uurloon", "gemiddeld uurloon", "gemiddelde opdrachtgever"),
        "sama": "Sama in Nairobi, labelen voor OpenAI",
        "sama_rows": ("loon van de werkers", "OpenAI betaalde Sama"),
        "range": "{a} tot {b}",
        "minimum": "federaal minimum {m}",
        "axis": "dollar per uur",
        "ilo": "Onbetaald werk per betaald uur (ILO)",
        "paid": "60 betaalde minuten",
        "unpaid": "20 onbetaalde minuten",
        "what": "taken zoeken, onbetaalde tests, opdrachtgevers nagaan",
        "rejected": "Bijna 9 op de 10 kregen werk afgewezen, zonder loon.",
        "source": ("Hara en anderen (2018), 2676 werkers; TIME (2023);",
                   "ILO (2018), ongeveer 3500 werkers op vijf platforms."),
        "alt": "Wat een uur ghost work oplevert, in dollar per uur. Op Amazon Mechanical Turk, van 2014 tot 2017, "
               "volgens Hara en anderen: een mediaan uurloon van 1,77 dollar en een gemiddelde van 3,13, met het "
               "onbetaalde werk erbij, terwijl de gemiddelde opdrachtgever 11,58 betaalde. Bij Sama in Nairobi, waar "
               "werkers tekst labelden voor OpenAI, volgens TIME: een loon van 1,32 tot 2,00 dollar per uur, terwijl "
               "OpenAI 12,50 aan Sama betaalde. Een lijn geeft het federale minimumloon van de Verenigde Staten aan, "
               "7,25 dollar per uur. Daaronder, uit het onderzoek van de ILO: per 60 betaalde minuten 20 onbetaalde "
               "minuten, voor taken zoeken, onbetaalde tests en opdrachtgevers nagaan; en bijna 9 op de 10 werkers "
               "kregen werk afgewezen, zonder loon.",
    },
}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def _dollar_x(dollars: float) -> float:
    """Where an amount from 0 to 13 dollars an hour sits on the bars of the idea picture."""
    return 128 + dollars * 13.5


def idea_picture(lang) -> str:
    """What an hour of ghost work pays on Mechanical Turk and at Sama, against the federal minimum wage, and under it
    the unpaid minutes for every paid hour of the ILO survey."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700),
             _line(_dollar_x(FEDERAL_MINIMUM), 33, _dollar_x(FEDERAL_MINIMUM), 116, ink3, 0.8, "3 2"),
             _t(_dollar_x(FEDERAL_MINIMUM) + 3, 30, w["minimum"].format(m=_num(FEDERAL_MINIMUM, 2, lang)), 8, 500,
                ink2)]
    parts.append(_t(8, 30, w["turk"], 8.5, 700, ink2))
    for i, (label, dollars) in enumerate(zip(w["turk_rows"], (HARA_MEDIAN, HARA_MEAN, REQUESTER_MEAN))):
        y = 37 + i * 14
        parts += [_t(8, y + 7, label, 8, 500, ink), _rect(_dollar_x(0), y, dollars * 13.5, 8, ink2 if i < 2 else ink3,
                                                         rx=1),
                  _t(_dollar_x(dollars) + 4, y + 7, _num(dollars, 2, lang), 8, 700 if i < 2 else 500, ink)]
    parts.append(_t(8, 88, w["sama"], 8.5, 700, ink2))
    low, high = KENYA_PAY
    parts += [_t(8, 102, w["sama_rows"][0], 8, 500, ink), _rect(_dollar_x(0), 95, low * 13.5, 8, ink2, rx=1),
              _rect(_dollar_x(low), 95, (high - low) * 13.5, 8, "var(--ea-inset)", ink2, rx=1),
              _t(_dollar_x(high) + 4, 102, w["range"].format(a=_num(low, 2, lang), b=_num(high, 2, lang)), 8, 700,
                 ink),
              _t(8, 116, w["sama_rows"][1], 8, 500, ink), _rect(_dollar_x(0), 109, SAMA_RATE * 13.5, 8, ink3, rx=1),
              _t(_dollar_x(SAMA_RATE) + 4, 116, _num(SAMA_RATE, 2, lang), 8, 500, ink)]
    parts += [_line(_dollar_x(0), 122, _dollar_x(13), 122, ink3, 0.8),
              _t(8, 132, w["axis"], 8, 500, ink3)]
    parts += [_t(_dollar_x(d), 132, str(d), 8, 500, ink3, "middle") for d in (0, 5, 10)]
    parts += [_line(8, 142, 322, 142, ink3, 0.6), _t(8, 158, w["ilo"], 8.5, 700, ink2),
              _rect(8, 166, 60 * 3, 10, "var(--ea-inset)", ink3, rx=1),
              _rect(8 + 60 * 3, 166, ILO_UNPAID * 3, 10, "none", ink2, "2 1.5", rx=1),
              _t(8 + 30 * 3, 188, w["paid"], 8, 500, ink2, "middle"),
              _t(8 + (60 + ILO_UNPAID / 2) * 3, 188, w["unpaid"], 8, 700, ink, "middle"),
              _t(8, 202, w["what"], 8, 500, ink3), _t(8, 220, w["rejected"], 8.5, 700, ink)]
    parts += [_t(8, 238, w["source"][0], 8, 500, ink3), _t(8, 249, w["source"][1], 8, 500, ink3)]
    return _svg(258, w["alt"], parts)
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
        "yours": {"hourly": "your hourly", "with_unpaid": "your with_unpaid", "share_below": "your share_below"},
        "alt": {"hourly": "The tasks of three made-up workers as bars by their time, with the rejected tasks dashed, "
                          "and the pay per hour of each worker as your hourly gives it: {rows}.",
                "with_unpaid": "A made-up worker who earns 3.60 dollars in two paid hours, with 0 to 40 unpaid minutes "
                               "for every paid hour, and the pay per hour of all the working time as your with_unpaid "
                               "gives it: {rows}.",
                "share_below": "The made-up pay per hour of 25 workers as stacked marks, and the share below three "
                               "minimum wages as your share_below gives it: {rows}."},
        "hourly": {
            "title": "Your hourly, for three workers",
            "intro": "The tasks of three made-up workers, each as a bar split by the time of each task; a dashed task "
                     "was rejected and paid nothing. Next to it: the pay per hour, as your `hourly` and the course "
                     "give it.",
            "none": "No picture yet: once your function gives a number for a worker, the values appear here.",
            "right": "Right: worker A earns 1.80 dollars an hour, worker B 1.40 and worker C 1.97, rejected tasks "
                     "included. All three are far below 7.25 dollars. Which worker loses most to a rejected task?",
            "minutes": "Your values are 60 times too small: you divide the seconds by 60, so you get the pay per "
                       "minute. How many seconds does an hour have?",
            "seconds": "Your values are tiny: `hours` holds seconds, so you get the pay per second. What turns seconds "
                       "into hours?",
            "tasks": "Your values are the pay per task: `len(tasks)` counts the tasks. Which number of a task says how "
                     "long it took?",
            "paid": "Your values are too high: you leave out the time of the rejected tasks. Did a rejected task take "
                    "no time?",
            "off": "Some values differ from the course's. Does `hours` add up the `seconds` of every task, divided by "
                   "3600?",
            "elsewhere": "Right for these workers, but not for every case of the check. Does your function look at the "
                         "tasks it gets?",
            "worker": "worker {k}",
            "time": "{m} min",
            "head": "pay per hour",
            "mine": "yours",
            "course": "course",
            "rule": "Bar: the tasks by their time; dashed: rejected, so unpaid.",
            "count": "{n} of 3 workers right",
        },
        "with_unpaid": {
            "title": "Your with_unpaid, for five amounts of unpaid time",
            "intro": "A made-up worker earns 3.60 dollars in two paid hours. Each row adds unpaid minutes for every "
                     "paid hour, such as the time to look for tasks. The bar shows one paid hour, with its unpaid "
                     "minutes dashed; next to it, the pay per hour of all the working time, as your `with_unpaid` and "
                     "the course give it.",
            "none": "No picture yet: once your function gives a number for a row, the values appear here.",
            "right": "Right: without unpaid time, the worker earns 1.80 dollars an hour; with the 20 unpaid minutes "
                     "for every paid hour that the ILO found, 1.35; and with 40, 1.08. Who pays for that time?",
            "minutes": "Your values are far too low: you add the unpaid minutes to the hours as if they were hours. "
                       "How many hours are 20 minutes?",
            "only": "Your values are too high, and the row without unpaid time stops with an error: `total` holds "
                    "only the unpaid time. Does the paid time count too?",
            "less": "Your values go up with the unpaid time: you take the unpaid minutes off the paid time. Does "
                    "unpaid work add time or take it away?",
            "once": "Your values are too high: you add the unpaid minutes of one hour, and the worker had two paid "
                    "hours. Do the unpaid minutes come with every paid hour?",
            "off": "Some values differ from the course's. Does `total` hold the paid `hours` plus `unpaid` minutes "
                   "for every paid hour, in hours?",
            "elsewhere": "Right for these rows, but not for every case of the check. Does your function look at the "
                         "values it gets?",
            "row": "{u} min unpaid",
            "head": "per working hour",
            "mine": "yours",
            "course": "course",
            "rule": "Bar: one paid hour of 60 minutes; dashed: the unpaid minutes.",
            "count": "{n} of 5 rows right",
        },
        "share_below": {
            "title": "Your share_below, at three minimum wages",
            "intro": "The made-up pay per hour of 25 workers, one mark each, stacked where two marks would touch. "
                     "Under it: the share of the workers below three minimum wages, as your `share_below` and "
                     "the course give it.",
            "none": "No picture yet: once your function gives a number for a minimum wage, the values appear here.",
            "right": "Right: 0.56 of the workers earn less than 2 dollars an hour, 0.8 less than 6, and 0.96 less "
                     "than 7.25, the federal minimum wage of the United States. What would it take to lift them?",
            "above": "Your values are the share at or above the minimum, the workers who earn enough. Which workers "
                     "earn too little?",
            "all": "Your values are all 1: you keep every wage. Which test after `if` keeps only the low wages?",
            "fixed": "Your values are the same for every minimum: you compare with `7.25`. Which name holds the "
                     "minimum?",
            "edge": "Your value below 6 is a little too high: the worker who earns exactly 6 dollars counts as below 6 "
                    "for you. Is a wage right at the minimum below it?",
            "off": "Some values differ from the course's. Does `low` hold each `wage` that is below `minimum`?",
            "elsewhere": "Right for these minimum wages, but not for every case of the check. Does your function look "
                         "at the wages it gets?",
            "axis": "dollars an hour",
            "limit": "below {m}",
            "head": "share of the workers",
            "mine": "yours",
            "course": "course",
            "rule": "Mark: one worker; line: a minimum wage.",
            "count": "{n} of 3 minimum wages right",
        },
    },
    "nl": {
        "yours": {"hourly": "jouw hourly", "with_unpaid": "jouw with_unpaid", "share_below": "jouw share_below"},
        "alt": {"hourly": "De taken van drie verzonnen werkers als balken naar de duur, met de afgewezen taken "
                          "gestreept, en het loon per uur van elke werker volgens jouw hourly: {rows}.",
                "with_unpaid": "Een verzonnen werker met 3,60 dollar voor twee betaalde uren, met 0 tot 40 onbetaalde "
                               "minuten per betaald uur, en het loon per uur over alle werktijd volgens jouw "
                               "with_unpaid: {rows}.",
                "share_below": "Het verzonnen loon per uur van 25 werkers als gestapelde tekens, en het deel onder "
                               "drie minimumlonen volgens jouw share_below: {rows}."},
        "hourly": {
            "title": "Jouw hourly, voor drie werkers",
            "intro": "De taken van drie verzonnen werkers, elk als een balk verdeeld naar de duur van elke taak; een "
                     "gestreepte taak werd afgewezen en betaalde niets. Ernaast: het loon per uur, volgens jouw "
                     "`hourly` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een werker, verschijnen de waarden "
                    "hier.",
            "right": "Goed: werker A verdient 1,80 dollar per uur, werker B 1,40 en werker C 1,97, met de afgewezen "
                     "taken erbij. Alle drie zitten ver onder 7,25 dollar. Bij welke werker kost een afgewezen "
                     "taak het meeste loon per uur?",
            "minutes": "Je waarden zijn 60 keer te klein: je deelt de seconden door 60, en zo krijg je het loon per "
                       "minuut. Hoeveel seconden heeft een uur?",
            "seconds": "Je waarden zijn heel klein: `hours` bevat seconden, en zo krijg je het loon per seconde. Hoe "
                       "maak je van seconden uren?",
            "tasks": "Je waarden zijn het loon per taak: `len(tasks)` telt de taken. Welk getal van een taak zegt hoe "
                     "lang de taak duurde?",
            "paid": "Je waarden zijn te hoog: je laat de tijd van de afgewezen taken weg. Kostte een afgewezen taak "
                    "geen tijd?",
            "off": "Sommige waarden verschillen van de waarden van de course. Telt `hours` de `seconds` van elke "
                   "taak op, gedeeld door 3600?",
            "elsewhere": "Goed voor deze werkers, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "taken die de functie krijgt?",
            "worker": "werker {k}",
            "time": "{m} min",
            "head": "loon per uur",
            "mine": "jouw",
            "course": "course",
            "rule": "Balk: de taken naar de duur; gestreept: afgewezen, dus onbetaald.",
            "count": "{n} van de 3 werkers goed",
        },
        "with_unpaid": {
            "title": "Jouw with_unpaid, voor vijf hoeveelheden onbetaalde tijd",
            "intro": "Een verzonnen werker verdient 3,60 dollar in twee betaalde uren. Elke rij voegt onbetaalde "
                     "minuten toe per betaald uur, zoals de tijd om taken te zoeken. De balk toont één betaald uur, met "
                     "de onbetaalde minuten gestreept; ernaast het loon per uur over alle werktijd, volgens jouw "
                     "`with_unpaid` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een rij, verschijnen de waarden hier.",
            "right": "Goed: zonder onbetaalde tijd verdient de werker 1,80 dollar per uur; met de 20 onbetaalde "
                     "minuten per betaald uur van de ILO 1,35; en met 40 minuten 1,08. Wie betaalt deze tijd?",
            "minutes": "Je waarden zijn veel te klein: je telt de onbetaalde minuten bij de uren op alsof het uren "
                       "zijn. Hoeveel uur is 20 minuten?",
            "only": "Je waarden zijn te hoog, en de rij zonder onbetaalde tijd stopt met een fout: `total` bevat "
                    "alleen de onbetaalde tijd. Telt de betaalde tijd ook mee?",
            "less": "Je waarden stijgen met de onbetaalde tijd: je haalt de onbetaalde minuten van de betaalde tijd "
                    "af. Komt er door onbetaald werk tijd bij, of gaat er tijd af?",
            "once": "Je waarden zijn te hoog: je telt de onbetaalde minuten van één uur op, en de werker had twee "
                    "betaalde uren. Komen de onbetaalde minuten bij elk betaald uur?",
            "off": "Sommige waarden verschillen van de waarden van de course. Bevat `total` de betaalde `hours` plus "
                   "`unpaid` minuten per betaald uur, in uren?",
            "elsewhere": "Goed voor deze rijen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "row": "{u} min onbetaald",
            "head": "per werkuur",
            "mine": "jouw",
            "course": "course",
            "rule": "Balk: één betaald uur van 60 minuten; gestreept: de onbetaalde minuten.",
            "count": "{n} van de 5 rijen goed",
        },
        "share_below": {
            "title": "Jouw share_below, bij drie minimumlonen",
            "intro": "Het verzonnen loon per uur van 25 werkers, één teken per werker, gestapeld waar twee tekens "
                     "elkaar zouden raken. Daaronder: het deel van de werkers onder drie minimumlonen, volgens "
                     "jouw `share_below` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een minimumloon, verschijnen de "
                    "waarden hier.",
            "right": "Goed: 0,56 van de werkers verdient minder dan 2 dollar per uur, 0,8 minder dan 6, en 0,96 "
                     "minder dan 7,25, het federale minimumloon van de Verenigde Staten. Wat is er nodig om deze "
                     "werkers erboven te krijgen?",
            "above": "Je waarden zijn het deel op of boven het minimum, de werkers die genoeg verdienen. Welke werkers "
                     "verdienen te weinig?",
            "all": "Je waarden zijn allemaal 1: je houdt elk loon over. Welke test na `if` houdt alleen de lage lonen "
                   "over?",
            "fixed": "Je waarden zijn bij elk minimum hetzelfde: je vergelijkt met `7.25`. Welke naam bevat het "
                     "minimum?",
            "edge": "Je waarde onder 6 is iets te hoog: de werker met precies 6 dollar per uur telt voor jou als onder "
                    "6. Ligt een loon precies op het minimum eronder?",
            "off": "Sommige waarden verschillen van de waarden van de course. Bevat `low` elk `wage` onder `minimum`?",
            "elsewhere": "Goed voor deze minimumlonen, alleen niet voor elk geval van de check. Kijkt je functie naar "
                         "de lonen die de functie krijgt?",
            "axis": "dollar per uur",
            "limit": "onder {m}",
            "head": "deel van de werkers",
            "mine": "jouw",
            "course": "course",
            "rule": "Teken: één werker; lijn: een minimumloon.",
            "count": "{n} van de 3 minimumlonen goed",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _same_values(a, b) -> bool:
    """The same value, the way the check compares: 9 and 9.0 are the same, and so are two lists of the same pairs."""
    return check.same_value(a, b)


def _plain_value(v):
    """A value as plain Python: a float rounded to four decimals and a whole float as a whole number, so that
    6.000000000000001 and -0.0 show as 6 and 0, in lists and dicts too."""
    if isinstance(v, list):
        return [_plain_value(x) for x in v]
    if isinstance(v, dict):
        return {k: _plain_value(x) for k, x in v.items()}
    if isinstance(v, float) and math.isfinite(v):
        v = round(v, 4) + 0.0
        return int(v) if v.is_integer() else v
    return v


def _shown(v):
    """{got} and {want} in a message, with their own backticks, as Python writes the value, with each float rounded to
    four decimals and a whole float as a whole number."""
    return f"`{_written(_plain_value(v))}`"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same_values(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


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


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _foot(w, parts: list, y: float, right_: int, off: bool, key: str = "count") -> float:
    """A line and the count of what is right; gives the height of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w[key].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    return y + 22


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture."""
    names = {"hourly": hourly, "with_unpaid": with_unpaid, "share_below": share_below}
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _rows(fn, cases: list):
    """fn on each case within one time limit: None for a case where fn stops with an error, _STOPPED when fn runs out
    of time."""
    def make_():
        out = []
        for case in cases:
            try:
                out.append(fn(*copy.deepcopy(case)))
            except check.Timeout:
                raise
            except Exception:   # noqa: BLE001   the check says what went wrong
                out.append(None)
        return out
    return _call(make_)


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _decimal(v, lang: str) -> str:
    """A value of the learner's in a small cell: a number with two decimals as the text writes it, a dash where the
    function stopped, anything else as Python writes it, cut short."""
    if v is None:
        return "–"
    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and abs(v) < 1e6:
        return _num(v, 2, lang)
    return _cut(_written(v), 7)


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _note_of(seen, w, got, off: bool, fn, course, variants: dict) -> str:
    """The note under a picture: the known mistake that gives the learner's values, right, or right here only."""
    if off:
        return _note(w[_pick(got, variants)], _LOSS_UI)
    if _elsewhere(seen, fn, course):
        return _note(w["elsewhere"], _LOSS_UI)
    return _note(w["right"])


def _short(x, lang: str) -> str:
    """A minimum wage as the text writes it: 2, 6 and 7.25, with a comma in Dutch."""
    text_ = f"{x:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _task_bar(parts: list, x: float, y: float, width: float, tasks: list) -> None:
    """The tasks of one worker as a bar split by the time of each task: a paid task filled, a rejected task dashed."""
    ink3 = _COLORS[4]
    total = sum(seconds for pay, seconds in tasks)
    for pay, seconds in tasks:
        part = width * seconds / total
        if pay > 0:
            parts.append(_rect(x, y, part, 10, "var(--ea-inset)", ink3, rx=1))
        else:
            parts.append(_rect(x, y, part, 10, "none", ink3, "2 1.5", rx=1))
        x += part


def hourly_picture(seen) -> str:
    """The tasks of three made-up workers as bars split by time, and the pay per hour of each, the learner's blue where
    it is the course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["hourly"]
    fn = _fn(seen)
    cases = [(tasks,) for tasks in WORKERS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(222, 28, w["head"], 8, 500, ink3, "end"), _t(256, 28, w["mine"], 8, 500, ink3, "middle"),
             _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (tasks, v) in enumerate(zip(WORKERS, got)):
        y = 36 + i * 20
        want = hourly(tasks)
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["worker"].format(k="ABC"[i])
        minutes = round(sum(seconds for pay, seconds in tasks) / 60)
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink))
        _task_bar(parts, 56, y, 130, tasks)
        parts.append(_t(190, y + 8.5, w["time"].format(m=minutes), 8, 500, ink3))
        parts += _number_cell(236, y, _decimal(v, lang), good, 40.0)
        parts.append(_t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 36 + len(WORKERS) * 20 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(WORKERS)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "hourly"), cases)
                for key, code in (("minutes", _HO_MINUTES), ("seconds", _HO_SECONDS), ("tasks", _HO_COUNT),
                                  ("paid", _HO_PAID))}
    note_ = _note_of(seen, w, got, off, fn, hourly, variants)
    return _figure("hourly", lang, parts, height, off, alt_rows, note_)


UNPAID = (0, 10, 20, 30, 40)
SESSION = (3.6, 2)   # dollars earned, in paid hours


def with_unpaid_picture(seen) -> str:
    """One paid hour with 0 to 40 unpaid minutes, and the pay per hour of all the working time, the learner's blue
    where it is the course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["with_unpaid"]
    fn = _fn(seen)
    cases = [(*SESSION, unpaid) for unpaid in UNPAID]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(222, 28, w["head"], 8, 500, ink3, "end"), _t(256, 28, w["mine"], 8, 500, ink3, "middle"),
             _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (case, v) in enumerate(zip(cases, got)):
        y = 36 + i * 18
        unpaid = case[2]
        want = with_unpaid(*case)
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["row"].format(u=unpaid)
        parts += [_t(8, y + 8.5, label, 8.5, 500, ink), _rect(86, y, 60 * 1.2, 10, "var(--ea-inset)", ink3, rx=1)]
        if unpaid:
            parts.append(_rect(86 + 60 * 1.2, y, unpaid * 1.2, 10, "none", ink3, "2 1.5", rx=1))
        parts += _number_cell(236, y, _decimal(v, lang), good, 40.0)
        parts.append(_t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 36 + len(UNPAID) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(UNPAID)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "with_unpaid"), cases)
                for key, code in (("minutes", _WU_MINUTES), ("only", _WU_ONLY), ("less", _WU_LESS),
                                  ("once", _WU_ONCE))}
    note_ = _note_of(seen, w, got, off, fn, with_unpaid, variants)
    return _figure("with_unpaid", lang, parts, height, off, alt_rows, note_)


MINIMUMS = (2, 6, 7.25)


def _wage_x(wage: float) -> float:
    """Where a pay per hour from 0 to 14 dollars sits on the line of the picture of share_below."""
    return 62 + wage * 18


def _stacked(wages: list) -> list:
    """For each wage, from low to high, its level in the stack: a mark goes on the lowest level where it does not
    touch a mark."""
    levels, out = [], []
    for wage in sorted(wages):
        x = _wage_x(wage)
        level = 0
        while level < len(levels) and x - levels[level] < 7:
            level += 1
        if level == len(levels):
            levels.append(x)
        else:
            levels[level] = x
        out.append((x, level))
    return out


def share_below_picture(seen) -> str:
    """The 25 made-up wages as stacked marks, and for three minimum wages the share of the workers below it, the
    learner's blue where it is the course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["share_below"]
    fn = _fn(seen)
    cases = [(WAGES, minimum) for minimum in MINIMUMS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = []
    for minimum in MINIMUMS:
        parts += [_line(_wage_x(minimum), 30, _wage_x(minimum), 72, ink3, 0.6),
                  _t(_wage_x(minimum), 27, _short(minimum, lang), 8, 500, ink2, "middle")]
    for x, level in _stacked(WAGES):
        parts.append(_rect(x - 2.5, 64 - level * 6, 5, 5, ink2, rx=1))
    parts.append(_line(_wage_x(0), 72, _wage_x(14), 72, ink3, 0.8))
    parts += [_t(_wage_x(d), 82, str(d), 8, 500, ink3, "middle") for d in (0, 4, 8, 12)]
    parts.append(_t(322, 94, w["axis"], 8, 500, ink3, "end"))
    parts += [_t(8, 112, w["head"], 8, 500, ink3), _t(256, 112, w["mine"], 8, 500, ink3, "middle"),
              _t(322, 112, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (minimum, v) in enumerate(zip(MINIMUMS, got)):
        y = 118 + i * 16
        want = share_below(WAGES, minimum)
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["limit"].format(m=_short(minimum, lang))
        parts += [_t(8, y + 8.5, label, 8.5, 500, ink), _rect(84, y + 2, 120, 7, "none", ink3, rx=1),
                  _rect(84, y + 2, max(120 * want, 0.6), 7, ink3, rx=1)]
        parts += _number_cell(236, y, _decimal(v, lang), good, 40.0)
        parts.append(_t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 118 + len(MINIMUMS) * 16 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(MINIMUMS)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "share_below"), cases)
                for key, code in (("above", _SB_ABOVE), ("all", _SB_ALL), ("fixed", _SB_FIXED), ("edge", _SB_EDGE))}
    note_ = _note_of(seen, w, got, off, fn, share_below, variants)
    return _figure("share_below", lang, parts, height, off, alt_rows, note_)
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


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}
def _ho(fill: str) -> str:
    return ("def hourly(tasks):\n    earned = sum(pay for pay, seconds in tasks)\n"
            f"    hours = {fill}\n    return earned / hours\n")


_HO_START = _ho("...")
_HO = _ho("sum(seconds for pay, seconds in tasks) / 3600")
_HO_MINUTES = _ho("sum(seconds for pay, seconds in tasks) / 60")      # minutes in place of hours
_HO_SECONDS = _ho("sum(seconds for pay, seconds in tasks)")           # seconds in place of hours
_HO_COUNT = _ho("len(tasks)")                                         # the number of tasks in place of the hours
_HO_PAID = _ho("sum(seconds for pay, seconds in tasks if pay > 0) / 3600")   # almost: rejected tasks left out


def _wu(fill: str) -> str:
    return f"def with_unpaid(earned, hours, unpaid):\n    total = {fill}\n    return earned / total\n"


_WU_START = _wu("...")
_WU = _wu("hours * (60 + unpaid) / 60")
_WU_MINUTES = _wu("hours + unpaid")                  # the unpaid minutes added as hours
_WU_ONLY = _wu("hours * unpaid / 60")                # only the unpaid time
_WU_LESS = _wu("hours * (60 - unpaid) / 60")         # the unpaid minutes taken off the paid time
_WU_ONCE = _wu("hours + unpaid / 60")                # almost: the unpaid minutes of one hour, whatever the hours


def _sb(fill: str) -> str:
    return f"def share_below(wages, minimum):\n    low = [{fill}]\n    return len(low) / len(wages)\n"


_SB_START = _sb("...")
_SB = _sb("wage for wage in wages if wage < minimum")
_SB_ABOVE = _sb("wage for wage in wages if wage >= minimum")    # the workers at or above the minimum
_SB_ALL = _sb("wage for wage in wages")                         # every worker
_SB_FIXED = _sb("wage for wage in wages if wage < 7.25")        # the minimum wage of the United States, always
_SB_EDGE = _sb("wage for wage in wages if wage <= minimum")     # almost: a wage right at the minimum counts as below


def _named(value) -> Named:
    """A list made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_TASKS = Named(TASKS, "C.TASKS")
_WAGES = Named(WAGES, "C.WAGES")
_HO_HIDDEN = [(_TASKS,), (_named([[0.0, 600], [0.5, 600]]),), (_named([[1.0, 3600]]),), (_named([[0.03, 45]]),),
              (_named([[0.25, 900], [0.25, 900], [0.0, 900]]),), (_named([[2.0, 5400]]),),
              (_named([[0.1, 60], [0.0, 30], [0.05, 30]]),)]
_WU_HIDDEN = [(3.6, 2, 20), (4.0, 2, 0), (1.0, 0.5, 30), (5.0, 4, 15), (2.0, 1, 0), (1.8, 3, 40), (10.0, 0.25, 60)]
_SB_HIDDEN = [(_WAGES, 6.9), (_WAGES, 2), (_WAGES, 0.4), (_WAGES, 20), (_named([5.0]), 5.0),
              (_named([2.0, 1.0, 3.0, 1.0]), 2.5), (_named([0.5, 9.0]), 1)]

EXERCISES = {
    "hourly": FunctionBox(
        name="hourly",
        function="hourly",
        start=_HO_START,
        solution=_HO,
        visible=[(_named([[0.5, 1800], [0.25, 900]]),), (_named([[0.1, 120], [0.2, 240], [0.3, 360]]),)],
        hidden=_HO_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=hourly_picture,
        mistakes=[
            Mistake("minutes", wrong=_HO_MINUTES,
                    en="`{call}` gives {got}, and it should give {want}: you divide the seconds by 60, which gives "
                       "minutes, so you get the pay per minute. How many seconds does an hour have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt de seconden door 60, en dat geeft "
                       "minuten, en zo krijg je het loon per minuut. Hoeveel seconden heeft een uur?"),
            Mistake("seconds", wrong=_HO_SECONDS,
                    en="`{call}` gives {got}, and it should give {want}: `hours` holds seconds, so you get the pay "
                       "per second. What do you divide the seconds by to get hours?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `hours` bevat seconden, en zo krijg je het "
                       "loon per seconde. Waardoor deel je de seconden om uren te krijgen?"),
            Mistake("tasks", wrong=_HO_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: `len(tasks)` counts the tasks, so you get "
                       "the pay per task. Which number of a task says how long it took?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(tasks)` telt de taken, en zo krijg je "
                       "het loon per taak. Welk getal van een taak zegt hoe lang de taak duurde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the hours that the tasks in `tasks` took together.",
                      "nl": "Vervang de `...` door de uren die de taken in `tasks` samen duurden."},
            "arguments": _args_text("tasks", {"en": "a list of tasks", "nl": "een lijst taken"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `hours` add up the `seconds` of "
                            "every task and turn them into hours?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt `hours` de `seconds` van elke taak "
                            "op en maak je er uren van?"},
            "almost": {"en": "Right for the cases the check shows first, where every task was paid. But `{call}` "
                             "gives {got}, and it should give {want}. A rejected task pays nothing: did it take no "
                             "time?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin elke taak betaald werd. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Een afgewezen taak betaalt niets: kostte de "
                             "taak dan geen tijd?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the three made-up workers earn between 1.40 "
                              "and 1.97 dollars an hour, far below the 7.25 of the federal minimum wage. Who sets "
                              "the pay of a task?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: de drie verzonnen werkers verdienen "
                              "tussen 1,40 en 1,97 dollar per uur, ver onder de 7,25 van het federale minimumloon. Wie "
                              "bepaalt het loon van een taak?"},
        },
    ),
    "with_unpaid": FunctionBox(
        name="with_unpaid",
        function="with_unpaid",
        start=_WU_START,
        solution=_WU,
        visible=[(1.8, 1, 20), (6.0, 1, 30)],
        hidden=_WU_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=with_unpaid_picture,
        mistakes=[
            Mistake("minutes", wrong=_WU_MINUTES,
                    en="`{call}` gives {got}, and it should give {want}: you add the unpaid minutes to the hours as "
                       "if they were hours. How many hours are `unpaid` minutes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de onbetaalde minuten bij de uren op "
                       "alsof het uren zijn. Hoeveel uur is `unpaid` minuten?"),
            Mistake("only", wrong=_WU_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: `total` holds only the unpaid time. Does "
                       "the paid time count as working time too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `total` bevat alleen de onbetaalde tijd. Telt "
                       "de betaalde tijd ook als werktijd?"),
            Mistake("less", wrong=_WU_LESS,
                    en="`{call}` gives {got}, and it should give {want}: you take the unpaid minutes off the paid "
                       "time, so the worker seems to work less. Does unpaid work add time or take it away?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je haalt de onbetaalde minuten van de betaalde "
                       "tijd af, en zo lijkt de werker minder te werken. Komt er door onbetaald werk tijd bij, of "
                       "gaat er tijd af?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the working time in hours, paid and unpaid, for `hours` paid "
                            "hours with `unpaid` minutes of unpaid work for every paid hour.",
                      "nl": "Vervang de `...` door de werktijd in uren, betaald en onbetaald, voor `hours` betaalde "
                            "uren met `unpaid` minuten onbetaald werk per betaald uur."},
            "arguments": _args_text("earned, hours, unpaid", {"en": "the pay, the paid hours and the unpaid minutes",
                                                              "nl": "het loon, de betaalde uren en de onbetaalde "
                                                                    "minuten"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `total` hold the paid `hours` plus "
                            "`unpaid` minutes for every paid hour, in hours?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `total` de betaalde `hours` plus "
                            "`unpaid` minuten per betaald uur, in uren?"},
            "almost": {"en": "Right for the cases the check shows first, with one paid hour. But `{call}` gives "
                             "{got}, and it should give {want}. Do the unpaid minutes come once, or with every paid "
                             "hour?",
                       "nl": "Goed voor de eerste gevallen van de check, met één betaald uur. Alleen geeft `{call}` "
                             "{got}, en het moet {want} zijn. Komen de onbetaalde minuten één keer, of bij elk betaald "
                             "uur?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: with the 20 unpaid minutes for every paid hour "
                              "that the ILO found, 1.80 dollars an hour becomes 1.35. Who pays for the time between "
                              "tasks?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: met de 20 onbetaalde minuten per betaald "
                              "uur van de ILO wordt 1,80 dollar per uur 1,35. Wie betaalt de tijd tussen de taken?"},
        },
    ),
    "share_below": FunctionBox(
        name="share_below",
        function="share_below",
        start=_SB_START,
        solution=_SB,
        visible=[(_WAGES, 7.25), (_named([1.5, 3.0, 8.0, 2.5]), 2.8)],
        hidden=_SB_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=share_below_picture,
        mistakes=[
            Mistake("above", wrong=_SB_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: you keep the wages at or above the minimum. "
                       "Which workers earn too little?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de lonen op of boven het minimum "
                       "over. Welke werkers verdienen te weinig?"),
            Mistake("all", wrong=_SB_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you keep every wage, so the share is always "
                       "1. Which test after `if` keeps only the low wages?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt elk loon over, en zo is het deel "
                       "altijd 1. Welke test na `if` houdt alleen de lage lonen over?"),
            Mistake("fixed", wrong=_SB_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: you compare with `7.25`, the minimum wage of "
                       "the United States, and not with `minimum`. Which name holds the minimum?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt met `7.25`, het minimumloon van de "
                       "Verenigde Staten, en niet met `minimum`. Welke naam bevat het minimum?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the wages in `wages` that are below `minimum`.",
                      "nl": "Vervang de `...` door de lonen in `wages` onder `minimum`."},
            "arguments": _args_text("wages, minimum", {"en": "a list of wages and a minimum wage",
                                                       "nl": "een lijst lonen en een minimumloon"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `low` hold each `wage` that is "
                            "below `minimum`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `low` elk `wage` onder `minimum`?"},
            "almost": {"en": "Right for the cases the check shows first, where no wage lands right on the minimum. "
                             "But `{call}` gives {got}, and it should give {want}. Is a wage right at the minimum "
                             "below it?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin geen loon precies op het minimum "
                             "valt. Alleen geeft `{call}` {got}, en het moet {want} zijn. Ligt een loon precies op het "
                             "minimum eronder?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: 24 of the 25 made-up workers earn less than "
                              "7.25 dollars an hour, and 14 less than 2. What would a fair price for a task take?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: 24 van de 25 verzonnen werkers verdienen "
                              "minder dan 7,25 dollar per uur, en 14 minder dan 2. Wat is er nodig voor een "
                              "redelijke prijs voor een taak?"},
        },
    ),
}

REQUIRED = ["hourly", "with_unpaid", "share_below", "fair"]

CASES = [
    ("hourly", _HO_START, "empty", None),
    ("hourly", "", "empty", None),
    ("hourly", _HO, "correct", None),
    ("hourly", _ho("sum(s for p, s in tasks) / 3600"), "correct", None),
    ("hourly", _ho("sum(task[1] for task in tasks) / 60 / 60"), "correct", None),
    ("hourly", _ho("sum([seconds for pay, seconds in tasks]) / 3600"), "correct", None),
    ("hourly", _HO_MINUTES, "wrong", "minutes"),
    ("hourly", _HO_SECONDS, "wrong", "seconds"),
    ("hourly", _HO_COUNT, "wrong", "tasks"),
    ("hourly", _HO_PAID, "almost", None),
    ("hourly", _ho("sum(seconds for pay, seconds in tasks) / 3000"), "wrong", None),
    ("hourly", _ho("sum(seconds for pay, seconds in tasks) /"), "error", None),
    ("hourly", _HO.replace("def hourly(tasks):", "def hourly():"), "error", "arguments"),
    ("hourly", _HO.replace("    return earned / hours\n", "    answer = earned / hours\n"), "wrong", "no-return"),
    ("hourly", _HO.replace("    return earned / hours\n", "    print(earned / hours)\n"), "wrong", "prints"),
    ("hourly", _HO + "    more = ...\n", "wrong", "dots-left"),
    ("hourly", "x = 1\n", "wrong", "no-function"),
    ("with_unpaid", _WU_START, "empty", None),
    ("with_unpaid", "", "empty", None),
    ("with_unpaid", _WU, "correct", None),
    ("with_unpaid", _wu("hours + hours * unpaid / 60"), "correct", None),
    ("with_unpaid", _wu("(60 * hours + unpaid * hours) / 60"), "correct", None),
    ("with_unpaid", _wu("hours * (1 + unpaid / 60)"), "correct", None),
    ("with_unpaid", _WU_MINUTES, "wrong", "minutes"),
    ("with_unpaid", _WU_ONLY, "wrong", "only"),
    ("with_unpaid", _WU_LESS, "wrong", "less"),
    ("with_unpaid", _WU_ONCE, "almost", None),
    ("with_unpaid", _wu("hours * (60 + 20) / 60"), "wrong", None),
    ("with_unpaid", _wu("hours * (60 + unpaid) /"), "error", None),
    ("with_unpaid", _WU.replace("def with_unpaid(earned, hours, unpaid):", "def with_unpaid(earned, hours):"),
     "error", "arguments"),
    ("with_unpaid", _WU.replace("    return earned / total\n", "    answer = earned / total\n"), "wrong",
     "no-return"),
    ("with_unpaid", _WU.replace("    return earned / total\n", "    print(earned / total)\n"), "wrong", "prints"),
    ("with_unpaid", _WU + "    more = ...\n", "wrong", "dots-left"),
    ("with_unpaid", "x = 1\n", "wrong", "no-function"),
    ("share_below", _SB_START, "empty", None),
    ("share_below", "", "empty", None),
    ("share_below", _SB, "correct", None),
    ("share_below", _sb("w for w in wages if minimum > w"), "correct", None),
    ("share_below", _sb("wage for wage in wages if not wage >= minimum"), "correct", None),
    ("share_below", _SB_ABOVE, "wrong", "above"),
    ("share_below", _SB_ALL, "wrong", "all"),
    ("share_below", _SB_FIXED, "wrong", "fixed"),
    ("share_below", _SB_EDGE, "almost", None),
    ("share_below", _sb("wage for wage in wages if wage < minimum - 1"), "wrong", None),
    ("share_below", _sb("wage for wage in wages if wage <"), "error", None),
    ("share_below", _SB.replace("def share_below(wages, minimum):", "def share_below(wages):"), "error",
     "arguments"),
    ("share_below", _SB.replace("    return len(low) / len(wages)\n", "    answer = len(low) / len(wages)\n"),
     "wrong", "no-return"),
    ("share_below", _SB.replace("    return len(low) / len(wages)\n", "    print(len(low) / len(wages))\n"),
     "wrong", "prints"),
    ("share_below", _SB + "    more = ...\n", "wrong", "dots-left"),
    ("share_below", "x = 1\n", "wrong", "no-function"),
]
