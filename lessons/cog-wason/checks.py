# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-wason: the course's own `breaks` and `effects`, the exercises with their known
mistakes, the idea picture of the four cards of the selection task, and the pictures of the cards the learner's
`breaks` says to turn and of the effects of logic and of belief that the learner's `effects` gives.

Sources, read on 30 November 2026. P. C. Wason, "Reasoning about a rule", The Quarterly Journal of Experimental
Psychology, Vol. 20, No. 3 (1968), pp. 273-281, doi 10.1080/14640746808400161 (University College London): the earlier
task (Wason, 1966) with the rule "if there is a vowel on one side of the card, then there is an even number on the
other side", a vowel, a consonant, an even number and an odd number showing, and the task "to select all those cards,
but only those cards, which would have to be turned over in order to discover whether the experimenter was lying";
nearly all subjects select the vowel and 60 to 75 percent the even number, a minority the odd number (the scan loses
the bars of not-P and not-Q in that sentence, so it is paraphrased); with the rule "If there is a D on one side of any
card, then there is a 3 on its other side": "In the combined experiments 50 per cent. initially select just P and Q
out of the possible 15 combinations of values."; "a valid inference depends crucially upon the possibility of meeting
the falsifying contingency, P-not-Q"; the abstract: "It is suggested that the difficulty is due to a mental set for
expecting a relation of truth, correspondence, or match to hold between sentences and states of affairs."
Keith E. Stanovich and Richard F. West, "Cognitive ability and variation in selection task performance", Thinking &
Reasoning, Vol. 4, No. 3 (1998), pp. 193-230, doi 10.1080/135467898394139: "Typically, less than 10% of individuals
make the correct selections of the A card (P) and 7 card (not-Q)."; study 2, 294 students: "The solution rate on the
Abstract Problem (11.6%) was actually higher than that on the Destination Problem (8.2%)"; "The Drinking-age Problem
was answered correctly by 85.7% of the sample" (with a scenario of a police officer who checks that people who drink
beer are over 21 years of age; cards 22, 18, Beer and Coke; the exact wording of that rule is paraphrased here).
Jonathan St. B. T. Evans, Julie L. Barston and Paul Pollard, "On the conflict between logic and belief in syllogistic
reasoning", Memory & Cognition, Vol. 11, No. 3 (1983), pp. 295-306, doi 10.3758/BF03196976: the syllogisms of
experiment 1, such as the valid and believable "No cigarettes are inexpensive. Some addictive things are inexpensive.
Therefore, some addictive things are not cigarettes." and the invalid and believable "No addictive things are
inexpensive. Some cigarettes are inexpensive. Therefore, some addictive things are not cigarettes."; experiment 3, 32
subjects, Table 6, the percentage who accepted the conclusion: valid and believable 91, valid and unbelievable 53,
invalid and believable 67, invalid and unbelievable 6; "Substantial belief biases were observed"; "belief bias was more
marked on invalid than on valid syllogisms."
P. N. Johnson-Laird, "Mental models and human reasoning", Proceedings of the National Academy of Sciences (2010),
doi 10.1073/pnas.1012933107 (Princeton University): "We construct mental models of each distinct possibility and
derive a conclusion from them."; "The principle of truth postulates that mental models represent what is true and not
what is false."; "reasoning is a simulation of the world fleshed out with our knowledge, not a formal rearrangement of
the logical skeletons of sentences."; "Content affects all aspects of reasoning: the interpretation of premises, the
process itself, and the formulation of conclusions."; the paper does not apply the theory to the selection task in
detail; it says "manipulations of content affect individuals' choices of which cases refute a general hypothesis in a
problem known as Wason's "selection" task". The reading of the four cards with the principle of truth in the lesson is
the lesson's own, and the lesson says so.
Andrew K. Lampinen, Ishita Dasgupta, Stephanie C. Y. Chan, Hannah R. Sheahan, Antonia Creswell, Dharshan Kumaran,
James L. McClelland and Felix Hill, "Language models show human-like content effects on reasoning tasks", arXiv
2207.07051, version 4 (17 July 2024): a realistic rule "If the clients are going skydiving, then they must have a
parachute." with the cards skydiving, scuba diving, parachute and wetsuit; "undergraduate mathematics majors and
academic mathematicians achieved less than 50% accuracy at the arbitrary Wason task"; the advantage of realistic
rules was significant for people and for the language models Chinchilla, PaLM 2-L and GPT-3.5; in syllogisms "the
dominant effect is that humans and models tend to say an argument is valid if the conclusion is belief-consistent".
The two reasoners of the picture of effects besides the students of Evans and colleagues, the strict logician and the
believer, are made up for this lesson. Every value a learner's code gives back is shown through html.escape."""
import ast
import html
import math
from numbers import Real

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-wason"
LANGS = ("en", "nl")

# ======== the course's own functions ======================================================================================

# The rule of the cards: if a card has a vowel on one side, it has an even number on the other side. Each card has a
# letter on one side and a number on the other.
VOWELS = ["A", "E", "I", "O", "U"]
ODD = [1, 3, 5, 7, 9]

# The picture of breaks: the four faces that show, and what could be on the other side of each. A letter card has a
# number on its other side, and a number card a letter.
FACES = ["A", "K", 4, 7]
HIDDEN_NUMBERS = [4, 7]
HIDDEN_LETTERS = ["A", "K"]

# The picture of effects: the share of people, in percent, who accepted the conclusion of a syllogism that is valid
# and believable, valid and unbelievable, invalid and believable, invalid and unbelievable. The students are
# experiment 3 of Evans, Barston and Pollard (1983); the strict logician and the believer are made up.
REASONERS = [("students", (91, 53, 67, 6)), ("logician", (100, 100, 0, 0)), ("believer", (100, 0, 100, 0))]


def breaks(letter, number):
    """True when the card with this letter and this number breaks the rule: a vowel with an odd number."""
    return letter in VOWELS and number in ODD


def options(face) -> list:
    """The cards a face could belong to, as (letter, number): the face with each value it could hide."""
    if isinstance(face, str):
        return [(face, n) for n in HIDDEN_NUMBERS]
    return [(letter, face) for letter in HIDDEN_LETTERS]


def to_turn(breaks_=breaks) -> list:
    """The faces worth turning: those whose other side could make the card break the rule."""
    return [face for face in FACES if any(breaks_(letter, number) for letter, number in options(face))]


def effects(vb, vu, ib, iu):
    """The effect of logic and the effect of belief, in percentage points, from the four shares that accepted."""
    logic = (vb + vu) / 2 - (ib + iu) / 2
    belief = (vb + ib) / 2 - (vu + iu) / 2
    return [logic, belief]


def numbers() -> dict:
    """The numbers the texts of the lesson name."""
    return {
        # the four cards: only the vowel and the odd number can hide a card that breaks the rule
        "turn": to_turn(),
        "a7": breaks("A", 7), "a4": breaks("A", 4), "k7": breaks("K", 7), "k4": breaks("K", 4),
        # Stanovich and West (1998), study 2, 294 students: 34 right on the abstract task, 252 on the drinking age
        "abstract": round(34 / 294 * 100, 1), "drinking": round(252 / 294 * 100, 1),
        # Evans, Barston and Pollard (1983), experiment 3: belief moves the invalid ones more
        "students": effects(91, 53, 67, 6), "valid_gap": 91 - 53, "invalid_gap": 67 - 6,
        "logician": effects(100, 100, 0, 0), "believer": effects(100, 0, 100, 0),
        "effects_2": effects(90, 50, 70, 10),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:480px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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



# the idea picture: the four cards of the selection task, and which of them can hide a card that breaks the rule
IDEA_TEXT = {
    "en": {
        "rule": "if a vowel on one side, then an even number on the other",
        "kinds": ["vowel", "consonant", "even", "odd"],
        "logic": ["P", "not P", "Q", "not Q"],
        "turn": "turn",
        "leave": "leave",
        "reasons": ["may hide a 7", "rule says nothing", "any letter fits", "may hide an A"],
        "only": "Only a vowel with an odd number breaks the rule.",
        "alt": "Four cards of the selection task show A, K, 4 and 7, under the rule: if a vowel on one side, then an "
               "even number on the other. A is a vowel, P: turn it, it may hide a 7. K is a consonant, not P: leave "
               "it, the rule says nothing about it. 4 is even, Q: leave it, any letter fits. 7 is odd, not Q: turn "
               "it, it may hide an A. Only a vowel with an odd number breaks the rule.",
    },
    "nl": {
        "rule": "als een klinker aan de ene kant, dan een even getal aan de andere",
        "kinds": ["klinker", "medeklinker", "even", "oneven"],
        "logic": ["P", "niet P", "Q", "niet Q"],
        "turn": "omdraaien",
        "leave": "laten liggen",
        "reasons": ["kan een 7 verbergen", "regel zegt niets", "elke letter past", "kan een A verbergen"],
        "only": "Alleen een klinker met een oneven getal breekt de regel.",
        "alt": "Vier kaarten van de selectietaak tonen A, K, 4 en 7, onder de regel: als een klinker aan de ene kant, "
               "dan een even getal aan de andere. A is een klinker, P: omdraaien, de kaart kan een 7 verbergen. K is "
               "een medeklinker, niet P: laten liggen, de regel zegt er niets over. 4 is even, Q: laten liggen, elke "
               "letter past. 7 is oneven, niet Q: omdraaien, de kaart kan een A verbergen. Alleen een klinker met een "
               "oneven getal breekt de regel.",
    },
}


def _card(x: float, y: float, w: float, h: float, stroke: str, width: float) -> str:
    """A card: filled like the page, with an outline of the given width."""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" '
            f'style="fill:var(--ea-page);stroke:{stroke};stroke-width:{width}"/>')


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    turn = to_turn()
    parts = [_t(165, 13, w["rule"], 8, 600, ink2, "middle")]
    for k, face in enumerate(FACES):
        x = 12 + 80 * k
        center = x + 33
        worth = face in turn
        parts.append(_card(x + 8, 24, 50, 62, ink if worth else "var(--ea-line)", 2.2 if worth else 1.2))
        parts.append(_t(center, 64, str(face), 24, 600, ink if worth else ink2, "middle"))
        parts.append(_t(center, 102, w["kinds"][k], 8, 400, ink2, "middle"))
        parts.append(_t(center, 114, w["logic"][k], 8, 600, ink2, "middle"))
        parts.append(_t(center, 134, w["turn"] if worth else w["leave"], 9, 600, ink if worth else ink2, "middle"))
        parts.append(_t(center, 147, w["reasons"][k], 7, 400, ink2, "middle"))
    parts.append(_t(165, 168, w["only"], 8, 600, ink, "middle"))
    return _svg(176, w["alt"], parts)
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



# ======== the learner's own work ==========================================================================================

YOURS_TEXT = {
    "en": {
        "breaks": {
            "title": "Your breaks() on the four cards",
            "intro": "Each row is one card as it lies on the table, A, K, 4 or 7, and the two cards it could be once you turn it over. A filled box is a card your `breaks` says breaks the rule. A card is worth turning when one of the two could break it.",
            "none": "Your `breaks` does not give back True or False for each of the eight cards yet. The picture appears when it does.",
            "right": "Right: only the A and the 7 can hide a card that breaks the rule, so only those two are worth turning. Behind the 4, any letter fits. Which cards did you want to turn when you first saw the four?",
            "off": "A purple verdict differs from the course, which the dashed outline shows. Does your `breaks` give True only for a vowel together with an odd number?",
        },
        "effects": {
            "title": "Your effects() for three reasoners",
            "intro": "Each row is one reasoner, with the percentages who accepted a valid believable, valid unbelievable, invalid believable and invalid unbelievable conclusion. The students are those of Evans, Barston and Pollard (1983); the other two are made up. Your `effects` gives the two bars, in percentage points.",
            "none": "Your `effects` does not give back a list of two numbers for each reasoner yet. The picture appears when it does.",
            "right": "Right: for the students, belief moved the answers more than logic did, 49.5 points against 35.5. A reasoner who goes by logic alone has no belief bar. Which bar would you expect for a language model, after Lampinen and colleagues?",
            "off": "A bar with a purple edge differs from the course, whose bar the dashed outline shows. Does your belief effect take the believable conclusions together against the unbelievable ones?",
        },
        "shows": "shows",
        "could_be": "the card could be",
        "so": "so",
        "pair": "{letter} and {number}",
        "breaks_word": "breaks",
        "fine": "fine",
        "turn": "turn",
        "leave": "leave",
        "names": ["students, 1983", "only logic", "only belief"],
        "legend": ["logic", "belief"],
        "accepted": "accepted {values}",
        "alt_breaks": "Your breaks on the four cards: {rows}.",
        "alt_card": "{face}: {pairs}, so {verdict}",
        "alt_pair": "{pair} {word}",
        "alt_effects": "Your effects for three reasoners: {rows}.",
        "alt_reasoner": "{name}, accepted {values}: logic {logic}, belief {belief}",
    },
    "nl": {
        "breaks": {
            "title": "Je breaks() op de vier kaarten",
            "intro": "Elke rij is één kaart zoals de kaart op tafel ligt, A, K, 4 of 7, en de twee kaarten die het kan zijn als je de kaart omdraait. Een gevuld vak is een kaart waarvan je `breaks` zegt dat de kaart de regel breekt. Een kaart is het omdraaien waard als een van de twee de regel kan breken.",
            "none": "Je `breaks` geeft nog geen True of False terug voor elk van de acht kaarten. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: alleen bij de A en de 7 kan de andere kant de regel breken, en alleen deze twee zijn het omdraaien waard. Achter de 4 past elke letter. Welke kaarten wilde je omdraaien toen je de vier voor het eerst zag?",
            "off": "Een paars oordeel wijkt af van de course, met het oordeel van de course als stippelrand. Geeft je `breaks` alleen True voor een klinker samen met een oneven getal?",
        },
        "effects": {
            "title": "Je effects() voor drie redeneerders",
            "intro": "Elke rij is één redeneerder, met de percentages die een geldige geloofwaardige, geldige ongeloofwaardige, ongeldige geloofwaardige en ongeldige ongeloofwaardige conclusie aannamen. De studenten komen uit het onderzoek van Evans, Barston en Pollard (1983); de andere twee zijn verzonnen. Je `effects` geeft de twee staven, in procentpunten.",
            "none": "Je `effects` geeft nog geen lijst van twee getallen terug voor elke redeneerder. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: bij de studenten verschoof geloof de antwoorden meer dan logica, 49,5 punten tegen 35,5. Alleen op logica afgaan geeft geen staaf voor geloof. Welke staaf verwacht je bij een language model, na het onderzoek van Lampinen en collega's?",
            "off": "Een staaf met een paarse rand wijkt af van de course, met de staaf van de course als stippelrand. Zet je effect van geloof de geloofwaardige conclusies samen tegenover de ongeloofwaardige?",
        },
        "shows": "toont",
        "could_be": "de kaart kan zijn",
        "so": "oordeel",
        "pair": "{letter} en {number}",
        "breaks_word": "breekt",
        "fine": "in orde",
        "turn": "omdraaien",
        "leave": "laten",
        "names": ["studenten, 1983", "alleen logica", "alleen geloof"],
        "legend": ["logica", "geloof"],
        "accepted": "aangenomen {values}",
        "alt_breaks": "Je breaks op de vier kaarten: {rows}.",
        "alt_card": "{face}: {pairs}, dus {verdict}",
        "alt_pair": "{pair} {word}",
        "alt_effects": "Je effects voor drie redeneerders: {rows}.",
        "alt_reasoner": "{name}, aangenomen {values}: logica {logic}, geloof {belief}",
    },
}


def _real(x) -> bool:
    """A number, int or float or a numpy number, and not a bool."""
    return isinstance(x, Real) and not isinstance(x, bool) and math.isfinite(float(x))


def _number(got) -> float:
    if not _real(got):
        raise TypeError("not a number")
    return float(got)


def _truth(got) -> bool:
    """True or False, also as a numpy bool; anything else stops the picture."""
    if type(got) is bool or type(got).__name__ in ("bool_", "bool"):
        return bool(got)
    raise TypeError("not True or False")


def _short(x: float, lang: str) -> str:
    """5, 2.5 and -35.5, with a decimal comma in Dutch."""
    text_ = f"{x:.2f}".rstrip("0").rstrip(".") if abs(x) < 1e6 else f"{x:.3g}"
    text_ = "0" if text_ == "-0" else text_
    return text_.replace(".", ",") if lang == "nl" else text_


def breaks_svg(got: dict, words: dict, lang: str) -> tuple:
    """One row per face: the two cards it could be, with the learner's verdicts, and whether it is worth turning."""
    ink, ink2, pred, loss = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-pred)", "var(--ea-loss)"
    off = False
    turn = to_turn()
    parts = [_t(12, 12, words["shows"], 7.5, 600, ink2), _t(68, 12, words["could_be"], 7.5, 600, ink2),
             _t(276, 12, words["so"], 7.5, 600, ink2, "middle")]
    rows = []
    for k, face in enumerate(FACES):
        y = 22 + 36 * k
        parts.append(_card(12, y, 26, 28, "var(--ea-line)", 1.2))
        parts.append(_t(25, y + 19, str(face), 12, 600, ink, "middle"))
        mine_turn = False
        pairs = []
        for j, (letter, number) in enumerate(options(face)):
            x = 68 + 86 * j
            mine = got[(letter, number)]
            want = breaks(letter, number)
            mine_turn = mine_turn or mine
            wrong = mine != want
            off = off or wrong
            parts.append(_rect(x, y + 3, 78, 22, "var(--ea-pred)" if mine else "none", pred, rx=3))
            pair = words["pair"].format(letter=letter, number=number)
            word = words["breaks_word"] if mine else words["fine"]
            parts.append(_t(x + 6, y + 17.5, pair, 7.5, 600, "var(--ea-page)" if mine else ink))
            parts.append(_t(x + 72, y + 17.5, word, 7, 600, "var(--ea-page)" if mine else ink2, "end"))
            if wrong:
                parts.append(_rect(x - 2, y + 1, 82, 26, "none", loss, "3 2", 4))
            pairs.append(words["alt_pair"].format(pair=pair, word=word))
        verdict = words["turn"] if mine_turn else words["leave"]
        wrong_turn = mine_turn != (face in turn)
        parts.append(_t(276, y + 18, verdict, 8.5, 600,
                        "var(--ea-loss-text)" if wrong_turn else (ink if mine_turn else ink2), "middle"))
        rows.append(words["alt_card"].format(face=face, pairs=", ".join(pairs), verdict=verdict))
    return _svg(22 + 36 * len(FACES), words["alt_breaks"].format(rows="; ".join(rows)), parts), off


def breaks_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["breaks"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        return {(letter, number): _truth(fn(letter, number)) for face in FACES for letter, number in options(face)}

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = breaks_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


# the bars of effects: 0 points at _E0, 100 points _EW further; beyond _EMAX points a bar is cut off
_E0, _EW, _EMAX = 224.0, 84.0, 104.0


def _ex(points: float) -> float:
    points = -_EMAX if points < -_EMAX else (_EMAX if points > _EMAX else points)
    return _E0 + _EW * points / 100


def effects_svg(got: dict, words: dict, lang: str) -> tuple:
    """Two bars per reasoner, logic and belief, from 0; True when one differs from the course."""
    ink, ink2, loss = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-loss)"
    fills = ["var(--ea-data)", "var(--ea-loss)"]
    off = False
    parts = []
    # the legend
    x = 104
    for label, fill in zip(words["legend"], fills):
        parts.append(_rect(x, 4, 9, 9, fill, rx=1.5))
        parts.append(_t(x + 13, 12, label, 7.5, 400, ink2))
        x = x + 24 + 4 * len(label)
    rows = []
    for k, ((name, values), label) in enumerate(zip(REASONERS, words["names"])):
        y = 26 + 40 * k
        mine = got[name]
        want = effects(*values)
        parts.append(_t(96, y + 11, label, 7.5, 600, ink, "end"))
        shown = ", ".join(str(v) for v in values)
        parts.append(_t(96, y + 23, words["accepted"].format(values=shown), 6.5, 400, ink2, "end"))
        for j, (mine_j, want_j, fill) in enumerate(zip(mine, want, fills)):
            top = y + 2 + 13 * j
            start, end = (_ex(0), _ex(mine_j)) if mine_j >= 0 else (_ex(mine_j), _ex(0))
            if abs(mine_j) > 1e-9:
                parts.append(_rect(start, top, end - start, 10, fill, rx=1.5))
            differs = abs(mine_j - want_j) > 1e-9
            off = off or differs
            if differs:
                w0, w1 = (_ex(0), _ex(want_j)) if want_j >= 0 else (_ex(want_j), _ex(0))
                parts.append(_rect(w0, top - 1, w1 - w0, 12, "none", ink2, "3 2", 1.5))
                parts.append(_rect(start - 1, top - 1, end - start + 2, 12, "none", loss, rx=1.5))
            if mine_j > _EMAX or mine_j < -_EMAX:
                tip = _ex(mine_j) + (3 if mine_j > 0 else -3)
                parts.append(_t(tip, top + 8.5, "→" if mine_j > 0 else "←", 8, 600, "var(--ea-loss-text)",
                                "start" if mine_j > 0 else "end"))
            elif mine_j >= 0:
                parts.append(_t(end + 3, top + 8, _short(mine_j, lang), 7, 600, ink2))
            else:
                parts.append(_t(start - 3, top + 8, _short(mine_j, lang), 7, 600, ink2, "end"))
        rows.append(words["alt_reasoner"].format(name=label, values=shown, logic=_short(mine[0], lang),
                                                 belief=_short(mine[1], lang)))
    bottom = 26 + 40 * len(REASONERS)
    parts.append(_line(_ex(0), 20, _ex(0), bottom - 8, ink2, 1, "2 2"))
    for v in (0, 100):
        parts.append(_t(_ex(v), bottom + 2, str(v), 7, 400, ink2, "middle"))
    return _svg(bottom + 8, words["alt_effects"].format(rows="; ".join(rows)), parts), off


def effects_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["effects"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = {}
        for name, values in REASONERS:
            got = fn(*values)
            if type(got) not in (list, tuple) or len(got) != 2:
                raise TypeError("not two effects")
            out[name] = [_number(x) for x in got]
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict or any(abs(x) > 1e9 for v in got.values() for x in v):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = effects_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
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

# exercise 1: breaks
_BR_HEAD = ('VOWELS = ["A", "E", "I", "O", "U"]\n'
            "ODD = [1, 3, 5, 7, 9]\n"
            "\n"
            "\n"
            "def breaks(letter, number):\n")


def _br(fill: str) -> str:
    return _BR_HEAD + f"    return {fill}\n"


_BR_START = _br("...")
_BR = _br("letter in VOWELS and number in ODD")
_BR_VOWEL = _br("letter in VOWELS")
_BR_ODD = _br("number in ODD")
_BR_FOLLOWS = _br("letter in VOWELS and number not in ODD")

# exercise 2: effects
_E_HEAD = ("def effects(vb, vu, ib, iu):\n"
           "    logic = (vb + vu) / 2 - (ib + iu) / 2\n")


def _ef(fill: str) -> str:
    return _E_HEAD + f"    belief = {fill}\n" + "    return [logic, belief]\n"


_E_START = _ef("...")
_E = _ef("(vb + ib) / 2 - (vu + iu) / 2")
_E_COPY = _ef("(vb + vu) / 2 - (ib + iu) / 2")
_E_INVALID = _ef("ib - iu")
_E_WHOLE = _ef("(vb + ib) - (vu + iu)")
_E_TURNED = _ef("(vu + iu) / 2 - (vb + ib) / 2")

EXERCISES = {
    "breaks": FunctionBox(
        name="breaks",
        function="breaks",
        start=_BR_START,
        solution=_BR,
        visible=[("A", 7), ("A", 4), ("K", 7)],
        hidden=[("E", 3), ("U", 9), ("D", 2), ("K", 4), ("I", 8), ("B", 5), ("O", 1), ("A", 2)],
        python_values=True,
        first=[_DOTS],
        picture=breaks_picture,
        mistakes=[
            Mistake("vowel", wrong=_BR_VOWEL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: a vowel with an even number is just what the rule asks for. Does your function look at the number too?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: een klinker met een even getal is precies wat de regel vraagt. Kijkt je functie ook naar het getal?"),
            Mistake("odd", wrong=_BR_ODD,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the rule says nothing about a consonant, so a consonant with an odd number breaks nothing. Does your function look at the letter too?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de regel zegt niets over een medeklinker, dus een medeklinker met een oneven getal breekt niets. Kijkt je functie ook naar de letter?"),
            Mistake("follows", wrong=_BR_FOLLOWS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives True for a card that follows the rule. Which number would a vowel need to break it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft True voor een kaart die de regel volgt. Welk getal heeft een klinker nodig om de regel te breken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with when a card breaks the rule, from its letter and its number.",
                      "nl": "Vervang de `...` door wanneer een kaart de regel breekt, uit de letter en het getal."},
            "arguments": {"en": "The check calls `{call}`, with the letter and the number of one card, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(letter, number)`?",
                          "nl": "De check roept `{call}` aan, met de letter en het getal van één kaart, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(letter, number)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give True only for a vowel together with an odd number?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie alleen True voor een klinker samen met een oneven getal?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your function look at every vowel in `VOWELS` and every number in `ODD`, or only at the ones in those cases?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Kijkt je functie naar elke klinker in `VOWELS` en elk getal in `ODD`, of alleen naar de klinkers en getallen uit deze gevallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does the line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which of the four cards on the table can hide a card that breaks the rule?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke van de vier kaarten op tafel kan de andere kant de regel breken?"},
        },
    ),
    "effects": FunctionBox(
        name="effects",
        function="effects",
        start=_E_START,
        solution=_E,
        visible=[(100, 100, 0, 0), (90, 50, 70, 10)],
        hidden=[(91, 53, 67, 6), (100, 0, 100, 0), (50, 50, 50, 50), (80, 60, 40, 20), (10, 30, 70, 90), (3, 1, 4, 1)],
        python_values=True,
        first=[_DOTS],
        picture=effects_picture,
        mistakes=[
            Mistake("copy", wrong=_E_COPY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `belief` is the same as `logic`, the valid conclusions against the invalid ones. Which conclusions do you compare for belief?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `belief` is hetzelfde als `logic`, de geldige conclusies tegenover de ongeldige. Welke conclusies vergelijk je voor geloof?"),
            Mistake("invalid", wrong=_E_INVALID,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you compare only the invalid conclusions. Belief can move the valid ones too. Do you take both kinds together?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je vergelijkt alleen de ongeldige conclusies. Geloof kan ook de geldige verschuiven. Neem je beide soorten samen?"),
            Mistake("whole", wrong=_E_WHOLE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you add two percentages on each side without halving them, so the effect comes out twice as big. Does `logic` halve them?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je telt aan elke kant twee percentages op zonder te halveren, en zo wordt het effect twee keer zo groot. Halveert `logic` de twee wel?"),
            Mistake("turned", wrong=_E_TURNED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your effect has the wrong sign, the unbelievable conclusions minus the believable ones. Which kind do people accept more often when belief pulls?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je effect heeft het verkeerde teken, de ongeloofwaardige conclusies min de geloofwaardige. Welke soort nemen mensen vaker aan als geloof trekt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the effect of belief, built the way `logic` is built.",
                      "nl": "Vervang de `...` door het effect van geloof, opgebouwd zoals `logic`."},
            "arguments": {"en": "The check calls `{call}`, with the four percentages that accepted, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(vb, vu, ib, iu)`?",
                          "nl": "De check roept `{call}` aan, met de vier percentages die aannamen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(vb, vu, ib, iu)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `belief` take the average of the two believable conclusions minus the average of the two unbelievable ones?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt je `belief` het gemiddelde van de twee geloofwaardige conclusies min het gemiddelde van de twee ongeloofwaardige?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Do you round the effect, while the check wants it exactly, even half a point?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Rond je het effect af, terwijl de check het precies wil, tot op een half punt?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does the last line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: for the students, which effect is bigger, logic or belief?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk effect is bij de studenten groter, logica of geloof?"},
        },
    ),
}

# The lesson is done when these are correct. "skydive" is the choice question at the end.
REQUIRED = ["breaks", "effects", "skydive"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("breaks", _BR_START, "empty", None),
    ("breaks", "", "empty", None),
    ("breaks", _BR, "correct", None),
    ("breaks", _br("number in ODD and letter in VOWELS"), "correct", None),
    ("breaks", _BR.replace("    return letter in VOWELS and number in ODD\n",
                           "    if letter in VOWELS:\n        return number in ODD\n    return False\n"), "correct", None),
    ("breaks", _BR_VOWEL, "wrong", "vowel"),
    ("breaks", _BR_ODD, "wrong", "odd"),
    ("breaks", _BR_FOLLOWS, "wrong", "follows"),
    ("breaks", _br('letter == "A" and number in ODD'), "almost", None),
    ("breaks", _br("letter in ODD"), "wrong", None),
    ("breaks", _br("letter in VOWLES and number in ODD"), "error", None),
    ("breaks", _BR.replace("def breaks(letter, number):", "def breaks(letter):"), "error", "arguments"),
    ("breaks", _BR.replace("    return letter in VOWELS and number in ODD\n",
                           "    if letter == \"Z\":\n        return letter in VOWELS and number in ODD\n"), "wrong", "unreached"),
    ("breaks", _BR.replace("    return letter in VOWELS and number in ODD\n",
                           "    result = letter in VOWELS and number in ODD\n"), "wrong", "no-return"),
    ("breaks", _BR.replace("    return letter in VOWELS and number in ODD\n",
                           "    print(letter in VOWELS and number in ODD)\n"), "wrong", "prints"),
    ("breaks", _BR.replace("    return letter in VOWELS and number in ODD\n",
                           "    extra = ...\n    return letter in VOWELS and number in ODD\n"), "wrong", "dots-left"),
    ("breaks", "x = 1\n", "wrong", "no-function"),
    ("effects", _E_START, "empty", None),
    ("effects", "", "empty", None),
    ("effects", _E, "correct", None),
    ("effects", _ef("(vb + ib - vu - iu) / 2"), "correct", None),
    ("effects", _ef("(vb - vu) / 2 + (ib - iu) / 2"), "correct", None),
    ("effects", _ef("0.5 * (vb + ib) - 0.5 * (vu + iu)"), "correct", None),
    ("effects", _E_COPY, "wrong", "copy"),
    ("effects", _E_INVALID, "wrong", "invalid"),
    ("effects", _E_WHOLE, "wrong", "whole"),
    ("effects", _E_TURNED, "wrong", "turned"),
    ("effects", _ef("round((vb + ib) / 2 - (vu + iu) / 2)"), "almost", None),
    ("effects", _ef("vb - vu"), "wrong", None),
    ("effects", _ef("(vb + ib) / 2 - (vu + iuu) / 2"), "error", None),
    ("effects", _E.replace("def effects(vb, vu, ib, iu):", "def effects(vb, vu, ib):"), "error", "arguments"),
    ("effects", _E.replace("    return [logic, belief]\n", "    if vb < -100:\n        return [logic, belief]\n"),
     "wrong", "unreached"),
    ("effects", _E.replace("    return [logic, belief]\n", "    result = [logic, belief]\n"), "wrong", "no-return"),
    ("effects", _E.replace("    return [logic, belief]\n", "    print([logic, belief])\n"), "wrong", "prints"),
    ("effects", _E.replace("    return [logic, belief]\n", "    extra = ...\n    return [logic, belief]\n"), "wrong",
     "dots-left"),
    ("effects", "x = 1\n", "wrong", "no-function"),
]
