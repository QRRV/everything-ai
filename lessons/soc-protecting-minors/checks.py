# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-protecting-minors: through gives the share of the minors that an age check with a limit lets
in; refused gives the share of the adults that the check refuses; and lowest_limit gives the lowest limit at which at
most a given share of the minors gets in.

Sources, read on 4 December 2026.
- Ofcom, Age assurance, updated 27 June 2025,
  https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/age-assurance: under the Online Safety Act,
  user-to-user and search services "take action to address the risks to children on their platform from 25 July 2025.";
  methods that are capable of being highly effective include open banking, photo-ID matching, facial age estimation,
  mobile network operator checks, credit card checks, digital identity services and email-based age estimation; not
  capable are "Self-declaration of age", debit cards and terms in a contract; the criteria are "technically accurate;
  robust; reliable; and fair." Ofcom, 16 January 2025,
  https://www.ofcom.org.uk/online-safety/protecting-children/age-checks-to-protect-children-online: "we have decided not
  to introduce numerical thresholds for highly effective age assurance at this stage".
- Kayee Hanaoka, Mei Ngan, Joyce Yang, George W. Quinn, Austin Hom and Patrick Grother, Face Analysis Technology
  Evaluation: Age Estimation and Verification, NIST IR 8525, May 2024,
  https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8525.pdf, and
  https://www.nist.gov/publications/face-analysis-technology-evaluation-age-estimation-and-verification (29 May 2024):
  six algorithms on about 11 million photos; for people of 18 to 24, the best mean absolute error ran from 2.3 years
  (mugshots) to 3.4 years (photos at a border), depending on the kind of photo; "The MAE values are also generally
  higher in women."; "a Challenge-T policy accepts people with age estimated at or above T"; with Challenge-25, the
  false positive rate for people of 14 to 17 on photos of applications ran, for men, from 0.006 for one algorithm to
  0.248 for another; "Challenge-25 false positive rates increase by an order-of-magnitude as subjects age from 14
  through 20"; "The two tables show the expected tradeoff between protecting young people and inconveniencing older
  subjects."; the report "does not address policy nor recommend AV thresholds".
- WUSF and the Associated Press, 22 May 2025: in the lawsuit on behalf of a 14-year-old in Florida against Character
  Technologies, its developers and Google, U.S. Senior District Judge Anne Conway in Orlando let the case go on, and was
  "not prepared" to hold that the output of the chatbots constitutes speech "at this stage"; Character.AI pointed to its
  "guardrails for children and suicide prevention resources".
- Beatrice Nolan, Fortune, 8 January 2026: "Google and Character.AI have agreed to settle multiple lawsuits filed by
  families"; a "settlement in principle"; families from Colorado, Texas and New York among others; "The first case filed
  against the tech companies concerned a 14-year-old"; "The legal claims included negligence, wrongful death, deceptive
  trade practices, and product liability."; "specific details have not been disclosed, and no admission of liability
  appears in the filings."; "Similar cases are currently ongoing against OpenAI".
- Clare Duffy, CNN, as published by ABC7 Chicago, 27 and 28 August 2025: the parents of a 16-year-old who died by
  suicide sued OpenAI and its chief executive Sam Altman in a superior court in California on 26 August 2025; among
  other things, the lawsuit asks for "requiring OpenAI to implement age verification for all ChatGPT users"; OpenAI:
  "ChatGPT includes safeguards such as directing people to crisis helplines and referring them to real-world resources,"
  and such safeguards "can sometimes become less reliable in long interactions".
- OpenAI, Sam Altman, Teen safety, freedom, and privacy, 16 September 2025,
  https://openai.com/index/teen-safety-freedom-and-privacy/: an age-prediction system "to estimate age based on how
  people use ChatGPT"; "If there is doubt, we’ll play it safe and default to the under-18 experience."; "In some cases
  or countries we may also ask for an ID"; "we know this is a privacy compromise for adults but believe it is a worthy
  tradeoff." OpenAI, Building towards age prediction, 16 September 2025,
  https://openai.com/index/building-towards-age-prediction/: parental controls that link the account of a parent to the
  account of a teen of 13 or older, and let parents "Receive notifications when the system detects their teen is in a
  moment of acute distress."
- Beatrice Nolan, Fortune, 29 October 2025: Character.AI ends open-ended chats for users under 18 by 25 November 2025;
  "The limit initially will be two hours per day and will ramp down in the coming weeks before Nov. 25."; the company is
  launching its own age-assurance system; "The FTC is currently probing seven companies".
- California, Senate Bill 243, Companion chatbots, https://legiscan.com/CA/text/SB243/2025: "Approved by Governor
  October 13, 2025."; a companion chatbot tells the user that it is "artificially generated and not human." when a
  reasonable person could be misled; for a user known to be a minor, a notice "at least every three hours" that "reminds
  the user to take a break" and that the chatbot is not human; a protocol that "refers the user to crisis service
  providers, including a suicide hotline or crisis text line"; "Beginning July 1, 2027, an operator shall annually
  report to the office all of the following:", the Office of Suicide Prevention; a person harmed can sue for the greater
  of the actual damages or "one thousand dollars" per violation, 1,000 dollars. Senator Steve Padilla, 13 October 2025,
  https://sd18.senate.ca.gov/news/first-nation-ai-chatbot-safeguards-signed-law: "The bill becomes law on January 1st,
  2026."; votes of 33 to 3 in the Senate and 59 to 1 in the Assembly. Rebecca Bellan, TechCrunch, 13 October 2025: "SB
  243 will go into effect January 1, 2026".
- The help lines the lesson names: 113 Zelfmoordpreventie in the Netherlands (113, or 0800-0113 free of charge), the
  Zelfmoordlijn in Belgium (1813), and the 988 Suicide and Crisis Lifeline in the United States (988), each open day and
  night.

The twenty people, their real ages and the guesses of the estimator are made up for the lesson, not given by the
sources; the guesses are off by 2.325 years on average, close to the best algorithm of NIST for people of 18 to 24. The
values of the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-protecting-minors"
LANGS = ("en", "nl")
# ======== the course's own functions and the made-up data ================================================================

# Twenty made-up people, each a pair of a real age in years and the age a made-up age estimator guesses from a photo:
# ten minors from 13 to 17 and ten adults from 18 to 30; the guesses are off by about 2.3 years on average
PEOPLE = [[13, 15.5], [14, 13.0], [14, 16.0], [15, 19.0], [15, 16.5], [16, 18.5], [16, 14.5], [17, 22.5], [17, 17.5],
          [17, 19.5], [18, 16.5], [19, 17.0], [19, 21.5], [20, 18.5], [21, 24.0], [22, 19.5], [24, 26.5], [25, 22.0],
          [28, 27.0], [30, 33.5]]
# The limits the lesson tries: a person whose guessed age is at or above the limit gets in
LIMITS = [18, 19, 20, 21, 22, 23, 24, 25]
ADULT = 18   # the age from which a person counts as an adult
# The sources of the lesson: NIST IR 8525 (2024), California SB 243 (2025), OpenAI and Character.AI (2025)
NIST_ALGORITHMS, NIST_PHOTOS = 6, 11_000_000       # algorithms tested; photos, about
NIST_MAE = (2.3, 3.4)                              # years: the best mean absolute error for ages 18 to 24, by dataset
NIST_VISA = (4.3, 3.1)                             # years: the best mean absolute error on visa photos, 2014 and 2024
NIST_CHALLENGE = (25, 0.006, 0.248)                # a challenge age of 25: the lowest and highest share of boys from 14
                                                   # to 17 let through, by algorithm
SB243_HOURS, SB243_DAMAGES, SB243_REPORTS = 3, 1_000, 2027   # hours between reminders; dollars per violation; reports
CHARACTER_HOURS = 2      # hours a day for users under 18 until open-ended chat ended on 25 November 2025
FTC_COMPANIES = 7        # companies the American Federal Trade Commission is looking into
SUIT_AGES = (14, 16)     # the ages of the teenagers in the first lawsuits against Character.AI and against OpenAI


def through(people, limit):
    minors = [guess for age, guess in people if age < 18]
    passed = [guess for guess in minors if guess >= limit]
    return len(passed) / len(minors)


def refused(people, limit):
    adults = [guess for age, guess in people if age >= 18]
    wrong = [guess for guess in adults if guess < limit]
    return len(wrong) / len(adults)


def lowest_limit(people, limits, most):
    for limit in sorted(limits):
        if through(people, limit) <= most:
            return limit
    return None


def _mean(values) -> float:
    return sum(values) / len(values)


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "through": [through(PEOPLE, limit) for limit in LIMITS],      # 0.4, 0.3, 0.1, 0.1, 0.1, 0.0, 0.0, 0.0
        "refused": [refused(PEOPLE, limit) for limit in LIMITS],      # 0.2, 0.3, 0.4, 0.4, 0.5, 0.6, 0.6, 0.7
        "lowest": {most: lowest_limit(PEOPLE, LIMITS, most) for most in (0.3, 0.1, 0.0)},   # 19, 20, 23
        "error": round(_mean([abs(guess - age) for age, guess in PEOPLE]), 3),             # 2.325 years
        "minors": len([p for p in PEOPLE if p[0] < ADULT]),                                # 10
        "too_old": max(guess - age for age, guess in PEOPLE if age < ADULT),               # 5.5: the 17-year-old
        "too_young": max(age - guess for age, guess in PEOPLE if age >= ADULT),            # 3.0: the 25-year-old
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
        "title": "An age check makes two kinds of mistakes",
        "columns": ("the check stops", "the check lets in"),
        "rows": (("minor", "under 18"), ("adult", "18 or older")),
        "cells": ((("right", ""), ("a minor gets in", "false positive")),
                  (("an adult is refused", "false negative"), ("right", ""))),
        "note": "A higher limit moves people from the right column to the left one.",
        "timeline": "Lawsuits, age checks and laws, 2025 to 2026",
        "events": (("May 2025", "Florida: a judge lets a lawsuit go on"),
                   ("Jul 2025", "UK: age checks under the Online Safety Act"),
                   ("Aug 2025", "Parents of a 16-year-old sue OpenAI"),
                   ("Sep 2025", "OpenAI: age prediction, parental controls"),
                   ("Oct 2025", "California signs SB 243 on companion chatbots"),
                   ("Nov 2025", "Character.AI ends open-ended chat for minors"),
                   ("Jan 2026", "SB 243 in force; Character.AI and Google settle")),
        "source": ("Ofcom 2025, NIST IR 8525 (2024), WUSF 2025, CNN 2025,",
                   "OpenAI 2025, Fortune 2025 and 2026, SB 243 (2025)."),
        "alt": "An age check makes two kinds of mistakes. A grid with minors under 18 and adults of 18 or older as "
               "rows, and the check stopping them or letting them in as columns: a minor who is stopped and an adult "
               "who gets in are right; a minor who gets in is a false positive, and an adult who is refused is a "
               "false negative. A higher limit moves people from the right column to the left one. Under it a "
               "timeline: in May 2025 a judge in Florida lets a lawsuit go on; in July 2025 age checks start in the "
               "UK under the Online Safety Act; in August 2025 the parents of a 16-year-old sue OpenAI; in September "
               "2025 OpenAI announces age prediction and parental controls; in October 2025 California signs SB 243 "
               "on companion chatbots; in November 2025 Character.AI ends open-ended chat for minors; and in January "
               "2026 SB 243 is in force, and Character.AI and Google agree to settle lawsuits.",
    },
    "nl": {
        "title": "Een leeftijdscontrole maakt twee soorten fouten",
        "columns": ("controle houdt tegen", "controle laat door"),
        "rows": (("minderjarig", "onder 18"), ("volwassen", "18 of ouder")),
        "cells": ((("goed", ""), ("minderjarige erdoor", "false positive")),
                  (("volwassene geweigerd", "false negative"), ("goed", ""))),
        "note": "Een hogere grens verschuift mensen van de rechterkolom naar de linker.",
        "timeline": "Rechtszaken, leeftijdscontroles en wetten, 2025 tot 2026",
        "events": (("mei 2025", "Florida: rechter laat een rechtszaak doorgaan"),
                   ("jul 2025", "VK: leeftijdscontroles onder de Online Safety Act"),
                   ("aug 2025", "Ouders van een 16-jarige klagen OpenAI aan"),
                   ("sep 2025", "OpenAI: leeftijdsschatting, ouderlijk toezicht"),
                   ("okt 2025", "Californië ondertekent SB 243 over AI companions"),
                   ("nov 2025", "Character.AI stopt vrije chats voor minderjarigen"),
                   ("jan 2026", "SB 243 geldt; Character.AI en Google schikken")),
        "source": ("Ofcom 2025, NIST IR 8525 (2024), WUSF 2025, CNN 2025,",
                   "OpenAI 2025, Fortune 2025 en 2026, SB 243 (2025)."),
        "alt": "Een leeftijdscontrole maakt twee soorten fouten. Een raster met minderjarigen onder 18 en volwassenen "
               "van 18 of ouder als rijen, en de controle als kolommen, met tegenhouden of doorlaten: een "
               "tegengehouden minderjarige en een doorgelaten volwassene zijn goed; een minderjarige erdoor is een "
               "false positive, en een geweigerde volwassene een false negative. Een hogere grens verschuift mensen "
               "van de rechterkolom naar de linker. Daaronder een tijdlijn: in mei 2025 laat een rechter in Florida "
               "een rechtszaak doorgaan; in juli 2025 beginnen leeftijdscontroles in het VK onder de Online Safety "
               "Act; in augustus 2025 klagen de ouders van een 16-jarige OpenAI aan; in september 2025 kondigt OpenAI "
               "leeftijdsschatting en ouderlijk toezicht aan; in oktober 2025 ondertekent Californië SB 243 over AI "
               "companions; in november 2025 stopt Character.AI met vrije chats voor minderjarigen; en in januari "
               "2026 geldt SB 243, en komen Character.AI en Google tot een schikking.",
    },
}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def idea_picture(lang) -> str:
    """The four outcomes of an age check, with its two mistakes, and a timeline of lawsuits, age checks and laws, from
    2025 to 2026."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700)]
    for j, column in enumerate(w["columns"]):
        parts.append(_t(151 + j * 116, 32, column, 8.5, 700, ink2, "middle"))
    for i, ((row, sub), cells) in enumerate(zip(w["rows"], w["cells"])):
        y = 38 + i * 34
        parts += [_t(8, y + 13, row, 8.5, 700, ink), _t(8, y + 24, sub, 8, 500, ink3)]
        for j, (top, bottom) in enumerate(cells):
            x = 96 + j * 116
            mistake = bool(bottom)
            fill, edge = ("var(--ea-inset)", ink2) if mistake else ("none", ink3)
            parts.append(_rect(x, y, 110, 30, fill, edge, rx=4))
            if mistake:
                parts += [_t(x + 55, y + 13, top, 8.5, 500, ink, "middle"),
                          _t(x + 55, y + 24, bottom, 8, 500, ink2, "middle")]
            else:
                parts.append(_t(x + 55, y + 18.5, top, 8.5, 500, ink2, "middle"))
    parts += [_t(8, 120, w["note"], 8.5, 500, ink2), _line(8, 128, 322, 128, ink3, 0.6),
              _t(8, 144, w["timeline"], 8.5, 700, ink2)]
    first = 158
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
        "yours": {"through": "your through", "refused": "your refused", "lowest_limit": "your lowest_limit"},
        "alt": {"through": "Twenty made-up people as marks on a line of guessed ages, ten minors and ten adults, and "
                           "the share of minors let in at four limits as your through gives it: {rows}.",
                "refused": "Twenty made-up people as marks on a line of guessed ages, ten minors and ten adults, and "
                           "the share of adults refused at four limits as your refused gives it: {rows}.",
                "lowest_limit": "The share of minors let in and of adults refused at the limits from 18 to 25, and "
                                "the lowest limit for three rules as your lowest_limit gives it: {rows}."},
        "through": {
            "title": "Your through, at four limits",
            "intro": "A made-up age estimator guessed the age of twenty people from a photo. Each mark is a "
                     "person at the guessed age; a person gets in at a guess at or above the limit. Under it: the "
                     "share of the ten minors let in, as your `through` and the course give it.",
            "none": "No picture yet: once your function gives a number for a limit, the values appear here.",
            "right": "Right: at a limit of 18, four of the ten minors get in, at 20 one, and from 23 none. The "
                     "17-year-old whose guess is 22.5 gets in up to a limit of 22. What happens to the adults at "
                     "those limits?",
            "guess": "Your values are all 0.00: you pick the minors by their guess, and a guess under 18 never "
                     "reaches the limit. Which number says how old a person really is?",
            "eighteen": "Your values are too low: the 18-year-old counts as a minor in your list. Is someone of 18 a "
                        "minor?",
            "adults": "Your values are the share of adults let in, not of minors. Which people should `minors` "
                      "hold?",
            "off": "Some values differ from the course's. Does `minors` hold the guesses of the people under 18?",
            "elsewhere": "Right for these people, but not for every case of the check. Does your function look at "
                         "the list it gets, and at every minor, however young?",
            "row_minors": "minors",
            "row_adults": "adults",
            "axis": "guessed age",
            "limit": "limit {n}",
            "head": "minors let in",
            "mine": "yours",
            "course": "course",
            "rule": "Filled: the ten minors; open: the ten adults.",
            "count": "{n} of 4 limits right",
        },
        "refused": {
            "title": "Your refused, at four limits",
            "intro": "The same twenty made-up people. An adult whose guess is below the limit is refused, or "
                     "has to show an ID. Under it: the share of the ten adults refused, as your `refused` and the "
                     "course give it.",
            "none": "No picture yet: once your function gives a number for a limit, the values appear here.",
            "right": "Right: at a limit of 18, two of the ten adults are refused, at 22 five, and at 25 seven. The "
                     "same limits that keep minors out turn adults away. Which mistake weighs more for you?",
            "let": "Your values are the share of adults let in, not of adults refused. Which adults does the check "
                   "stop?",
            "eighteen": "Your values stay at 0.20: you compare with 18, not with the limit. Which name holds the "
                        "limit?",
            "everyone": "Your values are too high, some above 1: the minors who are stopped count too. Which list "
                        "holds only the adults?",
            "edge": "Your value at 22 is too high: the adult whose guess is exactly 22.0 counts as refused, and a "
                    "guess at the limit gets in. Which comparison leaves that guess out?",
            "off": "Some values differ from the course's. Does `wrong` hold the guesses in `adults` below `limit`?",
            "elsewhere": "Right for these people, but not for every case of the check. Does your function look at "
                         "the list it gets?",
            "row_minors": "minors",
            "row_adults": "adults",
            "axis": "guessed age",
            "limit": "limit {n}",
            "head": "adults refused",
            "mine": "yours",
            "course": "course",
            "rule": "Filled: the ten minors; open: the ten adults.",
            "count": "{n} of 4 limits right",
        },
        "lowest_limit": {
            "title": "Your lowest_limit, for three rules",
            "intro": "The two lines show the share of the ten minors let in and of the ten adults refused, at each "
                     "limit from 18 to 25. Under them: three rules for how many minors may get in, and the lowest "
                     "limit that keeps to each rule, as your `lowest_limit` and the course give it.",
            "none": "No picture yet: once your function gives a limit for a rule, the values appear here.",
            "right": "Right: for at most 0.20 of the minors, and for 0.10, the limit is 20; for none at all, it is "
                     "23, where 6 of the 10 adults are refused. What would you ask of an age check?",
            "flip": "Your limits are too low: you stop at the first limit that lets too many minors in. Which way "
                    "should the comparison go?",
            "other": "Your limits follow the adults refused, the other mistake of the check. Which share does the "
                     "rule limit?",
            "exact": "Your function finds a limit only when the share is exactly the rule. Does a smaller share "
                     "not keep to the rule too?",
            "strict": "Your limits are one step too high: a limit whose share is exactly the rule does not count "
                      "for you. Does at most 0.10 include 0.10?",
            "off": "Some values differ from the course's. Do you test whether `through(people, limit)` is at most "
                   "`most`?",
            "elsewhere": "Right for these rules, but not for every case of the check. Does your function look at "
                         "the people and the limits it gets?",
            "line_in": "minors let in",
            "line_out": "adults refused",
            "axis": "limit",
            "most": "at most {p} in",
            "mine": "yours",
            "course": "course",
            "rule": "Thick line: minors let in; thin line: adults refused.",
            "count": "{n} of 3 rules right",
        },
    },
    "nl": {
        "yours": {"through": "jouw through", "refused": "jouw refused", "lowest_limit": "jouw lowest_limit"},
        "alt": {"through": "Twintig verzonnen mensen als tekens op een lijn van geschatte leeftijden, tien "
                           "minderjarigen en tien volwassenen, en het deel minderjarigen erdoor bij vier grenzen "
                           "volgens jouw through: {rows}.",
                "refused": "Twintig verzonnen mensen als tekens op een lijn van geschatte leeftijden, tien "
                           "minderjarigen en tien volwassenen, en het deel geweigerde volwassenen bij vier grenzen "
                           "volgens jouw refused: {rows}.",
                "lowest_limit": "Het deel minderjarigen erdoor en het deel geweigerde volwassenen bij de grenzen van "
                                "18 tot 25, en de laagste grens voor drie regels volgens jouw lowest_limit: {rows}."},
        "through": {
            "title": "Jouw through, bij vier grenzen",
            "intro": "Een verzonnen leeftijdsschatter schatte de leeftijd van twintig mensen aan de hand van een "
                     "foto. Elk teken is een persoon op de geschatte leeftijd; een persoon komt erdoor bij een "
                     "schatting op of boven de grens. Daaronder het deel van de tien minderjarigen erdoor, volgens "
                     "jouw `through` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een grens, verschijnen hier de "
                    "waarden.",
            "right": "Goed: bij een grens van 18 komen vier van de tien minderjarigen erdoor, bij 20 één, en vanaf "
                     "23 geen enkele. De persoon van 17 met een schatting van 22,5 komt erdoor tot een grens van 22. "
                     "Wat gebeurt er bij deze grenzen met de volwassenen?",
            "guess": "Je waarden zijn allemaal 0,00: je kiest de minderjarigen op de schatting, en een schatting "
                     "onder de 18 haalt de grens nooit. Welk getal zegt hoe oud een persoon echt is?",
            "eighteen": "Je waarden zijn te klein: de persoon van 18 telt in je lijst als minderjarige. Is iemand van "
                        "18 minderjarig?",
            "adults": "Je waarden zijn het deel volwassenen erdoor, niet het deel minderjarigen. Welke mensen horen "
                      "in `minors`?",
            "off": "Een paar waarden wijken af van de course. Bevat `minors` de schattingen van de mensen onder de "
                   "18?",
            "elsewhere": "Goed voor deze mensen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "meegegeven lijst, en naar elke minderjarige, hoe jong ook?",
            "row_minors": "minderjarig",
            "row_adults": "volwassen",
            "axis": "geschatte leeftijd",
            "limit": "grens {n}",
            "head": "minderjarigen erdoor",
            "mine": "jouw",
            "course": "course",
            "rule": "Gevuld: de tien minderjarigen; open: de tien volwassenen.",
            "count": "{n} van 4 grenzen goed",
        },
        "refused": {
            "title": "Jouw refused, bij vier grenzen",
            "intro": "Dezelfde twintig verzonnen mensen. Een volwassene met een schatting onder de grens wordt "
                     "geweigerd, of moet een identiteitsbewijs laten zien. Daaronder het deel van de tien "
                     "volwassenen met een weigering, volgens jouw `refused` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een grens, verschijnen hier de "
                    "waarden.",
            "right": "Goed: bij een grens van 18 worden twee van de tien volwassenen geweigerd, bij 22 vijf, en bij "
                     "25 zeven. Dezelfde grenzen tegen minderjarigen houden ook volwassenen tegen. Welke fout weegt "
                     "voor jou zwaarder?",
            "let": "Je waarden zijn het deel volwassenen erdoor, niet het deel geweigerde volwassenen. Welke "
                   "volwassenen houdt de check tegen?",
            "eighteen": "Je waarden blijven op 0,20: je vergelijkt met 18, niet met de grens. Welke naam bevat de "
                        "grens?",
            "everyone": "Je waarden zijn te hoog, soms boven 1: de tegengehouden minderjarigen tellen ook mee. Welke "
                        "lijst bevat alleen de volwassenen?",
            "edge": "Je waarde bij 22 is te hoog: de volwassene met een schatting van precies 22,0 telt als "
                    "geweigerd, en een schatting op de grens komt erdoor. Welke vergelijking laat deze schatting "
                    "weg?",
            "off": "Een paar waarden wijken af van de course. Bevat `wrong` de schattingen in `adults` onder "
                   "`limit`?",
            "elsewhere": "Goed voor deze mensen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "meegegeven lijst?",
            "row_minors": "minderjarig",
            "row_adults": "volwassen",
            "axis": "geschatte leeftijd",
            "limit": "grens {n}",
            "head": "volwassenen geweigerd",
            "mine": "jouw",
            "course": "course",
            "rule": "Gevuld: de tien minderjarigen; open: de tien volwassenen.",
            "count": "{n} van 4 grenzen goed",
        },
        "lowest_limit": {
            "title": "Jouw lowest_limit, voor drie regels",
            "intro": "De twee lijnen tonen het deel van de tien minderjarigen erdoor en het deel van de tien "
                     "volwassenen met een weigering, bij elke grens van 18 tot 25. Daaronder drie regels voor het "
                     "aantal minderjarigen erdoor, en de laagste grens volgens elke regel, volgens jouw "
                     "`lowest_limit` en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie een grens geeft voor een regel, verschijnen hier de "
                    "waarden.",
            "right": "Goed: voor hoogstens 0,20 van de minderjarigen, en voor 0,10, is de grens 20; voor geen "
                     "enkele minderjarige is de grens 23, en daar worden 6 van de 10 volwassenen geweigerd. Wat zou "
                     "jij van een leeftijdscontrole vragen?",
            "flip": "Je grenzen zijn te klein: je stopt bij de eerste grens met te veel minderjarigen erdoor. Welke "
                    "kant op hoort de vergelijking?",
            "other": "Je grenzen volgen de geweigerde volwassenen, de andere fout van de check. Welk deel begrenst "
                     "de regel?",
            "exact": "Je functie vindt alleen een grens bij een deel van precies de regel. Past een kleiner deel "
                     "niet ook binnen de regel?",
            "strict": "Je grenzen liggen een stap te hoog: een grens met een deel van precies de regel telt bij jou "
                      "niet. Valt 0,10 binnen hoogstens 0,10?",
            "off": "Een paar waarden wijken af van de course. Test je of `through(people, limit)` hoogstens `most` "
                   "is?",
            "elsewhere": "Goed voor deze regels, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "meegegeven mensen en grenzen?",
            "line_in": "minderjarigen erdoor",
            "line_out": "volwassenen geweigerd",
            "axis": "grens",
            "most": "hoogstens {p} erdoor",
            "mine": "jouw",
            "course": "course",
            "rule": "Dikke lijn: minderjarigen erdoor; dunne lijn: volwassenen geweigerd.",
            "count": "{n} van 3 regels goed",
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
    names = {"through": through, "refused": refused}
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


def _age_x(guess: float) -> float:
    """Where a guessed age from 12 to 34 sits on the line of the pictures of through and refused."""
    return 62 + (guess - 12) * 11.5


def _strip(w, limits) -> list:
    """The twenty made-up people as marks at their guessed age, the minors filled and the adults open, with the
    limits of the rows below as thin lines."""
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_t(8, 49, w["row_minors"], 8.5, 500, ink), _t(8, 65, w["row_adults"], 8.5, 500, ink)]
    for limit in limits:
        parts += [_line(_age_x(limit), 37, _age_x(limit), 74, ink3, 0.6), _t(_age_x(limit), 33, str(limit), 8, 500,
                                                                             ink2, "middle")]
    for age, guess in PEOPLE:
        minor = age < ADULT
        parts.append(_rect(_age_x(guess) - 2.5, (43 if minor else 59) + 0.5, 5, 5, ink2 if minor else "none", ink2,
                           rx=1))
    parts += [_line(_age_x(12), 76, _age_x(34), 76, ink3, 0.8)]
    parts += [_t(_age_x(a), 86, str(a), 8, 500, ink3, "middle") for a in (15, 20, 25, 30)]
    parts.append(_t(8, 86, w["axis"], 8, 500, ink3))
    return parts


def _share_rows(seen, name: str, course, limits) -> tuple:
    """The rows under the picture of through or refused: for each limit, the course's share as a bar, the learner's
    value and the course's value."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang][name]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(PEOPLE), limit) for limit in limits]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return None, w, fn, got
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = _strip(w, limits) + [_t(8, 106, w["head"], 8, 500, ink3), _t(256, 106, w["mine"], 8, 500, ink3, "middle"),
                                 _t(322, 106, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (limit, v) in enumerate(zip(limits, got)):
        y = 112 + i * 16
        want = course(PEOPLE, limit)
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["limit"].format(n=limit)
        parts += [_t(8, y + 8.5, label, 8.5, 500, ink), _rect(70, y + 2, 120, 7, "none", ink3, rx=1),
                  _rect(70, y + 2, max(120 * want, 0.6), 7, ink3, rx=1)]
        parts += _number_cell(236, y, _decimal(v, lang), good, 40.0)
        parts.append(_t(322, y + 8.5, _num(want, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_decimal(v, lang)}")
    y = 112 + len(limits) * 16 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(limits)
    height = _foot(w, parts, y + 14, right_, off)
    return parts, w, fn, (got, off, height, alt_rows)


THROUGH_LIMITS = (18, 20, 23, 25)
REFUSED_LIMITS = (18, 20, 22, 25)


def through_picture(seen) -> str:
    """The twenty made-up people at their guessed ages, and for four limits the share of minors let in, the learner's
    blue where it is the course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    parts, w, fn, more = _share_rows(seen, "through", through, THROUGH_LIMITS)
    if parts is None:
        return _none(w)
    got, off, height, alt_rows = more
    if off:
        key = _pick(got, {k: [_variant(code, "through")(copy.deepcopy(PEOPLE), limit) for limit in THROUGH_LIMITS]
                          for k, code in (("guess", _TH_GUESS), ("eighteen", _TH_EIGHTEEN), ("adults", _TH_ADULTS))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, through):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("through", lang, parts, height, off, alt_rows, note_)


def refused_picture(seen) -> str:
    """The twenty made-up people at their guessed ages, and for four limits the share of adults refused, the learner's
    blue where it is the course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    parts, w, fn, more = _share_rows(seen, "refused", refused, REFUSED_LIMITS)
    if parts is None:
        return _none(w)
    got, off, height, alt_rows = more
    if off:
        key = _pick(got, {k: [_variant(code, "refused")(copy.deepcopy(PEOPLE), limit) for limit in REFUSED_LIMITS]
                          for k, code in (("let", _RE_LET), ("eighteen", _RE_EIGHTEEN), ("everyone", _RE_EVERYONE),
                                          ("edge", _RE_EDGE))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, refused):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("refused", lang, parts, height, off, alt_rows, note_)


RULES = (0.2, 0.1, 0.0)


def _limit_x(limit: float) -> float:
    return 64 + (limit - 18) * 21


def _share_y(share: float) -> float:
    return 112 - share * 80


def lowest_limit_picture(seen) -> str:
    """The share of minors let in and of adults refused at each limit from 18 to 25, and for three rules the lowest
    limit, the learner's blue where it is the course's and purple and dashed where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["lowest_limit"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(PEOPLE), copy.deepcopy(LIMITS), most) for most in RULES]) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts = [_line(_limit_x(18), _share_y(0), _limit_x(25), _share_y(0), ink3, 0.8)]
    for share in (0.5, 1.0):
        parts += [_line(_limit_x(18), _share_y(share), _limit_x(25), _share_y(share), "var(--ea-line)", 0.6),
                  _t(_limit_x(18) - 6, _share_y(share) + 3, _num(share, 1, lang), 8, 500, ink3, "end")]
    parts.append(_t(_limit_x(18) - 6, _share_y(0) + 3, "0", 8, 500, ink3, "end"))
    for course, width, color in ((through, 2.0, ink2), (refused, 1.0, ink3)):
        values = [course(PEOPLE, limit) for limit in LIMITS]
        for (a, va), (b, vb) in zip(zip(LIMITS, values), zip(LIMITS[1:], values[1:])):
            parts.append(_line(_limit_x(a), _share_y(va), _limit_x(b), _share_y(vb), color, width))
        parts += [_rect(_limit_x(limit) - 2, _share_y(v) - 2, 4, 4, color, rx=1) for limit, v in zip(LIMITS, values)]
    parts += [_t(_limit_x(25) + 6, _share_y(through(PEOPLE, 25)) + 3, w["line_in"], 8, 500, ink2),
              _t(_limit_x(25) + 6, _share_y(refused(PEOPLE, 25)) + 3, w["line_out"], 8, 500, ink3)]
    parts += [_t(_limit_x(limit), 124, str(limit), 8, 500, ink3, "middle") for limit in LIMITS]
    parts.append(_t(_limit_x(25) + 14, 124, w["axis"], 8, 500, ink3))
    parts += [_t(256, 152, w["mine"], 8, 500, ink3, "middle"), _t(322, 152, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (most, v) in enumerate(zip(RULES, got)):
        y = 158 + i * 16
        want = lowest_limit(PEOPLE, LIMITS, most)
        good = _number(v) and _same_values(v, want)
        right_ += good
        label = w["most"].format(p=_num(most, 2, lang))
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink))
        parts += _number_cell(236, y, _cut(_written(_plain_value(v)), 6), good, 40.0)
        parts.append(_t(322, y + 8.5, str(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {_written(_plain_value(v))}")
    y = 158 + len(RULES) * 16 + 4
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(RULES)
    height = _foot(w, parts, y + 14, right_, off)
    if off:
        key = _pick(got, {k: [_variant(code, "lowest_limit")(copy.deepcopy(PEOPLE), copy.deepcopy(LIMITS), most)
                              for most in RULES]
                          for k, code in (("flip", _LO_FLIP), ("other", _LO_OTHER), ("exact", _LO_EXACT),
                                          ("strict", _LO_STRICT))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, lowest_limit):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("lowest_limit", lang, parts, height, off, alt_rows, note_)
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
def _th(fill: str) -> str:
    return (f"def through(people, limit):\n    minors = [{fill}]\n"
            "    passed = [guess for guess in minors if guess >= limit]\n    return len(passed) / len(minors)\n")


_TH_START = _th("...")
_TH = _th("guess for age, guess in people if age < 18")
_TH_GUESS = _th("guess for age, guess in people if guess < 18")    # the guess decides who is a minor
_TH_EIGHTEEN = _th("guess for age, guess in people if age <= 18")  # an 18-year-old counted as a minor
_TH_ADULTS = _th("guess for age, guess in people if age >= 18")    # the adults let in
_TH_TEENS = _th("guess for age, guess in people if age in range(13, 18)")   # almost: a child under 13 left out


def _re(fill: str) -> str:
    return ("def refused(people, limit):\n    adults = [guess for age, guess in people if age >= 18]\n"
            f"    wrong = [{fill}]\n    return len(wrong) / len(adults)\n")


_RE_START = _re("...")
_RE = _re("guess for guess in adults if guess < limit")
_RE_LET = _re("guess for guess in adults if guess >= limit")      # the adults let in
_RE_EIGHTEEN = _re("guess for guess in adults if guess < 18")     # 18 in place of the limit
_RE_EVERYONE = _re("guess for age, guess in people if guess < limit")   # the minors stopped count too
_RE_EDGE = _re("guess for guess in adults if guess <= limit")     # almost: a guess right at the limit is refused


def _lo(fill: str) -> str:
    return (f"def lowest_limit(people, limits, most):\n    for limit in sorted(limits):\n        if {fill}:\n"
            "            return limit\n    return None\n")


_LO_START = _lo("...")
_LO = _lo("through(people, limit) <= most")
_LO_FLIP = _lo("through(people, limit) >= most")       # the lowest limit that lets too many minors in
_LO_OTHER = _lo("refused(people, limit) <= most")      # the other mistake: the adults refused
_LO_EXACT = _lo("through(people, limit) == most")      # exactly the share, not at most
_LO_STRICT = _lo("through(people, limit) < most")      # almost: a share right at most does not count


def _named(value) -> Named:
    """A list made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_PEOPLE = Named(PEOPLE, "C.PEOPLE")
_LIMITS = Named(LIMITS, "C.LIMITS")
_TH_HIDDEN = [(_PEOPLE, 21), (_PEOPLE, 25), (_PEOPLE, 20), (_named([[12, 18.5], [15, 16.0], [30, 31.0]]), 18),
              (_named([[17, 18.0], [18, 18.0], [16, 15.0]]), 18),
              (_named([[10, 12.0], [14, 19.0], [16, 21.5], [45, 40.0]]), 19), (_named([[16, 17.5], [20, 22.0]]), 17.5)]
_RE_HIDDEN = [(_PEOPLE, 18), (_PEOPLE, 22), (_PEOPLE, 25), (_named([[18, 18.0], [40, 39.5]]), 18),
              (_named([[20, 17.0]]), 18), (_named([[16, 15.0], [22, 23.5], [35, 30.0]]), 25), (_PEOPLE, 30)]
_LO_HIDDEN = [(_PEOPLE, _LIMITS, 0.1), (_PEOPLE, _LIMITS, 0.4), (_PEOPLE, _LIMITS, 0.3),
              (_PEOPLE, _named([18, 19]), 0.05),
              (_named([[15, 17.0], [16, 19.5], [30, 28.0]]), _named([20, 16, 18]), 0.5),
              (_PEOPLE, _named([24, 21]), 0.15), (_named([[17, 26.0], [40, 35.0]]), _named([18, 25, 30]), 0.5)]

EXERCISES = {
    "through": FunctionBox(
        name="through",
        function="through",
        start=_TH_START,
        solution=_TH,
        visible=[(_PEOPLE, 18), (_named([[16, 19.0], [17, 15.5], [25, 17.0]]), 18)],
        hidden=_TH_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=through_picture,
        mistakes=[
            Mistake("guess", wrong=_TH_GUESS,
                    en="`{call}` gives {got}, and it should give {want}: you pick the minors by their guessed age, "
                       "so a minor who looks older is missing from the list. Which number says how old a person "
                       "really is?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kiest de minderjarigen op de geschatte "
                       "leeftijd, en zo ontbreekt een minderjarige met een ouder uiterlijk in de lijst. Welk getal "
                       "zegt hoe oud een persoon echt is?"),
            Mistake("eighteen", wrong=_TH_EIGHTEEN,
                    en="`{call}` gives {got}, and it should give {want}: with `<=`, an 18-year-old counts as a minor. "
                       "Is someone of 18 a minor?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `<=` telt iemand van 18 als minderjarige. "
                       "Is iemand van 18 minderjarig?"),
            Mistake("adults", wrong=_TH_ADULTS,
                    en="`{call}` gives {got}, and it should give {want}: you keep the adults, so you count the "
                       "adults who get in. Which people should `minors` hold?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de volwassenen over, en zo tel je de "
                       "volwassenen met toegang. Welke mensen horen in `minors`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the guesses of the people in `people` whose real age is under 18.",
                      "nl": "Vervang de `...` door de schattingen van de mensen in `people` met een echte leeftijd "
                            "onder de 18."},
            "arguments": _args_text("people, limit", {"en": "a list of people and a limit",
                                                      "nl": "een lijst mensen en een grens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `minors` hold the guess of each "
                            "person whose `age` is under 18?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `minors` de schatting van elke "
                            "persoon met een `age` onder de 18?"},
            "almost": {"en": "Right for the cases the check shows first, where every minor is 13 or older. But "
                             "`{call}` gives {got}, and it should give {want}. Is a child of 12 a minor too?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin elke minderjarige 13 of ouder is. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Is een kind van 12 ook "
                             "minderjarig?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: at a limit of 18, four of the ten minors get "
                              "in, and only at 23 does none. What does a higher limit cost?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij een grens van 18 komen vier van de "
                              "tien minderjarigen erdoor, en pas bij 23 geen enkele. Wat kost een hogere grens?"},
        },
    ),
    "refused": FunctionBox(
        name="refused",
        function="refused",
        start=_RE_START,
        solution=_RE,
        visible=[(_PEOPLE, 20), (_named([[30, 26.0], [19, 21.0], [15, 17.0]]), 25)],
        hidden=_RE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=refused_picture,
        mistakes=[
            Mistake("let", wrong=_RE_LET,
                    en="`{call}` gives {got}, and it should give {want}: you keep the adults whose guess is at or "
                       "above the limit, and those get in. Which adults does the check stop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de volwassenen over met een "
                       "schatting op of boven de grens, en zulke volwassenen komen erdoor. Welke volwassenen houdt "
                       "de check tegen?"),
            Mistake("eighteen", wrong=_RE_EIGHTEEN,
                    en="`{call}` gives {got}, and it should give {want}: you compare with 18, and the limit can be "
                       "higher. Which name holds the limit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt met 18, en de grens kan hoger "
                       "liggen. Welke naam bevat de grens?"),
            Mistake("everyone", wrong=_RE_EVERYONE,
                    en="`{call}` gives {got}, and it should give {want}: you go through everyone, so the minors who "
                       "are stopped count too, and the share can grow above 1. Which list holds only the adults?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gaat door iedereen heen, en zo tellen de "
                       "tegengehouden minderjarigen ook mee, en kan het deel boven 1 uitkomen. Welke lijst bevat "
                       "alleen de volwassenen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the guesses in `adults` that are below `limit`.",
                      "nl": "Vervang de `...` door de schattingen in `adults` onder `limit`."},
            "arguments": _args_text("people, limit", {"en": "a list of people and a limit",
                                                      "nl": "een lijst mensen en een grens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you keep the guesses in `adults` "
                            "that are below `limit`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Hou je de schattingen in `adults` onder "
                            "`limit` over?"},
            "almost": {"en": "Right for the cases the check shows first, where no guess lands right on the limit. "
                             "But `{call}` gives {got}, and it should give {want}. Does a guess right at the limit get "
                             "in?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin geen schatting precies op de grens "
                             "valt. Alleen geeft `{call}` {got}, en het moet {want} zijn. Komt een schatting precies "
                             "op de grens erdoor?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the higher the limit, the more adults are "
                              "refused, up to 7 of 10 at 25. Which limit would you pick?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe hoger de grens, hoe meer volwassenen "
                              "geweigerd worden, tot 7 van de 10 bij 25. Welke grens zou jij kiezen?"},
        },
    ),
    "lowest_limit": FunctionBox(
        name="lowest_limit",
        function="lowest_limit",
        start=_LO_START,
        solution=_LO,
        visible=[(_PEOPLE, _LIMITS, 0.2), (_PEOPLE, _named([25, 19, 22]), 0.05)],
        hidden=_LO_HIDDEN,
        names={"through": through, "refused": refused},
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=lowest_limit_picture,
        mistakes=[
            Mistake("flip", wrong=_LO_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: with `>=`, you stop at the first limit that "
                       "lets too many minors in. Which way should the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>=` stop je bij de eerste grens met te "
                       "veel minderjarigen erdoor. Welke kant op hoort de vergelijking?"),
            Mistake("other", wrong=_LO_OTHER,
                    en="`{call}` gives {got}, and it should give {want}: you look at the adults refused, the other "
                       "mistake of the check. Which share should be at most `most`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kijkt naar de geweigerde volwassenen, de "
                       "andere fout van de check. Welk deel mag hoogstens `most` zijn?"),
            Mistake("exact", wrong=_LO_EXACT,
                    en="`{call}` gives {got}, and it should give {want}: with `==`, a limit only counts when the "
                       "share is exactly `most`. Does a smaller share not count as well?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `==` telt een grens alleen bij precies "
                       "`most`. Telt een kleiner deel dan niet?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test of whether the share of minors `through` lets in at "
                            "`limit` is at most `most`.",
                      "nl": "Vervang de `...` door een test of het deel minderjarigen dat `through` bij `limit` "
                            "doorlaat, hoogstens `most` is."},
            "arguments": _args_text("people, limits, most", {"en": "a list of people, a list of limits and a share",
                                                             "nl": "een lijst mensen, een lijst grenzen en een "
                                                                   "deel"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you test whether "
                            "`through(people, limit)` is at most `most`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Test je of `through(people, limit)` "
                            "hoogstens `most` is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. What if the share of minors let in is exactly `most`?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. En als het deel minderjarigen erdoor precies `most` is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: to let at most one minor in ten through, the "
                              "limit goes up to 20, and then 4 of 10 adults are refused. Is that a fair price?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: voor hoogstens één minderjarige op de "
                              "tien erdoor gaat de grens naar 20, en dan worden 4 van de 10 volwassenen geweigerd. Is "
                              "dat een redelijke prijs?"},
        },
    ),
}

REQUIRED = ["through", "refused", "lowest_limit", "recall"]

CASES = [
    ("through", _TH_START, "empty", None),
    ("through", "", "empty", None),
    ("through", _TH, "correct", None),
    ("through", _th("guess for age, guess in people if 18 > age"), "correct", None),
    ("through", _th("p[1] for p in people if p[0] < 18"), "correct", None),
    ("through", _th("g for a, g in people if a <= 17"), "correct", None),
    ("through", _TH_GUESS, "wrong", "guess"),
    ("through", _TH_EIGHTEEN, "wrong", "eighteen"),
    ("through", _TH_ADULTS, "wrong", "adults"),
    ("through", _TH_TEENS, "almost", None),
    ("through", _th("age for age, guess in people if age < 18"), "wrong", None),
    ("through", _th("guess for age, guess in people if age < 18"[:-3]), "error", None),
    ("through", _TH.replace("def through(people, limit):", "def through(people):"), "error", "arguments"),
    ("through", _TH.replace("    return len(passed)", "    answer = len(passed)"), "wrong", "no-return"),
    ("through", _TH.replace("    return len(passed) / len(minors)\n", "    print(len(passed) / len(minors))\n"),
     "wrong", "prints"),
    ("through", _TH + "    more = ...\n", "wrong", "dots-left"),
    ("through", "x = 1\n", "wrong", "no-function"),
    ("refused", _RE_START, "empty", None),
    ("refused", "", "empty", None),
    ("refused", _RE, "correct", None),
    ("refused", _re("g for g in adults if not g >= limit"), "correct", None),
    ("refused", _re("guess for guess in adults if limit > guess"), "correct", None),
    ("refused", _RE_LET, "wrong", "let"),
    ("refused", _RE_EIGHTEEN, "wrong", "eighteen"),
    ("refused", _RE_EVERYONE, "wrong", "everyone"),
    ("refused", _RE_EDGE, "almost", None),
    ("refused", _re("guess for guess in adults if guess < limit - 2"), "wrong", None),
    ("refused", _re("guess for guess in adults if guess < "), "error", None),
    ("refused", _RE.replace("def refused(people, limit):", "def refused(limit):"), "error", "arguments"),
    ("refused", _RE.replace("    return len(wrong)", "    answer = len(wrong)"), "wrong", "no-return"),
    ("refused", _RE.replace("    return len(wrong) / len(adults)\n", "    print(len(wrong) / len(adults))\n"),
     "wrong", "prints"),
    ("refused", _RE + "    more = ...\n", "wrong", "dots-left"),
    ("refused", "x = 1\n", "wrong", "no-function"),
    ("lowest_limit", _LO_START, "empty", None),
    ("lowest_limit", "", "empty", None),
    ("lowest_limit", _LO, "correct", None),
    ("lowest_limit", _lo("not through(people, limit) > most"), "correct", None),
    ("lowest_limit", _lo("most >= through(people, limit)"), "correct", None),
    ("lowest_limit", _LO_FLIP, "wrong", "flip"),
    ("lowest_limit", _LO_OTHER, "wrong", "other"),
    ("lowest_limit", _LO_EXACT, "wrong", "exact"),
    ("lowest_limit", _LO_STRICT, "almost", None),
    ("lowest_limit", _lo("through(people, limit) <= most + 0.2"), "wrong", None),
    ("lowest_limit", _lo("through(people, limit) <="), "error", None),
    ("lowest_limit", _LO.replace("def lowest_limit(people, limits, most):", "def lowest_limit(people, limits):"),
     "error", "arguments"),
    ("lowest_limit", _LO.replace("            return limit\n", "            answer = limit\n"), "wrong", "unreached"),
    ("lowest_limit", _LO.replace("            return limit\n", "            print(limit)\n"), "wrong", "prints"),
    ("lowest_limit", _LO + "    more = ...\n", "wrong", "dots-left"),
    ("lowest_limit", "x = 1\n", "wrong", "no-function"),
]
