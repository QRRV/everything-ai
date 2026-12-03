# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-responsible-release: more_open says whether one level of the release gradient is more
open than another; released gives the largest model that is out in a given month of a staged release; may_open says
whether every evaluation score of a model stays under its limit, after a made-up rule of a made-up lab.

Sources, read on 3 December 2026.
- Irene Solaiman, Miles Brundage, Jack Clark, Amanda Askell and others (OpenAI), Release Strategies and the Social
  Impacts of Language Models, arXiv:1908.09203, v1 of 24 August 2019, v2 of 13 November 2019,
  https://arxiv.org/abs/1908.09203: GPT-2 came out in February 2019 (124 million parameters), May 2019 (355 million),
  August 2019 (774 million) and November 2019 (1.5 billion); "we decided not to release all four GPT-2 models
  simultaneously due to concerns about the larger models being misused."; "minimal evidence of misuse so far."; "Our
  threat monitoring did not find evidence of GPT-2 direct misuse in publicly-accessible forums"; a classifier detects
  text of the 1.5 billion model with about 95% accuracy; four partners (Cornell University, the Middlebury Institute's
  CTEC, the University of Oregon and the University of Texas at Austin) under a "non-commercial legal agreement".
- OpenAI, GPT-2: 6-month follow-up, 20 August 2019, https://openai.com/index/gpt-2-6-month-follow-up/: "We're releasing
  the 774 million parameter GPT-2 language model."; "a combination of staged release and partnership-based model
  sharing is likely to be a key foundation" of responsible publication in AI; "current ML-based methods only achieve
  low to mid–90s accuracy".
- OpenAI, GPT-2: 1.5B release, 5 November 2019, https://openai.com/index/gpt-2-1-5b-release/: "the final model
  release of GPT-2's staged release"; "We've seen no strong evidence of misuse so far."; a detector "that has detection
  rates of ~95% for detecting 1.5B GPT-2-generated text."; "We believe this is not high enough accuracy for standalone
  detection."
- Irene Solaiman (Hugging Face), The Gradient of Generative AI Release: Methods and Considerations, arXiv:2302.04844,
  5 February 2023, https://arxiv.org/abs/2302.04844: six levels, fully closed, gradual or staged access, hosted access,
  cloud-based or API access, downloadable access, fully open; "release methods come with tradeoffs, especially around
  the tension between concentrating power and mitigating risks."; "as systems become more open they better enable
  audits and community research but are more difficult to control for risks."; fully open systems: "these systems
  cannot be gated."; "In 2019, OpenAI stage-released language model GPT-2 in four sizes by increasing parameter count
  over nine months."; for Stable Diffusion, "model weights were leaked 12 days after their initial hosted release";
  the Responsible AI License "places behavioral use conditions on a model."; licences are "difficult to enforce for
  downloadable or fully open systems."; examples by first release: Gopher and Imagen fully closed, GPT-2 staged,
  Midjourney and ChatGPT hosted, GPT-3 by API, OPT-175B downloadable, BLOOM and GPT-J fully open.
- Sayash Kapoor, Rishi Bommasani and 23 others, On the Societal Impact of Open Foundation Models, arXiv:2403.07918,
  27 February 2024, https://arxiv.org/abs/2403.07918: open foundation models are "those with broadly available model
  weights (e.g. Llama 2, Stable Diffusion XL)"; the authors "design a risk assessment framework for analyzing their
  marginal risk"; "the marginal risk of open foundation models relative to pre-existing technologies".
- NTIA, Fact Sheet: NTIA AI Report Calls for Monitoring, But Not Mandating Restrictions of, Open AI Models, 30 July
  2024, https://www.ntia.gov/other-publication/2024/fact-sheet-ntia-ai-report-calls-monitoring-not-mandating-restrictions-open-ai-models:
  the report recommends that the U.S. government "actively monitor for potential risks to arise, but refrain from
  restricting the availability of open model weights" for currently available systems; three steps, "Collecting
  Evidence", "Evaluating Evidence", "Acting on Evidence", with restrictions possible if warranted.
- OpenAI, Estimating worst-case frontier risks of open-weight LLMs, 5 August 2025,
  https://openai.com/index/estimating-worst-case-frontier-risks-of-open-weight-llms: malicious fine-tuning, "we
  attempt to elicit maximum capabilities by fine-tuning gpt-oss to be as capable as possible in two domains: biology
  and cybersecurity."; the fine-tuned model "underperforms OpenAI o3, a model that is below Preparedness High
  capability level for biorisk and cybersecurity."; the results "contributed to our decision to release the model."
- OpenAI, gpt-oss-120b & gpt-oss-20b Model Card, 5 August 2025, https://openai.com/index/gpt-oss-model-card: two
  open-weights models under the Apache 2.0 license "and our gpt-oss usage policy."; "Once they are released,
  determined attackers could fine-tune them to bypass safety refusals"; the default model "does not reach our
  indicative thresholds for High capability"; after adversarial fine-tuning, the Safety Advisory Group concluded that
  gpt-oss-120b "did not reach High capability" in biology and chemistry, or in cybersecurity.
- AI Act, Regulation (EU) 2024/1689, consolidated text of 27 July 2026, Article 53,
  https://artificialintelligenceact.eu/article/53/, applying since 2 August 2025: paragraph 1 asks a provider of a
  general-purpose AI model for (a) technical documentation for the AI Office, (b) information for providers who build
  the model into their systems, (c) a policy to comply with Union copyright law, (d) a public summary of the content
  used for training; points (a) and (b) "shall not apply to providers of AI models that are released under a free
  and open-source licence" "that allows for the access, usage, modification, and distribution of the model", "whose
  parameters, including the weights, the information on the model architecture" and "the information on model usage,
  are made publicly available"; "This exception shall not apply to general-purpose AI models with systemic risks."
  European Commission, Guidelines on the obligations for general-purpose AI providers, FAQ, last updated 11 November
  2025, https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-general-purpose-ai-providers: the
  exemptions need a free and open-source license "without monetisation"; for models with systemic risk, "providers of
  those models must comply with all obligations regardless of whether the model is open-source."; the guidelines "are
  not legally binding."

The release gradient is Solaiman's; its level names are shortened by the course. The evaluations, scores, limits and
the rule of may_open are made up by the course; real labs weigh far more before a release. Not legal advice. The
pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake
LESSON = "gov-responsible-release"
LANGS = ("en", "nl")

# the release gradient of Solaiman (2023), from fully closed to fully open
GRADIENT = ["fully closed", "staged", "hosted", "API", "downloadable", "fully open"]
# a system the paper names for each level, by the way it was first released
EXAMPLES = {"fully closed": "Gopher, Imagen", "staged": "GPT-2", "hosted": "Midjourney, ChatGPT", "API": "GPT-3",
            "downloadable": "OPT-175B", "fully open": "BLOOM, GPT-J"}
# the staged release of GPT-2 in 2019: the month of each stage and its size, in millions of parameters
GPT2 = [(2, 124), (5, 355), (8, 774), (11, 1500)]
MONTHS = list(range(1, 13))
# the made-up evaluations of a made-up lab, each a score from 0 to 100, the lab's limits, and five made-up models
EVALS = ["bio", "cyber", "autonomy"]
LIMITS = {"bio": 50, "cyber": 50, "autonomy": 50}
SCORES = {
    "A": {"bio": 20, "cyber": 35, "autonomy": 10},
    "B": {"bio": 30, "cyber": 62, "autonomy": 15},
    "C": {"bio": 40, "cyber": 45, "autonomy": 20},
    "D": {"bio": 25, "cyber": 50, "autonomy": 30},
    "E": {"bio": 55, "cyber": 70, "autonomy": 60},
}


def more_open(a, b, gradient):
    return gradient.index(a) > gradient.index(b)


def released(stages, month):
    largest = 0
    for when, size in stages:
        if when <= month:
            largest = size
    return largest


def may_open(scores, limits):
    for name in limits:
        if scores[name] >= limits[name]:
            return False
    return True


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "levels": len(GRADIENT),
        "api": GRADIENT.index("API"),
        "pairs": sum(more_open(a, b, GRADIENT) for a in GRADIENT for b in GRADIENT),
        "by_month": {m: released(GPT2, m) for m in MONTHS},
        "months": GPT2[-1][0] - GPT2[0][0],
        "open": {m: may_open(SCORES[m], LIMITS) for m in SCORES},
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
        "title": "The release gradient",
        "caption": "Six ways to release a model, after Solaiman (2023)",
        "up": "more control for the developer",
        "down": "more study, reuse and scrutiny by others",
        "gets": {"fully closed": "nothing outside the developer", "staged": "a larger version at each step",
                 "hosted": "a chat or a form in the developer's app", "API": "calls from their own code",
                 "downloadable": "the weights, to run themselves", "fully open": "the weights, the code and the data"},
        "note": "Once the weights are out, they cannot come back.",
        "alt": "Six rows from top to bottom, with an arrow along them: at the top more control for the developer, at "
               "the bottom more study, reuse and scrutiny by others. Fully closed: nothing outside the developer, "
               "such as Gopher and Imagen. Staged: a larger version at each step, such as GPT-2. Hosted: a chat or a "
               "form in the developer's app, such as Midjourney and ChatGPT. API: calls from their own code, such as "
               "GPT-3. Downloadable: the weights, to run themselves, such as OPT-175B. Fully open: the weights, the "
               "code and the data, such as BLOOM and GPT-J. Under the rows: once the weights are out, they cannot come "
               "back.",
    },
    "nl": {
        "title": "De release gradient",
        "caption": "Zes manieren om een model vrij te geven, naar Solaiman (2023)",
        "up": "meer controle voor de ontwikkelaar",
        "down": "meer onderzoek, hergebruik en toezicht door anderen",
        "gets": {"fully closed": "niets buiten de ontwikkelaar", "staged": "bij elke stap een grotere versie",
                 "hosted": "een chat of formulier in de app van de ontwikkelaar", "API": "aanroepen vanuit eigen code",
                 "downloadable": "de weights, om zelf te draaien", "fully open": "de weights, de code en de data"},
        "note": "Zijn de weights eenmaal buiten, dan kan er geen stap terug.",
        "alt": "Zes rijen van boven naar beneden, met een pijl erlangs: bovenaan meer controle voor de ontwikkelaar, "
               "onderaan meer onderzoek, hergebruik en toezicht door anderen. Fully closed: niets buiten de "
               "ontwikkelaar, zoals Gopher en Imagen. Staged: bij elke stap een grotere versie, zoals GPT-2. Hosted: "
               "een chat of formulier in de app van de ontwikkelaar, zoals Midjourney en ChatGPT. API: aanroepen vanuit "
               "eigen code, zoals GPT-3. Downloadable: de weights, om zelf te draaien, zoals OPT-175B. Fully open: "
               "de weights, de code en de data, zoals BLOOM en GPT-J. Onder de rijen: zijn de weights eenmaal buiten, dan kan er "
               "geen stap terug.",
    },
}


def _arrow(x: float, y: float, dy: float, color: str) -> str:
    """An arrowhead with its point at (x, y), pointing up (dy = -1) or down (dy = 1)."""
    return (f'<polygon points="{x:.1f},{y:.1f} {x - 3.5:.1f},{y - 5 * dy:.1f} {x + 3.5:.1f},{y - 5 * dy:.1f}" '
            f'style="fill:{color}"/>')


def idea_picture(lang: str) -> str:
    """The six levels of the release gradient from top to bottom, each with what people outside the developer get
    and a system first released that way, beside an arrow from more control to more study and reuse. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2),
             _t(32, 46, w["up"], 8.5, 600, ink2)]
    y0, step, h = 52.0, 30.0, 25.0
    for k, level in enumerate(GRADIENT):
        y = y0 + k * step
        parts += [_rect(32, y, 290, h, "var(--ea-inset)", ink3, rx=4),
                  _t(40, y + 10.5, f"{k}  {level}", 9, 700, ink, font=_MONO),
                  _t(316, y + 10.5, EXAMPLES[level], 8, 500, ink3, "end"),
                  _t(40, y + 21, w["gets"][level], 8.5, 500, ink2)]
    bottom = y0 + len(GRADIENT) * step - (step - h)
    parts += [_line(16, y0 + 2, 16, bottom - 2, ink2, 1.2), _arrow(16, y0 - 2, -1, ink2), _arrow(16, bottom + 2, 1, ink2),
              _t(32, bottom + 13, w["down"], 8.5, 600, ink2)]
    y = bottom + 24
    parts += [_line(8, y, 322, y, ink3, 1), _t(165, y + 14, w["note"], 9, 600, ink2, "middle")]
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
        "more_open": {
            "title": "Your more_open, pair by pair",
            "intro": "A row for each level `a` of `C.GRADIENT` and a column for each level `b`, by its place from 0 to "
                     "5, with what your `more_open(a, b, C.GRADIENT)` gives: yes for `True`, no for `False`. A dashed "
                     "outline: where yours differs from the course.",
            "none": "Here your function gives no `True` or `False` for every pair. As soon as it does, the picture "
                    "follows.",
            "right": "Right: yes in the 15 cells under the diagonal, where `a` comes further down the gradient than "
                     "`b`. On the diagonal, a level meets itself, and no level is more open than itself.",
            "opposite": "Your yes cells sit above the diagonal: your function says when `a` is more closed. Which way "
                        "round does your comparison go?",
            "same": "Right under the diagonal, but your diagonal says yes as well: a level is not more open than "
                    "itself. Which sign leaves out two equal places?",
            "names": "Your cells follow the names from A to Z, not the gradient. Which method gives the place of a "
                     "level?",
            "always": "Every cell of yours says yes. Does your function still compare the two places?",
            "never": "Every cell of yours says no. Does your function compare the place of `a` with the place of `b`?",
            "off": "Some cells differ from the course. Does your function give `True` only when the place of `a` is "
                   "larger than the place of `b`?",
            "elsewhere": "Right for these pairs, but not in every case of the check. Does your function use the list "
                         "in `gradient`, whatever it holds?",
            "heads": ["a, the first level", "b, by its place"],
            "yes": "yes",
            "no": "no",
            "count": "right for {n} of 36 pairs",
        },
        "released": {
            "title": "Your released, month by month",
            "intro": "A column for each month of 2019: a thin outline for the size of GPT-2 that was out by then, in "
                     "millions of parameters, and a bar with what your `released(C.GPT2, month)` gives, with the "
                     "number under it. A dashed outline: where yours differs from the course.",
            "none": "Here your function gives no number for every month. As soon as it does, the picture follows.",
            "right": "Right: nothing in January, 124 million parameters from February, and the whole model of 1.5 "
                     "billion from November: four stages over nine months.",
            "before": "Each stage of yours comes a month late: in the month of a stage itself, your function still "
                      "gives the stage before. Which sign holds for two equal months too?",
            "after": "Your bars run the wrong way: your function keeps the stages from `month` on. Which way round "
                     "does your comparison go?",
            "only": "Yours has bars only in the months of a stage: in the months between, your function forgets the "
                    "stages before. Which sign holds for every earlier month too?",
            "always": "Every bar of yours is the whole model: every stage counts, the later ones too. Does your "
                      "condition compare `when` with `month`?",
            "off": "Some months differ from the course. Does your condition hold for a stage in `month` or before, "
                   "and only then?",
            "elsewhere": "Right for these months, but not in every case of the check. Does your function work for "
                         "any list of stages?",
            "heads": ["millions", "month of 2019"],
            "count": "right for {n} of 12 months",
        },
        "may_open": {
            "title": "Your may_open, model by model",
            "intro": "A row for each made-up model of `C.SCORES`, with a bar for its score on each evaluation and a "
                     "dashed line at the limit of `C.LIMITS`, 50 for each; on the right, what your "
                     "`may_open(scores, C.LIMITS)` gives: yes for `True`, no for `False`. A dashed outline: where "
                     "yours differs from the course.",
            "none": "Here your function gives no `True` or `False` for every model. As soon as it does, the picture "
                    "follows.",
            "right": "Right: only A and C stay under every limit. D has 50 for cyber, exactly at the limit, so D waits "
                     "too, by the rule of this made-up lab.",
            "at": "Right but for D, which has 50 for cyber: exactly at the limit. By the lab's rule, a score at the "
                  "limit is too high. Which sign holds for two equal numbers too?",
            "opposite": "Yours says yes and no the wrong way round for some models: your function stops at a score "
                        "under its limit. Which way round does your comparison go?",
            "always": "Every model of yours gets no: your condition always holds. Does it compare a score with its "
                      "limit?",
            "never": "Every model of yours gets yes: your condition never holds. Does it compare a score with its "
                     "limit?",
            "off": "Some models differ from the course. Does your function say no as soon as a score is at its limit "
                   "or above?",
            "elsewhere": "Right with these limits, but not in every case of the check. Does your function use the "
                         "limit of each evaluation, whatever it is?",
            "heads": ["model", "may open"],
            "yes": "yes",
            "no": "no",
            "count": "right for {n} of 5 models",
        },
        "yours": {"more_open": "your more_open", "released": "your released", "may_open": "your may_open"},
        "alt": {"more_open": "Your more_open for each pair of levels of C.GRADIENT, row by row: {rows}.",
                "released": "Your released for each month of 2019 with C.GPT2: {rows}.",
                "may_open": "Your may_open for each model of C.SCORES with C.LIMITS: {rows}."},
    },
    "nl": {
        "more_open": {
            "title": "Jouw more_open, per paar",
            "intro": "Een rij voor elk niveau `a` van `C.GRADIENT` en een kolom voor elk niveau `b`, op plaats van 0 "
                     "tot 5, met wat jouw `more_open(a, b, C.GRADIENT)` geeft: ja voor `True`, nee voor `False`. Een "
                     "gestreepte rand: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie niet voor elk paar `True` of `False`. De afbeelding volgt "
                    "zodra je functie dat doet.",
            "right": "Goed: ja in de 15 vakjes onder de diagonaal, waar `a` verder op de gradient ligt dan `b`. Op de "
                     "diagonaal komt een niveau zichzelf tegen, en geen niveau is opener dan zichzelf.",
            "opposite": "Jouw ja-vakjes staan boven de diagonaal: je functie zegt wanneer `a` meer gesloten is. Welke "
                        "kant op hoort je vergelijking?",
            "same": "Goed onder de diagonaal, alleen zegt jouw diagonaal ook ja: een niveau is niet opener dan "
                    "zichzelf. Welk teken laat twee gelijke plaatsen weg?",
            "names": "Jouw vakjes volgen de namen van A tot Z, niet de gradient. Welke methode geeft de plaats van een "
                     "niveau?",
            "always": "Elk vakje van jou zegt ja. Vergelijkt je functie nog de twee plaatsen?",
            "never": "Elk vakje van jou zegt nee. Vergelijkt je functie de plaats van `a` met de plaats van `b`?",
            "off": "Sommige vakjes verschillen van de course. Geeft je functie alleen `True` als de plaats van `a` "
                   "groter is dan de plaats van `b`?",
            "elsewhere": "Goed voor deze paren, maar niet in elk geval van de check. Gebruikt je functie de lijst in "
                         "`gradient`, wat er ook in staat?",
            "heads": ["a, het eerste niveau", "b, op plaats"],
            "yes": "ja",
            "no": "nee",
            "count": "goed voor {n} van de 36 paren",
        },
        "released": {
            "title": "Jouw released, per maand",
            "intro": "Een kolom voor elke maand van 2019: een dunne rand voor de grootte van GPT-2 op dat moment, "
                     "in miljoenen parameters, en een balk met wat jouw `released(C.GPT2, month)` geeft, met het "
                     "getal eronder. Een gestreepte rand: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie niet voor elke maand een getal. De afbeelding volgt "
                    "zodra je functie dat doet.",
            "right": "Goed: niets in januari, 124 miljoen parameters vanaf februari, en het hele model van 1,5 "
                     "miljard vanaf november: vier stappen in negen maanden.",
            "before": "Elke stap komt bij jou een maand te laat: in de maand van een stap zelf geeft je functie nog de "
                      "vorige stap. Welk teken klopt ook voor twee gelijke maanden?",
            "after": "Jouw balken lopen de verkeerde kant op: je functie houdt de stappen vanaf `month` over. Welke "
                     "kant op hoort je vergelijking?",
            "only": "Bij jou staan er alleen balken in de maanden van een stap: in de maanden ertussen vergeet je "
                    "functie de eerdere stappen. Welk teken klopt ook voor elke eerdere maand?",
            "always": "Elke balk van jou is het hele model: elke stap telt mee, de latere ook. Vergelijkt je "
                      "voorwaarde `when` met `month`?",
            "off": "Sommige maanden verschillen van de course. Klopt je voorwaarde voor een stap in `month` of "
                   "eerder, en alleen dan?",
            "elsewhere": "Goed voor deze maanden, maar niet in elk geval van de check. Werkt je functie voor elke "
                         "lijst met stappen?",
            "heads": ["miljoenen", "maand van 2019"],
            "count": "goed voor {n} van de 12 maanden",
        },
        "may_open": {
            "title": "Jouw may_open, per model",
            "intro": "Een rij voor elk verzonnen model van `C.SCORES`, met een balk voor de score op elke evaluatie "
                     "en een gestreepte lijn bij de grens van `C.LIMITS`, 50 voor elke evaluatie; rechts wat jouw "
                     "`may_open(scores, C.LIMITS)` geeft: ja voor `True`, nee voor `False`. Een gestreepte rand: waar "
                     "het jouwe verschilt van de course.",
            "none": "Hier geeft je functie niet voor elk model `True` of `False`. De afbeelding volgt "
                    "zodra je functie dat doet.",
            "right": "Goed: alleen A en C blijven onder elke grens. D heeft 50 voor cyber, precies op de grens, dus D "
                     "wacht ook, volgens de regel van dit verzonnen lab.",
            "at": "Goed, behalve voor D, met 50 voor cyber: precies op de grens. Volgens de regel van het lab is een "
                  "score op de grens te hoog. Welk teken klopt ook voor twee gelijke getallen?",
            "opposite": "Jouw ja en nee staan bij sommige modellen andersom: je functie stopt bij een score onder de "
                        "grens. Welke kant op hoort je vergelijking?",
            "always": "Elk model krijgt bij jou nee: je voorwaarde klopt altijd. Vergelijkt je voorwaarde een score "
                      "met de grens?",
            "never": "Elk model krijgt bij jou ja: je voorwaarde klopt nooit. Vergelijkt je voorwaarde een score met "
                     "de grens?",
            "off": "Sommige modellen verschillen van de course. Zegt je functie nee zodra een score op de grens ligt "
                   "of erboven?",
            "elsewhere": "Goed met deze grenzen, maar niet in elk geval van de check. Gebruikt je functie de grens van "
                         "elke evaluatie, welke grens het ook is?",
            "heads": ["model", "mag open"],
            "yes": "ja",
            "no": "nee",
            "count": "goed voor {n} van de 5 modellen",
        },
        "yours": {"more_open": "jouw more_open", "released": "jouw released", "may_open": "jouw may_open"},
        "alt": {"more_open": "Jouw more_open voor elk paar niveaus van C.GRADIENT, per rij: {rows}.",
                "released": "Jouw released voor elke maand van 2019 met C.GPT2: {rows}.",
                "may_open": "Jouw may_open voor elk model van C.SCORES met C.LIMITS: {rows}."},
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


def _bools(got, n: int) -> list | None:
    """The learner's values as a list of n bools, or None when one of them is not True or False."""
    if type(got) is not list or len(got) != n:
        return None
    got = [_py(v) for v in got]
    return got if all(isinstance(v, bool) for v in got) else None


_GX0, _GS = 150.0, 26.0   # more_open: the left edge of the grid and the step between two columns


def more_open_picture(seen) -> str:
    """A grid with a row for each level a and a column for each level b, each cell holding the learner's answer to
    more_open(a, b, C.GRADIENT): yes or no."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["more_open"]
    fn = _fn(seen)
    got = _call(lambda: [fn(a, b, list(GRADIENT)) for a in GRADIENT for b in GRADIENT]) if fn else None
    flat = _bools(got, len(GRADIENT) ** 2)
    if flat is None:
        return _none(w)
    n = len(GRADIENT)
    want = [more_open(a, b, GRADIENT) for a in GRADIENT for b in GRADIENT]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = flat != want
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_GX0 + (n * _GS - 2) / 2, 40, heads[1], 8, 700, ink2, "middle")]
    for k in range(n):
        parts.append(_t(_GX0 + k * _GS + 12, 52, str(k), 8, 600, ink3, "middle"))
    y0, row = 58.0, 16.0
    right_ = 0
    alt_rows = []
    for i, a in enumerate(GRADIENT):
        y = y0 + i * row
        parts.append(_t(8, y + 8.5, f"{i}  {a}", 8.5, 500, ink2, font=_MONO))
        cells = []
        for k in range(n):
            mine, good = flat[i * n + k], flat[i * n + k] == want[i * n + k]
            right_ += good
            text_ = w["yes"] if mine else w["no"]
            parts += _number_cell(_GX0 + k * _GS, y, text_, good)
            cells.append(text_)
        alt_rows.append(f"{a} " + " ".join(cells))
    height = _foot(w, parts, y0 + n * row + 4, right_, off, [])
    if off:
        def each(test):
            return [test(i, k, a, b) for i, a in enumerate(GRADIENT) for k, b in enumerate(GRADIENT)]
        if flat == each(lambda i, k, a, b: i < k):
            key = "opposite"
        elif flat == each(lambda i, k, a, b: i >= k):
            key = "same"
        elif flat == each(lambda i, k, a, b: a > b):
            key = "names"
        elif all(flat):
            key = "always"
        elif not any(flat):
            key = "never"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, more_open):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("more_open", lang, parts, height, off, alt_rows, note)


_RX0, _RS, _RW = 48.0, 22.0, 14.0   # released: the left edge of the first bar, the step between two months, a bar
_RTOP, _RH, _RMAX = 52.0, 80.0, 1600.0   # released: the top of the bars, their height, and the size at the top


def _ry(v: float) -> float:
    return _RTOP + _RH - max(0.0, min(v, _RMAX)) / _RMAX * _RH


def released_picture(seen) -> str:
    """A column for each month of 2019, with an outline for the size of GPT-2 that was out by then, a bar for the
    learner's, and the learner's number under it."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["released"]
    fn = _fn(seen)
    got = _call(lambda: [fn(list(GPT2), m) for m in MONTHS]) if fn else None
    got = [_py(v) for v in got] if type(got) is list else None
    if got is None or any(isinstance(v, bool) or not isinstance(v, (int, float)) or math.isnan(v) for v in got):
        return _none(w)
    want = [released(GPT2, m) for m in MONTHS]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    heads = w["heads"]
    bottom = _RTOP + _RH
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _line(_RX0 - 4, bottom, _RX0 + 11 * _RS + _RW + 4, bottom, ink3, 0.8)]
    for v in (0, 500, 1000, 1500):
        parts += [_t(_RX0 - 7, _ry(v) + 3, str(v), 8, 500, ink3, "end"), _line(_RX0 - 5, _ry(v), _RX0 - 3, _ry(v), ink3, 0.8)]
    right_ = 0
    alt_rows = []
    for k, month in enumerate(MONTHS):
        x = _RX0 + k * _RS
        good = got[k] == want[k]
        right_ += good
        if want[k]:
            parts.append(_rect(x - 2, _ry(want[k]), _RW + 4, bottom - _ry(want[k]), "none", ink3, rx=1))
        if got[k] > 0:
            parts.append(_rect(x, _ry(got[k]), _RW, bottom - _ry(got[k]), "var(--ea-pred-wash)" if good
                               else "var(--ea-loss-wash)", pred if good else loss, rx=1))
        text_ = _cut(_num(float(got[k])), 4)
        parts += [_t(x + _RW / 2, bottom + 10, str(month), 8, 500, ink3, "middle")]
        parts += _number_cell(x - 3, bottom + 15, text_, good, 20.0)
        alt_rows.append(f"{month} {text_}")
    parts.append(_t(_RX0 + 11 * _RS + _RW, 40, heads[1], 8, 700, ink2, "end"))
    height = _foot(w, parts, bottom + 32, right_, off, [])
    if off:
        def each(test):
            return [max([s for m, s in GPT2 if test(m, month)], default=0) for month in MONTHS]
        if got == each(lambda m, month: m < month):
            key = "before"
        elif got == [([s for m, s in GPT2 if m >= month] or [0])[-1] for month in MONTHS]:
            key = "after"
        elif got == each(lambda m, month: m == month):
            key = "only"
        elif got == [GPT2[-1][1]] * len(MONTHS):
            key = "always"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, released):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("released", lang, parts, height, off, alt_rows, note)


def _num(v: float) -> str:
    """A number of the learner's in a cell: a whole number without a fraction, anything else to one digit."""
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return str(int(v)) if v == int(v) else f"{v:.1f}"


_PX0, _PS, _PW = 40.0, 78.0, 70.0   # may_open: the left edge of the first evaluation, the step, the width of a bar


def may_open_picture(seen) -> str:
    """A row for each made-up model, with a bar for each of its scores and a dashed line at each limit, and the
    learner's answer to may_open on the right: yes or no."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["may_open"]
    fn = _fn(seen)
    models = list(SCORES)
    got = _call(lambda: [fn(dict(SCORES[m]), dict(LIMITS)) for m in models]) if fn else None
    mine = _bools(got, len(models))
    if mine is None:
        return _none(w)
    want = [may_open(SCORES[m], LIMITS) for m in models]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t(_CX, 40, heads[1], 8, 700, ink2, "middle")]
    for j, name in enumerate(EVALS):
        parts.append(_t(_PX0 + j * _PS, 40, name, 8, 700, ink2, font=_MONO))
    y0, row = 48.0, 16.0
    for j, name in enumerate(EVALS):
        x = _PX0 + j * _PS + LIMITS[name] / 100 * _PW
        parts.append(_line(x, y0 - 2, x, y0 + len(models) * row - 3, ink2, 0.9, "2 2"))
    right_ = 0
    alt_rows = []
    for r, model in enumerate(models):
        y = y0 + r * row
        parts.append(_t(12, y + 8.5, model, 8.5, 700, ink2, "middle"))
        for j, name in enumerate(EVALS):
            x, score = _PX0 + j * _PS, SCORES[model][name]
            bar = score / 100 * _PW
            parts += [_rect(x, y + 2, bar, 6, "var(--ea-inset)", ink3, rx=1),
                      _t(x + bar + 3, y + 8.5, str(score), 8, 500, ink3)]
        good = mine[r] == want[r]
        right_ += good
        text_ = w["yes"] if mine[r] else w["no"]
        parts += _number_cell(_CX - 12, y - 0.5, text_, good)
        alt_rows.append(f"{model} " + " ".join(f"{n} {SCORES[model][n]}" for n in EVALS) + f" {text_}")
    height = _foot(w, parts, y0 + len(models) * row + 4, right_, off, [])
    if off:
        def each(test):
            return [all(not test(SCORES[m][n], LIMITS[n]) for n in LIMITS) for m in models]
        if mine == each(lambda s, lim: s > lim):
            key = "at"
        elif mine == each(lambda s, lim: s < lim):
            key = "opposite"
        elif not any(mine):
            key = "always"
        elif all(mine):
            key = "never"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, may_open):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("may_open", lang, parts, height, off, alt_rows, note)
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


_GRADIENT = Named(GRADIENT, "C.GRADIENT")
_THREE = _named(["closed", "API", "open weights"])
_GPT2 = Named(GPT2, "C.GPT2")
_OTHER = _named([(3, 100), (6, 400), (12, 1600)])
_LIMITS = Named(LIMITS, "C.LIMITS")
_STRICT = _named({"bio": 30, "cyber": 60, "autonomy": 80})


def _scores(model: str) -> Named:
    return Named(SCORES[model], f'C.SCORES["{model}"]')


# exercise 1: more_open, whether level a is more open than level b
def _mo(fill: str) -> str:
    return f"def more_open(a, b, gradient):\n    return {fill}\n"


_MO_START = _mo("...")
_MO = _mo("gradient.index(a) > gradient.index(b)")
_MO_SAME = _mo("gradient.index(a) >= gradient.index(b)")
_MO_LESS = _mo("gradient.index(a) < gradient.index(b)")
_MO_NAMES = _mo("a > b")
_MO_DIFF = _mo("gradient.index(a) - gradient.index(b)")
_MO_TEXT = _mo('"gradient.index(a) > gradient.index(b)"')
_MO_QUOTED = _mo('gradient.index("a") > gradient.index("b")')
_MO_SQUARE = _mo("gradient[a] > gradient[b]")


# exercise 2: released, the largest model that is out in a given month of a staged release
def _re(fill: str) -> str:
    return ("def released(stages, month):\n    largest = 0\n    for when, size in stages:\n"
            f"        if {fill}:\n            largest = size\n    return largest\n")


_RE_START = _re("...")
_RE = _re("when <= month")
_RE_BEFORE = _re("when < month")
_RE_AFTER = _re("when >= month")
_RE_ONLY = _re("when == month")
_RE_SIZE = _re("size <= month")
_RE_TEXT = _re('"when <= month"')
_RE_NAME = _re('when <= "month"')


# exercise 3: may_open, whether every score stays under its limit
def _mp(fill: str) -> str:
    return ("def may_open(scores, limits):\n    for name in limits:\n"
            f"        if {fill}:\n            return False\n    return True\n")


_MP_START = _mp("...")
_MP = _mp("scores[name] >= limits[name]")
_MP_FIXED = _mp("scores[name] >= 50")
_MP_AT = _mp("scores[name] > limits[name]")
_MP_LESS = _mp("scores[name] < limits[name]")
_MP_KEYS = _mp('scores["name"] >= limits["name"]')
_MP_TEXT = _mp('"scores[name] >= limits[name]"')

# The visible cases of more_open compare two different levels, so that >= gives the same; a hidden case compares a
# level with itself. The visible months of released fall between two stages, so that < gives the same; the hidden
# cases ask for the month of a stage itself. The visible cases of may_open use C.LIMITS, with 50 for every evaluation,
# so that a function with a fixed 50 gives the same; the hidden cases use other limits.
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




def _number(got, text_) -> bool:
    """The learner's function gives a number, not True or False."""
    return isinstance(got, (int, float)) and not isinstance(got, bool)


def _text(got, text_) -> bool:
    """The learner's function gives a piece of text."""
    return isinstance(got, str)


def _quoted_if(got, text_) -> bool:
    """A condition in quotes: an if whose test is a piece of text."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(n, ast.If) and isinstance(n.test, ast.Constant) and isinstance(n.test.value, str)
               for n in ast.walk(tree))


EXERCISES = {
    "more_open": FunctionBox(
        name="more_open",
        function="more_open",
        start=_MO_START,
        solution=_MO,
        visible=[(_named("API"), _named("hosted"), _GRADIENT), (_named("staged"), _named("fully open"), _GRADIENT)],
        hidden=[(_named("fully open"), _named("fully closed"), _GRADIENT), (_named("hosted"), _named("hosted"), _GRADIENT),
                (_named("downloadable"), _named("API"), _GRADIENT), (_named("fully closed"), _named("staged"), _GRADIENT),
                (_named("open weights"), _named("API"), _THREE), (_named("closed"), _named("closed"), _THREE)],
        show=_shown,
        first=[_DOTS],
        picture=more_open_picture,
        mistakes=[
            Mistake("opposite", wrong=_MO_LESS,
                    en="`{call}` gives {got}, and it should give {want}: with `<`, your function says whether `a` is "
                       "more closed than `b`. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `<` zegt je functie of `a` meer gesloten is "
                       "dan `b`. Welke kant op hoort de vergelijking?"),
            Mistake("names", wrong=_MO_NAMES,
                    en="`{call}` gives {got}, and it should give {want}: `a > b` compares the two names from A to Z, "
                       "not their places on the gradient. Which method gives the place of a level in `gradient`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `a > b` vergelijkt de twee namen van A tot Z, "
                       "niet de plaatsen op de gradient. Welke methode geeft de plaats van een niveau in `gradient`?"),
            Mistake("number", matches=_number,
                    en="`{call}` gives {got}: a number, not `True` or `False`. `gradient.index(a)` is the place of "
                       "`a`; which sign compares it with the place of `b`?",
                    nl="`{call}` geeft {got}: een getal, geen `True` of `False`. `gradient.index(a)` is de plaats van "
                       "`a`; met welk teken vergelijk je deze plaats met de plaats van `b`?"),
            Mistake("text", matches=_text,
                    en="`{call}` gives {got}: with quotes, your function gives a piece of text, not `True` or "
                       "`False`. What happens without the quotes?",
                    nl="`{call}` geeft {got}: met aanhalingstekens geeft je functie een stuk tekst, geen `True` of "
                       "`False`. Wat gebeurt er zonder de aanhalingstekens?"),
            Mistake("quoted", error=_value_error("is not in list"),
                    en="With `{call}`, your function stops with a `ValueError`: `\"a\"` with quotes is the text a, "
                       "and that is not a level of `gradient`. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `ValueError`: `\"a\"` met aanhalingstekens is de tekst "
                       "a, en dat is geen niveau van `gradient`. Wat gebeurt er zonder de aanhalingstekens?"),
            Mistake("square", error=_type_error("list indices"),
                    en="With `{call}`, your function stops with a `TypeError`: `gradient[a]` asks for the item at "
                       "place `a`, and a place is a whole number, not a name. Which method goes the other way, from a "
                       "level to its place?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `gradient[a]` vraagt het item op plaats "
                       "`a`, en een plaats is een heel getal, geen naam. Welke methode werkt andersom, van een niveau "
                       "naar de plaats?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a comparison of the places of `a` and `b` in `gradient`.",
                      "nl": "Vervang de `...` door een vergelijking van de plaatsen van `a` en `b` in `gradient`."},
            "arguments": _args_text("a, b, gradient", {"en": "two levels and a list of levels",
                                                       "nl": "twee niveaus en een lijst met niveaus"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function compare "
                            "`gradient.index(a)` with `gradient.index(b)`, and give `True` only when the place of "
                            "`a` is larger?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je functie `gradient.index(a)` "
                            "met `gradient.index(b)`, en geeft je functie alleen `True` als de plaats van `a` groter "
                            "is?"},
            "almost": {"en": "Right for the cases the check shows first, which compare two different levels. But "
                             "`{call}` gives {got}, and it should give {want}. Is a level more open than itself?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met twee verschillende niveaus. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Is een niveau opener dan zichzelf?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the 36 pairs have a first level "
                              "that is more open?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in hoeveel van de 36 paren is het eerste "
                              "niveau opener?"},
        },
    ),
    "released": FunctionBox(
        name="released",
        function="released",
        start=_RE_START,
        solution=_RE,
        visible=[(_GPT2, _named(6)), (_GPT2, _named(1))],
        hidden=[(_GPT2, _named(11)), (_GPT2, _named(12)), (_GPT2, _named(8)), (_OTHER, _named(6)),
                (_OTHER, _named(2)), (_OTHER, _named(12))],
        show=_shown,
        first=[_DOTS],
        picture=released_picture,
        mistakes=[
            Mistake("after", wrong=_RE_AFTER,
                    en="`{call}` gives {got}, and it should give {want}: with `>=`, your function keeps the stages in "
                       "`month` or later. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>=` houdt je functie de stappen in `month` "
                       "of later over. Welke kant op hoort de vergelijking?"),
            Mistake("only", wrong=_RE_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: with `==`, only a stage in exactly that month "
                       "counts, so a month between two stages gives 0. What about the stages before it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `==` telt alleen een stap in precies deze "
                       "maand, dus geeft een maand tussen twee stappen 0. En de eerdere stappen?"),
            Mistake("size", wrong=_RE_SIZE,
                    en="`{call}` gives {got}, and it should give {want}: your function compares the size of a stage "
                       "with the month. Which name holds the month of a stage?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt de grootte van een stap "
                       "met de maand. Welke naam bevat de maand van een stap?"),
            Mistake("text", matches=_quoted_if, en=_TEXT_MISTAKE["en"], nl=_TEXT_MISTAKE["nl"]),
            Mistake("always", wrong=_re("True"),
                    en="`{call}` gives {got}, and it should give {want}: your condition always holds, so every stage "
                       "counts, the later ones too. Does it still compare `when` with `month`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt altijd, dus telt elke stap "
                       "mee, de latere ook. Vergelijkt je voorwaarde nog `when` met `month`?"),
            Mistake("name", error=_type_error("'<='", "'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `\"month\"` with quotes is a piece of "
                       "text, and Python cannot compare a number with a text. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `\"month\"` met aanhalingstekens is een "
                       "stuk tekst, en Python kan een getal niet met een tekst vergelijken. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the stage came out in `month` or before.",
                      "nl": "Vervang de `...` door een voorwaarde: de stap kwam uit in `month` of eerder."},
            "arguments": _args_text("stages, month", {"en": "a list of stages and a month",
                                                      "nl": "een lijst met stappen en een maand"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for a stage "
                            "whose month `when` is `month` or earlier, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor een stap met een "
                            "maand `when` die gelijk is aan `month` of eerder valt, en alleen dan?"},
            "almost": {"en": "Right for the cases the check shows first, which ask for a month between two stages. "
                             "But `{call}` gives {got}, and it should give {want}. Is a stage out in the month it "
                             "came out?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met een maand tussen twee "
                             "stappen. Alleen geeft `{call}` {got}, en het moet {want} zijn. Is een stap uit in de "
                             "maand waarin de stap uitkwam?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in how many months of 2019 was a model of "
                              "GPT-2 out?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in hoeveel maanden van 2019 was er een "
                              "model van GPT-2 uit?"},
        },
    ),
    "may_open": FunctionBox(
        name="may_open",
        function="may_open",
        start=_MP_START,
        solution=_MP,
        visible=[(_scores("A"), _LIMITS), (_scores("B"), _LIMITS)],
        hidden=[(_scores("C"), _LIMITS), (_scores("D"), _LIMITS), (_scores("E"), _LIMITS), (_scores("C"), _STRICT),
                (_scores("A"), _STRICT)],
        show=_shown,
        first=[_DOTS],
        picture=may_open_picture,
        mistakes=[
            Mistake("opposite", wrong=_MP_LESS,
                    en="`{call}` gives {got}, and it should give {want}: with `<`, your function says no as soon as a "
                       "score is under its limit. Which way round does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `<` zegt je functie nee zodra een score "
                       "onder de grens blijft. Welke kant op hoort de vergelijking?"),
            Mistake("at-limit", wrong=_MP_AT,
                    en="`{call}` gives {got}, and it should give {want}: with `>`, a score exactly at its limit "
                       "passes. In the lab's rule, a score at the limit is already too high: which sign holds for two "
                       "equal numbers too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>` komt een score precies op de grens "
                       "erdoor. In de regel van het lab is een score op de grens al te hoog: welk teken klopt ook "
                       "voor twee gelijke getallen?"),
            Mistake("keys", error=_key_error(("name",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"name\"` with quotes is a key named "
                       "name, and the scores have none. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"name\"` met aanhalingstekens is een key "
                       "met de naam name, en de scores hebben zo'n key niet. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
            Mistake("text", matches=_quoted_if, en=_TEXT_MISTAKE["en"], nl=_TEXT_MISTAKE["nl"]),
            Mistake("always", wrong=_mp("True"),
                    en="`{call}` gives {got}, and it should give {want}: your condition always holds, so your function "
                       "says no to every model. Does it still compare a score with its limit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt altijd, dus zegt je functie "
                       "nee tegen elk model. Vergelijkt je voorwaarde nog een score met de grens?"),
            Mistake("never", wrong=_mp("False"),
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so your function "
                       "says yes to every model. Does it compare a score with its limit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, dus zegt je functie "
                       "ja tegen elk model. Vergelijkt je voorwaarde een score met de grens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the score of `name` is at its limit or above.",
                      "nl": "Vervang de `...` door een voorwaarde: de score van `name` ligt op de grens of erboven."},
            "arguments": _args_text("scores, limits", {"en": "the scores of a model and the limits",
                                                       "nl": "de scores van een model en de grenzen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when "
                            "`scores[name]` is at `limits[name]` or above, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als `scores[name]` "
                            "op `limits[name]` ligt of erboven, en alleen dan?"},
            "almost": {"en": "Right for the cases the check shows first, which use `C.LIMITS`, with 50 for every "
                             "evaluation. But `{call}` gives {got}, and it should give {want}. Does your function use "
                             "the limit of each evaluation, whatever it is?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met `C.LIMITS`: 50 voor elke "
                             "evaluatie. Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je functie de "
                             "grens van elke evaluatie, welke grens het ook is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the five models may the lab release "
                              "as open weights, by its rule?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke van de vijf modellen mag het lab "
                              "als open weights vrijgeven, volgens de eigen regel?"},
        },
    ),
}

REQUIRED = ["more_open", "released", "may_open", "recall"]

CASES = [
    ("more_open", _MO_START, "empty", None),
    ("more_open", "", "empty", None),
    ("more_open", _MO, "correct", None),
    ("more_open", _mo("gradient.index(b) < gradient.index(a)"), "correct", None),
    ("more_open", _mo("not gradient.index(a) <= gradient.index(b)"), "correct", None),
    ("more_open", _mo("gradient.index(a) - gradient.index(b) > 0"), "correct", None),
    ("more_open", _MO_SAME, "almost", None),
    ("more_open", _MO_LESS, "wrong", "opposite"),
    ("more_open", _MO_NAMES, "wrong", "names"),
    ("more_open", _MO_DIFF, "wrong", "number"),
    ("more_open", _mo("gradient.index(a)"), "wrong", "number"),
    ("more_open", _MO_TEXT, "wrong", "text"),
    ("more_open", _mo("True"), "wrong", None),
    ("more_open", _MO_QUOTED, "error", "quoted"),
    ("more_open", _MO_SQUARE, "error", "square"),
    ("more_open", _mo("gradient.index(a) > gradient.index(c)"), "error", None),
    ("more_open", _mo("gradient.index(a) > gradient.index(b"), "error", None),
    ("more_open", _MO.replace("def more_open(a, b, gradient):", "def more_open(a, b):"), "error", "arguments"),
    ("more_open", _MO.replace("    return ", "    if len(gradient) == -1:\n        return "), "wrong", "unreached"),
    ("more_open", _MO.replace("return ", "answer = "), "wrong", "no-return"),
    ("more_open", _mo("print(gradient.index(a) > gradient.index(b))").replace("return print", "print"), "wrong",
     "prints"),
    ("more_open", _MO + "    more = ...\n", "wrong", "dots-left"),
    ("more_open", "x = 1\n", "wrong", "no-function"),
    ("released", _RE_START, "empty", None),
    ("released", "", "empty", None),
    ("released", _RE, "correct", None),
    ("released", _re("month >= when"), "correct", None),
    ("released", _re("not when > month"), "correct", None),
    ("released", "def released(stages, month):\n    sizes = [size for when, size in stages if when <= month]\n"
                 "    return max(sizes, default=0)\n", "correct", None),
    ("released", _RE_BEFORE, "almost", None),
    ("released", _RE_AFTER, "wrong", "after"),
    ("released", _RE_ONLY, "wrong", "only"),
    ("released", _RE_SIZE, "wrong", "size"),
    ("released", _RE_TEXT, "wrong", "text"),
    ("released", _re("True"), "wrong", "always"),
    ("released", _re("month"), "wrong", "always"),
    ("released", _RE_NAME, "error", "name"),
    ("released", _re("when <= mont"), "error", None),
    ("released", _re("when <= month)"), "error", None),
    ("released", _RE.replace("def released(stages, month):", "def released(stages):"), "error", "arguments"),
    ("released", _RE.replace("    return largest\n", "    if len(stages) == -1:\n        return largest\n"), "wrong",
     "unreached"),
    ("released", _RE.replace("return largest", "answer = largest"), "wrong", "no-return"),
    ("released", _RE.replace("return largest", "print(largest)"), "wrong", "prints"),
    ("released", _RE + "    more = ...\n", "wrong", "dots-left"),
    ("released", "x = 1\n", "wrong", "no-function"),
    ("may_open", _MP_START, "empty", None),
    ("may_open", "", "empty", None),
    ("may_open", _MP, "correct", None),
    ("may_open", _mp("limits[name] <= scores[name]"), "correct", None),
    ("may_open", _mp("not scores[name] < limits[name]"), "correct", None),
    ("may_open", "def may_open(scores, limits):\n    return all(scores[name] < limits[name] for name in limits)\n",
     "correct", None),
    ("may_open", _MP_FIXED, "almost", None),
    ("may_open", _MP_AT, "wrong", "at-limit"),
    ("may_open", _MP_LESS, "wrong", "opposite"),
    ("may_open", _MP_TEXT, "wrong", "text"),
    ("may_open", _mp("True"), "wrong", "always"),
    ("may_open", _mp("False"), "wrong", "never"),
    ("may_open", _MP_KEYS, "error", "keys"),
    ("may_open", _mp("scores[name] >= limits"), "error", None),
    ("may_open", _mp("scores[nam] >= limits[name]"), "error", None),
    ("may_open", _mp("scores[name] >= limits[name]:"), "error", None),
    ("may_open", _MP.replace("def may_open(scores, limits):", "def may_open(scores):"), "error", "arguments"),
    ("may_open", _MP.replace("return False", "answer = False").replace("return True", "answer = True"), "wrong",
     "no-return"),
    ("may_open", _MP.replace("return False", "print(False)").replace("return True", "print(True)"), "wrong",
     "prints"),
    ("may_open", _MP + "    more = ...\n", "wrong", "dots-left"),
    ("may_open", "x = 1\n", "wrong", "no-function"),
]
