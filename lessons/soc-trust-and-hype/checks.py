# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-trust-and-hype: gap gives, for each country of a table of answers to a survey, the share of
people who use AI on a regular basis minus the share who are willing to trust it; label gives whether what people
expect of an AI tool lies too high, too low or close enough to what a test measured; and doubted gives, for each group
of readers, the share of the headlines that claim too much that the readers doubted.

Sources, read on 4 December 2026. The survey, the countries A to F, the tasks with what people expect and what a test
measured, the margin and the answers of the readers of the exercises are made up; the numbers of the University of
Melbourne and KPMG, of Pew Research Center and of the Reuters Institute are from the sources.
- N. Gillespie, S. Lockey, T. Ward, A. Macdade and G. Hassed, Trust, attitudes and use of artificial intelligence: A
  global study 2025, University of Melbourne and KPMG, 2025 (April, from the address), DOI 10.26188/28822919,
  https://assets.kpmg.com/content/dam/kpmgsites/sg/pdf/2025/04/trust-attitudes-and-use-of-ai-global-report.pdf and
  https://kpmg.com/sg/en/home/insights/2025/04/trust-attitudes-and-use-of-ai.html : "48,340 people completed the
  survey across 47 countries and jurisdictions"; "Data was collected in each country between November 2024 and
  mid-January 2025 using an online survey."; "Two thirds of people (66%) report intentionally using AI on a regular
  basis"; "Only 46 percent are willing to trust AI systems."; "While most people feel both optimistic and worried
  about AI, 72% accept its use."; "Despite high rates of individual adoption, trust remains a critical challenge.";
  "AI adoption has increased markedly since 2022, but trust in AI has declined and worry has increased"; four in five
  are concerned about negative outcomes from AI and two in five have experienced or seen them; "Seventy percent of
  people believe AI regulation is required"; "only two in five believe that the existing laws and regulation
  governing AI systems in their country are adequate."; "People in advanced economies are less trusting (39% vs. 57%)
  and accepting (65% vs. 84%) compared to emerging economies."; "four in five (80%) people in emerging economies
  intentionally use AI tools on a regular or semi-regular basis, compared to three in five (58%) in advanced
  economies."; "the lowest usage reported in the Netherlands (43%)"; "India and Nigeria reporting the highest regular
  or semi-regular usage (92%)"; "People that are younger, university-educated, higher-income earners and AI-trained
  report more trust, use and AI literacy."; "Only two in five (39%) report some form of AI training"; "almost half
  (48%) report limited knowledge about AI"; on training, "it is associated with greater use, trust, acceptance, and
  critical engagement"; the analyses of links "do not infer causality".
- Brennen and Nielsen, Reuters Institute for the Study of Journalism, University of Oxford, An Industry-Led Debate: How
  UK Media Cover Artificial Intelligence, DOI 10.60625/risj-v219-d676,
  https://reutersinstitute.politics.ox.ac.uk/our-research/industry-led-debate-how-uk-media-cover-artificial-intelligence
  and https://reutersinstitute.politics.ox.ac.uk/news/uk-media-coverage-artificial-intelligence-dominated-industry-and-industry-sources
  : the study looks at "eight months of reporting on artificial intelligence (AI) in six mainstream news outlets";
  "Nearly 60% of articles were focused on new industry products, announcements and initiatives that include AI";
  "One third (33%) of articles were based on industry sources", "six times as many as those from government and
  nearly twice as many as those from academia."; "Coverage frequently amplifies self-interested assertions of AI’s
  value and potential."
- Pew Research Center, How the U.S. Public and AI Experts View Artificial Intelligence, 3 April 2025,
  https://www.pewresearch.org/internet/2025/04/03/how-the-us-public-and-ai-experts-view-artificial-intelligence/ :
  "we surveyed 5,410 adults from Aug. 12 to Aug. 18, 2024."; "we surveyed 1,013 AI experts living in the United States
  from Aug. 14 to Oct. 31, 2024."; 56% of the experts and 17% of the public expect a very or somewhat positive impact of
  AI over the next 20 years; "47% of experts surveyed say they are more excited than concerned about the increased use
  of AI in daily life", "that share drops to 11% among the public."; on companies that develop and use AI responsibly,
  "59% of the public and 55% of surveyed experts have not too much or no confidence."; "66% of adults overall and 70%
  of experts are highly concerned about people getting inaccurate information from AI."
- American Marketing Association, 11 November 2025, on S. M. Tully, C. Longoni and G. Appel, Lower Artificial
  Intelligence Literacy Predicts Greater AI Receptivity, Journal of Marketing 89(5), 2025, DOI 10.1177/00222429251314491,
  https://www.ama.org/2025/11/11/those-who-know-less-about-ai-are-more-likely-to-adopt-it/ and
  https://www.ama.org/press-releases/press-release-from-the-journal-of-marketing-viewing-ai-as-magical-sparks-adoption-among-less-tech-savvy-consumers/
  : "Consumers with lower AI literacy are more likely to adopt AI tools because they view AI as magical and
  awe-inspiring."; "even though these users often perceive AI as less capable or ethical than those with greater AI
  literacy."; "This sense of wonder drives a willingness to adopt AI".
- Inouzhe Valdes, a reanalysis of the third study of Tully, Longoni and Appel (401 people), a preprint of June 2026,
  https://arxiv.org/abs/2606.13734 : "the evidence does not support a simple claim that lower AI literacy predicts
  greater receptivity to AI in general."
- Earlier lessons of the course: hai-trust (calibrated trust: trust that matches how reliable a system really is,
  Lee and See, 2004) and hist-hype-cycles (big promises, money pouring in, results that lag behind, then a winter).

The quick checks lean on the lesson soc-digital-welfare-state (automatic: the repayment plus a penalty of 400 percent
when the records do not match and no answer came) and on the lesson data-groupby (one mean per group). In gap, the mean
of a column of True and False is the share of True; in label, an expectation right at the edge of the margin counts as
fair; in doubted, a group without a headline that claims too much has no share. The values of the learner in the
pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-trust-and-hype"
LANGS = ("en", "nl")
# ======== the course's own functions and the lesson's data ===============================================================


def _survey(mix: dict) -> pd.DataFrame:
    """A made-up survey, one row per person: for each country, how many people use AI and trust it, use it without
    trusting it, trust it without using it, and do neither."""
    rows = []
    for country, (both, use_only, trust_only, neither) in mix.items():
        rows += ([(country, True, True)] * both + [(country, True, False)] * use_only
                 + [(country, False, True)] * trust_only + [(country, False, False)] * neither)
    return pd.DataFrame(rows, columns=["country", "uses", "trusts"])


# A made-up survey of 40 people in four made-up countries, A to D, ten people each: whether each person uses AI on a
# regular basis, and whether the person is willing to trust AI systems
SURVEY = _survey({"A": (6, 3, 1, 0), "B": (4, 2, 0, 4), "C": (2, 3, 0, 5), "D": (2, 2, 1, 5)})
# A made-up survey of two smaller countries, of four and five people; in F, more people trust AI than use it
SMALL_SURVEY = _survey({"E": (1, 2, 0, 1), "F": (2, 0, 1, 2)})
COUNTRIES = ["A", "B", "C", "D"]
# Six made-up tasks of an AI tool: how often people expect the tool to be right, and how often a test found it right,
# in percent; an expectation within MARGIN of the test counts as fair
TASKS = [[90, 70], [55, 85], [85, 50], [70, 80], [75, 80], [84, 80]]
MARGIN = 10


def _answers(mix: dict) -> pd.DataFrame:
    """Made-up answers of readers to headlines about AI, one row per answer: for each group, how many headlines that
    claim too much the readers doubted and believed, and how many sound headlines they doubted and believed."""
    rows = []
    for group, (over_doubted, over_believed, sound_doubted, sound_believed) in mix.items():
        rows += ([(group, True, True)] * over_doubted + [(group, True, False)] * over_believed
                 + [(group, False, True)] * sound_doubted + [(group, False, False)] * sound_believed)
    return pd.DataFrame(rows, columns=["group", "overclaim", "doubted"])


# Twenty made-up answers of two groups of readers, with and without a course on AI: each group read five headlines that
# claim more than the study behind them shows, and five sound ones
ANSWERS = _answers({"trained": (4, 1, 1, 4), "untrained": (1, 4, 1, 4)})
# More made-up answers: three groups of different sizes, one of which doubted none of the headlines that claim too much
MORE_ANSWERS = _answers({"trained": (2, 2, 0, 3), "untrained": (0, 3, 2, 0), "mixed": (3, 1, 1, 1)})
GROUPS = ["trained", "untrained"]
# The University of Melbourne and KPMG, 2025: 48,340 people in 47 countries
WORLD = {"people": 48340, "countries": 47, "use": 66, "trust": 46, "accept": 72}
ECONOMIES = {"trust": (39, 57), "use": (58, 80)}    # advanced and emerging economies, in percent
PEW = {"public": 5410, "experts": 1013, "positive": (17, 56), "excited": (11, 47)}   # the public and the experts
NEWS = {"industry": 33, "products": 60}             # the Reuters Institute: shares of the articles, in percent


def gap(survey):
    by_country = survey.groupby("country")
    use = by_country["uses"].mean()
    trust = by_country["trusts"].mean()
    return dict((use - trust).round(2))


def label(expected, measured, margin):
    if expected > measured + margin:
        return "over"
    if expected < measured - margin:
        return "under"
    return "fair"


def doubted(answers):
    hyped = answers[answers["overclaim"]]
    per_group = hyped.groupby("group")["doubted"].mean()
    return dict(per_group.round(2))


def _plain(found: dict) -> dict:
    """A dict of numbers of pandas as plain Python floats."""
    return {k: float(v) for k, v in found.items()}


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "people": len(SURVEY),                                               # 40
        "use": _plain(dict(SURVEY.groupby("country")["uses"].mean())),        # A 0.9, B 0.6, C 0.5, D 0.4
        "trust": _plain(dict(SURVEY.groupby("country")["trusts"].mean())),    # A 0.7, B 0.4, C 0.2, D 0.3
        "gaps": _plain(gap(SURVEY)),                                         # A 0.2, B 0.2, C 0.3, D 0.1
        "labels": [label(e, m, MARGIN) for e, m in TASKS],                   # over, under, over, fair, fair, fair
        "doubted": _plain(doubted(ANSWERS)),                                 # trained 0.8, untrained 0.2
        "all_doubted": _plain(dict(ANSWERS.groupby("group")["doubted"].mean())),   # trained 0.5, untrained 0.2
        "world_gap": WORLD["use"] - WORLD["trust"],                          # 20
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
        "title": "Use, trust and hype",
        "world": "47 countries, November 2024 to January 2025",
        "world_rows": ("Use AI on purpose on a regular basis: 66%", "Willing to trust AI systems: 46%",
                       "Accept that AI is used: 72%"),
        "economies": "Advanced and emerging economies",
        "economy_rows": ("Willing to trust AI: 39% and 57%", "Use AI regularly or now and then: 58% and 80%"),
        "legend": "Light: advanced economies; dark: emerging economies",
        "pew": "United States, 2024: a positive impact in 20 years",
        "pew_rows": ("AI experts: 56%", "The public: 17%"),
        "news": "News about AI in the United Kingdom",
        "news_rows": ("About products and plans of industry: nearly 60%", "Based on sources from industry: 33%"),
        "alt": "Use, trust and hype. At the top, three bars for 48,340 people in 47 countries, from November 2024 to "
               "mid-January 2025: 66% use AI on purpose on a regular basis, 46% are willing to trust AI systems, and "
               "72% accept that AI is used. Below it, two pairs of bars for advanced and emerging economies: willing "
               "to trust AI, 39% and 57%; using AI regularly or now and then, 58% and 80%. Then two bars for the United "
               "States in 2024: 56% of AI experts and 17% of the public expect a positive impact of AI in the next 20 "
               "years. At the bottom, two bars for eight months of news about AI in six outlets in the United "
               "Kingdom: nearly 60% of the articles were about products and plans of industry, and 33% were based on "
               "sources from industry.",
    },
    "nl": {
        "title": "Gebruik, vertrouwen en hype",
        "world": "47 landen, november 2024 tot januari 2025",
        "world_rows": ("Gebruikt AI bewust en regelmatig: 66%", "Wil AI-systemen vertrouwen: 46%",
                       "Accepteert dat AI wordt gebruikt: 72%"),
        "economies": "Ontwikkelde en opkomende economieën",
        "economy_rows": ("Wil AI vertrouwen: 39% en 57%", "Gebruikt AI regelmatig of af en toe: 58% en 80%"),
        "legend": "Licht: ontwikkelde economieën; donker: opkomende economieën",
        "pew": "Verenigde Staten, 2024: positief effect over 20 jaar",
        "pew_rows": ("AI-experts: 56%", "Het publiek: 17%"),
        "news": "Nieuws over AI in het Verenigd Koninkrijk",
        "news_rows": ("Over producten en plannen van bedrijven: bijna 60%", "Gebaseerd op bronnen uit bedrijven: 33%"),
        "alt": "Gebruik, vertrouwen en hype. Bovenaan drie balken voor 48.340 mensen in 47 landen, van november 2024 "
               "tot half januari 2025: 66% gebruikt AI bewust en regelmatig, 46% wil AI-systemen vertrouwen, en 72% "
               "accepteert dat AI wordt gebruikt. Daaronder twee paren balken voor ontwikkelde en opkomende "
               "economieën: AI willen vertrouwen, 39% en 57%; AI regelmatig of af en toe gebruiken, 58% en 80%. Dan "
               "twee balken voor de Verenigde Staten in 2024: 56% van de AI-experts en 17% van het publiek verwacht "
               "een positief effect van AI in de komende 20 jaar. Onderaan twee balken voor acht maanden nieuws over "
               "AI in zes media in het Verenigd Koninkrijk: bijna 60% van de berichten ging over producten en plannen "
               "van bedrijven, en 33% was gebaseerd op bronnen uit bedrijven.",
    },
}


def _bar(y: float, share: float, fill: str, height: float = 8) -> list:
    """A bar of a share in percent over the width of the picture: the share filled, the rest dashed."""
    filled = round(3.14 * share, 1)
    ink3 = "var(--ea-ink-3)"
    return [_rect(8, y, filled, height, fill, rx=1), _rect(8 + filled, y, 314 - filled, height, "none", ink3, "2 1.5", rx=1)]


def idea_picture(lang) -> str:
    """Use, trust and acceptance of AI in 47 countries, trust and use in advanced and emerging economies, what experts
    and the public in the United States expect, and who speaks in the news about AI in the United Kingdom."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700), _t(8, 32, w["world"], 8.5, 700, ink2)]
    for k, (text_, share) in enumerate(zip(w["world_rows"], (WORLD["use"], WORLD["trust"], WORLD["accept"]))):
        y = 48 + 24 * k
        parts += [_t(8, y, text_, 8, 500, ink), *_bar(y + 4, share, ink2)]
    parts += [_line(8, 118, 322, 118, ink3, 0.6), _t(8, 134, w["economies"], 8.5, 700, ink2)]
    for k, (text_, pair) in enumerate(zip(w["economy_rows"], (ECONOMIES["trust"], ECONOMIES["use"]))):
        y = 150 + 30 * k
        parts += [_t(8, y, text_, 8, 500, ink), *_bar(y + 4, pair[0], ink3, 6), *_bar(y + 12, pair[1], ink2, 6)]
    parts += [_t(8, 216, w["legend"], 8, 500, ink3), _line(8, 224, 322, 224, ink3, 0.6),
              _t(8, 240, w["pew"], 8.5, 700, ink2)]
    for k, (text_, share) in enumerate(zip(w["pew_rows"], (PEW["positive"][1], PEW["positive"][0]))):
        y = 256 + 24 * k
        parts += [_t(8, y, text_, 8, 500, ink), *_bar(y + 4, share, ink2)]
    parts += [_line(8, 302, 322, 302, ink3, 0.6), _t(8, 318, w["news"], 8.5, 700, ink2)]
    for k, (text_, share) in enumerate(zip(w["news_rows"], (NEWS["products"], NEWS["industry"]))):
        y = 334 + 24 * k
        parts += [_t(8, y, text_, 8, 500, ink), *_bar(y + 4, share, ink2)]
    return _svg(374, w["alt"], parts)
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
        "yours": {"gap": "your gap", "label": "your label", "doubted": "your doubted"},
        "alt": {"gap": "Four made-up countries of ten people each, with the share who use AI and the share who trust "
                       "it, and the gap your gap gives for each: {rows}.",
                "label": "Six made-up tasks of an AI tool, with what people expect and what a test measured, and the "
                         "label your label gives for each: {rows}.",
                "doubted": "Twenty made-up answers of two groups of readers to headlines about AI, and the share of "
                           "the headlines that claim too much that your doubted gives for each group: {rows}."},
        "gap": {
            "title": "Your gap, for four made-up countries",
            "intro": "Each row is a made-up country of ten people. The filled bar is the share who use AI on a regular "
                     "basis, the outlined bar the share who are willing to trust it. On the right, the gap your `gap` "
                     "gives, and the course's.",
            "none": "No picture yet: once your function gives a dict with a number for each country, the gaps appear "
                    "here.",
            "right": "Right: in every country, more people use AI than trust it, from 0.1 in D to 0.3 in C. In the "
                     "real survey of 47 countries, the gap was 66% against 46%. What would make people trust a tool "
                     "they already use?",
            "uses": "Your gaps are all 0: your `trust` takes the column `uses` again. Which column says whether a "
                    "person trusts AI?",
            "sum": "Your gaps are below 0: you subtract the number of people who trust AI, not the share. Which method "
                   "gives a share?",
            "counted": "Your gaps are near -10: you subtract the number of people of each country. Which method gives "
                     "the share of `True`?",
            "all": "Your gaps subtract one share for everyone, 0.4, from every country. Which rows belong to one "
                   "country?",
            "off": "Some gaps differ from the course's. Does your `trust` give, for each country, the share of `True` "
                   "in the column `trusts`?",
            "elsewhere": "Right for this survey, but not for every case of the check. Does your function work for "
                         "countries of any size?",
            "heads": ("country", "use and trust"),
            "mine": "yours",
            "course": "course",
            "rule": "Filled: the share who use AI; outlined: the share who trust it.",
            "count": "{n} of 4 countries right",
        },
        "label": {
            "title": "Your label, for six made-up tasks",
            "intro": "Each row is a made-up task of an AI tool. The block is how often people expect the tool to be "
                     "right, the line how often a test found it right, from 40 to 100, and the dashed box the margin "
                     "of 10 around the test. On the right, the label your `label` gives, and the course's.",
            "none": "No picture yet: once your function gives a label for a task, the labels appear here.",
            "right": "Right: two expectations lie too high, one too low, and three within the margin, even the one "
                     "right at its edge. Where did the expectations of the first and the third task come "
                     "from?",
            "close": "Your labels call every expectation under the test too low, even 75 and 70 against 80. What does "
                     "the margin allow?",
            "plus": "Your labels call the expectations within the margin too low, even 84 against 80. Which side of "
                    "the test does the margin go to?",
            "same": "Your labels never say too low, not even for 55 against 85. Does your second test ask something "
                    "new?",
            "ties": "Your labels call 70 against 80 too low, right at the edge of the margin. Is an expectation "
                    "exactly 10 under the test too low?",
            "off": "Some labels differ from the course's. Does your test hold when `expected` lies more than `margin` "
                   "below `measured`?",
            "elsewhere": "Right for these tasks, but not for every case of the check. Does your function look at the "
                         "values it gets?",
            "tasks": ("summarize a report", "translate a menu", "tax question", "sort the mail", "read a scan",
                      "plan a route"),
            "heads": ("task", "expected and test"),
            "mine": "yours",
            "course": "course",
            "rule": "Block: expected; line: test; dashed: within 10 of the test.",
            "count": "{n} of 6 tasks right",
        },
        "doubted": {
            "title": "Your doubted, for two groups of readers",
            "intro": "Each row is a made-up group of readers, with ten answers to headlines about AI. A solid square "
                     "is a headline that claims too much, a dashed one a sound headline, and a filled square an "
                     "answer that doubted it. On the right, the share your `doubted` gives, and the course's.",
            "none": "No picture yet: once your function gives a dict with a number for each group, the shares appear "
                    "here.",
            "right": "Right: the trained readers doubted 4 of the 5 headlines that claim too much, the others 1 of 5, "
                     "and both groups doubted 1 of the 5 sound ones. The trained readers did not doubt everything "
                     "more: they doubted the right headlines. What did the course teach them?",
            "all": "Your shares count every headline, the sound ones too: 0.5 for the trained readers. Which "
                   "headlines should `hyped` keep?",
            "doubted": "Your shares are all 1: your mask keeps the doubted answers. Which column says that a headline "
                       "claims too much?",
            "sound": "Your shares count the sound headlines, and leave out the ones that claim too much. Which value "
                     "of `overclaim` do you want?",
            "one": "Your shares cover one group of readers, with all its headlines. Which column says that a headline "
                   "claims too much?",
            "off": "Some shares differ from the course's. Does your `hyped` keep only the rows where `overclaim` is "
                   "`True`?",
            "elsewhere": "Right for these readers, but not for every case of the check. Does your function look at "
                         "the table it gets?",
            "groups": {"trained": "trained", "untrained": "untrained"},
            "heads": ("readers", "answers"),
            "mine": "yours",
            "course": "course",
            "rule": "Solid: claims too much; dashed: sound; filled: doubted.",
            "count": "{n} of 2 groups right",
        },
    },
    "nl": {
        "yours": {"gap": "jouw gap", "label": "jouw label", "doubted": "jouw doubted"},
        "alt": {"gap": "Vier verzonnen landen van elk tien mensen, met het aandeel dat AI gebruikt en het aandeel dat "
                       "AI vertrouwt, en het verschil dat jouw gap per land geeft: {rows}.",
                "label": "Zes verzonnen taken van een AI-tool, met wat mensen verwachten en wat een test mat, en het "
                         "label dat jouw label per taak geeft: {rows}.",
                "doubted": "Twintig verzonnen antwoorden van twee groepen lezers op koppen over AI, en het aandeel van "
                           "de koppen die te veel beloven dat jouw doubted per groep geeft: {rows}."},
        "gap": {
            "title": "Jouw gap, voor vier verzonnen landen",
            "intro": "Elke rij is een verzonnen land van tien mensen. De gevulde balk is het aandeel dat AI regelmatig "
                     "gebruikt, de open balk het aandeel dat AI wil vertrouwen. Rechts het verschil dat jouw `gap` "
                     "geeft, en het verschil van de course.",
            "none": "Nog geen afbeelding: zodra je functie een dict geeft met een getal voor elk land, verschijnen de "
                    "verschillen hier.",
            "right": "Goed: in elk land gebruiken meer mensen AI dan er AI vertrouwen, van 0,1 in D tot 0,3 in C. In de "
                     "echte enquête in 47 landen was het verschil 66% tegen 46%. Wat zou het vertrouwen vergroten in een "
                     "tool met dagelijks gebruik?",
            "uses": "Jouw verschillen zijn allemaal 0: jouw `trust` neemt opnieuw de kolom `uses`. Welke kolom zegt of "
                    "iemand AI vertrouwt?",
            "sum": "Jouw verschillen liggen onder 0: je trekt het aantal mensen met vertrouwen in AI af, niet het "
                   "aandeel. Welke methode geeft een aandeel?",
            "counted": "Jouw verschillen liggen rond -10: je trekt het aantal mensen van elk land af. Welke methode geeft "
                     "het aandeel `True`?",
            "all": "Jouw verschillen trekken één aandeel voor iedereen, 0,4, van elk land af. Welke rijen horen bij één "
                   "land?",
            "off": "Sommige verschillen wijken af van de verschillen van de course. Geeft jouw `trust` voor elk land "
                   "het aandeel `True` in de kolom `trusts`?",
            "elsewhere": "Goed voor deze enquête, maar niet voor elk geval van de check. Werkt je functie voor landen "
                         "van elke grootte?",
            "heads": ("land", "gebruik en vertrouwen"),
            "mine": "jouw",
            "course": "course",
            "rule": "Gevuld: aandeel dat AI gebruikt; open: aandeel dat AI vertrouwt.",
            "count": "{n} van de 4 landen goed",
        },
        "label": {
            "title": "Jouw label, voor zes verzonnen taken",
            "intro": "Elke rij is een verzonnen taak van een AI-tool. Het blok is hoe vaak mensen verwachten dat de "
                     "tool het goed doet, de lijn hoe vaak een test de tool goed vond, van 40 tot 100, en het "
                     "gestippelde vak de marge van 10 rond de test. Rechts het label dat jouw `label` geeft, en het "
                     "label van de course.",
            "none": "Nog geen afbeelding: zodra je functie een label geeft voor een taak, verschijnen de labels hier.",
            "right": "Goed: twee verwachtingen zijn een overschatting, één een onderschatting, en drie liggen binnen de "
                     "marge, zelfs de verwachting precies op de rand. Waar kwam de verwachting bij de eerste en de derde taak "
                     "vandaan?",
            "close": "Jouw labels noemen elke verwachting onder de test een onderschatting, zelfs 75 en 70 tegen 80. "
                     "Wat laat de marge toe?",
            "plus": "Jouw labels noemen de verwachtingen binnen de marge een onderschatting, zelfs 84 tegen 80. Aan welke kant van "
                    "de test hoort de marge?",
            "same": "Jouw labels geven nooit een onderschatting, zelfs niet bij 55 tegen 85. Vraagt jouw tweede test iets "
                    "nieuws?",
            "ties": "Jouw labels noemen 70 tegen 80 een onderschatting, precies op de rand van de marge. Is een "
                    "verwachting precies 10 onder de test een onderschatting?",
            "off": "Sommige labels wijken af van de labels van de course. Klopt jouw test als `expected` meer dan "
                   "`margin` onder `measured` ligt?",
            "elsewhere": "Goed voor deze taken, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "tasks": ("rapport samenvatten", "menu vertalen", "belastingvraag", "post sorteren", "scan lezen",
                      "route plannen"),
            "heads": ("taak", "verwachting en test"),
            "mine": "jouw",
            "course": "course",
            "rule": "Blok: verwachting; lijn: test; gestippeld: binnen 10 van de test.",
            "count": "{n} van de 6 taken goed",
        },
        "doubted": {
            "title": "Jouw doubted, voor twee groepen lezers",
            "intro": "Elke rij is een verzonnen groep lezers, met tien antwoorden op koppen over AI. Een doorgetrokken "
                     "vierkant is een kop die te veel belooft, een gestippeld vierkant een degelijke kop, en een gevuld "
                     "vierkant een antwoord met twijfel. Rechts het aandeel dat jouw `doubted` geeft, en het aandeel "
                     "van de course.",
            "none": "Nog geen afbeelding: zodra je functie een dict geeft met een getal voor elke groep, verschijnen de "
                    "aandelen hier.",
            "right": "Goed: de lezers met een cursus twijfelden aan 4 van de 5 koppen die te veel beloven, de anderen "
                     "aan 1 van de 5, en beide groepen aan 1 van de 5 degelijke koppen. De lezers met een cursus "
                     "twijfelden niet overal meer aan: wel aan de juiste koppen. Wat leerde de cursus deze lezers?",
            "all": "Jouw aandelen tellen elke kop mee, ook de degelijke: 0,5 voor de lezers met een cursus. Welke koppen "
                   "hoort `hyped` te houden?",
            "doubted": "Jouw aandelen zijn allemaal 1: jouw mask houdt de antwoorden met twijfel. Welke kolom zegt dat "
                       "een kop te veel belooft?",
            "sound": "Jouw aandelen tellen de degelijke koppen, en laten de koppen die te veel beloven weg. Welke "
                     "waarde van `overclaim` wil je?",
            "one": "Jouw aandelen gaan over één groep lezers, met alle koppen van deze groep. Welke kolom zegt dat een "
                   "kop te veel belooft?",
            "off": "Sommige aandelen wijken af van de aandelen van de course. Houdt jouw `hyped` alleen de rijen waar "
                   "`overclaim` `True` is?",
            "elsewhere": "Goed voor deze lezers, maar niet voor elk geval van de check. Kijkt je functie naar de tabel "
                         "die de functie krijgt?",
            "groups": {"trained": "met cursus", "untrained": "zonder cursus"},
            "heads": ("lezers", "antwoorden"),
            "mine": "jouw",
            "course": "course",
            "rule": "Doorgetrokken: belooft te veel; gestippeld: degelijk; gevuld: twijfel.",
            "count": "{n} van de 2 groepen goed",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _same_values(a, b) -> bool:
    """The same value, the way the check compares: 9 and 9.0 are the same, and so are two lists of the same pairs."""
    return check.same_value(a, b)


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    if isinstance(v, (str, bytes)) or not hasattr(v, "item"):
        return v
    try:
        return v.item()
    except (ValueError, TypeError, AttributeError):   # a table or a list of numbers stays as it is
        return v


def _plain_value(v):
    """A value as plain Python: a float rounded to four decimals and a whole float as a whole number, so that
    6.000000000000001 and -0.0 show as 6 and 0, in lists and dicts too."""
    if isinstance(v, list):
        return [_plain_value(x) for x in v]
    if isinstance(v, dict):
        return {k: _plain_value(x) for k, x in v.items()}
    v = _py(v)
    if isinstance(v, float) and math.isfinite(v):
        v = round(v, 4) + 0.0
        return int(v) if v.is_integer() else v
    return v


def _shown(v):
    """{got} and {want} in a message, with their own backticks, as Python writes the value, with each float rounded to
    four decimals and a whole float as a whole number."""
    return f"`{_written(_plain_value(v))}`"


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


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _foot(w, parts: list, y: float, right_: int, off: bool, key: str = "count") -> float:
    """A line and the count of what is right; gives the height of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w[key].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    return y + 22


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture."""
    names = {"gap": gap, "label": label, "doubted": doubted, "pd": pd}
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _rows(fn, cases: list):
    """fn on each case within one time limit: None for a case where fn stops with an error, _STOPPED when fn runs out
    of time."""
    def make_():
        out = []
        for case in cases:
            try:
                out.append(fn(*copy.deepcopy(case)))
            except check.Timeout:
                raise
            except Exception:   # noqa: BLE001   the check says what went wrong
                out.append(None)
        return out
    return _call(make_)


def _per_key(found, keys: list) -> list:
    """The values of a dict, or of anything with get, under keys: None where a key is missing; any other value, such as
    a text, for every key."""
    if found is None:
        return [None] * len(keys)
    if hasattr(found, "get") and not isinstance(found, (str, bytes)):
        try:
            return [found.get(k) for k in keys]
        except Exception:   # noqa: BLE001   a value that only looks like a dict
            return [None] * len(keys)
    return [found] * len(keys)


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if type(rows) is list and len(rows) == len(mine) and all(
                (a is None and b is None) or (a is not None and b is not None and _good(a, b))
                for a, b in zip(mine, rows)):
            return key
    return "off"


def _cell_text(v, n: int = 8) -> str:
    """A value of the learner's in a small cell: a word as it is, a number rounded to four decimals, a dash where the
    function stopped or gave nothing, anything else as Python writes it, cut short."""
    if v is None:
        return "–"
    if isinstance(v, str):
        return _cut(v, n + 2)
    return _cut(_written(_plain_value(v)), n)


def _note_of(seen, w, got, off: bool, fn, course, variants: dict) -> str:
    """The note under a picture: the known mistake that gives the learner's values, right, or right here only."""
    if off:
        return _note(w[_pick(got, variants)], _LOSS_UI)
    if _elsewhere(seen, fn, course):
        return _note(w["elsewhere"], _LOSS_UI)
    return _note(w["right"])


def _good(v, want) -> bool:
    """The learner's value is the course's: a word with the same word, a number with the same number."""
    v, want = _py(v), _py(want)
    if isinstance(want, str):
        return isinstance(v, str) and v == want
    if v is None or isinstance(v, bool) or not isinstance(v, (int, float)):
        return False
    return _same_values(v, want)


def _course_text(v) -> str:
    """A value of the course's, as the picture writes it: a number as Python writes it, without NumPy around it."""
    return _written(_plain_value(v))


def gap_picture(seen) -> str:
    """Four made-up countries with a bar for the share who use AI and one for the share who trust it, and the learner's
    gap, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["gap"]
    fn = _fn(seen)
    found = _rows(fn, [(SURVEY,)]) if fn else None
    if found is _STOPPED or found is None or found[0] is None:
        return _none(w)
    got = _per_key(found[0], COUNTRIES)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(18, 28, w["heads"][0], 8, 500, ink3, "middle"), _t(116, 28, w["heads"][1], 8, 500, ink3, "middle"),
             _t(240, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    use = dict(SURVEY.groupby("country")["uses"].mean())
    trust = dict(SURVEY.groupby("country")["trusts"].mean())
    want_all = gap(SURVEY)
    right_, alt_rows = 0, []
    for i, (country, v) in enumerate(zip(COUNTRIES, got)):
        y = 36 + i * 18
        want = want_all[country]
        good = _good(v, want)
        right_ += good
        parts += [_t(18, y + 8.5, country, 8.5, 700, ink, "middle"),
                  _rect(36, y, round(160 * float(use[country]), 1), 4.5, ink2, rx=1),
                  _rect(36, y + 6, round(160 * float(trust[country]), 1), 4.5, "none", ink2, rx=1)]
        parts += _number_cell(214, y, _cell_text(v), good, 52.0)
        parts.append(_t(322, y + 8.5, _course_text(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{country}: {_cell_text(v)}")
    y = 36 + len(COUNTRIES) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(COUNTRIES)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {}
    for key, code in (("uses", _GA_USES), ("sum", _GA_SUM), ("counted", _GA_COUNT), ("all", _GA_ALL)):
        rows = _rows(_variant(code, "gap"), [(SURVEY,)])
        variants[key] = _per_key(rows[0], COUNTRIES) if type(rows) is list else rows
    note_ = _note_of(seen, w, got, off, fn, gap, variants)
    return _figure("gap", lang, parts, height, off, alt_rows, note_)


def label_picture(seen) -> str:
    """Six made-up tasks with what people expect, what a test measured and the margin around it, and the learner's
    label, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["label"]
    fn = _fn(seen)
    cases = [(expected, measured, MARGIN) for expected, measured in TASKS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(8, 28, w["heads"][0], 8, 500, ink3), _t(154, 28, w["heads"][1], 8, 500, ink3, "middle"),
             _t(240, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]

    def x_of(value: float) -> float:
        """A share from 40 to 100 percent along the scale; the tasks all lie in that range."""
        return round(104 + (min(max(value, 40), 100) - 40) * 100 / 60, 1)

    right_, alt_rows = 0, []
    for i, (case, v, task) in enumerate(zip(cases, got, w["tasks"])):
        y = 36 + i * 18
        expected, measured, margin = case
        want = label(*case)
        good = _good(v, want)
        right_ += good
        low, high = x_of(measured - margin), x_of(measured + margin)
        parts += [_t(8, y + 8.5, task, 8.5, 500, ink),
                  _rect(low, y + 1, high - low, 9, "none", ink3, "2 1.5", rx=1),
                  _rect(x_of(expected) - 2, y + 1, 4, 9, ink2, rx=1),
                  _line(x_of(measured), y - 1, x_of(measured), y + 12, ink, 1.4)]
        parts += _number_cell(214, y, _cell_text(v), good, 52.0)
        parts.append(_t(322, y + 8.5, want, 8.5, 500, ink2, "end"))
        alt_rows.append(f"{task}, {expected} / {measured}: {_cell_text(v)}")
    y = 36 + len(cases) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "label"), cases)
                for key, code in (("close", _LA_CLOSE), ("plus", _LA_PLUS), ("same", _LA_SAME), ("ties", _LA_TIES))}
    note_ = _note_of(seen, w, got, off, fn, label, variants)
    return _figure("label", lang, parts, height, off, alt_rows, note_)


def doubted_picture(seen) -> str:
    """Two made-up groups of readers with a square for each answer, solid for a headline that claims too much and
    filled when the reader doubted it, and the learner's share, blue where it is the course's and purple and dashed
    where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["doubted"]
    fn = _fn(seen)
    found = _rows(fn, [(ANSWERS,)]) if fn else None
    if found is _STOPPED or found is None or found[0] is None:
        return _none(w)
    got = _per_key(found[0], GROUPS)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(8, 28, w["heads"][0], 8, 500, ink3), _t(134, 28, w["heads"][1], 8, 500, ink3, "middle"),
             _t(240, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    want_all = doubted(ANSWERS)
    right_, alt_rows = 0, []
    for i, (group, v) in enumerate(zip(GROUPS, got)):
        y = 36 + i * 20
        want = want_all[group]
        good = _good(v, want)
        right_ += good
        parts.append(_t(8, y + 8.5, w["groups"][group], 8.5, 500, ink))
        rows = ANSWERS[ANSWERS["group"] == group]
        for k, (over, doubt) in enumerate(zip(rows["overclaim"], rows["doubted"])):
            x = 80 + k * 12
            color = ink2 if over else ink3
            parts.append(_rect(x, y + 1, 9, 9, color if doubt else "none", color, "" if over else "2 1.5", rx=1))
        parts += _number_cell(214, y, _cell_text(v), good, 52.0)
        parts.append(_t(322, y + 8.5, _course_text(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{w['groups'][group]}: {_cell_text(v)}")
    y = 36 + len(GROUPS) * 20 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(GROUPS)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {}
    for key, code in (("all", _DO_ALL), ("doubted", _DO_DOUBTED), ("sound", _DO_SOUND), ("one", _DO_ONE)):
        rows = _rows(_variant(code, "doubted"), [(ANSWERS,)])
        variants[key] = _per_key(rows[0], GROUPS) if type(rows) is list else rows
    note_ = _note_of(seen, w, got, off, fn, doubted, variants)
    return _figure("doubted", lang, parts, height, off, alt_rows, note_)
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


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a column the table does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _type_error(*parts: str):
    """A test on a TypeError whose message holds all of parts, such as 'method'."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and all(p in str(e) for p in parts)
    return test


def _value_error(*parts: str):
    """A test on a ValueError whose message holds all of parts."""
    def test(e: BaseException) -> bool:
        return isinstance(e, ValueError) and all(p in str(e) for p in parts)
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a column written without its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and getattr(e, "name", None) in names
    return test
_SURVEY = Named(SURVEY, "C.SURVEY")
_ANSWERS = Named(ANSWERS, "C.ANSWERS")


def _ga(fill: str) -> str:
    return ('def gap(survey):\n    by_country = survey.groupby("country")\n    use = by_country["uses"].mean()\n'
            f"    trust = {fill}\n    return dict((use - trust).round(2))\n")


_GA_START = _ga("...")
_GA = _ga('by_country["trusts"].mean()')
_GA_TEN = _ga('by_country["trusts"].sum() / 10')   # almost: right while every country has ten people
_GA_USES = _ga('by_country["uses"].mean()')        # the share who use AI twice: a gap of 0 everywhere
_GA_SUM = _ga('by_country["trusts"].sum()')        # the number of people who trust AI, not the share
_GA_COUNT = _ga('by_country["trusts"].count()')    # the number of people of each country
_GA_ALL = _ga('survey["trusts"].mean()')           # one share for all the people of all countries
_GA_NAME = _ga("by_country[trusts].mean()")
_GA_PARENS = _ga('by_country["trusts"].mean')
_GA_GROUPS = _ga('by_country["trusts"]')


def _la(fill: str) -> str:
    return ('def label(expected, measured, margin):\n    if expected > measured + margin:\n        return "over"\n'
            f'    if {fill}:\n        return "under"\n    return "fair"\n')


_LA_START = _la("...")
_LA = _la("expected < measured - margin")
_LA_TIES = _la("expected <= measured - margin")   # almost: an expectation right at the edge of the margin as too low
_LA_CLOSE = _la("expected < measured")             # every expectation under the test, without the margin
_LA_PLUS = _la("expected < measured + margin")     # the margin on the wrong side: fair cases as too low
_LA_SAME = _la("measured < expected - margin")     # the first test again, so nothing is ever too low


def _do(fill: str) -> str:
    return (f'def doubted(answers):\n    hyped = {fill}\n    per_group = hyped.groupby("group")["doubted"].mean()\n'
            "    return dict(per_group.round(2))\n")


_DO_START = _do("...")
_DO = _do('answers[answers["overclaim"]]')
_DO_ALL = _do("answers")                                  # every headline, the sound ones too
_DO_DOUBTED = _do('answers[answers["doubted"]]')          # the doubted answers: a share of 1 everywhere
_DO_SOUND = _do('answers[answers["overclaim"] == False]')   # the sound headlines
_DO_ONE = _do('answers[answers["group"] == "trained"]')   # one group only
_DO_COLUMN = _do('answers["overclaim"]')
_DO_NAME = _do("answers[overclaim]")
_DO_CALL = _do('answers(answers["overclaim"])')

# The cases the check shows first: gap on the survey of four countries of ten people, label on an expectation too high,
# too low and close enough, and doubted on the answers of two groups. The hidden cases hold countries of other sizes and
# a country where more people trust AI than use it, expectations right at the edge of the margin, and groups of other
# sizes, a group that doubted none and a table without a headline that claims too much.
_GA_HIDDEN = [(Named(SMALL_SURVEY, "C.SMALL_SURVEY"),), (Named(SURVEY.head(15), "C.SURVEY.head(15)"),),
              (Named(SURVEY.tail(12), "C.SURVEY.tail(12)"),), (Named(SURVEY.tail(10), "C.SURVEY.tail(10)"),)]
_LA_HIDDEN = [(84, 80, 10), (70, 80, 10), (70, 60, 10), (50, 90, 20), (40, 55, 20), (30, 31, 0), (100, 0, 50)]
_DO_HIDDEN = [(Named(MORE_ANSWERS, "C.MORE_ANSWERS"),), (Named(ANSWERS.head(10), "C.ANSWERS.head(10)"),),
              (Named(ANSWERS.tail(5), "C.ANSWERS.tail(5)"),), (Named(ANSWERS.head(15), "C.ANSWERS.head(15)"),)]
EXERCISES = {
    "gap": FunctionBox(
        name="gap",
        function="gap",
        start=_GA_START,
        solution=_GA,
        visible=[(_SURVEY,)],
        hidden=_GA_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=gap_picture,
        mistakes=[
            Mistake("uses", wrong=_GA_USES,
                    en="`{call}` gives {got}, and it should give {want}: your `trust` takes the column `uses` again, so "
                       "you subtract the share who use AI from itself. Which column says whether a person trusts AI?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw `trust` neemt opnieuw de kolom `uses`, en zo "
                       "trek je het aandeel dat AI gebruikt van zichzelf af. Welke kolom zegt of iemand AI vertrouwt?"),
            Mistake("sum", wrong=_GA_SUM,
                    en="`{call}` gives {got}, and it should give {want}: `sum` counts the people who trust AI, such as 7 "
                       "in country A, and `use` is a share between 0 and 1. Which method gives the share of `True`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `sum` telt de mensen die AI vertrouwen, zoals 7 in "
                       "land A, en `use` is een aandeel tussen 0 en 1. Welke methode geeft het aandeel `True`?"),
            Mistake("count", wrong=_GA_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: `count` counts the people of each country, "
                       "whatever they answered. Which method gives the share of `True`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `count` telt de mensen van elk land, los van het "
                       "antwoord. Welke methode geeft het aandeel `True`?"),
            Mistake("all", wrong=_GA_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `trust` is one share for all the people "
                       "of all countries, 0.4, and you subtract it from every country. Which table of groups holds the "
                       "rows of each country?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw `trust` is één aandeel voor alle mensen van "
                       "alle landen, 0,4, en dat trek je van elk land af. Welke groepering bevat de rijen van elk land?"),
            Mistake("name", error=_name_error(("trusts",)),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python does not know "
                       "`trusts` as a name. How do you write the name of a column?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens kent Python de naam "
                       "`trusts` niet. Hoe schrijf je de naam van een kolom?"),
            Mistake("parens", error=_type_error("'method'"),
                    en="With `{call}`, your function stops with a `TypeError`: without parentheses, `mean` is the "
                       "method itself, not its outcome, and Python cannot subtract a method. How do you call it?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: zonder haakjes is `mean` de methode zelf, niet "
                       "de uitkomst, en Python kan geen methode aftrekken. Hoe roep je de methode aan?"),
            Mistake("groups", error=_value_error("sequence"),
                    en="With `{call}`, your function stops with a `ValueError`: `by_country[\"trusts\"]` holds the "
                       "groups themselves, not a number for each group. Which method turns each group into one number?",
                    nl="Met `{call}` stopt je functie met een `ValueError`: `by_country[\"trusts\"]` bevat de groepen "
                       "zelf, niet een getal voor elke groep. Welke methode maakt van elke groep één getal?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of people who trust AI in each country: take the column "
                            "`trusts` of `by_country`, the way `use` takes `uses`.",
                      "nl": "Vervang de `...` door het aandeel mensen dat AI vertrouwt in elk land: neem de kolom "
                            "`trusts` van `by_country`, zoals `use` de kolom `uses` neemt."},
            "arguments": _args_text("survey", {"en": "a table of answers", "nl": "een tabel met antwoorden"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `trust` give, for each country, "
                            "the share of `True` in the column `trusts`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft jouw `trust` voor elk land het aandeel "
                            "`True` in de kolom `trusts`?"},
            "almost": {"en": "Right for the case the check shows first, where every country has ten people. But "
                             "`{call}` gives {got}, and it should give {want}. What if a country has four people?",
                       "nl": "Goed voor het geval dat de check als eerste laat zien, met tien mensen in elk land. Alleen "
                             "geeft `{call}` {got}, en het moet {want} zijn. Wat als een land vier mensen heeft?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in every made-up country, more people use AI "
                              "than trust it, from 0.1 in D to 0.3 in C. Would you trust a survey of ten people per "
                              "country?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding gebruiken in elk verzonnen land meer mensen "
                              "AI dan er AI vertrouwen, van 0,1 in D tot 0,3 in C. Zou je een enquête met tien mensen "
                              "per land vertrouwen?"},
        },
    ),
    "label": FunctionBox(
        name="label",
        function="label",
        start=_LA_START,
        solution=_LA,
        visible=[(90, 70, 10), (55, 85, 10), (75, 80, 10)],
        hidden=_LA_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=label_picture,
        mistakes=[
            Mistake("close", wrong=_LA_CLOSE,
                    en="`{call}` gives {got}, and it should give {want}: your test calls every expectation under the "
                       "test too low, even 75 against 80. What does `margin` allow?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw test noemt elke verwachting onder de test een "
                       "onderschatting, zelfs 75 tegen 80. Wat laat `margin` toe?"),
            Mistake("plus", wrong=_LA_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: your test adds the margin to the test, so an "
                       "expectation a little above the test counts as too low. Which side of `measured` does the "
                       "margin go to?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw test telt de marge op bij de test, en zo telt "
                       "een verwachting net boven de test als onderschatting. Aan welke kant van `measured` hoort de marge?"),
            Mistake("same", wrong=_LA_SAME,
                    en="`{call}` gives {got}, and it should give {want}: your second test asks the same as the first "
                       "one, so no expectation is ever too low. Which of the two numbers should lie lower?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw tweede test vraagt hetzelfde als de eerste, "
                       "en zo is geen verwachting ooit een onderschatting. Welk van de twee getallen hoort lager te liggen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for an expectation that is too low: `expected` lies more "
                            "than `margin` below `measured`.",
                      "nl": "Vervang de `...` door de test voor een onderschatting: `expected` ligt meer dan "
                            "`margin` onder `measured`."},
            "arguments": _args_text("expected, measured, margin", {"en": "three numbers", "nl": "drie getallen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test hold when `expected` lies "
                            "more than `margin` below `measured`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt jouw test als `expected` meer dan "
                            "`margin` onder `measured` ligt?"},
            "almost": {"en": "Right for the cases the check shows first, where no expectation lies right at the edge "
                             "of the margin. But `{call}` gives {got}, and it should give {want}. Is an expectation "
                             "exactly `margin` below the test too low?",
                       "nl": "Goed voor de eerste gevallen van de check, zonder verwachting precies op de rand van de "
                             "marge. Alleen geeft `{call}` {got}, en het moet {want} zijn. Is een verwachting precies "
                             "`margin` onder de test een onderschatting?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: of the six made-up tasks, two expectations lie "
                              "too high, one too low, and three close enough to the test. Which do you think costs "
                              "more, hype about a tool or doubt about one that works?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding zijn van de zes verzonnen taken twee "
                              "verwachtingen een overschatting en één een onderschatting, en liggen drie dicht genoeg "
                              "bij de test. Wat kost volgens jou meer: hype over een tool, of twijfel over een tool die "
                              "werkt?"},
        },
    ),
    "doubted": FunctionBox(
        name="doubted",
        function="doubted",
        start=_DO_START,
        solution=_DO,
        visible=[(_ANSWERS,)],
        hidden=_DO_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=doubted_picture,
        mistakes=[
            Mistake("all", wrong=_DO_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `hyped` holds every answer, including the "
                       "sound headlines. Which rows should `hyped` keep?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw `hyped` bevat elk antwoord, ook bij de "
                       "degelijke koppen. Welke rijen hoort `hyped` te houden?"),
            Mistake("doubted", wrong=_DO_DOUBTED,
                    en="`{call}` gives {got}, and it should give {want}: your mask keeps the doubted answers, so every "
                       "group doubted all of them. Which column says that a headline claims too much?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw mask houdt de antwoorden met twijfel, en zo "
                       "twijfelde elke groep aan alles. Welke kolom zegt dat een kop te veel belooft?"),
            Mistake("sound", wrong=_DO_SOUND,
                    en="`{call}` gives {got}, and it should give {want}: your mask keeps the sound headlines, and "
                       "leaves out the ones that claim too much. Which value of `overclaim` do you want?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw mask houdt de degelijke koppen, en laat de "
                       "koppen die te veel beloven weg. Welke waarde van `overclaim` wil je?"),
            Mistake("one", wrong=_DO_ONE,
                    en="`{call}` gives {got}, and it should give {want}: your mask keeps one group of readers, with all "
                       "its headlines. Which column says that a headline claims too much?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw mask houdt één groep lezers, met alle koppen "
                       "van deze groep. Welke kolom zegt dat een kop te veel belooft?"),
            Mistake("column", error=_key_error(("group",)),
                    en="With `{call}`, your function stops with a `KeyError`: `answers[\"overclaim\"]` is the column "
                       "alone, without the column `group`. How do you keep the rows of a table with a mask?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `answers[\"overclaim\"]` is alleen de kolom, "
                       "zonder de kolom `group`. Hoe houd je de rijen van een tabel met een mask?"),
            Mistake("name", error=_name_error(("overclaim",)),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python does not know "
                       "`overclaim` as a name. How do you write the name of a column?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens kent Python de naam "
                       "`overclaim` niet. Hoe schrijf je de naam van een kolom?"),
            Mistake("call", error=_type_error("not callable"),
                    en="With `{call}`, your function stops with a `TypeError`: parentheses after `answers` call the "
                       "table, and a table cannot be called. Which brackets take rows with a mask?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: haakjes na `answers` roepen de tabel aan, en "
                       "een tabel kun je niet aanroepen. Met welke haken neem je rijen met een mask?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the rows of `answers` whose headline claims too much: a mask with "
                            "the column `overclaim`.",
                      "nl": "Vervang de `...` door de rijen van `answers` met een kop die te veel belooft: een mask met "
                            "de kolom `overclaim`."},
            "arguments": _args_text("answers", {"en": "a table of answers", "nl": "een tabel met antwoorden"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `hyped` keep only the rows where "
                            "`overclaim` is `True`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt jouw `hyped` alleen de rijen waar "
                            "`overclaim` `True` is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the trained readers doubted 4 of the 5 headlines "
                              "that claim too much, the others 1 of 5, while both groups doubted 1 of 5 sound "
                              "headlines. Does a course make people doubt more, or doubt better?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding twijfelden de lezers met een cursus aan 4 van "
                              "de 5 koppen die te veel beloven, de anderen aan 1 van de 5, terwijl beide groepen aan 1 "
                              "van de 5 degelijke koppen twijfelden. Laat een cursus mensen meer twijfelen, of beter?"},
        },
    ),
}

REQUIRED = ["gap", "label", "doubted", "verify"]

CASES = [
    ("gap", _GA_START, "empty", None),
    ("gap", "", "empty", None),
    ("gap", _GA, "correct", None),
    ("gap", _ga('by_country["trusts"].agg("mean")'), "correct", None),
    ("gap", _ga("by_country.trusts.mean()"), "correct", None),
    ("gap", _ga('survey.groupby("country")["trusts"].mean()'), "correct", None),
    ("gap", _GA_TEN, "almost", None),
    ("gap", _GA_USES, "wrong", "uses"),
    ("gap", _GA_SUM, "wrong", "sum"),
    ("gap", _GA_COUNT, "wrong", "count"),
    ("gap", _GA_ALL, "wrong", "all"),
    ("gap", _ga('by_country["trusts"].max()'), "wrong", None),
    ("gap", _GA_NAME, "error", "name"),
    ("gap", _GA_PARENS, "error", "parens"),
    ("gap", _GA_GROUPS, "error", "groups"),
    ("gap", _ga('by_country["trust"].mean()'), "error", None),
    ("gap", _GA.replace("def gap(survey):", "def gap():"), "error", "arguments"),
    ("gap", _GA.replace("    return dict(", "    answer = dict("), "wrong", "no-return"),
    ("gap", _GA.replace("    return dict((use - trust).round(2))\n", "    print(dict((use - trust).round(2)))\n"),
     "wrong", "prints"),
    ("gap", _GA + "    more = ...\n", "wrong", "dots-left"),
    ("gap", "x = 1\n", "wrong", "no-function"),
    ("label", _LA_START, "empty", None),
    ("label", "", "empty", None),
    ("label", _LA, "correct", None),
    ("label", _la("expected + margin < measured"), "correct", None),
    ("label", _la("measured - expected > margin"), "correct", None),
    ("label", _la("measured - margin > expected"), "correct", None),
    ("label", _LA_TIES, "almost", None),
    ("label", _la("measured - expected >= margin"), "almost", None),
    ("label", _LA_CLOSE, "wrong", "close"),
    ("label", _LA_PLUS, "wrong", "plus"),
    ("label", _LA_SAME, "wrong", "same"),
    ("label", _la("expected > measured"), "wrong", None),
    ("label", _la("expected < measured -"), "error", None),
    ("label", _LA.replace("def label(expected, measured, margin):", "def label(expected, measured):"), "error",
     "arguments"),
    ("label", _LA.replace("return ", "answer = "), "wrong", "no-return"),
    ("label", _LA.replace('    return "fair"\n', '    print("fair")\n'), "wrong", "prints"),
    ("label", _LA + "    more = ...\n", "wrong", "dots-left"),
    ("label", "x = 1\n", "wrong", "no-function"),
    ("doubted", _DO_START, "empty", None),
    ("doubted", "", "empty", None),
    ("doubted", _DO, "correct", None),
    ("doubted", _do('answers[answers["overclaim"] == True]'), "correct", None),
    ("doubted", _do('answers.loc[answers["overclaim"]]'), "correct", None),
    ("doubted", _do("answers[answers.overclaim]"), "correct", None),
    ("doubted", _DO_ALL, "wrong", "all"),
    ("doubted", _DO_DOUBTED, "wrong", "doubted"),
    ("doubted", _DO_SOUND, "wrong", "sound"),
    ("doubted", _DO_ONE, "wrong", "one"),
    ("doubted", _do('answers[answers["group"] == "untrained"]'), "wrong", None),
    ("doubted", _DO_COLUMN, "error", "column"),
    ("doubted", _DO_NAME, "error", "name"),
    ("doubted", _DO_CALL, "error", "call"),
    ("doubted", _do('answers[answers["overclaims"]]'), "error", None),
    ("doubted", _DO.replace("def doubted(answers):", "def doubted():"), "error", "arguments"),
    ("doubted", _DO.replace("    return dict(", "    answer = dict("), "wrong", "no-return"),
    ("doubted", _DO.replace("    return dict(per_group.round(2))\n", "    print(dict(per_group.round(2)))\n"),
     "wrong", "prints"),
    ("doubted", _DO + "    more = ...\n", "wrong", "dots-left"),
    ("doubted", "x = 1\n", "wrong", "no-function"),
]
