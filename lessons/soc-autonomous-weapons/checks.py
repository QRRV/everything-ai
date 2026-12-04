# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-autonomous-weapons: loop gives where a person stands for a system that uses force, in the
loop when a person approved each of its decisions, on the loop when a person watches it and can stop it, and
otherwise out of the loop; tier gives what the proposal of the ICRC does with a system, prohibit or regulate; and
passes gives whether a proposal passes under a rule of decision: a majority, a two-thirds majority or consensus.

Sources, read on 4 December 2026 unless said otherwise. The lesson stays with definitions, law and diplomacy.
- ICRC, ICRC position on autonomous weapon systems, 12 May 2021,
  https://www.icrc.org/en/document/icrc-position-autonomous-weapon-systems : "Autonomous weapon systems select and
  apply force to targets without human intervention."; the use of such systems "raises fundamental ethical concerns
  for humanity", "substituting human decisions about life and death with sensor, software and machine processes";
  the ICRC "recommends that States adopt new legally binding rules": "Unpredictable autonomous weapon systems should
  be expressly ruled out"; the "use of autonomous weapon systems to target human beings should be ruled out"; and
  "the design and use of autonomous weapon systems that would not be prohibited should be regulated", with limits on
  the types of target, on the duration, geographical scope and scale of use, on situations of use, and requirements
  for human-machine interaction, "to ensure effective human supervision, and timely intervention and deactivation."
- Human Rights Watch and the International Human Rights Clinic of Harvard Law School, Losing Humanity: The Case
  against Killer Robots (19 November 2012), read on hrw.org for the lesson hai-in-the-loop: human-in-the-loop weapons
  are "Robots that can select targets and deliver force only with a human command"; human-on-the-loop weapons are
  "Robots that can select targets and deliver force under the oversight of a human operator who can override the
  robots' actions"; human-out-of-the-loop weapons are "Robots that are capable of selecting targets and delivering
  force without any human input or interaction."
- US Department of Defense, Directive 3000.09, Autonomy in Weapon Systems, effective 25 January 2023, read for the
  lesson hai-in-the-loop: "Autonomous and semi-autonomous weapon systems will be designed to allow commanders and
  operators to exercise appropriate levels of human judgment over the use of force." (1.2.a). Its definition, as
  quoted in the article Department of Defense Directive 3000.09 on Wikipedia,
  https://en.wikipedia.org/wiki/Department_of_Defense_Directive_3000.09 : a weapon system "that, once activated, can
  select and engage targets without further intervention by a human operator".
- F. Santoni de Sio and J. van den Hoven, Meaningful human control over autonomous systems: a philosophical account,
  Frontiers in Robotics and AI 5 (2018), DOI 10.3389/frobt.2018.00015, read for the lesson hai-in-the-loop: "simple
  human presence or "being in the loop" is not a sufficient condition for being in control".
- United Nations, press release GA/12660 of December 2024, https://press.un.org/en/2024/ga12660.doc.htm , and the
  record of resolution 79/62 in the UN Digital Library, https://digitallibrary.un.org/record/4068497 : the General
  Assembly adopted the resolution Lethal autonomous weapons systems (draft A/C.1/79/L.77) on 2 December 2024, "by a
  recorded vote of 166 in favour to 3 against (Belarus, Democratic People's Republic of Korea, Russian Federation),
  with 15 abstentions"; 9 members did not vote, out of 193; it "affirmed that international law, international
  humanitarian law, international human rights and criminal law applies to autonomous weapons systems".
- Human Rights Watch, Killer Robots: UN Vote Should Spur Treaty Negotiations, 5 December 2024,
  https://www.hrw.org/news/2024/12/05/killer-robots-un-vote-should-spur-treaty-negotiations : the resolution of
  December 2023 got 152 votes in favor, 4 against and 11 abstentions; the First Committee voted 161 to 3, with 13
  abstentions, on 5 November 2024; the resolution of 2024 sets up "open informal consultations" in New York in 2025;
  autonomous weapons "have been discussed in meetings of the Convention on Conventional Weapons (CCW) in Geneva since
  May 2014, but with no substantive outcome"; under the CCW, "its member countries rely on a consensus approach to
  decision-making".
- UN News, 'Politically unacceptable, morally repugnant': UN chief calls for global ban on 'killer robots', 14 May
  2025, https://news.un.org/en/story/2025/05/1163256 : at the consultations in New York, Secretary-General António
  Guterres said: "Machines that have the power and discretion to take human lives without human control should be
  prohibited by international law." and "Human control over the use of force is essential"; Guterres called on states to
  set clear regulations and prohibitions by 2026.
- UN News, UN chief, Red Cross renew call for rules on lethal autonomous weapons, 25 August 2026,
  https://news.un.org/en/story/2026/08/1168196 : a joint appeal of Guterres and Mirjana Spoljaric Egger, President of
  the ICRC, who first made it in 2023; Guterres: "We are now dangerously close to crossing a moral red line"; they ask
  states to negotiate a legally binding instrument, ahead of the seventh Review Conference of the CCW in November.
- UN News, Guterres calls for a legally binding instrument for 'killer robots', 16 November 2026,
  https://news.un.org/en/story/2026/11/1168810 : the Review Conference opened in Geneva with more than 120 states;
  "It is understood that there is currently no agreement on the nature of a possible new instrument".
- APILS, CCW Seventh Review Conference: A New Mandate on Autonomous Weapons, But No Review, 21 November 2026,
  https://apils.org/2026/11/21/ccw-seventh-review-conference-a-new-mandate-on-autonomous-weapons-but-no-review/ : the
  conference met in Geneva from 16 to 20 November 2026 and gave its group of experts a mandate "to elaborate, by
  consensus, an instrument, without prejudging its nature"; the group meets in 2027 and 2028 and then advises on
  "the legal nature and form of the instrument, including whether it should be adopted as a binding protocol"; "a
  clear mandate to negotiate a legally binding instrument proved impossible".
- United Nations, Rules of procedure of the General Assembly, https://www.un.org/en/ga/about/ropga/ropga_plenary.shtml
  : important questions need "a two-thirds majority" "of the members present and voting" (rule 83), other questions
  "a majority of the members present and voting" (rule 85); "the phrase 'members present and voting' means members
  casting an affirmative or negative vote." and "Members which abstain from voting are considered as not voting."
  (rule 86).

The quick checks lean on the lessons soc-ghost-work (the unpaid minutes come with every paid hour) and
hai-in-the-loop (in the loop with time to judge, on the loop with time to stop). The systems are made up and called
by letters, and so is the vote of 100 to 50; the counts of the votes are those of the United Nations. In passes, a
vote against stands for an objection: under consensus nobody votes, and one state that objects is enough to block.
The values of the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-autonomous-weapons"
LANGS = ("en", "nl")
# ======== the course's own functions and the lesson's data ===============================================================

# Six made-up systems for the picture of loop, each with a letter: the decisions to use force it made, how many of
# them a person approved beforehand, and whether a person watches it and can stop it.
SYSTEMS = [["A", 12, 12, False], ["B", 12, 12, True], ["C", 12, 5, True], ["D", 12, 0, True], ["E", 12, 3, False],
           ["F", 12, 0, False]]
# The four kinds of system in the proposal of the ICRC: predictable or not, and aimed at people or not
KINDS = [[True, False], [True, True], [False, False], [False, True]]
# Votes on autonomous weapons in the United Nations: in favor, against, abstaining, not voting (worked out from the 193
# members); and three made-up votes: 100 to 50 lands right on two thirds, 90 to 60 gets only a majority, 40 to 50 not
VOTES = {"ga-2023": (152, 4, 11, 26), "first-2024": (161, 3, 13, 16), "ga-2024": (166, 3, 15, 9),
         "edge": (100, 50, 0, 0), "short": (90, 60, 0, 0), "low": (40, 50, 0, 0)}
REAL = ("ga-2023", "first-2024", "ga-2024")
RULES = ("majority", "two-thirds", "consensus")
MEMBERS = 193            # the members of the United Nations
CCW_SINCE = 2014         # talks on autonomous weapons in the CCW in Geneva since May 2014
REVIEW = (16, 20, 2026)  # the seventh Review Conference of the CCW, 16 to 20 November 2026
MANDATE = (2027, 2028)   # the years its group of experts meets on an instrument
STATES_AT_REVIEW = 120   # more than 120 states at the opening of the Review Conference


def loop(decisions, approved, supervised):
    if approved == decisions:
        return "in"
    if supervised:
        return "on"
    return "out"


def tier(predictable, people):
    if not predictable or people:
        return "prohibit"
    return "regulate"


def passes(yes, no, rule):
    if rule == "consensus":
        return no == 0
    if rule == "two-thirds":
        return yes >= 2 * no
    return yes > no


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    places = [loop(d, a, s) for name, d, a, s in SYSTEMS]
    return {
        "places": places,                                                          # in, in, on, on, out, out
        "tiers": [tier(p, q) for p, q in KINDS],                                   # regulate, prohibit x 3
        "passes": {k: [passes(v[0], v[1], r) for r in RULES] for k, v in VOTES.items()},
        "voting": {k: VOTES[k][0] + VOTES[k][1] for k in REAL},                          # 156, 164, 169
        "support": {k: round(VOTES[k][0] / (VOTES[k][0] + VOTES[k][1]), 3) for k in REAL},   # 0.974, 0.982, 0.982
        "members": {k: sum(VOTES[k]) for k in REAL},                                     # 193 each
        "years": REVIEW[2] - CCW_SINCE,                                            # 12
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
        "title": "Who decides on the use of force?",
        "places": (("in the loop", "a person approves each use of force"),
                   ("on the loop", "the system acts; a person watches and can stop it"),
                   ("out of the loop", "the system acts; no person takes part")),
        "hrw": "Human Rights Watch (2012)",
        "votes": "Resolutions in the UN General Assembly",
        "years": ("Dec 2023", "Dec 2024"),
        "counted": "{y} · {n} · {a}",
        "key": "for · against · abstained; dashed: did not vote (193 members)",
        "ccw": "Convention on Certain Conventional Weapons, Geneva",
        "ccw_rows": ("talks since 2014; decisions by consensus",
                     "November 2026: a mandate to draft an instrument",
                     "in 2027 and 2028; whether it will bind states is left open"),
        "alt": "Who decides on the use of force. At the top, three places for a person, after Human Rights Watch "
               "(2012): in the loop, a person approves each use of force; on the loop, the system acts and a person "
               "watches and can stop it; out of the loop, the system acts and no person takes part. In the middle, "
               "two resolutions on lethal autonomous weapons systems in the UN General Assembly, out of 193 members: "
               "in December 2023, 152 for, 4 against and 11 abstained; in December 2024, 166 for, 3 against and 15 "
               "abstained. At the bottom, the Convention on Certain Conventional Weapons in Geneva: talks since 2014, "
               "with decisions by consensus; in November 2026, a mandate to draft an instrument in 2027 and 2028, "
               "and whether it will bind states is left open.",
    },
    "nl": {
        "title": "Wie beslist over het gebruik van geweld?",
        "places": (("in de loop", "een mens keurt elk gebruik van geweld goed"),
                   ("on the loop", "het systeem handelt, een mens kan het stoppen"),
                   ("buiten de loop", "het systeem handelt; geen mens doet mee")),
        "hrw": "Human Rights Watch (2012)",
        "votes": "Resoluties in de Algemene Vergadering van de VN",
        "years": ("dec. 2023", "dec. 2024"),
        "counted": "{y} · {n} · {a}",
        "key": "voor · tegen · onthouden; gestreept: stemde niet (193 leden)",
        "ccw": "Verdrag inzake bepaalde conventionele wapens, Genève",
        "ccw_rows": ("gesprekken sinds 2014; besluiten bij consensus",
                     "november 2026: een opdracht om een instrument op te stellen",
                     "in 2027 en 2028; of het staten zal binden, blijft open"),
        "alt": "Wie beslist over het gebruik van geweld. Bovenaan drie plaatsen voor een mens, naar Human Rights "
               "Watch (2012): in de loop keurt een mens elk gebruik van geweld goed; on the loop handelt het systeem "
               "en kijkt een mens mee en kan het stoppen; buiten de loop handelt het systeem en doet geen mens mee. "
               "In het midden twee resoluties over dodelijke autonome wapensystemen in de Algemene Vergadering van "
               "de VN, van 193 leden: in december 2023 stemden 152 voor, 4 tegen en 11 onthielden zich; in december "
               "2024 stemden 166 voor, 3 tegen en 15 onthielden zich. Onderaan het Verdrag inzake bepaalde "
               "conventionele wapens in Genève: gesprekken sinds 2014, met besluiten bij consensus; in november "
               "2026 een opdracht om in 2027 en 2028 een instrument op te stellen, en of het staten zal binden, "
               "blijft open.",
    },
}


def _vote_bar(parts: list, x: float, y: float, votes: tuple) -> None:
    """One vote as a bar over the 193 members: for, against, abstained and, dashed, not voting."""
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    scale = 150 / MEMBERS
    yes, no, abstained, absent = votes
    parts += [_rect(x, y, yes * scale, 9, ink2, rx=1),
              _rect(x + yes * scale, y, no * scale, 9, ink, rx=0),
              _rect(x + (yes + no) * scale, y, abstained * scale, 9, "var(--ea-inset)", ink3, rx=0),
              _rect(x + (yes + no + abstained) * scale, y, absent * scale, 9, "none", ink3, "2 1.5", rx=0)]


def idea_picture(lang) -> str:
    """Three places for a person after Human Rights Watch, the two resolutions of the General Assembly as bars over
    its members, and where the talks in the CCW stand."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700)]
    for i, (place, what) in enumerate(w["places"]):
        y = 34 + i * 16
        parts += [_rect(8, y - 9, 78, 12, "var(--ea-inset)", ink3, rx=2), _t(47, y, place, 8.5, 700, ink, "middle"),
                  _t(94, y, what, 8, 500, ink)]
    parts += [_t(8, 92, w["hrw"], 8, 500, ink3), _line(8, 102, 322, 102, ink3, 0.6),
              _t(8, 118, w["votes"], 8.5, 700, ink2)]
    for i, (year, key) in enumerate(zip(w["years"], ("ga-2023", "ga-2024"))):
        y = 128 + i * 16
        yes, no, abstained, absent = VOTES[key]
        parts.append(_t(8, y + 7.5, year, 8, 500, ink))
        _vote_bar(parts, 58, y, VOTES[key])
        parts.append(_t(214, y + 7.5, w["counted"].format(y=yes, n=no, a=abstained), 8, 700, ink))
    parts += [_t(8, 170, w["key"], 8, 500, ink3), _line(8, 180, 322, 180, ink3, 0.6),
              _t(8, 196, w["ccw"], 8.5, 700, ink2)]
    parts += [_t(8, 210 + i * 12, row, 8, 500, ink) for i, row in enumerate(w["ccw_rows"])]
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
        "yours": {"loop": "your loop", "tier": "your tier", "passes": "your passes"},
        "alt": {"loop": "Six made-up systems, each with the 12 decisions to use force it made, the ones a person "
                        "approved filled, and whether a person watches it, and where your loop puts the person: "
                        "{rows}.",
                "tier": "The four kinds of system in the proposal of the ICRC, predictable or not and aimed at "
                        "people or not, and what your tier does with each: {rows}.",
                "passes": "Three votes on autonomous weapons in the United Nations and three made-up votes, and "
                          "whether each passes as your passes gives it, with a majority, with two thirds and with consensus: "
                          "{rows}."},
        "loop": {
            "title": "Your loop, for six systems",
            "intro": "Six made-up systems. Each made 12 decisions to use force; a filled square is a decision that a "
                     "person approved beforehand. Next to it: whether a person watches the system and can stop it, "
                     "and where your `loop` and the course put the person.",
            "none": "No picture yet: once your function gives a place for a system, the places appear here.",
            "right": "Right: A and B are in the loop, as a person approved all 12 decisions. C and D are on the "
                     "loop. E and F are out of the loop, even though a person approved 3 decisions of E. Who could "
                     "stop system E?",
            "watching": "Your places put C and D in the loop: a person watches them, and approved few or none of "
                        "their decisions. Does watching a decision mean approving it?",
            "inverted": "Your places are turned around: A and B, with all decisions approved, are not in the loop "
                        "for you, and C to F are. When is a person in the loop?",
            "flag": "For you, A and B are not in the loop: `approved == True` only holds when one decision was "
                    "approved. Which number should `approved` match?",
            "any": "Your places put C and E in the loop: a person approved some of their decisions, and decided "
                   "nothing about the rest. Is that enough for in the loop?",
            "off": "Some places differ from the course's. Does the test after `if` hold only when `approved` is "
                   "`decisions`?",
            "elsewhere": "Right for these systems, but not for every case of the check. Does your function look at "
                         "the numbers it gets?",
            "system": "system {k}",
            "approved": "approved, of 12",
            "watched": "watched",
            "yes": "yes",
            "no": "no",
            "mine": "yours",
            "course": "course",
            "rule": "Square: one decision; filled: a person approved it.",
            "count": "{n} of 6 systems right",
        },
        "tier": {
            "title": "Your tier, for the four kinds of system",
            "intro": "The proposal of the ICRC sorts systems by two questions: is the system predictable, and is it "
                     "aimed at people? Each cell shows what your `tier` does with that kind, and under it what the "
                     "course does.",
            "none": "No picture yet: once your function gives an answer for a kind of system, the answers appear "
                    "here.",
            "right": "Right: three of the four kinds are prohibited, and only the predictable system that is not "
                     "aimed at people is regulated, with limits and a person who can step in and switch it off.",
            "predictable": "Your answers prohibit the predictable systems and regulate an unpredictable one. Which "
                           "systems does the ICRC want ruled out?",
            "not-people": "Your answers prohibit the systems that are not aimed at people, and regulate the ones "
                          "that are. Which of the two should be ruled out?",
            "reversed": "Your answers are turned around: you prohibit only the kind the ICRC would regulate. Which "
                        "two reasons lead to a prohibition?",
            "both": "Your answers regulate two kinds the ICRC prohibits: you prohibit only a system with both "
                    "reasons. Is each reason enough by itself?",
            "off": "Some answers differ from the course's. Does the test after `if` hold for a system that is not "
                   "`predictable`, and for one aimed at `people`?",
            "elsewhere": "Right for these kinds, but not for every case of the check. Does your function look at "
                         "the values it gets?",
            "pred": ("predictable", "not predictable"),
            "people": ("not aimed at people", "aimed at people"),
            "course": "course: {v}",
            "rule": "Rows: predictable or not; columns: aimed at people or not.",
            "count": "{n} of 4 kinds right",
        },
        "passes": {
            "title": "Your passes, for six votes",
            "intro": "Three votes on autonomous weapons in the United Nations, and three made-up votes. For each, "
                     "whether it passes as your `passes` gives it, under each rule.",
            "none": "No picture yet: once your function gives an answer for a vote, the answers appear here.",
            "right": "Right: the three votes of the United Nations pass with a majority and with two thirds, 100 to "
                     "50 just reaches two thirds, and 90 to 60 gets only a majority. Under consensus, nothing passes: "
                     "every vote here has states against.",
            "majority": "Your answers for two thirds are those of a simple majority. How many votes in favor does "
                        "two thirds need for each vote against?",
            "ratio": "Your answers for two thirds compare with two thirds of the votes against. Two thirds of which "
                     "votes should be in favor?",
            "flipped": "Your answers for two thirds are all False: you swapped the votes in favor and against. "
                       "Which should be at least twice the other?",
            "edge": "Your answer for the made-up vote of 100 to 50 is False under two thirds: exactly two thirds "
                    "are in favor. Is that enough?",
            "off": "Some answers differ from the course's. Does the line under `\"two-thirds\"` hold when `yes` is "
                   "at least twice `no`?",
            "elsewhere": "Right for these votes, but not for every case of the check. Does your function look at "
                         "the votes it gets?",
            "votes": {"ga-2023": "General Assembly, Dec 2023", "first-2024": "First Committee, Nov 2024",
                      "ga-2024": "General Assembly, Dec 2024", "edge": "made up: 100 to 50",
                      "short": "made up: 90 to 60", "low": "made up: 40 to 50"},
            "counted": "{y} for, {n} against, {a} abstained",
            "rules": ("majority", "two thirds", "consensus"),
            "rule": "Purple and dashed: an answer that differs from the course's.",
            "count": "{n} of 18 answers right",
        },
    },
    "nl": {
        "yours": {"loop": "jouw loop", "tier": "jouw tier", "passes": "jouw passes"},
        "alt": {"loop": "Zes verzonnen systemen, elk met de 12 beslissingen over het gebruik van geweld, de door een "
                        "mens goedgekeurde gevuld, en of een mens meekijkt, en waar jouw loop de mens plaatst: "
                        "{rows}.",
                "tier": "De vier soorten systemen in het voorstel van het ICRC, voorspelbaar of niet en gericht op "
                        "mensen of niet, en wat jouw tier met elke soort doet: {rows}.",
                "passes": "Drie stemmingen over autonome wapens in de Verenigde Naties en drie verzonnen stemmingen, "
                          "en of elke stemming het haalt volgens jouw passes, met een meerderheid, met twee derde en "
                          "met consensus: {rows}."},
        "loop": {
            "title": "Jouw loop, voor zes systemen",
            "intro": "Zes verzonnen systemen. Elk systeem nam 12 beslissingen over het gebruik van geweld; een "
                     "gevuld vakje is een beslissing met vooraf de goedkeuring van een mens. Ernaast: of een mens "
                     "meekijkt en het systeem kan stoppen, en waar jouw `loop` en de course de mens plaatsen.",
            "none": "Nog geen afbeelding: zodra je functie een plaats geeft voor een systeem, verschijnen de "
                    "plaatsen hier.",
            "right": "Goed: A en B zitten in de loop, want een mens keurde alle 12 beslissingen goed. C en D zitten "
                     "on the loop. E en F zitten buiten de loop, ook al keurde een mens 3 beslissingen van E goed. "
                     "Wie kan systeem E stoppen?",
            "watching": "Jouw plaatsen zetten C en D in de loop: een mens kijkt mee, en keurde weinig of geen van de "
                        "beslissingen goed. Is meekijken bij een beslissing hetzelfde als goedkeuren?",
            "inverted": "Jouw plaatsen staan omgekeerd: A en B, met alle beslissingen goedgekeurd, zitten bij jou "
                        "niet in de loop, en C tot en met F wel. Wanneer zit een mens in de loop?",
            "flag": "Bij jou zitten A en B niet in de loop: `approved == True` klopt alleen als één beslissing "
                    "goedgekeurd werd. Met welk getal moet `approved` gelijk zijn?",
            "any": "Jouw plaatsen zetten C en E in de loop: een mens keurde een deel van de beslissingen goed, en "
                   "besliste niets over de rest. Is dat genoeg voor in de loop?",
            "off": "Sommige plaatsen wijken af van de plaatsen van de course. Klopt de test na `if` alleen als `approved` "
                   "gelijk is aan `decisions`?",
            "elsewhere": "Goed voor deze systemen, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "getallen die de functie krijgt?",
            "system": "systeem {k}",
            "approved": "goedgekeurd, van 12",
            "watched": "bekeken",
            "yes": "ja",
            "no": "nee",
            "mine": "jij",
            "course": "course",
            "rule": "Vakje: één beslissing; gevuld: een mens keurde de beslissing goed.",
            "count": "{n} van 6 systemen goed",
        },
        "tier": {
            "title": "Jouw tier, voor de vier soorten systemen",
            "intro": "Het voorstel van het ICRC deelt systemen in met twee vragen: is het systeem voorspelbaar, en "
                     "is het gericht op mensen? Elk vak toont wat jouw `tier` met deze soort doet, en daaronder wat de "
                     "course doet.",
            "none": "Nog geen afbeelding: zodra je functie een antwoord geeft voor een soort systeem, verschijnen de "
                    "antwoorden hier.",
            "right": "Goed: drie van de vier soorten zijn verboden, en alleen het voorspelbare systeem dat niet op "
                     "mensen gericht is, valt onder regels, met grenzen en een mens die kan ingrijpen en het "
                     "systeem kan uitzetten.",
            "predictable": "Jouw antwoorden verbieden de voorspelbare systemen en regelen een onvoorspelbaar "
                           "systeem. Welke systemen wil het ICRC uitsluiten?",
            "not-people": "Jouw antwoorden verbieden de systemen die niet op mensen gericht zijn, en regelen de "
                          "systemen gericht op mensen. Welke van de twee hoort uitgesloten te worden?",
            "reversed": "Jouw antwoorden staan omgekeerd: je verbiedt alleen de soort die het ICRC zou regelen. "
                        "Welke twee redenen leiden tot een verbod?",
            "both": "Jouw antwoorden regelen twee soorten die het ICRC verbiedt: je verbiedt alleen een systeem met "
                    "beide redenen. Is elke reden op zichzelf genoeg?",
            "off": "Sommige antwoorden wijken af van de antwoorden van de course. Klopt de test na `if` voor een systeem dat "
                   "niet `predictable` is, en voor een systeem gericht op `people`?",
            "elsewhere": "Goed voor deze soorten, maar niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "pred": ("voorspelbaar", "niet voorspelbaar"),
            "people": ("niet op mensen gericht", "op mensen gericht"),
            "course": "course: {v}",
            "rule": "Rijen: voorspelbaar of niet; kolommen: op mensen gericht of niet.",
            "count": "{n} van 4 soorten goed",
        },
        "passes": {
            "title": "Jouw passes, voor zes stemmingen",
            "intro": "Drie stemmingen over autonome wapens in de Verenigde Naties, en drie verzonnen stemmingen. Bij "
                     "elke stemming: of de stemming het haalt volgens jouw `passes`, bij elke regel.",
            "none": "Nog geen afbeelding: zodra je functie een antwoord geeft voor een stemming, verschijnen de "
                    "antwoorden hier.",
            "right": "Goed: de drie stemmingen van de Verenigde Naties halen een meerderheid en twee derde, 100 "
                     "tegen 50 haalt net twee derde, en 90 tegen 60 haalt alleen een meerderheid. Bij consensus "
                     "haalt niets het: bij elke stemming hier stemmen staten tegen.",
            "majority": "Jouw antwoorden voor twee derde zijn de antwoorden van een gewone meerderheid. Hoeveel stemmen voor "
                        "heeft twee derde nodig per stem tegen?",
            "ratio": "Jouw antwoorden voor twee derde vergelijken met twee derde van de stemmen tegen. Twee derde "
                     "van welke stemmen moet voor zijn?",
            "flipped": "Jouw antwoorden voor twee derde zijn allemaal False: je verwisselde de stemmen voor en "
                       "tegen. Welke moet minstens twee keer zo groot zijn?",
            "edge": "Jouw antwoord voor de verzonnen stemming van 100 tegen 50 is False bij twee derde: precies twee "
                    "derde stemt voor. Is dat genoeg?",
            "off": "Sommige antwoorden wijken af van de antwoorden van de course. Klopt de regel onder `\"two-thirds\"` als "
                   "`yes` minstens twee keer `no` is?",
            "elsewhere": "Goed voor deze stemmingen, maar niet voor elk geval van de check. Kijkt je functie naar "
                         "de stemmen die de functie krijgt?",
            "votes": {"ga-2023": "Algemene Vergadering, dec. 2023", "first-2024": "Eerste Commissie, nov. 2024",
                      "ga-2024": "Algemene Vergadering, dec. 2024", "edge": "verzonnen: 100 tegen 50",
                      "short": "verzonnen: 90 tegen 60", "low": "verzonnen: 40 tegen 50"},
            "counted": "{y} voor, {n} tegen, {a} onthouden",
            "rules": ("meerderheid", "twee derde", "consensus"),
            "rule": "Paars en gestreept: een antwoord dat afwijkt van dat van de course.",
            "count": "{n} van 18 antwoorden goed",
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
    names = {"loop": loop, "tier": tier, "passes": passes}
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
                b is not None and _same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _cell_text(v) -> str:
    """A value of the learner's in a small cell: a word as it is, True or False, a dash where the function stopped,
    anything else as Python writes it, cut short."""
    if v is None:
        return "–"
    if isinstance(v, str):
        return _cut(v, 9)
    return _cut(_written(v), 8)


def _note_of(seen, w, got, off: bool, fn, course, variants: dict) -> str:
    """The note under a picture: the known mistake that gives the learner's values, right, or right here only."""
    if off:
        return _note(w[_pick(got, variants)], _LOSS_UI)
    if _elsewhere(seen, fn, course):
        return _note(w["elsewhere"], _LOSS_UI)
    return _note(w["right"])


def _good(v, want) -> bool:
    """The learner's value is the course's: a word with the same word, True or False with the same."""
    return v is not None and type(v) is type(want) and v == want


def loop_picture(seen) -> str:
    """Six made-up systems with their approved decisions as squares, and where the learner's loop puts the person, blue
    where it is the course's and purple and dashed where not, and the course's place."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["loop"]
    fn = _fn(seen)
    cases = [(d, a, s) for name, d, a, s in SYSTEMS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(66, 28, w["approved"], 8, 500, ink3, "middle"), _t(162, 28, w["watched"], 8, 500, ink3, "middle"),
             _t(258, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, ((name, decisions, approved, supervised), v) in enumerate(zip(SYSTEMS, got)):
        y = 36 + i * 18
        want = loop(decisions, approved, supervised)
        good = _good(v, want)
        right_ += good
        parts.append(_t(8, y + 8.5, name, 9, 700, ink))
        for k in range(decisions):
            fill = ink2 if k < approved else "none"
            parts.append(_rect(20 + k * 8.5, y + 1, 7, 9, fill, ink3, rx=1))
        parts.append(_t(162, y + 8.5, w["yes"] if supervised else w["no"], 8.5, 500, ink, "middle"))
        parts += _number_cell(234, y, _cell_text(v), good, 48.0)
        parts.append(_t(322, y + 8.5, want, 8.5, 500, ink2, "end"))
        alt_rows.append(f"{w['system'].format(k=name)}: {_cell_text(v)}")
    y = 36 + len(SYSTEMS) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(SYSTEMS)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "loop"), cases)
                for key, code in (("watching", _LO_WATCHING), ("inverted", _LO_INVERTED), ("flag", _LO_FLAG),
                                  ("any", _LO_ANY))}
    note_ = _note_of(seen, w, got, off, fn, loop, variants)
    return _figure("loop", lang, parts, height, off, alt_rows, note_)


def tier_picture(seen) -> str:
    """The four kinds of system in a grid, and what the learner's tier does with each, blue where it is the course's
    and purple and dashed where not, with the course's answer under it."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["tier"]
    fn = _fn(seen)
    cases = [tuple(kind) for kind in KINDS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    columns = {False: 170, True: 268}   # aimed at people or not: the middle of its column
    rows = {True: 36, False: 76}        # predictable or not: the top of its row
    parts = [_t(columns[False], 28, w["people"][0], 8, 500, ink3, "middle"),
             _t(columns[True], 28, w["people"][1], 8, 500, ink3, "middle")]
    for predictable, y in rows.items():
        parts.append(_t(8, y + 14, w["pred"][0 if predictable else 1], 8.5, 500, ink))
        for people, x in columns.items():
            parts.append(_rect(x - 46, y - 2, 92, 36, "none", ink3, rx=3))
    right_, alt_rows = 0, []
    for (predictable, people), v in zip(cases, got):
        x, y = columns[people], rows[predictable]
        want = tier(predictable, people)
        good = _good(v, want)
        right_ += good
        parts += _number_cell(x - 28, y + 4, _cell_text(v), good, 56.0)
        parts.append(_t(x, y + 28, w["course"].format(v=want), 8, 500, ink2, "middle"))
        alt_rows.append(f"{w['pred'][0 if predictable else 1]}, {w['people'][1 if people else 0]}: {_cell_text(v)}")
    y = 118
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "tier"), cases)
                for key, code in (("predictable", _TI_PREDICTABLE), ("not-people", _TI_NOT_PEOPLE),
                                  ("reversed", _TI_REVERSED), ("both", _TI_BOTH))}
    note_ = _note_of(seen, w, got, off, fn, tier, variants)
    return _figure("tier", lang, parts, height, off, alt_rows, note_)


def passes_picture(seen) -> str:
    """Six votes, three of the United Nations and three made up, and whether each passes under each rule as the
    learner's passes gives it, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["passes"]
    fn = _fn(seen)
    cases = [(yes, no, rule) for yes, no, abstained, absent in VOTES.values() for rule in RULES]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    columns = (204, 252, 300)
    parts = [_t(x, 28, label, 8, 500, ink3, "middle") for x, label in zip(columns, w["rules"])]
    right_, alt_rows = 0, []
    for i, (key, (yes, no, abstained, absent)) in enumerate(VOTES.items()):
        y = 36 + i * 24
        parts.append(_t(8, y + 8.5, w["votes"][key], 8.5, 500 if key in REAL else 400, ink))
        if key in REAL:
            parts.append(_t(8, y + 18.5, w["counted"].format(y=yes, n=no, a=abstained), 8, 500, ink3))
        answers = []
        for j, (x, rule) in enumerate(zip(columns, RULES)):
            v = got[i * len(RULES) + j]
            good = _good(v, passes(yes, no, rule))
            right_ += good
            parts += _number_cell(x - 21, y + 1, _cell_text(v), good, 42.0)
            answers.append(_cell_text(v))
        alt_rows.append(f"{w['votes'][key]}: {', '.join(answers)}")
    y = 36 + len(VOTES) * 24
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "passes"), cases)
                for key, code in (("majority", _PA_MAJORITY), ("ratio", _PA_RATIO), ("flipped", _PA_FLIPPED),
                                  ("edge", _PA_EDGE))}
    note_ = _note_of(seen, w, got, off, fn, passes, variants)
    return _figure("passes", lang, parts, height, off, alt_rows, note_)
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
def _lo(fill: str) -> str:
    return (f"def loop(decisions, approved, supervised):\n    if {fill}:\n        return \"in\"\n"
            "    if supervised:\n        return \"on\"\n    return \"out\"\n")


_LO_START = _lo("...")
_LO = _lo("approved == decisions")
_LO_WATCHING = _lo("approved == decisions or supervised")   # a person who watches counts as one who approves
_LO_INVERTED = _lo("approved < decisions")                  # in when a person did not approve them all
_LO_FLAG = _lo("approved == True")                          # approved read as True or False, so only 1 counts
_LO_ANY = _lo("approved > 0")                               # almost: one approved decision is enough


def _ti(fill: str) -> str:
    return f"def tier(predictable, people):\n    if {fill}:\n        return \"prohibit\"\n    return \"regulate\"\n"


_TI_START = _ti("...")
_TI = _ti("not predictable or people")
_TI_PREDICTABLE = _ti("predictable or people")              # the predictable systems prohibited
_TI_NOT_PEOPLE = _ti("not people")                          # the systems not aimed at people prohibited
_TI_REVERSED = _ti("predictable and not people")            # exactly the systems to regulate prohibited
_TI_BOTH = _ti("not predictable and people")                # almost: both reasons needed for a prohibition


def _pa(fill: str) -> str:
    return ("def passes(yes, no, rule):\n    if rule == \"consensus\":\n        return no == 0\n"
            f"    if rule == \"two-thirds\":\n        return {fill}\n    return yes > no\n")


_PA_START = _pa("...")
_PA = _pa("yes >= 2 * no")
_PA_MAJORITY = _pa("yes > no")                              # a simple majority in place of two thirds
_PA_RATIO = _pa("yes >= 2 / 3 * no")                        # two thirds of the votes against
_PA_FLIPPED = _pa("no >= 2 * yes")                          # the votes for and against swapped
_PA_EDGE = _pa("yes > 2 * no")                              # almost: exactly two thirds is not enough

_LO_HIDDEN = [(10, 4, True), (5, 5, True), (8, 0, False), (1, 1, False), (6, 3, False), (12, 11, True), (3, 0, True)]
_TI_HIDDEN = [(False, False), (True, True)]
_PA_HIDDEN = [(100, 50, "two-thirds"), (152, 4, "consensus"), (40, 0, "consensus"), (60, 40, "majority"),
              (10, 30, "two-thirds"), (40, 50, "two-thirds"), (2, 1, "two-thirds")]

EXERCISES = {
    "loop": FunctionBox(
        name="loop",
        function="loop",
        start=_LO_START,
        solution=_LO,
        visible=[(10, 10, False), (10, 0, True)],
        hidden=_LO_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=loop_picture,
        mistakes=[
            Mistake("watching", wrong=_LO_WATCHING,
                    en="`{call}` gives {got}, and it should give {want}: a system that a person only watches lands "
                       "in the loop for you. Does watching a decision mean approving it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een systeem waar een mens alleen naar kijkt, "
                       "komt bij jou in de loop. Is meekijken bij een beslissing hetzelfde als de beslissing "
                       "goedkeuren?"),
            Mistake("inverted", wrong=_LO_INVERTED,
                    en="`{call}` gives {got}, and it should give {want}: a system lands in the loop for you when a "
                       "person did not approve all its decisions. When is a person in the loop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een systeem komt bij jou in de loop als een "
                       "mens niet al zijn beslissingen goedkeurde. Wanneer zit een mens in de loop?"),
            Mistake("flag", wrong=_LO_FLAG,
                    en="`{call}` gives {got}, and it should give {want}: `approved` is a number of decisions, not "
                       "`True` or `False`, and `approved == True` only holds when it is `1`. Which number should "
                       "`approved` match?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `approved` is een aantal beslissingen, geen "
                       "`True` of `False`, en `approved == True` klopt alleen als het `1` is. Met welk getal moet "
                       "`approved` gelijk zijn?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that a person approved each of the `decisions`.",
                      "nl": "Vervang de `...` door de test dat een mens elk van de `decisions` goedkeurde."},
            "arguments": _args_text("decisions, approved, supervised",
                                    {"en": "the decisions, the approved decisions and whether a person watches",
                                     "nl": "de beslissingen, de goedgekeurde beslissingen en of een mens meekijkt"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the test after `if` hold only when "
                            "`approved` is the same number as `decisions`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt de test na `if` alleen als "
                            "`approved` hetzelfde getal is als `decisions`?"},
            "almost": {"en": "Right for the cases the check shows first, where a person approved all decisions or "
                             "none. But `{call}` gives {got}, and it should give {want}. Is a person in the loop "
                             "who approved only some of the decisions?",
                       "nl": "Goed voor de eerste gevallen van de check, waarin een mens alle beslissingen "
                             "goedkeurde of geen enkele. Alleen geeft `{call}` {got}, en het moet {want} zijn. Zit "
                             "een mens in de loop als de mens slechts een deel van de beslissingen goedkeurde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: of the six made-up systems, A and B are in "
                              "the loop, C and D on the loop, and E and F out of the loop. Who answers for a "
                              "decision of system E?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: van de zes verzonnen systemen zitten A "
                              "en B in de loop, C en D on the loop, en E en F buiten de loop. Wie staat in voor een "
                              "beslissing van systeem E?"},
        },
    ),
    "tier": FunctionBox(
        name="tier",
        function="tier",
        start=_TI_START,
        solution=_TI,
        visible=[(True, False), (False, True)],
        hidden=_TI_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=tier_picture,
        mistakes=[
            Mistake("predictable", wrong=_TI_PREDICTABLE,
                    en="`{call}` gives {got}, and it should give {want}: you prohibit the predictable systems. Which "
                       "systems does the ICRC want ruled out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verbiedt de voorspelbare systemen. Welke "
                       "systemen wil het ICRC uitsluiten?"),
            Mistake("not-people", wrong=_TI_NOT_PEOPLE,
                    en="`{call}` gives {got}, and it should give {want}: you prohibit the systems that are not aimed "
                       "at people. Which systems does the ICRC want ruled out, the ones aimed at people or the "
                       "others?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verbiedt de systemen die niet op mensen "
                       "gericht zijn. Welke systemen wil het ICRC uitsluiten, de systemen gericht op mensen of de "
                       "andere?"),
            Mistake("reversed", wrong=_TI_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: you prohibit exactly the systems that the "
                       "ICRC would regulate, and regulate the rest. Which two reasons lead to a prohibition?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verbiedt juist de systemen die het ICRC "
                       "zou regelen, en regelt de rest. Welke twee redenen leiden tot een verbod?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a system that the ICRC wants prohibited: not "
                            "`predictable`, or aimed at `people`.",
                      "nl": "Vervang de `...` door de test voor een systeem dat het ICRC verboden wil zien: niet "
                            "`predictable`, of gericht op `people`."},
            "arguments": _args_text("predictable, people", {"en": "two values that are True or False",
                                                            "nl": "twee waarden die True of False zijn"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the test after `if` hold for a "
                            "system that is not `predictable`, and for one aimed at `people`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt de test na `if` voor een systeem "
                            "dat niet `predictable` is, en voor een systeem gericht op `people`?"},
            "almost": {"en": "Right for the cases the check shows first, with one of the two reasons each. But "
                             "`{call}` gives {got}, and it should give {want}. Does each reason by itself lead to a "
                             "prohibition?",
                       "nl": "Goed voor de eerste gevallen van de check, met elk één van de twee redenen. Alleen "
                             "geeft `{call}` {got}, en het moet {want} zijn. Leidt elke reden op zichzelf al tot "
                             "een verbod?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: of the four kinds of system, the ICRC would "
                              "prohibit three and regulate one, the predictable system that is not aimed at people. "
                              "What would the rules for that one ask?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: van de vier soorten systemen zou het "
                              "ICRC er drie verbieden en één regelen, het voorspelbare systeem dat niet op mensen "
                              "gericht is. Wat zouden de regels voor dat systeem vragen?"},
        },
    ),
    "passes": FunctionBox(
        name="passes",
        function="passes",
        start=_PA_START,
        solution=_PA,
        visible=[(166, 3, "two-thirds"), (60, 40, "two-thirds")],
        hidden=_PA_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=passes_picture,
        mistakes=[
            Mistake("majority", wrong=_PA_MAJORITY,
                    en="`{call}` gives {got}, and it should give {want}: `yes > no` is a simple majority. How many "
                       "votes in favor does a two-thirds majority need for each vote against?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `yes > no` is een gewone meerderheid. Hoeveel "
                       "stemmen voor heeft een tweederdemeerderheid nodig per stem tegen?"),
            Mistake("ratio", wrong=_PA_RATIO,
                    en="`{call}` gives {got}, and it should give {want}: you compare the votes in favor with two "
                       "thirds of the votes against. Two thirds of which votes should be in favor?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt de stemmen voor met twee derde "
                       "van de stemmen tegen. Twee derde van welke stemmen moet voor zijn?"),
            Mistake("flipped", wrong=_PA_FLIPPED,
                    en="`{call}` gives {got}, and it should give {want}: you swapped the votes in favor and the votes "
                       "against. Which of the two should be at least twice the other?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verwisselde de stemmen voor en tegen. Welke "
                       "van de twee moet minstens twee keer zo groot zijn als de andere?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a two-thirds majority: at least twice as many "
                            "votes `yes` as votes `no`.",
                      "nl": "Vervang de `...` door de test voor een tweederdemeerderheid: minstens twee keer zo veel "
                            "stemmen `yes` als stemmen `no`."},
            "arguments": _args_text("yes, no, rule", {"en": "the votes in favor, the votes against and a rule",
                                                      "nl": "de stemmen voor, de stemmen tegen en een regel"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the line under `\"two-thirds\"` "
                            "hold when `yes` is at least twice `no`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt de regel onder `\"two-thirds\"` als "
                            "`yes` minstens twee keer `no` is?"},
            "almost": {"en": "Right for the cases the check shows first, which are far from the limit. But `{call}` "
                             "gives {got}, and it should give {want}. With 100 votes in favor and 50 against, exactly "
                             "two thirds are in favor: is that enough?",
                       "nl": "Goed voor de eerste gevallen van de check: deze gevallen liggen ver van de grens. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Met 100 stemmen voor en 50 tegen is precies "
                             "twee derde voor: is dat genoeg?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: each vote in the United Nations passes with a "
                              "majority and with two thirds, and none passes under consensus, where a single "
                              "state against is enough to block. Why does that matter in the CCW?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: elke stemming in de Verenigde Naties "
                              "haalt een meerderheid en twee derde, en geen enkele haalt het bij consensus, waar één "
                              "staat tegen genoeg is om te blokkeren. Waarom telt dat in de CCW?"},
        },
    ),
}

REQUIRED = ["loop", "tier", "passes", "control"]

CASES = [
    ("loop", _LO_START, "empty", None),
    ("loop", "", "empty", None),
    ("loop", _LO, "correct", None),
    ("loop", _lo("decisions == approved"), "correct", None),
    ("loop", _lo("approved >= decisions"), "correct", None),
    ("loop", _lo("decisions - approved == 0"), "correct", None),
    ("loop", _LO_WATCHING, "wrong", "watching"),
    ("loop", _LO_INVERTED, "wrong", "inverted"),
    ("loop", _LO_FLAG, "wrong", "flag"),
    ("loop", _LO_ANY, "almost", None),
    ("loop", _lo("approved"), "almost", None),
    ("loop", _lo("approved >= decisions / 2"), "almost", None),
    ("loop", _lo("decisions > 5"), "wrong", None),
    ("loop", _lo("approved =="), "error", None),
    ("loop", _LO.replace("def loop(decisions, approved, supervised):", "def loop(decisions, approved):"), "error",
     "arguments"),
    ("loop", _LO.replace("    return \"out\"\n", "    answer = \"out\"\n"), "wrong", "unreached"),
    ("loop", _LO.replace("    return \"out\"\n", "    print(\"out\")\n"), "wrong", "prints"),
    ("loop", _LO + "    more = ...\n", "wrong", "dots-left"),
    ("loop", "x = 1\n", "wrong", "no-function"),
    ("tier", _TI_START, "empty", None),
    ("tier", "", "empty", None),
    ("tier", _TI, "correct", None),
    ("tier", _ti("people or not predictable"), "correct", None),
    ("tier", _ti("not (predictable and not people)"), "correct", None),
    ("tier", _ti("predictable == False or people == True"), "correct", None),
    ("tier", _TI_PREDICTABLE, "wrong", "predictable"),
    ("tier", _TI_NOT_PEOPLE, "wrong", "not-people"),
    ("tier", _TI_REVERSED, "wrong", "reversed"),
    ("tier", _TI_BOTH, "almost", None),
    ("tier", _ti("people"), "almost", None),
    ("tier", _ti("not predictable"), "almost", None),
    ("tier", _ti("True"), "wrong", None),
    ("tier", _ti("not predictable or"), "error", None),
    ("tier", _TI.replace("def tier(predictable, people):", "def tier(predictable):"), "error", "arguments"),
    ("tier", _TI.replace("    return \"regulate\"\n", "    answer = \"regulate\"\n"), "wrong", "unreached"),
    ("tier", _TI.replace("    return \"regulate\"\n", "    print(\"regulate\")\n"), "wrong", "prints"),
    ("tier", _TI + "    more = ...\n", "wrong", "dots-left"),
    ("tier", "x = 1\n", "wrong", "no-function"),
    ("passes", _PA_START, "empty", None),
    ("passes", "", "empty", None),
    ("passes", _PA, "correct", None),
    ("passes", _pa("yes / (yes + no) >= 2 / 3"), "correct", None),
    ("passes", _pa("3 * yes >= 2 * (yes + no)"), "correct", None),
    ("passes", _pa("yes - 2 * no >= 0"), "correct", None),
    ("passes", _PA_MAJORITY, "wrong", "majority"),
    ("passes", _PA_RATIO, "wrong", "ratio"),
    ("passes", _PA_FLIPPED, "wrong", "flipped"),
    ("passes", _PA_EDGE, "almost", None),
    ("passes", _pa("yes / (yes + no) > 2 / 3"), "almost", None),
    ("passes", _pa("yes < no"), "wrong", None),
    ("passes", _pa("yes >= 2 *"), "error", None),
    ("passes", _PA.replace("def passes(yes, no, rule):", "def passes(yes, no):"), "error", "arguments"),
    ("passes", _PA.replace("    return yes > no\n", "    answer = yes > no\n"), "wrong", "unreached"),
    ("passes", _PA.replace("    return yes > no\n", "    print(yes > no)\n"), "wrong", "prints"),
    ("passes", _PA + "    more = ...\n", "wrong", "dots-left"),
    ("passes", "x = 1\n", "wrong", "no-function"),
]
