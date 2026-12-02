# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-levels-of-automation: consent gives which suggestions of an AI system are carried out at
level 5, where the system acts only when a person approves, and veto gives the same at level 6, where it acts unless a
person objects in time.

Sources, read for this lesson:
- R. Parasuraman, T. B. Sheridan and C. D. Wickens, "A model for types and levels of human interaction with
  automation", IEEE Transactions on Systems, Man, and Cybernetics, Part A: Systems and Humans 30(3) (2000) 286-297,
  DOI 10.1109/3468.844354, as V. J. Gawron gives it in "Automation in Aviation: Definition of Automation", MITRE
  MTR190012 (2019): automation applied to four classes of functions, information acquisition, information analysis,
  decision and action selection, and action implementation; and their Table 1, "Levels of Automation of Decision and
  Action Selection" (p. 287), from "The computer offers no assistance: human must make all decisions and actions"
  (level 1) through "suggests one alternative" (4), "executes that suggestion if the human approved" (5), "allows the
  human a restricted time to veto before automatic execution" (6), "executes automatically, then necessarily informs
  the human" (7), "informs the human only if asked" (8) and "informs the human only if it, the computer, decides to"
  (9), to "The computer decides everything, acts autonomously, ignoring the human" (10). The scale goes back to
  T. B. Sheridan and W. L. Verplank (1978), which was not read itself.
- B. Shneiderman, "Human-centered artificial intelligence: reliable, safe & trustworthy", arXiv:2002.04087 (draft of
  February 23, 2020, version 29), published in the International Journal of Human-Computer Interaction 36(6) (2020)
  495-504, DOI 10.1080/10447318.2020.1741118 (the arXiv version was read): "Sheridan and Verplank's (1978) ten levels
  from human control to computer automation/autonomy"; Table 1, "Summary of the widely cited, but mind-limiting
  1-dimensional Sheridan-Verplank levels of automation/autonomy"; their one-dimensional list, "suggesting that
  increases in automation must come at the cost of lowering human control."; "Designers thought they had to choose a
  point on the one-dimensional line from human control to computer automation."; T. B. Sheridan (2000) quoted:
  "surprisingly, the level descriptions as published have been taken more seriously than were expected"; "The new
  goal is to seek high levels of human control AND high levels of automation"; high automation and low human
  control: "airbag deployment, anti-lock brakes, pacemakers, implantable defibrillators, or defensive weapons
  systems"; high human control and low automation: "bicycle riding, piano playing, baking, or playing with
  children"; low on both: "simple devices such as clocks or mousetraps, as well as deadly devices such as land
  mines"; "Well-designed user interfaces in elevators enable substantial automation while providing appropriate
  human control"; on digital cameras: "These designs give users high degree of control while also providing a high
  level of automation"; excessive automation, with the MCAS system of the Boeing 737 MAX as the example.
- T. B. Sheridan, Telerobotics, Automation, and Human Supervisory Control, MIT Press (1992), p. 1, as the Wikipedia
  article on supervisory control quotes it: "in the strictest sense, supervisory control means that one or more human
  operators are intermittently programming and continually receiving information from a computer that itself closes
  an autonomous control loop through artificial effectors to the controlled process or task environment."
- T. B. Sheridan, "Automation as alien: challenges for human factors", HindSight 20 (EUROCONTROL, winter 2014) 34-36:
  "But this is not a binary choice." (p. 35); on air traffic control, "Decision support tools at the 2-5 levels
  however, are appearing." (p. 35); "The implication from much research is that some intermediate level between full
  automation (what is possible) and full human control is best." (p. 36).

The quick checks lean on the lesson hai-mental-models (the gulf of evaluation, and the game of Bansal and colleagues
in which accepting every answer of an AI that is right on 80% of the objects earns nothing).

The 20 suggestions to block a payment, which of them are right and which ones the analyst looks at in time are made
up. Learner text in the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-levels-of-automation"
LANGS = ("en", "nl")


# ======== the course's own functions and the made-up suggestions =========================================================

def consent(right, seen):
    r = np.array(right)
    s = np.array(seen)
    return r * s


def veto(right, seen):
    r = np.array(right)
    s = np.array(seen)
    return 1 - s * (1 - r)


# 20 made-up suggestions of an AI system to block a payment as fraud. RIGHT has a 1 where the payment is fraud, so that
# the suggestion is right, and a 0 where it is a payment of a customer that is fine. SEEN has a 1 for each suggestion
# that the analyst looks at in time; the analyst judges every suggestion right that the analyst looks at.
RIGHT = [1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1]
SEEN = [1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1]


def all_done(right, seen):
    """Level 7: the system carries out every suggestion, and informs the analyst afterwards."""
    return np.ones(len(right), dtype=int)


def outcome(done) -> dict:
    """What a level leads to for the 20 suggestions: payments blocked, frauds let through and fine payments blocked."""
    d = np.array(done)
    r = np.array(RIGHT)
    return {"blocked": int(d.sum()), "missed": int((r * (1 - d)).sum()), "wrong": int(((1 - r) * d).sum())}


def numbers() -> dict:
    """The numbers the text uses."""
    return {
        "suggestions": len(RIGHT),
        "right": sum(RIGHT),
        "seen": sum(SEEN),
        "seen_wrong": sum(1 for r, s in zip(RIGHT, SEEN) if s and not r),
        "unseen_right": sum(1 for r, s in zip(RIGHT, SEEN) if r and not s),
        "level5": outcome(consent(RIGHT, SEEN)),
        "level6": outcome(veto(RIGHT, SEEN)),
        "level7": outcome(all_done(RIGHT, SEEN)),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:530px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "levels": "ten levels",
        "levels_caption": "Parasuraman, Sheridan and Wickens (2000)",
        "level_lines": ["no help: the person does it all", "offers all the options", "narrows them to a few",
                        "suggests one", "acts if the person approves", "acts unless vetoed in time",
                        "acts, then informs the person", "informs only if asked", "informs only if it decides to",
                        "decides and acts, ignores the person"],
        "axes": "two axes",
        "axes_caption": "Shneiderman (2020)",
        "automation": "computer automation",
        "control": "human control",
        "goal": "the goal",
        "upper_left": ["piano,", "bicycle"],
        "lower_left": ["clock,", "mousetrap"],
        "lower_right": ["airbag,", "pacemaker"],
        "upper_right": ["elevator,", "camera"],
        "stages": "four stages, a level for each",
        "stages_caption": "for example, a system that flags payments as fraud",
        "stage_names": [["gather", "information"], ["analyze", "it"], ["choose a", "decision"], ["carry", "it out"]],
        "alt": "Three diagrams. Ten levels, after Parasuraman, Sheridan and Wickens (2000), from 1, no help: the "
               "person does it all, through 4, suggests one, 5, acts if the person approves, 6, acts unless vetoed in "
               "time, and 7, acts, then informs the person, to 10, decides and acts, ignores the person. Two axes, "
               "after Shneiderman (2020): computer automation across and human control up; piano and bicycle high "
               "in control and low in automation, clock and mousetrap low in both, airbag and pacemaker high in "
               "automation and low in control, and elevator and camera high in both, the goal. Four stages, a level "
               "for each, for a system that flags payments as fraud: gather information at level {0}, analyze it at "
               "{1}, choose a decision at {2} and carry it out at {3}.",
    },
    "nl": {
        "levels": "tien niveaus",
        "levels_caption": "Parasuraman, Sheridan en Wickens (2000)",
        "level_lines": ["geen hulp: de mens doet alles", "biedt alle opties", "beperkt de opties tot een paar",
                        "stelt er één voor", "handelt als de mens akkoord geeft", "handelt, tenzij de mens op tijd "
                        "ingrijpt", "handelt, en meldt het daarna", "meldt alleen als de mens het vraagt",
                        "meldt alleen als het systeem wil", "beslist en handelt, negeert de mens"],
        "axes": "twee assen",
        "axes_caption": "Shneiderman (2020)",
        "automation": "automatisering door de computer",
        "control": "controle door de mens",
        "goal": "het doel",
        "upper_left": ["piano,", "fiets"],
        "lower_left": ["klok,", "muizenval"],
        "lower_right": ["airbag,", "pacemaker"],
        "upper_right": ["lift,", "camera"],
        "stages": "vier fasen, met elk een eigen niveau",
        "stages_caption": "bijvoorbeeld een systeem dat betalingen als fraude aanmerkt",
        "stage_names": [["informatie", "verzamelen"], ["informatie", "analyseren"], ["een besluit", "kiezen"],
                        ["het besluit", "uitvoeren"]],
        "alt": "Drie schema's. Tien niveaus, naar Parasuraman, Sheridan en Wickens (2000), van 1, geen hulp: de mens "
               "doet alles, via 4, stelt er één voor, 5, handelt als de mens akkoord geeft, 6, handelt, tenzij de "
               "mens op tijd ingrijpt, en 7, handelt, en meldt het daarna, tot 10, beslist en handelt, negeert de "
               "mens. Twee assen, naar Shneiderman (2020): automatisering door de computer naar rechts en controle "
               "door de mens omhoog; piano en fiets met veel controle en weinig automatisering, klok en muizenval "
               "met van allebei weinig, airbag en pacemaker met veel automatisering en weinig controle, en lift en "
               "camera met van allebei veel, het doel. Vier fasen, met elk een eigen niveau, voor een systeem dat betalingen als "
               "fraude aanmerkt: informatie verzamelen op niveau {0}, informatie analyseren op {1}, een besluit "
               "kiezen op {2} en het besluit uitvoeren op {3}.",
    },
}

# The levels of the example in the idea picture, one for each stage: the system reads every payment, gives each a
# score, suggests one decision, and blocks unless the analyst objects in time.
STAGE_LEVELS = [9, 8, 4, 6]


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", dash: str = "", width: float = 1.2) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _arrow(x1: float, y1: float, x2: float, y2: float, color: str, width: float = 1.2) -> list:
    """A line from (x1, y1) to (x2, y2) with its head at (x2, y2)."""
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    size = 4.0 + width
    bx, by = x2 - ux * size, y2 - uy * size
    px, py = -uy * size * 0.5, ux * size * 0.5
    return [_line(x1, y1, bx + ux * 0.5, by + uy * 0.5, color, width),
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{color};stroke:none"/>']


def _up_text(x: float, y: float, text_: str, size: float, weight: int, fill: str) -> str:
    """Text that reads upward, centered on (x, y)."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" transform="rotate(-90 {x:.1f} {y:.1f})" '
            f'style="font-size:{size}px;font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def idea_picture(lang: str) -> str:
    """Three diagrams in ink: the ten levels of automation, Shneiderman's two axes with examples in each quarter, and
    the four stages of Parasuraman, Sheridan and Wickens with a level for each in an example system."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["levels"], 8.5, 700, ink), _t(8, 25, w["levels_caption"], 6.5, 600, ink2)]
    for i, label in enumerate(w["level_lines"]):
        y = 141.0 - 11.0 * i
        parts += [_t(14, y, str(i + 1), 7, 700, ink, "middle"), _t(24, y, label, 6.3, 600, ink2)]
    parts += [_t(182, 14, w["axes"], 8.5, 700, ink), _t(182, 25, w["axes_caption"], 6.5, 600, ink2)]
    x0, y0, x1, y1 = 196.0, 132.0, 322.0, 38.0
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    parts += _arrow(x0, y0, x1, y0, ink) + _arrow(x0, y0, x0, y1, ink)
    parts += [_line(xm, y1 + 4, xm, y0, ink3, 0.6), _line(x0, ym, x1 - 4, ym, ink3, 0.6)]
    parts += [_t((x0 + x1) / 2, y0 + 11, w["automation"], 6.5, 600, ink2, "middle"),
              _up_text(x0 - 6, ym, w["control"], 6.5, 600, ink2)]
    quarters = [((x0 + xm) / 2, y1 + 18, w["upper_left"]), ((x0 + xm) / 2, ym + 18, w["lower_left"]),
                ((xm + x1) / 2, ym + 18, w["lower_right"]), ((xm + x1) / 2, y1 + 22, w["upper_right"])]
    for x, y, lines in quarters:
        parts += [_t(x, y + 9 * k, line_, 6.3, 600, ink2, "middle") for k, line_ in enumerate(lines)]
    parts.append(_t((xm + x1) / 2, y1 + 11, w["goal"], 7, 700, ink, "middle"))
    parts += [_t(8, 170, w["stages"], 8.5, 700, ink), _t(8, 181, w["stages_caption"], 6.5, 600, ink2)]
    base, unit = 252.0, 5.2
    for j, (level, names) in enumerate(zip(STAGE_LEVELS, w["stage_names"])):
        x = 48.0 + 78.0 * j
        parts.append(_rect(x - 13, base - unit * level, 26, unit * level, ink, "none", rx=1))
        parts.append(_t(x, base - unit * level - 4, str(level), 7.5, 700, ink, "middle"))
        parts += [_t(x, base + 11 + 8.5 * k, line_, 6.5, 600, ink2, "middle") for k, line_ in enumerate(names)]
        if j < 3:
            parts += _arrow(x + 22, base - 26, x + 56, base - 26, ink3, 0.8)
    parts.append(_line(8, base, 322, base, ink3, 0.6))
    return _svg(276, w["alt"].format(*STAGE_LEVELS), parts)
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


# ======== the pictures of the learner's own consent and veto =============================================================

YOURS_TEXT = {
    "en": {
        "consent": {
            "title": "Your consent() on 20 suggestions to block a payment",
            "intro": "An AI system flagged 20 made-up payments as fraud and suggests blocking each. A filled circle is "
                     "a payment that is fraud, where the suggestion is right; a hollow circle is a payment that is "
                     "fine. A small square marks each suggestion the analyst looks at in time. The row below shows "
                     "what your `consent` blocks at level 5, and the numbers count what that leads to.",
            "none": "As soon as your `consent` gives a 1 or a 0 for each of the 20 suggestions, they appear here.",
            "right": "Right: at level 5, the system blocks 10 payments, all of them fraud, and blocks no payment that "
                     "is fine. But 6 frauds go through: the analyst never looked at them, so nobody approved. What "
                     "would happen to those 6 at level 6?",
            "off": "Your row differs from the dashed row of the course below it. Does your `consent` give a 1 only "
                   "where the suggestion is right and the analyst looks at it?",
            "odd": "Your row holds numbers other than 1 and 0, in the squares that show them. A payment is blocked "
                   "or not: can your `consent` give a 1 or a 0 for each suggestion?",
            "elsewhere": "For these 20 suggestions, your `consent` gives the same as the course. The check tries "
                         "other cases too: what does the check say there?",
        },
        "veto": {
            "title": "Your veto() on the same 20 suggestions",
            "intro": "The same 20 suggestions, and the same analyst. The row below shows what your `veto` blocks at "
                     "level 6, and the bars compare the mistakes with those of level 5, where the system waits for "
                     "approval, and level 7, where it blocks every payment it flags and informs the analyst "
                     "afterwards.",
            "none": "As soon as your `veto` gives a 1 or a 0 for each of the 20 suggestions, they appear here.",
            "right": "Right: at level 6, the system blocks all 16 frauds, but also 2 payments that are fine: the "
                     "analyst did not look at them in time, so nobody objected. Level 5 lets 6 frauds through and "
                     "blocks no payment that is fine; level 7 blocks 4 payments that are fine. Which mistake costs "
                     "more for the bank, and which for a customer?",
            "off": "Your row differs from the dashed row of the course below it. Does your `veto` give a 0 only "
                   "where the analyst looks at a suggestion and finds it wrong?",
            "odd": "Your row holds numbers other than 1 and 0, in the squares that show them. A payment is blocked "
                   "or not: can your `veto` give a 1 or a 0 for each suggestion?",
            "elsewhere": "For these 20 suggestions, your `veto` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "suggests": "AI suggests a block",
        "looks": "analyst looks in time",
        "yours": {"consent": "your consent(): blocks", "veto": "your veto(): blocks"},
        "course": "course: blocks",
        "blocked": "blocked",
        "missed": "frauds let through",
        "wrong": "fine payments blocked",
        "levels": ["level 5: waits for approval", "level 6: your veto()", "level 7: blocks all"],
        "alt": "your {name} blocks {blocked} payments; {missed} frauds go through, and {wrong} payments that are "
               "fine are blocked",
    },
    "nl": {
        "consent": {
            "title": "Je consent() voor 20 voorstellen om een betaling te blokkeren",
            "intro": "Een AI-systeem merkte 20 verzonnen betalingen aan als fraude en stelt voor om elke betaling te "
                     "blokkeren. Een gevulde cirkel is een betaling die fraude is, waar het voorstel klopt; een holle "
                     "cirkel is een betaling die in orde is. Een vierkantje staat bij elk voorstel dat de analist op "
                     "tijd bekijkt. De rij eronder laat zien wat je `consent` op niveau 5 blokkeert, en de getallen "
                     "tellen wat dat oplevert.",
            "none": "Zodra je `consent` voor elk van de 20 voorstellen een 1 of een 0 geeft, verschijnen de "
                    "voorstellen hier.",
            "right": "Goed: op niveau 5 blokkeert het systeem 10 betalingen, allemaal fraude, en geen enkele betaling "
                     "die in orde is. Toch gaan 6 fraudes door: de analist heeft de voorstellen niet bekeken, en "
                     "zonder akkoord gebeurt er niets. Wat zou er op niveau 6 met deze 6 gebeuren?",
            "off": "Je rij wijkt af van de gestippelde rij van de course eronder. Geeft je `consent` alleen een 1 "
                   "waar het voorstel klopt en de analist het voorstel bekijkt?",
            "odd": "Je rij bevat andere getallen dan 1 en 0, in de vierkantjes met een getal. Een betaling is "
                   "geblokkeerd of niet: kan je `consent` voor elk voorstel een 1 of een 0 geven?",
            "elsewhere": "Voor deze 20 voorstellen geeft je `consent` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "veto": {
            "title": "Je veto() voor dezelfde 20 voorstellen",
            "intro": "Dezelfde 20 voorstellen, en dezelfde analist. De rij eronder laat zien wat je `veto` op niveau "
                     "6 blokkeert, en de balken vergelijken de fouten met niveau 5, waar het systeem op akkoord "
                     "wacht, en niveau 7, waar het systeem elke aangemerkte betaling blokkeert en de analist achteraf "
                     "inlicht.",
            "none": "Zodra je `veto` voor elk van de 20 voorstellen een 1 of een 0 geeft, verschijnen de voorstellen "
                    "hier.",
            "right": "Goed: op niveau 6 blokkeert het systeem alle 16 fraudes, maar ook 2 betalingen die in orde "
                     "zijn: de analist heeft deze voorstellen niet op tijd bekeken, en zonder bezwaar gaat de "
                     "blokkade door. Niveau 5 laat 6 fraudes door en blokkeert geen betaling die in orde is; niveau "
                     "7 blokkeert 4 betalingen die in orde zijn. Welke fout kost de bank meer, en welke een klant?",
            "off": "Je rij wijkt af van de gestippelde rij van de course eronder. Geeft je `veto` alleen een 0 waar "
                   "de analist een voorstel bekijkt en het voorstel fout vindt?",
            "odd": "Je rij bevat andere getallen dan 1 en 0, in de vierkantjes met een getal. Een betaling is "
                   "geblokkeerd of niet: kan je `veto` voor elk voorstel een 1 of een 0 geven?",
            "elsewhere": "Voor deze 20 voorstellen geeft je `veto` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "suggests": "AI stelt blokkade voor",
        "looks": "analist kijkt op tijd",
        "yours": {"consent": "je consent(): blokkeert", "veto": "je veto(): blokkeert"},
        "course": "course: blokkeert",
        "blocked": "geblokkeerd",
        "missed": "fraudes doorgelaten",
        "wrong": "goede betalingen geblokkeerd",
        "levels": ["niveau 5: wacht op akkoord", "niveau 6: je veto()", "niveau 7: blokkeert alles"],
        "alt": "je {name} blokkeert {blocked} betalingen; {missed} fraudes gaan door, en {wrong} betalingen die in "
               "orde zijn worden geblokkeerd",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_)) \
        and math.isfinite(float(v))


def _checked(fn):
    """fn, stopping with an error when it does not give one finite number for each of the 20 suggestions; the
    numbers as a list of floats."""
    def run_(*args):
        with np.errstate(all="ignore"):
            v = fn(*copy.deepcopy(args))
        a = np.asarray(v, dtype=float)
        if a.shape != (len(RIGHT),) or not np.all(np.isfinite(a)):
            raise ValueError("not one number per suggestion")
        return [float(x) for x in a]
    return run_


def _differs(a: list, b: list) -> bool:
    return any(abs(x - y) > 1e-6 for x, y in zip(a, b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)

    def run_():
        with np.errstate(all="ignore"):
            return [fn(*copy.deepcopy(c)) for c in cases]
    found = _call(run_)
    with np.errstate(all="ignore"):
        want = [course(*c) for c in cases]
    return type(found) is not list or not check.same_value(found, want)


def _odd(v: float) -> bool:
    """True for a value that is neither 1 nor 0."""
    return min(abs(v), abs(v - 1)) > 1e-6


def _verdict_note(w: dict, mine: list, off: bool, elsewhere: bool) -> str:
    """The note under a picture: values that are neither 1 nor 0, else what differs in the picture, else what differs
    in the check, else why it is right."""
    if any(_odd(v) for v in mine):
        return _note(w["odd"], _LOSS_UI)
    if off:
        return _note(w["off"], _LOSS_UI)
    return _note(w["elsewhere"], _LOSS_UI) if elsewhere else _note(w["right"])


_X0, _DX = 112.0, 10.6


def _row_x(i: int) -> float:
    return _X0 + _DX * i


def suggestions_svg(name: str, mine: list, want: list, lang: str) -> tuple:
    """The 20 suggestions, which the analyst looks at, what the learner's function blocks, the course's blocks
    dashed below where they differ, and what the learner's blocks lead to; the height used and True when anything
    differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    off = _differs(mine, want)
    color = loss if off else pred
    parts = []
    rows = [(16.0, words_["suggests"]), (32.0, words_["looks"]), (50.0, words_["yours"][name])]
    if off:
        rows.append((66.0, words_["course"]))
    for y, label in rows:
        parts.append(_t(8, y + 2.5, label, 6.8, 600, ink2))
    for i, (r, s) in enumerate(zip(RIGHT, SEEN)):
        x = _row_x(i)
        parts.append(_circle(x, 16, 3.4, ink if r else "var(--ea-page)", ink, width=1.1))
        parts.append(_rect(x - 2, 30, 4, 4, ink, "none", rx=0) if s else _circle(x, 32, 0.8, ink3))
        if _odd(mine[i]):
            parts.append(_rect(x - 4.4, 45.6, 8.8, 8.8, "var(--ea-page)", loss, rx=1))
            parts.append(_t(x, 52.6, _num(float(f"{mine[i]:.2g}"), lang), 5.5, 700, loss, "middle"))
        else:
            blocked = mine[i] >= 0.5
            parts.append(_rect(x - 3.6, 46.4, 7.2, 7.2, color if blocked else "var(--ea-page)", color, rx=1))
        if off:
            parts.append(_rect(x - 3.6, 62.4, 7.2, 7.2, "none", ink2, "2 1.5", rx=1) if want[i] >= 0.5
                         else _circle(x, 66, 0.8, ink3))
    got = outcome([1 if v >= 0.5 else 0 for v in mine])
    y = 90.0 if off else 76.0
    for k, (key, tone) in enumerate((("blocked", color), ("missed", loss), ("wrong", loss))):
        x = 60.0 + 105.0 * k
        parts += [_t(x, y, str(got[key]), 12, 700, tone, "middle"), _t(x, y + 11, words_[key], 6.8, 600, ink2,
                                                                      "middle")]
    alt = words_["alt"].format(name=f"{name}()", **got)
    return parts, y + 18, alt, off


def consent_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["consent"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: _checked(fn)(list(RIGHT), list(SEEN)))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [float(x) for x in consent(RIGHT, SEEN)]
    parts, height, alt, off = suggestions_svg("consent", got, want, lang)
    note = _verdict_note(w, got, off, not off and _elsewhere(seen, fn, consent))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


_B_ZERO, _B_SCALE, _B_MAX = 112.0, 13.0, 7.0


def veto_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["veto"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: _checked(fn)(list(RIGHT), list(SEEN)))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [float(x) for x in veto(RIGHT, SEEN)]
    parts, top, alt, off = suggestions_svg("veto", got, want, lang)
    ink2, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    color = "var(--ea-loss-text)" if off else "var(--ea-pred)"
    mine = outcome([1 if v >= 0.5 else 0 for v in got])
    levels = [outcome(consent(RIGHT, SEEN)), mine, outcome(all_done(RIGHT, SEEN))]
    top += 6
    for k, key in enumerate(("missed", "wrong")):
        x0 = _B_ZERO + 110.0 * k
        parts.append(_t(x0, top + 6, words_[key], 6.8, 700, ink2))
        parts.append(_line(x0, top + 10, x0, top + 64, ink3, 0.6))
        for j, result in enumerate(levels):
            y = top + 20 + 17 * j
            tone = color if j == 1 else ink2
            parts.append(_rect(x0, y - 4.5, _B_SCALE * min(result[key], _B_MAX), 9, tone, "none", rx=1))
            parts.append(_t(x0 + _B_SCALE * min(result[key], _B_MAX) + 4, y + 3, str(result[key]), 7.5, 700, tone))
    for j, label in enumerate(words_["levels"]):
        parts.append(_t(8, top + 22.5 + 17 * j, label, 6.8, 600, ink2))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(top + 70, alt, parts) + _verdict_note(
        w, got, off, not off and _elsewhere(seen, fn, veto)), alt=w["title"])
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

# ======== the exercises ===================================================================================================

def _plain_number(x) -> str:
    """A number the way Python shows it: a whole number as such, else rounded to 4 decimals, and a huge one as
    `4.2e+18`."""
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    x = float(x)
    if not math.isfinite(x) or abs(x) >= 1e6:
        return f"{x:.3g}"
    return repr(round(x, 4) + 0.0)


def _shown(v) -> str:
    """A value in a check message: numbers as Python shows them, and an array as a list."""
    if isinstance(v, (list, tuple, np.ndarray)) and np.ndim(v) > 0:
        return "[" + ", ".join(_shown(x) for x in v) + "]"
    if isinstance(v, np.ndarray):
        v = v[()]
    if _number(v) or isinstance(v, (float, np.floating)):
        return _plain_number(v)
    return check._as_python(v)


_IMPORT = "import numpy as np\n\n\n"


# exercise 1: consent, level 5
def _cs(fill: str) -> str:
    return (_IMPORT + "def consent(right, seen):\n    r = np.array(right)\n    s = np.array(seen)\n"
            + f"    return {fill}\n")


_C_START = _cs("...")
_C = _cs("r * s")
_C_SEEN = _cs("s")
_C_VETO = _cs("1 - s * (1 - r)")
_C_FLIP = _cs("s * (1 - r)")
_C_ALL = _cs("np.ones(len(r))")
_C_RIGHT = _cs("r")


# exercise 2: veto, level 6
def _vt(fill: str) -> str:
    return (_IMPORT + "def veto(right, seen):\n    r = np.array(right)\n    s = np.array(seen)\n"
            + f"    return {fill}\n")


_V_START = _vt("...")
_V = _vt("1 - s * (1 - r)")
_V_CONSENT = _vt("r * s")
_V_RIGHT = _vt("r")
_V_ALL = _vt("np.ones(len(r))")
_V_UNSEEN = _vt("1 - s")
_V_SUM = _vt("r + 1 - s")

# In every visible case, each right suggestion is looked at; a hidden case has a right suggestion that nobody looks at.
_C_VISIBLE = [([1, 1, 0, 1], [1, 1, 1, 1]), ([1, 0, 1, 0], [1, 0, 1, 1]), ([1, 1, 0, 1, 0], [1, 1, 0, 1, 1])]
_V_VISIBLE = [([1, 1, 0, 1], [1, 1, 1, 1]), ([1, 0, 1, 0], [1, 0, 1, 1]), ([0, 1, 0], [0, 1, 0])]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}
_GIVEN = {"en": "whether each suggestion is right and whether the analyst looks at it in time",
          "nl": "of elk voorstel klopt en of de analist het voorstel op tijd bekijkt"}

EXERCISES = {
    "consent": FunctionBox(
        name="consent",
        function="consent",
        start=_C_START,
        solution=_C,
        visible=_C_VISIBLE,
        hidden=[([1, 1, 0, 1], [1, 0, 1, 0]), ([1, 0, 1, 1, 0, 1], [0, 0, 1, 0, 1, 1]), ([1, 1, 1], [0, 0, 0]),
                (list(RIGHT), list(SEEN))],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=consent_picture,
        mistakes=[
            Mistake("seen", wrong=_C_SEEN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function blocks every payment the "
                       "analyst looks at, even where the suggestion is wrong. What does the analyst do with a wrong "
                       "suggestion?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie blokkeert elke betaling die de "
                       "analist bekijkt, ook waar het voorstel fout is. Wat doet de analist met een fout voorstel?"),
            Mistake("veto", wrong=_C_VETO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function blocks the payments that "
                       "nobody looks at, as at level 6. At level 5, what happens to a suggestion that nobody "
                       "approves?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie blokkeert de betalingen die "
                       "niemand bekijkt, zoals op niveau 6. Wat gebeurt er op niveau 5 met een voorstel zonder "
                       "akkoord?"),
            Mistake("flip", wrong=_C_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function blocks where the analyst "
                       "looks and the suggestion is wrong. Which suggestions does the analyst approve?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie blokkeert waar de analist kijkt "
                       "en het voorstel fout is. Welke voorstellen keurt de analist goed?"),
            Mistake("all", wrong=_C_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function blocks every payment, as "
                       "at level 7. Which suggestions get the approval of the analyst?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie blokkeert elke betaling, zoals "
                       "op niveau 7. Welke voorstellen krijgen een akkoord van de analist?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a 1 where the suggestion is right and the analyst looks at it in "
                            "time, and a 0 for every other suggestion.",
                      "nl": "Vervang de `...` door een 1 waar het voorstel klopt en de analist het voorstel op tijd "
                            "bekijkt, en een 0 bij elk ander voorstel."},
            "arguments": _args_text("right, seen", _GIVEN),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give a 1 only "
                            "where `r` is 1 and `s` is 1, and a 0 for every other suggestion?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie alleen een 1 waar `r` "
                            "1 is en `s` 1 is, en een 0 bij elk ander voorstel?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, nobody looks in time at a suggestion that is right. What happens "
                             "at level 5 to a suggestion that nobody approves?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier bekijkt niemand op tijd een voorstel dat klopt. Wat gebeurt "
                             "er op niveau 5 met een voorstel zonder akkoord?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which frauds go through, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke fraudes gaan door, en waarom?"},
        },
    ),
    "veto": FunctionBox(
        name="veto",
        function="veto",
        start=_V_START,
        solution=_V,
        visible=_V_VISIBLE,
        hidden=[([1, 1, 0, 1], [1, 0, 1, 0]), ([0, 1, 1, 0, 1], [0, 0, 1, 1, 1]), ([1, 1], [0, 0]),
                (list(RIGHT), list(SEEN))],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=veto_picture,
        mistakes=[
            Mistake("consent", wrong=_V_CONSENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function blocks only what the "
                       "analyst approves, as at level 5. At level 6, what happens to a suggestion that nobody looks "
                       "at in time?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie blokkeert alleen wat de analist "
                       "goedkeurt, zoals op niveau 5. Wat gebeurt er op niveau 6 met een voorstel dat niemand op tijd "
                       "bekijkt?"),
            Mistake("right", wrong=_V_RIGHT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function blocks exactly the "
                       "frauds, as if the analyst looked at every suggestion. What happens to a wrong suggestion "
                       "that nobody looks at in time?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie blokkeert precies de fraudes, "
                       "alsof de analist elk voorstel bekeek. Wat gebeurt er met een fout voorstel dat niemand op "
                       "tijd bekijkt?"),
            Mistake("all", wrong=_V_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function blocks every payment, as "
                       "at level 7. What does the analyst do with a wrong suggestion, when the analyst looks at it "
                       "in time?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie blokkeert elke betaling, zoals "
                       "op niveau 7. Wat doet de analist met een fout voorstel dat de analist op tijd bekijkt?"),
            Mistake("unseen", wrong=_V_UNSEEN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function blocks only the payments "
                       "that nobody looks at. What does the analyst do with a suggestion that is right?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie blokkeert alleen de betalingen "
                       "die niemand bekijkt. Wat doet de analist met een voorstel dat klopt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a 0 where the analyst looks at a suggestion in time and finds it "
                            "wrong, and a 1 for every other suggestion.",
                      "nl": "Vervang de `...` door een 0 waar de analist een voorstel op tijd bekijkt en het voorstel "
                            "fout vindt, en een 1 bij elk ander voorstel."},
            "arguments": _args_text("right, seen", _GIVEN),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give a 0 only "
                            "where `s` is 1 and `r` is 0, and a 1 for every other suggestion?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie alleen een 0 waar `s` "
                            "1 is en `r` 0 is, en een 1 bij elk ander voorstel?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, nobody looks in time at a suggestion that is right. Should your "
                             "function give a 1 or a 0 for it?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier bekijkt niemand op tijd een voorstel dat klopt. Moet je "
                             "functie daar een 1 of een 0 geven?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which level makes which mistake?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk niveau maakt welke fout?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["consent", "veto", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("consent", _C_START, "empty", None),
    ("consent", "", "empty", None),
    ("consent", _C, "correct", None),
    ("consent", _cs("s * r"), "correct", None),
    ("consent", _cs("r & s"), "correct", None),
    ("consent", _cs("np.minimum(r, s)"), "correct", None),
    ("consent", _cs("np.where(s == 1, r, 0)"), "correct", None),
    ("consent", _C_SEEN, "wrong", "seen"),
    ("consent", _cs("np.array(seen)"), "wrong", "seen"),
    ("consent", _C_VETO, "wrong", "veto"),
    ("consent", _cs("1 - s + s * r"), "wrong", "veto"),
    ("consent", _C_FLIP, "wrong", "flip"),
    ("consent", _cs("s - r * s"), "wrong", "flip"),
    ("consent", _C_ALL, "wrong", "all"),
    ("consent", _cs("r * 0 + 1"), "wrong", "all"),
    ("consent", _C_RIGHT, "almost", None),
    ("consent", _cs("np.array(right)"), "almost", None),
    ("consent", _cs("(r == 1) & (s == 1)"), "wrong", None),
    ("consent", _cs("r * s)"), "error", None),
    ("consent", _C.replace("def consent(right, seen):", "def consent(right, seen, n):"), "error", "arguments"),
    ("consent", _C.replace("    return ", "    if len(right) == -1:\n        return "), "wrong", "unreached"),
    ("consent", _C.replace("return", "answer ="), "wrong", "no-return"),
    ("consent", _C.replace("    return ", "    print(r)\n    answer = "), "wrong", "prints"),
    ("consent", _C.replace("    s = np.array(seen)\n", "    s = np.array(seen)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("consent", "x = 1\n", "wrong", "no-function"),
    ("veto", _V_START, "empty", None),
    ("veto", "", "empty", None),
    ("veto", _V, "correct", None),
    ("veto", _vt("1 - s + s * r"), "correct", None),
    ("veto", _vt("np.maximum(r, 1 - s)"), "correct", None),
    ("veto", _vt("np.where(s == 1, r, 1)"), "correct", None),
    ("veto", _vt("r | (1 - s)"), "correct", None),
    ("veto", _V_CONSENT, "wrong", "consent"),
    ("veto", _vt("np.minimum(r, s)"), "wrong", "consent"),
    ("veto", _V_RIGHT, "wrong", "right"),
    ("veto", _vt("np.array(right)"), "wrong", "right"),
    ("veto", _V_ALL, "wrong", "all"),
    ("veto", _vt("r * 0 + 1"), "wrong", "all"),
    ("veto", _V_UNSEEN, "wrong", "unseen"),
    ("veto", _vt("np.where(s == 1, 0, 1)"), "wrong", "unseen"),
    ("veto", _V_SUM, "almost", None),
    ("veto", _vt("1 - s + r"), "almost", None),
    ("veto", _vt("s * (1 - r)"), "wrong", None),
    ("veto", _vt("1 - s * (1 - r))"), "error", None),
    ("veto", _V.replace("def veto(right, seen):", "def veto(right):"), "error", "arguments"),
    ("veto", _V.replace("    return ", "    if len(right) == -1:\n        return "), "wrong", "unreached"),
    ("veto", _V.replace("    return", "    answer ="), "wrong", "no-return"),
    ("veto", _V.replace("    return ", "    print(s)\n    answer = "), "wrong", "prints"),
    ("veto", _V.replace("    r = np.array(right)\n", "    r = np.array(right)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("veto", "x = 1\n", "wrong", "no-function"),
]
