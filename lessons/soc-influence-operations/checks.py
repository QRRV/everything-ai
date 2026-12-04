# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-influence-operations: span gives, for each text of a table of posts, the minutes from its
first post to its last; accounts gives, for each text, the number of different accounts that posted it; coordinated
gives the texts with a short span and many accounts, the trace that coordinated accounts leave.

Sources, read on 4 December 2026.
- Nathaniel Gleicher, Meta, How We Respond to Inauthentic Behavior on Our Platforms: Policy Update, 21 October 2019,
  https://about.fb.com/news/2019/10/inauthentic-behavior-policy-update/: coordinated inauthentic behavior as "groups
  of accounts and Pages working together to mislead people about who they are and what they’re doing";
  "coordinated campaigns that seek to manipulate public debate".
- Meta, Q4 2024 Adversarial Threat Report, February 2025, https://transparency.meta.com/sr/Q4-2024-Adversarial-threat-report:
  "We view CIB as coordinated efforts to manipulate public debate for a strategic goal, in which fake accounts are
  central to the operation."; "we focus on behavior, not content"; three networks taken down, in Benin, Ghana and
  China; for Ghana, "We removed 42 accounts on Facebook, one Page, and 33 accounts on Instagram".
- Franziska B. Keller, David Schoch, Sebastian Stier and JungHwan Yang, Political Astroturfing on Twitter: How to
  Coordinate a Disinformation Campaign, Political Communication 37(2), 2020, 256-280,
  https://doi.org/10.1080/10584609.2019.1661888, abstract at https://boris.unibe.ch/183090: the campaign of the
  South Korean intelligence service (NIS) during the presidential election in 2012; detection through the "traces
  left by coordination among astroturfing agents, instead of the individual account characteristics". Online
  appendix, https://www.ideals.illinois.edu/items/112547/bitstreams/368871/data.pdf: co-tweets, "where the
  co-tweets or co-retweets have to occur within one minute"; "Of the 702 NIS accounts in our dataset, only 94 would
  thus be flagged as highly automated." University of Manchester, news release, 28 October 2019,
  https://www.manchester.ac.uk/discover/news/how-to-rig-an-election-twitters-problem-with-political-saboteurs/:
  "two accounts posting the same tweet within a short time window"; "networks of human actors actually display more
  coordinated patterns than bots".
- Onur Varol, Emilio Ferrara, Clayton A. Davis, Filippo Menczer and Alessandro Flammini, Online Human-Bot
  Interactions: Detection, Estimation, and Characterization, 9 March 2017, https://arxiv.org/abs/1703.03107: "Our
  estimates suggest that between 9% and 15% of active Twitter accounts are bots."
- OpenAI, Disrupting malicious uses of AI: June 2025,
  https://cdn.openai.com/threat-intelligence-reports/5f73af09-a3a3-4a55-992e-069237681620/disrupting-malicious-uses-of-ai-june-2025.pdf:
  the operation the report calls Sneer Review, likely of Chinese origin, "generated hundreds of short comments in
  both languages to simulate widespread engagement."; "This behavior appeared designed to create a false impression
  of organic engagement."
- Mike Schroepfer, Facebook, An Update on Our Plans to Restrict Data Access on Facebook, 4 April 2018,
  https://about.fb.com/news/2018/04/restricting-data-access/: "we believe the Facebook information of up to 87
  million people", "mostly in the US", "may have been improperly shared with Cambridge Analytica."
- Ben M. Tappin, Chloe Wittenberg, Luke B. Hewitt, Adam J. Berinsky and David G. Rand, Quantifying the potential
  persuasive returns to political microtargeting, PNAS, 2023, https://doi.org/10.1073/pnas.2216261120, as reported
  by MIT News, 21 June 2023, https://news.mit.edu/2023/study-microtargeting-politics-tailored-ads-0621: "with over
  23,000 participants"; tailoring an ad to one attribute, "say, party affiliation — can be 70 percent more effective
  in swaying policy support" than "simply showing everyone the single ad that is expected to be most persuasive";
  more attributes "did not add any further benefit".
- Kobi Hackenburg and Helen Margetts, Evaluating the persuasive influence of political microtargeting with large
  language models, PNAS, 11 June 2024, https://doi.org/10.1073/pnas.2403116121, abstract at
  https://atiro.turing.ac.uk/esploro/outputs/journalArticle/Evaluating-the-persuasive-influence-of-political/9922537909548:
  a "preregistered randomized control experiment (n = 8,587)"; messages written by a large language model were
  "broadly persuasive", but "in aggregate, the persuasive impact of microtargeted messages was not statistically
  different" from that of messages written for everyone.
- European Commission, New EU rules on political advertising come into effect, 10 October 2025,
  https://commission.europa.eu/news-and-media/news/new-eu-rules-political-advertising-come-effect-2025-10-10_en:
  Regulation (EU) 2024/900 applies from 10 October 2025; special categories of personal data, such as data
  revealing political opinions, "cannot be used for profiling"; other personal data only when people "have given
  explicit and separate consent for its use for political advertising".

The posts in POSTS and EVENING are made up by the course, as are the window of 5 minutes and the least number of 3
accounts; the window of one minute is the one of Keller and others. The pictures show the learner's values with
html.escape.
"""
import ast
import copy
import html
import math
import re

import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-influence-operations"
LANGS = ("en", "nl")

# the made-up posts of one election day: for each text, who posted it and when, in minutes after 8 in the morning;
# ten ordinary people post now and then, and a network of six accounts posts two texts within a minute of each other
_DAY = {
    "Polls are open": [("u01", 5), ("u02", 62), ("u03", 140), ("u04", 233), ("u05", 410), ("u06", 655)],
    "Debate starts at eight": [("u07", 30), ("u01", 200), ("u08", 515), ("u03", 700)],
    "Rain all afternoon": [("u09", 90), ("u02", 310), ("u10", 480)],
    "Nice weather today": [("u04", 150), ("u07", 150)],
    "Bridge closed for repairs": [("u05", 250), ("u08", 252), ("u09", 380)],
    "The mayor lied again": [("n1", 300), ("n2", 300), ("n3", 300), ("n4", 301), ("n5", 301), ("n6", 301)],
    "Everyone I know votes Blue": [("n1", 420), ("n2", 420), ("n3", 420), ("n4", 421), ("n5", 421)],
}


def _posts() -> pd.DataFrame:
    """The made-up posts, one row per post, sorted by minute; the accounts are named a01, a02 and so on in the order
    of their first post, so that their names do not tell the network apart."""
    rows = sorted((minute, who, text) for text, posts in _DAY.items() for who, minute in posts)
    names = {}
    for _, who, _ in rows:
        names.setdefault(who, f"a{len(names) + 1:02d}")
    return pd.DataFrame([(names[who], text, minute) for minute, who, text in rows],
                        columns=["account", "text", "minute"])


POSTS = _posts()
TEXTS = list(dict.fromkeys(POSTS["text"]))   # the texts in the order of their first post
# a few made-up posts of the same evening, in the order they came in: one account posts the same text three times,
# and a late post arrives after a later one
EVENING = pd.DataFrame([("a17", "Polls close soon", 725), ("a17", "Polls close soon", 727),
                        ("a17", "Polls close soon", 729), ("a03", "Polls close soon", 740),
                        ("a18", "Count starts now", 760), ("a01", "Count starts now", 748)],
                       columns=["account", "text", "minute"])
WINDOW = 5   # minutes: a text posted by many accounts within this window looks coordinated
LEAST = 3    # accounts: fewer than this may be chance


def span(posts):
    times = posts.groupby("text")["minute"]
    return times.max() - times.min()


def accounts(posts):
    by_text = posts.groupby("text")["account"]
    return by_text.nunique()


def coordinated(spans, counts, window, least):
    found = []
    for text in spans:
        if spans[text] <= window and counts[text] >= least:
            found.append(text)
    return found


SPANS = {text: int(v) for text, v in span(POSTS).items()}
COUNTS = {text: int(v) for text, v in accounts(POSTS).items()}


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up posts."""
    return {
        "posts": len(POSTS),
        "texts": len(SPANS),
        "accounts": int(POSTS["account"].nunique()),
        "spans": SPANS,
        "counts": COUNTS,
        "flagged": coordinated(SPANS, COUNTS, WINDOW, LEAST),
        "flagged_one": coordinated(SPANS, COUNTS, 1, LEAST),
        "flagged_two": coordinated(SPANS, COUNTS, WINDOW, 2),
        "network": int(POSTS[POSTS["text"].isin(coordinated(SPANS, COUNTS, WINDOW, LEAST))]["account"].nunique()),
        "network_posts": int(POSTS["text"].isin(coordinated(SPANS, COUNTS, WINDOW, LEAST)).sum()),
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
        "title": "Two texts from many accounts within a minute",
        "axis_x": "time of day",
        "cluster": "{n} accounts",
        "legend": ("one post", "same text, many accounts, one minute"),
        "source": "Made-up posts; one-minute window after Keller and others (2020).",
        "alt": "A timeline of one made-up election day, from 8 in the morning to 8 in the evening, with a row for each "
               "of {texts} texts and a dot for each of {posts} posts. Ordinary people post a text now and then over "
               "the day. Two texts, The mayor lied again and Everyone I know votes Blue, come from {a} and {b} "
               "accounts within a single minute each; a frame marks each cluster. Two people also post Nice weather "
               "today in the same minute, without a frame: two accounts can be chance.",
    },
    "nl": {
        "title": "Twee teksten van veel accounts binnen een minuut",
        "axis_x": "tijdstip",
        "cluster": "{n} accounts",
        "legend": ("één post", "zelfde tekst, veel accounts, één minuut"),
        "source": "Verzonnen posts; minuutvenster naar Keller en anderen (2020).",
        "alt": "Een tijdlijn van één verzonnen verkiezingsdag, van 8 uur 's ochtends tot 8 uur 's avonds, met een rij "
               "voor elk van de {texts} teksten en een stip voor elk van de {posts} posts. Gewone mensen posten "
               "verspreid over de dag een tekst. Twee teksten, over de burgemeester en over de partij Blauw, komen "
               "elk binnen één minuut van {a} en {b} accounts; een kader omlijnt elke groep. Ook twee mensen posten "
               "in dezelfde minuut iets over mooi weer, zonder kader: twee accounts kunnen toeval zijn.",
    },
}

_IX0, _IX1 = 134.0, 318.0   # the idea picture: the left and right end of the day
_DAY_END = 720              # minutes: from 8 in the morning to 8 in the evening
_IROW, _ITOP = 18.0, 34.0   # the idea picture: the height of a row and the top of the first row


def _ix(minute: float) -> float:
    return _IX0 + max(0.0, min(minute, _DAY_END)) / _DAY_END * (_IX1 - _IX0)


def _clusters(minutes: list) -> list:
    """The minutes of one text in groups of posts at most two minutes apart, each group as a list, in order."""
    out = []
    for m in sorted(minutes):
        if out and m - out[-1][0] <= 2:
            out[-1].append(m)
        else:
            out.append([m])
    return out


def idea_picture(lang: str) -> str:
    """Ink only: a timeline of the made-up election day with a dot for each post, a row for each text; the posts of a
    text within a minute sit together, and a frame marks a group of at least LEAST accounts."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink)]
    bottom = _ITOP + len(TEXTS) * _IROW + 2
    for minute, clock in ((0, "8:00"), (240, "12:00"), (480, "16:00"), (720, "20:00")):
        parts += [_line(_ix(minute), _ITOP, _ix(minute), bottom, ink3, 0.8 if minute == 0 else 0.5,
                        "" if minute == 0 else "2 2"),
                  _t(_ix(minute), bottom + 11, clock, 8, 500, ink3, "middle")]
    sizes = {}
    for r, text_ in enumerate(TEXTS):
        y = _ITOP + r * _IROW + _IROW / 2
        parts += [_t(8, y + 3, text_, 8.5, 500, ink), _line(_IX0, y, _IX1, y, "var(--ea-line)", 0.8)]
        for group in _clusters(list(POSTS[POSTS["text"] == text_]["minute"])):
            x0 = _ix(group[0])
            cols = (len(group) + 1) // 2 if len(group) > 2 else len(group)
            for k in range(len(group)):
                cx = x0 + 4.4 * (k % cols)
                cy = y + (0 if len(group) <= 2 else (-2.3 if k < cols else 2.3))
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.9" style="fill:{ink2}"></circle>')
            if len(group) >= LEAST:
                sizes[text_] = len(group)
                right = x0 + 4.4 * (cols - 1)
                parts += [_rect(x0 - 4, y - 6.5, right - x0 + 8, 13, "none", ink, rx=3),
                          _t(right + 8, y + 3, w["cluster"].format(n=len(group)), 8, 700, ink)]
    parts.append(_t((_IX0 + _IX1) / 2, bottom + 23, w["axis_x"], 8.5, 500, ink2, "middle"))
    legend_y = bottom + 38
    parts += [f'<circle cx="11" cy="{legend_y - 3:.1f}" r="1.9" style="fill:{ink2}"></circle>',
              _t(18, legend_y, w["legend"][0], 8, 500, ink2),
              _rect(84, legend_y - 9, 18, 12, "none", ink, rx=3),
              _t(107, legend_y, w["legend"][1], 8, 500, ink2),
              _line(8, legend_y + 9, 322, legend_y + 9, ink3, 0.8),
              _t(8, legend_y + 21, w["source"], 8, 500, ink3)]
    a, b = (sizes[t] for t in TEXTS if t in sizes)
    alt = w["alt"].format(texts=len(TEXTS), posts=len(POSTS), a=a, b=b)
    return _svg(legend_y + 29, alt, parts)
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
        "yours": {"span": "your span", "accounts": "your accounts", "coordinated": "your coordinated"},
        "alt": {"span": "For each text of C.POSTS, the minutes from its first post to its last, as your span gives "
                        "them: {rows}.",
                "accounts": "For each text of C.POSTS, the number of different accounts that posted it, as your "
                            "accounts gives it: {rows}.",
                "coordinated": "For each text, whether your coordinated names it, with a window of 5 minutes and at "
                               "least 3 accounts, with a window of 5 minutes and at least 2 accounts, and with a "
                               "window of 1 minute and at least 3 accounts: {rows}."},
        "span": {
            "title": "Your span, text by text",
            "intro": "A row for each text of `C.POSTS`: a thin outline for the span the course works out, a bar for "
                     "the span your `span` gives, in minutes, and your number on the right.",
            "none": "No picture yet: once your function gives a number for each text, it appears here.",
            "right": "Right: three texts came out within a minute, from the first post to the last, and the other four "
                     "were spread over 130 to 670 minutes. One of the three comes from just two accounts. Is a short "
                     "span enough to call a text coordinated?",
            "max": "Your bars give the minute of the last post of each text, counted from 8 in the morning. What do "
                   "you take off it?",
            "flip": "Your spans are below zero, so no bar shows: you take the last minute off the first. Which minute "
                    "comes first in the subtraction?",
            "counted": "Your bars give the number of posts of each text, not minutes. Which two minutes of each text do "
                     "you need?",
            "mean": "Your bars give the average minute of each text. How far apart are the first and the last post?",
            "off": "Some bars differ from the course's spans. Do you take the first minute of each text off the last "
                   "one?",
            "elsewhere": "Right for this day, but not for every case of the check: in one, a late post comes in last. "
                         "Do you take the smallest minute off the largest?",
            "heads": ["text", "span in minutes", "yours"],
            "count": "right for {n} of 7 texts",
            "extra": "Not a text of C.POSTS: {names}",
        },
        "accounts": {
            "title": "Your accounts, text by text",
            "intro": "A row for each text of `C.POSTS`: a thin outline for the number of different accounts the "
                     "course counts, a bar for the number your `accounts` gives, and your number on the right.",
            "none": "No picture yet: once your function gives a number for each text, it appears here.",
            "right": "Right: two texts come from 6 accounts each, and one of them is the polls text, posted over the "
                     "whole day. Many accounts alone prove nothing: what else does a network give away?",
            "off": "Some bars differ from the course's numbers. Do you count each account once for each text?",
            "elsewhere": "Right for this day, but not for every case of the check: in one, an account posts the same "
                         "text three times. Do you count that account once?",
            "heads": ["text", "different accounts", "yours"],
            "count": "right for {n} of 7 texts",
            "extra": "Not a text of C.POSTS: {names}",
        },
        "coordinated": {
            "title": "Your coordinated, setting by setting",
            "intro": "For each text, its span in minutes and its number of accounts, then a column for each "
                     "setting: a filled cell where your `coordinated` names the text, and a gray frame where the "
                     "course names it.",
            "none": "No picture yet: once your function gives a list of texts for each setting, it appears here.",
            "right": "Right: with a window of 5 minutes and at least 3 accounts, two texts stand out, posted by the "
                     "same 6 accounts. With at least 2 accounts, the weather text joins them: two people who wrote "
                     "the same words in the same minute. Where would you set the least number?",
            "or": "You name every text: with `or`, one sign is enough. Which word asks for both?",
            "span": "You name the weather text in every column: you look at the span only. Where do the accounts "
                    "come in?",
            "many": "You name texts that took hours: you look at the accounts only. Where does the span come in?",
            "slow": "You name the texts that took long, and a network posts fast. Which way does the comparison of "
                    "the span go?",
            "strict": "In the last column, the window is 1 minute and two spans are exactly 1 minute: you leave them "
                      "out. Does a span of exactly the window count?",
            "off": "Some cells differ from the course's. Does your condition ask for a span of at most `window` and "
                   "at least `least` accounts?",
            "elsewhere": "Right for these settings, but not for every case of the check. Does your condition ask for "
                         "a span of at most `window` and at least `least` accounts?",
            "heads": ["text", "span", "accounts"],
            "setting": "window · least",
            "yes": "named",
            "no": "not named",
            "count": "right for {n} of 21 cells",
            "extra": "Not a text of C.POSTS: {names}",
        },
    },
    "nl": {
        "yours": {"span": "jouw span", "accounts": "jouw accounts", "coordinated": "jouw coordinated"},
        "alt": {"span": "Voor elke tekst van C.POSTS de minuten van de eerste tot de laatste post, zoals jouw span "
                        "de minuten geeft: {rows}.",
                "accounts": "Voor elke tekst van C.POSTS het aantal verschillende accounts met de tekst, zoals jouw "
                            "accounts het telt: {rows}.",
                "coordinated": "Voor elke tekst of jouw coordinated de tekst noemt, met een venster van 5 minuten en "
                               "minstens 3 accounts, met een venster van 5 minuten en minstens 2 accounts, en met "
                               "een venster van 1 minuut en minstens 3 accounts: {rows}."},
        "span": {
            "title": "Jouw span, tekst voor tekst",
            "intro": "Een rij voor elke tekst van `C.POSTS`: een dunne rand voor de tijdspanne volgens de course, een "
                     "balk voor de tijdspanne volgens jouw `span`, in minuten, en rechts jouw getal.",
            "none": "Nog geen afbeelding: zodra je functie voor elke tekst een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: drie teksten kwamen binnen een minuut online, van de eerste post tot de laatste, en de "
                     "andere vier verspreid over 130 tot 670 minuten. Eén van de drie komt van slechts twee accounts. "
                     "Is een korte tijdspanne genoeg om een tekst gecoördineerd te noemen?",
            "max": "Je balken geven de minuut van de laatste post van elke tekst, geteld vanaf 8 uur 's ochtends. Wat "
                   "haal je daarvan af?",
            "flip": "Je tijdspannes zijn negatief, en zo verschijnt geen balk: je haalt de laatste minuut van de "
                    "eerste af. Welke minuut komt vooraan in het verschil?",
            "counted": "Je balken geven het aantal posts van elke tekst, geen minuten. Welke twee minuten van elke "
                     "tekst heb je nodig?",
            "mean": "Je balken geven de gemiddelde minuut van elke tekst. Hoe ver liggen de eerste en de laatste post "
                    "uit elkaar?",
            "off": "Sommige balken wijken af van de tijdspannes van de course. Haal je de eerste minuut van elke "
                   "tekst van de laatste af?",
            "elsewhere": "Goed voor deze dag, maar niet voor elk geval van de check: in één geval komt een late post "
                         "als laatste binnen. Haal je de kleinste minuut van de grootste af?",
            "heads": ["tekst", "tijdspanne in minuten", "jouw"],
            "count": "goed voor {n} van de 7 teksten",
            "extra": "Geen tekst van C.POSTS: {names}",
        },
        "accounts": {
            "title": "Jouw accounts, tekst voor tekst",
            "intro": "Een rij voor elke tekst van `C.POSTS`: een dunne rand voor het aantal verschillende accounts "
                     "volgens de course, een balk voor het aantal volgens jouw `accounts`, en rechts jouw getal.",
            "none": "Nog geen afbeelding: zodra je functie voor elke tekst een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: twee teksten komen elk van 6 accounts, en één daarvan is de tekst over de open stembussen, "
                     "verspreid over de hele dag. Veel accounts alleen bewijzen niets: wat verraadt een netwerk nog "
                     "meer?",
            "off": "Sommige balken wijken af van de aantallen van de course. Tel je elk account één keer per tekst?",
            "elsewhere": "Goed voor deze dag, maar niet voor elk geval van de check: in één geval post een account "
                         "dezelfde tekst drie keer. Tel je dat account één keer?",
            "heads": ["tekst", "verschillende accounts", "jouw"],
            "count": "goed voor {n} van de 7 teksten",
            "extra": "Geen tekst van C.POSTS: {names}",
        },
        "coordinated": {
            "title": "Jouw coordinated, instelling voor instelling",
            "intro": "Voor elke tekst de tijdspanne in minuten en het aantal accounts; daarna een kolom voor elke "
                     "instelling, met een gevuld vakje waar jouw `coordinated` de tekst noemt, en een grijs kader waar de "
                     "course de tekst noemt.",
            "none": "Nog geen afbeelding: zodra je functie voor elke instelling een lijst met teksten geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: met een venster van 5 minuten en minstens 3 accounts vallen twee teksten op, van dezelfde "
                     "6 accounts. Met minstens 2 accounts komt de tekst over het weer erbij: twee mensen met dezelfde "
                     "woorden in dezelfde minuut. Waar zou jij het minimum leggen?",
            "or": "Je noemt bijna elke tekst: met `or` is één teken genoeg. Welk woord vraagt om allebei?",
            "span": "Je noemt de tekst over het weer in elke kolom: je kijkt alleen naar de tijdspanne. Waar komen de "
                    "accounts in beeld?",
            "many": "Je noemt teksten van uren: je kijkt alleen naar de accounts. Waar komt de tijdspanne in beeld?",
            "slow": "Je noemt de teksten met een lange tijdspanne, en een netwerk post snel. Welke kant op gaat de "
                    "vergelijking van de tijdspanne?",
            "strict": "In de laatste kolom is het venster 1 minuut, en twee tijdspannes zijn precies 1 minuut: je laat "
                      "beide weg. Telt een tijdspanne van precies het venster mee?",
            "off": "Sommige vakjes wijken af van de course. Vraagt je voorwaarde om een tijdspanne van hoogstens "
                   "`window` en minstens `least` accounts?",
            "elsewhere": "Goed voor deze instellingen, maar niet voor elk geval van de check. Vraagt je voorwaarde om "
                         "een tijdspanne van hoogstens `window` en minstens `least` accounts?",
            "heads": ["tekst", "spanne", "accounts"],
            "setting": "venster · minstens",
            "yes": "genoemd",
            "no": "niet genoemd",
            "count": "goed voor {n} van de 21 vakjes",
            "extra": "Geen tekst van C.POSTS: {names}",
        },
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int or a float, a Series as a dict."""
    if isinstance(v, pd.Series):
        return {_py(k): _py(x) for k, x in v.items()}
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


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
        if isinstance(a, (pd.Series, pd.DataFrame, dict)) or isinstance(b, (pd.Series, pd.DataFrame, dict)):
            return False
        return check.same_value(_py(a), _py(b))
    return set(va) == set(vb) and all(_close(va[k], vb[k]) for k in vb)


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a Series as its groups and numbers, a table and a
    grouped table in words, anything else as Python prints it. Text with a backtick or a brace goes in a code element
    with the braces as entities, so it cannot read as a placeholder."""
    if hasattr(v, "ngroups"):
        return {"en": "a grouped table, not yet counted", "nl": "een gegroepeerde tabel, nog niet geteld"}
    if isinstance(v, pd.DataFrame):
        return {"en": f"a table of {len(v)} rows and {len(v.columns)} columns",
                "nl": f"een tabel van {len(v)} rijen en {len(v.columns)} kolommen"}
    text_ = _written(_py(v)) if isinstance(v, (pd.Series, dict, list)) else check._as_python(_py(v))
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


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if len(mine) == len(rows) and all(check.same_value(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


_CX = 290.0   # the column of the learner's cells


def _num(v: float) -> str:
    """A number of the learner's in a cell: a whole number without a fraction, anything else to one digit."""
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return str(int(v)) if v == int(v) else _cut(f"{v:.1f}")


_BX0, _BX1 = 136.0, 262.0   # span and accounts: the ends of the bars


def _bars(seen, name: str, course, top: float, ticks: tuple, variants: dict) -> str:
    """A row for each text of C.POSTS, with an outline for the course's number, a bar for the learner's, and the
    learner's number on the right; the scale runs from 0 to top."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang][name]
    fn = _fn(seen)
    got = _call(lambda: fn(POSTS.copy())) if fn else None
    mine = _values(got)
    if not mine:
        return _none(w)
    want = {k: float(v) for k, v in course(POSTS).items()}
    pred, loss, ink, ink2, ink3 = _COLORS
    off = not _same_values(got, course(POSTS))

    def bx(v: float) -> float:
        v = 0.0 if math.isnan(v) else max(0.0, min(v, top))
        return _BX0 + v / top * (_BX1 - _BX0)

    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t((_BX0 + _BX1) / 2, 40, heads[1], 8, 700, ink2, "middle"),
             _t(_CX, 40, heads[2], 8, 700, ink2, "middle")]
    for n in ticks:
        parts += [_t(bx(n), 52, str(n), 8, 500, ink3, "middle"), _line(bx(n), 55, bx(n), 58, ink3, 0.8)]
    y0, row = 60.0, 16.0
    right_ = 0
    alt_rows = []
    for r, text_ in enumerate(TEXTS):
        y = y0 + r * row
        has = text_ in mine
        good = has and _close(mine[text_], want[text_])
        right_ += good
        parts += [_t(8, y + 8.5, text_, 8.5, 500, ink2),
                  _rect(_BX0, y, max(bx(want[text_]) - _BX0, 0.8), 10, "none", ink3, rx=1)]
        if has and not math.isnan(mine[text_]):
            parts.append(_rect(_BX0, y + 2, max(bx(mine[text_]) - _BX0, 0.8), 6,
                               "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss, rx=1))
        cell = _num(mine[text_]) if has else "-"
        parts += _number_cell(_CX - 12, y - 0.5, cell, good)
        alt_rows.append(f"{text_} {cell}")
    extra = [k for k in mine if k not in TEXTS]
    height = _foot(w, parts, y0 + len(TEXTS) * row + 4, right_, off, extra)
    if off:
        key = "off"
        for k, other in variants.items():
            values = {t: float(v) for t, v in other.items()}
            if set(mine) == set(values) and all(_close(mine[t], values[t]) for t in values):
                key = k
                break
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, course):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure(name, lang, parts, height, off, alt_rows, note)


def span_picture(seen) -> str:
    """For each text of C.POSTS, a bar as long as the span the learner's function gives, in minutes, with the
    course's span as an outline."""
    times = POSTS.groupby("text")["minute"]
    return _bars(seen, "span", span, _DAY_END, (0, 240, 480, 720),
                 {"max": times.max(), "flip": times.min() - times.max(), "counted": times.count(),
                  "mean": times.mean()})


def accounts_picture(seen) -> str:
    """For each text of C.POSTS, a bar as long as the number of accounts the learner's function gives, with the
    course's number as an outline."""
    return _bars(seen, "accounts", accounts, 8, (0, 2, 4, 6, 8), {})


_SETTINGS = ((WINDOW, LEAST), (WINDOW, 2), (1, LEAST))   # coordinated: the windows and least numbers of the picture
_FX0, _FSTEP, _FW = 222.0, 32.0, 24.0   # coordinated: where the flag cells start, their step and their width


def _flag_variant(test) -> list:
    """For each setting of the picture, the texts of C.SPANS and C.COUNTS for which test(span, count, window, least)
    holds, in the place of the course's condition."""
    return [[t for t in SPANS if test(SPANS[t], COUNTS[t], window, least)] for window, least in _SETTINGS]


def coordinated_picture(seen) -> str:
    """For each text, its span and number of accounts, and for each setting of the picture a cell: filled when the
    learner's function names the text, framed in gray when the course's does."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["coordinated"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    got = _call(lambda: [fn(dict(SPANS), dict(COUNTS), window, least) for window, least in _SETTINGS])
    if type(got) is not list or not all(isinstance(g, (list, tuple)) and all(isinstance(v, str) for v in g)
                                         for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = [list(g) for g in got]
    want = [coordinated(SPANS, COUNTS, window, least) for window, least in _SETTINGS]
    heads = w["heads"]
    parts = [_t(8, 50, heads[0], 8, 700, ink2), _t(160, 50, heads[1], 8, 700, ink2, "end"),
             _t(206, 50, heads[2], 8, 700, ink2, "end"),
             _t(_FX0 + _FSTEP + _FW / 2, 36, w["setting"], 8, 700, ink2, "middle")]
    for j, (window, least) in enumerate(_SETTINGS):
        parts.append(_t(_FX0 + _FSTEP * j + _FW / 2, 50, f"{window} · {least}", 8, 600, ink2, "middle"))
    y0, row = 58.0, 16.0
    right_ = 0
    alt_rows = []
    for r, text_ in enumerate(TEXTS):
        y = y0 + r * row
        parts += [_t(8, y + 9, text_, 8.5, 500, ink), _t(160, y + 9, str(SPANS[text_]), 8, 500, ink2, "end"),
                  _t(206, y + 9, str(COUNTS[text_]), 8, 500, ink2, "end")]
        named = []
        for j in range(len(_SETTINGS)):
            x = _FX0 + _FSTEP * j
            hit, course = text_ in mine[j], text_ in want[j]
            good = hit == course
            right_ += good
            if hit:
                parts.append(_rect(x, y, _FW, 12, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                                   pred if good else loss, rx=2))
            else:
                parts.append(_rect(x, y, _FW, 12, "none", ink3, "1 2", rx=2))
            if course:
                parts.append(_rect(x - 2.5, y - 2.5, _FW + 5, 17, "none", ink3, rx=3))
            named.append(w["yes"] if hit else w["no"])
        alt_rows.append(f"{text_}: " + ", ".join(named))
    extra = sorted({_written(v) for g in mine for v in g if v not in TEXTS})
    off = mine != want
    height = _foot(w, parts, y0 + len(TEXTS) * row + 2, right_, off, extra)
    if off:
        key = _which(mine, {"or": _flag_variant(lambda s, c, wi, le: s <= wi or c >= le),
                            "span": _flag_variant(lambda s, c, wi, le: s <= wi),
                            "many": _flag_variant(lambda s, c, wi, le: c >= le),
                            "slow": _flag_variant(lambda s, c, wi, le: s >= wi and c >= le),
                            "strict": _flag_variant(lambda s, c, wi, le: s < wi and c >= le)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, coordinated):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("coordinated", lang, parts, height, off, alt_rows, note)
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


_POSTS = Table(POSTS, "C.POSTS")
_SPANS = Named(SPANS, "C.SPANS")
_COUNTS = Named(COUNTS, "C.COUNTS")


_HEAD = Table(POSTS.head(12), "C.POSTS.head(12)")
_TAIL = Table(POSTS.tail(8), "C.POSTS.tail(8)")
_BY_ACCOUNT = Table(POSTS.sort_values("account"), 'C.POSTS.sort_values("account")')
_EVENING = Table(EVENING, "C.EVENING")


def _sp(fill: str) -> str:
    return f'def span(posts):\n    times = posts.groupby("text")["minute"]\n    return {fill}\n'


_SP_START = _sp("...")
_SP = _sp("times.max() - times.min()")
_SP_FIXED = _sp("times.last() - times.first()")   # almost: right while the posts come in the order of the minute
_SP_MAX = _sp("times.max()")
_SP_FLIP = _sp("times.min() - times.max()")
_SP_COUNT = _sp("times.count()")
_SP_MEAN = _sp("times.mean()")
_SP_PARENS = _sp("times.max - times.min")
_SP_GROUPS = _sp("times")


def _ac(fill: str) -> str:
    return f'def accounts(posts):\n    by_text = posts.groupby("text")["account"]\n    return {fill}\n'


_AC_START = _ac("...")
_AC = _ac("by_text.nunique()")
_AC_FIXED = _ac("by_text.count()")   # almost: right while no account posts a text twice
_AC_SIZE = _ac("by_text.size()")     # the same almost, with size
_AC_ALL = _ac('posts["account"].nunique()')
_AC_UNIQUE = _ac("by_text.unique()")
_AC_PARENS = _ac("by_text.nunique")
_AC_GROUPS = _ac("by_text")


def _co(fill: str) -> str:
    return ("def coordinated(spans, counts, window, least):\n    found = []\n    for text in spans:\n"
            f"        if {fill}:\n            found.append(text)\n    return found\n")


_CO_START = _co("...")
_CO = _co("spans[text] <= window and counts[text] >= least")
_CO_FIXED = _co("spans[text] < window and counts[text] >= least")   # almost: right unless a span is exactly the window
_CO_OR = _co("spans[text] <= window or counts[text] >= least")
_CO_SPAN = _co("spans[text] <= window")
_CO_COUNT = _co("counts[text] >= least")
_CO_SLOW = _co("spans[text] >= window and counts[text] >= least")
_CO_NAME = _co("span[text] <= window and counts[text] >= least")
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
    "span": FunctionBox(
        name="span",
        function="span",
        start=_SP_START,
        solution=_SP,
        visible=[(_POSTS,), (_HEAD,)],
        hidden=[(_EVENING,), (_BY_ACCOUNT,), (_TAIL,)],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=span_picture,
        mistakes=[
            Mistake("max", wrong=_SP_MAX,
                    en="`{call}` gives {got}, and it should give {want}: `times.max()` is the minute of the last post "
                       "of each text, counted from 8 in the morning. How long after the first post was it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `times.max()` is de minuut van de laatste post "
                       "van elke tekst, geteld vanaf 8 uur 's ochtends. Hoe lang na de eerste post kwam de laatste "
                       "post?"),
            Mistake("flip", wrong=_SP_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your spans are below zero, as you take the "
                       "last minute off the first. Which minute comes first in the subtraction?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je tijdspannes zijn negatief, want je haalt de "
                       "laatste minuut van de eerste af. Welke minuut komt vooraan in het verschil?"),
            Mistake("count", wrong=_SP_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: `times.count()` counts the posts of each "
                       "text, not the minutes between the first and the last. Which two minutes do you need?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `times.count()` telt de posts van elke tekst, "
                       "niet de minuten tussen de eerste en de laatste post. Welke twee minuten heb je nodig?"),
            Mistake("mean", wrong=_SP_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: `times.mean()` is the average minute of "
                       "each text, the middle of the day for a text posted all day long. How far apart are the first "
                       "and the last post?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `times.mean()` is de gemiddelde minuut van elke "
                       "tekst, midden op de dag bij een tekst met posts de hele dag door. Hoe ver liggen de eerste en "
                       "de laatste post uit elkaar?"),
            Mistake("parens", error=_type_error("method"),
                    en="With `{call}`, your function stops with a `TypeError`: without parentheses, `times.max` is "
                       "the method itself, and Python cannot subtract one method from another. What do the "
                       "parentheses add?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: zonder haakjes is `times.max` de methode "
                       "zelf, en Python kan geen methode van een methode aftrekken. Wat doen de haakjes?"),
            Mistake("grouped", matches=_grouped,
                    en="`{call}` gives {got}: `groupby` splits the minutes into groups, one per text, but works "
                       "out nothing yet. Which two numbers of each group do you subtract?",
                    nl="`{call}` geeft {got}: `groupby` verdeelt de minuten in groepen, één per tekst, maar rekent "
                       "nog niets uit. Welke twee getallen van elke groep trek je van elkaar af?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the last minute of each text minus the first one.",
                      "nl": "Vervang de `...` door de laatste minuut van elke tekst min de eerste."},
            "arguments": _args_text("posts", {"en": "one table of posts", "nl": "één tabel met posts"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you take the first minute of each "
                            "text off the last one?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Haal je de eerste minuut van elke tekst "
                            "van de laatste af?"},
            "almost": {"en": "Right for the cases the check shows first, where the posts come in the order of the "
                             "minute. But `{call}` gives {got}, and it should give {want}. Does your answer still "
                             "hold when a late post comes in last?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar staan de posts op volgorde "
                             "van de minuut. Alleen geeft `{call}` {got}, en het moet {want} zijn. Klopt je antwoord "
                             "ook als een post te laat binnenkomt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which texts have a span of at most one "
                              "minute?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke teksten hebben een tijdspanne van "
                              "hoogstens een minuut?"},
        },
    ),
    "accounts": FunctionBox(
        name="accounts",
        function="accounts",
        start=_AC_START,
        solution=_AC,
        visible=[(_POSTS,), (_HEAD,)],
        hidden=[(_EVENING,), (_TAIL,), (_BY_ACCOUNT,)],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=accounts_picture,
        mistakes=[
            Mistake("all", wrong=_AC_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you count the different accounts of the "
                       "whole table, one number for all texts. How do you count them for each text?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de verschillende accounts van de hele "
                       "tabel, één getal voor alle teksten. Hoe tel je de accounts per tekst?"),
            Mistake("parens", matches=_method,
                    en="`{call}` gives the method itself: without parentheses, Python does not call it. What do you "
                       "add after `nunique`?",
                    nl="`{call}` geeft de methode zelf: zonder haakjes roept Python de methode niet aan. Wat zet je "
                       "achter `nunique`?"),
            Mistake("grouped", matches=_grouped,
                    en="`{call}` gives {got}: `groupby` splits the accounts into groups, one per text, but counts "
                       "nothing yet. Which method counts the different accounts of each group?",
                    nl="`{call}` geeft {got}: `groupby` verdeelt de accounts in groepen, één per tekst, maar telt nog "
                       "niets. Welke methode telt de verschillende accounts van elke groep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of different accounts of each text.",
                      "nl": "Vervang de `...` door het aantal verschillende accounts van elke tekst."},
            "arguments": _args_text("posts", {"en": "one table of posts", "nl": "één tabel met posts"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count each account once per "
                            "text?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je elk account één keer per tekst?"},
            "almost": {"en": "Right for the cases the check shows first, where no account posts a text twice. But "
                             "`{call}` gives {got}, and it should give {want}. What happens when one account posts "
                             "the same text three times?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar post geen account een "
                             "tekst twee keer. Alleen geeft `{call}` {got}, en het moet {want} zijn. Wat gebeurt er "
                             "als één account dezelfde tekst drie keer post?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which text was posted by the most accounts, "
                              "and was it coordinated?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke tekst kwam van de meeste accounts, "
                              "en was de tekst gecoördineerd?"},
        },
    ),
    "coordinated": FunctionBox(
        name="coordinated",
        function="coordinated",
        start=_CO_START,
        solution=_CO,
        visible=[(_SPANS, _COUNTS, 5, 3), (_SPANS, _COUNTS, 5, 2)],
        hidden=[(_SPANS, _COUNTS, 1, 3), (_SPANS, _COUNTS, 0, 2), (_named({"a": 3, "b": 0}), _named({"a": 4, "b": 4}), 2, 4),
                (_named({"x": 10}), _named({"x": 1}), 60, 1), (_named({}), _named({}), 5, 3)],
        show=_shown,
        first=[_DOTS],
        picture=coordinated_picture,
        mistakes=[
            Mistake("or", wrong=_CO_OR,
                    en="`{call}` gives {got}, and it should give {want}: with `or`, one of the two signs is enough, "
                       "so a text posted by many people all day long counts too. Which word asks for both signs?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `or` is één van de twee tekenen genoeg, "
                       "en zo telt ook een tekst van veel mensen over de hele dag mee. Welk woord vraagt om beide "
                       "tekenen?"),
            Mistake("span", wrong=_CO_SPAN,
                    en="`{call}` gives {got}, and it should give {want}: you look at the span only, so two people "
                       "who post the same words in the same minute count as a network. How many accounts does a "
                       "text need?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt alleen naar de tijdspanne, en zo "
                       "tellen twee mensen met dezelfde woorden in dezelfde minuut als een netwerk. Hoeveel accounts "
                       "heeft een tekst nodig?"),
            Mistake("count", wrong=_CO_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: you look at the number of accounts only, so "
                       "a text that many people post all day long counts too. Within how many minutes did the "
                       "accounts post?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt alleen naar het aantal accounts, en zo "
                       "telt ook een tekst van veel mensen over de hele dag mee. Binnen hoeveel minuten kwamen de "
                       "posts?"),
            Mistake("slow", wrong=_CO_SLOW,
                    en="`{call}` gives {got}, and it should give {want}: `spans[text] >= window` keeps the texts that "
                       "took long, and a network posts fast. Which way does the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `spans[text] >= window` houdt de teksten met "
                       "een lange tijdspanne over, en een netwerk post snel. Welke kant op gaat de vergelijking?"),
            Mistake("name", error=_name_error(("span",)),
                    en="With `{call}`, your function stops with a `NameError`: your function has no name `span`. "
                       "What is the dict of spans called in the `def` line?",
                    nl="Met `{call}` stopt je functie met een `NameError`: je functie kent geen naam `span`. Hoe heet "
                       "de dict met tijdspannes in de `def`-regel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: a span of at most `window`, and at least `least` "
                            "accounts.",
                      "nl": "Vervang de `...` door de voorwaarde: een tijdspanne van hoogstens `window`, en minstens "
                            "`least` accounts."},
            "arguments": _args_text("spans, counts, window, least", {"en": "two dicts and two numbers",
                                                                     "nl": "twee dicts en twee getallen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition ask for a short "
                            "span and for enough accounts, both?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt je voorwaarde om een korte "
                            "tijdspanne en om genoeg accounts, allebei?"},
            "almost": {"en": "Right for the cases the check shows first, where no span is exactly the window. But "
                             "`{call}` gives {got}, and it should give {want}. Does a span of exactly `window` "
                             "minutes count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien: daar is geen tijdspanne precies "
                             "gelijk aan het venster. Alleen geeft `{call}` {got}, en het moet {want} zijn. Telt een "
                             "tijdspanne van precies `window` minuten mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which text has a short span, but too few "
                              "accounts to count?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke tekst heeft een korte tijdspanne, "
                              "maar te weinig accounts om mee te tellen?"},
        },
    ),
}

REQUIRED = ["span", "accounts", "coordinated", "recall"]

CASES = [
    ("span", _SP_START, "empty", None),
    ("span", "", "empty", None),
    ("span", _SP, "correct", None),
    ("span", _sp("-times.min() + times.max()"), "correct", None),
    ("span", _sp('posts.groupby("text")["minute"].max() - times.min()'), "correct", None),
    ("span", _SP_FIXED, "almost", None),
    ("span", _SP_MAX, "wrong", "max"),
    ("span", _SP_FLIP, "wrong", "flip"),
    ("span", _SP_COUNT, "wrong", "count"),
    ("span", _SP_MEAN, "wrong", "mean"),
    ("span", _sp("times.max() + times.min()"), "wrong", None),
    ("span", _SP_PARENS, "error", "parens"),
    ("span", _SP_GROUPS, "wrong", "grouped"),
    ("span", _sp("times.max() - times.min("), "error", None),
    ("span", _SP.replace("def span(posts):", "def span():"), "error", "arguments"),
    ("span", _SP.replace("    return times.max() - times.min()\n", "    answer = times.max() - times.min()\n"),
     "wrong", "no-return"),
    ("span", _SP.replace("    return times.max() - times.min()\n", "    print(times.max() - times.min())\n"),
     "wrong", "prints"),
    ("span", _SP + "    more = ...\n", "wrong", "dots-left"),
    ("span", "x = 1\n", "wrong", "no-function"),
    ("accounts", _AC_START, "empty", None),
    ("accounts", "", "empty", None),
    ("accounts", _AC, "correct", None),
    ("accounts", _ac('posts.groupby("text")["account"].nunique()'), "correct", None),
    ("accounts", _ac('by_text.agg("nunique")'), "correct", None),
    ("accounts", _AC_FIXED, "almost", None),
    ("accounts", _AC_SIZE, "almost", None),
    ("accounts", _AC_ALL, "wrong", "all"),
    ("accounts", _AC_PARENS, "wrong", "parens"),
    ("accounts", _AC_GROUPS, "wrong", "grouped"),
    ("accounts", _ac("by_text.nunique() + 1"), "wrong", None),
    ("accounts", _ac("by_text.nunique("), "error", None),
    ("accounts", _AC.replace("def accounts(posts):", "def accounts():"), "error", "arguments"),
    ("accounts", _AC.replace("    return by_text.nunique()\n", "    answer = by_text.nunique()\n"), "wrong",
     "no-return"),
    ("accounts", _AC.replace("    return by_text.nunique()\n", "    print(by_text.nunique())\n"), "wrong", "prints"),
    ("accounts", _AC + "    more = ...\n", "wrong", "dots-left"),
    ("accounts", "x = 1\n", "wrong", "no-function"),
    ("coordinated", _CO_START, "empty", None),
    ("coordinated", "", "empty", None),
    ("coordinated", _CO, "correct", None),
    ("coordinated", _co("counts[text] >= least and spans[text] <= window"), "correct", None),
    ("coordinated", _co("window >= spans[text] and least <= counts[text]"), "correct", None),
    ("coordinated", _CO_FIXED, "almost", None),
    ("coordinated", _CO_OR, "wrong", "or"),
    ("coordinated", _CO_SPAN, "wrong", "span"),
    ("coordinated", _CO_COUNT, "wrong", "count"),
    ("coordinated", _CO_SLOW, "wrong", "slow"),
    ("coordinated", _co("spans[text] <= window and counts[text] > least"), "wrong", None),
    ("coordinated", _CO_NAME, "error", "name"),
    ("coordinated", _co("spans[text] <= window and counts[text] >= least)"), "error", None),
    ("coordinated", _CO.replace("def coordinated(spans, counts, window, least):", "def coordinated(spans, counts):"),
     "error", "arguments"),
    ("coordinated", _CO.replace("    return found\n", "    answer = found\n"), "wrong", "no-return"),
    ("coordinated", _CO.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("coordinated", _CO + "    more = ...\n", "wrong", "dots-left"),
    ("coordinated", "x = 1\n", "wrong", "no-function"),
]
