# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-cultural-homogenization: pairs gives the word pairs of a text; distinct measures how
varied a group of texts is, as the share of different word groups among all word groups; and agree gives the share of
questions on which a model answers like the people of a country.

Sources, read on 4 December 2026.
- Anil R. Doshi and Oliver P. Hauser, Generative AI enhances individual creativity but reduces the collective
  diversity of novel content, Science Advances 10, eadn5290, 12 July 2024, https://arxiv.org/abs/2312.00506v2 and
  https://ore.exeter.ac.uk/rest/bitstreams/199326/retrieve: 293 writers each wrote a story of eight sentences, 95 on
  their own, 100 with one idea of a large language model and 98 with up to five ideas; 600 evaluators judged the
  stories; with one idea the stories were judged 5.4% more novel and 3.7% more useful, with up to five ideas 8.1% and
  9.0%; for the less creative writers 6.3% and 5.5%, and 10.7% and 11.5%; "access to generative AI ideas causes
  stories to be evaluated as more creative"; "Less creative writers experience greater uplifts for their stories";
  "generative AI–enabled stories are more similar to each other than stories by humans alone."; "collectively a
  narrower scope of novel content is produced".
- Dhruv Agarwal, Mor Naaman and Aditya Vashistha, AI Suggestions Homogenize Writing Toward Western Styles and Diminish
  Cultural Nuances, CHI '25, Yokohama, https://arxiv.org/abs/2409.11360 and https://arxiv.org/html/2409.11360v3: 118
  participants, 60 in India and 58 in the United States, wrote four short essays each (a favorite food, a celebrity, a
  festival and an email asking for leave), with or without suggestions that complete the sentence; "AI provided
  greater efficiency gains for Americans compared to Indians."; "AI suggestions led Indian participants to adopt
  Western writing styles"; "Indians lose cultural nuance and describe their own food and festivals from a Western
  gaze."; "shifting preferences toward Western cultural artifacts such as food items".
- Vishakh Padmakumar and a co-author, Does Writing with Language Models Reduce Content Diversity?, ICLR 2024,
  https://arxiv.org/html/2309.05196v3: 38 writers wrote 300 argumentative essays on their own, with a base model or
  with InstructGPT; diversity as the share of unique n-grams among all n-grams of a group of essays; "Writing with
  InstructGPT produces more similar content."; "Essays written with InstructGPT are the least diverse across n-gram
  sizes."; it "results in a statistically significant reduction in diversity"; writing with the base model did not
  make the essays more alike.
- Jiwei Li, Michel Galley, Chris Brockett, Jianfeng Gao and Bill Dolan, A Diversity-Promoting Objective Function for
  Neural Conversation Models, NAACL-HLT 2016, San Diego, pages 110 to 119, https://aclanthology.org/N16-1014/ and
  https://www.arxiv.org/pdf/1510.03055: "distinct-1 and distinct-2 are respectively the number of distinct unigrams
  and bigrams" "divided by total number of generated words."; models of conversation "tend to generate safe,
  commonplace responses", "often involving high-frequency phrases along the lines of I don’t know or I’m OK"; such
  answers "constitute 32% percent of all generated responses". The lesson divides by the number of word groups, as
  Padmakumar and the co-author do, so that a value lies between 0 and 1.
- Barrett R. Anderson, Jash Hemant Shah and Max Kreminski, Homogenization Effects of Large Language Models on Human
  Creative Ideation, Creativity and Cognition 2024, Chicago, https://arxiv.org/html/2402.01536v2: 36 participants, 33
  analysed, came up with ideas with ChatGPT or with the Oblique Strategies cards; with ChatGPT they came up with more
  ideas, 8.39 against 7.32 on average, and the ideas of different participants were more alike, a similarity of .28
  against .24 (p = 0.038), while the ideas of each participant were not; "different users tended to produce less
  semantically distinct ideas with ChatGPT than with an alternative CST".
- Mohammad Atari, Mona J. Xue, Peter S. Park, Damián E. Blasi and Joseph Henrich, Which Humans?, PsyArXiv, September
  2023, https://www.hks.harvard.edu/centers/cid/publications/which-humans and
  https://coevolution.fas.harvard.edu/sites/projects.iq.harvard.edu/files/culture_cognition_coevol_lab/files/which_humans_09222023.pdf:
  the answers of a large language model to the questions of the World Values Survey, beside those of 94,278 people in
  65 nations; the model "most resembles that of people from Western, Educated, Industrialized, Rich, and Democratic
  (WEIRD) societies"; over 49 nations a "substantial inverse correlation between cultural distance from the United
  States" and how much the model resembles the people of a nation, r = -.70; "“WEIRD in, WEIRD out” might be the
  answer".

The stories, the answers of the model, the countries A to E and their distances are made up for the lesson, not given
by the sources. The values of the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-cultural-homogenization"
LANGS = ("en", "nl")

# Six made-up stories of nine words, written by six people on their own, and six written with the same model's
# suggestions
ALONE = [
    "a storm tore the sails off our little boat",
    "grandma kept an old compass that always pointed home",
    "the lighthouse keeper heard soft singing under the waves",
    "we found a bottle with a letter from 1890",
    "the fish market sold a map instead of fish",
    "two sisters rowed to an island nobody could find",
]
HELPED = [
    "a young sailor found a mysterious map on deck",
    "the young sailor followed a mysterious map to sea",
    "a mysterious map led a young sailor to treasure",
    "a young sailor found a mysterious map and gold",
    "the mysterious map showed a young sailor the way",
    "a young sailor and a mysterious map set out",
]
SENTENCE = "The mysterious map showed a young sailor the way"   # one story, with a capital, for the word pairs
# Made-up answers to ten questions of a survey, each a choice from 1 to 4: a model's, and the most common answer of
# the people of five made-up countries, with how far each country lies from the United States in culture
MODEL = [3, 1, 4, 2, 2, 3, 1, 4, 2, 3]
PEOPLE = {
    "A": [3, 1, 4, 2, 2, 3, 1, 4, 2, 4],
    "B": [3, 1, 4, 2, 3, 3, 1, 4, 1, 3],
    "C": [2, 1, 3, 2, 2, 4, 1, 3, 2, 1],
    "D": [3, 2, 4, 1, 2, 3, 2, 4, 3, 3],
    "E": [1, 3, 2, 4, 2, 1, 3, 2, 4, 3],
}
DISTANCE = {"A": 0.03, "B": 0.07, "C": 0.12, "D": 0.16, "E": 0.24}
# The studies of the lesson: Doshi and Hauser 2024, Anderson, Shah and Kreminski 2024, Agarwal, Naaman and Vashistha
# 2025, Li and others 2016, Atari and others 2023
DOSHI_WRITERS = 293                         # 95 alone, 100 with one idea, 98 with up to five ideas
DOSHI_NOVEL = (5.4, 8.1)                    # percent more novel, with one idea and with up to five ideas
DOSHI_USEFUL = (3.7, 9.0)                   # percent more useful
DOSHI_NOVEL_LESS = (6.3, 10.7)              # the same for the less creative writers
ANDERSON_SIMILAR = (0.24, 0.28)             # similarity of ideas across people: alternative cards, ChatGPT
ANDERSON_IDEAS = (7.32, 8.39)               # ideas per prompt on average
AGARWAL_PEOPLE = (60, 58)                   # in India and in the United States
LI_SAFE = 32                                # percent of the answers that were safe, commonplace phrases
ATARI_PEOPLE, ATARI_NATIONS, ATARI_R = 94278, 65, -0.70


def pairs(text):
    words = text.split()
    return [(words[i].lower(), words[i + 1].lower()) for i in range(len(words) - 1)]


def distinct(texts, n):
    grams = []
    for text in texts:
        words = text.lower().split()
        grams += [tuple(words[i:i + n]) for i in range(len(words) - n + 1)]
    if not grams:
        return 0.0
    return len(set(grams)) / len(grams)


def agree(model, people):
    same = [model[i] == people[i] for i in range(len(model))]
    return sum(same) / len(same)


def _top_pairs(texts) -> list:
    """The word pairs that come back most often in a group of texts, with how often, most often first."""
    counts = {}
    for text in texts:
        for pair in pairs(text):
            counts[pair] = counts.get(pair, 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    all_alone = [g for t in ALONE for g in pairs(t)]
    all_helped = [g for t in HELPED for g in pairs(t)]
    return {
        "pairs_alone": len(all_alone),                                  # 48 word pairs
        "different_alone": len(set(all_alone)),                         # 48 different
        "pairs_helped": len(all_helped),                                # 48 word pairs
        "different_helped": len(set(all_helped)),                       # 28 different
        "alone": [round(distinct(ALONE, n), 4) for n in (1, 2, 3)],     # 0.8519, 1.0, 1.0
        "helped": [round(distinct(HELPED, n), 4) for n in (1, 2, 3)],   # 0.3704, 0.5833, 0.7381
        "each_helped": [distinct([t], 2) for t in HELPED],              # every story on its own: 1.0
        "top": _top_pairs(HELPED)[:2],                                  # young sailor and mysterious map, 6 times
        "agree": {c: agree(MODEL, PEOPLE[c]) for c in PEOPLE},          # 0.9, 0.8, 0.5, 0.6, 0.2
        "doshi_alone": DOSHI_WRITERS - 100 - 98,                        # 95 wrote alone
        "agarwal": sum(AGARWAL_PEOPLE),                                 # 118 participants
        "anderson_more": round(100 * (ANDERSON_IDEAS[1] / ANDERSON_IDEAS[0] - 1), 1),   # 14.6% more ideas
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
        "title": "Six stories alone, six with one model",
        "bars": "Different word pairs among all 48",
        "rows": ("alone", "with the model"),
        "value": "{v}, {k} of 48",
        "top": "Pairs that come back most with the model:",
        "times": "{a} {b} ×{n}",
        "timeline": "Studies of sameness, 2016 to 2025",
        "events": (("2016", "distinct-n: the share of different word groups"),
                   ("Sep 2023", "Which Humans?: a model answers like WEIRD people"),
                   ("May 2024", "Essays with InstructGPT: less diverse together"),
                   ("Jun 2024", "Ideas with ChatGPT: more alike across people"),
                   ("Jul 2024", "Stories with AI ideas: more creative, more alike"),
                   ("Apr 2025", "Writers in India nudged toward Western styles")),
        "source": ("Li et al. 2016, Atari et al. 2023, Padmakumar and co-author 2024,",
                   "Anderson et al. 2024, Doshi and Hauser 2024, Agarwal et al. 2025."),
        "alt": "Two bars for twelve made-up stories of nine words: in the six stories written alone, 48 of the 48 word "
               "pairs are different, a distinct-2 of 1.00; in the six written with the same model, 28 of 48, 0.58. "
               "The pairs that come back most with the model: mysterious map and young sailor six times, a "
               "mysterious and a young five times. Under them a timeline: distinct-n in 2016, Which Humans? in "
               "September 2023, essays with InstructGPT in May 2024, ideas with ChatGPT in June 2024, stories with "
               "AI ideas in July 2024, and writers in India nudged toward Western styles in April 2025.",
    },
    "nl": {
        "title": "Zes verhalen zonder hulp, zes met één model",
        "bars": "Verschillende woordparen van alle 48",
        "rows": ("zonder hulp", "met het model"),
        "value": "{v}, {k} van 48",
        "top": "Vaakst terugkerende paren met het model:",
        "times": "{a} {b} ×{n}",
        "timeline": "Studies naar eenvormigheid, 2016 tot 2025",
        "events": (("2016", "distinct-n: het deel verschillende woordgroepen"),
                   ("sep 2023", "Which Humans?: een model antwoordt als WEIRD-mensen"),
                   ("mei 2024", "Essays met InstructGPT: samen minder divers"),
                   ("jun 2024", "Ideeën met ChatGPT: meer gelijk tussen mensen"),
                   ("jul 2024", "Verhalen met AI-ideeën: creatiever, meer gelijk"),
                   ("apr 2025", "Schrijvers in India richting westerse stijl")),
        "source": ("Li e.a. 2016, Atari e.a. 2023, Padmakumar en coauteur 2024,",
                   "Anderson e.a. 2024, Doshi en Hauser 2024, Agarwal e.a. 2025."),
        "alt": "Twee balken voor twaalf verzonnen verhalen van negen woorden: in de zes verhalen zonder hulp zijn 48 "
               "van de 48 woordparen verschillend, een distinct-2 van 1,00; in de zes verhalen met hetzelfde model 28 "
               "van de 48, 0,58. De vaakst terugkerende paren met het model: mysterious map en young sailor zes "
               "keer, a mysterious en a young vijf keer. Daaronder een tijdlijn: distinct-n in 2016, Which Humans? in "
               "september 2023, essays met InstructGPT in mei 2024, ideeën met ChatGPT in juni 2024, verhalen met "
               "AI-ideeën in juli 2024, en schrijvers in India richting westerse stijl in april 2025.",
    },
}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def idea_picture(lang) -> str:
    """distinct-2 of the six stories written alone and the six written with the model as two bars, the pairs that
    come back most, and a timeline of the studies of the lesson, from 2016 to 2025."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700), _t(8, 32, w["bars"], 8.5, 700, ink2)]
    for row, group in enumerate((ALONE, HELPED)):
        y = 40 + row * 18
        grams = [g for t in group for g in pairs(t)]
        v = len(set(grams)) / len(grams)
        parts += [_t(8, y + 9, w["rows"][row], 8.5, 500, ink2), _rect(90, y, 160, 12, "none", "var(--ea-line)", rx=2),
                  _rect(90, y, 160 * v, 12, "var(--ea-inset)", ink2, rx=2),
                  _t(256, y + 9, w["value"].format(v=_num(v, 2, lang), k=len(set(grams))), 8, 700, ink)]
    top = _top_pairs(HELPED)[:4]
    parts += [_t(8, 88, w["top"], 8, 500, ink2),
              _t(8, 100, " · ".join(w["times"].format(a=a, b=b, n=n) for (a, b), n in top), 8, 500, ink),
              _line(8, 110, 322, 110, ink3, 0.6), _t(8, 126, w["timeline"], 8.5, 700, ink2)]
    first = 140
    parts.append(_line(56, first - 4, 56, first + (len(w["events"]) - 1) * 14 + 2, ink3, 0.8))
    for i, (when, text_) in enumerate(w["events"]):
        row = first + i * 14
        parts += [_t(50, row, when, 8, 700, ink, "end"), _rect(54, row - 5, 4, 4, ink2, rx=1),
                  _t(64, row, text_, 8, 500, ink)]
    y = first + len(w["events"]) * 14 + 6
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
        "yours": {"pairs": "your pairs", "distinct": "your distinct", "agree": "your agree"},
        "alt": {"pairs": "The word pairs of one story written with the model, as your pairs gives them: {rows}.",
                "distinct": "The variety of six stories written alone and six written with the model, as your "
                            "distinct gives it: {rows}.",
                "agree": "How often a model answers like the people of five made-up countries, as your agree gives "
                         "it: {rows}."},
        "pairs": {
            "title": "Your pairs, for one story written with the model",
            "intro": "The story `C.SENTENCE`, cut into word pairs by your `pairs` and by the course. On the right: in "
                     "how many of the six stories written with the model each pair comes back.",
            "none": "No picture yet: once your function gives the word pairs of a text, the pairs appear here.",
            "right": "Right: two pairs, `mysterious map` and `young sailor`, come back in all six stories, and "
                     "`a young` in five. Would six people on their own all write `young sailor`?",
            "same": "Every pair of yours holds one word twice. Which word comes right after word `i`?",
            "flip": "Every pair of yours is turned around. Which word of a pair comes first in the story?",
            "text": "Every pair of yours is one string. Can you make it two strings in round brackets?",
            "list": "Every pair of yours is a list. Can you use round brackets, for a tuple?",
            "case": "Your first pair keeps the capital of `The`, and the course's does not. Are `The` and `the` the "
                    "same word to you?",
            "off": "Some pairs differ from the course's. Is each pair word `i` and the word after it, both in lower "
                   "case?",
            "elsewhere": "Right for this story, but not for every case of the check. Does your function look at the "
                         "text it gets?",
            "mine": "yours",
            "course": "course",
            "stories": "in stories",
            "of": "{n} of 6",
            "count": "{n} of 8 pairs right",
        },
        "distinct": {
            "title": "Your distinct, for stories with and without the model",
            "intro": "Six stories written alone and six written with the model's suggestions, nine words each. For "
                     "`n` from 1 to 3: what your `distinct` gives, and a bar of the course's value.",
            "none": "No picture yet: once your function gives a number for a group of texts, the values appear here.",
            "right": "Right: alone every word pair is different, 1.00; with the model only 0.58, though each story on "
                     "its own still scores 1.00. Is that loss of variety in one story, or between the stories?",
            "stop": "Your groups stop at position `n`, so most of them are short or empty. Where does a group that "
                    "starts at `i` end?",
            "word": "Your values are the same for every `n`: you count single words. How many words does a group "
                    "hold?",
            "short": "Your values for `n` of 2 are the course's values for 1: each group is a word short. Does a slice "
                     "include its end position?",
            "two": "Your rows for `n` of 1 and 3 are the same as for 2: your groups are always pairs. Does the size "
                   "follow `n`?",
            "off": "Some values differ from the course's. Is each group the `n` words from position `i` on, as a "
                   "tuple?",
            "elsewhere": "Right for these stories, but not for every case of the check. Does your function look at the "
                         "texts it gets?",
            "n": "n",
            "alone": "alone",
            "helped": "with the model",
            "mine": "yours",
            "course": "course",
            "each": "Bars: the course's value, from 0 to 1.",
            "count": "{n} of 6 values right",
        },
        "agree": {
            "title": "Your agree, for five made-up countries",
            "intro": "Ten made-up survey questions: how often a model gives the most common answer of each country, "
                     "by your `agree` and by the course. The bar is how far each country lies from the United States "
                     "in culture, made up too.",
            "none": "No picture yet: once your function gives a number for two lists of answers, the countries appear "
                    "here.",
            "right": "Right: country A, close to the United States, agrees on 9 of 10 questions, country E, the "
                     "farthest, on 2. Country C agrees less than D, though closer: why is the line not perfect?",
            "count": "Your values are whole numbers of questions, up to 10. What do you divide by?",
            "flip": "Your values are 1 or more: your division is turned around. Which number goes on top?",
            "differ": "Your values rise with the distance: you give the share of questions that differ. Same or "
                      "different?",
            "off": "Some values differ from the course's. Is your answer the questions with the same answer, divided "
                   "by all questions?",
            "elsewhere": "Right for these countries, with ten questions each, but not for every case of the check. "
                         "Does your function work for a survey of any length?",
            "country": "country",
            "distance": "distance",
            "mine": "yours",
            "course": "course",
            "name": "country {name}",
            "rule": "Distance made up, from 0 to 0.3; agreement from 0 to 1.",
            "tally": "{n} of 5 countries right",
        },
    },
    "nl": {
        "yours": {"pairs": "jouw pairs", "distinct": "jouw distinct", "agree": "jouw agree"},
        "alt": {"pairs": "De woordparen van één verhaal met het model, volgens jouw pairs: {rows}.",
                "distinct": "De verscheidenheid van zes verhalen zonder hulp en zes met het model, volgens jouw "
                            "distinct: {rows}.",
                "agree": "Hoe vaak een model antwoordt als de mensen van vijf verzonnen landen, volgens jouw agree: "
                         "{rows}."},
        "pairs": {
            "title": "Jouw pairs, voor één verhaal met het model",
            "intro": "Het verhaal `C.SENTENCE`, in woordparen geknipt door jouw `pairs` en door de course. Rechts: in "
                     "hoeveel van de zes verhalen met het model elk paar terugkomt.",
            "none": "Nog geen afbeelding: zodra je functie de woordparen van een tekst geeft, verschijnen de paren "
                    "hier.",
            "right": "Goed: twee paren, `mysterious map` en `young sailor`, komen terug in alle zes verhalen, en "
                     "`a young` in vijf. Zouden zes mensen zonder hulp allemaal `young sailor` schrijven?",
            "same": "Elk paar van jou bevat twee keer hetzelfde woord. Welk woord komt direct na woord `i`?",
            "flip": "Elk paar van jou staat omgekeerd. Welk woord van een paar komt in het verhaal eerst?",
            "text": "Elk paar van jou is één string. Kun je er twee strings tussen ronde haakjes van maken?",
            "list": "Elk paar van jou is een list. Kun je ronde haakjes gebruiken, voor een tuple?",
            "case": "Je eerste paar houdt de hoofdletter van `The`, en dat van de course niet. Zijn `The` en `the` voor "
                    "jou hetzelfde woord?",
            "off": "Sommige paren verschillen van de course. Is elk paar woord `i` en het woord erna, allebei in "
                   "kleine letters?",
            "elsewhere": "Goed voor dit verhaal, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "tekst als invoer?",
            "mine": "jouw",
            "course": "course",
            "stories": "in verhalen",
            "of": "{n} van 6",
            "count": "{n} van 8 paren goed",
        },
        "distinct": {
            "title": "Jouw distinct, voor verhalen met en zonder het model",
            "intro": "Zes verhalen zonder hulp en zes met suggesties van het model, elk van negen woorden. Voor `n` van "
                     "1 tot 3: wat jouw `distinct` geeft, en een balk met de waarde van de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een groep teksten, verschijnen de "
                    "waarden hier.",
            "right": "Goed: zonder hulp is elk woordpaar anders, 1,00; met het model slechts 0,58, terwijl elk verhaal "
                     "op zichzelf nog steeds 1,00 haalt. Zit het gemis aan verscheidenheid in één verhaal, of tussen "
                     "de verhalen?",
            "stop": "Je groepen stoppen bij positie `n`, en zo zijn de meeste kort of leeg. Waar eindigt een groep met "
                    "als begin `i`?",
            "word": "Je waarden zijn voor elke `n` gelijk: je telt losse woorden. Hoeveel woorden zitten er in een "
                    "groep?",
            "short": "Je waarden voor `n` gelijk aan 2 zijn de waarden van de course voor 1: elke groep mist een "
                     "woord. Hoort de eindpositie bij een slice?",
            "two": "Je rijen voor `n` gelijk aan 1 en 3 zijn gelijk aan de rij voor 2: je groepen zijn altijd paren. "
                   "Volgt de grootte `n`?",
            "off": "Sommige waarden verschillen van de course. Is elke groep de `n` woorden vanaf positie `i`, als "
                   "tuple?",
            "elsewhere": "Goed voor deze verhalen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "teksten als invoer?",
            "n": "n",
            "alone": "zonder hulp",
            "helped": "met het model",
            "mine": "jouw",
            "course": "course",
            "each": "Balken: de waarde van de course, van 0 tot 1.",
            "count": "{n} van 6 waarden goed",
        },
        "agree": {
            "title": "Jouw agree, voor vijf verzonnen landen",
            "intro": "Tien verzonnen vragen uit een enquête: hoe vaak een model het meest gegeven antwoord van elk land "
                     "geeft, volgens jouw `agree` en volgens de course. De balk is hoe ver elk land in cultuur van de "
                     "Verenigde Staten af ligt, ook verzonnen.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor twee lijsten antwoorden, verschijnen de "
                    "landen hier.",
            "right": "Goed: land A, dicht bij de Verenigde Staten, komt op 9 van de 10 vragen overeen, land E, het "
                     "verst weg, op 2. Land C komt minder overeen dan D, terwijl C dichterbij ligt: waarom is het "
                     "verband niet volmaakt?",
            "count": "Je waarden zijn hele aantallen vragen, tot 10. Waardoor deel je?",
            "flip": "Je waarden zijn 1 of meer: je deling staat omgekeerd. Welk getal hoort bovenaan?",
            "differ": "Je waarden stijgen met de afstand: je geeft het deel van de vragen met een ander antwoord. "
                      "Hetzelfde of anders?",
            "off": "Sommige waarden verschillen van de course. Is je antwoord het aantal vragen met hetzelfde "
                   "antwoord, gedeeld door alle vragen?",
            "elsewhere": "Goed voor deze landen, elk met tien vragen, alleen niet voor elk geval van de check. Werkt je "
                         "functie voor een vragenlijst van elke lengte?",
            "country": "land",
            "distance": "afstand",
            "mine": "jouw",
            "course": "course",
            "name": "land {name}",
            "rule": "Afstand verzonnen, van 0 tot 0,3; overeenkomst van 0 tot 1.",
            "tally": "{n} van 5 landen goed",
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
    names = {}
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


def _in_helped(pair) -> int:
    """In how many of the six stories written with the model a word pair comes back."""
    return sum(pair in pairs(t) for t in HELPED)


def pairs_picture(seen) -> str:
    """The eight word pairs of one story written with the model: the learner's pair, blue where it is the course's and
    purple and dashed where not, the course's pair, and in how many of the six stories it comes back."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["pairs"]
    fn = _fn(seen)
    got = _call(lambda: fn(SENTENCE)) if fn else None
    if got is _STOPPED or got is None:
        return _none(w)
    course = pairs(SENTENCE)
    mine = list(got) if type(got) is list else [got]
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(84, 36, w["mine"], 8, 500, ink3, "middle"), _t(156, 36, w["course"], 8, 500, ink3),
             _t(322, 36, w["stories"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, pair in enumerate(course):
        y = 44 + i * 17
        shown = _cut(_written(mine[i]), 24) if i < len(mine) else "–"
        good = type(got) is list and i < len(got) and _same_values(got[i], pair)
        right_ += good
        times = _in_helped(pair)
        parts += [_t(8, y + 8.5, str(i + 1), 8, 500, ink3)] + _number_cell(24, y, shown, good, 120.0)
        parts.append(_t(156, y + 8.5, f"{pair[0]} {pair[1]}", 8.5, 500, ink))
        for k in range(6):
            parts.append(_rect(236 + k * 7, y + 2, 5, 7, ink3 if k < times else "none", "var(--ea-line)", rx=1))
        parts.append(_t(322, y + 8.5, w["of"].format(n=times), 8, 500, ink2, "end"))
        alt_rows.append(f"{i + 1}. {shown}")
    off = right_ < len(course) or len(mine) != len(course)
    height = _foot(w, parts, 44 + len(course) * 17 + 4, right_, off)
    if off:
        key = _pick([got], {k: [_variant(code, "pairs")(SENTENCE)]
                            for k, code in (("same", _PA_SAME), ("flip", _PA_FLIP), ("text", _PA_TEXT),
                                            ("list", _PA_LIST), ("case", _PA_CASE))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, pairs):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("pairs", lang, parts, height, off, alt_rows, note_)


def distinct_picture(seen) -> str:
    """distinct of the six stories written alone and the six written with the model, for n from 1 to 3: the
    learner's value, blue where it is the course's and purple and dashed where not, and a bar of the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["distinct"]
    fn = _fn(seen)
    groups = (ALONE, HELPED)
    got = _call(lambda: [[fn(copy.deepcopy(g), n) for n in (1, 2, 3)] for g in groups]) if fn else None
    if got is _STOPPED or got is None or all(v is None for row in got for v in row):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(8, 46, w["n"], 8, 500, ink3)]
    for x0, label in ((36, w["alone"]), (180, w["helped"])):
        parts += [_t(x0 + 63, 32, label, 8.5, 700, ink2, "middle"), _t(x0 + 20, 46, w["mine"], 8, 500, ink3, "middle"),
                  _t(x0 + 86, 46, w["course"], 8, 500, ink3, "middle")]
    right_, alt_rows = 0, []
    for k, n in enumerate((1, 2, 3)):
        y = 54 + k * 22
        parts.append(_t(8, y + 8.5, f"n = {n}", 8.5, 500, ink))
        row = [f"n = {n}"]
        for g, (x0, group) in enumerate(((36, ALONE), (180, HELPED))):
            v = got[g][k]
            want = distinct(group, n)
            good = isinstance(v, (int, float)) and not isinstance(v, bool) and _same_values(v, want)
            right_ += good
            parts += _number_cell(x0, y, _decimal(v, lang), good, 40.0)
            parts += [_rect(x0 + 46, y + 2, 56, 7, "none", "var(--ea-line)", rx=1),
                      _rect(x0 + 46, y + 2, 56 * want, 7, ink3, rx=1),
                      _t(x0 + 126 if g == 0 else 322, y + 8.5, _num(want, 2, lang), 8, 500, ink2, "end")]
            row.append(f"{(w['alone'], w['helped'])[g]} {_decimal(v, lang)}")
        alt_rows.append(" ".join(row))
    y = 54 + 3 * 22 + 4
    parts.append(_t(8, y + 6, w["each"], 8.5, 500, ink2))
    off = right_ < 6
    height = _foot(w, parts, y + 14, right_, off)
    if off:
        flat = [v for row in got for v in row]
        key = _pick(flat, {k: [_variant(code, "distinct")(copy.deepcopy(g), n) for g in groups for n in (1, 2, 3)]
                           for k, code in (("stop", _DI_STOP), ("word", _DI_WORD), ("short", _DI_SHORT),
                                           ("two", _DI_TWO))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, distinct):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("distinct", lang, parts, height, off, alt_rows, note_)


def agree_picture(seen) -> str:
    """How often the model answers like the people of each of the five made-up countries: the distance from the
    United States as a bar, the learner's value, blue where it is the course's and purple and dashed where not, and the
    course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["agree"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(MODEL), copy.deepcopy(PEOPLE[c])) for c in PEOPLE]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(8, 36, w["country"], 8, 500, ink3), _t(70, 36, w["distance"], 8, 500, ink3),
             _t(236, 36, w["mine"], 8, 500, ink3, "middle"), _t(322, 36, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (name, v) in enumerate(zip(PEOPLE, got)):
        y = 44 + i * 20
        want = agree(MODEL, PEOPLE[name])
        good = isinstance(v, (int, float)) and not isinstance(v, bool) and _same_values(v, want)
        right_ += good
        label = w["name"].format(name=name)
        parts += [_t(8, y + 8.5, label, 8.5, 500, ink),
                  _rect(70, y + 2, 60, 7, "none", "var(--ea-line)", rx=1),
                  _rect(70, y + 2, DISTANCE[name] / 0.3 * 60, 7, ink3, rx=1),
                  _t(136, y + 8.5, _num(DISTANCE[name], 2, lang), 8, 500, ink2)]
        parts += _number_cell(210, y, _decimal(v, lang), good, 52.0)
        parts.append(_t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 44 + len(PEOPLE) * 20 + 6
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(PEOPLE)
    height = _foot(w, parts, y + 14, right_, off, "tally")
    if off:
        key = _pick(got, {k: [_variant(code, "agree")(copy.deepcopy(MODEL), copy.deepcopy(PEOPLE[c])) for c in PEOPLE]
                          for k, code in (("count", _AG_COUNT), ("flip", _AG_FLIP), ("differ", _AG_DIFFER))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, agree):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("agree", lang, parts, height, off, alt_rows, note_)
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
def _pa(fill: str) -> str:
    return f"def pairs(text):\n    words = text.split()\n    return [{fill} for i in range(len(words) - 1)]\n"


_PA_START = _pa("...")
_PA = _pa("(words[i].lower(), words[i + 1].lower())")
_PA_SAME = _pa("(words[i].lower(), words[i].lower())")             # each word paired with itself
_PA_FLIP = _pa("(words[i + 1].lower(), words[i].lower())")         # each pair turned around
_PA_TEXT = _pa("words[i].lower() + \" \" + words[i + 1].lower()")  # one string instead of a pair
_PA_LIST = _pa("[words[i].lower(), words[i + 1].lower()]")         # a list instead of a tuple
_PA_CASE = _pa("(words[i], words[i + 1])")                         # almost: capitals kept


def _di(fill: str) -> str:
    return ("def distinct(texts, n):\n    grams = []\n    for text in texts:\n        words = text.lower().split()\n"
            f"        grams += [{fill} for i in range(len(words) - n + 1)]\n    if not grams:\n        return 0.0\n"
            "    return len(set(grams)) / len(grams)\n")


_DI_START = _di("...")
_DI = _di("tuple(words[i:i + n])")
_DI_STOP = _di("tuple(words[i:n])")              # every group stops at position n
_DI_WORD = _di("words[i]")                       # one word instead of a group of n
_DI_SHORT = _di("tuple(words[i:i + n - 1])")     # a group of one word too few
_DI_TWO = _di("tuple(words[i:i + 2])")           # almost: always pairs, whatever n is


def _ag(fill: str) -> str:
    return ("def agree(model, people):\n    same = [model[i] == people[i] for i in range(len(model))]\n"
            f"    return {fill}\n")


_AG_START = _ag("...")
_AG = _ag("sum(same) / len(same)")
_AG_COUNT = _ag("sum(same)")                     # the number of questions, not the share
_AG_FLIP = _ag("len(same) / sum(same)")          # the division turned around
_AG_DIFFER = _ag("1 - sum(same) / len(same)")    # the share of questions on which they differ
_AG_TEN = _ag("sum(same) / 10")                  # almost: always ten questions


def _named(value) -> Named:
    """A list made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_ALONE, _HELPED = Named(ALONE, "C.ALONE"), Named(HELPED, "C.HELPED")
_MODEL = Named(MODEL, "C.MODEL")
_PA_HIDDEN = [("Once upon a time",), ("THE Map",), ("",), ("one",), ("A a",), (Named(SENTENCE, "C.SENTENCE"),),
              ("we  found   a map",), (Named(HELPED[0], "C.HELPED[0]"),)]
_DI_HIDDEN = [(_ALONE, 2), (_HELPED, 2), (_HELPED, 1), (_HELPED, 3), (_named([]), 2), (_named(["one"]), 2),
              (_named(["A a A"]), 1), (_named(["x y z"]), 3), (_named(["a b", "a b"]), 4)]
_AG_HIDDEN = [(_MODEL, Named(PEOPLE["E"], "C.PEOPLE[\"E\"]")), (_named([1]), _named([1])), (_named([1]), _named([2])),
              (_named(["yes", "no"]), _named(["yes", "yes"])), (_named([1, 2, 3, 4]), _named([4, 3, 2, 1])),
              (_named([2, 2, 2]), _named([2, 2, 2])), (_named([3, 1, 4, 2]), _named([3, 1, 4, 1])), (_MODEL, _MODEL),
              (_named([1, 2]), _named([1, 2, 3]))]
EXERCISES = {
    "pairs": FunctionBox(
        name="pairs",
        function="pairs",
        start=_PA_START,
        solution=_PA,
        visible=[("we found a map",), ("the map the map",)],
        hidden=_PA_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=pairs_picture,
        mistakes=[
            Mistake("same", wrong=_PA_SAME,
                    en="`{call}` gives {got}, and it should give {want}: each word is paired with itself. Which word "
                       "comes right after word `i`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk woord staat in een paar met zichzelf. Welk "
                       "woord komt direct na woord `i`?"),
            Mistake("flip", wrong=_PA_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: each pair is turned around, with the later "
                       "word first. Which word of a pair comes first in the text?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk paar staat omgekeerd, met het latere woord "
                       "eerst. Welk woord van een paar komt in de tekst eerst?"),
            Mistake("text", wrong=_PA_TEXT,
                    en="`{call}` gives {got}, and it should give {want}: each pair is one string with a space in it. "
                       "Can you make each pair two strings in round brackets, a tuple?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk paar is één string met een spatie erin. Kun "
                       "je van elk paar twee strings tussen ronde haakjes maken, een tuple?"),
            Mistake("list", wrong=_PA_LIST,
                    en="`{call}` gives {got}, and it should give {want}: each pair is a list, in square brackets. A set "
                       "cannot hold lists, and exercise 2 puts the word groups in a set. Can you use round brackets, "
                       "for a tuple?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk paar is een list, tussen vierkante haken. "
                       "Een set kan geen lists bevatten, en in oefening 2 gaan de woordgroepen in een set. Kun je "
                       "ronde haakjes gebruiken, voor een tuple?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the pair of word `i` and the word after it, both in lower case.",
                      "nl": "Vervang de `...` door het paar van woord `i` en het woord erna, allebei in kleine "
                            "letters."},
            "arguments": _args_text("text", {"en": "one text as a string", "nl": "één tekst als string"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is each pair a tuple of word `i` and the "
                            "word after it, both in lower case?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is elk paar een tuple van woord `i` en het "
                            "woord erna, allebei in kleine letters?"},
            "almost": {"en": "Right for the cases the check shows first, written in lower case. But `{call}` gives "
                             "{got}, and it should give {want}. Does a word with a capital count as the same word as "
                             "one without?",
                       "nl": "Goed voor de eerste gevallen van de check, in kleine letters. Alleen geeft `{call}` {got}, "
                             "en het moet {want} zijn. Telt een woord met een hoofdletter als hetzelfde woord als "
                             "zonder?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which pairs of this story come back in all six "
                              "stories written with the model?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke paren van dit verhaal komen terug in "
                              "alle zes verhalen met het model?"},
        },
    ),
    "distinct": FunctionBox(
        name="distinct",
        function="distinct",
        start=_DI_START,
        solution=_DI,
        visible=[(_named(["the map the map"]), 2), (_named(["a young sailor", "a young cook"]), 2)],
        hidden=_DI_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=distinct_picture,
        mistakes=[
            Mistake("stop", wrong=_DI_STOP,
                    en="`{call}` gives {got}, and it should give {want}: your groups all stop at position `n`, so they "
                       "grow shorter and end up empty. Where does a group that starts at `i` end?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je groepen stoppen allemaal bij positie `n`, en "
                       "worden zo steeds korter en uiteindelijk leeg. Waar eindigt een groep met als begin `i`?"),
            Mistake("word", wrong=_DI_WORD,
                    en="`{call}` gives {got}, and it should give {want}: you count single words, not groups of `n` "
                       "words. How many words does a group hold?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt losse woorden, geen groepen van `n` "
                       "woorden. Hoeveel woorden zitten er in een groep?"),
            Mistake("short", wrong=_DI_SHORT,
                    en="`{call}` gives {got}, and it should give {want}: each group holds one word too few, so with "
                       "`n` of 2 you count single words. Does a slice include the word at its end position?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke groep heeft één woord te weinig, en met `n` "
                       "gelijk aan 2 tel je zo losse woorden. Hoort het woord op de eindpositie van een slice erbij?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the group of `n` words from position `i` on, as a tuple.",
                      "nl": "Vervang de `...` door de groep van `n` woorden vanaf positie `i`, als tuple."},
            "arguments": _args_text("texts, n", {"en": "a list of texts and a number of words",
                                                 "nl": "een lijst teksten en een aantal woorden"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is each group the `n` words from "
                            "position `i` on, as a tuple?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is elke groep de `n` woorden vanaf positie "
                            "`i`, als tuple?"},
            "almost": {"en": "Right for the cases the check shows first, with pairs of words. But `{call}` gives "
                             "{got}, and it should give {want}. Does the size of your groups follow `n`?",
                       "nl": "Goed voor de eerste gevallen van de check, met paren van woorden. Alleen geeft `{call}` "
                             "{got}, en het moet {want} zijn. Volgt de grootte van je groepen `n`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: each story written with the model is just as "
                              "varied on its own, so where does the variety go?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: elk verhaal met het model is op zichzelf "
                              "even gevarieerd, dus waar verdwijnt de verscheidenheid?"},
        },
    ),
    "agree": FunctionBox(
        name="agree",
        function="agree",
        start=_AG_START,
        solution=_AG,
        visible=[(_MODEL, Named(PEOPLE["A"], "C.PEOPLE[\"A\"]")), (_MODEL, Named(PEOPLE["C"], "C.PEOPLE[\"C\"]"))],
        hidden=_AG_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=agree_picture,
        mistakes=[
            Mistake("count", wrong=_AG_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: that is the number of questions with the same "
                       "answer, not the share. What do you divide that number by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het aantal vragen met hetzelfde "
                       "antwoord, niet het deel. Waardoor deel je dat aantal?"),
            Mistake("flip", wrong=_AG_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your division is turned around, all questions "
                       "divided by the questions with the same answer. Which number goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deling staat omgekeerd, alle vragen gedeeld "
                       "door de vragen met hetzelfde antwoord. Welk getal hoort bovenaan?"),
            Mistake("differ", wrong=_AG_DIFFER,
                    en="`{call}` gives {got}, and it should give {want}: that is the share of questions on which the "
                       "answers differ. Does the function ask for the same answers, or for different ones?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het deel van de vragen met een ander "
                       "antwoord. Vraagt de functie naar dezelfde antwoorden, of naar andere?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of questions on which the model gives the same answer as "
                            "the people.",
                      "nl": "Vervang de `...` door het deel van de vragen waarop het model hetzelfde antwoord geeft als "
                            "de mensen."},
            "arguments": _args_text("model, people", {"en": "the answers of a model and of people",
                                                      "nl": "de antwoorden van een model en van mensen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your answer the number of questions "
                            "with the same answer, divided by the number of questions?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je antwoord het aantal vragen met "
                            "hetzelfde antwoord, gedeeld door het aantal vragen?"},
            "almost": {"en": "Right for the cases the check shows first, with ten questions. But `{call}` gives {got}, "
                             "and it should give {want}. Does your function work for a survey of any length?",
                       "nl": "Goed voor de eerste gevallen van de check, met tien vragen. Alleen geeft `{call}` {got}, "
                             "en het moet {want} zijn. Werkt je functie voor een vragenlijst van elke lengte?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: does the agreement fall as a country lies "
                              "farther from the United States, and is that so for every country?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: daalt de overeenkomst naarmate een land "
                              "verder van de Verenigde Staten af ligt, en geldt dat voor elk land?"},
        },
    ),
}

REQUIRED = ["pairs", "distinct", "agree", "recall"]

CASES = [
    ("pairs", _PA_START, "empty", None),
    ("pairs", "", "empty", None),
    ("pairs", _PA, "correct", None),
    ("pairs", "def pairs(text):\n    words = text.lower().split()\n"
              "    return [(words[i], words[i + 1]) for i in range(len(words) - 1)]\n", "correct", None),
    ("pairs", _pa("tuple(text.lower().split()[i:i + 2])"), "correct", None),
    ("pairs", _PA_SAME, "wrong", "same"),
    ("pairs", _PA_FLIP, "wrong", "flip"),
    ("pairs", _PA_TEXT, "wrong", "text"),
    ("pairs", _PA_LIST, "wrong", "list"),
    ("pairs", _PA_CASE, "almost", None),
    ("pairs", _pa("(words[i].lower(), words[i - 1].lower())"), "wrong", None),
    ("pairs", _pa("(words[i].lower(), words[i + 1].lower()"), "error", None),
    ("pairs", _PA.replace("def pairs(text):", "def pairs():"), "error", "arguments"),
    ("pairs", _PA.replace("    return [", "    answer = ["), "wrong", "no-return"),
    ("pairs", _PA.replace("    return [", "    print([").replace(" - 1)]\n", " - 1)])\n"), "wrong", "prints"),
    ("pairs", _PA + "    more = ...\n", "wrong", "dots-left"),
    ("pairs", "x = 1\n", "wrong", "no-function"),
    ("distinct", _DI_START, "empty", None),
    ("distinct", "", "empty", None),
    ("distinct", _DI, "correct", None),
    ("distinct", _di("tuple(words[i:n + i])"), "correct", None),
    ("distinct", _di("tuple(words)[i:i + n]"), "correct", None),
    ("distinct", _DI_STOP, "wrong", "stop"),
    ("distinct", _DI_WORD, "wrong", "word"),
    ("distinct", _DI_SHORT, "wrong", "short"),
    ("distinct", _DI_TWO, "almost", None),
    ("distinct", _di("tuple(words[0:n])"), "wrong", None),
    ("distinct", _di("tuple(words[i:i + n)"), "error", None),
    ("distinct", _DI.replace("def distinct(texts, n):", "def distinct(texts):"), "error", "arguments"),
    ("distinct", _DI.replace("    return len(set(", "    answer = len(set("), "wrong", "unreached"),
    ("distinct", _DI.replace("    return len(set(grams)) / len(grams)\n", "    print(len(set(grams)) / len(grams))\n"),
     "wrong", "prints"),
    ("distinct", _DI + "    more = ...\n", "wrong", "dots-left"),
    ("distinct", "x = 1\n", "wrong", "no-function"),
    ("agree", _AG_START, "empty", None),
    ("agree", "", "empty", None),
    ("agree", _AG, "correct", None),
    ("agree", _ag("sum(same) / len(model)"), "correct", None),
    ("agree", _ag("same.count(True) / len(same)"), "correct", None),
    ("agree", _AG_COUNT, "wrong", "count"),
    ("agree", _AG_FLIP, "wrong", "flip"),
    ("agree", _AG_DIFFER, "wrong", "differ"),
    ("agree", _AG_TEN, "almost", None),
    ("agree", _ag("sum(same) / 2"), "wrong", None),
    ("agree", _ag("sum(same) / len(same"), "error", None),
    ("agree", _AG.replace("def agree(model, people):", "def agree(model):"), "error", "arguments"),
    ("agree", _AG.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("agree", _AG.replace("    return sum(same) / len(same)\n", "    print(sum(same) / len(same))\n"), "wrong",
     "prints"),
    ("agree", _AG + "    more = ...\n", "wrong", "dots-left"),
    ("agree", "x = 1\n", "wrong", "no-function"),
]
