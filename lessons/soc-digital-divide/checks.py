# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-digital-divide: behind gives the languages in which a model scores below a limit, as a
percentage of its score in English; speaker_share gives the share of the speakers whose language is in a class of
resources at or above a given class; and reach gives the highest class from which the classes up hold at least a given
share of the speakers.

Sources, read on 4 December 2026.
- Pratik Joshi, Sebastin Santy, Amar Budhiraja, Kalika Bali and Monojit Choudhury, The State and Fate of Linguistic
  Diversity and Inclusion in the NLP World, ACL 2020, https://arxiv.org/abs/2004.09095 (version 3, 27 January 2021):
  "only a very small number of the over 7000 languages of the world are represented in the rapidly evolving" language
  technologies; "the languages of the World can be broadly classified into 6 classes", by their labeled and unlabeled
  data; Table 1 gives for each class the number of languages, the number of speakers and the share of all languages:
  class 0, 2191 languages, 1.0B speakers, 88.17%, such as Dahalo, Warlpiri, Popoloca, Wallisian and Bora; class 1, 222
  languages, 1.0B, 8.93%, such as Cherokee, Fijian, Greenlandic, Bhojpuri and Navajo; class 2, 19 languages, 300M,
  0.76%, such as Zulu, Konkani, Lao, Maltese and Irish; class 3, 28 languages, 1.1B, 1.13%, such as Indonesian,
  Ukrainian, Cebuano, Afrikaans and Hebrew; class 4, 18 languages, 1.6B, 0.72%, such as Russian, Hungarian,
  Vietnamese, Dutch and Korean; class 5, 7 languages, 2.5B, 0.28%, such as English, Spanish, German, Japanese and
  French. The classes are named "The Left-Behinds" (0), "The Scraping-Bys" (1), "The Hopefuls" (2), "The Rising Stars"
  (3), "The Underdogs" (4) and "The Winners" (5); of class 5: "Running strong and fast, these languages have been in the
  lead for quite a while". The paper gives the speakers rounded, so the shares worked out from Table 1 are rounded too.
- ITU, Facts and Figures 2025, Internet use, https://www.itu.int/itu-d/reports/statistics/2025/10/15/ff25-internet-use:
  "Today, in 2025, 74 per cent of the world’s population are online, compared with 71 per cent a year earlier.";
  high-income countries "are nearing universal Internet use with 94 per cent of the population using the Internet.";
  "only 23 per cent of the population of low-income countries are using the Internet."; "the average figure for
  Internet use for Africa is just 36 per cent." ITU, press release, Geneva, 17 November 2025,
  https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-facts-and-figures.aspx: about 6 billion people "are using the
  Internet in 2025, up from a revised estimate of 5.8 billion in 2024."; 2.2 billion people are not, "down from a
  revised estimate of 2.3 billion in 2024."; "77 per cent of men are online compared to 71 per cent of women"; "85 per
  cent in urban areas are online versus 58 per cent in rural areas"; mobile internet "access remains unaffordable in
  around 60 per cent of low- and middle-income countries."; "96 per cent of those offline live in low- and middle-income
  countries".
- Anthropic, Multilingual support,
  https://platform.claude.com/docs/en/build-with-claude/multilingual-support: "zero-shot scores for Claude models" on
  Global-MMLU, which extends the MMLU test set to 42 languages; each score is a percentage of the score of the same
  model in English; four models, in fifteen languages with English; Yoruba from 87.0 to 98.5 and Spanish from 98.1 to
  99.8, depending on the model; the smallest model, the last column: Spanish 98.1, Portuguese (Brazil) 98.1, Italian
  97.7, French 97.7, Indonesian 97.1, German 97.4, Arabic 96.6, Chinese (Simplified) 97.7, Korean 97.0, Japanese 97.4,
  Hindi 96.6, Bengali 95.4, Swahili 94.0, Yoruba 87.0; "Use the table to compare languages within a model, not to rank
  models."; "Differences of less than about 1 percentage point are within measurement noise."
- Meta AI, NLLB-200, 2022, https://ai.meta.com/blog/nllb-200-high-quality-machine-translation/ and
  https://ai.meta.com/research/no-language-left-behind/: one model of No Language Left Behind that translates between
  200 languages; "NLLB-200 exceeds the previous state of the art by an average of 44 percent."; "Fewer than 25 African
  languages are currently supported by widely used translation tools"; "In contrast, NLLB-200 supports 55 African
  languages with high-quality results."; the model and its evaluation set FLORES-200 are open.
- The share of people with a significant disability, about 1 in 6, as in the lesson hai-accessibility.

The scores are those of the table of Anthropic, the classes those of Table 1 of Joshi and others; the short made-up
lists in the cases of the check are made up for the lesson. The values of the learner in the pictures are cut short
and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-digital-divide"
LANGS = ("en", "nl")
# ======== the course's own functions and the lesson's data ===============================================================

# How well the smallest model in the table of Anthropic answers the questions of Global-MMLU in fifteen languages, as a
# percentage of its score in English (read on 4 December 2026)
SCORES = [["English", 100.0], ["Spanish", 98.1], ["Portuguese", 98.1], ["Italian", 97.7], ["French", 97.7],
          ["Indonesian", 97.1], ["German", 97.4], ["Arabic", 96.6], ["Chinese", 97.7], ["Korean", 97.0],
          ["Japanese", 97.4], ["Hindi", 96.6], ["Bengali", 95.4], ["Swahili", 94.0], ["Yoruba", 87.0]]
# The six classes of languages of Joshi and others (2020), from 0, the fewest resources, to 5, the most: the class, the
# number of languages in it and the number of speakers in millions, all as the paper rounds them
CLASSES = [[0, 2191, 1000], [1, 222, 1000], [2, 19, 300], [3, 28, 1100], [4, 18, 1600], [5, 7, 2500]]
# The other numbers of the sources: ITU Facts and Figures 2025, Anthropic (2026) and Meta (2022)
ONLINE = {"world": 74, "high": 94, "low": 23, "urban": 85, "rural": 58, "men": 77, "women": 71}   # percent online
PEOPLE_ONLINE, PEOPLE_NOT = 6.0, 2.2      # billions of people online and not online in 2025
UNAFFORDABLE, NOT_IN_POORER = 60, 96      # percent of low- and middle-income countries where mobile internet is too
                                          # expensive; percent of the people not online who live in those countries
YORUBA_RANGE, SPANISH_RANGE = (87.0, 98.5), (98.1, 99.8)   # the lowest and highest model in the table of Anthropic
TESTED, MMLU_LANGUAGES = 15, 42           # languages in the table; languages of Global-MMLU
NLLB_LANGUAGES, NLLB_AFRICAN, OTHER_AFRICAN = 200, 55, 25   # NLLB-200: languages, African languages; fewer than 25
                                                            # African languages in widely used tools


def behind(scores, limit):
    names = [name for name, score in scores if score < limit]
    return names


def speaker_share(classes, lowest):
    total = sum(speakers for group, languages, speakers in classes)
    served = sum(speakers for group, languages, speakers in classes if group >= lowest)
    return served / total


def reach(classes, share):
    groups = sorted([group for group, languages, speakers in classes], reverse=True)
    for group in groups:
        if speaker_share(classes, group) >= share:
            return group
    return None


def language_share(classes, lowest):
    """The share of the languages in the classes from lowest up."""
    total = sum(languages for group, languages, speakers in classes)
    return sum(languages for group, languages, speakers in classes if group >= lowest) / total


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "behind": {limit: behind(SCORES, limit) for limit in (97, 95, 90)},   # 5 names; Swahili, Yoruba; Yoruba
        "speakers": [round(speaker_share(CLASSES, k), 4) for k in range(6)],  # 1, .8667, .7333, .6933, .5467, .3333
        "languages": [round(language_share(CLASSES, k), 4) for k in range(6)],   # 1, .1183, .0290, .0213, .0101, .0028
        "reach": {share: reach(CLASSES, share) for share in (0.3, 0.5, 0.75, 0.9)},   # 5, 4, 1, 0
        "total_languages": sum(c[1] for c in CLASSES),                        # 2485
        "total_speakers": sum(c[2] for c in CLASSES),                         # 7500 million
        "class0": (round(CLASSES[0][1] / 2485 * 100, 2), round(CLASSES[0][2] / 7500, 4)),   # 88.17%; 0.1333
        "per_language": [round(c[2] / c[1], 2) for c in CLASSES],             # 0.46 .. 357.14 million
        "gaps": {"income": ONLINE["high"] - ONLINE["low"], "place": ONLINE["urban"] - ONLINE["rural"],
                 "gender": ONLINE["men"] - ONLINE["women"]},                  # 71, 27, 6 points
        "not_tested": len([s for s in SCORES if s[0] != "English"]),          # 14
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
        "title": "Seven languages for a third of the speakers",
        "languages": "share of the languages",
        "speakers": "share of the speakers",
        "class": "class {k}",
        "examples": ("Dahalo, Warlpiri", "Cherokee, Navajo", "Zulu, Irish", "Indonesian, Hebrew", "Russian, Dutch",
                     "English, Spanish"),
        "online": "Who used the internet in 2025",
        "groups": (("world", "world"), ("high", "high-income countries"), ("low", "low-income countries"),
                   ("urban", "in towns and cities"), ("rural", "in the countryside"), ("men", "men"),
                   ("women", "women")),
        "source": ("Joshi and others (2020), 2,485 languages in six classes by their",
                   "digital resources; ITU, Facts and Figures 2025."),
        "alt": "Seven languages for a third of the speakers. For the six classes of languages of Joshi and others, "
               "from class 5 with the most digital resources to class 0 with the fewest, a bar for the share of the "
               "languages and a bar for the share of the speakers: class 5, such as English and Spanish, 0.28% of "
               "the languages and 33% of the speakers; class 4, such as Russian and Dutch, 0.72% and 21%; class 3, "
               "such as Indonesian and Hebrew, 1.13% and 15%; class 2, such as Zulu and Irish, 0.76% and 4%; class "
               "1, such as Cherokee and Navajo, 8.93% and 13%; and class 0, such as Dahalo and Warlpiri, 88.17% of "
               "the languages and 13% of the speakers. Under it, who used the internet in 2025, according to ITU: "
               "74% of the world, 94% in high-income countries and 23% in low-income countries, 85% in towns and "
               "cities and 58% in the countryside, 77% of men and 71% of women.",
    },
    "nl": {
        "title": "Zeven talen voor een derde van de sprekers",
        "languages": "deel van de talen",
        "speakers": "deel van de sprekers",
        "class": "klasse {k}",
        "examples": ("Dahalo, Warlpiri", "Cherokee, Navajo", "Zoeloe, Iers", "Indonesisch, Hebreeuws",
                     "Russisch, Nederlands", "Engels, Spaans"),
        "online": "Wie het internet gebruikte in 2025",
        "groups": (("world", "wereld"), ("high", "hoge-inkomenslanden"), ("low", "lage-inkomenslanden"),
                   ("urban", "in steden"), ("rural", "op het platteland"), ("men", "mannen"), ("women", "vrouwen")),
        "source": ("Joshi en anderen (2020), 2485 talen in zes klassen naar de",
                   "hoeveelheid digitale middelen; ITU, Facts and Figures 2025."),
        "alt": "Zeven talen voor een derde van de sprekers. Voor de zes klassen van talen van Joshi en anderen, van "
               "klasse 5 met de meeste digitale middelen tot klasse 0 met de minste, een balk voor het deel van de "
               "talen en een balk voor het deel van de sprekers: klasse 5, zoals Engels en Spaans, 0,28% van de talen "
               "en 33% van de sprekers; klasse 4, zoals Russisch en Nederlands, 0,72% en 21%; klasse 3, zoals "
               "Indonesisch en Hebreeuws, 1,13% en 15%; klasse 2, zoals Zoeloe en Iers, 0,76% en 4%; klasse 1, zoals "
               "Cherokee en Navajo, 8,93% en 13%; en klasse 0, zoals Dahalo en Warlpiri, 88,17% van de talen en 13% "
               "van de sprekers. Daaronder wie het internet gebruikte in 2025, volgens ITU: 74% van de wereld, 94% in "
               "hoge-inkomenslanden en 23% in lage-inkomenslanden, 85% in steden en 58% op het platteland, 77% van "
               "de mannen en 71% van de vrouwen.",
    },
}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def _percent(share: float, lang: str, digits: int = 0) -> str:
    """A share as a percentage, with the given number of decimals."""
    return _num(share * 100, digits, lang) + "%"


def idea_picture(lang) -> str:
    """For the six classes of languages of Joshi and others, the share of the languages and of the speakers, and under
    it who used the internet in 2025."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700),
             _rect(110, 23, 9, 6, "var(--ea-inset)", ink3, rx=1), _t(123, 29, w["languages"], 8, 500, ink2),
             _rect(220, 23, 9, 6, ink2, rx=1), _t(233, 29, w["speakers"], 8, 500, ink2)]
    total_l = sum(c[1] for c in CLASSES)
    total_s = sum(c[2] for c in CLASSES)
    for i, (k, languages, speakers) in enumerate(sorted(CLASSES, reverse=True)):
        y = 38 + i * 24
        share_l, share_s = languages / total_l, speakers / total_s
        parts += [_t(8, y + 8, w["class"].format(k=k), 8.5, 700, ink), _t(8, y + 18, w["examples"][k], 8, 500, ink3),
                  _rect(110, y + 1, max(180 * share_l, 0.8), 7, "var(--ea-inset)", ink3, rx=1),
                  _t(114 + 180 * share_l, y + 7.5, _percent(share_l, lang, 2), 8, 500, ink3),
                  _rect(110, y + 11, 180 * share_s, 7, ink2, rx=1),
                  _t(114 + 180 * share_s, y + 17.5, _percent(share_s, lang), 8, 700, ink)]
    y = 38 + 6 * 24 + 2
    parts += [_line(8, y, 322, y, ink3, 0.6), _t(8, y + 16, w["online"], 8.5, 700, ink2)]
    first = y + 26
    for i, (key, label) in enumerate(w["groups"]):
        row = first + i * 13 + (4 if i else 0) + (4 if i > 2 else 0) + (4 if i > 4 else 0)
        share = ONLINE[key] / 100
        parts += [_t(8, row + 6.5, label, 8, 700 if key == "world" else 500, ink),
                  _rect(120, row, 160 * share, 7, ink2 if key == "world" else ink3, rx=1),
                  _t(124 + 160 * share, row + 6.5, f"{ONLINE[key]}%", 8, 700 if key == "world" else 500, ink)]
    y = first + 7 * 13 + 12 + 6
    parts += [_t(8, y + 4, w["source"][0], 8, 500, ink3), _t(8, y + 15, w["source"][1], 8, 500, ink3)]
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


# ======== the pictures of the learner's functions =======================================================================

YOURS_TEXT = {
    "en": {
        "yours": {"behind": "your behind", "speaker_share": "your speaker_share", "reach": "your reach"},
        "alt": {"behind": "The fifteen languages of the table as marks at their score, as a percentage of the score "
                          "in English, and the languages below three limits as your behind gives them: {rows}.",
                "speaker_share": "The 7.5 billion speakers of Table 1 as a bar split into six classes, and the share "
                                 "of the speakers from four classes up as your speaker_share gives it: {rows}.",
                "reach": "The share of the speakers in the classes from each class up, from class 5 alone to all "
                         "six classes, and the class for five goals as your reach gives it: {rows}."},
        "behind": {
            "title": "Your behind, at three limits",
            "intro": "The fifteen languages of the table of Anthropic, as marks at the score of its smallest model, "
                     "as a percentage of its score in English. Under it: the languages below each limit, as your "
                     "`behind` gives them, and how many the course finds.",
            "none": "No picture yet: once your function gives a list for a limit, the languages appear here.",
            "right": "Right: below 97, five languages fall behind, below 95, Swahili and Yoruba, and below 90, "
                     "Yoruba alone. Korean, at exactly 97.0, is not below 97. How large a gap would you accept?",
            "above": "Your lists hold the languages at or above the limit, the ones the model serves well. Which "
                     "languages fall behind?",
            "scores": "Your lists hold the scores, not the names of the languages. Which of the two names in "
                      "`for name, score` holds the language?",
            "english": "Your lists hold every language below English, whatever the limit. Which name holds the "
                       "limit?",
            "edge": "Your list below 97 holds Korean, at exactly 97.0. Is a score right at the limit below it?",
            "off": "Some lists differ from the course's. Does `names` hold the name of each language whose score is "
                   "below `limit`?",
            "elsewhere": "Right for these limits, but not for every case of the check. Does your function look at "
                         "the list it gets?",
            "axis": "percent of English",
            "limit": "below {n}",
            "head": "languages behind",
            "mine": "yours",
            "course": "course",
            "rule": "In the row: your list; in the cell: how many languages it holds.",
            "count": "{n} of 3 limits right",
        },
        "speaker_share": {
            "title": "Your speaker_share, from four classes",
            "intro": "The bar holds the 7.5 billion speakers of Table 1 of Joshi and others, split into the six "
                     "classes, from class 5 on the left to class 0 on the right. Under it: the share of the speakers "
                     "in the classes from each class up, as your `speaker_share` and the course give it.",
            "none": "No picture yet: once your function gives a number for a class, the values appear here.",
            "right": "Right: class 5 alone holds 0.33 of the speakers, from class 4 up 0.55, and from class 1 up "
                     "0.87. Yet class 0 holds 2,191 of the 2,485 languages. Who speaks them?",
            "below": "Your values are the share of the classes below each class: with the course's, they add up to "
                     "1. Which classes should count?",
            "above": "Your values leave out the class of the row itself, so from class 5 you get 0. Does the class "
                     "`lowest` count?",
            "languages": "Your values are tiny: you add up languages and divide them by speakers. Which number "
                         "counts people?",
            "only": "Your values hold the class of the row alone, so only the row of class 5 is right. Do the "
                    "classes above count too?",
            "off": "Some values differ from the course's. Does `served` add up the speakers of the classes from "
                   "`lowest` up?",
            "elsewhere": "Right for these classes, but not for every case of the check. Does your function look at "
                         "the classes it gets?",
            "bar": "7.5 billion speakers by class",
            "limit": "from class {k}",
            "head": "speakers served",
            "mine": "yours",
            "course": "course",
            "rule": "Bar: the course's share.",
            "count": "{n} of 4 classes right",
        },
        "reach": {
            "title": "Your reach, for five goals",
            "intro": "The line shows the share of the speakers in the classes from each class up, from class 5 "
                     "alone on the left to all six classes on the right. Under it: five goals for the share of the "
                     "speakers, and the highest class that reaches each goal, as your `reach` and the course give "
                     "it.",
            "none": "No picture yet: once your function gives a class for a goal, the values appear here.",
            "right": "Right: for 0.30 of the speakers, class 5 is enough; for 0.50, technology has to reach class 4; "
                     "for 0.75, class 1; and for 0.90 and for everyone, class 0, with its 2,191 languages. What "
                     "would it take to serve those?",
            "flip": "Your classes are too high, or missing: you stop at the first class whose share is still too "
                    "small. Which way should the comparison go?",
            "exact": "Your function finds a class only when the share is exactly the goal. Does a larger share not "
                     "reach the goal too?",
            "share": "Your function gives `speaker_share` the goal in place of the class. Which name holds the class "
                     "that the `for` is at?",
            "strict": "Your function finds no class for everyone: a share of exactly 1 does not count for you. Does "
                      "at least 1 include 1?",
            "off": "Some values differ from the course's. Do you test whether `speaker_share(classes, group)` is at "
                   "least `share`?",
            "elsewhere": "Right for these goals, but not for every case of the check. Does your function look at the "
                         "classes it gets?",
            "axis": "class",
            "goal": "at least {p}",
            "mine": "yours",
            "course": "course",
            "rule": "Line: the share of the speakers from each class up.",
            "count": "{n} of 5 goals right",
        },
    },
    "nl": {
        "yours": {"behind": "jouw behind", "speaker_share": "jouw speaker_share", "reach": "jouw reach"},
        "alt": {"behind": "De vijftien talen van de tabel als tekens bij de score, als percentage van de score in "
                          "het Engels, en de talen onder drie grenzen volgens jouw behind: {rows}.",
                "speaker_share": "De 7,5 miljard sprekers van tabel 1 als een balk in zes klassen, en het deel van "
                                 "de sprekers vanaf vier klassen volgens jouw speaker_share: {rows}.",
                "reach": "Het deel van de sprekers in de klassen vanaf elke klasse, van klasse 5 alleen tot alle zes "
                         "klassen, en de klasse voor vijf doelen volgens jouw reach: {rows}."},
        "behind": {
            "title": "Jouw behind, bij drie grenzen",
            "intro": "De vijftien talen van de tabel van Anthropic, als tekens bij de score van het kleinste model, "
                     "als percentage van de score in het Engels. Daaronder: de talen onder elke grens volgens jouw "
                     "`behind`, en hoeveel talen de course vindt.",
            "none": "Nog geen afbeelding: zodra je functie een lijst geeft bij een grens, verschijnen de talen hier.",
            "right": "Goed: onder 97 blijven vijf talen achter, onder 95 Swahili en Yoruba, en onder 90 alleen "
                     "Yoruba. Koreaans, met precies 97,0, ligt niet onder 97. Hoe groot mag het verschil voor jou "
                     "zijn?",
            "above": "Je lijsten bevatten de talen op of boven de grens, de talen waarin het model goed scoort. "
                     "Welke talen blijven achter?",
            "scores": "Je lijsten bevatten de scores, niet de namen van de talen. Welke van de twee namen in "
                      "`for name, score` bevat de taal?",
            "english": "Je lijsten bevatten elke taal onder het Engels, bij elke grens. Welke naam bevat de grens?",
            "edge": "Je lijst onder 97 bevat Koreaans, met precies 97,0. Ligt een score precies op de grens eronder?",
            "off": "Sommige lijsten verschillen van de lijsten van de course. Bevat `names` de naam van elke taal "
                   "met een score onder `limit`?",
            "elsewhere": "Goed voor deze grenzen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "lijst als argument?",
            "axis": "procent van het Engels",
            "limit": "onder {n}",
            "head": "talen achter",
            "mine": "jouw",
            "course": "course",
            "rule": "In de rij: jouw lijst; in het vakje: het aantal talen erin.",
            "count": "{n} van de 3 grenzen goed",
        },
        "speaker_share": {
            "title": "Jouw speaker_share, vanaf vier klassen",
            "intro": "De balk bevat de 7,5 miljard sprekers van tabel 1 van Joshi en anderen, verdeeld over de zes "
                     "klassen, van klasse 5 links tot klasse 0 rechts. Daaronder: het deel van de sprekers in de "
                     "klassen vanaf elke klasse, volgens jouw `speaker_share` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft bij een klasse, verschijnen de waarden "
                    "hier.",
            "right": "Goed: klasse 5 alleen heeft 0,33 van de sprekers, vanaf klasse 4 0,55, en vanaf klasse 1 "
                     "0,87. Toch bevat klasse 0 2191 van de 2485 talen. Wie spreekt deze talen?",
            "below": "Je waarden zijn het deel van de klassen onder elke klasse: samen met de waarden van de course "
                     "geeft dat 1. Welke klassen horen mee te tellen?",
            "above": "Je waarden laten de klasse van de rij zelf weg, en vanaf klasse 5 krijg je zo 0. Telt de "
                     "klasse `lowest` mee?",
            "languages": "Je waarden zijn heel klein: je telt talen op en deelt het resultaat door sprekers. Welk "
                         "getal telt mensen?",
            "only": "Je waarden bevatten alleen de klasse van de rij, en zo klopt alleen de rij van klasse 5. "
                    "Tellen de klassen erboven ook mee?",
            "off": "Sommige waarden verschillen van de waarden van de course. Telt `served` de sprekers op van de "
                   "klassen vanaf `lowest`?",
            "elsewhere": "Goed voor deze klassen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "klassen als argument?",
            "bar": "7,5 miljard sprekers per klasse",
            "limit": "vanaf klasse {k}",
            "head": "sprekers bediend",
            "mine": "jouw",
            "course": "course",
            "rule": "Balk: het deel volgens de course.",
            "count": "{n} van de 4 klassen goed",
        },
        "reach": {
            "title": "Jouw reach, voor vijf doelen",
            "intro": "De lijn toont het deel van de sprekers in de klassen vanaf elke klasse, van klasse 5 alleen "
                     "links tot alle zes klassen rechts. Daaronder: vijf doelen voor het deel van de sprekers, en de "
                     "hoogste klasse met elk doel, volgens jouw `reach` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een klasse geeft bij een doel, verschijnen de waarden "
                    "hier.",
            "right": "Goed: voor 0,30 van de sprekers is klasse 5 genoeg; voor 0,50 moet technologie tot klasse 4 "
                     "reiken; voor 0,75 tot klasse 1; en voor 0,90 en voor iedereen tot klasse 0, met 2191 talen. "
                     "Wat is er nodig om deze talen te bedienen?",
            "flip": "Je klassen zijn te hoog, of ontbreken: je stopt bij de eerste klasse met een te klein deel. "
                    "Welke kant op hoort de vergelijking?",
            "exact": "Je functie vindt alleen een klasse bij een deel van precies het doel. Haalt een groter deel "
                     "het doel dan niet?",
            "share": "Je functie geeft `speaker_share` het doel in plaats van de klasse. Welke naam bevat de klasse "
                     "waar de `for` nu is?",
            "strict": "Je functie vindt geen klasse voor iedereen: een deel van precies 1 telt voor jou niet. Valt "
                      "1 onder minstens 1?",
            "off": "Sommige waarden verschillen van de waarden van de course. Test je of "
                   "`speaker_share(classes, group)` minstens `share` is?",
            "elsewhere": "Goed voor deze doelen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "klassen als argument?",
            "axis": "klasse",
            "goal": "minstens {p}",
            "mine": "jouw",
            "course": "course",
            "rule": "Lijn: het deel van de sprekers vanaf elke klasse.",
            "count": "{n} van de 5 doelen goed",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _same_values(a, b) -> bool:
    """The same value, the way the check compares: 9 and 9.0 are the same, and so are two lists of the same pairs."""
    return check.same_value(a, b)


def _plain_value(v):
    """A value as plain Python: a float rounded to four decimals and a whole float as a whole number, so that
    6.000000000000001 and -0.0 show as 6 and 0, in lists and dicts too."""
    if isinstance(v, list):
        return [_plain_value(x) for x in v]
    if isinstance(v, dict):
        return {k: _plain_value(x) for k, x in v.items()}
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
    names = {"behind": behind, "speaker_share": speaker_share}
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _decimal(v, lang: str) -> str:
    """A value of the learner's in a small cell: a number with two decimals as the text writes it, anything else as
    Python writes it, cut short."""
    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and abs(v) < 1e6:
        return _num(v, 2, lang)
    return _cut(_written(v), 7)


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _note_of(seen, w, got, off: bool, fn, course, variants: dict) -> str:
    """The note under a picture: the known mistake that gives the learner's values, right, or right here only."""
    if off:
        return _note(w[_pick(got, variants)], _LOSS_UI)
    if _elsewhere(seen, fn, course):
        return _note(w["elsewhere"], _LOSS_UI)
    return _note(w["right"])


BEHIND_LIMITS = (97, 95, 90)


def _score_x(score: float) -> float:
    """Where a score from 85 to 100 percent of English sits on the line of the picture of behind."""
    return 62 + (score - 85) * 16


def _names_text(v) -> str:
    """The learner's list of names in a row: the names with commas, cut short; anything else as Python writes it."""
    if isinstance(v, list) and all(isinstance(x, str) for x in v):
        text_ = ", ".join(v) if v else "[]"
    else:
        text_ = _written(_plain_value(v))
    return _cut(text_, 40)


def behind_picture(seen) -> str:
    """The fifteen languages at their scores, and for three limits the languages below it, the learner's blue where
    they are the course's and purple and dashed where not, and the course's number of them."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["behind"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(SCORES), limit) for limit in BEHIND_LIMITS]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = []
    for limit in BEHIND_LIMITS:
        parts += [_line(_score_x(limit), 30, _score_x(limit), 62, ink3, 0.6),
                  _t(_score_x(limit), 27, str(limit), 8, 500, ink2, "middle")]
    for name, score in SCORES:
        parts.append(_rect(_score_x(score) - 2.5, 40.5, 5, 5, ink2, rx=1))
    for name, score in (("Yoruba", 87.0), ("Swahili", 94.0)):
        parts.append(_t(_score_x(score), 56, name, 8, 500, ink2, "middle"))
    parts += [_line(_score_x(85), 64, _score_x(100), 64, ink3, 0.8)]
    parts += [_t(_score_x(s), 74, str(s), 8, 500, ink3, "middle") for s in (85, 90, 95, 100)]
    parts.append(_t(8, 86, w["axis"], 8, 500, ink3))
    parts += [_t(8, 104, w["head"], 8, 500, ink3), _t(256, 104, w["mine"], 8, 500, ink3, "middle"),
              _t(322, 104, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (limit, v) in enumerate(zip(BEHIND_LIMITS, got)):
        y = 110 + i * 16
        want = behind(SCORES, limit)
        good = _same_values(v, want)
        right_ += good
        label = w["limit"].format(n=limit)
        count = str(len(v)) if isinstance(v, list) else _cut(_written(_plain_value(v)), 6)
        parts += [_t(8, y + 8.5, label, 8.5, 500, ink),
                  _t(56, y + 8.5, _names_text(v), 8, 500, _PRED_TEXT if good else loss)]
        parts += _number_cell(236, y, count, good, 40.0)
        parts.append(_t(322, y + 8.5, str(len(want)), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_names_text(v)}")
    y = 110 + len(BEHIND_LIMITS) * 16 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(BEHIND_LIMITS)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {k: [_variant(code, "behind")(copy.deepcopy(SCORES), limit) for limit in BEHIND_LIMITS]
                for k, code in (("above", _BE_ABOVE), ("scores", _BE_SCORES), ("english", _BE_ENGLISH),
                                ("edge", _BE_EDGE))}
    note_ = _note_of(seen, w, got, off, fn, behind, variants)
    return _figure("behind", lang, parts, height, off, alt_rows, note_)


SHARE_FROM = (5, 4, 3, 1)


def speaker_share_picture(seen) -> str:
    """The speakers of Table 1 as a bar split into six classes, and from four classes up the share of the speakers,
    the learner's blue where it is the course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["speaker_share"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(CLASSES), k) for k in SHARE_FROM]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    total = sum(c[2] for c in CLASSES)
    parts, x = [], 8.0
    for k, languages, speakers in sorted(CLASSES, reverse=True):
        width = 314 * speakers / total
        parts += [_rect(x, 30, width, 16, "var(--ea-inset)", ink3, rx=1),
                  _t(x + width / 2, 41, str(k), 8, 700, ink2, "middle")]
        x += width
    parts.append(_t(8, 58, w["bar"], 8, 500, ink3))
    parts += [_t(8, 78, w["head"], 8, 500, ink3), _t(256, 78, w["mine"], 8, 500, ink3, "middle"),
              _t(322, 78, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (k, v) in enumerate(zip(SHARE_FROM, got)):
        y = 84 + i * 16
        want = speaker_share(CLASSES, k)
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["limit"].format(k=k)
        parts += [_t(8, y + 8.5, label, 8.5, 500, ink), _rect(84, y + 2, 120, 7, "none", ink3, rx=1),
                  _rect(84, y + 2, max(120 * want, 0.6), 7, ink3, rx=1)]
        parts += _number_cell(236, y, _decimal(v, lang), good, 40.0)
        parts.append(_t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 84 + len(SHARE_FROM) * 16 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(SHARE_FROM)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: [_variant(code, "speaker_share")(copy.deepcopy(CLASSES), k) for k in SHARE_FROM]
                for key, code in (("below", _SP_BELOW), ("above", _SP_ABOVE), ("languages", _SP_LANGUAGES),
                                  ("only", _SP_ONLY))}
    note_ = _note_of(seen, w, got, off, fn, speaker_share, variants)
    return _figure("speaker_share", lang, parts, height, off, alt_rows, note_)


GOALS = (0.3, 0.5, 0.75, 0.9, 1.0)


def _class_x(k: int) -> float:
    """Class 5 on the left and class 0 on the right of the picture of reach."""
    return 70 + (5 - k) * 46


def _share_y(share: float) -> float:
    return 108 - share * 76


def reach_picture(seen) -> str:
    """The share of the speakers from each class up, and for five goals the highest class that reaches it, the
    learner's blue where it is the course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["reach"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(CLASSES), goal) for goal in GOALS]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_line(_class_x(5), _share_y(0), _class_x(0), _share_y(0), ink3, 0.8)]
    for share in (0.5, 1.0):
        parts += [_line(_class_x(5), _share_y(share), _class_x(0), _share_y(share), "var(--ea-line)", 0.6),
                  _t(_class_x(5) - 8, _share_y(share) + 3, _num(share, 1, lang), 8, 500, ink3, "end")]
    parts.append(_t(_class_x(5) - 8, _share_y(0) + 3, "0", 8, 500, ink3, "end"))
    values = [(k, speaker_share(CLASSES, k)) for k in range(5, -1, -1)]
    for (a, va), (b, vb) in zip(values, values[1:]):
        parts.append(_line(_class_x(a), _share_y(va), _class_x(b), _share_y(vb), ink2, 2.0))
    parts += [_rect(_class_x(k) - 2, _share_y(v) - 2, 4, 4, ink2, rx=1) for k, v in values]
    parts += [_t(_class_x(k), 120, str(k), 8, 500, ink3, "middle") for k in range(6)]
    parts.append(_t(8, 120, w["axis"], 8, 500, ink3))
    parts += [_t(256, 142, w["mine"], 8, 500, ink3, "middle"), _t(322, 142, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (goal, v) in enumerate(zip(GOALS, got)):
        y = 148 + i * 16
        want = reach(CLASSES, goal)
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["goal"].format(p=_num(goal, 2, lang))
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink))
        parts += _number_cell(236, y, _cut(_written(_plain_value(v)), 6), good, 40.0)
        parts.append(_t(322, y + 8.5, str(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_written(_plain_value(v))}")
    y = 148 + len(GOALS) * 16 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(GOALS)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: [_variant(code, "reach")(copy.deepcopy(CLASSES), goal) for goal in GOALS]
                for key, code in (("flip", _RC_FLIP), ("exact", _RC_EXACT), ("share", _RC_SHARE),
                                  ("strict", _RC_STRICT))}
    note_ = _note_of(seen, w, got, off, fn, reach, variants)
    return _figure("reach", lang, parts, height, off, alt_rows, note_)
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
def _be(fill: str) -> str:
    return f"def behind(scores, limit):\n    names = [{fill}]\n    return names\n"


_BE_START = _be("...")
_BE = _be("name for name, score in scores if score < limit")
_BE_ABOVE = _be("name for name, score in scores if score >= limit")    # the languages at or above the limit
_BE_SCORES = _be("score for name, score in scores if score < limit")   # the scores in place of the names
_BE_ENGLISH = _be("name for name, score in scores if score < 100")     # every language below English
_BE_EDGE = _be("name for name, score in scores if score <= limit")     # almost: a score right at the limit counts


def _sp(fill: str) -> str:
    return ("def speaker_share(classes, lowest):\n    total = sum(speakers for group, languages, speakers in classes)\n"
            f"    served = {fill}\n    return served / total\n")


_SP_START = _sp("...")
_SP = _sp("sum(speakers for group, languages, speakers in classes if group >= lowest)")
_SP_BELOW = _sp("sum(speakers for group, languages, speakers in classes if group < lowest)")      # the classes below
_SP_ABOVE = _sp("sum(speakers for group, languages, speakers in classes if group > lowest)")      # lowest left out
_SP_LANGUAGES = _sp("sum(languages for group, languages, speakers in classes if group >= lowest)")   # the languages
_SP_ONLY = _sp("sum(speakers for group, languages, speakers in classes if group == lowest)")   # almost: one class


def _rc(fill: str) -> str:
    return ("def reach(classes, share):\n"
            "    groups = sorted([group for group, languages, speakers in classes], reverse=True)\n"
            f"    for group in groups:\n        if {fill}:\n            return group\n    return None\n")


_RC_START = _rc("...")
_RC = _rc("speaker_share(classes, group) >= share")
_RC_FLIP = _rc("speaker_share(classes, group) <= share")     # the first class that holds too few speakers
_RC_EXACT = _rc("speaker_share(classes, group) == share")    # exactly the share, not at least
_RC_SHARE = _rc("speaker_share(classes, share) >= share")    # the share in place of the class
_RC_STRICT = _rc("speaker_share(classes, group) > share")    # almost: a share right at the goal does not count


def _named(value) -> Named:
    """A list made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_SCORES = Named(SCORES, "C.SCORES")
_CLASSES = Named(CLASSES, "C.CLASSES")
_BE_HIDDEN = [(_SCORES, 97), (_SCORES, 98.1), (_SCORES, 80), (_named([["A", 80.0], ["B", 85.5]]), 85.5),
              (_named([]), 90), (_named([["A", 99.0], ["B", 70.0], ["C", 70.0]]), 75), (_SCORES, 100)]
_SP_HIDDEN = [(_CLASSES, 4), (_CLASSES, 0), (_CLASSES, 2), (_named([[5, 7, 2500], [0, 2191, 1000]]), 3),
              (_CLASSES, 6), (_named([[2, 19, 300], [1, 222, 1000], [3, 28, 1100]]), 2),
              (_named([[0, 10, 5], [1, 4, 5], [2, 1, 10]]), 1)]
_RC_HIDDEN = [(_named([[0, 100, 50], [1, 10, 50]]), 0.5), (_CLASSES, 1.0), (_CLASSES, 1.5),
              (_named([[3, 28, 1100], [5, 7, 2500], [4, 18, 1600]]), 0.9), (_CLASSES, 0.3), (_CLASSES, 0.9),
              (_named([[1, 50, 30], [4, 5, 70]]), 0.7)]

EXERCISES = {
    "behind": FunctionBox(
        name="behind",
        function="behind",
        start=_BE_START,
        solution=_BE,
        visible=[(_SCORES, 95), (_SCORES, 90)],
        hidden=_BE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=behind_picture,
        mistakes=[
            Mistake("above", wrong=_BE_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: you keep the languages at or above the "
                       "limit, the ones the model serves well. Which languages fall behind?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de talen op of boven de grens over, "
                       "de talen waarin het model goed scoort. Welke talen blijven achter?"),
            Mistake("scores", wrong=_BE_SCORES,
                    en="`{call}` gives {got}, and it should give {want}: you keep the scores, not the names of the "
                       "languages. Which of the two names in `for name, score` holds the language?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de scores over, niet de namen van de "
                       "talen. Welke van de twee namen in `for name, score` bevat de taal?"),
            Mistake("english", wrong=_BE_ENGLISH,
                    en="`{call}` gives {got}, and it should give {want}: you compare with 100, the score of English, "
                       "and not with the limit. Which name holds the limit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt met 100, de score van het "
                       "Engels, en niet met de grens. Welke naam bevat de grens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the names of the languages in `scores` whose score is below "
                            "`limit`.",
                      "nl": "Vervang de `...` door de namen van de talen in `scores` met een score onder `limit`."},
            "arguments": _args_text("scores, limit", {"en": "a list of scores and a limit",
                                                      "nl": "een lijst scores en een grens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `names` hold the name of each "
                            "language whose `score` is below `limit`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `names` de naam van elke taal met "
                            "een `score` onder `limit`?"},
            "almost": {"en": "Right for the cases the check shows first, where no score lands right on the limit. "
                             "But `{call}` gives {got}, and it should give {want}. Is a score right at the limit "
                             "below it?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin geen score precies op de grens valt. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Ligt een score precies op de "
                             "grens eronder?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: below 95% of the English score, Swahili and "
                              "Yoruba fall behind, and below 97%, five languages. How many people speak those "
                              "languages?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: onder 95% van de Engelse score blijven "
                              "Swahili en Yoruba achter, en onder 97% vijf talen. Hoeveel mensen spreken deze talen?"},
        },
    ),
    "speaker_share": FunctionBox(
        name="speaker_share",
        function="speaker_share",
        start=_SP_START,
        solution=_SP,
        visible=[(_CLASSES, 5), (_named([[0, 300, 40], [1, 20, 60]]), 1)],
        hidden=_SP_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=speaker_share_picture,
        mistakes=[
            Mistake("below", wrong=_SP_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: you add up the classes below `lowest`, not "
                       "the classes from `lowest` up. Which classes have at least the resources of `lowest`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de klassen onder `lowest` op, niet de "
                       "klassen vanaf `lowest`. Welke klassen hebben minstens de middelen van `lowest`?"),
            Mistake("above", wrong=_SP_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: with `>`, the class `lowest` itself is left "
                       "out. Does the class `lowest` count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>` valt de klasse `lowest` zelf weg. "
                       "Telt de klasse `lowest` mee?"),
            Mistake("languages", wrong=_SP_LANGUAGES,
                    en="`{call}` gives {got}, and it should give {want}: you add up the languages, and divide them "
                       "by the speakers. Which of the three numbers of a class counts people?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de talen op en deelt het resultaat "
                       "door de sprekers. Welk van de drie getallen van een klasse telt mensen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the sum of the speakers in the classes from `lowest` up.",
                      "nl": "Vervang de `...` door de som van de sprekers in de klassen vanaf `lowest`."},
            "arguments": _args_text("classes, lowest", {"en": "a list of classes and a class",
                                                        "nl": "een lijst klassen en een klasse"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `served` add up the `speakers` of "
                            "each class whose `group` is at least `lowest`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt `served` de `speakers` op van elke "
                            "klasse met een `group` van minstens `lowest`?"},
            "almost": {"en": "Right for the cases the check shows first, where `lowest` is the highest class. But "
                             "`{call}` gives {got}, and it should give {want}. Do the classes above `lowest` count "
                             "too?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin `lowest` de hoogste klasse is. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Tellen de klassen boven `lowest` "
                             "ook mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the 7 languages of class 5 hold a third of "
                              "the speakers, and with class 4, more than half. How many languages is that, out of "
                              "2,485?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: de 7 talen van klasse 5 hebben een derde "
                              "van de sprekers, en met klasse 4 erbij meer dan de helft. Hoeveel talen zijn dat, van "
                              "de 2485?"},
        },
    ),
    "reach": FunctionBox(
        name="reach",
        function="reach",
        start=_RC_START,
        solution=_RC,
        visible=[(_CLASSES, 0.5), (_CLASSES, 0.75)],
        hidden=_RC_HIDDEN,
        names={"speaker_share": speaker_share},
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=reach_picture,
        mistakes=[
            Mistake("flip", wrong=_RC_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: with `<=`, you stop at the first class "
                       "whose share is still too small. Which way should the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `<=` stop je bij de eerste klasse met "
                       "een te klein deel. Welke kant op hoort de vergelijking?"),
            Mistake("exact", wrong=_RC_EXACT,
                    en="`{call}` gives {got}, and it should give {want}: with `==`, a class only counts when the "
                       "share is exactly `share`. Does a larger share not count as well?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `==` telt een klasse alleen bij precies "
                       "`share`. Telt een groter deel dan niet?"),
            Mistake("share", wrong=_RC_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: you give `speaker_share` the share in "
                       "place of the class. Which name holds the class that the `for` is at?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft `speaker_share` het deel in plaats "
                       "van de klasse. Welke naam bevat de klasse waar de `for` nu is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test of whether the share of the speakers in the classes from "
                            "`group` up is at least `share`.",
                      "nl": "Vervang de `...` door een test of het deel van de sprekers in de klassen vanaf `group` "
                            "minstens `share` is."},
            "arguments": _args_text("classes, share", {"en": "a list of classes and a share",
                                                       "nl": "een lijst klassen en een deel"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you test whether "
                            "`speaker_share(classes, group)` is at least `share`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Test je of "
                            "`speaker_share(classes, group)` minstens `share` is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. What if the share of the speakers is exactly `share`?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. En als het deel van de sprekers precies `share` is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: for half of the speakers, technology has to "
                              "reach class 4; for three quarters, class 1; and for nine in ten, class 0, with its "
                              "2,191 languages. What does that ask of the people who build models?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: voor de helft van de sprekers moet "
                              "technologie tot klasse 4 reiken, voor driekwart tot klasse 1, en voor negen op de tien "
                              "tot klasse 0, met 2191 talen. Wat vraagt dat van de makers van modellen?"},
        },
    ),
}

REQUIRED = ["behind", "speaker_share", "reach", "test"]

CASES = [
    ("behind", _BE_START, "empty", None),
    ("behind", "", "empty", None),
    ("behind", _BE, "correct", None),
    ("behind", _be("name for name, score in scores if limit > score"), "correct", None),
    ("behind", _be("pair[0] for pair in scores if pair[1] < limit"), "correct", None),
    ("behind", _be("n for n, s in scores if not s >= limit"), "correct", None),
    ("behind", _BE_ABOVE, "wrong", "above"),
    ("behind", _BE_SCORES, "wrong", "scores"),
    ("behind", _BE_ENGLISH, "wrong", "english"),
    ("behind", _BE_EDGE, "almost", None),
    ("behind", _be("name for name, score in scores if score < limit - 5"), "wrong", None),
    ("behind", _be("name for name, score in scores if score <"), "error", None),
    ("behind", _BE.replace("def behind(scores, limit):", "def behind(scores):"), "error", "arguments"),
    ("behind", _BE.replace("    return names\n", "    answer = names\n"), "wrong", "no-return"),
    ("behind", _BE.replace("    return names\n", "    print(names)\n"), "wrong", "prints"),
    ("behind", _BE + "    more = ...\n", "wrong", "dots-left"),
    ("behind", "x = 1\n", "wrong", "no-function"),
    ("speaker_share", _SP_START, "empty", None),
    ("speaker_share", "", "empty", None),
    ("speaker_share", _SP, "correct", None),
    ("speaker_share", _sp("sum(s for g, n, s in classes if g >= lowest)"), "correct", None),
    ("speaker_share", _sp("sum(c[2] for c in classes if c[0] >= lowest)"), "correct", None),
    ("speaker_share", _sp("sum(speakers for group, languages, speakers in classes if not group < lowest)"),
     "correct", None),
    ("speaker_share", _SP_BELOW, "wrong", "below"),
    ("speaker_share", _SP_ABOVE, "wrong", "above"),
    ("speaker_share", _SP_LANGUAGES, "wrong", "languages"),
    ("speaker_share", _SP_ONLY, "almost", None),
    ("speaker_share", _sp("sum(speakers for group, languages, speakers in classes if group >= 4)"), "wrong", None),
    ("speaker_share", _sp("sum(speakers for group, languages, speakers in classes if group >="), "error", None),
    ("speaker_share", _SP.replace("def speaker_share(classes, lowest):", "def speaker_share(classes):"), "error",
     "arguments"),
    ("speaker_share", _SP.replace("    return served / total\n", "    answer = served / total\n"), "wrong",
     "no-return"),
    ("speaker_share", _SP.replace("    return served / total\n", "    print(served / total)\n"), "wrong", "prints"),
    ("speaker_share", _SP + "    more = ...\n", "wrong", "dots-left"),
    ("speaker_share", "x = 1\n", "wrong", "no-function"),
    ("reach", _RC_START, "empty", None),
    ("reach", "", "empty", None),
    ("reach", _RC, "correct", None),
    ("reach", _rc("not speaker_share(classes, group) < share"), "correct", None),
    ("reach", _rc("share <= speaker_share(classes, group)"), "correct", None),
    ("reach", _RC_FLIP, "wrong", "flip"),
    ("reach", _RC_EXACT, "wrong", "exact"),
    ("reach", _RC_SHARE, "wrong", "share"),
    ("reach", _RC_STRICT, "almost", None),
    ("reach", _rc("speaker_share(classes, group) >= share + 0.2"), "wrong", None),
    ("reach", _rc("speaker_share(classes, group) >="), "error", None),
    ("reach", _RC.replace("def reach(classes, share):", "def reach(classes):"), "error", "arguments"),
    ("reach", _RC.replace("            return group\n", "            answer = group\n"), "wrong", "unreached"),
    ("reach", _RC.replace("            return group\n", "            print(group)\n"), "wrong", "prints"),
    ("reach", _RC + "    more = ...\n", "wrong", "dots-left"),
    ("reach", "x = 1\n", "wrong", "no-function"),
]
