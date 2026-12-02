"""Checks of the lesson hai-machine-creativity: novelty gives the distance from a tune to the nearest known tune, and
creative says for each output whether its novelty and its value both reach their bar.

Sources, read for this lesson:
- Margaret A. Boden, "Creativity and artificial intelligence", Artificial Intelligence 103 (1998) 347-356,
  doi:10.1016/S0004-3702(98)00055-1 (data checked on Crossref; text read on a page that gives the English text with a
  Japanese translation under each paragraph, without page numbers). Abstract: "Creativity is a fundamental feature of
  human intelligence, and a challenge for AI." and "AI will have less difficulty in modelling the generation of new
  ideas than in automating their evaluation." Definition: "A creative idea is one which is novel, surprising, and
  valuable (interesting, useful, beautiful. .)." Three kinds: "There are three main types of creativity, involving
  different ways of generating the novel ideas." The first "involves novel (improbable) combinations of familiar
  ideas"; the second "involves the generation of novel ideas by the exploration of structured conceptual spaces"; the
  third "involves the transformation of some (one or more) dimension of the space", "so that new structures can be
  generated which could not have arisen before". P- and H-creativity: "novel with respect only to the mind of the
  individual (or AI-system) concerned" against "to the whole of previous history". On AI: "Computer models of
  creativity include examples of all three types." "As yet, those focussed on the second (exploratory) type are the
  most successful." "But combinational and transformational creativity are even more elusive." On transformation: "if
  the space is transformed then the resulting structures may not have any interest or value".
- Joel Lehman and Kenneth O. Stanley, "Abandoning objectives: evolution through the search for novelty alone",
  Evolutionary Computation 19(2) (2011) 189-223, doi:10.1162/EVCO_a_00025, read in the authors' preprint: "A simple
  measure of sparseness at a point is the average distance to the k-nearest neighbors of that point", "where k is a
  fixed parameter that is determined experimentally."; the neighbors come from the current population and "the
  permanent archive of novel individuals", "an archive that accumulates a record of where search has been". In the
  maze, "the behavior of a navigator is defined as its ending position", and Table 1 gives "K-Nearest Neighbors 15".
- Graeme Ritchie, "Some empirical criteria for attributing creativity to a computer program", Minds and Machines 17
  (2007) 67-99, doi:10.1007/s11023-007-9066-2, read in the re-typeset copy of the University of Aberdeen: "Novelty:
  To what extent is the produced item dissimilar to existing examples of its genre?" "Quality: To what extent is the
  produced item a high quality example of its genre?" "Both typicality and quality would normally be determined by
  human assessment of basic items". The inspiring set "could be all the relevant artefacts known to the program
  designer"; "any output artefacts belonging to I are "reinventions""; "we do not see this list of criteria as
  forming a definite standard of creativity".
- Anil R. Doshi and Oliver P. Hauser, "Generative AI enhances individual creativity but reduces the collective
  diversity of novel content", Science Advances 10 (2024) eadn5290, doi:10.1126/sciadv.adn5290, read in the published
  PDF: "N = 293 participants ("writers")", "N = 600 participants ("evaluators")", ideas from "OpenAI's GPT-4 LLM";
  conditions "Human-only, Human with one GenAI idea, and Human with five GenAI ideas"; five ideas: "an increase in
  novelty of 8.1%", "Having access to up to five AI ideas increases usefulness by 9.0%"; "Among low-DAT writers", five
  ideas improve novelty by 10.7% and usefulness by 11.5%; for the most creative writers "there is little effect";
  "generative AI–enabled stories are more similar to each other than stories by humans alone", measured with
  embeddings from OpenAI and the cosine similarity: "We multiply the cosine similarity score by 100";
  "collectively a narrower scope of novel content is produced".
- Brian Porter and Edouard Machery, "AI-generated poetry is indistinguishable from human-written poetry and is rated
  more favorably", Scientific Reports 14 (2024), doi:10.1038/s41598-024-76900-1, read in its abstract on NASA ADS:
  "We conducted two experiments with non-expert poetry readers"; "participants performed below chance levels in
  identifying AI-generated poems" with 46.6% accuracy over 16,340 judgments; "participants were more likely to judge
  AI-generated poems as human-authored than actual human-authored poems"; "AI-generated poems were rated more
  favorably in qualities such as rhythm and beauty". The publisher's press release says the poems were written by
  ChatGPT 3.5 in the style of the poets whose poems were shown.

The six known tunes, the eight tunes of the generator, the ratings of listeners, the bars of 2 and 6, and the
program of Exercise 3 are made up by the course. Everything that comes from the learner's code and goes into a
picture is shown as numbers or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-machine-creativity"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def novelty(tune, known):
    distances = []
    for other in known:
        total = 0
        for i in range(len(tune)):
            total = total + (tune[i] - other[i]) ** 2
        distances.append(total ** 0.5)
    return min(distances)


def creative(novel, value, min_novel, min_value):
    return [novel[i] >= min_novel and value[i] >= min_value for i in range(len(novel))]


# Made up by the course: six known tunes of five notes each, the steps 1 to 8 of a scale, and eight tunes from a
# made-up generator, A to H, each with a made-up mean rating of listeners from 1 to 10.
KNOWN = [[1, 3, 5, 3, 1], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5], [3, 3, 4, 5, 5], [8, 6, 5, 6, 8], [5, 5, 6, 5, 3]]
OUTPUTS = {"A": [1, 2, 3, 4, 5], "B": [1, 3, 5, 3, 3], "C": [4, 6, 5, 4, 2], "D": [8, 1, 7, 2, 6],
           "E": [5, 6, 8, 6, 5], "F": [2, 4, 3, 5, 4], "G": [3, 1, 2, 1, 3], "H": [6, 5, 4, 3, 2]}
VALUE = {"A": 7, "B": 5, "C": 6, "D": 2, "E": 8, "F": 7, "G": 4, "H": 8}
MIN_NOVEL = 2
MIN_VALUE = 6
LOW, HIGH = 1, 8   # the lowest and highest step of the scale
COPY, SHIFTED = "A", "H"   # A is known tune 3, and H is known tune 2 one step higher
EXAMPLE = ([1, 3, 5, 3, 3], [1, 3, 5, 3, 1])


def _distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


def nearest_known(tune) -> int:
    """The index of the known tune nearest to a tune: the first one, when two lie equally near."""
    ds = [_distance(tune, k) for k in KNOWN]
    return ds.index(min(ds))


def numbers() -> dict:
    """The numbers the lesson's text names."""
    novel = {k: novelty(t, KNOWN) for k, t in OUTPUTS.items()}
    picked = creative(list(novel.values()), list(VALUE.values()), MIN_NOVEL, MIN_VALUE)
    total = sum((a - b) ** 2 for a, b in zip(*EXAMPLE))
    return {
        "novel": {k: round(v, 2) for k, v in novel.items()},
        "nearest": {k: nearest_known(t) + 1 for k, t in OUTPUTS.items()},
        "creative": [k for k, p in zip(OUTPUTS, picked) if p],
        "example": (total, total ** 0.5),
        "shifted": [a - b for a, b in zip(OUTPUTS[SHIFTED], KNOWN[1])],
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:600px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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


# ======== the picture of the idea =====================================================================================

IDEA_TEXT = {
    "en": {
        "title": "Boden's three kinds of creativity",
        "caption": "each dot is an idea; a box holds what the rules of a style allow",
        "kinds": [("combinational", "familiar ideas joined"), ("exploratory", "a new place within the rules"),
                  ("transformational", "the rules changed")],
        "legend": ("known idea", "new idea"),
        "alt": "Three boxes of dots. Combinational: a new dot between two known dots far apart, with a line from "
               "each. Exploratory: a new dot in an empty part of the box, away from the known dots. "
               "Transformational: a new dot outside the old box, inside a larger box.",
    },
    "nl": {
        "title": "Drie soorten creativiteit volgens Boden",
        "caption": "elke stip is een idee; een vak bevat wat de regels van een stijl toestaan",
        "kinds": [("combinatorisch", "bekende ideeën samengevoegd"),
                  ("exploratief", "een nieuwe plek binnen de regels"),
                  ("transformationeel", "de regels veranderd")],
        "legend": ("bekend idee", "nieuw idee"),
        "alt": "Drie vakken met stippen. Combinatorisch: een nieuwe stip tussen twee bekende stippen ver uit elkaar, "
               "met een lijn vanaf elk. Exploratief: een nieuwe stip in een leeg deel van het vak, weg van de bekende "
               "stippen. Transformationeel: een nieuwe stip buiten het oude vak, binnen een groter vak.",
    },
}

# the known ideas inside each box, as fractions of the box
_IDEAS = [(0.2, 0.3), (0.3, 0.55), (0.25, 0.75), (0.45, 0.4), (0.4, 0.7)]


def _known(x: float, y: float) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" style="fill:var(--ea-ink-3);stroke:none;stroke-width:1"/>'


def _new(x: float, y: float) -> str:
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" style="fill:var(--ea-ink);stroke:var(--ea-page);'
            'stroke-width:1"/>')


def idea_picture(lang: str) -> str:
    """Boden's three kinds of creativity as dots in a box of what a style allows: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    top, bw, bh = 34.0, 92.0, 70.0
    for k, (name, gloss) in enumerate(w["kinds"]):
        x0 = 10 + k * 106
        dots = [(x0 + fx * bw, top + fy * bh) for fx, fy in _IDEAS]
        if k == 2:
            parts.append(_rect(x0 - 4, top - 6, bw + 8, bh + 12, "none", ink, rx=4))
            inner = (x0 + 4, top + 6, bw * 0.62, bh - 12)
            parts.append(_rect(*inner, "none", ink3, rx=3))
            dots = [(inner[0] + fx * inner[2] * 1.3, inner[1] + fy * inner[3]) for fx, fy in _IDEAS]
            new = (x0 + bw - 10, top + bh * 0.3)
        else:
            parts.append(_rect(x0, top, bw, bh, "none", ink3, rx=3))
            new = ((dots[0][0] + x0 + bw * 0.85) / 2, top + bh * 0.2) if k == 0 else (x0 + bw * 0.78, top + bh * 0.72)
        if k == 0:
            far = (x0 + bw * 0.85, top + bh * 0.35)
            parts += [_line(dots[0][0], dots[0][1], new[0], new[1], ink2, 0.8),
                      _line(far[0], far[1], new[0], new[1], ink2, 0.8), _known(*far)]
        parts += [_known(*d) for d in dots] + [_new(*new)]
        parts += [_t(x0 + bw / 2, top + bh + 18, name, 6.8, 700, ink, "middle"),
                  _t(x0 + bw / 2, top + bh + 27, gloss, 5.9, 500, ink2, "middle")]
    y = top + bh + 42
    parts += [_known(12, y - 2), _t(18, y, w["legend"][0], 5.9, 500, ink2),
              _new(92, y - 2), _t(99, y, w["legend"][1], 5.9, 500, ink2)]
    return _svg(y + 8, w["alt"], parts)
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


# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "novelty": {
            "title": "Your novelty() on eight tunes",
            "intro": "Eight made-up tunes from a made-up generator, A to H, each of five notes on a scale from 1 to "
                     "8, and six known tunes. Beside each tune, the light line is its nearest known tune. The bar is "
                     "what your `novelty` gives.",
            "none": "Your `novelty` does not give a distance of 0 or more for each tune yet, so there is nothing to "
                    "draw.",
            "right": "Right: A copies known tune 3 and scores 0, and the jumble D scores highest. H scores 2.2, as "
                     "high as C, but H is known tune 2 one step higher: a listener hears the same tune. Does a "
                     "distance measure what a listener hears?",
            "farthest": "Your `novelty` gives the distance to the farthest known tune, so even the copy A scores "
                        "high. Which known tune shows how new a tune is?",
            "mean": "Your `novelty` gives the mean distance to all six known tunes, so the copy A scores above 0. "
                    "Which one distance counts?",
            "total": "Your `novelty` adds up the distances to all six known tunes. Which one distance counts?",
            "first": "Your `novelty` gives the distance to known tune 1 only, the first in the list. Does your "
                     "function look at every distance?",
            "off": "Some of your bars differ from the course's distances, drawn as dashed marks. Which known tune "
                   "lies nearest?",
            "elsewhere": "Right for the eight tunes, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "creative": {
            "title": "Your creative() on the eight tunes",
            "intro": "Each tune as a dot: its novelty across, and a made-up mean rating of listeners up. The lines are "
                     "the bars, a novelty of 2 and a value of 6. A filled dot is a tune your `creative` counts.",
            "none": "Your `creative` does not give a list of True or False for the eight tunes yet, so there is "
                    "nothing to draw.",
            "right": "Right: C, E, F and H are new enough and good enough; F lies exactly on the bar of novelty, and "
                     "C on the bar of value. But H is known tune 2 one step higher. Would you call all four "
                     "creative?",
            "either": "Your `creative` counts every tune that is new or good: all eight. Does Boden ask for one of "
                      "the two, or for both?",
            "new": "Your `creative` counts every tune that is new enough, even the jumble D, which listeners rate 2. "
                   "Where does the value come in?",
            "good": "Your `creative` counts every tune that listeners like, even the copy A. Where does the novelty "
                    "come in?",
            "swapped": "Your `creative` counts only the jumble D: it compares the novelty with 6 and the value with "
                       "2. Which bar belongs to which score?",
            "strict": "Your `creative` misses F, which lies exactly on the bar of novelty. Does a novelty of exactly "
                      "2 count as at least 2?",
            "off": "Some of your dots differ from the course's choice, drawn as dashed rings. Which tunes lie on or "
                   "above both bars?",
            "elsewhere": "Right for the eight tunes, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"novelty": "your novelty()", "creative": "your creative()"},
        "output": "tune",
        "nearest": "nearest known tune",
        "scale": "distance to the nearest known tune",
        "novel": "novelty",
        "value": "value",
        "corner": "new and good",
        "alt_novelty": "your novelty gives: {rows}",
        "alt_creative": "your creative counts: {rows}",
    },
    "nl": {
        "novelty": {
            "title": "Je novelty() op acht melodieën",
            "intro": "Acht verzonnen melodieën van een verzonnen generator, A tot H, elk van vijf noten op een "
                     "toonladder van 1 tot 8, en zes bekende melodieën. Naast elke melodie is de lichte lijn de "
                     "dichtstbijzijnde bekende melodie. De balk is wat je `novelty` geeft.",
            "none": "Je `novelty` geeft nog geen afstand van 0 of meer bij elke melodie, dus er is niets te tekenen.",
            "right": "Goed: A kopieert bekende melodie 3 en scoort 0, en het rommeltje D scoort het hoogst. H scoort "
                     "2,2, net zo hoog als C, maar H is bekende melodie 2 één toon hoger: een luisteraar hoort "
                     "dezelfde melodie. Meet een afstand wat een luisteraar hoort?",
            "farthest": "Je `novelty` geeft de afstand tot de verste bekende melodie, en zo scoort zelfs de kopie A "
                        "hoog. Welke bekende melodie laat zien hoe nieuw een melodie is?",
            "mean": "Je `novelty` geeft de gemiddelde afstand tot alle zes bekende melodieën, en zo scoort de kopie A "
                    "boven 0. Welke ene afstand telt?",
            "total": "Je `novelty` telt de afstanden tot alle zes bekende melodieën op. Welke ene afstand telt?",
            "first": "Je `novelty` geeft alleen de afstand tot bekende melodie 1, de eerste in de lijst. Kijkt je "
                     "functie naar elke afstand?",
            "off": "Sommige balken wijken af van de afstanden van de course, getekend als gestippelde lijntjes. Welke "
                   "bekende melodie ligt het dichtst bij?",
            "elsewhere": "Goed voor de acht melodieën, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "creative": {
            "title": "Je creative() op de acht melodieën",
            "intro": "Elke melodie als stip: de nieuwheid opzij, en een verzonnen gemiddeld cijfer van luisteraars "
                     "omhoog. De lijnen zijn de drempels, een nieuwheid van 2 en een waarde van 6. Een gevulde stip "
                     "telt mee in je `creative`.",
            "none": "Je `creative` geeft nog geen lijst van True of False voor de acht melodieën, dus er is niets te "
                    "tekenen.",
            "right": "Goed: C, E, F en H zijn nieuw genoeg en goed genoeg; F ligt precies op de drempel van "
                     "nieuwheid, en C op de drempel van waarde. Maar H is bekende melodie 2 één toon "
                     "hoger. Zou je alle vier creatief noemen?",
            "either": "Je `creative` telt elke nieuwe of goede melodie mee: alle acht. Vraagt Boden om een van "
                      "de twee, of om allebei?",
            "new": "Je `creative` telt elke melodie mee met genoeg nieuwheid, ook het rommeltje D, met een 2 van "
                   "luisteraars. Waar komt de waarde in je voorwaarde?",
            "good": "Je `creative` telt elke melodie mee met een goed cijfer van luisteraars, ook de kopie A. Waar "
                    "komt de nieuwheid in je voorwaarde?",
            "swapped": "Je `creative` telt alleen het rommeltje D mee: je functie vergelijkt de nieuwheid met 6 en de "
                       "waarde met 2. Welke drempel hoort bij welke score?",
            "strict": "Je `creative` mist F, precies op de drempel van nieuwheid. Telt een nieuwheid van precies 2 als "
                      "minstens 2?",
            "off": "Sommige stippen wijken af van de keuze van de course, getekend als gestreepte ringen. Welke "
                   "melodieën liggen op of boven beide drempels?",
            "elsewhere": "Goed voor de acht melodieën, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"novelty": "je novelty()", "creative": "je creative()"},
        "output": "melodie",
        "nearest": "dichtstbijzijnde bekende melodie",
        "scale": "afstand tot de dichtstbijzijnde bekende melodie",
        "novel": "nieuwheid",
        "value": "waarde",
        "corner": "nieuw en goed",
        "alt_novelty": "je novelty geeft: {rows}",
        "alt_creative": "je creative telt mee: {rows}",
    },
}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _num(x: float, lang: str) -> str:
    """A number with one decimal, with a decimal comma in Dutch."""
    text_ = f"{x:.1f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{fill};stroke:{stroke};stroke-width:1{dashed}"/>'


def _roll(x: float, y: float, tune: list, stroke: str, r: float, width: float) -> list:
    """A tune of five notes as a small line with a dot per note: 11 across a note, 2.6 up a step."""
    points = [(x + 11 * j, y - 2.6 * (n - LOW)) for j, n in enumerate(tune)]
    line = " ".join(f"{a:.1f},{b:.1f}" for a, b in points)
    return ([f'<polyline points="{line}" style="fill:none;stroke:{stroke};stroke-width:{width}"/>'] +
            [_dot(a, b, r, stroke) for a, b in points])


def _course_novelty() -> list:
    return [novelty(t, KNOWN) for t in OUTPUTS.values()]


_B0, _B1, _BMAX = 104.0, 296.0, 7.0   # where a distance of 0 and of 7 is drawn


def _bx(v: float) -> float:
    return _B0 + (_B1 - _B0) * min(max(v, 0.0), _BMAX) / _BMAX


def novelty_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["novelty"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(list(t), [list(k) for k in KNOWN]) for t in OUTPUTS.values()])
    if type(got) is not list or not all(type(v) in (int, float) and math.isfinite(v) and v >= 0 for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = _course_novelty()
    differs = [abs(g - c) > 1e-6 for g, c in zip(got, want)]
    off = any(differs)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["novelty"], 6.3, 700, loss if off else pred, "end"),
             _t(_B0, 10, words_["scale"], 5.9, 600, ink2)]
    rows = []
    for i, (name, tune) in enumerate(OUTPUTS.items()):
        y = 42 + 28 * i
        color = loss if differs[i] else pred
        parts += [_t(8, y - 4, name, 7.0, 700, ink)]
        parts += _roll(24, y, KNOWN[nearest_known(tune)], ink3, 1.2, 0.8) + _roll(24, y, tune, ink, 1.5, 1.0)
        parts.append(_rect(_B0, y - 9, _bx(got[i]) - _B0, 8, color, rx=1))
        parts.append(_t(min(_bx(got[i]), _B1) + 4, y - 2.5, _num(got[i], lang), 6.2, 700, color))
        if differs[i]:
            parts.append(_line(_bx(want[i]), y - 12, _bx(want[i]), y + 1, ink, 1.0, "2 1.5"))
        rows.append(f"{name} {_num(got[i], lang)}")
    y = 42 + 28 * len(OUTPUTS) - 8
    parts.append(_line(_B0, y, _B1, y, ink3, 0.5))
    for v in range(0, 8):
        parts.append(_t(_bx(v), y + 8, str(v), 5.6, 600, ink2, "middle"))
    parts += _roll(8, y + 22, [1, 2, 1, 2, 1], ink, 1.2, 1.0) + [_t(56, y + 21, words_["output"], 5.9, 500, ink2)]
    parts += _roll(104, y + 22, [1, 2, 1, 2, 1], ink3, 1.0, 0.8) + [_t(152, y + 21, words_["nearest"], 5.9, 500, ink2)]

    def like(make):
        return off and all(abs(g - make(t)) < 1e-6 for g, t in zip(got, OUTPUTS.values()))

    def ds(t):
        return [_distance(t, k) for k in KNOWN]

    note = (_note(w["farthest"], _LOSS_UI) if like(lambda t: max(ds(t))) else
            _note(w["mean"], _LOSS_UI) if like(lambda t: sum(ds(t)) / len(KNOWN)) else
            _note(w["total"], _LOSS_UI) if like(lambda t: sum(ds(t))) else
            _note(w["first"], _LOSS_UI) if like(lambda t: ds(t)[0]) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, novelty) else _note(w["right"]))
    alt = words_["alt_novelty"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 30, alt, parts) + note, alt=w["title"])


_X0, _X1, _Y0, _Y1 = 40.0, 312.0, 150.0, 30.0   # where a novelty of 0 and 7, and a value of 0 and 10, are drawn


def _sx(v: float) -> float:
    return _X0 + (_X1 - _X0) * min(max(v, 0.0), 7.0) / 7.0


def _sy(v: float) -> float:
    return _Y0 - (_Y0 - _Y1) * min(max(v, 0.0), 10.0) / 10.0


_LEFT = {"B", "F"}   # tunes whose letter goes on the left of the dot, away from the line of the bar


def creative_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["creative"]
    fn = _fn(seen)
    novel, value = _course_novelty(), list(VALUE.values())
    got = _STOPPED if fn is None else _call(lambda: fn(list(novel), list(value), MIN_NOVEL, MIN_VALUE))
    if type(got) is not list or len(got) != len(OUTPUTS) or not all(type(v) is bool for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = creative(novel, value, MIN_NOVEL, MIN_VALUE)
    off = got != want
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["creative"], 6.3, 700, loss if off else pred, "end"),
             _line(_X0, _Y0, _X1, _Y0, ink3, 0.5), _line(_X0, _Y0, _X0, _Y1, ink3, 0.5),
             _line(_sx(MIN_NOVEL), _Y0, _sx(MIN_NOVEL), _Y1, ink3, 0.9),
             _line(_X0, _sy(MIN_VALUE), _X1, _sy(MIN_VALUE), ink3, 0.9),
             _t(_X1, _Y1 + 8, words_["corner"], 6.2, 700, ink2, "end")]
    for v in range(0, 8):
        parts.append(_t(_sx(v), _Y0 + 9, str(v), 5.8, 600, ink2, "middle"))
    for v in (0, 2, 4, 6, 8, 10):
        parts.append(_t(_X0 - 5, _sy(v) + 2.2, str(v), 5.8, 600, ink2, "end"))
    parts += [_t(_X1, _Y0 + 19, words_["novel"], 6.0, 600, ink2, "end"), _t(_X0, _Y1 - 8, words_["value"], 6.0, 600,
                                                                             ink2, "middle")]
    rows = []
    for i, name in enumerate(OUTPUTS):
        x, y = _sx(novel[i]), _sy(value[i])
        if want[i] and not got[i]:
            parts.append(_dot(x, y, 4.6, "none", ink, "2 1.5"))
        if got[i]:
            parts.append(_dot(x, y, 3.0, pred if want[i] else loss))
            rows.append(name)
        else:
            parts.append(_dot(x, y, 2.6, "var(--ea-page)", ink2))
        left = name in _LEFT
        parts.append(_t(x - 6 if left else x + 6, y - 4, name, 6.6, 700, ink, "end" if left else "start"))

    def like(make):
        return off and got == [make(n, v) for n, v in zip(novel, value)]

    note = (_note(w["either"], _LOSS_UI) if like(lambda n, v: n >= MIN_NOVEL or v >= MIN_VALUE) else
            _note(w["new"], _LOSS_UI) if like(lambda n, v: n >= MIN_NOVEL) else
            _note(w["good"], _LOSS_UI) if like(lambda n, v: v >= MIN_VALUE) else
            _note(w["swapped"], _LOSS_UI) if like(lambda n, v: n >= MIN_VALUE and v >= MIN_NOVEL) else
            _note(w["strict"], _LOSS_UI) if like(lambda n, v: n > MIN_NOVEL and v >= MIN_VALUE) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, creative) else _note(w["right"]))
    alt = words_["alt_creative"].format(rows=", ".join(rows) or "-")
    return yours.figure(w["title"], _note(w["intro"]) + _svg(_Y0 + 24, alt, parts) + note, alt=w["title"])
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

def _shown(v) -> str:
    """A value in a check message: a list as the lesson writes code, and anything else as Python writes it."""
    if type(v) is list:
        return check._as_code(v)
    return check._as_python(v)


# exercise 1: novelty, the distance from a tune to the nearest known tune
def _nv(fill: str) -> str:
    return ("def novelty(tune, known):\n    distances = []\n    for other in known:\n        total = 0\n"
            "        for i in range(len(tune)):\n            total = total + (tune[i] - other[i]) ** 2\n"
            f"        distances.append(total ** 0.5)\n    return {fill}\n")


_NV_START = _nv("...")
_NV = _nv("min(distances)")
_NV_FIRST = _nv("distances[0]")
_NV_FAR = _nv("max(distances)")
_NV_MEAN = _nv("sum(distances) / len(distances)")
_NV_TOTAL = _nv("sum(distances)")


# exercise 2: creative, for each output whether it is new enough and good enough
def _cr(fill: str) -> str:
    return ("def creative(novel, value, min_novel, min_value):\n"
            f"    return [{fill} for i in range(len(novel))]\n")


_CR_START = _cr("...")
_CR = _cr("novel[i] >= min_novel and value[i] >= min_value")
_CR_STRICT = _cr("novel[i] > min_novel and value[i] >= min_value")
_CR_EITHER = _cr("novel[i] >= min_novel or value[i] >= min_value")
_CR_NEW = _cr("novel[i] >= min_novel")
_CR_GOOD = _cr("value[i] >= min_value")
_CR_SWAPPED = _cr("novel[i] >= min_value and value[i] >= min_novel")

# In the visible cases of novelty, the nearest known example comes first, so that a function that only looks at the
# first distance gives the same; the hidden cases have it later, and the eight tunes of the picture.
# In the visible cases of creative, no output lies exactly at a bar; the hidden cases have such outputs, among them B,
# C and F of the picture.
_NV_VISIBLE = [([1, 2, 3], [[1, 2, 3], [5, 5, 5]]), ([4, 4], [[1, 0], [8, 8]]), ([2, 6], [[2, 2], [5, 2]])]
_CR_VISIBLE = [([3, 1], [8, 9], 2, 6), ([4, 5], [5, 7], 2, 6), ([0.5, 3, 6], [2, 7, 9], 2, 6)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "novelty": FunctionBox(
        name="novelty",
        function="novelty",
        start=_NV_START,
        solution=_NV,
        visible=_NV_VISIBLE,
        hidden=[(t, [list(k) for k in KNOWN]) for t in OUTPUTS.values()] + [
            ([0, 0], [[6, 8], [3, 4]]), ([5], [[9], [2], [4]]), ([1, 1, 1], [[1, 1, 1]]),
            ([3, 4], [[0, 0], [6, 8], [3, 0]])],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=novelty_picture,
        mistakes=[
            Mistake("farthest", wrong=_NV_FAR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the distance to the "
                       "farthest known example. Which known example shows how new a tune is: the nearest or the "
                       "farthest?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de afstand tot het "
                       "verste bekende voorbeeld. Welk bekend voorbeeld laat zien hoe nieuw een melodie is: het "
                       "dichtstbijzijnde of het verste?"),
            Mistake("mean", wrong=_NV_MEAN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the mean distance to "
                       "all known examples, so an exact copy of one of them still scores above 0. Which one distance "
                       "counts?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de gemiddelde afstand tot "
                       "alle bekende voorbeelden, en zo scoort een exacte kopie van een voorbeeld nog boven 0. Welke "
                       "ene afstand telt?"),
            Mistake("total", wrong=_NV_TOTAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds up the distances to "
                       "all known examples. Which one distance counts?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de afstanden tot alle "
                       "bekende voorbeelden op. Welke ene afstand telt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the smallest of the distances.",
                      "nl": "Vervang de `...` door de kleinste van de afstanden."},
            "arguments": _args_text("tune, known", {"en": "a tune and a list of known tunes",
                                                    "nl": "een melodie en een lijst van bekende melodieën"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give the distance "
                            "to the nearest known example?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie de afstand tot het "
                            "dichtstbijzijnde bekende voorbeeld?"},
            "almost": {"en": "Right for the cases the check shows first, in which the nearest known example comes "
                             "first. But `{call}` gives `{got}`, and it should give `{want}`. Does your function look "
                             "at every distance?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin het dichtstbijzijnde "
                             "bekende voorbeeld vooraan staat. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. "
                             "Kijkt je functie naar elke afstand?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which tune scores as new, but would sound "
                              "familiar to a listener?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke melodie scoort als nieuw, maar "
                              "klinkt een luisteraar bekend in de oren?"},
        },
    ),
    "creative": FunctionBox(
        name="creative",
        function="creative",
        start=_CR_START,
        solution=_CR,
        visible=_CR_VISIBLE,
        hidden=[([novelty(t, KNOWN) for t in OUTPUTS.values()], list(VALUE.values()), MIN_NOVEL, MIN_VALUE),
                ([2, 6], [9, 3], 2, 6), ([2, 2.5], [6, 6], 2, 6), ([], [], 2, 6), ([1.9, 2], [10, 5.9], 2, 6),
                ([7], [7], 7, 7)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=creative_picture,
        mistakes=[
            Mistake("either", wrong=_CR_EITHER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts an output that is "
                       "new or good. Does Boden ask for one of the two, or for both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt een output al mee als de "
                       "output nieuw of goed is. Vraagt Boden om een van de twee, of om allebei?"),
            Mistake("new", wrong=_CR_NEW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function looks only at the "
                       "novelty. Where does the value come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie kijkt alleen naar de "
                       "nieuwheid. Waar komt de waarde in je voorwaarde?"),
            Mistake("good", wrong=_CR_GOOD,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function looks only at the value. "
                       "Where does the novelty come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie kijkt alleen naar de waarde. "
                       "Waar komt de nieuwheid in je voorwaarde?"),
            Mistake("swapped", wrong=_CR_SWAPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares the novelty with "
                       "`min_value` and the value with `min_novel`. Which bar belongs to which score?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt de nieuwheid met "
                       "`min_value` en de waarde met `min_novel`. Welke drempel hoort bij welke score?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: output `i` is new enough and good enough.",
                      "nl": "Vervang de `...` door een voorwaarde: output `i` is nieuw genoeg en goed genoeg."},
            "arguments": _args_text("novel, value, min_novel, min_value",
                                    {"en": "two lists of scores and two bars", "nl": "twee lijsten van scores en twee "
                                                                                     "drempels"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you ask, for each output `i`, "
                            "for a novelty of at least `min_novel` and a value of at least `min_value`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraag je bij elke output `i` om een "
                            "nieuwheid van minstens `min_novel` en een waarde van minstens `min_value`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no output lies exactly at a bar. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. Does a score exactly at the bar "
                             "count as at least the bar?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen output precies op "
                             "een drempel ligt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Telt een score "
                             "precies op de drempel als minstens de drempel?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: is every output in the corner of new and good "
                              "really creative?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: is elke output in de hoek van nieuw en "
                              "goed echt creatief?"},
        },
    ),
}

# The lesson is done when these are correct. "kind" is the choice question at the end.
REQUIRED = ["novelty", "creative", "kind"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("novelty", _NV_START, "empty", None),
    ("novelty", "", "empty", None),
    ("novelty", _NV, "correct", None),
    ("novelty", _nv("sorted(distances)[0]"), "correct", None),
    ("novelty", _nv("min(distances) + 0"), "correct", None),
    ("novelty", _NV_FAR, "wrong", "farthest"),
    ("novelty", _nv("sorted(distances)[-1]"), "wrong", "farthest"),
    ("novelty", _NV_MEAN, "wrong", "mean"),
    ("novelty", _nv("sum(distances) / len(known)"), "wrong", "mean"),
    ("novelty", _NV_TOTAL, "wrong", "total"),
    ("novelty", _nv("sum(distances) + 0"), "wrong", "total"),
    ("novelty", _NV_FIRST, "almost", None),
    ("novelty", _nv("distances[0] + 0"), "almost", None),
    ("novelty", _nv("distances[-1]"), "wrong", None),
    ("novelty", _nv("min(distances"), "error", None),
    ("novelty", _NV.replace("def novelty(tune, known):", "def novelty(tune):"), "error", "arguments"),
    ("novelty", _NV.replace("    return min(distances)", "    if distances == -1:\n        return min(distances)"),
     "wrong", "unreached"),
    ("novelty", _NV.replace("    return min(distances)", "    found = min(distances)"), "wrong", "no-return"),
    ("novelty", _NV.replace("    return min(distances)", "    print(min(distances))"), "wrong", "prints"),
    ("novelty", _NV.replace("    return min(distances)", "    more = ...\n    return min(distances)"), "wrong",
     "dots-left"),
    ("novelty", "x = 1\n", "wrong", "no-function"),
    ("creative", _CR_START, "empty", None),
    ("creative", "", "empty", None),
    ("creative", _CR, "correct", None),
    ("creative", _cr("value[i] >= min_value and novel[i] >= min_novel"), "correct", None),
    ("creative", _cr("min_novel <= novel[i] and min_value <= value[i]"), "correct", None),
    ("creative", _cr("not (novel[i] < min_novel or value[i] < min_value)"), "correct", None),
    ("creative", _CR_EITHER, "wrong", "either"),
    ("creative", _cr("value[i] >= min_value or novel[i] >= min_novel"), "wrong", "either"),
    ("creative", _CR_NEW, "wrong", "new"),
    ("creative", _cr("min_novel <= novel[i]"), "wrong", "new"),
    ("creative", _CR_GOOD, "wrong", "good"),
    ("creative", _cr("min_value <= value[i]"), "wrong", "good"),
    ("creative", _CR_SWAPPED, "wrong", "swapped"),
    ("creative", _cr("value[i] >= min_novel and novel[i] >= min_value"), "wrong", "swapped"),
    ("creative", _CR_STRICT, "almost", None),
    ("creative", _cr("novel[i] > min_novel and value[i] > min_value"), "almost", None),
    ("creative", _cr("novel[i] < min_novel and value[i] < min_value"), "wrong", None),
    ("creative", _cr("novel[i] >= min_novel and"), "error", None),
    ("creative", _CR.replace("def creative(novel, value, min_novel, min_value):", "def creative(novel, value):"),
     "error", "arguments"),
    ("creative", _CR.replace("    return [", "    if novel == -1:\n        return ["), "wrong", "unreached"),
    ("creative", _CR.replace("    return [", "    found = ["), "wrong", "no-return"),
    ("creative", _CR.replace("    return [", "    print([").replace("]\n", "])\n"), "wrong", "prints"),
    ("creative", _CR.replace("    return [", "    more = ...\n    return ["), "wrong", "dots-left"),
    ("creative", "x = 1\n", "wrong", "no-function"),
]
