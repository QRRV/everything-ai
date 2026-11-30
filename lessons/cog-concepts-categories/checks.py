# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-concepts-categories: Rosch's furniture ranks, family resemblance and the basic level,
the 5-4 structure of Medin and Schaffer, the course's similarity and chance_a, the exercises with their known mistakes,
the idea picture of the nine examples and the two prototypes, and the pictures of the learner's similarity on two items
and of the learner's chance_a with both models.

Sources, read on 30 November 2026. English Wikipedia, "Prototype theory", on Rosch's paper of 1975: "Rosch asked 200
American college students to rate, on a scale of 1 to 7, whether they regarded certain items as good examples of the
category furniture."; "These items ranged from chair and sofa, ranked number 1, to a love seat (number 10), to a lamp (number 31),
all the way to a telephone, ranked number 60."; Wittgenstein on games, "Don't say, 'There must be something common, or
they would not be called "games"'" and "a complicated network of similarities overlapping and criss-crossing"; family
resemblance, grouping "based on a series of overlapping features, rather than by one feature which exists throughout all
members of the category."; "A picture of a chair is easy to draw (or visualize), but drawing furniture would be more
difficult."; Medin and Schaffer's "context theory of classification which derives concepts purely from exemplars"
"worked better than a class of theories that included prototype theory."; Smith and Minda found that "participants used
more prototypes than they used exemplars".
Eleanor Rosch and Carolyn B. Mervis, "Family Resemblances: Studies in the Internal Structure of Categories", Cognitive
Psychology, Vol. 7 (1975), pp. 573-605: p. 580, "Each attribute received a score, ranging from 1-20, representing the
number of items in the category which had been credited with that attribute."; "The basic measure of degree of family
resemblance for an item was the sum of the weighted scores of each of the attributes that had been listed for that
item."; pp. 581-582, Spearman rank correlations of family resemblance with prototypicality, furniture 0.88, vehicle
0.92, weapon 0.94, fruit 0.85, vegetable 0.84, clothing 0.91; p. 581, prototypicality as "the mean rating on a 7-point
scale"; p. 587, "basic objects were shown to be the first categorizations made by young children".
Eleanor Rosch, Carolyn B. Mervis, Wayne D. Gray, David M. Johnson and Penny Boyes-Braem, "Basic Objects in Natural
Categories", Cognitive Psychology, Vol. 8 (1976), pp. 382-439: p. 382, "there is one level of abstraction at which the
most basic category cuts are made."; p. 385, basic objects are "at the most inclusive level at which there are
attributes common to all or most members of the category."; Table 1, the taxonomy furniture, chair, kitchen chair, and
the biological taxonomies tree, bird and fish with maple, birch and oak, cardinal, eagle and sparrow, bass, trout and
salmon; Table 2, attributes in common, furniture 3, chair 9.0, kitchen chair 10.3 (the raw tally of 200 students);
p. 391, "what we had taken to be the superordinate level for the biological items showed all the signs of being basic
level objects"; experiment 5, p. 409, a picture detected correctly in 81% of trials without a name, 69% after the
superordinate name, 90% after the basic level name and 88% after the subordinate name.
Douglas L. Medin and Marguerite M. Schaffer, "Context Theory of Classification Learning", Psychological Review, Vol. 85,
No. 3 (1978), pp. 207-238: p. 211, "a similarity parameter whose value can range between 0 and 1, with 1 representing
maximum similarity."; pp. 211-212, the dimensions combine "in an interactive, specifically multiplicative, manner";
p. 213, "the similarity parameter is set at 1 when the two values are identical."; p. 211, "the evidence favoring a
category j response to probe i is equal to the sum of the similarities of probe i to the stored j exemplars divided by
the sum of the similarities of probe i to all stored exemplars."; experiment 2, figure 4, the dimensions color, form,
size and number; p. 221, the value 1 is "likely to be associated with Category A and the value 0 with Category B";
p. 222, "Since the modal prototype is 1111, Stimulus 4 must be at least as close as 7 is to the prototype."; "the
context model predicts that Stimulus 7 should be easier to learn than Stimulus 4."; "all independent cue models will
predict that Stimulus 4 will be easier to learn than 7."; p. 223, "Contrary to the independent cue models and
consistent with the context model, Stimulus 4 proved to be more difficult than Stimulus 7."; Table 1, p. 224, the share
of A answers in the transfer test, Stimulus 4 0.78 and Stimulus 7 0.88. Figure 4 lists the A stimuli 4, 7, 15, 13 and 5;
that Stimulus 4 is 1110 (A1) and Stimulus 7 is 1010 (A2) is the lesson's own reading of the figure, and only with 1010
do all independent cue models favor Stimulus 4.
Wolf Vanpaemel, Sven Pattyn and Gert Storms, "Yet Another Look at Thirty Categorization Results", pp. 2299-2304, Table 1
on p. 2300, the 5-4 structure: A1 1110, A2 1010, A3 1011, A4 1101, A5 0111, B1 1100, B2 0110, B3 0001, B4 0000, and the
transfer items T1 1001, T2 1000, T3 1111, T4 0010, T5 0101, T6 0011, T7 0100; "The first category consists of five
elements, while the second category has four elements, hence it is commonly referred to as the 5-4 structure".
Jake Snell, Kevin Swersky and Richard S. Zemel, "Prototypical Networks for Few-shot Learning", arXiv 1703.05175 (2017):
"Prototypical networks learn a metric space in which classification can be performed by computing distances to
prototype representations of each class."; "Each prototype is the mean vector of the embedded support points belonging
to its class"; "Matching networks [29] produce a weighted nearest neighbor classifier given the support set". The paper
does not refer to Rosch or to prototype theory.
One similarity parameter s for all four features, and s = 0.5 in the pictures, are the lesson's own choice; Medin and
Schaffer gave each feature its own parameter. With one s, the exemplar model favors 1010 over 1110 for every s below
about 0.84, and 1110 from there on (the lesson's own calculation); the lesson says so in no place, since all of it uses
s = 0.5. Every value a learner's code gives back is shown through html.escape."""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-concepts-categories"
LANGS = ("en", "nl")


# ======== the data and the course's functions =============================================================================

# Medin and Schaffer's 5-4 structure, four features of 0 or 1: color, form, size and number; 1 goes with A, 0 with B
A = ["1110", "1010", "1011", "1101", "0111"]
B = ["1100", "0110", "0001", "0000"]
NEW = ["1001", "1000", "1111", "0010", "0101", "0011", "0100"]   # the transfer items T1 to T7
PROTOTYPES = ("1111", "0000")
SIM = 0.5   # the lesson's own s for the pictures
# Rosch (1975), as the English Wikipedia article gives it: the rank as an example of furniture
RANKS = {"chair": 1, "sofa": 1, "love seat": 10, "lamp": 31, "telephone": 60}
# Rosch and colleagues (1976), Table 2: attributes in common for furniture, chair and kitchen chair
ATTRIBUTES = (3, 9.0, 10.3)
# Rosch and Mervis (1975): the rank correlation of family resemblance with the ratings of six kinds
CORRELATIONS = {"furniture": 0.88, "vehicle": 0.92, "weapon": 0.94, "fruit": 0.85, "vegetable": 0.84,
                "clothing": 0.91}
# Rosch and colleagues (1976), experiment 5: a picture detected correctly, in %
DETECTED = {"none": 81, "superordinate": 69, "basic": 90, "subordinate": 88}


def similarity(a, b, s):
    differ = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            differ = differ + 1
    return s ** differ


def chance_a(item, group_a, group_b, s):
    total_a = 0
    for example in group_a:
        total_a = total_a + similarity(item, example, s)
    total_b = 0
    for example in group_b:
        total_b = total_b + similarity(item, example, s)
    return total_a / (total_a + total_b)


def exemplar(item: str, s: float = SIM, fn=chance_a) -> float:
    """The exemplar model: the item against all nine examples."""
    return fn(item, A, B, s)


def prototype(item: str, s: float = SIM, fn=chance_a) -> float:
    """The prototype model: the item against one example per kind, the prototypes 1111 and 0000."""
    return fn(item, [PROTOTYPES[0]], [PROTOTYPES[1]], s)


def numbers() -> dict:
    """The values the lesson's text gives."""
    return {
        "exemplar": [round(exemplar(x), 3) for x in A + B],
        "prototype": [round(prototype(x), 3) for x in A + B],
        "new": round(exemplar("1111"), 3),
        "a1": [similarity(A[0], x, SIM) for x in A + B],
        "a2": [similarity(A[1], x, SIM) for x in A + B],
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




def _squares(x: float, y: float, item: str, dash: str = "") -> list:
    """An item as four squares, filled for 1 and open for 0, with the digits beside them."""
    ink2, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = []
    for k, digit in enumerate(item):
        fill = (ink3 if dash else ink2) if digit == "1" else "none"
        parts.append(_rect(x + k * 15, y - 9, 11, 11, fill, ink2, dash, 2))
    parts.append(_t(x + 4 * 15 + 4, y, item, 8, 400, ink2, "start", _MONO))
    return parts


IDEA_TEXT = {
    "en": {
        "kind_a": "examples of A",
        "kind_b": "examples of B",
        "prototype": "prototype",
        "features": "each square is a feature: color, form, size, number; filled is 1",
        "alt": "Medin and Schaffer's 5-4 structure. Five examples of A: 1110, 1010, 1011, 1101 and 0111. Four examples "
               "of B: 1100, 0110, 0001 and 0000. Each digit is a feature: color, form, size and number. The prototype "
               "of A is 1111 and the prototype of B is 0000; neither is among the nine examples.",
    },
    "nl": {
        "kind_a": "voorbeelden van A",
        "kind_b": "voorbeelden van B",
        "prototype": "prototype",
        "features": "elk vakje is een eigenschap: kleur, vorm, grootte, aantal; gevuld is 1",
        "alt": "Het 5-4-schema van Medin en Schaffer. Vijf voorbeelden van A: 1110, 1010, 1011, 1101 en 0111. Vier "
               "voorbeelden van B: 1100, 0110, 0001 en 0000. Elk cijfer is een eigenschap: kleur, vorm, grootte en "
               "aantal. Het prototype van A is 1111 en het prototype van B is 0000; geen van beide hoort bij de negen "
               "voorbeelden.",
    },
}


def idea_picture(lang: str) -> str:
    """The nine examples of the 5-4 structure in two columns, with the prototype of each kind dashed above them."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-line)"
    parts = []
    for col, (kind, items, proto, x0) in enumerate((("kind_a", A, PROTOTYPES[0], 18.0),
                                                     ("kind_b", B, PROTOTYPES[1], 178.0))):
        letter = "A" if col == 0 else "B"
        parts.append(_t(x0, 14, w[kind], 8, 600, ink))
        parts.append(_t(x0, 34, w["prototype"], 7, 400, ink2))
        parts += _squares(x0 + 50, 34, proto, "2 1.5")
        parts.append(_line(x0, 43, x0 + 130, 43, line, 0.8))
        for k, item in enumerate(items):
            y = 60 + k * 18
            parts.append(_t(x0, y, f"{letter}{k + 1}", 8, 600, ink2))
            parts += _squares(x0 + 50, y, item)
    parts.append(_t(165, 160, w["features"], 7, 400, ink2, "middle"))
    return _svg(168, w["alt"], parts)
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
        "similarity": {
            "title": "Your similarity() on two items and the nine examples",
            "intro": "Each bar is what your `similarity` gives for the item of the panel and one of the nine examples, with `s` = 0.5. Above each panel are the sums of the bars for A and for B.",
            "none": "Your `similarity` does not give back a number for each pair yet. The picture appears when it does.",
            "right": "Right: both items have a sum of 2.25 for A. For which item is the sum for B smaller?",
            "off": "Some of your bars differ from the course's, drawn dashed. Is the similarity 1 for equal items, and does each difference multiply it by `s`?",
        },
        "chance": {
            "title": "Your chance_a() with both models",
            "intro": "For each of the nine examples and the new item 1111, your `chance_a` gives the chance of A twice, with `s` = 0.5: against the nine examples, the exemplar model (filled dots), and against the prototypes 1111 and 0000, the prototype model (open circles).",
            "none": "Your `chance_a` does not give back a number for each item yet. The picture appears when it does.",
            "right": "Right: the prototype model gives 1110 a chance of 0.8 and 1010 only 0.5, and the exemplar model turns that around: 0.655 against 0.72. And 1111, never shown, gets 0.766 from the exemplar model. Which of the two orders did people show?",
            "off": "Some of your dots differ from the course's, drawn dashed. Is the chance of A the sum for A as a share of the sum for both groups?",
        },
        "sums": "{item}: A {a}, B {b}",
        "exemplar": "examples (exemplar model)",
        "prototype": "prototypes (prototype model)",
        "chance_of_a": "chance of A",
        "new": "new",
        "of_a": "examples of A",
        "of_b": "examples of B",
        "alt_similarity": "Your similarity of 1110 and of 1010 to the nine examples: {rows}.",
        "alt_chance": "Your chance of A, with the exemplar model and with the prototype model: {rows}.",
        "alt_row": "{label}: {value}",
    },
    "nl": {
        "similarity": {
            "title": "Je similarity() op twee items en de negen voorbeelden",
            "intro": "Elke staaf is wat je `similarity` geeft voor het item van het paneel en één van de negen voorbeelden, met `s` = 0,5. Boven elk paneel staan de sommen van de staven voor A en voor B.",
            "none": "Je `similarity` geeft nog geen getal terug voor elk paar. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: beide items hebben een som van 2,25 voor A. Bij welk item is de som voor B kleiner?",
            "off": "Sommige staven wijken af van de staven van de course, gestippeld getekend. Is de gelijkenis 1 voor gelijke items, en vermenigvuldigt elk verschil de gelijkenis met `s`?",
        },
        "chance": {
            "title": "Je chance_a() met beide modellen",
            "intro": "Voor elk van de negen voorbeelden en het nieuwe item 1111 geeft je `chance_a` twee keer de kans op A, met `s` = 0,5: tegen de negen voorbeelden, het exemplaarmodel (gevulde stippen), en tegen de prototypes 1111 en 0000, het prototypemodel (open rondjes).",
            "none": "Je `chance_a` geeft nog geen getal terug voor elk item. De afbeelding verschijnt zodra dat gebeurt.",
            "right": "Goed: het prototypemodel geeft 1110 een kans van 0,8 en 1010 slechts 0,5, en het exemplaarmodel draait dat om: 0,655 tegen 0,72. En 1111, nooit getoond, krijgt 0,766 van het exemplaarmodel. Welke van de twee volgordes lieten mensen zien?",
            "off": "Sommige stippen wijken af van de stippen van de course, gestippeld getekend. Is de kans op A de som voor A als deel van de som voor beide groepen?",
        },
        "sums": "{item}: A {a}, B {b}",
        "exemplar": "voorbeelden (exemplaarmodel)",
        "prototype": "prototypes (prototypemodel)",
        "chance_of_a": "kans op A",
        "new": "nieuw",
        "of_a": "voorbeelden van A",
        "of_b": "voorbeelden van B",
        "alt_similarity": "Je gelijkenis van 1110 en van 1010 met de negen voorbeelden: {rows}.",
        "alt_chance": "Je kans op A, met het exemplaarmodel en met het prototypemodel: {rows}.",
        "alt_row": "{label}: {value}",
    },
}


def _number_ok(got) -> bool:
    return type(got) in (int, float) and math.isfinite(got)


def _close(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


def _clip(v: float, low: float, high: float) -> float:
    return low if v < low else high if v > high else v


def _shown(v: float, lang: str, digits: int = 3) -> str:
    text_ = f"{round(v, digits)}"
    return text_.replace(".", ",") if lang == "nl" else text_


_BX0, _BSTEP, _BW, _BGAP = 44.0, 26.0, 17.0, 12.0   # the bars of the nine examples: A first, then B


def _bx(k: int) -> float:
    return _BX0 + k * _BSTEP + (_BGAP if k >= len(A) else 0)


def similarity_svg(got: dict, words: dict, lang: str) -> tuple:
    """Two panels, for 1110 and for 1010: a bar per example with the learner's similarity, the course's dashed where
    one differs, and the sums for A and B above; True when one differs."""
    pred, loss, ink, ink2, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-line)")
    examples = A + B
    parts, rows, off = [], [], False
    for p, item in enumerate((A[0], A[1])):
        y0 = 4 + p * 84
        mine = got[item]
        sum_a, sum_b = sum(mine[:len(A)]), sum(mine[len(A):])
        parts.append(_t(_BX0, y0 + 10, words["sums"].format(item=item, a=_shown(sum_a, lang, 4), b=_shown(sum_b, lang, 4)),
                        8, 600, ink, "start"))
        base, scale = y0 + 64, 40.0
        for g in (0, 1):
            y = base - g * scale
            parts.append(_line(_BX0 - 4, y, _bx(len(examples) - 1) + _BW + 4, y, line, 0.9 if g == 0 else 0.6,
                               "" if g == 0 else "3 2"))
            parts.append(_t(_BX0 - 7, y + 2.5, str(g), 6.5, 400, ink2, "end"))
        for k, example in enumerate(examples):
            course = similarity(item, example, SIM)
            right = _close(mine[k], course)
            off = off or not right
            x = _bx(k)
            if not right:
                parts.append(_rect(x - 1, base - course * scale, _BW + 2, course * scale, "none", ink2, "2 1.5", 1))
            h = _clip(mine[k], 0, 1.2) * scale
            parts.append(_rect(x, base - h, _BW, h, pred if right else loss, "none", "", 1))
            parts.append(_t(x + _BW / 2, base + 9, example, 6.5, 400, ink2, "middle", _MONO))
            rows.append(words["alt_row"].format(label=f"{item}, {example}", value=_shown(mine[k], lang)))
    parts.append(_t((_bx(0) + _bx(len(A) - 1) + _BW) / 2, 178, words["of_a"], 6.5, 600, ink2, "middle"))
    parts.append(_t((_bx(len(A)) + _bx(len(examples) - 1) + _BW) / 2, 178, words["of_b"], 6.5, 600, ink2, "middle"))
    return _svg(184, words["alt_similarity"].format(rows="; ".join(rows)), parts), off


def similarity_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["similarity"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def run_():
        out = {}
        for item in (A[0], A[1]):
            out[item] = []
            for example in A + B:
                got = fn(item, example, SIM)
                if not _number_ok(got):
                    raise ValueError("not a number")
                out[item].append(got)
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = similarity_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


_CX0, _CSTEP = 44.0, 26.0   # the columns of the nine examples and the new item 1111
_CITEMS = A + B + ["1111"]


def _cx(k: int) -> float:
    return _CX0 + k * _CSTEP + (8 if k >= len(A) else 0) + (8 if k >= len(A) + len(B) else 0)


def _circle(x: float, y: float, fill: str, stroke: str, dash: str = "", r: float = 2.8) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.1{dashed}"/>')


def chance_svg(got: dict, words: dict, lang: str) -> tuple:
    """The learner's chance of A for ten items with both models, the course's dashed where one differs; True when
    one differs."""
    pred, loss, ink, ink2, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-line)")
    top, height = 30.0, 96.0
    base = top + height

    def y_(v: float) -> float:
        return top + height * (1 - _clip(v, -0.05, 1.05))

    parts = [_circle(_CX0, 9, pred, pred), _t(_CX0 + 6, 11.5, words["exemplar"], 6.5, 400, ink2),
             _circle(_CX0 + 140, 9, "none", ink2, "", 3.2), _t(_CX0 + 146, 11.5, words["prototype"], 6.5, 400, ink2),
             _t(4, top - 8, words["chance_of_a"], 6.5, 600, ink)]
    right_x = _cx(len(_CITEMS) - 1) + 8
    for g in (0, 0.5, 1):
        y = y_(g)
        parts.append(_line(_CX0 - 8, y, right_x, y, line, 0.9 if g == 0 else 0.6, "3 2" if g == 0.5 else ""))
        parts.append(_t(_CX0 - 11, y + 2.5, f"{round(g * 100)}%", 6.5, 400, ink2, "end"))
    names = [f"A{k + 1}" for k in range(len(A))] + [f"B{k + 1}" for k in range(len(B))] + [words["new"]]
    rows, off = [], False
    for k, item in enumerate(_CITEMS):
        x = _cx(k)
        mine_e, mine_p = got["exemplar"][k], got["prototype"][k]
        course_e, course_p = exemplar(item), prototype(item)
        right = _close(mine_e, course_e) and _close(mine_p, course_p)
        off = off or not right
        if not right:
            parts.append(_circle(x, y_(course_p), "none", ink2, "2 1.5", 4.2))
            parts.append(_circle(x, y_(course_e), "none", ink2, "2 1.5", 4.2))
        color = pred if right else loss
        parts.append(_circle(x, y_(mine_p), "none", ink2 if right else loss, "", 3.2))
        parts.append(_circle(x, y_(mine_e), color, color))
        parts.append(_t(x, base + 10, item, 6.5, 400, ink2, "middle", _MONO))
        parts.append(_t(x, base + 19, names[k], 6.5, 600, ink2, "middle"))
        rows.append(words["alt_row"].format(label=item, value=f"{_shown(mine_e, lang)} / {_shown(mine_p, lang)}"))
    return _svg(base + 24, words["alt_chance"].format(rows="; ".join(rows)), parts), off


def chance_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["chance"], YOURS_TEXT[lang]
    fn = _fn(seen)

    def checked(item, group_a, group_b, s):
        got = fn(item, list(group_a), list(group_b), s)
        if not _number_ok(got):
            raise ValueError("not a number")
        return got

    def run_():
        return {"exemplar": [exemplar(x, SIM, checked) for x in _CITEMS],
                "prototype": [prototype(x, SIM, checked) for x in _CITEMS]}

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = chance_svg(got, words, lang)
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

# exercise 1: similarity
_S_HEAD = ("def similarity(a, b, s):\n"
           "    differ = 0\n"
           "    for i in range(len(a)):\n"
           "        if a[i] != b[i]:\n"
           "            differ = differ + 1\n")


def _sm(fill: str) -> str:
    return _S_HEAD + f"    return {fill}\n"


_S_START = _sm("...")
_S = _sm("s ** differ")
_S_COUNT = _sm("differ")
_S_MATCHES = _sm("s ** (len(a) - differ)")
_S_TIMES = _sm("s * differ")
_S_HALF = _sm("0.5 ** differ")

# exercise 2: chance_a, with the course's similarity given
_C_HEAD = ("def chance_a(item, group_a, group_b, s):\n"
           "    total_a = 0\n"
           "    for example in group_a:\n"
           "        total_a = total_a + similarity(item, example, s)\n"
           "    total_b = 0\n"
           "    for example in group_b:\n"
           "        total_b = total_b + similarity(item, example, s)\n")


def _ch(fill: str) -> str:
    return _C_HEAD + f"    return {fill}\n"


_C_START = _ch("...")
_C = _ch("total_a / (total_a + total_b)")
_C_RATIO = _ch("total_a / total_b")
_C_FLIP = _ch("total_b / (total_a + total_b)")
_C_SUM = _ch("total_a")
_C_MEAN = _ch("(total_a / len(group_a)) / (total_a / len(group_a) + total_b / len(group_b))")

EXERCISES = {
    "similarity": FunctionBox(
        name="similarity",
        function="similarity",
        start=_S_START,
        solution=_S,
        visible=[("1110", "1111", 0.5), ("1010", "0000", 0.5), ("1110", "1110", 0.3)],
        hidden=[("0000", "1111", 0.5), ("1", "0", 0.2), ("", "", 0.5), ("110", "011", 0.1), ("10101", "01010", 0.5),
                ("0111", "0111", 0.9), ("1001", "1000", 0.3), ("0110", "1100", 1.0)],
        python_values=True,
        first=[_DOTS],
        picture=similarity_picture,
        mistakes=[
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives back the number of features in which the items differ. A similarity is 1 for equal items and gets smaller with each difference. Which operator turns the count into such a number?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het aantal eigenschappen terug waarin de items verschillen. Een gelijkenis is 1 voor gelijke items en wordt kleiner bij elk verschil. Welke operator maakt van het aantal zo'n getal?"),
            Mistake("matches", wrong=_S_MATCHES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your exponent counts the features that are the same, so equal items get the lowest similarity. Which count should make the similarity smaller?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je exponent telt de gelijke eigenschappen, dus krijgen gelijke items de laagste gelijkenis. Welk aantal hoort de gelijkenis kleiner te maken?"),
            Mistake("times", wrong=_S_TIMES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: you multiply `s` by the count once, so equal items get 0. Two differences make the similarity `s` times `s`. Which operator raises a number to a power?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je vermenigvuldigt `s` één keer met het aantal, dus krijgen gelijke items 0. Twee verschillen maken de gelijkenis `s` keer `s`. Met welke operator verhef je een getal tot een macht?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the similarity of the two items.",
                      "nl": "Vervang de `...` door de gelijkenis van de twee items."},
            "arguments": {"en": "The check calls `{call}`, with two items and the number `s`, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(a, b, s)`?",
                          "nl": "De check roept `{call}` aan, met twee items en het getal `s`, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(a, b, s)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is the similarity 1 for equal items, and does each difference multiply it by `s`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is de gelijkenis 1 voor gelijke items, en vermenigvuldigt elk verschil de gelijkenis met `s`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your function use `s`, whatever its value?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je functie `s`, wat de waarde ook is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: both items have the same sum for A. For which item is the sum for B smaller?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: beide items hebben dezelfde som voor A. Bij welk item is de som voor B kleiner?"},
        },
    ),
    "chance": FunctionBox(
        name="chance",
        function="chance_a",
        start=_C_START,
        solution=_C,
        names={"similarity": similarity},
        visible=[("1110", ["1111"], ["0000"], 0.5), ("1010", ["1111"], ["0000"], 0.5),
                 ("1010", ["1010", "1110"], ["1100", "0110"], 0.5)],
        hidden=[("1110", A, B, 0.5), ("1010", A, B, 0.5), ("1111", A, B, 0.5), ("0000", A, B, 0.3),
                ("1100", A, B, 0.5), ("10", ["11"], ["00", "01"], 0.2), ("1", ["1"], ["0"], 0.0),
                ("0110", ["1110"], ["0110"], 1.0)],
        python_values=True,
        first=[_DOTS],
        picture=chance_picture,
        mistakes=[
            Mistake("ratio", wrong=_C_RATIO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the sum for A by the sum for B, and a chance is never above 1. Of which sum is the sum for A a part?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de som voor A door de som voor B, en een kans is nooit groter dan 1. Van welke som is de som voor A een deel?"),
            Mistake("flip", wrong=_C_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the chance of B. Which sum goes above the line for A?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de kans op B. Welke som komt boven de streep voor A?"),
            Mistake("sum", wrong=_C_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the sum for A and leaves out B. How likely A is depends on how much the item resembles B as well. What should the sum for A be divided by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de som voor A en laat B weg. De kans op A hangt ook af van hoeveel het item op B lijkt. Waardoor deel je de som voor A?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the chance of A.",
                      "nl": "Vervang de `...` door de kans op A."},
            "arguments": {"en": "The check calls `{call}`, with an item, the examples of A, the examples of B and the number `s`, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(item, group_a, group_b, s)`?",
                          "nl": "De check roept `{call}` aan, met een item, de voorbeelden van A, de voorbeelden van B en het getal `s`, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(item, group_a, group_b, s)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is the chance of A the sum for A as a share of the sum for both groups?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is de kans op A de som voor A als deel van de som voor beide groepen?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your function add up the similarities of all examples, however many each group has?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie de gelijkenissen met alle voorbeelden op, hoeveel elke groep er ook heeft?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which model gives 1010 a higher chance of A than 1110?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk model geeft 1010 een hogere kans op A dan 1110?"},
        },
    ),
}

# The lesson is done when these are correct. "close" is the choice question at the end.
REQUIRED = ["similarity", "chance", "close"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("similarity", _S_START, "empty", None),
    ("similarity", "", "empty", None),
    ("similarity", _S, "correct", None),
    ("similarity", _sm("pow(s, differ)"), "correct", None),
    ("similarity", _sm("1 * s ** differ"), "correct", None),
    ("similarity", _S_COUNT, "wrong", "count"),
    ("similarity", _S_MATCHES, "wrong", "matches"),
    ("similarity", _S_TIMES, "wrong", "times"),
    ("similarity", _S_HALF, "almost", None),
    ("similarity", _sm("s ** -differ"), "wrong", None),
    ("similarity", _sm("s ** difer"), "error", None),
    ("similarity", _S.replace("def similarity(a, b, s):", "def similarity(a, b):"), "error", "arguments"),
    ("similarity", _S.replace("    return s ** differ\n", "    if s < 0:\n        return s ** differ\n"), "wrong", "unreached"),
    ("similarity", _S.replace("return ", "result = "), "wrong", "no-return"),
    ("similarity", _S.replace("    return s ** differ\n", "    print(s ** differ)\n"), "wrong", "prints"),
    ("similarity", _S.replace("    return s ** differ\n", "    extra = ...\n    return s ** differ\n"), "wrong", "dots-left"),
    ("similarity", "x = 1\n", "wrong", "no-function"),
    ("chance", _C_START, "empty", None),
    ("chance", "", "empty", None),
    ("chance", _C, "correct", None),
    ("chance", _ch("1 - total_b / (total_a + total_b)"), "correct", None),
    ("chance", _ch("total_a / (total_b + total_a)"), "correct", None),
    ("chance", _C_RATIO, "wrong", "ratio"),
    ("chance", _C_FLIP, "wrong", "flip"),
    ("chance", _C_SUM, "wrong", "sum"),
    ("chance", _C_MEAN, "almost", None),
    ("chance", _ch("total_a / total_a + total_b"), "wrong", None),
    ("chance", _ch("total_a / (total_a + totl_b)"), "error", None),
    ("chance", _C.replace("def chance_a(item, group_a, group_b, s):", "def chance_a(item, group_a, group_b):"), "error", "arguments"),
    ("chance", _C.replace("    return total_a / (total_a + total_b)\n", "    if s < 0:\n        return total_a / (total_a + total_b)\n"), "wrong", "unreached"),
    ("chance", _C.replace("    return total_a", "    result = total_a"), "wrong", "no-return"),
    ("chance", _C.replace("    return total_a / (total_a + total_b)\n", "    print(total_a / (total_a + total_b))\n"), "wrong", "prints"),
    ("chance", _C.replace("    return total_a / (total_a + total_b)\n", "    extra = ...\n    return total_a / (total_a + total_b)\n"), "wrong", "dots-left"),
    ("chance", "x = 1\n", "wrong", "no-function"),
]
