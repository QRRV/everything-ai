# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson neuro-first-neurons: fires is a neuron of McCulloch and Pitts, which fires when enough of its
excitatory inputs are on and none of its inhibitory inputs, and train lets a weight grow with the rule of Hebb.

Sources, read for this lesson:
- W. S. McCulloch and W. Pitts, "A logical calculus of the ideas immanent in nervous activity", Bulletin of
  Mathematical Biophysics 5 (1943) 115-133 (an OCR copy on jontallen.ece.illinois.edu). Its physical assumptions
  include: "The activity of the neuron is an 'all-or-none' process."; "A certain fixed number of synapses must be
  excited within the period of latent addition"; "The activity of any inhibitory synapse absolutely prevents
  excitation of the neuron at that time."; "The structure of the net does not change with time." The abstract:
  "neural events and the relations among them can be treated by means of propositional logic", and "for any logical
  expression satisfying certain conditions, one can find a net behaving in the fashion it describes". Nets furnished
  with a tape "can compute only such numbers as can a Turing machine".
- English Wikipedia, "A Logical Calculus of the Ideas Immanent in Nervous Activity": "By 'absolute inhibition' they
  meant that if any negative synapse fires, then the neuron will not fire."; "In 1938, at age 15, Pitts ran away from
  home in Detroit". A course chapter on the McCulloch-Pitts neuron (bnaskrecki.faculty.wmi.amu.edu.pl): McCulloch
  (1898-1969) "was a Yale-trained physician and neurophysiologist", Pitts (1923-1969) "a self-taught teenage
  logician"; suitably arranged networks "could compute any Boolean function on binary inputs".
- D. O. Hebb, The Organization of Behavior (Wiley, New York, 1949), as quoted on OpenWetWare (BIO254: Wire Together)
  and the MIT slides of course 9.54 (class 11, 2014): "When an axon of cell A is near enough to excite a cell B and
  repeatedly or persistently takes part in firing it, some growth process or metabolic change takes place in one or
  both cells such that A's efficiency, as one of the cells firing B, is increased." historyofinformation.com: "In 1949
  Canadian psychologist Donald O. Hebb" published the book, subtitled "A Neuropsychological Theory".
- Language Log (M. Liberman, 2016): "In a sense, then, cells that fire together wire together.", from an article by
  Carla Shatz in Scientific American of September 1992; a similar phrase, "neurons wire together if they fire
  together", in a paper by Löwel and Singer in Science in January 1992. Not Hebb's own words.
- The rule as a formula: the MIT slides, "Hebb rule: Δw = α x v"; the bnaskrecki chapter on Oja's rule, w' = w + η y x.
- English Wikipedia, "Oja's rule": "Hebb's rule has synaptic weights approaching infinity with a positive learning
  rate."; Oja's rule, E. Oja, "Simplified neuron model as a principal component analyzer", Journal of Mathematical
  Biology 15 (1982) 267-273, "through multiplicative normalization, solves all stability problems", and "one extracts
  the first principal component".
- OpenWetWare (BIO254: Wire Together): "Following the theories of Cajal and Hebb, Bliss and Lomo (1973) demonstrated
  that repeated stimulation" of cells in the hippocampus of a rabbit made the connections stronger: long-term
  potentiation (Journal of Physiology 232, 331-356).

The neuron of Exercise 1 counts its inputs as McCulloch and Pitts did, with every excitatory input worth 1 and an
inhibitory input that blocks at once; the cells of Exercise 2 are made up. Every value a learner's code gives back is
shown through html.escape."""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "neuro-first-neurons"
LANGS = ("en", "nl")


# ======== the course's numbers ============================================================================================

# Exercise 1: a neuron of McCulloch and Pitts; every input is 0 or 1, every excitatory input that is on counts 1, and a
# single inhibitory input that is on stops the neuron at once
PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]   # the inputs a and b of the tables in the picture of Exercise 1


def fires(excite, inhibit, threshold):
    """1 when no inhibitory input is on and at least threshold excitatory inputs are on, else 0."""
    if 1 in inhibit:
        return 0
    if sum(excite) >= threshold:
        return 1
    return 0


def gates(fn=None) -> dict:
    """The four tables of the picture: and, or, not and 'a and not b', each with the outputs of fn."""
    fn = fn or fires
    return {
        "and": [fn([a, b], [], 2) for a, b in PAIRS],
        "or": [fn([a, b], [], 1) for a, b in PAIRS],
        "not": [fn([], [a], 0) for a in (0, 1)],
        "andnot": [fn([a], [b], 1) for a, b in PAIRS],
    }


# Exercise 2: the rule of Hebb; three made-up cells over 20 moments: cell A fires together with the cell C it feeds,
# cell B fires at other moments
RATE = 0.25     # how much a weight grows when both cells fire at once
CELL_A = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1]
CELL_B = [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0]
CELL_C = list(CELL_A)


def train(pairs, weight, rate):
    """The weight after the pairs (pre, post) of activity: each pair adds rate times pre times post."""
    for pre, post in pairs:
        weight = weight + rate * pre * post
    return weight


def growth(cell, fn=None) -> list:
    """The weight from cell to cell C after 0, 1, ... 20 moments, starting at 0, with fn as the rule."""
    fn = fn or train
    pairs = list(zip(cell, CELL_C))
    return [fn(pairs[:k], 0, RATE) for k in range(len(pairs) + 1)]


def numbers() -> dict:
    """The numbers the text and the tests use."""
    gate = []
    for a in (0, 1):
        for b in (0, 1):
            gate.append((a, b, a + b >= 2))
    return {
        "gate": gate,
        "gates": gates(),
        "a_end": growth(CELL_A)[-1],
        "b_end": growth(CELL_B)[-1],
        "together": sum(a * c for a, c in zip(CELL_A, CELL_C)),
        "b_together": sum(b * c for b, c in zip(CELL_B, CELL_C)),
        "year": train([(1, 1)] * 1000, 0, RATE),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:520px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "panels": ["a neuron of logic", "and, or", "fire together"],
        "unit": "≥ 2",
        "inputs": ["a", "b", "stop"],
        "out": "out",
        "head": ["a", "b", "≥ 2", "≥ 1"],
        "cells": ["A", "B"],
        "when": ["before", "after"],
        "alt": "Three small figures. A neuron of logic: two inputs, a and b, run into a circle marked at least 2, a "
               "third input, stop, ends in a short bar against the circle, and an arrow leaves the circle as the "
               "output. And, or: a table of the four pairs of a and b; with the limit 2 the neuron gives 1 only for 1 "
               "and 1, and with the limit 1 it gives 1 for every pair with a 1 in it. Fire together: two rows of "
               "spikes, for cell A and cell B, with their spikes at the same moments; below them, the connection from "
               "A to B is thin before and thick after.",
    },
    "nl": {
        "panels": ["een logisch neuron", "EN, OF", "samen vuren"],
        "unit": "≥ 2",
        "inputs": ["a", "b", "stop"],
        "out": "uit",
        "head": ["a", "b", "≥ 2", "≥ 1"],
        "cells": ["A", "B"],
        "when": ["eerst", "later"],
        "alt": "Drie kleine figuren. Een logisch neuron: twee inputs, a en b, lopen naar een cirkel met minstens 2 "
               "erin, een derde input, stop, eindigt in een kort streepje tegen de cirkel, en een pijl verlaat de "
               "cirkel als output. EN, OF: een tabel met de vier paren van a en b; met de grens 2 geeft het neuron "
               "alleen 1 bij 1 en 1, en met de grens 1 geeft het 1 bij elk paar met een 1 erin. Samen vuren: twee "
               "rijen spikes, voor cel A en cel B, met de spikes op dezelfde momenten; daaronder is de verbinding van "
               "A naar B eerst dun en later dik.",
    },
}

_TOGETHER = [10, 34, 46, 70, 82]   # the moments both cells of the third panel fire, in panel units


def _arrow_right(x1: float, x2: float, y: float, width: float = 1.1) -> str:
    """A horizontal arrow in ink from x1 to x2, with its head at x2."""
    head = f"{x2 - 4:.1f},{y - 3:.1f} {x2 - 4:.1f},{y + 3:.1f} {x2:.1f},{y:.1f}"
    return _line(x1, y, x2 - 4, y, "var(--ea-ink-2)", width) + f'<polygon points="{head}" style="fill:var(--ea-ink-2)"/>'


def idea_picture(lang: str) -> str:
    """Three panels in ink: a neuron of McCulloch and Pitts with two inputs and a stop, its table for the limits 2 and
    1, and two cells that fire together and whose connection grows."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = []
    for i, name in enumerate(w["panels"]):
        x0 = 4 + i * 108
        parts.append(_rect(x0, 6, 102, 80, "none", "var(--ea-line)", rx=4))
        parts.append(_t(x0 + 51, 97, name, 7.5, 600, ink2, "middle"))
    # a neuron of logic: two inputs, a stop and an output
    x0 = 4
    cx, cy = x0 + 56, 44
    parts.append(_t(x0 + 8, 26.5, w["inputs"][0], 7, 400, ink2))
    parts.append(_line(x0 + 16, 24, cx - 9, cy - 6, ink2, 1.1))
    parts.append(_t(x0 + 8, 46.5, w["inputs"][1], 7, 400, ink2))
    parts.append(_line(x0 + 16, cy, cx - 11, cy, ink2, 1.1))
    parts.append(_t(x0 + 8, 70, w["inputs"][2], 7, 400, ink2))
    parts.append(_line(x0 + 26, 68, cx - 9, cy + 7, ink2, 1.1))
    parts.append(_line(cx - 12, cy + 4, cx - 6, cy + 10, ink, 1.6))
    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" style="fill:var(--ea-page);stroke:{ink};stroke-width:1.2"/>')
    parts.append(_t(cx, cy + 2.5, w["unit"], 7, 600, ink, "middle"))
    parts.append(_arrow_right(cx + 11, x0 + 96, cy))
    parts.append(_t(x0 + 94, cy - 5, w["out"], 7, 400, ink2, "end"))
    # and, or: the table for the limits 2 and 1
    x0 = 112
    cols = [x0 + 16, x0 + 34, x0 + 58, x0 + 84]
    for x, label in zip(cols, w["head"]):
        parts.append(_t(x, 18, label, 7, 600, ink2, "middle"))
    parts.append(_line(x0 + 8, 22, x0 + 94, 22, "var(--ea-line)", 0.8))
    for k, (a, b) in enumerate(PAIRS):
        y = 34 + k * 13
        for x, value in zip(cols, (a, b, int(a + b >= 2), int(a + b >= 1))):
            parts.append(_t(x, y, str(value), 7, 400, ink, "middle", _MONO))
    # fire together: two rows of spikes at the same moments, and a connection that grows
    x0 = 220
    for k, label in enumerate(w["cells"]):
        base = 26 + k * 18
        parts.append(_t(x0 + 6, base - 2, label, 7, 600, ink2))
        parts.append(_line(x0 + 14, base, x0 + 96, base, ink3, 0.9))
        for t in _TOGETHER:
            parts.append(_line(x0 + 10 + t, base, x0 + 10 + t, base - 11, ink, 1.3))
    for k, (label, width) in enumerate(zip(w["when"], (0.8, 3.0))):
        y = 62 + k * 12
        parts.append(_t(x0 + 6, y + 2.5, label, 6.5, 400, ink2))
        parts.append(_t(x0 + 36, y + 2.5, "A", 6.5, 600, ink2, "middle"))
        parts.append(_arrow_right(x0 + 41, x0 + 82, y, width))
        parts.append(_t(x0 + 88, y + 2.5, "B", 6.5, 600, ink2, "middle"))
    return _svg(102, w["alt"], parts)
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


YOURS_TEXT = {
    "en": {
        "fires": {
            "title": "Your fires() as four pieces of logic",
            "intro": "Four tables, each made with your `fires`: `fires([a, b], [], 2)`, `fires([a, b], [], 1)`, "
                     "`fires([], [a], 0)` and `fires([a], [b], 1)`. Where your output differs, a dashed box shows the "
                     "course's.",
            "none": "Once your `fires` gives back 0 or 1 for every row, the tables appear here.",
            "right": "Right: one kind of neuron, and only the limit and the inputs differ between the four tables. "
                     "Which limit turns the neuron into an and, and which into an or?",
            "off": "Some outputs differ from the course's, which the dashed boxes show. Does your neuron fire exactly "
                   "when at least `threshold` excitatory inputs are on?",
        },
        "train": {
            "title": "Your train() over 20 moments",
            "intro": "Three made-up cells over 20 moments, each tick a spike. A feeds C and fires together with it; B "
                     "feeds C too, but fires at other moments. Below, the weights from A to C and from B to C, after "
                     "each moment, as your `train` gives them, with a `rate` of 0.25.",
            "none": "Once your `train` gives back a number for every moment, the weights appear here.",
            "right": "Right: the weight from A grows by 0.25 at each of the 10 moments A and C fire together, up to "
                     "2.5, and the weight from B stays at 0. Would the weight from A ever stop growing?",
            "off": "Your weights, the solid lines, differ from the course's, the dashed lines. Does your rule add "
                   "something only when `pre` and `post` both fire?",
        },
        "tables": ["a and b", "a or b", "not a", "a and not b"],
        "heads": [["a", "b", "out"], ["a", "b", "out"], ["a", "out"], ["a", "b", "out"]],
        "stop": "stop",
        "weight": "weight",
        "moment": "moment",
        "lines": ["A to C", "B to C"],
        "alt_fires": "the outputs of your fires in the four tables: {values}",
        "alt_train": "the weights from A to C and from B to C your train gives, moment by moment: {values}",
    },
    "nl": {
        "fires": {
            "title": "Je fires() als vier stukjes logica",
            "intro": "Vier tabellen, elk gemaakt met je `fires`: `fires([a, b], [], 2)`, `fires([a, b], [], 1)`, "
                     "`fires([], [a], 0)` en `fires([a], [b], 1)`. Een gestippeld kader laat de output van de course "
                     "zien, overal waar je output afwijkt.",
            "none": "Zodra je `fires` voor elke rij 0 of 1 teruggeeft, verschijnen hier de tabellen.",
            "right": "Goed: één soort neuron, en tussen de vier tabellen verschillen alleen de grens en de inputs. "
                     "Welke grens maakt van het neuron een EN, en welke een OF?",
            "off": "Sommige outputs wijken af van de course; de gestippelde kaders laten de output van de course "
                   "zien. Vuurt je neuron precies als minstens `threshold` prikkelende inputs aanstaan?",
        },
        "train": {
            "title": "Je train() over 20 momenten",
            "intro": "Drie verzonnen cellen over 20 momenten, elk streepje een spike. A voedt C en vuurt samen met "
                     "C; B voedt C ook, maar vuurt op andere momenten. Daaronder de weights van A naar C en van B "
                     "naar C, na elk moment, uitgerekend met je `train` en een `rate` van 0,25.",
            "none": "Zodra je `train` voor elk moment een getal teruggeeft, verschijnen hier de weights.",
            "right": "Goed: de weight van A groeit met 0,25 op elk van de 10 momenten waarop A en C samen vuren, tot "
                     "2,5, en de weight van B blijft 0. Houdt de weight van A ooit op met groeien?",
            "off": "Je weights, de doorgetrokken lijnen, wijken af van de course, de gestippelde lijnen. Telt je "
                   "regel er alleen iets bij op als `pre` en `post` allebei vuren?",
        },
        "tables": ["a en b", "a of b", "niet a", "a en niet b"],
        "heads": [["a", "b", "uit"], ["a", "b", "uit"], ["a", "uit"], ["a", "b", "uit"]],
        "stop": "stop",
        "weight": "weight",
        "moment": "moment",
        "lines": ["A naar C", "B naar C"],
        "alt_fires": "de outputs van je fires in de vier tabellen: {values}",
        "alt_train": "moment na moment de weights van A naar C en van B naar C, uitgerekend met je train: {values}",
    },
}


def _number_ok(value) -> bool:
    return type(value) in (int, float) and math.isfinite(value)


def _close(a: float, b: float) -> bool:
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


_TABLE_X = [4.0, 86.0, 168.0, 236.0]    # the left edge of each table in the picture of Exercise 1


def fires_svg(got: dict, lang: str) -> tuple:
    """The four tables with the learner's outputs; a dashed box with the course's output where it differs; True when
    an output differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2, line = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)", "var(--ea-line)"
    course = gates()
    parts = []
    off = False
    for k, key in enumerate(("and", "or", "not", "andnot")):
        x0 = _TABLE_X[k]
        heads = words_["heads"][k]
        cols = [x0 + 10 + 18 * i for i in range(len(heads))]
        parts.append(_t(x0 + 2, 12, words_["tables"][k], 7, 600, ink2))
        for x, label in zip(cols, heads):
            parts.append(_t(x, 26, label, 6.5, 400, ink2, "middle"))
        if key in ("not", "andnot"):
            parts.append(_t(cols[0 if key == "not" else 1], 34, words_["stop"], 5.5, 400, ink2, "middle"))
        parts.append(_line(x0 + 2, 37, cols[-1] + 16, 37, line, 0.8))
        rows = [(a,) for a in (0, 1)] if key == "not" else PAIRS
        for r, inputs in enumerate(rows):
            y = 49 + r * 13
            for x, value in zip(cols, inputs):
                parts.append(_t(x, y, str(value), 7, 400, "var(--ea-ink)", "middle", _MONO))
            value, want = got[key][r], course[key][r]
            wrong = value != want
            off = off or wrong
            parts.append(_t(cols[-1], y, str(value), 7, 600, loss if wrong else pred, "middle", _MONO))
            if wrong:
                parts.append(_rect(cols[-1] + 6, y - 8, 10, 10, "none", "var(--ea-ink-3)", "2 1.5", 1))
                parts.append(_t(cols[-1] + 11, y, str(want), 6.5, 400, ink2, "middle", _MONO))
    values = "; ".join(f"{name}: {', '.join(str(v) for v in got[key])}"
                       for name, key in zip(words_["tables"], ("and", "or", "not", "andnot")))
    return _svg(104, words_["alt_fires"].format(values=values), parts), off


_MX0, _MX1 = 34.0, 300.0    # the axis of the moments in the picture of Exercise 2


def _mx(moment: float) -> float:
    return _MX0 + moment / len(CELL_A) * (_MX1 - _MX0)


def train_svg(got: list, lang: str) -> tuple:
    """The spikes of the three cells, and below them the learner's weights from A and from B to C, the course's dashed
    where they differ; True when a weight differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-line)")
    parts = []
    for k, (label, cell) in enumerate(zip("ABC", (CELL_A, CELL_B, CELL_C))):
        base = 16 + k * 14
        parts.append(_t(_MX0 - 8, base - 1, label, 7, 600, ink2, "end"))
        parts.append(_line(_MX0, base, _MX1, base, ink3, 0.8))
        for m, spike in enumerate(cell):
            if spike:
                x = (_mx(m) + _mx(m + 1)) / 2
                parts.append(_line(x, base, x, base - 9, ink, 1.3))
    course = [growth(CELL_A), growth(CELL_B)]
    off = any(not _close(a, b) for mine, want in zip(got, course) for a, b in zip(mine, want))
    top_w = max(3.0, max(max(v) for v in got + course))
    low_w = min(0.0, min(min(v) for v in got + course))
    top, height = 66.0, 64.0
    base = top + height

    def wy(value: float) -> float:
        return top + (top_w - value) / (top_w - low_w) * height

    parts.append(_t(4, top - 6, words_["weight"], 6.5, 600, ink2))
    step = 1 if top_w <= 6 else math.ceil(top_w / 5)
    for value in sorted({low_w} | set(range(0, math.floor(top_w) + 1, step))):
        parts.append(_line(_MX0, wy(value), _MX1, wy(value), line, 0.8))
        parts.append(_t(_MX0 - 4, wy(value) + 2.5, f"{value:g}", 6.5, 400, ink2, "end"))
    for m in range(0, len(CELL_A) + 1, 5):
        parts.append(_t(_mx(m), base + 10, str(m), 6.5, 400, ink2, "middle"))
    parts.append(_t((_MX0 + _MX1) / 2, base + 20, words_["moment"], 6.5, 400, ink2, "middle"))
    stroke = loss if off else pred
    for k, (mine, want) in enumerate(zip(got, course)):
        if off:
            coords = " ".join(f"{_mx(m):.1f},{wy(v):.1f}" for m, v in enumerate(want))
            parts.append(f'<polyline points="{coords}" style="fill:none;stroke:{ink2};stroke-width:1.1;'
                         f'stroke-dasharray:3 2"/>')
        coords = " ".join(f"{_mx(m):.1f},{wy(v):.1f}" for m, v in enumerate(mine))
        parts.append(f'<polyline points="{coords}" style="fill:none;stroke:{stroke};stroke-width:1.5"/>')
        parts.append(_t(_MX1 + 3, wy(mine[-1]) + 2.5 + (4 if k and _close(mine[-1], got[0][-1]) else 0),
                        words_["lines"][k], 6.5, 600, stroke))
    values = "; ".join(f"{name}: {', '.join(f'{v:g}' for v in mine)}" for name, mine in zip(words_["lines"], got))
    return _svg(base + 25, words_["alt_train"].format(values=values), parts), off


def fires_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["fires"]
    fn = _fn(seen)

    def checked(excite, inhibit, threshold):
        value = fn(excite, inhibit, threshold)
        if type(value) is not int or value not in (0, 1):
            raise ValueError("not 0 or 1")
        return value

    def run_():
        return gates(checked)

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = fires_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def train_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["train"]
    fn = _fn(seen)

    def checked(pairs, weight, rate):
        value = fn(pairs, weight, rate)
        if not _number_ok(value):
            raise ValueError("not a number")
        return value

    def run_():
        return [growth(CELL_A, checked), growth(CELL_B, checked)]

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = train_svg(got, lang)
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

# exercise 1: fires
_F_HEAD = ("def fires(excite, inhibit, threshold):\n"
           "    if 1 in inhibit:\n"
           "        return 0\n")
_F_END = ("        return 1\n"
          "    return 0\n")


def _fg(fill: str) -> str:
    return _F_HEAD + f"    if {fill}:\n" + _F_END


_F_START = _fg("...")
_F = _fg("sum(excite) >= threshold")
_F_STRICT = _fg("sum(excite) > threshold")
_F_COUNT = _fg("len(excite) >= threshold")
_F_BELOW = _fg("sum(excite) < threshold")
_F_EXACT = _fg("sum(excite) == threshold")

# exercise 2: train
_T_HEAD = ("def train(pairs, weight, rate):\n"
           "    for pre, post in pairs:\n")
_T_END = "    return weight\n"


def _tg(fill: str) -> str:
    return _T_HEAD + f"        weight = weight + {fill}\n" + _T_END


_T_START = _tg("...")
_T = _tg("rate * pre * post")
_T_PRE = _tg("rate * pre")
_T_POST = _tg("rate * post")
_T_SUM = _tg("rate * (pre + post)")
_T_BOTH = _tg("rate * (pre and post)")

EXERCISES = {
    "fires": FunctionBox(
        name="fires",
        function="fires",
        start=_F_START,
        solution=_F,
        visible=[([1, 1], [], 2), ([1, 0], [], 2), ([1, 0], [0], 1)],
        hidden=[([1, 1], [], 1), ([0, 0], [], 1), ([1, 1], [1], 2), ([], [1], 0), ([], [0], 0), ([1, 1, 1], [], 2),
                ([1, 0, 1], [0, 0], 2), ([], [], 1), ([1], [], 1), ([0, 1], [0], 1), ([0, 0, 1, 1, 1], [], 3)],
        python_values=True,
        first=[_DOTS],
        picture=fires_picture,
        mistakes=[
            Mistake("strict", wrong=_F_STRICT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your neuron fires only when more inputs are on than `threshold`, so with exactly enough, it stays silent. Should a neuron that just reaches its limit fire?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je neuron vuurt alleen als er meer inputs aanstaan dan `threshold`, dus blijft het stil met precies genoeg. Hoort een neuron dat de grens net haalt te vuren?"),
            Mistake("count", wrong=_F_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `len(excite)` counts every input, even the ones that are off. Which function adds up the inputs that are on?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `len(excite)` telt elke input, ook de inputs die uit staan. Welke functie telt alleen de enen in `excite` bij elkaar op?"),
            Mistake("below", wrong=_F_BELOW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your neuron fires while too few inputs are on, and stays silent when there are enough. Which way round should the test be?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je neuron vuurt terwijl er te weinig inputs aanstaan, en blijft stil als er genoeg zijn. Hoe hoort de test om te staan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for firing: `excite` holds the excitatory inputs, each 0 or 1, and `threshold` is how many of them must be on.",
                      "nl": "Vervang de `...` door de test voor vuren: `excite` bevat de prikkelende inputs, elk 0 of 1, en `threshold` is hoeveel ervan moeten aanstaan."},
            "arguments": {"en": "The check calls `{call}`, with two lists and a limit, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(excite, inhibit, threshold)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten en een grens, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(excite, inhibit, threshold)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your test true exactly when at least `threshold` of the inputs in `excite` are on?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je test precies waar als minstens `threshold` van de inputs in `excite` aanstaan?"},
            "almost": {"en": "Right for the cases the check shows first, where never more inputs are on than the limit asks for. But `{call}` gives `{got}`, and it should give `{want}`: here, more inputs are on than needed. Should a neuron with more than enough inputs fire?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar er nooit meer inputs aanstaan dan de grens vraagt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier staan er meer inputs aan dan nodig. Hoort een neuron met meer dan genoeg inputs te vuren?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return 0`, and does it still give back 1 when the test is true?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return 0`, en geeft de functie nog 1 terug als de test waar is?"},
            "correct": {"en": "Right in all {n} cases. In the picture: the same neuron gives four pieces of logic. Which limit makes it an and?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hetzelfde neuron geeft vier stukjes logica. Welke grens maakt er een EN van?"},
        },
    ),
    "train": FunctionBox(
        name="train",
        function="train",
        start=_T_START,
        solution=_T,
        visible=[([(1, 1), (1, 1), (1, 1)], 0, 0.5), ([(1, 0), (0, 1), (0, 1), (1, 1)], 0, 0.5),
                 ([(0, 0), (1, 1)], 2, 0.5)],
        hidden=[([(0.5, 0.5)], 0, 1), ([], 1, 0.5), ([(1, 1)] * 4, 0, 0.25), ([(2, 1)], 0, 0.5), ([(1, 1)], 0, 0),
                ([(0, 1), (1, 0)], 3, 0.5), ([(1, 0.5), (0.5, 1)], 0, 0.5), ([(1, 0)], 0, 0.5),
                ([(0.5, 0.25), (1, 1)], 1, 2)],
        python_values=True,
        first=[_DOTS],
        picture=train_picture,
        mistakes=[
            Mistake("pre", wrong=_T_PRE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your weight grows whenever the sending cell fires, even when the receiving cell stays silent. When should the synapse grow, according to Hebb?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je weight groeit zodra de zendende cel vuurt, ook als de ontvangende cel stil blijft. Wanneer hoort de synaps volgens Hebb te groeien?"),
            Mistake("post", wrong=_T_POST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your weight grows whenever the receiving cell fires, even when the sending cell stays silent. When should the synapse grow, according to Hebb?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je weight groeit zodra de ontvangende cel vuurt, ook als de zendende cel stil blijft. Wanneer hoort de synaps volgens Hebb te groeien?"),
            Mistake("sum", wrong=_T_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `pre + post`, the weight grows when only one of the two cells fires, too. Which arithmetic on `pre` and `post` gives 0 as soon as one of them is 0?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `pre + post` groeit de weight ook als alleen één van de twee cellen vuurt. Welke rekensom met `pre` en `post` geeft 0 zodra een van beide 0 is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how much the weight grows at one moment: `pre` and `post` are the activity of the cells before and after the synapse, and `rate` sets how fast it learns.",
                      "nl": "Vervang de `...` door hoeveel de weight op één moment groeit: `pre` en `post` zijn de activiteit van de zendende en de ontvangende cel, en `rate` bepaalt hoe snel er geleerd wordt."},
            "arguments": {"en": "The check calls `{call}`, with a list of pairs, a weight and a rate, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(pairs, weight, rate)`?",
                          "nl": "De check roept `{call}` aan, met een lijst paren, een weight en een rate, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(pairs, weight, rate)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your line add `rate` times the activity of both cells, so that nothing is added when one of them is 0?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je regel `rate` keer de activiteit van beide cellen erbij op, zodat er niets bij komt als een van beide 0 is?"},
            "almost": {"en": "Right for the cases the check shows first, where each cell is either silent, 0, or fires fully, 1. But `{call}` gives `{got}`, and it should give `{want}`: here, a cell fires at half its rate, 0.5. Does your line grow the weight by an amount that follows how strongly both cells fire?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar elke cel stil is, 0, of volop vuurt, 1. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier vuurt een cel op de helft, 0,5. Laat je regel de weight groeien met een bedrag dat meegaat met hoe sterk beide cellen vuren?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return weight`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return weight`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which weight grows, and does it ever stop?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke weight groeit er, en houdt dat groeien ooit op?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["fires", "train", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("fires", _F_START, "empty", None),
    ("fires", "", "empty", None),
    ("fires", _F, "correct", None),
    ("fires", _fg("threshold <= sum(excite)"), "correct", None),
    ("fires", _fg("sum(excite) > threshold - 1"), "correct", None),
    ("fires", _F_STRICT, "wrong", "strict"),
    ("fires", _F_COUNT, "wrong", "count"),
    ("fires", _F_BELOW, "wrong", "below"),
    ("fires", _fg("threshold > sum(excite)"), "wrong", "below"),
    ("fires", _F_EXACT, "almost", None),
    ("fires", _fg("sum(excite) >= 2"), "wrong", None),
    ("fires", _fg("sum(excit) >= threshold"), "error", None),
    ("fires", _F.replace("def fires(excite, inhibit, threshold):", "def fires(excite, threshold):"), "error", "arguments"),
    ("fires", _F_HEAD + "    if sum(excite) >= threshold:\n        return 1\n    if threshold > 50:\n        return 0\n",
     "wrong", "unreached"),
    ("fires", _F.replace("return", "answer ="), "wrong", "no-return"),
    ("fires", _F.replace("return 0", "print(0)").replace("return 1", "print(1)"), "wrong", "prints"),
    ("fires", _F.replace(_F_HEAD, _F_HEAD + "    extra = ...\n"), "wrong", "dots-left"),
    ("fires", "x = 1\n", "wrong", "no-function"),
    ("train", _T_START, "empty", None),
    ("train", "", "empty", None),
    ("train", _T, "correct", None),
    ("train", _tg("pre * post * rate"), "correct", None),
    ("train", _T_PRE, "wrong", "pre"),
    ("train", _T_POST, "wrong", "post"),
    ("train", _T_SUM, "wrong", "sum"),
    ("train", _T_BOTH, "almost", None),
    ("train", _tg("rate * min(pre, post)"), "almost", None),
    ("train", _tg("pre * post"), "wrong", None),
    ("train", _tg("rate * pre * pots"), "error", None),
    ("train", _T.replace("def train(pairs, weight, rate):", "def train(pairs, weight):"), "error", "arguments"),
    ("train", _T.replace("    return weight\n", "    if rate > 50:\n        return weight\n"), "wrong", "unreached"),
    ("train", _T.replace("    return weight\n", "    answer = weight\n"), "wrong", "no-return"),
    ("train", _T.replace("    return weight\n", "    print(weight)\n"), "wrong", "prints"),
    ("train", _T.replace(_T_HEAD, _T_HEAD + "        extra = ...\n"), "wrong", "dots-left"),
    ("train", "x = 1\n", "wrong", "no-function"),
]
