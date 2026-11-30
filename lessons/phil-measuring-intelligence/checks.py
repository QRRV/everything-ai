# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-measuring-intelligence: Chollet's view (2019) that intelligence is skill-acquisition
efficiency, not skill, since skill can be bought with priors or with experience; ARC, the benchmark of grid puzzles
built on that view, its Core Knowledge priors, and its scores over the years for ARC-AGI-1, ARC-AGI-2 and ARC-AGI-3.
The course gives a task in the style of ARC, made by the course: three demonstrations and two test inputs, where the
output is the grid without its frame. The learner writes solve, which takes the frame off any grid with a slice, and
exact, which counts an answer only when every cell and the size are right, with a boolean mask. The pictures show the
learner's solve on every input of the task next to the expected output, and the learner's exact on four answers to a
test input. And a choice: two systems with the same score and very different experience.

Sources, read on 30 November 2026. F. Chollet, "On the Measure of Intelligence", arXiv 1911.01547, v1 5 November 2019,
v2 25 November 2019: "The intelligence of a system is a measure of its skill-acquisition efficiency over a scope of
tasks, with respect to priors, experience, and generalization difficulty."; "It is distinct from skill itself: skill is
merely the output of the process of intelligence."; "We argue that solely measuring skill at any given task falls short
of measuring intelligence, because skill is heavily modulated by prior knowledge and experience: unlimited priors or
unlimited training data allow experimenters to “buy” arbitrary levels of skills for a system, in a way that masks the
system’s own generalization power."; "It should not be possible to “buy” performance on the benchmark by sampling
unlimited training data."; ARC priors "a. Objectness priors", "b. Goal-directedness prior", "c. Numbers and Counting
priors", "d. Basic Geometry and Topology priors"; "ARC seeks to control for its own assumptions by explicitly listing
the priors it assumes, and by avoiding reliance on any information that isn’t part of these priors (e.g. acquired
knowledge such as language)."; "The ARC priors are designed to be as close as possible to Core
Knowledge priors, so as to provide a fair ground for comparing human intelligence and artificial intelligence [...]";
"All quantities featured in ARC are smaller than approximately 10."; "The training set
features 400 tasks, while the evaluation set features 600 tasks. The evaluation set is further split into a public
evaluation set (400 tasks) and a private evaluation set (200 tasks)."; "Each task consists of a small number of
demonstration examples (3.3 on average)"; "There are 10 unique symbols (or colors). A grid can be any height or width
between 1x1 and 30x30, inclusive"; "For each test example in a task, the test-taker (either human or machine) is
allowed 3 trials"; "A typical human can solve most of the ARC evaluation set without any previous training."
F. Chollet, M. Knoop, G. Kamradt, B. Landers, "ARC Prize 2024: Technical Report", arXiv 2412.04604v2, January 2025:
"The test taker is allowed two attempts per test input."; "The first ARC-AGI competition ran on Kaggle in 2020 (9)
with a top score of 20%. Four years later, the top score had only increased to 33%."; "In the first Kaggle competition
(2020), no deep-learning based approach scored above 1%."; the ARChitects 53.5% on the private set; "MindsAI achieved
the highest score of 55.5% on the private evaluation set during the competition but chose not to open source their
solution, and was therefore ineligible for a prize."; a Grand Prize at 85%, "The Grand Prize was not claimed."
arcprize.org/history: "The winner, "icecuber," achieved a 20% success rate on the test set." F. Chollet, "OpenAI o3
Breakthrough High Score on ARC-AGI-Pub", arcprize.org, 20 December 2024: "OpenAI's new o3 system - trained on the
ARC-AGI-1 Public Training set - has scored a breakthrough 75.7% on the Semi-Private Evaluation set [...]. A
high-compute (172x) o3 configuration scored 87.5%."; "Passing ARC-AGI does not equate
to achieving AGI, and, as a matter of fact, I don't think o3 is AGI yet." G. Kamradt, "ARC-AGI-2 + ARC Prize 2025 is
Live!", arcprize.org, 24 March 2025: "Every ARC-AGI-2 task was solved by at least 2 humans in 2 attempts or less";
"Pure LLMs score 0% on ARC-AGI-2, and public AI reasoning systems achieve only single-digit percentage scores."; human
panel average 60%, o3-preview-low 4% (an estimate). Chollet, Knoop, Kamradt, Landers, Pinkard, "ARC-AGI-2: A New
Challenge for Frontier AI Reasoning Systems", arXiv 2505.11831v2: 407 participants. ARC Prize 2025 Technical Report,
arXiv 2601.10904v1, January 2026: NVARC 24.03% on the private set of ARC-AGI-2, Grand Prize unclaimed. "Announcing
ARC-AGI-3", arcprize.org, 25 March 2026: games with "no instructions, no rules, and no stated goals"; "Humans score
100%. Frontier AI scores 0.51%." "OpenAI's GPT-6 Astra on ARC-AGI-3", arcprize.org, 3 September 2026: GPT-6 Astra
scored 62.7% on the semi-private set of ARC-AGI-3 with ARC Prize's standard harness; "we are not claiming that it is
AGI." ARC Prize 2026 closed on 2 November 2026; its results are announced on 4 December 2026. Solim LeGris, W. K. Vong,
B. M. Lake, T. M. Gureckis, "H-ARC: A Robust Estimate of Human Performance on the Abstraction and Reasoning Corpus
Benchmark", arXiv 2409.01374, 2 September 2024: 1729 people, an average of 64.2% on the public evaluation set with
three attempts, and "790 out of the 800 tasks were solvable by at least one person in three attempts". The task, its
grids and the four answers are the course's own. Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-measuring-intelligence"
LANGS = ("en", "nl")

# ======== the task =======================================================================================================

# A task in the style of ARC, made by the course: a frame of 5s around a few cells; the output is what is inside the
# frame. The grids differ in size, so a rule that fits one size does not fit them all. 0 is an empty cell.
DEMOS = [
    [[5, 5, 5, 5, 5],
     [5, 1, 0, 2, 5],
     [5, 0, 3, 0, 5],
     [5, 5, 5, 5, 5]],
    [[5, 5, 5, 5, 5],
     [5, 2, 2, 0, 5],
     [5, 0, 1, 0, 5],
     [5, 3, 0, 3, 5],
     [5, 5, 5, 5, 5]],
    [[5, 5, 5, 5, 5, 5],
     [5, 4, 0, 0, 4, 5],
     [5, 5, 5, 5, 5, 5]],
]
TEST = [[5, 5, 5, 5],
        [5, 1, 2, 5],
        [5, 0, 3, 5],
        [5, 3, 0, 5],
        [5, 2, 1, 5],
        [5, 5, 5, 5]]
TEST_2 = [[5, 5, 5],
          [5, 7, 5],
          [5, 5, 5]]
INPUTS = DEMOS + [TEST, TEST_2]   # the five inputs of the picture of solve: three demonstrations, then two tests


def solve(grid):
    inside = grid[1:-1, 1:-1]
    return inside


def exact(answer, expected):
    if answer.shape != expected.shape:
        return False
    wrong = answer[answer != expected]
    return len(wrong) == 0


def expected(grid) -> np.ndarray:
    """The course's output for an input: the grid without its frame."""
    return solve(np.array(grid))


def answers() -> dict:
    """Four answers to the first test input, for the picture of exact: right, one cell off, the input as it is, and the
    frame taken off on one side only."""
    right = expected(TEST)
    off = right.copy()
    off[2, 0] = 0   # a 3 left empty
    return {"right": right, "off": off, "copy": np.array(TEST), "corner": np.array(TEST)[1:, 1:]}


def numbers() -> dict:
    return {"outputs": [expected(g).tolist() for g in INPUTS],
            "exact": {k: exact(a, expected(TEST)) for k, a in answers().items()},
            "sizes": [list(np.array(g).shape) for g in INPUTS]}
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




def _short(text_: str, n: int) -> str:
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


_CELL = 12.0
_MAX = 8   # a grid is drawn up to this many rows and columns


def _cells(x: float, y: float, grid, wrong=frozenset()) -> list:
    """A grid as cells: 0 an empty cell, 5 (the frame) a solid cell, any other value a pale cell with its number.
    The cells in `wrong` get a purple dashed edge. At most _MAX rows and columns; more is cut off."""
    parts = []
    for i, row in enumerate(grid[:_MAX]):
        for j, v in enumerate(row[:_MAX]):
            cx, cy = x + j * _CELL, y + i * _CELL
            if (i, j) in wrong:
                fill, stroke, dash = "var(--ea-page)", "var(--ea-loss)", "2 1"
            elif v == 0:
                fill, stroke, dash = "var(--ea-page)", "var(--ea-line)", ""
            elif v == 5:
                fill, stroke, dash = "var(--ea-ink-3)", "var(--ea-ink-3)", ""
            else:
                fill, stroke, dash = "var(--ea-data-wash)", "var(--ea-data)", ""
            parts.append(_rect(cx + 0.5, cy + 0.5, _CELL - 1, _CELL - 1, fill, stroke, dash, rx=1))
            if v not in (0, 5):
                color = "var(--ea-loss-text)" if (i, j) in wrong else "var(--ea-data-text)"
                parts.append(_t(cx + _CELL / 2, cy + 8.8, _short(_digits(v), 2), 7.5, 400, color, "middle"))
    return parts


def _digits(v) -> str:
    """A cell's value as short text: 3, not 3.0."""
    try:
        return str(int(v)) if float(v).is_integer() else f"{float(v):.2g}"
    except (TypeError, ValueError, OverflowError):
        return "?"


def _size(grid) -> tuple:
    """Width and height of a grid as drawn."""
    rows = min(len(grid), _MAX)
    cols = min(max((len(r) for r in grid), default=0), _MAX)
    return cols * _CELL, rows * _CELL


IDEA_TEXT = {
    "en": {
        "rows": ["example 1", "example 2", "example 3", "test"],
        "head": ["input", "output"],
        "unknown": "?",
        "alt": "A task in the style of ARC, made by the course. Three examples, each an input grid and its output: a frame of solid cells around a few numbered cells, and as output the cells inside the frame. Example 1 is 4 by 5, example 2 is 5 by 5 and example 3 is 3 by 6. Then a test input of 6 by 4 with a question mark where its output should be.",
    },
    "nl": {
        "rows": ["voorbeeld 1", "voorbeeld 2", "voorbeeld 3", "test"],
        "head": ["invoer", "uitvoer"],
        "unknown": "?",
        "alt": "Een taak in de stijl van ARC, gemaakt door de course. Drie voorbeelden, elk een rooster als invoer en de uitvoer: een rand van gevulde cellen om een paar genummerde cellen, en als uitvoer de cellen binnen de rand. Voorbeeld 1 is 4 bij 5, voorbeeld 2 is 5 bij 5 en voorbeeld 3 is 3 bij 6. Dan een testinvoer van 6 bij 4 met een vraagteken waar de uitvoer hoort.",
    },
}


def idea_picture(lang: str) -> str:
    """The course's task as ARC shows a task: three examples, an input with its output, and a test input with a
    question mark."""
    w = IDEA_TEXT[_lang(lang)]
    parts = [_t(96, 12, w["head"][0], 8.5, 600, "var(--ea-ink-2)"), _t(206, 12, w["head"][1], 8.5, 600, "var(--ea-ink-2)")]
    y = 20.0
    for k, grid in enumerate(DEMOS + [TEST]):
        width, height = _size(grid)
        parts += [_t(8, y + height / 2 + 4, w["rows"][k], 8.5, 600 if k == 3 else 400, "var(--ea-ink)")]
        parts += _cells(96, y, grid)
        parts.append(_line(170, y + height / 2, 192, y + height / 2, "var(--ea-ink-2)", 1.2))
        parts.append(_t(194, y + height / 2 + 3.5, "›", 11, 600, "var(--ea-ink-2)"))
        if k < 3:
            out = expected(grid).tolist()
            parts += _cells(206, y + (height - _size(out)[1]) / 2, out)
        else:
            parts += [_rect(206, y + height / 2 - 12, 24, 24, "var(--ea-page)", "var(--ea-line)", "3 2"),
                      _t(218, y + height / 2 + 5, w["unknown"], 13, 600, "var(--ea-ink-2)", "middle")]
        y += height + 14
    return _svg(y, w["alt"], parts)


YOURS_TEXT = {
    "en": {
        "solve": {
            "title": "Your solve() on the five grids of the task",
            "intro": "Each row is one input of the course's task: the three examples, and two test inputs without an output. In the middle, what your `solve` gives; on the right, the expected output.",
            "none": "Your `solve` does not give back a grid yet. The picture appears when it does.",
            "right": "Right: your `solve` takes the frame off every grid, whatever its size, also off the two test inputs, whose outputs you never saw. That is what ARC asks: a rule from a few examples that also works on a new grid.",
            "off": "A purple output differs from the expected one. Does your `solve` drop the first and the last row and the first and the last column, for a grid of any size?",
        },
        "exact": {
            "title": "Your exact() on four answers to test 1",
            "intro": "On the left, the expected output of test 1; next to it, four answers. Under each answer, what your `exact` says: does it count?",
            "none": "Your `exact` does not give back `True` or `False` yet. The picture appears when it does.",
            "right": "Right: only the answer with the same cells and the same size counts. ARC gives nothing for almost: one empty cell, or a frame left on one side, makes the whole answer wrong.",
            "off": "A purple label differs from the course. Does your `exact` count an answer only when it has the same size and no cell differs?",
        },
        "rows": ["example 1", "example 2", "example 3", "test 1", "test 2"],
        "head_solve": ["input", "your solve", "expected"],
        "answers": {"right": "same cells", "off": "one cell off", "copy": "input as is", "corner": "one side"},
        "expected": "expected",
        "counts": "counts",
        "not_counts": "does not count",
        "alt_solve": "Five inputs with what your solve gives and the expected output: {rows}.",
        "alt_exact": "Four answers to test 1 with what your exact says: {rows}.",
        "right_word": "right",
        "off_word": "differs",
    },
    "nl": {
        "solve": {
            "title": "Jouw solve() op de vijf roosters van de taak",
            "intro": "Elke rij is een invoer van de taak van de course: de drie voorbeelden, en twee testinvoeren zonder uitvoer. In het midden wat je `solve` geeft; rechts de verwachte uitvoer.",
            "none": "Je `solve` geeft nog geen rooster terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: je `solve` haalt de rand van elk rooster af, hoe groot het rooster ook is, ook van de twee testinvoeren, waarvan je de uitvoer nooit zag. Dat vraagt ARC: een regel uit een paar voorbeelden die ook op een nieuw rooster werkt.",
            "off": "Een paarse uitvoer verschilt van de verwachte. Laat je `solve` de eerste en de laatste rij en de eerste en de laatste kolom weg, bij een rooster van elke grootte?",
        },
        "exact": {
            "title": "Jouw exact() op vier antwoorden voor test 1",
            "intro": "Links de verwachte uitvoer van test 1; ernaast vier antwoorden. Onder elk antwoord wat je `exact` zegt: telt het antwoord?",
            "none": "Je `exact` geeft nog geen `True` of `False` terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: alleen het antwoord met dezelfde cellen en dezelfde grootte telt. ARC geeft niets voor bijna goed: één lege cel, of een rand die aan één kant blijft staan, maakt het hele antwoord fout.",
            "off": "Een paars label verschilt van de course. Telt je `exact` een antwoord alleen als de grootte klopt en geen enkele cel verschilt?",
        },
        "rows": ["voorbeeld 1", "voorbeeld 2", "voorbeeld 3", "test 1", "test 2"],
        "head_solve": ["invoer", "jouw solve", "verwacht"],
        "answers": {"right": "zelfde cellen", "off": "één cel anders", "copy": "invoer zelf", "corner": "één kant"},
        "expected": "verwacht",
        "counts": "telt",
        "not_counts": "telt niet",
        "alt_solve": "Vijf invoeren met wat je solve geeft en de verwachte uitvoer: {rows}.",
        "alt_exact": "Vier antwoorden voor test 1 met wat je exact zegt: {rows}.",
        "right_word": "goed",
        "off_word": "anders",
    },
}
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




def _gridded(fn):
    """The learner's solve, made to give back a grid of numbers or stop: an array with one or two directions."""
    def mine(grid):
        got = np.asarray(fn(np.array(grid)))
        if got.dtype.kind not in "biuf" or got.ndim > 2 or got.size > 10_000:
            raise TypeError("not a grid")
        return np.atleast_2d(got).tolist()
    return mine


def _bool(fn):
    """The learner's exact, made to give back True or False or stop."""
    def mine(answer, want):
        got = fn(np.array(answer), np.array(want))
        if type(got) not in (bool, np.bool_):
            raise TypeError("not a bool")
        return bool(got)
    return mine


def solve_svg(got: list, w: dict) -> tuple:
    """The five inputs: each input, the learner's output and the expected output; an output that differs is framed
    in purple, with the differing cells dashed when the size is right. Gives the svg and the number that differ."""
    head = w["head_solve"]
    parts = [_t(64, 12, head[0], 8.5, 600, "var(--ea-ink-2)"), _t(146, 12, head[1], 8.5, 600, "var(--ea-ink-2)"),
             _t(250, 12, head[2], 8.5, 600, "var(--ea-ink-2)")]
    y, off, rows = 20.0, 0, []
    for k, grid in enumerate(INPUTS):
        mine, course = got[k], expected(grid).tolist()
        heights = [_size(g)[1] for g in (grid, mine, course)]
        height = max(heights)
        same = mine == course
        wrong = frozenset()
        if not same and len(mine) == len(course) and all(len(a) == len(b) for a, b in zip(mine, course)):
            wrong = frozenset((i, j) for i, row in enumerate(course) for j, v in enumerate(row) if mine[i][j] != v)
        off += not same
        parts.append(_t(8, y + height / 2 + 3, w["rows"][k], 8, 600 if k > 2 else 400, "var(--ea-ink)"))
        parts += _cells(64, y + (height - heights[0]) / 2, grid)
        mw, mh = _size(mine)
        ym = y + (height - mh) / 2
        parts += _cells(146, ym, mine, wrong)
        if not same:
            parts.append(_rect(144, ym - 2, max(mw, _CELL) + 4, max(mh, _CELL) + 4, "none", "var(--ea-loss)", "3 2", rx=2))
        if len(mine) > _MAX or any(len(r) > _MAX for r in mine):
            parts.append(_t(146 + mw / 2, ym + mh + 10, "…", 9, 600, "var(--ea-loss-text)", "middle"))
        parts += _cells(250, y + (height - heights[2]) / 2, course)
        rows.append(f'{w["rows"][k]}: {w["right_word"] if same else w["off_word"]}')
        y += height + 12
    return _svg(y, w["alt_solve"].format(rows="; ".join(rows)), parts), off


def exact_svg(got: dict, w: dict) -> tuple:
    """The expected output of test 1 and four answers, each with the learner's verdict as a chip; a chip that differs
    from the course's verdict is purple. Gives the svg and the number of chips that differ."""
    want = expected(TEST).tolist()
    parts = [_t(8, 12, w["expected"], 8, 600, "var(--ea-ink-2)")]
    parts += _cells(8, 20, want)
    off, rows = 0, []
    for k, (key, answer) in enumerate(answers().items()):
        x = 76 + k * 62
        mine, course = got[key], exact(answer, expected(TEST))
        bad = mine != course
        off += bad
        parts.append(_t(x, 12, w["answers"][key], 7.5, 400, "var(--ea-ink)"))
        parts += _cells(x, 20, answer.tolist())
        label = w["counts"] if mine else w["not_counts"]
        parts += [_rect(x, 100, 58, 16, "var(--ea-page)" if bad else ("var(--ea-data-wash)" if mine else "var(--ea-inset)"),
                        "var(--ea-loss)" if bad else ("var(--ea-data)" if mine else "var(--ea-ink-3)"), "3 2" if bad else ""),
                  _t(x + 29, 111, label, 7.5, 400,
                     "var(--ea-loss-text)" if bad else ("var(--ea-data-text)" if mine else "var(--ea-ink)"), "middle")]
        rows.append(f'{w["answers"][key]}: {label}')
    return _svg(122, w["alt_exact"].format(rows="; ".join(rows)), parts), off


def solve_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["solve"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [_gridded(fn)(g) for g in INPUTS])
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = solve_svg(got, words)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def exact_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["exact"], YOURS_TEXT[lang]
    fn = _fn(seen)
    want = expected(TEST)
    got = _STOPPED if fn is None else _call(lambda: {k: _bool(fn)(a, want) for k, a in answers().items()})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = exact_svg(got, words)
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


# exercise 1: solve
_S_HEAD = "def solve(grid):\n"
_S_TAIL = "    return inside\n"


def _so(fill: str) -> str:
    return _S_HEAD + f"    inside = {fill}\n" + _S_TAIL


_S_START = _so("...")
_S = _so("grid[1:-1, 1:-1]")
_S_ROWS = _so("grid[1:-1]")
_S_CORNER = _so("grid[1:, 1:]")
_S_FIXED = _so("grid[1:3, 1:4]")

# exercise 2: exact
_X_HEAD = ("def exact(answer, expected):\n"
           "    if answer.shape != expected.shape:\n"
           "        return False\n")
_X_TAIL = "    return len(wrong) == 0\n"


def _ex(fill: str) -> str:
    return _X_HEAD + f"    wrong = answer[{fill}]\n" + _X_TAIL


_X_START = _ex("...")
_X = _ex("answer != expected")
_X_EQUAL = _ex("answer == expected")
_X_LARGER = _ex("answer > expected")
_X_FILLED = _ex("answer != 0")


class _Grid(np.ndarray):
    """A grid of the lesson's, written in the check's messages by its name. The learner's code gets a plain copy."""

    def __repr__(self):
        return getattr(self, "name", "grid")

    def __deepcopy__(self, memo):
        return np.array(self)


def _named(grid, name: str) -> np.ndarray:
    out = np.array(grid).view(_Grid)
    out.name = name
    return out


# the grids as arrays, for the worked example and the exercises
EXAMPLE_1 = np.array(DEMOS[0])
EXAMPLE_2 = np.array(DEMOS[1])
EXAMPLE_3 = np.array(DEMOS[2])
TEST_1 = np.array(TEST)
TEST_2_GRID = np.array(TEST_2)
EXPECTED = expected(TEST)
SAME = answers()["right"]
ONE_OFF = answers()["off"]

_E1, _E2, _E3 = _named(DEMOS[0], "EXAMPLE_1"), _named(DEMOS[1], "EXAMPLE_2"), _named(DEMOS[2], "EXAMPLE_3")
_T1, _T2 = _named(TEST, "TEST_1"), _named(TEST_2, "TEST_2")
_WANT, _SAME, _ONE_OFF = _named(EXPECTED, "EXPECTED"), _named(SAME, "SAME"), _named(ONE_OFF, "ONE_OFF")
_HIGHER = EXPECTED.copy()
_HIGHER[0, 0] = 9   # a 1 made into a 9

EXERCISES = {
    "solve": FunctionBox(
        name="solve",
        function="solve",
        start=_S_START,
        solution=_S,
        visible=[(_E1,), (_E2,)],
        hidden=[(_E3,), (_T1,), (_T2,), (_named([[5, 5, 5, 5], [5, 0, 0, 5], [5, 0, 0, 5], [5, 5, 5, 5]], "EMPTY"),),
                (_named([[5, 5, 5, 5, 5, 5, 5], [5, 1, 2, 3, 4, 6, 5], [5, 6, 4, 3, 2, 1, 5], [5, 5, 5, 5, 5, 5, 5]], "WIDE"),)],
        python_values=True,
        first=[_DOTS],
        picture=solve_picture,
        mistakes=[
            Mistake("rows", wrong=_S_ROWS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `solve` takes off the top and the bottom row, and keeps the frame on the left and the right. How do you also leave out the first and the last column?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `solve` haalt de bovenste en de onderste rij weg, en laat de rand links en rechts staan. Hoe laat je ook de eerste en de laatste kolom weg?"),
            Mistake("corner", wrong=_S_CORNER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `solve` takes the frame off at the top and on the left only. Which index stands for the last row, and for the last column?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `solve` haalt de rand alleen boven en links weg. Welke index staat voor de laatste rij, en voor de laatste kolom?"),
            Mistake("fixed", wrong=_S_FIXED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `solve` cuts out a part of one fixed size, the size of the inside of example 1. Does your rule also work for a grid of another size?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `solve` knipt een stuk van één vaste grootte uit, de grootte van de binnenkant van voorbeeld 1. Werkt je regel ook voor een rooster van een andere grootte?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the part of `grid` that the examples keep. Which rows and columns of each input are missing from its output?",
                      "nl": "Vervang de `...` door het deel van `grid` dat de voorbeelden houden. Welke rijen en kolommen van elke invoer ontbreken in de uitvoer?"},
            "arguments": {"en": "The check calls `{call}`, with one grid, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(grid)`?",
                          "nl": "De check roept `{call}` aan, met één rooster, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(grid)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `solve` keep exactly the cells inside the frame?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je `solve` precies de cellen binnen de rand?"},
            "almost": {"en": "Right for the examples the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `solve` work for a grid of any size?",
                       "nl": "Goed voor de voorbeelden die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je `solve` voor een rooster van elke grootte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return inside`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return inside`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: for which inputs did you never see an output?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: van welke invoeren zag je nooit een uitvoer?"},
        },
    ),
    "exact": FunctionBox(
        name="exact",
        function="exact",
        start=_X_START,
        solution=_X,
        visible=[(_SAME, _WANT), (_ONE_OFF, _WANT)],
        hidden=[(_T1, _WANT), (_named(np.array(TEST)[1:, 1:], "CORNER"), _WANT), (_named(_HIGHER, "HIGHER"), _WANT),
                (np.zeros((2, 2), dtype=int), np.zeros((2, 2), dtype=int)), (np.array([[7]]), np.array([[7]])),
                (np.array([[7]]), np.array([[0]])), (np.array([[1, 2, 3]]), np.array([[1, 2, 4]]))],
        python_values=True,
        first=[_DOTS],
        picture=exact_picture,
        mistakes=[
            Mistake("equal", wrong=_X_EQUAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your mask picks the cells that are the same, and a right answer has many of them. Which cells should `wrong` hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je mask kiest de cellen die gelijk zijn, en een goed antwoord heeft er veel. Welke cellen horen in `wrong`?"),
            Mistake("larger", wrong=_X_LARGER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your mask only finds the cells where the answer is larger. What about a cell where the answer is smaller, such as a 3 left empty?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je mask vindt alleen de cellen waar het antwoord groter is. En een cel waar het antwoord kleiner is, zoals een lege cel waar een 3 hoort?"),
            Mistake("filled", wrong=_X_FILLED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your mask picks the filled cells of the answer, whatever `expected` holds. Which two grids should the mask compare?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je mask kiest de gevulde cellen van het antwoord, wat er ook in `expected` staat. Welke twee roosters moet het mask vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a mask of the cells where `answer` and `expected` differ.",
                      "nl": "Vervang de `...` door een mask van de cellen waar `answer` en `expected` verschillen."},
            "arguments": {"en": "The check calls `{call}`, with an answer and the expected grid, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(answer, expected)`?",
                          "nl": "De check roept `{call}` aan, met een antwoord en het verwachte rooster, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(answer, expected)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does `wrong` hold exactly the cells of `answer` that differ from `expected`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt `wrong` precies de cellen van `answer` die verschillen van `expected`?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `exact` find a differing cell whichever way it differs?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Vindt je `exact` elke cel die verschilt, of het antwoord daar nu groter of kleiner is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return len(wrong) == 0`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return len(wrong) == 0`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the four answers count?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de vier antwoorden tellen?"},
        },
    ),
}

# The lesson is done when these are correct. "efficiency" is the choice question at the end.
REQUIRED = ["solve", "exact", "efficiency"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("solve", _S_START, "empty", None),
    ("solve", "", "empty", None),
    ("solve", _S, "correct", None),
    ("solve", _so("grid[1:len(grid) - 1, 1:len(grid[0]) - 1]"), "correct", None),
    ("solve", _so("grid[1:grid.shape[0] - 1, 1:grid.shape[1] - 1]"), "correct", None),
    ("solve", _so("grid[1:-1][:, 1:-1]"), "correct", None),
    ("solve", _S_ROWS, "wrong", "rows"),
    ("solve", _S_CORNER, "wrong", "corner"),
    ("solve", _S_FIXED, "wrong", "fixed"),
    ("solve", _so("grid[1:-1, 1:4]"), "almost", None),
    ("solve", _so("grid[0:2]"), "wrong", None),
    ("solve", _so("grid[1:-1, 1:-1, 1]"), "error", None),
    ("solve", _S.replace("def solve(grid):", "def solve():"), "error", "arguments"),
    ("solve", _S.replace("    return inside\n", "    if len(inside) == -1:\n        return inside\n"), "wrong", "unreached"),
    ("solve", _S.replace("    return inside\n", "    result = inside\n"), "wrong", "no-return"),
    ("solve", _S.replace("    return inside\n", "    print(inside)\n"), "wrong", "prints"),
    ("solve", _S.replace("    return inside\n", "    extra = ...\n    return inside\n"), "wrong", "dots-left"),
    ("solve", "x = 1\n", "wrong", "no-function"),
    ("exact", _X_START, "empty", None),
    ("exact", "", "empty", None),
    ("exact", _X, "correct", None),
    ("exact", _ex("expected != answer"), "correct", None),
    ("exact", _ex("~(answer == expected)"), "correct", None),
    ("exact", _X_EQUAL, "wrong", "equal"),
    ("exact", _X_LARGER, "wrong", "larger"),
    ("exact", _X_FILLED, "wrong", "filled"),
    ("exact", _ex("answer < expected"), "almost", None),
    ("exact", _ex("answer > 100"), "wrong", None),
    ("exact", _ex("answer != expected[5]"), "error", None),
    ("exact", _X.replace("def exact(answer, expected):", "def exact(answer):"), "error", "arguments"),
    ("exact", _X.replace("    return len(wrong) == 0\n", "    if len(wrong) == -1:\n        return True\n"), "wrong",
     "unreached"),
    ("exact", _X.replace("        return False\n", "        result = False\n").replace("    return len(wrong) == 0\n",
                                                                                "    result = len(wrong) == 0\n"),
     "wrong", "no-return"),
    ("exact", _X.replace("    return len(wrong) == 0\n", "    print(len(wrong) == 0)\n"), "wrong", "prints"),
    ("exact", _X.replace("    return len(wrong) == 0\n", "    extra = ...\n    return len(wrong) == 0\n"), "wrong",
     "dots-left"),
    ("exact", "x = 1\n", "wrong", "no-function"),
]
