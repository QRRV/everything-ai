# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-procurement: complete gives the suppliers that hand in every document the buyer asks for;
late gives the incidents a supplier reported later than the contract allows; alarm gives the week in which the share of
correct answers has been below the floor of the contract for two weeks in a row.

Sources, read on 3 December 2026.
- Moffatt v. Air Canada, 2024 BCCRT 149, Civil Resolution Tribunal of British Columbia, 14 February 2024,
  https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do: the chatbot on the website of Air Canada said
  a request for a bereavement fare could be made "within 90 days of the date your ticket was issued."; the linked page
  said the policy did not apply after travel. Air Canada argued that it could not be held liable for information given
  by its agents, servants or representatives, including a chatbot. "This is a remarkable submission." "It should be
  obvious to Air Canada that it is responsible for all the information on its website." Negligent misrepresentation;
  "I order Air Canada to pay Mr. Moffatt a total of" 812.02 Canadian dollars: 650.88 in damages, 36.14 in interest
  and 125 in fees. "While Air Canada did not provide any information about the nature of its chatbot,"; the
  decision does not say who built it. The American Bar Association (February 2024),
  https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/:
  "companies remain liable for the actions of their AI tools."
- EU Public Buyers Community, community of practice on the procurement of AI, 5 March 2025,
  https://public-buyers-community.ec.europa.eu/communities/procurement-ai/news/updated-eu-ai-model-contractual-clauses-now-available:
  the updated EU model contractual clauses for AI (MCC-AI), with "a full version for high-risk AI, aligned with the EU AI
  Act adopted on 13 June 2024;", "a light version, customisable to specific needs for non-high-risk AI;" and "a
  commentary, providing guidance on how to use, customise and apply the clauses in practice."; the earlier version came
  out on 29 September 2023. IAPP, 25 June 2025,
  https://iapp.org/news/a/eu-model-contractual-clauses-for-ai-procurement-a-practical-guide: "The clauses largely follow
  the requirements for high-risk AI systems as defined under the EU AI Act." "Private sector companies and public sector
  organizations are not legally required to use the MCC-AI."
- GAO, Artificial Intelligence Acquisitions: Agencies Should Collect and Apply Lessons Learned to Improve Future
  Procurements, GAO-26-107859, 13 April 2026, https://files.gao.gov/reports/GAO-26-107859/index.html: on OMB memorandum
  M-25-22 (April 2025), before the award, vendors should "offer knowledge transfer, data and model portability, clear
  licensing terms, and pricing transparency"; at the award, "Include contract terms that address use of government data,
  intellectual property rights, privacy, and vendor lock-in"; encouraged, "Test proposed AI solutions to understand the
  capabilities and limitations before awarding contracts"; after the award, "Perform effective system oversight
  consistent with contract terms". A concern: "vendors may be training their models on flawed data, and that model
  performance may degrade over time." The White House, 7 April 2025,
  https://www.whitehouse.gov/articles/2025/04/white-house-releases-new-policies-on-federal-agency-ai-use-and-procurement/:
  M-25-22, Driving Efficient Acquisition of Artificial Intelligence in Government.
- Office of Management and Budget (OMB), memorandum M-25-21, 3 April 2025,
  https://www.whitehouse.gov/wp-content/uploads/2025/02/M-25-21-Accelerating-Federal-Use-of-AI-through-Innovation-Governance-and-Public-Trust.pdf:
  each agency "must inventory its AI use cases at least annually" and posts "a public version on the agency's website".
- NIST, AI Risk Management Framework 1.0 (2023), core, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/:
  GOVERN 6, "Policies and procedures are in place to address AI risks and benefits arising from third-party software and
  data and other supply chain issues."; GOVERN 6.1, "Policies and procedures are in place that address AI risks
  associated with third-party entities"; GOVERN 6.2, "Contingency processes are in place to handle failures or incidents
  in third-party data or AI systems deemed to be high-risk."
- AI Act, Article 26, https://artificialintelligenceact.eu/article/26/: "Deployers of high-risk AI systems shall take
  appropriate technical and organisational measures to ensure they use such systems in accordance with the instructions
  for use"; human oversight by people with the competence, training and authority it needs; monitoring, informing the
  provider, and suspending the use when there is a risk; logs kept at least six months. "Comes into force 2 December 2027
  (high-risk under Annex III) / 2 August 2028 (high-risk under Annex I)". RTR, the Austrian regulator,
  https://www.rtr.at/rtr/service/ki-servicestelle/ai-act/Deployer_obligations.en.html: "The obligations of deployers of
  high-risk AI systems are regulated in Art. 26 AIA."

The city, its suppliers, documents, contract, incidents and weekly checks are made up by the course. Not legal advice.
The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-procurement"
LANGS = ("en", "nl")
# A made-up city buys a chatbot that answers questions of its residents. What it asks of each supplier before it buys:
# four documents. What each of the five suppliers that bid hands in.
ASKED = {"documentation", "test report", "data sources", "security audit"}
OFFERS = {
    "Alder": {"documentation", "test report", "data sources", "security audit"},
    "Birch": {"documentation", "test report", "demo"},
    "Cedar": {"documentation", "test report", "data sources", "security audit", "bias audit"},
    "Elm": {"test report", "data sources", "security audit"},
    "Maple": {"demo", "price list"},
}
DOCUMENTS = ["documentation", "test report", "data sources", "security audit"]   # in the order of the pictures

# The contract the city signed with the winner: how many hours the supplier may take to report an incident, by its
# severity. And the incidents of the first months: a name, a severity, and the hours the supplier took to report it.
LIMITS = {"serious": 24, "minor": 72}
INCIDENTS = [
    ("I-1", "minor", 30), ("I-2", "serious", 20), ("I-3", "serious", 40), ("I-4", "minor", 90),
    ("I-5", "serious", 6), ("I-6", "minor", 70),
]

# After going live, the city checks a sample of answers each week: the week and the share of correct answers, in
# percent. The contract asks for at least FLOOR percent; two weeks in a row below it, and the city acts.
WEEKLY = [(1, 91), (2, 90), (3, 92), (4, 89), (5, 86), (6, 84), (7, 85), (8, 88)]
FLOOR = 87


def complete(offers, required):
    found = []
    for name, documents in offers.items():
        if len(required - documents) == 0:
            found.append(name)
    return found


def late(incidents, limits):
    found = []
    for name, severity, hours in incidents:
        if hours > limits[severity]:
            found.append(name)
    return found


def alarm(weekly, floor):
    previous = 100
    for week, accuracy in weekly:
        if previous < floor and accuracy < floor:
            return week
        previous = accuracy
    return 0


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up data."""
    return {
        "suppliers": len(OFFERS),
        "complete": complete(OFFERS, ASKED),
        "missing": {name: sorted(ASKED - documents) for name, documents in OFFERS.items()},
        "incidents": len(INCIDENTS),
        "late": late(INCIDENTS, LIMITS),
        "weeks": len(WEEKLY),
        "below": [week for week, accuracy in WEEKLY if accuracy < FLOOR],
        "alarm": alarm(WEEKLY, FLOOR),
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
        "title": "Buying AI in three steps",
        "caption": "Before buying, in the contract, after going live",
        "steps": ["1  before buying", "2  in the contract", "3  after going live"],
        "items": [["documentation", "test report", "data sources", "security audit"],
                  ["incident reports", "audit rights", "use of your data", "a way to switch"],
                  ["sample the answers", "compare to the floor", "act on two dips", "keep the logs"]],
        "bottom": "The buyer stays responsible for how the system is used",
        "alt": "Buying AI in three steps. Before buying: ask each supplier for documentation, a test report, its data "
               "sources and a security audit. In the contract: incident reports, audit rights, the use of your data "
               "and a way to switch. After going live: sample the answers, compare them to the floor of the "
               "contract, act on two dips in a row and keep the logs. Under all three: the buyer stays responsible "
               "for how the system is used.",
    },
    "nl": {
        "title": "AI inkopen in drie stappen",
        "caption": "Voor de aankoop, in het contract, na de livegang",
        "steps": ["1  voor de aankoop", "2  in het contract", "3  na de livegang"],
        "items": [["documentatie", "testrapport", "databronnen", "beveiligingsaudit"],
                  ["incidenten melden", "recht op audit", "gebruik van je data", "overstap mogelijk"],
                  ["steekproef nemen", "toets aan de grens", "ingrijpen bij 2 dips", "logs bewaren"]],
        "bottom": "De koper blijft verantwoordelijk voor het gebruik",
        "alt": "AI inkopen in drie stappen. Voor de aankoop: vraag elke leverancier om documentatie, een testrapport, "
               "de databronnen en een beveiligingsaudit. In het contract: incidenten melden, recht op audit, het "
               "gebruik van je data en een mogelijkheid om over te stappen. Na de livegang: een steekproef van de "
               "antwoorden nemen, toetsen aan de grens van het contract, ingrijpen bij twee dips op rij en de logs "
               "bewaren. Onder alle drie: de koper blijft verantwoordelijk voor het gebruik van het systeem.",
    },
}

_BX = (8.0, 116.0, 224.0)   # the left edge of each step's box
_BW, _BY, _BH = 98.0, 42.0, 92.0   # the width, top and height of a box


def idea_picture(lang: str) -> str:
    """Three boxes from left to right, joined by arrows: what to ask before buying, what to put in the contract, and
    what to do after going live, with under all three the buyer's own responsibility. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    for k, x in enumerate(_BX):
        parts += [_rect(x, _BY, _BW, _BH, "var(--ea-inset)", ink3, rx=4),
                  _t(x + 8, _BY + 16, w["steps"][k], 9, 700, ink)]
        for j, item in enumerate(w["items"][k]):
            y = _BY + 34 + 15 * j
            parts += [_line(x + 8, y - 3, x + 12, y - 3, ink3, 1), _t(x + 16, y, item, 8, 500, ink2)]
        if k < 2:
            ax, ay = x + _BW + 1, _BY + _BH / 2
            parts += [_line(ax, ay, ax + 7, ay, ink2, 1.2), _line(ax + 4, ay - 3, ax + 7, ay, ink2, 1.2),
                      _line(ax + 4, ay + 3, ax + 7, ay, ink2, 1.2)]
    y = _BY + _BH + 12
    parts += [_line(8, y, 322, y, ink3, 1), _line(8, y - 4, 8, y, ink3, 1), _line(322, y - 4, 322, y, ink3, 1),
              _t(165, y + 15, w["bottom"], 9, 700, ink, "middle")]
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



# ======== the pictures of the learner's own functions ==================================================================

YOURS_TEXT = {
    "en": {
        "complete": {
            "title": "Your complete, supplier by supplier",
            "intro": "A row for each supplier of `C.OFFERS`, with a box for each document it hands in and a dash for "
                     "each one it misses; a filled cell for each supplier your `complete(C.OFFERS, C.ASKED)` "
                     "gives. A dashed outline: what the course gives, where yours differs.",
            "none": "Here your function gives no list of suppliers. As soon as it gives one, the picture follows.",
            "right": "Right: Alder and Cedar hand in all four documents. Cedar adds a bias audit, and an extra "
                     "document does not count against it; Elm misses only the documentation, and still drops out.",
            "reverse": "Your list holds the suppliers that hand in nothing extra, Elm with its three documents among "
                       "them. Which set should you take away from which?",
            "any": "Your list holds every supplier with at least one of the four documents. Should a supplier hand "
                   "in all of them?",
            "exact": "Your list holds only Alder, the supplier with exactly the four documents. Does the bias audit "
                     "of Cedar make it less complete?",
            "everything": "Your list holds every supplier, Maple with only a demo and a price list too. What should "
                          "a supplier hand in?",
            "empty": "Your list is empty: no supplier is complete. Do Alder and Cedar miss a document?",
            "off": "Some cells differ from the course. Does your condition keep a supplier only when no document of "
                   "`required` is missing?",
            "elsewhere": "Right for these suppliers, but not in every case of the check. Does your condition look at "
                         "which documents are missing, not at how many there are?",
            "heads": ["supplier", "yours"],
            "docs": {"documentation": "docs", "test report": "tests", "data sources": "data",
                     "security audit": "security"},
            "extra": "Not a supplier of C.OFFERS: {names}",
            "count": "right for {n} of 5 suppliers",
        },
        "late": {
            "title": "Your late, incident by incident",
            "intro": "A row for each incident of `C.INCIDENTS`, with a bar for the hours the supplier took to report "
                     "it and a tick at its limit in `C.LIMITS`; a filled cell for each incident your "
                     "`late(C.INCIDENTS, C.LIMITS)` gives. A dashed outline: what the course gives, where yours "
                     "differs.",
            "none": "Here your function gives no list of incidents. As soon as it gives one, the picture follows.",
            "right": "Right: I-3 and I-4 were reported late, the first 16 hours over the limit of 24 for a serious "
                     "incident, the second 18 hours over the limit of 72 for a minor one. I-1 took 30 hours, and "
                     "for a minor incident that is in time.",
            "fixed": "Your list holds every incident reported after 24 hours, minor ones too. Which limit holds for a "
                     "minor incident?",
            "early": "Your list holds the incidents reported in time. Which way round does the comparison go?",
            "everything": "Your list holds every incident, I-5 too, reported after 6 hours. When is an incident "
                          "late?",
            "empty": "Your list is empty: every incident was in time. Do the bars of I-3 and I-4 pass their ticks?",
            "off": "Some cells differ from the course. Does your condition hold when the hours are more than the "
                   "limit for the severity of the incident?",
            "elsewhere": "Right for these incidents, but not in every case of the check. Is a report right on its "
                         "limit late?",
            "heads": ["incident", "severity", "hours to report", "yours"],
            "severity": {"serious": "serious", "minor": "minor"},
            "hours": "hours",
            "extra": "Not an incident of C.INCIDENTS: {names}",
            "count": "right for {n} of 6 incidents",
        },
        "alarm": {
            "title": "Your alarm, week by week",
            "intro": "The share of correct answers in each week of `C.WEEKLY`, with the floor of 87 as a dashed line; "
                     "a ring around the week your `alarm(C.WEEKLY, 87)` gives. A dashed circle: the week the course "
                     "gives, where yours differs.",
            "none": "Here your function gives no week. As soon as it gives a number, the picture follows.",
            "right": "Right: the share drops below 87 in week 5, with 86, and stays below in week 6, with 84, so the "
                     "alarm goes off in week 6. In week 8 the share is back above the floor, at 88.",
            "once": "Your alarm goes off in week 5, the first week below the floor. Was week 4 below the floor too?",
            "above": "Your alarm goes off at two weeks above the floor. Which way round do the comparisons go?",
            "back": "Your alarm goes off in week 8, when the share is back above the floor. Should this week be below "
                    "the floor too?",
            "never": "Your function gives 0: no alarm. Are weeks 5 and 6 both below the floor?",
            "off": "Your alarm differs from the course. Does your condition hold when this week and the week before "
                   "are both below `floor`?",
            "elsewhere": "Right for these weeks, but not in every case of the check. Does your condition ask for "
                         "this week and the week before both below `floor`, and for nothing more?",
            "ring": "ring: your alarm",
            "floor": "floor 87",
            "week": "week",
            "result": "your alarm: week {n}",
            "nothing": "your alarm: none (0)",
        },
        "yours": {"complete": "your complete", "late": "your late", "alarm": "your alarm"},
        "alt": {"complete": "Your complete for the suppliers of C.OFFERS: {rows}.",
                "late": "Your late for the incidents of C.INCIDENTS: {rows}.",
                "alarm": "Your alarm for the weeks of C.WEEKLY: {rows}."},
    },
    "nl": {
        "complete": {
            "title": "Jouw complete, per leverancier",
            "intro": "Een rij voor elke leverancier van `C.OFFERS`, met een vakje voor elk ingeleverd document en een "
                     "streepje voor elk ontbrekend document; een gevulde cel voor elke leverancier in de uitkomst van "
                     "jouw `complete(C.OFFERS, C.ASKED)`. Een gestreepte rand: wat de course geeft, waar het "
                     "jouwe verschilt.",
            "none": "Hier geeft je functie geen lijst met leveranciers. De afbeelding volgt zodra je functie er een "
                    "geeft.",
            "right": "Goed: Alder en Cedar leveren alle vier de documenten in. Cedar levert er ook een bias-audit bij, "
                     "en een extra document telt niet tegen; Elm mist alleen de documentatie, en valt toch af.",
            "reverse": "Je lijst bevat de leveranciers zonder extra documenten, ook Elm met drie documenten. Welke set "
                       "hoort van welke af te gaan?",
            "any": "Je lijst bevat elke leverancier met minstens één van de vier documenten. Hoort een leverancier "
                   "alle vier de documenten in te leveren?",
            "exact": "Je lijst bevat alleen Alder, de leverancier met precies de vier documenten. Maakt de "
                     "bias-audit van Cedar deze leverancier minder compleet?",
            "everything": "Je lijst bevat elke leverancier, ook Maple met alleen een demo en een prijslijst. Wat "
                          "hoort een leverancier in te leveren?",
            "empty": "Je lijst is leeg: geen enkele leverancier is compleet. Mist er bij Alder en Cedar een "
                     "document?",
            "off": "Een paar cellen verschillen van de course. Houdt je voorwaarde een leverancier alleen over als "
                   "er geen enkel document van `required` ontbreekt?",
            "elsewhere": "Goed voor deze leveranciers, maar niet in elk geval van de check. Kijkt je voorwaarde naar "
                         "de ontbrekende documenten, en niet naar het aantal?",
            "heads": ["leverancier", "jouw"],
            "docs": {"documentation": "docs", "test report": "tests", "data sources": "data",
                     "security audit": "beveiliging"},
            "extra": "Geen leverancier van C.OFFERS: {names}",
            "count": "goed voor {n} van de 5 leveranciers",
        },
        "late": {
            "title": "Jouw late, per incident",
            "intro": "Een rij voor elk incident van `C.INCIDENTS`, met een balk voor het aantal uren tot de melding "
                     "van de leverancier en een streepje bij de grens in `C.LIMITS`; een gevulde cel voor elk "
                     "incident in de uitkomst van jouw `late(C.INCIDENTS, C.LIMITS)`. Een gestreepte rand: wat de "
                     "course geeft, waar het jouwe verschilt.",
            "none": "Hier geeft je functie geen lijst met incidenten. De afbeelding volgt zodra je functie er een "
                    "geeft.",
            "right": "Goed: I-3 en I-4 zijn te laat gemeld, het eerste 16 uur over de grens van 24 voor een ernstig "
                     "incident, het tweede 18 uur over de grens van 72 voor een klein incident. I-1 duurde 30 uur, en "
                     "bij een klein incident is dat op tijd.",
            "fixed": "Je lijst bevat elk incident met een melding na meer dan 24 uur, ook de kleine. Welke grens "
                     "geldt bij een klein incident?",
            "early": "Je lijst bevat de incidenten met een melding op tijd. Welke kant op gaat de vergelijking?",
            "everything": "Je lijst bevat elk incident, ook I-5, gemeld na 6 uur. Wanneer is een incident te laat?",
            "empty": "Je lijst is leeg: elk incident was op tijd. Gaan de balken van I-3 en I-4 voorbij het "
                     "streepje?",
            "off": "Een paar cellen verschillen van de course. Klopt je voorwaarde als het aantal uren boven de "
                   "grens voor de ernst van het incident ligt?",
            "elsewhere": "Goed voor deze incidenten, maar niet in elk geval van de check. Is een melding precies op "
                         "de grens te laat?",
            "heads": ["incident", "ernst", "uren tot melding", "jouw"],
            "severity": {"serious": "ernstig", "minor": "klein"},
            "hours": "uur",
            "extra": "Geen incident van C.INCIDENTS: {names}",
            "count": "goed voor {n} van de 6 incidenten",
        },
        "alarm": {
            "title": "Jouw alarm, per week",
            "intro": "Het aandeel goede antwoorden in elke week van `C.WEEKLY`, met de ondergrens van 87 als "
                     "gestreepte lijn; een ring om de week in de uitkomst van jouw `alarm(C.WEEKLY, 87)`. Een "
                     "gestreepte cirkel: de week van de course, waar het jouwe verschilt.",
            "none": "Hier geeft je functie geen week. De afbeelding volgt zodra je functie een getal geeft.",
            "right": "Goed: het aandeel zakt in week 5 onder de 87, met 86, en blijft in week 6 onder de grens, met "
                     "84, en zo gaat het alarm af in week 6. In week 8 zit het aandeel weer boven de grens, met 88.",
            "once": "Je alarm gaat af in week 5, de eerste week onder de grens. Zat week 4 ook onder de grens?",
            "above": "Je alarm gaat af bij twee weken boven de grens. Welke kant op gaan de vergelijkingen?",
            "back": "Je alarm gaat af in week 8, met het aandeel weer boven de grens. Hoort deze week ook onder de "
                    "grens te zitten?",
            "never": "Je functie geeft 0: geen alarm. Zitten week 5 en week 6 allebei onder de grens?",
            "off": "Je alarm verschilt van de course. Klopt je voorwaarde als deze week en de vorige week allebei "
                   "onder `floor` zitten?",
            "elsewhere": "Goed voor deze weken, maar niet in elk geval van de check. Vraagt je voorwaarde om deze "
                         "week en de vorige week allebei onder `floor`, en om niets meer?",
            "ring": "ring: jouw alarm",
            "floor": "grens 87",
            "week": "week",
            "result": "jouw alarm: week {n}",
            "nothing": "jouw alarm: geen (0)",
        },
        "yours": {"complete": "jouw complete", "late": "jouw late", "alarm": "jouw alarm"},
        "alt": {"complete": "Jouw complete voor de leveranciers van C.OFFERS: {rows}.",
                "late": "Jouw late voor de incidenten van C.INCIDENTS: {rows}.",
                "alarm": "Jouw alarm voor de weken van C.WEEKLY: {rows}."},
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"
_SHOWN = 8   # the most items a message writes out


def _items(v) -> list | None:
    """The learner's answer as a list: a set, list or tuple of names, or of uses written as tuples of names; None for
    anything else."""
    if not isinstance(v, (set, frozenset, list, tuple)):
        return None
    if all(isinstance(x, str) for x in v):
        return list(v)
    if all(isinstance(x, tuple) and all(isinstance(p, str) for p in x) for x in v):
        return list(v)
    return None


def _same(a, b) -> bool:
    """The same items in any container: a set, a list or a tuple, each item once; anything else compares as a
    value."""
    ia, ib = _items(a), _items(b)
    if ia is not None and ib is not None:
        return len(ia) == len(set(ia)) and set(ia) == set(ib)
    return check.same_value(a, b)


def _item_code(x) -> str:
    """One name, or one use, as the lessons write it in code: ("voice team", "calls", "training")."""
    if isinstance(x, tuple):
        return "(" + ", ".join(check._as_code(p) for p in x) + ")"
    return check._as_code(x)


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a set by its items from A to Z, a list or tuple in
    its own order, anything else as Python prints it. Text with a backtick or a brace goes in a code element with the
    braces as entities, so it cannot read as a placeholder."""
    items = _items(v)
    if items is None or isinstance(v, str):
        text_ = check._as_value(v)
    else:
        if isinstance(v, (set, frozenset)):
            items, open_, close = sorted(items), "{", "}"
        elif isinstance(v, tuple):
            open_, close = "(", ")"
        else:
            open_, close = "[", "]"
        if not items:
            return "`set()`" if open_ == "{" else f"`{open_}{close}`"
        inner = ", ".join(_item_code(x) for x in items[:_SHOWN])
        if len(items) > _SHOWN:
            return {"en": f"`{open_}{inner}, …{close}` ({len(items)} items in all)",
                    "nl": f"`{open_}{inner}, …{close}` ({len(items)} items in totaal)"}
        text_ = f"{open_}{inner}{close}"
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    if isinstance(v, (set, frozenset)) and "`" not in text_ and not any("{" in x or "}" in x for x in items):
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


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


def _cell(x: float, y: float, mine: bool, good: bool) -> list:
    """One cell for the learner's answer: filled when the answer holds the item, with a dashed outline when it
    differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = []
    if mine:
        out.append(_rect(x, y, 26, 10, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss,
                         rx=2))
    elif good:
        out.append(f'<circle cx="{x + 13:.1f}" cy="{y + 5:.1f}" r="1.3" style="fill:{ink3}"/>')
    if not good:
        out.append(_rect(x - 2, y - 2, 30, 14, "none", ink, "2 1.5", rx=3))
    return out


def _mark(x: float, y: float, on: bool) -> list:
    """A fact of the course's data, in ink: a box when it holds, a short dash when it does not."""
    if on:
        return [_rect(x, y, 26, 10, "var(--ea-inset)", "var(--ea-ink-2)", rx=2)]
    return [_line(x + 10, y + 5, x + 16, y + 5, "var(--ea-ink-3)", 1)]


def _item_text(x) -> str:
    return " / ".join(x) if isinstance(x, tuple) else x


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(_item_text(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])




def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", width: float = 1.2, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


_CX = 290.0   # the column of the learner's cells
_KCOLS = (70.0, 124.0, 178.0, 232.0)   # the columns of complete: one box for each document


def complete_picture(seen) -> str:
    """A row for each supplier, with a box for each document it hands in, and a cell for each supplier the learner's
    complete gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["complete"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(OFFERS), set(ASKED)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(complete(OFFERS, ASKED))
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_CX + 13, 40, heads[1], 8, 700, ink2, "middle")]
    for k, doc in enumerate(DOCUMENTS):
        parts.append(_t(_KCOLS[k] + 13, 40, w["docs"][doc], 8, 700, ink2, "middle"))
    y0, row = 48.0, 17.0
    right_ = 0
    for r, (name, documents) in enumerate(OFFERS.items()):
        y = y0 + r * row
        good = (name in mine) == (name in want)
        right_ += good
        parts.append(_t(8, y + 8.5, name, 8.5, 500, ink2))
        for k, doc in enumerate(DOCUMENTS):
            parts += _mark(_KCOLS[k], y, doc in documents)
        parts += _cell(_CX, y, name in mine, good)
    height = _foot(w, parts, y0 + len(OFFERS) * row + 6, right_, off, sorted(mine - set(OFFERS)))
    if off:
        def where(test):
            return {n for n, d in OFFERS.items() if test(d)}
        if mine == where(lambda d: not d - ASKED):
            key = "reverse"
        elif mine == where(lambda d: bool(d & ASKED)):
            key = "any"
        elif mine == where(lambda d: d == ASKED):
            key = "exact"
        elif mine >= set(OFFERS):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, complete):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("complete", lang, parts, height, off, [n for n in OFFERS if n in mine], note)


_LCOLS = (8.0, 44.0, 92.0)   # the columns of late: incident, severity, the start of the bars
_LSCALE = 1.5   # the width of one hour


def late_picture(seen) -> str:
    """A row for each incident, with a bar for the hours to its report and a tick at the limit for its severity, and a
    cell for each incident the learner's late gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["late"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(INCIDENTS), dict(LIMITS)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(late(INCIDENTS, LIMITS))
    names = [n for n, s, h in INCIDENTS]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    heads = w["heads"]
    parts = [_t(_LCOLS[0], 40, heads[0], 8, 700, ink2), _t(_LCOLS[1], 40, heads[1], 8, 700, ink2),
             _t(_LCOLS[2], 40, heads[2], 8, 700, ink2), _t(_CX + 13, 40, heads[3], 8, 700, ink2, "middle")]
    y0, row = 48.0, 17.0
    right_ = 0
    for r, (name, severity, hours) in enumerate(INCIDENTS):
        y = y0 + r * row
        good = (name in mine) == (name in want)
        right_ += good
        limit = _LCOLS[2] + LIMITS[severity] * _LSCALE
        parts += [_t(_LCOLS[0], y + 8.5, name, 8.5, 500, ink2),
                  _t(_LCOLS[1], y + 8.5, w["severity"][severity], 8.5, 500, ink2),
                  _rect(_LCOLS[2], y + 1, hours * _LSCALE, 8, "var(--ea-inset)", ink2, rx=1),
                  _line(limit, y - 2, limit, y + 12, ink, 1.6)]
        parts += _cell(_CX, y, name in mine, good)
    axis = y0 + len(INCIDENTS) * row + 2
    parts.append(_line(_LCOLS[2], axis, _LCOLS[2] + 100 * _LSCALE, axis, ink3, 0.8))
    for h in (0, 24, 48, 72, 96):
        x = _LCOLS[2] + h * _LSCALE
        parts += [_line(x, axis, x, axis + 3, ink3, 0.8), _t(x, axis + 12, str(h), 8, 500, ink2, "middle")]
    parts.append(_t(_LCOLS[2] + 100 * _LSCALE + 6, axis + 12, w["hours"], 8, 500, ink2))
    height = _foot(w, parts, axis + 22, right_, off, sorted(mine - set(names)))
    if off:
        def where(test):
            return {n for n, s, h in INCIDENTS if test(s, h)}
        if mine == where(lambda s, h: h > 24):
            key = "fixed"
        elif mine == where(lambda s, h: h < LIMITS[s]):
            key = "early"
        elif mine >= set(names):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, late):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("late", lang, parts, height, off, [n for n in names if n in mine], note)


_AX0, _AX1, _AY0, _AY1 = 44.0, 268.0, 150.0, 50.0   # the chart: the x of week 1 and week 8, the y of 80 and of 95


def _ax(week: float) -> float:
    return _AX0 + (_AX1 - _AX0) * (week - 1) / (len(WEEKLY) - 1)


def _ay(share: float) -> float:
    return _AY0 + (_AY1 - _AY0) * (share - 80) / 15


def alarm_picture(seen) -> str:
    """The share of correct answers week by week, with the floor as a dashed line and a ring around the week the
    learner's alarm gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["alarm"]
    fn = _fn(seen)
    got = _call(lambda: fn(list(WEEKLY), FLOOR)) if fn else None
    if type(got) is not int:
        return _none(w)
    want = alarm(WEEKLY, FLOOR)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    shares = dict(WEEKLY)
    parts = [_t(_AX0 - 8, _AY1 - 12, "%", 8, 700, ink2, "end")]
    for share in (80, 85, 90, 95):
        parts += [_line(_AX0 - 12, _ay(share), _AX0 - 9, _ay(share), ink3, 0.8),
                  _t(_AX0 - 14, _ay(share) + 3, str(share), 8, 500, ink2, "end")]
    parts.append(_line(_AX0 - 9, _ay(FLOOR), _AX1 + 6, _ay(FLOOR), ink, 1, "4 3"))
    parts.append(_t(_AX1 + 8, _ay(FLOOR) + 3, w["floor"], 8, 700, ink))
    for (week, share), (nxt, after) in zip(WEEKLY, WEEKLY[1:]):
        parts.append(_line(_ax(week), _ay(share), _ax(nxt), _ay(after), ink3, 1.2))
    for week, share in WEEKLY:
        parts += [_circle(_ax(week), _ay(share), 3, ink, ink, 1.2),
                  _t(_ax(week), _AY0 + 16, str(week), 8, 500, ink2, "middle")]
    parts.append(_t(_AX1, _AY0 + 28, w["week"], 8, 500, ink2, "end"))
    if got in shares:
        parts.append(_circle(_ax(got), _ay(shares[got]), 6.5, "none", loss if off else pred, 2))
    if off and want in shares:
        parts.append(_circle(_ax(want), _ay(shares[want]), 9.5, "none", ink, 1, "2 1.5"))
    y = _AY0 + 38
    parts += [_circle(12, y + 3, 4.5, "none", pred, 2), _t(22, y + 6, w["ring"], 8, 500, ink2)]
    y += 16
    result = w["result"].format(n=got) if got else w["nothing"]
    parts += [_line(8, y, 322, y, ink3, 0.8), _t(8, y + 14, result, 9, 700, loss if off else _PRED_TEXT)]
    height = y + 22
    if off:
        if got == 0:
            key = "never"
        elif got == alarm_first(WEEKLY, FLOOR):
            key = "once"
        elif got == _two(WEEKLY, FLOOR, lambda p, a, f: p > f and a > f):
            key = "above"
        elif got == _two(WEEKLY, FLOOR, lambda p, a, f: p < f and a > f):
            key = "back"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, alarm):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("alarm", lang, parts, height, off, [str(got)], note)


def _two(weekly, floor, test):
    """The first week where test holds for the week before, this week and the floor; 0 when there is none."""
    previous = 100
    for week, accuracy in weekly:
        if test(previous, accuracy, floor):
            return week
        previous = accuracy
    return 0


def alarm_first(weekly, floor):
    """The first week below the floor: what alarm gives with only accuracy < floor in its condition."""
    return _two(weekly, floor, lambda p, a, f: a < f)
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
    """A list or dict of the lesson's, written in the check's messages by its name, such as C.OFFERS; the learner's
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


_OFFERS = Named(OFFERS, "C.OFFERS")
_ASKED = Named(ASKED, "C.ASKED")
_INCIDENTS = Named(INCIDENTS, "C.INCIDENTS")
_LIMITS = Named(LIMITS, "C.LIMITS")
_WEEKLY = Named(WEEKLY, "C.WEEKLY")


# exercise 1: complete, the suppliers that hand in every document the buyer asks for
def _co(fill: str) -> str:
    return ("def complete(offers, required):\n    found = []\n    for name, documents in offers.items():\n"
            f"        if {fill}:\n            found.append(name)\n    return found\n")


_CO_START = _co("...")
_CO = _co("len(required - documents) == 0")
_CO_COUNT = _co("len(documents) >= len(required)")
_CO_REVERSE = _co("len(documents - required) == 0")
_CO_ANY = _co("len(required & documents) > 0")
_CO_EXACT = _co("documents == required")
_CO_OPPOSITE = _co("len(required - documents) > 0")
_CO_NOLEN = _co("required - documents == 0")
_CO_TEXT = _co('len(required - "documents") == 0')
_CO_DICT = _co("len(required - offers) == 0")
_CO_LEN = _co("len(required) - documents == 0")


# exercise 2: late, the incidents reported later than the contract allows
def _la(fill: str) -> str:
    return ("def late(incidents, limits):\n    found = []\n    for name, severity, hours in incidents:\n"
            f"        if {fill}:\n            found.append(name)\n    return found\n")


_LA_START = _la("...")
_LA = _la("hours > limits[severity]")
_LA_ON = _la("hours >= limits[severity]")
_LA_FIXED = _la("hours > 24")
_LA_EARLY = _la("hours < limits[severity]")
_LA_TEXT = _la('"hours > limits[severity]"')
_LA_QUOTES = _la('hours > limits["severity"]')
_LA_DICT = _la("hours > limits")
_LA_SEVERITY = _la("hours > severity")


# exercise 3: alarm, the week with two weeks in a row below the floor
def _al(fill: str) -> str:
    return ("def alarm(weekly, floor):\n    previous = 100\n    for week, accuracy in weekly:\n"
            f"        if {fill}:\n            return week\n        previous = accuracy\n    return 0\n")


_AL_START = _al("...")
_AL = _al("previous < floor and accuracy < floor")
_AL_FALLING = _al("previous < floor and accuracy < previous")
_AL_ONCE = _al("accuracy < floor")
_AL_ABOVE = _al("previous > floor and accuracy > floor")
_AL_BACK = _al("previous < floor and accuracy > floor")
_AL_TEXT = _al('"previous < floor and accuracy < floor"')
_AL_LIST = _al("previous < floor and weekly < floor")
_AL_WORD = _al('previous < "floor" and accuracy < "floor"')

# The visible cases of complete have no supplier with as many documents as asked but the wrong ones, so that a
# function that counts documents gives the same; a hidden case holds Oak, with four documents and none of them asked.
# The visible cases of late have no report that took exactly as long as its limit, so that a function with >= gives
# the same; a hidden case holds two such reports. In the visible cases of alarm, the second week below the floor is
# always lower than the first, so that a function that asks for a falling share gives the same; a hidden case holds a
# second week that is below the floor and higher than the first.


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


EXERCISES = {
    "complete": FunctionBox(
        name="complete",
        function="complete",
        start=_CO_START,
        solution=_CO,
        visible=[(_OFFERS, _ASKED),
                 (_named({"Fir": {"test report"}, "Hazel": {"test report", "security audit"}}),
                  _named({"test report", "security audit"}))],
        hidden=[(_OFFERS, _named({"documentation"})),
                (_named({"Oak": {"demo", "price list", "brochure", "video"}}), _ASKED),
                (_named({}), _ASKED), (_OFFERS, _named(set())),
                (_named({"Willow": {"documentation", "test report"}, "Yew": {"documentation"}}),
                 _named({"documentation", "test report"}))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=complete_picture,
        mistakes=[
            Mistake("reverse", wrong=_CO_REVERSE,
                    en="`{call}` gives {got}, and it should give {want}: your function takes `required` away from "
                       "`documents`, so it keeps the suppliers that hand in nothing extra. Which set should you take "
                       "away from which?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie haalt `required` weg uit "
                       "`documents`, en houdt zo de leveranciers zonder extra documenten over. Welke set hoort van "
                       "welke af te gaan?"),
            Mistake("any", wrong=_CO_ANY,
                    en="`{call}` gives {got}, and it should give {want}: with `&` and `> 0`, one document of "
                       "`required` is enough. Should a supplier hand in all of them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `&` en `> 0` is één document van "
                       "`required` genoeg. Hoort een leverancier elk gevraagd document in te leveren?"),
            Mistake("exact", wrong=_CO_EXACT,
                    en="`{call}` gives {got}, and it should give {want}: with `==`, a supplier that hands in an extra "
                       "document drops out. Does an extra document make a supplier less complete?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `==` valt een leverancier met een extra "
                       "document af. Maakt een extra document een leverancier minder compleet?"),
            Mistake("opposite", wrong=_CO_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the suppliers that miss at "
                       "least one document. How many documents may be missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de leveranciers met minstens één "
                       "ontbrekend document. Hoeveel documenten mogen er ontbreken?"),
            Mistake("nolen", wrong=_CO_NOLEN,
                    en="`{call}` gives {got}, and it should give {want}: `required - documents` is a set, and a set "
                       "is never equal to the number 0. How do you count the items of a set?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `required - documents` is een set, en een set "
                       "is nooit gelijk aan het getal 0. Hoe tel je de items van een set?"),
            Mistake("text", error=_type_error("'set'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `-` takes a set away from a set, and "
                       "your condition takes away a piece of text. Which name holds the set of documents of one "
                       "supplier?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `-` haalt een set weg uit een set, en je "
                       "voorwaarde haalt een stuk tekst weg. Welke naam bevat de set met documenten van één "
                       "leverancier?"),
            Mistake("dict", error=_type_error("'set'", "'dict'"),
                    en="With `{call}`, your function stops with a `TypeError`: `offers` is the dict of all suppliers, "
                       "and `-` cannot take a dict away from a set. Which name in the `for` holds the documents of "
                       "one supplier?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `offers` is de dict met alle leveranciers, "
                       "en `-` kan geen dict weghalen uit een set. Welke naam in de `for` bevat de documenten van één "
                       "leverancier?"),
            Mistake("len", error=_type_error("'int'", "'set'"),
                    en="With `{call}`, your function stops with a `TypeError`: `len(required)` is a number, and `-` "
                       "cannot take a set away from a number. Where does the closing parenthesis of `len` go?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `len(required)` is een getal, en `-` kan "
                       "geen set weghalen uit een getal. Waar hoort het sluithaakje van `len`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: no document of `required` is missing from "
                            "`documents`.",
                      "nl": "Vervang de `...` door een voorwaarde: geen enkel document van `required` ontbreekt in "
                            "`documents`."},
            "arguments": _args_text("offers, required",
                                    {"en": "a dict of suppliers, each with a set of documents, and a set of the "
                                           "documents asked for",
                                     "nl": "een dict met leveranciers, elk met een set documenten, en een set met de "
                                           "gevraagde documenten"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "supplier that hands in every document of `required`, and for no other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke leverancier "
                            "met elk document van `required`, en voor geen enkele andere?"},
            "almost": {"en": "Right for the cases the check shows first, in which a supplier with as many documents "
                             "as asked also has the right ones. But `{call}` gives {got}, and it should give {want}. "
                             "Does your condition look at which documents are missing?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin een leverancier met "
                             "genoeg documenten ook de juiste heeft. Maar `{call}` geeft {got}, en het moet {want} "
                             "zijn. Kijkt je voorwaarde naar de ontbrekende documenten?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which document is missing most often?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk document ontbreekt het vaakst?"},
        },
    ),
    "late": FunctionBox(
        name="late",
        function="late",
        start=_LA_START,
        solution=_LA,
        visible=[(_INCIDENTS, _LIMITS),
                 (_named([("J-1", "serious", 25), ("J-2", "minor", 25)]), _LIMITS)],
        hidden=[(_named([("K-1", "serious", 24), ("K-2", "minor", 72)]), _LIMITS),
                (_INCIDENTS, _named({"serious": 4, "minor": 100})), (_named([]), _LIMITS),
                (_named([("L-1", "critical", 2)]), _named({"critical": 1}))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=late_picture,
        mistakes=[
            Mistake("fixed", wrong=_LA_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your function compares each report with 24 "
                       "hours, while a minor incident may take longer. Which name holds the limit for this "
                       "severity?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt elke melding met 24 uur, "
                       "terwijl een klein incident langer mag duren. Welke naam bevat de grens voor deze ernst?"),
            Mistake("early", wrong=_LA_EARLY,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the incidents reported in "
                       "time. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de incidenten die op tijd zijn "
                       "gemeld. Welke kant op gaat de vergelijking?"),
            Mistake("text", wrong=_LA_TEXT, **_TEXT_MISTAKE),
            Mistake("quotes", error=_key_error(("severity",)),
                    en="With `{call}`, your function stops with a `KeyError`: with quotes, `\"severity\"` is the word "
                       "itself, and `limits` has no such key. Which name holds the severity of this incident?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: met aanhalingstekens is `\"severity\"` het "
                       "woord zelf, en `limits` heeft zo'n key niet. Welke naam bevat de ernst van dit incident?"),
            Mistake("dict", error=_type_error("'>'", "'int'", "'dict'"),
                    en="With `{call}`, your function stops with a `TypeError`: `limits` is the dict of all limits, and "
                       "`>` cannot compare a number with a dict. How do you look up the limit for one severity?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `limits` is de dict met alle grenzen, en "
                       "`>` kan een getal niet met een dict vergelijken. Hoe zoek je de grens voor één ernst op?"),
            Mistake("severity", error=_type_error("'>'", "'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `severity` is a word, such as "
                       "`\"minor\"`, and `>` cannot compare a number with a word. Where is the limit for that word?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `severity` is een woord, zoals "
                       "`\"minor\"`, en `>` kan een getal niet met een woord vergelijken. Waar staat de grens voor "
                       "dat woord?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `hours` is more than the limit in `limits` for "
                            "`severity`.",
                      "nl": "Vervang de `...` door een voorwaarde: `hours` is meer dan de grens in `limits` voor "
                            "`severity`."},
            "arguments": _args_text("incidents, limits",
                                    {"en": "a list of incidents, each a name, a severity and hours, and a dict of "
                                           "limits",
                                     "nl": "een lijst met incidenten, elk een naam, een ernst en een aantal uren, en "
                                           "een dict met grenzen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "incident that took more hours than the limit for its severity, and for no other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elk incident met "
                            "meer uren dan de grens voor de ernst, en voor geen enkel ander?"},
            "almost": {"en": "Right for the cases the check shows first, in which no report took exactly as long as "
                             "its limit. But `{call}` gives {got}, and it should give {want}. Is a report right on "
                             "the limit late?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder melding van precies de "
                             "grens. Maar `{call}` geeft {got}, en het moet {want} zijn. Is een melding precies op de "
                             "grens te laat?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which late incident missed its limit by the "
                              "most hours?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk te laat incident ging het verst over "
                              "de grens?"},
        },
    ),
    "alarm": FunctionBox(
        name="alarm",
        function="alarm",
        start=_AL_START,
        solution=_AL,
        visible=[(_WEEKLY, 87), (_named([(1, 70), (2, 60), (3, 50)]), 65)],
        hidden=[(_named([(1, 80), (2, 85), (3, 90)]), 87), (_WEEKLY, 80), (_named([]), 87),
                (_named([(1, 86), (2, 95), (3, 86)]), 87), (_WEEKLY, 90), (_named([(1, 87), (2, 87)]), 87)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=alarm_picture,
        mistakes=[
            Mistake("once", wrong=_AL_ONCE,
                    en="`{call}` gives {got}, and it should give {want}: your function raises the alarm at the first "
                       "week below `floor`. What about the week before it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie slaat alarm bij de eerste week onder "
                       "`floor`. Hoe zit het met de vorige week?"),
            Mistake("above", wrong=_AL_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: your function looks for two weeks above "
                       "`floor`. Which way round do the comparisons go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie zoekt twee weken boven `floor`. "
                       "Welke kant op gaan de vergelijkingen?"),
            Mistake("back", wrong=_AL_BACK,
                    en="`{call}` gives {got}, and it should give {want}: your function finds the week the share is "
                       "back above `floor`. Should this week be below `floor` too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vindt de week waarin het aandeel "
                       "weer boven `floor` zit. Hoort deze week ook onder `floor` te zitten?"),
            Mistake("text", wrong=_AL_TEXT, **_TEXT_MISTAKE),
            Mistake("list", error=_type_error("'<'", "'list'", "'int'"),
                    en="With `{call}`, your function stops with a `TypeError`: `weekly` is the list of all weeks, and "
                       "`<` cannot compare a list with a number. Which name holds the share of this week?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `weekly` is de lijst met alle weken, en `<` "
                       "kan een lijst niet met een getal vergelijken. Welke naam bevat het aandeel van deze week?"),
            Mistake("word", error=_type_error("'<'", "'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: with quotes, `\"floor\"` is the word "
                       "itself, and `<` cannot compare a number with a word. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"floor\"` het "
                       "woord zelf, en `<` kan een getal niet met een woord vergelijken. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `previous` is below `floor`, and `accuracy` is below "
                            "`floor`.",
                      "nl": "Vervang de `...` door een voorwaarde: `previous` zit onder `floor`, en `accuracy` zit "
                            "onder `floor`."},
            "arguments": _args_text("weekly, floor",
                                    {"en": "a list of weeks, each a week and a share, and a number for the floor",
                                     "nl": "een lijst met weken, elk een week en een aandeel, en een getal voor de "
                                           "ondergrens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold only when this "
                            "week and the week before are both below `floor`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde alleen als deze week "
                            "en de vorige week allebei onder `floor` zitten?"},
            "almost": {"en": "Right for the cases the check shows first, in which the second week below the floor is "
                             "always lower than the first. But `{call}` gives {got}, and it should give {want}. Does "
                             "your condition ask for exactly this: this week and the week before both below "
                             "`floor`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de tweede week onder de "
                             "ondergrens steeds lager is dan de eerste. Maar `{call}` geeft {got}, en het moet {want} "
                             "zijn. Vraagt je voorwaarde precies dit: deze week en de vorige week allebei onder "
                             "`floor`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which week would the alarm go off if the "
                              "city acted at the first dip?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke week gaat het alarm af als de "
                              "stad al bij de eerste dip ingrijpt?"},
        },
    ),
}

REQUIRED = ["complete", "late", "alarm", "aircanada"]

CASES = [
    ("complete", _CO_START, "empty", None),
    ("complete", "", "empty", None),
    ("complete", _CO, "correct", None),
    ("complete", _co("required <= documents"), "correct", None),
    ("complete", _co("not required - documents"), "correct", None),
    ("complete", _co("len(required & documents) == len(required)"), "correct", None),
    ("complete", _co("required.issubset(documents)"), "correct", None),
    ("complete", _CO_COUNT, "almost", None),
    ("complete", _CO_REVERSE, "wrong", "reverse"),
    ("complete", _CO_ANY, "wrong", "any"),
    ("complete", _CO_EXACT, "wrong", "exact"),
    ("complete", _CO_OPPOSITE, "wrong", "opposite"),
    ("complete", _CO_NOLEN, "wrong", "nolen"),
    ("complete", _co('name != "Maple"'), "wrong", None),
    ("complete", _CO_TEXT, "error", "text"),
    ("complete", _co("len(required - name) == 0"), "error", "text"),
    ("complete", _CO_DICT, "error", "dict"),
    ("complete", _CO_LEN, "error", "len"),
    ("complete", _co("len(required - documents) == 0)"), "error", None),
    ("complete", _co("len(required - document) == 0"), "error", None),
    ("complete", _CO.replace("def complete(offers, required):", "def complete(offers):"), "error", "arguments"),
    ("complete", _CO.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("complete", _CO.replace("return ", "answer = "), "wrong", "no-return"),
    ("complete", _CO.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("complete", _CO + "    more = ...\n", "wrong", "dots-left"),
    ("complete", "x = 1\n", "wrong", "no-function"),
    ("late", _LA_START, "empty", None),
    ("late", "", "empty", None),
    ("late", _LA, "correct", None),
    ("late", _la("limits[severity] < hours"), "correct", None),
    ("late", _la("hours - limits[severity] > 0"), "correct", None),
    ("late", _la("not hours <= limits[severity]"), "correct", None),
    ("late", _LA_ON, "almost", None),
    ("late", _LA_FIXED, "wrong", "fixed"),
    ("late", _LA_EARLY, "wrong", "early"),
    ("late", _la("limits[severity] > hours"), "wrong", "early"),
    ("late", _LA_TEXT, "wrong", "text"),
    ("late", _la("hours > 72"), "wrong", None),
    ("late", _LA_QUOTES, "error", "quotes"),
    ("late", _LA_DICT, "error", "dict"),
    ("late", _LA_SEVERITY, "error", "severity"),
    ("late", _la("hours > limits[severity])"), "error", None),
    ("late", _la("hour > limits[severity]"), "error", None),
    ("late", _LA.replace("def late(incidents, limits):", "def late(incidents):"), "error", "arguments"),
    ("late", _LA.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("late", _LA.replace("return ", "answer = "), "wrong", "no-return"),
    ("late", _LA.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("late", _LA + "    more = ...\n", "wrong", "dots-left"),
    ("late", "x = 1\n", "wrong", "no-function"),
    ("alarm", _AL_START, "empty", None),
    ("alarm", "", "empty", None),
    ("alarm", _AL, "correct", None),
    ("alarm", _al("accuracy < floor and previous < floor"), "correct", None),
    ("alarm", _al("max(previous, accuracy) < floor"), "correct", None),
    ("alarm", _al("not (previous >= floor or accuracy >= floor)"), "correct", None),
    ("alarm", _AL_FALLING, "almost", None),
    ("alarm", _AL_ONCE, "wrong", "once"),
    ("alarm", _AL_ABOVE, "wrong", "above"),
    ("alarm", _AL_BACK, "wrong", "back"),
    ("alarm", _AL_TEXT, "wrong", "text"),
    ("alarm", _al("previous < 87 and accuracy < 87"), "wrong", None),
    ("alarm", _AL_LIST, "error", "list"),
    ("alarm", _AL_WORD, "error", "word"),
    ("alarm", _al("previous < floor and accuracy < floor)"), "error", None),
    ("alarm", _al("previos < floor and accuracy < floor"), "error", None),
    ("alarm", _AL.replace("def alarm(weekly, floor):", "def alarm(weekly):"), "error", "arguments"),
    ("alarm", _AL.replace("            return week\n", "            if week == -1:\n                return week\n")
     .replace("    return 0\n", "    if previous == -1:\n        return 0\n"), "wrong", "unreached"),
    ("alarm", _AL.replace("return ", "answer = "), "wrong", "no-return"),
    ("alarm", _AL.replace("return week", "print(week)").replace("    return 0\n", "    print(0)\n"), "wrong",
     "prints"),
    ("alarm", _AL + "    more = ...\n", "wrong", "dots-left"),
    ("alarm", "x = 1\n", "wrong", "no-function"),
]
