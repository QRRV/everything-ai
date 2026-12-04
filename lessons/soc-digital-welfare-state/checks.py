# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-digital-welfare-state: decide gives whether an application is granted, by a rule and by an
official who may make an exception for an unusual case, moved gives how many decisions change when the designer of a
system moves its limit, and automatic gives the bill a system sends by itself when the records do not match and the
person did not answer.

Sources, read on 4 December 2026. The limit, the applicants, the incomes and the claimants of the exercises are made
up; the numbers of the tax administration and the child benefit, of MiDAS and of the report of Alston are from the
sources.
- Russell Sage Foundation, Street-Level Bureaucracy: Dilemmas of the Individual in Public Services, 30th anniversary
  expanded edition (2010), https://www.russellsage.org/node/14089 : "First published in 1980, Street-Level Bureaucracy
  received critical acclaim"; "Street-level bureaucrats—from teachers and police officers to social workers"; they
  "interact directly with the public"; "substantial discretionary authority"; "public service workers, in effect,
  function as policy decision makers".
- Russell Sage Foundation, the page on the expanded edition by Michael Lipsky, https://www.russellsage.org/node/8754 :
  "public service workers who interact directly with citizens and who have substantial discretion in the execution";
  Lipsky "deployed the term to include teachers, police officers, social workers, judges, public-interest lawyers";
  such workers "ought to be viewed as policymakers, rather than just implementers of policy".
- Stavros Zouridis, Marlies van Eck and Mark Bovens, Automated Discretion, chapter 20 in T. Evans and P. Hupe (eds.),
  Discretion and the Quest for Controlled Freedom, 2020,
  https://dspace.library.uu.nl/bitstream/handle/1874/386458/978-3-030-19566-3_20.pdf?sequence=2 : on Bovens and
  Zouridis (2002), the system-level bureaucracy; "In colloquial terms: it is the computer that says 'yes' or 'no'."
  (p. 314); "Yesterday's street-level bureaucrat thus evolved into a screen-level bureaucrat, mainly engaged in
  entering forms" (p. 316); "No longer do the street-level bureaucrats form the core of the organization, but those who
  build and refine the systems" (p. 316); discretion "shifted to discretion exercised in designing the IT systems"
  (p. 317); on the child benefit, "the decision is made by the computer in the majority of cases—in 2014, in 77% of
  all cases" and "In 2014, there were just under 2 million claimants in the Netherlands." (p. 319); "Some 90% of the
  11 million tax returns submitted annually are decided by the computer." and "Based on a pre-defined set of fraud
  risk rules, the rest are set aside for manual handling by a tax official." (p. 320); "Most IT systems have difficulty
  in giving retroactive effect to a decision." (p. 322); "Prejudices and biases of individual street-level
  bureaucrats no longer play a role" (p. 325).
- United Nations, General Assembly, Seventy-fourth session, A/74/493, 11 October 2019, the report of the Special
  Rapporteur on extreme poverty and human rights, Philip Alston,
  https://digitallibrary.un.org/record/3834146/files/A_74_493-EN.pdf : "The digital welfare state is either already a
  reality or emerging in many countries across the globe." (summary); systems of social protection and assistance are
  "increasingly driven by digital data and technologies that are used to automate, predict, identify, surveil, detect,
  target and punish" (para. 3); the technologies "remove discretion from human decision makers", and "citizens become
  ever more visible to their Governments, but not the other way around." (para. 3); "a complete reversal of the
  traditional notion that the State should be accountable to the individual." (para. 5); work "increasingly done using
  digital technologies without the involvement of caseworkers and other human decision makers." (para. 23, with the
  debt system of Australia); a framework that "can automatically, without the involvement of a human decision maker,
  lead to the suspension of payments" (para. 31); footnote 51 names "the case on system risk indication from the
  Netherlands".
- NYU School of Law, Digital Dystopia, 25 November 2019,
  https://www.law.nyu.edu/news/ideas/philip-alston-united-nations-digital-welfare-dystopia : "There is a grave risk of
  stumbling zombie-like into a digital welfare dystopia"; "The data collected may be used to harass and target the
  poor."
- Michigan Public, State review: 93% of state unemployment fraud findings were wrong, 16 December 2016,
  https://www.michiganpublic.org/politics-government/2016-12-16/state-review-93-of-state-unemployment-fraud-findings-were-wrong
  : "a new state review of some of those cases found that the system was wrong — 93% of the time."; "all the fraud
  cases auto-adjudicated during that period"; the agency: "As of August 2015, the UIA no longer uses the automated
  system to issue fraud determinations."
- GovTech (Detroit Free Press), 31 July 2017,
  https://www.govtech.com/data/Michigan-Integrated-Data-Automated-System-Experiences-93-Percent-Error-Rate-During-Nearly-Two-Years-of-Operation.html
  : "When MiDAS was operating without human backup between Oct. 1, 2013, and Aug. 7, 2015"; a computer system of 47 million dollars
  that "the Unemployment Insurance Agency used to detect claimant fraud"; "wage garnishes and seizure of income tax
  refunds".
- Undark, Government's Use of Algorithm Serves Up False Fraud Charges, 1 June 2020,
  https://undark.org/2020/06/01/michigan-unemployment-fraud-algorithm/ : the system "sent questionnaires to an
  electronic mailbox on the benefits website", "gave them 10 days to respond", and the agency was "billing them about
  five times the original benefits, which included repayment and fines of 400 percent plus interest."; "many people
  never received the messages".
- Michigan Public, Michigan's unemployment system is an automated mess, 10 August 2015,
  https://www.michiganpublic.org/politics-government/2015-08-10/michigans-unemployment-system-is-an-automated-mess :
  "If the system does not register a response within 10 days, it automatically finds that somebody has committed
  fraud."
- Ford School Science, Technology, and Public Policy program, MiDAS explainer, August 2024,
  https://stpp.fordschool.umich.edu/sites/stpp/files/2024-08/stpp-midas-explainer.pdf : "In late January 2024,
  Michigan's Court of Claims approved a long-awaited settlement"; a settlement of 20 million dollars; "approximately 3,000
  Michiganders falsely accused of fraud".
- Law Society Journal, Crude, cruel and unlawful: Robodebt Royal Commission findings,
  https://lsj.com.au/articles/crude-cruel-and-unlawful-robodebt-royal-commission-findings/ : "It was a system which
  effectively shifted the onus for proving whether debt existed from Centrelink" "onto social security recipients.";
  the report: "Robodebt was a crude and cruel mechanism, neither fair nor legal".
- APRA, Robodebt Royal Commission, overview of the final report,
  https://www.apra.gov.au/sites/default/files/2024-02/Robodebt%20Royal%20Commision%20-%20Overview%20of%20Final%20Report.pdf
  : "The Final Report (released 7th July 2023) found that the Scheme produced inaccurate results".
- The course's term list (street-level and system-level bureaucracy, the digital welfare state) and the lesson
  rai-automated-decisions (Bovens and Zouridis, 2002: the room to decide moves to the people who design the system).

The quick checks lean on the lesson soc-predictive-policing (pai: the share of the crimes found divided by the share
of the area marked) and on the lesson rai-case-toeslagen-syri (risk_score: the points of the indicators that hold, and
a check from 6 points). In decide, an official may grant an unusual case over the limit, and a system never does; in
moved, a decision changes when the income is above the old limit and at most the new one; in automatic, the bill is the
repayment plus the penalty of 400 percent, and the interest is left out. The values of the learner in the pictures are
cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-digital-welfare-state"
LANGS = ("en", "nl")
# ======== the course's own functions and the lesson's data ===============================================================

# A made-up income limit in euros a month, and five made-up applicants for the picture of decide: the income and
# whether the case is unusual, such as a one-off payment that pushed the income over the limit
LIMIT = 1200
APPLICANTS = [[1150, False], [1210, True], [1210, False], [1500, True], [1190, True]]
# Eight made-up incomes for the picture of moved, and the old and the new limit a designer picks
INCOMES = [1150, 1210, 1240, 1300, 1190, 1250, 1200, 1225]
OLD, NEW = 1200, 1250
# Five made-up claimants for the picture of automatic: what the person owes back, whether the records do not match, and
# whether the person answered the questionnaire in time
CLAIMANTS = [[1000, True, False], [1000, True, True], [800, False, False], [2500, True, False], [600, False, True]]
PENALTY = 4                  # MiDAS billed the repayment plus a penalty of 400 percent
ANSWER_DAYS = 10             # the days MiDAS gave a person to answer its questionnaire
MIDAS = (1, 10, 2013, 7, 8, 2015)   # without a human from 1 October 2013 to 7 August 2015
REVIEW = (93, 100)           # in a state review, the system was wrong 93 of every 100 times
SETTLEMENT = (20, 3000)      # in January 2024: 20 million dollars for about 3,000 people
ALSTON = (11, 10, 2019)      # the date of the report of Philip Alston to the General Assembly
VERBS = ("automate", "predict", "identify", "surveil", "detect", "target", "punish")   # Alston, para. 3


def decide(income, limit, unusual, official):
    if income <= limit:
        return True
    if official and unusual:
        return True
    return False


def moved(incomes, old, new):
    count = 0
    for income in incomes:
        if income > old and income <= new:
            count = count + 1
    return count


def automatic(owed, mismatch, answered):
    if mismatch and not answered:
        return owed + owed * 4
    return 0


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "desk": [decide(i, LIMIT, u, True) for i, u in APPLICANTS],          # True, True, False, True, True
        "system": [decide(i, LIMIT, u, False) for i, u in APPLICANTS],       # True, False, False, False, True
        "moved": moved(INCOMES, OLD, NEW),                                   # 4: 1210, 1240, 1250 and 1225
        "bills": [automatic(*c) for c in CLAIMANTS],                         # 5000, 0, 0, 12500, 0
        "times": 1 + PENALTY,                                                # 5: the bill is five times what is owed
        "verbs": len(VERBS),                                                 # 7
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
        "title": "From the desk to the system",
        "room": "Who has the room to decide",
        "levels": ("Street level: the official at the desk decides",
                   "Screen level: the official mainly enters forms on a screen",
                   "System level: the computer says yes or no"),
        "boxes": ("official", "screen", "system builders"),
        "legend": "Solid: where the room to decide sits",
        "dutch": "Decided by the computer in the Netherlands",
        "shares": ("Tax returns: 90% of 11 million a year", "Child benefit in 2014: 77% of the cases"),
        "midas": "MiDAS, Michigan, October 2013 to August 2015",
        "steps": (("records", "do not match"), ("questionnaire", "to a mailbox"), ("no answer", "in 10 days"),
                  ("fraud: a bill", "of 5 times")),
        "review": "A state review: wrong 93 of every 100 times",
        "settled": "January 2024: 20 million dollars for about 3,000 people",
        "alt": "From the desk to the system. At the top, three rows of three boxes, an official, a screen and the "
               "system builders, with the room to decide in a solid box: at street level the official at the desk "
               "decides; at screen level the official mainly enters forms on a screen, and shares the room with the screen; at "
               "system level the computer says yes or no, and the room to decide sits with the people who build the "
               "systems. In the middle, two bars of what the computer decided in the Netherlands: 90% of the 11 "
               "million tax returns a year, and 77% of the cases of the child benefit in 2014. At the bottom, the "
               "steps of MiDAS in Michigan from October 2013 to August 2015, without a human: the records do not "
               "match, a questionnaire goes to an online mailbox, no answer comes in 10 days, and the system finds "
               "fraud and sends a bill of about five times the benefits. Below it, a bar: in a state review, the "
               "system was wrong 93 of every 100 times; in January 2024, a settlement gave 20 million dollars to "
               "about 3,000 people.",
    },
    "nl": {
        "title": "Van het loket naar het systeem",
        "room": "Wie heeft de ruimte om te beslissen",
        "levels": ("Loketbureaucratie: de ambtenaar aan het loket beslist",
                   "Schermbureaucratie: de ambtenaar vult vooral formulieren in",
                   "Systeembureaucratie: de computer zegt ja of nee"),
        "boxes": ("ambtenaar", "scherm", "systeembouwers"),
        "legend": "Doorgetrokken: waar de ruimte om te beslissen ligt",
        "dutch": "Beslist door de computer in Nederland",
        "shares": ("Belastingaangiften: 90% van 11 miljoen per jaar", "Kinderbijslag in 2014: 77% van de gevallen"),
        "midas": "MiDAS, Michigan, oktober 2013 tot augustus 2015",
        "steps": (("gegevens", "kloppen niet"), ("vragenlijst", "naar een postvak"), ("geen antwoord", "in 10 dagen"),
                  ("fraude: een", "rekening van 5x")),
        "review": "Bij een controle door de staat: 93 van elke 100 keer fout",
        "settled": "Januari 2024: 20 miljoen dollar voor ongeveer 3.000 mensen",
        "alt": "Van het loket naar het systeem. Bovenaan drie rijen van drie vakken, een ambtenaar, een scherm en de "
               "systeembouwers, met de ruimte om te beslissen in een doorgetrokken vak: bij de "
               "loketbureaucratie beslist de ambtenaar aan het loket; bij de schermbureaucratie vult de ambtenaar "
               "vooral formulieren in op een scherm, en deelt de ruimte met het scherm; bij de systeembureaucratie zegt de "
               "computer ja of nee, en ligt de ruimte om te beslissen bij de mensen die de systemen bouwen. In het "
               "midden twee balken van wat de computer in Nederland besliste: 90% van de 11 miljoen "
               "belastingaangiften per jaar, en 77% van de gevallen van de kinderbijslag in 2014. Onderaan de "
               "stappen van MiDAS in Michigan van oktober 2013 tot augustus 2015, zonder mens: de gegevens kloppen "
               "niet, een vragenlijst gaat naar een online postvak, er komt in 10 dagen geen antwoord, en het "
               "systeem stelt fraude vast en stuurt een rekening van ongeveer vijf keer de uitkering. Daaronder een "
               "balk: bij een controle door de staat zat het systeem 93 van elke 100 keer fout; in januari 2024 gaf "
               "een schikking 20 miljoen dollar aan ongeveer 3.000 mensen.",
    },
}


def idea_picture(lang) -> str:
    """Three levels of bureaucracy with where the room to decide sits, two shares of decisions the computer made in the
    Netherlands, and the steps of MiDAS with the share of its findings that a review found wrong."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    loss, loss_wash = "var(--ea-loss-text)", "var(--ea-loss-wash)"
    parts = [_t(8, 14, w["title"], 10.5, 700), _t(8, 32, w["room"], 8.5, 700, ink2)]
    for row, label in enumerate(w["levels"]):
        y = 48 + row * 36
        parts.append(_t(8, y, label, 8, 500, ink))
        for col, box in enumerate(w["boxes"]):
            x = 8 + col * 106
            solid = col in ({0}, {0, 1}, {2})[row]
            parts += [_rect(x, y + 5, 102, 16, "none", ink if solid else ink3, "" if solid else "2 1.5", rx=2),
                      _t(x + 51, y + 16, box, 8, 700 if solid else 500, ink if solid else ink3, "middle")]
    parts += [_t(8, 166, w["legend"], 8, 500, ink3), _line(8, 174, 322, 174, ink3, 0.6),
              _t(8, 190, w["dutch"], 8.5, 700, ink2)]
    for i, (label, share) in enumerate(zip(w["shares"], (90, 77))):
        y = 206 + i * 26
        filled = round(3.14 * share, 1)
        parts += [_t(8, y, label, 8, 500, ink), _rect(8, y + 4, filled, 8, ink2, rx=1),
                  _rect(8 + filled, y + 4, 314 - filled, 8, "none", ink3, "2 1.5", rx=1)]
    parts += [_line(8, 252, 322, 252, ink3, 0.6), _t(8, 268, w["midas"], 8.5, 700, ink2)]
    for i, (top, bottom) in enumerate(w["steps"]):
        x = 8 + i * 80
        last = i == len(w["steps"]) - 1
        parts += [_rect(x, 276, 74, 30, loss_wash if last else "none", loss if last else ink3, rx=2),
                  _t(x + 37, 288, top, 8, 700, loss if last else ink, "middle"),
                  _t(x + 37, 300, bottom, 8, 500, loss if last else ink, "middle")]
        if not last:
            parts.append(_line(x + 75, 291, x + 79, 291, ink3, 1))
    wrong = round(3.14 * REVIEW[0], 1)
    parts += [_t(8, 322, w["review"], 8, 500, ink), _rect(8, 326, wrong, 8, loss_wash, loss, rx=1),
              _rect(8 + wrong, 326, 314 - wrong, 8, ink2, rx=1), _t(8, 348, w["settled"], 8, 500, ink3)]
    return _svg(356, w["alt"], parts)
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
        "yours": {"decide": "your decide", "moved": "your moved", "automatic": "your automatic"},
        "alt": {"decide": "Five made-up applicants with their income and whether the case is unusual, against a limit "
                          "of 1200, and what your decide gives at the desk and in the system: {rows}.",
                "moved": "Eight made-up incomes and an old limit of 1200, and for five new limits the number of "
                         "decisions your moved says change: {rows}.",
                "automatic": "Five made-up claimants with what they owe, whether the records do not match and whether "
                             "they answered, and the bill your automatic gives for each: {rows}."},
        "decide": {
            "title": "Your decide, at the desk and in the system",
            "intro": "Each row is a made-up applicant: the income, and whether the case is unusual, such as a one-off "
                     "payment that pushed the income over the limit. The bar shows the income against the limit of "
                     "1200. On the right, what your `decide` gives with an official at the desk, and in a system "
                     "without one.",
            "none": "No picture yet: once your function gives True or False for an applicant, the decisions appear "
                    "here.",
            "right": "Right: the desk and the system agree on three applicants, and differ on the two unusual cases "
                     "over the limit, which only the official can grant. Who decides about such cases in a system?",
            "anyone": "Your desk grants every case over the limit, including the applicant at 1210 whose case is not "
                      "unusual. Does the official look at whether the case is unusual?",
            "machine": "Your system grants the unusual cases too, as if it could see them. Who may make the exception?",
            "either": "Your desk and your system grant every unusual case, and your desk every case. Which word asks for "
                      "both at once?",
            "inverted": "Your desk grants the case over the limit that is not unusual, and refuses the unusual ones. "
                        "Which cases need the exception?",
            "off": "Some decisions differ from the course's. Does the test hold when `official` and `unusual` are both "
                   "true?",
            "elsewhere": "Right for these applicants, but not for every case of the check. Does your function look at "
                         "the values it gets?",
            "heads": ("income", "unusual", "desk", "system"),
            "yes": "yes",
            "no": "no",
            "rule": "Line: the limit of 1200; bar: the income, up to 1600.",
            "count": "{n} of 10 decisions right",
        },
        "moved": {
            "title": "Your moved, for five new limits",
            "intro": "Eight made-up incomes, as ticks on a line, with the old limit of 1200 as a gray line. Each row "
                     "moves the limit to a new one, the dark line: the filled ticks are the incomes whose decision "
                     "changes from refused to granted. On the right, what your `moved` counts.",
            "none": "No picture yet: once your function gives a number for a new limit, the numbers appear here.",
            "right": "Right: a limit of 1250 changes 4 of the 8 decisions at once, and 1275 changes just as many, as "
                     "no income lies between 1250 and 1275. A designer who picks the limit decides about all of them. Who "
                     "checks that choice?",
            "above": "Your counts take every income above the old limit, also above the new one. Which incomes cross "
                     "from refused to granted?",
            "under": "Your counts take every income up to the new limit, including the ones granted already. Which "
                     "decisions change?",
            "edge": "Your counts leave out the income right at the new limit: for 1250, you count 3. Is an income "
                    "equal to the limit granted?",
            "ties": "Your counts take the income of 1200, right at the old limit, which was granted already. Does its "
                    "decision change?",
            "off": "Some numbers differ from the course's. Do you count an income above `old` and at most `new`?",
            "elsewhere": "Right for these limits, but not for every case of the check. Does your function look at the "
                         "values it gets?",
            "heads": ("new", "incomes"),
            "mine": "yours",
            "course": "course",
            "rule": "Gray line: the old limit; dark line: the new one; filled: the decision changes.",
            "count": "{n} of 5 limits right",
        },
        "automatic": {
            "title": "Your automatic, for five claimants",
            "intro": "Each row is a made-up claimant: what the person owes back, whether the records do not match, "
                     "and whether the person answered the questionnaire in time. The bar shows the course's bill: the "
                     "repayment plus a penalty of 400 percent. On the right, what your `automatic` gives.",
            "none": "No picture yet: once your function gives a number for a claimant, the bills appear here.",
            "right": "Right: two claimants get a bill of five times what they owe, 5000 and 12500, because the records "
                     "do not match and no answer came; nobody looked at their case. What if the questionnaire went "
                     "to a mailbox they never opened?",
            "all": "Your bills go to everyone whose records do not match, also to the person who answered. What does "
                   "an answer change in your function?",
            "inverted": "Your bills go to the people who answered, and not to the silent ones. Whom did MiDAS bill by "
                        "itself?",
            "either": "Your bills go to every mismatch and to every silence. When did the system bill?",
            "silent": "Your bills go to everyone who did not answer, also to the claimant of 800 whose records match. "
                      "Does a silence alone lead to a bill?",
            "off": "Some bills differ from the course's. Does the test hold when `mismatch` is true and `answered` is "
                   "false?",
            "elsewhere": "Right for these claimants, but not for every case of the check. Does your function look at "
                         "the values it gets?",
            "heads": ("owed", "mismatch", "answered"),
            "yes": "yes",
            "no": "no",
            "mine": "yours",
            "course": "course",
            "rule": "Bar: the bill the system sends by itself.",
            "count": "{n} of 5 claimants right",
        },
    },
    "nl": {
        "yours": {"decide": "jouw decide", "moved": "jouw moved", "automatic": "jouw automatic"},
        "alt": {"decide": "Vijf verzonnen aanvragers met het inkomen van elke aanvrager en of het geval ongewoon is, "
                          "tegenover een grens van 1200, en wat jouw decide geeft aan het loket en in het systeem: {rows}.",
                "moved": "Acht verzonnen inkomens en een oude grens van 1200, en voor vijf nieuwe grenzen het aantal "
                         "beslissingen dat volgens jouw moved verandert: {rows}.",
                "automatic": "Vijf verzonnen ontvangers met de schuld van elke ontvanger, of de gegevens afwijken en of "
                             "er een antwoord kwam, en de rekening volgens jouw automatic voor elke ontvanger: {rows}."},
        "decide": {
            "title": "Jouw decide, aan het loket en in het systeem",
            "intro": "Elke rij is een verzonnen aanvrager: het inkomen, en of het geval ongewoon is, zoals een "
                     "eenmalige betaling waardoor het inkomen boven de grens kwam. De balk laat het inkomen zien "
                     "tegenover de grens van 1200. Rechts wat jouw `decide` geeft met een ambtenaar aan het loket, en "
                     "in een systeem zonder ambtenaar.",
            "none": "Nog geen afbeelding: zodra je functie True of False geeft voor een aanvrager, verschijnen de "
                    "beslissingen hier.",
            "right": "Goed: het loket en het systeem zijn het eens over drie aanvragers; het verschil zit in de twee "
                     "ongewone gevallen boven de grens, en alleen de ambtenaar kan deze toekennen. Wie beslist in een "
                     "systeem over zulke gevallen?",
            "anyone": "Jouw loket kent elk geval boven de grens toe, ook de aanvrager met 1210 met een gewoon geval. "
                      "Kijkt de ambtenaar of het geval ongewoon is?",
            "machine": "Jouw systeem kent de ongewone gevallen ook toe, alsof het systeem deze gevallen kon zien. Wie mag de "
                       "uitzondering maken?",
            "either": "Jouw loket en jouw systeem kennen elk ongewoon geval toe, en jouw loket elk geval. Welk woord "
                      "vraagt om allebei tegelijk?",
            "inverted": "Jouw loket kent het gewone geval boven de grens toe, en weigert de ongewone gevallen. Welke "
                        "gevallen hebben de uitzondering nodig?",
            "off": "Sommige beslissingen wijken af van de beslissingen van de course. Klopt de test als `official` en "
                   "`unusual` allebei waar zijn?",
            "elsewhere": "Goed voor deze aanvragers, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "heads": ("inkomen", "ongewoon", "loket", "systeem"),
            "yes": "ja",
            "no": "nee",
            "rule": "Streep: de grens van 1200; balk: het inkomen, tot 1600.",
            "count": "{n} van de 10 beslissingen goed",
        },
        "moved": {
            "title": "Jouw moved, voor vijf nieuwe grenzen",
            "intro": "Acht verzonnen inkomens, als streepjes op een lijn, met de oude grens van 1200 als grijze lijn. "
                     "Elke rij verlegt de grens naar een nieuwe grens, de donkere lijn: de gevulde streepjes zijn de "
                     "inkomens met een beslissing van geweigerd naar toegekend. Rechts wat jouw `moved` telt.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een nieuwe grens, verschijnen de "
                    "getallen hier.",
            "right": "Goed: een grens van 1250 verandert in één keer 4 van de 8 beslissingen, en 1275 verandert er "
                     "evenveel, want tussen 1250 en 1275 ligt geen inkomen. De ontwerper van de grens beslist over allemaal. "
                     "Wie controleert deze keuze?",
            "above": "Jouw aantallen tellen elk inkomen boven de oude grens, ook boven de nieuwe grens. Welke inkomens "
                     "gaan van geweigerd naar toegekend?",
            "under": "Jouw aantallen tellen elk inkomen tot de nieuwe grens, ook de inkomens met een toekenning onder "
                     "de oude grens. Welke beslissingen veranderen?",
            "edge": "Jouw aantallen laten het inkomen precies op de nieuwe grens weg: voor 1250 tel je er 3. Krijgt "
                    "een inkomen gelijk aan de grens een toekenning?",
            "ties": "Jouw aantallen tellen het inkomen van 1200 mee, precies op de oude grens, met al een toekenning. "
                    "Verandert de beslissing voor dit inkomen?",
            "off": "Sommige getallen wijken af van de getallen van de course. Tel je een inkomen boven `old` en "
                   "hoogstens `new`?",
            "elsewhere": "Goed voor deze grenzen, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "heads": ("nieuw", "inkomens"),
            "mine": "jouw",
            "course": "course",
            "rule": "Grijs: de oude grens; donker: de nieuwe grens; gevuld: de beslissing verandert.",
            "count": "{n} van de 5 grenzen goed",
        },
        "automatic": {
            "title": "Jouw automatic, voor vijf ontvangers",
            "intro": "Elke rij is een verzonnen ontvanger: het bedrag om terug te betalen, of de gegevens afwijken, "
                     "en of de persoon de vragenlijst op tijd beantwoordde. De balk laat de rekening van de course "
                     "zien: de terugbetaling met een boete van 400 procent erbij. Rechts wat jouw `automatic` geeft.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor een ontvanger, verschijnen de "
                    "rekeningen hier.",
            "right": "Goed: twee ontvangers krijgen een rekening van vijf keer het bedrag, 5000 en 12500, want de "
                     "gegevens wijken af en er kwam geen antwoord; niemand keek naar het geval. Wat als de vragenlijst "
                     "in een postvak terechtkwam dat nooit iemand opende?",
            "all": "Jouw rekeningen gaan naar iedereen met gegevens die afwijken, ook naar de persoon met een "
                   "antwoord. Wat verandert een antwoord in jouw functie?",
            "inverted": "Jouw rekeningen gaan naar de mensen met een antwoord, en niet naar de mensen zonder antwoord. "
                        "Wie kreeg van MiDAS uit zichzelf een rekening?",
            "either": "Jouw rekeningen gaan naar elke afwijking en naar elk uitblijvend antwoord. Wanneer stuurde het "
                      "systeem een rekening?",
            "silent": "Jouw rekeningen gaan naar iedereen zonder antwoord, ook naar de ontvanger van 800 met gegevens "
                      "zonder afwijking. Leidt alleen het uitblijven van een antwoord tot een rekening?",
            "off": "Sommige rekeningen wijken af van de rekeningen van de course. Klopt de test als `mismatch` waar is "
                   "en `answered` niet?",
            "elsewhere": "Goed voor deze ontvangers, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "heads": ("schuld", "afwijking", "antwoord"),
            "yes": "ja",
            "no": "nee",
            "mine": "jouw",
            "course": "course",
            "rule": "Balk: de rekening die het systeem uit zichzelf stuurt.",
            "count": "{n} van de 5 ontvangers goed",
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


NEWS = (1210, 1225, 1250, 1275, 1300)   # the new limits of the picture of moved


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture."""
    names = {"decide": decide, "moved": moved, "automatic": automatic}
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
                b is not None and type(a) is type(b) and _same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _cell_text(v, n: int = 8) -> str:
    """A value of the learner's in a small cell: a word as it is, a number rounded to four decimals, a dash where the
    function stopped, anything else as Python writes it, cut short."""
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
    """The learner's value is the course's: True or False with the same truth value, a number with the same number."""
    if isinstance(want, bool):
        return isinstance(v, bool) and v == want
    if v is None or isinstance(v, bool) or not isinstance(v, (int, float)):
        return False
    return _same_values(v, want)


def decide_picture(seen) -> str:
    """Five made-up applicants with their income against the limit and whether the case is unusual, and the learner's
    decision at the desk and in the system, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["decide"]
    fn = _fn(seen)
    cases = [(income, LIMIT, unusual, official) for income, unusual in APPLICANTS for official in (True, False)]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(x, 28, label, 8, 500, ink3, "middle") for x, label in zip((26, 70, 222, 288), w["heads"])]
    most = 1600
    limit_x = round(96 + 84 * LIMIT / most, 1)
    right_, alt_rows = 0, []
    for i, (income, unusual) in enumerate(APPLICANTS):
        y = 36 + i * 18
        parts += [_t(26, y + 8.5, str(income), 8.5, 500, ink, "middle"),
                  _t(70, y + 8.5, w["yes"] if unusual else w["no"], 8.5, 500, ink if unusual else ink3, "middle"),
                  _rect(96, y + 1, round(84 * income / most, 1), 9, ink2 if income <= LIMIT else "none", ink2, rx=1),
                  _line(limit_x, y - 1, limit_x, y + 12, ink, 1)]
        texts = []
        for k, x in enumerate((196, 262)):
            case = cases[2 * i + k]
            v = got[2 * i + k]
            good = _good(v, decide(*case))
            right_ += good
            parts += _number_cell(x, y, _cell_text(v, 6), good, 52.0)
            texts.append(_cell_text(v, 6))
        alt_rows.append(f"{income}, {w['yes'] if unusual else w['no']}: {texts[0]}, {texts[1]}")
    y = 36 + len(APPLICANTS) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "decide"), cases)
                for key, code in (("anyone", _DE_ANYONE), ("machine", _DE_RULE), ("either", _DE_EITHER),
                                  ("inverted", _DE_INVERTED))}
    note_ = _note_of(seen, w, got, off, fn, decide, variants)
    return _figure("decide", lang, parts, height, off, alt_rows, note_)


def moved_picture(seen) -> str:
    """Eight made-up incomes as ticks on a line with the old limit, five new limits with the ticks whose decision
    changes filled, and the learner's count, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["moved"]
    fn = _fn(seen)
    cases = [(list(INCOMES), OLD, new) for new in NEWS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(20, 28, w["heads"][0], 8, 500, ink3, "middle"), _t(118, 28, w["heads"][1], 8, 500, ink3, "middle"),
             _t(248, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]

    def x_of(value: float) -> float:
        return round(40 + (value - 1130) * 160 / 190, 1)

    right_, alt_rows = 0, []
    for i, (case, v) in enumerate(zip(cases, got)):
        y = 36 + i * 18
        incomes, old, new = case
        want = moved(*copy.deepcopy(case))
        good = _good(v, want)
        right_ += good
        parts += [_t(20, y + 8.5, str(new), 8.5, 700, ink, "middle"), _line(40, y + 5.5, 200, y + 5.5, ink3, 0.6),
                  _line(x_of(old), y - 1, x_of(old), y + 12, ink3, 1), _line(x_of(new), y - 1, x_of(new), y + 12, ink, 1.2)]
        for income in incomes:
            change = old < income <= new
            parts.append(_rect(round(x_of(income) - 1, 1), y + 1, 2, 9, ink2 if change else "none",
                               ink2 if change else ink3, rx=0.5))
        parts += _number_cell(222, y, _cell_text(v), good, 52.0)
        parts.append(_t(322, y + 8.5, str(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{new}: {_cell_text(v)}")
    y = 36 + len(cases) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "moved"), cases)
                for key, code in (("above", _MO_ABOVE), ("under", _MO_UNDER), ("edge", _MO_EDGE), ("ties", _MO_TIES))}
    note_ = _note_of(seen, w, got, off, fn, moved, variants)
    return _figure("moved", lang, parts, height, off, alt_rows, note_)


def automatic_picture(seen) -> str:
    """Five made-up claimants with what they owe, whether the records do not match and whether they answered, a bar
    for the course's bill, and the learner's bill, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["automatic"]
    fn = _fn(seen)
    cases = [tuple(c) for c in CLAIMANTS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    columns = (24, 74, 124)
    parts = [_t(x, 28, label, 8, 500, ink3, "middle") for x, label in zip(columns, w["heads"])]
    parts += [_t(252, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    most = max(automatic(*c) for c in cases)
    right_, alt_rows = 0, []
    for i, (case, v) in enumerate(zip(cases, got)):
        y = 36 + i * 18
        owed, mismatch, answered = case
        want = automatic(*case)
        good = _good(v, want)
        right_ += good
        texts = (str(owed), w["yes"] if mismatch else w["no"], w["yes"] if answered else w["no"])
        for x, text_, on in zip(columns, texts, (True, mismatch, answered)):
            parts.append(_t(x, y + 8.5, text_, 8.5, 500, ink if on else ink3, "middle"))
        if want:
            parts.append(_rect(150, y + 1, round(64 * want / most, 1), 9, ink3, rx=1))
        else:
            parts.append(_line(150, y + 5.5, 154, y + 5.5, ink3, 1))
        parts += _number_cell(226, y, _cell_text(v), good, 52.0)
        parts.append(_t(322, y + 8.5, str(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{texts[0]}, {texts[1]}, {texts[2]}: {_cell_text(v)}")
    y = 36 + len(cases) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "automatic"), cases)
                for key, code in (("all", _AU_ALL), ("inverted", _AU_INVERTED), ("either", _AU_EITHER),
                                  ("silent", _AU_SILENT))}
    note_ = _note_of(seen, w, got, off, fn, automatic, variants)
    return _figure("automatic", lang, parts, height, off, alt_rows, note_)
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
def _de(fill: str) -> str:
    return (f"def decide(income, limit, unusual, official):\n    if income <= limit:\n        return True\n"
            f"    if {fill}:\n        return True\n    return False\n")


_DE_START = _de("...")
_DE = _de("official and unusual")
_DE_ANYONE = _de("official")             # almost: the official grants every case over the limit
_DE_RULE = _de("unusual")                # the system makes the exception too
_DE_EITHER = _de("official or unusual")  # an exception for every unusual case, and for every case at the desk
_DE_INVERTED = _de("official and not unusual")   # the official helps the cases that are not unusual


def _mo(fill: str) -> str:
    return (f"def moved(incomes, old, new):\n    count = 0\n    for income in incomes:\n        if {fill}:\n"
            "            count = count + 1\n    return count\n")


_MO_START = _mo("...")
_MO = _mo("income > old and income <= new")
_MO_ABOVE = _mo("income > old")          # every income above the old limit, even above the new one
_MO_UNDER = _mo("income <= new")         # every income up to the new limit, even the ones granted already
_MO_EDGE = _mo("income > old and income < new")   # the income right at the new limit left out
_MO_TIES = _mo("income >= old and income <= new")  # almost: the income right at the old limit, granted already


def _au(fill: str) -> str:
    return (f"def automatic(owed, mismatch, answered):\n    if {fill}:\n        return owed + owed * 4\n"
            "    return 0\n")


_AU_START = _au("...")
_AU = _au("mismatch and not answered")
_AU_ALL = _au("mismatch")                # a bill for every mismatch, even when the person answered
_AU_INVERTED = _au("mismatch and answered")   # a bill for the people who did answer
_AU_EITHER = _au("mismatch or not answered")  # a bill for every mismatch and for every silence
_AU_SILENT = _au("not answered")         # almost: a bill for every silence, also without a mismatch

_DE_HIDDEN = [(1150, 1200, False, False), (1200, 1200, False, True), (1201, 1200, False, True), (2000, 1200, True, True),
              (2000, 1200, True, False), (900, 1000, True, False), (1300, 1000, False, False)]
_MO_HIDDEN = [([1150, 1210, 1240, 1300, 1190, 1250, 1200, 1225], 1200, 1250), ([1000, 1000, 1001], 1000, 1100),
              ([], 1000, 1200), ([1500, 1600], 1000, 1200), ([1100, 1200], 1000, 1200), ([1250], 1200, 1250),
              ([800, 900], 1000, 1200)]
_AU_HIDDEN = [(800, False, False), (2500, True, False), (600, False, True), (0, True, False), (1, True, False),
              (300, False, False), (10000, True, True)]
EXERCISES = {
    "decide": FunctionBox(
        name="decide",
        function="decide",
        start=_DE_START,
        solution=_DE,
        visible=[(1210, 1200, True, True), (1210, 1200, True, False)],
        hidden=_DE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=decide_picture,
        mistakes=[
            Mistake("machine", wrong=_DE_RULE,
                    en="`{call}` gives {got}, and it should give {want}: your system makes the exception too, without "
                       "an official. A rule in software cannot see that a case is unusual. Who may grant a case over "
                       "the limit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw systeem maakt de uitzondering ook, zonder "
                       "ambtenaar. Een regel in software ziet niet dat een geval ongewoon is. Wie mag een geval boven "
                       "de grens toekennen?"),
            Mistake("either", wrong=_DE_EITHER,
                    en="`{call}` gives {got}, and it should give {want}: you grant every unusual case, and every case "
                       "at the desk. The official makes an exception only for an unusual case. Which word asks for "
                       "both at once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kent elk ongewoon geval toe, en elk geval "
                       "aan het loket. De ambtenaar maakt alleen een uitzondering voor een ongewoon geval. Welk woord "
                       "vraagt om allebei tegelijk?"),
            Mistake("inverted", wrong=_DE_INVERTED,
                    en="`{call}` gives {got}, and it should give {want}: your official helps the cases that are not "
                       "unusual, and refuses the unusual ones. Which cases need the exception?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw ambtenaar helpt de gewone gevallen, en "
                       "weigert de ongewone. Welke gevallen hebben de uitzondering nodig?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for the exception: an `official` decides, and the case is "
                            "`unusual`.",
                      "nl": "Vervang de `...` door de test voor de uitzondering: een ambtenaar beslist (`official`), en "
                            "het geval is ongewoon (`unusual`)."},
            "arguments": _args_text("income, limit, unusual, official",
                                    {"en": "two numbers, and True or False twice",
                                     "nl": "twee getallen, en twee keer True of False"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the test hold when `official` and "
                            "`unusual` are both true?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt de test als `official` en `unusual` "
                            "allebei waar zijn?"},
            "almost": {"en": "Right for the cases the check shows first, two unusual cases. But `{call}` gives {got}, "
                             "and it should give {want}. Does the official grant a case over the limit that is not "
                             "unusual?",
                       "nl": "Goed voor de eerste gevallen van de check, twee ongewone gevallen. Alleen geeft `{call}` "
                             "{got}, en het moet {want} zijn. Kent de ambtenaar een gewoon geval boven de grens toe?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the desk and the system agree on three of the "
                              "five applicants, and differ on the two unusual cases over the limit. Who decides about "
                              "the exceptions in a system?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding zijn het loket en het systeem het eens over "
                              "drie van de vijf aanvragers; het verschil zit in de twee ongewone gevallen boven de "
                              "grens. Wie beslist over de uitzonderingen in een systeem?"},
        },
    ),
    "moved": FunctionBox(
        name="moved",
        function="moved",
        start=_MO_START,
        solution=_MO,
        visible=[([1150, 1210, 1250, 1300, 1190], 1200, 1250), ([980, 1020, 1100, 1300], 1000, 1200)],
        hidden=_MO_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=moved_picture,
        mistakes=[
            Mistake("above", wrong=_MO_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: you count every income above the old limit, "
                       "including the ones above the new limit, which stay refused. Which incomes cross from refused to "
                       "granted?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt elk inkomen boven de oude grens, ook "
                       "boven de nieuwe grens, en deze blijven geweigerd. Welke inkomens gaan van geweigerd naar "
                       "toegekend?"),
            Mistake("under", wrong=_MO_UNDER,
                    en="`{call}` gives {got}, and it should give {want}: you count every income up to the new limit, "
                       "including the ones the old limit granted already. Which decisions change?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt elk inkomen tot de nieuwe grens, ook "
                       "de inkomens met een toekenning onder de oude grens. Welke beslissingen veranderen?"),
            Mistake("edge", wrong=_MO_EDGE,
                    en="`{call}` gives {got}, and it should give {want}: you leave out the income right at the new "
                       "limit. Is an income equal to the limit granted?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je laat het inkomen precies op de nieuwe grens "
                       "weg. Krijgt een inkomen gelijk aan de grens een toekenning?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for an income whose decision changes: above `old`, and "
                            "at most `new`.",
                      "nl": "Vervang de `...` door de test voor een inkomen met een andere beslissing: boven `old`, en "
                            "hoogstens `new`."},
            "arguments": _args_text("incomes, old, new", {"en": "a list of numbers and two numbers",
                                                           "nl": "een lijst van getallen en twee getallen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count an income when it is above "
                            "`old` and at most `new`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je een inkomen als het boven `old` ligt "
                            "en hoogstens `new` is?"},
            "almost": {"en": "Right for the cases the check shows first, where no income is right at the old limit. "
                             "But `{call}` gives {got}, and it should give {want}. Does the decision change for an "
                             "income equal to the old limit?",
                       "nl": "Goed voor de eerste gevallen van de check, zonder inkomen precies op de oude grens. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Verandert de beslissing voor een "
                             "inkomen gelijk aan de oude grens?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: raising the limit from 1,200 to 1,250 changes 4 "
                              "of the 8 decisions at once. Who made those 4 decisions?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding verandert een grens van 1.250 in plaats van "
                              "1.200 in één keer 4 van de 8 beslissingen. Wie nam deze 4 beslissingen?"},
        },
    ),
    "automatic": FunctionBox(
        name="automatic",
        function="automatic",
        start=_AU_START,
        solution=_AU,
        visible=[(1000, True, False), (1000, True, True)],
        hidden=_AU_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=automatic_picture,
        mistakes=[
            Mistake("all", wrong=_AU_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you bill every person whose records do not "
                       "match, including the people who answered. What happens to an answer in your function?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stuurt elke persoon met gegevens die niet "
                       "kloppen een rekening, ook bij een antwoord. Wat doet een antwoord in jouw functie?"),
            Mistake("inverted", wrong=_AU_INVERTED,
                    en="`{call}` gives {got}, and it should give {want}: you bill the people who answered, and not the "
                       "people who stayed silent. Whom did MiDAS bill by itself?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stuurt de mensen met een antwoord een "
                       "rekening, en niet de mensen zonder antwoord. Wie kreeg van MiDAS uit zichzelf een rekening?"),
            Mistake("either", wrong=_AU_EITHER,
                    en="`{call}` gives {got}, and it should give {want}: you bill every mismatch and every silence. "
                       "The system billed when both held. Which word asks for both at once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stuurt een rekening bij elke afwijking en bij "
                       "elk uitblijvend antwoord. Het systeem stuurde een rekening als allebei klopten. Welk woord "
                       "vraagt om allebei tegelijk?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a bill: the records do not match (`mismatch`), and the "
                            "person did not answer (`answered`).",
                      "nl": "Vervang de `...` door de test voor een rekening: de gegevens kloppen niet (`mismatch`), en "
                            "de persoon gaf geen antwoord (`answered`)."},
            "arguments": _args_text("owed, mismatch, answered", {"en": "a number, and True or False twice",
                                                                 "nl": "een getal, en twee keer True of False"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the test hold when `mismatch` is "
                            "true and `answered` is false?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt de test als `mismatch` waar is en "
                            "`answered` niet?"},
            "almost": {"en": "Right for the cases the check shows first, where the records do not match. But "
                             "`{call}` gives {got}, and it should give {want}. Does a person get a bill when the "
                             "records match?",
                       "nl": "Goed voor de eerste gevallen van de check, met gegevens die niet kloppen. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Krijgt iemand een rekening als de gegevens wel "
                             "kloppen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: two of the five claimants get a bill of five "
                              "times what they owe, without anyone looking at the case. What if the questionnaire "
                              "never reached them?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding krijgen twee van de vijf aanvragers een "
                              "rekening van vijf keer het bedrag, zonder dat iemand naar het geval kijkt. Wat als de "
                              "vragenlijst nooit aankwam?"},
        },
    ),
}

REQUIRED = ["decide", "moved", "automatic", "verify"]

CASES = [
    ("decide", _DE_START, "empty", None),
    ("decide", "", "empty", None),
    ("decide", _DE, "correct", None),
    ("decide", _de("unusual and official"), "correct", None),
    ("decide", _de("official == True and unusual == True"), "correct", None),
    ("decide", _de("official and unusual and True"), "correct", None),
    ("decide", _DE_RULE, "wrong", "machine"),
    ("decide", _DE_EITHER, "wrong", "either"),
    ("decide", _DE_INVERTED, "wrong", "inverted"),
    ("decide", _DE_ANYONE, "almost", None),
    ("decide", _de("official and income < limit + 100"), "almost", None),
    ("decide", _de("not official"), "wrong", None),
    ("decide", _de("official and"), "error", None),
    ("decide", _DE.replace("def decide(income, limit, unusual, official):", "def decide(income, limit, unusual):"),
     "error", "arguments"),
    ("decide", _DE.replace("return ", "answer = "), "wrong", "no-return"),
    ("decide", _DE.replace("    return False\n", "    print(False)\n"), "wrong", "prints"),
    ("decide", _DE + "    more = ...\n", "wrong", "dots-left"),
    ("decide", "x = 1\n", "wrong", "no-function"),
    ("moved", _MO_START, "empty", None),
    ("moved", "", "empty", None),
    ("moved", _MO, "correct", None),
    ("moved", _mo("old < income <= new"), "correct", None),
    ("moved", _mo("income <= new and income > old"), "correct", None),
    ("moved", _mo("not income <= old and income <= new"), "correct", None),
    ("moved", _MO_ABOVE, "wrong", "above"),
    ("moved", _MO_UNDER, "wrong", "under"),
    ("moved", _MO_EDGE, "wrong", "edge"),
    ("moved", _MO_TIES, "almost", None),
    ("moved", _mo("old <= income <= new"), "almost", None),
    ("moved", _mo("income == new"), "wrong", None),
    ("moved", _mo("income > old and"), "error", None),
    ("moved", _MO.replace("def moved(incomes, old, new):", "def moved(incomes, old):"), "error", "arguments"),
    ("moved", _MO.replace("    return count\n", "    answer = count\n"), "wrong", "no-return"),
    ("moved", _MO.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("moved", _MO + "    more = ...\n", "wrong", "dots-left"),
    ("moved", "x = 1\n", "wrong", "no-function"),
    ("automatic", _AU_START, "empty", None),
    ("automatic", "", "empty", None),
    ("automatic", _AU, "correct", None),
    ("automatic", _au("not answered and mismatch"), "correct", None),
    ("automatic", _au("mismatch and answered == False"), "correct", None),
    ("automatic", _au("mismatch == True and not answered"), "correct", None),
    ("automatic", _AU_ALL, "wrong", "all"),
    ("automatic", _AU_INVERTED, "wrong", "inverted"),
    ("automatic", _AU_EITHER, "wrong", "either"),
    ("automatic", _AU_SILENT, "almost", None),
    ("automatic", _au("answered == False"), "almost", None),
    ("automatic", _au("answered"), "wrong", None),
    ("automatic", _au("mismatch and not"), "error", None),
    ("automatic", _AU.replace("def automatic(owed, mismatch, answered):", "def automatic(owed, mismatch):"), "error",
     "arguments"),
    ("automatic", _AU.replace("return ", "answer = "), "wrong", "no-return"),
    ("automatic", _AU.replace("    return 0\n", "    print(0)\n"), "wrong", "prints"),
    ("automatic", _AU + "    more = ...\n", "wrong", "dots-left"),
    ("automatic", "x = 1\n", "wrong", "no-function"),
]
