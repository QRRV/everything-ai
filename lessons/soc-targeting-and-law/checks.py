# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-targeting-and-law: review gives what a state owes a system under the laws of war, a legal
review under Article 36 for a new or changed weapon, a review the ICRC advises for an AI system that takes part in
decisions to use force, and otherwise none; wrong_share gives, with Bayes' rule, the share of the marks of a made-up
decision support system that are wrong; and checked gives how many marks a team can check in the time it has.

Sources, read on 4 December 2026. The lesson stays with law, policy and human oversight, and holds no technical or
operational detail on weapons or on how targets are chosen.
- Distinction (law), Wikipedia, https://en.wikipedia.org/wiki/Distinction_(law) : the principle "whereby belligerents
  are required to distinguish between combatants and non-combatants"; it quotes Article 48 of the Protocol Additional
  to the Geneva Conventions of 12 August 1949 (Protocol I), "8 June 1977": "the Parties to the conflict shall at all
  times distinguish between the civilian population and combatants", and Article 51(5)(b) on an attack expected to
  cause incidental harm "excessive in relation to the concrete and direct military advantage anticipated."
- NATO CCDCOE, Principle of precautions, revision of 22 September 2022,
  https://cyberlaw.ccdcoe.org/wiki/Principle_of_precautions?oldid=3533 : Article 57(1) of Protocol I, "in the conduct
  of military operations, constant care must be taken to spare the civilian population, civilians and civilian
  objects".
- ICRC, Review of new weapons, 30 November 2011, https://www.icrc.org/en/document/review-new-weapons : under Article
  36 of Protocol I, each State Party must ensure that the new weapons, means or methods of warfare "that it studies,
  develops, acquires or adopts comply with the rules of international humanitarian law."; "It is up to each State to
  set up its own review mechanism."; "To date, however, only a few countries are known to have set up formal review
  mechanisms for new weapons."
- R. Ticehurst, The Martens Clause and the Laws of Armed Conflict, International Review of the Red Cross 317, 30
  April 1997, https://www.icrc.org/eng/resources/documents/article/other/57jnhy.htm : the clause made "its first
  appearance in the preamble to the 1899 Hague Convention (II) with respect to the laws and customs of war on land";
  "there is no accepted interpretation of the Martens Clause."; in a wide reading, "something which is not explicitly
  prohibited by a treaty is not ipso facto permitted."
- ICRC, Frequently asked questions: AI decision-support systems in armed conflict, 8 October 2026,
  https://www.icrc.org/en/article/faq-ai-decision-support-systems-armed-conflict : "AI decision-support systems (AI
  DSS) may offer benefits in certain circumstances"; automation bias is "the tendency of humans to over-trust
  machine-generated recommendations or outputs"; "These systems can amplify the speed and scale of errors and risk
  unintended escalation"; among 16 preliminary recommendations, "ensuring meaningful human engagement and the ability
  to challenge AI outputs" and "strengthening user training, including on automation bias"; "These recommendations
  emphasize the importance of preserving human judgment and control."; an approach "aimed at ensuring that AI systems
  support human decision-making, rather than impair or replace it".
- W. Zhou (ICRC) and A. R. Greipl (Geneva Academy), Artificial intelligence in military decision-making: supporting
  humans, not replacing them, ICRC Humanitarian Law and Policy blog, 29 August 2024,
  https://blogs.icrc.org/law-and-policy/2024/08/29/artificial-intelligence-in-military-decision-making-supporting-humans-not-replacing-them/
  : such systems give "complex assessment and nuanced outputs (i.e. analyses, recommendations and predictions) to aid
  humans"; risks of "unforeseen errors" and "problematic biases"; it is hard for people to see "how and why" a system
  gives an output; the risk of a "human rubber stamp"; "states should consider conducting legal reviews of all AI DSS
  that form part of military decisions to use force".
- T. Castelino, Google Renounces AI Work on Weapons, Arms Control Today, July/August 2018,
  https://www.armscontrol.org/act/2018-07/news/google-renounces-ai-work-weapons : in April 2018, "about 4,000 Google
  employees signed a letter" against Project Maven, a project of the US Department of Defense; its key line: "Google
  should not be in the business of war."; "a dozen resignations"; on 1 June 2018, Google told its employees it would
  not extend the work, and "Google will continue working on Project Maven until its contract expires next year."; on
  7 June 2018, Google said it would not pursue technologies that "cause or directly facilitate injury to people."
- PBS NewsHour, Amid pressure from employees, Google drops Pentagon's Project Maven account, 3 June 2018,
  https://www.pbs.org/newshour/show/amid-pressure-from-employees-google-drops-pentagons-project-maven-account : Google
  was to "create artificial intelligence to do image classification on the footage collected by drones."
- M. Zeff, Google removes pledge to not use AI for weapons from website, TechCrunch, 4 February 2025,
  https://techcrunch.com/2025/02/04/google-removes-pledge-to-not-use-ai-for-weapons-from-website/ : Google erased a
  section titled "applications we will not pursue"; and Al Jazeera, Google drops pledge not to use AI for weapons,
  surveillance, 5 February 2025,
  https://www.aljazeera.com/economy/2025/2/5/chk_google-drops-pledge-not-to-use-ai-for-weapons-surveillance : the
  new principles follow "widely accepted principles of international law and human rights."
- Government of the Netherlands, Call to action on responsible use of AI in the military domain, 16 February 2023,
  https://www.government.nl/latest/news/2023/02/16/reaim-2023-call-to-action : at the REAIM summit in The Hague,
  organized by the Dutch ministries of Foreign Affairs and Defense, "South Korea was the co-host."; a "joint call to
  action on the responsible development, deployment and use of artificial intelligence (AI)."
- Political Declaration on Responsible Military Use of Artificial Intelligence and Autonomy, Wikipedia,
  https://en.wikipedia.org/wiki/Political_Declaration_on_Responsible_Military_Use_of_Artificial_Intelligence_and_Autonomy
  : announced at the REAIM summit by Bonnie Jenkins on 16 February 2023, "an international norms and arms control
  proposal by the U.S. government."; "As of the last update 27 November 2024, 58 countries are signatories to the
  declaration."; the call to action of REAIM 2023 "was signed by 57 states on 16 February 2023".
- Reuters, Summit Drafts Blueprint for AI Military Use, Though China Opts Out, 10 September 2024,
  https://www.inc.com/reuters/summit-drafts-blueprint-for-ai-military-use-though-china-opts-out.html : in Seoul,
  "About 60 countries including the United States endorsed a 'blueprint for action'"; China did not; a "legally
  non-binding document."; in 2023, "around 60 nations including China endorsed" the call to action; the Dutch
  minister of Defense Ruben Brekelmans: "We also need to be realistic that we will never have the whole world on
  board".
- UN press release GA/DIS/3757, Fourteen New Drafts, Including on Implications of Artificial Intelligence in Military
  Domain, Approved in First Committee by 34 Votes, November 2024, https://press.un.org/en/2024/gadis3757.doc.htm :
  draft A/C.1/79/L.43 of the Netherlands and the Republic of Korea, 165 in favor, 2 against (the Democratic People's
  Republic of Korea and the Russian Federation) and 6 abstentions.
- UN Digital Library, Artificial intelligence in the military domain and its implications for international peace
  and security, A/RES/79/239, https://digitallibrary.un.org/record/4071348 : adopted on 24 December 2024, "Adopted
  159-2-5, 55th plenary meeting".
- M. Harjani and M. C. Liu, The Uncertain Future of the REAIM Summit, RSIS, 26 February 2026,
  https://rsis.edu.sg/rsis-publication/idss/ip26029-the-uncertain-future-of-the-reaim-summit/ : the third summit, in
  A Coruña on 4 and 5 February 2026, adopted Pathways to Action; more than 50 states endorsed the call to action of
  2023 and more than 60 the blueprint of 2024; China and the United States both endorsed the call to action of 2023,
  and only the United States the blueprint of 2024; "Crucially, neither China nor the United States endorsed the PtA";
  "the fact that fewer states have endorsed the PtA should be a cause for concern."
- Reuters, US, China opt out of joint declaration on AI use in military, Dawn, 6 February 2026,
  https://www.dawn.com/news/1971411 : "Only 35 countries out of 85 attending the Responsible AI in the Military Domain
  (REAIM) summit" endorsed it.
- Government of Spain, A Coruña Declaration: "REAIM 2026 Pathways to Action",
  https://exteriores.gob.es/en/REAIM2026/Paginas/default.aspx : the declaration "remains open to approval by other
  countries."

The quick checks lean on the lessons soc-autonomous-weapons (under consensus, one state against blocks) and
prob-bayes (a positive test for a rare illness is often a false alarm). The systems, their marks, the teams and the
days are made up; the dates and votes are those of the sources. In review, "Article 36" stands for the review the
Protocol asks for a new weapon, means or method, which the lesson takes to cover a changed weapon as well, and
"advised" for the review the ICRC advises for an AI system that takes part in decisions to use force. The values of
the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-targeting-and-law"
LANGS = ("en", "nl")

# ======== the course's own functions and the lesson's data ===============================================================

# The eight kinds of system for the picture of review: new or not, changed or not, and taking part in decisions to use
# force or not
KINDS = [[new, changed, supports] for new in (True, False) for changed in (True, False) for supports in (True, False)]
# Six made-up decision support systems for the picture of wrong_share: the base rate (the share of the objects that are
# military objectives), the share of those the system marks, and the share of the other objects it marks by mistake
SETTINGS = [[0.5, 0.9, 0.2], [0.5, 0.6, 0.3], [0.2, 0.9, 0.1], [0.1, 0.9, 0.1], [0.02, 0.9, 0.05], [0.01, 0.99, 0.01]]
# Five made-up days for the picture of checked: the marks of a system, the people who check them, their hours, and the
# seconds a careful check of one mark takes
DAYS = [[1000, 2, 8, 120], [300, 1, 4, 60], [100, 2, 8, 120], [480, 2, 8, 120], [2000, 4, 8, 60]]
PROTOCOL = 1977          # Additional Protocol I to the Geneva Conventions, 8 June 1977
HAGUE = 1899             # the Martens clause first appeared in the Hague Convention (II) of 1899
LETTER = 4000            # about 4,000 employees of Google signed a letter against Project Maven in April 2018
DECLARATION = 58         # states that endorsed the Political Declaration by 27 November 2024
CALL = 57                # states that endorsed the call to action of REAIM 2023 in The Hague, 16 February 2023
FIRST_COMMITTEE = (165, 2, 6)   # the draft of the Netherlands and the Republic of Korea in the First Committee
ASSEMBLY = (159, 2, 5)   # resolution 79/239 of the General Assembly, 24 December 2024
CORUNA = (35, 85)        # states that endorsed Pathways to Action on the day, and states attending, February 2026


def review(new, changed, supports):
    if new or changed:
        return "Article 36"
    if supports:
        return "advised"
    return "none"


def wrong_share(base, hit, false_alarm):
    right = hit * base
    wrong = false_alarm * (1 - base)
    return wrong / (right + wrong)


def checked(marks, people, hours, needed):
    capacity = people * hours * 3600 // needed
    return min(marks, capacity)


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    reviews = [review(*k) for k in KINDS]
    return {
        "reviews": [reviews.count(r) for r in ("Article 36", "advised", "none")],   # 6, 1, 1
        "shares": [round(wrong_share(*s), 4) for s in SETTINGS],   # 0.1818, 0.3333, 0.3077, 0.5, 0.7313, 0.5
        "marks": [round(1000 * s[0] * s[1] + 1000 * (1 - s[0]) * s[2], 1) for s in SETTINGS[4:5]],   # 67.0
        "checked": [checked(*d) for d in DAYS],                   # 480, 240, 100, 480, 1920
        "unchecked": [d[0] - checked(*d) for d in DAYS],          # 520, 60, 0, 0, 80
        "coruna": round(CORUNA[0] / CORUNA[1], 2),                # 0.41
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
        "title": "The laws of war, and AI that suggests",
        "rules": (("distinction", "tell civilians and fighters apart"),
                  ("proportionality", "no harm out of proportion to the military gain"),
                  ("precautions", "take constant care to spare civilians")),
        "protocol": "Additional Protocol I (1977), Articles 48, 51 and 57",
        "review": "Article 36: a legal review of each new weapon, means or method",
        "marks": "A made-up system: 1000 objects, 20 military objectives",
        "right": "18 right",
        "wrong": "49 wrong",
        "share": "73% of its 67 marks are wrong",
        "states": "What states agreed; none of it binds them",
        "agreed": (("2023", "The Hague: call to action, 57 states, China and the US too"),
                   ("2024", "Seoul: blueprint for action, about 60 states, not China"),
                   ("2024", "UN General Assembly: 159 for, 2 against, 5 abstained"),
                   ("2026", "A Coruña: 35 of the 85 states there, not China or the US")),
        "alt": "The laws of war, and AI that suggests. At the top, three rules of Additional Protocol I (1977): "
               "distinction, tell civilians and fighters apart; proportionality, no harm out of proportion to the "
               "military gain; precautions, take constant care to spare civilians; and Article 36, a legal review "
               "of each new weapon, means or method. In the middle, a made-up system among 1000 objects, 20 of them "
               "military objectives: it marks 18 of them and 49 other objects, so 73% of its 67 marks are wrong. At "
               "the bottom, what states agreed, none of it binding: in 2023 in The Hague a call to action of 57 "
               "states, China and the United States too; in 2024 in Seoul a blueprint for action of about 60 "
               "states, not China; in December 2024 a resolution of the UN General Assembly with 159 for, 2 against "
               "and 5 abstained; in 2026 in A Coruña, 35 of the 85 states there, not China or the United States.",
    },
    "nl": {
        "title": "Het oorlogsrecht, en AI met voorstellen",
        "rules": (("onderscheid", "burgers en strijders uit elkaar houden"),
                  ("proportionaliteit", "geen schade buiten verhouding tot het voordeel"),
                  ("voorzorg", "steeds zorgen dat burgers gespaard blijven")),
        "protocol": "Eerste Aanvullend Protocol (1977), artikel 48, 51 en 57",
        "review": "Artikel 36: juridische toetsing van elk nieuw wapen of middel",
        "marks": "Een verzonnen systeem: 1000 objecten, 20 militaire doelen",
        "right": "18 goed",
        "wrong": "49 fout",
        "share": "73% van de 67 markeringen is fout",
        "states": "Wat staten afspraken; niets ervan is bindend",
        "agreed": (("2023", "Den Haag: een oproep van 57 staten, ook China en de VS"),
                   ("2024", "Seoul: een blauwdruk, ongeveer 60 staten, niet China"),
                   ("2024", "Algemene Vergadering VN: 159 voor, 2 tegen, 5 onthouden"),
                   ("2026", "A Coruña: 35 van de 85 staten, niet China of de VS")),
        "alt": "Het oorlogsrecht, en AI met voorstellen. Bovenaan drie regels uit het Eerste Aanvullend "
               "Protocol (1977): onderscheid, burgers en strijders uit elkaar houden; proportionaliteit, geen schade "
               "buiten verhouding tot het militaire voordeel; voorzorg, steeds zorgen dat burgers gespaard blijven; "
               "en artikel 36, een juridische toetsing van elk nieuw wapen, middel of methode. In het midden een "
               "verzonnen systeem tussen 1000 objecten, met 20 militaire doelen: het markeert 18 doelen en 49 andere "
               "objecten, en 73% van de 67 markeringen is fout. Onderaan wat staten afspraken, niets ervan bindend: "
               "in 2023 in Den Haag een oproep van 57 staten, ook China en de Verenigde Staten; in 2024 in Seoul een "
               "blauwdruk van ongeveer 60 staten, niet China; in december 2024 een resolutie van de Algemene Vergadering "
               "van de VN met 159 stemmen voor, 2 tegen en 5 onthoudingen; in 2026 in A Coruña 35 van de 85 "
               "aanwezige staten, niet China of de Verenigde Staten.",
    },
}


def idea_picture(lang) -> str:
    """Three rules of the laws of war and the review of new weapons, the marks of a made-up system as a bar, and what
    states agreed on military AI."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700)]
    for i, (rule, what) in enumerate(w["rules"]):
        y = 34 + i * 16
        parts += [_rect(8, y - 9, 86, 12, "var(--ea-inset)", ink3, rx=2), _t(51, y, rule, 8.5, 700, ink, "middle"),
                  _t(102, y, what, 8, 500, ink)]
    parts += [_t(8, 92, w["protocol"], 8, 500, ink3), _t(8, 106, w["review"], 8.5, 700, ink2),
              _line(8, 116, 322, 116, ink3, 0.6), _t(8, 132, w["marks"], 8.5, 700, ink2)]
    right_, wrong_ = 18, 49
    scale = 4.6   # px for each mark: 67 marks over 308 px
    parts += [_rect(8, 140, right_ * scale, 10, ink2, rx=1),
              _rect(8 + right_ * scale, 140, wrong_ * scale, 10, "var(--ea-inset)", ink3, rx=1),
              _t(8, 162, w["right"], 8, 700, ink2), _t(8 + right_ * scale + 4, 162, w["wrong"], 8, 700, ink),
              _t(322, 162, w["share"], 8, 700, ink, "end"), _line(8, 172, 322, 172, ink3, 0.6),
              _t(8, 188, w["states"], 8.5, 700, ink2)]
    for i, (year, row) in enumerate(w["agreed"]):
        y = 202 + i * 13
        parts += [_t(8, y, year, 8, 700, ink), _t(36, y, row, 8, 500, ink)]
    return _svg(250, w["alt"], parts)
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
        "yours": {"review": "your review", "wrong_share": "your wrong_share", "checked": "your checked"},
        "alt": {"review": "The eight kinds of system, new or not, changed or not, and taking part in decisions to use "
                          "force or not, and what your review gives for each: {rows}.",
                "wrong_share": "Six made-up decision support systems with their base rate, hits and false alarms, "
                               "and the share of wrong marks your wrong_share gives for each: {rows}.",
                "checked": "Five made-up days with the marks, the people, their hours and the seconds a check takes, "
                           "and how many marks your checked says get a careful check: {rows}."},
        "review": {
            "title": "Your review, for eight kinds of system",
            "intro": "Each row is a kind of system: new or not, changed or not, and taking part in decisions to use "
                     "force or not. Beside it: what your `review` gives, and what the course gives.",
            "none": "No picture yet: once your function gives an answer for a kind of system, the answers appear "
                    "here.",
            "right": "Right: six of the eight kinds need a legal review under Article 36, as they are new or were "
                     "changed. For a system that is neither but takes part in decisions to use force, the ICRC "
                     "advises a review, and only the last kind needs none. Who should carry out such a review?",
            "both": "Your answers give a review under Article 36 only to a system that is new and changed at once. "
                    "Does a new weapon that nobody changed need a review?",
            "changed": "Your answers leave out the new systems that nobody changed: for you, those need no review "
                       "under Article 36. Which systems does Article 36 name first?",
            "supports": "Your answers give a review under Article 36 to each system that takes part in decisions to "
                        "use force, and none to a changed one. What does the Protocol ask, and what does the ICRC "
                        "advise?",
            "new": "Your answers give no review under Article 36 to a weapon that was changed: for you, a changed "
                   "system gets the advice of the ICRC, or nothing. Does a change to a weapon call for a new review?",
            "off": "Some answers differ from the course's. Does the test after `if` hold for a `new` system, and for "
                   "a `changed` one?",
            "elsewhere": "Right for these kinds, but not for every case of the check. Does your function look at the "
                         "values it gets?",
            "heads": ("new", "changed", "use of force"),
            "yes": "yes",
            "no": "no",
            "mine": "yours",
            "course": "course",
            "rule": "A row: one kind of system; use of force: it takes part in such decisions.",
            "count": "{n} of 8 kinds right",
        },
        "wrong_share": {
            "title": "Your wrong_share, for six systems",
            "intro": "Six made-up decision support systems: the base rate (the share of the objects that are "
                     "military objectives), the share of those the system marks, and the share of the other objects "
                     "it marks by mistake. The bar shows the share of its marks that are wrong; beside it, what your "
                     "`wrong_share` gives.",
            "none": "No picture yet: once your function gives a share for a system, the shares appear here.",
            "right": "Right: when half of the objects are military objectives, few marks are wrong. At a base rate "
                     "of 0.02, with 90% of the military objectives found and 5% false alarms, 73% of the marks are "
                     "wrong. What does that ask of the people who act on a mark?",
            "others": "Your shares are too high: you count false alarms over all the objects, including the "
                      "military objectives. Which objects can give a false alarm?",
            "misses": "Your shares count the military objectives that the system misses, not the false alarms. "
                      "Which objects give a wrong mark?",
            "swapped": "For your function, the system marks the other objects as often as the military objectives, "
                       "with the share `hit`. Which share belongs to the other objects?",
            "same": "Right for the first two systems, where half of the objects are military objectives. For the "
                    "others, your shares are too low: you take the false alarms from the military objectives. Which "
                    "objects give false alarms, and how big is their share?",
            "off": "Some shares differ from the course's. Does `wrong` count the other objects, `1 - base` of all, "
                   "that the system marks by mistake?",
            "elsewhere": "Right for these systems, but not for every case of the check. Does your function look at "
                         "the values it gets?",
            "heads": ("base", "hit", "false"),
            "bar": "wrong marks",
            "mine": "yours",
            "course": "course",
            "rule": "Bar: the share of the marks that are wrong, from 0 to 1.",
            "count": "{n} of 6 systems right",
        },
        "checked": {
            "title": "Your checked, for five days",
            "intro": "Five made-up days: the marks of a system, the people who check them, their hours, and the "
                     "seconds a careful check of one mark takes. Beside them: what your `checked` gives, what the "
                     "course gives, and the share of the marks that get a careful check.",
            "none": "No picture yet: once your function gives a count for a day, the counts appear here.",
            "right": "Right: on the first day, 480 of the 1000 marks get a careful check and 520 do not; on the third "
                     "day, all 100 do, with time left. What should happen to a mark that nobody could check?",
            "max": "Your counts say that every mark gets a check on the first day, and 480 on the third, when there "
                   "are only 100 marks. Which of the two numbers should win?",
            "all": "Your counts are all the marks, as if the team had time for each one. How many marks does the "
                   "time of the team allow?",
            "left": "Your counts are the marks that do not get a careful check. Which marks does `checked` count?",
            "capacity": "Right for the days with more marks than time. On the third day, your count is 480, while "
                        "there are only 100 marks. Can a team check more marks than there are?",
            "off": "Some counts differ from the course's. Can your count be larger than `marks`, or larger than "
                   "`capacity`?",
            "elsewhere": "Right for these days, but not for every case of the check. Does your function look at the "
                         "values it gets?",
            "heads": ("marks", "people", "hours", "seconds"),
            "bar": "checked",
            "mine": "yours",
            "course": "course",
            "rule": "Bar: the share of the marks that get a careful check.",
            "count": "{n} of 5 days right",
        },
    },
    "nl": {
        "yours": {"review": "jouw review", "wrong_share": "jouw wrong_share", "checked": "jouw checked"},
        "alt": {"review": "De acht soorten systemen, nieuw of niet, gewijzigd of niet, en betrokken bij beslissingen "
                          "over geweld of niet, en wat jouw review voor elke soort geeft: {rows}.",
                "wrong_share": "Zes verzonnen beslissingsondersteunende systemen, elk met de prior, de treffers en het "
                               "vals alarm, en het aandeel foute markeringen volgens jouw wrong_share: {rows}.",
                "checked": "Vijf verzonnen dagen met de markeringen, de mensen, de uren per persoon en de seconden "
                           "voor een controle, en hoeveel markeringen volgens jouw checked een zorgvuldige controle krijgen: "
                           "{rows}."},
        "review": {
            "title": "Jouw review, voor acht soorten systemen",
            "intro": "Elke rij is een soort systeem: nieuw of niet, gewijzigd of niet, en betrokken bij beslissingen "
                     "over geweld of niet. Ernaast: wat jouw `review` geeft, en wat de course geeft.",
            "none": "Nog geen afbeelding: zodra je functie een antwoord geeft voor een soort systeem, verschijnen de "
                    "antwoorden hier.",
            "right": "Goed: zes van de acht soorten hebben een juridische toetsing nodig onder artikel 36, want deze "
                     "systemen zijn nieuw of gewijzigd. Het ICRC raadt een toetsing aan voor een systeem dat niet nieuw "
                     "en niet gewijzigd is, maar wel meehelpt bij beslissingen over geweld; alleen de laatste soort "
                     "hoeft niets. Wie zou zo'n toetsing moeten doen?",
            "both": "Jouw antwoorden geven alleen een toetsing onder artikel 36 aan een systeem dat tegelijk nieuw "
                    "en gewijzigd is. Heeft een nieuw wapen zonder wijziging geen toetsing nodig?",
            "changed": "Jouw antwoorden slaan de nieuwe systemen zonder wijziging over: voor jou hebben deze systemen "
                       "geen toetsing onder artikel 36 nodig. Welke systemen noemt artikel 36 als eerste?",
            "supports": "Jouw antwoorden geven een toetsing onder artikel 36 aan elk systeem met een rol bij "
                        "beslissingen over geweld, en geen enkele aan een gewijzigd systeem. Wat vraagt het "
                        "protocol, en wat raadt het ICRC aan?",
            "new": "Jouw antwoorden geven geen toetsing onder artikel 36 aan een gewijzigd wapen: voor jou krijgt een "
                   "gewijzigd systeem het advies van het ICRC, of niets. Vraagt een wijziging van een wapen om een "
                   "nieuwe toetsing?",
            "off": "Sommige antwoorden wijken af van de antwoorden van de course. Klopt de test na `if` voor een "
                   "`new` systeem, en voor een `changed` systeem?",
            "elsewhere": "Goed voor deze soorten, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "heads": ("nieuw", "gewijzigd", "geweld"),
            "yes": "ja",
            "no": "nee",
            "mine": "jij",
            "course": "course",
            "rule": "Een rij: één soort systeem; geweld: het systeem helpt beslissen over geweld.",
            "count": "{n} van 8 soorten goed",
        },
        "wrong_share": {
            "title": "Jouw wrong_share, voor zes systemen",
            "intro": "Zes verzonnen beslissingsondersteunende systemen: de prior (het aandeel militaire doelen onder "
                     "de objecten), het deel van de militaire doelen dat het systeem markeert, en het deel van de "
                     "andere objecten met een markering bij vergissing. De balk toont het aandeel foute markeringen; "
                     "ernaast staat wat jouw `wrong_share` geeft.",
            "none": "Nog geen afbeelding: zodra je functie een aandeel geeft voor een systeem, verschijnen de "
                    "aandelen hier.",
            "right": "Goed: als de helft van de objecten militaire doelen zijn, zijn weinig markeringen fout. Bij een "
                     "prior van 0,02 is 73% van de markeringen fout, met 90% van de militaire doelen gevonden en 5% "
                     "vals alarm. Wat vraagt dat van de mensen die op een markering handelen?",
            "others": "Jouw aandelen zijn te hoog: je telt vals alarm over alle objecten, de militaire doelen "
                      "inbegrepen. Welke objecten kunnen vals alarm geven?",
            "misses": "Jouw aandelen tellen de militaire doelen die het systeem mist, niet het vals alarm. Welke "
                      "objecten geven een foute markering?",
            "swapped": "Voor jouw functie markeert het systeem de andere objecten even vaak als de militaire doelen, "
                       "met het deel `hit`. Welk deel hoort bij de andere objecten?",
            "same": "Goed voor de eerste twee systemen, waar de helft van de objecten militaire doelen zijn. Voor de "
                    "andere systemen zijn je aandelen te klein: je haalt het vals alarm uit de militaire doelen. "
                    "Welke objecten geven vals alarm, en hoe groot is het aandeel van deze objecten?",
            "off": "Sommige aandelen wijken af van de aandelen van de course. Telt `wrong` de andere objecten, "
                   "`1 - base` van het geheel, met een markering bij vergissing?",
            "elsewhere": "Goed voor deze systemen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "heads": ("prior", "gevonden", "vals"),
            "bar": "foute markeringen",
            "mine": "jij",
            "course": "course",
            "rule": "Balk: het aandeel foute markeringen, van 0 tot 1.",
            "count": "{n} van 6 systemen goed",
        },
        "checked": {
            "title": "Jouw checked, voor vijf dagen",
            "intro": "Vijf verzonnen dagen: de markeringen van een systeem, de mensen voor de controle, de uren per "
                     "persoon, en de seconden voor een zorgvuldige controle van één markering. Ernaast: wat jouw "
                     "`checked` geeft, wat de course geeft, en het deel van de markeringen met een zorgvuldige "
                     "controle.",
            "none": "Nog geen afbeelding: zodra je functie een aantal geeft voor een dag, verschijnen de aantallen "
                    "hier.",
            "right": "Goed: op de eerste dag krijgen 480 van de 1000 markeringen een zorgvuldige controle en 520 "
                     "niet; op de derde dag krijgen alle 100 er een, met tijd over. Wat moet er gebeuren met een "
                     "markering zonder controle?",
            "max": "Volgens jouw aantallen krijgt op de eerste dag elke markering een controle, en op de derde dag "
                   "480, terwijl er slechts 100 markeringen zijn. Welk van de twee getallen moet winnen?",
            "all": "Jouw aantallen zijn alle markeringen, alsof het team voor elke markering tijd had. Hoeveel "
                   "markeringen laat de tijd van het team toe?",
            "left": "Jouw aantallen zijn de markeringen zonder zorgvuldige controle. Welke markeringen telt "
                    "`checked`?",
            "capacity": "Goed voor de dagen met meer markeringen dan tijd. Op de derde dag is jouw aantal 480, "
                        "terwijl er slechts 100 markeringen zijn. Kan een team meer markeringen controleren dan er "
                        "zijn?",
            "off": "Sommige aantallen wijken af van de aantallen van de course. Kan jouw aantal groter zijn dan "
                   "`marks`, of groter dan `capacity`?",
            "elsewhere": "Goed voor deze dagen, alleen niet voor elk geval van de check. Kijkt je functie naar de "
                         "waarden die de functie krijgt?",
            "heads": ("markeringen", "mensen", "uren", "seconden"),
            "bar": "gecontroleerd",
            "mine": "jij",
            "course": "course",
            "rule": "Balk: het deel van de markeringen met een zorgvuldige controle.",
            "count": "{n} van 5 dagen goed",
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
    names = {"review": review, "wrong_share": wrong_share, "checked": checked}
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
    """The learner's value is the course's: a word with the same word, a number with the same number."""
    if v is None or isinstance(v, bool) or type(v) is not type(want) and not (
            isinstance(v, (int, float)) and isinstance(want, (int, float))):
        return False
    return _same_values(v, want)


def _num(v: float) -> str:
    """A number of the lesson's as Python writes it, with a whole float as a whole number."""
    return _written(_plain_value(v))


def review_picture(seen) -> str:
    """The eight kinds of system as rows, and what the learner's review gives for each, blue where it is the course's
    and purple and dashed where not, with the course's answer beside it."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["review"]
    fn = _fn(seen)
    cases = [tuple(kind) for kind in KINDS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    columns = (40, 100, 160)
    parts = [_t(x, 28, label, 8, 500, ink3, "middle") for x, label in zip(columns, w["heads"])]
    parts += [_t(238, 28, w["mine"], 8, 500, ink3, "middle"), _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (case, v) in enumerate(zip(cases, got)):
        y = 36 + i * 16
        want = review(*case)
        good = _good(v, want)
        right_ += good
        for x, flag in zip(columns, case):
            parts.append(_t(x, y + 8.5, w["yes"] if flag else w["no"], 8.5, 500 if flag else 400,
                            ink if flag else ink3, "middle"))
        parts += _number_cell(204, y, _cell_text(v), good, 68.0)
        parts.append(_t(322, y + 8.5, want, 8.5, 500, ink2, "end"))
        alt_rows.append(f"{', '.join(w['yes'] if f else w['no'] for f in case)}: {_cell_text(v)}")
    y = 36 + len(cases) * 16 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "review"), cases)
                for key, code in (("both", _RE_BOTH), ("changed", _RE_CHANGED), ("supports", _RE_SUPPORTS),
                                  ("new", _RE_NEW))}
    note_ = _note_of(seen, w, got, off, fn, review, variants)
    return _figure("review", lang, parts, height, off, alt_rows, note_)


def wrong_share_picture(seen) -> str:
    """Six made-up systems with their base rate, hits and false alarms, a gray bar for the course's share of wrong
    marks, and the learner's share, blue where it is the course's and purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["wrong_share"]
    fn = _fn(seen)
    cases = [tuple(s) for s in SETTINGS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    columns = (30, 70, 110)
    parts = [_t(x, 28, label, 8, 500, ink3, "middle") for x, label in zip(columns, w["heads"])]
    parts += [_t(178, 28, w["bar"], 8, 500, ink3, "middle"), _t(262, 28, w["mine"], 8, 500, ink3, "middle"),
              _t(322, 28, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (case, v) in enumerate(zip(cases, got)):
        y = 36 + i * 18
        want = wrong_share(*case)
        good = _good(v, want)
        right_ += good
        for x, value in zip(columns, case):
            parts.append(_t(x, y + 8.5, _num(value), 8.5, 500, ink, "middle"))
        parts.append(_rect(138, y + 1, 80, 9, "none", ink3, rx=1))
        parts.append(_rect(138, y + 1, round(80 * want, 1), 9, ink2, "none", rx=1))
        parts += _number_cell(238, y, _cell_text(v), good, 48.0)
        parts.append(_t(322, y + 8.5, _num(want), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{', '.join(_num(x) for x in case)}: {_cell_text(v)}")
    y = 36 + len(cases) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "wrong_share"), cases)
                for key, code in (("others", _WS_OTHERS), ("misses", _WS_MISSES), ("swapped", _WS_SWAPPED),
                                  ("same", _WS_SAME))}
    note_ = _note_of(seen, w, got, off, fn, wrong_share, variants)
    return _figure("wrong_share", lang, parts, height, off, alt_rows, note_)


def checked_picture(seen) -> str:
    """Five made-up days with the marks, the people, their hours and the seconds a check takes, a gray bar for the
    share of the marks the course's checked can check, and the learner's count, blue where it is the course's and
    purple and dashed where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["checked"]
    fn = _fn(seen)
    cases = [tuple(d) for d in DAYS]
    got = _rows(fn, cases) if fn else None
    if got is _STOPPED or got is None or all(v is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    columns = (30, 72, 104, 140)
    parts = [_t(x, 28, label, 8, 500, ink3, "middle") for x, label in zip(columns, w["heads"])]
    parts += [_t(188, 28, w["mine"], 8, 500, ink3, "middle"), _t(240, 28, w["course"], 8, 500, ink3, "middle"),
              _t(296, 28, w["bar"], 8, 500, ink3, "middle")]
    right_, alt_rows = 0, []
    for i, (case, v) in enumerate(zip(cases, got)):
        y = 36 + i * 18
        want = checked(*case)
        good = _good(v, want)
        right_ += good
        for x, value in zip(columns, case):
            parts.append(_t(x, y + 8.5, str(value), 8.5, 500, ink, "middle"))
        parts += _number_cell(164, y, _cell_text(v, 6), good, 48.0)
        parts.append(_t(240, y + 8.5, str(want), 8.5, 500, ink2, "middle"))
        parts.append(_rect(270, y + 1, 52, 9, "none", ink3, rx=1))
        parts.append(_rect(270, y + 1, round(52 * want / case[0], 1), 9, ink2, "none", rx=1))
        alt_rows.append(f"{', '.join(str(x) for x in case)}: {_cell_text(v, 6)}")
    y = 36 + len(cases) * 18 + 2
    parts.append(_t(8, y + 6, w["rule"], 8.5, 500, ink2))
    off = right_ < len(cases)
    height = _foot(w, parts, y + 14, right_, off)
    variants = {key: _rows(_variant(code, "checked"), cases)
                for key, code in (("max", _CH_MAX), ("all", _CH_ALL), ("left", _CH_LEFT), ("capacity", _CH_CAPACITY))}
    note_ = _note_of(seen, w, got, off, fn, checked, variants)
    return _figure("checked", lang, parts, height, off, alt_rows, note_)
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
def _re(fill: str) -> str:
    return (f"def review(new, changed, supports):\n    if {fill}:\n        return \"Article 36\"\n"
            "    if supports:\n        return \"advised\"\n    return \"none\"\n")


_RE_START = _re("...")
_RE = _re("new or changed")
_RE_BOTH = _re("new and changed")        # a review only for a system that is new and changed at once
_RE_CHANGED = _re("changed")             # the new systems left out
_RE_SUPPORTS = _re("new or supports")    # the advice of the ICRC read as the treaty, and changed systems left out
_RE_NEW = _re("new")                     # almost: a changed weapon needs no new review


def _ws(fill: str) -> str:
    return ("def wrong_share(base, hit, false_alarm):\n    right = hit * base\n"
            f"    wrong = {fill}\n    return wrong / (right + wrong)\n")


_WS_START = _ws("...")
_WS = _ws("false_alarm * (1 - base)")
_WS_OTHERS = _ws("false_alarm")              # false alarms over all objects, the military objectives included
_WS_MISSES = _ws("(1 - hit) * base")         # the missed military objectives in place of the false alarms
_WS_SWAPPED = _ws("hit * (1 - base)")        # the other objects marked as often as the military objectives
_WS_SAME = _ws("false_alarm * base")         # almost: the false alarms taken from the military objectives


def _ch(fill: str) -> str:
    return ("def checked(marks, people, hours, needed):\n    capacity = people * hours * 3600 // needed\n"
            f"    return {fill}\n")


_CH_START = _ch("...")
_CH = _ch("min(marks, capacity)")
_CH_MAX = _ch("max(marks, capacity)")    # the larger of the two
_CH_ALL = _ch("marks")                   # every mark, as if there were time for each
_CH_LEFT = _ch("marks - capacity")       # the marks that get no careful check
_CH_CAPACITY = _ch("capacity")           # almost: more checks than there are marks

_RE_HIDDEN = [(False, True, False), (False, True, True), (True, True, False), (False, False, False),
              (True, False, True), (True, True, True)]
_WS_HIDDEN = [(0.02, 0.9, 0.05), (0.1, 0.9, 0.1), (0.01, 0.99, 0.01), (0.2, 1.0, 0.0), (0.001, 0.9, 0.05),
              (0.3, 0.5, 0.5), (0.25, 0.8, 0.4)]
_CH_HIDDEN = [(100, 2, 8, 120), (480, 2, 8, 120), (2000, 4, 8, 60), (50, 1, 1, 7), (0, 1, 8, 60), (1000, 1, 1, 3601),
              (10, 1, 1, 360)]
EXERCISES = {
    "review": FunctionBox(
        name="review",
        function="review",
        start=_RE_START,
        solution=_RE,
        visible=[(True, False, False), (False, False, True)],
        hidden=_RE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=review_picture,
        mistakes=[
            Mistake("both", wrong=_RE_BOTH,
                    en="`{call}` gives {got}, and it should give {want}: you give a review under Article 36 only to a "
                       "system that is new and changed at once. Does a new weapon need a review when nobody changed "
                       "it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft alleen een toetsing onder artikel 36 "
                       "aan een systeem dat tegelijk nieuw en gewijzigd is. Heeft een nieuw wapen een toetsing nodig "
                       "als niemand het wapen wijzigde?"),
            Mistake("changed", wrong=_RE_CHANGED,
                    en="`{call}` gives {got}, and it should give {want}: for you, a new system needs no review under "
                       "Article 36 unless somebody changed it. Which systems does Article 36 name?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: voor jou heeft een nieuw systeem alleen een "
                       "toetsing onder artikel 36 nodig na een wijziging. Welke systemen noemt artikel 36?"),
            Mistake("supports", wrong=_RE_SUPPORTS,
                    en="`{call}` gives {got}, and it should give {want}: you give a review under Article 36 to a "
                       "system that takes part in decisions to use force. Is that what the Protocol asks, or what "
                       "the ICRC advises?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft een toetsing onder artikel 36 aan een "
                       "systeem met een rol bij beslissingen over geweld. Vraagt het protocol dat, of raadt het ICRC "
                       "het aan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a system that needs a review under Article 36: a "
                            "`new` system, or a `changed` one.",
                      "nl": "Vervang de `...` door de test voor een systeem met een toetsing onder artikel 36: een "
                            "systeem dat `new` is, of `changed`."},
            "arguments": _args_text("new, changed, supports", {"en": "three values that are True or False",
                                                               "nl": "drie waarden die True of False zijn"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the test after `if` hold for a "
                            "system that is `new`, and for one that was `changed`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt de test na `if` voor een systeem "
                            "dat `new` is, en voor een systeem dat `changed` is?"},
            "almost": {"en": "Right for the cases the check shows first, a new system and one that only takes part "
                             "in decisions. But `{call}` gives {got}, and it should give {want}. Does a weapon that "
                             "somebody changed need a new review?",
                       "nl": "Goed voor de eerste gevallen van de check, een nieuw systeem en een systeem dat alleen "
                             "meehelpt bij beslissingen. Alleen geeft `{call}` {got}, en het moet {want} zijn. Heeft "
                             "een gewijzigd wapen een nieuwe toetsing nodig?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: six of the eight kinds need a review under "
                              "Article 36, one gets the advice of the ICRC, and one needs none. Who checks that a "
                              "review really took place?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: zes van de acht soorten hebben een "
                              "toetsing onder artikel 36 nodig, één soort krijgt het advies van het ICRC, en één "
                              "soort hoeft niets. Wie controleert of een toetsing echt plaatsvond?"},
        },
    ),
    "wrong_share": FunctionBox(
        name="wrong_share",
        function="wrong_share",
        start=_WS_START,
        solution=_WS,
        visible=[(0.5, 0.9, 0.2), (0.5, 0.6, 0.3)],
        hidden=_WS_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=wrong_share_picture,
        mistakes=[
            Mistake("others", wrong=_WS_OTHERS,
                    en="`{call}` gives {got}, and it should give {want}: you count false alarms over all the "
                       "objects, the military objectives included. Which objects can give a false alarm, and how "
                       "big is their share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt vals alarm over alle objecten, de "
                       "militaire doelen inbegrepen. Welke objecten kunnen vals alarm geven, en hoe groot is het "
                       "aandeel van deze objecten?"),
            Mistake("misses", wrong=_WS_MISSES,
                    en="`{call}` gives {got}, and it should give {want}: you count the military objectives that the "
                       "system misses. Is a missed military objective a wrong mark?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de militaire doelen die het systeem "
                       "mist. Is een gemist militair doel een foute markering?"),
            Mistake("swapped", wrong=_WS_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: you multiply the other objects by `hit`, "
                       "the share of the military objectives that the system marks. Which share tells how often it "
                       "marks another object?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vermenigvuldigt de andere objecten met "
                       "`hit`, het deel van de militaire doelen met een markering. Welk deel zegt hoe vaak het "
                       "systeem een ander object markeert?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of all objects that are not military objectives and "
                            "still get a mark.",
                      "nl": "Vervang de `...` door het deel van alle objecten zonder militair doel en toch met een "
                            "markering."},
            "arguments": _args_text("base, hit, false_alarm",
                                    {"en": "the base rate, the share of hits and the share of false alarms",
                                     "nl": "de prior, het deel treffers en het deel vals alarm"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `wrong` count the other objects "
                            "that the system marks by mistake?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt `wrong` de andere objecten met een "
                            "markering bij vergissing?"},
            "almost": {"en": "Right for the cases the check shows first, where half of the objects are military "
                             "objectives. But `{call}` gives {got}, and it should give {want}. How big is the share "
                             "of the other objects when `base` is small?",
                       "nl": "Goed voor de eerste gevallen van de check, waar de helft van de objecten militaire "
                             "doelen zijn. Alleen geeft `{call}` {got}, en het moet {want} zijn. Hoe groot is het "
                             "aandeel van de andere objecten bij een kleine `base`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the rarer the military objectives, the more "
                              "of the marks are wrong, up to 73% at a base rate of 0.02. Why does that call for a "
                              "careful check of each mark?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe zeldzamer de militaire doelen, hoe "
                              "meer markeringen fout zijn, tot 73% bij een prior van 0,02. Waarom vraagt dat om een "
                              "zorgvuldige controle van elke markering?"},
        },
    ),
    "checked": FunctionBox(
        name="checked",
        function="checked",
        start=_CH_START,
        solution=_CH,
        visible=[(1000, 2, 8, 120), (300, 1, 4, 60)],
        hidden=_CH_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=checked_picture,
        mistakes=[
            Mistake("max", wrong=_CH_MAX,
                    en="`{call}` gives {got}, and it should give {want}: your count is the larger of the marks and "
                       "the checks the team has time for. Can a team check more marks than its time allows?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw aantal is het grootste van de "
                       "markeringen en de controles waar het team tijd voor heeft. Kan een team meer markeringen "
                       "controleren dan de tijd toelaat?"),
            Mistake("all", wrong=_CH_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you count all the marks, as if the team "
                       "had time for each. How many careful checks fit in the time of the team?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt alle markeringen, alsof het team voor "
                       "elke markering tijd had. Hoeveel zorgvuldige controles passen in de tijd van het team?"),
            Mistake("left", wrong=_CH_LEFT,
                    en="`{call}` gives {got}, and it should give {want}: you count the marks that get no careful "
                       "check. Which marks should `checked` count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de markeringen zonder zorgvuldige "
                       "controle. Welke markeringen moet `checked` tellen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of marks that get a careful check: no more than the "
                            "`marks` there are, and no more than the `capacity` of the team.",
                      "nl": "Vervang de `...` door het aantal markeringen met een zorgvuldige controle: niet meer dan "
                            "de `marks` die er zijn, en niet meer dan de `capacity` van het team."},
            "arguments": _args_text("marks, people, hours, needed",
                                    {"en": "the marks, the people, their hours and the seconds a check takes",
                                     "nl": "de markeringen, de mensen, de uren per persoon en de seconden voor een controle"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your count at most `marks`, and at "
                            "most `capacity`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is jouw aantal hoogstens `marks`, en "
                            "hoogstens `capacity`?"},
            "almost": {"en": "Right for the cases the check shows first, with more marks than time. But `{call}` "
                             "gives {got}, and it should give {want}. Can a team check more marks than there are?",
                       "nl": "Goed voor de eerste gevallen van de check, met meer markeringen dan tijd. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Kan een team meer markeringen controleren dan "
                             "er zijn?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on the first day, 520 of the 1000 marks get no "
                              "careful check, and on the last day 80 of the 2000. What should a team do with a mark "
                              "it could not check?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op de eerste dag krijgen 520 van de 1000 "
                              "markeringen geen zorgvuldige controle, en op de laatste dag 80 van de 2000. Wat moet "
                              "een team doen met een markering zonder controle?"},
        },
    ),
}

REQUIRED = ["review", "wrong_share", "checked", "verify"]

CASES = [
    ("review", _RE_START, "empty", None),
    ("review", "", "empty", None),
    ("review", _RE, "correct", None),
    ("review", _re("changed or new"), "correct", None),
    ("review", _re("new == True or changed == True"), "correct", None),
    ("review", _re("not (not new and not changed)"), "correct", None),
    ("review", _RE_BOTH, "wrong", "both"),
    ("review", _RE_CHANGED, "wrong", "changed"),
    ("review", _RE_SUPPORTS, "wrong", "supports"),
    ("review", _RE_NEW, "almost", None),
    ("review", _re("new == True"), "almost", None),
    ("review", _re("new and not changed"), "almost", None),
    ("review", _re("supports"), "wrong", None),
    ("review", _re("new or"), "error", None),
    ("review", _RE.replace("def review(new, changed, supports):", "def review(new, changed):"), "error",
     "arguments"),
    ("review", _RE.replace("    return \"none\"\n", "    answer = \"none\"\n"), "wrong", "unreached"),
    ("review", _RE.replace("    return \"none\"\n", "    print(\"none\")\n"), "wrong", "prints"),
    ("review", _RE + "    more = ...\n", "wrong", "dots-left"),
    ("review", "x = 1\n", "wrong", "no-function"),
    ("wrong_share", _WS_START, "empty", None),
    ("wrong_share", "", "empty", None),
    ("wrong_share", _WS, "correct", None),
    ("wrong_share", _ws("(1 - base) * false_alarm"), "correct", None),
    ("wrong_share", _ws("false_alarm - false_alarm * base"), "correct", None),
    ("wrong_share", _ws("false_alarm * (1.0 - base)"), "correct", None),
    ("wrong_share", _WS_OTHERS, "wrong", "others"),
    ("wrong_share", _WS_MISSES, "wrong", "misses"),
    ("wrong_share", _WS_SWAPPED, "wrong", "swapped"),
    ("wrong_share", _WS_SAME, "almost", None),
    ("wrong_share", _ws("false_alarm / 2"), "almost", None),
    ("wrong_share", _ws("hit * false_alarm"), "wrong", None),
    ("wrong_share", _ws("false_alarm * (1 - base"), "error", None),
    ("wrong_share", _WS.replace("def wrong_share(base, hit, false_alarm):", "def wrong_share(base, hit):"), "error",
     "arguments"),
    ("wrong_share", _WS.replace("    return wrong / (right + wrong)\n", "    answer = wrong / (right + wrong)\n"),
     "wrong", "no-return"),
    ("wrong_share", _WS.replace("    return wrong / (right + wrong)\n", "    print(wrong / (right + wrong))\n"),
     "wrong", "prints"),
    ("wrong_share", _WS + "    more = ...\n", "wrong", "dots-left"),
    ("wrong_share", "x = 1\n", "wrong", "no-function"),
    ("checked", _CH_START, "empty", None),
    ("checked", "", "empty", None),
    ("checked", _CH, "correct", None),
    ("checked", _ch("min(capacity, marks)"), "correct", None),
    ("checked", _ch("marks if marks < capacity else capacity"), "correct", None),
    ("checked", _ch("capacity if capacity < marks else marks"), "correct", None),
    ("checked", _CH_MAX, "wrong", "max"),
    ("checked", _CH_ALL, "wrong", "all"),
    ("checked", _CH_LEFT, "wrong", "left"),
    ("checked", _CH_CAPACITY, "almost", None),
    ("checked", _ch("people * hours * 3600 // needed"), "almost", None),
    ("checked", _ch("marks // 2"), "wrong", None),
    ("checked", _ch("min(marks,"), "error", None),
    ("checked", _CH.replace("def checked(marks, people, hours, needed):", "def checked(marks, people, hours):"),
     "error", "arguments"),
    ("checked", _CH.replace("    return min(marks, capacity)\n", "    answer = min(marks, capacity)\n"), "wrong",
     "no-return"),
    ("checked", _CH.replace("    return min(marks, capacity)\n", "    print(min(marks, capacity))\n"), "wrong",
     "prints"),
    ("checked", _CH + "    more = ...\n", "wrong", "dots-left"),
    ("checked", "x = 1\n", "wrong", "no-function"),
]
