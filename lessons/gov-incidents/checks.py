# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-incidents: count gives the number of reports in each group of one column of a small
incident registry; deadline gives the most days a provider of a high-risk AI system has to report a serious incident
of one kind under the AI Act; by_source gives the number of reports of one source in each year.

Sources, read on 3 December 2026.
- Sean McGregor (XPRIZE Foundation), When AI Systems Fail: Introducing the AI Incident Database, Partnership on AI,
  18 November 2020, https://partnershiponai.org/aiincidentdatabase/: the database "is inspired by, and combines the
  strengths of, similar databases in aviation and computer security."; "Avoiding repeated AI failures requires making
  past failures known."
  Sean McGregor, Preventing Repeated Real World AI Failures by Cataloging Incidents: The AI Incident Database,
  arXiv:2011.08512, 17 November 2020, https://arxiv.org/abs/2011.08512: "Intelligent systems currently cause real
  world harms without a collective memory of their failings."
- AI Incident Database, https://incidentdatabase.ai: the database "is dedicated to indexing the collective history of
  harms or near harms"; the highest number on 3 December 2026 was Incident 1858, of 2 December 2026. About page,
  https://incidentdatabase.ai/about/: "a project of the Responsible AI Collaborative"; "When in doubt of whether an
  event qualifies as an incident, please submit it!". Editors' Guide, version 2 of 1 October 2026,
  https://incidentdatabase.ai/editors-guide/: an incident is "An alleged harm or near harm event to people, property,
  or the environment where an AI system is implicated." Incident 4, https://incidentdatabase.ai/cite/4/: the
  Uber test vehicle in Tempe, Arizona, 18 March 2018.
- NTSB, Collision Between Vehicle Controlled by Developmental Automated Driving System and Pedestrian, Tempe, Arizona,
  March 18, 2018, report HAR-19/03, adopted 19 November 2019,
  https://ntsb.gov/investigations/accidentreports/reports/har1903.pdf, and
  https://www.ntsb.gov/investigations/Pages/HWY18MH010.aspx: "The ADS detected the pedestrian 5.6 seconds before
  impact."; the probable cause was the failure of the operator to monitor the road; contributing were Uber Advanced
  Technologies Group's "inadequate safety risk assessment procedures" and its "inadequate safety culture".
- OECD.AI, AI Incidents and Hazards Monitor, https://www.oecd.ai/en/incidents, and its methodology,
  https://oecd.ai/en/incidents-methodology: "The AIM detects AI incidents and hazards from reputable international news
  outlets."; language models sort news items into incidents, hazards and unrelated events; "the AIM detects on average
  30 incidents and hazards per day"; "these incidents and hazards only represent a subset of all AI incidents and
  hazards worldwide". Launched 14 November 2023, https://oecd.ai/en/wonk/incidents-monitor-aim.
  OECD.AI, Defining AI incidents and related terms, 17 May 2024,
  https://oecd.ai/en/wonk/defining-ai-incidents-and-hazards (paper of 5 May 2024,
  https://www.oecd.org/en/publications/2024/05/defining-ai-incidents-and-related-terms_88d089ec.html): an AI incident
  is an event where an AI system "directly or indirectly leads to any of the following harms:" to health, to critical
  infrastructure, to human rights or obligations under the law, to property, communities or the environment; a hazard
  "could plausibly lead to an AI incident".
- Stanford HAI, The 2025 AI Index Report: state of AI in 10 charts, 7 April 2025,
  https://hai.stanford.edu/news/ai-index-2025-state-of-ai-in-10-charts: "the number of AI-related incidents rose to 233
  in 2024—a record high and a 56.4% increase over 2023."; "While this isn't comprehensive, it does show a staggering
  increase in issues."
  Stanford HAI, AI Index Report 2026, chapter 3, Responsible AI,
  https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_3_responsible_ai.pdf: "Documented AI incidents
  continued to rise, with the AI Incident Database recording 362 in 2025, up from 233 in 2024."; the coverage is
  "skewed toward English-language media and high-visibility incidents"; "Less accessible regions may be
  underrepresented."; "The number of AI incidents is continually updated, including for previous years."
- Harry Booth, TIME, 19 January 2026, https://time.com/7346091/ai-harm-risk/: Daniel Atherton, an editor of the AI
  Incident Database: "the rise in AI incidents is, in part, a reflection of increased media scrutiny of the
  technology"; "Only a subset of real-world incidents are covered by journalists".
- AI Act, Regulation (EU) 2024/1689, consolidated text of 27 July 2026 (CELEX 02024R1689-20260727), through
  https://artificialintelligenceact.eu and https://www.springlex.eu/en/packages/ai-act/ai-act-regulation/.
  Article 3(49), https://artificialintelligenceact.eu/article/3/: "'serious incident' means an incident or
  malfunctioning of an AI system that directly or indirectly leads to" (a) the death of a person, or serious harm to a
  person's health; (b) a serious and irreversible disruption of critical infrastructure; (c) the infringement of
  obligations under Union law intended to protect fundamental rights; (d) serious harm to property or the environment.
  Article 72, https://artificialintelligenceact.eu/article/72/: "Providers shall establish and document a post-market
  monitoring system in a manner that is proportionate"; it "shall actively and systematically collect, document and
  analyse relevant" data; "The post-market monitoring plan shall be part of the technical documentation referred to in
  Annex IV."; since Regulation (EU) 2026/1744 the Commission gives guidance with a template for the plan "by 2
  September 2027".
  Article 73, https://artificialintelligenceact.eu/article/73/: "Providers of high-risk AI systems placed on the Union
  market shall report any serious incident" "to the market surveillance authorities of the Member States where that
  incident occurred."; "immediately after the provider has established a causal link" or a reasonable likelihood of
  one, "not later than 15 days after the provider or, where applicable, the deployer, becomes aware of the serious
  incident."; for a widespread infringement or a serious incident of Article 3(49)(b), "not later than two days
  after"; for a death, "not later than 10 days after the date"; "an initial report that is incomplete, followed by a
  complete report." is allowed. Article 3(61): a "'widespread infringement' means any act or omission contrary to
  Union law" protecting the interest of individuals that harms or is likely to harm "the collective interests of
  individuals residing in at least two Member States" other than the one where it took place, or that occurs at the
  same time, by the same operator, "in at least three Member States". The Commission put out draft guidance and a reporting template for comment on 26
  September 2025,
  https://digital-strategy.ec.europa.eu/en/consultations/ai-act-commission-issues-draft-guidance-and-reporting-template-serious-ai-incidents-and-seeks.
  Article 55(1)(c), https://artificialintelligenceact.eu/article/55/: providers of general-purpose AI models with
  systemic risk "keep track of, document, and report, without undue delay, to the AI Office" relevant information
  about serious incidents.
  Article 113 as changed by Regulation (EU) 2026/1744 (in force 27 July 2026),
  https://artificialintelligenceact.eu/article/113/: the rules for high-risk AI systems of Annex III apply from "2
  December 2027", those of Annex I from "2 August 2028".

The registry, its 80 reports, its sources and its sectors are made up by the course; its shape follows the AI Incident
Database, in which reports from the news make up a large part. Not legal advice. The pictures show the learner's
values with html.escape.
"""
import ast
import copy
import html
import math

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-incidents"
LANGS = ("en", "nl")

YEARS = list(range(2019, 2026))
SOURCES = ["news", "company", "user"]
SECTORS = ["transport", "health", "finance", "public sector", "media"]
# how many reports each source sent to the made-up registry in each year
COUNTS = {
    "news": [1, 1, 2, 3, 6, 11, 16],
    "company": [2, 2, 3, 3, 3, 4, 4],
    "user": [0, 1, 1, 2, 3, 5, 7],
}


def _reports() -> pd.DataFrame:
    """The made-up registry: one row per report, by year and then by source, with a sector that comes round in turn."""
    rows = []
    for k, year in enumerate(YEARS):
        for source in SOURCES:
            rows += [(year, source)] * COUNTS[source][k]
    df = pd.DataFrame(rows, columns=["year", "source"])
    df["sector"] = [SECTORS[i % len(SECTORS)] for i in range(len(df))]
    return df[["year", "sector", "source"]]


REPORTS = _reports()
# the kinds of serious incident in Article 73 of the AI Act, and the ones that must be reported within two days
KINDS = ["death", "harm to health", "critical infrastructure", "fundamental rights", "widespread infringement",
         "property or environment"]
URGENT = ["critical infrastructure", "widespread infringement"]


def count(reports, column):
    return reports.groupby(column).size()


def deadline(kind, urgent):
    if kind == "death":
        return 10
    if kind in urgent:
        return 2
    return 15


def by_source(reports, source):
    chosen = reports[reports["source"] == source]
    return chosen.groupby("year").size()


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up data."""
    per_year = {int(k): int(v) for k, v in count(REPORTS, "year").items()}
    per_source = {s: {int(k): int(v) for k, v in by_source(REPORTS, s).items()} for s in SOURCES}
    return {
        "reports": len(REPORTS),
        "per_year": per_year,
        "per_source": {k: int(v) for k, v in count(REPORTS, "source").items()},
        "by_source": per_source,
        "news_share": {y: round(per_source["news"].get(y, 0) / per_year[y], 2) for y in (YEARS[0], YEARS[-1])},
        "growth": round(per_year[2025] / per_year[2024] - 1, 2),
        "days": {k: deadline(k, URGENT) for k in KINDS},
        "no_user_2019": 2019 not in per_source["user"],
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


# ======== the picture of the idea =====================================================================================

IDEA_TEXT = {
    "en": {
        "title": "How incidents teach",
        "caption": "From harm in use to a change that keeps it from happening again",
        "boxes": [("in use", ["a system on", "the market"]), ("incident", ["harm, or", "near harm"]),
                  ("report", ["to an authority", "or a database"]), ("analysis", ["what went wrong,", "and why"]),
                  ("change", ["a fix, a rule,", "a warning"])],
        "count": "counting the reports shows a trend, and who reports",
        "alt": "Five boxes in a loop, joined by arrows: in use, a system on the market; incident, harm or near harm; "
               "report, to an authority or a database; analysis, what went wrong and why; change, a fix, a rule or a "
               "warning; and from the change back to the system in use. Under the loop: counting the reports shows a "
               "trend, and who reports.",
    },
    "nl": {
        "title": "Van incident naar verbetering",
        "caption": "Van schade bij gebruik naar een verandering tegen herhaling",
        "boxes": [("in gebruik", ["een systeem", "op de markt"]), ("incident", ["schade, of", "bijna schade"]),
                  ("melding", ["bij toezicht of", "in een database"]), ("onderzoek", ["wat ging er mis,", "en waarom"]),
                  ("verandering", ["herstel, een regel,", "een waarschuwing"])],
        "count": "het tellen van meldingen toont een trend, en wie er meldt",
        "alt": "Vijf vakken in een kring, verbonden met pijlen: in gebruik, een systeem op de markt; incident, schade of "
               "bijna schade; melding, bij toezicht of in een database; onderzoek, wat er misging en waarom; "
               "verandering, herstel, een regel of een waarschuwing; en van de verandering terug naar het systeem in "
               "gebruik. Onder de kring: het tellen van meldingen toont een trend, en wie er meldt.",
    },
}

_BX = (8.0, 116.0, 224.0)   # the left edge of each box in a row
_BW, _BH = 98.0, 42.0       # the width and height of a box


def _arrow(x: float, y: float, dx: float, dy: float, color: str) -> str:
    """An arrowhead with its point at (x, y), pointing along (dx, dy), one of the four directions."""
    a = (x - 4 * dx + 3 * dy, y - 4 * dy + 3 * dx)
    b = (x - 4 * dx - 3 * dy, y - 4 * dy - 3 * dx)
    return (f'<polygon points="{x:.1f},{y:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" '
            f'style="fill:{color}"/>')


def idea_picture(lang: str) -> str:
    """Five boxes in a loop: a system in use, an incident, a report, the analysis and the change, and from the change
    back to the system in use; under the loop, what a count of the reports shows. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top, low = 40.0, 106.0
    places = [(_BX[0], top), (_BX[1], top), (_BX[2], top), (_BX[2], low), (_BX[1], low)]
    for (name, lines), (x, y) in zip(w["boxes"], places):
        parts += [_rect(x, y, _BW, _BH, "var(--ea-inset)", ink3, rx=4),
                  _t(x + _BW / 2, y + 15, name, 11, 700, ink, "middle")]
        for k, line in enumerate(lines):
            parts.append(_t(x + _BW / 2, y + 27 + 10 * k, line, 8.5, 500, ink2, "middle"))
    mid_top, mid_low = top + _BH / 2, low + _BH / 2
    for x in _BX[1:]:   # from left to right along the top row
        parts += [_line(x - 9, mid_top, x - 4, mid_top, ink2, 1.2), _arrow(x - 1, mid_top, 1, 0, ink2)]
    x = _BX[2] + _BW / 2   # down from the report to the analysis
    parts += [_line(x, top + _BH + 1, x, low - 4, ink2, 1.2), _arrow(x, low - 1, 0, 1, ink2)]
    x = _BX[1] + _BW   # from right to left along the bottom row
    parts += [_line(_BX[2] - 1, mid_low, x + 4, mid_low, ink2, 1.2), _arrow(x + 1, mid_low, -1, 0, ink2)]
    x = _BX[0] + _BW / 2   # from the change back up to the system in use
    parts += [_line(_BX[1] - 1, mid_low, x, mid_low, ink2, 1.2), _line(x, mid_low, x, top + _BH + 4, ink2, 1.2),
              _arrow(x, top + _BH + 1, 0, -1, ink2)]
    y = low + _BH + 16
    parts += [_line(8, y, 322, y, ink3, 1), _t(165, y + 14, w["count"], 9, 600, ink2, "middle")]
    return _svg(y + 22, w["alt"], parts)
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


# ======== the pictures of the learner's own functions ==================================================================

YOURS_TEXT = {
    "en": {
        "count": {
            "title": "Your count, year by year",
            "intro": "A row for each year of `C.REPORTS`: a thin outline for the number of reports the course counts, "
                     "and a bar with the number your `count(C.REPORTS, \"year\")` gives. A dashed outline: where yours "
                     "differs from the course.",
            "none": "Here your function gives no Series with a number for each year. As soon as it gives one, the "
                    "picture follows.",
            "right": "Right: from 3 reports in 2019 to 27 in 2025, nine times as many. A registry that grows like "
                     "this tells you that more is reported; whether more goes wrong, the count alone does not say.",
            "share": "Your numbers add up to 1: they are the share of each year, not the number of reports. What "
                     "happens without the division?",
            "column": "Your groups are not years: your function counts by another column. Which name holds the "
                      "column to count by?",
            "off": "Some years differ from the course. Does your function count the rows of each group, once?",
            "elsewhere": "Right for these years, but not in every case of the check. Does your function count by any "
                         "column, and any table?",
            "heads": ["year", "reports", "yours"],
            "count": "right for {n} of 7 years",
            "extra": "Not a year of C.REPORTS: {names}",
        },
        "deadline": {
            "title": "Your deadline, kind by kind",
            "intro": "A row for each kind of serious incident in `C.KINDS`: a short mark at the days the course gives, "
                     "and a bar with the days your `deadline(kind, C.URGENT)` gives. A dashed outline: where yours "
                     "differs from the course.",
            "none": "Here your function gives no whole number of days for every kind. As soon as it does, the picture "
                    "follows.",
            "right": "Right: 2 days for critical infrastructure and a widespread infringement, 10 for a death, and 15 "
                     "for the other kinds. Those are the most days; a provider reports as soon as it knows.",
            "opposite": "In yours, the urgent kinds get 15 days and the others 2. Which way round does your condition "
                        "go?",
            "never": "In yours, every kind but `\"death\"` gets 15 days: your condition never holds. Which word asks whether "
                     "`kind` is in the list `urgent`?",
            "always": "In yours, every kind but `\"death\"` gets 2 days: your condition always holds. Does it still look at "
                      "`kind`?",
            "infra": "In yours, only critical infrastructure gets 2 days. What about a widespread infringement, the "
                     "other urgent kind?",
            "off": "Some kinds differ from the course. Does a kind in `urgent` get 2 days, and only those?",
            "elsewhere": "Right for these kinds, but not in every case of the check. Does your function look at the "
                         "list in `urgent`, whatever it holds?",
            "heads": ["kind", "days", "yours"],
            "count": "right for {n} of 6 kinds",
        },
        "by_source": {
            "title": "Your by_source, source by source",
            "intro": "A row for each source of `C.SOURCES`, with the number of reports your "
                     "`by_source(C.REPORTS, source)` gives for each year, and under the rows a line for each source. "
                     "A dashed outline: where yours differs from the course.",
            "none": "Here your function gives no Series with a number for each year, for every source. As soon as it "
                    "does, the picture follows.",
            "right": "Right: the news went from 1 report to 16, the companies from 2 to 4, and the users from none to "
                     "7. Most of the rise came from the news: more attention, and maybe more incidents.",
            "opposite": "Your rows count the reports of every other source. Which way round does your condition go?",
            "fixed": "Your three rows are the same: your function always keeps one source. Which name holds the "
                     "source to keep?",
            "empty": "Your rows are empty: your function keeps no report. Which column holds the source of each "
                     "report?",
            "off": "Some cells differ from the course. Does `chosen` keep the rows whose `\"source\"` is `source`, "
                   "and only those?",
            "elsewhere": "Right for these sources, but not in every case of the check. Does your function keep the "
                         "source in `source`, whichever it is?",
            "heads": ["source"],
            "count": "right for {n} of 21 cells",
            "extra": "Not a year of C.REPORTS: {names}",
        },
        "yours": {"count": "your count", "deadline": "your deadline", "by_source": "your by_source"},
        "alt": {"count": "Your count of the reports of C.REPORTS per year: {rows}.",
                "deadline": "Your deadline for each kind of C.KINDS: {rows}.",
                "by_source": "Your by_source for each source of C.SOURCES: {rows}."},
    },
    "nl": {
        "count": {
            "title": "Jouw count, per jaar",
            "intro": "Een rij voor elk jaar van `C.REPORTS`: een dunne rand voor het aantal meldingen volgens de "
                     "course, en een balk met het getal van jouw `count(C.REPORTS, \"year\")`. Een gestreepte rand: "
                     "waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie geen Series met een getal voor elk jaar. De afbeelding volgt zodra je "
                    "functie dat wel doet.",
            "right": "Goed: van 3 meldingen in 2019 naar 27 in 2025, negen keer zoveel. Een register met zo'n groei "
                     "laat zien dat er meer gemeld wordt; de telling alleen zegt niet of er ook meer misgaat.",
            "share": "Jouw getallen tellen op tot 1: het aandeel van elk jaar, niet het aantal meldingen. Wat gebeurt "
                     "er zonder de deling?",
            "column": "Jouw groepen zijn geen jaren: je functie telt per een andere kolom. Welke naam bevat de kolom "
                      "voor het tellen?",
            "off": "Een paar jaren wijken af van de course. Telt je functie de rijen van elke groep, één keer?",
            "elsewhere": "Goed voor deze jaren, alleen niet in elk geval van de check. Telt je functie per elke "
                         "kolom, en in elke tabel?",
            "heads": ["jaar", "meldingen", "jouw"],
            "count": "goed voor {n} van de 7 jaren",
            "extra": "Geen jaar van C.REPORTS: {names}",
        },
        "deadline": {
            "title": "Jouw deadline, per soort",
            "intro": "Een rij voor elke soort ernstig incident in `C.KINDS`: een kort streepje bij het aantal dagen "
                     "van de course, en een balk met de dagen van jouw `deadline(kind, C.URGENT)`. Een gestreepte "
                     "rand: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie geen heel aantal dagen voor elke soort. De afbeelding volgt zodra je "
                    "functie dat wel doet.",
            "right": "Goed: 2 dagen bij kritieke infrastructuur en een wijdverbreide inbreuk, 10 bij een overlijden, "
                     "en 15 bij de andere soorten. Dat is het maximum; een aanbieder meldt zodra het verband bekend "
                     "is.",
            "opposite": "In de jouwe krijgen de soorten met haast 15 dagen en de andere 2. Welke kant op werkt je "
                        "voorwaarde?",
            "never": "In de jouwe krijgt elke soort behalve `\"death\"` 15 dagen: je voorwaarde klopt nooit. Welk woord "
                     "vraagt of `kind` in de lijst `urgent` staat?",
            "always": "In de jouwe krijgt elke soort behalve `\"death\"` 2 dagen: je voorwaarde klopt altijd. Kijkt je "
                      "voorwaarde nog naar `kind`?",
            "infra": "In de jouwe krijgt alleen `\"critical infrastructure\"` 2 dagen. En `\"widespread "
                     "infringement\"`, de andere soort met haast?",
            "off": "Een paar soorten wijken af van de course. Krijgt een soort in `urgent` 2 dagen, en alleen deze "
                   "soorten?",
            "elsewhere": "Goed voor deze soorten, alleen niet in elk geval van de check. Kijkt je functie naar de "
                         "lijst in `urgent`, wat er ook in staat?",
            "heads": ["soort", "dagen", "jouw"],
            "count": "goed voor {n} van de 6 soorten",
        },
        "by_source": {
            "title": "Jouw by_source, per bron",
            "intro": "Een rij voor elke bron van `C.SOURCES`, met het aantal meldingen van jouw "
                     "`by_source(C.REPORTS, source)` in elk jaar, en onder de rijen een lijn voor elke bron. Een "
                     "gestreepte rand: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie niet voor elke bron een Series met een getal voor elk jaar. De afbeelding "
                    "volgt zodra je functie dat wel doet.",
            "right": "Goed: het nieuws ging van 1 melding naar 16, de bedrijven van 2 naar 4, en de gebruikers van "
                     "geen enkele naar 7. De groei kwam vooral uit het nieuws: meer aandacht, en misschien meer "
                     "incidenten.",
            "opposite": "Jouw rijen tellen de meldingen van elke andere bron. Welke kant op werkt je voorwaarde?",
            "fixed": "Jouw drie rijen zijn gelijk: je functie houdt altijd één bron over. Welke naam bevat de bron om "
                     "over te houden?",
            "empty": "Jouw rijen zijn leeg: je functie houdt geen enkele melding over. Welke kolom bevat de bron van "
                     "elke melding?",
            "off": "Een paar vakjes wijken af van de course. Houdt `chosen` de rijen met `source` als `\"source\"` "
                   "over, en alleen deze rijen?",
            "elsewhere": "Goed voor deze bronnen, alleen niet in elk geval van de check. Houdt je functie de bron in "
                         "`source` over, welke bron het ook is?",
            "heads": ["bron"],
            "count": "goed voor {n} van de 21 vakjes",
            "extra": "Geen jaar van C.REPORTS: {names}",
        },
        "yours": {"count": "jouw count", "deadline": "jouw deadline", "by_source": "jouw by_source"},
        "alt": {"count": "Jouw count van de meldingen van C.REPORTS per jaar: {rows}.",
                "deadline": "Jouw deadline voor elke soort van C.KINDS: {rows}.",
                "by_source": "Jouw by_source voor elke bron van C.SOURCES: {rows}."},
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int or a float, a Series as a dict."""
    if isinstance(v, pd.Series):
        return {_py(k): _py(x) for k, x in v.items()}
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _values(got) -> dict | None:
    """The learner's Series or dict as {group: number}, or None when it is not one with numbers."""
    if not isinstance(got, (pd.Series, dict)):
        return None
    out = {}
    for k, v in got.items():
        v = _py(v)
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None
        out[_py(k)] = float(v)
    return out


def _close(a, b) -> bool:
    """Two numbers that are the same, up to the last digits of a float."""
    if math.isnan(a) or math.isnan(b):
        return math.isnan(a) and math.isnan(b)
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


def _same_values(a, b) -> bool:
    """The same groups with the same numbers, in any order: two Series or dicts of numbers. A table compares as a
    table, a grouped table never matches, and anything else compares as a value."""
    if isinstance(a, pd.DataFrame) and isinstance(b, pd.DataFrame):
        return check.same_value(a, b)
    if hasattr(a, "ngroups") or hasattr(b, "ngroups"):
        return False
    va, vb = _values(a), _values(b)
    if va is None or vb is None:
        if isinstance(a, (pd.Series, pd.DataFrame, dict)) or isinstance(b, (pd.Series, pd.DataFrame, dict)):
            return False
        return check.same_value(_py(a), _py(b))
    return set(va) == set(vb) and all(_close(va[k], vb[k]) for k in vb)


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a Series as its groups and numbers, a table and a
    grouped table in words, anything else as Python prints it. Text with a backtick or a brace goes in a code element
    with the braces as entities, so it cannot read as a placeholder."""
    if hasattr(v, "ngroups"):
        return {"en": "a grouped table, not yet counted", "nl": "een gegroepeerde tabel, nog niet geteld"}
    if isinstance(v, pd.DataFrame):
        return {"en": f"a table of {len(v)} rows and {len(v.columns)} columns",
                "nl": f"een tabel van {len(v)} rijen en {len(v.columns)} kolommen"}
    text_ = _written(_py(v)) if isinstance(v, (pd.Series, dict, list)) else check._as_value(_py(v))
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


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


_CX = 290.0   # the column of the learner's cells


def _num(v: float) -> str:
    """A number of the learner's in a cell: a whole number without a fraction, anything else to two digits."""
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return str(int(v)) if v == int(v) else _cut(f"{v:.2f}")


_BX0, _BX1, _BMAX = 40.0, 250.0, 30.0   # count: the ends of the bars and the number at the right end


def _bx(v: float) -> float:
    return _BX0 + max(0.0, min(v, _BMAX)) / _BMAX * (_BX1 - _BX0)


def count_picture(seen) -> str:
    """A row for each year of C.REPORTS, with an outline for the course's number of reports, a bar for the
    learner's, and the learner's number on the right."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["count"]
    fn = _fn(seen)
    got = _call(lambda: fn(REPORTS.copy(), "year")) if fn else None
    mine = _values(got)
    if not mine:
        return _none(w)
    want = {int(k): float(v) for k, v in count(REPORTS, "year").items()}
    pred, loss, ink, ink2, ink3 = _COLORS
    off = not _same_values(got, count(REPORTS, "year"))
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_BX0, 40, heads[1], 8, 700, ink2),
             _t(_CX, 40, heads[2], 8, 700, ink2, "middle")]
    for n in (0, 10, 20, 30):
        x = _bx(n)
        parts += [_t(x, 52, str(n), 8, 500, ink3, "middle"), _line(x, 55, x, 58, ink3, 0.8)]
    y0, row = 60.0, 16.0
    right_ = 0
    alt_rows = []
    for r, year in enumerate(YEARS):
        y = y0 + r * row
        has = year in mine
        good = has and _close(mine[year], want[year])
        right_ += good
        parts += [_t(8, y + 8.5, str(year), 8.5, 500, ink2),
                  _rect(_BX0, y, _bx(want[year]) - _BX0, 10, "none", ink3, rx=1)]
        if has and not math.isnan(mine[year]):
            parts.append(_rect(_BX0, y + 2, _bx(mine[year]) - _BX0, 6,
                               "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss, rx=1))
        text_ = _num(mine[year]) if has else "-"
        parts += _number_cell(_CX - 12, y - 0.5, text_, good)
        alt_rows.append(f"{year} {text_}")
    extra = [k for k in mine if k not in YEARS]
    height = _foot(w, parts, y0 + len(YEARS) * row + 4, right_, off, extra)
    if off:
        if set(mine) == set(YEARS) and _close(sum(mine.values()), 1.0):
            key = "share"
        elif not set(mine) & set(YEARS):
            key = "column"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, count):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("count", lang, parts, height, off, alt_rows, note)


_DX0, _DX1, _DMAX = 128.0, 248.0, 16.0   # deadline: the ends of the day axis and the days at its right end


def _dx(v: float) -> float:
    return _DX0 + max(0.0, min(v, _DMAX)) / _DMAX * (_DX1 - _DX0)


def deadline_picture(seen) -> str:
    """A row for each kind of serious incident, with a mark at the course's days, a bar for the learner's days, and
    the learner's number on the right."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["deadline"]
    fn = _fn(seen)
    got = _call(lambda: [fn(k, list(URGENT)) for k in KINDS]) if fn else None
    got = [_py(v) for v in got] if type(got) is list else None
    if got is None or any(isinstance(v, bool) or not isinstance(v, (int, float)) or math.isnan(v) for v in got):
        return _none(w)
    want = [deadline(k, URGENT) for k in KINDS]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t((_DX0 + _DX1) / 2, 40, heads[1], 8, 700, ink2, "middle"),
             _t(_CX, 40, heads[2], 8, 700, ink2, "middle")]
    for n in (0, 2, 10, 15):
        x = _dx(n)
        parts += [_t(x, 52, str(n), 8, 500, ink3, "middle"), _line(x, 55, x, 58, ink3, 0.8)]
    y0, row = 60.0, 16.0
    right_ = 0
    alt_rows = []
    for r, kind in enumerate(KINDS):
        y = y0 + r * row
        good = got[r] == want[r]
        right_ += good
        x = _dx(want[r])
        parts += [_t(8, y + 8.5, kind, 8.5, 500, ink2), _line(_DX0, y + 5, _DX1, y + 5, "var(--ea-line)", 0.8),
                  _rect(_DX0, y + 2, _dx(got[r]) - _DX0, 6, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                        pred if good else loss, rx=1),
                  _line(x, y - 1, x, y + 11, ink, 1.4)]
        text_ = _num(float(got[r]))
        parts += _number_cell(_CX - 12, y - 0.5, text_, good)
        alt_rows.append(f"{kind} {text_}")
    height = _foot(w, parts, y0 + len(KINDS) * row + 4, right_, off, [])
    if off:
        def each(test):
            return [10 if k == "death" else (2 if test(k) else 15) for k in KINDS]
        if got == each(lambda k: k not in URGENT):
            key = "opposite"
        elif got == each(lambda k: False):
            key = "never"
        elif got == each(lambda k: True):
            key = "always"
        elif got == each(lambda k: k == "critical infrastructure"):
            key = "infra"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, deadline):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("deadline", lang, parts, height, off, alt_rows, note)


_SX0, _SS = 66.0, 30.0   # by_source: the left edge of the cells and the step between two years
_LH, _LMAX = 60.0, 20.0   # by_source: the height of the line chart and the number at its top


def _apart(ys: list, gap: float = 9.0) -> list:
    """The heights of the labels at the ends of the lines, pushed apart so that no two overlap; same order as ys."""
    order = sorted(range(len(ys)), key=lambda i: ys[i])
    out = list(ys)
    for a, b in zip(order, order[1:]):
        if out[b] - out[a] < gap:
            out[b] = out[a] + gap
    return out


def by_source_picture(seen) -> str:
    """A row for each source, with a cell for each year holding the learner's number of reports; under the rows, a
    line for each source through the learner's numbers."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["by_source"]
    fn = _fn(seen)
    got = _call(lambda: [fn(REPORTS.copy(), s) for s in SOURCES]) if fn else None
    mine = [_values(g) for g in got] if type(got) is list else None
    if not mine or any(m is None for m in mine):
        return _none(w)
    want = [{int(k): float(v) for k, v in by_source(REPORTS, s).items()} for s in SOURCES]
    pred, loss, ink, ink2, ink3 = _COLORS
    rows_off = [not _same_values(g, by_source(REPORTS, s)) for g, s in zip(got, SOURCES)]
    off = any(rows_off)
    heads = w["heads"]
    parts = [_t(8, 46, heads[0], 8, 700, ink2)]
    for k, year in enumerate(YEARS):
        parts.append(_t(_SX0 + k * _SS + 12, 46, str(year), 8, 500, ink3, "middle"))
    y0, row = 54.0, 16.0
    right_ = 0
    alt_rows = []
    for r, source in enumerate(SOURCES):
        y = y0 + r * row
        parts.append(_t(8, y + 8.5, source, 8.5, 500, ink2))
        cells = []
        for k, year in enumerate(YEARS):
            has, course = year in mine[r], year in want[r]
            good = has == course and (not has or _close(mine[r][year], want[r][year]))
            right_ += good
            text_ = _num(mine[r][year]) if has else "-"
            parts += _number_cell(_SX0 + k * _SS, y, text_, good)
            cells.append(text_)
        alt_rows.append(f"{source} " + " ".join(cells))
    top = y0 + len(SOURCES) * row + 8
    bottom = top + _LH
    parts += [_line(_SX0, bottom, _SX0 + 6 * _SS + 24, bottom, ink3, 0.8),
              _t(_SX0 - 4, bottom + 3, "0", 8, 500, ink3, "end"),
              _t(_SX0 - 4, top + 3, str(int(_LMAX)), 8, 500, ink3, "end")]

    def ly(v: float) -> float:
        v = 0.0 if math.isnan(v) else max(0.0, min(v, _LMAX))
        return bottom - v / _LMAX * _LH

    ends = []
    for r, source in enumerate(SOURCES):
        color = loss if rows_off[r] else pred
        points = " ".join(f"{_SX0 + k * _SS + 12:.1f},{ly(mine[r].get(year, 0.0)):.1f}" for k, year in enumerate(YEARS))
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:{color};stroke-width:1.4"/>')
        ends.append(ly(mine[r].get(YEARS[-1], 0.0)))
    for source, y in zip(SOURCES, _apart(ends)):
        parts.append(_t(_SX0 + 6 * _SS + 18, y + 3, source, 8, 500, ink2))
    extra = sorted({str(k) for m in mine for k in m if k not in YEARS})
    height = _foot(w, parts, bottom + 12, right_, off, extra)
    if off:
        if mine == [{int(k): float(v) for k, v in REPORTS[REPORTS["source"] != s].groupby("year").size().items()}
                    for s in SOURCES]:
            key = "opposite"
        elif mine == [want[0]] * len(SOURCES):
            key = "fixed"
        elif not any(mine):
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, by_source):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("by_source", lang, parts, height, off, alt_rows, note)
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


class Table:
    """A table of the lesson's, written in the check's messages by its name, such as C.TEAM; the learner's function
    gets its own copy."""

    def __init__(self, df: pd.DataFrame, name: str):
        self.df, self.name = df, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.df.copy()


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


_REPORTS = Table(REPORTS, "C.REPORTS")
_FIRST = Table(REPORTS.head(10), "C.REPORTS.head(10)")
_LAST = Table(REPORTS.tail(12), "C.REPORTS.tail(12)")
_URGENT = Named(URGENT, "C.URGENT")


# exercise 1: count, the number of reports in each group of a column
def _co(fill: str) -> str:
    return f"def count(reports, column):\n    return {fill}\n"


_CO_START = _co("...")
_CO = _co("reports.groupby(column).size()")
_CO_YEAR = _co('reports.groupby("year").size()')
_CO_COUNT = _co("reports.groupby(column).count()")
_CO_GROUPS = _co("len(reports.groupby(column))")
_CO_ROWS = _co("len(reports)")
_CO_TEXT = _co('"reports.groupby(column).size()"')
_CO_QUOTED = _co('reports.groupby("column").size()')
_CO_BARE = _co("reports.groupby(column)")


# exercise 2: deadline, the most days a provider has to report a serious incident of one kind
def _de(fill: str) -> str:
    return ('def deadline(kind, urgent):\n    if kind == "death":\n        return 10\n'
            f"    if {fill}:\n        return 2\n    return 15\n")


_DE_START = _de("...")
_DE = _de("kind in urgent")
_DE_INFRA = _de('kind == "critical infrastructure"')
_DE_NOT = _de("kind not in urgent")
_DE_NAME = _de('kind in "urgent"')
_DE_EQUAL = _de("kind == urgent")
_DE_TEXT = _de('"kind in urgent"')
_DE_REVERSE = _de("urgent in kind")


# exercise 3: by_source, the reports of one source in each year
def _bs(fill: str) -> str:
    return f'def by_source(reports, source):\n    chosen = reports[{fill}]\n    return chosen.groupby("year").size()\n'


_BS_START = _bs("...")
_BS = _bs('reports["source"] == source')
_BS_NEWS = _bs('reports["source"] == "news"')
_BS_NOT = _bs('reports["source"] != source')
_BS_COLUMN = _bs("reports[source] == source")
_BS_YEAR = _bs('reports["year"] == source')
_BS_TEXT = _bs('"reports[\\"source\\"] == source"')
_BS_ASSIGN = _bs('reports["source"] = source')

# The visible cases of count ask for the column "year", so that a function that always counts by year gives the same;
# the hidden cases count by source and by sector. The visible cases of deadline hold no widespread infringement, so
# that a function that only looks for critical infrastructure gives the same; a hidden case asks for one. The visible
# cases of by_source ask for "news", so that a function that always keeps the news reports gives the same; the hidden
# cases ask for the companies and the users.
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




def _grouped(got, text_) -> bool:
    """The learner's function gives the grouped table itself, before a count."""
    return hasattr(got, "ngroups")


def _quoted_if(got, text_) -> bool:
    """A condition in quotes: an if whose test is a piece of text."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(n, ast.If) and isinstance(n.test, ast.Constant) and isinstance(n.test.value, str)
               for n in ast.walk(tree))


def _no_rows(got, text_) -> bool:
    """The learner's function keeps no report at all."""
    return isinstance(got, pd.Series) and len(got) == 0


EXERCISES = {
    "count": FunctionBox(
        name="count",
        function="count",
        start=_CO_START,
        solution=_CO,
        visible=[(_REPORTS, _named("year")), (_FIRST, _named("year"))],
        hidden=[(_REPORTS, _named("source")), (_REPORTS, _named("sector")), (_LAST, _named("year")),
                (_FIRST, _named("source"))],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=count_picture,
        mistakes=[
            Mistake("table", wrong=_CO_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: `.count()` gives a table, with a count for "
                       "each of the other columns. Which method counts the rows of each group, once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `.count()` geeft een tabel, met een aantal "
                       "voor elke andere kolom. Welke methode telt de rijen van elke groep, één keer?"),
            Mistake("groups", wrong=_CO_GROUPS,
                    en="`{call}` gives {got}, and it should give {want}: `len` of the groups gives how many groups "
                       "there are, not how many reports each group has. Which method gives one number per group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len` van de groepen geeft het aantal groepen, "
                       "niet het aantal meldingen in elke groep. Welke methode geeft één getal per groep?"),
            Mistake("grouped", matches=_grouped,
                    en="`{call}` gives {got}: `groupby` splits the rows into groups, but counts nothing yet. What do "
                       "you add after it, so that each group gives its number of rows?",
                    nl="`{call}` geeft {got}: `groupby` verdeelt de rijen in groepen, maar telt nog niets. Wat zet je "
                       "erachter, zodat elke groep het aantal rijen geeft?"),
            Mistake("text", wrong=_CO_TEXT,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your function gives a piece of "
                       "text. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens geeft je functie een stuk "
                       "tekst. Wat gebeurt er zonder de aanhalingstekens?"),
            Mistake("quoted", error=_key_error(("column",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"column\"` with quotes is a column "
                       "named column, and `reports` has none. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"column\"` met aanhalingstekens is een "
                       "kolom met de naam column, en `reports` heeft zo'n kolom niet. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of rows of `reports` in each group of `column`.",
                      "nl": "Vervang de `...` door het aantal rijen van `reports` in elke groep van `column`."},
            "arguments": _args_text("reports, column", {"en": "a table and the name of a column",
                                                        "nl": "een tabel en de naam van een kolom"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function split `reports` "
                            "with `groupby` by `column`, and count the rows of each group with `.size()`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Verdeelt je functie `reports` met "
                            "`groupby` per `column`, en telt je functie de rijen van elke groep met `.size()`?"},
            "almost": {"en": "Right for the cases the check shows first, which count by year. But `{call}` gives "
                             "{got}, and it should give {want}. Does your function count by the column in `column`, "
                             "whichever it is?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met een telling per jaar. Alleen "
                             "geeft `{call}` {got}, en het moet {want} zijn. Telt je functie per de kolom in "
                             "`column`, welke kolom het ook is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: by how much did the number of reports grow "
                              "from 2024 to 2025?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: met hoeveel groeide het aantal meldingen "
                              "van 2024 naar 2025?"},
        },
    ),
    "deadline": FunctionBox(
        name="deadline",
        function="deadline",
        start=_DE_START,
        solution=_DE,
        visible=[(_named("critical infrastructure"), _URGENT), (_named("harm to health"), _URGENT)],
        hidden=[(_named("widespread infringement"), _URGENT), (_named("death"), _URGENT),
                (_named("property or environment"), _URGENT), (_named("fundamental rights"), _named(["fundamental rights"])),
                (_named("critical infrastructure"), _named([]))],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=deadline_picture,
        mistakes=[
            Mistake("opposite", wrong=_DE_NOT,
                    en="`{call}` gives {got}, and it should give {want}: with `not in`, the two days go to every kind "
                       "that is not urgent. Which way round does the condition go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `not in` gaan de twee dagen naar elke soort "
                       "zonder haast. Welke kant op hoort de voorwaarde?"),
            Mistake("never", wrong=_DE_NAME,
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so every kind but "
                       "`\"death\"` gets 15 days. `urgent` is a list, without quotes: which word asks whether `kind` is one "
                       "of its items?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, en zo krijgt elke "
                       "soort behalve `\"death\"` 15 dagen. `urgent` is een lijst, zonder aanhalingstekens: welk woord vraagt "
                       "of `kind` een van de items is?"),
            Mistake("text", matches=_quoted_if, **_TEXT_MISTAKE),
            Mistake("always", wrong=_de("True"),
                    en="`{call}` gives {got}, and it should give {want}: your condition always holds, so every kind "
                       "but `\"death\"` gets 2 days. Does your condition still look at `kind`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt altijd, en zo krijgt elke "
                       "soort behalve `\"death\"` 2 dagen. Kijkt je voorwaarde nog naar `kind`?"),
            Mistake("reverse", error=_type_error("requires string as left operand"),
                    en="With `{call}`, your function stops with a `TypeError`: `urgent in kind` looks for the whole "
                       "list inside the text `kind`. Which of the two goes in front of `in`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `urgent in kind` zoekt de hele lijst in de "
                       "tekst `kind`. Welke van de twee hoort voor `in`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `kind` is in `urgent`.",
                      "nl": "Vervang de `...` door een voorwaarde: `kind` staat in `urgent`."},
            "arguments": _args_text("kind, urgent", {"en": "a kind of serious incident and a list of urgent kinds",
                                                     "nl": "een soort ernstig incident en een lijst met soorten met "
                                                           "haast"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a kind in `urgent` get 2 days, "
                            "a death 10, and every other kind 15?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt een soort in `urgent` 2 dagen, "
                            "een overlijden 10, en elke andere soort 15?"},
            "almost": {"en": "Right for the cases the check shows first, in which the only urgent kind is critical "
                             "infrastructure. But `{call}` gives {got}, and it should give {want}. Does your function "
                             "look at every kind in `urgent`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met alleen kritieke "
                             "infrastructuur als soort met haast. Alleen geeft `{call}` {got}, en het moet {want} "
                             "zijn. Kijkt je functie naar elke soort in `urgent`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which kinds leave a provider the most days?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke soorten heeft een aanbieder de "
                              "meeste dagen?"},
        },
    ),
    "by_source": FunctionBox(
        name="by_source",
        function="by_source",
        start=_BS_START,
        solution=_BS,
        visible=[(_REPORTS, _named("news")), (_FIRST, _named("news"))],
        hidden=[(_REPORTS, _named("company")), (_REPORTS, _named("user")), (_LAST, _named("company")),
                (_FIRST, _named("user"))],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=by_source_picture,
        mistakes=[
            Mistake("opposite", wrong=_BS_NOT,
                    en="`{call}` gives {got}, and it should give {want}: with `!=`, your function keeps the reports of "
                       "every other source. Which way round does the condition go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `!=` houdt je functie de meldingen van elke "
                       "andere bron over. Welke kant op hoort de voorwaarde?"),
            Mistake("none", matches=_no_rows,
                    en="`{call}` gives {got}: your function keeps no report at all, since no value in the column you "
                       "compare equals the source. Which column holds the source of each report?",
                    nl="`{call}` geeft {got}: je functie houdt geen enkele melding over, want geen waarde in de kolom "
                       "van je vergelijking is gelijk aan de bron. Welke kolom bevat de bron van elke melding?"),
            Mistake("column", error=_key_error(tuple(SOURCES)),
                    en="With `{call}`, your function stops with a `KeyError`: `reports[source]` looks for a column "
                       "named after the source, and `reports` has none. Which column holds the source of each report?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `reports[source]` zoekt een kolom met de "
                       "naam van de bron, en `reports` heeft zo'n kolom niet. Welke kolom bevat de bron van elke "
                       "melding?"),
            Mistake("no-column", error=lambda e: isinstance(e, KeyError),
                    en="With `{call}`, your function stops with a `KeyError`: `reports` has no column with the name "
                       "between the square brackets. Its columns are `\"year\"`, `\"sector\"` and `\"source\"`: "
                       "which one holds the source of each report?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `reports` heeft geen kolom met de naam tussen "
                       "de vierkante haken. De kolommen zijn `\"year\"`, `\"sector\"` en `\"source\"`: welke kolom "
                       "bevat de bron van elke melding?"),
            Mistake("assign", syntax=r"^[^#\n]*\[\s*reports\[[^\]]*\]\s*=(?!=)",
                    en="Python cannot read the line `{line}`: a single `=` puts a value in a name, and that cannot "
                       "happen between square brackets. How do you ask whether two values are equal?",
                    nl="Python kan de regel `{line}` niet lezen: één `=` zet een waarde in een naam, en dat kan niet "
                       "tussen vierkante haken. Hoe vraag je of twee waarden gelijk zijn?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the column `\"source\"` of `reports` is `source`.",
                      "nl": "Vervang de `...` door een voorwaarde: de kolom `\"source\"` van `reports` is `source`."},
            "arguments": _args_text("reports, source", {"en": "a table and the name of a source",
                                                        "nl": "een tabel en de naam van een bron"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `chosen` keep the rows of "
                            "`reports` whose `\"source\"` is `source`, and only those?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt `chosen` de rijen van `reports` "
                            "met `source` als `\"source\"` over, en alleen deze rijen?"},
            "almost": {"en": "Right for the cases the check shows first, which ask for the news. But `{call}` gives "
                             "{got}, and it should give {want}. Does your function keep the source in `source`, "
                             "whichever it is?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met het nieuws. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Houdt je functie de bron in `source` over, "
                             "welke bron het ook is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which source grew fastest, and which stayed "
                              "about the same?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke bron groeide het snelst, en welke "
                              "bleef ongeveer gelijk?"},
        },
    ),
}

REQUIRED = ["count", "deadline", "by_source", "attention"]

_DE_PRINTS = _DE.replace("return 10", "print(10)").replace("return 2", "print(2)").replace("return 15", "print(15)")

CASES = [
    ("count", _CO_START, "empty", None),
    ("count", "", "empty", None),
    ("count", _CO, "correct", None),
    ("count", _co("reports[column].value_counts()"), "correct", None),
    ("count", _co("reports.value_counts(column)"), "correct", None),
    ("count", _co("reports.groupby(column)[column].count()"), "correct", None),
    ("count", _co("reports.groupby(column).size().sort_values()"), "correct", None),
    ("count", _CO_YEAR, "almost", None),
    ("count", _CO_COUNT, "wrong", "table"),
    ("count", _CO_GROUPS, "wrong", "groups"),
    ("count", _CO_BARE, "wrong", "grouped"),
    ("count", _CO_TEXT, "wrong", "text"),
    ("count", _CO_ROWS, "wrong", None),
    ("count", _co("reports.groupby(column).size() / len(reports)"), "wrong", None),
    ("count", _CO_QUOTED, "error", "quoted"),
    ("count", _co("reports.groupby(colum).size()"), "error", None),
    ("count", _co("reports.groupby(column).size("), "error", None),
    ("count", _CO.replace("def count(reports, column):", "def count(reports):"), "error", "arguments"),
    ("count", _CO.replace("    return ", "    if len(reports) == -1:\n        return "), "wrong", "unreached"),
    ("count", _CO.replace("return ", "answer = "), "wrong", "no-return"),
    ("count", _co("print(reports.groupby(column).size())").replace("return print", "print"), "wrong", "prints"),
    ("count", _CO + "    more = ...\n", "wrong", "dots-left"),
    ("count", "x = 1\n", "wrong", "no-function"),
    ("deadline", _DE_START, "empty", None),
    ("deadline", "", "empty", None),
    ("deadline", _DE, "correct", None),
    ("deadline", _de("urgent.count(kind) > 0"), "correct", None),
    ("deadline", _de('kind in urgent and kind != "death"'), "correct", None),
    ("deadline", 'def deadline(kind, urgent):\n    if kind in urgent:\n        return 2\n    if kind == "death":\n'
                 '        return 10\n    return 15\n', "correct", None),
    ("deadline", _DE_INFRA, "almost", None),
    ("deadline", _DE_NOT, "wrong", "opposite"),
    ("deadline", _DE_NAME, "wrong", "never"),
    ("deadline", _DE_EQUAL, "wrong", "never"),
    ("deadline", _DE_TEXT, "wrong", "text"),
    ("deadline", _de("True"), "wrong", "always"),
    ("deadline", _de("urgent"), "wrong", None),
    ("deadline", _DE_REVERSE, "error", "reverse"),
    ("deadline", _de("kind in urgnt"), "error", None),
    ("deadline", _de("kind in urgent)"), "error", None),
    ("deadline", _DE.replace("def deadline(kind, urgent):", "def deadline(kind):"), "error", "arguments"),
    ("deadline", _DE.replace("return ", "answer = "), "wrong", "no-return"),
    ("deadline", _DE_PRINTS, "wrong", "prints"),
    ("deadline", _DE + "    more = ...\n", "wrong", "dots-left"),
    ("deadline", "x = 1\n", "wrong", "no-function"),
    ("by_source", _BS_START, "empty", None),
    ("by_source", "", "empty", None),
    ("by_source", _BS, "correct", None),
    ("by_source", _bs("reports.source == source"), "correct", None),
    ("by_source", _bs('source == reports["source"]'), "correct", None),
    ("by_source", _BS.replace('chosen.groupby("year").size()', 'chosen["year"].value_counts()'), "correct", None),
    ("by_source", _BS_NEWS, "almost", None),
    ("by_source", _BS_NOT, "wrong", "opposite"),
    ("by_source", _BS_YEAR, "wrong", "none"),
    ("by_source", _bs('reports["sector"] == source'), "wrong", "none"),
    ("by_source", _BS_COLUMN, "error", "column"),
    ("by_source", _BS_ASSIGN, "error", "assign"),
    ("by_source", _BS_TEXT, "error", "no-column"),
    ("by_source", _bs('reports["sourse"] == source'), "error", "no-column"),
    ("by_source", _BS.replace("def by_source(reports, source):", "def by_source(reports):"), "error", "arguments"),
    ("by_source", _BS.replace("    return ", "    if len(chosen) == -1:\n        return "), "wrong", "unreached"),
    ("by_source", _BS.replace("return ", "answer = "), "wrong", "no-return"),
    ("by_source", _BS.replace('    return chosen.groupby("year").size()\n', '    print(chosen.groupby("year").size())\n'),
     "wrong", "prints"),
    ("by_source", _BS + "    more = ...\n", "wrong", "dots-left"),
    ("by_source", "x = 1\n", "wrong", "no-function"),
]
