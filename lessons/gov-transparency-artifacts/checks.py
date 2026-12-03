# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-transparency-artifacts: score gives the points of a developer in one domain of a small
transparency index; due gives for each general-purpose AI model the day by which its summary of training content must
be public under the AI Act; missing gives the fields of an entry in a public register that are missing or empty.

Sources, read on 3 December 2026.
- European Commission, Template for General-Purpose AI model providers to summarise their training content, last
  updated 26 March 2026,
  https://digital-strategy.ec.europa.eu/en/faqs/template-general-purpose-ai-model-providers-summarise-their-training-content:
  the template is "consisting of three main sections:" general information, a list of data sources, and relevant data
  processing aspects; the sources are "publicly available datasets, private datasets, data scraped from online
  sources, user data and synthetic data."; for scraped data, "a list the top 10% of all domains that have been scraped
  from the internet (for SMEs top 5% or 1000, whichever is lower)." (the page names no measure for the ranking); "the
  Template requires different levels of detail depending on the data source to protect providers' trade secrets.";
  "The obligation to publish the summary becomes applicable as of 2 August 2025."; for models placed on the market
  before that date, the summaries are due "no later than 2 August 2027."; "The Summary must be made publicly available
  no later than when a model is placed on the Union market."; "The Summary should be updated at six-month intervals,
  or sooner if the new data used for further training" requires a materially significant update; "Failure to provide
  this summary can lead to enforcement actions by the AI Office as of 2 August 2026."; fines "up to 3% of the
  provider's annual total worldwide turnover in the preceding financial year, or 15 000 000 Euros, whichever is
  higher."; the summary is meant to "assist parties with legitimate interests, such as copyright holders, in
  exercising their rights under Union law."
- WilmerHale, European Commission Releases Mandatory Template for Public Disclosure of AI Training Data, 13 August
  2025,
  https://www.wilmerhale.com/en/insights/blogs/wilmerhale-privacy-and-cybersecurity-law/european-commission-releases-mandatory-template-for-public-disclosure-of-ai-training-data:
  "On July 24, 2025, the European Commission's AI Office published its template for the public summary of training
  content".
- Stanford HAI, Introducing the Foundation Model Transparency Index, 18 October 2023,
  https://hai.stanford.edu/news/introducing-foundation-model-transparency-index: the researchers "have now released the
  scores for 10 companies." on "100 different indicators of transparency."; about a third upstream (training data,
  labor, compute), a third the model (capabilities, trustworthiness, risks, mitigations), a third downstream
  (distribution, usage policies, user data protection, model behavior); "Meta achieved the highest score – an
  unimpressive 54 out of 100."; "the lowest score bottoms out at 12."; Rishi Bommasani: "If you don’t have
  transparency, regulators can’t even pose the right questions, let alone take action in these areas."; the index
  "intentionally does not focus on rating corporate responsibility."
- Stanford HAI, Transparency in AI is on the Decline, 9 December 2025,
  https://hai.stanford.edu/news/transparency-in-ai-is-on-the-decline: "our team of researchers from Stanford,
  Berkeley, Princeton and MIT published the 2025 Foundation Model Transparency Index"; "The 2025 FMTI scored 13
  companies"; "On a
  100-point scale, companies scored just 40 points on average."; "IBM scored the highest score in the Index's history
  at 95/100."; "xAI and Midjourney's scores of 14/100 are among the lowest in the Index's history."; "scores have
  fallen from an average of 58/100 in 2024 to 40/100 in 2025."; "Meta's score dropped from 60 to 31 and Mistral's
  score from 55 to 18."; "10 companies disclose none of the key information related to environmental impact".
  Alexander Wan, Kevin Klyman, Sayash Kapoor and others (Rishi Bommasani last), The 2025 Foundation Model
  Transparency Index, arXiv:2512.10169, 11 December 2025,
  https://arxiv.org/abs/2512.10169: 34 upstream, 30 model and 36 downstream indicators; in 2023 "the average score was
  37/100"; "Companies are most opaque about their training data and training compute".
- AI Act, Article 71, https://artificialintelligenceact.eu/article/71/: "The Commission shall, in collaboration with
  the Member States, set up and maintain an EU database" for the high-risk AI systems of Annex III; providers enter
  their data, and so does a deployer that "is, or who acts on behalf of, a public authority, agency or body"; the
  information "shall be accessible and publicly available in a user-friendly manner.", apart from the section of
  Article 49(4).
- BZK, Handreiking Algoritmeregister (May 2025), section 1: in December 2022, State Secretary Van Huffelen launched the
  first version of the Dutch Algorithm Register, in which every government organization can publish its algorithms;
  section 4.1: no field is mandatory yet (see the lesson law-algorithm-register).
- Margaret Mitchell and others (2019), Model Cards for Model Reporting, FAT* 2019; Timnit Gebru and others (2021),
  Datasheets for Datasets, Communications of the ACM 64(12); OpenAI (2023), GPT-4 System Card.

The index, its twelve indicators, the labs, the models and the register of the town are made up by the course; the
indicators follow the three domains of the Foundation Model Transparency Index. Not legal advice. The pictures show
the learner's values with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-transparency-artifacts"
LANGS = ("en", "nl")
# A small transparency index, made up by the course after the three domains of the Foundation Model Transparency Index:
# twelve indicators, four for each domain. A developer earns a point for each indicator it discloses.
DOMAINS = ["upstream", "model", "downstream"]
INDEX = {
    "data sources": "upstream",
    "data labor": "upstream",
    "compute": "upstream",
    "energy": "upstream",
    "capabilities": "model",
    "risks": "model",
    "evaluations": "model",
    "access": "model",
    "usage policy": "downstream",
    "user data": "downstream",
    "usage numbers": "downstream",
    "feedback": "downstream",
}

# Four made-up labs and the indicators each one discloses.
REPORTS = {
    "Lab A": ["data sources", "data labor", "compute", "capabilities", "risks", "evaluations", "access", "usage policy",
              "user data", "usage numbers", "feedback"],
    "Lab B": ["capabilities", "risks", "evaluations", "access", "usage policy", "user data"],
    "Lab C": ["access", "capabilities", "usage policy"],
    "Lab D": ["compute", "capabilities", "risks", "evaluations", "access", "usage policy", "user data", "feedback"],
}

# Six made-up general-purpose AI models and the day each was placed on the EU market, written year-month-day. The
# summary of training content is due no later than the day a model is placed on the market; for a model placed on the
# market before 2 August 2025, no later than 2 August 2027.
MODELS = {
    "alpha": "2023-11-20",
    "beta": "2025-06-30",
    "gamma": "2025-09-15",
    "delta": "2024-04-02",
    "epsilon": "2026-02-01",
    "zeta": "2026-10-05",
}

# The fields of an entry in the public register of a made-up town, and five entries. A field can be missing, or there
# with an empty text.
FIELDS = ["purpose", "data", "human oversight", "risks", "contact"]
REGISTER = {
    "parking scan": {"purpose": "check parking permits", "data": "license plates",
                     "human oversight": "an officer checks each fine", "contact": "parking desk"},
    "benefit check": {"purpose": "pick applications for a second look", "data": "application forms",
                      "human oversight": "", "risks": "", "contact": "benefits team"},
    "waste route": {"purpose": "plan the routes of the garbage trucks", "contact": "waste service"},
    "chatbot": {"purpose": "answer questions about permits", "data": "questions typed by residents",
                "human oversight": "staff read a sample each week", "risks": "wrong answers about rules",
                "contact": "service desk"},
    "school places": {"purpose": "spread pupils over schools", "data": "", "risks": "families far from a school",
                      "contact": ""},
}


def score(index, disclosed, domain):
    points = 0
    for indicator, its_domain in index.items():
        if its_domain == domain and indicator in disclosed:
            points = points + 1
    return points


def due(models):
    dates = {}
    for name, placed in models.items():
        if placed < "2025-08-02":
            dates[name] = "2027-08-02"
        else:
            dates[name] = placed
    return dates


def missing(entry, fields):
    gaps = []
    for field in fields:
        if field not in entry or entry[field] == "":
            gaps.append(field)
    return gaps


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up data."""
    scores = {lab: {d: score(INDEX, disclosed, d) for d in DOMAINS} for lab, disclosed in REPORTS.items()}
    dates = due(MODELS)
    gaps = {name: missing(entry, FIELDS) for name, entry in REGISTER.items()}
    return {
        "indicators": len(INDEX),
        "per_domain": {d: list(INDEX.values()).count(d) for d in DOMAINS},
        "scores": scores,
        "totals": {lab: len(disclosed) for lab, disclosed in REPORTS.items()},
        "nobody": [i for i in INDEX if not any(i in d for d in REPORTS.values())],
        "due": dates,
        "old": [n for n, d in dates.items() if d == "2027-08-02"],
        "gaps": gaps,
        "gap_count": sum(len(g) for g in gaps.values()),
        "complete": [n for n, g in gaps.items() if not g],
        "absent": sum(1 for e in REGISTER.values() for f in FIELDS if f not in e),
        "empty": sum(1 for e in REGISTER.values() for f in FIELDS if e.get(f) == ""),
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
        "title": "Where each document looks",
        "caption": "From the data to the people who use a model",
        "boxes": [("upstream", ["data, labor,", "compute"]), ("model", ["what it can do,", "its risks"]),
                  ("downstream", ["use, users,", "impact"])],
        "chips": [[["datasheet"], ["training data", "summary"]], [["model card"]],
                  [["system card"], ["public register"]]],
        "index": "transparency index",
        "points": "a point for each indicator disclosed, in all three",
        "alt": "Three boxes from left to right, joined by arrows: upstream, with the data, the labor and the compute; "
               "the model, with what it can do and its risks; downstream, with the use, the users and the impact. "
               "Under upstream: the datasheet and the training data summary. Under the model: the model card. Under "
               "downstream: the system card and the public register. Under all three: the transparency index, which "
               "gives a point for each indicator a developer discloses, in all three.",
    },
    "nl": {
        "title": "Waar elk document naar kijkt",
        "caption": "Van de data tot het gebruik door mensen",
        "boxes": [("upstream", ["data, arbeid,", "rekenkracht"]), ("model", ["wat het kan,", "de risico's"]),
                  ("downstream", ["gebruik en", "gevolgen"])],
        "chips": [[["datasheet"], ["training data", "summary"]], [["model card"]],
                  [["system card"], ["openbaar register"]]],
        "index": "transparantie-index",
        "points": "een punt per openbaar gemaakte indicator, in alle drie",
        "alt": "Drie vakken van links naar rechts, verbonden met pijlen: upstream, met de data, de arbeid en de "
               "rekenkracht; het model, met wat het kan en de risico's; downstream, met het gebruik en de gevolgen. "
               "Onder upstream: de datasheet en de training data summary. Onder het model: de model card. Onder "
               "downstream: de system card en het openbare register. Onder alle drie: de transparantie-index, met een "
               "punt voor elke indicator met openbare informatie van een ontwikkelaar, in alle drie.",
    },
}

_BX = (8.0, 116.0, 224.0)   # the left edge of each box
_BW = 98.0                  # the width of a box


def idea_picture(lang: str) -> str:
    """Three boxes, upstream, the model and downstream, with the documents that look at each under it, and under all
    three the transparency index. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top, high = 40.0, 46.0
    for (name, lines), x in zip(w["boxes"], _BX):
        parts += [_rect(x, top, _BW, high, "var(--ea-inset)", ink3, rx=4),
                  _t(x + _BW / 2, top + 16, name, 11.5, 700, ink, "middle")]
        for k, line in enumerate(lines):
            parts.append(_t(x + _BW / 2, top + 29 + 10 * k, line, 8.5, 500, ink2, "middle"))
    for x in _BX[1:]:   # an arrow from each box to the next
        y = top + high / 2
        parts += [_line(x - 9, y, x - 3, y, ink2, 1.2),
                  f'<polygon points="{x - 1:.1f},{y:.1f} {x - 5:.1f},{y - 3:.1f} {x - 5:.1f},{y + 3:.1f}" '
                  f'style="fill:{ink2}"/>']
    deepest = top + high
    for chips, x in zip(w["chips"], _BX):
        y = top + high + 12
        parts.append(_line(x + _BW / 2, top + high, x + _BW / 2, y, ink3, 1))
        for lines in chips:
            h = 6 + 10 * len(lines)
            parts.append(_rect(x + 6, y, _BW - 12, h, "none", ink2, rx=3))
            for k, line in enumerate(lines):
                parts.append(_t(x + _BW / 2, y + 11.5 + 10 * k, line, 8.5, 600, ink, "middle"))
            y += h + 5
        deepest = max(deepest, y)
    y = deepest + 10
    parts += [_line(8, y, 322, y, ink3, 1), _line(8, y - 4, 8, y, ink3, 1), _line(322, y - 4, 322, y, ink3, 1),
              _t(165, y + 15, w["index"], 10, 700, ink, "middle"),
              _t(165, y + 27, w["points"], 8.5, 500, ink2, "middle")]
    return _svg(y + 35, w["alt"], parts)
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
        "score": {
            "title": "Your score, lab by lab",
            "intro": "A row for each lab of `C.REPORTS`, with a box for each indicator of `C.INDEX` it discloses, by "
                     "domain, and after each domain the number your `score(C.INDEX, disclosed, domain)` gives. A "
                     "dashed outline: where yours differs from the course.",
            "none": "Here your function gives no whole number for every lab and domain. As soon as it does, the "
                    "picture follows.",
            "right": "Right: every lab scores worst upstream, and no lab discloses `energy`. `Lab B` gets 4 for the "
                     "model and 0 upstream: open about what the model can do, closed about the data it learned from.",
            "count4": "Your scores give 4 for every lab and every domain: every indicator of the domain counts, "
                      "disclosed or not. Does an indicator that a lab keeps to itself earn a point?",
            "disclosed": "Your scores count every indicator a lab discloses, in every domain. Which part of your "
                         "condition looks at the domain?",
            "opposite": "Your scores count the indicators each lab keeps to itself. Which way round does your "
                        "condition go?",
            "either": "Your scores are too high: they count an indicator of the domain, or one that is disclosed. "
                      "Must both hold?",
            "zero": "Every score is 0. Does your condition compare `its_domain` with the name `domain`, without "
                    "quotes?",
            "off": "Some scores differ from the course. Does your condition hold for an indicator of the domain that "
                   "the lab discloses, and for no other?",
            "elsewhere": "Right for these labs, but not in every case of the check. Does your function work for "
                         "another index too?",
            "heads": ["lab", "upstream", "model", "downstream", "yours"],
            "count": "right for {n} of 12 scores",
        },
        "due": {
            "title": "Your due, model by model",
            "intro": "A row for each model of `C.MODELS`, with the day it was placed on the market, a dot on the "
                     "line, and the day the course gives, a short mark; your `due(C.MODELS)` gives the date on the "
                     "right and a block on the line. A dashed outline: where yours differs from the course.",
            "none": "Here your function gives no dict. As soon as it gives one, the picture follows.",
            "right": "Right: alpha, beta and delta were on the market before 2 August 2025 and have until 2 August "
                     "2027. Gamma, epsilon and zeta came later, so the summary had to be public on the day each "
                     "came out.",
            "always": "Every model gets 2 August 2027, gamma, epsilon and zeta too, which came out after 2 August "
                      "2025. Which date does your condition compare `placed` with?",
            "never": "Every model keeps its own day, alpha, beta and delta too, which were on the market before 2 "
                     "August 2025. Are your dates written year-month-day, like `placed`?",
            "opposite": "Your dates go the wrong way round: the old models keep their own day and the new ones wait "
                        "until 2027. Which way round does your comparison go?",
            "empty": "Your dict is empty. Does the loop still put a date in `dates` for each model?",
            "off": "Some dates differ from the course. Does a model placed before 2 August 2025 get 2 August 2027, "
                   "and any other its own day?",
            "elsewhere": "Right for these models, but not in every case of the check. What about a model placed on 2 "
                         "August 2025 itself?",
            "heads": ["model", "placed", "summary due", "yours"],
            "marks": ["2 Aug 2025", "2 Aug 2027"],
            "extra": "Not a model of C.MODELS: {names}",
            "count": "right for {n} of 6 models",
        },
        "missing": {
            "title": "Your missing, entry by entry",
            "intro": "A row for each entry of `C.REGISTER`, with its five fields in the order of `C.FIELDS`: a box "
                     "when the field is filled in, a dashed box for an empty text, a short dash when it is missing; "
                     "a filled cell for each field your `missing(entry, C.FIELDS)` gives. A dashed outline: where "
                     "yours differs from the course.",
            "none": "Here your function gives no list of fields for every entry. As soon as it does, the picture "
                    "follows.",
            "right": "Right: 9 of the 25 fields are gaps, 5 missing and 4 empty. Only the chatbot is complete; the "
                     "benefit check names no human oversight and no risks, though its fields are there.",
            "absent": "Your gaps hold only the missing fields. What about a field that is there with an empty text, "
                      "such as the human oversight of the benefit check?",
            "opposite": "Your gaps hold the fields an entry has. Which way round does your condition go?",
            "everything": "Every field is a gap, the filled ones too. Does your condition look in `entry`?",
            "empty": "Your function finds no gaps at all. In which dict should your condition look for `field`?",
            "off": "Some cells differ from the course. Does your condition hold for a field that is missing or "
                   "empty, and for no other?",
            "elsewhere": "Right for these entries, but not in every case of the check. Does your function work for "
                         "other fields too?",
            "heads": ["entry", "fields", "yours"],
            "states": "box: filled in · dashed: empty text · dash: missing",
            "extra": "Not a field of C.FIELDS: {names}",
            "count": "right for {n} of 25 fields",
        },
        "yours": {"score": "your score", "due": "your due", "missing": "your missing"},
        "alt": {"score": "Your score for the labs of C.REPORTS: {rows}.",
                "due": "Your due for the models of C.MODELS: {rows}.",
                "missing": "Your missing for the entries of C.REGISTER: {rows}."},
    },
    "nl": {
        "score": {
            "title": "Jouw score, per lab",
            "intro": "Een rij voor elk lab van `C.REPORTS`, met een vakje voor elke indicator van `C.INDEX` met "
                     "openbare informatie, per domein, en na elk domein het getal van jouw "
                     "`score(C.INDEX, disclosed, domain)`. Een gestreepte rand: waar het jouwe verschilt van de "
                     "course.",
            "none": "Hier geeft je functie geen heel getal voor elk lab en elk domein. De afbeelding volgt zodra je "
                    "functie dat wel doet.",
            "right": "Goed: elk lab scoort upstream het slechtst, en geen enkel lab maakt `energy` openbaar. `Lab B` "
                     "krijgt 4 voor het model en 0 voor upstream: open over wat het model kan, gesloten over de data "
                     "waarvan het model leerde.",
            "count4": "Jouw scores geven 4 voor elk lab en elk domein: elke indicator van het domein telt mee, "
                      "openbaar of niet. Levert een indicator zonder openbare informatie een punt op?",
            "disclosed": "Jouw scores tellen elke openbare indicator van een lab, in elk domein. Welk deel van je "
                         "voorwaarde kijkt naar het domein?",
            "opposite": "Jouw scores tellen de indicatoren zonder openbare informatie. Welke kant op werkt je "
                        "voorwaarde?",
            "either": "Jouw scores zijn te hoog: een indicator telt mee als de indicator bij het domein hoort, of "
                      "als de indicator openbaar is. Moeten de twee niet allebei kloppen?",
            "zero": "Elke score is 0. Vergelijkt je voorwaarde `its_domain` met de naam `domain`, zonder "
                    "aanhalingstekens?",
            "off": "Een paar scores wijken af van de course. Klopt je voorwaarde voor een openbare indicator van het "
                   "domein, en voor geen enkele andere?",
            "elsewhere": "Goed voor deze labs, alleen niet in elk geval van de check. Werkt je functie ook voor een "
                         "andere index?",
            "heads": ["lab", "upstream", "model", "downstream", "jouw"],
            "count": "goed voor {n} van de 12 scores",
        },
        "due": {
            "title": "Jouw due, per model",
            "intro": "Een rij voor elk model van `C.MODELS`, met de dag waarop het model op de markt kwam, een stip "
                     "op de lijn, en de dag van de course, een kort streepje; jouw `due(C.MODELS)` geeft de datum "
                     "rechts en een blokje op de lijn. Een gestreepte rand: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie geen dict. De afbeelding volgt zodra je functie er een geeft.",
            "right": "Goed: alpha, beta en delta kwamen voor 2 augustus 2025 op de markt en hebben tot 2 augustus "
                     "2027. Gamma, epsilon en zeta kwamen later, en voor elk van de drie moest de samenvatting "
                     "openbaar zijn op de dag van de lancering.",
            "always": "Elk model krijgt 2 augustus 2027, gamma, epsilon en zeta ook, terwijl de drie na 2 augustus "
                      "2025 op de markt kwamen. Met welke datum vergelijkt je voorwaarde `placed`?",
            "never": "Elk model houdt de eigen dag, alpha, beta en delta ook, terwijl de drie voor 2 augustus 2025 "
                     "al op de markt waren. Staan je datums als jaar-maand-dag, net als `placed`?",
            "opposite": "Jouw datums staan precies verkeerd om: de oude modellen houden de eigen dag en de nieuwe "
                        "wachten tot 2027. Welke kant op gaat je vergelijking?",
            "empty": "Jouw dict is leeg. Zet de loop nog voor elk model een datum in `dates`?",
            "off": "Een paar datums wijken af van de course. Krijgt een model van voor 2 augustus 2025 de datum 2 "
                   "augustus 2027, en elk ander model de eigen dag?",
            "elsewhere": "Goed voor deze modellen, alleen niet in elk geval van de check. Hoe zit het met een model "
                         "van precies 2 augustus 2025?",
            "heads": ["model", "op de markt", "samenvatting uiterlijk", "jouw"],
            "marks": ["2 aug 2025", "2 aug 2027"],
            "extra": "Geen model van C.MODELS: {names}",
            "count": "goed voor {n} van de 6 modellen",
        },
        "missing": {
            "title": "Jouw missing, per beschrijving",
            "intro": "Een rij voor elke beschrijving van `C.REGISTER`, met de vijf velden in de volgorde van "
                     "`C.FIELDS`: een vakje voor een ingevuld veld, een gestreept vakje voor een lege tekst, een kort "
                     "streepje voor een ontbrekend veld; een gevulde cel voor elk veld in de uitkomst van jouw "
                     "`missing(entry, C.FIELDS)`. Een gestreepte rand: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie geen lijst met velden voor elke beschrijving. De afbeelding volgt zodra je "
                    "functie dat wel doet.",
            "right": "Goed: 9 van de 25 velden zijn gaten, 5 ontbreken en 4 zijn leeg. Alleen de chatbot is "
                     "compleet; bij `benefit check` staat niets over menselijk toezicht en risico's, terwijl de "
                     "velden er wel zijn.",
            "absent": "In jouw gaten staan alleen de ontbrekende velden. Hoe zit het met een veld met een lege "
                      "tekst, zoals het menselijk toezicht van `benefit check`?",
            "opposite": "In jouw gaten staan de velden van een beschrijving. Welke kant op werkt je voorwaarde?",
            "everything": "Elk veld is een gat, de ingevulde velden ook. Kijkt je voorwaarde in `entry`?",
            "empty": "Je functie vindt geen enkel gat. In welke dict moet je voorwaarde naar `field` zoeken?",
            "off": "Een paar cellen wijken af van de course. Klopt je voorwaarde voor een ontbrekend of leeg veld, en "
                   "voor geen enkel ander?",
            "elsewhere": "Goed voor deze beschrijvingen, alleen niet in elk geval van de check. Werkt je functie ook "
                         "voor andere velden?",
            "heads": ["beschrijving", "velden", "jouw"],
            "states": "vakje: ingevuld · gestreept: lege tekst · streepje: ontbreekt",
            "extra": "Geen veld van C.FIELDS: {names}",
            "count": "goed voor {n} van de 25 velden",
        },
        "yours": {"score": "jouw score", "due": "jouw due", "missing": "jouw missing"},
        "alt": {"score": "Jouw score voor de labs van C.REPORTS: {rows}.",
                "due": "Jouw due voor de modellen van C.MODELS: {rows}.",
                "missing": "Jouw missing voor de beschrijvingen van C.REGISTER: {rows}."},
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
_SX = (56.0, 140.0, 224.0)   # score: the left edge of each domain
_SS = 12.0   # score: the step between two indicators


def _whole(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _legend(names: list, width: int = 66) -> list:
    """The names by number, in lines of whole names, so that no name is cut in two."""
    lines = [""]
    for k, name in enumerate(names, 1):
        item = f"{k} {name}"
        if lines[-1] and len(lines[-1]) + 2 + len(item) > width:
            lines.append(item)
        else:
            lines[-1] = f"{lines[-1]}, {item}" if lines[-1] else item
    return lines


def _number_cell(x: float, y: float, text_: str, good: bool, w: float = 24.0) -> list:
    """The learner's value in a cell, in the colors of a model's answer: blue when right, purple with a dashed
    outline when it differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = [_rect(x, y, w, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss, rx=2),
           _t(x + w / 2, y + 8.5, text_, 8, 700, _PRED_TEXT if good else _COLORS[1], "middle")]
    if not good:
        out.append(_rect(x - 2, y - 2, w + 4, 15, "none", ink, "2 1.5", rx=3))
    return out


def score_picture(seen) -> str:
    """A row for each lab, with a box for each indicator it discloses, grouped by domain, and after each domain the
    learner's score; under the rows, the indicators by number."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["score"]
    fn = _fn(seen)
    got = _call(lambda: [[fn(copy.deepcopy(INDEX), copy.deepcopy(d), domain) for domain in DOMAINS]
                         for d in REPORTS.values()]) if fn else None
    if type(got) is not list or not all(_whole(v) for row in got for v in row):
        return _none(w)
    want = [[score(INDEX, d, domain) for domain in DOMAINS] for d in REPORTS.values()]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    heads = w["heads"]
    names = list(INDEX)
    parts = [_t(8, 40, heads[0], 8, 700, ink2)]
    for j, x in enumerate(_SX):
        parts += [_t(x + 22.5, 40, heads[1 + j], 8, 700, ink2, "middle"),
                  _t(x + 62, 52, heads[4], 8, 700, ink2, "middle")]
        for i in range(4):
            parts.append(_t(x + i * _SS + 4.5, 52, str(4 * j + i + 1), 8, 500, ink3, "middle"))
    y0, row = 58.0, 16.0
    right_ = 0
    alt_rows = []
    for r, (lab, disclosed) in enumerate(REPORTS.items()):
        y = y0 + r * row
        parts.append(_t(8, y + 8.5, lab, 8.5, 500, ink2))
        for j, (x, domain) in enumerate(zip(_SX, DOMAINS)):
            for i, name in enumerate(names[4 * j:4 * j + 4]):
                if name in disclosed:
                    parts.append(_rect(x + i * _SS, y, 9, 10, "var(--ea-inset)", ink2, rx=2))
                else:
                    parts.append(f'<circle cx="{x + i * _SS + 4.5:.1f}" cy="{y + 5:.1f}" r="1.1" '
                                 f'style="fill:{ink3}"/>')
            good = got[r][j] == want[r][j]
            right_ += good
            parts += _number_cell(x + 50, y - 0.5, str(got[r][j]), good)
        alt_rows.append(f"{lab} " + " ".join(str(v) for v in got[r]))
    y = y0 + len(REPORTS) * row + 6
    lines = _legend(names)
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 8 + 10 * j, line, 8, 500, ink2))
    height = _foot(w, parts, y + 10 * len(lines) + 6, right_, off, [])
    if off:
        def each(test):
            return [[sum(1 for n in names if test(n in d, INDEX[n] == domain)) for domain in DOMAINS]
                    for d in REPORTS.values()]
        if got == [[4] * 3] * len(REPORTS):
            key = "count4"
        elif got == each(lambda shown, inside: shown):
            key = "disclosed"
        elif got == each(lambda shown, inside: inside and not shown):
            key = "opposite"
        elif got == each(lambda shown, inside: inside or shown):
            key = "either"
        elif got == [[0] * 3] * len(REPORTS):
            key = "zero"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, score):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("score", lang, parts, height, off, alt_rows, note)


_DX0, _DX1 = 112.0, 248.0   # due: the ends of the time line
_Y0, _Y1 = 2023.5, 2028.0   # due: the years at the ends of the time line


def _when(day) -> float | None:
    """A date written year-month-day as a year with a fraction, such as 2025.58 for 2 August 2025; None for anything
    else, or for a date outside the time line."""
    if not isinstance(day, str) or len(day) != 10 or day[4] != "-" or day[7] != "-":
        return None
    try:
        y, m, d = int(day[:4]), int(day[5:7]), int(day[8:])
    except ValueError:
        return None
    if not (1 <= m <= 12 and 1 <= d <= 31):
        return None
    t = y + (m - 1) / 12 + (d - 1) / 365
    return t if _Y0 <= t <= _Y1 else None


def _x(t: float) -> float:
    return _DX0 + (t - _Y0) / (_Y1 - _Y0) * (_DX1 - _DX0)


def due_picture(seen) -> str:
    """A row for each model, with the day it was placed on the market and a time line from that day to the day its
    summary is due, the learner's date on the line and on the right."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["due"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(MODELS))) if fn else None
    if not isinstance(got, dict):
        return _none(w)
    want = due(MODELS)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(52, 40, heads[1], 8, 700, ink2),
             _t((_DX0 + _DX1) / 2, 40, heads[2], 8, 700, ink2, "middle"), _t(_CX, 40, heads[3], 8, 700, ink2, "middle")]
    y0, row = 60.0, 16.0
    bottom = y0 + len(MODELS) * row
    for year in range(2024, 2029):
        x = _x(year)
        parts += [_t(x, 52, str(year), 8, 500, ink3, "middle"), _line(x, 55, x, 58, ink3, 0.8)]
    for day in ("2025-08-02", "2027-08-02"):
        x = _x(_when(day))
        parts.append(_line(x, 56, x, bottom, ink3, 0.8))
    right_ = 0
    alt_rows = []
    for r, (name, placed) in enumerate(MODELS.items()):
        y = y0 + r * row
        mine = got.get(name)
        good = name in got and mine == want[name]
        right_ += good
        text_ = mine if isinstance(mine, str) else ("-" if name not in got else repr(mine))
        text_ = text_ if len(text_) <= 12 else text_[:11] + "…"
        parts += [_t(8, y + 8.5, name, 8.5, 500, ink2), _t(52, y + 8.5, placed, 8, 500, ink2)]
        a, b = _x(_when(placed)), _x(_when(want[name]))
        parts += [_line(_DX0, y + 5, _DX1, y + 5, "var(--ea-line)", 0.8), _line(a, y + 5, b, y + 5, ink2, 1.4),
                  f'<circle cx="{a:.1f}" cy="{y + 5:.1f}" r="2.4" style="fill:{ink2}"/>',
                  _line(b, y, b, y + 10, ink, 1.4)]
        t = _when(mine)
        if t is not None:
            parts.append(_rect(_x(t) - 2.5, y + 1, 5, 8, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                               pred if good else loss, rx=1))
        parts += _number_cell(_CX - 30, y - 0.5, text_, good, 60)
        alt_rows.append(f"{name} {text_}")
    y = bottom + 4
    for day, label in zip(("2025-08-02", "2027-08-02"), w["marks"]):
        parts.append(_t(_x(_when(day)), y + 8, label, 8, 500, ink2, "middle"))
    height = _foot(w, parts, y + 16, right_, off, sorted(str(k) for k in got if k not in MODELS))
    if off:
        def each(test):
            return {n: ("2027-08-02" if test(p) else p) for n, p in MODELS.items()}
        if not got:
            key = "empty"
        elif got == each(lambda p: True):
            key = "always"
        elif got == each(lambda p: False):
            key = "never"
        elif got == each(lambda p: p >= "2025-08-02"):
            key = "opposite"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, due):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("due", lang, parts, height, off, alt_rows, note)


_MX, _MS = 84.0, 13.0   # missing: the left edge of the fields and the step between two
_LX, _LS = 158.0, 33.0   # missing: the left edge of the learner's cells and the step between two


def _state(x: float, y: float, entry: dict, field: str) -> list:
    """A field of an entry in ink: a box when it is filled in, a dashed box for an empty text, a short dash when it
    is missing."""
    ink2, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    if field not in entry:
        return [_line(x + 2, y + 5, x + 8, y + 5, ink3, 1)]
    if entry[field] == "":
        return [_rect(x, y, 10, 10, "none", ink2, "3 2", rx=2)]
    return [_rect(x, y, 10, 10, "var(--ea-inset)", ink2, rx=2)]


def missing_picture(seen) -> str:
    """A row for each entry of the register, with the state of each field, and a cell for each field the learner's
    missing gives; under the rows, the fields by number and what the marks mean."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["missing"]
    fn = _fn(seen)
    got = _call(lambda: [_items(fn(copy.deepcopy(e), copy.deepcopy(FIELDS))) for e in REGISTER.values()]) if fn \
        else None
    if type(got) is not list or any(g is None or any(not isinstance(x, str) for x in g) for g in got):
        return _none(w)
    want = [missing(e, FIELDS) for e in REGISTER.values()]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = any(set(g) != set(v) or len(g) != len(set(g)) for g, v in zip(got, want))
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_MX, 40, heads[1], 8, 700, ink2),
             _t(_LX, 40, heads[2], 8, 700, ink2)]
    for k in range(len(FIELDS)):
        parts += [_t(_MX + k * _MS + 5, 52, str(k + 1), 8, 500, ink3, "middle"),
                  _t(_LX + k * _LS + 13, 52, str(k + 1), 8, 500, ink3, "middle")]
    y0, row = 58.0, 16.0
    right_ = 0
    alt_rows = []
    for r, (name, entry) in enumerate(REGISTER.items()):
        y = y0 + r * row
        mine, gaps = set(got[r]), set(want[r])
        parts.append(_t(8, y + 8.5, name, 8.5, 500, ink2))
        for k, field in enumerate(FIELDS):
            parts += _state(_MX + k * _MS, y, entry, field)
            good = (field in mine) == (field in gaps)
            right_ += good
            parts += _cell(_LX + k * _LS, y, field in mine, good)
        alt_rows.append(f"{name}: " + (", ".join(f for f in FIELDS if f in mine) or "-"))
    y = y0 + len(REGISTER) * row + 6
    lines = _legend(FIELDS) + [w["states"]]
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 8 + 10 * j, line, 8, 500, ink2))
    extra = sorted({x for g in got for x in g} - set(FIELDS))
    height = _foot(w, parts, y + 10 * len(lines) + 6, right_, off, extra)
    if off:
        mine_ = [set(g) for g in got]
        def each(test):
            return [{f for f in FIELDS if test(f, e)} for e in REGISTER.values()]
        if mine_ == each(lambda f, e: f not in e):
            key = "absent"
        elif mine_ == each(lambda f, e: f in e):
            key = "opposite"
        elif mine_ == each(lambda f, e: True):
            key = "everything"
        elif not any(mine_):
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, missing):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("missing", lang, parts, height, off, alt_rows, note)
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


_INDEX = Named(INDEX, "C.INDEX")
_LAB_A = Named(REPORTS["Lab A"], 'C.REPORTS["Lab A"]')
_LAB_B = Named(REPORTS["Lab B"], 'C.REPORTS["Lab B"]')
_MODELS = Named(MODELS, "C.MODELS")
_FIELDS = Named(FIELDS, "C.FIELDS")
_WASTE = Named(REGISTER["waste route"], 'C.REGISTER["waste route"]')
_BENEFIT = Named(REGISTER["benefit check"], 'C.REGISTER["benefit check"]')
_CHATBOT = Named(REGISTER["chatbot"], 'C.REGISTER["chatbot"]')


# exercise 1: score, the points of a developer in one domain of the index
def _sc(fill: str) -> str:
    return ("def score(index, disclosed, domain):\n    points = 0\n    for indicator, its_domain in index.items():\n"
            f"        if {fill}:\n            points = points + 1\n    return points\n")


_SC_START = _sc("...")
_SC = _sc("its_domain == domain and indicator in disclosed")
_SC_COUNT = _sc("its_domain == domain")
_SC_EITHER = _sc("its_domain == domain or indicator in disclosed")
_SC_DISCLOSED = _sc("indicator in disclosed")
_SC_OPPOSITE = _sc("its_domain == domain and indicator not in disclosed")
_SC_TEXT = _sc('"its_domain == domain and indicator in disclosed"')
_SC_WORD = _sc('its_domain == "domain" and indicator in disclosed')
_SC_LIST = _sc("its_domain == domain and disclosed[indicator]")


# exercise 2: due, the day by which the summary of each model must be public
def _du(fill: str) -> str:
    return ("def due(models):\n    dates = {}\n    for name, placed in models.items():\n"
            f"        if {fill}:\n"
            '            dates[name] = "2027-08-02"\n        else:\n            dates[name] = placed\n    return dates\n')


_DU_START = _du("...")
_DU = _du('placed < "2025-08-02"')
_DU_EQUAL = _du('placed <= "2025-08-02"')
_DU_OPPOSITE = _du('placed >= "2025-08-02"')
_DU_LATE = _du('placed < "2027-08-02"')
_DU_DAYFIRST = _du('placed < "02-08-2025"')
_DU_TEXT = _du("'placed < \"2025-08-02\"'")
_DU_DICT = _du('models < "2025-08-02"')
_DU_BARE = _du("placed < 2025-08-02")


# exercise 3: missing, the fields of an entry that are missing or empty
def _mi(fill: str) -> str:
    return ("def missing(entry, fields):\n    gaps = []\n    for field in fields:\n"
            f"        if {fill}:\n            gaps.append(field)\n    return gaps\n")


_MI_START = _mi("...")
_MI = _mi('field not in entry or entry[field] == ""')
_MI_ABSENT = _mi("field not in entry")
_MI_ORDER = _mi('entry[field] == "" or field not in entry')
_MI_EMPTY = _mi('entry[field] == ""')
_MI_OPPOSITE = _mi("field in entry")
_MI_FIELDS = _mi("field not in fields")
_MI_TEXT = _mi("'field not in entry or entry[field] == \"\"'")

# The visible cases of score ask for a domain in which the lab discloses every indicator, so that a function that
# counts every indicator of the domain gives the same; a hidden case asks Lab B for upstream, where it discloses
# nothing. The visible cases of due have no model placed on the market on 2 August 2025 itself, so that a function
# with <= gives the same; a hidden case holds one. The visible cases of missing have no field with an empty text, so
# that a function that looks only for missing fields gives the same; a hidden case holds the benefit check.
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




def _date_text(e: BaseException) -> bool:
    return isinstance(e, TypeError) and "'<'" in str(e) and "'dict'" in str(e)


EXERCISES = {
    "score": FunctionBox(
        name="score",
        function="score",
        start=_SC_START,
        solution=_SC,
        visible=[(_INDEX, _LAB_B, _named("model")),
                 (_named({"data sources": "upstream", "compute": "upstream", "risks": "model"}),
                  _named(["data sources", "compute", "risks"]), _named("upstream"))],
        hidden=[(_INDEX, _LAB_B, _named("upstream")),
                (_INDEX, _named([]), _named("downstream")),
                (_INDEX, _LAB_A, _named("upstream")),
                (_named({"usage policy": "downstream", "feedback": "downstream", "risks": "model"}),
                 _named(["risks", "feedback"]), _named("downstream"))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=score_picture,
        mistakes=[
            Mistake("either", wrong=_SC_EITHER,
                    en="`{call}` gives {got}, and it should give {want}: with `or`, an indicator counts when it is in "
                       "the domain or when the lab discloses it. Must both hold for a point?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `or` telt een indicator mee als de "
                       "indicator bij het domein hoort of als het lab de indicator openbaar maakt. Moeten de twee "
                       "allebei kloppen voor een punt?"),
            Mistake("disclosed", wrong=_SC_DISCLOSED,
                    en="`{call}` gives {got}, and it should give {want}: your condition counts every indicator the lab "
                       "discloses, in every domain. Which name holds the domain of this indicator?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde telt elke openbare indicator van "
                       "het lab, in elk domein. Welke naam bevat het domein van deze indicator?"),
            Mistake("opposite", wrong=_SC_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: with `not in`, your condition counts the "
                       "indicators the lab keeps to itself. Which way round does the test on `disclosed` go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `not in` telt je voorwaarde de indicatoren "
                       "zonder openbare informatie. Welke kant op gaat de test op `disclosed`?"),
            Mistake("word", wrong=_SC_WORD,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, `\"domain\"` is the word domain, "
                       "and no indicator belongs to a domain with that name. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is `\"domain\"` het woord "
                       "domain, en geen enkele indicator hoort bij een domein met deze naam. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("text", wrong=_SC_TEXT, **_TEXT_MISTAKE),
            Mistake("list", error=_type_error("list indices"),
                    en="With `{call}`, your function stops with a `TypeError`: `disclosed` is a list, and a list takes "
                       "a number in square brackets, not a name. Which word asks whether a list holds an item?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `disclosed` is een lijst, en een lijst "
                       "neemt een getal tussen vierkante haken, geen naam. Welk woord vraagt of een lijst een item "
                       "bevat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `its_domain` is `domain`, and `indicator` is in "
                            "`disclosed`.",
                      "nl": "Vervang de `...` door een voorwaarde: `its_domain` is `domain`, en `indicator` staat in "
                            "`disclosed`."},
            "arguments": _args_text("index, disclosed, domain",
                                    {"en": "an index of indicators with their domains, the list of indicators a lab "
                                           "discloses, and a domain",
                                     "nl": "een index met indicatoren en het domein van elk, de lijst met openbare "
                                           "indicatoren van een lab, en een domein"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "indicator of the domain that the lab discloses, and for no other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke openbare "
                            "indicator van het domein, en voor geen enkele andere?"},
            "almost": {"en": "Right for the cases the check shows first, in which the lab discloses every indicator "
                             "of the domain. But `{call}` gives {got}, and it should give {want}. Does an indicator "
                             "that a lab keeps to itself earn a point?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin het lab elke indicator "
                             "van het domein openbaar maakt. Alleen geeft `{call}` {got}, en het moet {want} zijn. "
                             "Levert een indicator zonder openbare informatie een punt op?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which domain does every lab score worst?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk domein scoort elk lab het "
                              "slechtst?"},
        },
    ),
    "due": FunctionBox(
        name="due",
        function="due",
        start=_DU_START,
        solution=_DU,
        visible=[(_MODELS,), (_named({"eta": "2025-08-01", "theta": "2026-01-10"}),)],
        hidden=[(_named({"iota": "2025-08-02", "kappa": "2024-12-01"}),), (_named({}),),
                (_named({"xi": "2025-07-31", "mu": "2025-08-03"}),),
                (_named({"pi": "2027-09-01", "nu": "2022-01-15"}),)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=due_picture,
        mistakes=[
            Mistake("opposite", wrong=_DU_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: the models placed before 2 August 2025 keep "
                       "their own day, and the later ones wait until 2027. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de modellen van voor 2 augustus 2025 houden de "
                       "eigen dag, en de latere wachten tot 2027. Welke kant op gaat de vergelijking?"),
            Mistake("late", wrong=_DU_LATE,
                    en="`{call}` gives {got}, and it should give {want}: with `\"2027-08-02\"` in your condition, a "
                       "model placed after 2 August 2025 gets until 2027 too. From which day on does the duty apply "
                       "to a new model?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `\"2027-08-02\"` in je voorwaarde krijgt "
                       "een model van na 2 augustus 2025 ook tot 2027. Vanaf welke dag geldt de plicht voor een nieuw "
                       "model?"),
            Mistake("never", wrong=_DU_DAYFIRST,
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so every model "
                       "keeps its own day. Is the date in your condition written year-month-day, like `placed`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, en zo houdt elk "
                       "model de eigen dag. Staat de datum in je voorwaarde als jaar-maand-dag, net als `placed`?"),
            Mistake("text", wrong=_DU_TEXT, **_TEXT_MISTAKE),
            Mistake("dict", error=_date_text,
                    en="With `{call}`, your function stops with a `TypeError`: `models` is the whole dict, and `<` "
                       "cannot compare a dict with a date. Which name in the `for` holds the day of this model?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `models` is de hele dict, en `<` kan een "
                       "dict niet met een datum vergelijken. Welke naam in de `for` bevat de dag van dit model?"),
            Mistake("bare", syntax=r"^[^#\n]*[<>]=?\s*20\d\d-0\d-",
                    en="Python cannot read the line `{line}`: without quotes, `2025-08-02` is a calculation, and in "
                       "Python a number cannot start with a `0`, such as `08`. How do you write a date as a piece of "
                       "text, like the dates in `models`?",
                    nl="Python kan de regel `{line}` niet lezen: zonder aanhalingstekens is `2025-08-02` een som, en "
                       "in Python kan een getal niet met een `0` beginnen, zoals `08`. Hoe schrijf je een datum als "
                       "stuk tekst, net als de datums in `models`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `placed` comes before `\"2025-08-02\"`.",
                      "nl": "Vervang de `...` door een voorwaarde: `placed` komt voor `\"2025-08-02\"`."},
            "arguments": _args_text("models",
                                    {"en": "a dict of models, each with the day it was placed on the market",
                                     "nl": "een dict met modellen, elk met de dag waarop het model op de markt kwam"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a model placed before 2 August 2025 "
                            "get `\"2027-08-02\"`, and every other model its own day?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt een model van voor 2 augustus 2025 "
                            "de datum `\"2027-08-02\"`, en elk ander model de eigen dag?"},
            "almost": {"en": "Right for the cases the check shows first, in which no model was placed on the market "
                             "on 2 August 2025 itself. But `{call}` gives {got}, and it should give {want}. Was a "
                             "model of 2 August 2025 placed on the market before that day?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder model van precies 2 "
                             "augustus 2025. Alleen geeft `{call}` {got}, en het moet {want} zijn. Kwam een model "
                             "van 2 augustus 2025 voor deze dag op de markt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which models still had time on the day the "
                              "AI Office could start to enforce the duty, 2 August 2026?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke modellen hadden nog tijd op de dag "
                              "waarop het AI-bureau de plicht kon gaan handhaven, 2 augustus 2026?"},
        },
    ),
    "missing": FunctionBox(
        name="missing",
        function="missing",
        start=_MI_START,
        solution=_MI,
        visible=[(_WASTE, _FIELDS),
                 (_named({"purpose": "count bikes", "contact": "traffic desk"}), _named(["purpose", "data", "contact"]))],
        hidden=[(_BENEFIT, _FIELDS), (_named({}), _FIELDS), (_CHATBOT, _FIELDS),
                (_named({"purpose": "", "data": "camera images"}), _named(["purpose", "data", "risks"]))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=missing_picture,
        mistakes=[
            Mistake("opposite", wrong=_MI_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the fields the entry has. "
                       "Which way round does the test go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de velden van de beschrijving. "
                       "Welke kant op gaat de test?"),
            Mistake("fields", wrong=_MI_FIELDS,
                    en="`{call}` gives {got}, and it should give {want}: the loop goes through `fields`, so every "
                       "`field` is in `fields`. In which dict should your condition look?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de loop gaat door `fields`, en zo staat elk "
                       "`field` in `fields`. In welke dict moet je voorwaarde kijken?"),
            Mistake("text", wrong=_MI_TEXT, **_TEXT_MISTAKE),
            Mistake("key", error=_key_error(tuple(FIELDS)),
                    en="With `{call}`, your function stops with a `KeyError`: `entry[field]` looks up a field that "
                       "the entry does not have. Python reads `or` from left to right and stops at the first test "
                       "that holds: which test must come first?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `entry[field]` zoekt een veld op dat de "
                       "beschrijving niet heeft. Python leest `or` van links naar rechts en stopt bij de eerste test "
                       "met de uitkomst `True`: welke test moet als eerste komen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `field` is not in `entry`, or `entry[field]` is "
                            "`\"\"`.",
                      "nl": "Vervang de `...` door een voorwaarde: `field` staat niet in `entry`, of `entry[field]` "
                            "is `\"\"`."},
            "arguments": _args_text("entry, fields",
                                    {"en": "an entry of a register, a dict of fields and their texts, and a list of "
                                           "the fields it should have",
                                     "nl": "een beschrijving uit een register, een dict met velden en de tekst van "
                                           "elk, en een lijst met de velden voor elke beschrijving"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each field "
                            "that is missing or empty, and for no other?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elk ontbrekend "
                            "of leeg veld, en voor geen enkel ander?"},
            "almost": {"en": "Right for the cases the check shows first, in which no field holds an empty text. But "
                             "`{call}` gives {got}, and it should give {want}. Does a field with `\"\"` tell a reader "
                             "anything?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder veld met een lege tekst. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Vertelt een veld met `\"\"` een "
                             "lezer iets?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which entry says the most, and which the "
                              "least?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke beschrijving zegt het meest, en "
                              "welke het minst?"},
        },
    ),
}

REQUIRED = ["score", "due", "missing", "decline"]

CASES = [
    ("score", _SC_START, "empty", None),
    ("score", "", "empty", None),
    ("score", _SC, "correct", None),
    ("score", _sc("indicator in disclosed and its_domain == domain"), "correct", None),
    ("score", _sc("index[indicator] == domain and indicator in disclosed"), "correct", None),
    ("score", _sc("domain == its_domain and disclosed.count(indicator) > 0"), "correct", None),
    ("score", _sc("(its_domain, indicator in disclosed) == (domain, True)"), "correct", None),
    ("score", _SC_COUNT, "almost", None),
    ("score", _SC_EITHER, "wrong", "either"),
    ("score", _SC_DISCLOSED, "wrong", "disclosed"),
    ("score", _SC_OPPOSITE, "wrong", "opposite"),
    ("score", _SC_WORD, "wrong", "word"),
    ("score", _SC_TEXT, "wrong", "text"),
    ("score", _sc('indicator != "energy"'), "wrong", None),
    ("score", _SC_LIST, "error", "list"),
    ("score", _sc("its_domain == domain and indicator in disclosed)"), "error", None),
    ("score", _sc("its_domains == domain and indicator in disclosed"), "error", None),
    ("score", _SC.replace("def score(index, disclosed, domain):", "def score(index, disclosed):"), "error",
     "arguments"),
    ("score", _SC.replace("    return points\n", "    if points == -1:\n        return points\n"), "wrong", "unreached"),
    ("score", _SC.replace("return ", "answer = "), "wrong", "no-return"),
    ("score", _SC.replace("    return points\n", "    print(points)\n"), "wrong", "prints"),
    ("score", _SC + "    more = ...\n", "wrong", "dots-left"),
    ("score", "x = 1\n", "wrong", "no-function"),
    ("due", _DU_START, "empty", None),
    ("due", "", "empty", None),
    ("due", _DU, "correct", None),
    ("due", _du('"2025-08-02" > placed'), "correct", None),
    ("due", _du('not placed >= "2025-08-02"'), "correct", None),
    ("due", _du('placed <= "2025-08-01"'), "correct", None),
    ("due", _du('models[name] < "2025-08-02"'), "correct", None),
    ("due", _DU_EQUAL, "almost", None),
    ("due", _DU_OPPOSITE, "wrong", "opposite"),
    ("due", _DU_LATE, "wrong", "late"),
    ("due", _DU_DAYFIRST, "wrong", "never"),
    ("due", _du('name < "2025-08-02"'), "wrong", "never"),
    ("due", _DU_TEXT, "wrong", "text"),
    ("due", _du('placed > "2025-08-02"'), "wrong", None),
    ("due", _DU_DICT, "error", "dict"),
    ("due", _DU_BARE, "error", "bare"),
    ("due", _du('placed < "2025-08-02")'), "error", None),
    ("due", _du('place < "2025-08-02"'), "error", None),
    ("due", _DU.replace("def due(models):", "def due():"), "error", "arguments"),
    ("due", _DU.replace("    return dates\n", "    if len(dates) == -1:\n        return dates\n"), "wrong",
     "unreached"),
    ("due", _DU.replace("return ", "answer = "), "wrong", "no-return"),
    ("due", _DU.replace("    return dates\n", "    print(dates)\n"), "wrong", "prints"),
    ("due", _DU + "    more = ...\n", "wrong", "dots-left"),
    ("due", "x = 1\n", "wrong", "no-function"),
    ("missing", _MI_START, "empty", None),
    ("missing", "", "empty", None),
    ("missing", _MI, "correct", None),
    ("missing", _mi('entry.get(field, "") == ""'), "correct", None),
    ("missing", _mi("not entry.get(field)"), "correct", None),
    ("missing", _mi("field not in entry or not entry[field]"), "correct", None),
    ("missing", _mi("field not in entry or len(entry[field]) == 0"), "correct", None),
    ("missing", _MI_ABSENT, "almost", None),
    ("missing", _MI_OPPOSITE, "wrong", "opposite"),
    ("missing", _MI_FIELDS, "wrong", "fields"),
    ("missing", _MI_TEXT, "wrong", "text"),
    ("missing", _mi('field != "purpose"'), "wrong", None),
    ("missing", _MI_ORDER, "error", "key"),
    ("missing", _MI_EMPTY, "error", "key"),
    ("missing", _mi('field not in entry or entry[field] == "")'), "error", None),
    ("missing", _mi('field not in entries or entry[field] == ""'), "error", None),
    ("missing", _MI.replace("def missing(entry, fields):", "def missing(entry):"), "error", "arguments"),
    ("missing", _MI.replace("    return gaps\n", "    if len(gaps) == -1:\n        return gaps\n"), "wrong",
     "unreached"),
    ("missing", _MI.replace("return ", "answer = "), "wrong", "no-return"),
    ("missing", _MI.replace("    return gaps\n", "    print(gaps)\n"), "wrong", "prints"),
    ("missing", _MI + "    more = ...\n", "wrong", "dots-left"),
    ("missing", "x = 1\n", "wrong", "no-function"),
]
