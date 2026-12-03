# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-ai-literacy-duty: missing gives the steps of the Commission's minimum approach that a
made-up training plan gives no hours to; in_scope gives the people who use an AI system for the organization, its own
staff and the people from outside alike; duty_on gives the key word of the duty of Article 4 on a given day.

Sources, read on 3 December 2026.
- AI Act, Regulation (EU) 2024/1689, Article 4 as amended by the Digital Omnibus on AI,
  https://artificialintelligenceact.eu/article/4, applying since 2 February 2025 (Article 113(a)): providers and
  deployers "shall take measures to support the development of AI literacy of their staff" and of other persons
  dealing with the operation and use of AI systems on their behalf; "This obligation does not require providers or
  deployers to guarantee any specific level of AI literacy"; "The Commission and the Member States shall support and
  facilitate the efforts of providers and deployers"; "the Commission shall publish practical examples of how to
  comply with that obligation"; "The Board shall adopt recommendations, taking into account European competence
  frameworks". Article 3(56), shown on the same page: "AI literacy means skills, knowledge and understanding that allow
  providers, deployers and affected persons, taking into account their respective rights and obligations in the
  context of this Regulation, to make an informed deployment of AI systems, as well as to gain awareness about the
  opportunities and risks of AI and possible harm it can cause".
- European Commission, Living repository to foster learning and exchange on AI literacy, 4 February 2025,
  https://digital-strategy.ec.europa.eu/en/library/living-repository-foster-learning-and-exchange-ai-literacy: Article
  4 "requires providers and deployers of AI systems to ensure a sufficient level of AI literacy to their staff"
  (the wording before the Omnibus); practices gathered by the AI Office among the pledgers of the AI Pact, with an
  April 2025 update.
- European Commission, AI Literacy - Questions & Answers,
  https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers: providers and deployers "should
  consider at least the following steps and questions": "Ensure a general understanding of AI within their
  organisation"; "Consider the role of their organisation (provider or deployer of AI systems)"; "Consider the risk
  of the AI systems provided or deployed"; "Concretely build their AI literacy actions on the preceding analysis",
  with the differences in what the staff know and "the context the AI systems are to be used in"; the duty "concerns
  anyone in the organisation directly dealing with an AI system"; the other persons "are not employees, but persons
  broadly under the organisational remit": "It could be, for example, a contractor, a service provider, a client.";
  on staff who use generative AI such as ChatGPT: "Yes, they should be informed about the specific risks, for
  example hallucination."; "There is no need for a certificate."; "Organisations can keep an internal record of
  trainings"; Article 4 "does not entail an obligation to measure the knowledge of AI of employees"; "Article 4 of the
  AI Act entered into application on 2 February 2025."; "The supervision and enforcement rules apply from 2 August
  2026 onwards.", by the national market surveillance authorities, with penalties under national law; after the
  Omnibus, the duty remains an obligation for providers and deployers, but "no specific – or 'sufficient' - level is
  mandated"; "for those who deploy high-risk AI systems, the obligation to ensure that their staff is trained to
  ensure human oversight remains in place." (Article 26); the living repository holds "more than 40 AI literacy
  initiatives".
- European Parliamentary Research Service, Maria Niestadt, Digital Omnibus on AI, briefing PE 782.651, June 2026,
  https://www.europarl.europa.eu/RegData/etudes/BRIE/2026/782651/EPRS_BRI%282026%29782651_EN.pdf: proposal
  COM(2025) 836 of 19 November 2025; the Omnibus replaces "the mandatory obligation for providers and deployers of AI
  systems to ensure AI literacy among their staff" with a task for the Commission and the Member States to promote
  AI literacy; the Commission estimated the savings of this change at 222.75 million euro; trilogue agreement on 7 May
  2026; Parliament approved it on 16 June 2026, with 423 votes for, 57 against and 174 abstentions.
- White & Case, EU AI Omnibus enters into force, amending the AI Act, 4 August 2026,
  https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act: signed on 8 July 2026,
  published in the Official Journal on 24 July 2026 as Regulation (EU) 2026/1744, in force since 27 July 2026; "The
  AI Omnibus softens the AI literacy obligation under Article 4 of the AI Act."; providers and deployers must take
  measures to support AI literacy "rather than to ensure such a level."; the rules for the high-risk systems of Annex
  III apply from 2 December 2027.

The four steps are the Commission's; their short names general, role, risk and context are the course's. The
organizations, the training plans with their hours, the people and the AI systems are made up by the course: the AI
Act names no hours, no course and no test. That the wording with "ensure" held until the day before the Omnibus
entered into force is the course's reading of the dates above. Not legal advice. The pictures show the learner's
values with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake
LESSON = "gov-ai-literacy-duty"
LANGS = ("en", "nl")

# the Commission's minimum approach to AI literacy: four steps, by the course's short names
STEPS = ["general", "role", "risk", "context"]
# made-up training plans of four made-up organizations: the hours of training per year for each step
PLANS = {
    "bakery": {"general": 2, "role": 1, "risk": 0, "context": 1},
    "clinic": {"general": 3, "role": 2, "risk": 4, "context": 2},
    "garage": {"general": 1, "role": 0, "risk": 0, "context": 0},
    "school": {"general": 0, "role": 1, "risk": 2, "context": 3},
}
# the made-up people of the bakery: its own staff, a second shop, and the people from outside who work for it
STAFF = [
    {"role": "owner", "kind": "staff", "systems": ["ChatPal", "PixelDraw"]},
    {"role": "baker", "kind": "staff", "systems": []},
    {"role": "seller", "kind": "staff", "systems": ["TillAI"]},
    {"role": "driver", "kind": "staff", "systems": ["RoutePlan"]},
    {"role": "cleaner", "kind": "staff", "systems": []},
]
SHOP = [
    {"role": "manager", "kind": "staff", "systems": ["ChatPal"]},
    {"role": "trainee", "kind": "staff", "systems": []},
]
OUTSIDE = [
    {"role": "bookkeeper", "kind": "contractor", "systems": ["LedgerBot"]},
    {"role": "IT support", "kind": "service provider", "systems": ["ChatPal"]},
    {"role": "window cleaner", "kind": "contractor", "systems": []},
]
PEOPLE = STAFF + OUTSIDE
# days written as year, month and day in one number
IN_FORCE = 20240801      # the AI Act entered into force
FIRST = 20250202         # Article 4 applies, with "ensure"
PROPOSAL = 20251119      # the Commission proposed the Digital Omnibus on AI
OMNIBUS = 20260727       # the Omnibus entered into force: "take measures to support"
SUPERVISION = 20260802   # supervision and enforcement start
DAYS = sorted([y * 10000 + m * 100 + 1 for y in (2024, 2025, 2026) for m in range(1, 13)
               if 20240901 <= y * 10000 + m * 100 + 1 <= 20261201] + [FIRST, OMNIBUS])


def missing(plan, steps):
    gaps = []
    for step in steps:
        if plan[step] == 0:
            gaps.append(step)
    return gaps


def in_scope(people):
    roles = []
    for person in people:
        if len(person["systems"]) > 0:
            roles.append(person["role"])
    return roles


def duty_on(day):
    if day < 20250202:
        return "none"
    if day < 20260727:
        return "ensure"
    return "support"


def _days_between(a: int, b: int) -> int:
    """The days from day a to day b, both written as one number."""
    import datetime
    d = [datetime.date(x // 10000, x // 100 % 100, x % 100) for x in (a, b)]
    return (d[1] - d[0]).days


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "steps": len(STEPS),
        "missing": {name: missing(plan, STEPS) for name, plan in PLANS.items()},
        "gaps": sum(len(missing(plan, STEPS)) for plan in PLANS.values()),
        "staff": in_scope(STAFF),
        "people": in_scope(PEOPLE),
        "first_days": _days_between(FIRST, OMNIBUS),
        "to_supervision": _days_between(OMNIBUS, SUPERVISION),
        "by_day": {d: duty_on(d) for d in DAYS},
        "days": len(DAYS),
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
        "title": "The duty of AI literacy",
        "caption": "Article 4 of the AI Act, from 2024 to the end of 2026",
        "events": [("2 Feb 2025", "Article 4 applies"), ("19 Nov 2025", "Omnibus proposed"),
                   ("27 Jul 2026", "Omnibus in force")],
        "steps": "The Commission's minimum: four steps",
        "about": {"general": "general understanding of AI in the organization",
                  "role": "its role: provider or deployer of the systems",
                  "risk": "the risk of the AI systems it provides or uses",
                  "context": "actions fit to the staff and the context"},
        "note": "Supervision by national authorities starts on 2 August 2026.",
        "alt": "A timeline from August 2024 to the end of 2026 with three bands. Until 2 February 2025: none. From 2 "
               "February 2025, when Article 4 applies: ensure. From 27 July 2026, when the Digital Omnibus entered "
               "into force: support. The Omnibus was proposed on 19 November 2025. Under the timeline, the "
               "Commission's minimum of four steps: general, general understanding of AI in the organization; role, "
               "its role: provider or deployer of the systems; risk, the risk of the AI systems it provides or "
               "uses; context, actions fit to the staff and the context. Supervision by national "
               "authorities starts on 2 August 2026.",
    },
    "nl": {
        "title": "De plicht tot AI-geletterdheid",
        "caption": "Artikel 4 van de AI Act, van 2024 tot eind 2026",
        "events": [("2 feb 2025", "artikel 4 geldt"), ("19 nov 2025", "Omnibus voorgesteld"),
                   ("27 jul 2026", "Omnibus geldt")],
        "steps": "Het minimum van de Commissie: vier stappen",
        "about": {"general": "algemeen begrip van AI in de organisatie",
                  "role": "rol: aanbieder of gebruiksverantwoordelijke",
                  "risk": "het risico van de AI-systemen in gebruik",
                  "context": "afgestemd op het personeel en de context"},
        "note": "Het toezicht door de nationale autoriteiten begint op 2 augustus 2026.",
        "alt": "Een tijdlijn van augustus 2024 tot eind 2026 met drie banden. Tot 2 februari 2025: none. Vanaf 2 "
               "februari 2025, als artikel 4 gaat gelden: ensure. Vanaf 27 juli 2026, als de Digital Omnibus in "
               "werking treedt: support. De Omnibus werd voorgesteld op 19 november 2025. Onder de tijdlijn het "
               "minimum van de Commissie in vier stappen: general, algemeen begrip van AI in de organisatie; role, "
               "rol: aanbieder of gebruiksverantwoordelijke; risk, het risico van de AI-systemen in "
               "gebruik; context, afgestemd op het personeel en de context. Het toezicht door de nationale "
               "autoriteiten begint op 2 augustus 2026.",
    },
}

_T0, _T1 = 24.0, 306.0   # the left and right edge of the timeline: 1 August 2024 and 1 January 2027


def _month_x(day: int) -> float:
    """Where a day lies on the timeline, by months since 1 August 2024."""
    months = (day // 10000 - 2024) * 12 + day // 100 % 100 - 8 + (day % 100 - 1) / 30
    return _T0 + months / 29 * (_T1 - _T0)


def idea_picture(lang: str) -> str:
    """A timeline of the duty of Article 4 with its three bands, none, ensure and support, and the days that changed
    it; under it, the four steps of the Commission's minimum approach. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    xs = [_T0, _month_x(FIRST), _month_x(OMNIBUS), _T1]
    for k, word in enumerate(("none", "ensure", "support")):
        fill = "none" if k == 0 else "var(--ea-inset)"
        parts += [_rect(xs[k], 40, xs[k + 1] - xs[k], 18, fill, ink3, "2 2" if k == 0 else "", rx=2),
                  _t((xs[k] + xs[k + 1]) / 2, 52, word, 8.5, 700, ink3 if k == 0 else ink, "middle", font=_MONO)]
    axis = 66.0
    parts.append(_line(_T0, axis, _T1, axis, ink2, 1))
    for year in (2025, 2026, 2027):
        x = _month_x(year * 10000 + 101)
        parts += [_line(x, axis - 3, x, axis + 3, ink2, 1), _t(x, axis + 12, str(year), 8, 600, ink3, "middle")]
    for k, (day, (date, what)) in enumerate(zip((FIRST, PROPOSAL, OMNIBUS), w["events"])):
        x = _month_x(day)
        parts += [f'<circle cx="{x:.1f}" cy="{axis:.1f}" r="2.6" style="fill:{ink};stroke:none"/>',
                  _line(x, axis + 3, x, axis + 16, ink3, 0.8),
                  _t(x, axis + 26, date, 8, 700, ink2, "middle"), _t(x, axis + 36, what, 8, 500, ink2, "middle")]
    y = axis + 52
    parts.append(_t(8, y, w["steps"], 9, 700, ink))
    for k, part in enumerate(STEPS):
        row = y + 8 + k * 22
        parts += [_rect(8, row, 314, 18, "var(--ea-inset)", ink3, rx=3),
                  _t(16, row + 12.5, f"{'abcd'[k]}  {part}", 8.5, 700, ink, font=_MONO),
                  _t(92, row + 12.5, w["about"][part], 8.5, 500, ink2)]
    y = y + 8 + len(STEPS) * 22 + 6
    parts += [_line(8, y, 322, y, ink3, 1), _t(165, y + 14, w["note"], 8.5, 600, ink2, "middle")]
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
        "missing": {
            "title": "Your missing, plan by plan",
            "intro": "A row for each made-up plan of `C.PLANS` and a column for each step of `C.STEPS`, with the hours "
                     "the plan gives it. A cell in color: a step your `missing(plan, C.STEPS)` gives as missing. A "
                     "dashed outline: where yours differs from the course.",
            "none": "Here your function gives no list of steps for every plan. As soon as it does, the picture "
                    "follows.",
            "right": "Right: 5 gaps in all. Only the clinic gives every step some hours; the garage leaves out three "
                     "steps, and the bakery leaves out the risk of its systems.",
            "opposite": "Your colored cells are the steps that do get hours: your function keeps the steps the plan "
                        "covers. Which steps does it leave out?",
            "always": "Every step of yours is missing, in every plan. Does your condition look at the hours?",
            "never": "Nothing is missing in any plan of yours. Does your condition compare the hours with 0?",
            "off": "Some cells differ from the course. Does your condition hold when the plan gives a step 0 hours, "
                   "and only then?",
            "elsewhere": "Right for these plans, but not in every case of the check. Does half an hour count as "
                         "something?",
            "heads": ["plan", "hours a year"],
            "count": "right for {n} of 16 cells",
        },
        "in_scope": {
            "title": "Your in_scope, person by person",
            "intro": "A row for each made-up person of `C.PEOPLE`: the bakery's staff and three people from outside, "
                     "with the AI systems each uses for the bakery. On the right, whether your "
                     "`in_scope(C.PEOPLE)` names the person: yes or no. A dashed outline: where yours differs from "
                     "the course.",
            "none": "Here your function gives no list of roles. As soon as it does, the picture follows.",
            "right": "Right: 5 of the 8 people, the bookkeeper and IT support among them. The FAQ of the Commission "
                     "names a contractor and a service provider as examples.",
            "opposite": "Yours names the people without an AI system, and leaves out the people with one. Which way "
                        "round does your condition go?",
            "staff": "Right for the staff, but the bookkeeper and IT support use an AI system for the bakery as well. "
                     "Does a person from outside count too?",
            "kind": "Yours names every member of staff, the baker and the cleaner without an AI system too, and "
                    "nobody from outside. Does your condition look at the systems?",
            "always": "Yours names everyone. Does your condition look at the systems a person uses?",
            "never": "Yours names nobody. Does your condition compare the number of systems with 0?",
            "off": "Some people differ from the course. Does your condition hold for everyone with at least one AI "
                   "system, and only then?",
            "elsewhere": "Right for these people, but not in every case of the check. Does your function work for "
                         "any list of people?",
            "heads": ["person", "AI systems", "in scope"],
            "yes": "yes",
            "no": "no",
            "count": "right for {n} of 8 people",
            "extra": "Also in your list, though nobody here has that role: {names}",
        },
        "duty_on": {
            "title": "Your duty_on, day by day",
            "intro": "A column for each of 30 days from September 2024 to December 2026, with what your "
                     "`duty_on(day)` gives, as a dot in one of three lanes. A gray ring: the course's answer. A "
                     "dashed ring: where yours differs from the course.",
            "none": "Here your function gives no \"none\", \"ensure\" or \"support\" for every day. As soon as it "
                    "does, the picture follows.",
            "right": "Right: none until 1 February 2025, ensure from 2 February 2025, and support from 27 July 2026, "
                     "the day the Omnibus entered into force.",
            "day": "Right but for 27 July 2026 itself: on the day the Omnibus enters into force, the new text "
                   "already holds. Which sign leaves that day out?",
            "watch": "Yours keeps \"ensure\" until 2 August 2026, the day supervision starts. The text changed six "
                     "days earlier, on 27 July 2026.",
            "proposal": "Yours changes to \"support\" in November 2025, when the Omnibus was only proposed. A proposal "
                        "changes no law yet.",
            "after": "Yours goes the wrong way round: \"support\" before the Omnibus and \"ensure\" after it. Which "
                     "way round does your comparison go?",
            "always": "Yours never reaches \"support\". Does your condition compare `day` with the day of the Omnibus?",
            "never": "Yours gives \"support\" from the first day on. Does your condition compare `day` with the day of "
                     "the Omnibus?",
            "off": "Some days differ from the course. Does your condition hold for every day before 27 July 2026, "
                   "and only then?",
            "elsewhere": "Right for these days, but not in every case of the check. Does your function work for any "
                         "day?",
            "heads": ["duty", "key days"],
            "count": "right for {n} of 30 days",
        },
        "yours": {"missing": "your missing", "in_scope": "your in_scope", "duty_on": "your duty_on"},
        "alt": {"missing": "Your missing for each plan of C.PLANS with C.STEPS: {rows}.",
                "in_scope": "Your in_scope for each person of C.PEOPLE: {rows}.",
                "duty_on": "Your duty_on for 30 days from September 2024 to December 2026: {rows}."},
    },
    "nl": {
        "missing": {
            "title": "Jouw missing, per plan",
            "intro": "Een rij voor elk verzonnen plan van `C.PLANS` en een kolom voor elke stap van `C.STEPS`, met het "
                     "aantal uren dat het plan eraan geeft. Een gekleurd vakje: volgens jouw "
                     "`missing(plan, C.STEPS)` ontbreekt deze stap. Een gestreepte rand: waar het jouwe verschilt "
                     "van de course.",
            "none": "Hier geeft je functie niet voor elk plan een lijst met stappen. De afbeelding volgt zodra je "
                    "functie dat doet.",
            "right": "Goed: 5 gaten in totaal. Alleen de kliniek geeft elke stap uren; de garage laat drie stappen "
                     "weg, en de bakkerij het risico van de eigen systemen.",
            "opposite": "Jouw gekleurde vakjes zijn de stappen met wel uren: je functie houdt de stappen "
                        "over met een plek in het plan. Welke stappen laat het plan weg?",
            "always": "Bij jou ontbreekt elke stap, in elk plan. Kijkt je voorwaarde naar de uren?",
            "never": "Bij jou ontbreekt er niets, in geen enkel plan. Vergelijkt je voorwaarde de uren met 0?",
            "off": "Sommige vakjes verschillen van de course. Klopt je voorwaarde als het plan een stap 0 uur geeft, "
                   "en alleen dan?",
            "elsewhere": "Goed voor deze plannen, maar niet in elk geval van de check. Telt een half uur als iets?",
            "heads": ["plan", "uren per jaar"],
            "count": "goed voor {n} van de 16 vakjes",
        },
        "in_scope": {
            "title": "Jouw in_scope, per persoon",
            "intro": "Een rij voor elke verzonnen persoon van `C.PEOPLE`: de medewerkers van de bakkerij en drie "
                     "mensen van buiten, met de AI-systemen van elk voor de bakkerij. Rechts of jouw "
                     "`in_scope(C.PEOPLE)` de persoon noemt: ja of nee. Een gestreepte rand: waar het jouwe "
                     "verschilt van de course.",
            "none": "Hier geeft je functie geen lijst met rollen. De afbeelding volgt zodra je functie dat doet.",
            "right": "Goed: 5 van de 8 mensen, met de boekhouder en IT support. De vragen en antwoorden van "
                     "de Commissie noemen een contractant en een dienstverlener als voorbeeld.",
            "opposite": "Jouw functie noemt de mensen zonder AI-systeem, en laat de mensen met een AI-systeem weg. "
                        "Welke kant op hoort je voorwaarde?",
            "staff": "Goed voor de medewerkers, alleen gebruiken de boekhouder en IT support ook een "
                     "AI-systeem voor de bakkerij. Telt iemand van buiten ook mee?",
            "kind": "Jouw functie noemt elke medewerker, ook de bakker en de schoonmaker zonder AI-systeem, en niemand "
                    "van buiten. Kijkt je voorwaarde naar de systemen?",
            "always": "Jouw functie noemt iedereen. Kijkt je voorwaarde naar de systemen van een persoon?",
            "never": "Jouw functie noemt niemand. Vergelijkt je voorwaarde het aantal systemen met 0?",
            "off": "Sommige mensen verschillen van de course. Klopt je voorwaarde voor iedereen met minstens één "
                   "AI-systeem, en alleen dan?",
            "elsewhere": "Goed voor deze mensen, maar niet in elk geval van de check. Werkt je functie voor elke "
                         "lijst met mensen?",
            "heads": ["persoon", "AI-systemen", "valt eronder"],
            "yes": "ja",
            "no": "nee",
            "count": "goed voor {n} van de 8 mensen",
            "extra": "Ook in je lijst, al heeft niemand hier deze rol: {names}",
        },
        "duty_on": {
            "title": "Jouw duty_on, per dag",
            "intro": "Een kolom voor elk van 30 dagen van september 2024 tot december 2026, met wat jouw "
                     "`duty_on(day)` geeft, als een stip in een van drie banen. Een grijze ring: het antwoord van de "
                     "course. Een gestreepte ring: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie niet voor elke dag \"none\", \"ensure\" of \"support\". De afbeelding "
                    "volgt zodra je functie dat doet.",
            "right": "Goed: none tot en met 1 februari 2025, ensure vanaf 2 februari 2025, en support vanaf 27 juli "
                     "2026, de dag waarop de Omnibus in werking trad.",
            "day": "Goed, behalve op 27 juli 2026 zelf: op de dag dat de Omnibus in werking treedt, geldt de nieuwe "
                   "tekst al. Welk teken laat deze dag weg?",
            "watch": "Bij jou blijft het \"ensure\" tot 2 augustus 2026, de dag waarop het toezicht begint. De tekst "
                     "veranderde zes dagen eerder, op 27 juli 2026.",
            "proposal": "Bij jou wordt het \"support\" in november 2025, toen de Omnibus alleen een voorstel was. Een "
                        "voorstel verandert nog geen wet.",
            "after": "Bij jou loopt het andersom: \"support\" eerder dan de Omnibus en \"ensure\" erna. Welke kant op "
                     "hoort je vergelijking?",
            "always": "Bij jou wordt het nooit \"support\". Vergelijkt je voorwaarde `day` met de dag van de Omnibus?",
            "never": "Bij jou is het vanaf de eerste dag \"support\". Vergelijkt je voorwaarde `day` met de dag van de "
                     "Omnibus?",
            "off": "Sommige dagen verschillen van de course. Klopt je voorwaarde voor elke dag eerder dan 27 juli "
                   "2026, en alleen dan?",
            "elsewhere": "Goed voor deze dagen, maar niet in elk geval van de check. Werkt je functie voor elke dag?",
            "heads": ["plicht", "belangrijke dagen"],
            "count": "goed voor {n} van de 30 dagen",
        },
        "yours": {"missing": "jouw missing", "in_scope": "jouw in_scope", "duty_on": "jouw duty_on"},
        "alt": {"missing": "Jouw missing voor elk plan van C.PLANS met C.STEPS: {rows}.",
                "in_scope": "Jouw in_scope voor elke persoon van C.PEOPLE: {rows}.",
                "duty_on": "Jouw duty_on voor 30 dagen van september 2024 tot december 2026: {rows}."},
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a value as Python prints it. Text with a backtick or a
    brace goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    text_ = _written(_py(v)) if isinstance(v, (dict, list, tuple)) else check._as_value(_py(v))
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


_CX = 290.0   # the column of the learner's cells

_GX0, _GS = 110.0, 52.0   # missing: the left edge of the grid and the step between two columns


def _parts_lists(got, n: int) -> list | None:
    """The learner's values as n lists of steps of C.STEPS, or None when one of them is not such a list."""
    if type(got) is not list or len(got) != n:
        return None
    if not all(type(g) is list and all(isinstance(p, str) and p in STEPS for p in g) for g in got):
        return None
    return got


def missing_picture(seen) -> str:
    """A grid with a row for each made-up plan and a column for each step, each cell holding the hours of the plan,
    in color where the learner's missing gives the step as missing."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["missing"]
    fn = _fn(seen)
    names = list(PLANS)
    got = _call(lambda: [fn(dict(PLANS[p]), list(STEPS)) for p in names]) if fn else None
    lists = _parts_lists(got, len(names))
    if lists is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = [[part in lists[r] for part in STEPS] for r in range(len(names))]
    want = [[PLANS[p][part] == 0 for part in STEPS] for p in names]
    off = mine != want
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_GX0 + (len(STEPS) * _GS - 8) / 2, 40, heads[1], 8, 700, ink2,
                                                   "middle")]
    for k, part in enumerate(STEPS):
        parts.append(_t(_GX0 + k * _GS + 22, 52, part, 8, 700, ink2, "middle", font=_MONO))
    y0, row = 58.0, 18.0
    right_ = 0
    alt_rows = []
    for r, name in enumerate(names):
        y = y0 + r * row
        parts.append(_t(8, y + 8.5, name, 8.5, 600, ink2, font=_MONO))
        cells = []
        for k, part in enumerate(STEPS):
            x, hours = _GX0 + k * _GS, PLANS[name][part]
            good = mine[r][k] == want[r][k]
            right_ += good
            if mine[r][k]:
                parts += _number_cell(x, y, str(hours), good, 44.0)
            else:
                parts.append(_t(x + 22, y + 8.5, str(hours), 8, 500, ink3, "middle"))
                if not good:
                    parts.append(_rect(x - 2, y - 2, 48, 15, "none", ink, "2 1.5", rx=3))
            if mine[r][k]:
                cells.append(part)
        alt_rows.append(f"{name} " + (" ".join(cells) or "-"))
    height = _foot(w, parts, y0 + len(names) * row + 2, right_, off, [])
    if off:
        if mine == [[not v for v in r] for r in want]:
            key = "opposite"
        elif all(all(r) for r in mine):
            key = "always"
        elif not any(any(r) for r in mine):
            key = "never"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, missing):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("missing", lang, parts, height, off, alt_rows, note)


def in_scope_picture(seen) -> str:
    """A row for each made-up person, with the kind of person and the AI systems the person uses, and on the right
    whether the learner's in_scope names the person: yes or no."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["in_scope"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(PEOPLE))) if fn else None
    roles = [p["role"] for p in PEOPLE]
    if type(got) is not list or not all(isinstance(r, str) for r in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = [r in got for r in roles]
    want = [len(p["systems"]) > 0 for p in PEOPLE]
    off = mine != want or len(got) != sum(mine)
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(158, 40, heads[1], 8, 700, ink2),
             _t(_CX, 40, heads[2], 8, 700, ink2, "middle")]
    y0, row = 48.0, 17.0
    right_ = 0
    alt_rows = []
    for r, person in enumerate(PEOPLE):
        y = y0 + r * row
        systems = ", ".join(person["systems"]) or "-"
        parts += [_t(8, y + 8.5, person["role"], 8.5, 600, ink2),
                  _t(80, y + 8.5, person["kind"], 8, 500, ink3),
                  _t(158, y + 8.5, systems, 8, 500, ink2, font=_MONO)]
        good = mine[r] == want[r]
        right_ += good
        text_ = w["yes"] if mine[r] else w["no"]
        parts += _number_cell(_CX - 12, y, text_, good)
        alt_rows.append(f"{person['role']} {text_}")
    sep = y0 + len(STAFF) * row - 3
    parts.append(_line(8, sep, 322, sep, ink3, 0.8, "2 2"))
    extra = [g for g in got if g not in roles]
    height = _foot(w, parts, y0 + len(PEOPLE) * row + 2, right_, off, extra)
    if off:
        if mine == [not v for v in want]:
            key = "opposite"
        elif mine == [v and p["kind"] == "staff" for v, p in zip(want, PEOPLE)]:
            key = "staff"
        elif mine == [p["kind"] == "staff" for p in PEOPLE]:
            key = "kind"
        elif all(mine):
            key = "always"
        elif not any(mine):
            key = "never"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, in_scope):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("in_scope", lang, parts, height, off, alt_rows, note)


_LANES = ("none", "ensure", "support")
_DX0, _DX1 = 70.0, 318.0   # duty_on: the first and the last day's column


def _dx(k: int) -> float:
    return _DX0 + k * (_DX1 - _DX0) / (len(DAYS) - 1)


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill};stroke:{stroke};stroke-width:1{dashed}"/>'


def duty_on_picture(seen) -> str:
    """Three lanes, none, ensure and support, and a column for each of 30 days, with a dot in the lane of what the
    learner's duty_on gives that day and a ring in the lane of the course's answer."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["duty_on"]
    fn = _fn(seen)
    got = _call(lambda: [fn(d) for d in DAYS]) if fn else None
    if type(got) is not list or len(got) != len(DAYS) or not all(isinstance(g, str) and g in _LANES for g in got):
        return _none(w)
    want = [duty_on(d) for d in DAYS]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2)]
    lane_y = {lane: 54.0 + j * 16 for j, lane in enumerate(_LANES)}
    for lane, y in lane_y.items():
        parts += [_t(8, y + 3, lane, 8.5, 700, ink2, font=_MONO), _line(_DX0 - 4, y, _DX1 + 4, y, ink3, 0.6)]
    right_ = 0
    alt_rows = []
    for k, day in enumerate(DAYS):
        x = _dx(k)
        good = got[k] == want[k]
        right_ += good
        parts.append(_dot(x, lane_y[want[k]], 4.2, "none", ink3))
        if good:
            parts.append(_dot(x, lane_y[got[k]], 2.6, pred))
        else:
            parts += [_dot(x, lane_y[got[k]], 2.6, loss), _dot(x, lane_y[got[k]], 5.2, "none", ink, "2 1.5")]
        alt_rows.append(f"{day} {got[k]}")
    base = lane_y["support"] + 14
    for year in (2025, 2026):
        k = DAYS.index(year * 10000 + 101)
        parts += [_line(_dx(k), base - 5, _dx(k), base - 1, ink3, 0.8), _t(_dx(k), base + 8, str(year), 8, 600, ink3,
                                                                          "middle")]
    parts.append(_t(8, base + 22, heads[1], 8, 700, ink2))
    for day, anchor in ((FIRST, "middle"), (OMNIBUS, "end")):
        k = DAYS.index(day)
        parts.append(_t(_dx(k) + (4 if anchor == "end" else 0), base + 22, str(day), 8, 600, ink2, anchor,
                        font=_MONO))
    height = _foot(w, parts, base + 30, right_, off, [])
    if off:
        def each(limit, test=lambda d, lim: d < lim):
            return [duty_on(d) if d < FIRST else ("ensure" if test(d, limit) else "support") for d in DAYS]
        if got == each(OMNIBUS, lambda d, lim: d <= lim):
            key = "day"
        elif got == each(SUPERVISION):
            key = "watch"
        elif got == each(PROPOSAL):
            key = "proposal"
        elif got == each(OMNIBUS, lambda d, lim: d > lim):
            key = "after"
        elif got == each(OMNIBUS, lambda d, lim: True):
            key = "always"
        elif got == each(OMNIBUS, lambda d, lim: False):
            key = "never"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, duty_on):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("duty_on", lang, parts, height, off, alt_rows, note)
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


_STEPS = Named(STEPS, "C.STEPS")
_STAFF = Named(STAFF, "C.STAFF")
_SHOP = Named(SHOP, "C.SHOP")
_OUTSIDE = Named(OUTSIDE, "C.OUTSIDE")
_PEOPLE = Named(PEOPLE, "C.PEOPLE")
_HALF = _named({"general": 0.5, "role": 2, "risk": 0, "context": 1})
_TWO = _named(["risk", "context"])
_NOBODY = _named([])


def _plan(name: str) -> Named:
    return Named(PLANS[name], f'C.PLANS["{name}"]')


# exercise 1: missing, the steps a plan gives no hours to
def _mi(fill: str) -> str:
    return ("def missing(plan, steps):\n    gaps = []\n    for step in steps:\n"
            f"        if {fill}:\n            gaps.append(step)\n    return gaps\n")


_MI_START = _mi("...")
_MI = _mi("plan[step] == 0")
_MI_WHOLE = _mi("plan[step] < 1")
_MI_COVERED = _mi("plan[step] > 0")
_MI_KEY = _mi('plan["step"] == 0')
_MI_TEXT = _mi('"plan[step] == 0"')
_MI_IN = _mi("step not in plan")
_MI_ZERO = _mi('plan[step] == "0"')


# exercise 2: in_scope, the people who use an AI system for the organization
def _in(fill: str) -> str:
    return ("def in_scope(people):\n    roles = []\n    for person in people:\n"
            f"        if {fill}:\n            roles.append(person[\"role\"])\n    return roles\n")


_IN_START = _in("...")
_IN = _in('len(person["systems"]) > 0')
_IN_STAFF = _in('person["kind"] == "staff" and len(person["systems"]) > 0')
_IN_NONE = _in('len(person["systems"]) == 0')
_IN_KIND = _in('person["kind"] == "staff"')
_IN_MORE = _in('len(person["systems"]) > 1')
_IN_KEY = _in('len(person["system"]) > 0')
_IN_LIST = _in('person["systems"] > 0')
_IN_TEXT = _in('"len(person[\'systems\']) > 0"')


# exercise 3: duty_on, the key word of the duty of Article 4 on a day
def _du(fill: str) -> str:
    return ('def duty_on(day):\n    if day < 20250202:\n        return "none"\n'
            f'    if {fill}:\n        return "ensure"\n    return "support"\n')


_DU_START = _du("...")
_DU = _du("day < 20260727")
_DU_DAY = _du("day <= 20260727")
_DU_AFTER = _du("day > 20260727")
_DU_WATCH = _du("day < 20260802")
_DU_PROPOSAL = _du("day < 20251119")
_DU_YEAR = _du("day < 2026")
_DU_TEXT = _du('day < "20260727"')

# The visible plans of missing give whole hours, so that < 1 gives the same as == 0; a hidden plan gives half an
# hour. The visible people of in_scope are all staff, so that a function for staff only gives the same; the hidden
# cases add people from outside. The visible days of duty_on fall far from 27 July 2026, so that <= gives the same;
# the hidden cases ask for the day itself, and for the days around it.
def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a key the dict does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _value_error(*parts: str):
    """A test on a ValueError whose message holds all of parts, such as 'is not in list'."""
    def test(e: BaseException) -> bool:
        return isinstance(e, ValueError) and all(p in str(e) for p in parts)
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


def _quoted_if(got, text_) -> bool:
    """A condition in quotes: an if whose test is a piece of text."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(n, ast.If) and isinstance(n.test, ast.Constant) and isinstance(n.test.value, str)
               for n in ast.walk(tree))


def _year_only(got, text_) -> bool:
    """A condition that compares the day with a year alone, such as day < 2026."""
    return re.search(r"[<>]=?\s*20\d\d\b(?!\d)", text_ or "") is not None


EXERCISES = {
    "missing": FunctionBox(
        name="missing",
        function="missing",
        start=_MI_START,
        solution=_MI,
        visible=[(_plan("bakery"), _STEPS), (_plan("garage"), _STEPS)],
        hidden=[(_plan("clinic"), _STEPS), (_plan("school"), _STEPS), (_HALF, _STEPS), (_plan("garage"), _TWO),
                (_plan("school"), _TWO), (_HALF, _TWO)],
        show=_shown,
        first=[_DOTS],
        picture=missing_picture,
        mistakes=[
            Mistake("opposite", wrong=_MI_COVERED,
                    en="`{call}` gives {got}, and it should give {want}: with `> 0`, your function keeps the steps "
                       "that do get hours. Which steps does the plan leave out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `> 0` houdt je functie de stappen met "
                       "wel uren over. Welke stappen laat het plan weg?"),
            Mistake("key", error=_key_error(("step",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"step\"` with quotes is a key named "
                       "step, and the plan has none. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"step\"` met aanhalingstekens is een key "
                       "met precies deze vier letters als naam, en het plan heeft zo'n key niet. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("text", matches=_quoted_if, en=_TEXT_MISTAKE["en"], nl=_TEXT_MISTAKE["nl"]),
            Mistake("always", wrong=_mi("True"),
                    en="`{call}` gives {got}, and it should give {want}: your condition always holds, so every step "
                       "counts as missing. Does it look at the hours the plan gives the step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt altijd, dus telt elke "
                       "stap als ontbrekend. Kijkt je voorwaarde naar het aantal uren van de stap in het "
                       "plan?"),
            Mistake("never", wrong=_mi("False"),
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so no step is "
                       "missing. Every step is a key of the plan, with its hours: does your condition compare "
                       "`plan[step]` with the number 0?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, dus ontbreekt er geen "
                       "stap. Elke stap is een key van het plan, met de uren: vergelijkt je voorwaarde "
                       "`plan[step]` met het getal 0?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the plan gives the step no hours.",
                      "nl": "Vervang de `...` door een voorwaarde: het plan geeft de stap geen uren."},
            "arguments": _args_text("plan, steps", {"en": "a plan and a list of steps",
                                                    "nl": "een plan en een lijst met stappen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when "
                            "`plan[step]` is 0, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als `plan[step]` 0 is, "
                            "en alleen dan?"},
            "almost": {"en": "Right for the cases the check shows first, whose plans give whole hours. But `{call}` "
                             "gives {got}, and it should give {want}. Does half an hour of training count as "
                             "nothing?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met plannen in hele uren. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Telt een half uur training als "
                             "niets?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the four plans leaves no step out?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk van de vier plannen laat geen stap "
                              "weg?"},
        },
    ),
    "in_scope": FunctionBox(
        name="in_scope",
        function="in_scope",
        start=_IN_START,
        solution=_IN,
        visible=[(_STAFF,), (_SHOP,)],
        hidden=[(_PEOPLE,), (_OUTSIDE,), (_NOBODY,)],
        show=_shown,
        first=[_DOTS],
        picture=in_scope_picture,
        mistakes=[
            Mistake("opposite", wrong=_IN_NONE,
                    en="`{call}` gives {got}, and it should give {want}: with `== 0`, your function keeps the people "
                       "who use no AI system. Who deals with an AI system for the bakery?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `== 0` houdt je functie de mensen over "
                       "zonder AI-systeem. Wie werkt er voor de bakkerij met een AI-systeem?"),
            Mistake("kind", wrong=_IN_KIND,
                    en="`{call}` gives {got}, and it should give {want}: your function keeps every member of staff, "
                       "the baker without an AI system too. Does it look at the systems a person uses?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie houdt elke medewerker over, ook de "
                       "bakker zonder AI-systeem. Kijkt je functie naar de systemen van iemand?"),
            Mistake("more", wrong=_IN_MORE,
                    en="`{call}` gives {got}, and it should give {want}: with `> 1`, only a person with two systems or "
                       "more counts. Is one AI system not enough?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `> 1` telt alleen iemand met twee systemen "
                       "of meer. Is één AI-systeem niet genoeg?"),
            Mistake("key", error=_key_error(("system",)),
                    en="With `{call}`, your function stops with a `KeyError`: each person has the key `\"systems\"`, "
                       "with an s at the end. Which key holds the list of systems?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: elke persoon heeft de key `\"systems\"`, "
                       "met een s aan het eind. Welke key bevat de lijst met systemen?"),
            Mistake("list", error=_type_error("'>'", "'list'", "'int'"),
                    en="With `{call}`, your function stops with a `TypeError`: `person[\"systems\"]` is a list, and "
                       "Python cannot compare a list with a number. Which function gives the length of a list?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `person[\"systems\"]` is een lijst, en "
                       "Python kan een lijst niet met een getal vergelijken. Welke functie geeft de lengte van een "
                       "lijst?"),
            Mistake("text", matches=_quoted_if, en=_TEXT_MISTAKE["en"], nl=_TEXT_MISTAKE["nl"]),
            Mistake("always", wrong=_in("True"),
                    en="`{call}` gives {got}, and it should give {want}: your condition always holds, so everyone "
                       "counts, the people without an AI system too. Does it look at the systems a person uses?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt altijd, dus telt iedereen "
                       "mee, ook de mensen zonder AI-systeem. Kijkt je voorwaarde naar de systemen van "
                       "iemand?"),
            Mistake("never", wrong=_in("False"),
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so nobody counts. "
                       "Does it compare the length of `person[\"systems\"]` with 0?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, dus telt niemand mee. "
                       "Vergelijkt je voorwaarde de lengte van `person[\"systems\"]` met 0?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the person uses at least one AI system.",
                      "nl": "Vervang de `...` door een voorwaarde: de persoon gebruikt minstens één AI-systeem."},
            "arguments": _args_text("people", {"en": "a list of people", "nl": "een lijst met mensen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for a person "
                            "whose list `person[\"systems\"]` is not empty, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor iemand met een "
                            "niet-lege lijst `person[\"systems\"]`, en alleen dan?"},
            "almost": {"en": "Right for the cases the check shows first, with only the bakery's own staff. But "
                             "`{call}` gives {got}, and it should give {want}. Does a contractor who uses an AI "
                             "system for the bakery count too?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met alleen de eigen "
                             "medewerkers van de bakkerij. Alleen geeft `{call}` {got}, en het moet {want} zijn. "
                             "Telt iemand van buiten met een AI-systeem voor de bakkerij ook mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the eight people does Article 4 "
                              "reach, and how many of them are not on the staff?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de acht mensen vallen onder "
                              "artikel 4, en hoeveel daarvan zijn geen medewerker?"},
        },
    ),
    "duty_on": FunctionBox(
        name="duty_on",
        function="duty_on",
        start=_DU_START,
        solution=_DU,
        visible=[(_named(20250601),), (_named(20261201),)],
        hidden=[(_named(20260727),), (_named(20260726),), (_named(20260730),), (_named(20250202),),
                (_named(20251201),), (_named(20240901),)],
        show=_shown,
        first=[_DOTS],
        picture=duty_on_picture,
        mistakes=[
            Mistake("after", wrong=_DU_AFTER,
                    en="`{call}` gives {got}, and it should give {want}: with `>`, your function gives `\"ensure\"` "
                       "after the Omnibus and `\"support\"` before it. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>` geeft je functie `\"ensure\"` na de "
                       "Omnibus en `\"support\"` eerder. Welke kant op hoort de vergelijking?"),
            Mistake("watch", wrong=_DU_WATCH,
                    en="`{call}` gives {got}, and it should give {want}: 2 August 2026 is the day supervision starts. "
                       "On which day did the Omnibus enter into force and change the text?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: 2 augustus 2026 is de dag waarop het toezicht "
                       "begint. Op welke dag trad de Omnibus in werking, met de nieuwe tekst?"),
            Mistake("proposal", wrong=_DU_PROPOSAL,
                    en="`{call}` gives {got}, and it should give {want}: on 19 November 2025, the Commission only "
                       "proposed the Omnibus, and a proposal changes no law yet. From which day did the new text "
                       "hold?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: op 19 november 2025 stelde de Commissie de "
                       "Omnibus alleen voor, en een voorstel verandert nog geen wet. Vanaf welke dag gold de nieuwe "
                       "tekst?"),
            Mistake("year", matches=_year_only,
                    en="`{call}` gives {got}, and it should give {want}: `day` is written as year, month and day in "
                       "one number, such as 20250202, so a year alone, such as 2026, is smaller than every day. Can "
                       "you write the whole day?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `day` is jaar, maand en dag in één getal, "
                       "zoals 20250202, dus is een jaar alleen, zoals 2026, kleiner dan elke dag. Kun je de hele dag "
                       "schrijven?"),
            Mistake("text", matches=_quoted_if, en=_TEXT_MISTAKE["en"], nl=_TEXT_MISTAKE["nl"]),
            Mistake("quoted", error=_type_error("'<'", "'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `\"20260727\"` with quotes is a piece "
                       "of text, and Python cannot compare a number with a text. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `\"20260727\"` met aanhalingstekens is een "
                       "stuk tekst, en Python kan een getal niet met een tekst vergelijken. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("always", wrong=_du("True"),
                    en="`{call}` gives {got}, and it should give {want}: your condition always holds, so the duty "
                       "never changes to `\"support\"`. Does it compare `day` with the day of the Omnibus?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt altijd, dus wordt de plicht "
                       "nooit `\"support\"`. Vergelijkt je voorwaarde `day` met de dag van de Omnibus?"),
            Mistake("never", wrong=_du("False"),
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so the duty is "
                       "`\"support\"` from the first day on. Does it compare `day` with the day of the Omnibus?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, dus is de plicht "
                       "vanaf de eerste dag `\"support\"`. Vergelijkt je voorwaarde `day` met de dag van de Omnibus?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `day` comes before 27 July 2026.",
                      "nl": "Vervang de `...` door een voorwaarde: `day` valt eerder dan 27 juli 2026."},
            "arguments": _args_text("day", {"en": "one day", "nl": "één dag"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when `day` "
                            "comes before 20260727, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als `day` eerder valt "
                            "dan 20260727, en alleen dan?"},
            "almost": {"en": "Right for the cases the check shows first, which ask for days far from the Omnibus. "
                             "But `{call}` gives {got}, and it should give {want}. Which text holds on the day the "
                             "Omnibus enters into force?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met dagen ver van de Omnibus. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Welke tekst geldt op de dag dat de "
                             "Omnibus in werking treedt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on which of the days does the duty still read "
                              "`\"ensure\"`?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke dagen luidt de plicht nog "
                              "`\"ensure\"`?"},
        },
    ),
}

REQUIRED = ["missing", "in_scope", "duty_on", "recall"]

CASES = [
    ("missing", _MI_START, "empty", None),
    ("missing", "", "empty", None),
    ("missing", _MI, "correct", None),
    ("missing", _mi("not plan[step]"), "correct", None),
    ("missing", _mi("plan[step] <= 0"), "correct", None),
    ("missing", "def missing(plan, steps):\n    return [step for step in steps if plan[step] == 0]\n", "correct", None),
    ("missing", _MI_WHOLE, "almost", None),
    ("missing", _MI_COVERED, "wrong", "opposite"),
    ("missing", _MI_TEXT, "wrong", "text"),
    ("missing", _mi("True"), "wrong", "always"),
    ("missing", _mi("False"), "wrong", "never"),
    ("missing", _MI_IN, "wrong", "never"),
    ("missing", _MI_ZERO, "wrong", "never"),
    ("missing", _MI_KEY, "error", "key"),
    ("missing", _mi("plan[stp] == 0"), "error", None),
    ("missing", _mi("plan[step] = 0"), "error", None),
    ("missing", _MI.replace("def missing(plan, steps):", "def missing(plan):"), "error", "arguments"),
    ("missing", _MI.replace("return gaps", "answer = gaps"), "wrong", "no-return"),
    ("missing", _MI.replace("return gaps", "print(gaps)"), "wrong", "prints"),
    ("missing", _MI + "    more = ...\n", "wrong", "dots-left"),
    ("missing", "x = 1\n", "wrong", "no-function"),
    ("in_scope", _IN_START, "empty", None),
    ("in_scope", "", "empty", None),
    ("in_scope", _IN, "correct", None),
    ("in_scope", _in('person["systems"]'), "correct", None),
    ("in_scope", _in('person["systems"] != []'), "correct", None),
    ("in_scope", _in('len(person["systems"]) >= 1'), "correct", None),
    ("in_scope", _IN_STAFF, "almost", None),
    ("in_scope", _IN_NONE, "wrong", "opposite"),
    ("in_scope", _IN_KIND, "wrong", "kind"),
    ("in_scope", _IN_MORE, "wrong", "more"),
    ("in_scope", _IN_TEXT, "wrong", "text"),
    ("in_scope", _in("True"), "wrong", "always"),
    ("in_scope", _in("False"), "wrong", "never"),
    ("in_scope", _IN_KEY, "error", "key"),
    ("in_scope", _IN_LIST, "error", "list"),
    ("in_scope", _in('len(persn["systems"]) > 0'), "error", None),
    ("in_scope", _in('len(person["systems"] > 0'), "error", None),
    ("in_scope", _IN.replace("def in_scope(people):", "def in_scope():"), "error", "arguments"),
    ("in_scope", _IN.replace("return roles", "answer = roles"), "wrong", "no-return"),
    ("in_scope", _IN.replace("return roles", "print(roles)"), "wrong", "prints"),
    ("in_scope", _IN + "    more = ...\n", "wrong", "dots-left"),
    ("in_scope", "x = 1\n", "wrong", "no-function"),
    ("duty_on", _DU_START, "empty", None),
    ("duty_on", "", "empty", None),
    ("duty_on", _DU, "correct", None),
    ("duty_on", _du("day <= 20260726"), "correct", None),
    ("duty_on", _du("20260727 > day"), "correct", None),
    ("duty_on", _du("not day >= 20260727"), "correct", None),
    ("duty_on", _DU_DAY, "almost", None),
    ("duty_on", _DU_AFTER, "wrong", "after"),
    ("duty_on", _DU_WATCH, "wrong", "watch"),
    ("duty_on", _DU_PROPOSAL, "wrong", "proposal"),
    ("duty_on", _DU_YEAR, "wrong", "year"),
    ("duty_on", _du('"day < 20260727"'), "wrong", "text"),
    ("duty_on", _du("True"), "wrong", "always"),
    ("duty_on", _du("False"), "wrong", "never"),
    ("duty_on", _DU_TEXT, "error", "quoted"),
    ("duty_on", _du("dy < 20260727"), "error", None),
    ("duty_on", _du("day < 20260727)"), "error", None),
    ("duty_on", _DU.replace("def duty_on(day):", "def duty_on():"), "error", "arguments"),
    ("duty_on", _DU.replace('return "support"', 'answer = "support"'), "wrong", "unreached"),
    ("duty_on", _DU.replace('return "support"', 'print("support")'), "wrong", "prints"),
    ("duty_on", _DU + "    more = ...\n", "wrong", "dots-left"),
    ("duty_on", "x = 1\n", "wrong", "no-function"),
]
