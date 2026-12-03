# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-impact-assessments: dpia gives the plans that meet two or more of the nine criteria for a
DPIA; to_discuss gives the questions of a small IAMA whose answer is not yes; fria gives the deployers that must
assess the impact on fundamental rights under Article 27 of the AI Act.

Sources, read on 3 December 2026.
- ICO, When do we need to do a DPIA?, dated 13 October 2025 (under review because of the Data (Use and Access) Act),
  https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/when-do-we-need-to-do-a-dpia:
  Article 35(1) GDPR asks for an assessment when processing "is likely to result in a high risk to the rights and
  freedoms of natural persons."; "the controller shall, prior to the processing, carry out an assessment of the
  impact."; Article 35(3) names three cases: systematic and extensive profiling with significant effects, large-scale
  use of special category or criminal offence data, and systematic monitoring of a publicly accessible area on a
  large scale; the nine criteria of the European guidelines (WP248): evaluation or scoring, automated decision-making
  with legal or similarly significant effect, systematic monitoring, sensitive or highly personal data, large scale,
  matching or combining datasets, vulnerable data subjects, innovative technology, and preventing people from
  exercising a right or using a service or contract; "In most cases, a combination of two of these factors indicates
  the need for a DPIA. However, this is not a strict rule."; "in some cases you may need to do a DPIA if only one
  factor is present"; "If in any doubt, we would always recommend that you do a DPIA."
- AI Act, Article 27, as consolidated by Springlex (page of 2 December 2026, paragraphs 4 and 5 as replaced by
  Regulation (EU) 2026/1744, published on 24 July 2026),
  https://www.springlex.eu/en/packages/ai-act/ai-act-regulation/article-27/: the deployers that are bodies governed
  by public law, private entities providing public services, and the deployers of the systems of points 5 (b) and (c)
  of Annex III (creditworthiness and credit scores; risk and prices of life and health insurance) assess the impact
  on fundamental rights, with the exception of "high-risk AI systems intended to be used in the area listed in point 2
  of Annex III" (critical infrastructure); the assessment consists of the deployer's processes, "a description of the
  period of time within which, and the frequency with which", "the categories of natural persons and groups likely to
  be affected by its use in the specific context;", the specific risks of harm, "a description of the implementation
  of human oversight measures, according to the instructions for use;" and the measures if the risks materialise,
  with internal governance and complaint mechanisms; it "applies to the first use of the high-risk AI system."; the
  deployer "shall notify the market surveillance authority of its results"; where a DPIA under Article 35 GDPR already
  meets an obligation, the deployer may refer to it; "The AI Office shall develop a template for a questionnaire,
  including through an automated tool,". artificialintelligenceact.eu, https://artificialintelligenceact.eu/article/27/:
  "Comes into force 2 December 2027 (high-risk under Annex III)".
- LexisNexis, Commission seeks feedback on draft fundamental rights impact assessment template under EU AI Act,
  16 November 2026,
  https://www.lexisnexis.co.uk/legal/news/commission-seeks-feedback-on-draft-fundamental-rights-impact-assessment-template-under-eu-ai-act:
  "The European Commission has launched a consultation on a draft template and accompanying explanatory notice";
  the template "follows the structure of Article 27(1) of the EU AI Act and provides a questionnaire".
- Utrecht University, IAMA makes careful decision about deployment of algorithms possible, 9 November 2021,
  https://www.uu.nl/en/news/iama-makes-careful-decision-about-deployment-of-algorithms-possible: made by "Mirko Tobias
  Schäfer, Arthur Vankan and Iris Muis of Utrecht Data School and Professor of Fundamental Rights Janneke Gerards"; "At
  the request of the Ministry of the Interior and Kingdom Relations of the Netherlands"; it "supports organisations in
  making decisions about the development and deployment of algorithms"; "IT, data managers, lawyers, really everyone
  involved needs to be at the table."
- Rijksoverheid, Impact Assessment Mensenrechten en Algoritmes, 16 February 2026,
  https://www.rijksoverheid.nl/documenten/rapporten/2026/02/16/impact-assessment-mensenrechten-en-algoritmes: "Het
  Impact Assessment Mensenrechten en Algoritmes (IAMA) is geactualiseerd."; it is "verkort, aangevuld met een apart
  toelichtingsdocument en in lijn gebracht met artikel 27 van de AI-verordening"; the update is "gebaseerd op
  gebruikersfeedback en praktijkervaringen"; the questions of the AI Act are "herkenbaar gemarkeerd".
  Rijksoverheid, IAMA in actie, 20 June 2024,
  https://www.rijksoverheid.nl/documenten/2024/06/20/iama-in-actie-lessons-learned-van-15-iama-trajecten-bij-nederlandse-overheidsorganisaties:
  lessons from 15 IAMA trajectories at Dutch government organizations, among them municipalities and the tax authority.
- Government of Canada, Algorithmic Impact Assessment tool, modified 15 September 2026,
  https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai/algorithmic-impact-assessment.html:
  "The Algorithmic Impact Assessment (AIA) is a mandatory risk assessment tool intended to support the Treasury
  Board's Directive on Automated Decision-Making."; 65 risk questions and 41 mitigation questions; four impact levels,
  from "Little to no impact" to "Very high impact"; "The AIA should be completed at the beginning of the design phase
  of a project."
- Council of Europe, HUDERIA: New tool to assess the impact of AI systems on human rights, 2 December 2024,
  https://www.coe.int/en/web/portal/-/huderia-new-tool-to-assess-the-impact-of-ai-systems-on-human-rights: adopted by
  the Committee on Artificial Intelligence (CAI) in November 2024; "is specifically tailored to protect and promote
  human rights, democracy and the rule of law."; "The methodology provides for the creation of a risk mitigation plan
  to minimise or eliminate the identified risks."; "The methodology requires regular reassessments".

The town, its plans, the small IAMA and the deployers are made up by the course. Not legal advice. The pictures show
the learner's values with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-impact-assessments"
LANGS = ("en", "nl")
# The nine criteria of the European data protection authorities (WP248, adopted by the EDPB) for processing that is
# likely to be high risk, as the course writes them. In most cases, two of them point to a DPIA.
CRITERIA = ["scoring", "automated decision", "monitoring", "sensitive data", "large scale", "matching",
            "vulnerable people", "new technology", "blocks a right"]

# Six plans of a made-up town: for each plan, the criteria it meets.
PROJECTS = {
    "parking cameras": ["monitoring", "large scale"],
    "benefit check": ["scoring", "vulnerable people"],
    "chatbot": ["new technology"],
    "road sensors": [],
    "school transport": ["vulnerable people", "matching"],
    "staff rota": ["sensitive data"],
}

# A small IAMA, made up by the course: eight questions, two for each part, and the answers so far: "yes", "no", or
# "" for a question nobody has answered yet. Each question is put so that "yes" is the answer that lets the plan go on.
IAMA = {
    "goal clear": "yes",
    "legal basis": "yes",
    "data good": "no",
    "bias tested": "",
    "human decides": "yes",
    "explainable": "",
    "necessary": "yes",
    "proportionate": "no",
}
PARTS = [("why", ["goal clear", "legal basis"]), ("what", ["data good", "bias tested"]),
         ("how", ["human decides", "explainable"]), ("rights", ["necessary", "proportionate"])]

# Six deployers of a high-risk AI system of Annex III, none of them for critical infrastructure: the name, the kind
# ("public body", "public service" for a private company that provides a public service, or "private") and what the
# system is used for. Under Article 27, public bodies, public services and the deployers of systems for credit scores
# and for prices of life and health insurance assess the impact on fundamental rights.
DEPLOYERS = [
    {"name": "town hall", "kind": "public body", "use": "benefits check"},
    {"name": "bank", "kind": "private", "use": "credit score"},
    {"name": "insurer", "kind": "private", "use": "health insurance price"},
    {"name": "college", "kind": "public body", "use": "exam grading"},
    {"name": "shop chain", "kind": "private", "use": "hiring"},
    {"name": "temp agency", "kind": "private", "use": "hiring"},
]
SCORING = ["credit score", "life insurance price", "health insurance price"]


def dpia(projects):
    found = []
    for name, criteria in projects.items():
        if len(criteria) >= 2:
            found.append(name)
    return found


def to_discuss(iama):
    found = []
    for question, answer in iama.items():
        if answer != "yes":
            found.append(question)
    return found


def fria(deployers, scoring):
    found = []
    for deployer in deployers:
        if deployer["kind"] != "private" or deployer["use"] in scoring:
            found.append(deployer["name"])
    return found


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up data."""
    answers = list(IAMA.values())
    return {
        "criteria": len(CRITERIA),
        "projects": len(PROJECTS),
        "dpia": dpia(PROJECTS),
        "one": [n for n, c in PROJECTS.items() if len(c) == 1],
        "questions": len(IAMA),
        "to_discuss": to_discuss(IAMA),
        "open": answers.count(""),
        "no": answers.count("no"),
        "yes": answers.count("yes"),
        "deployers": len(DEPLOYERS),
        "fria": fria(DEPLOYERS, SCORING),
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
        "title": "Three impact assessments",
        "caption": "Weigh the effects on people before use",
        "rows": ["from", "about", "who", "when"],
        "columns": [
            ("DPIA", [["GDPR, Article 35"], ["personal data"], ["the controller", "of the data"],
                      ["before the", "processing"]]),
            ("FRIA", [["AI Act, Article 27"], ["fundamental", "rights"],
                      ["public bodies,", "public services,", "credit, insurance"], ["before first use"]]),
            ("IAMA", [["Dutch government"], ["human rights", "and algorithms"], ["Dutch government", "organizations"],
                      ["before building", "or using"]]),
        ],
        "bottom": "All three: look ahead, write it down, decide, look again",
        "alt": "Three impact assessments, side by side. The DPIA comes from Article 35 of the GDPR, is about personal "
               "data, is done by the controller of the data, before the processing. The FRIA comes from Article 27 of "
               "the AI Act, is about fundamental rights, is done by public bodies, public services and the deployers "
               "of systems for credit and insurance, before first use. The IAMA comes from the Dutch government, is "
               "about human rights and algorithms, is used by Dutch government organizations, before building or "
               "using a system. Under the three columns: all three look ahead, write it down, decide, and look "
               "again later.",
    },
    "nl": {
        "title": "Drie effectbeoordelingen",
        "caption": "Vooraf de gevolgen voor mensen wegen",
        "rows": ["bron", "over", "wie", "wanneer"],
        "columns": [
            ("DPIA", [["AVG, artikel 35"], ["persoonsgegevens"], ["de verwerkings-", "verantwoordelijke"],
                      ["voordat de", "verwerking begint"]]),
            ("FRIA", [["AI Act, artikel 27"], ["grondrechten"],
                      ["overheden,", "openbare diensten,", "krediet, verzekering"], ["voor het eerste", "gebruik"]]),
            ("IAMA", [["Rijksoverheid"], ["mensenrechten", "en algoritmes"], ["overheids-", "organisaties"],
                      ["voor bouw of", "gebruik"]]),
        ],
        "bottom": "Alle drie: vooruit kijken, vastleggen, besluiten, herzien",
        "alt": "Drie effectbeoordelingen naast elkaar. De DPIA komt uit artikel 35 van de AVG en gaat over "
               "persoonsgegevens; de verwerkingsverantwoordelijke doet de DPIA voordat de verwerking begint. De FRIA "
               "komt uit artikel 27 van de AI Act en gaat over grondrechten; overheden, openbare diensten en "
               "gebruiksverantwoordelijken van systemen voor krediet en verzekeringen doen de FRIA voor het eerste "
               "gebruik. Het IAMA komt van de Rijksoverheid en gaat over mensenrechten en algoritmes; "
               "overheidsorganisaties gebruiken het IAMA voor de bouw of het gebruik van een systeem. Onder de drie "
               "kolommen: alle drie kijken vooruit, leggen vast, besluiten en kijken later opnieuw.",
    },
}

_COLX = (8.0, 116.0, 224.0)   # the left edge of each column
_CW = 98.0                  # the width of a column


def idea_picture(lang: str) -> str:
    """Three columns, one for the DPIA, the FRIA and the IAMA, each with where it comes from, what it is about, who
    does it and when; under them, the steps all three share. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = 40
    # the rows line up across the columns: each row is as high as its longest cell
    heights = [max(len(cells[r]) for _, cells in w["columns"]) for r in range(len(w["rows"]))]
    bottom = top + 24 + sum(10 + 10 * h + 6 for h in heights) + 2
    for (name, cells), x in zip(w["columns"], _COLX):
        parts += [_rect(x, top, _CW, bottom - top, "var(--ea-inset)", ink3, rx=4),
                  _t(x + _CW / 2, top + 17, name, 12, 700, ink, "middle")]
        y = top + 24
        for label, lines, h in zip(w["rows"], cells, heights):
            parts.append(_t(x + 7, y + 8, label, 8, 500, ink3))
            for k, line in enumerate(lines):
                parts.append(_t(x + 7, y + 19 + 10 * k, line, 8.5, 500, ink))
            y += 10 + 10 * h + 6
    y = bottom + 14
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
        "dpia": {
            "title": "Your dpia, plan by plan",
            "intro": "A row for each plan of `C.PROJECTS`, with a box for each of the nine criteria it meets, in the "
                     "order of `C.CRITERIA`, and the count; a filled cell for each plan your `dpia(C.PROJECTS)` "
                     "gives. A dashed outline: what the course gives, where yours differs.",
            "none": "Here your function gives no list of plans. As soon as it gives one, the picture follows.",
            "right": "Right: the parking cameras, the benefit check and the school transport each meet two criteria. "
                     "The chatbot and the staff rota meet one: no DPIA by the rule of thumb, though one criterion can "
                     "be enough, and in doubt the ICO advises one.",
            "one": "Your list holds every plan with at least one criterion, the chatbot too. How many criteria point "
                   "to a DPIA in most cases?",
            "opposite": "Your list holds the plans with fewer than two criteria. Which way round does your condition "
                        "go?",
            "everything": "Your list holds every plan, the road sensors too, with no criterion at all. How many "
                          "criteria does a plan need?",
            "empty": "Your list is empty: no plan needs a DPIA. Are two criteria not enough?",
            "off": "Some cells differ from the course. Does your condition keep a plan with two or more criteria?",
            "elsewhere": "Right for these plans, but not in every case of the check. Does a plan with three criteria "
                         "need a DPIA?",
            "heads": ["plan", "criteria", "count", "yours"],
            "legend": "1 scoring, 2 automated decision, 3 monitoring, 4 sensitive data, 5 large scale, 6 matching, "
                      "7 vulnerable people, 8 new technology, 9 blocks a right",
            "extra": "Not a plan of C.PROJECTS: {names}",
            "count": "right for {n} of 6 plans",
        },
        "to_discuss": {
            "title": "Your to_discuss, question by question",
            "intro": "A row for each question of `C.IAMA`, by part, with the answer so far: yes, no, or open for an "
                     "empty answer; a filled cell for each question your `to_discuss(C.IAMA)` gives. A dashed "
                     "outline: what the course gives, where yours differs.",
            "none": "Here your function gives no list of questions. As soon as it gives one, the picture follows.",
            "right": "Right: two answers are no, `data good` and `proportionate`, and two are open, `bias tested` and "
                     "`explainable`. The team talks these four through before it gives its advice.",
            "no": "Your list holds only the questions answered no. What about `bias tested` and `explainable`, "
                  "which nobody has answered yet?",
            "open": "Your list holds only the open questions. What about `data good` and `proportionate`, "
                    "answered no?",
            "opposite": "Your list holds the questions answered yes. Which way round does your condition go?",
            "everything": "Your list holds every question, the four answered yes too. Which answer lets a plan go "
                          "on?",
            "empty": "Your list is empty: nothing to discuss. Is every answer yes?",
            "off": "Some cells differ from the course. Does your condition keep every question whose answer is not "
                   "yes?",
            "elsewhere": "Right for these questions, but not in every case of the check. What about an answer such as "
                         "\"partly\"?",
            "heads": ["part", "question", "answer", "yours"],
            "parts": {"why": "why", "what": "what", "how": "how", "rights": "rights"},
            "answers": {"yes": "yes", "no": "no", "": "open"},
            "extra": "Not a question of C.IAMA: {names}",
            "count": "right for {n} of 8 questions",
        },
        "fria": {
            "title": "Your fria, deployer by deployer",
            "intro": "A row for each deployer of `C.DEPLOYERS`, with its kind and its use, and a box when the use is "
                     "in `C.SCORING`; a filled cell for each deployer your `fria(C.DEPLOYERS, C.SCORING)` gives. A "
                     "dashed outline: what the course gives, where yours differs.",
            "none": "Here your function gives no list of deployers. As soon as it gives one, the picture follows.",
            "right": "Right: the town hall and the college are public bodies, and the bank and the insurer score "
                     "people for credit and insurance. The shop chain and the temp agency use a high-risk system for "
                     "hiring and need no FRIA; Article 26 still gives them duties as deployers.",
            "kind": "Your list holds only the public bodies. What about the bank and the insurer, which score people?",
            "use": "Your list holds only the bank and the insurer. What about the town hall and the college, two "
                   "public bodies?",
            "opposite": "Your list holds the shop chain and the temp agency, the two that need no FRIA. Which way "
                        "round does your condition go?",
            "private": "Your list holds the private deployers, and leaves out the town hall and the college. Which "
                       "kind should your condition leave out?",
            "everything": "Your list holds every deployer, the shop chain too. Which deployers does Article 27 name?",
            "empty": "Your list is empty: no deployer must do a FRIA. Does your condition ask for two things at once, "
                     "where one is enough?",
            "off": "Some cells differ from the course. Does your condition keep a deployer that is not private, or "
                   "whose use is in the list?",
            "elsewhere": "Right for these deployers, but not in every case of the check. What about a private "
                         "company that provides a public service, such as a bus company?",
            "heads": ["deployer", "kind", "use", "scoring", "yours"],
            "extra": "Not a deployer of C.DEPLOYERS: {names}",
            "count": "right for {n} of 6 deployers",
        },
        "yours": {"dpia": "your dpia", "to_discuss": "your to_discuss", "fria": "your fria"},
        "alt": {"dpia": "Your dpia for the plans of C.PROJECTS: {rows}.",
                "to_discuss": "Your to_discuss for the questions of C.IAMA: {rows}.",
                "fria": "Your fria for the deployers of C.DEPLOYERS: {rows}."},
    },
    "nl": {
        "dpia": {
            "title": "Jouw dpia, per plan",
            "intro": "Een rij voor elk plan van `C.PROJECTS`, met een vakje voor elk van de negen criteria waaraan het "
                     "voldoet, in de volgorde van `C.CRITERIA`, en het aantal; een gevulde cel voor elk plan in de "
                     "uitkomst van jouw `dpia(C.PROJECTS)`. Een gestreepte rand: wat de course geeft, waar het jouwe "
                     "verschilt.",
            "none": "Hier geeft je functie geen lijst met plannen. De afbeelding volgt zodra je functie er een geeft.",
            "right": "Goed: `parking cameras`, `benefit check` en `school transport` voldoen elk aan twee criteria. "
                     "`chatbot` en `staff rota` voldoen aan één criterium: volgens de vuistregel geen DPIA, al kan "
                     "één criterium genoeg zijn, en bij twijfel raadt de ICO een DPIA aan.",
            "one": "In jouw lijst staat elk plan met minstens één criterium, `chatbot` ook. Bij hoeveel criteria is "
                   "een DPIA meestal nodig?",
            "opposite": "In jouw lijst staan de plannen met minder dan twee criteria. Welke kant op werkt je "
                        "voorwaarde?",
            "everything": "In jouw lijst staat elk plan, ook `road sensors`, zonder een enkel criterium. Hoeveel "
                          "criteria heeft een plan nodig?",
            "empty": "Jouw lijst is leeg: geen enkel plan heeft een DPIA nodig. Zijn twee criteria niet genoeg?",
            "off": "Een paar cellen wijken af van de course. Houdt je voorwaarde een plan met twee of meer criteria?",
            "elsewhere": "Goed voor deze plannen, alleen niet in elk geval van de check. Heeft een plan met drie "
                         "criteria een DPIA nodig?",
            "heads": ["plan", "criteria", "aantal", "jouw"],
            "legend": "1 beoordelen of scoren, 2 automatisch besluit, 3 stelselmatig volgen, 4 gevoelige gegevens, "
                      "5 grote schaal, 6 koppelen, 7 kwetsbare mensen, 8 nieuwe technologie, 9 blokkeert een recht",
            "extra": "Geen plan van C.PROJECTS: {names}",
            "count": "goed voor {n} van de 6 plannen",
        },
        "to_discuss": {
            "title": "Jouw to_discuss, per vraag",
            "intro": "Een rij voor elke vraag van `C.IAMA`, per deel, met het antwoord tot nu toe: ja, nee, of open "
                     "bij een leeg antwoord; een gevulde cel voor elke vraag in de uitkomst van jouw "
                     "`to_discuss(C.IAMA)`. Een gestreepte rand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier geeft je functie geen lijst met vragen. De afbeelding volgt zodra je functie er een geeft.",
            "right": "Goed: twee antwoorden zijn nee, `data good` en `proportionate`, en twee staan open, `bias tested` en "
                     "`explainable`. Het team bespreekt deze vier voordat het een advies geeft.",
            "no": "In jouw lijst staan alleen de vragen met het antwoord nee. Hoe zit het met `bias tested` en "
                  "`explainable`, waar nog niemand een antwoord op gaf?",
            "open": "In jouw lijst staan alleen de open vragen. Hoe zit het met `data good` en `proportionate`, met "
                    "het antwoord nee?",
            "opposite": "In jouw lijst staan de vragen met het antwoord ja. Welke kant op werkt je voorwaarde?",
            "everything": "In jouw lijst staat elke vraag, ook de vier met het antwoord ja. Bij welk antwoord kan een "
                          "plan verder?",
            "empty": "Jouw lijst is leeg: niets te bespreken. Is elk antwoord ja?",
            "off": "Een paar cellen wijken af van de course. Houdt je voorwaarde elke vraag waarop het antwoord geen "
                   "ja is?",
            "elsewhere": "Goed voor deze vragen, alleen niet in elk geval van de check. Hoe zit het met een antwoord "
                         "als \"partly\", ten dele?",
            "heads": ["deel", "vraag", "antwoord", "jouw"],
            "parts": {"why": "waarom", "what": "wat", "how": "hoe", "rights": "rechten"},
            "answers": {"yes": "ja", "no": "nee", "": "open"},
            "extra": "Geen vraag van C.IAMA: {names}",
            "count": "goed voor {n} van de 8 vragen",
        },
        "fria": {
            "title": "Jouw fria, per gebruiksverantwoordelijke",
            "intro": "Een rij voor elke gebruiksverantwoordelijke van `C.DEPLOYERS`, met de soort en het gebruik, en "
                     "een vakje als het gebruik in `C.SCORING` staat; een gevulde cel voor elke "
                     "gebruiksverantwoordelijke in de uitkomst van jouw `fria(C.DEPLOYERS, C.SCORING)`. Een gestreepte "
                     "rand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier geeft je functie geen lijst met gebruiksverantwoordelijken. De afbeelding volgt zodra je "
                    "functie er een geeft.",
            "right": "Goed: `town hall` en `college` zijn publiekrechtelijke organisaties, en `bank` en `insurer` "
                     "geven mensen een score voor krediet en verzekering. `shop chain` en `temp agency` gebruiken een "
                     "systeem met een hoog risico bij werving, zonder FRIA; artikel 26 geeft deze twee als "
                     "gebruiksverantwoordelijke wel plichten.",
            "kind": "In jouw lijst staan alleen de publiekrechtelijke organisaties. Hoe zit het met `bank` en "
                    "`insurer`, met een score voor mensen?",
            "use": "In jouw lijst staan alleen `bank` en `insurer`. Hoe zit het met `town hall` en `college`, twee "
                   "publiekrechtelijke organisaties?",
            "opposite": "In jouw lijst staan `shop chain` en `temp agency`, de twee zonder FRIA. Welke kant op werkt "
                        "je voorwaarde?",
            "private": "In jouw lijst staan de private gebruiksverantwoordelijken, zonder `town hall` en `college`. "
                       "Welke soort moet je voorwaarde weglaten?",
            "everything": "In jouw lijst staat elke gebruiksverantwoordelijke, `shop chain` ook. Welke "
                          "gebruiksverantwoordelijken noemt artikel 27?",
            "empty": "Jouw lijst is leeg: geen gebruiksverantwoordelijke hoeft een FRIA te doen. Vraagt je voorwaarde "
                     "om twee dingen tegelijk, terwijl één van de twee genoeg is?",
            "off": "Een paar cellen wijken af van de course. Houdt je voorwaarde elke gebruiksverantwoordelijke over "
                   "met een andere soort dan `private`, of met een gebruik uit de lijst?",
            "elsewhere": "Goed voor deze gebruiksverantwoordelijken, alleen niet in elk geval van de check. Hoe zit "
                         "het met een privaat bedrijf met een openbare dienst, zoals een busbedrijf?",
            "heads": ["naam", "soort", "gebruik", "score", "jouw"],
            "extra": "Geen gebruiksverantwoordelijke van C.DEPLOYERS: {names}",
            "count": "goed voor {n} van de 6 gebruiksverantwoordelijken",
        },
        "yours": {"dpia": "jouw dpia", "to_discuss": "jouw to_discuss", "fria": "jouw fria"},
        "alt": {"dpia": "Jouw dpia voor de plannen van C.PROJECTS: {rows}.",
                "to_discuss": "Jouw to_discuss voor de vragen van C.IAMA: {rows}.",
                "fria": "Jouw fria voor de gebruiksverantwoordelijken van C.DEPLOYERS: {rows}."},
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


_CX = 290.0   # the column of the learner's cells
_DX, _DS = 98.0, 17.0   # dpia: the left edge of the first criterion and the step between two criteria
_DN = 270.0   # dpia: the middle of the column with the count


def dpia_picture(seen) -> str:
    """A row for each plan, with a box for each criterion it meets, the count, and a cell for each plan the learner's
    dpia gives; under the rows, the nine criteria by number."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["dpia"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(PROJECTS)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(dpia(PROJECTS))
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_DX, 40, heads[1], 8, 700, ink2),
             _t(_DN, 40, heads[2], 8, 700, ink2, "middle"), _t(_CX + 13, 40, heads[3], 8, 700, ink2, "middle")]
    for k in range(len(CRITERIA)):
        parts.append(_t(_DX + k * _DS + 5.5, 52, str(k + 1), 8, 500, ink3, "middle"))
    y0, row = 58.0, 16.0
    right_ = 0
    for r, (name, criteria) in enumerate(PROJECTS.items()):
        y = y0 + r * row
        good = (name in mine) == (name in want)
        right_ += good
        parts.append(_t(8, y + 8.5, name, 8.5, 500, ink2))
        for k, criterion in enumerate(CRITERIA):
            x = _DX + k * _DS
            if criterion in criteria:
                parts.append(_rect(x, y, 11, 10, "var(--ea-inset)", ink2, rx=2))
            else:
                parts.append(f'<circle cx="{x + 5.5:.1f}" cy="{y + 5:.1f}" r="1.1" style="fill:{ink3}"/>')
        parts.append(_t(_DN, y + 8.5, str(len(criteria)), 8.5, 700, ink, "middle"))
        parts += _cell(_CX, y, name in mine, good)
    y = y0 + len(PROJECTS) * row + 6
    lines = [""]   # the legend in lines of whole criteria, so that no criterion is cut in two
    for item in w["legend"].split(", "):
        if lines[-1] and len(lines[-1]) + 2 + len(item) > 66:
            lines.append(item)
        else:
            lines[-1] = f"{lines[-1]}, {item}" if lines[-1] else item
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 8 + 10 * j, line, 8, 500, ink2))
    height = _foot(w, parts, y + 10 * len(lines) + 6, right_, off, sorted(mine - set(PROJECTS)))
    if off:
        def where(test):
            return {n for n, c in PROJECTS.items() if test(len(c))}
        if mine == where(lambda n: n >= 1):
            key = "one"
        elif mine == where(lambda n: n < 2):
            key = "opposite"
        elif mine >= set(PROJECTS):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, dpia):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("dpia", lang, parts, height, off, [n for n in PROJECTS if n in mine], note)


_QX, _AX = 62.0, 176.0   # to_discuss: the column of the questions and the left edge of the answers


def _answer(x: float, y: float, answer: str, label: str) -> list:
    """An answer of the small IAMA in ink: a plain box for yes, a dark outline for no, a dashed outline for open."""
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    if answer == "yes":
        box = _rect(x, y, 36, 11, "var(--ea-inset)", ink3, rx=2)
    elif answer == "no":
        box = _rect(x, y, 36, 11, "var(--ea-inset)", ink, rx=2)
    else:
        box = _rect(x, y, 36, 11, "none", ink2, "3 2", rx=2)
    return [box, _t(x + 18, y + 8.5, label, 8, 700 if answer == "no" else 500, ink if answer == "no" else ink2,
                    "middle")]


def to_discuss_picture(seen) -> str:
    """A row for each question of the small IAMA, by part, with the answer so far, and a cell for each question the
    learner's to_discuss gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["to_discuss"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(IAMA)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(to_discuss(IAMA))
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_QX, 40, heads[1], 8, 700, ink2),
             _t(_AX + 18, 40, heads[2], 8, 700, ink2, "middle"), _t(_CX + 13, 40, heads[3], 8, 700, ink2, "middle")]
    y, row = 48.0, 16.0
    right_ = 0
    for part, questions in PARTS:
        parts.append(_t(8, y + 8.5, w["parts"][part], 8.5, 700, ink2))
        for question in questions:
            answer = IAMA[question]
            good = (question in mine) == (question in want)
            right_ += good
            parts.append(_t(_QX, y + 8.5, question, 8.5, 500, ink2))
            parts += _answer(_AX, y - 0.5, answer, w["answers"][answer])
            parts += _cell(_CX, y, question in mine, good)
            y += row
        y += 5
    height = _foot(w, parts, y + 2, right_, off, sorted(mine - set(IAMA)))
    if off:
        def where(test):
            return {q for q, a in IAMA.items() if test(a)}
        if mine == where(lambda a: a == "no"):
            key = "no"
        elif mine == where(lambda a: a == ""):
            key = "open"
        elif mine == where(lambda a: a == "yes"):
            key = "opposite"
        elif mine >= set(IAMA):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, to_discuss):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("to_discuss", lang, parts, height, off, [q for q in IAMA if q in mine], note)


_FCOLS = (8.0, 72.0, 136.0, 246.0)   # fria: the columns of the name, the kind, the use and the box for scoring


def fria_picture(seen) -> str:
    """A row for each deployer, with its kind, its use and a box when the use is in C.SCORING, and a cell for each
    deployer the learner's fria gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["fria"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(DEPLOYERS), copy.deepcopy(SCORING)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(fria(DEPLOYERS, SCORING))
    names = [d["name"] for d in DEPLOYERS]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    heads = w["heads"]
    parts = [_t(_FCOLS[0], 40, heads[0], 8, 700, ink2), _t(_FCOLS[1], 40, heads[1], 8, 700, ink2),
             _t(_FCOLS[2], 40, heads[2], 8, 700, ink2), _t(_FCOLS[3] + 13, 40, heads[3], 8, 700, ink2, "middle"),
             _t(_CX + 13, 40, heads[4], 8, 700, ink2, "middle")]
    y0, row = 48.0, 17.0
    right_ = 0
    for r, deployer in enumerate(DEPLOYERS):
        y = y0 + r * row
        name = deployer["name"]
        good = (name in mine) == (name in want)
        right_ += good
        parts += [_t(_FCOLS[0], y + 8.5, name, 8.5, 500, ink2), _t(_FCOLS[1], y + 8.5, deployer["kind"], 8.5, 500, ink2),
                  _t(_FCOLS[2], y + 8.5, deployer["use"], 8.5, 500, ink2)]
        parts += _mark(_FCOLS[3], y, deployer["use"] in SCORING)
        parts += _cell(_CX, y, name in mine, good)
    height = _foot(w, parts, y0 + len(DEPLOYERS) * row + 6, right_, off, sorted(mine - set(names)))
    if off:
        def where(test):
            return {d["name"] for d in DEPLOYERS if test(d["kind"] != "private", d["use"] in SCORING)}
        if mine == where(lambda public, scoring: public):
            key = "kind"
        elif mine == where(lambda public, scoring: scoring):
            key = "use"
        elif mine == where(lambda public, scoring: not public and not scoring):
            key = "opposite"
        elif mine == where(lambda public, scoring: not public or scoring):
            key = "private"
        elif mine >= set(names):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, fria):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("fria", lang, parts, height, off, [n for n in names if n in mine], note)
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


_PROJECTS = Named(PROJECTS, "C.PROJECTS")
_IAMA = Named(IAMA, "C.IAMA")
_DEPLOYERS = Named(DEPLOYERS, "C.DEPLOYERS")
_SCORING = Named(SCORING, "C.SCORING")


# exercise 1: dpia, the plans that meet two or more of the nine criteria
def _dp(fill: str) -> str:
    return ("def dpia(projects):\n    found = []\n    for name, criteria in projects.items():\n"
            f"        if {fill}:\n            found.append(name)\n    return found\n")


_DP_START = _dp("...")
_DP = _dp("len(criteria) >= 2")
_DP_TWO = _dp("len(criteria) == 2")
_DP_MORE = _dp("len(criteria) > 2")
_DP_ONE = _dp("len(criteria) >= 1")
_DP_OPPOSITE = _dp("len(criteria) < 2")
_DP_ALL = _dp("len(projects) >= 2")
_DP_TEXT = _dp('"len(criteria) >= 2"')
_DP_LIST = _dp("criteria >= 2")
_DP_WORD = _dp('len(criteria) >= "2"')


# exercise 2: to_discuss, the questions of the small IAMA whose answer is not yes
def _td(fill: str) -> str:
    return ("def to_discuss(iama):\n    found = []\n    for question, answer in iama.items():\n"
            f"        if {fill}:\n            found.append(question)\n    return found\n")


_TD_START = _td("...")
_TD = _td('answer != "yes"')
_TD_BOTH = _td('answer == "no" or answer == ""')
_TD_NO = _td('answer == "no"')
_TD_OPEN = _td('answer == ""')
_TD_YES = _td('answer == "yes"')
_TD_TEXT = _td("'answer != \"yes\"'")
_TD_BARE = _td("answer != yes")


# exercise 3: fria, the deployers that must assess the impact on fundamental rights
def _fr(fill: str) -> str:
    return ("def fria(deployers, scoring):\n    found = []\n    for deployer in deployers:\n"
            f"        if {fill}:\n            found.append(deployer[\"name\"])\n    return found\n")


_FR_START = _fr("...")
_FR = _fr('deployer["kind"] != "private" or deployer["use"] in scoring')
_FR_BODY = _fr('deployer["kind"] == "public body" or deployer["use"] in scoring')
_FR_BOTH = _fr('deployer["kind"] != "private" and deployer["use"] in scoring')
_FR_KIND = _fr('deployer["kind"] != "private"')
_FR_USE = _fr('deployer["use"] in scoring')
_FR_OPPOSITE = _fr('deployer["kind"] == "private" and deployer["use"] not in scoring')
_FR_PRIVATE = _fr('deployer["kind"] == "private" or deployer["use"] in scoring')
_FR_TEXT = _fr("'deployer[\"kind\"] != \"private\" or deployer[\"use\"] in scoring'")
_FR_LIST = _fr('deployers["kind"] != "private" or deployers["use"] in scoring')
_FR_PUBLIC = _fr('deployer["public"] or deployer["use"] in scoring')

# The visible cases of dpia have no plan with more than two criteria, so that a function with == 2 gives the same; a
# hidden case holds a fraud score with three. The visible cases of to_discuss have only the answers yes, no and "", so
# that a function that keeps "no" and "" gives the same; a hidden case holds the answer "partly". The visible cases of
# fria have no private company that provides a public service, so that a function that keeps only public bodies gives
# the same; a hidden case holds a bus company.


def _name_error(name: str):
    """A test on a NameError for name, such as a word written without its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and f"'{name}'" in str(e)
    return test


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
    "dpia": FunctionBox(
        name="dpia",
        function="dpia",
        start=_DP_START,
        solution=_DP,
        visible=[(_PROJECTS,),
                 (_named({"library app": ["new technology", "large scale"], "waste route": []}),)],
        hidden=[(_named({"fraud score": ["scoring", "automated decision", "matching"],
                         "bin sensors": ["new technology"]}),),
                (_named({}),),
                (_named({"camera wall": ["monitoring", "large scale", "sensitive data", "new technology"]}),),
                (_named({"tablet": ["vulnerable people"], "survey": ["sensitive data"]}),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=dpia_picture,
        mistakes=[
            Mistake("more", wrong=_DP_MORE,
                    en="`{call}` gives {got}, and it should give {want}: with `> 2`, a plan needs three criteria or "
                       "more. In most cases, how many criteria point to a DPIA?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `> 2` heeft een plan drie of meer criteria "
                       "nodig. Bij hoeveel criteria is een DPIA meestal nodig?"),
            Mistake("one", wrong=_DP_ONE,
                    en="`{call}` gives {got}, and it should give {want}: with `>= 1`, one criterion is enough for "
                       "your list. How many does the rule of thumb ask for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>= 1` is één criterium genoeg voor je "
                       "lijst. Hoeveel vraagt de vuistregel?"),
            Mistake("opposite", wrong=_DP_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the plans with fewer than two "
                       "criteria. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de plannen met minder dan twee "
                       "criteria. Welke kant op gaat de vergelijking?"),
            Mistake("projects", wrong=_DP_ALL,
                    en="`{call}` gives {got}, and it should give {want}: `len(projects)` counts the plans, not the "
                       "criteria of one plan. Which name in the `for` holds the criteria of this plan?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(projects)` telt de plannen, niet de "
                       "criteria van één plan. Welke naam in de `for` bevat de criteria van dit plan?"),
            Mistake("text", wrong=_DP_TEXT, **_TEXT_MISTAKE),
            Mistake("list", error=_type_error("'>='", "'list'", "'int'"),
                    en="With `{call}`, your function stops with a `TypeError`: `criteria` is a list, and `>=` cannot "
                       "compare a list with a number. What gives the number of items in a list?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `criteria` is een lijst, en `>=` kan een "
                       "lijst niet met een getal vergelijken. Wat geeft het aantal items in een lijst?"),
            Mistake("word", error=_type_error("'>='", "'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: with quotes, `\"2\"` is a piece of "
                       "text, and `>=` cannot compare a number with text. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: met aanhalingstekens is `\"2\"` een stuk "
                       "tekst, en `>=` kan een getal niet met tekst vergelijken. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `len(criteria)` is 2 or more.",
                      "nl": "Vervang de `...` door een voorwaarde: `len(criteria)` is 2 of meer."},
            "arguments": _args_text("projects",
                                    {"en": "a dict of plans, each with a list of the criteria it meets",
                                     "nl": "een dict met plannen, elk met een lijst van de criteria waaraan het "
                                           "voldoet"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each plan "
                            "with two or more criteria, and for no other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elk plan met twee "
                            "of meer criteria, en voor geen enkel ander?"},
            "almost": {"en": "Right for the cases the check shows first, in which no plan meets more than two "
                             "criteria. But `{call}` gives {got}, and it should give {want}. Does a plan with three "
                             "criteria need a DPIA?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder plan met meer dan twee "
                             "criteria. Maar `{call}` geeft {got}, en het moet {want} zijn. Heeft een plan met drie "
                             "criteria een DPIA nodig?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two plans would join the list if one "
                              "criterion were enough?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee plannen komen er bij als één "
                              "criterium genoeg is?"},
        },
    ),
    "to_discuss": FunctionBox(
        name="to_discuss",
        function="to_discuss",
        start=_TD_START,
        solution=_TD,
        visible=[(_IAMA,), (_named({"goal clear": "yes", "legal basis": ""}),)],
        hidden=[(_named({"goal clear": "partly", "necessary": "yes"}),), (_named({}),),
                (_named({"data good": "no", "proportionate": "no"}),),
                (_named({"goal clear": "yes", "human decides": "yes"}),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=to_discuss_picture,
        mistakes=[
            Mistake("no", wrong=_TD_NO,
                    en="`{call}` gives {got}, and it should give {want}: your list holds only the questions answered "
                       "no. What about a question with an empty answer, which nobody has answered yet?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat alleen de vragen met het "
                       "antwoord nee. Hoe zit het met een vraag met een leeg antwoord, waar nog niemand een antwoord "
                       "op gaf?"),
            Mistake("open", wrong=_TD_OPEN,
                    en="`{call}` gives {got}, and it should give {want}: your list holds only the questions with an "
                       "empty answer. What about a question answered no?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat alleen de vragen met een leeg "
                       "antwoord. Hoe zit het met een vraag met het antwoord nee?"),
            Mistake("opposite", wrong=_TD_YES,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the questions answered yes, "
                       "the ones that need no more talk. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de vragen met het antwoord ja, "
                       "waar niets meer over te bespreken valt. Welke kant op gaat de vergelijking?"),
            Mistake("text", wrong=_TD_TEXT, **_TEXT_MISTAKE),
            Mistake("bare", error=_name_error("yes"),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads `yes` as "
                       "a name, and no name `yes` exists. How do you write the text `yes`?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python `yes` "
                       "als een naam, en een naam `yes` bestaat niet. Hoe schrijf je de tekst `yes`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `answer` is not `\"yes\"`.",
                      "nl": "Vervang de `...` door een voorwaarde: `answer` is niet `\"yes\"`."},
            "arguments": _args_text("iama",
                                    {"en": "a dict of questions, each with its answer so far",
                                     "nl": "een dict met vragen, elk met het antwoord tot nu toe"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "question whose answer is not `\"yes\"`, and for no other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke vraag met een "
                            "ander antwoord dan `\"yes\"`, en voor geen enkele andere?"},
            "almost": {"en": "Right for the cases the check shows first, in which every answer is `\"yes\"`, `\"no\"` "
                             "or empty. But `{call}` gives {got}, and it should give {want}. Does an answer such as "
                             "`\"partly\"` let a plan go on?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk antwoord `\"yes\"`, "
                             "`\"no\"` of leeg is. Maar `{call}` geeft {got}, en het moet {want} zijn. Kan een plan "
                             "verder met een antwoord als `\"partly\"`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which part of the small IAMA has nothing left "
                              "to discuss?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk deel van het kleine IAMA heeft niets "
                              "meer te bespreken?"},
        },
    ),
    "fria": FunctionBox(
        name="fria",
        function="fria",
        start=_FR_START,
        solution=_FR,
        visible=[(_DEPLOYERS, _SCORING),
                 (_named([{"name": "museum", "kind": "public body", "use": "hiring"},
                          {"name": "gym", "kind": "private", "use": "hiring"}]), _SCORING)],
        hidden=[(_named([{"name": "bus company", "kind": "public service", "use": "hiring"},
                         {"name": "lender", "kind": "private", "use": "credit score"}]), _SCORING),
                (_named([]), _SCORING),
                (_named([{"name": "life insurer", "kind": "private", "use": "life insurance price"},
                         {"name": "call center", "kind": "private", "use": "hiring"}]), _SCORING),
                (_named([{"name": "lender", "kind": "private", "use": "credit score"},
                         {"name": "insurer", "kind": "private", "use": "health insurance price"}]),
                 _named(["credit score"]))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=fria_picture,
        mistakes=[
            Mistake("both", wrong=_FR_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: with `and`, a deployer must be public and "
                       "score people at the same time. Is one of the two not enough?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `and` moet een gebruiksverantwoordelijke "
                       "publiek zijn en tegelijk mensen een score geven. Is een van de twee niet genoeg?"),
            Mistake("kind", wrong=_FR_KIND,
                    en="`{call}` gives {got}, and it should give {want}: your condition only looks at the kind, so a "
                       "private bank that scores credit drops out. What about `deployer[\"use\"]`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde kijkt alleen naar de soort, en "
                       "zo valt een private bank met kredietscores af. Hoe zit het met `deployer[\"use\"]`?"),
            Mistake("use", wrong=_FR_USE,
                    en="`{call}` gives {got}, and it should give {want}: your condition only looks at the use, so a "
                       "public body drops out. What about `deployer[\"kind\"]`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde kijkt alleen naar het gebruik, "
                       "en zo valt een overheid af. Hoe zit het met `deployer[\"kind\"]`?"),
            Mistake("opposite", wrong=_FR_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the deployers that need no "
                       "FRIA. Which way round do the comparisons go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de gebruiksverantwoordelijken "
                       "zonder FRIA. Welke kant op gaan de vergelijkingen?"),
            Mistake("private", wrong=_FR_PRIVATE,
                    en="`{call}` gives {got}, and it should give {want}: with `== \"private\"`, your list keeps the "
                       "private deployers and leaves out the public bodies. Which kind should drop out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `== \"private\"` houdt je lijst de private "
                       "gebruiksverantwoordelijken, zonder de overheden. Welke soort hoort af te vallen?"),
            Mistake("text", wrong=_FR_TEXT, **_TEXT_MISTAKE),
            Mistake("list", error=_type_error("list indices"),
                    en="With `{call}`, your function stops with a `TypeError`: `deployers` is the list of all "
                       "deployers, and a list takes a number in square brackets, not a key. Which name in the `for` "
                       "holds one deployer?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `deployers` is de lijst met alle "
                       "gebruiksverantwoordelijken, en een lijst neemt een getal tussen vierkante haken, geen key. "
                       "Welke naam in de `for` bevat één gebruiksverantwoordelijke?"),
            Mistake("public", error=_key_error(("public",)),
                    en="With `{call}`, your function stops with a `KeyError`: a deployer has the keys `\"name\"`, "
                       "`\"kind\"` and `\"use\"`, and no key `\"public\"`. Which key says whether it is private?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: een gebruiksverantwoordelijke heeft de keys "
                       "`\"name\"`, `\"kind\"` en `\"use\"`, en geen key `\"public\"`. Welke key zegt of het om een "
                       "privaat bedrijf gaat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `deployer[\"kind\"]` is not `\"private\"`, or "
                            "`deployer[\"use\"]` is in `scoring`.",
                      "nl": "Vervang de `...` door een voorwaarde: `deployer[\"kind\"]` is niet `\"private\"`, of "
                            "`deployer[\"use\"]` staat in `scoring`."},
            "arguments": _args_text("deployers, scoring",
                                    {"en": "a list of deployers, each a dict with the name, the kind and the use, and "
                                           "a list of uses for credit and insurance",
                                     "nl": "een lijst met gebruiksverantwoordelijken, elk een dict met de naam, de "
                                           "soort en het gebruik, en een lijst met gebruik voor krediet en "
                                           "verzekering"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "deployer that is not private, or whose use is in `scoring`, and for no other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke "
                            "gebruiksverantwoordelijke met een andere soort dan `\"private\"`, of met een gebruik uit "
                            "`scoring`, en voor geen enkele andere?"},
            "almost": {"en": "Right for the cases the check shows first, in which every deployer that is not private "
                             "is a public body. But `{call}` gives {got}, and it should give {want}. What about a "
                             "private company that provides a public service?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke niet-private "
                             "gebruiksverantwoordelijke een publiekrechtelijke organisatie is. Alleen geeft `{call}` "
                             "{got}, en het moet {want} zijn. Hoe zit het met een privaat bedrijf met een openbare "
                             "dienst?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: what would change if the bank used its system "
                              "only for hiring?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wat verandert er als de bank het systeem "
                              "alleen voor werving gebruikt?"},
        },
    ),
}

REQUIRED = ["dpia", "to_discuss", "fria", "update"]

CASES = [
    ("dpia", _DP_START, "empty", None),
    ("dpia", "", "empty", None),
    ("dpia", _DP, "correct", None),
    ("dpia", _dp("len(criteria) > 1"), "correct", None),
    ("dpia", _dp("2 <= len(criteria)"), "correct", None),
    ("dpia", _dp("not len(criteria) < 2"), "correct", None),
    ("dpia", _dp("len(set(criteria)) >= 2"), "correct", None),
    ("dpia", _DP_TWO, "almost", None),
    ("dpia", _DP_MORE, "wrong", "more"),
    ("dpia", _DP_ONE, "wrong", "one"),
    ("dpia", _DP_OPPOSITE, "wrong", "opposite"),
    ("dpia", _DP_ALL, "wrong", "projects"),
    ("dpia", _DP_TEXT, "wrong", "text"),
    ("dpia", _dp('name != "chatbot"'), "wrong", None),
    ("dpia", _DP_LIST, "error", "list"),
    ("dpia", _DP_WORD, "error", "word"),
    ("dpia", _dp("len(criteria) >= 2)"), "error", None),
    ("dpia", _dp("len(criterion) >= 2"), "error", None),
    ("dpia", _DP.replace("def dpia(projects):", "def dpia():"), "error", "arguments"),
    ("dpia", _DP.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("dpia", _DP.replace("return ", "answer = "), "wrong", "no-return"),
    ("dpia", _DP.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("dpia", _DP + "    more = ...\n", "wrong", "dots-left"),
    ("dpia", "x = 1\n", "wrong", "no-function"),
    ("to_discuss", _TD_START, "empty", None),
    ("to_discuss", "", "empty", None),
    ("to_discuss", _TD, "correct", None),
    ("to_discuss", _td('not answer == "yes"'), "correct", None),
    ("to_discuss", _td('answer not in ["yes"]'), "correct", None),
    ("to_discuss", _td('"yes" != answer'), "correct", None),
    ("to_discuss", _TD_BOTH, "almost", None),
    ("to_discuss", _TD_NO, "wrong", "no"),
    ("to_discuss", _TD_OPEN, "wrong", "open"),
    ("to_discuss", _TD_YES, "wrong", "opposite"),
    ("to_discuss", _TD_TEXT, "wrong", "text"),
    ("to_discuss", _td('question != "goal clear"'), "wrong", None),
    ("to_discuss", _TD_BARE, "error", "bare"),
    ("to_discuss", _td('answer != "yes")'), "error", None),
    ("to_discuss", _td('answers != "yes"'), "error", None),
    ("to_discuss", _TD.replace("def to_discuss(iama):", "def to_discuss():"), "error", "arguments"),
    ("to_discuss", _TD.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("to_discuss", _TD.replace("return ", "answer = "), "wrong", "no-return"),
    ("to_discuss", _TD.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("to_discuss", _TD + "    more = ...\n", "wrong", "dots-left"),
    ("to_discuss", "x = 1\n", "wrong", "no-function"),
    ("fria", _FR_START, "empty", None),
    ("fria", "", "empty", None),
    ("fria", _FR, "correct", None),
    ("fria", _fr('deployer["use"] in scoring or deployer["kind"] != "private"'), "correct", None),
    ("fria", _fr('not (deployer["kind"] == "private" and deployer["use"] not in scoring)'), "correct", None),
    ("fria", _fr('deployer["kind"] in ["public body", "public service"] or deployer["use"] in scoring'), "correct",
     None),
    ("fria", _FR_BODY, "almost", None),
    ("fria", _FR_BOTH, "wrong", "both"),
    ("fria", _FR_KIND, "wrong", "kind"),
    ("fria", _FR_USE, "wrong", "use"),
    ("fria", _FR_OPPOSITE, "wrong", "opposite"),
    ("fria", _FR_PRIVATE, "wrong", "private"),
    ("fria", _FR_TEXT, "wrong", "text"),
    ("fria", _fr('deployer["name"] != "shop chain"'), "wrong", None),
    ("fria", _FR_LIST, "error", "list"),
    ("fria", _FR_PUBLIC, "error", "public"),
    ("fria", _fr('deployer["kind"] != "private" or deployer["use"] in scoring)'), "error", None),
    ("fria", _fr('deployer["kind"] != "private" or deployer["use"] in scorings'), "error", None),
    ("fria", _FR.replace("def fria(deployers, scoring):", "def fria(deployers):"), "error", "arguments"),
    ("fria", _FR.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("fria", _FR.replace("return ", "answer = "), "wrong", "no-return"),
    ("fria", _FR.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("fria", _FR + "    more = ...\n", "wrong", "dots-left"),
    ("fria", "x = 1\n", "wrong", "no-function"),
]
