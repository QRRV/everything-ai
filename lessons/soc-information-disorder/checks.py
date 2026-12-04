# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-information-disorder: label gives the kind of a message from whether it is genuine and
whether harm is meant; undecided gives the made-up posts whose kind cannot be told yet; times gives how many times
as many AI content farm sites NewsGuard counted as on a start date.

Sources, read on 3 December 2026.
- Claire Wardle and Hossein Derakhshan, Information Disorder: Toward an interdisciplinary framework for research and
  policymaking, Council of Europe, October 2017, web edition of the Shorenstein Center,
  https://shorensteincenter.org/?p=18807; press release of the Council of Europe, Strasbourg 31 October 2017,
  https://www.coe.int/en/web/freedom-expression/news/-/asset_publisher/thFVuWFiT2Lk/content/tackling-disinformation-in-the-global-media-environment-new-council-of-europe-report;
  "Mis-information is when false information is shared, but no harm is meant."; "Dis-information is when false
  information is knowingly shared to cause harm."; "Mal-information is when genuine information is shared to cause
  harm, often by moving information designed to stay private into the public sphere."; "which together we call
  information disorder."; three elements, agent, message and interpreter, and three phases, "Creation. The message is
  created.", "Production. The message is turned into a media product." and "Distribution. The message is distributed
  or made public."; the leak of the emails of the campaign of Emmanuel Macron "the Friday before the run-off vote on
  7 May" 2017 as an example of mal-information: "The information contained in the emails was real,"; "We include some
  types of hate speech and harassment under the mal-information category,".
- Merriam-Webster, Word of the Year 2025, slop, https://www.merriam-webster.com/wordplay/word-of-the-year, announced
  15 December 2025 (PBS NewsHour,
  https://www.pbs.org/newshour/nation/merriam-websters-word-of-the-year-for-2025-is-ais-slop): "digital content of low
  quality that is produced usually in quantity by means of artificial intelligence".
- Macquarie Dictionary, Word of the Year 2025, AI slop, shortlist
  https://www.macquariedictionary.com.au/wp-content/uploads/2025/11/WOTY_2025_shortlist.pdf: "Colloquial low-quality
  content created by generative AI, often containing errors, and not requested by the user."
- Simon Willison, Slop is the new name for unwanted AI-generated content, 8 May 2024,
  https://simonwillison.net/2024/May/8/slop/.
- Pew Research Center, How Much of the Internet Is Written With AI?, 20 August 2026,
  https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/: a random sample of
  10,000 web pages from Common Crawl of July 2026, scored by a detector; "Of all the pages in this sample, 10% show
  significant signs of AI authorship."; for pages published after ChatGPT, "signs of AI authorship can be found in
  over one-third of pages."
- NewsGuard: launch of its tracking center, 8 June 2023,
  https://www.newsguardtech.com/press/newsguard-launches-tracking-center-for-ai-generated-news/: "NewsGuard has now
  identified 150 UAINs in 12 languages", "low-quality news sites that are mostly or entirely produced by artificial
  intelligence"; press release of 12 March 2026,
  https://newsguardtech.com/press/newsguard-launches-real-time-ai-content-farm-detection-datastream-to-counter-onslaught-of-ai-slop-in-news:
  "3,006 AI Content Farm sites"; tracker last updated 23 June 2026, https://www.newsguardtech.com/?p=23350: "To date,
  NewsGuard's team has identified 3,749 AI Content Farm news and information websites", in 16 languages.
- Josh A. Goldstein, Jason Chao, Shelby Grossman, Alex Stamos and Michael Tomz, How persuasive is AI-generated
  propaganda?, PNAS Nexus 3(2), February 2024, as summed up in the policy brief of Stanford HAI, September 2024,
  https://hai.stanford.edu/policy/how-persuasive-ai-generated-propaganda: a survey experiment with 8,221 US
  respondents; "Only 24.4 percent of respondents agreed or strongly agreed with the thesis statement"; after real
  propaganda "that number jumped to 47.4 percent"; after articles of an AI model of 2020 "43.5 percent of respondents
  agreed or strongly agreed with the thesis statement"; "highly persuasive and nearly as compelling as real-world
  propaganda".
- OpenAI, Disrupting deceptive uses of AI by covert influence operations, 30 May 2024,
  https://openai.com/index/disrupting-deceptive-uses-of-ai-by-covert-influence-operations: "In the last three months,
  we have disrupted five covert IO"; "these campaigns do not appear to have meaningfully increased their audience
  engagement or reach".
- Rijksoverheid, Kabinet pakt desinformatie aan, 23 December 2022,
  https://www.rijksoverheid.nl/actueel/nieuws/2022/12/23/kabinet-pakt-desinformatie-aan: "Desinformatie is het
  doelbewust, veelal heimelijk, verspreiden van misleidende informatie,", "met het doel om schade toe te brengen
  aan het publieke debat, democratische processen, de open kenniseconomie of volksgezondheid."

The posts in FEED and OPEN are made up by the course; the counts of NewsGuard are real, and the dates are those of
its releases. The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-information-disorder"
LANGS = ("en", "nl")

# 20 made-up posts in a made-up feed, as (title, genuine, harm): whether the content is genuine, and whether whoever
# shares it means to harm
FEED = [("Road works on the ring road", True, False), ("Miracle tea cures a cold", False, False),
        ("Fake recall of baby food", False, True), ("Library opens on Sundays", True, False),
        ("Old flood photo shared as new", False, False), ("Leaked home address of a judge", True, True),
        ("Train strike on Monday", True, False), ("Made-up quote of a minister", False, True),
        ("Weather warning for the coast", True, False), ("Wrong date for the election", False, False),
        ("School closes early on Friday", True, False), ("AI picture of a burning bridge", False, True),
        ("New bike lanes downtown", True, False), ("Satire taken as news", False, False),
        ("Private medical file of a mayor", True, True), ("Price of bread goes up", True, False),
        ("Vaccine myth from a forum", False, False), ("Museum free for students", True, False),
        ("Misquoted study on sleep", False, False), ("Bus timetable changes", True, False)]
# 8 made-up posts that fact-checkers looked at: whether each is genuine is known, and None where nobody knows yet
# whether harm is meant
OPEN = [("Photo of a flooded street", False, None), ("Leaked emails of a council", True, None),
        ("Cure for hay fever", False, False), ("Fake message from a bank", False, True),
        ("Report on water quality", True, False), ("Doctored chart of crime", False, None),
        ("Home address of a teacher", True, True), ("Exam results of a pupil", True, None)]
# the AI content farm news sites NewsGuard had found, by the date of its count: real numbers
FARMS = {"June 2023": 150, "March 2026": 3006, "June 2026": 3749}
# the share of respondents who agreed with the thesis of an article, in percent, in the experiment of Goldstein
# and others (2024): no article, real propaganda, propaganda written by an AI model of 2020
AGREED = {"none": 24.4, "propaganda": 47.4, "ai": 43.5}


def label(genuine, harm):
    """The kind of a message after Wardle and Derakhshan: genuine and meant to harm is malinformation, false and meant
    to harm disinformation, false without harm misinformation, and the rest plain information."""
    if genuine and harm:
        return "malinformation"
    if harm:
        return "disinformation"
    if not genuine:
        return "misinformation"
    return "information"


def undecided(posts):
    """The titles of the posts whose kind cannot be told yet: whether they are genuine, or whether harm is meant, is
    still None."""
    unsure = []
    for title, genuine, harm in posts:
        if None in (genuine, harm):
            unsure.append(title)
    return unsure


def times(counts, start):
    """For each date, how many times as many as on the start date, rounded to one decimal."""
    factors = {}
    for date, n in counts.items():
        factors[date] = round(n / counts[start], 1)
    return factors


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    kinds = [label(g, h) for _, g, h in FEED]
    return {
        "kinds": {k: kinds.count(k) for k in ("information", "misinformation", "disinformation", "malinformation")},
        "open": undecided(OPEN),
        "times": times(FARMS, "June 2023"),
        "later": times(FARMS, "March 2026"),
        "gain": {k: round(v - AGREED["none"], 1) for k, v in AGREED.items() if k != "none"},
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
        "title": "Three kinds of information disorder",
        "circles": ("false", "meant to harm"),
        "regions": ("mis-", "dis-", "mal-"),
        "word": "information",
        "captions": [("false,", "no harm meant"), ("false,", "meant to harm"), ("genuine,", "meant to harm")],
        "outside": "Outside both circles: genuine, no harm meant, plain information.",
        "source": "After Wardle and Derakhshan (2017), Council of Europe.",
        "alt": "Two overlapping circles, after Wardle and Derakhshan (2017). The left circle holds false content, the "
               "right circle content shared to cause harm. False content without any harm meant is misinformation; "
               "false content meant to harm, where the circles overlap, is disinformation; and genuine content meant "
               "to harm is malinformation. Outside both circles is genuine content without any harm meant: plain "
               "information.",
    },
    "nl": {
        "title": "Drie soorten informatiewanorde",
        "circles": ("onwaar", "kwade opzet"),
        "regions": ("mis-", "des-", "mal-"),
        "word": "informatie",
        "captions": [("onwaar,", "geen kwade opzet"), ("onwaar,", "kwade opzet"), ("echt,", "kwade opzet")],
        "outside": "Buiten beide cirkels: echt, geen kwade opzet, gewone informatie.",
        "source": "Naar Wardle en Derakhshan (2017), Raad van Europa.",
        "alt": "Twee overlappende cirkels, naar Wardle en Derakhshan (2017). De linker cirkel bevat onware inhoud, de "
               "rechter cirkel inhoud gedeeld om schade te doen. Onware inhoud zonder kwade opzet is misinformatie; "
               "onware inhoud met kwade opzet, in de overlap van de cirkels, is desinformatie; en echte inhoud met "
               "kwade opzet is malinformatie. Buiten beide cirkels staat echte inhoud zonder kwade opzet: gewone "
               "informatie.",
    },
}


def idea_picture(lang: str) -> str:
    """Ink only: two overlapping circles, false content and content meant to harm, with misinformation,
    disinformation and malinformation in the three parts, after Wardle and Derakhshan."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink)]
    cy, r = 106.0, 64.0
    for cx in (130.0, 200.0):
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" style="fill:var(--ea-ink-3);fill-opacity:0.08;'
                     f'stroke:var(--ea-ink-2);stroke-width:1.2"></circle>')
    parts += [_t(100, 34, w["circles"][0], 9, 700, ink2, "middle"), _t(230, 34, w["circles"][1], 9, 700, ink2, "middle")]
    for x, under, region, (top, bottom) in zip((101.0, 165.0, 229.0), (86.0, 165.0, 244.0), w["regions"], w["captions"]):
        parts += [_t(x, cy + 1, region, 11, 700, ink, "middle"), _t(x, cy + 13, w["word"], 8, 500, ink2, "middle"),
                  _t(under, 188, top, 8, 500, ink3, "middle"),
                  _t(under, 198, bottom, 8, 500, ink3, "middle")]
    parts += [_t(8, 216, w["outside"], 8.5, 500, ink2), _line(8, 224, 322, 224, ink3, 0.8),
              _t(8, 236, w["source"], 8, 500, ink3)]
    return _svg(244, w["alt"], parts)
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
        "yours": {"label": "your label", "undecided": "your undecided", "times": "your times"},
        "alt": {"label": "For each mix of genuine or false content and harm meant or not, the kind your label gives "
                         "and the number of posts of the made-up feed with that mix: {rows}.",
                "undecided": "For each of the eight made-up posts the fact-checkers looked at, whether it is "
                             "genuine, whether harm is meant, and whether your undecided keeps its kind open: {rows}.",
                "times": "For each count of NewsGuard, how many times as many sites as in June 2023 and as in March "
                         "2026, as your times gives it: {rows}."},
        "label": {
            "title": "Your label, cell by cell",
            "intro": "For each mix of `genuine` and `harm`, the kind your `label` gives, and how many posts of "
                     "`C.FEED` have that mix.",
            "none": "No picture yet: once your function gives a kind as a text for each mix, it appears here.",
            "right": "Right: in the made-up feed, 9 of the 20 posts are plain information, 6 misinformation, 3 "
                     "disinformation and 2 malinformation. The 2 posts of malinformation are true: the harm is in "
                     "sharing them.",
            "or": "You call a false post meant to harm malinformation too. Which two things must both hold for "
                  "malinformation?",
            "harm": "Every post meant to harm is malinformation in your picture, false ones included. What sets "
                    "malinformation apart from disinformation?",
            "flip": "Your malinformation is false, and your disinformation is genuine. Is the content of "
                    "malinformation genuine or false?",
            "unmeant": "Your malinformation is a genuine post without any harm meant: 9 everyday posts get that name. "
                       "Is harm meant in malinformation, or not?",
            "genuine": "Every genuine post is malinformation in your picture, even the road works. Does harm play a "
                       "part in your condition?",
            "off": "Some cells differ from the course's. Does your condition hold only for genuine content with harm "
                   "meant?",
            "rows": {True: "genuine", False: "false"},
            "cols": {False: "no harm meant", True: "harm meant"},
            "posts": "{n} posts in the feed",
            "post": "1 post in the feed",
            "count": "right for {n} of 4 cells",
        },
        "undecided": {
            "title": "Your undecided, post by post",
            "intro": "For each post in `C.OPEN`, whether it is genuine and whether harm is meant, with a `?` where "
                     "nobody knows yet. In the blue column, whether your `undecided` keeps the kind of that post "
                     "open; on the right, the kind the course gives, or the choice that is still open.",
            "none": "No picture yet: once your function gives a list of titles, it appears here.",
            "right": "Right: 4 of the 8 posts stay open. For the flood photo and the doctored chart, the question is "
                     "misinformation or disinformation; for the leaked emails and the exam results, information or "
                     "malinformation.",
            "flip": "You keep the posts open whose kind is already known, and close the open ones. Which posts "
                    "still have a `None`?",
            "false": "You keep the posts with a `False` open. Is `False` an open question, or an answer?",
            "nothing": "You keep no post open. Is one `None` enough to leave the kind of a post open?",
            "every": "You keep every post open, even the posts where both answers are known. Which posts still have "
                     "a `None`?",
            "off": "Some rows differ from the course's. Does your condition hold when `genuine` or `harm` is `None`?",
            "elsewhere": "Right for these posts, but not for every case of the check: in one, nobody knows yet "
                         "whether the post is genuine. Can you tell its kind then?",
            "heads": ("post", "genuine", "harm", "yours", "kind"),
            "truth": {True: "true", False: "false", None: "?"},
            "meant": {True: "yes", False: "no", None: "?"},
            "open": "open",
            "known": "known",
            "kinds": {"information": "info", "misinformation": "mis", "disinformation": "dis",
                      "malinformation": "mal", "false": "mis or dis?", "genuine": "info or mal?"},
            "extra": "Your lists also hold: {names}",
            "count": "right for {n} of 8 posts",
        },
        "times": {
            "title": "Your times, count by count",
            "intro": "For each count in `C.FARMS`, a bar as long as the factor your `times` gives, from June 2023 "
                     "and from March 2026. The gray line is the course's factor.",
            "none": "No picture yet: once your function gives a number for each date, it appears here.",
            "right": "Right: in June 2026, NewsGuard counted 25 times as many AI content farm sites as in June 2023. "
                     "Counted from March 2026, the growth is smaller: 1.2 times in three months.",
            "flip": "Your bars shrink while the counts grow: you divide the start count by each count. Which count "
                    "goes on top?",
            "round": "Your bars are right, but the numbers keep all their decimals. How does `round` keep one "
                     "decimal?",
            "whole": "Your numbers are whole: 1.2 becomes 1. What do you add to `round` to keep one decimal?",
            "minus": "Your bars run off the scale: you count how many more sites there are, not how many times as "
                     "many. Which operation gives a factor?",
            "fixed": "Your bars from March 2026 are the same as from June 2023. Does your code use the `start` of "
                     "each call?",
            "off": "Some bars differ from the course's factors. Do you divide `n` by `counts[start]`, and round to "
                   "one decimal?",
            "elsewhere": "Right for these counts, but not for every case of the check. Do you divide `n` by "
                         "`counts[start]`, and round to one decimal?",
            "head": "times as many sites as on the start date",
            "starts": {"June 2023": "from June 2023", "March 2026": "from March 2026"},
            "dates": {"June 2023": "June 2023", "March 2026": "March 2026", "June 2026": "June 2026"},
            "count": "right for {n} of 6 bars",
        },
    },
    "nl": {
        "yours": {"label": "jouw label", "undecided": "jouw undecided", "times": "jouw times"},
        "alt": {"label": "Voor elke combinatie van echte of onware inhoud en wel of geen kwade opzet de soort volgens "
                         "jouw label, en het aantal berichten in de verzonnen feed met deze combinatie: {rows}.",
                "undecided": "Voor elk van de acht verzonnen berichten bij de factcheckers: of het echt is, of er "
                             "kwade opzet is, en of jouw undecided de soort open laat: {rows}.",
                "times": "Voor elke telling van NewsGuard hoeveel keer zo veel sites als in juni 2023 en als in maart "
                         "2026, zoals jouw times het geeft: {rows}."},
        "label": {
            "title": "Jouw label, vak voor vak",
            "intro": "Voor elke combinatie van `genuine` en `harm` de soort volgens jouw `label`, en het aantal "
                     "berichten in `C.FEED` met deze combinatie.",
            "none": "Nog geen afbeelding: zodra je functie voor elke combinatie een soort als tekst geeft, "
                    "verschijnt de afbeelding hier.",
            "right": "Goed: in de verzonnen feed zijn 9 van de 20 berichten gewone informatie, 6 misinformatie, 3 "
                     "desinformatie en 2 malinformatie. De 2 berichten met malinformatie zijn waar: de schade zit in "
                     "het delen.",
            "or": "Je noemt een onwaar bericht met kwade opzet ook malinformatie. Welke twee dingen moeten allebei "
                  "kloppen bij malinformatie?",
            "harm": "Elk bericht met kwade opzet is malinformatie in je afbeelding, ook een onwaar bericht. Wat "
                    "onderscheidt malinformatie van desinformatie?",
            "flip": "Je malinformatie is onwaar, en je desinformatie is echt. Is de inhoud van malinformatie echt of "
                    "onwaar?",
            "unmeant": "Je malinformatie is een echt bericht zonder kwade opzet: 9 gewone berichten krijgen deze "
                       "naam. Is er bij malinformatie kwade opzet, of niet?",
            "genuine": "Elk echt bericht is malinformatie in je afbeelding, zelfs de wegwerkzaamheden. Speelt de "
                       "opzet mee in je voorwaarde?",
            "off": "Sommige vakken wijken af van de course. Klopt je voorwaarde alleen voor echte inhoud met kwade "
                   "opzet?",
            "rows": {True: "echt", False: "onwaar"},
            "cols": {False: "geen kwade opzet", True: "kwade opzet"},
            "posts": "{n} berichten in de feed",
            "post": "1 bericht in de feed",
            "count": "goed voor {n} van de 4 vakken",
        },
        "undecided": {
            "title": "Jouw undecided, bericht voor bericht",
            "intro": "Voor elk bericht in `C.OPEN` of het echt is en of er kwade opzet is, met een `?` als nog "
                     "niemand het weet. In de blauwe kolom staat of jouw `undecided` de soort van het bericht open "
                     "laat; rechts staat de soort volgens de course, of de keuze nog open.",
            "none": "Nog geen afbeelding: zodra je functie een lijst met titels geeft, verschijnt de afbeelding hier.",
            "right": "Goed: 4 van de 8 berichten blijven open. Bij de overstroomde straat en de vervalste grafiek is "
                     "de vraag misinformatie of desinformatie; bij de gelekte e-mails en de examencijfers informatie "
                     "of malinformatie.",
            "flip": "Je laat de berichten met een bekende soort open, en sluit de open berichten. Welke berichten "
                    "hebben nog een `None`?",
            "false": "Je laat de berichten met een `False` open. Is `False` een open vraag, of een antwoord?",
            "nothing": "Je laat geen enkel bericht open. Is één `None` genoeg om de soort van een bericht open te "
                       "laten?",
            "every": "Je laat elk bericht open, ook de berichten met twee bekende antwoorden. Welke berichten hebben "
                     "nog een `None`?",
            "off": "Sommige regels wijken af van de course. Klopt je voorwaarde als `genuine` of `harm` gelijk is "
                   "aan `None`?",
            "elsewhere": "Goed voor deze berichten, maar niet voor elk geval van de check: in één geval weet nog "
                         "niemand of het bericht echt is. Ken je de soort dan al?",
            "heads": ("bericht", "echt", "opzet", "jij", "soort"),
            "truth": {True: "waar", False: "onwaar", None: "?"},
            "meant": {True: "ja", False: "nee", None: "?"},
            "open": "open",
            "known": "bekend",
            "kinds": {"information": "info", "misinformation": "mis", "disinformation": "des",
                      "malinformation": "mal", "false": "mis of des?", "genuine": "info of mal?"},
            "extra": "Je lijsten bevatten ook: {names}",
            "count": "goed voor {n} van de 8 berichten",
        },
        "times": {
            "title": "Jouw times, telling voor telling",
            "intro": "Voor elke telling in `C.FARMS` een balk zo lang als de factor volgens jouw `times`, vanaf juni "
                     "2023 en vanaf maart 2026. De grijze lijn is de factor van de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elke datum een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: in juni 2026 telde NewsGuard 25 keer zo veel AI-contentfarms als in juni 2023. Gerekend "
                     "vanaf maart 2026 is de groei kleiner: 1,2 keer in drie maanden.",
            "flip": "Je balken krimpen terwijl de aantallen groeien: je deelt het aantal op de startdatum door elk "
                    "aantal. Welk aantal komt boven de deelstreep?",
            "round": "Je balken kloppen, alleen houden de getallen alle decimalen. Hoe houdt `round` één decimaal "
                     "over?",
            "whole": "Je getallen zijn geheel: 1,2 wordt 1. Wat voeg je toe aan `round` om één decimaal te houden?",
            "minus": "Je balken lopen van de schaal: je telt hoeveel sites er meer zijn, niet hoeveel keer zo veel. "
                     "Welke rekensom geeft een factor?",
            "fixed": "Je balken vanaf maart 2026 zijn gelijk aan de balken vanaf juni 2023. Gebruikt je code de "
                     "`start` van elke aanroep?",
            "off": "Sommige balken wijken af van de factoren van de course. Deel je `n` door `counts[start]`, en rond "
                   "je af op één decimaal?",
            "elsewhere": "Goed voor deze tellingen, maar niet voor elk geval van de check. Deel je `n` door "
                         "`counts[start]`, en rond je af op één decimaal?",
            "head": "keer zo veel sites als op de startdatum",
            "starts": {"June 2023": "vanaf juni 2023", "March 2026": "vanaf maart 2026"},
            "dates": {"June 2023": "juni 2023", "March 2026": "maart 2026", "June 2026": "juni 2026"},
            "count": "goed voor {n} van de 6 balken",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a value as Python prints it, a float with its decimal point. Text with a backtick or a
    brace goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    text_ = _written(_py(v)) if isinstance(_py(v), (dict, list, tuple, set, frozenset, float)) else check._as_value(_py(v))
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
def _number(v) -> bool:
    """True for a finite number that is not True or False."""
    v = _py(v)
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if len(mine) == len(rows) and all(check.same_value(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _learner(v) -> str:
    """A value of the learner's in a cell, with its decimal point in both languages."""
    return _cut(_written(v))


def _bar(x0: float, px: float, value, want, y: float, good: bool, top: float) -> list:
    """The learner's factor as a bar from x0, blue when right and purple when it differs from the course, with the
    course's factor as a gray line; a bar past the scale stops at its end."""
    pred, loss, ink, ink2, ink3 = _COLORS
    end = x0 + min(max(value, 0), top) * px
    return [_rect(x0, y - 4.5, max(end - x0, 0.8), 9, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                  pred if good else loss, rx=1),
            _line(x0 + want * px, y - 7, x0 + want * px, y + 7, ink3, 1.6)]


def _axis(parts: list, x0: float, px: float, top: float, bottom: float, ticks: tuple) -> None:
    """The ticks with their grid lines, from top to bottom."""
    ink3 = _COLORS[4]
    for v in ticks:
        parts += [_t(x0 + v * px, top - 4, str(v), 8, 500, ink3, "middle"),
                  _line(x0 + v * px, top, x0 + v * px, bottom, ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2")]


_CELLS = [(True, False), (True, True), (False, False), (False, True)]   # label: the four mixes, row by row


def _label_variant(test) -> list:
    """label on the four mixes, with test(genuine, harm) in the place of the course's first condition."""
    out = []
    for genuine, harm in _CELLS:
        if test(genuine, harm):
            out.append("malinformation")
        elif harm:
            out.append("disinformation")
        else:
            out.append("information" if genuine else "misinformation")
    return out


def _kind_text(v: str) -> str:
    """The learner's kind in a cell, cut when it is long."""
    return _cut(v, 18)


def label_picture(seen) -> str:
    """A grid of the four mixes of genuine or false content and harm meant or not: in each cell the kind the
    learner's function gives, and how many posts of the made-up feed have that mix."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["label"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(genuine, harm) for genuine, harm in _CELLS])
    if type(got) is not list or not all(isinstance(g, str) for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [label(genuine, harm) for genuine, harm in _CELLS]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    x0, step, cw, ch = 92.0, 120.0, 112.0, 46.0
    parts = [_t(x0 + step * j + cw / 2, 34, w["cols"][harm], 8.5, 600, ink2, "middle")
             for j, harm in enumerate((False, True))]
    alt_rows = []
    for k, (genuine, harm) in enumerate(_CELLS):
        i, j = divmod(k, 2)
        x, y = x0 + step * j, 42 + 54 * i
        if j == 0:
            parts.append(_t(8, y + ch / 2 + 3, w["rows"][genuine], 9, 700, ink))
        n = sum(1 for _, g, h in FEED if g == genuine and h == harm)
        text_ = _kind_text(got[k])
        parts += [_rect(x, y, cw, ch, "var(--ea-pred-wash)" if good[k] else "var(--ea-loss-wash)",
                        pred if good[k] else loss, rx=3),
                  _t(x + cw / 2, y + 20, text_, 9.5, 700, _PRED_TEXT if good[k] else loss, "middle", font=_MONO),
                  _t(x + cw / 2, y + 35, w["posts"].format(n=n) if n != 1 else w["post"], 8, 500, ink2, "middle")]
        if not good[k]:
            parts.append(_rect(x - 2, y - 2, cw + 4, ch + 4, "none", ink, "2 1.5", rx=4))
        alt_rows.append(f"{w['rows'][genuine]}, {w['cols'][harm]}: {text_}")
    height = _foot(w, parts, 42 + 54 * 2, sum(good), off, [])
    if off:
        key = _which(got, {"or": _label_variant(lambda g, h: g or h),
                           "harm": _label_variant(lambda g, h: h),
                           "flip": _label_variant(lambda g, h: not g and h),
                           "unmeant": _label_variant(lambda g, h: g and not h),
                           "genuine": _label_variant(lambda g, h: g)})
        note = _note(w[key], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("label", lang, parts, height, off, alt_rows, note)


_UX = (8.0, 150.0, 194.0, 222.0, 268.0)   # undecided: where the title, genuine, harm, the learner's cell and the kind go


def _undecided_variant(test) -> list:
    """undecided on each post of C.OPEN on its own, with test(genuine, harm) in the place of the course's condition."""
    return [bool(test(genuine, harm)) for _, genuine, harm in OPEN]


def undecided_picture(seen) -> str:
    """For each made-up post the fact-checkers looked at: whether it is genuine, whether harm is meant, whether the
    learner's function keeps its kind open, and the kind the course gives or the choice still open."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["undecided"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn([copy.deepcopy(post)]) for post in OPEN])
    if type(got) is not list or not all(type(g) is list for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = [post[0] in g for post, g in zip(OPEN, got)]
    extra = sorted({str(_py(x)) for post, g in zip(OPEN, got) for x in g if x != post[0]})
    want = [bool(undecided([post])) for post in OPEN]
    good = [a == b for a, b in zip(mine, want)]
    off = not all(good) or bool(extra)
    parts = [_t(x, 32, head, 8, 600, ink2) for x, head in zip(_UX, w["heads"])]
    alt_rows = []
    for k, (title, genuine, harm) in enumerate(OPEN):
        y = 48 + 16 * k
        if None in (genuine, harm):
            kind = w["kinds"]["genuine" if genuine else "false"]
        else:
            kind = w["kinds"][label(genuine, harm)]
        cell = w["open"] if mine[k] else w["known"]
        parts += [_t(_UX[0], y + 3, title, 8.5, 500, ink), _t(_UX[1], y + 3, w["truth"][genuine], 8, 500, ink2),
                  _t(_UX[2], y + 3, w["meant"][harm], 8, 500, ink2)]
        parts += _number_cell(_UX[3], y - 5.5, cell, good[k], 40)
        parts.append(_t(_UX[4], y + 3, kind, 8, 600 if None in (genuine, harm) else 500, ink2))
        alt_rows.append(f"{title} {w['truth'][genuine]} {w['meant'][harm]} {cell}")
    height = _foot(w, parts, 48 + 16 * len(OPEN) - 6, sum(good), off, extra)
    if off:
        key = _which(mine, {"flip": [not x for x in want],
                            "false": _undecided_variant(lambda g, h: False in (g, h)),
                            "nothing": [False] * len(OPEN),
                            "every": [True] * len(OPEN)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, undecided):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("undecided", lang, parts, height, off, alt_rows, note)


_STARTS = ("June 2023", "March 2026")
_TX, _TPX, _TTOP = 112.0, 6.4, 27.0   # times: where the axis starts, the pixels for a factor of 1, the end of the scale


def _times_variant(make) -> list:
    """For each start and date, make(count, count on the start date) in the place of the course's factor."""
    return [make(FARMS[date], FARMS[start]) for start in _STARTS for date in FARMS]


def times_picture(seen) -> str:
    """For each count of NewsGuard, a bar as long as the learner's factor from June 2023 and from March 2026, with
    a cell with it and the course's factor as a gray line."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["times"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(copy.deepcopy(FARMS), start) for start in _STARTS])
    if type(got) is not list or not all(isinstance(g, dict) for g in got):
        return _none(w)
    values = [_py(g.get(date)) for g in got for date in FARMS]
    if not all(_number(v) for v in values):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [times(FARMS, start)[date] for start in _STARTS for date in FARMS]
    good = [check.same_value(g, v) for g, v in zip(values, want)]
    extra = sorted({str(_py(key)) for g in got for key in g if key not in FARMS})
    off = not all(good) or bool(extra)
    parts = [_t(8, 30, w["head"], 8, 600, ink2)]
    bottom = 46 + 15 * (len(FARMS) + 1) * len(_STARTS)
    _axis(parts, _TX, _TPX, 46, bottom, (0, 10, 20))
    alt_rows, y, k = [], 46, 0
    for start in _STARTS:
        y += 15
        parts.append(_t(8, y + 3, w["starts"][start], 8.5, 700, ink))
        for date in FARMS:
            y += 15
            parts.append(_t(16, y + 3, w["dates"][date], 8, 500, ink2))
            parts += _bar(_TX, _TPX, values[k], want[k], y, good[k], _TTOP)
            parts += _number_cell(292, y - 5.5, _learner(values[k]), good[k], 30)
            alt_rows.append(f"{w['starts'][start]} {w['dates'][date]} {_written(values[k])}")
            k += 1
    height = _foot(w, parts, bottom + 6, sum(good), off, extra)
    if off:
        key = _which(values, {"flip": _times_variant(lambda n, s: round(s / n, 1)),
                              "round": _times_variant(lambda n, s: n / s),
                              "whole": _times_variant(lambda n, s: round(n / s)),
                              "minus": _times_variant(lambda n, s: round(n - s, 1)),
                              "fixed": [round(FARMS[date] / 150, 1) for start in _STARTS for date in FARMS]})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, times):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("times", lang, parts, height, off, alt_rows, note)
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
    return repr(_py(value)).replace("'", '"')


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_OPEN, _FARMS = Named(OPEN, "C.OPEN"), Named(FARMS, "C.FARMS")


def _lb(fill: str) -> str:
    return (f"def label(genuine, harm):\n    if {fill}:\n        return \"malinformation\"\n    if harm:\n"
            "        return \"disinformation\"\n    if not genuine:\n        return \"misinformation\"\n"
            "    return \"information\"\n")


_LB_START = _lb("...")
_LB = _lb("genuine and harm")
_LB_FIXED = _lb("genuine")   # almost: right where harm is meant, the cases the check shows first
_LB_OR = _lb("genuine or harm")
_LB_HARM = _lb("harm")
_LB_FLIP = _lb("not genuine and harm")
_LB_UNMEANT = _lb("genuine and not harm")
_LB_NAME = _lb("genuine and harmful")


def _un(fill: str) -> str:
    return ("def undecided(posts):\n    unsure = []\n    for title, genuine, harm in posts:\n"
            f"        if {fill}:\n            unsure.append(title)\n    return unsure\n")


_UN_START = _un("...")
_UN = _un("None in (genuine, harm)")
_UN_FIXED = _un("harm is None")   # almost: in the cases shown first, whether a post is genuine is always known
_UN_FLIP = _un("None not in (genuine, harm)")
_UN_FALSE = _un("False in (genuine, harm)")
_UN_BOTH = _un("genuine is None and harm is None")
_UN_TRUTH = _un("genuine is None")
_UN_NONE = _un("none in (genuine, harm)")


def _tm(fill: str) -> str:
    return ("def times(counts, start):\n    factors = {}\n    for date, n in counts.items():\n"
            f"        factors[date] = {fill}\n    return factors\n")


_TM_START = _tm("...")
_TM = _tm("round(n / counts[start], 1)")
_TM_FIXED = _tm("round(n / 150, 1)")   # almost: the count on the start date of the cases shown first
_TM_FLIP = _tm("round(counts[start] / n, 1)")
_TM_ROUND = _tm("n / counts[start]")
_TM_WHOLE = _tm("round(n / counts[start])")
_TM_MINUS = _tm("round(n - counts[start], 1)")
_TM_TEXT = _tm("round(n / start, 1)")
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
EXERCISES = {
    "label": FunctionBox(
        name="label",
        function="label",
        start=_LB_START,
        solution=_LB,
        visible=[(True, True), (False, True)],
        hidden=[(True, False), (False, False)],
        show=_shown,
        first=[_DOTS],
        picture=label_picture,
        mistakes=[
            Mistake("or", wrong=_LB_OR,
                    en="`{call}` gives {got}, and it should give {want}: with `or`, a false message meant to harm "
                       "counts as malinformation too. Which two things must both hold for malinformation?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `or` telt een onware boodschap met kwade "
                       "opzet ook als malinformatie. Welke twee dingen moeten allebei kloppen bij malinformatie?"),
            Mistake("harm", wrong=_LB_HARM,
                    en="`{call}` gives {got}, and it should give {want}: you look only at the harm, so every message "
                       "meant to harm counts as malinformation, false ones included. What sets malinformation apart "
                       "from disinformation?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt alleen naar de schade, en zo telt elke "
                       "boodschap met kwade opzet als malinformatie, ook een onware. Wat onderscheidt malinformatie "
                       "van desinformatie?"),
            Mistake("flip", wrong=_LB_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: with `not genuine`, you give the false "
                       "messages meant to harm the name malinformation. Is the content of malinformation genuine or "
                       "false?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `not genuine` geef je de onware "
                       "boodschappen met kwade opzet de naam malinformatie. Is de inhoud van malinformatie echt of "
                       "onwaar?"),
            Mistake("unmeant", wrong=_LB_UNMEANT,
                    en="`{call}` gives {got}, and it should give {want}: with `not harm`, a genuine message without "
                       "any harm meant counts as malinformation. Is harm meant in malinformation, or not?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `not harm` telt een echte boodschap zonder "
                       "kwade opzet als malinformatie. Is er bij malinformatie kwade opzet, of niet?"),
            Mistake("name", error=_name_error(("harmful",)),
                    en="With `{call}`, your function stops with a `NameError`: your function has no name "
                       "`harmful`. Which two names does the `def` line give?",
                    nl="Met `{call}` stopt je functie met een `NameError`: je functie kent geen naam `harmful`. "
                       "Welke twee namen geeft de `def`-regel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for malinformation: the content is genuine, and "
                            "harm is meant.",
                      "nl": "Vervang de `...` door de voorwaarde voor malinformatie: de inhoud is echt, en er is "
                            "kwade opzet."},
            "arguments": _args_text("genuine, harm", {"en": "two values, `True` or `False`",
                                                     "nl": "twee waarden, `True` of `False`"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold only for genuine "
                            "content with harm meant?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde alleen als de inhoud "
                            "echt is en er kwade opzet is?"},
            "almost": {"en": "Right for the cases the check shows first, where harm is meant both times. But `{call}` "
                             "gives {got}, and it should give {want}. Is a genuine message without any harm meant "
                             "malinformation?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met beide keren kwade opzet. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Is een echte boodschap zonder "
                             "kwade opzet malinformatie?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which kind is the most common in the made-up "
                              "feed, and which kind is the rarest?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke soort komt in de verzonnen feed "
                              "het vaakst voor, en welke soort het minst?"},
        },
    ),
    "undecided": FunctionBox(
        name="undecided",
        function="undecided",
        start=_UN_START,
        solution=_UN,
        visible=[(_OPEN,), (_named([("Rain photo", True, None), ("Old joke", False, False)]),)],
        hidden=[(_named([("Unchecked chain letter", None, False)]),),
                (_named([("Fake recall notice", False, True), ("Club news", True, False)]),),
                (_named([("Odd rumor", None, None), ("Town fair", True, False)]),), (_named([]),)],
        show=_shown,
        first=[_DOTS],
        picture=undecided_picture,
        mistakes=[
            Mistake("flip", wrong=_UN_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: with `not in`, your list holds the posts "
                       "whose kind is already known. Which posts still have a `None`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `not in` bevat je lijst de berichten met "
                       "een bekende soort. Welke berichten hebben nog een `None`?"),
            Mistake("false", wrong=_UN_FALSE,
                    en="`{call}` gives {got}, and it should give {want}: you look for `False`, but `False` is an "
                       "answer, and only `None` says that nobody knows yet. Which value stands for an open question?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je zoekt naar `False`, en `False` is een "
                       "antwoord; alleen `None` zegt dat nog niemand het weet. Welke waarde staat voor een open "
                       "vraag?"),
            Mistake("both", wrong=_UN_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: you keep only the posts where both are "
                       "unknown. Is one open question enough to keep the kind of a post open?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt alleen de berichten met beide vragen "
                       "open. Is één open vraag genoeg om de soort van een bericht open te laten?"),
            Mistake("truth", wrong=_UN_TRUTH,
                    en="`{call}` gives {got}, and it should give {want}: you look only at whether a post is genuine. "
                       "Can you tell misinformation from disinformation without knowing whether harm is meant?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt alleen of een bericht echt is. Kun je "
                       "misinformatie en desinformatie uit elkaar houden zonder te weten of er kwade opzet is?"),
            Mistake("none", error=_name_error(("none",)),
                    en="With `{call}`, your function stops with a `NameError`: Python writes the empty value with a "
                       "capital, `None`, and `none` is the name of a variable nobody made. How do you write it?",
                    nl="Met `{call}` stopt je functie met een `NameError`: Python schrijft de lege waarde met een "
                       "hoofdletter, `None`, en `none` is de naam van een variabele zonder waarde. Hoe schrijf je de "
                       "lege waarde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: `genuine` or `harm` is still `None`.",
                      "nl": "Vervang de `...` door de voorwaarde: `genuine` of `harm` is nog `None`."},
            "arguments": _args_text("posts", {"en": "one list of posts", "nl": "één lijst met berichten"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when "
                            "`genuine` is `None`, and when `harm` is `None`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als `genuine` gelijk "
                            "is aan `None`, en als `harm` gelijk is aan `None`?"},
            "almost": {"en": "Right for the cases the check shows first, where whether a post is genuine is always "
                             "known. But `{call}` gives {got}, and it should give {want}. Can you tell the kind of a "
                             "post whose truth nobody checked?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar is altijd bekend of een "
                             "bericht echt is. Alleen geeft `{call}` {got}, en het moet {want} zijn. Ken je de soort "
                             "van een bericht als niemand de inhoud controleerde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which question must the fact-checkers still "
                              "answer for each open post?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke vraag moeten de factcheckers bij "
                              "elk open bericht nog beantwoorden?"},
        },
    ),
    "times": FunctionBox(
        name="times",
        function="times",
        start=_TM_START,
        solution=_TM,
        visible=[(_FARMS, "June 2023"), (_named({"2023": 150, "2024": 225}), "2023")],
        hidden=[(_FARMS, "March 2026"), (_named({"a": 10, "b": 35}), "b"), (_named({"x": 8}), "x"),
                (_named({"p": 4, "q": 6, "r": 10}), "p")],
        show=_shown,
        first=[_DOTS],
        picture=times_picture,
        mistakes=[
            Mistake("flip", wrong=_TM_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: you divide the start count by each count, "
                       "so the numbers shrink while the counts grow. Which count goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt het aantal op de startdatum door elk "
                       "aantal, en zo krimpen de getallen terwijl de aantallen groeien. Welk aantal komt boven de "
                       "deelstreep?"),
            Mistake("round", wrong=_TM_ROUND,
                    en="`{call}` gives {got}, and it should give {want}: the division is right, but the numbers keep "
                       "all their decimals. How does `round` keep one decimal?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de deling klopt, alleen houden de getallen "
                       "alle decimalen. Hoe houdt `round` één decimaal over?"),
            Mistake("whole", wrong=_TM_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: `round` without a second number rounds to a "
                       "whole number. What do you add to keep one decimal?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `round` zonder tweede getal rondt af op een "
                       "geheel getal. Wat voeg je toe om één decimaal te houden?"),
            Mistake("minus", wrong=_TM_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: with `-`, you get how many more sites there "
                       "are, not how many times as many. Which operation gives a factor?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `-` krijg je hoeveel sites er meer zijn, "
                       "niet hoeveel keer zo veel. Welke rekensom geeft een factor?"),
            Mistake("text", error=_type_error("int", "str"),
                    en="With `{call}`, your function stops with a `TypeError`: `start` is the text of a date, and "
                       "Python cannot divide a number by a text. Which count belongs to the date `start`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `start` is de tekst van een datum, en "
                       "Python kan een getal niet delen door een tekst. Welk aantal hoort bij de datum `start`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the count `n`, divided by the count on the date `start`, rounded "
                            "to one decimal.",
                      "nl": "Vervang de `...` door het aantal `n`, gedeeld door het aantal op de datum `start`, "
                            "afgerond op één decimaal."},
            "arguments": _args_text("counts, start", {"en": "a dict of counts and a start date",
                                                     "nl": "een dict met aantallen en een startdatum"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you divide `n` by `counts[start]`, "
                            "and round to one decimal?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deel je `n` door `counts[start]`, en rond "
                            "je af op één decimaal?"},
            "almost": {"en": "Right for the cases the check shows first, which both start at 150. But `{call}` gives "
                             "{got}, and it should give {want}. Does your code use the `start` of each call?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: beide beginnen bij 150. Alleen "
                             "geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je code de `start` van elke "
                             "aanroep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many times as many sites did NewsGuard "
                              "count in June 2026 as in June 2023?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel keer zo veel sites telde NewsGuard "
                              "in juni 2026 als in juni 2023?"},
        },
    ),
}

REQUIRED = ["label", "undecided", "times", "recall"]

CASES = [
    ("label", _LB_START, "empty", None),
    ("label", "", "empty", None),
    ("label", _LB, "correct", None),
    ("label", _lb("harm and genuine"), "correct", None),
    ("label", _lb("genuine == True and harm == True"), "correct", None),
    ("label", _LB_FIXED, "almost", None),
    ("label", _LB_OR, "wrong", "or"),
    ("label", _LB_HARM, "wrong", "harm"),
    ("label", _LB_FLIP, "wrong", "flip"),
    ("label", _LB_UNMEANT, "wrong", "unmeant"),
    ("label", _lb("not harm"), "wrong", None),
    ("label", _LB_NAME, "error", "name"),
    ("label", _lb("genuine and harm:"), "error", None),
    ("label", _LB.replace("def label(genuine, harm):", "def label(genuine):"), "error", "arguments"),
    ("label", _LB.replace("    return \"information\"\n", "    answer = \"information\"\n"), "wrong", "unreached"),
    ("label", _LB.replace("    return \"information\"\n", "    print(\"information\")\n"), "wrong", "prints"),
    ("label", _LB + "    more = ...\n", "wrong", "dots-left"),
    ("label", "x = 1\n", "wrong", "no-function"),
    ("undecided", _UN_START, "empty", None),
    ("undecided", "", "empty", None),
    ("undecided", _UN, "correct", None),
    ("undecided", _un("genuine is None or harm is None"), "correct", None),
    ("undecided", _un("genuine == None or harm == None"), "correct", None),
    ("undecided", _UN_FIXED, "almost", None),
    ("undecided", _UN_FLIP, "wrong", "flip"),
    ("undecided", _UN_FALSE, "wrong", "false"),
    ("undecided", _UN_BOTH, "wrong", "both"),
    ("undecided", _UN_TRUTH, "wrong", "truth"),
    ("undecided", _un("title is None"), "wrong", None),
    ("undecided", _UN_NONE, "error", "none"),
    ("undecided", _un("None in (genuine, harm"), "error", None),
    ("undecided", _UN.replace("def undecided(posts):", "def undecided():"), "error", "arguments"),
    ("undecided", _UN.replace("    return unsure\n", "    answer = unsure\n"), "wrong", "no-return"),
    ("undecided", _UN.replace("    return unsure\n", "    print(unsure)\n"), "wrong", "prints"),
    ("undecided", _UN + "    more = ...\n", "wrong", "dots-left"),
    ("undecided", "x = 1\n", "wrong", "no-function"),
    ("times", _TM_START, "empty", None),
    ("times", "", "empty", None),
    ("times", _TM, "correct", None),
    ("times", _tm("round(n / counts[start], 1) + 0"), "correct", None),
    ("times", _tm("round(1 / counts[start] * n, 1)"), "correct", None),
    ("times", _TM_FIXED, "almost", None),
    ("times", _TM_FLIP, "wrong", "flip"),
    ("times", _TM_ROUND, "wrong", "round"),
    ("times", _TM_WHOLE, "wrong", "whole"),
    ("times", _TM_MINUS, "wrong", "minus"),
    ("times", _tm("round(n * counts[start], 1)"), "wrong", None),
    ("times", _TM_TEXT, "error", "text"),
    ("times", _tm("round(n / counts[start], 1"), "error", None),
    ("times", _TM.replace("def times(counts, start):", "def times(counts):"), "error", "arguments"),
    ("times", _TM.replace("    return factors\n", "    answer = factors\n"), "wrong", "no-return"),
    ("times", _TM.replace("    return factors\n", "    print(factors)\n"), "wrong", "prints"),
    ("times", _TM + "    more = ...\n", "wrong", "dots-left"),
    ("times", "x = 1\n", "wrong", "no-function"),
]
