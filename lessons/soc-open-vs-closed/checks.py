# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-open-vs-closed: score gives the openness score of a model, the points of its parts on
the course's own scale; open_count counts the models that are fully open on one part; openwashed gives the models
whose makers call them open while they score under a bar.

Sources, read on 4 December 2026.
- Radboud University, research news, 3 July 2024,
  https://www.ru.nl/en/research/research-news/open-washing-generative-ai-how-meta-google-and-others-feign-openness:
  Andreas Liesenfeld and Mark Dingemanse "surveyed 45 text and text-to-image models that bill themselves as open.";
  the practice they name is "claiming brownie points for openness while evading actual scrutiny."; "smaller players
  like AllenAI (with OLMo) and BigScience Workshop + HuggingFace (with BloomZ) often go the extra mile"; the page
  names Meta, Microsoft and Mistral among the corporations that "strategically co-opt terms like" open source; the
  AI Act "provides special exemptions for 'open source' models, but doesn't offer a clear definition of the term", so
  "if models count as open, model providers face less onerous requirements"; Liesenfeld: "We don't see openness as an
  all-or-nothing phenomenon, but as composite". The paper: Rethinking Open Source Generative AI: Open-Washing and the
  EU AI Act (FAccT 2024).
- European Open Source AI Index, About, https://osai-index.eu/about: it "distinguishes 14 dimensions of maximal
  openness, from training datasets to scientific and technical documentation"; "It is part of the Centre of Language
  and Speech Technology, Radboud University, The Netherlands."; "The unclear definition of openness in the domain of
  generative AI creates loopholes for overclaiming openness".
- European Open Source AI Index, Mark Dingemanse and Andreas Liesenfeld, Introducing the European Open Source AI
  Index, 24 February 2025, https://osai-index.eu/news/introducing-eu-osai-index: it "gathers information on the
  openness of generative AI systems in terms of three broad categories" (availability, documentation and access);
  "Openness is gradient." "Openness is composite."
- European Open Source AI Index, Mark Dingemanse, Llama and BloomZ: shades of openness, 12 October 2024,
  https://osai-index.eu/guides/llama-vs-bloom-openness: "Both systems make available model weights"; "The BloomZ
  source code is released under Apache 2.0"; of Llama: "It is at best open weights, and is closed in almost all other
  aspects."; "the open source claim of BloomZ is well-founded."
- European Open Source AI Index, Nityaa Kalra, Weighting Openness Criteria Across Different AI Domains, 4 August
  2025, https://osai-index.eu/guides/weighing-openness: "This practice, sometimes called openwashing, goes against the
  very principles that true openness is meant to uphold."
- Andreas Liesenfeld, Alianda Lopez and Mark Dingemanse, Opening up ChatGPT: Tracking openness, transparency, and
  accountability in instruction-tuned text generators, arXiv 2307.05532, 8 July 2023,
  https://arxiv.org/abs/2307.05532: "openness is differentiated"; "few share the all-important instruction-tuning";
  "careful scientific documentation is exceedingly rare."
- David Gray Widder, Meredith Whittaker and Sarah Myers West, Why 'open' AI systems are actually closed, and why this
  matters, Nature 635 (2024), abstract as quoted by infoDOCKET, 30 November 2024,
  https://infodocket.com/2024/11/30/journal-article-why-open-ai-systems-are-actually-closed-and-why-this-matters:
  "three main affordances of 'open' AI, namely transparency, reusability, and extensibility"; "maximally 'open' AI
  allows some forms of oversight and experimentation on top of existing models."; "openness alone does not perturb
  the concentration of power in AI."; "rhetoric around 'open' AI is frequently wielded in ways that exacerbate rather
  than reduce concentration of power".
- David Gray Widder, Sarah West and Meredith Whittaker, Open (For Business): Big Tech, Concentrated Power, and the
  Political Economy of Open AI, SSRN 4543807, 17 August 2023, https://papers.ssrn.com/abstract=4543807: even the most
  open systems "do not, on their own, ensure democratic access to or meaningful competition in AI"; "the resources
  needed to build AI from scratch, and to deploy large AI systems at scale, remain 'closed'".

The seven models, their levels and what their makers call them are made up by the course, and so is the scale of 1,
0.5 and 0 points; the European Open Source AI Index judges real models on more dimensions. The names a learner's
function gives are escaped with html.escape before a picture shows them.
"""


import ast
import copy
import html
import math
import re

import numpy as np
import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-open-vs-closed"
LANGS = ("en", "nl")

# the parts of a model release that the course's small openness index looks at: three that can be made available, two
# that document the model, and the license; the European Open Source AI Index looks at 14 dimensions
PARTS = ["weights", "code", "data", "paper", "model card", "license"]
# the course's own scale: a part that is fully open counts 1, a part that is partly open counts half, a closed part 0
POINTS = {"open": 1, "partial": 0.5, "closed": 0}
# the words a maker uses to call a model open
OPEN_WORDS = ["open", "open source"]
BAR = 3   # half of the most a model can score: 6 parts of 1 point


def _model(*levels: str) -> dict:
    """A made-up model: the level of each part of PARTS, in order."""
    return dict(zip(PARTS, levels))


# seven models made up by the course, named after stones, with the level of each part
MODELS = {
    "quartz": _model("open", "open", "open", "open", "open", "open"),
    "basalt": _model("open", "open", "partial", "open", "open", "open"),
    "slate": _model("open", "partial", "closed", "partial", "open", "partial"),
    "flint": _model("open", "closed", "closed", "closed", "partial", "partial"),
    "mica": _model("open", "closed", "closed", "partial", "open", "open"),
    "jade": _model("closed", "closed", "closed", "partial", "partial", "closed"),
    "opal": _model("partial", "closed", "closed", "closed", "partial", "partial"),
}
# what the maker of each model calls it
CLAIMS = {"quartz": "open source", "basalt": "open source", "slate": "open", "flint": "open source",
          "mica": "open weights", "jade": "closed", "opal": "open"}


def score(model):
    total = 0
    for part, level in model.items():
        total = total + POINTS[level]
    return total


def open_count(models, part):
    count = 0
    for name, model in models.items():
        if model[part] == "open":
            count = count + 1
    return count


def openwashed(models, claims, bar):
    found = []
    for name, model in models.items():
        if claims[name] in OPEN_WORDS and score(model) < bar:
            found.append(name)
    return found


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up models."""
    scores = {name: score(m) for name, m in MODELS.items()}
    return {
        "scores": scores,
        "most": len(PARTS),
        "counts": {part: open_count(MODELS, part) for part in PARTS},
        "washed": openwashed(MODELS, CLAIMS, BAR),
        "washed_4": openwashed(MODELS, CLAIMS, 4),
        "honest": [n for n in MODELS if CLAIMS[n] in OPEN_WORDS and scores[n] >= BAR],
        "weights_only": [n for n, m in MODELS.items() if m["weights"] == "open" and m["data"] == "closed"
                         and m["code"] == "closed"],
        "order": sorted(MODELS, key=lambda n: -scores[n]),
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
        "title": "Seven made-up models, part by part",
        "score": "score",
        "called": "called",
        "washed": "called open, under 3 of 6",
        "legend": ("open: 1", "partial: 0.5", "closed: 0"),
        "source": ("Made-up models; the scale of 1, 0.5 and 0 is the course's own.",
                   "After the European Open Source AI Index, Radboud University."),
        "alt": "A grid of seven made-up models and six parts, each part open, partial or closed. Scores: {rows}. "
               "{washed} are called open and score under {bar} of {most}.",
        "and": "and",
    },
    "nl": {
        "title": "Zeven verzonnen modellen, deel voor deel",
        "score": "score",
        "called": "claim",
        "washed": "heet open, onder 3 van 6",
        "legend": ("open: 1", "gedeeltelijk: 0,5", "gesloten: 0"),
        "source": ("Verzonnen modellen; de schaal van 1, 0,5 en 0 is van de course.",
                   "Naar de European Open Source AI Index, Radboud Universiteit."),
        "alt": "Een rooster van zeven verzonnen modellen en zes delen, elk deel open, gedeeltelijk of gesloten. "
               "Scores: {rows}. {washed} heten open en scoren onder {bar} van {most}.",
        "and": "en",
    },
}


def _dec(v, lang: str) -> str:
    """A score as the text writes it: a whole number without a fraction, a half with a point in English and a comma
    in Dutch."""
    v = float(v)
    text_ = str(int(v)) if v == int(v) else f"{v:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _cell(parts: list, x: float, y: float, level: str, size: float = 12.0) -> None:
    """One part of a model as a square: filled when open, half filled when partial, an outline when closed."""
    ink2, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    if level == "open":
        parts.append(_rect(x, y, size, size, ink2, ink2, rx=1))
    elif level == "partial":
        parts += [_rect(x, y, size / 2, size, ink2, "none", rx=0), _rect(x, y, size, size, "none", ink2, rx=1)]
    else:
        parts.append(_rect(x, y, size, size, "none", ink3, rx=1))


_COL0, _COLW = 84.0, 34.0   # idea: where the first column of models starts, and the width of a column


def idea_picture(lang: str) -> str:
    """Ink only: a grid of the seven made-up models, most open first, with a square for each part, the score and what
    the maker calls each model below, and a dashed box around the models called open that score under BAR."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    scores = {name: score(m) for name, m in MODELS.items()}
    order = sorted(MODELS, key=lambda n: -scores[n])
    washed = openwashed(MODELS, CLAIMS, BAR)
    parts = [_t(8, 14, w["title"], 11, 700, ink)]
    y0, row = 46.0, 18.0
    cols = [_COL0 + _COLW * (k + 0.5) for k in range(len(order))]
    inside = [k for k, name in enumerate(order) if name in washed]
    left, right = cols[inside[0]] - _COLW / 2 + 1, cols[inside[-1]] + _COLW / 2 - 1
    bottom = y0 + row * len(PARTS) + 50
    parts.append(_rect(left, 27, right - left, bottom - 27, "none", ink2, "3 2", rx=3))
    for k, name in enumerate(order):
        parts.append(_t(cols[k], 39, name, 8.5, 600, ink, "middle"))
    for j, part in enumerate(PARTS):
        y = y0 + j * row
        parts.append(_t(8, y + 10, part, 8, 500, ink2, font=_MONO))
        for k, name in enumerate(order):
            _cell(parts, cols[k] - 6, y + 1, MODELS[name][part])
    ys = y0 + row * len(PARTS) + 12
    parts += [_line(8, ys - 9, 322, ys - 9, ink3, 0.6), _t(8, ys, w["score"], 8, 700, ink),
              _t(8, ys + 17, w["called"], 8, 500, ink2)]
    for k, name in enumerate(order):
        parts.append(_t(cols[k], ys, _dec(scores[name], lang), 9, 700, ink, "middle"))
        for i, word in enumerate(CLAIMS[name].split(" ")):
            parts.append(_t(cols[k], ys + 17 + 10 * i, word, 8, 500, ink2, "middle"))
    parts.append(_t((left + right) / 2, bottom + 11, w["washed"], 8, 600, ink2, "middle"))
    yl = bottom + 30
    x = 8.0
    for level, label in zip(POINTS, w["legend"]):
        _cell(parts, x, yl - 8, level, 9.0)
        parts.append(_t(x + 13, yl, label, 8, 500, ink2))
        x += 13 + len(label) * 4.6 + 14
    parts += [_line(8, yl + 10, 322, yl + 10, ink3, 0.8),
              _t(8, yl + 22, w["source"][0], 8, 500, ink3),
              _t(8, yl + 33, w["source"][1], 8, 500, ink3)]
    rows = ", ".join(f"{name} {_dec(scores[name], lang)}" for name in order)
    alt = w["alt"].format(rows=rows, washed=f" {w['and']} ".join(n.capitalize() if i == 0 else n
                                                                     for i, n in enumerate(washed)),
                          bar=BAR, most=len(PARTS))
    return _svg(yl + 41, alt, parts)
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
        "yours": {"score": "your score", "open_count": "your open_count", "openwashed": "your openwashed"},
        "alt": {"score": "For seven models, the openness score your score gives, in points: {rows}.",
                "open_count": "For six parts, the number of models that open the part fully, as your open_count "
                              "gives it: {rows}.",
                "openwashed": "Seven models by score and by what their makers call them; what your openwashed finds "
                              "with a bar of 3: {rows}."},
        "score": {
            "title": "Your score, seven models",
            "intro": "For each model, its openness score on a scale from 0 to 6 points: a gray ring for the course's "
                     "score and a dot for the score your `score` gives. The dashed line is half: 3 points.",
            "none": "No picture yet: once your function gives a number for each model, it appears here.",
            "right": "Right: quartz opens every part and scores 6; flint opens only its weights, with a partly open "
                     "model card and license, and scores 2. Flint is called open source. Does a score of 2 of 6 "
                     "bear that out?",
            "counted": "Your dots all lie at 6: every part adds 1, whatever its level, so every model scores the "
                       "same. Where do the points of a level come from?",
            "only": "Your dots lie left of some rings: a partly open part adds nothing in your score. How many "
                    "points does a partial part add?",
            "off": "Some dots differ from the course's rings. Does each part add the points of its level?",
            "elsewhere": "Right for these models, but not for every case of the check. Does each part add the points "
                         "of its level?",
            "half": "half",
            "axis_x": "openness score, in points",
            "count": "right for {n} of 7 models",
        },
        "open_count": {
            "title": "Your open_count, six parts",
            "intro": "For each part, how many of the seven models open it fully: a gray bar for the course's count "
                     "and a thin bar for the count your `open_count` gives.",
            "none": "No picture yet: once your function gives a number for each part, it appears here.",
            "right": "Right: five of the seven models open their weights, and one opens its data. With open weights "
                     "you can run and adapt a model, but without its data you cannot rebuild it. Who can still train "
                     "such a model from scratch?",
            "partial": "Your bars are longer than the course's where models are partly open: your function counts a "
                       "partial part as open. Which level should a part have to count?",
            "zero": "Your bars are all empty: no model counts. Does your condition look up the part in each model?",
            "off": "Some bars differ from the course's. Do you count only the models whose part is open?",
            "elsewhere": "Right for these parts, but not for every case of the check. Do you count only the models "
                         "whose part is open?",
            "axis_x": "models that open the part fully",
            "count": "right for {n} of 6 parts",
        },
        "openwashed": {
            "title": "Your openwashed, a bar of 3",
            "intro": "Each model at its score, in the row of what its maker calls it. The shaded part holds the "
                     "models called open that score under the bar of 3. A blue dot is a model your `openwashed` "
                     "finds where it should; a purple dot is one it finds where it should not, and a purple ring "
                     "one it misses.",
            "none": "No picture yet: once your function gives a list of names, it appears here.",
            "right": "Right: flint and opal are called open, yet score under half. Slate is called open and scores "
                     "3.5, above the bar; mica scores the same and calls itself open weights, which it is. Where "
                     "would you put the bar?",
            "flip": "Your dots lie right of the bar: your function finds the models whose claim holds up. Which way "
                    "does the comparison go?",
            "off": "Some models differ from the course's. Does your function keep the models called open whose "
                   "score is under `bar`?",
            "elsewhere": "Right for a bar of 3, but not for every case of the check. Does your function use `bar`, "
                         "and does a model exactly at the bar count?",
            "bar": "bar 3",
            "axis_x": "openness score, in points",
            "extra": "Not among the models: {names}",
            "count": "right for {n} of 7 models",
        },
    },
    "nl": {
        "yours": {"score": "jouw score", "open_count": "jouw open_count", "openwashed": "jouw openwashed"},
        "alt": {"score": "Voor zeven modellen de openheidsscore van jouw score, in punten: {rows}.",
                "open_count": "Voor zes delen het aantal modellen met het deel volledig open, zoals jouw open_count "
                              "het aantal geeft: {rows}.",
                "openwashed": "Zeven modellen op score en op de claim van de maker; wat jouw openwashed vindt bij een "
                              "grens van 3: {rows}."},
        "score": {
            "title": "Jouw score, zeven modellen",
            "intro": "Voor elk model de openheidsscore op een schaal van 0 tot 6 punten: een grijze ring voor de score "
                     "van de course en een stip voor de score van jouw `score`. De gestippelde lijn is de helft: 3 "
                     "punten.",
            "none": "Nog geen afbeelding: zodra je functie voor elk model een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: quartz maakt elk deel open en scoort 6; flint maakt alleen de weights open, met een "
                     "gedeeltelijk open model card en licentie, en scoort 2. Flint heet open source. Past een score "
                     "van 2 van 6 bij dat woord?",
            "counted": "Je stippen liggen allemaal bij 6: elk deel telt 1, welk niveau het deel ook heeft, en zo "
                       "scoort elk model hetzelfde. Waar komen de punten van een niveau vandaan?",
            "only": "Je stippen liggen links van een paar ringen: een gedeeltelijk open deel levert in jouw score "
                    "niets op. Hoeveel punten levert een gedeeltelijk deel op?",
            "off": "Een paar stippen wijken af van de ringen van de course. Telt elk deel de punten van het eigen "
                   "niveau op?",
            "elsewhere": "Goed voor deze modellen, maar niet voor elk geval van de check. Telt elk deel de punten van "
                         "het eigen niveau op?",
            "half": "helft",
            "axis_x": "openheidsscore, in punten",
            "count": "goed voor {n} van de 7 modellen",
        },
        "open_count": {
            "title": "Jouw open_count, zes delen",
            "intro": "Voor elk deel het aantal van de zeven modellen met dat deel volledig open: een grijze balk voor "
                     "de telling van de course en een smalle balk voor de telling van jouw `open_count`.",
            "none": "Nog geen afbeelding: zodra je functie voor elk deel een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: vijf van de zeven modellen maken de weights open, en één model de data. Met open weights "
                     "kun je een model draaien en aanpassen, maar zonder de data kun je het model niet opnieuw "
                     "bouwen. Wie kan zo'n model nog vanaf nul trainen?",
            "partial": "Je balken zijn langer dan bij de course waar modellen gedeeltelijk open zijn: jouw functie "
                       "telt een gedeeltelijk deel als open. Welk niveau moet een deel hebben om mee te tellen?",
            "zero": "Je balken zijn allemaal leeg: geen enkel model telt mee. Zoekt je voorwaarde het deel op in elk "
                    "model?",
            "off": "Een paar balken wijken af van de course. Tel je alleen de modellen met het deel open?",
            "elsewhere": "Goed voor deze delen, maar niet voor elk geval van de check. Tel je alleen de modellen met "
                         "het deel open?",
            "axis_x": "modellen met het deel volledig open",
            "count": "goed voor {n} van de 6 delen",
        },
        "openwashed": {
            "title": "Jouw openwashed, een grens van 3",
            "intro": "Elk model staat bij de eigen score, in de rij van de claim van de maker. Het lichte deel bevat "
                     "de modellen met open als claim en een score onder de grens van 3. Een blauwe stip is een model "
                     "dat jouw `openwashed` terecht vindt; een paarse stip een model dat jouw functie ten onrechte "
                     "vindt, en een paarse ring een gemist model.",
            "none": "Nog geen afbeelding: zodra je functie een lijst met namen geeft, verschijnt de afbeelding hier.",
            "right": "Goed: flint en opal heten open, en toch scoren beide onder de helft. Slate heet open en scoort "
                     "3,5, boven de grens; mica scoort hetzelfde en noemt zich open weights, en dat klopt. Waar zou "
                     "jij de grens leggen?",
            "flip": "Je stippen liggen rechts van de grens: jouw functie vindt de modellen met een kloppende claim. "
                    "Welke kant op gaat de vergelijking?",
            "off": "Een paar modellen wijken af van de course. Houdt je functie de modellen over met open als claim "
                   "en een score onder `bar`?",
            "elsewhere": "Goed voor een grens van 3, maar niet voor elk geval van de check. Gebruikt je functie "
                         "`bar`, en telt een model met precies de grens mee?",
            "bar": "grens 3",
            "axis_x": "openheidsscore, in punten",
            "extra": "Niet bij de modellen: {names}",
            "count": "goed voor {n} van de 7 modellen",
        },
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int or a float, an array as a list, a Series as
    a dict."""
    if isinstance(v, pd.Series):
        return {_py(k): _py(x) for k, x in v.items()}
    if isinstance(v, np.ndarray):
        return [_py(x) for x in v.tolist()]
    return v.item() if isinstance(v, np.generic) else v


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
        if isinstance(a, dict) and isinstance(b, dict):
            return set(a) == set(b) and all(check.same_value(_py(a[k]), _py(b[k])) for k in b)
        if isinstance(a, (pd.Series, pd.DataFrame, dict)) or isinstance(b, (pd.Series, pd.DataFrame, dict)):
            return False
        return check.same_value(_py(a), _py(b))
    return set(va) == set(vb) and all(_close(va[k], vb[k]) for k in vb)


def _round4(v):
    """A value with its floats rounded to four decimals, also inside a list or dict, so that a message shows no float
    noise: 1.38, not 1.3800000000000001."""
    if isinstance(v, float) and not (math.isnan(v) or math.isinf(v)):
        return round(v, 4) + 0.0
    if isinstance(v, list):
        return [_round4(x) for x in v]
    if isinstance(v, dict):
        return {k: _round4(x) for k, x in v.items()}
    return v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a Series as its groups and numbers, a table and a
    grouped table in words, anything else as Python prints it. Text with a backtick or a brace goes in a code element
    with the braces as entities, so it cannot read as a placeholder."""
    if hasattr(v, "ngroups"):
        return {"en": "a grouped table, not yet counted", "nl": "een gegroepeerde tabel, nog niet geteld"}
    if isinstance(v, pd.DataFrame):
        return {"en": f"a table of {len(v)} rows and {len(v.columns)} columns",
                "nl": f"een tabel van {len(v)} rijen en {len(v.columns)} kolommen"}
    text_ = _written(_round4(_py(v))) if isinstance(v, (pd.Series, dict, list)) else check._as_python(_round4(_py(v)))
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


def _num(v: float) -> str:
    """A number of the learner's: a whole number without a fraction, anything else to two digits."""
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return str(int(v)) if v == int(v) else _cut(f"{v:.2f}".rstrip("0"))


def _number(v) -> float | None:
    """A value of the learner's as a float, or None when it is not one number."""
    v = _py(v)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v)


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if rows is not None and len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


_SX0, _SX1 = 70.0, 262.0   # score and openwashed: the scale from 0 to the most a model can score
_MOST = float(len(PARTS))


def _sx(v: float) -> float:
    v = 0.0 if math.isnan(v) else max(0.0, min(v, _MOST))
    return _SX0 + v / _MOST * (_SX1 - _SX0)


def _ticks(parts: list, x, top: float, bottom: float, n: int, axis: str) -> None:
    """The numbers 0 to n under a scale, and the name of the scale below them."""
    for v in range(n + 1):
        parts.append(_t(x(v), bottom + 11, str(v), 8, 500, _COLORS[4], "middle"))
    parts.append(_t((x(0) + x(n)) / 2, bottom + 23, axis, 8, 700, _COLORS[3], "middle"))


def _scores(fn) -> list | None:
    """The learner's score of each model of the lesson, or None when it is not one number each."""
    got = _call(lambda: [fn(copy.deepcopy(m)) for m in MODELS.values()])
    if type(got) is not list:
        return None
    out = [_number(v) for v in got]
    return None if any(v is None for v in out) else out


def score_picture(seen) -> str:
    """For the seven models, a scale of the score from 0 to 6 with a dashed line at half: a ring for the course's
    score, a dot and a number for the learner's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["score"]
    fn = _fn(seen)
    mine = _scores(fn) if fn else None
    if mine is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    y0, row = 30.0, 20.0
    bottom = y0 + row * len(MODELS)
    parts = [_line(_sx(BAR), y0 - 2, _sx(BAR), bottom, ink3, 0.8, "3 2"),
             _t(_sx(BAR), y0 - 6, w["half"], 8, 600, ink2, "middle")]
    right_, alt_rows = 0, []
    for k, (name, model) in enumerate(MODELS.items()):
        y = y0 + k * row + row / 2
        c, v = float(score(model)), mine[k]
        good = _close(v, c)
        right_ += good
        parts += [_t(8, y + 3, name, 8.5, 500, ink),
                  _line(_SX0, y, _SX1, y, ink3, 0.5),
                  f'<circle cx="{_sx(c):.1f}" cy="{y:.1f}" r="4" style="fill:none;stroke:{ink3};stroke-width:1">'
                  f'</circle>']
        if not math.isnan(v):
            parts.append(f'<circle cx="{_sx(v):.1f}" cy="{y:.1f}" r="2.4" style="fill:{pred if good else loss}">'
                         f'</circle>')
        parts += _number_cell(280, y - 5.5, _num(v), good, 36.0)
        alt_rows.append(f"{name}: {_num(v)}")
    _ticks(parts, _sx, y0, bottom, len(PARTS), w["axis_x"])
    off = right_ < len(MODELS)
    height = _foot(w, parts, bottom + 32, right_, off, [])
    if off:
        key = _pick(mine, {"counted": [float(len(m)) for m in MODELS.values()],
                           "only": [float(sum(lv == "open" for lv in m.values())) for m in MODELS.values()]})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, score):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("score", lang, parts, height, off, alt_rows, note_)


_CX0, _CX1 = 84.0, 262.0   # open_count: the scale from 0 to all seven models


def _cx(v: float) -> float:
    v = 0.0 if math.isnan(v) else max(0.0, min(v, float(len(MODELS))))
    return _CX0 + v / len(MODELS) * (_CX1 - _CX0)


def _counts(fn) -> list | None:
    """The learner's count of each part of the lesson, or None when it is not one number each."""
    got = _call(lambda: [fn(copy.deepcopy(MODELS), part) for part in PARTS])
    if type(got) is not list:
        return None
    out = [_number(v) for v in got]
    return None if any(v is None for v in out) else out


def open_count_picture(seen) -> str:
    """For each part, a gray bar of the number of models that open it fully, from the course, and a thin bar and a
    number for the learner's count."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["open_count"]
    fn = _fn(seen)
    mine = _counts(fn) if fn else None
    if mine is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    y0, row = 24.0, 20.0
    bottom = y0 + row * len(PARTS)
    parts, right_, alt_rows = [], 0, []
    for v in range(len(MODELS) + 1):
        parts.append(_line(_cx(v), y0, _cx(v), bottom, ink3, 0.4))
    for k, part in enumerate(PARTS):
        y = y0 + k * row + row / 2
        c, v = float(open_count(MODELS, part)), mine[k]
        good = _close(v, c)
        right_ += good
        parts += [_t(8, y + 3, part, 8, 500, ink, font=_MONO),
                  _rect(_CX0, y - 6, _cx(c) - _CX0, 12, "var(--ea-inset)", ink3, rx=1),
                  _rect(_CX0, y - 2, _cx(v) - _CX0, 4, pred if good else loss, "none", rx=1)]
        parts += _number_cell(280, y - 5.5, _num(v), good, 36.0)
        alt_rows.append(f"{part}: {_num(v)}")
    _ticks(parts, _cx, y0, bottom, len(MODELS), w["axis_x"])
    off = right_ < len(PARTS)
    height = _foot(w, parts, bottom + 32, right_, off, [])
    if off:
        key = _pick(mine, {"partial": [float(sum(m[p] != "closed" for m in MODELS.values())) for p in PARTS],
                           "zero": [0.0] * len(PARTS)})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, open_count):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("open_count", lang, parts, height, off, alt_rows, note_)


_CLAIM_ROWS = ["open source", "open", "open weights", "closed"]   # openwashed: the rows, from top to bottom


def _found(fn) -> list | None:
    """What the learner's openwashed gives for the lesson's models with BAR, as a list, or None when it gives no list
    or tuple."""
    got = _call(lambda: fn(copy.deepcopy(MODELS), copy.deepcopy(CLAIMS), BAR))
    return list(got) if type(got) in (list, tuple) else None


def openwashed_picture(seen) -> str:
    """Each model at its score, in the row of its claim, with the part of the open claims under BAR shaded: blue
    where the learner's list holds a model the course's holds, purple for a model it holds where it should not, and a
    purple ring for one it misses."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["openwashed"]
    fn = _fn(seen)
    got = _found(fn) if fn else None
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = {x for x in got if isinstance(x, str)}
    want = set(openwashed(MODELS, CLAIMS, BAR))
    y0, row = 40.0, 26.0
    bottom = y0 + row * len(_CLAIM_ROWS)
    open_rows = [k for k, c in enumerate(_CLAIM_ROWS) if c in OPEN_WORDS]
    parts = [_rect(_SX0 - 8, y0 + row * min(open_rows), _sx(BAR) - _SX0 + 8, row * len(open_rows),
                   "var(--ea-inset)", "none", rx=2),
             _line(_sx(BAR), y0 - 8, _sx(BAR), bottom, ink3, 0.8, "3 2"),
             _t(_sx(BAR), y0 - 11, w["bar"], 8, 600, ink2, "middle")]
    scores = {name: float(score(m)) for name, m in MODELS.items()}
    right_ = 0
    for k, claim in enumerate(_CLAIM_ROWS):
        y = y0 + k * row + row / 2
        parts += [_t(8, y + 3, claim, 8, 500, ink2, font=_MONO), _line(_SX0, y, _SX1 + 14, y, ink3, 0.4)]
        names = sorted((n for n in MODELS if CLAIMS[n] == claim), key=lambda n: scores[n])
        last_x, last_above = -100.0, False
        for name in names:
            x = _sx(scores[name])
            above = not (last_above and x - last_x < 34)   # a name goes under its dot when the one before is close
            last_x, last_above = x, above
            have, should = name in mine, name in want
            right_ += have == should
            if have:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" style="fill:{pred if should else loss}">'
                             f'</circle>')
            elif should:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" style="fill:none;stroke:{loss};'
                             f'stroke-width:1.4"></circle>')
            else:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" style="fill:{ink3}"></circle>')
            fill = (_PRED_TEXT if have and should else loss) if have or should else ink2
            parts.append(_t(x, y - 6 if above else y + 12, name, 8, 600 if have or should else 500, fill,
                            "middle"))
    _ticks(parts, _sx, y0, bottom, len(PARTS), w["axis_x"])
    off = right_ < len(MODELS)
    extra = [_cut(str(x), 16) for x in got if not (isinstance(x, str) and x in MODELS)]
    height = _foot(w, parts, bottom + 32, right_, off, extra)
    flip = {n for n in MODELS if CLAIMS[n] in OPEN_WORDS and scores[n] > BAR}
    if off:
        note_ = _note(w["flip"] if mine == flip else w["off"], _LOSS_UI)
    elif extra or _elsewhere(seen, fn, openwashed):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    alt_rows = [_cut(str(x), 16) for x in got]
    return _figure("openwashed", lang, parts, height, off, alt_rows, note_)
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


_MODELS = Named(MODELS, "C.MODELS")
_CLAIMS = Named(CLAIMS, "C.CLAIMS")


def _one(name: str) -> Named:
    """One of the lesson's models, written in a message by its place in C.MODELS."""
    return Named(MODELS[name], f'C.MODELS["{name}"]')


def _sc(fill: str) -> str:
    return (f"def score(model):\n    total = 0\n    for part, level in model.items():\n        total = total + {fill}\n"
            "    return total\n")


_SC_START = _sc("...")
_SC = _sc("POINTS[level]")
_SC_COUNT = _sc("1")                     # every part counts 1, whatever its level
_SC_ONLY = _sc('(level == "open")')      # only the fully open parts count, a partial part counts 0
_SC_TEXT = _sc("level")                  # the word itself: a number plus a string
_SC_PART = _sc("POINTS[part]")           # the name of the part, not its level: a KeyError


def _oc(fill: str) -> str:
    return (f"def open_count(models, part):\n    count = 0\n    for name, model in models.items():\n        if {fill}:\n"
            "            count = count + 1\n    return count\n")


_OC_START = _oc("...")
_OC = _oc('model[part] == "open"')
_OC_PARTIAL = _oc('model[part] != "closed"')   # a partly open part counts as open
_OC_ZERO = _oc('part == "open"')               # the name of the part is never "open": always 0
_OC_MODELS = _oc('models[part] == "open"')     # the dict of all models has no key for a part: a KeyError
_OC_NAME = _oc('model[name] == "open"')        # one model has no key for its own name: a KeyError


def _ow(fill: str) -> str:
    return ("def openwashed(models, claims, bar):\n    found = []\n    for name, model in models.items():\n"
            f"        if claims[name] in OPEN_WORDS and {fill}:\n            found.append(name)\n    return found\n")


_OW_START = _ow("...")
_OW = _ow("score(model) < bar")
_OW_EQUAL = _ow("score(model) <= bar")     # almost: a model exactly at the bar counts as openwashed
_OW_FLIP = _ow("score(model) > bar")       # the models above the bar: the ones whose claim holds up
_OW_FIXED = _ow("score(model) < 3")        # the bar of the first case, whatever bar the check gives
_OW_MODEL = _ow("model < bar")             # a dict compared with a number: a TypeError
_OW_NAME = _ow("score(name) < bar")        # the name of a model has no parts: an AttributeError

_ALL_OPEN = dict.fromkeys(PARTS, "open")
_ALL_CLOSED = dict.fromkeys(PARTS, "closed")
_WEIGHTS_ONLY = {**_ALL_CLOSED, "weights": "open"}
_COUNT_HIDDEN = [(_MODELS, "code"), (_MODELS, "license"), (_MODELS, "model card"), ({}, "weights"),
                 ({"x": _ALL_CLOSED}, "data"), ({"a": _ALL_OPEN, "b": dict.fromkeys(PARTS, "partial")}, "paper"),
                 ({"p": {**_ALL_CLOSED, "weights": "partial"}}, "weights")]
_WASH_HIDDEN = [({}, {}, 3), (_MODELS, _CLAIMS, 7), (_MODELS, _CLAIMS, 0),
                ({"quartz": _ALL_OPEN}, {"quartz": "open source"}, 6), ({"m": _WEIGHTS_ONLY}, {"m": "open weights"}, 3),
                ({"x": _ALL_CLOSED, "y": _ALL_OPEN}, {"x": "open", "y": "open"}, 1), (_MODELS, _CLAIMS, 3.5)]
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


def _attr_error(name: str):
    """A test on an AttributeError for the attribute name, such as a method a list does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, AttributeError) and f"'{name}'" in str(e)
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a key written without its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and getattr(e, "name", None) in names
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _grouped(got, text_) -> bool:
    """The learner's function gives the grouped column itself, before a number per group."""
    return hasattr(got, "ngroups")


def _method(got, text_) -> bool:
    """The learner's function gives a method of pandas itself, without the parentheses that call it."""
    return callable(got) and hasattr(got, "__self__")
EXERCISES = {
    "score": FunctionBox(
        name="score",
        function="score",
        start=_SC_START,
        solution=_SC,
        visible=[(_one("quartz"),), (_one("flint"),)],
        hidden=[(_one("slate"),), (_one("jade"),), (_one("opal"),), ({},), ({"weights": "partial"},),
                ({"license": "closed", "weights": "open"},), (_one("mica"),)],
        names={"POINTS": POINTS},
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=score_picture,
        mistakes=[
            Mistake("count", wrong=_SC_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: every part adds 1, whether it is open, "
                       "partial or closed, so you count the parts. Where do you look up the points of a level?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk deel telt 1, open, gedeeltelijk of "
                       "gesloten, en zo tel je de delen. Waar zoek je de punten van een niveau op?"),
            Mistake("only", wrong=_SC_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: `level == \"open\"` counts 1 for a fully "
                       "open part and 0 for the rest, so a partly open part adds nothing. How many points does "
                       "`POINTS` give a part that is `\"partial\"`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `level == \"open\"` telt 1 voor een volledig "
                       "open deel en 0 voor de rest, en zo levert een gedeeltelijk open deel niets op. Hoeveel punten "
                       "geeft `POINTS` een deel met `\"partial\"`?"),
            Mistake("text", error=_type_error("'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `level` holds a word, such as "
                       "`\"open\"`, and Python cannot add a word to a number. Which dict turns a level into points?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `level` bevat een woord, zoals "
                       "`\"open\"`, en Python kan een woord niet bij een getal optellen. Welke dict maakt van een "
                       "niveau een aantal punten?"),
            Mistake("part", error=_key_error(tuple(PARTS)),
                    en="With `{call}`, your function stops with a `KeyError`: `POINTS` has the levels as keys, not "
                       "the parts, such as `\"weights\"`. Which of the two names in the `for` line holds the level?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: de keys van `POINTS` zijn de niveaus, niet "
                       "de delen, zoals `\"weights\"`. Welke van de twee namen in de `for`-regel bevat het niveau?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the points of one part: its level, looked up in `POINTS`.",
                      "nl": "Vervang de `...` door de punten van één deel: het niveau, opgezocht in `POINTS`."},
            "arguments": _args_text("model", {"en": "one model, a dict of parts and levels",
                                              "nl": "één model, een dict met delen en niveaus"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each part add the points of its "
                            "level?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elk deel de punten van het eigen "
                            "niveau op?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which models score under half, 3 of the 6 "
                              "points?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke modellen scoren minder dan de "
                              "helft, 3 van de 6 punten?"},
        },
    ),
    "open_count": FunctionBox(
        name="open_count",
        function="open_count",
        start=_OC_START,
        solution=_OC,
        visible=[(_MODELS, "weights"), (_MODELS, "data")],
        hidden=_COUNT_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=open_count_picture,
        mistakes=[
            Mistake("partial", wrong=_OC_PARTIAL,
                    en="`{call}` gives {got}, and it should give {want}: `!= \"closed\"` also counts the parts that "
                       "are only partly open. Which level should the part of a model have to count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `!= \"closed\"` telt ook de delen mee met "
                       "alleen een gedeeltelijk open niveau. Welk niveau moet het deel van een model hebben om mee "
                       "te tellen?"),
            Mistake("zero", wrong=_OC_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: `part` is the name of a part, such as "
                       "`\"weights\"`, and never `\"open\"`, so nothing counts. Where do you find the level of that "
                       "part in one model?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `part` is de naam van een deel, zoals "
                       "`\"weights\"`, en nooit `\"open\"`, en zo telt niets mee. Waar vind je het niveau van dat deel "
                       "in één model?"),
            Mistake("models", error=_key_error(tuple(PARTS)),
                    en="With `{call}`, your function stops with a `KeyError`: `models` holds the models by their "
                       "names, and has no key for a part. Which name in the `for` line holds one model?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `models` bevat de modellen op naam, en heeft "
                       "geen key voor een deel. Welke naam in de `for`-regel bevat één model?"),
            Mistake("name", error=_key_error(tuple(MODELS) + ("x", "a", "b", "p")),
                    en="With `{call}`, your function stops with a `KeyError`: one model has the parts as keys, not "
                       "its own name. Which name holds the part the check asks about?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: de keys van één model zijn de delen, niet "
                       "de naam van het model. Welke naam bevat het deel waar de check naar vraagt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is true when the part `part` of `model` is "
                            "fully open.",
                      "nl": "Vervang de `...` door een voorwaarde, waar als het deel `part` van `model` volledig "
                            "open is."},
            "arguments": _args_text("models, part", {"en": "a dict of models and the name of a part",
                                                     "nl": "een dict met modellen en de naam van een deel"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count only the models whose part "
                            "is `\"open\"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je alleen de modellen met `\"open\"` "
                            "als niveau van het deel?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which part do most models open, and which part "
                              "do the fewest?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk deel maken de meeste modellen open, "
                              "en welk deel de minste?"},
        },
    ),
    "openwashed": FunctionBox(
        name="openwashed",
        function="openwashed",
        start=_OW_START,
        solution=_OW,
        visible=[(_MODELS, _CLAIMS, 3), (_MODELS, _CLAIMS, 4)],
        hidden=_WASH_HIDDEN,
        names={"score": score, "OPEN_WORDS": OPEN_WORDS},
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=openwashed_picture,
        mistakes=[
            Mistake("flip", wrong=_OW_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: `score(model) > bar` finds the models that "
                       "score above the bar, whose claim holds up. Which way does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `score(model) > bar` vindt de modellen met een "
                       "score boven de grens, en bij deze modellen klopt de claim. Welke kant op gaat de "
                       "vergelijking?"),
            Mistake("fixed", wrong=_OW_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your comparison uses `3`, whatever the bar "
                       "of the call. Which name holds the bar?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijking gebruikt `3`, welke grens de "
                       "aanroep ook meegeeft. Welke naam bevat de grens?"),
            Mistake("model", error=_type_error("'<'", "'dict'"),
                    en="With `{call}`, your function stops with a `TypeError`: `model` is a dict of parts and "
                       "levels, and Python cannot compare a dict with a number. Which function gives the score of a "
                       "model?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `model` is een dict met delen en niveaus, "
                       "en Python kan een dict niet met een getal vergelijken. Welke functie geeft de score van een "
                       "model?"),
            Mistake("name", error=_attr_error("items"),
                    en="With `{call}`, your function stops with an `AttributeError`: `name` holds the name of a "
                       "model, a string, and `score` needs the dict of its parts. Which name in the `for` line holds "
                       "that dict?",
                    nl="Met `{call}` stopt je functie met een `AttributeError`: `name` bevat de naam van een model, "
                       "een string, en `score` heeft de dict met de delen nodig. Welke naam in de `for`-regel bevat "
                       "deze dict?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is true when the score of `model` is under the "
                            "bar `bar`.",
                      "nl": "Vervang de `...` door een voorwaarde, waar als de score van `model` onder de grens "
                            "`bar` ligt."},
            "arguments": _args_text("models, claims, bar", {"en": "two dicts and a bar", "nl": "twee dicts en een "
                                                                                           "grens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function keep the models "
                            "called open whose score is under `bar`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt je functie de modellen over met "
                            "open als claim en een score onder `bar`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Does a model that scores exactly the bar count as openwashed?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Telt een model met een score van precies de grens als openwashing?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which models are called open and score under "
                              "the bar?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke modellen heten open en scoren onder "
                              "de grens?"},
        },
    ),
}

REQUIRED = ["score", "open_count", "openwashed", "recall"]

CASES = [
    ("score", _SC_START, "empty", None),
    ("score", "", "empty", None),
    ("score", _SC, "correct", None),
    ("score", _SC.replace("total = total + POINTS[level]", "total += POINTS[level]"), "correct", None),
    ("score", _sc("POINTS[model[part]]"), "correct", None),
    ("score", _sc("POINTS.get(level, 0)"), "correct", None),
    ("score", _SC_COUNT, "wrong", "count"),
    ("score", _SC_ONLY, "wrong", "only"),
    ("score", _SC_TEXT, "error", "text"),
    ("score", _SC_PART, "error", "part"),
    ("score", _sc("POINTS[level] * 2"), "wrong", None),
    ("score", _sc("POINTS[level"), "error", None),
    ("score", _SC.replace("def score(model):", "def score(model, n):"), "error", "arguments"),
    ("score", _SC.replace("    return total\n", "    answer = total\n"), "wrong", "no-return"),
    ("score", _SC.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("score", _SC + "    more = ...\n", "wrong", "dots-left"),
    ("score", "x = 1\n", "wrong", "no-function"),
    ("open_count", _OC_START, "empty", None),
    ("open_count", "", "empty", None),
    ("open_count", _OC, "correct", None),
    ("open_count", _oc('"open" == model[part]'), "correct", None),
    ("open_count", _oc('model.get(part) == "open"'), "correct", None),
    ("open_count", _OC_PARTIAL, "wrong", "partial"),
    ("open_count", _OC_ZERO, "wrong", "zero"),
    ("open_count", _OC_MODELS, "error", "models"),
    ("open_count", _OC_NAME, "error", "name"),
    ("open_count", _oc('model[part] == "closed"'), "wrong", None),
    ("open_count", _oc('model[part] == "open"').replace('"open":', '"open"'), "error", None),
    ("open_count", _OC.replace("def open_count(models, part):", "def open_count(models):"), "error", "arguments"),
    ("open_count", _OC.replace("    return count\n", "    answer = count\n"), "wrong", "no-return"),
    ("open_count", _OC.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("open_count", _OC + "    more = ...\n", "wrong", "dots-left"),
    ("open_count", "x = 1\n", "wrong", "no-function"),
    ("openwashed", _OW_START, "empty", None),
    ("openwashed", "", "empty", None),
    ("openwashed", _OW, "correct", None),
    ("openwashed", _ow("bar > score(model)"), "correct", None),
    ("openwashed", _ow("not score(model) >= bar"), "correct", None),
    ("openwashed", _OW_EQUAL, "almost", None),
    ("openwashed", _OW_FLIP, "wrong", "flip"),
    ("openwashed", _OW_FIXED, "wrong", "fixed"),
    ("openwashed", _OW_MODEL, "error", "model"),
    ("openwashed", _OW_NAME, "error", "name"),
    ("openwashed", _ow("score(model) < bar / 2"), "wrong", None),
    ("openwashed", _ow("score(model) < bar)"), "error", None),
    ("openwashed", _OW.replace("def openwashed(models, claims, bar):", "def openwashed(models, bar):"), "error",
     "arguments"),
    ("openwashed", _OW.replace("    return found\n", "    answer = found\n"), "wrong", "no-return"),
    ("openwashed", _OW.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("openwashed", _OW + "    more = ...\n", "wrong", "dots-left"),
    ("openwashed", "x = 1\n", "wrong", "no-function"),
]
