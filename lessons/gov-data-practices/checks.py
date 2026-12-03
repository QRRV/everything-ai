# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-data-practices: overdue gives the datasets kept longer than their retention period;
misuses gives the uses of a dataset by a team that may not use it, or for a purpose it was not collected for; affected
gives the models trained on a dataset that has to go.

Sources, read on 3 December 2026.
- Regulation (EU) 2016/679, the GDPR, Article 5, as adopted,
  https://www.legislation.gov.uk/eur/2016/679/article/5/adopted/data.html: personal data shall be "collected for
  specified, explicit and legitimate purposes" and "not further processed in a manner that is incompatible with those
  purposes" (purpose limitation); "adequate, relevant and limited to what is necessary in relation to the purposes
  for which they are processed" (data minimization); "kept in a form which permits identification of data subjects
  for no longer than is necessary" "for the purposes for which the personal data are processed" (storage
  limitation); Article 5(2): "The controller shall be responsible for, and be able to demonstrate compliance with,
  paragraph 1" (accountability). Recital 39, https://gdpr-text.com/en/read/article-5/: "time limits should be
  established by the controller for erasure or for a periodic review."
- The GDPR, Article 30, https://gdpr-info.eu/art-30-gdpr/: a record of processing activities holds "the purposes of
  the processing;", "a description of the categories of data subjects and of the categories of personal data;", "the
  categories of recipients to whom the personal data have been or will be disclosed" and "where possible, the
  envisaged time limits for erasure of the different categories of data;". Article 30(5): the duty "shall not apply
  to an enterprise or an organisation employing fewer than 250 persons", unless the processing is likely to result in
  a risk, is not occasional, or includes special categories of data or data on criminal convictions.
- Regulation (EU) 2024/1689, the AI Act, Article 10, https://www.mishcon.com/eu-uk-ai-navigator/article-10 and
  https://artificialintelligenceact.eu/article/10/: "High-risk AI systems which make use of techniques involving the
  training of AI models with data" "shall be developed on the basis of training, validation and testing data sets";
  "Training, validation and testing data sets shall be subject to data governance and management practices", among
  them "the relevant design choices;", "data collection processes and the origin of data, and in the case of personal
  data," "the original purpose of the data collection;" and "examination in view of possible biases that are likely
  to affect the health and safety of persons,". After the Digital Omnibus, the rules for the high-risk systems of
  Annex III apply from 2 December 2027.
- Federal Trade Commission, FTC Finalizes Settlement with Photo App Developer Related to Misuse of Facial Recognition
  Technology, 7 May 2021,
  https://www.ftc.gov/news-events/press-releases/2021/05/ftc-finalizes-settlement-photo-app-developer-related-misuse:
  Everalbum "automatically activated its face recognition feature" for most users; it "failed to keep its promises to
  delete the photos and videos of Ever users who deactivated their accounts" and "instead retained them
  indefinitely"; the order requires it to delete "the photos and videos of Ever app users who deactivated their
  accounts" and "the models and algorithms it developed by using the photos and videos uploaded by its users".
- Lesley Fair, Out of the mouths of babes? FTC says Amazon kept kids' Alexa voice data forever, even after parents
  ordered deletion, FTC business blog, 31 May 2023,
  https://www.ftc.gov/business-guidance/blog/2023/05/out-mouths-babes-ftc-says-amazon-kept-kids-alexa-voice-data-forever-even-after-parents-ordered:
  "Amazon programmed Alexa to keep kids' recordings forever"; "Alexa's voice recordings gave Amazon a valuable data
  set for training the Alexa algorithm"; "Amazon responded by deleting files in some databases while maintaining them
  elsewhere"; the proposed order bars using such data "for the creation or improvement of any data product" "after
  customers have directed Amazon to delete that data".
- US Department of Justice, press release 23-783 on Amazon's injunctive relief and civil penalty for alleged
  violations of children's privacy law relating to Alexa, 19 July 2023,
  https://www.justice.gov/opa/pr/amazon-agrees-injunctive-relief-and-25-million-civil-penalty-alleged-violations-childrens:
  Amazon pays 25 million US dollars in civil penalties; "identify and delete inactive child profiles (profiles
  that have not been used for 18 months)"; "requires Amazon to make disclosures to consumers relating to its retention
  and deletion practices"; Samuel Levine of the FTC: "COPPA does not allow companies to keep children's data forever
  for any reason, and certainly not to train their algorithms."

The city, its datasets, uses and models, and the day numbers are made up by the course. Not legal advice.
The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-data-practices"
LANGS = ("en", "nl")

TODAY = 900   # today, in days since the made-up city started CityVoice

# The made-up data inventory of the city's service desk: per dataset where it comes from, whether it holds personal
# data, the day it was collected, how many days the city keeps it, the teams that may use it, and its purposes.
DATASETS = {
    "calls": {"source": "recorded calls to the service desk", "personal": True, "collected": 100, "keep": 365,
              "teams": {"service desk", "voice team"}, "purposes": {"quality", "training"}},
    "transcripts": {"source": "the calls, written out by speech recognition", "personal": True, "collected": 400,
                    "keep": 730, "teams": {"voice team"}, "purposes": {"training"}},
    "chat logs": {"source": "chats on the city's website", "personal": True, "collected": 700, "keep": 90,
                  "teams": {"service desk"}, "purposes": {"quality"}},
    "complaints": {"source": "complaint forms", "personal": True, "collected": 500, "keep": 1825,
                   "teams": {"service desk", "legal"}, "purposes": {"handling", "statistics"}},
    "street names": {"source": "the open address register of the city", "personal": False, "collected": 0,
                     "keep": 3650, "teams": {"service desk", "voice team"}, "purposes": {"routing", "training"}},
    "test voices": {"source": "staff who read test sentences, with their consent", "personal": True,
                    "collected": 800, "keep": 30, "teams": {"voice team"}, "purposes": {"testing"}},
}

# Who uses which dataset for what: a team, the name of a dataset, and a purpose.
USES = [
    ("voice team", "calls", "training"),
    ("service desk", "calls", "quality"),
    ("service desk", "chat logs", "quality"),
    ("service desk", "chat logs", "training"),
    ("voice team", "transcripts", "training"),
    ("service desk", "complaints", "statistics"),
    ("legal", "complaints", "handling"),
    ("voice team", "street names", "routing"),
    ("voice team", "test voices", "training"),
]

# The models of the city, with the datasets each one was trained on.
MODELS = {
    "CityVoice 1": {"calls", "street names"},
    "CityVoice 2": {"calls", "transcripts", "street names"},
    "router": {"chat logs", "street names"},
    "summarizer": {"complaints", "transcripts"},
    "voice check": {"test voices"},
}

NAMES = list(DATASETS)   # the datasets, in the order of the inventory


def overdue(datasets, today):
    found = []
    for name, entry in datasets.items():
        if today - entry["collected"] > entry["keep"]:
            found.append(name)
    return found


def misuses(uses, datasets):
    found = []
    for team, name, purpose in uses:
        entry = datasets[name]
        if team not in entry["teams"] or purpose not in entry["purposes"]:
            found.append((team, name, purpose))
    return found


def affected(models, removed):
    found = set()
    for model, data in models.items():
        if len(data & removed) > 0:
            found.add(model)
    return found


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up inventory."""
    late = overdue(DATASETS, TODAY)
    return {
        "datasets": len(DATASETS),
        "personal": [n for n, e in DATASETS.items() if e["personal"]],
        "ages": {n: TODAY - e["collected"] for n, e in DATASETS.items()},
        "overdue": late,
        "overdue_1200": overdue(DATASETS, 1200),
        "misuses": misuses(USES, DATASETS),
        "affected": sorted(affected(MODELS, set(late))),
        "affected_calls": sorted(affected(MODELS, {"calls"})),
        "uses": len(USES),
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
        "title": "Six datasets and their retention periods",
        "caption": "Each bar: from collection to the end of the retention period",
        "today": "today: day 900",
        "late": "kept too long",
        "axis": "days since the start of CityVoice",
        "note": "Inventory made up by the course",
        "alt": "A bar for each of the six datasets of the city, from the day it was collected to the end of its "
               "retention period, and an upright line for today, day 900. Calls (day 100, 365 days), chat logs (day "
               "700, 90 days) and test voices (day 800, 30 days) end before today: they are kept too long. "
               "Transcripts, complaints and street names are still within their periods.",
    },
    "nl": {
        "title": "Zes datasets met een bewaartermijn",
        "caption": "Elke balk: van verzamelen tot het eind van de bewaartermijn",
        "today": "vandaag: dag 900",
        "late": "te lang bewaard",
        "axis": "dagen sinds de start van CityVoice",
        "note": "Inventaris verzonnen door de course",
        "alt": "Een balk voor elk van de zes datasets van de stad, van de dag van verzamelen tot het eind van de "
               "bewaartermijn, en een verticale lijn voor vandaag, dag 900. Calls (dag 100, 365 dagen), chat logs "
               "(dag 700, 90 dagen) en test voices (dag 800, 30 dagen) eindigen eerder: deze datasets zijn te lang "
               "bewaard. Transcripts, complaints en street names zitten nog binnen de termijn.",
    },
}

_TX, _TW, _TDAYS = 92.0, 160.0, 1200   # the track of each row: its left side, its width, and the days it shows


def _dx(day: float) -> float:
    """The x of a day on the track; days past the end of the track sit at its end."""
    return _TX + _TW * max(0.0, min(day, _TDAYS)) / _TDAYS


def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", width: float = 1.2) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill};stroke:{stroke};stroke-width:{width}"/>'


def _timeline(parts: list, y0: float, row: float, ink: str, ink2: str, ink3: str) -> float:
    """The bars of the six datasets, from collection to the end of the retention period, with today; gives the y
    under the last row."""
    for r, (name, entry) in enumerate(DATASETS.items()):
        cy = y0 + r * row + 6
        end = entry["collected"] + entry["keep"]
        parts += [_t(8, cy + 3, name, 9, 500, ink2), _line(_TX, cy, _TX + _TW, cy, ink3, 0.6, "1 2"),
                  _rect(_dx(entry["collected"]), cy - 4, _dx(end) - _dx(entry["collected"]), 8, "var(--ea-inset)",
                        ink2, rx=2),
                  _circle(_dx(entry["collected"]), cy, 2.6, ink)]
        if end < TODAY:
            parts.append(_line(_dx(end), cy, _dx(TODAY), cy, ink, 1.4, "2 2"))
    bottom = y0 + len(DATASETS) * row
    parts.append(_line(_dx(TODAY), y0 - 4, _dx(TODAY), bottom, ink, 1, "3 2"))
    for day in (0, 300, 600, 900, 1200):
        parts += [_line(_dx(day), bottom + 1, _dx(day), bottom + 4, ink3, 1),
                  _t(_dx(day), bottom + 13, str(day), 8, 500, ink2, "middle")]
    return bottom


def idea_picture(lang: str) -> str:
    """A bar for each dataset of the inventory, from the day it was collected to the end of its retention period, an
    upright line for today, and a dashed line where a dataset is kept too long. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2),
             _t(_dx(TODAY), 46, w["today"], 8.5, 700, ink, "middle")]
    y0, row = 54.0, 17.0
    bottom = _timeline(parts, y0, row, ink, ink2, ink3)
    for r, (name, entry) in enumerate(DATASETS.items()):
        if entry["collected"] + entry["keep"] < TODAY:
            parts.append(_t(322, y0 + r * row + 9, w["late"], 8.5, 700, ink, "end"))
    parts += [_t(_TX + _TW / 2, bottom + 25, w["axis"], 8, 500, ink2, "middle"),
              _t(8, bottom + 41, w["note"], 8, 500, ink3)]
    return _svg(bottom + 47, w["alt"], parts)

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
        "overdue": {
            "title": "Your overdue, dataset by dataset",
            "intro": "A bar for each dataset of `C.DATASETS`, from collection to the end of its retention period, the "
                     "line of today (day 900), and a filled cell when your `overdue(C.DATASETS, 900)` gives the "
                     "dataset. A dashed outline: what the course gives, where yours differs.",
            "none": "Here come the rows, once `overdue(datasets, today)` gives back a list of names.",
            "right": "Right: calls, chat logs and test voices are kept longer than their retention periods. The calls "
                     "are 800 days old and may stay 365 days; the test voices may stay 30 days, and are 100 days old.",
            "within": "Your list holds the datasets that are still within their retention periods. Which way round "
                      "does the comparison go?",
            "everything": "Your list holds every dataset. Does your condition compare the age of the data with its "
                          "retention period?",
            "empty": "Your list is empty, but three datasets are kept too long. Does your condition compare the age "
                     "of each dataset, today minus the day it was collected, with its retention period?",
            "today": "Your list also holds the transcripts, which are 500 days old and may stay 730. Does your "
                     "function compare the retention period with today, or with the age of the data?",
            "since": "Your list misses the calls, which are 800 days old. Does your function compare the retention "
                     "period with the day the data was collected, or with its age?",
            "off": "The rows with a dashed outline differ from what the course gives: the datasets whose age, today "
                   "minus the day they were collected, is more than their retention period.",
            "elsewhere": "Right for this inventory on day 900, but not for the other cases of the check. What does "
                         "your function give on another day, or for a dataset exactly as old as its retention "
                         "period?",
            "heads": ["your list"],
            "extra": "not datasets of C.DATASETS: {names}",
            "count": "right for {n} of 6 datasets",
        },
        "misuses": {
            "title": "Your misuses, use by use",
            "intro": "A row for each use in `C.USES`: the team, the dataset and the purpose; whether the dataset "
                     "allows the team and the purpose; and a filled cell when your `misuses(C.USES, C.DATASETS)` "
                     "gives the use. A dashed outline: what the course gives, where yours differs.",
            "none": "Here come the rows, once `misuses(uses, datasets)` gives back a list of uses.",
            "right": "Right: two uses break purpose limitation. The service desk trains on chat logs that were "
                     "collected for quality, and the voice team trains on test voices that staff read for testing "
                     "only.",
            "allowed": "Your list holds the uses that are allowed. Which uses should it hold instead?",
            "empty": "Your list is empty, but two uses are for a purpose the dataset was not collected for. Does your "
                     "condition look at the purposes, and is one breach enough?",
            "everything": "Your list holds every use. Does your condition look at the teams and the purposes of the "
                          "dataset?",
            "off": "The rows with a dashed outline differ from what the course gives: the uses by a team the dataset "
                   "does not list, or for a purpose it does not list.",
            "elsewhere": "Right for these nine uses, in which every team may use its dataset, but not for the other "
                         "cases of the check. What about a team that may not use the dataset at all?",
            "heads": ["team", "data", "purpose", "team", "purpose", "yours"],
            "group": "allowed?",
            "extra": "not uses of C.USES: {names}",
            "count": "right for {n} of 9 uses",
        },
        "affected": {
            "title": "Your affected, model by model",
            "intro": "A row for each model in `C.MODELS` and a column for each dataset: a dot where the model was "
                     "trained on the dataset. The shaded columns are the three datasets kept too long, which the city "
                     "removes; a filled cell when your `affected(C.MODELS, removed)` gives the model. A dashed "
                     "outline: what the course gives, where yours differs.",
            "none": "Here come the rows, once `affected(models, removed)` gives back a set of model names.",
            "right": "Right: four of the five models were trained on data the city removes, so they have to be "
                     "trained again or deleted as well. Only the summarizer stays, with complaints and transcripts.",
            "remaining": "Your set holds the models with data that stays. Which models were trained on a removed "
                         "dataset?",
            "unaffected": "Your set holds the models that use none of the removed datasets. Which way round does the "
                          "comparison go?",
            "everything": "Your set holds every model. Does your condition look at the datasets a model shares with "
                          "`removed`?",
            "empty": "Your set is empty, but four models were trained on removed data. Does your condition look at "
                     "what `data` and `removed` have in common?",
            "off": "The rows with a dashed outline differ from what the course gives: the models that share at least "
                   "one dataset with `removed`.",
            "elsewhere": "Right for these three removed datasets, but not for the other cases of the check. What about "
                         "a model trained on two of the removed datasets?",
            "legend": "shaded: removed, the three datasets kept too long",
            "heads": ["yours"],
            "extra": "not models of C.MODELS: {names}",
            "count": "right for {n} of 5 models",
        },
        "yours": {"overdue": "your overdue", "misuses": "your misuses", "affected": "your affected"},
        "alt": {"overdue": "Your overdue for the datasets of the city: {rows}.",
                "misuses": "Your misuses for the uses of the city: {rows}.",
                "affected": "Your affected for the models of the city: {rows}."},
    },
    "nl": {
        "overdue": {
            "title": "Je overdue, dataset voor dataset",
            "intro": "Een balk voor elke dataset van `C.DATASETS`, van verzamelen tot het eind van de bewaartermijn, "
                     "de lijn van vandaag (dag 900), en een gevuld vakje als je `overdue(C.DATASETS, 900)` de dataset "
                     "geeft. Een streepjesrand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier komen de rijen, zodra `overdue(datasets, today)` een lijst met namen teruggeeft.",
            "right": "Goed: calls, chat logs en test voices zijn langer bewaard dan de bewaartermijn. De calls zijn "
                     "800 dagen oud en mogen 365 dagen blijven; de test voices mogen 30 dagen blijven, en zijn 100 "
                     "dagen oud.",
            "within": "Je lijst bevat de datasets binnen de bewaartermijn. Welke kant op gaat de vergelijking?",
            "everything": "Je lijst bevat elke dataset. Vergelijkt je voorwaarde de leeftijd van de data met de "
                          "bewaartermijn?",
            "empty": "Je lijst is leeg, maar drie datasets zijn te lang bewaard. Vergelijkt je voorwaarde de leeftijd "
                     "van elke dataset, vandaag min de dag van verzamelen, met de bewaartermijn?",
            "today": "Je lijst bevat ook de transcripts, 500 dagen oud met een termijn van 730 dagen. Vergelijkt je "
                     "functie de bewaartermijn met vandaag, of met de leeftijd van de data?",
            "since": "Je lijst mist de calls, 800 dagen oud. Vergelijkt je functie de bewaartermijn met de dag van "
                     "verzamelen, of met de leeftijd van de data?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: de datasets met een leeftijd, "
                   "vandaag min de dag van verzamelen, boven de bewaartermijn.",
            "elsewhere": "Goed voor deze inventaris op dag 900, maar niet voor de andere gevallen van de check. Wat "
                         "geeft je functie op een andere dag, of voor een dataset precies zo oud als de "
                         "bewaartermijn?",
            "heads": ["jouw lijst"],
            "extra": "geen datasets van C.DATASETS: {names}",
            "count": "goed voor {n} van de 6 datasets",
        },
        "misuses": {
            "title": "Je misuses, gebruik voor gebruik",
            "intro": "Een rij voor elk gebruik in `C.USES`: het team, de dataset en het doel; of de dataset het team "
                     "en het doel toestaat; en een gevuld vakje als je `misuses(C.USES, C.DATASETS)` het gebruik "
                     "geeft. Een streepjesrand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier komen de rijen, zodra `misuses(uses, datasets)` een lijst met gebruiken teruggeeft.",
            "right": "Goed: twee gebruiken breken de doelbinding. De service desk traint op chat logs, verzameld voor "
                     "de kwaliteit, en het voice team traint op test voices, door medewerkers voorgelezen voor tests "
                     "en niets anders.",
            "allowed": "Je lijst bevat de toegestane gebruiken. Welke gebruiken horen er wel in?",
            "empty": "Je lijst is leeg, terwijl twee gebruiken een doel buiten de doelen van de dataset hebben. Kijkt je "
                     "voorwaarde naar de doelen, en is één overtreding genoeg?",
            "everything": "Je lijst bevat elk gebruik. Kijkt je voorwaarde naar de teams en de doelen van de "
                          "dataset?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: het gebruik door een team "
                   "buiten de teams van de dataset, of voor een doel buiten de doelen van de dataset.",
            "elsewhere": "Goed voor deze negen gebruiken, met voor elk team toegang tot de eigen dataset, maar niet "
                         "voor de andere gevallen van de check. Hoe zit het met een team zonder toegang tot de "
                         "dataset?",
            "heads": ["team", "data", "doel", "team", "doel", "jouw"],
            "group": "toegestaan?",
            "extra": "geen gebruiken van C.USES: {names}",
            "count": "goed voor {n} van de 9 gebruiken",
        },
        "affected": {
            "title": "Je affected, model voor model",
            "intro": "Een rij voor elk model in `C.MODELS` en een kolom voor elke dataset: een stip waar het model op "
                     "de dataset getraind is. De gearceerde kolommen zijn de drie te lang bewaarde datasets, en de "
                     "stad haalt deze datasets weg; een gevuld vakje als je `affected(C.MODELS, removed)` het model "
                     "geeft. Een streepjesrand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier komen de rijen, zodra `affected(models, removed)` een set met modelnamen teruggeeft.",
            "right": "Goed: vier van de vijf modellen zijn getraind op weggehaalde data, en moeten ook opnieuw "
                     "getraind of verwijderd worden. Alleen de summarizer blijft, met complaints en transcripts.",
            "remaining": "Je set bevat de modellen met data om te houden. Welke modellen zijn getraind op een "
                         "weggehaalde dataset?",
            "unaffected": "Je set bevat de modellen zonder een weggehaalde dataset. Welke kant op gaat de "
                          "vergelijking?",
            "everything": "Je set bevat elk model. Kijkt je voorwaarde naar de datasets van een model in `removed`?",
            "empty": "Je set is leeg, maar vier modellen zijn getraind op weggehaalde data. Kijkt je voorwaarde naar "
                     "wat `data` en `removed` gemeen hebben?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: de modellen met minstens één "
                   "dataset uit `removed`.",
            "elsewhere": "Goed voor deze drie weggehaalde datasets, maar niet voor de andere gevallen van de check. "
                         "Hoe zit het met een model getraind op twee weggehaalde datasets?",
            "legend": "gearceerd: weggehaald, de drie te lang bewaarde datasets",
            "heads": ["jouw"],
            "extra": "geen modellen van C.MODELS: {names}",
            "count": "goed voor {n} van de 5 modellen",
        },
        "yours": {"overdue": "jouw overdue", "misuses": "jouw misuses", "affected": "jouw affected"},
        "alt": {"overdue": "Je overdue voor de datasets van de stad: {rows}.",
                "misuses": "Je misuses voor het gebruik in de stad: {rows}.",
                "affected": "Je affected voor de modellen van de stad: {rows}."},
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


def overdue_picture(seen) -> str:
    """The bars of the six datasets with today, and a cell for each dataset the learner's overdue gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["overdue"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(DATASETS), TODAY))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(overdue(DATASETS, TODAY))
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    parts = [_t(_CX + 13, 40, w["heads"][0], 8, 700, ink2, "middle"),
             _t(_dx(TODAY), 40, IDEA_TEXT[lang]["today"], 8, 700, ink, "middle")]
    y0, row = 48.0, 17.0
    bottom = _timeline(parts, y0, row, ink, ink2, ink3)
    right_ = 0
    for r, name in enumerate(NAMES):
        good = (name in mine) == (name in want)
        right_ += good
        parts += _cell(_CX, y0 + r * row + 1, name in mine, good)
    height = _foot(w, parts, bottom + 22, right_, off, sorted(mine - set(NAMES)))
    if off:
        within = {n for n, e in DATASETS.items() if TODAY - e["collected"] < e["keep"]}
        if mine == within:
            key = "within"
        elif mine >= set(NAMES):
            key = "everything"
        elif not mine:
            key = "empty"
        elif mine == {n for n, e in DATASETS.items() if TODAY > e["keep"]}:
            key = "today"
        elif mine == {n for n, e in DATASETS.items() if e["collected"] > e["keep"]}:
            key = "since"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, overdue):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("overdue", lang, parts, height, off, [n for n in NAMES if n in mine], note)


_MCOLS = (8.0, 80.0, 148.0, 206.0, 240.0)   # the columns of misuses: team, dataset, purpose, team allowed, purpose


def misuses_picture(seen) -> str:
    """A row for each use of C.USES, with whether its dataset allows the team and the purpose, and a cell for each
    use the learner's misuses gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["misuses"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(list(USES), copy.deepcopy(DATASETS)))) if fn else None
    if got is None or any(not isinstance(x, tuple) for x in got):
        return _none(w)
    mine, want = set(got), set(misuses(USES, DATASETS))
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    heads = w["heads"]
    parts = [_t((_MCOLS[3] + _MCOLS[4] + 26) / 2, 28, w["group"], 8, 700, ink2, "middle")]
    for k, head in enumerate(heads[:3]):
        parts.append(_t(_MCOLS[k], 40, head, 8, 700, ink2))
    for x, head in zip((_MCOLS[3], _MCOLS[4], _CX), heads[3:]):
        parts.append(_t(x + 13, 40, head, 8, 700, ink2, "middle"))
    y0, row = 46.0, 16.0
    right_ = 0
    for r, use in enumerate(USES):
        team, name, purpose = use
        y = y0 + r * row
        entry = DATASETS[name]
        good = (use in mine) == (use in want)
        right_ += good
        parts += [_t(_MCOLS[0], y + 8.5, team, 8.5, 500, ink2), _t(_MCOLS[1], y + 8.5, name, 8.5, 500, ink2),
                  _t(_MCOLS[2], y + 8.5, purpose, 8.5, 500, ink2)]
        parts += _mark(_MCOLS[3], y, team in entry["teams"]) + _mark(_MCOLS[4], y, purpose in entry["purposes"])
        parts += _cell(_CX, y, use in mine, good)
    height = _foot(w, parts, y0 + len(USES) * row + 6, right_, off, sorted(mine - set(USES)))
    if off:
        allowed = {u for u in USES if u not in want}
        if mine == allowed:
            key = "allowed"
        elif not mine:
            key = "empty"
        elif mine >= set(USES):
            key = "everything"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, misuses):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("misuses", lang, parts, height, off, [f"{t} / {n} / {p}" for t, n, p in USES if (t, n, p) in mine],
                   note)


_AX0, _ASTEP = 96.0, 31.0   # the columns of affected: the first dataset, and the step between datasets


def affected_picture(seen) -> str:
    """A row for each model and a column for each dataset, with the three overdue datasets shaded as removed, and a
    cell for each model the learner's affected gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["affected"]
    removed = set(overdue(DATASETS, TODAY))
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(MODELS), set(removed)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), affected(MODELS, removed)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    y0, row = 56.0, 16.0
    bottom = y0 + len(MODELS) * row
    parts = []
    for k, name in enumerate(NAMES):
        x = _AX0 + k * _ASTEP
        if name in removed:
            parts.append(_rect(x - 1, y0 - 4, 28, bottom - y0 + 4, "var(--ea-inset)", rx=2))
        parts.append(_t(x + 13, 36 + 10 * (k % 2), name, 8, 700 if name in removed else 500,
                        ink if name in removed else ink2, "middle"))
    parts.append(_t(_CX + 13, 46, w["heads"][0], 8, 700, ink2, "middle"))
    right_ = 0
    for r, (model, data) in enumerate(MODELS.items()):
        y = y0 + r * row
        good = (model in mine) == (model in want)
        right_ += good
        parts.append(_t(8, y + 8.5, model, 8.5, 500, ink2))
        for k, name in enumerate(NAMES):
            if name in data:
                parts.append(f'<circle cx="{_AX0 + k * _ASTEP + 13:.1f}" cy="{y + 5:.1f}" r="3" '
                             f'style="fill:{ink2}"/>')
        parts += _cell(_CX, y, model in mine, good)
    parts.append(_t(8, bottom + 10, w["legend"], 8, 500, ink2))
    height = _foot(w, parts, bottom + 18, right_, off, sorted(mine - set(MODELS)))
    if off:
        if mine == {m for m, d in MODELS.items() if d - removed}:
            key = "remaining"
        elif mine == {m for m, d in MODELS.items() if not d & removed}:
            key = "unaffected"
        elif mine >= set(MODELS):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, affected):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("affected", lang, parts, height, off, [m for m in MODELS if m in mine], note)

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
    """A list or dict of the lesson's, written in the check's messages by its name, such as C.DATASETS; the learner's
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


_DATASETS = Named(DATASETS, "C.DATASETS")
_USES = Named(USES, "C.USES")
_MODELS = Named(MODELS, "C.MODELS")
_PHOTOS = _named({"photos": {"teams": {"ads"}, "purposes": {"marketing"}}})


# exercise 1: overdue, the datasets kept longer than their retention periods
def _ov(fill: str) -> str:
    return ("def overdue(datasets, today):\n    found = []\n    for name, entry in datasets.items():\n"
            f"        if {fill}:\n            found.append(name)\n    return found\n")


_OV_START = _ov("...")
_OV = _ov('today - entry["collected"] > entry["keep"]')
_OV_EQUAL = _ov('today - entry["collected"] >= entry["keep"]')
_OV_WITHIN = _ov('today - entry["collected"] < entry["keep"]')
_OV_TODAY = _ov('today > entry["keep"]')
_OV_SINCE = _ov('entry["collected"] > entry["keep"]')
_OV_TEXT = _ov('"today - entry[\'collected\'] > entry[\'keep\']"')
_OV_DATASETS = _ov('today - datasets["collected"] > datasets["keep"]')
_OV_QUOTES = _ov("today - entry[collected] > entry[keep]")
_OV_NAME = _ov('today - name["collected"] > name["keep"]')


# exercise 2: misuses, the uses by a team or for a purpose that the dataset does not allow
def _mu(fill: str) -> str:
    return ("def misuses(uses, datasets):\n    found = []\n    for team, name, purpose in uses:\n"
            f"        entry = datasets[name]\n        if {fill}:\n            found.append((team, name, purpose))\n"
            "    return found\n")


_MU_START = _mu("...")
_MU = _mu('team not in entry["teams"] or purpose not in entry["purposes"]')
_MU_PURPOSE = _mu('purpose not in entry["purposes"]')
_MU_BOTH = _mu('team not in entry["teams"] and purpose not in entry["purposes"]')
_MU_ALLOWED = _mu('team in entry["teams"] and purpose in entry["purposes"]')
_MU_TEAM = _mu('team not in entry["teams"]')
_MU_TEXT = _mu('"team not in entry[\'teams\'] or purpose not in entry[\'purposes\']"')
_MU_KEY = _mu('team not in entry["team"] or purpose not in entry["purpose"]')
_MU_QUOTES = _mu("team not in entry[teams] or purpose not in entry[purposes]")


# exercise 3: affected, the models trained on at least one removed dataset
def _af(fill: str) -> str:
    return ("def affected(models, removed):\n    found = set()\n    for model, data in models.items():\n"
            f"        if {fill}:\n            found.add(model)\n    return found\n")


_AF_START = _af("...")
_AF = _af("len(data & removed) > 0")
_AF_ONE = _af("len(data & removed) == 1")
_AF_REMAINING = _af("len(data - removed) > 0")
_AF_EVERYTHING = _af("len(data | removed) > 0")
_AF_UNAFFECTED = _af("len(data & removed) == 0")
_AF_AND = _af("data and removed")
_AF_TEXT = _af('"len(data & removed) > 0"')
_AF_MODEL = _af("len(model & removed) > 0")
_AF_MODELS = _af("len(models & removed) > 0")

# The visible cases of overdue have no dataset exactly as old as its retention period, so that a function with >=
# gives the same; the hidden cases hold such a dataset, the transcripts on day 1130 among them. The visible cases of
# misuses have only uses for a purpose the dataset does not list, so that a function that checks the purposes alone
# gives the same; in the hidden cases, teams use datasets they may not use. The visible cases of affected remove one
# dataset, so that a function that asks for exactly one removed dataset gives the same; in the hidden cases, the
# second CityVoice was trained on two removed datasets.


def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a key the dict does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a key that misses its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and any(f"'{name}'" in str(e) for name in names)
    return test


def _string_index(e: BaseException) -> bool:
    """A TypeError from a piece of text used as a dict, such as name["collected"]."""
    return isinstance(e, TypeError) and "string indices must be integers" in str(e)


def _and_error(kind: str):
    """A test on a TypeError from & between a `kind` and a set."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and f"for &: '{kind}' and 'set'" in str(e)
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "overdue": FunctionBox(
        name="overdue",
        function="overdue",
        start=_OV_START,
        solution=_OV,
        visible=[(_DATASETS, 900),
                 (_named({"forms": {"collected": 0, "keep": 30}, "photos": {"collected": 50, "keep": 365}}), 100)],
        hidden=[(_named({"forms": {"collected": 10, "keep": 90}}), 100), (_DATASETS, 1200), (_DATASETS, 1130),
                (_named({}), 900), (_named({"logs": {"collected": 300, "keep": 60}, "maps": {"collected": 0,
                                                                                           "keep": 1000}}), 400)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=overdue_picture,
        mistakes=[
            Mistake("within", wrong=_OV_WITHIN,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the datasets that are still "
                       "within their retention periods. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de datasets binnen de "
                       "bewaartermijn. Welke kant op gaat de vergelijking?"),
            Mistake("today", wrong=_OV_TODAY,
                    en="`{call}` gives {got}, and it should give {want}: your function compares the retention period "
                       "with `today`, the number of days since the start. How old is a dataset on `today`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt de bewaartermijn met "
                       "`today`, het aantal dagen sinds de start. Hoe oud is een dataset op `today`?"),
            Mistake("since", wrong=_OV_SINCE,
                    en="`{call}` gives {got}, and it should give {want}: your function compares the retention period "
                       "with the day the data was collected. How many days have passed since then?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt de bewaartermijn met de "
                       "dag van verzamelen. Hoeveel dagen zijn er sinds de dag van verzamelen voorbij?"),
            Mistake("text", wrong=_OV_TEXT,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of "
                       "text, and Python takes any text that is not empty as true. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk "
                       "tekst, en Python ziet elke tekst met inhoud als waar. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("datasets", error=_key_error(("collected", "keep")),
                    en="With `{call}`, your function stops with a `KeyError`: `datasets` holds a dict for each "
                       "dataset, by name, and has no key `\"collected\"` of its own. Which name in the `for` holds "
                       "the dict of one dataset?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `datasets` bevat een dict voor elke dataset, "
                       "op naam, en heeft zelf geen key `\"collected\"`. Welke naam in de `for` bevat de dict van één "
                       "dataset?"),
            Mistake("quotes", error=_name_error(("collected", "keep")),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `collected` is a name, "
                       "and your function has no such name. How do you write a key that is a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `collected` een "
                       "naam, en je functie kent deze naam niet. Hoe schrijf je een key van tekst?"),
            Mistake("name", error=_string_index,
                    en="With `{call}`, your function stops with a `TypeError`: `name` is the name of a dataset, a "
                       "piece of text, not its dict. Which name in the `for` holds the dict of one dataset?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `name` is de naam van een dataset, een "
                       "stuk tekst, niet de dict van de dataset. Welke naam in de `for` bevat de dict van één "
                       "dataset?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the age of the dataset, `today` minus "
                            "`entry[\"collected\"]`, is more than `entry[\"keep\"]`.",
                      "nl": "Vervang de `...` door een voorwaarde: de leeftijd van de dataset, `today` min "
                            "`entry[\"collected\"]`, is meer dan `entry[\"keep\"]`."},
            "arguments": _args_text("datasets, today", {"en": "a dict of datasets and the number of a day",
                                                        "nl": "een dict met datasets en het nummer van een dag"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "dataset whose age, `today` minus the day it was collected, is more than its retention "
                            "period?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke dataset met "
                            "een leeftijd, `today` min de dag van verzamelen, boven de bewaartermijn?"},
            "almost": {"en": "Right for the cases the check shows first, in which no dataset is exactly as old as its "
                             "retention period. But `{call}` gives {got}, and it should give {want}. May a dataset "
                             "stay on the last day of its retention period?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder dataset precies zo oud "
                             "als de bewaartermijn. Maar `{call}` geeft {got}, en het moet {want} zijn. Mag een "
                             "dataset blijven op de laatste dag van de bewaartermijn?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which overdue dataset holds no personal data "
                              "about residents?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke te lang bewaarde dataset bevat geen "
                              "persoonsgegevens van inwoners?"},
        },
    ),
    "misuses": FunctionBox(
        name="misuses",
        function="misuses",
        start=_MU_START,
        solution=_MU,
        visible=[(_USES, _DATASETS), (_named([("ads", "photos", "marketing"), ("ads", "photos", "research")]), _PHOTOS)],
        hidden=[(_named([("marketing", "calls", "quality"), ("voice team", "chat logs", "quality")]), _DATASETS),
                (_named([]), _DATASETS),
                (_named([("ads", "photos", "research"), ("sales", "photos", "marketing"),
                         ("sales", "photos", "research")]), _PHOTOS),
                (_named([("ads", "photos", "marketing")]), _PHOTOS)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=misuses_picture,
        mistakes=[
            Mistake("both", wrong=_MU_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: with `and`, a use only counts when the team "
                       "and the purpose are both missing from the dataset. Is one of the two not enough?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `and` telt een gebruik alleen als het team "
                       "en het doel allebei ontbreken bij de dataset. Is één van de twee niet genoeg?"),
            Mistake("allowed", wrong=_MU_ALLOWED,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the uses that are allowed. "
                       "Which uses should it hold instead?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de toegestane gebruiken. Welke "
                       "gebruiken horen er wel in?"),
            Mistake("team", wrong=_MU_TEAM,
                    en="`{call}` gives {got}, and it should give {want}: your function only looks at the teams. What "
                       "about a team that uses a dataset for a purpose it was not collected for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie kijkt alleen naar de teams. Hoe zit "
                       "het met een team en een doel buiten de doelen van de dataset?"),
            Mistake("text", wrong=_MU_TEXT,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of "
                       "text, and Python takes any text that is not empty as true. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk "
                       "tekst, en Python ziet elke tekst met inhoud als waar. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("key", error=_key_error(("team", "purpose")),
                    en="With `{call}`, your function stops with a `KeyError`: the dict of a dataset has the keys "
                       "`\"teams\"` and `\"purposes\"`, with an s. Which key holds the teams?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: de dict van een dataset heeft de keys "
                       "`\"teams\"` en `\"purposes\"`, met een s. Welke key bevat de teams?"),
            Mistake("quotes", error=_name_error(("teams", "purposes")),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `teams` is a name, and "
                       "your function has no such name. How do you write a key that is a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `teams` een "
                       "naam, en je functie kent deze naam niet. Hoe schrijf je een key van tekst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `team` is not in `entry[\"teams\"]`, or `purpose` is "
                            "not in `entry[\"purposes\"]`.",
                      "nl": "Vervang de `...` door een voorwaarde: `team` staat niet in `entry[\"teams\"]`, of "
                            "`purpose` staat niet in `entry[\"purposes\"]`."},
            "arguments": _args_text("uses, datasets",
                                    {"en": "a list of uses, each a team, a dataset and a purpose, and a dict of "
                                           "datasets",
                                     "nl": "een lijst met gebruiken, elk een team, een dataset en een doel, en een "
                                           "dict met datasets"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each use "
                            "by a team the dataset does not list, or for a purpose it does not list?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elk gebruik door "
                            "een team buiten de teams van de dataset, of voor een doel buiten de doelen van de "
                            "dataset?"},
            "almost": {"en": "Right for the cases the check shows first, in which every team may use its dataset. But "
                             "`{call}` gives {got}, and it should give {want}. What about a team that may not use the "
                             "dataset at all?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met voor elk team toegang tot "
                             "de eigen dataset. Maar `{call}` geeft {got}, en het moet {want} zijn. Hoe zit het met "
                             "een team zonder toegang tot de dataset?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which team trains on data that was collected "
                              "for testing only?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk team traint op data, verzameld voor "
                              "tests en niets anders?"},
        },
    ),
    "affected": FunctionBox(
        name="affected",
        function="affected",
        start=_AF_START,
        solution=_AF,
        visible=[(_MODELS, _named({"calls"})), (_MODELS, _named({"test voices"}))],
        hidden=[(_MODELS, _named({"calls", "transcripts"})), (_MODELS, _named(set())),
                (_MODELS, _named({"street names"})), (_MODELS, _named({"calls", "chat logs", "test voices"})),
                (_named({}), _named({"calls"})),
                (_named({"draft": set(), "router": {"chat logs", "street names"}}), _named(set()))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=affected_picture,
        mistakes=[
            Mistake("remaining", wrong=_AF_REMAINING,
                    en="`{call}` gives {got}, and it should give {want}: `data - removed` holds the datasets of a "
                       "model that stay. Which sign gives the datasets in both sets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `data - removed` bevat de datasets van een "
                       "model om te houden. Welk teken geeft de datasets in allebei de sets?"),
            Mistake("everything", wrong=_AF_EVERYTHING,
                    en="`{call}` gives {got}, and it should give {want}: `data | removed` holds the datasets in "
                       "either set, so it is never empty for a model with data. Which sign gives the datasets in "
                       "both sets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `data | removed` bevat de datasets uit een van "
                       "beide sets, en blijft zo nooit leeg voor een model met data. Welk teken geeft de datasets in "
                       "allebei de sets?"),
            Mistake("unaffected", wrong=_AF_UNAFFECTED,
                    en="`{call}` gives {got}, and it should give {want}: your set holds the models that use none of "
                       "the removed datasets. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je set bevat de modellen zonder een "
                       "weggehaalde dataset. Welke kant op gaat de vergelijking?"),
            Mistake("and", wrong=_AF_AND,
                    en="`{call}` gives {got}, and it should give {want}: the word `and` asks whether `data` and "
                       "`removed` are both not empty, and it does not look inside them. Which sign gives the "
                       "datasets in both sets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het woord `and` vraagt of `data` en `removed` "
                       "allebei inhoud hebben, zonder in de sets te kijken. Welk teken geeft de datasets in allebei "
                       "de sets?"),
            Mistake("text", wrong=_AF_TEXT,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of "
                       "text, and Python takes any text that is not empty as true. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk "
                       "tekst, en Python ziet elke tekst met inhoud als waar. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("model", error=_and_error("str"),
                    en="With `{call}`, your function stops with a `TypeError`: `model` is the name of a model, a "
                       "piece of text, and `&` works on two sets. Which name in the `for` holds the datasets of the "
                       "model?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `model` is de naam van een model, een stuk "
                       "tekst, en `&` werkt op twee sets. Welke naam in de `for` bevat de datasets van het model?"),
            Mistake("models", error=_and_error("dict"),
                    en="With `{call}`, your function stops with a `TypeError`: `models` is the dict of all models, "
                       "and `&` works on two sets. Which name in the `for` holds the datasets of one model?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `models` is de dict met alle modellen, en "
                       "`&` werkt op twee sets. Welke naam in de `for` bevat de datasets van één model?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `data` and `removed` have at least one dataset in "
                            "common.",
                      "nl": "Vervang de `...` door een voorwaarde: `data` en `removed` hebben minstens één dataset "
                            "gemeen."},
            "arguments": _args_text("models, removed",
                                    {"en": "a dict with the datasets of each model, and a set of removed datasets",
                                     "nl": "een dict met de datasets van elk model, en een set met weggehaalde "
                                           "datasets"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each model "
                            "that shares at least one dataset with `removed`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elk model met "
                            "minstens één dataset uit `removed`?"},
            "almost": {"en": "Right for the cases the check shows first, in which one dataset is removed. But "
                             "`{call}` gives {got}, and it should give {want}. What about a model trained on two of "
                             "the removed datasets?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met één weggehaalde dataset. "
                             "Maar `{call}` geeft {got}, en het moet {want} zijn. Hoe zit het met een model getraind "
                             "op twee weggehaalde datasets?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which model can stay as it is?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk model kan blijven zoals het is?"},
        },
    ),
}

REQUIRED = ["overdue", "misuses", "affected", "everalbum"]

CASES = [
    ("overdue", _OV_START, "empty", None),
    ("overdue", "", "empty", None),
    ("overdue", _OV, "correct", None),
    ("overdue", _ov('entry["collected"] + entry["keep"] < today'), "correct", None),
    ("overdue", _ov('today - entry["collected"] - entry["keep"] > 0'), "correct", None),
    ("overdue", _ov('today - datasets[name]["collected"] > datasets[name]["keep"]'), "correct", None),
    ("overdue", _ov('entry["keep"] < today - entry["collected"]'), "correct", None),
    ("overdue", _OV_EQUAL, "almost", None),
    ("overdue", _OV_WITHIN, "wrong", "within"),
    ("overdue", _OV_TODAY, "wrong", "today"),
    ("overdue", _OV_SINCE, "wrong", "since"),
    ("overdue", _OV_TEXT, "wrong", "text"),
    ("overdue", _ov('today - entry["collected"] > 365'), "wrong", None),
    ("overdue", _OV_DATASETS, "error", "datasets"),
    ("overdue", _OV_QUOTES, "error", "quotes"),
    ("overdue", _OV_NAME, "error", "name"),
    ("overdue", _ov('today - entry["collected"] > entry["keep"])'), "error", None),
    ("overdue", _ov('today - entries["collected"] > entry["keep"]'), "error", None),
    ("overdue", _OV.replace("def overdue(datasets, today):", "def overdue(datasets):"), "error", "arguments"),
    ("overdue", _OV.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("overdue", _OV.replace("return ", "answer = "), "wrong", "no-return"),
    ("overdue", _OV.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("overdue", _OV + "    more = ...\n", "wrong", "dots-left"),
    ("overdue", "x = 1\n", "wrong", "no-function"),
    ("misuses", _MU_START, "empty", None),
    ("misuses", "", "empty", None),
    ("misuses", _MU, "correct", None),
    ("misuses", _mu('purpose not in entry["purposes"] or team not in entry["teams"]'), "correct", None),
    ("misuses", _mu('not (team in entry["teams"] and purpose in entry["purposes"])'), "correct", None),
    ("misuses", _mu('team not in datasets[name]["teams"] or purpose not in datasets[name]["purposes"]'), "correct",
     None),
    ("misuses", _MU_PURPOSE, "almost", None),
    ("misuses", _MU_BOTH, "wrong", "both"),
    ("misuses", _MU_ALLOWED, "wrong", "allowed"),
    ("misuses", _MU_TEAM, "wrong", "team"),
    ("misuses", _MU_TEXT, "wrong", "text"),
    ("misuses", _mu('purpose != "quality"'), "wrong", None),
    ("misuses", _MU_KEY, "error", "key"),
    ("misuses", _MU_QUOTES, "error", "quotes"),
    ("misuses", _mu('team not in entry["teams"] or purpose not in entry["purposes"])'), "error", None),
    ("misuses", _mu('team not in entri["teams"] or purpose not in entry["purposes"]'), "error", None),
    ("misuses", _MU.replace("def misuses(uses, datasets):", "def misuses(uses):"), "error", "arguments"),
    ("misuses", _MU.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("misuses", _MU.replace("return ", "answer = "), "wrong", "no-return"),
    ("misuses", _MU.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("misuses", _MU + "    more = ...\n", "wrong", "dots-left"),
    ("misuses", "x = 1\n", "wrong", "no-function"),
    ("affected", _AF_START, "empty", None),
    ("affected", "", "empty", None),
    ("affected", _AF, "correct", None),
    ("affected", _af("data & removed"), "correct", None),
    ("affected", _af("len(removed & data) >= 1"), "correct", None),
    ("affected", _af("not data.isdisjoint(removed)"), "correct", None),
    ("affected", _af("len(data & removed) != 0"), "correct", None),
    ("affected", _AF_ONE, "almost", None),
    ("affected", _AF_REMAINING, "wrong", "remaining"),
    ("affected", _AF_EVERYTHING, "wrong", "everything"),
    ("affected", _AF_UNAFFECTED, "wrong", "unaffected"),
    ("affected", _AF_AND, "wrong", "and"),
    ("affected", _AF_TEXT, "wrong", "text"),
    ("affected", _af('"calls" in data'), "wrong", None),
    ("affected", _AF_MODEL, "error", "model"),
    ("affected", _AF_MODELS, "error", "models"),
    ("affected", _af("len(data & removed) > 0)"), "error", None),
    ("affected", _af("len(dat & removed) > 0"), "error", None),
    ("affected", _AF.replace("def affected(models, removed):", "def affected(models):"), "error", "arguments"),
    ("affected", _AF.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("affected", _AF.replace("return ", "answer = "), "wrong", "no-return"),
    ("affected", _AF.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("affected", _AF + "    more = ...\n", "wrong", "dots-left"),
    ("affected", "x = 1\n", "wrong", "no-function"),
]
