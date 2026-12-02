"""Checks of the lesson law-copyright-lawsuits: open_claims gives the claims in a table of AI copyright lawsuits that no
court has ruled on yet; decided counts the claims with a ruling per group, such as per country; share_won gives per
group the share of the ruled claims that the rightholders won.

Sources, read on 2 December 2026. This lesson is not legal advice, and the rulings can still change on appeal.
- GEMA v. OpenAI, Regional Court of Munich I (Landgericht München I), judgment of 11 November 2025, case 42 O 14139/24,
  as summarized by Taylor Wessing, CMS and IRIS Merlin of the European Audiovisual Observatory; the course did not read
  the judgment itself. GEMA, the German collecting society for music rights, sued two companies of the OpenAI group
  over nine song lyrics, among them "Atemlos" and "Über den Wolken", in ChatGPT's models 4 and 4o. Taylor Wessing:
  "The decisive factor is that the song lyrics that served as training data are reproducibly contained in the model"
  and "The court held that reproduction within the models is not covered by the TDM exception in § 44b UrhG." The
  outputs that gave the lyrics infringed too, and the court held OpenAI responsible, not the users, since simple prompts
  were enough. IRIS Merlin: "OpenAI was therefore ordered to refrain from reproducing the nine song lyrics at issue, both
  in the model and in outputs.", with information and damages; the judgment was not final, and an appeal was very
  likely. The course found no later ruling.
- Getty Images v. Stability AI, [2025] EWHC 2863 (Ch), High Court of England and Wales, Mrs Justice Joanna Smith DBE,
  handed down on 4 November 2025 (the judgment read up to paragraph 146, and the summaries of IRIS Merlin, AIPPI and
  Bryan Cave Leighton Paisner). Paragraph 2: Getty "abandoned various aspects of their claim, thereby narrowing the
  issues to be determined by the court"; paragraph 9: the claims about training and about the outputs were abandoned.
  BCLP (17 November 2026): Getty dropped the training claim because "the alleged copying of its images took place in
  the US and so the UK court did not have jurisdiction". What was left, secondary infringement by importing the model
  into the UK, failed: as IRIS Merlin quotes paragraph 600, "the model weights are not themselves an infringing copy and
  they do not store an infringing copy." Getty won a limited part of its trade mark claim, over watermarks in some
  generated images. Getty got permission to appeal on secondary infringement; the Court of Appeal heard it in November
  2026, and BCLP expects the judgment "sometime in spring/summer 2027".
- Kneschke v. LAION, as summarized by Bird & Bird, heise and DLA Piper; the course did not read the judgments. A stock
  photographer sued LAION, a non-profit in Hamburg that builds open datasets of images and their descriptions, over one
  photo that LAION downloaded in 2021 to check whether the image and its description matched. Regional Court of Hamburg,
  27 September 2024, case 310 O 227/23: claim dismissed under the exception for scientific research. Higher Regional
  Court of Hamburg, 10 December 2025, case 5 U 104/24: appeal rejected; the research exception applied, and the
  exception for text and data mining too, since "a reservation of rights expressed in natural language was insufficient
  to meet the standard of machine-readability" (Bird & Bird) for that download. The court allowed a further appeal to
  the Federal Court of Justice; the course did not find whether one was filed.
- Thomson Reuters v. ROSS Intelligence, as reported by Haynes Boone, LawNext and Authors Alliance. Thomson Reuters, the
  owner of the legal research service Westlaw, sued ROSS in 2020. ROSS built a search tool that answered questions in
  plain language with passages from court opinions; to train it, a contractor wrote about 25,000 memos with questions
  based on Westlaw's headnotes. District of Delaware, Judge Stephanos Bibas, 11 February 2025: partial summary judgment
  for Thomson Reuters on 2,243 headnotes, which are original enough, and fair use rejected. Court of Appeals for the
  Third Circuit, decision of 29 September 2026, first under seal: affirmed. LawNext quotes the court, which called it "no
  more than an ordinary copyright case", and "ROSS's AI was not a generative AI, meaning it would not create any
  new expression;", and Authors Alliance: "the evidence shows that the market for licensing headnotes as text to train
  AI is rapidly developing,". ROSS said it would ask for a rehearing.
- The New York Times v. Microsoft and OpenAI, No. 23-cv-11195, United States District Court for the Southern District
  of New York, Judge Sidney H. Stein: the opinion of 4 April 2025 on the motions to dismiss (read in part). "On
  December 27, 2023, The Times filed its complaint against Microsoft and OpenAI"; the Times holds "more than 10 million
  registered, copyrighted works", and the claims are about copying the articles to train the models and about outputs
  that reproduce large parts of them. The court let the claims of direct infringement go forward, and dismissed some
  others. The case tracker of AI Vortex (updated 20 November 2026) says the case is part of "In re OpenAI, Inc.
  Copyright Infringement Litigation" (MDL No. 3143) and: "No court has ruled on fair use in the New York Times case
  against OpenAI and Microsoft." The course found no ruling on it up to 2 December 2026.

CLAIMS holds one row per claim of these five cases, as the course reads them: the work, the stage the claim is about
(training: copies made to build a dataset or to train; model: copies inside the trained model; output: copies in what
the model gives), and won: 1.0 when the rightholders won at the latest ruling, 0.0 when they lost, and NaN (missing)
when no court has ruled on the claim. Claims that were abandoned, such as Getty's claim about training, and claims
outside copyright, such as trade marks, are left out. year is the year of the latest ruling, or of the complaint for a
claim without one. MORE_CLAIMS holds eight claims between made-up parties, made up by the course, so that the check has
a second table. The pictures show the learner's text with html.escape.
"""
import ast
import copy
import html
import math

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-copyright-lawsuits"
LANGS = ("en", "nl")

COLUMNS = ["case", "country", "year", "work", "stage", "won"]
STAGES = ["training", "model", "output"]


def _table(rows: list) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=COLUMNS)


# one row per claim of five lawsuits, as the course reads them on 2 December 2026: won is 1.0 when the rightholders won
# at the latest ruling, 0.0 when they lost, and missing (NaN) when no court has ruled on the claim
CLAIMS = _table([
    ("GEMA v. OpenAI", "Germany", 2025, "lyrics", "model", 1.0),
    ("GEMA v. OpenAI", "Germany", 2025, "lyrics", "output", 1.0),
    ("Getty v. Stability AI", "UK", 2025, "photos", "model", 0.0),
    ("Kneschke v. LAION", "Germany", 2025, "photos", "training", 0.0),
    ("Thomson Reuters v. Ross", "US", 2026, "headnotes", "training", 1.0),
    ("New York Times v. OpenAI", "US", 2023, "articles", "training", math.nan),
    ("New York Times v. OpenAI", "US", 2023, "articles", "output", math.nan),
])

# eight claims between made-up parties, made up by the course, so that the check has a second table
MORE_CLAIMS = _table([
    ("Songwriters v. Lab A", "France", 2026, "lyrics", "model", 1.0),
    ("Songwriters v. Lab A", "France", 2026, "lyrics", "output", math.nan),
    ("Painters v. Lab B", "Japan", 2025, "paintings", "training", 0.0),
    ("Painters v. Lab B", "Japan", 2025, "paintings", "output", 0.0),
    ("Coders v. Lab C", "Germany", 2026, "code", "training", math.nan),
    ("Coders v. Lab C", "Germany", 2026, "code", "output", math.nan),
    ("Newspaper v. Lab D", "France", 2025, "articles", "training", 1.0),
    ("Newspaper v. Lab D", "France", 2025, "articles", "model", 0.0),
])

# the groupings that the pictures show, in this order
BYS = ["country", "stage", "work"]


def open_claims(claims):
    return claims[claims["won"].isna()]


def decided(claims, by):
    return claims.groupby(by)["won"].count()


def share_won(claims, by):
    return claims.groupby(by)["won"].mean()


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "claims": len(CLAIMS),
        "open": open_claims(CLAIMS)["case"].tolist(),
        "ruled": int(CLAIMS["won"].count()),
        "won": int(CLAIMS["won"].sum()),
        "mean": float(CLAIMS["won"].mean()),
        "decided_country": decided(CLAIMS, "country").to_dict(),
        "decided_stage": decided(CLAIMS, "stage").to_dict(),
        "decided_work": decided(CLAIMS, "work").to_dict(),
        "size_country": CLAIMS.groupby("country").size().to_dict(),
        "share_country": {k: round(v, 4) for k, v in share_won(CLAIMS, "country").to_dict().items()},
        "share_stage": share_won(CLAIMS, "stage").to_dict(),
        "more_open": len(open_claims(MORE_CLAIMS)),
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
        "title": "Where is the copy?",
        "caption": "three places, five lawsuits, as of 2 December 2026",
        "bands": [("Training: copies to build a dataset or to train", [
                      "Kneschke v. LAION (Germany, 2025): allowed, for research",
                      "Thomson Reuters v. Ross (US, 2026): not fair use",
                      "New York Times v. OpenAI (US): no ruling yet"]),
                  ("The model: copies inside the weights", [
                      "GEMA v. OpenAI (Germany, 2025): the lyrics are in the model",
                      "Getty v. Stability AI (UK, 2025): the weights hold no copy"]),
                  ("Output: copies in what the model gives", [
                      "GEMA v. OpenAI (Germany, 2025): lyrics in answers infringe",
                      "New York Times v. OpenAI (US): no ruling yet"])],
        "alt": "Where is the copy? Three places, five lawsuits, as of 2 December 2026. Training, copies to build a "
               "dataset or to train: Kneschke v. LAION, Germany, 2025, allowed, for research; Thomson Reuters v. Ross, "
               "US, 2026, not fair use; New York Times v. OpenAI, US, no ruling yet. The model, copies inside the "
               "weights: GEMA v. OpenAI, Germany, 2025, the lyrics are in the model; Getty v. Stability AI, UK, 2025, "
               "the weights hold no copy. Output, copies in what the model gives: GEMA v. OpenAI, Germany, 2025, "
               "lyrics in answers infringe; New York Times v. OpenAI, US, no ruling yet.",
    },
    "nl": {
        "title": "Waar zit de kopie?",
        "caption": "drie plekken, vijf rechtszaken, stand op 2 december 2026",
        "bands": [("Training: kopieën voor een dataset of de training", [
                      "Kneschke tegen LAION (Duitsland, 2025): mag, voor onderzoek",
                      "Thomson Reuters tegen Ross (VS, 2026): geen fair use",
                      "New York Times tegen OpenAI (VS): nog geen uitspraak"]),
                  ("Het model: kopieën in de parameters", [
                      "GEMA tegen OpenAI (Duitsland, 2025): de teksten zitten erin",
                      "Getty tegen Stability AI (VK, 2025): geen kopie in het model"]),
                  ("Output: kopieën in wat het model geeft", [
                      "GEMA tegen OpenAI (Duitsland, 2025): inbreuk in de antwoorden",
                      "New York Times tegen OpenAI (VS): nog geen uitspraak"])],
        "alt": "Waar zit de kopie? Drie plekken, vijf rechtszaken, stand op 2 december 2026. Training, kopieën voor een "
               "dataset of de training: Kneschke tegen LAION, Duitsland, 2025, mag, voor onderzoek; Thomson "
               "Reuters tegen Ross, VS, 2026, geen fair use; New York Times tegen OpenAI, VS, nog geen uitspraak. Het "
               "model, kopieën in de parameters: GEMA tegen OpenAI, Duitsland, 2025, de teksten zitten erin; "
               "Getty tegen Stability AI, VK, 2025, geen kopie in het model. Output, kopieën in wat het model geeft: "
               "GEMA tegen OpenAI, Duitsland, 2025, inbreuk in de antwoorden; New York Times tegen "
               "OpenAI, VS, nog geen uitspraak.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """Where a copy can be in an AI copyright case: training, the model, the output, with the five lawsuits. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top + 28 + 11 * j, line, 9, 500, ink2))
        top += h + _BGAP
    return _svg(top, w["alt"], parts)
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
        "open_claims": {
            "title": "Your open_claims on the seven claims",
            "intro": "A row for each claim of `C.CLAIMS`: the case, the country and the stage, and in the box whether "
                     "your `open_claims` gives the claim back as open.",
            "none": "Here comes a row for each claim, once `open_claims(claims)` gives back a table with the columns "
                    "of `claims`.",
            "right": "Right: the two claims of the New York Times, about training and about output, still wait for a "
                     "ruling. The other five have one.",
            "off": "The boxes with a dashed line differ from what the course gives: an open claim has a missing value "
                   "in `\"won\"`.",
            "elsewhere": "Right for these seven claims, but not for the other claims of the check. Does your function "
                         "look at the column `\"won\"`, and not at a year or a case?",
            "ruled": "Your function gives the claims with a ruling, the opposite of the open ones. Which rows are "
                     "missing in `\"won\"`?",
            "nothing": "Your function gives no claim at all. A missing value is never equal to `None` in pandas: "
                       "which method finds missing values?",
        },
        "decided": {
            "title": "Your decided on the seven claims",
            "intro": "A row for each group: per country, per stage and per kind of work. The track shows how many "
                     "claims the group has, the bar how many of them have a ruling by your `decided`.",
            "none": "Here comes a row for each group, once `decided(claims, by)` gives back a Series with a number "
                    "for each group.",
            "right": "Right: Germany has three ruled claims, the UK one and the US one, while the US has three claims. "
                     "No claim about news articles has a ruling yet: that group shows 0.",
            "off": "The bars with a dashed line differ from what the course gives: count the claims with a value in "
                   "`\"won\"`.",
            "elsewhere": "Right for these groups, but not for the other table of the check. Does your function use "
                         "`by`, and not a fixed column?",
            "size": "Your bars fill the whole track: your function counts every claim, open or not. Which method "
                    "skips missing values?",
            "dropped": "A group whose claims are all open is missing from your result, such as news articles. It "
                       "should show 0: can you count within every group?",
        },
        "share_won": {
            "title": "Your share_won on the seven claims",
            "intro": "A row for each group: per country, per stage and per kind of work. The bar shows the share of "
                     "the ruled claims that the rightholders won, by your `share_won`, and the text how many rulings "
                     "it rests on.",
            "none": "Here comes a row for each group, once `share_won(claims, by)` gives back a Series with a share "
                    "for each group.",
            "right": "Right: in Germany the rightholders won two of three rulings, in the UK none of one, and in the "
                     "US one of one. A share of `1.0` that rests on one ruling says little.",
            "off": "The bars with a dashed line differ from what the course gives: take the mean of `\"won\"` per "
                   "group.",
            "elsewhere": "Right for these groups, but not for the other table of the check. Does your function use "
                         "`by`, and not a fixed column?",
            "of_all": "Your shares are too low wherever a group has open claims: you divide by all claims. Which "
                      "method skips the missing values?",
            "dropped": "A group whose claims are all open is missing from your result, such as news articles. It "
                       "should show that it has no ruling: can you take the mean within every group?",
        },
        "yours": {"open_claims": "yours: open or not", "decided": "yours: ruled claims",
                  "share_won": "yours: share won"},
        "chips": {True: "open", False: "ruled"},
        "bys": {"country": "per country", "stage": "per stage", "work": "per kind of work"},
        "groups": {"Germany": "Germany", "UK": "UK", "US": "US", "training": "training", "model": "model",
                   "output": "output", "articles": "news articles", "headnotes": "headnotes", "lyrics": "lyrics",
                   "photos": "photos"},
        "of": "{n} of {m}",
        "missing": "missing",
        "no_ruling": "no ruling",
        "rests": ("{share} from {n} ruling", "{share} from {n} rulings"),
        "row": "{country} · {stage}",
        "counts": {"open_claims": "{n} of 7 claims open"},
        "alt": {"open_claims": "Your open_claims on the seven claims: {rows}.",
                "decided": "Your decided on the seven claims: {rows}.",
                "share_won": "Your share_won on the seven claims: {rows}."},
    },
    "nl": {
        "open_claims": {
            "title": "Je open_claims op de zeven claims",
            "intro": "Een rij voor elke claim van `C.CLAIMS`: de zaak, het land en de plek, en in het vakje of je "
                     "`open_claims` de claim teruggeeft als open.",
            "none": "Hier komt een rij voor elke claim, zodra `open_claims(claims)` een tabel teruggeeft met de "
                    "kolommen van `claims`.",
            "right": "Goed: de twee claims van de New York Times, over training en over output, wachten nog op een "
                     "uitspraak. De andere vijf hebben er een.",
            "off": "De vakjes met een stippellijn verschillen van wat de course geeft: een open claim heeft een "
                   "ontbrekende waarde in `\"won\"`.",
            "elsewhere": "Goed voor deze zeven claims, maar niet voor de andere claims van de check. Kijkt je functie "
                         "naar de kolom `\"won\"`, en niet naar een jaar of een zaak?",
            "ruled": "Je functie geeft de claims met een uitspraak, het omgekeerde van de open claims. Welke rijen "
                     "missen een waarde in `\"won\"`?",
            "nothing": "Je functie geeft helemaal geen claim. Een ontbrekende waarde is in pandas nooit gelijk aan "
                       "`None`: welke methode vindt ontbrekende waarden?",
        },
        "decided": {
            "title": "Je decided op de zeven claims",
            "intro": "Een rij voor elke groep: per land, per plek en per soort werk. De baan laat zien hoeveel claims "
                     "de groep heeft, de balk hoeveel claims volgens je `decided` een uitspraak hebben.",
            "none": "Hier komt een rij voor elke groep, zodra `decided(claims, by)` een Series teruggeeft met een getal "
                    "voor elke groep.",
            "right": "Goed: Duitsland heeft drie claims met een uitspraak, het VK één en de VS één, terwijl de VS drie "
                     "claims heeft. Over nieuwsartikelen is er nog geen enkele uitspraak: deze groep laat 0 zien.",
            "off": "De balken met een stippellijn verschillen van wat de course geeft: tel de claims met een waarde in "
                   "`\"won\"`.",
            "elsewhere": "Goed voor deze groepen, maar niet voor de andere tabel van de check. Gebruikt je functie "
                         "`by`, en geen vaste kolom?",
            "size": "Je balken vullen de hele baan: je functie telt elke claim, open of niet. Welke methode slaat "
                    "ontbrekende waarden over?",
            "dropped": "Een groep met alleen open claims ontbreekt in je uitkomst, zoals nieuwsartikelen. Deze groep "
                       "hoort 0 te geven: kun je binnen elke groep tellen?",
        },
        "share_won": {
            "title": "Je share_won op de zeven claims",
            "intro": "Een rij voor elke groep: per land, per plek en per soort werk. De balk laat het deel zien van de "
                     "claims met een uitspraak dat de rechthebbenden wonnen, volgens je `share_won`, en de tekst op "
                     "hoeveel uitspraken het deel rust.",
            "none": "Hier komt een rij voor elke groep, zodra `share_won(claims, by)` een Series teruggeeft met een "
                    "deel voor elke groep.",
            "right": "Goed: in Duitsland wonnen de rechthebbenden twee van de drie uitspraken, in het VK geen van één, "
                     "en in de VS één van één. Een deel van `1.0` op één uitspraak zegt weinig.",
            "off": "De balken met een stippellijn verschillen van wat de course geeft: neem per groep het gemiddelde "
                   "van `\"won\"`.",
            "elsewhere": "Goed voor deze groepen, maar niet voor de andere tabel van de check. Gebruikt je functie "
                         "`by`, en geen vaste kolom?",
            "of_all": "Je delen zijn te klein waar een groep open claims heeft: je deelt door alle claims. Welke "
                      "methode slaat de ontbrekende waarden over?",
            "dropped": "Een groep met alleen open claims ontbreekt in je uitkomst, zoals nieuwsartikelen. Deze groep "
                       "hoort te laten zien dat er geen uitspraak is: kun je binnen elke groep het gemiddelde nemen?",
        },
        "yours": {"open_claims": "jouw antwoord: open of niet", "decided": "jouw antwoord: met uitspraak",
                  "share_won": "jouw antwoord: deel gewonnen"},
        "chips": {True: "open", False: "uitspraak"},
        "bys": {"country": "per land", "stage": "per plek", "work": "per soort werk"},
        "groups": {"Germany": "Duitsland", "UK": "VK", "US": "VS", "training": "training", "model": "model",
                   "output": "output", "articles": "nieuwsartikelen", "headnotes": "headnotes",
                   "lyrics": "songteksten", "photos": "foto's"},
        "of": "{n} van {m}",
        "missing": "ontbreekt",
        "no_ruling": "geen uitspraak",
        "rests": ("{share} uit {n} uitspraak", "{share} uit {n} uitspraken"),
        "row": "{country} · {stage}",
        "counts": {"open_claims": "{n} van de 7 claims open"},
        "alt": {"open_claims": "Je open_claims op de zeven claims: {rows}.",
                "decided": "Je decided op de zeven claims: {rows}.",
                "share_won": "Je share_won op de zeven claims: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _same_groups(a, b) -> bool:
    """The same groups with the same numbers: two Series with the same labels, in the same order, and the same
    values, where a missing value is the same as a missing value. A Series is never the same as anything else; two
    values that are not Series, such as two numbers, compare as values."""
    if not isinstance(a, pd.Series) and not isinstance(b, pd.Series):
        return check.same_value(a, b)
    if not (isinstance(a, pd.Series) and isinstance(b, pd.Series)):
        return False
    return [str(k) for k in a.index] == [str(k) for k in b.index] and check.same_value(a, b)


def _same_rows(a, b) -> bool:
    """The same table: the same columns and the same rows in the same order; the row labels do not count. A table is
    never the same as anything else; two values that are not tables, such as two Series, compare as values."""
    if isinstance(a, pd.DataFrame) != isinstance(b, pd.DataFrame):
        return False
    return check.same_value(a, b)


def _number_text(v) -> str:
    """A number as a message shows it: a count as 3, a share as 0.67 (rounded) or 1.0, a missing value as nan."""
    if isinstance(v, float) and math.isnan(v):
        return "nan"
    if isinstance(v, float):
        return f"{v:.1f}" if v.is_integer() else f"{round(v, 2):g}"
    return str(v)


def _shown(v):
    """{got} and {want} in a message: a Series as its groups and numbers, a table as its claims."""
    if isinstance(v, pd.DataFrame):
        if {"case", "stage"} <= set(v.columns):
            return "[" + ", ".join(f'"{c}: {s}"' for c, s in zip(v["case"], v["stage"])) + "]"
        return {"en": f"a table of {len(v)} rows", "nl": f"een tabel van {len(v)} rijen"}
    if isinstance(v, pd.Series):
        items = list(v.items())
        if pd.api.types.is_bool_dtype(v):
            return "[" + ", ".join(str(bool(x)) for _, x in items) + "]"
        return "{" + ", ".join(f'"{k}": {_number_text(x.item() if hasattr(x, "item") else x)}' for k, x in items) + "}"
    return check._as_value(v)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _row_mark(x: float, y: float, w: float, h: float, right_: bool, text_: str, size: float = 9.5,
              pad: float = 2.5) -> list:
    """The learner's answer in a small box: blue when it is the course's, in the color of a mistake with a dashed
    box around it when it is not."""
    pred, loss, ink = _COLORS[:3]
    out = [_rect(x, y, w, h, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - pad, y - pad, w + 2 * pad, h + 2 * pad, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + h / 2 + size * 0.36, text_, size, 700, pred if right_ else loss, "middle"))
    return out


_RY0, _RROW, _RX, _RW = 24.0, 26.0, 244.0, 78.0   # the rows of the picture of open_claims: first row, height, chip


def open_claims_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["open_claims"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(CLAIMS.copy()))
    if not isinstance(got, pd.DataFrame) or not {"case", "stage"} <= set(got.columns):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    picked = set(zip(got["case"], got["stage"]))
    rows = list(CLAIMS.itertuples(index=False))
    mine = [(r.case, r.stage) in picked for r in rows]
    want = [bool(math.isnan(r.won)) for r in rows]
    off = mine != want or len(got) != sum(want)
    pred, loss, ink, ink2, ink3 = _COLORS
    chips = words_["chips"]
    parts = [_t(322, 11, words_["yours"]["open_claims"], 10.5, 700, loss if off else pred, "end")]
    for i, r in enumerate(rows):
        y = _RY0 + _RROW * i
        parts += [_t(8, y + 10, r.case, 10, 600, ink),
                  _t(8, y + 21, words_["row"].format(country=words_["groups"][r.country],
                                                     stage=words_["groups"][r.stage]), 9, 500, ink2)]
        parts += _row_mark(_RX, y + 5, _RW, 14, mine[i] == want[i], chips[mine[i]], 9)
    y = _RY0 + _RROW * len(rows) + 10
    parts.append(_t(320, y, words_["counts"]["open_claims"].format(n=sum(mine)), 10, 700, loss if off else pred,
                    "end"))
    if off:
        if mine == [not x for x in want]:
            note = _note(w["ruled"], _LOSS_UI)
        elif len(got) == 0:
            note = _note(w["nothing"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, open_claims, _same_rows):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["open_claims"].format(rows=", ".join(
        f"{r.case}, {words_['groups'][r.stage]}: {chips[m]}" for r, m in zip(rows, mine)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_GY0, _GROW, _GHEAD = 22.0, 17.0, 16.0   # the picture of the groups: first row, row height, room for a heading
_GX, _GW = 100.0, 100.0                  # the track of each bar: its left side and its width


def _group_values(got) -> dict | None:
    """The learner's Series as {group: number}, or None when it is not a Series of numbers."""
    if not isinstance(got, pd.Series):
        return None
    out = {}
    for k, v in got.items():
        v = v.item() if hasattr(v, "item") else v
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None
        out[str(k)] = float(v)
    return out


def _same_number(a, b) -> bool:
    if a is None or b is None:
        return False
    if math.isnan(a) or math.isnan(b):
        return math.isnan(a) and math.isnan(b)
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


def _groups_picture(seen, name: str, course, notes: list) -> str:
    """For each grouping of BYS, a row per group: its name, a bar for the learner's number, and the number. notes
    holds (key, function) pairs: the note of the first function whose numbers the learner's are, on every grouping."""
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_[name]
    fn = _fn(seen)
    got = {} if fn is not None else None
    for by in BYS:
        if got is None:
            break
        values = _group_values(_call(lambda by=by: fn(CLAIMS.copy(), by)))
        got = None if values is None else got | {by: values}
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _GY0
    for by in BYS:
        want = course(CLAIMS, by)
        sizes = CLAIMS.groupby(by).size()
        parts.append(_t(8, y + 9, words_["bys"][by], 9.5, 700, ink))
        y += _GHEAD
        for group, w_ in want.items():
            mine = got[by].get(str(group))
            right_ = _same_number(mine, float(w_))
            off = off or not right_
            label = words_["groups"].get(str(group), str(group))
            parts.append(_t(16, y + 9, label, 9, 500, ink2))
            parts.append(_rect(_GX, y + 1, _GW, 11, "none", ink3, rx=2))
            if name == "decided":
                full = int(sizes[group])
                part = 0.0 if mine is None or math.isnan(mine) else max(0.0, min(mine, full)) / max(full, 1)
                width = _GW * full / int(sizes.max())
                parts[-1] = _rect(_GX, y + 1, width, 11, "none", ink3, rx=2)
                shown = words_["missing"] if mine is None else words_["of"].format(n=f"{mine:g}", m=full)
                bar = width * part
            else:
                part = 0.0 if mine is None or math.isnan(mine) else max(0.0, min(mine, 1.0))
                n = int(CLAIMS[CLAIMS[by] == group]["won"].count())
                share = f"{mine:.2f}".replace(".", "," if lang == "nl" else ".") if mine is not None else ""
                shown = words_["missing"] if mine is None else (
                    words_["no_ruling"] if math.isnan(mine) else words_["rests"][n != 1].format(share=share, n=n))
                bar = _GW * part
            parts.append(_rect(_GX, y + 1, bar, 11, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                               pred if right_ else loss, rx=2))
            if not right_:
                parts.append(_rect(_GX - 2.5, y - 1.5, _GW + 5, 16, "none", ink, "2 1.5", rx=3))
            parts.append(_t(322, y + 9.5, shown, 9, 700, pred if right_ else loss, "end"))
            alt_rows.append(f"{label}: {shown}")
            y += _GROW
        y += 4
    parts.insert(0, _t(322, 11, words_["yours"][name], 10.5, 700, loss if off else pred, "end"))
    if off:
        note = next((_note(w[key], _LOSS_UI) for key, make in notes
                     if all(_group_values(make(CLAIMS, by)) is not None
                            and all(_same_number(got[by].get(k), v) for k, v in _group_values(make(CLAIMS, by)).items())
                            and set(got[by]) == set(_group_values(make(CLAIMS, by)))
                            for by in BYS)), _note(w["off"], _LOSS_UI))
    elif _elsewhere(seen, fn, course, _same_groups):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"][name].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])


def decided_picture(seen) -> str:
    def size(claims, by):
        return claims.groupby(by).size()

    def dropped(claims, by):
        return claims[claims["won"] >= 0].groupby(by).size()

    return _groups_picture(seen, "decided", decided, [("size", size), ("dropped", dropped)])


def share_won_picture(seen) -> str:
    def of_all(claims, by):
        return claims.groupby(by)["won"].sum() / claims.groupby(by).size()

    def dropped(claims, by):
        return claims[claims["won"] >= 0].groupby(by)["won"].mean()

    return _groups_picture(seen, "share_won", share_won, [("of_all", of_all), ("dropped", dropped)])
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

class Table:
    """A table of the lesson's, written in the check's messages by its name, such as C.CLAIMS; the learner's function
    gets its own copy."""

    def __init__(self, df: pd.DataFrame, name: str):
        self.df, self.name = df, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.df.copy()


_CLAIMS = Table(CLAIMS, "C.CLAIMS")
_MORE = Table(MORE_CLAIMS, "C.MORE_CLAIMS")
_RULED = Table(CLAIMS.head(5), "C.CLAIMS.head(5)")
_MORE_TAIL = Table(MORE_CLAIMS.tail(4), "C.MORE_CLAIMS.tail(4)")


# exercise 1: open_claims, the claims without a ruling
def _oc(fill: str) -> str:
    return f"def open_claims(claims):\n    return {fill}\n"


_OC_START = _oc("...")
_OC = _oc('claims[claims["won"].isna()]')
_OC_RETURN = '    return claims[claims["won"].isna()]\n'
_OC_YEAR = _oc('claims[claims["year"] == 2023]')
_OC_NONE = _oc('claims[claims["won"] == None]')
_OC_MASK = _oc('claims["won"].isna()')
_OC_RULED = _oc('claims[claims["won"] >= 0]')
_OC_LOST = _oc('claims[claims["won"] == 0]')
_OC_COUNT = _oc('claims["won"].isna().sum()')
_OC_BARE = _oc('claims[claims[won].isna()]')
_OC_KEY = _oc('claims[claims["wins"].isna()]')
_OC_PARENS = _oc('claims[claims["won"].isna]')


# exercise 2: decided, the claims with a ruling per group
def _dc(fill: str) -> str:
    return f"def decided(claims, by):\n    return {fill}\n"


_DC_START = _dc("...")
_DC = _dc('claims.groupby(by)["won"].count()')
_DC_RETURN = '    return claims.groupby(by)["won"].count()\n'
_DC_DROPPED = _dc('claims[claims["won"] >= 0].groupby(by).size()')
_DC_SIZE = _dc('claims.groupby(by)["won"].size()')
_DC_SUM = _dc('claims.groupby(by)["won"].sum()')
_DC_MEAN = _dc('claims.groupby(by)["won"].mean()')
_DC_FIXED = _dc('claims.groupby("country")["won"].count()')
_DC_QUOTED = _dc('claims.groupby("by")["won"].count()')
_DC_BARE = _dc('claims.groupby(by)[won].count()')
_DC_KEY = _dc('claims.groupby(by)["wins"].count()')


# exercise 3: share_won, the share of the ruled claims that the rightholders won, per group
def _sw(fill: str) -> str:
    return f"def share_won(claims, by):\n    return {fill}\n"


_SW_START = _sw("...")
_SW = _sw('claims.groupby(by)["won"].mean()')
_SW_RETURN = '    return claims.groupby(by)["won"].mean()\n'
_SW_DROPPED = _sw('claims[claims["won"] >= 0].groupby(by)["won"].mean()')
_SW_SUM = _sw('claims.groupby(by)["won"].sum()')
_SW_COUNT = _sw('claims.groupby(by)["won"].count()')
_SW_OF_ALL = _sw('claims.groupby(by)["won"].sum() / claims.groupby(by).size()')
_SW_FIXED = _sw('claims.groupby("country")["won"].mean()')
_SW_TEXT_MEAN = _sw('claims.groupby(by).mean()')
_SW_QUOTED = _sw('claims.groupby("by")["won"].mean()')
_SW_BARE = _sw('claims.groupby(by)[won].mean()')
_SW_KEY = _sw('claims.groupby(by)["wins"].mean()')

# In the visible case of open_claims, the two open claims are the only ones of 2023, so that picking the rows of 2023
# gives the same; the hidden cases have the made-up table, whose open claims are of 2026, and tables without an
# open claim. In the visible cases of decided and share_won, every group has a claim with a ruling, so that first
# keeping the ruled claims gives the same; the hidden cases group the seven claims by work, where no claim about news
# articles has a ruling, and the made-up table, where no claim in Germany has one.


def _bare(e: BaseException) -> bool:
    """A NameError from a column name without quotes, such as `claims[won]`."""
    return isinstance(e, NameError) and "'won'" in str(e)


def _quoted_by(e: BaseException) -> bool:
    """A KeyError from grouping by the text "by" instead of the name by."""
    return isinstance(e, KeyError) and "'by'" in str(e)


def _missing_column(e: BaseException) -> bool:
    return isinstance(e, KeyError) and "'by'" not in str(e)


def _parens(e: BaseException) -> bool:
    """An error from a method without its parentheses, `.isna` instead of `.isna()`: pandas then calls the method with
    the table, one argument too many."""
    return isinstance(e, TypeError) and "isna() takes" in str(e)


def _text_mean(e: BaseException) -> bool:
    return isinstance(e, TypeError) and "does not support operation 'mean'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

_QUOTES = Mistake("quotes", error=_bare,
                  en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a column name "
                     "as a name of its own, and `won` does not exist. How do you write a column name as a piece of "
                     "text?",
                  nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een "
                     "kolomnaam als een eigen naam, en `won` bestaat niet. Hoe schrijf je een kolomnaam als een stuk "
                     "tekst?")
_KEY = Mistake("key", error=_missing_column,
               en="With `{call}`, your function stops with a `KeyError`: that column is not in the table. The columns "
                  "are `\"case\"`, `\"country\"`, `\"year\"`, `\"work\"`, `\"stage\"` and `\"won\"`. Which one holds "
                  "the rulings?",
               nl="Met `{call}` stopt je functie met een `KeyError`: deze kolom staat niet in de tabel. De kolommen zijn "
                  "`\"case\"`, `\"country\"`, `\"year\"`, `\"work\"`, `\"stage\"` en `\"won\"`. Welke kolom bevat de "
                  "uitspraken?")
_QUOTED = Mistake("quoted", error=_quoted_by,
                  en="With `{call}`, your function stops with a `KeyError` for `'by'`: with quotes, `\"by\"` is the "
                     "piece of text by, and the table has no column of that name. How do you use the name `by` that "
                     "the check gives?",
                  nl="Met `{call}` stopt je functie met een `KeyError` voor `'by'`: met aanhalingstekens is `\"by\"` het "
                     "stuk tekst by, en de tabel heeft geen kolom met deze naam. Hoe gebruik je de naam `by` die de "
                     "check meegeeft?")


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_GROUP_ARGS = _args_text("claims, by", {"en": "a table and the name of a column",
                                        "nl": "een tabel en de naam van een kolom"})

EXERCISES = {
    "open_claims": FunctionBox(
        name="open_claims",
        function="open_claims",
        start=_OC_START,
        solution=_OC,
        visible=[(_CLAIMS,)],
        hidden=[(_MORE,), (_RULED,), (_MORE_TAIL,)],
        compare=_same_rows,
        show=_shown,
        first=[_DOTS],
        picture=open_claims_picture,
        mistakes=[
            _QUOTES,
            Mistake("parens", error=_parens,
                    en="With `{call}`, your function stops with an error: `.isna` without parentheses is the method "
                       "itself, and not what it gives. What do you write after the name of a method to call it?",
                    nl="Met `{call}` stopt je functie met een fout: `.isna` zonder haakjes is de methode zelf, en niet "
                       "wat de methode geeft. Wat schrijf je achter de naam van een methode om de methode aan te "
                       "roepen?"),
            _KEY,
            Mistake("none", wrong=_OC_NONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: in pandas, a missing value is never equal "
                       "to `None`, so `== None` keeps no row at all. Which method gives `True` where a value is "
                       "missing?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: in pandas is een ontbrekende waarde nooit "
                       "gelijk aan `None`, en `== None` houdt geen enkele rij over. Welke methode geeft `True` waar een "
                       "waarde ontbreekt?"),
            Mistake("mask", wrong=_OC_MASK,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a `True` or `False` "
                       "for each row, and not the rows themselves. How do you keep the rows where it is `True`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een `True` of `False` voor "
                       "elke rij, en niet de rijen zelf. Hoe houd je de rijen over waar het `True` is?"),
            Mistake("ruled", wrong=_OC_RULED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the claims with a "
                       "ruling, the opposite of the open ones. Which rows have no value in `\"won\"`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de claims met een uitspraak "
                       "over, het omgekeerde van de open claims. Welke rijen hebben geen waarde in `\"won\"`?"),
            Mistake("lost", wrong=_OC_LOST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the claims that the "
                       "rightholders lost, and a loss is a ruling too. Which claims have no ruling at all?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de claims waarin de "
                       "rechthebbenden verloren, en ook een verloren zaak heeft een uitspraak. Welke claims hebben helemaal geen "
                       "uitspraak?"),
            Mistake("count", wrong=_OC_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the open claims, and "
                       "the check asks for the rows themselves. How do you keep the rows of a table?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de open claims, en de check "
                       "vraagt om de rijen zelf. Hoe houd je rijen van een tabel over?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the rows of `claims` whose value in `\"won\"` is missing.",
                      "nl": "Vervang de `...` door de rijen van `claims` waarvan de waarde in `\"won\"` ontbreekt."},
            "arguments": _args_text("claims", {"en": "a table", "nl": "een tabel"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep exactly the "
                            "rows whose value in `\"won\"` is missing?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie precies de rijen over "
                            "waarvan de waarde in `\"won\"` ontbreekt?"},
            "almost": {"en": "Right for `C.CLAIMS`, where the open claims are the only ones of 2023. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Which column says whether a claim has a ruling?",
                       "nl": "Goed voor `C.CLAIMS`, waarin de open claims de enige van 2023 zijn. Maar `{call}` geeft "
                             "`{got}`, en het moet `{want}` zijn. Welke kolom zegt of een claim een uitspraak heeft?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two claims still wait for a ruling?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee claims wachten nog op een "
                              "uitspraak?"},
        },
    ),
    "decided": FunctionBox(
        name="decided",
        function="decided",
        start=_DC_START,
        solution=_DC,
        visible=[(_CLAIMS, "country"), (_CLAIMS, "stage")],
        hidden=[(_CLAIMS, "work"), (_MORE, "country"), (_MORE, "stage"), (_MORE, "work")],
        compare=_same_groups,
        show=_shown,
        first=[_DOTS],
        picture=decided_picture,
        mistakes=[
            _QUOTES,
            _QUOTED,
            _KEY,
            Mistake("size", wrong=_DC_SIZE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts every claim of a "
                       "group, open or not. Which method counts only the values that are not missing?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elke claim van een groep, ook "
                       "de open claims. Welke methode telt alleen de waarden die niet ontbreken?"),
            Mistake("sum", wrong=_DC_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds up the values of "
                       "`\"won\"`, which counts the wins, and a loss is a ruling too. Which method counts the values?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de waarden van `\"won\"` "
                       "op, en dat telt de gewonnen zaken, terwijl ook een verloren zaak een uitspraak heeft. Welke methode telt de "
                       "waarden?"),
            Mistake("mean", wrong=_DC_MEAN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the share won, which "
                       "is Exercise 3. Here the check asks how many claims have a ruling. Which method counts?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het deel gewonnen, en dat is "
                       "Oefening 3. Hier vraagt de check hoeveel claims een uitspraak hebben. Welke methode telt?"),
            Mistake("fixed", wrong=_DC_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function always groups by "
                       "`\"country\"`. The check gives the column in `by`: how do you use it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie groepeert altijd op "
                       "`\"country\"`. De check geeft de kolom mee in `by`: hoe gebruik je deze kolom?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with, per group of `by`, how many values `\"won\"` has.",
                      "nl": "Vervang de `...` door, per groep van `by`, hoeveel waarden `\"won\"` heeft."},
            "arguments": _GROUP_ARGS,
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function group by `by` and "
                            "count the values of `\"won\"` that are not missing?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Groepeert je functie op `by`, en telt "
                            "je functie de waarden van `\"won\"` die niet ontbreken?"},
            "almost": {"en": "Right for the cases the check shows first, in which every group has a claim with a "
                             "ruling. But `{call}` gives `{got}`, and it should give `{want}`. A group whose claims are "
                             "all open should still be there, with 0: does your function count within every group?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke groep een claim met "
                             "een uitspraak heeft. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Een groep "
                             "met alleen open claims hoort er nog te staan, met 0: telt je functie binnen elke groep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many claims of the US have a ruling?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel claims van de VS hebben een "
                              "uitspraak?"},
        },
    ),
    "share_won": FunctionBox(
        name="share_won",
        function="share_won",
        start=_SW_START,
        solution=_SW,
        visible=[(_CLAIMS, "country"), (_CLAIMS, "stage")],
        hidden=[(_CLAIMS, "work"), (_MORE, "country"), (_MORE, "stage"), (_MORE, "work")],
        compare=_same_groups,
        show=_shown,
        first=[_DOTS],
        picture=share_won_picture,
        mistakes=[
            _QUOTES,
            _QUOTED,
            _KEY,
            Mistake("text-mean", error=_text_mean,
                    en="With `{call}`, your function stops with a `TypeError`: it takes the mean of every column, and "
                       "a column of text such as `\"case\"` has no mean. Which one column holds the rulings?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie neemt het gemiddelde van elke "
                       "kolom, en een kolom met tekst zoals `\"case\"` heeft geen gemiddelde. Welke kolom bevat de "
                       "uitspraken?"),
            Mistake("sum", wrong=_SW_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the wins, and not "
                       "the share of the rulings. Which method gives the mean?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de winsten, en niet het deel "
                       "van de uitspraken. Welke methode geeft het gemiddelde?"),
            Mistake("count", wrong=_SW_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the rulings, which "
                       "is Exercise 2. Which method gives the share of them that is `1.0`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de uitspraken, en dat is "
                       "Oefening 2. Welke methode geeft het deel van de uitspraken dat `1.0` is?"),
            Mistake("of-all", wrong=_SW_OF_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the wins by all "
                       "claims of a group, open ones included, so a claim without a ruling counts as a loss. Which "
                       "method skips the missing values for you?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de winsten door alle claims "
                       "van een groep, ook de open claims, en dan telt een claim zonder uitspraak als verloren. Welke "
                       "methode slaat de ontbrekende waarden voor je over?"),
            Mistake("fixed", wrong=_SW_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function always groups by "
                       "`\"country\"`. The check gives the column in `by`: how do you use it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie groepeert altijd op "
                       "`\"country\"`. De check geeft de kolom mee in `by`: hoe gebruik je deze kolom?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with, per group of `by`, the mean of `\"won\"`.",
                      "nl": "Vervang de `...` door, per groep van `by`, het gemiddelde van `\"won\"`."},
            "arguments": _GROUP_ARGS,
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function group by `by` and "
                            "take the mean of `\"won\"`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Groepeert je functie op `by`, en neemt "
                            "je functie het gemiddelde van `\"won\"`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every group has a claim with a "
                             "ruling. But `{call}` gives `{got}`, and it should give `{want}`. A group whose claims are "
                             "all open should still be there, without a share: does your function take the mean within "
                             "every group?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke groep een claim met "
                             "een uitspraak heeft. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Een groep "
                             "met alleen open claims hoort er nog te staan, zonder deel: neemt je functie het "
                             "gemiddelde binnen elke groep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on how many rulings does the share of the US "
                              "rest?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op hoeveel uitspraken rust het deel van de "
                              "VS?"},
        },
    ),
}

REQUIRED = ["open_claims", "decided", "share_won", "basis"]

CASES = [
    ("open_claims", _OC_START, "empty", None),
    ("open_claims", "", "empty", None),
    ("open_claims", _OC, "correct", None),
    ("open_claims", _oc('claims[claims["won"].isna() == True]'), "correct", None),
    ("open_claims", _oc('claims[claims.isna()["won"]]'), "correct", None),
    ("open_claims", _oc('claims[claims["won"] != claims["won"]]'), "correct", None),
    ("open_claims", _OC_YEAR, "almost", None),
    ("open_claims", _OC_NONE, "wrong", "none"),
    ("open_claims", _OC_MASK, "wrong", "mask"),
    ("open_claims", _OC_RULED, "wrong", "ruled"),
    ("open_claims", _oc('claims[claims["won"].isna() == False]'), "wrong", "ruled"),
    ("open_claims", _OC_LOST, "wrong", "lost"),
    ("open_claims", _OC_COUNT, "wrong", "count"),
    ("open_claims", _oc("claims"), "wrong", None),
    ("open_claims", _OC_BARE, "error", "quotes"),
    ("open_claims", _OC_KEY, "error", "key"),
    ("open_claims", _OC_PARENS, "error", "parens"),
    ("open_claims", _oc('claims[claims["won"].isna('), "error", None),
    ("open_claims", _OC.replace("def open_claims(claims):", "def open_claims(claims, by):"), "error", "arguments"),
    ("open_claims", _OC.replace(_OC_RETURN, "    if len(claims) == -1:\n    " + _OC_RETURN), "wrong", "unreached"),
    ("open_claims", _OC.replace("return ", "answer = "), "wrong", "no-return"),
    ("open_claims", _OC.replace(_OC_RETURN, '    print(claims[claims["won"].isna()])\n'), "wrong", "prints"),
    ("open_claims", _OC + "    more = ...\n", "wrong", "dots-left"),
    ("open_claims", "x = 1\n", "wrong", "no-function"),
    ("decided", _DC_START, "empty", None),
    ("decided", "", "empty", None),
    ("decided", _DC, "correct", None),
    ("decided", _dc('claims.groupby(by).count()["won"]'), "correct", None),
    ("decided", _dc('claims.groupby(by)["won"].agg("count")'), "correct", None),
    ("decided", _dc('claims.groupby(by)["won"].size() - claims["won"].isna().groupby(claims[by]).sum()'), "correct",
     None),
    ("decided", _DC_DROPPED, "almost", None),
    ("decided", _DC_SIZE, "wrong", "size"),
    ("decided", _dc("claims.groupby(by).size()"), "wrong", "size"),
    ("decided", _DC_SUM, "wrong", "sum"),
    ("decided", _DC_MEAN, "wrong", "mean"),
    ("decided", _DC_FIXED, "wrong", "fixed"),
    ("decided", _dc('claims[by].value_counts()'), "wrong", None),
    ("decided", _DC_QUOTED, "error", "quoted"),
    ("decided", _DC_BARE, "error", "quotes"),
    ("decided", _DC_KEY, "error", "key"),
    ("decided", _dc('claims.groupby(by)["won"].count('), "error", None),
    ("decided", _DC.replace("def decided(claims, by):", "def decided(claims):"), "error", "arguments"),
    ("decided", _DC.replace(_DC_RETURN, "    if len(claims) == -1:\n    " + _DC_RETURN), "wrong", "unreached"),
    ("decided", _DC.replace("return ", "answer = "), "wrong", "no-return"),
    ("decided", _DC.replace(_DC_RETURN, '    print(claims.groupby(by)["won"].count())\n'), "wrong", "prints"),
    ("decided", _DC + "    more = ...\n", "wrong", "dots-left"),
    ("decided", "x = 1\n", "wrong", "no-function"),
    ("share_won", _SW_START, "empty", None),
    ("share_won", "", "empty", None),
    ("share_won", _SW, "correct", None),
    ("share_won", _sw('claims.groupby(by)["won"].sum() / claims.groupby(by)["won"].count()'), "correct", None),
    ("share_won", _sw('claims.groupby(by)["won"].agg("mean")'), "correct", None),
    ("share_won", _sw('claims.groupby(by).mean(numeric_only=True)["won"]'), "correct", None),
    ("share_won", _SW_DROPPED, "almost", None),
    ("share_won", _SW_SUM, "wrong", "sum"),
    ("share_won", _SW_COUNT, "wrong", "count"),
    ("share_won", _SW_OF_ALL, "wrong", "of-all"),
    ("share_won", _SW_FIXED, "wrong", "fixed"),
    ("share_won", _sw('claims.groupby(by)["won"].max()'), "wrong", None),
    ("share_won", _SW_TEXT_MEAN, "error", "text-mean"),
    ("share_won", _SW_QUOTED, "error", "quoted"),
    ("share_won", _SW_BARE, "error", "quotes"),
    ("share_won", _SW_KEY, "error", "key"),
    ("share_won", _sw('claims.groupby(by)["won"].mean('), "error", None),
    ("share_won", _SW.replace("def share_won(claims, by):", "def share_won(by):"), "error", "arguments"),
    ("share_won", _SW.replace(_SW_RETURN, "    if len(claims) == -1:\n    " + _SW_RETURN), "wrong", "unreached"),
    ("share_won", _SW.replace("return ", "answer = "), "wrong", "no-return"),
    ("share_won", _SW.replace(_SW_RETURN, '    print(claims.groupby(by)["won"].mean())\n'), "wrong", "prints"),
    ("share_won", _SW + "    more = ...\n", "wrong", "dots-left"),
    ("share_won", "x = 1\n", "wrong", "no-function"),
]
