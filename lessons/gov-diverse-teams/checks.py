# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-diverse-teams: shares gives the share of a team in each group of a column; short gives the
groups of a population whose share in the team is lower; leads counts the leads of a team per group.

Sources, read on 3 December 2026.
- Sarah Myers West, Meredith Whittaker and Kate Crawford, Discriminating Systems: Gender, Race, and Power in AI, AI Now
  Institute, April 2019, https://ainowinstitute.org/wp-content/uploads/2023/04/discriminatingsystems.pdf: "only 18% of
  authors at leading AI conferences are women" (citing Element AI); "women comprise only 15% of AI research staff at
  Facebook and 10% at Google."; "only 2.5% of Google's workforce is black, while Facebook and Microsoft are each at
  4%."; "These are two manifestations of the same problem, and they must be addressed together."; "The diversity
  problem is not just about women."
- National Institute of Standards and Technology (NIST), Artificial Intelligence Risk Management Framework (AI RMF
  1.0), NIST AI 100-1, 26 January 2023, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf, and its core at
  https://airc.nist.gov/airmf-resources/airmf/5-sec-core/: GOVERN 3, "Workforce diversity, equity, inclusion, and
  accessibility processes are prioritized" in the mapping, measuring, and managing of AI risks throughout the
  lifecycle; GOVERN 3.1, "Decision-making related to mapping, measuring, and managing AI risks throughout the lifecycle
  is informed by a diverse team" and "(e.g., diversity of demographics, disciplines, experience, expertise, and
  backgrounds)."; MAP 1.2, interdisciplinary AI actors reflect demographic diversity and broad domain and user
  experience expertise, and "Opportunities for interdisciplinary collaboration are prioritized." The page of NIST,
  updated 18 June 2026, https://airc.nist.gov/airmf-resources/airmf/: "The AI RMF 1.0 is being updated. A revised
  version is in progress." No revised version was published by 3 December 2026, as far as the course found.
- America's AI Action Plan, the White House, 23 July 2025, as reported by Axios, Exclusive: Industry urges Lutnick to
  keep AI risk framework, 13 February 2026, https://www.axios.com/2026/02/13/industry-lutnick-ai-risk-framework: the
  plan asks NIST to revise the AI RMF and to take out its references to misinformation, to diversity, equity and
  inclusion, and to climate change; ten industry groups asked the Secretary of Commerce to keep the framework.
- Regulation (EU) 2024/1689, the AI Act, Article 95(2)(d), https://artificialintelligenceact.eu/article/95/: codes of
  conduct for the voluntary application of specific requirements can cover "facilitating an inclusive and diverse
  design of AI systems, including through the establishment of inclusive and diverse development teams and the
  promotion of stakeholders' participation in that process"; recital 165,
  https://artificialintelligenceact.eu/recital/165/: "diversity of the development teams, including gender balance."
- Stanford HAI, AI Index Report 2024, chapter 8, Diversity,
  https://hai.stanford.edu/ai-index/2024-ai-index-report/diversity, from the CRA Taulbee Survey: in 2022, 22.1% of the
  new PhD graduates in computer science in North America were women, and 22.2% of the bachelor's graduates.
- Women are missing out on the AI jobs boom, Axios, 18 August 2026,
  https://axios.com/2026/08/18/ai-women-jobs-hiring, on LinkedIn data for the US: "Men landed 74%, and women 26%, of
  the new hires for AI roles in 2025."; women were about half of the new hires in other occupations; "82% of new hires
  to these roles went to men in 2025." for the roles of member of technical staff; data annotators were roughly split
  50/50 between men and women; Sarah Steinberg of LinkedIn: women may be included in the AI economy, "but not in the
  roles most likely to drive long-term economic mobility, leadership, and decision-making power."

The teams of the exercises, CityVoice and the shares of the residents are made up by the course. Not legal advice.
The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-diverse-teams"
LANGS = ("en", "nl")

COLUMNS = ["gender", "age", "field", "role"]


def _team(rows: list) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=COLUMNS)


# The made-up team that builds CityVoice, a voice assistant for the service desk of a city: one row per person.
TEAM = _team([
    ("man", "30-49", "software", "lead"),
    ("man", "30-49", "data", "lead"),
    ("man", "50-64", "software", "lead"),
    ("woman", "under 30", "software", "member"),
    ("man", "under 30", "software", "member"),
    ("woman", "30-49", "design", "member"),
    ("man", "under 30", "data", "member"),
    ("nonbinary", "under 30", "design", "member"),
    ("man", "30-49", "software", "member"),
    ("woman", "under 30", "data", "member"),
    ("man", "30-49", "software", "member"),
    ("man", "50-64", "data", "member"),
])

# A second made-up team of eight, with advisors besides leads and members, so that the check has a second table.
OTHER = _team([
    ("woman", "30-49", "software", "lead"),
    ("man", "50-64", "data", "lead"),
    ("woman", "under 30", "design", "member"),
    ("man", "under 30", "software", "member"),
    ("nonbinary", "30-49", "data", "member"),
    ("woman", "30-49", "software", "member"),
    ("man", "65+", "law", "advisor"),
    ("woman", "50-64", "design", "advisor"),
])

# The shares of the adult residents of the city in each group, made up by the course.
POPULATION = {
    "gender": {"woman": 0.50, "man": 0.49, "nonbinary": 0.01},
    "age": {"under 30": 0.18, "30-49": 0.32, "50-64": 0.25, "65+": 0.25},
}

AGES = list(POPULATION["age"])   # the age groups, from young to old


def shares(team, column):
    return team.groupby(column).size() / len(team)


def short(share, population):
    found = []
    for group in population:
        if share.get(group, 0) < population[group]:
            found.append(group)
    return found


def leads(team, column):
    deciders = team[team["role"] == "lead"]
    return deciders.groupby(column).size()


# The shares of TEAM in each group, per column, as dicts, worked out by the course.
SHARES = {column: {k: float(v) for k, v in shares(TEAM, column).items()} for column in ("gender", "age", "field")}


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up team."""
    return {
        "people": len(TEAM),
        "fields": TEAM.groupby("field").size().to_dict(),
        "gender": {k: round(v, 2) for k, v in SHARES["gender"].items()},
        "age": {k: round(v, 2) for k, v in SHARES["age"].items()},
        "short_gender": short(SHARES["gender"], POPULATION["gender"]),
        "short_age": short(SHARES["age"], POPULATION["age"]),
        "leads_gender": leads(TEAM, "gender").to_dict(),
        "leads_age": leads(TEAM, "age").to_dict(),
        "other_leads": leads(OTHER, "gender").to_dict(),
        "one_person": round(1 / len(TEAM), 3),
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

GROUP_NAMES = {
    "en": {"woman": "woman", "man": "man", "nonbinary": "nonbinary", "under 30": "under 30", "30-49": "30-49",
           "50-64": "50-64", "65+": "65+", "software": "software", "data": "data", "design": "design", "law": "law",
           "lead": "lead", "member": "member", "advisor": "advisor"},
    "nl": {"woman": "vrouw", "man": "man", "nonbinary": "non-binair", "under 30": "onder 30", "30-49": "30-49",
           "50-64": "50-64", "65+": "65+", "software": "software", "data": "data", "design": "design", "law": "recht",
           "lead": "leidinggevende", "member": "teamlid", "advisor": "adviseur"},
}

IDEA_TEXT = {
    "en": {
        "title": "Twelve builders and the residents",
        "caption": "Share per group: the team (dot) and the residents (ring)",
        "heads": {"age": "Age", "gender": "Gender"},
        "nobody": "nobody",
        "note": "Team and residents made up by the course",
        "alt": "Dots and rings for the share of each group in the team of twelve that builds CityVoice, and among the "
               "residents of the city. Age: under 30, 0.42 in the team against 0.18; 30 to 49, 0.42 against 0.32; 50 "
               "to 64, 0.17 against 0.25; 65 or older, nobody in the team against 0.25. Gender: woman, 0.25 against "
               "0.50; man, 0.67 against 0.49; nonbinary, 0.08 against 0.01.",
    },
    "nl": {
        "title": "Twaalf bouwers en de inwoners",
        "caption": "Aandeel per groep: het team (stip) en de inwoners (ring)",
        "heads": {"age": "Leeftijd", "gender": "Gender"},
        "nobody": "niemand",
        "note": "Team en inwoners verzonnen door de course",
        "alt": "Stippen en ringen voor het aandeel van elke groep in het team van twaalf achter CityVoice, en onder de "
               "inwoners van de stad. Leeftijd: onder 30, 0,42 in het team tegen 0,18; 30 tot 49, 0,42 tegen 0,32; 50 "
               "tot 64, 0,17 tegen 0,25; 65 of ouder, niemand in het team tegen 0,25. Gender: vrouw, 0,25 tegen 0,50; "
               "man, 0,67 tegen 0,49; non-binair, 0,08 tegen 0,01.",
    },
}

_GX, _GW = 96.0, 150.0   # the track of each row: its left side, and the width of a share of 1


def _share_text(v: float, lang: str) -> str:
    """A share as the text writes it, with two decimals: 0.42, or 0,42 in Dutch."""
    text_ = f"{v:.2f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _sx(v: float, top: float = 1.0) -> float:
    """Where a share sits on the track, kept on the track."""
    if not isinstance(v, (int, float)) or math.isnan(v):
        return _GX
    return _GX + _GW * min(max(v, 0.0), top) / top


def _circle(x: float, y: float, r: float, fill: str, stroke: str, width: float = 1.4) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill};stroke:{stroke};stroke-width:{width}"/>'


def idea_picture(lang: str) -> str:
    """For each age group and each gender, a dot for the share in TEAM and a ring for the share among the residents,
    joined by a line: the gap. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    names = GROUP_NAMES[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    y = 50.0
    for column in ("age", "gender"):
        parts.append(_t(8, y, w["heads"][column], 9.5, 700, ink))
        y += 8
        for group, resident in POPULATION[column].items():
            mine = SHARES[column].get(group, 0.0)
            cy = y + 7
            parts += [_t(16, cy + 3, names[group], 9, 500, ink2),
                      _line(_GX, cy, _GX + _GW, cy, ink3, 0.6, "1 2"),
                      _line(_sx(min(mine, resident)), cy, _sx(max(mine, resident)), cy, ink2, 2),
                      _circle(_sx(resident), cy, 4, "var(--ea-page)", ink2),
                      _circle(_sx(mine), cy, 3.6, ink, ink)]
            label = w["nobody"] if group not in SHARES[column] else _share_text(mine, lang)
            parts.append(_t(322, cy + 3, f"{label} · {_share_text(resident, lang)}", 8.5, 700, ink, "end"))
            y += 16
        y += 8
    for k, v in enumerate((0.0, 0.25, 0.5, 0.75)):
        x = _sx(v)
        parts += [_line(x, y - 4, x, y - 1, ink3, 1), _t(x, y + 8, _share_text(v, lang), 8, 500, ink2, "middle")]
    parts.append(_t(8, y + 24, w["note"], 8, 500, ink3))
    return _svg(y + 30, w["alt"], parts)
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


# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "shares": {
            "title": "Your shares for the team of CityVoice",
            "intro": "A row for each group, by gender and by age: the bar shows the share by your "
                     "`shares(C.TEAM, column)`, the upright line the share among the residents. A dashed outline: "
                     "where yours differs from what the course gives.",
            "none": "Here come the rows, once `shares(team, column)` gives back a Series with a number for each group.",
            "right": "Right: two thirds of the team are men, against about half of the residents, and the age groups "
                     "under 50 are bigger in the team than in the city. The row for 65 or older stays empty: nobody "
                     "in the team is that old, so `groupby` does not even list the group.",
            "counts": "Your bars show how many people each group has, not which share of the team. What do you divide "
                      "the count by?",
            "percent": "Your numbers are percentages, 100 times the share. `C.POPULATION` holds shares between 0 and "
                       "1: what happens without the 100?",
            "letters": "Your numbers are too big: you divide by `len(column)`, the number of letters in the name of "
                       "the column. How many rows does `team` have?",
            "fixed": "Your function gives the shares by gender, whatever `column` asks for. Which name holds the "
                     "column to count by?",
            "off": "The rows with a dashed outline differ from what the course gives: the count of each group, divided "
                   "by the number of people in `team`.",
            "elsewhere": "Right for the team of twelve, but not for the other teams of the check. Does your function "
                         "divide by the size of `team`, whatever that is?",
            "no_row": "no row",
        },
        "short": {
            "title": "Your short for the team of CityVoice",
            "intro": "A row for each group of the residents, by gender and by age: the bar shows the share in the "
                     "team, the upright line the share among the residents, and the box on the right is filled when "
                     "your `short` gives the group. A dashed outline: where yours differs from what the course gives.",
            "none": "Here come the rows, once `short(share, population)` gives back a list of groups.",
            "right": "Right: women are short in the team, and so are the residents of 50 to 64 and of 65 or older. "
                     "The last group has nobody at all in the team; only a function that counts a missing group as 0 "
                     "finds it.",
            "skip": "Your list misses 65 or older: nobody in the team is that old, so the group is not in `share`. "
                    "Which share does a missing group have?",
            "over": "Your list holds the groups that are bigger in the team than among the residents. Which way round "
                    "does the comparison go?",
            "everything": "Your list holds every group. Does your condition compare the share of `group` in the team "
                          "with `population[group]`?",
            "off": "The rows with a dashed outline differ from what the course gives: the groups whose share in the "
                   "team, or 0 when they are missing, is lower than among the residents.",
            "elsewhere": "Right for the team of CityVoice, but not for the other cases of the check. What does your "
                         "function do with a group whose share in the team is the same as among the residents?",
            "mark": "short",
        },
        "leads": {
            "title": "Your leads for the team of CityVoice",
            "intro": "A row for each group, by gender and by age: the track shows how many people of the team are in "
                     "the group, the bar how many of them are leads by your `leads(C.TEAM, column)`. A dashed "
                     "outline: where yours differs from what the course gives.",
            "none": "Here come the rows, once `leads(team, column)` gives back a Series with a count for each group.",
            "right": "Right: the three leads are all men, two of 30 to 49 and one of 50 to 64. The team has three "
                     "women and a nonbinary member, but none of these four decides.",
            "members": "Your bars count the members, the people who are not leads. Which value of `\"role\"` marks the "
                       "people who decide?",
            "everyone": "Your bars count everyone in the team. Which rows should `deciders` keep?",
            "nobody": "Your function finds no lead at all. Does your condition look at the column `\"role\"`?",
            "off": "The rows with a dashed outline differ from what the course gives: per group, the rows of `team` "
                   "whose role is `\"lead\"`.",
            "elsewhere": "Right for the team of CityVoice, in which everyone is a lead or a member, but not for the "
                         "other cases of the check. What about an advisor?",
            "of": "{n} of {m}",
        },
        "heads": {"age": "Age", "gender": "Gender"},
        "yours": {"shares": "yours: shares", "short": "yours: short", "leads": "yours: leads"},
        "alt": {"shares": "Your shares for the team of CityVoice: {rows}.",
                "short": "Your short for the team of CityVoice: {rows}.",
                "leads": "Your leads for the team of CityVoice: {rows}."},
    },
    "nl": {
        "shares": {
            "title": "Je shares voor het team van CityVoice",
            "intro": "Een rij voor elke groep, per gender en per leeftijd: de balk toont het aandeel volgens je "
                     "`shares(C.TEAM, column)`, de verticale lijn het aandeel onder de inwoners. Een streepjesrand: "
                     "waar het jouwe verschilt van wat de course geeft.",
            "none": "Hier komen de rijen, zodra `shares(team, column)` een Series met een getal voor elke groep "
                    "teruggeeft.",
            "right": "Goed: twee derde van het team is man, tegen ongeveer de helft van de inwoners, en de "
                     "leeftijdsgroepen onder 50 zijn in het team groter dan in de stad. De rij voor 65 of ouder blijft "
                     "leeg: niemand in het team is zo oud, dus noemt `groupby` de groep niet eens.",
            "counts": "Je balken tonen hoeveel mensen elke groep heeft, niet welk aandeel van het team. Waardoor deel "
                      "je het aantal?",
            "percent": "Je getallen zijn percentages, 100 keer het aandeel. `C.POPULATION` bevat aandelen tussen 0 en "
                       "1: wat gebeurt er zonder de 100?",
            "letters": "Je getallen zijn te groot: je deelt door `len(column)`, het aantal letters in de naam van de "
                       "kolom. Hoeveel rijen heeft `team`?",
            "fixed": "Je functie geeft de aandelen per gender, wat `column` ook vraagt. Welke naam bevat de kolom "
                     "voor het tellen?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: het aantal van elke groep, "
                   "gedeeld door het aantal mensen in `team`.",
            "elsewhere": "Goed voor het team van twaalf, maar niet voor de andere teams van de check. Deelt je functie "
                         "door de grootte van `team`, hoe groot het team ook is?",
            "no_row": "geen rij",
        },
        "short": {
            "title": "Je short voor het team van CityVoice",
            "intro": "Een rij voor elke groep van de inwoners, per gender en per leeftijd: de balk toont het aandeel "
                     "in het team, de verticale lijn het aandeel onder de inwoners, en het vak rechts is gevuld als "
                     "je `short` de groep geeft. Een streepjesrand: waar het jouwe verschilt van wat de course geeft.",
            "none": "Hier komen de rijen, zodra `short(share, population)` een lijst met groepen teruggeeft.",
            "right": "Goed: vrouwen zijn in het team ondervertegenwoordigd, en de inwoners van 50 tot 64 en van 65 of "
                     "ouder ook. De laatste groep heeft helemaal niemand in het team; alleen een functie met 0 voor "
                     "een ontbrekende groep vindt deze groep.",
            "skip": "Je lijst mist 65 of ouder: niemand in het team is zo oud, dus staat de groep niet in `share`. "
                    "Welk aandeel heeft een ontbrekende groep?",
            "over": "Je lijst bevat de groepen met een groter aandeel in het team dan onder de inwoners. Welke kant op "
                    "hoort de vergelijking?",
            "everything": "Je lijst bevat elke groep. Vergelijkt je voorwaarde het aandeel van `group` in het team "
                          "met `population[group]`?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: de groepen met een kleiner "
                   "aandeel in het team dan onder de inwoners, met 0 voor een ontbrekende groep.",
            "elsewhere": "Goed voor het team van CityVoice, maar niet voor de andere gevallen van de check. Wat doet je "
                         "functie met een groep met in het team hetzelfde aandeel als onder de inwoners?",
            "mark": "tekort",
        },
        "leads": {
            "title": "Je leads voor het team van CityVoice",
            "intro": "Een rij voor elke groep, per gender en per leeftijd: de baan toont hoeveel mensen van het team "
                     "in de groep zitten, de balk hoeveel daarvan leidinggevende zijn volgens je "
                     "`leads(C.TEAM, column)`. Een streepjesrand: waar het jouwe verschilt van wat de course geeft.",
            "none": "Hier komen de rijen, zodra `leads(team, column)` een Series met een aantal voor elke groep "
                    "teruggeeft.",
            "right": "Goed: de drie leidinggevenden zijn allemaal man, twee van 30 tot 49 en één van 50 tot 64. Het "
                     "team heeft drie vrouwen en een non-binair teamlid, maar niemand van deze vier beslist mee.",
            "members": "Je balken tellen de gewone teamleden, de mensen zonder leiding. Welke waarde van `\"role\"` "
                       "hoort bij de mensen met de beslissingen?",
            "everyone": "Je balken tellen iedereen in het team. Welke rijen horen in `deciders`?",
            "nobody": "Je functie vindt geen enkele leidinggevende. Kijkt je voorwaarde naar de kolom `\"role\"`?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: per groep de rijen van `team` "
                   "met de rol `\"lead\"`.",
            "elsewhere": "Goed voor het team van CityVoice, met alleen leidinggevenden en gewone teamleden, maar niet "
                         "voor de andere gevallen van de check. Hoe zit het met een adviseur?",
            "of": "{n} van {m}",
        },
        "heads": {"age": "Leeftijd", "gender": "Gender"},
        "yours": {"shares": "jouw shares", "short": "jouw short", "leads": "jouw leads"},
        "alt": {"shares": "Je shares voor het team van CityVoice: {rows}.",
                "short": "Je short voor het team van CityVoice: {rows}.",
                "leads": "Je leads voor het team van CityVoice: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_COLUMNS = ("gender", "age")   # the columns the pictures show, in this order
_ROW = 17.0                    # the height of a row


def _values(got) -> dict | None:
    """The learner's Series or dict as {group: number}, or None when it is not one with numbers."""
    if isinstance(got, pd.Series):
        items = list(got.items())
    elif isinstance(got, dict):
        items = list(got.items())
    else:
        return None
    out = {}
    for k, v in items:
        v = v.item() if hasattr(v, "item") else v
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None
        out[str(k)] = float(v)
    return out


def _close(a, b) -> bool:
    """Two numbers that are the same, up to the last digits of a float; None is only the same as None."""
    if a is None or b is None:
        return a is None and b is None
    if math.isnan(a) or math.isnan(b):
        return math.isnan(a) and math.isnan(b)
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


def _same_values(a, b) -> bool:
    """The same groups with the same numbers, in any order: two Series or dicts of numbers. Anything else compares as
    a value."""
    if isinstance(a, pd.DataFrame) and isinstance(b, pd.DataFrame):
        return check.same_value(a, b)
    va, vb = _values(a), _values(b)
    if va is None or vb is None:
        if isinstance(a, (pd.Series, pd.DataFrame, dict)) or isinstance(b, (pd.Series, pd.DataFrame, dict)):
            return False
        return check.same_value(a, b)
    return set(va) == set(vb) and all(_close(va[k], vb[k]) for k in vb)


def _groups(got) -> list | None:
    """The learner's list of groups as a list of texts, or None when it is not a list, tuple or set of texts."""
    if not isinstance(got, (list, tuple, set)) or not all(isinstance(g, str) for g in got):
        return None
    return list(got)


def _same_groups(a, b) -> bool:
    """The same groups, in any order, each as often."""
    ga, gb = _groups(a), _groups(b)
    if ga is None or gb is None:
        return check.same_value(a, b)
    return sorted(ga) == sorted(gb)


def _number_text(v: float, lang: str) -> str:
    """A number of the learner's as the picture shows it: a share with two decimals, a big number with one."""
    if math.isnan(v):
        return "nan"
    if v.is_integer() and v != 0:
        text_ = str(int(v))
    else:
        text_ = f"{v:.1f}" if abs(v) >= 10 else f"{v:.2f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _shown(v):
    """{got} and {want} in a message: a Series or a dict as its groups and numbers, a list as Python writes it."""
    if _values(v) is not None:
        items = [(k, x.item() if hasattr(x, "item") else x) for k, x in v.items()]
        return "{" + ", ".join(f'"{html.escape(str(k))}": {_written_number(x)}' for k, x in items) + "}"
    if isinstance(v, pd.DataFrame):
        return {"en": f"a table of {len(v)} rows", "nl": f"een tabel van {len(v)} rijen"}
    if isinstance(v, (list, tuple)) and all(isinstance(g, str) for g in v):
        return "[" + ", ".join(f'"{html.escape(g)}"' for g in v) + "]"
    return check._as_value(v)


def _written_number(x) -> str:
    """A number in a message: a count as 3, a share as 0.67 (rounded), a whole float as 1.0."""
    if isinstance(x, int):
        return str(x)
    if math.isnan(x):
        return "nan"
    if x.is_integer():
        return f"{x:.1f}"
    return f"{round(x, 2):g}"


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _outline(y: float) -> str:
    return _rect(_GX - 2.5, y - 1.5, 322 - _GX + 5, 16, "none", "var(--ea-ink)", "2 1.5", rx=3)


def _figure(name: str, lang: str, parts: list, y: float, off: bool, rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    pred, loss = _COLORS[0], _COLORS[1]
    parts.insert(0, _t(322, 11, words_["yours"][name], 10.5, 700, loss if off else pred, "end"))
    alt = words_["alt"][name].format(rows=", ".join(rows))
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


def _none(name: str, lang: str) -> str:
    w = YOURS_TEXT[lang][name]
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _matches(got: dict, make, args) -> bool:
    """True when the learner's numbers on every column are those of make, a known wrong version."""
    for column in _COLUMNS:
        values = _values(_call(lambda column=column: make(*args(column))))
        if values is None or set(values) != set(got[column]) or not all(
                _close(got[column][k], v) for k, v in values.items()):
            return False
    return True


def shares_picture(seen) -> str:
    """For each group by gender and by age, a bar for the learner's share of C.TEAM and an upright line for the share
    among the residents."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["shares"]
    names = GROUP_NAMES[lang]
    fn = _fn(seen)
    got = {} if fn is not None else None
    for column in _COLUMNS:
        if got is None:
            break
        values = _values(_call(lambda column=column: fn(TEAM.copy(), column)))
        got = None if values is None else got | {column: values}
    if got is None:
        return _none("shares", lang)
    pred, loss, ink, ink2, ink3 = _COLORS
    off, parts, rows = False, [], []
    y = 22.0
    for column in _COLUMNS:
        parts.append(_t(8, y + 9, YOURS_TEXT[lang]["heads"][column], 9.5, 700, ink))
        y += 16
        groups = list(POPULATION[column]) + [g for g in got[column] if g not in POPULATION[column]]
        for group in groups:
            want = SHARES[column].get(group)
            mine = got[column].get(group)
            right_ = _close(mine, want)
            off = off or not right_
            label = names.get(group, group)
            parts += [_t(16, y + 9, label, 9, 500, ink2), _rect(_GX, y + 1, _GW, 11, "none", ink3, rx=2)]
            if mine is not None:
                parts.append(_rect(_GX, y + 1, _sx(mine) - _GX, 11,
                                   "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                                   pred if right_ else loss, rx=2))
            if group in POPULATION[column]:
                x = _sx(POPULATION[column][group])
                parts.append(_line(x, y - 1, x, y + 14, ink, 1.6))
            if not right_:
                parts.append(_outline(y))
            shown = w["no_row"] if mine is None else _number_text(mine, lang)
            parts.append(_t(322, y + 9.5, shown, 9, 700, (pred if right_ else loss) if mine is not None else ink3,
                            "end"))
            rows.append(f"{label}: {shown}")
            y += _ROW
        y += 4

    def counts(team, column):
        return team.groupby(column).size()

    def percent(team, column):
        return team.groupby(column).size() / len(team) * 100

    def letters(team, column):
        return team.groupby(column).size() / len(column)

    def fixed(team, column):
        return team.groupby("gender").size() / len(team)

    if off:
        note = next((_note(w[key], _LOSS_UI) for key, make in
                     (("counts", counts), ("percent", percent), ("letters", letters), ("fixed", fixed))
                     if _matches(got, make, lambda column, make=make: (TEAM.copy(), column))),
                    _note(w["off"], _LOSS_UI))
    elif _elsewhere(seen, fn, shares, _same_values):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("shares", lang, parts, y, off, rows, note)


def short_picture(seen) -> str:
    """For each group of the residents by gender and by age, a bar for the share in C.TEAM, an upright line for the
    share among the residents, and a box that is filled when the learner's short gives the group."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["short"]
    names = GROUP_NAMES[lang]
    fn = _fn(seen)
    got = {} if fn is not None else None
    for column in _COLUMNS:
        if got is None:
            break
        found_ = _groups(_call(lambda column=column: fn(dict(SHARES[column]), dict(POPULATION[column]))))
        got = None if found_ is None else got | {column: found_}
    if got is None:
        return _none("short", lang)
    pred, loss, ink, ink2, ink3 = _COLORS
    off, parts, rows = False, [], []
    y = 22.0
    for column in _COLUMNS:
        parts.append(_t(8, y + 9, YOURS_TEXT[lang]["heads"][column], 9.5, 700, ink))
        y += 16
        want = short(SHARES[column], POPULATION[column])
        groups = list(POPULATION[column]) + [g for g in got[column] if g not in POPULATION[column]]
        for group in groups:
            mine = group in got[column]
            right_ = mine == (group in want)
            off = off or not right_
            label = names.get(group, group)
            share = SHARES[column].get(group, 0.0)
            parts += [_t(16, y + 9, label, 9, 500, ink2), _rect(_GX, y + 1, 120, 11, "none", ink3, rx=2),
                      _rect(_GX, y + 1, 120 * min(share, 1.0), 11, "var(--ea-inset)", ink2, rx=2)]
            if group in POPULATION[column]:
                x = _GX + 120 * POPULATION[column][group]
                parts.append(_line(x, y - 1, x, y + 14, ink, 1.6))
            parts.append(_rect(272, y + 0.5, 50, 12, ("var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)")
                               if mine else "none", (pred if right_ else loss) if mine else ink3, rx=2))
            if mine:
                parts.append(_t(297, y + 9.5, w["mark"], 8.5, 700, pred if right_ else loss, "middle"))
            if not right_:
                parts.append(_rect(269.5, y - 2, 55, 17, "none", ink, "2 1.5", rx=3))
            rows.append(f"{label}: {w['mark'] if mine else '-'}")
            y += _ROW
        y += 4
    if off:
        found_ = {column: set(got[column]) for column in _COLUMNS}
        skipped = {column: {g for g in short(SHARES[column], POPULATION[column]) if g in SHARES[column]}
                   for column in _COLUMNS}
        over = {column: {g for g in POPULATION[column] if SHARES[column].get(g, 0) > POPULATION[column][g]}
                for column in _COLUMNS}
        if found_ == skipped:
            key = "skip"
        elif found_ == over:
            key = "over"
        elif all(found_[column] >= set(POPULATION[column]) for column in _COLUMNS):
            key = "everything"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, short, _same_groups):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("short", lang, parts, y, off, rows, note)


def leads_picture(seen) -> str:
    """For each group of C.TEAM by gender and by age, a track for the people in the group and a bar for the learner's
    count of leads."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["leads"]
    names = GROUP_NAMES[lang]
    fn = _fn(seen)
    got = {} if fn is not None else None
    for column in _COLUMNS:
        if got is None:
            break
        values = _values(_call(lambda column=column: fn(TEAM.copy(), column)))
        got = None if values is None else got | {column: values}
    if got is None:
        return _none("leads", lang)
    pred, loss, ink, ink2, ink3 = _COLORS
    off, parts, rows = False, [], []
    y = 22.0
    top = max(int(TEAM.groupby(column).size().max()) for column in _COLUMNS)
    for column in _COLUMNS:
        parts.append(_t(8, y + 9, YOURS_TEXT[lang]["heads"][column], 9.5, 700, ink))
        y += 16
        sizes = TEAM.groupby(column).size()
        want = leads(TEAM, column)
        groups = [g for g in POPULATION[column] if g in sizes.index]
        groups += [g for g in got[column] if g not in groups]
        for group in groups:
            full = int(sizes[group]) if group in sizes.index else 0
            mine = got[column].get(group, 0.0)
            course = float(want[group]) if group in want.index else 0.0
            right_ = _close(mine, course)
            off = off or not right_
            label = names.get(group, group)
            width = _GW * max(full, 1) / top
            parts += [_t(16, y + 9, label, 9, 500, ink2), _rect(_GX, y + 1, width, 11, "none", ink3, rx=2)]
            if mine > 0:
                parts.append(_rect(_GX, y + 1, width * min(mine, max(full, 1)) / max(full, 1), 11,
                                   "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                                   pred if right_ else loss, rx=2))
            if not right_:
                parts.append(_outline(y))
            shown = w["of"].format(n=_number_text(mine, lang) if not mine.is_integer() else int(mine), m=full)
            parts.append(_t(322, y + 9.5, shown, 9, 700, pred if right_ else loss, "end"))
            rows.append(f"{label}: {shown}")
            y += _ROW
        y += 4

    def members(team, column):
        return team[team["role"] == "member"].groupby(column).size()

    def everyone(team, column):
        return team.groupby(column).size()

    if off:
        if all(not any(v for v in got[column].values()) for column in _COLUMNS):
            key = "nobody"
        else:
            key = next((k for k, make in (("members", members), ("everyone", everyone))
                        if _matches(got, make, lambda column: (TEAM.copy(), column))), "off")
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, leads, _same_values):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("leads", lang, parts, y, off, rows, note)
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
    """A dict of the lesson's, written in the check's messages by its name, such as C.POPULATION["age"]; the learner's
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


def _named(value: dict) -> Named:
    """A dict made up for a case, written as Python writes it, with double quotes."""
    return Named(value, "{" + ", ".join(f'"{k}": {v!r}' for k, v in value.items()) + "}")


_TEAM = Table(TEAM, "C.TEAM")
_OTHER = Table(OTHER, "C.OTHER")
_FIRST = Table(TEAM.head(4), "C.TEAM.head(4)")
_MEMBERS = Table(TEAM.tail(9), "C.TEAM.tail(9)")
_SHARES_GENDER = Named(SHARES["gender"], 'C.SHARES["gender"]')
_SHARES_AGE = Named(SHARES["age"], 'C.SHARES["age"]')
_POP_GENDER = Named(POPULATION["gender"], 'C.POPULATION["gender"]')
_POP_AGE = Named(POPULATION["age"], 'C.POPULATION["age"]')


# exercise 1: shares, the share of the team in each group of a column
def _sr(fill: str) -> str:
    return f"def shares(team, column):\n    return {fill}\n"


_SR_START = _sr("...")
_SR = _sr("team.groupby(column).size() / len(team)")
_SR_RETURN = "    return team.groupby(column).size() / len(team)\n"
_SR_TWELVE = _sr("team.groupby(column).size() / 12")
_SR_COUNTS = _sr("team.groupby(column).size()")
_SR_PERCENT = _sr("team.groupby(column).size() / len(team) * 100")
_SR_LETTERS = _sr("team.groupby(column).size() / len(column)")
_SR_REVERSE = _sr("len(team) / team.groupby(column).size()")
_SR_GENDER = _sr('team.groupby("gender").size() / len(team)')
_SR_COUNT = _sr("team.groupby(column).count() / len(team)")
_SR_TEXT = _sr('"team.groupby(column).size() / len(team)"')
_SR_QUOTED = _sr('team.groupby("column").size() / len(team)')


# exercise 2: short, the groups of a population whose share in the team is lower
def _st(fill: str) -> str:
    return ("def short(share, population):\n    found = []\n    for group in population:\n"
            f"        if {fill}:\n            found.append(group)\n    return found\n")


_ST_START = _st("...")
_ST = _st("share.get(group, 0) < population[group]")
_ST_SKIP = _st("group in share and share[group] < population[group]")
_ST_OVER = _st("share.get(group, 0) > population[group]")
_ST_EQUAL = _st("share.get(group, 0) <= population[group]")
_ST_KEY = _st("share[group] < population[group]")
_ST_NONE = _st("share.get(group) < population[group]")
_ST_TEXT = _st('"share.get(group, 0) < population[group]"')


# exercise 3: leads, the leads of a team per group of a column
def _ld(fill: str) -> str:
    return f"def leads(team, column):\n    deciders = team[{fill}]\n    return deciders.groupby(column).size()\n"


_LD_START = _ld("...")
_LD = _ld('team["role"] == "lead"')
_LD_NOT_MEMBER = _ld('team["role"] != "member"')
_LD_MEMBERS = _ld('team["role"] == "member"')
_LD_COLUMN = _ld('team[column] == "lead"')
_LD_EVERYONE = "def leads(team, column):\n    deciders = team\n    return deciders.groupby(column).size()\n"
_LD_ROLE = _ld('team[role] == "lead"')
_LD_LEAD = _ld('team["role"] == lead')
_LD_ASSIGN = _ld('team["role"] = "lead"')
_LD_MASK = ('def leads(team, column):\n    deciders = team["role"] == "lead"\n'
            "    return deciders.groupby(column).size()\n")

# The visible cases of shares use the team of twelve, so that a function that divides by 12 gives the same; the hidden
# cases hold the team of eight and parts of the team of twelve. The visible cases of short have every group of the
# population in the team, so that a function that skips the groups missing from share gives the same; in the hidden
# cases, nobody in the team is 65 or older. The visible cases of leads have only leads and members, so that a function
# that keeps everyone who is not a member gives the same; in the hidden cases, C.OTHER has two advisors.


def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a column the table does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _name_error(name: str):
    """A test on a NameError for name, such as a word that misses its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and f"'{name}'" in str(e)
    return test


def _missing_group(e: BaseException) -> bool:
    """A KeyError for a group of the population that is missing from the shares of the team."""
    return isinstance(e, KeyError) and bool(e.args) and isinstance(e.args[0], str) and e.args[0] not in COLUMNS


def _none_compare(e: BaseException) -> bool:
    """A TypeError from comparing None with a number."""
    return isinstance(e, TypeError) and "'NoneType' and 'float'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "shares": FunctionBox(
        name="shares",
        function="shares",
        start=_SR_START,
        solution=_SR,
        visible=[(_TEAM, "gender"), (_TEAM, "age")],
        hidden=[(_OTHER, "gender"), (_TEAM, "role"), (_OTHER, "age"), (_FIRST, "age"), (_TEAM, "field"),
                (_OTHER, "role")],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=shares_picture,
        mistakes=[
            Mistake("counts", wrong=_SR_COUNTS,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the number of people in "
                       "each group, not their share of the team. What do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft het aantal mensen in elke "
                       "groep, niet het aandeel van de groep in het team. Waardoor deel je?"),
            Mistake("percent", wrong=_SR_PERCENT,
                    en="`{call}` gives {got}, and it should give {want}: your function gives percentages. "
                       "`C.POPULATION` holds shares between 0 and 1: what happens without the `* 100`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft percentages. `C.POPULATION` "
                       "bevat aandelen tussen 0 en 1: wat gebeurt er zonder de `* 100`?"),
            Mistake("letters", wrong=_SR_LETTERS,
                    en="`{call}` gives {got}, and it should give {want}: `len(column)` is the number of letters in "
                       "the name of the column. How many rows does `team` have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(column)` is het aantal letters in de naam "
                       "van de kolom. Hoeveel rijen heeft `team`?"),
            Mistake("reverse", wrong=_SR_REVERSE,
                    en="`{call}` gives {got}, and it should give {want}: your function divides the size of the team "
                       "by the count of each group. Which of the two comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie deelt de grootte van het team door "
                       "het aantal van elke groep. Welke van de twee komt eerst?"),
            Mistake("fixed", wrong=_SR_GENDER,
                    en="`{call}` gives {got}, and it should give {want}: your function always counts by "
                       "`\"gender\"`. Which name holds the column to count by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt altijd per `\"gender\"`. Welke "
                       "naam bevat de kolom voor het tellen?"),
            Mistake("table", wrong=_SR_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: `.count()` gives a table, with a count for "
                       "each of the other columns. Which method counts the rows of each group, once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `.count()` geeft een tabel, met een aantal "
                       "voor elke andere kolom. Welke methode telt de rijen van elke groep, één keer?"),
            Mistake("text", wrong=_SR_TEXT,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your function gives a piece of "
                       "text. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens geeft je functie een stuk "
                       "tekst. Wat gebeurt er zonder de aanhalingstekens?"),
            Mistake("quoted", error=_key_error(("column",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"column\"` with quotes is a column "
                       "named column, and `team` has none. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"column\"` met aanhalingstekens is een "
                       "kolom met de naam column, en `team` heeft zo'n kolom niet. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the count of each group in `column`, divided by the number of "
                            "rows of `team`.",
                      "nl": "Vervang de `...` door het aantal van elke groep in `column`, gedeeld door het aantal "
                            "rijen van `team`."},
            "arguments": _args_text("team, column", {"en": "a table and the name of a column",
                                                     "nl": "een tabel en de naam van een kolom"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function count the rows of "
                            "each group with `groupby` and `.size()`, and divide by the number of rows of `team`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt je functie de rijen van elke groep "
                            "met `groupby` en `.size()`, en deelt je functie door het aantal rijen van `team`?"},
            "almost": {"en": "Right for the cases the check shows first, which use the team of twelve. But `{call}` "
                             "gives {got}, and it should give {want}. Does your function divide by the size of "
                             "`team`, whatever it is?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met het team van twaalf. Maar "
                             "`{call}` geeft {got}, en het moet {want} zijn. Deelt je functie door de grootte van "
                             "`team`, hoe groot het team ook is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which age group has no row at all?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke leeftijdsgroep heeft helemaal geen "
                              "rij?"},
        },
    ),
    "short": FunctionBox(
        name="short",
        function="short",
        start=_ST_START,
        solution=_ST,
        visible=[(_SHARES_GENDER, _POP_GENDER),
                 (_named({"data": 0.25, "software": 0.75}), _named({"data": 0.5, "software": 0.5}))],
        hidden=[(_SHARES_AGE, _POP_AGE), (_named({}), _POP_GENDER), (_named({"woman": 0.5, "man": 0.5}), _POP_GENDER),
                (_named({"design": 0.5, "law": 0.5}), _named({"design": 0.5, "law": 0.5})),
                (_named({"under 30": 0.4, "30-49": 0.6}), _POP_AGE)],
        compare=_same_groups,
        show=_shown,
        first=[_DOTS],
        picture=short_picture,
        mistakes=[
            Mistake("over", wrong=_ST_OVER,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the groups that are bigger "
                       "in the team than in the population. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de groepen met een groter "
                       "aandeel in het team dan in de bevolking. Welke kant op hoort de vergelijking?"),
            Mistake("equal", wrong=_ST_EQUAL,
                    en="`{call}` gives {got}, and it should give {want}: a group with the same share in the team and "
                       "in the population is not short. Which comparison leaves it out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een groep met hetzelfde aandeel in het team en "
                       "in de bevolking heeft geen tekort. Welke vergelijking laat zo'n groep weg?"),
            Mistake("text", wrong=_ST_TEXT,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of "
                       "text, and Python takes any text that is not empty as true. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk "
                       "tekst, en Python ziet elke tekst met inhoud als waar. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("key", error=_missing_group,
                    en="With `{call}`, your function stops with a `KeyError`: a group of `population` is missing from "
                       "`share`, since nobody in the team belongs to it. Which method of a dict gives a value, or a "
                       "default when the key is missing?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: een groep van `population` ontbreekt in "
                       "`share`, want niemand in het team hoort bij deze groep. Welke methode van een dict geeft een "
                       "waarde, of een standaardwaarde bij een ontbrekende key?"),
            Mistake("none", error=_none_compare,
                    en="With `{call}`, your function stops with a `TypeError`: for a group that is missing from "
                       "`share`, `.get` without a default gives `None`, and Python cannot compare `None` with a "
                       "number. Which default stands for nobody?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: voor een groep zonder plek in `share` geeft "
                       "`.get` zonder standaardwaarde `None`, en Python kan `None` niet met een getal vergelijken. "
                       "Welke standaardwaarde staat voor niemand?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the share of `group` in `share`, or 0 when `share` "
                            "does not have it, is lower than `population[group]`.",
                      "nl": "Vervang de `...` door een voorwaarde: het aandeel van `group` in `share`, of 0 als `share` "
                            "de groep niet heeft, is kleiner dan `population[group]`."},
            "arguments": _args_text("share, population",
                                    {"en": "a dict with the share of each group in a team, and a dict with the share "
                                           "of each group in a population",
                                     "nl": "een dict met het aandeel van elke groep in een team, en een dict met het "
                                           "aandeel van elke groep in een bevolking"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each group "
                            "whose share in the team, or 0 when it is missing from `share`, is lower than in "
                            "`population`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke groep met in "
                            "het team een kleiner aandeel dan in `population`, met 0 voor een groep zonder plek in "
                            "`share`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every group of the population is in "
                             "the team. But `{call}` gives {got}, and it should give {want}. Which share does a group "
                             "have that nobody in the team belongs to?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met elke groep van de bevolking "
                             "in het team. Maar `{call}` geeft {got}, en het moet {want} zijn. Welk aandeel heeft een "
                             "groep zonder iemand in het team?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which short group has nobody at all in the "
                              "team?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke groep met een tekort heeft helemaal "
                              "niemand in het team?"},
        },
    ),
    "leads": FunctionBox(
        name="leads",
        function="leads",
        start=_LD_START,
        solution=_LD,
        visible=[(_TEAM, "gender"), (_TEAM, "age")],
        hidden=[(_OTHER, "gender"), (_OTHER, "age"), (_TEAM, "field"), (_MEMBERS, "gender"), (_OTHER, "field")],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=leads_picture,
        mistakes=[
            Mistake("members", wrong=_LD_MEMBERS,
                    en="`{call}` gives {got}, and it should give {want}: your function counts the members, the people "
                       "who are not leads. Which value of `\"role\"` marks the leads?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt de gewone teamleden, de mensen "
                       "zonder leiding. Welke waarde van `\"role\"` hoort bij de leidinggevenden?"),
            Mistake("everyone", wrong=_LD_EVERYONE,
                    en="`{call}` gives {got}, and it should give {want}: your function counts everyone in the team. "
                       "Which rows should `deciders` keep?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt iedereen in het team. Welke "
                       "rijen horen in `deciders`?"),
            Mistake("column", wrong=_LD_COLUMN,
                    en="`{call}` gives {got}, and it should give {want}: your function looks for `\"lead\"` in the "
                       "column `column`, such as `\"gender\"`, where it never stands. Which column holds the role?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie zoekt `\"lead\"` in de kolom "
                       "`column`, zoals `\"gender\"`, en daar staat `\"lead\"` nooit. Welke kolom bevat de rol?"),
            Mistake("role", error=_name_error("role"),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `role` is a name, and "
                       "your function has no such name. How do you write the name of a column?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `role` een naam, "
                       "en je functie kent deze naam niet. Hoe schrijf je de naam van een kolom?"),
            Mistake("lead", error=_name_error("lead"),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `lead` is a name, and "
                       "your function has no such name. How do you write a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `lead` een naam, "
                       "en je functie kent deze naam niet. Hoe schrijf je een stuk tekst?"),
            Mistake("mask", error=_key_error(("gender", "age", "field")),
                    en="With `{call}`, your function stops with a `KeyError`: `deciders` holds a column of `True` and "
                       "`False`, not the rows of `team`. Which brackets keep the rows where the condition holds?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `deciders` bevat een kolom met `True` en "
                       "`False`, niet de rijen van `team`. Welke haken houden de rijen over waar de voorwaarde "
                       "klopt?"),
            Mistake("assign", syntax=r'\[\s*"role"\s*\]\s*=(?!=)',
                    en="Python stops at `{line}`: one `=` gives a name a value, and inside the square brackets you "
                       "compare. Which sign compares two values?",
                    nl="Python stopt bij `{line}`: één `=` geeft een naam een waarde, en binnen de vierkante haken "
                       "vergelijk je. Welk teken vergelijkt twee waarden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: the column `\"role\"` of `team` is `\"lead\"`.",
                      "nl": "Vervang de `...` door de voorwaarde: de kolom `\"role\"` van `team` is `\"lead\"`."},
            "arguments": _args_text("team, column", {"en": "a table and the name of a column",
                                                     "nl": "een tabel en de naam van een kolom"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `deciders` keep the rows of `team` "
                            "whose `\"role\"` is `\"lead\"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt `deciders` de rijen van `team` met "
                            "`\"lead\"` als `\"role\"` over?"},
            "almost": {"en": "Right for the cases the check shows first, in which everyone is a lead or a member. But "
                             "`{call}` gives {got}, and it should give {want}. Is an advisor a lead?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met alleen leidinggevenden en "
                             "gewone teamleden. Maar `{call}` geeft {got}, en het moet {want} zijn. Is een adviseur "
                             "een leidinggevende?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the three women are leads?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de drie vrouwen zijn "
                              "leidinggevende?"},
        },
    ),
}

REQUIRED = ["shares", "short", "leads", "duty"]

CASES = [
    ("shares", _SR_START, "empty", None),
    ("shares", "", "empty", None),
    ("shares", _SR, "correct", None),
    ("shares", _sr("team[column].value_counts() / len(team)"), "correct", None),
    ("shares", _sr("team[column].value_counts(normalize=True)"), "correct", None),
    ("shares", _sr("team.groupby(column).size() / team.groupby(column).size().sum()"), "correct", None),
    ("shares", _sr("team.groupby(column).size() / team.shape[0]"), "correct", None),
    ("shares", _SR_TWELVE, "almost", None),
    ("shares", _SR_COUNTS, "wrong", "counts"),
    ("shares", _SR_PERCENT, "wrong", "percent"),
    ("shares", _SR_LETTERS, "wrong", "letters"),
    ("shares", _SR_REVERSE, "wrong", "reverse"),
    ("shares", _SR_GENDER, "wrong", "fixed"),
    ("shares", _SR_COUNT, "wrong", "table"),
    ("shares", _SR_TEXT, "wrong", "text"),
    ("shares", _sr("team.groupby(column).size() / 10"), "wrong", None),
    ("shares", _SR_QUOTED, "error", "quoted"),
    ("shares", _sr("team.groupby(column).size() / len(team))"), "error", None),
    ("shares", _sr("team.groupby(column).size() / len(teams)"), "error", None),
    ("shares", _SR.replace("def shares(team, column):", "def shares(team):"), "error", "arguments"),
    ("shares", _SR.replace(_SR_RETURN, "    if len(team) == -1:\n    " + _SR_RETURN), "wrong", "unreached"),
    ("shares", _SR.replace("return ", "answer = "), "wrong", "no-return"),
    ("shares", _SR.replace(_SR_RETURN, "    print(team.groupby(column).size() / len(team))\n"), "wrong", "prints"),
    ("shares", _SR + "    more = ...\n", "wrong", "dots-left"),
    ("shares", "x = 1\n", "wrong", "no-function"),
    ("short", _ST_START, "empty", None),
    ("short", "", "empty", None),
    ("short", _ST, "correct", None),
    ("short", _st("share.get(group, 0.0) < population[group]"), "correct", None),
    ("short", _st("population[group] > share.get(group, 0)"), "correct", None),
    ("short", _st("group not in share or share[group] < population[group]"), "correct", None),
    ("short", _ST_SKIP, "almost", None),
    ("short", _ST_OVER, "wrong", "over"),
    ("short", _ST_EQUAL, "wrong", "equal"),
    ("short", _ST_TEXT, "wrong", "text"),
    ("short", _st("share.get(group, 1) < population[group]"), "almost", None),
    ("short", _st("share.get(group, 0) < 0.5"), "wrong", None),
    ("short", _ST_KEY, "error", "key"),
    ("short", _ST_NONE, "error", "none"),
    ("short", _st("share.get(group, 0) < population[group])"), "error", None),
    ("short", _st("share.get(groups, 0) < population[group]"), "error", None),
    ("short", _ST.replace("def short(share, population):", "def short(share):"), "error", "arguments"),
    ("short", _ST.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("short", _ST.replace("return ", "answer = "), "wrong", "no-return"),
    ("short", _ST.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("short", _ST + "    more = ...\n", "wrong", "dots-left"),
    ("short", "x = 1\n", "wrong", "no-function"),
    ("leads", _LD_START, "empty", None),
    ("leads", "", "empty", None),
    ("leads", _LD, "correct", None),
    ("leads", _ld('"lead" == team["role"]'), "correct", None),
    ("leads", _ld('team.role == "lead"'), "correct", None),
    ("leads", _ld('team["role"].isin(["lead"])'), "correct", None),
    ("leads", _LD_NOT_MEMBER, "almost", None),
    ("leads", _LD_MEMBERS, "wrong", "members"),
    ("leads", _LD_EVERYONE, "wrong", "everyone"),
    ("leads", _LD_COLUMN, "wrong", "column"),
    ("leads", _ld('team["role"] == "Lead"'), "wrong", "column"),
    ("leads", _LD_ROLE, "error", "role"),
    ("leads", _LD_LEAD, "error", "lead"),
    ("leads", _LD_MASK, "error", "mask"),
    ("leads", _LD_ASSIGN, "error", "assign"),
    ("leads", _ld('team["role"] == "lead"]'), "error", None),
    ("leads", _ld('team["role"] == "lead"').replace("deciders.groupby", "decider.groupby"), "error", None),
    ("leads", _LD.replace("def leads(team, column):", "def leads(team):"), "error", "arguments"),
    ("leads", _LD.replace("    return deciders", "    if len(team) == -1:\n        return deciders"), "wrong",
     "unreached"),
    ("leads", _LD.replace("return ", "answer = "), "wrong", "no-return"),
    ("leads", _LD.replace("    return deciders.groupby(column).size()\n",
                          "    print(deciders.groupby(column).size())\n"), "wrong", "prints"),
    ("leads", _LD + "    more = ...\n", "wrong", "dots-left"),
    ("leads", "x = 1\n", "wrong", "no-function"),
]
