# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-ai-race: best gives the best answer of one side to the choice of its rival in a game of two
sides; stable says whether two choices are best answers to each other, so that neither side gains by switching alone;
value gives the worth of a game tree for the state at the top, as in minimax, here for the tree of Mutual Assured AI
Malfunction.

Sources, read on 4 December 2026. Amounts in US dollars, as the sources give them.
- Stanford HAI, Artificial Intelligence Index Report 2025, April 2025, as a PDF at
  https://epale.ec.europa.eu/system/files/2025-04/hai_ai_index_report_2025.pdf: top takeaways, page 3: "In 2024,
  U.S.-based institutions produced 40 notable AI models, compared to China’s 15 and Europe’s three."; performance
  differences on MMLU and HumanEval "shrank from double digits in 2023 to near parity in 2024"; in 2024, US private AI
  investment grew to 109.1 billion dollars, nearly 12 times the 9.3 billion of China; "China continues to lead in AI
  publications and patents."; page 14: at the end of 2023, the gaps between the best US and Chinese models on MMLU,
  MMMU, MATH and HumanEval were 17.5, 13.5, 24.3 and 31.6 percentage points, and by the end of 2024 0.3, 8.1, 1.6 and
  3.7; page 13: "As of 2023, China leads in total AI patents, accounting for 69.7% of all grants".
- Matthew S. Smith, 12 Graphs That Explain the State of AI in 2026, IEEE Spectrum, 13 April 2026,
  https://spectrum.ieee.org/state-of-ai-index-2026: by the AI Index 2026, organizations based in the United States
  released 50 notable models in 2025; "China’s output is beginning to close the gap."
- State Council of the People's Republic of China, New Generation Artificial Intelligence Development Plan, completed
  8 July 2017, released 20 July 2017; translation by Rogier Creemers, Graham Webster, Paul Triolo and Elsa Kania,
  DigiChina, 1 August 2017,
  https://digichina.stanford.edu/work/full-translation-chinas-new-generation-artificial-intelligence-development-plan-2017/:
  three steps for 2020, 2025 and 2030; by 2030, China's AI theories, technologies and applications should achieve
  world-leading levels, making China the world's primary AI innovation center, with a core AI industry of more than 1
  trillion yuan.
- The White House, White House Unveils America's AI Action Plan, 23 July 2025,
  https://www.whitehouse.gov/releases/2025/07/white-house-unveils-americas-ai-action-plan/: the plan is called
  Winning the AI Race: America's AI Action Plan; "Winning the AI race will usher in a new golden age of human
  flourishing, economic competitiveness, and national security for the American people."; "over 90 Federal policy
  actions across three pillars": accelerating innovation, building American AI infrastructure, and leading in
  international diplomacy and security; David Sacks: "To win the AI race, the U.S. must lead in innovation,
  infrastructure, and global partnerships."
- DeepSeek-AI, DeepSeek-V3 Technical Report, arXiv:2412.19437 (first posted in December 2024, as its number says),
  version 2 of 18 February 2025,
  https://arxiv.org/abs/2412.19437: the model "requires only 2.788M H800 GPU hours for its full training."; at a rental
  price of 2 dollars per H800 GPU hour, the training costs 5.576 million dollars; the costs include only the official
  training of DeepSeek-V3, "excluding the costs associated with prior research and ablation experiments on
  architectures, algorithms, or data."
- Jowi Morales, Tom's Hardware, 28 January 2025,
  https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-loses-usd589-billion-in-market-cap-broad-stock-plunge-triggered-by-deepseek-ai-release:
  on 27 January 2025, after the release of DeepSeek's AI, Nvidia's shares closed at 118.50 dollars, nearly 17% below
  their opening price of 142.02 dollars, which wiped out more than 589 billion dollars of market value, "which Forbes
  says is the biggest single-day loss for any company in history."
- Christiaan Hetzner, Fortune, 27 January 2025,
  https://fortune.com/2025/01/27/marc-andreessen-deepseek-sputnik-ai-markets/: Marc Andreessen posted on 26 January
  2025: "Deepseek R1 is AI's Sputnik moment."; Sputnik refers to 1957, when the Soviet Union beat the US into space
  with the launch of a satellite into orbit.
- Computerworld, 20 November 2024,
  https://www.computerworld.com/article/3609516/us-commission-proposes-manhattan-project-like-initiative-for-ai.html:
  the 793-page annual report of the U.S.-China Economic and Security Review Commission, of 19 November 2024, puts first
  that "Congress should establish and fund a Manhattan Project-like program" "dedicated to racing and acquiring an
  Artificial General Intelligence (AGI) capability".
- Matt Chessen and Craig Martell, Beyond a Manhattan Project for Artificial General Intelligence, RAND, 24 April 2025,
  first in Lawfare on 22 April 2025,
  https://www.rand.org/pubs/commentary/2025/04/beyond-a-manhattan-project-for-artificial-general-intelligence.html:
  "indexing an AGI mega-project to something as narrowly focused as the Manhattan Project would be a strategic
  mistake"; "the Manhattan Project was a classified, military-led effort focused on a single-use case: building an
  atomic bomb"; "secretive, centralized AGI development would concentrate power in the hands of the few"; they propose
  the Apollo program as a better example.
- Dawn, 18 November 2024, https://www.dawn.com/news/1873065: Joe Biden and Xi Jinping met on 16 November 2024 in Lima;
  the White House said: "The two leaders affirmed the need to maintain human control over the decision to use nuclear
  weapons,".
- Dan Hendrycks, Eric Schmidt and Alexandr Wang, Superintelligence Strategy: Expert Version, arXiv:2503.05628,
  version 1 of 7 March 2025, https://arxiv.org/abs/2503.05628: Mutual Assured AI Malfunction (MAIM) is "a deterrence
  regime resembling nuclear mutual assured destruction (MAD)" "where any state's aggressive bid for unilateral AI
  dominance is met with preventive sabotage by rivals."; sabotage could range from "covert cyberattacks to potential
  kinetic strikes on datacenters"; "MAIM already describes the strategic picture AI superpowers find themselves in.";
  the three-part framework of deterrence, nonproliferation and competitiveness; measures to keep MAIM stable include
  clearly communicated escalation ladders, placing AI infrastructure far from population centers, and transparency
  into datacenters; "A race for AI-enabled dominance endangers all states."
- Iskander Rehman, Karl P. Mueller and Michael J. Mazarr, Seeking Stability in the Competition for AI Advantage, RAND,
  13 March 2025,
  https://www.rand.org/pubs/commentary/2025/03/seeking-stability-in-the-competition-for-ai-advantage.html:
  "it is unlikely that states will have a clear sense of when the moment has arrived to MAIM their opponent"; "MAD did
  not seek to deter the development of weapons but instead their use"; distributed cloud computing, decentralized
  training and algorithmic development may not need central physical locations; "The result could be a hair-trigger
  balance of AI terror."

The games and trees of the exercises are the course's own, with made-up numbers: they show how the reasoning goes,
not what states or labs will do.
The values of the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-ai-race"
LANGS = ("en", "nl")

# A race between two labs as a game of the course's own, with made-up numbers: each side stays "careful" or goes
# "fast", and RACE[mine][theirs] is what the outcome is worth to the side that chose mine, from 0 (worst) to 5 (best).
# Going fast against a careful rival wins the race; both fast is a race in which both cut corners.
RACE = {"careful": {"careful": 3, "fast": 0}, "fast": {"careful": 5, "fast": 1}}
# The same race when both sides trust each other and winning gains little: both careful is worth the most.
TRUST = {"careful": {"careful": 5, "fast": 0}, "fast": {"careful": 3, "fast": 1}}
# A game in which both choices are worth the same against each choice of the rival.
TIE = {"careful": {"careful": 2, "fast": 1}, "fast": {"careful": 2, "fast": 1}}
# A game with a third choice, to pause.
THREE = {"careful": {"careful": 2, "fast": 0, "pause": 3},
         "fast": {"careful": 4, "fast": 1, "pause": 5},
         "pause": {"careful": 3, "fast": 0, "pause": 4}}
GAMES = {"RACE": RACE, "TRUST": TRUST, "TIE": TIE}   # the games the pictures draw, by their names

# Mutual Assured AI Malfunction as a game tree of the course's own: a state waits, or sprints for dominance; after a
# sprint, the rival accepts it or sabotages it. Each finished game holds its worth for the state at the top, and the
# rival wants that worth as low as possible, as in minimax.
MAIM = {"wait": 0, "sprint": {"accept": 5, "sabotage": -3}}
# The same tree when the rival cannot sabotage.
NO_MAIM = {"wait": 0, "sprint": {"accept": 5}}
# The same tree when, after a sabotage, the state can spread its training over many places, so that it gets on.
SPREAD = {"wait": 0, "sprint": {"accept": 5, "sabotage": {"rebuild": -3, "spread": 2}}}


def best(payoff, theirs):
    choice = "careful"
    for mine in payoff:
        if payoff[mine][theirs] > payoff[choice][theirs]:
            choice = mine
    return choice


def stable(payoff, a, b):
    return best(payoff, b) == a and best(payoff, a) == b


def value(tree, us):
    if type(tree) != dict:
        return tree
    values = []
    for move in tree:
        values.append(value(tree[move], not us))
    if us:
        return max(values)
    return min(values)


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "race_best": [best(RACE, t) for t in RACE],                          # fast against both
        "trust_best": [best(TRUST, t) for t in TRUST],                       # careful against careful, fast against fast
        "race_stable": [(a, b) for a in RACE for b in RACE if stable(RACE, a, b)],
        "trust_stable": [(a, b) for a in TRUST for b in TRUST if stable(TRUST, a, b)],
        "both_careful": RACE["careful"]["careful"], "both_fast": RACE["fast"]["fast"],
        "maim": value(MAIM, True), "sprint": value(MAIM["sprint"], False),   # 0, and -3 after a sprint
        "no_maim": value(NO_MAIM, True), "spread": value(SPREAD, True),      # 5 and 2: the sprint pays again
        "gpu_hours": 2_788_000, "dollars": 2_788_000 * 2,                    # DeepSeek-V3: 5.576 million dollars
        "investment": round(109.1 / 9.3, 1),                                 # US against China in 2024: 11.7 times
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
        "title": "A race as a game, and deterrence as a tree",
        "rows": "Rows: your choice. Columns: the rival's choice.",
        "cells": "Each cell: what the outcome is worth to you, then to the rival.",
        "rival": "rival",
        "best": "bold: a best answer",
        "stable": "framed: stable",
        "tree": "C.MAIM: the state moves, then the rival",
        "state": "state",
        "with": "After a sabotage,",
        "worth": "a sprint is worth {sprint},",
        "wait": "so the state waits: {value}",
        "source": ("The games and the tree are the course's own,",
                   "with made-up numbers from −3 to 5."),
        "alt": "Two games and a tree. In C.RACE, both careful is worth 3 to each side and both fast 1, yet fast is "
               "the best answer to both choices of the rival, so only both fast is stable. In C.TRUST, both careful "
               "is worth 5 to each side, and both careful and both fast are stable. In C.MAIM, the state waits for "
               "{wait} or sprints; after a sprint, the rival accepts for 5 or sabotages for {sabotage}, so the rival "
               "sabotages, a sprint is worth {sprint}, and the state waits: the tree is worth {value}.",
    },
    "nl": {
        "title": "Een race als spel, en afschrikking als boom",
        "rows": "Rijen: jouw keuze. Kolommen: de keuze van de rivaal.",
        "cells": "Elk vak: de waarde van de uitkomst voor jou, dan voor de rivaal.",
        "rival": "rivaal",
        "best": "vet: een beste antwoord",
        "stable": "omlijst: stabiel",
        "tree": "C.MAIM: de staat zet, dan de rivaal",
        "state": "staat",
        "with": "Na een sabotage",
        "worth": "is een sprint {sprint} waard,",
        "wait": "en de staat wacht: {value}",
        "source": ("De spellen en de boom zijn van de course zelf,",
                   "met bedachte getallen van −3 tot 5."),
        "alt": "Twee spellen en een boom. In C.RACE is twee keer voorzichtig voor elke kant 3 waard en twee keer snel "
               "1, en toch is snel het beste antwoord op beide keuzes van de rivaal: alleen twee keer snel is "
               "stabiel. In C.TRUST is twee keer voorzichtig voor elke kant 5 waard, en zijn twee keer voorzichtig "
               "en twee keer snel allebei stabiel. In C.MAIM wacht de staat voor {wait} of sprint de staat; na een "
               "sprint accepteert de rivaal voor 5 of saboteert de rivaal voor {sabotage}. De rivaal saboteert, een "
               "sprint is {sprint} waard, en de staat wacht: de boom is {value} waard.",
    },
}

_CW, _CH, _CG = 40.0, 17.0, 2.0   # a cell of a grid: width, height and the gap between cells


def _signed(v) -> str:
    """A worth as the pictures write it, with a real minus sign: −3."""
    return f"−{-v:g}" if v < 0 else f"{v:g}"


def _grid_frame(x0: float, y0: float, name: str, keys: list, rows: bool = True, cw: float = _CW) -> list:
    """The name of a game above its grid, the rival's choices above the columns, and, when rows is true, your choices
    left of the rows, in code type."""
    ink2, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    width = len(keys) * (cw + _CG) - _CG
    parts = [_t(x0 + width / 2, y0 - 19, name, 9, 700, "var(--ea-ink)", "middle", _MONO)]
    for j, k in enumerate(keys):
        parts.append(_t(x0 + j * (cw + _CG) + cw / 2, y0 - 5, k, 8, 500, ink3, "middle", _MONO))
    for i, k in enumerate(keys if rows else []):
        parts.append(_t(x0 - 5, y0 + i * (_CH + _CG) + 11.5, k, 8, 500, ink2, "end", _MONO))
    return parts


def _game_grid(x0: float, y0: float, name: str, payoff: dict) -> list:
    """A game as a grid: rows are your choices, columns the rival's; each cell holds what the outcome is worth to you
    and to the rival, a best answer in bold and underlined, and a stable pair framed."""
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    keys = list(payoff)
    parts = _grid_frame(x0, y0, name, keys)
    for i, mine in enumerate(keys):
        for j, theirs in enumerate(keys):
            x, y = x0 + j * (_CW + _CG), y0 + i * (_CH + _CG)
            framed = stable(payoff, mine, theirs)
            parts.append(_rect(x, y, _CW, _CH, "var(--ea-inset)", ink if framed else ink3, rx=2))
            if framed:
                parts.append(_rect(x - 1.5, y - 1.5, _CW + 3, _CH + 3, "none", ink, rx=3))
            for dx, v, bold in ((-8, payoff[mine][theirs], best(payoff, theirs) == mine),
                                (8, payoff[theirs][mine], best(payoff, mine) == theirs)):
                cx = x + _CW / 2 + dx
                parts.append(_t(cx, y + 12, _signed(v), 9, 800 if bold else 400, ink if bold else ink2, "middle"))
                if bold:
                    parts.append(_line(cx - 3.5, y + 14, cx + 3.5, y + 14, ink, 0.9))
            parts.append(_t(x + _CW / 2, y + 12, ",", 9, 400, ink3, "middle"))
    return parts


def _layout(tree, depth: int = 0, slots: list | None = None, move: str = "") -> list:
    """The nodes of a game tree for a picture, in the order minimax visits them: each with its depth, its move, the
    subtree below it, its children and its x as a slot number; a leaf takes the next slot, an inner node sits in the
    middle of its children."""
    slots = [0] if slots is None else slots
    node = {"depth": depth, "move": move, "tree": tree, "children": []}
    out = [node]
    if type(tree) is dict:
        for m, sub in tree.items():
            kids = _layout(sub, depth + 1, slots, m)
            node["children"].append(kids[0])
            out += kids
        node["slot"] = sum(k["slot"] for k in node["children"]) / len(node["children"])
    else:
        node["slot"] = slots[0]
        slots[0] += 1
    return out


def _picks(nodes: list) -> set:
    """The moves the course's minimax picks, as pairs of a node's id and a move: at each position, the first move
    whose worth is the worth of the position, with the state at the top."""
    out = set()
    for k in nodes:
        if k["children"]:
            us = k["depth"] % 2 == 0
            here = value(k["tree"], us)
            c = next(c for c in k["children"] if value(c["tree"], not us) == here)
            out.add((id(k), c["move"]))
    return out


def _tree_parts(nodes: list, x0: float, x1: float, y0: float, dy: float, chosen: set) -> tuple:
    """Lines and move names of a tree laid out by _layout, from x0 to x1, with depth 0 at y0; the moves in chosen,
    pairs of a node's id and a move, are drawn thicker. Gives the parts and the place of each node."""
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    n = max(k["slot"] for k in nodes) or 1
    place = {id(k): (x0 + k["slot"] / n * (x1 - x0), y0 + k["depth"] * dy) for k in nodes}
    parts = []
    for k in nodes:
        px, py = place[id(k)]
        for c in k["children"]:
            cx, cy = place[id(c)]
            thick = (id(k), c["move"]) in chosen
            parts.append(_line(px, py + 6, cx, cy - 6, ink if thick else ink3, 1.6 if thick else 0.8))
            left = cx < px
            parts.append(_t((px + cx) / 2 + (-8 if left else 8), (py + cy) / 2 - 3, c["move"], 8, 500, ink2,
                            "end" if left else "start", _MONO))
    return parts, place


def idea_picture(lang) -> str:
    """Two games as grids, C.RACE and C.TRUST, with the best answers in bold and the stable pairs framed; below them
    the tree of C.MAIM with the worth of each position as minimax gives it, and the course's moves drawn thicker."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700),
             _t(8, 28, w["rows"], 8.5, 500, ink2), _t(8, 39, w["cells"], 8.5, 500, ink2)]
    parts += _game_grid(56, 72, "C.RACE", RACE)
    parts += _game_grid(222, 72, "C.TRUST", TRUST)
    parts += [_t(8, 123, w["best"], 8, 500, ink2), _t(322, 123, w["stable"], 8, 500, ink2, "end"),
              _line(8, 133, 322, 133, ink3, 0.6),
              _t(8, 149, w["tree"], 8.5, 700, ink2)]
    nodes = _layout(MAIM)
    top, sprint = nodes[0], nodes[2]
    tree_parts, place = _tree_parts(nodes, 72, 196, 172, 38, _picks(nodes))
    parts += tree_parts
    for k, us in ((top, True), (sprint, False)):
        x, y = place[id(k)]
        parts += [_rect(x - 13, y - 7, 26, 14, "var(--ea-inset)", ink, rx=2),
                  _t(x, y + 3.5, _signed(value(k["tree"], us)), 9, 700, ink, "middle")]
    for k in nodes:
        if type(k["tree"]) is not dict:
            x, y = place[id(k)]
            parts.append(_t(x, y + 3.5, _signed(k["tree"]), 9, 500, ink2, "middle"))
    parts += [_t(8, 175.5, w["state"], 8, 500, ink3), _t(8, 213.5, w["rival"], 8, 500, ink3)]
    f = numbers()
    parts += [_t(322, 190, w["with"], 8, 500, ink2, "end"),
              _t(322, 202, w["worth"].format(sprint=_signed(f["sprint"])), 8, 500, ink2, "end"),
              _t(322, 214, w["wait"].format(value=_signed(f["maim"])), 8, 700, ink, "end"),
              _t(8, 274, w["source"][0], 8, 500, ink3), _t(8, 285, w["source"][1], 8, 500, ink3)]
    alt = w["alt"].format(wait=0, sabotage=_signed(MAIM["sprint"]["sabotage"]), sprint=_signed(f["sprint"]),
                          value=_signed(f["maim"]))
    return _svg(292, alt, parts)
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
        "yours": {"best": "your best", "stable": "your stable", "value": "your value"},
        "alt": {"best": "For the three games and each choice of the rival, the answer your best gives: {rows}.",
                "stable": "For each pair of choices in the three games, what your stable says: {rows}.",
                "value": "For the trees C.MAIM and C.SPREAD, the worth your value gives each position where a side "
                         "moves: {rows}."},
        "best": {
            "title": "Your best, in three games",
            "intro": "In `C.RACE`, `C.TRUST` and `C.TIE`, each cell holds what your choice (row) is worth to you "
                     "against the rival's choice (column). Under each column, the answer your `best` gives, and in "
                     "the grid a frame around the cell it picks.",
            "none": "No picture yet: once your function gives an answer for each choice of the rival, it appears "
                    "here.",
            "right": "Right: in `C.RACE`, `\"fast\"` is the best answer to both choices of the rival, while in "
                     "`C.TRUST`, the best answer is to do what the rival does. Why does `C.TIE` give `\"careful\"` "
                     "twice?",
            "worst": "Your answers pick the choice that is worth the least: with `<`, a choice wins when it is worth "
                     "less. Which sign keeps the better choice?",
            "row": "Your answers read the row of the rival's choice, not your own: the first key of `payoff` is your "
                   "own choice. Which name goes first?",
            "tie": "Your answers are right except on a tie: in `C.TIE`, both choices are worth the same, and the "
                   "earlier one, `\"careful\"`, should stay. Which sign lets a later choice win only when it is worth "
                   "more?",
            "off": "Some answers differ from the course's. Does your condition compare `mine` with the best `choice` "
                   "so far, both against `theirs`?",
            "elsewhere": "Right for these games, but not for every case of the check. Does your `best` also work for "
                         "a game of three choices?",
            "answer": "answer",
            "count": "{n} of 6 answers right",
        },
        "stable": {
            "title": "Your stable, in three games",
            "intro": "For each pair of choices in `C.RACE`, `C.TRUST` and `C.TIE`, what your `stable` says, with your "
                     "choice `a` as the row and the rival's choice `b` as the column: yes when neither side gains by "
                     "switching alone.",
            "none": "No picture yet: once your function gives an answer for each pair of choices, it appears here.",
            "right": "Right: in `C.RACE`, only both fast is stable, though both careful is worth more to both sides; "
                     "in `C.TRUST`, both careful is stable too. Which pair would the two sides pick if they could "
                     "agree?",
            "or": "Your function says yes where only one side gives its best answer: with `or`, one side is enough. "
                  "Must both choices be best answers?",
            "half": "Your function looks only at the rival's side: whether `b` is the best answer to `a`. Must `a` "
                    "also be the best answer to `b`?",
            "same": "Your function says yes wherever both sides choose the same, and no elsewhere. Is both careful in "
                    "`C.RACE` really stable?",
            "one": "Your function looks only at your own side: whether `a` is the best answer to `b`. Must `b` also be "
                   "the best answer to `a`?",
            "off": "Some cells differ from the course's. Is `a` the best answer to `b`, and `b` the best answer to "
                   "`a`?",
            "elsewhere": "Right for these games, but not for every case of the check. Does your `stable` also work "
                         "for a game of three choices?",
            "yes": "yes",
            "no": "no",
            "count": "{n} of 12 pairs right",
        },
        "value": {
            "title": "Your value, in two trees",
            "intro": "In the trees `C.MAIM` and `C.SPREAD`, the worth your `value` gives each position where a side "
                     "moves, with the state at the top. A finished game holds its worth, and the thicker lines are "
                     "the moves the course's minimax picks.",
            "none": "No picture yet: once your function gives a worth for each position of the two trees, it appears "
                    "here.",
            "right": "Right: with sabotage, a sprint is worth −3 and the state waits; but if the state can spread its "
                     "training after a sabotage, a sprint is worth 2, and the state sprints. What does that say about "
                     "deterrence by sabotage?",
            "same": "Your worths take the largest value at every level, as if the state moved again and again and the "
                    "rival never did. Who is to move after a move?",
            "key": "Your worths are names of moves, not numbers: your call gets the name of the move, not the tree "
                   "after it. Which tree comes after `move`?",
            "them": "Your worths are right in `C.MAIM`, but not in `C.SPREAD`: after a move of the rival, your "
                    "function lets the rival move again. Who is to move after the rival?",
            "off": "Some worths differ from the course's. Does each call get the tree after the move, with the other "
                   "side to move?",
            "elsewhere": "Right for these trees, but not for every case of the check. Does your `value` also work "
                         "when the rival moves first?",
            "state": "state",
            "rival": "rival",
            "count": "{n} of 5 worths right",
        },
    },
    "nl": {
        "yours": {"best": "jouw best", "stable": "jouw stable", "value": "jouw value"},
        "alt": {"best": "Voor de drie spellen en elke keuze van de rivaal, het antwoord van jouw best: {rows}.",
                "stable": "Voor elk paar keuzes in de drie spellen, wat jouw stable zegt: {rows}.",
                "value": "Voor de bomen C.MAIM en C.SPREAD, de waarde van jouw value voor elke positie waar een kant "
                         "zet: {rows}."},
        "best": {
            "title": "Jouw best, in drie spellen",
            "intro": "In `C.RACE`, `C.TRUST` en `C.TIE` staat in elk vak de waarde van jouw keuze (rij) voor jou, "
                     "tegen de keuze van de rivaal (kolom). Onder elke kolom het antwoord van jouw `best`, en in het "
                     "rooster een kader om het gekozen vak.",
            "none": "Nog geen afbeelding: zodra je functie een antwoord geeft voor elke keuze van de rivaal, verschijnt "
                    "de afbeelding hier.",
            "right": "Goed: in `C.RACE` is `\"fast\"` het beste antwoord op beide keuzes van de rivaal, en in "
                     "`C.TRUST` is het beste antwoord om hetzelfde te doen als de rivaal. Waarom geeft `C.TIE` twee "
                     "keer `\"careful\"`?",
            "worst": "Je antwoorden kiezen de keuze met de kleinste waarde: met `<` wint een keuze bij een kleinere "
                     "waarde. Welk teken houdt de betere keuze?",
            "row": "Je antwoorden lezen de rij van de keuze van de rivaal, niet je eigen rij: de eerste key van "
                   "`payoff` is je eigen keuze. Welke naam komt eerst?",
            "tie": "Je antwoorden kloppen, behalve bij een gelijke stand: in `C.TIE` hebben beide keuzes dezelfde "
                   "waarde, en de eerste, `\"careful\"`, moet blijven staan. Met welk teken wint een latere keuze "
                   "alleen bij een hogere waarde?",
            "off": "Een paar antwoorden wijken af van de course. Vergelijkt je voorwaarde `mine` met de "
                   "beste `choice` tot nu toe, allebei tegen `theirs`?",
            "elsewhere": "Goed voor deze spellen, alleen niet voor elk geval van de check. Werkt je `best` ook voor "
                         "een spel met drie keuzes?",
            "answer": "antwoord",
            "count": "{n} van 6 antwoorden goed",
        },
        "stable": {
            "title": "Jouw stable, in drie spellen",
            "intro": "Voor elk paar keuzes in `C.RACE`, `C.TRUST` en `C.TIE`, wat jouw `stable` zegt, met jouw keuze "
                     "`a` als rij en de keuze `b` van de rivaal als kolom: ja als geen van beide kanten iets wint "
                     "door in je eentje te wisselen.",
            "none": "Nog geen afbeelding: zodra je functie een antwoord geeft voor elk paar keuzes, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: in `C.RACE` is alleen twee keer snel stabiel, hoewel twee keer voorzichtig meer waard is "
                     "voor beide kanten; in `C.TRUST` is twee keer voorzichtig ook stabiel. Welk paar zouden de twee "
                     "kanten kiezen als een afspraak kon?",
            "or": "Je functie zegt ja als één kant het beste antwoord geeft: met `or` is één kant genoeg. Moeten "
                  "beide keuzes beste antwoorden zijn?",
            "half": "Je functie kijkt alleen naar de kant van de rivaal: of `b` het beste antwoord is op `a`. Moet "
                    "`a` ook het beste antwoord zijn op `b`?",
            "same": "Je functie zegt ja overal waar beide kanten hetzelfde kiezen, en anders nee. Is twee keer "
                    "voorzichtig in `C.RACE` echt stabiel?",
            "one": "Je functie kijkt alleen naar je eigen kant: of `a` het beste antwoord is op `b`. Moet `b` ook het "
                   "beste antwoord zijn op `a`?",
            "off": "Een paar vakken wijken af van de course. Is `a` het beste antwoord op `b`, en `b` het "
                   "beste antwoord op `a`?",
            "elsewhere": "Goed voor deze spellen, alleen niet voor elk geval van de check. Werkt je `stable` ook voor "
                         "een spel met drie keuzes?",
            "yes": "ja",
            "no": "nee",
            "count": "{n} van 12 paren goed",
        },
        "value": {
            "title": "Jouw value, in twee bomen",
            "intro": "In de bomen `C.MAIM` en `C.SPREAD`, de waarde van jouw `value` voor elke positie waar een kant "
                     "zet, met de staat bovenaan. Een afgelopen spel heeft een eigen waarde, en de dikke lijnen zijn "
                     "de zetten van de minimax van de course.",
            "none": "Nog geen afbeelding: zodra je functie een waarde geeft voor elke positie van de twee bomen, "
                    "verschijnt de afbeelding hier.",
            "right": "Goed: met sabotage is een sprint −3 waard en wacht de staat; als de staat na een sabotage de "
                     "training over veel plekken kan verspreiden, is een sprint 2 waard, en sprint de staat wel. Wat "
                     "zegt dat over afschrikking door sabotage?",
            "same": "Je waarden nemen op elk niveau de grootste waarde, alsof de staat steeds opnieuw zet en de "
                    "rivaal nooit. Wie is aan zet na een zet?",
            "key": "Je waarden zijn namen van zetten, geen getallen: je aanroep krijgt de naam van de zet, niet de "
                   "boom na de zet. Welke boom komt na `move`?",
            "them": "Je waarden kloppen in `C.MAIM`, niet in `C.SPREAD`: na een zet van de rivaal laat je functie de "
                    "rivaal opnieuw zetten. Wie is aan zet na de rivaal?",
            "off": "Een paar waarden wijken af van de course. Krijgt elke aanroep de boom na de zet, met de "
                   "andere kant aan zet?",
            "elsewhere": "Goed voor deze bomen, alleen niet voor elk geval van de check. Werkt je `value` ook als de "
                         "rivaal begint?",
            "state": "staat",
            "rival": "rivaal",
            "count": "{n} van 5 waarden goed",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _same_values(a, b) -> bool:
    """The same value, the way the check compares: 9 and 9.0 are the same, and so are two lists of the same pairs."""
    return check.same_value(a, b)


def _shown(v):
    """{got} and {want} in a message, with their own backticks, as Python writes the value; a float rounded to four
    decimals, so that 488.12000000000006 shows as 488.12, and a whole float as a whole number."""
    if isinstance(v, float) and math.isfinite(v):
        v = round(v, 4) + 0.0
        v = int(v) if v.is_integer() else v
    return f"`{_written(v)}`"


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


def _wrap(text_: str, width: int = 64, lines: int = 2) -> list:
    """text_ in lines of at most `width` characters, broken at spaces; at most `lines` lines, the last one cut with
    an ellipsis when more is left."""
    out, line = [], ""
    for word in text_.split(" "):
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    out.append(line)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][:width - 1] + "…"
    return [x[:width] for x in out]


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(str(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture; the wrong stable uses the
    course's own best."""
    names = dict(_STABLE_NAMES)
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _answer(v) -> str:
    """A value of the learner's in a small cell: a choice as its name, anything else as Python writes it, cut short."""
    return _cut(v if isinstance(v, str) else _written(v), 7)


_PW = 38.0                    # best and stable: the width of a cell
_PX = [54.0, 146.0, 238.0]    # best and stable: the left edges of the three grids
_PY = 50.0                    # best and stable: the top of the grids


def _px(k: int, j: int) -> float:
    return _PX[k] + j * (_PW + _CG)


def _py(i: int) -> float:
    return _PY + i * (_CH + _CG)


def _frames(k: int, name: str, payoff: dict) -> list:
    """The frame of grid k: its name, the rival's choices above it, and on the first grid your choices."""
    return _grid_frame(_PX[k], _PY, f"C.{name}", list(payoff), rows=k == 0, cw=_PW)


def best_picture(seen) -> str:
    """For the games C.RACE, C.TRUST and C.TIE, a grid of what each of your choices is worth against each choice of
    the rival; under each column the answer the learner's best gives, blue where it is the course's and purple where
    not, and in the grid a frame around the cell it picks."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["best"]
    fn = _fn(seen)
    got = _call(lambda: [[fn(copy.deepcopy(g), t) for t in g] for g in GAMES.values()]) if fn else None
    if type(got) is not list or any(v is None for row in got for v in row):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = []
    right_, alt_rows, mine = 0, [], []
    for k, (name, payoff) in enumerate(GAMES.items()):
        parts += _frames(k, name, payoff)
        keys = list(payoff)
        for i, m in enumerate(keys):
            for j, t in enumerate(keys):
                parts += [_rect(_px(k, j), _py(i), _PW, _CH, "var(--ea-inset)", ink3, rx=2),
                          _t(_px(k, j) + _PW / 2, _py(i) + 12, _signed(payoff[m][t]), 9, 500, ink2, "middle")]
        for j, t in enumerate(keys):
            v, c = got[k][j], best(payoff, t)
            good = _same_values(v, c)
            right_ += good
            mine.append(v)
            if isinstance(v, str) and v in payoff:
                i = keys.index(v)
                parts.append(_rect(_px(k, j) - 1.5, _py(i) - 1.5, _PW + 3, _CH + 3, "none", pred if good else loss,
                                   "" if good else "2 1.5", rx=3))
            parts += _number_cell(_px(k, j) + 2, _py(len(keys)) + 6, _answer(v), good, _PW - 4)
            alt_rows.append(f"C.{name}, {t}: {_answer(v)}")
    parts.append(_t(8, _py(2) + 14.5, w["answer"], 8, 700, ink2))
    off = right_ < 6
    height = _foot(w, parts, _py(2) + 26, right_, off, [])
    if off:
        key = _pick(mine, {name: [_variant(code, "best")(copy.deepcopy(g), t) for g in GAMES.values() for t in g]
                           for name, code in (("worst", _BS_WORST), ("row", _BS_ROW), ("tie", _BS_TIE))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, best):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("best", lang, parts, height, off, alt_rows, note_)


def stable_picture(seen) -> str:
    """For each pair of choices in C.RACE, C.TRUST and C.TIE, what the learner's stable says, yes or no, blue where it
    is the course's and purple where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["stable"]
    fn = _fn(seen)
    got = _call(lambda: [[fn(copy.deepcopy(g), a, b) for a in g for b in g] for g in GAMES.values()]) if fn else None
    if type(got) is not list or any(v is None for row in got for v in row):
        return _none(w)
    parts = []
    right_, alt_rows, mine = 0, [], []
    for k, (name, payoff) in enumerate(GAMES.items()):
        parts += _frames(k, name, payoff)
        keys = list(payoff)
        for n, (a, b) in enumerate((a, b) for a in keys for b in keys):
            i, j = keys.index(a), keys.index(b)
            v, c = got[k][n], stable(payoff, a, b)
            good = _same_values(v, c) and type(v) is bool
            right_ += good
            mine.append(v)
            text_ = w["yes"] if v is True else w["no"] if v is False else _answer(v)
            parts += _number_cell(_px(k, j) + 2, _py(i) + 3, text_, good, _PW - 4)
            alt_rows.append(f"C.{name}, ({a}, {b}): {text_}")
    off = right_ < 12
    height = _foot(w, parts, _py(2) + 6, right_, off, [])
    if off:
        key = _pick(mine, {name: [_variant(code, "stable")(copy.deepcopy(g), a, b) for g in GAMES.values()
                                  for a in g for b in g]
                           for name, code in (("or", _ST_OR), ("half", _ST_HALF), ("same", _ST_SAME),
                                              ("one", _ST_ONE))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, stable):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("stable", lang, parts, height, off, alt_rows, note_)


_TREES = {"MAIM": (MAIM, 44.0), "SPREAD": (SPREAD, 140.0)}   # value: the trees, and the y of each top


def _inner(nodes: list) -> list:
    """The positions of a laid-out tree where a side moves, each with who moves there."""
    return [(k, k["depth"] % 2 == 0) for k in nodes if k["children"]]


def value_picture(seen) -> str:
    """The trees C.MAIM and C.SPREAD, with at each position where a side moves the worth the learner's value gives it,
    blue where it is the course's and purple where not; a finished game holds its worth, and the moves the course's
    minimax picks are drawn thicker."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["value"]
    fn = _fn(seen)
    laid = {name: _layout(tree) for name, (tree, _) in _TREES.items()}
    got = _call(lambda: [[fn(copy.deepcopy(k["tree"]), us) for k, us in _inner(nodes)]
                         for nodes in laid.values()]) if fn else None
    if type(got) is not list or any(v is None for row in got for v in row):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = []
    right_, alt_rows, mine = 0, [], []
    for (name, (tree, y0)), nodes, values_ in zip(_TREES.items(), laid.values(), got):
        parts.append(_t(8, y0 - 18, f"C.{name}", 9, 700, ink, "start", _MONO))
        tree_parts, place = _tree_parts(nodes, 80, 300, y0, 30, _picks(nodes))
        parts += tree_parts
        for depth in sorted({k["depth"] for k, _ in _inner(nodes)}):
            parts.append(_t(8, y0 + depth * 30 + 3.5, w["state"] if depth % 2 == 0 else w["rival"], 8, 500, ink3))
        for k in nodes:
            if not k["children"]:
                x, y = place[id(k)]
                parts.append(_t(x, y + 3.5, _signed(k["tree"]), 9, 500, ink2, "middle"))
        for (k, us), v in zip(_inner(nodes), values_):
            x, y = place[id(k)]
            good = _same_values(v, value(k["tree"], us))
            right_ += good
            mine.append(v)
            shown = _signed(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else _cut(v if isinstance(v, str) else _written(v), 6)
            parts += _number_cell(x - 16, y - 5.5, shown, good, 32.0)
            alt_rows.append(f"C.{name} {k['move'] or 'top'}: {shown}")
    off = right_ < 5
    height = _foot(w, parts, 140.0 + 3 * 30 + 14, right_, off, [])
    if off:
        key = _pick(mine, {name: [_variant(code, "value")(copy.deepcopy(k["tree"]), us)
                                  for nodes in laid.values() for k, us in _inner(nodes)]
                           for name, code in (("same", _VL_SAME), ("key", _VL_KEY), ("them", _VL_THEM))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, value):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("value", lang, parts, height, off, alt_rows, note_)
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
_RACE = Named(RACE, "C.RACE")
_TRUST = Named(TRUST, "C.TRUST")
_TIE = Named(TIE, "C.TIE")
_THREE = Named(THREE, "C.THREE")
_MAIM = Named(MAIM, "C.MAIM")
_NO_MAIM = Named(NO_MAIM, "C.NO_MAIM")
_SPREAD = Named(SPREAD, "C.SPREAD")
_STABLE_NAMES = {"best": best}   # what the box of stable may use


def _named(value) -> Named:
    """A tree made up for a case, written as Python writes it."""
    return Named(value, _written(value))


def _bs(fill: str) -> str:
    return ("def best(payoff, theirs):\n    choice = \"careful\"\n    for mine in payoff:\n"
            f"        if {fill}:\n            choice = mine\n    return choice\n")


_BS_START = _bs("...")
_BS = _bs("payoff[mine][theirs] > payoff[choice][theirs]")
_BS_WORST = _bs("payoff[mine][theirs] < payoff[choice][theirs]")     # the worst answer instead of the best
_BS_ROW = _bs("payoff[theirs][mine] > payoff[theirs][choice]")       # the row of the rival's choice, not your own
_BS_TIE = _bs("payoff[mine][theirs] >= payoff[choice][theirs]")      # almost: a later choice wins a tie
_BS_START_ONLY = _bs("payoff[mine][theirs] > payoff[\"careful\"][theirs]")   # against the first choice, not the best


def _st(fill: str) -> str:
    return f"def stable(payoff, a, b):\n    return {fill}\n"


_ST_START = _st("...")
_ST = _st("best(payoff, b) == a and best(payoff, a) == b")
_ST_OR = _st("best(payoff, b) == a or best(payoff, a) == b")   # one side content is enough
_ST_HALF = _st("best(payoff, a) == b")                          # only the rival's side
_ST_ONE = _st("best(payoff, b) == a")                           # almost: only your own side
_ST_SAME = _st("a == b")                                        # the same choice on both sides


def _vl(fill: str) -> str:
    return ("def value(tree, us):\n    if type(tree) != dict:\n        return tree\n    values = []\n"
            f"    for move in tree:\n        values.append({fill})\n    if us:\n        return max(values)\n"
            "    return min(values)\n")


_VL_START = _vl("...")
_VL = _vl("value(tree[move], not us)")
_VL_SAME = _vl("value(tree[move], us)")     # the same side moves again and again
_VL_KEY = _vl("value(move, not us)")        # the name of the move instead of the tree after it
_VL_THEM = _vl("value(tree[move], False)")   # almost: after every move the rival moves, also after the rival's

_BEST_HIDDEN = [(_RACE, "fast"), (_TRUST, "fast"), (_THREE, "careful"), (_THREE, "pause"), (_THREE, "fast"),
                (_TIE, "careful"), (_TIE, "fast"), (_named({"careful": {"careful": 4, "fast": 2},
                                                           "fast": {"careful": 3, "fast": 1}}), "fast")]
_STABLE_HIDDEN = [(_RACE, "careful", "careful"), (_RACE, "fast", "careful"), (_TRUST, "careful", "careful"),
                  (_TRUST, "fast", "fast"), (_TRUST, "careful", "fast"), (_TIE, "careful", "careful"),
                  (_TIE, "fast", "fast"), (_THREE, "fast", "fast")]
_VALUE_HIDDEN = [(_SPREAD, True), (_named({"a": 1, "b": 2}), True), (_named({"a": 1, "b": 2}), False), (7, True),
                 (_named({"a": {"c": 3, "d": 5}, "b": {"e": 2, "f": 9}}), True),
                 (_named({"a": {"c": 3, "d": 5}, "b": {"e": 2, "f": 9}}), False),
                 (_named({"a": {"c": {"g": 1, "h": 6}, "d": 2}, "b": 4}), True), (_MAIM, False)]
EXERCISES = {
    "best": FunctionBox(
        name="best",
        function="best",
        start=_BS_START,
        solution=_BS,
        visible=[(_RACE, "careful"), (_TRUST, "careful")],
        hidden=_BEST_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=best_picture,
        mistakes=[
            Mistake("worst", wrong=_BS_WORST,
                    en="`{call}` gives {got}, and it should give {want}: with `<`, a choice becomes the new `choice` "
                       "when it is worth less, so you end up with the worst answer. Which sign keeps the choice that "
                       "is worth more?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `<` wordt een keuze de nieuwe `choice` bij "
                       "een kleinere waarde, en zo kom je uit bij het slechtste antwoord. Welk teken houdt de keuze "
                       "met de grootste waarde?"),
            Mistake("row", wrong=_BS_ROW,
                    en="`{call}` gives {got}, and it should give {want}: `payoff[theirs]` is the row of the rival's "
                       "choice, so you compare what the rival's choice is worth. The first key is your own choice: "
                       "which name goes there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `payoff[theirs]` is de rij van de keuze van de "
                       "rivaal, en zo vergelijk je de waarde van de keuze van de rivaal. De eerste key is je eigen "
                       "keuze: welke naam hoort daar?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is true when `mine` is worth more than `choice`, "
                            "against `theirs`.",
                      "nl": "Vervang de `...` door een voorwaarde: waar als `mine` meer waard is dan `choice`, tegen "
                            "`theirs`."},
            "arguments": _args_text("payoff, theirs", {"en": "a game and the choice of the rival",
                                                       "nl": "een spel en de keuze van de rivaal"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition compare what `mine` "
                            "and `choice` are worth, both against `theirs`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je voorwaarde de waarde van "
                            "`mine` en `choice`, allebei tegen `theirs`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. What should happen with three choices, or when two choices are worth the same?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Wat moet er gebeuren bij drie keuzes, of bij twee keuzes met dezelfde "
                             "waarde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which game is `\"fast\"` the best answer to "
                              "every choice of the rival?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk spel is `\"fast\"` het beste "
                              "antwoord op elke keuze van de rivaal?"},
        },
    ),
    "stable": FunctionBox(
        name="stable",
        function="stable",
        start=_ST_START,
        solution=_ST,
        names=_STABLE_NAMES,
        visible=[(_RACE, "fast", "fast"), (_RACE, "careful", "fast")],
        hidden=_STABLE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=stable_picture,
        mistakes=[
            Mistake("or", wrong=_ST_OR,
                    en="`{call}` gives {got}, and it should give {want}: with `or`, one side that gives its best "
                       "answer is enough, even when the other side would gain by switching. Must both choices be best "
                       "answers?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `or` is één kant met het beste antwoord "
                       "genoeg, ook als de andere kant iets wint bij een wissel. Moeten beide keuzes beste antwoorden "
                       "zijn?"),
            Mistake("half", wrong=_ST_HALF,
                    en="`{call}` gives {got}, and it should give {want}: your condition checks only whether `b` is the "
                       "best answer to `a`. Must `a` also be the best answer to `b`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde kijkt alleen of `b` het beste "
                       "antwoord is op `a`. Moet `a` ook het beste antwoord zijn op `b`?"),
            Mistake("same", wrong=_ST_SAME,
                    en="`{call}` gives {got}, and it should give {want}: `a == b` checks only whether both sides "
                       "choose the same, not whether a side would gain by switching. What does the course's `best` "
                       "give for each side?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `a == b` kijkt alleen of beide kanten "
                       "hetzelfde kiezen, niet of een kant iets wint bij een wissel. Wat geeft `best` van de course "
                       "voor elke kant?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `a` and `b` are best answers to "
                            "each other.",
                      "nl": "Vervang de `...` door een voorwaarde: `True` als `a` en `b` beste antwoorden op elkaar "
                            "zijn."},
            "arguments": _args_text("payoff, a, b", {"en": "a game and the choices of the two sides",
                                                     "nl": "een spel en de keuzes van de twee kanten"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `a` the best answer to `b`, and `b` "
                            "the best answer to `a`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `a` het beste antwoord op `b`, en `b` "
                            "het beste antwoord op `a`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Do you check both sides?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Kijk je naar beide kanten?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which game is both careful stable, and in "
                              "which not?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk spel is twee keer voorzichtig "
                              "stabiel, en in welk spel niet?"},
        },
    ),
    "value": FunctionBox(
        name="value",
        function="value",
        start=_VL_START,
        solution=_VL,
        visible=[(_MAIM, True), (_NO_MAIM, True)],
        hidden=_VALUE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=value_picture,
        mistakes=[
            Mistake("same", wrong=_VL_SAME,
                    en="`{call}` gives {got}, and it should give {want}: you pass `us` on unchanged, so the same side "
                       "moves after every move, and the rival never gets a turn. Who is to move after a move?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft `us` ongewijzigd door, en zo zet "
                       "steeds dezelfde kant en komt de rivaal nooit aan de beurt. Wie is aan zet na een zet?"),
            Mistake("key", wrong=_VL_KEY,
                    en="`{call}` gives {got}, and it should give {want}: your call gets `move`, the name of the move, "
                       "a string, and not the tree after it. Which tree comes after `move`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je aanroep krijgt `move`, de naam van de zet, "
                       "een string, en niet de boom na de zet. Welke boom komt na `move`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the worth of the tree after `move`, with the other side to move.",
                      "nl": "Vervang de `...` door de waarde van de boom na `move`, met de andere kant aan zet."},
            "arguments": _args_text("tree, us", {"en": "a game tree and who is to move",
                                                 "nl": "een spelboom en wie er aan zet is"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each call get the tree after the "
                            "move, with the other side to move?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt elke aanroep de boom na de zet, met "
                            "de andere kant aan zet?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Who is to move after a move of the rival, in a tree of three levels, or when the "
                             "rival moves first?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Wie is aan zet na een zet van de rivaal, in een boom van drie niveaus, of "
                             "als de rivaal begint?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which tree does the sprint pay, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke boom loont de sprint, en "
                              "waarom?"},
        },
    ),
}

REQUIRED = ["best", "stable", "value", "recall"]

CASES = [
    ("best", _BS_START, "empty", None),
    ("best", "", "empty", None),
    ("best", _BS, "correct", None),
    ("best", _bs("payoff[choice][theirs] < payoff[mine][theirs]"), "correct", None),
    ("best", "def best(payoff, theirs):\n    return max(payoff, key=lambda mine: payoff[mine][theirs])\n", "correct",
     None),
    ("best", _BS_WORST, "wrong", "worst"),
    ("best", _BS_ROW, "wrong", "row"),
    ("best", _BS_TIE, "almost", None),
    ("best", _BS_START_ONLY, "almost", None),
    ("best", _bs("payoff[mine][theirs] > 0"), "wrong", None),
    ("best", _bs("payoff[mine][theirs] >"), "error", None),
    ("best", _BS.replace("def best(payoff, theirs):", "def best(payoff):"), "error", "arguments"),
    ("best", _BS.replace("    return choice\n", "    answer = choice\n"), "wrong", "no-return"),
    ("best", _BS.replace("    return choice\n", "    print(choice)\n"), "wrong", "prints"),
    ("best", _BS + "    more = ...\n", "wrong", "dots-left"),
    ("best", "x = 1\n", "wrong", "no-function"),
    ("stable", _ST_START, "empty", None),
    ("stable", "", "empty", None),
    ("stable", _ST, "correct", None),
    ("stable", _st("best(payoff, a) == b and best(payoff, b) == a"), "correct", None),
    ("stable", _st("a == best(payoff, b) and b == best(payoff, a)"), "correct", None),
    ("stable", _ST_OR, "wrong", "or"),
    ("stable", _ST_HALF, "wrong", "half"),
    ("stable", _ST_SAME, "wrong", "same"),
    ("stable", _ST_ONE, "almost", None),
    ("stable", _st("best(payoff, b) != a and best(payoff, a) != b"), "wrong", None),
    ("stable", _st("best(payoff, b) == a and"), "error", None),
    ("stable", _ST.replace("def stable(payoff, a, b):", "def stable(payoff, a):"), "error", "arguments"),
    ("stable", _ST.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("stable", _ST.replace("    return best(payoff, b) == a and best(payoff, a) == b\n",
                           "    print(best(payoff, b) == a and best(payoff, a) == b)\n"), "wrong", "prints"),
    ("stable", _ST + "    more = ...\n", "wrong", "dots-left"),
    ("stable", "x = 1\n", "wrong", "no-function"),
    ("value", _VL_START, "empty", None),
    ("value", "", "empty", None),
    ("value", _VL, "correct", None),
    ("value", _vl("value(tree[move], us == False)"), "correct", None),
    ("value", _VL_SAME, "wrong", "same"),
    ("value", _VL_KEY, "wrong", "key"),
    ("value", _VL_THEM, "almost", None),
    ("value", _vl("value(tree[move], not us) + 1"), "wrong", None),
    ("value", _vl("value(tree[move], not"), "error", None),
    ("value", _VL.replace("def value(tree, us):", "def value(tree):"), "error", "arguments"),
    ("value", _VL.replace("        return max(values)\n    return min(values)\n",
                          "        answer = max(values)\n    answer = min(values)\n"), "error", None),
    ("value", _VL + "    more = ...\n", "wrong", "dots-left"),
    ("value", "x = 1\n", "wrong", "no-function"),
]
