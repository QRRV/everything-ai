# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-mental-models: error_rate gives how often an AI system is wrong within a group of objects
that a user can recognize, and earnings gives what a user's choices earn per object in a game like that of Bansal and
colleagues.

Sources, read for this lesson:
- D. A. Norman, "Some observations on mental models", in D. Gentner and A. L. Stevens (eds.), Mental Models,
  Lawrence Erlbaum (1983) 7-14 (the chapter in the preview of the 2014 reissue): "In interacting with the
  environment, with others, and with the artifacts of technology, people form internal, mental models of themselves
  and of the things with which they are interacting." (p. 7); "These models need not be technically accurate (and
  usually are not), but they must be functional." (p. 7); "Mental models are incomplete." (p. 8); "Mental models do
  not have firm boundaries: similar devices and operations get confused with one another." (p. 8); a calculator user
  who cleared the calculator before each problem, "hitting the clear button several times" (p. 10).
- E. L. Hutchins, J. D. Hollan and D. A. Norman, "Direct manipulation interfaces", Human-Computer Interaction 1(4)
  (1985) 311-338, DOI 10.1207/s15327051hci0104_2 (two copies of the paper): "These are referred to as the gulf of
  execution and the gulf of evaluation (Figure 3)." (p. 318); "The gulf of execution is bridged by making the
  commands and mechanisms of the system match the thoughts and goals of the user." (p. 318); "The gulf of evaluation
  is bridged by making the output displays present a good conceptual model of the system that is readily perceived,
  interpreted, and evaluated." (p. 318).
- D. Norman, The Design of Everyday Things, revised and expanded edition, Basic Books (2013) (chapters 1 and 2):
  "A conceptual model is an explanation, usually highly simplified, of how something works." (chapter 1); "The
  files, folders, and icons you see displayed on a computer screen help people create the conceptual model of
  documents and folders inside the computer" (chapter 1), which holds no folders itself;
  "Mental models, as the name implies, are the conceptual models in people's minds that represent their
  understanding of how things work." (chapter 1); "The designer expects the user's model to be identical to
  the design model, but because designers cannot communicate directly with users, the entire burden of
  communication is on the system image." (chapter 1); "When people use something, they face two gulfs: the Gulf of
  Execution, where they try to figure out how it operates, and the Gulf of Evaluation, where they try to figure out
  what happened" (chapter 2).
- J. Johnson, T. L. Roberts, W. Verplank, D. C. Smith, C. H. Irby, M. Beard and K. Mackey, "The Xerox Star: a
  retrospective", Computer 22(9) (1989) 11-26, DOI 10.1109/2.35211 (a scan of the print and a web version): the Star
  came out in April 1981, with the Desktop as the first view, and "an analogy with real offices to make the system
  easy to learn." (p. 13).
- G. Bansal, B. Nushi, E. Kamar, D. Weld, W. Lasecki and E. Horvitz, "A case for backward compatibility for
  human-AI teams", ICML Workshop on Human in the Loop Learning (2019), arXiv:1906.01148 (the paper), on the game of
  the same team: workers "form a team with an AI, named Marvin, and label a set of objects"; Marvin's recommendation
  "is initially correct 80% of the time"; accepting a right recommendation earns 4 cents, accepting a wrong one costs
  16 cents, and doing the work by hand earns nothing (Table 1); "humans create a mental model of AI agents". The
  study of mental models itself is G. Bansal and colleagues, "Beyond accuracy: the role of mental models in human-AI
  team performance", HCOMP 2019, DOI 10.1609/hcomp.v7i1.5285 (the paper itself was not readable); in G. Bansal,
  Three Maxims for Developing Human-Centered AI for Decision Making, PhD dissertation, University of Washington
  (2021), its chapter 3: people "find it easier to create such mental models when the system's error boundary is
  simple and deterministic" (p. 23), and "Team performance decreases as the number of conjuncts in the error
  boundary is increased." (Figure 3.5).
- T. Kulesza, S. Stumpf, M. M. Burnett and I. Kwan, "Tell me more? The effects of mental model soundness on
  personalizing an intelligent agent", CHI 2012, DOI 10.1145/2207676.2207678 (the paper): "Our study was completed by
  62 participants"; five days with a music recommender; one group got a tutorial on how the recommender works;
  "participants who most improved their mental models during the study were significantly more likely to make the
  recommender operate to their satisfaction."
- M. Eslami, A. Rickman, K. Vaccaro, A. Aleyasen, A. Vuong, K. Karahalios, K. Hamilton and C. Sandvig, the paper
  whose title ends in "Reasoning about invisible algorithms in news feeds" and opens with the words of a participant,
  CHI 2015, DOI 10.1145/2702123.2702556 (the paper): "we conducted a user study with 40 Facebook users";
  "Surprisingly, more than half of the participants (62.5%) were not aware of the News Feed curation algorithm's
  existence at all."; "We also found participants often attributed missing stories to their friends' decisions to
  exclude them rather than to Facebook News Feed algorithm."
- P. Khadpe, R. Krishna, L. Fei-Fei, J. T. Hancock and M. S. Bernstein, "Conceptual metaphors impact perceptions of
  human-AI collaboration", Proceedings of the ACM on Human-Computer Interaction 4(CSCW2) (2020) 163, DOI
  10.1145/3415234 (the paper on arXiv, 2008.02311): a Wizard-of-Oz chatbot for planning a trip, described as a
  "trained professional travel assistant", a "shrewd travel executive", a "toddler" or an "inexperienced teenager";
  "After these exclusions, we had a sample size of 140 participants"; on a 5-point Likert scale, "In the high
  competence condition, the intention to adopt was rated at (3.42±1.33)" and "in the low competence condition, it
  was rated (4.25±0.96)"; "projecting competence may help attract new users, but those users may discard the agent
  unless it can quickly correct with a lower competence metaphor."
- W. Kempton, "Two theories of home heat control", Cognitive Science 10 (1986) 75-90 (a scan of the paper): the
  feedback theory "holds that the thermostat senses temperature and turns the furnace on and off to maintain an even
  temperature."; the valve theory "holds that the thermostat controls the amount of heat. That is, like a gas burner
  or a water valve, a higher setting causes a higher rate of flow." (p. 78); in a study in Wales of 38 houses, "62%
  said it would" warm up quicker with the thermostat turned up full (p. 84); "I estimate that 25% to 50% of the U.S.
  population uses at least part of the valve theory." (p. 85); "More fuel is consumed at higher settings than at
  lower ones." (p. 86).

The quick checks lean on the lesson hai-technology-acceptance (the scale score as the mean of the answers, and
facilitating conditions acting on use rather than on the intention).

The 20 objects, the AI's answers and the four users of the pictures are made up. Learner text in the pictures goes
through html.escape.
"""
import ast
import copy
import html
import math

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-mental-models"
LANGS = ("en", "nl")


# ======== the course's own functions and the made-up game ===============================================================

def error_rate(right, where):
    r = np.array(right)
    w = np.array(where)
    return 1 - r[w].mean()


def earnings(trust, right, reward, penalty):
    t = np.array(trust)
    r = np.array(right)
    cents = reward * r - penalty * (1 - r)
    return (cents * t).mean()


# The game of Bansal and colleagues: an AI that is right on 80% of the objects; accepting a right answer earns 4 cents,
# accepting a wrong one costs 16 cents, and doing the work by hand earns nothing.
REWARD, PENALTY = 4, 16

# 20 made-up objects with two features a user can see: a shape and a fill. The AI is wrong on 3 of the 4 hollow
# squares and on 1 hollow circle, and right on the other 16.
SHAPES = ["circle", "square", "square", "circle", "circle", "square", "circle", "square", "circle", "square",
          "square", "circle", "circle", "square", "square", "circle", "circle", "square", "circle", "circle"]
FILLS = ["filled", "hollow", "filled", "hollow", "filled", "hollow", "hollow", "filled", "filled", "hollow",
         "filled", "hollow", "filled", "hollow", "filled", "hollow", "filled", "filled", "hollow", "filled"]
RIGHT = [1, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1]

# The groups of the first picture: the four kinds of object, then all 20 objects at once.
KINDS = [("filled", "circle"), ("hollow", "circle"), ("filled", "square"), ("hollow", "square")]
WHERE = [[s == shape and f == fill for s, f in zip(SHAPES, FILLS)] for fill, shape in KINDS] + [[True] * 20]

# Four made-up users and their rules: A accepts every answer, B does every square by hand, C does every hollow square
# by hand, and D accepts exactly the right answers.
USERS = ["A", "B", "C", "D"]
TRUST = [
    [1] * 20,
    [0 if s == "square" else 1 for s in SHAPES],
    [0 if s == "square" and f == "hollow" else 1 for s, f in zip(SHAPES, FILLS)],
    list(RIGHT),
]


def numbers() -> dict:
    """The numbers the text uses."""
    return {
        "objects": len(RIGHT),
        "ai_right": round(float(np.mean(RIGHT)), 2),
        "group_sizes": [sum(w) for w in WHERE],
        "group_wrong": [sum(1 - r for r, x in zip(RIGHT, w) if x) for w in WHERE],
        "error_rate": [round(float(error_rate(RIGHT, w)), 2) for w in WHERE],
        "earnings": [round(float(earnings(t, RIGHT, REWARD, PENALTY)), 2) for t in TRUST],
        "by_hand": [20 - sum(t) for t in TRUST],
        "by_hand_right": [sum(r for r, x in zip(RIGHT, t) if not x) for t in TRUST],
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
        "gulfs": "two gulfs",
        "gulfs_caption": "Hutchins, Hollan and Norman (1985)",
        "want": "what you want",
        "system": "the system",
        "execution": "gulf of execution",
        "execution_question": "how do I make it do this?",
        "evaluation": "gulf of evaluation",
        "evaluation_question": "what did it do?",
        "models": "three models",
        "models_caption": "Norman (2013)",
        "designer": "designer's model",
        "image": "system image",
        "user": "user's model",
        "designer_lines": ["a conceptual model,", "often with a metaphor"],
        "image_lines": ["the system, its screen", "and its instructions"],
        "user_lines": ["a mental model, built", "from the system image"],
        "meet": "the designer and the user meet only through the system image",
        "alt": "Two diagrams. Two gulfs: an arrow from what you want to the system is the gulf of execution, how do I "
               "make it do this; an arrow back from the system to what you want is the gulf of evaluation, what did "
               "it do. Three models: the designer's model, a conceptual model, often with a metaphor, points to the "
               "system image, the system with its screen and its instructions, which points to the user's model, a "
               "mental model built from the system image; the designer and the user meet only through the system "
               "image.",
    },
    "nl": {
        "gulfs": "twee gulfs",
        "gulfs_caption": "Hutchins, Hollan en Norman (1985)",
        "want": "wat je wilt",
        "system": "het systeem",
        "execution": "gulf of execution",
        "execution_question": "hoe laat ik het systeem dit doen?",
        "evaluation": "gulf of evaluation",
        "evaluation_question": "wat heeft het systeem gedaan?",
        "models": "drie modellen",
        "models_caption": "Norman (2013)",
        "designer": "model van de ontwerper",
        "image": "systeembeeld",
        "user": "model van de gebruiker",
        "designer_lines": ["een conceptueel model,", "vaak met een metafoor"],
        "image_lines": ["het systeem, het scherm", "en de uitleg erbij"],
        "user_lines": ["een mentaal model, gebouwd", "uit het systeembeeld"],
        "meet": "ontwerper en gebruiker ontmoeten elkaar alleen via het systeembeeld",
        "alt": "Twee schema's. Twee gulfs: een pijl van wat je wilt naar het systeem is de gulf of execution, hoe laat "
               "ik het systeem dit doen; een pijl terug van het systeem naar wat je wilt is de gulf of evaluation, "
               "wat heeft het systeem gedaan. Drie modellen: het model van de ontwerper, een conceptueel model, vaak "
               "met een metafoor, wijst naar het systeembeeld, het systeem met het scherm en de uitleg erbij, en het "
               "systeembeeld wijst naar het model van de gebruiker, een mentaal model gebouwd uit het systeembeeld; "
               "ontwerper en gebruiker ontmoeten elkaar alleen via het systeembeeld.",
    },
}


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
    size = 5.0 + width
    bx, by = x2 - ux * size, y2 - uy * size
    px, py = -uy * size * 0.5, ux * size * 0.5
    return [_line(x1, y1, bx + ux * 0.5, by + uy * 0.5, color, width),
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{color};stroke:none"/>']


def _box(x: float, y: float, w: float, h: float, label: str, color: str, size: float = 7.5) -> list:
    return [_rect(x, y, w, h, "var(--ea-page)", color, rx=3),
            _t(x + w / 2, y + h / 2 + 3, label, size, 700, color, "middle")]


def idea_picture(lang: str) -> str:
    """Two diagrams in ink: the gulfs of execution and evaluation between what a person wants and the system, and
    Norman's three models, with the system image between the designer's model and the user's model."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["gulfs"], 8.5, 700, ink), _t(8, 26, w["gulfs_caption"], 7, 600, ink2)]
    parts += _box(8, 52, 92, 34, w["want"], ink) + _box(230, 52, 92, 34, w["system"], ink)
    parts += _arrow(101, 60, 229, 60, ink)
    parts += [_t(165, 42, w["execution"], 7.5, 700, ink, "middle"),
              _t(165, 54, w["execution_question"], 7, 600, ink2, "middle")]
    parts += _arrow(229, 78, 101, 78, ink)
    parts += [_t(165, 92, w["evaluation"], 7.5, 700, ink, "middle"),
              _t(165, 103, w["evaluation_question"], 7, 600, ink2, "middle")]
    parts += [_t(8, 128, w["models"], 8.5, 700, ink), _t(8, 140, w["models_caption"], 7, 600, ink2)]
    boxes = [(8, w["designer"], w["designer_lines"]), (119, w["image"], w["image_lines"]),
             (230, w["user"], w["user_lines"])]
    for x, label, lines in boxes:
        parts += _box(x, 150, 92, 20, label, ink, 7)
        parts += [_t(x + 46, 181 + 9 * k, line_, 6.5, 600, ink2, "middle") for k, line_ in enumerate(lines)]
    parts += _arrow(101, 160, 118, 160, ink) + _arrow(212, 160, 229, 160, ink)
    parts.append(_t(165, 210, w["meet"], 7, 600, ink3, "middle"))
    return _svg(218, w["alt"], parts)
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


# ======== the pictures of the learner's own error_rate and earnings ======================================================

YOURS_TEXT = {
    "en": {
        "error_rate": {
            "title": "Your error_rate() on four kinds of object",
            "intro": "An AI system answered for 20 made-up objects: squares and circles, filled or hollow. A cross "
                     "under an object marks a wrong answer. The bar is your `error_rate` for each kind of object, "
                     "and for all 20 at once, with the number beside it.",
            "none": "As soon as your `error_rate` gives a number for each group, the bars appear here.",
            "right": "Right: the AI is wrong on 4 of the 20 objects, 0.2, but on 3 of the 4 hollow squares, 0.75, "
                     "and on none of the filled objects. A user who knows this can do the hollow squares by hand. "
                     "What would that earn in the game?",
            "off": "Your bars differ from the course where a dashed outline sits beside them. Do you take the "
                   "share of wrong answers among the objects of the group only?",
            "elsewhere": "For these groups, your `error_rate` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "earnings": {
            "title": "Your earnings() for the same four users",
            "intro": "Four made-up users play the game with the same 20 objects and the same AI: accepting a "
                     "right answer earns 4 cents, accepting a wrong one costs 16 cents, and work by hand earns "
                     "nothing. Each user follows a rule, a mental model of where the AI goes wrong: A accepts every "
                     "answer, B does every square by hand, C does every hollow square by hand, and D accepts exactly "
                     "the right answers. The bar is what your `earnings` gives for each user, in cents per object, "
                     "from the zero line.",
            "none": "As soon as your `earnings` gives a number for each of the four users, the bars appear here.",
            "right": "Right: A earns 0 cents per object, B 1.2, C 2.2 and D 3.2. B does 9 objects by hand, 6 of "
                     "them with a right answer, and still earns more than A: a wrong answer accepted costs 16 cents, "
                     "and work by hand costs nothing. What would a user need to know to earn as much as D?",
            "off": "Your bars differ from the course where a dashed outline sits beside them. Does `cents` hold "
                   "`reward` where the AI is right, and minus `penalty` where it is wrong?",
            "elsewhere": "For these four users, your `earnings` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "error_head": "share of wrong answers",
        "kinds": ["filled circles", "hollow circles", "filled squares", "hollow squares", "all 20 objects"],
        "cents_head": "cents per object",
        "rules": ["A: accepts every answer", "B: squares by hand", "C: hollow squares by hand",
                  "D: only right answers"],
        "alt_error": "your error_rate per group: {values}",
        "alt_earnings": "your earnings per user, in cents per object: {values}",
    },
    "nl": {
        "error_rate": {
            "title": "Je error_rate() voor vier soorten objecten",
            "intro": "Een AI-systeem gaf een antwoord voor 20 verzonnen objecten: vierkanten en cirkels, gevuld of "
                     "hol. Een kruisje onder een object staat bij een fout antwoord. De balk is je `error_rate` voor "
                     "elke soort object, en voor alle 20 samen, met het getal ernaast.",
            "none": "Zodra je `error_rate` voor elke groep een getal geeft, verschijnen hier de balken.",
            "right": "Goed: de AI zit bij 4 van de 20 objecten fout, 0,2, maar bij 3 van de 4 holle vierkanten, "
                     "0,75, en bij geen enkel gevuld object. Met deze kennis doe je als gebruiker de holle "
                     "vierkanten beter zelf. Wat levert dat op in het spel?",
            "off": "Je balken wijken af van de course waar een gestippelde rand naast een balk staat. Neem je het "
                   "deel foute antwoorden alleen bij de objecten van de groep?",
            "elsewhere": "Voor deze groepen geeft je `error_rate` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "earnings": {
            "title": "Je earnings() voor dezelfde vier gebruikers",
            "intro": "Vier verzonnen gebruikers spelen het spel met dezelfde 20 objecten en dezelfde AI: een goed "
                     "antwoord overnemen levert 4 cent op, een fout antwoord overnemen kost 16 cent, en zelf het "
                     "werk doen levert niets op. Elke gebruiker volgt een regel, een mentaal model van waar de AI "
                     "fout zit: A neemt elk antwoord over, B doet elk vierkant zelf, C doet elk hol vierkant zelf, en "
                     "D neemt precies de goede antwoorden over. De balk is wat je `earnings` per gebruiker geeft, in "
                     "cent per object, vanaf de nullijn.",
            "none": "Zodra je `earnings` voor elk van de vier gebruikers een getal geeft, verschijnen hier de "
                    "balken.",
            "right": "Goed: A verdient 0 cent per object, B 1,2, C 2,2 en D 3,2. B doet 9 objecten zelf, bij 6 "
                     "ervan met een goed antwoord van de AI, en verdient toch meer dan A: een overgenomen fout "
                     "antwoord kost 16 cent, en zelf het werk doen kost niets. Wat zou een gebruiker moeten weten om "
                     "net zoveel te verdienen als D?",
            "off": "Je balken wijken af van de course waar een gestippelde rand naast een balk staat. Bevat `cents` "
                   "de `reward` waar de AI gelijk heeft, en min de `penalty` waar de AI fout zit?",
            "elsewhere": "Voor deze vier gebruikers geeft je `earnings` hetzelfde als de course. De check probeert "
                         "ook andere gevallen: wat zegt de check daar?",
        },
        "error_head": "deel foute antwoorden",
        "kinds": ["gevulde cirkels", "holle cirkels", "gevulde vierkanten", "holle vierkanten", "alle 20 objecten"],
        "cents_head": "cent per object",
        "rules": ["A: neemt alles over", "B: vierkanten zelf", "C: holle vierkanten zelf", "D: alleen goede antwoorden"],
        "alt_error": "je error_rate per groep: {values}",
        "alt_earnings": "je earnings per gebruiker, in cent per object: {values}",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_)) \
        and math.isfinite(float(v))


def _checked(fn):
    """fn, stopping with an error when it does not give one finite number; the number as a float."""
    def run_(*args):
        with np.errstate(all="ignore"):
            v = fn(*copy.deepcopy(args))
        if isinstance(v, np.ndarray) and v.shape == ():
            v = v[()]
        if not _number(v):
            raise ValueError("not a number")
        return float(v)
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


def _verdict_note(w: dict, off: bool, elsewhere: bool) -> str:
    """The note under a picture: what differs in the picture, else what differs in the check, else why it is right."""
    if off:
        return _note(w["off"], _LOSS_UI)
    return _note(w["elsewhere"], _LOSS_UI) if elsewhere else _note(w["right"])


def _shown_number(v: float, lang: str, digits: int = 2) -> str:
    shown = _num(round(v, digits), lang)
    return _num(float(f"{v:.2g}"), lang) if len(shown) > 6 else shown


def _shape(x: float, y: float, shape: str, fill: str, color: str) -> str:
    inside = color if fill == "filled" else "var(--ea-page)"
    if shape == "square":
        return _rect(x - 3.2, y - 3.2, 6.4, 6.4, inside, color, rx=0)
    return _circle(x, y, 3.4, inside, color, width=1.1)


def _cross(x: float, y: float, color: str) -> list:
    return [_line(x - 2.4, y - 2.4, x + 2.4, y + 2.4, color, 1.0), _line(x - 2.4, y + 2.4, x + 2.4, y - 2.4, color, 1.0)]


_R_ZERO, _R_SCALE = 150.0, 130.0


def _error_x(v: float) -> float:
    return _R_ZERO + _R_SCALE * min(max(v, 0.0), 1.1)


def error_svg(mine: list, want: list, lang: str) -> tuple:
    """For each kind of object its objects, with a cross under each wrong answer, and the learner's error rate for
    each group as a bar with its number, the course's dashed where it differs; True when anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    off = _differs(mine, want)
    color = loss if off else pred
    parts = [_t(_error_x(0.5), 12, words_["error_head"], 7, 700, ink2, "middle")]
    for j, label in enumerate(words_["kinds"]):
        y = 30.0 + 22.0 * j
        parts.append(_t(8, y + 2.5, label, 7, 600, ink2))
        if j < len(KINDS):
            fill, shape = KINDS[j]
            members = [k for k, w in enumerate(WHERE[j]) if w]
            for i, k in enumerate(members):
                x = 84.0 + 9.0 * i
                parts.append(_shape(x, y - 3, shape, fill, ink))
                if not RIGHT[k]:
                    parts += _cross(x, y + 6, ink2)
        parts.append(_rect(_R_ZERO, y - 4.5, _error_x(mine[j]) - _R_ZERO, 9, color, "none", rx=1))
        if abs(mine[j] - want[j]) > 1e-6:
            parts.append(_rect(_R_ZERO, y - 4.5, _error_x(want[j]) - _R_ZERO, 9, "none", ink2, "2 1.5", rx=1))
        parts.append(_t(326, y + 3, _shown_number(mine[j], lang), 7.5, 700, color, "end"))
    parts.append(_line(_R_ZERO, 20, _R_ZERO, 128, ink3, 0.6))
    for v in (0, 0.5, 1):
        parts.append(_t(_error_x(v), 140, _num(v, lang), 7, 600, ink2, "middle"))
    values = "; ".join(f"{label}: {_shown_number(v, lang)}" for label, v in zip(words_["kinds"], mine))
    return _svg(146, words_["alt_error"].format(values=values), parts), off


_E_ZERO, _E_SCALE = 170.0, 36.0


def _earnings_x(v: float) -> float:
    return _E_ZERO + _E_SCALE * min(max(v, -1.0), 3.6)


def earnings_svg(mine: list, want: list, lang: str) -> tuple:
    """The learner's earnings for each user as a bar from the zero line, with the user's rule beside it and the
    number at the end, the course's dashed where it differs; True when anything differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, ink3 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    off = _differs(mine, want)
    color = loss if off else pred
    parts = [_t(_earnings_x(1.5), 14, words_["cents_head"], 7, 700, ink2, "middle")]
    for j, rule in enumerate(words_["rules"]):
        y = 34.0 + 18.0 * j
        parts.append(_t(128, y + 2.5, rule, 7, 600, ink2, "end"))
        lo, hi = sorted((_E_ZERO, _earnings_x(mine[j])))
        parts.append(_rect(lo, y - 4.5, hi - lo, 9, color, "none", rx=1))
        if abs(mine[j] - want[j]) > 1e-6:
            lo, hi = sorted((_E_ZERO, _earnings_x(want[j])))
            parts.append(_rect(lo, y - 4.5, hi - lo, 9, "none", ink2, "2 1.5", rx=1))
        parts.append(_t(326, y + 3, _shown_number(mine[j], lang), 7.5, 700, color, "end"))
    parts.append(_line(_E_ZERO, 22, _E_ZERO, 98, ink3, 0.8))
    for v in (-1, 0, 1, 2, 3):
        parts.append(_t(_earnings_x(v), 110, _num(v, lang), 7, 600, ink2, "middle"))
    values = "; ".join(f"{name}: {_shown_number(v, lang)}" for name, v in zip(USERS, mine))
    return _svg(116, words_["alt_earnings"].format(values=values), parts), off


def error_rate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["error_rate"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_checked(fn)(list(RIGHT), list(g)) for g in WHERE])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [float(error_rate(RIGHT, g)) for g in WHERE]
    svg, off = error_svg(got, want, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, error_rate))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def earnings_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["earnings"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(
        lambda: [_checked(fn)(t, list(RIGHT), REWARD, PENALTY) for t in TRUST])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [float(earnings(t, RIGHT, REWARD, PENALTY)) for t in TRUST]
    svg, off = earnings_svg(got, want, lang)
    note = _verdict_note(w, off, not off and _elsewhere(seen, fn, earnings))
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])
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
    """A number the way Python shows it, rounded to 4 decimals: `0.75`, `1.0`, and a huge one as `4.2e+18`."""
    x = float(x)
    if not math.isfinite(x) or abs(x) >= 1e6:
        return f"{x:.3g}"
    return repr(round(x, 4) + 0.0)


def _shown(v) -> str:
    """A value in a check message: numbers rounded to 4 decimals, and an array as a list."""
    if isinstance(v, (list, tuple, np.ndarray)) and np.ndim(v) > 0:
        return "[" + ", ".join(_shown(x) for x in v) + "]"
    if isinstance(v, np.ndarray):
        v = v[()]
    if _number(v) or isinstance(v, (float, np.floating)):
        return _plain_number(v)
    return check._as_python(v)


_IMPORT = "import numpy as np\n\n\n"


# exercise 1: error_rate
def _er(fill: str) -> str:
    return (_IMPORT + "def error_rate(right, where):\n    r = np.array(right)\n    w = np.array(where)\n"
            + f"    return {fill}\n")


_R_START = _er("...")
_R = _er("1 - r[w].mean()")
_R_RIGHT = _er("r[w].mean()")
_R_ALL = _er("1 - r.mean()")
_R_COUNT = _er("(1 - r[w]).sum()")
_R_OF_ERRORS = _er("(1 - r[w]).sum() / (1 - r).sum()")
_R_OF_ALL = _er("(1 - r[w]).sum() / len(r)")


# exercise 2: earnings
def _eg(fill: str) -> str:
    return (_IMPORT + "def earnings(trust, right, reward, penalty):\n    t = np.array(trust)\n    r = np.array(right)\n"
            + f"    cents = {fill}\n" + "    return (cents * t).mean()\n")


_E_START = _eg("...")
_E = _eg("reward * r - penalty * (1 - r)")
_E_NO_PENALTY = _eg("reward * r")
_E_ALWAYS_PENALTY = _eg("reward * r - penalty")
_E_ALWAYS_REWARD = _eg("reward - penalty * (1 - r)")
_E_SWAPPED = _eg("penalty * r - reward * (1 - r)")
_E_FIXED = _eg("4 * r - 16 * (1 - r)")

_R_VISIBLE = [([1, 1, 0, 1], [True, True, True, True]), ([1, 1, 0, 1], [True, True, False, True]),
              ([1, 0, 1, 1, 0], [True, True, True, True, True])]
_E_VISIBLE = [([1, 1, 1, 1, 1], [1, 1, 1, 1, 0], 4, 16), ([1, 1, 1, 1, 0], [1, 1, 1, 1, 0], 4, 16),
              ([1, 0, 1, 1], [0, 0, 1, 1], 4, 16)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "error_rate": FunctionBox(
        name="error_rate",
        function="error_rate",
        start=_R_START,
        solution=_R,
        visible=_R_VISIBLE,
        hidden=[([1, 0, 1, 1], [True, True, False, False]),
                ([0, 1, 1, 0, 1, 1], [True, False, True, True, False, False]),
                ([1, 0, 0], [False, True, True])] + [(list(RIGHT), list(g)) for g in WHERE],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=error_rate_picture,
        mistakes=[
            Mistake("right-rate", wrong=_R_RIGHT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: how often the AI is right in the group, "
                       "and the check expects how often it is wrong. How do you turn the one into the other?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: hoe vaak de AI gelijk heeft in de groep, "
                       "en de check verwacht hoe vaak de AI fout zit. Hoe maak je van het ene het andere?"),
            Mistake("all", wrong=_R_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: how often the AI is wrong on all the "
                       "objects, outside the group as well. Where does `w` come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: hoe vaak de AI fout zit bij alle objecten, "
                       "ook buiten de groep. Waar komt `w` erbij?"),
            Mistake("count", wrong=_R_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the number of wrong answers in the group, "
                       "and the check expects a share, between 0 and 1. How do you turn the number into a share?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: het aantal foute antwoorden in de groep, en "
                       "de check verwacht een deel, tussen 0 en 1. Hoe maak je van het aantal een deel?"),
            Mistake("of-errors", wrong=_R_OF_ERRORS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the share of all wrong answers that falls "
                       "in the group. The check asks it the other way round: of the objects in the group, which share "
                       "gets a wrong answer?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: het deel van alle foute antwoorden dat in "
                       "de groep valt. De check vraagt het omgekeerde: welk deel van de objecten in de groep krijgt "
                       "een fout antwoord?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of wrong answers among the objects where `w` is `True`.",
                      "nl": "Vervang de `...` door het deel foute antwoorden bij de objecten waar `w` `True` is."},
            "arguments": _args_text("right, where", {"en": "whether the AI is right and which objects are in the group",
                                                     "nl": "of de AI gelijk heeft en welke objecten bij de groep "
                                                           "horen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you take the share of zeros in "
                            "`r`, only where `w` is `True`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neem je het deel nullen in `r`, alleen "
                            "waar `w` `True` is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the group holds only part of the objects, and the AI is wrong on "
                             "some of them. Do you divide by the number of objects in the group?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier hoort alleen een deel van de objecten bij de groep, en de "
                             "AI zit bij een paar ervan fout. Deel je door het aantal objecten in de groep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on which objects is the AI wrong most often, "
                              "and on which never?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke objecten zit de AI het vaakst "
                              "fout, en bij welke nooit?"},
        },
    ),
    "earnings": FunctionBox(
        name="earnings",
        function="earnings",
        start=_E_START,
        solution=_E,
        visible=_E_VISIBLE,
        hidden=[([1, 1], [1, 0], 4, 16), ([1, 0, 1, 1], [1, 1, 0, 1], 10, 5), ([1, 1, 1], [1, 1, 1], 1, 1),
                ([0, 0], [1, 0], 4, 16)] + [(list(t), list(RIGHT), REWARD, PENALTY) for t in TRUST],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=earnings_picture,
        mistakes=[
            Mistake("no-penalty", wrong=_E_NO_PENALTY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: accepting a wrong answer costs nothing "
                       "in your `cents`. What should accepting a wrong answer cost?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: een fout antwoord overnemen kost niets in "
                       "je `cents`. Wat moet een fout antwoord overnemen kosten?"),
            Mistake("always-penalty", wrong=_E_ALWAYS_PENALTY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `penalty` comes off every object, even "
                       "where the AI is right. Where should it come off?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de `penalty` gaat van elk object af, ook "
                       "waar de AI gelijk heeft. Waar moet de `penalty` eraf?"),
            Mistake("always-reward", wrong=_E_ALWAYS_REWARD,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `reward` goes to every object, even "
                       "where the AI is wrong. Where does accepting an answer earn `reward`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de `reward` gaat naar elk object, ook waar "
                       "de AI fout zit. Waar levert een antwoord overnemen de `reward` op?"),
            Mistake("swapped", wrong=_E_SWAPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `cents` gives `penalty` where the "
                       "AI is right and takes off `reward` where it is wrong. Which of the two belongs with a right "
                       "answer?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `cents` geeft de `penalty` waar de AI "
                       "gelijk heeft en haalt de `reward` eraf waar de AI fout zit. Welke van de twee hoort bij een "
                       "goed antwoord?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what accepting each object would earn: `reward` where the AI is "
                            "right, minus `penalty` where it is wrong.",
                      "nl": "Vervang de `...` door wat elk object zou opleveren als de gebruiker het antwoord "
                            "overneemt: de `reward` waar de AI gelijk heeft, min de `penalty` waar de AI fout zit."},
            "arguments": _args_text("trust, right, reward, penalty",
                                    {"en": "the choices of a user, whether the AI is right, a reward and a penalty",
                                     "nl": "de keuzes van een gebruiker, of de AI gelijk heeft, een beloning en een "
                                           "straf"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does `cents` hold `reward` where "
                            "`r` is 1, and minus `penalty` where `r` is 0?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Bevat `cents` de `reward` waar `r` "
                            "1 is, en min de `penalty` waar `r` 0 is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the reward and the penalty are not 4 and 16. Does your function "
                             "use `reward` and `penalty`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier zijn de beloning en de straf niet 4 en 16. Gebruikt je "
                             "functie `reward` en `penalty`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which rule earns the most after D, and what "
                              "does that user know about the AI?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke regel verdient na D het meest, en "
                              "wat weet deze gebruiker over de AI?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["error_rate", "earnings", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("error_rate", _R_START, "empty", None),
    ("error_rate", "", "empty", None),
    ("error_rate", _R, "correct", None),
    ("error_rate", _er("(1 - r[w]).mean()"), "correct", None),
    ("error_rate", _er("np.mean(r[w] == 0)"), "correct", None),
    ("error_rate", _er("(1 - r[w]).sum() / w.sum()"), "correct", None),
    ("error_rate", _er("1 - r[w].sum() / len(r[w])"), "correct", None),
    ("error_rate", _R_RIGHT, "wrong", "right-rate"),
    ("error_rate", _er("np.mean(r[w])"), "wrong", "right-rate"),
    ("error_rate", _R_ALL, "wrong", "all"),
    ("error_rate", _er("(1 - r).mean()"), "wrong", "all"),
    ("error_rate", _R_COUNT, "wrong", "count"),
    ("error_rate", _er("np.sum(r[w] == 0)"), "wrong", "count"),
    ("error_rate", _R_OF_ERRORS, "wrong", "of-errors"),
    ("error_rate", _R_OF_ALL, "almost", None),
    ("error_rate", _er("(1 - r)[w].sum() / len(right)"), "almost", None),
    ("error_rate", _er("0"), "wrong", None),
    ("error_rate", _er("1 - r[w].mean())"), "error", None),
    ("error_rate", _R.replace("def error_rate(right, where):", "def error_rate(right, where, n):"), "error",
     "arguments"),
    ("error_rate", _R.replace("    return ", "    if len(right) == -1:\n        return "), "wrong", "unreached"),
    ("error_rate", _R.replace("return", "answer ="), "wrong", "no-return"),
    ("error_rate", _R.replace("    return ", "    print(r)\n    answer = "), "wrong", "prints"),
    ("error_rate", _R.replace("    w = np.array(where)\n", "    w = np.array(where)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("error_rate", "x = 1\n", "wrong", "no-function"),
    ("earnings", _E_START, "empty", None),
    ("earnings", "", "empty", None),
    ("earnings", _E, "correct", None),
    ("earnings", _eg("(reward + penalty) * r - penalty"), "correct", None),
    ("earnings", _eg("np.where(r == 1, reward, -penalty)"), "correct", None),
    ("earnings", _eg("reward * r - penalty + penalty * r"), "correct", None),
    ("earnings", _E_NO_PENALTY, "wrong", "no-penalty"),
    ("earnings", _E_ALWAYS_PENALTY, "wrong", "always-penalty"),
    ("earnings", _E_ALWAYS_REWARD, "wrong", "always-reward"),
    ("earnings", _E_SWAPPED, "wrong", "swapped"),
    ("earnings", _eg("-reward * (1 - r) + penalty * r"), "wrong", "swapped"),
    ("earnings", _E_FIXED, "almost", None),
    ("earnings", _eg("20 * r - 16"), "almost", None),
    ("earnings", _eg("r"), "wrong", None),
    ("earnings", _eg("reward * r - penalty * (1 - r))"), "error", None),
    ("earnings", _E.replace("def earnings(trust, right, reward, penalty):", "def earnings(trust, right, reward):"),
     "error", "arguments"),
    ("earnings", _E.replace("    return ", "    if len(trust) == -1:\n        return "), "wrong", "unreached"),
    ("earnings", _E.replace("    return", "    answer ="), "wrong", "no-return"),
    ("earnings", _E.replace("    return ", "    print(cents)\n    answer = "), "wrong", "prints"),
    ("earnings", _E.replace("    r = np.array(right)\n", "    r = np.array(right)\n    more = ...\n"), "wrong",
     "dots-left"),
    ("earnings", "x = 1\n", "wrong", "no-function"),
]
