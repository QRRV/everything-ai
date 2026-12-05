# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-public-participation: share gives the share of agree among the votes on a statement that
are not a pass; common gives the statements that every opinion group agrees with, at least as much as a bar; and
preferred gives the share of the people who rated the statement of the machine higher than the one of a human mediator.

Sources, read on 5 December 2026. The votes, the statements, the opinion groups A to C, the bars and the ratings of the
exercises are made up; the numbers of the citizens' assembly in French-speaking Switzerland, of Edinburgh, of Polis and
vTaiwan, of the public input to the rules of a chatbot and of the Habermas machine are from the sources.
- EPFL AI Center, Citizen's Assembly on AI, https://ai.epfl.ch/innovation/citizens-assembly-on-ai : the assembly was
  "organized in november 2025 by the EPFL AI Center" with the University of Geneva and Demoscan; it draws on "a survey of
  734 residents of French-speaking Switzerland" and on "the reflections of 40 randomly selected citizens of Romandie
  representing the diversity of the population"; "Through 20 concrete proposals, participants outline the foundations of
  responsible AI governance", "centered on privacy protection, transparency, and meaningful human control". The final
  report (February 2026, an English translation of the French original),
  https://ai.epfl.ch/wp-content/uploads/Citizens_Assembly_AI_2025_ENG.pdf : the assembly met over four days, spread
  across two weekends, on 1 and 2 November and 15 and 16 November 2025, and approved its proposals by vote, without
  shares in the report; three of them: "Create a new federal office for AI and new technologies to define and implement
  a political strategy"; "Tax or levy providers that generate lasting job losses because of AI."; "Allow the author to
  refuse the use and modification of their work by AI." From the survey of 734 residents: "90% of respondents believe
  that AI systems should always clearly inform users".
- University of Edinburgh, news of 5 June 2026,
  https://www.ed.ac.uk/news/citizens-assembly-key-to-giving-public-a-voice-on-ai : the Edinburgh Data and AI Exchange,
  a day-long stakeholder assembly in the spring of 2026: "The event brought together 99 participants from central and
  local government", the NHS, finance, academia, civic society and the wider public; it recommends a standing citizens'
  assembly on AI and society, and "The report argues this should be a permanent, properly resourced mechanism"; a
  citizens' assembly is a group of members of the public, "selected through a process of random sampling designed to
  reflect the demographic makeup of the wider population"; "60 per cent of UK adults do not feel they have meaningful
  input on government decisions about AI".
- The Computational Democracy Project, a nonprofit, pages without a date: https://compdemocracy.org/Polis : "Polis is
  open source software released under the AGPL3 license"; participants "submit short text statements, or comments,
  (<140 characters)", sent "to other participants to vote on by clicking agree, disagree or pass."; "a behind-the-scenes
  algorithm sorts participants into diverse clusters of like-minded responders."; "Polis has been used with populations
  ranging from 40 to 40,000 people." https://compdemocracy.org/opinion-groups : opinion groups are "(subsets of the
  participant body which tend to agree with each other)."; Polis aims to "surface points of common ground by looking at
  group informed consensus". https://compdemocracy.org/Case-studies/2014-vTaiwan/ : "The first test of vTaiwan was in
  August 2015 on how to regulate the ride sharing service Uber.", "resulting in Polis' first national-scale deployment";
  "today vTaiwan contains the longest running, national-scale implementation of Polis."; "Polis is only one of the open
  source softwares used in the vTaiwan process"; staff of the agencies that can change the policy must take part.
- Anthropic and the Collective Intelligence Project, Collective Constitutional AI, 17 October 2023,
  https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input : about
  1,000 Americans wrote and voted on rules for a chatbot with Polis: "participants contributed 1,127 statements to the
  Polis, and cast 38,252 votes (an average of 34 votes per person)"; Polis found two opinion groups; "After moderation, we
  had 275 public statements, far more than the 58 principles in the Standard constitution"; the rules of the public and
  the company's own showed "roughly 50% overlap in concepts and values".
- M. H. Tessler, M. A. Bakker, D. Jarrett, H. Sheahan, M. Chadwick, R. Koster, G. Evans, L. Campbell-Gillingham,
  T. Collins, D. C. Parkes, M. Botvinick and C. Summerfield, AI can help humans find common ground in democratic
  deliberation, Science, 18 October 2024, DOI 10.1126/science.adq2852, the page of Google DeepMind:
  https://deepmind.google/research/publications/ai-can-help-humans-find-common-ground-in-democratic-deliberation/ :
  5,734 participants; "Collective deliberation can be slow, difficult to scale, and unequally attentive to different
  voices."; "the AI mediator iteratively generates and refines statements that express common ground among the group";
  participants "preferred AI-generated statements to those written by human mediators", "rating them as more informative,
  clear, and unbiased"; "Discussants often updated their views after the deliberation, converging on a shared
  perspective."; "successful group statements incorporated dissenting voices while respecting the majority position";
  the findings held in a virtual citizens' assembly "involving a demographically representative sample of the UK
  population".
- The GovLab blog, The Peacemaking Machine, 18 March 2025, https://blog.thegovlab.org/the-peacemaking-machine : "Named
  after political theorist Jürgen Habermas"; the system was "designed to facilitate deliberation and help small groups
  find common ground on contentious political topics."
- M. H. Tessler, G. Evans, M. A. Bakker and others, Can AI Mediation Improve Democratic Deliberation?, Knight First
  Amendment Institute, 1 August 2025,
  https://knightcolumbia.org/content/can-ai-mediation-improve-democratic-deliberation : "the HM performed this task in
  seconds, in contrast to human mediators, who required several minutes"; "The AI-mediated deliberation also left groups
  less divided on the issue than they were prior to deliberation"; "after processing the critiques, the HM tended to
  over-weight minority viewpoints"; the sample was "a large (n = 2110) convenience sample of UK participants from a
  crowd-sourcing research platform", and "This sample was not specifically designed to be representative of the UK
  population."; "In other words, the Habermas Machine implements a simulated election."
- Earlier lessons of the course: soc-trust-and-hype (use is not trust: 66% against 46% in 47 countries; label of an
  expectation against a test with a margin).

The quick checks lean on the lesson soc-trust-and-hype (people use AI more than they trust it; label calls an
expectation within the margin fair). In share, a pass is not a vote for or against; in common, a share right at the bar
counts, and a dict without statements gives an empty list; in preferred, a tie is not a win. The values of the learner
in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-public-participation"
LANGS = ("en", "nl")
# ======== the course's own functions and the lesson's data ===============================================================

# Four made-up statements of a Polis conversation about AI in a city, with eight votes each: "agree", "disagree" or
# "pass"
STATEMENT_VOTES = {
    "S1": ["agree", "pass", "agree", "disagree", "agree", "pass", "agree", "pass"],
    "S2": ["disagree", "agree", "pass", "agree", "disagree", "agree", "disagree", "pass"],
    "S3": ["agree", "pass", "agree", "agree", "pass", "agree", "agree", "pass"],
    "S4": ["disagree", "disagree", "pass", "agree", "disagree", "disagree", "pass", "disagree"],
}
STATEMENTS = ["S1", "S2", "S3", "S4"]
# Six made-up statements, S1 to S6, with the share of agree in each of three made-up opinion groups, A to C; a
# statement is common ground at the bar BAR when every group agrees at least that much
SHARES = {
    "S1": {"A": 0.9, "B": 0.8, "C": 0.85},
    "S2": {"A": 0.95, "B": 0.3, "C": 0.95},
    "S3": {"A": 0.75, "B": 0.8, "C": 0.72},
    "S4": {"A": 0.3, "B": 0.9, "C": 0.4},
    "S5": {"A": 0.8, "B": 0.6, "C": 0.9},
    "S6": {"A": 0.1, "B": 0.2, "C": 0.15},
}
# Three made-up statements with two opinion groups
TWO_GROUPS = {"S7": {"A": 0.7, "B": 0.65}, "S8": {"A": 0.9, "B": 0.4}, "S9": {"A": 0.5, "B": 0.55}}
BAR = 0.7
GROUPS = ["A", "B", "C"]
# Three made-up groups of six people: for each person, the rating of the statement of the machine and of the statement
# of a human mediator, from 1 to 7
RATINGS = {
    "1": [(6, 4), (5, 3), (7, 5), (4, 6), (6, 5), (3, 4)],
    "2": [(5, 5), (6, 3), (2, 5), (4, 4), (7, 2), (3, 6)],
    "3": [(3, 6), (2, 5), (5, 4), (1, 3), (4, 6), (6, 6)],
}
# The citizens' assembly on AI in French-speaking Switzerland, November 2025: citizens, days, weekends, proposals and the
# residents of the survey
ASSEMBLY = {"citizens": 40, "days": 4, "weekends": 2, "proposals": 20, "survey": 734}
EDINBURGH = {"participants": 99, "no_say": 60}     # the stakeholder assembly, and UK adults without a say, in percent
POLIS = {"characters": 140, "smallest": 40, "largest": 40000, "vtaiwan": (8, 2015)}
PUBLIC_RULES = {"people": 1000, "statements": 1127, "votes": 38252, "kept": 275, "company": 58, "overlap": 50}
HABERMAS = {"participants": 5734, "convenience": 2110}


def share(votes):
    counted = [v for v in votes if v != "pass"]
    agree = counted.count("agree")
    return round(agree / len(counted), 2)


def common(shares, bar):
    found = []
    for statement, by_group in shares.items():
        if min(by_group.values()) >= bar:
            found.append(statement)
    return found


def preferred(pairs):
    wins = 0
    for machine, mediator in pairs:
        if machine > mediator:
            wins = wins + 1
    return round(wins / len(pairs), 2)


def _mean(by_group: dict) -> float:
    return round(sum(by_group.values()) / len(by_group), 2)


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "shares": {s: share(STATEMENT_VOTES[s]) for s in STATEMENTS},                  # S1 0.8, S2 0.5, S3 1.0, S4 0.17
        "with_pass": {s: round(STATEMENT_VOTES[s].count("agree") / 8, 2) for s in STATEMENTS},   # 0.5 .. 0.12
        "common": common(SHARES, BAR),                                                # S1, S3
        "majority": [s for s, g in SHARES.items() if _mean(g) >= BAR],                # S1, S2, S3, S5
        "lowest": {s: min(g.values()) for s, g in SHARES.items()},                    # S2 0.3: group B
        "preferred": {g: preferred(p) for g, p in RATINGS.items()},                   # 1 0.67, 2 0.33, 3 0.17
        "ties": {g: sum(a == b for a, b in p) for g, p in RATINGS.items()},          # 1 0, 2 2, 3 1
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
        "title": "Three ways to decide together",
        "assembly": "Citizens' assembly, Romandie, November 2025",
        "assembly_boxes": (("40 citizens", "drawn by lot"), ("4 days over", "2 weekends"), ("20 proposals", "by vote")),
        "assembly_note": "Starting point: a survey of 734 residents",
        "polis": "Polis, used by vTaiwan since August 2015",
        "polis_boxes": (("Short", "statements"), ("Agree, disagree", "or pass"), ("Opinion", "groups"),
                        ("Common", "ground")),
        "polis_note": "About 1,000 Americans: 1,127 statements and 38,252 votes",
        "machine": "Habermas machine, Science, October 2024",
        "machine_boxes": (("Opinions of", "the group"), ("AI drafts a", "statement"), ("Critiques of", "the group"),
                          ("AI revises", "the draft")),
        "machine_note": "5,734 people: AI statements preferred to human ones",
        "alt": "Three ways to decide together, each as a row of steps. At the top, the citizens' assembly on AI in "
               "Romandie in November 2025: 40 citizens drawn by lot meet for 4 days over 2 weekends and approve 20 "
               "proposals by vote, starting from a survey of 734 residents. In the middle, Polis, used by vTaiwan since "
               "August 2015: people write short statements, everyone votes agree, disagree or pass, Polis finds "
               "opinion groups, and the statements every group supports form the common ground; about 1,000 Americans "
               "wrote 1,127 statements and cast 38,252 votes with it. At the bottom, the Habermas machine of Science, "
               "October 2024: the opinions of the group go in, the AI drafts a statement, the group critiques it, and "
               "the AI revises the draft; 5,734 people took part, and they preferred the statements of the AI to those "
               "of human mediators.",
    },
    "nl": {
        "title": "Drie manieren om samen te beslissen",
        "assembly": "Burgerberaad, Romandië, november 2025",
        "assembly_boxes": (("40 burgers", "door loting"), ("4 dagen in", "2 weekenden"),
                           ("20 voorstellen", "per stemming")),
        "assembly_note": "Vertrekpunt: een enquête onder 734 inwoners",
        "polis": "Polis, sinds augustus 2015 gebruikt door vTaiwan",
        "polis_boxes": (("Korte", "stellingen"), ("Eens, oneens", "of overslaan"), ("Opinie-", "groepen"),
                        ("Gedeelde", "grond")),
        "polis_note": "Ongeveer 1.000 Amerikanen: 1.127 stellingen en 38.252 stemmen",
        "machine": "Habermas-machine, Science, oktober 2024",
        "machine_boxes": (("Meningen van", "de groep"), ("AI schrijft", "een stelling"), ("Kritiek van", "de groep"),
                          ("AI herziet", "de stelling")),
        "machine_note": "5.734 mensen: liever de stelling van de AI",
        "alt": "Drie manieren om samen te beslissen, elk als een rij stappen. Bovenaan het burgerberaad over AI in "
               "Romandië in november 2025: 40 burgers, gekozen door loting, komen 4 dagen bijeen in 2 weekenden en "
               "nemen 20 voorstellen aan per stemming, met een enquête onder 734 inwoners als vertrekpunt. In het "
               "midden Polis, sinds augustus 2015 gebruikt door vTaiwan: mensen schrijven korte stellingen, iedereen "
               "stemt eens, oneens of overslaan, Polis vindt opiniegroepen, en de stellingen waar elke groep achter "
               "staat vormen de gedeelde grond; ongeveer 1.000 Amerikanen schreven er 1.127 stellingen mee en brachten "
               "38.252 stemmen uit. Onderaan de Habermas-machine uit Science, oktober 2024: de meningen van de groep "
               "gaan erin, de AI schrijft een stelling, de groep geeft kritiek, en de AI herziet de stelling; 5.734 "
               "mensen deden mee, en de deelnemers kozen liever de stellingen van de AI dan de stellingen van "
               "menselijke bemiddelaars.",
    },
}


def _steps(y: float, boxes: tuple) -> list:
    """A row of steps over the width of the picture: a box with two lines of text for each step, and a line with an
    arrowhead from each box to the next."""
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    gap_ = 12
    width = (314 - gap_ * (len(boxes) - 1)) / len(boxes)
    out = []
    for k, (top, bottom) in enumerate(boxes):
        x = 8 + k * (width + gap_)
        out += [_rect(x, y, width, 30, "none", ink2, rx=3),
                _t(x + width / 2, y + 12.5, top, 8, 600, ink, "middle"),
                _t(x + width / 2, y + 23.5, bottom, 8, 500, ink, "middle")]
        if k:
            out += [_line(x - gap_ + 1.5, y + 15, x - 2, y + 15, ink2, 1),
                    _line(x - 5, y + 12.5, x - 2, y + 15, ink2, 1), _line(x - 5, y + 17.5, x - 2, y + 15, ink2, 1)]
    return out


def idea_picture(lang) -> str:
    """A citizens' assembly, Polis and the Habermas machine, each as a row of steps with the numbers of the sources."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink2, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700)]
    for k, key in enumerate(("assembly", "polis", "machine")):
        y = 34 + 82 * k
        if k:
            parts.append(_line(8, y - 14, 322, y - 14, ink3, 0.6))
        parts += [_t(8, y, w[key], 8.5, 700, ink2), *_steps(y + 8, w[key + "_boxes"]),
                  _t(8, y + 52, w[key + "_note"], 8, 500, ink2)]
    return _svg(34 + 82 * 2 + 62, w["alt"], parts)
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
        "yours": {"share": "your share", "common": "your common", "preferred": "your preferred"},
        "alt": {"share": "Four made-up statements with eight votes each, agree, disagree or pass, and the share your "
                         "share gives for each: {rows}.",
                "common": "Six made-up statements with the share of agree in three opinion groups, and whether your "
                          "common counts each as common ground at a bar of 0.7: {rows}.",
                "preferred": "Three made-up groups of six people with their ratings of the statement of the machine "
                             "and of a human mediator, and the share your preferred gives for each group: {rows}."},
        "share": {
            "title": "Your share, for four made-up statements",
            "intro": "Each row is a made-up statement of a conversation about AI in a city, with eight votes: a filled "
                     "square agrees, an outlined square disagrees and a dashed square passes. On the right, the share "
                     "your `share` gives, and the course's.",
            "none": "No picture yet: once your function gives a number for a list of votes, the shares appear here.",
            "right": "Right: without the passes, S1 gets 0.8 and S3 1.0, while S4 gets one vote that agrees out of six. "
                     "With the passes counted as votes, S3 would get 0.62. Which statement would you bring to a city "
                     "council?",
            "all": "Your shares count the passes as votes, so S3 gets 0.62 instead of 1. Which votes say neither yes "
                   "nor no?",
            "agree": "Your shares are all 1: your `counted` keeps only the votes that agree. Which votes does the share "
                     "count?",
            "keep": "Your shares drop the votes against and keep the passes, so S4 gets 0.33. Which kind of vote should "
                    "be left out?",
            "off": "Some shares differ from the course's. Does your `counted` hold every vote that is not a pass?",
            "elsewhere": "Right for these statements, but not for every case of the check. Does your function look at "
                         "the votes it gets?",
            "statements": ("Say when AI decides", "Cameras in the park", "Appeal to a person", "AI grades exams"),
            "heads": ("statement", "votes"),
            "mine": "yours",
            "course": "course",
            "rule": "Filled: agree; outlined: disagree; dashed: pass.",
            "count": "{n} of 4 statements right",
        },
        "common": {
            "title": "Your common, for six made-up statements",
            "intro": "Each row is a made-up statement, with a bar for each of three opinion groups, A, B and C from "
                     "the top: how much of the group agrees, from 0 to 1. The dashed line is the bar of 0.7. On the "
                     "right, whether your `common` counts the statement as common ground, and the course's answer.",
            "none": "No picture yet: once your function gives a list of statements, the common ground appears here.",
            "right": "Right: S1 and S3 clear the bar in every group. S2 and S5 clear it on average, while group B "
                     "agrees with S2 for 0.3 and with S5 for 0.6: a majority can hide a group. Which of the two would "
                     "you change to win group B?",
            "mean": "Your answer counts S2 and S5 too: the mean of the groups clears the bar, while group B does not. "
                    "Which share has to clear the bar for every group to clear it?",
            "max": "Your answer counts every statement that one group likes, such as S4. Which group decides whether "
                   "every group agrees?",
            "off": "Some answers differ from the course's. Does your test hold exactly when the lowest share of the "
                   "groups is at least `bar`?",
            "elsewhere": "Right for these statements, but not for every case of the check. Does a share right at the "
                         "bar count?",
            "yes": "yes",
            "no": "no",
            "heads": ("statement", "groups A, B and C"),
            "mine": "yours",
            "course": "course",
            "rule": "Bars: groups A, B and C; dashed: the bar of 0.7.",
            "count": "{n} of 6 statements right",
        },
        "preferred": {
            "title": "Your preferred, for three made-up groups",
            "intro": "Each row is a made-up group of six people. For each person, the filled bar is the rating of the "
                     "statement of the machine, the outlined bar the rating of the statement of a human mediator, "
                     "from 1 to 7. On the right, the share your `preferred` gives, and the course's.",
            "none": "No picture yet: once your function gives a number for a list of pairs, the shares appear here.",
            "right": "Right: the machine wins with 4 of 6 people in group 1, 2 of 6 in group 2 and 1 of 6 in group 3. "
                     "In group 2, two people gave both statements the same rating. Would three groups be enough to "
                     "say which mediator is better?",
            "reversed": "Your shares count the wins of the mediator, such as 0.33 in group 1. Which statement wins "
                        "when `machine` is the larger number?",
            "differ": "Your shares count every difference as a win, either way, so group 1 gets 1.0. Which way should "
                      "the difference go?",
            "quotes": "Your shares are all 0: your test compares two words, not the ratings. How do you use the names "
                      "without quotes?",
            "ties": "Your shares count a tie as a win, so group 2 gets 0.67. Is a tie a win for the machine?",
            "off": "Some shares differ from the course's. Does your test hold exactly when `machine` is higher than "
                   "`mediator`?",
            "elsewhere": "Right for these groups, but not for every case of the check. Does your function look at the "
                         "ratings it gets?",
            "groups": ("group 1", "group 2", "group 3"),
            "heads": ("group", "ratings"),
            "mine": "yours",
            "course": "course",
            "rule": "Filled: the machine; outlined: the mediator; height: the rating.",
            "count": "{n} of 3 groups right",
        },
    },
    "nl": {
        "yours": {"share": "jouw share", "common": "jouw common", "preferred": "jouw preferred"},
        "alt": {"share": "Vier verzonnen stellingen met elk acht stemmen, eens, oneens of overslaan, en het aandeel "
                         "dat jouw share voor elke stelling geeft: {rows}.",
                "common": "Zes verzonnen stellingen met het aandeel eens in drie opiniegroepen, en of jouw common elke "
                          "stelling bij een lat van 0,7 als gedeelde grond telt: {rows}.",
                "preferred": "Drie verzonnen groepen van zes mensen met de beoordelingen van de stelling van de machine "
                             "en van een menselijke bemiddelaar, en het aandeel dat jouw preferred voor elke groep "
                             "geeft: {rows}."},
        "share": {
            "title": "Jouw share, voor vier verzonnen stellingen",
            "intro": "Elke rij is een verzonnen stelling uit een gesprek over AI in een stad, met acht stemmen: een "
                     "gevuld vierkantje is eens, een open vierkantje oneens en een gestippeld vierkantje overslaan. "
                     "Rechts het aandeel dat jouw `share` geeft, en dat van de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een lijst met stemmen, verschijnen hier "
                    "de aandelen.",
            "right": "Goed: zonder de stemmen `\"pass\"` krijgt S1 0,8 en S3 1,0, terwijl S4 één stem eens krijgt op "
                     "de zes. Met overslaan als stem zou S3 op 0,62 uitkomen. Welke stelling zou jij aan een "
                     "gemeenteraad voorleggen?",
            "all": "Jouw aandelen tellen overslaan als stem, en zo krijgt S3 0,62 in plaats van 1. Welke stemmen "
                   "zeggen ja noch nee?",
            "agree": "Jouw aandelen zijn allemaal 1: jouw `counted` houdt alleen de stemmen eens. Welke stemmen telt "
                     "het aandeel mee?",
            "keep": "Jouw aandelen laten de stemmen oneens weg en houden overslaan, en zo krijgt S4 0,33. Welke soort "
                    "stem hoort weg te blijven?",
            "off": "Sommige aandelen wijken af van de course. Bevat jouw `counted` elke stem die niet `\"pass\"` is?",
            "elsewhere": "Goed voor deze stellingen, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "stemmen die de functie krijgt?",
            "statements": ("Meld als AI beslist", "Camera's in het park", "Bezwaar bij een mens",
                           "AI beoordeelt examens"),
            "heads": ("stelling", "stemmen"),
            "mine": "jouw",
            "course": "course",
            "rule": "Gevuld: eens; open: oneens; gestippeld: overslaan.",
            "count": "{n} van de 4 stellingen goed",
        },
        "common": {
            "title": "Jouw common, voor zes verzonnen stellingen",
            "intro": "Elke rij is een verzonnen stelling, met een balk voor elk van drie opiniegroepen, van boven naar "
                     "onder A, B en C: hoeveel van de groep het eens is, van 0 tot 1. De gestippelde lijn is de lat "
                     "van 0,7. Rechts of jouw `common` de stelling als gedeelde grond telt, en het antwoord van de "
                     "course.",
            "none": "Nog geen afbeelding: zodra je functie een lijst met stellingen geeft, verschijnt hier de gedeelde "
                    "grond.",
            "right": "Goed: S1 en S3 halen de lat in elke groep. S2 en S5 halen de lat gemiddeld, terwijl groep B het "
                     "met S2 voor 0,3 eens is en met S5 voor 0,6: een meerderheid kan een groep verbergen. Welke van "
                     "de twee zou jij aanpassen om groep B te winnen?",
            "mean": "Jouw antwoord telt S2 en S5 mee: het gemiddelde van de groepen haalt de lat, groep B niet. Welk "
                    "aandeel moet de lat halen, zodat elke groep de lat haalt?",
            "max": "Jouw antwoord telt elke stelling mee waar één groep voor is, zoals S4. Welke groep bepaalt of elke "
                   "groep het eens is?",
            "off": "Sommige antwoorden wijken af van de course. Klopt jouw test precies als het laagste aandeel van de "
                   "groepen minstens `bar` is?",
            "elsewhere": "Goed voor deze stellingen, maar niet voor elk geval van de check. Telt een aandeel precies op "
                         "de lat mee?",
            "yes": "ja",
            "no": "nee",
            "heads": ("stelling", "groepen A, B en C"),
            "mine": "jouw",
            "course": "course",
            "rule": "Balken: groepen A, B en C; gestippeld: de lat van 0,7.",
            "count": "{n} van de 6 stellingen goed",
        },
        "preferred": {
            "title": "Jouw preferred, voor drie verzonnen groepen",
            "intro": "Elke rij is een verzonnen groep van zes mensen. Per persoon is de gevulde balk de beoordeling van "
                     "de stelling van de machine, de open balk de beoordeling van de stelling van een menselijke "
                     "bemiddelaar, van 1 tot 7. Rechts het aandeel dat jouw `preferred` geeft, en dat van de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een lijst met paren, verschijnen hier "
                    "de aandelen.",
            "right": "Goed: de machine wint bij 4 van de 6 mensen in groep 1, bij 2 van de 6 in groep 2 en bij 1 van "
                     "de 6 in groep 3. In groep 2 gaven twee mensen beide stellingen dezelfde beoordeling. Zijn drie "
                     "groepen genoeg om te zeggen welke bemiddelaar beter is?",
            "reversed": "Jouw aandelen tellen de winst van de bemiddelaar, zoals 0,33 in groep 1. Welke stelling wint "
                        "als `machine` het grootste getal is?",
            "differ": "Jouw aandelen tellen elk verschil als winst, welke kant het ook op gaat, en zo krijgt groep 1 "
                      "1,0. Welke kant hoort het verschil op te gaan?",
            "quotes": "Jouw aandelen zijn allemaal 0: jouw test vergelijkt twee woorden, niet de beoordelingen. Hoe "
                      "gebruik je de namen zonder aanhalingstekens?",
            "ties": "Jouw aandelen tellen een gelijkspel als winst, en zo krijgt groep 2 0,67. Is een gelijkspel een "
                    "winst voor de machine?",
            "off": "Sommige aandelen wijken af van de course. Klopt jouw test precies als `machine` hoger is dan "
                   "`mediator`?",
            "elsewhere": "Goed voor deze groepen, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "beoordelingen die de functie krijgt?",
            "groups": ("groep 1", "groep 2", "groep 3"),
            "heads": ("groep", "beoordelingen"),
            "mine": "jouw",
            "course": "course",
            "rule": "Gevuld: de machine; open: de bemiddelaar; hoogte: de beoordeling.",
            "count": "{n} van de 3 groepen goed",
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
    names = {"share": share, "common": common, "preferred": preferred}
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


def share_picture(seen) -> str:
    """Four made-up statements with a square for each vote, filled for agree, outlined for disagree and dashed for a
    pass, and the learner's share, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["share"]
    fn = _fn(seen)
    cases = [(STATEMENT_VOTES[s],) for s in STATEMENTS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(8, 28, w["heads"][0], 8, 500, ink3), _t(168, 28, w["heads"][1], 8, 500, ink3, "middle"),
             _t(240, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (statement, label_, case, v) in enumerate(zip(STATEMENTS, w["statements"], cases, got)):
        y = 36 + i * 18
        want = share(*case)
        good = _good(v, want)
        right_ += good
        parts += [_t(8, y + 8.5, statement, 8.5, 700, ink), _t(24, y + 8.5, label_, 8, 500, ink2)]
        for k, vote in enumerate(case[0]):
            x = 128 + k * 10.2
            if vote == "agree":
                parts.append(_rect(x, y + 1.5, 8, 8, ink2, rx=1))
            elif vote == "disagree":
                parts.append(_rect(x, y + 1.5, 8, 8, "none", ink2, rx=1))
            else:
                parts.append(_rect(x, y + 1.5, 8, 8, "none", ink3, "2 1.5", rx=1))
        parts += _number_cell(214, y, _cell_text(v), good, 52.0)
        parts.append(_t(322, y + 8.5, _course_text(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{statement}: {_cell_text(v)}")
    y = 36 + len(STATEMENTS) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(STATEMENTS)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "share"), cases)
                for key, code in (("all", _SH_ALL), ("agree", _SH_AGREE), ("keep", _SH_KEEP))}
    note_ = _note_of(seen, w, got, off, fn, share, variants)
    return _figure("share", lang, parts, height, off, alt_rows, note_)


def _answers(found, statements: list) -> list:
    """For each statement "yes" when it is in the learner's answer and "no" when not; None for every statement when the
    answer is not something to look in, such as a number."""
    if found is None:
        return [None] * len(statements)
    try:
        return ["yes" if s in found else "no" for s in statements]
    except Exception:   # noqa: BLE001   an answer without in
        return [None] * len(statements)


def common_picture(seen) -> str:
    """Six made-up statements with a bar for the share of agree in each of three opinion groups and a dashed line at the
    bar, and whether the learner's common counts each as common ground, blue where it is the course's answer and
    purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["common"]
    fn = _fn(seen)
    found = _rows(fn, [(SHARES, BAR)]) if fn else None
    if found is _STOPPED or found is None or found[0] is None:
        return _none(w)
    names_ = list(SHARES)
    got = _answers(found[0], names_)
    want_all = _answers(common(SHARES, BAR), names_)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(8, 28, w["heads"][0], 8, 500, ink3), _t(110, 28, w["heads"][1], 8, 500, ink3, "middle"),
             _t(240, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (statement, v, want) in enumerate(zip(names_, got, want_all)):
        y = 36 + i * 20
        good = _good(v, want)
        right_ += good
        parts.append(_t(8, y + 10, statement, 8.5, 700, ink))
        for k, group in enumerate(GROUPS):
            parts.append(_rect(30, y + k * 5, round(160 * SHARES[statement][group], 1), 4, ink2, rx=1))
        parts += _number_cell(214, y + 2, w[v] if v else "–", good, 52.0)
        parts.append(_t(322, y + 10.5, w[want], 8.5, 500, ink2, "end"))
        alt_rows.append(f"{statement}: {w[v] if v else '–'}")
    x_bar = 30 + 160 * BAR
    y = 36 + len(names_) * 20
    parts.insert(4, _line(x_bar, 33, x_bar, y - 3, ink, 1, "3 2"))
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(names_)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {}
    for key, code in (("mean", _CO_MEAN), ("max", _CO_MAX)):
        rows = _rows(_variant(code, "common"), [(SHARES, BAR)])
        variants[key] = _answers(rows[0], names_) if type(rows) is list else rows
    note_ = _note_of(seen, w, got, off, fn, common, variants)
    return _figure("common", lang, parts, height, off, alt_rows, note_)


def preferred_picture(seen) -> str:
    """Three made-up groups of six people with a filled bar for the rating of the statement of the machine and an
    outlined bar for the one of a human mediator, and the learner's share, blue where it is the course's and purple and
    dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["preferred"]
    fn = _fn(seen)
    names_ = list(RATINGS)
    cases = [(RATINGS[g],) for g in names_]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(8, 28, w["heads"][0], 8, 500, ink3), _t(120, 28, w["heads"][1], 8, 500, ink3, "middle"),
             _t(240, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (group, label_, case, v) in enumerate(zip(names_, w["groups"], cases, got)):
        y = 36 + i * 30
        want = preferred(*case)
        good = _good(v, want)
        right_ += good
        base = y + 23
        parts += [_t(8, y + 15, label_, 8.5, 700, ink), _line(62, base, 182, base, ink3, 0.8)]
        for k, (machine, mediator) in enumerate(case[0]):
            x = 66 + k * 19.5
            parts += [_rect(x, base - 3 * machine, 6, 3 * machine, ink2, rx=1),
                      _rect(x + 7.5, base - 3 * mediator, 6, 3 * mediator, "none", ink2, rx=1)]
        parts += _number_cell(214, y + 8, _cell_text(v), good, 52.0)
        parts.append(_t(322, y + 16.5, _course_text(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label_}: {_cell_text(v)}")
    y = 36 + len(names_) * 30 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(names_)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "preferred"), cases)
                for key, code in (("reversed", _PR_REVERSED), ("differ", _PR_DIFFER), ("quotes", _PR_QUOTES),
                                  ("ties", _PR_TIES))}
    note_ = _note_of(seen, w, got, off, fn, preferred, variants)
    return _figure("preferred", lang, parts, height, off, alt_rows, note_)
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


def _attribute_error(*parts: str):
    """A test on an AttributeError whose message holds all of parts, such as 'NoneType'."""
    def test(e: BaseException) -> bool:
        return isinstance(e, AttributeError) and all(p in str(e) for p in parts)
    return test
_SHARES = Named(SHARES, "C.SHARES")


def _sh(fill: str) -> str:
    return (f'def share(votes):\n    counted = {fill}\n    agree = counted.count("agree")\n'
            "    return round(agree / len(counted), 2)\n")


_SH_START = _sh("...")
_SH = _sh('[v for v in votes if v != "pass"]')
_SH_ALL = _sh("votes")                                    # the passes count as votes: a share too low
_SH_AGREE = _sh('[v for v in votes if v == "agree"]')     # the agree votes alone: a share of 1 everywhere
_SH_KEEP = _sh('[v for v in votes if v != "disagree"]')   # the passes kept, the votes against dropped
_SH_REMOVE = _sh('votes.remove("pass")')                  # remove changes the list and gives None back
_SH_NAME = _sh('[vote for v in votes if v != "pass"]')


def _co(fill: str) -> str:
    return ("def common(shares, bar):\n    found = []\n    for statement, by_group in shares.items():\n"
            f"        if {fill}:\n            found.append(statement)\n    return found\n")


_CO_START = _co("...")
_CO = _co("min(by_group.values()) >= bar")
_CO_ABOVE = _co("min(by_group.values()) > bar")                    # almost: a share right at the bar left out
_CO_MEAN = _co("sum(by_group.values()) / len(by_group) >= bar")    # the mean of the groups: a majority hides a group
_CO_MAX = _co("max(by_group.values()) >= bar")                     # one group that agrees is enough
_CO_KEYS = _co("min(by_group) >= bar")
_CO_PARENS = _co("min(by_group.values) >= bar")
_CO_OUTER = _co("min(shares.values()) >= bar")


def _pr(fill: str) -> str:
    return ("def preferred(pairs):\n    wins = 0\n    for machine, mediator in pairs:\n"
            f"        if {fill}:\n            wins = wins + 1\n    return round(wins / len(pairs), 2)\n")


_PR_START = _pr("...")
_PR = _pr("machine > mediator")
_PR_TIES = _pr("machine >= mediator")       # almost: a tie counted as a win
_PR_REVERSED = _pr("mediator > machine")    # the wins of the mediator
_PR_DIFFER = _pr("machine != mediator")     # every difference, either way, as a win
_PR_QUOTES = _pr('"machine" > "mediator"')  # two words compared, never the ratings
_PR_NAMES = _pr("ai > human")

# The cases the check shows first: share on a statement with one pass and one with two, common on the six statements at
# two bars, and preferred on five and three people. The hidden cases hold a single vote, a statement without agree, a
# share right at the bar, two groups or one, a dict without statements, ties and a group of the lesson.
_SH_HIDDEN = [(["agree"],), (["disagree", "disagree", "agree"],),
              (["pass", "agree", "pass", "disagree", "disagree", "pass"],), (["agree", "agree", "pass"],),
              (["pass", "disagree"],)]
_CO_HIDDEN = [(_SHARES, 0.72), (_SHARES, 0.8), (_SHARES, 0.95), (Named(TWO_GROUPS, "C.TWO_GROUPS"), 0.6), ({}, 0.5),
              ({"S1": {"A": 0.6}}, 0.6)]
_PR_HIDDEN = [([(5, 5), (6, 4)],), ([(4, 4)],), ([(1, 7), (7, 1), (3, 3), (6, 2)],), ([(7, 7), (2, 1), (2, 3)],),
              ([(5, 3)],), (Named(RATINGS["2"], 'C.RATINGS["2"]'),)]
EXERCISES = {
    "share": FunctionBox(
        name="share",
        function="share",
        start=_SH_START,
        solution=_SH,
        visible=[(["agree", "pass", "agree", "disagree", "agree"],), (["disagree", "pass", "pass", "agree"],)],
        hidden=_SH_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=share_picture,
        mistakes=[
            Mistake("all", wrong=_SH_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `counted` keeps the passes, so a pass "
                       "counts as a vote that does not agree. Which votes say neither yes nor no?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw `counted` houdt de stemmen `\"pass\"`, en zo "
                       "telt overslaan als een stem die het niet eens is. Welke stemmen zeggen ja noch nee?"),
            Mistake("agree", wrong=_SH_AGREE,
                    en="`{call}` gives {got}, and it should give {want}: your `counted` keeps only the votes "
                       "`\"agree\"`, so the share is 1 for every statement. Which votes does the share count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw `counted` houdt alleen de stemmen "
                       "`\"agree\"`, en zo is het aandeel 1 voor elke stelling. Welke stemmen telt het aandeel mee?"),
            Mistake("keep", wrong=_SH_KEEP,
                    en="`{call}` gives {got}, and it should give {want}: your `counted` drops the votes `\"disagree\"` "
                       "and keeps the passes. Which of the three kinds of vote should `counted` leave out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw `counted` laat de stemmen `\"disagree\"` weg "
                       "en houdt de stemmen `\"pass\"`. Welke van de drie soorten stem hoort `counted` weg te laten?"),
            Mistake("remove", error=_attribute_error("NoneType"),
                    en="With `{call}`, your function stops with an `AttributeError`: `remove` changes the list itself, "
                       "takes out one pass and gives back `None`, so `counted` is `None`. How do you make a new list "
                       "without the passes?",
                    nl="Met `{call}` stopt je functie met een `AttributeError`: `remove` verandert de lijst zelf, haalt "
                       "één `\"pass\"` weg en geeft `None` terug, en zo is `counted` gelijk aan `None`. Hoe maak je een "
                       "nieuwe lijst zonder de stemmen `\"pass\"`?"),
            Mistake("name", error=_name_error(("vote",)),
                    en="With `{call}`, your function stops with a `NameError`: the name in front of `for` has to be the "
                       "name after it, here `v`. Under which name does your list take each vote?",
                    nl="Met `{call}` stopt je functie met een `NameError`: de naam links van `for` hoort gelijk te zijn "
                       "aan de naam na `for`, hier `v`. Onder welke naam neemt je lijst elke stem?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the votes of `votes` that are not `\"pass\"`: a list comprehension "
                            "with an `if`.",
                      "nl": "Vervang de `...` door de stemmen van `votes` die niet `\"pass\"` zijn: een list "
                            "comprehension met een `if`."},
            "arguments": _args_text("votes", {"en": "a list of votes", "nl": "een lijst met stemmen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `counted` hold every vote that "
                            "is not `\"pass\"`, and nothing else?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat jouw `counted` elke stem die niet "
                            "`\"pass\"` is, en verder niets?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: once the passes are left out, S3 has only votes "
                              "that agree, and S4 one of six. Should a pass count as a vote against?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding heeft S3 zonder de stemmen `\"pass\"` alleen "
                              "stemmen die het eens zijn, en S4 één van de zes. Hoort overslaan als een stem tegen te "
                              "tellen?"},
        },
    ),
    "common": FunctionBox(
        name="common",
        function="common",
        start=_CO_START,
        solution=_CO,
        visible=[(_SHARES, 0.7), (_SHARES, 0.5)],
        hidden=_CO_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=common_picture,
        mistakes=[
            Mistake("mean", wrong=_CO_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: your test takes the mean of the groups, so two "
                       "groups that agree a lot can hide a third that does not, as in S2. Which share has to clear the "
                       "bar for every group to clear it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw test neemt het gemiddelde van de groepen, en "
                       "zo kunnen twee groepen die het sterk eens zijn een derde groep verbergen, zoals bij S2. Welk "
                       "aandeel moet de lat halen, zodat elke groep de lat haalt?"),
            Mistake("max", wrong=_CO_MAX,
                    en="`{call}` gives {got}, and it should give {want}: your test asks whether one group clears the "
                       "bar, so a statement that one group likes and the others reject counts too. Which group decides "
                       "whether every group agrees?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw test vraagt of één groep de lat haalt, en zo "
                       "telt ook een stelling mee waar alleen één groep voor is. Welke groep bepaalt of elke groep het "
                       "eens is?"),
            Mistake("keys", error=_type_error("'str'", "'float'"),
                    en="With `{call}`, your function stops with a `TypeError`: `min(by_group)` looks at the keys of the "
                       "dict, the names of the groups, and Python cannot compare a name with the number `bar`. Which "
                       "method gives the shares?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `min(by_group)` kijkt naar de keys van de "
                       "dict, de namen van de groepen, en Python kan een naam niet met het getal `bar` vergelijken. "
                       "Welke methode geeft de aandelen?"),
            Mistake("parens", error=_type_error("not iterable"),
                    en="With `{call}`, your function stops with a `TypeError`: without parentheses, `values` is the "
                       "method itself, not the shares it gives. How do you call it?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: zonder haakjes is `values` de methode zelf, "
                       "niet de aandelen die de methode geeft. Hoe roep je de methode aan?"),
            Mistake("outer", error=_type_error("'dict'"),
                    en="With `{call}`, your function stops with a `TypeError`: `shares.values()` gives the dicts of all "
                       "statements, and Python cannot tell which dict is the smallest. Which dict holds the shares of "
                       "the groups for this one statement?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `shares.values()` geeft de dicts van alle "
                       "stellingen, en Python kan niet zeggen welke dict de kleinste is. Welke dict bevat de aandelen "
                       "van de groepen voor deze ene stelling?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that holds when every group agrees at least `bar`: the "
                            "lowest share of `by_group` is at least `bar`.",
                      "nl": "Vervang de `...` door een test die klopt als elke groep het minstens `bar` eens is: het "
                            "laagste aandeel van `by_group` is minstens `bar`."},
            "arguments": _args_text("shares, bar", {"en": "a dict of statements and a bar",
                                                    "nl": "een dict met stellingen en een lat"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test hold exactly when the "
                            "lowest share of the groups is at least `bar`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt jouw test precies als het laagste "
                            "aandeel van de groepen minstens `bar` is?"},
            "almost": {"en": "Right for the cases the check shows first, where no share lies right at the bar. But "
                             "`{call}` gives {got}, and it should give {want}. Does a group that agrees exactly `bar` "
                             "clear the bar?",
                       "nl": "Goed voor de eerste gevallen van de check, zonder aandeel precies op de lat. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Haalt een groep die het precies `bar` eens is de "
                             "lat?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: at a bar of 0.7, S1 and S3 are common ground. "
                              "S2 and S5 clear the bar on average, but group B agrees with S2 for 0.3 and with S5 for "
                              "0.6. Is a statement every group can accept worth more than one most people like?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding zijn S1 en S3 bij een lat van 0,7 gedeelde "
                              "grond. S2 en S5 halen de lat gemiddeld, terwijl groep B het met S2 voor 0,3 eens is en "
                              "met S5 voor 0,6. Is een stelling waar elke groep mee kan leven meer waard dan een "
                              "stelling waar de meeste mensen voor zijn?"},
        },
    ),
    "preferred": FunctionBox(
        name="preferred",
        function="preferred",
        start=_PR_START,
        solution=_PR,
        visible=[([(6, 4), (3, 5), (7, 6), (4, 5), (5, 2)],), ([(2, 6), (5, 6), (6, 3)],)],
        hidden=_PR_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=preferred_picture,
        mistakes=[
            Mistake("reversed", wrong=_PR_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: your test counts the people who rated the "
                       "mediator higher. Which statement wins when `machine` is the larger number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw test telt de mensen die de bemiddelaar hoger "
                       "beoordeelden. Welke stelling wint als `machine` het grootste getal is?"),
            Mistake("differ", wrong=_PR_DIFFER,
                    en="`{call}` gives {got}, and it should give {want}: your test counts every person who rated the two "
                       "statements differently as a win, whichever way. Which way should the difference go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw test telt elke persoon die de twee stellingen "
                       "verschillend beoordeelde als winst, welke kant het verschil ook op gaat. Welke kant hoort het "
                       "verschil op te gaan?"),
            Mistake("quotes", wrong=_PR_QUOTES,
                    en="`{call}` gives {got}, and it should give {want}: your test compares the words `\"machine\"` and "
                       "`\"mediator\"`, not the ratings, and the outcome is the same for every person. How do you use "
                       "the names without quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw test vergelijkt de woorden `\"machine\"` en "
                       "`\"mediator\"`, niet de beoordelingen, en zo is de uitkomst voor elke persoon gelijk. Hoe gebruik "
                       "je de namen zonder aanhalingstekens?"),
            Mistake("names", error=_name_error(("ai", "human", "pair", "p", "a", "b", "x", "y", "rating", "ratings")),
                    en="With `{call}`, your function stops with a `NameError`: the loop calls the two ratings of each "
                       "person `machine` and `mediator`. Which names does your test use?",
                    nl="Met `{call}` stopt je functie met een `NameError`: de loop noemt de twee beoordelingen van elke "
                       "persoon `machine` en `mediator`. Welke namen gebruikt jouw test?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a win of the machine: the rating `machine` is higher "
                            "than the rating `mediator`.",
                      "nl": "Vervang de `...` door de test voor een winst van de machine: de beoordeling `machine` is "
                            "hoger dan de beoordeling `mediator`."},
            "arguments": _args_text("pairs", {"en": "a list of pairs of ratings",
                                              "nl": "een lijst met paren beoordelingen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test hold exactly when "
                            "`machine` is higher than `mediator`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt jouw test precies als `machine` hoger "
                            "is dan `mediator`?"},
            "almost": {"en": "Right for the cases the check shows first, where nobody gave the two statements the same "
                             "rating. But `{call}` gives {got}, and it should give {want}. Is a tie a win for the "
                             "machine?",
                       "nl": "Goed voor de eerste gevallen van de check, zonder gelijke beoordeling van de twee "
                             "stellingen. Alleen geeft `{call}` {got}, en het moet {want} zijn. Is een gelijkspel een "
                             "winst voor de machine?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the machine wins with 4 of 6 people in group 1, "
                              "2 of 6 in group 2 and 1 of 6 in group 3, where a tie counts for neither. Would you let "
                              "the statement more people prefer decide for a whole group?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding wint de machine bij 4 van de 6 mensen in groep "
                              "1, bij 2 van de 6 in groep 2 en bij 1 van de 6 in groep 3, en een gelijkspel telt voor "
                              "geen van beide. Zou je de stelling met de meeste voorkeur laten beslissen voor een hele "
                              "groep?"},
        },
    ),
}

REQUIRED = ["share", "common", "preferred", "verify"]

CASES = [
    ("share", _SH_START, "empty", None),
    ("share", "", "empty", None),
    ("share", _SH, "correct", None),
    ("share", _sh('[v for v in votes if v in ("agree", "disagree")]'), "correct", None),
    ("share", _sh('[v for v in votes if not v == "pass"]'), "correct", None),
    ("share", _sh('[vote for vote in votes if vote != "pass"]'), "correct", None),
    ("share", _SH_ALL, "wrong", "all"),
    ("share", _SH_AGREE, "wrong", "agree"),
    ("share", _SH_KEEP, "wrong", "keep"),
    ("share", _sh('[v for v in votes if v != "agree"]'), "wrong", None),
    ("share", _SH_REMOVE, "error", "remove"),
    ("share", _SH_NAME, "error", "name"),
    ("share", _sh('[v for v in votes if v != "pass"'), "error", None),
    ("share", _SH.replace("def share(votes):", "def share():"), "error", "arguments"),
    ("share", _SH.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("share", _SH.replace("    return round(agree / len(counted), 2)\n", "    print(round(agree / len(counted), 2))\n"),
     "wrong", "prints"),
    ("share", _SH + "    more = ...\n", "wrong", "dots-left"),
    ("share", "x = 1\n", "wrong", "no-function"),
    ("common", _CO_START, "empty", None),
    ("common", "", "empty", None),
    ("common", _CO, "correct", None),
    ("common", _co("all(s >= bar for s in by_group.values())"), "correct", None),
    ("common", _co("bar <= min(by_group.values())"), "correct", None),
    ("common", _co("min(list(by_group.values())) >= bar"), "correct", None),
    ("common", _CO_ABOVE, "almost", None),
    ("common", _co("all(s > bar for s in by_group.values())"), "almost", None),
    ("common", _CO_MEAN, "wrong", "mean"),
    ("common", _CO_MAX, "wrong", "max"),
    ("common", _co("min(by_group.values()) <= bar"), "wrong", None),
    ("common", _CO_KEYS, "error", "keys"),
    ("common", _CO_PARENS, "error", "parens"),
    ("common", _CO_OUTER, "error", "outer"),
    ("common", _co("min(by_group.values() >= bar"), "error", None),
    ("common", _CO.replace("def common(shares, bar):", "def common(shares):"), "error", "arguments"),
    ("common", _CO.replace("    return found\n", "    answer = found\n"), "wrong", "no-return"),
    ("common", _CO.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("common", _CO + "    more = ...\n", "wrong", "dots-left"),
    ("common", "x = 1\n", "wrong", "no-function"),
    ("preferred", _PR_START, "empty", None),
    ("preferred", "", "empty", None),
    ("preferred", _PR, "correct", None),
    ("preferred", _pr("mediator < machine"), "correct", None),
    ("preferred", _pr("machine - mediator > 0"), "correct", None),
    ("preferred", _pr("not machine <= mediator"), "correct", None),
    ("preferred", _PR_TIES, "almost", None),
    ("preferred", _pr("machine - mediator >= 0"), "almost", None),
    ("preferred", _PR_REVERSED, "wrong", "reversed"),
    ("preferred", _PR_DIFFER, "wrong", "differ"),
    ("preferred", _PR_QUOTES, "wrong", "quotes"),
    ("preferred", _pr("machine > 4"), "wrong", None),
    ("preferred", _PR_NAMES, "error", "names"),
    ("preferred", _pr("machine >"), "error", None),
    ("preferred", _PR.replace("def preferred(pairs):", "def preferred():"), "error", "arguments"),
    ("preferred", _PR.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("preferred", _PR.replace("    return round(wins / len(pairs), 2)\n", "    print(round(wins / len(pairs), 2))\n"),
     "wrong", "prints"),
    ("preferred", _PR + "    more = ...\n", "wrong", "dots-left"),
    ("preferred", "x = 1\n", "wrong", "no-function"),
]
