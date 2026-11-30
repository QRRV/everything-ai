# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-vision: respond gives the response of a model of a simple cell, a filter of 3 by 3, to the
patch of an image in its receptive field, and scan slides that cell over a whole image to show where it responds.

Sources, read for this lesson:
- Lancaster University, Psychology glossary, "Primary visual cortex (V1)": "The part of cortex that receives direct
  visual input from the lateral geniculate nucleus of the thalamus"; "which in turn gets direct retinal input"; "Also
  called the striate cortex"; "located in and around the calcarine fissure in the occipital lobe"; "responds mainly
  to visual stimuli in a particular orientation".
- English Wikipedia, "Simple cell": "is a cell that responds primarily to oriented edges and gratings"; "Torsten
  Wiesel and David Hubel discovered these cells in the late 1950s."; "named these cells "simple," as opposed to
  "complex cell,""; "They have distinct excitatory and inhibitory regions."
- English Wikipedia, "Orientation selectivity": "Orientation selectivity is expressed by cells within the visual
  cortex".
- D. H. Hubel and T. N. Wiesel, "Receptive fields, binocular interaction and functional architecture in the cat's
  visual cortex", J. Physiol. 160 (1962), pp. 106-154: "Recordings were made from forty acutely prepared cats"; "The
  receptive fields of 233 of the 303 cortical cells in the present series were classified as 'simple'."; "The great
  majority of fields seem to fall naturally into two groups, which we have termed 'simple' and 'complex'."; "This orientation is a characteristic of each
  cortical cell, and may be vertical, horizontal, or oblique."
- English Wikipedia, "Two-streams hypothesis": the ventral stream "(also known as the "what pathway") leads to the
  temporal lobe"; "The dorsal stream (or, "where pathway") leads to the parietal lobe"; "the nickname of the dorsal
  stream to be updated to the "how" pathway"; "papers by Leslie Ungerleider and Mortimer Mishkin in 1982"; "from their lesion studies of monkeys – proposing the original where vs what
  distinction"; "A decade later, David Milner and Melvyn A. Goodale in 1992, developed this further."; "visual
  agnosic patient D.F."; "offer a more complex account than a simple separation of function into two-streams".
- Lancaster University, Psychology glossary, "Two visual systems hypothesis": "a ventral stream for the perception of
  'what' and a dorsal stream dedicated to resolving the issue of 'how'"; "patient D.F. who suffered from visual form
  agnosia".
- English Wikipedia, "Neocognitron": "a hierarchical, multilayered artificial neural network proposed by Kunihiko
  Fukushima in 1979"; "The neocognitron was inspired by the model proposed by Hubel & Wiesel in 1959."; "the most
  important of which are called S-cells and C-cells"; "served as the inspiration for convolutional neural networks".

The patches, the images and the filters of -1, 0 and 1 are made up for this lesson, as a model of a simple cell: a
real cell does not add up nine numbers. Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-vision"
LANGS = ("en", "nl")
# ======== the course's data and functions =================================================================================


class Grid(list):
    """A grid of rows that shows itself by its name, as the check writes the call: respond(PATCH_RISING, RISING)."""

    def __init__(self, name: str, rows: list):
        super().__init__([list(row) for row in rows])
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return Grid(self.name, [list(row) for row in self])


# The filters of four model cells, each for an edge at one orientation: -1 where light holds the cell back, 1 where light
# makes it respond, 0 where light makes no difference. Made up for this lesson.
RISING = Grid("RISING", [[-1, -1, 0], [-1, 0, 1], [0, 1, 1]])            # an edge like /, light below it
FALLING = Grid("FALLING", [[0, -1, -1], [1, 0, -1], [1, 1, 0]])          # an edge like \, light below it
VERTICAL = Grid("VERTICAL", [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])        # an edge like |, light to the right
HORIZONTAL = Grid("HORIZONTAL", [[-1, -1, -1], [0, 0, 0], [1, 1, 1]])    # an edge like -, light below it
CELLS = {"RISING": RISING, "VERTICAL": VERTICAL, "HORIZONTAL": HORIZONTAL, "FALLING": FALLING}

# Patches of 3 by 3 pixels, 1 for light and 0 for dark.
PATCH_RISING = Grid("PATCH_RISING", [[0, 0, 0], [0, 0, 1], [0, 1, 1]])
PATCH_VERTICAL = Grid("PATCH_VERTICAL", [[0, 0, 1], [0, 0, 1], [0, 0, 1]])
PATCH_HORIZONTAL = Grid("PATCH_HORIZONTAL", [[0, 0, 0], [0, 0, 0], [1, 1, 1]])
PATCH_PLAIN = Grid("PATCH_PLAIN", [[1, 1, 1], [1, 1, 1], [1, 1, 1]])
PATCH_GRAY = Grid("PATCH_GRAY", [[2, 5, 9], [1, 4, 8], [0, 3, 7]])

# Images: a slope that rises from bottom left to top right, a mountain, a plain light square, and a vertical edge.
SLOPE = Grid("SLOPE", [[1 if r + c >= 5 else 0 for c in range(6)] for r in range(6)])
MOUNTAIN = Grid("MOUNTAIN", [[0, 0, 0, 0, 0, 0, 0, 0],
                             [0, 0, 0, 1, 1, 0, 0, 0],
                             [0, 0, 1, 1, 1, 1, 0, 0],
                             [0, 1, 1, 1, 1, 1, 1, 0],
                             [1, 1, 1, 1, 1, 1, 1, 1],
                             [1, 1, 1, 1, 1, 1, 1, 1],
                             [1, 1, 1, 1, 1, 1, 1, 1],
                             [1, 1, 1, 1, 1, 1, 1, 1]])
PLAIN = Grid("PLAIN", [[1] * 4 for _ in range(4)])
WALL = Grid("WALL", [[0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1]])
SMALL = Grid("SMALL", [[0, 0, 0], [0, 0, 1], [0, 1, 1]])


def respond(patch, kernel):
    """The response of a model cell with this filter to a patch of 3 by 3: each pixel times the filter's number at the
    same place, added up."""
    total = 0
    for r in range(3):
        for c in range(3):
            total = total + patch[r][c] * kernel[r][c]
    return total


def scan(image, kernel):
    """The response of the cell at every place of a square image: a map of len(image) - 2 rows and columns."""
    size = len(image) - 2
    rows = []
    for r in range(size):
        row = []
        for c in range(size):
            patch = []
            for i in range(3):
                patch.append(image[r + i][c:c + 3])
            row.append(respond(patch, kernel))
        rows.append(row)
    return rows


def numbers() -> dict:
    """The numbers the lesson's text names."""
    return {
        "rising": [respond(PATCH_RISING, k) for k in CELLS.values()],
        "vertical": [respond(PATCH_VERTICAL, k) for k in CELLS.values()],
        "plain": respond(PATCH_PLAIN, RISING),
        "slope": scan(SLOPE, RISING),
        "mountain_rising": scan(MOUNTAIN, RISING),
        "mountain_falling": scan(MOUNTAIN, FALLING),
        "example": (0, 3, 3),
        "cells": (233, 303),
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
        "boxes": [("eye", "retina"), ("thalamus", "LGN"), ("V1", "edges"), ("parietal lobe", "where and how"),
                  ("temporal lobe", "what")],
        "streams": ("dorsal stream", "ventral stream"),
        "alt": "The path of what you see, from left to right: the retina of the eye, the thalamus with its LGN, and V1, "
               "where cells respond to edges. From V1, the dorsal stream goes up to the parietal lobe, for where things "
               "are and how to act on them, and the ventral stream goes down to the temporal lobe, for what they are.",
    },
    "nl": {
        "boxes": [("oog", "netvlies"), ("thalamus", "LGN"), ("V1", "randen"), ("wandbeenkwab", "waar en hoe"),
                  ("slaapkwab", "wat")],
        "streams": ("dorsale stroom", "ventrale stroom"),
        "alt": "De weg van wat je ziet, van links naar rechts: het netvlies van het oog, de thalamus met de LGN, en V1, "
               "waar cellen reageren op randen. Vanuit V1 gaat de dorsale stroom omhoog naar de wandbeenkwab, voor waar "
               "dingen zijn en hoe je erop reageert, en de ventrale stroom omlaag naar de slaapkwab, voor wat dingen zijn.",
    },
}


def _arrow(x1: float, y1: float, x2: float, y2: float, stroke: str) -> str:
    """A line from (x1, y1) to (x2, y2) with a small head at its end."""
    dx, dy = x2 - x1, y2 - y1
    size = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / size, dy / size
    a = (x2 - 5 * ux + 2.6 * uy, y2 - 5 * uy - 2.6 * ux)
    b = (x2 - 5 * ux - 2.6 * uy, y2 - 5 * uy + 2.6 * ux)
    head = f'<polygon points="{x2:.1f},{y2:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" style="fill:{stroke}"/>'
    return _line(x1, y1, x2 - 4 * ux, y2 - 4 * uy, stroke, 1.3) + head


def _box(x: float, y: float, w: float, h: float, name: str, role: str, strong: bool) -> str:
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    return (_rect(x, y, w, h, "none", ink if strong else ink2)
            + _t(x + w / 2, y + h / 2 - 2, name, 8, 700, ink, "middle")
            + _t(x + w / 2, y + h / 2 + 8, role, 7, 400, ink2, "middle"))


def idea_picture(lang: str) -> str:
    """The path from the eye to the two streams, as boxes and arrows (ink only)."""
    w = IDEA_TEXT[_lang(lang)]
    ink2 = "var(--ea-ink-2)"
    (eye, retina), (thal, lgn), (v1, edges), (par, where), (tem, what) = w["boxes"]
    dorsal, ventral = w["streams"]
    mid, h = 62.0, 30.0
    parts = [
        _box(4, mid - h / 2, 52, h, eye, retina, False),
        _arrow(56, mid, 72, mid, ink2),
        _box(72, mid - h / 2, 52, h, thal, lgn, False),
        _arrow(124, mid, 140, mid, ink2),
        _box(140, mid - h / 2, 48, h, v1, edges, True),
        _box(240, 8, 86, h, par, where, False),
        _box(240, 86, 86, h, tem, what, False),
        _arrow(188, mid - 6, 240, 8 + h / 2, ink2),
        _arrow(188, mid + 6, 240, 86 + h / 2, ink2),
        _t(206, 22, dorsal, 7, 600, ink2, "middle"),
        _t(206, 110, ventral, 7, 600, ink2, "middle"),
    ]
    return _svg(124, w["alt"], parts)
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
        "respond": {
            "title": "Your respond() for four cells and two patches",
            "intro": "Each bar is what your `respond` gives for one of the four cells, `RISING`, `VERTICAL`, `HORIZONTAL` and `FALLING`, looking at the patch on the left: a rising edge at the top, a vertical edge at the bottom. A solid square is a pixel where light falls.",
            "none": "Once your `respond` gives back a number for these patches and cells, the bars appear here.",
            "right": "Right: each patch makes one cell respond most, the cell whose filter has the orientation of the edge. Which cell responds most to the vertical edge, and which one gives a number below zero?",
            "off": "Some bars differ from the course's, drawn as dashed boxes. Does your `total` add up each pixel times the filter's number at the same place?",
        },
        "scan": {
            "title": "Your scan() of a mountain",
            "intro": "On the left, the made-up image `MOUNTAIN`, with a solid square where light falls. Beside it, the maps your `scan` gives for the cell `RISING` and the cell `FALLING`: the fuller the color of a square, the stronger the response at that place.",
            "none": "Once your `scan` gives back a map of 6 rows of 6 numbers for `MOUNTAIN`, the maps appear here.",
            "right": "Right: the cell `RISING` responds only along the side of the mountain that rises, and `FALLING` only along the side that falls. Where does neither cell respond, and why?",
            "off": "Some squares differ from the course's, drawn with a dashed edge and their number in another color. Does your `patch` hold the 3 rows of 3 pixels that start at row `r` and column `c`?",
        },
        "alt_respond": "Your respond for each cell: {rows}",
        "alt_scan": "The maps of your scan: {rows}",
        "alt_row": "{label}: {value}",
    },
    "nl": {
        "respond": {
            "title": "Je respond() voor vier cellen en twee stukjes",
            "intro": "Elke balk is wat je `respond` teruggeeft voor een van de vier cellen, `RISING`, `VERTICAL`, `HORIZONTAL` en `FALLING`, bij het stukje links: bovenaan een stijgende rand, onderaan een verticale rand. Een gevuld vakje is een pixel waar licht op valt.",
            "none": "Zodra je `respond` voor deze stukjes en cellen een getal teruggeeft, verschijnen hier de balken.",
            "right": "Goed: elk stukje laat één cel het sterkst reageren, de cel met een filter in de richting van de rand. Welke cel reageert het sterkst op de verticale rand, en welke cel geeft een getal onder nul?",
            "off": "Sommige balken wijken af van de course; de course staat als gestippeld kader. Telt je `total` elke pixel keer het getal van het filter op dezelfde plek op?",
        },
        "scan": {
            "title": "Je scan() van een berg",
            "intro": "Links de verzonnen afbeelding `MOUNTAIN`, met een gevuld vakje waar licht op valt. Ernaast de kaarten die je `scan` teruggeeft voor de cel `RISING` en de cel `FALLING`: hoe voller een vakje, hoe sterker de cel daar reageert.",
            "none": "Zodra je `scan` voor `MOUNTAIN` een kaart van 6 rijen van 6 getallen teruggeeft, verschijnen hier de kaarten.",
            "right": "Goed: de cel `RISING` reageert alleen langs de kant van de berg die stijgt, en `FALLING` alleen langs de kant die daalt. Waar reageert geen van beide cellen, en waarom?",
            "off": "Sommige vakjes wijken af van de course: met een gestippelde rand en het getal in een andere kleur. Bevat je `patch` de 3 rijen van 3 pixels die beginnen bij rij `r` en kolom `c`?",
        },
        "alt_respond": "Je respond voor elke cel: {rows}",
        "alt_scan": "De kaarten van je scan: {rows}",
        "alt_row": "{label}: {value}",
    },
}


def _is_number(v) -> bool:
    return type(v) in (int, float) and v == v and abs(v) < 1e12


def _num(v: float, lang: str) -> str:
    """A whole number as it is, any other number with 2 decimals and a decimal comma in Dutch."""
    text_ = str(v) if type(v) is int or float(v).is_integer() else f"{v:.2f}"
    text_ = text_[:-2] if type(v) is float and text_.endswith(".0") else text_
    return text_.replace(".", ",") if lang == "nl" else text_


def _same(a: float, b: float) -> bool:
    return abs(a - b) <= 1e-9


def _pixels(x: float, y: float, grid: list, size: float) -> list:
    """A grid of 0 and 1 as squares: solid where light falls, faint where it does not."""
    parts = []
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            fill = "var(--ea-ink-3)" if v else "none"
            parts.append(_rect(x + c * size, y + r * size, size - 1, size - 1, fill, "var(--ea-line)", rx=1))
    return parts


_RX0, _RZERO, _RUNIT = 128.0, 218.0, 20.0   # the bars of respond: where the labels end, where zero is, pixels per 1


def _rx(v: float) -> float:
    v = sorted([-4.0, v, 4.0])[1]   # a response beyond the plot stops at its edge
    return _RZERO + _RUNIT * v


def respond_svg(got: dict, lang: str) -> tuple:
    """Per patch, the patch and a bar per cell with the learner's response; the course's dashed where it differs."""
    words_ = YOURS_TEXT[lang]
    ink, ink2, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-line)"
    parts, rows, off = [], [], False
    top = 10.0
    for patch in (PATCH_RISING, PATCH_VERTICAL):
        parts.append(_t(8, top + 2, patch.name, 7, 600, ink2, "start", _MONO))
        parts.extend(_pixels(8, top + 8, patch, 11))
        y0 = top + 6
        parts.append(_line(_RZERO, y0 - 2, _RZERO, y0 + 4 * 14 - 2, line, 1))
        for k, (name, kernel) in enumerate(CELLS.items()):
            y = y0 + k * 14
            g, c = got[(patch.name, name)], respond(patch, kernel)
            differs = not _same(g, c)
            off = off or differs
            parts.append(_t(_RX0, y + 7.5, name, 7, 600, ink, "end", _MONO))
            if differs:
                # the course's bar, dashed; a course value of 0 still shows as a thin dashed box at zero
                x, width = sorted([_rx(0), _rx(c)])[0], abs(_rx(c) - _rx(0))
                if width < 2:
                    x, width = _rx(0) - 1, 2
                parts.append(_rect(x, y + 1, width, 9, "none", "var(--ea-ink-3)", "2 1.5", 1))
            parts.append(_rect(sorted([_rx(0), _rx(g)])[0], y + 2, abs(_rx(g) - _rx(0)), 7, "var(--ea-pred)", rx=1))
            value = _num(g, lang)
            anchor_x = _rx(g) + (4 if g >= 0 else -4)
            parts.append(_t(anchor_x, y + 7.5, value, 7.5, 700, "var(--ea-loss-text)" if differs else "var(--ea-pred)",
                            "start" if g >= 0 else "end"))
            rows.append(words_["alt_row"].format(label=f"{patch.name}, {name}", value=value))
        top = y0 + 4 * 14 + 12
    for v in (-3, 0, 3):
        parts.append(_t(_rx(v), top - 2, str(v), 7, 400, ink2, "middle"))
    return _svg(top + 4, words_["alt_respond"].format(rows="; ".join(rows)), parts), off


def respond_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["respond"]
    fn = _fn(seen)

    def run_():
        out = {}
        for patch in (PATCH_RISING, PATCH_VERTICAL):
            for name, kernel in CELLS.items():
                value = fn(copy.deepcopy(patch), copy.deepcopy(kernel))
                if not _is_number(value):
                    raise ValueError("not a number")
                out[(patch.name, name)] = value
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = respond_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def _map(x: float, y: float, got: list, want: list, size: float, lang: str) -> tuple:
    """A map of responses as squares, stronger for a stronger response; the course's dashed edge where it differs."""
    parts, off = [], False
    for r, (grow, wrow) in enumerate(zip(got, want)):
        for c, (g, w_) in enumerate(zip(grow, wrow)):
            differs = not _same(g, w_)
            off = off or differs
            cx, cy = x + c * size, y + r * size
            strength = sorted([0.0, g / 3, 1.0])[1]
            parts.append(_rect(cx, cy, size - 1, size - 1, "none", "var(--ea-line)", rx=1))
            if strength > 0:
                parts.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{size - 1:.1f}" height="{size - 1:.1f}" rx="1" '
                             f'style="fill:var(--ea-pred);fill-opacity:{strength:.2f}"/>')
            if differs:
                parts.append(_rect(cx + 1, cy + 1, size - 3, size - 3, "none", "var(--ea-ink-3)", "2 1.5", 1))
            if differs or g:
                color = "var(--ea-loss-text)" if differs else "var(--ea-ink)"
                parts.append(_t(cx + size / 2 - 0.5, cy + size / 2 + 2.5, _num(g, lang), 7, 700, color, "middle"))
    return parts, off


def scan_svg(got: dict, lang: str) -> tuple:
    """The image MOUNTAIN, and the learner's map for RISING and FALLING beside it."""
    words_ = YOURS_TEXT[lang]
    ink2 = "var(--ea-ink-2)"
    parts = [_t(8, 10, MOUNTAIN.name, 7, 600, ink2, "start", _MONO)]
    parts.extend(_pixels(8, 16, MOUNTAIN, 11))
    off, rows = False, []
    for k, name in enumerate(("RISING", "FALLING")):
        x = 118 + k * 108
        parts.append(_t(x, 10, name, 7, 600, ink2, "start", _MONO))
        more, differs = _map(x, 18, got[name], scan(MOUNTAIN, CELLS[name]), 14, lang)
        parts.extend(more)
        off = off or differs
        rows.append(words_["alt_row"].format(label=name, value=" / ".join(
            " ".join(_num(v, lang) for v in row) for row in got[name])))
    return _svg(112, words_["alt_scan"].format(rows="; ".join(rows)), parts), off


def _is_map(value, size: int) -> bool:
    return (type(value) is list and len(value) == size
            and all(type(row) is list and len(row) == size and all(_is_number(v) for v in row) for row in value))


def scan_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["scan"]
    fn = _fn(seen)

    def run_():
        out = {}
        for name in ("RISING", "FALLING"):
            value = fn(copy.deepcopy(MOUNTAIN), copy.deepcopy(CELLS[name]))
            if not _is_map(value, 6):
                raise ValueError("not a map")
            out[name] = value
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = scan_svg(got, lang)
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

# exercise 1: respond
_R_HEAD = ("def respond(patch, kernel):\n"
           "    total = 0\n"
           "    for r in range(3):\n"
           "        for c in range(3):\n")
_R_END = "    return total\n"


def _rg(fill: str) -> str:
    return _R_HEAD + f"            total = total + {fill}\n" + _R_END


_R_START = _rg("...")
_R = _rg("patch[r][c] * kernel[r][c]")
_R_PIXELS = _rg("patch[r][c]")
_R_FILTER = _rg("kernel[r][c]")
_R_TURNED = _rg("patch[c][r] * kernel[r][c]")

# exercise 2: scan
_N_HEAD = ("def scan(image, kernel):\n"
           "    size = len(image) - 2\n"
           "    rows = []\n"
           "    for r in range(size):\n"
           "        row = []\n"
           "        for c in range(size):\n"
           "            patch = []\n"
           "            for i in range(3):\n")
_N_END = ("            row.append(respond(patch, kernel))\n"
          "        rows.append(row)\n"
          "    return rows\n")


def _ng(fill: str) -> str:
    return _N_HEAD + f"                patch.append({fill})\n" + _N_END


_N_START = _ng("...")
_N = _ng("image[r + i][c:c + 3]")
_N_TOP = _ng("image[i][c:c + 3]")
_N_LEFT = _ng("image[r + i][0:3]")
_N_ONE = _ng("image[r][c:c + 3]")
_N_TURNED = _ng("image[c + i][r:r + 3]")

EXERCISES = {
    "respond": FunctionBox(
        name="respond",
        function="respond",
        start=_R_START,
        solution=_R,
        visible=[(PATCH_RISING, RISING), (PATCH_RISING, VERTICAL), (PATCH_PLAIN, RISING)],
        hidden=[(PATCH_VERTICAL, VERTICAL), (PATCH_VERTICAL, HORIZONTAL), (PATCH_VERTICAL, FALLING),
                (PATCH_HORIZONTAL, HORIZONTAL), (PATCH_HORIZONTAL, VERTICAL), (PATCH_RISING, FALLING),
                (PATCH_GRAY, RISING), (PATCH_GRAY, VERTICAL)],
        python_values=True,
        first=[_DOTS],
        picture=respond_picture,
        mistakes=[
            Mistake("pixels", wrong=_R_PIXELS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the light in the patch added up, as if the filter were not there. What should each pixel be multiplied by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat is het licht in het stukje bij elkaar opgeteld, alsof het filter er niet is. Waarmee hoort elke pixel vermenigvuldigd te worden?"),
            Mistake("filter", wrong=_R_FILTER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: that is the filter's numbers added up, which make 0 for every filter, whatever the patch shows. Where does the light of the patch come in?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: dat zijn de getallen van het filter bij elkaar opgeteld, en dat geeft 0 voor elk filter, wat het stukje ook laat zien. Waar komt het licht van het stukje erbij?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what the pixel at row `r` and column `c` adds to the response.",
                      "nl": "Vervang de `...` door wat de pixel in rij `r` en kolom `c` bijdraagt aan de reactie."},
            "arguments": {"en": "The check calls `{call}`, with a patch and a filter, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(patch, kernel)`?",
                          "nl": "De check roept `{call}` aan, met een stukje en een filter, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(patch, kernel)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `total` add up each pixel times the filter's number at the same place?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je `total` elke pixel keer het getal van het filter op dezelfde plek op?"},
            "almost": {"en": "Right for the cases the check shows first, where the patch looks the same when you swap its rows and columns. But `{call}` gives `{got}`, and it should give `{want}`. Do the row `r` and the column `c` stand in the same order for the patch and for the filter?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar het stukje er hetzelfde uitziet als je de rijen en kolommen omwisselt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Staan de rij `r` en de kolom `c` voor het stukje en voor het filter in dezelfde volgorde?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return total`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which cell responds most to each patch?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke cel reageert het sterkst op elk stukje?"},
        },
    ),
    "scan": FunctionBox(
        name="scan",
        function="scan",
        start=_N_START,
        solution=_N,
        names={"respond": respond},
        visible=[(SLOPE, RISING), (SLOPE, VERTICAL), (PLAIN, RISING)],
        hidden=[(MOUNTAIN, RISING), (MOUNTAIN, FALLING), (WALL, VERTICAL), (WALL, HORIZONTAL), (SMALL, RISING),
                (MOUNTAIN, HORIZONTAL)],
        python_values=True,
        first=[_DOTS],
        picture=scan_picture,
        mistakes=[
            Mistake("top", wrong=_N_TOP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: every row of your map is the same, because each `patch` takes the top 3 rows of the image, whatever `r` is. Which row of the image should a patch start at?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elke rij van je kaart is gelijk, omdat elke `patch` de bovenste 3 rijen van de afbeelding neemt, wat `r` ook is. Bij welke rij van de afbeelding hoort een stukje te beginnen?"),
            Mistake("left", wrong=_N_LEFT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: every number in a row of your map is the same, because each `patch` takes the 3 columns on the left, whatever `c` is. Which column should a patch start at?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elk getal in een rij van je kaart is gelijk, omdat elke `patch` de 3 kolommen links neemt, wat `c` ook is. Bij welke kolom hoort een stukje te beginnen?"),
            Mistake("one-row", wrong=_N_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: each `patch` holds the same row of the image 3 times, because `i` does not come in. Which rows of the image belong to a patch that starts at row `r`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elke `patch` bevat 3 keer dezelfde rij van de afbeelding, omdat `i` niet meedoet. Welke rijen van de afbeelding horen bij een stukje dat begint bij rij `r`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with row `i` of the patch: 3 pixels of the image, starting at row `r` and column `c`.",
                      "nl": "Vervang de `...` door rij `i` van het stukje: 3 pixels van de afbeelding, vanaf rij `r` en kolom `c`."},
            "arguments": {"en": "The check calls `{call}`, with an image and a filter, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(image, kernel)`?",
                          "nl": "De check roept `{call}` aan, met een afbeelding en een filter, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(image, kernel)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does each `patch` hold the 3 rows of 3 pixels that start at row `r` and column `c`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Bevat elke `patch` de 3 rijen van 3 pixels die beginnen bij rij `r` en kolom `c`?"},
            "almost": {"en": "Right for the cases the check shows first, where the image looks the same when you swap its rows and columns. But `{call}` gives `{got}`, and it should give `{want}`. Which of `r` and `c` picks the row of the image, and which one the columns?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar de afbeelding er hetzelfde uitziet als je de rijen en kolommen omwisselt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Welke van `r` en `c` kiest de rij van de afbeelding, en welke de kolommen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return rows`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return rows`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: along which side of the mountain does each cell respond?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: langs welke kant van de berg reageert elke cel?"},
        },
    ),
}

# The lesson is done when these are correct. "streams" is the choice question at the end.
REQUIRED = ["respond", "scan", "streams"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("respond", _R_START, "empty", None),
    ("respond", "", "empty", None),
    ("respond", _R, "correct", None),
    ("respond", _rg("kernel[r][c] * patch[r][c]"), "correct", None),
    ("respond", _rg("patch[c][r] * kernel[c][r]"), "correct", None),
    ("respond", _R_PIXELS, "wrong", "pixels"),
    ("respond", _rg("patch[r][c] + kernel[r][c]"), "wrong", "pixels"),
    ("respond", _R_FILTER, "wrong", "filter"),
    ("respond", _R_TURNED, "almost", None),
    ("respond", _rg("patch[r][c] * kernel[r][c] * 2"), "wrong", None),
    ("respond", _rg("patch[r][c] * kernal[r][c]"), "error", None),
    ("respond", _R.replace("def respond(patch, kernel):", "def respond(patch):"), "error", "arguments"),
    ("respond", _R.replace(_R_END, "    if total < -100:\n    " + _R_END), "wrong", "unreached"),
    ("respond", _R.replace(_R_END, "    result = total\n"), "wrong", "no-return"),
    ("respond", _R.replace(_R_END, "    print(total)\n"), "wrong", "prints"),
    ("respond", _R.replace(_R_END, "    extra = ...\n" + _R_END), "wrong", "dots-left"),
    ("respond", "x = 1\n", "wrong", "no-function"),
    ("scan", _N_START, "empty", None),
    ("scan", "", "empty", None),
    ("scan", _N, "correct", None),
    ("scan", _ng("image[i + r][c:3 + c]"), "correct", None),
    ("scan", _ng("[image[r + i][c], image[r + i][c + 1], image[r + i][c + 2]]"), "correct", None),
    ("scan", _N_TOP, "wrong", "top"),
    ("scan", _N_LEFT, "wrong", "left"),
    ("scan", _N_ONE, "wrong", "one-row"),
    ("scan", _N_TURNED, "almost", None),
    ("scan", _ng("image[r + i][c:c + 3][::-1]"), "wrong", None),
    ("scan", _ng("imgae[r + i][c:c + 3]"), "error", None),
    ("scan", _N.replace("def scan(image, kernel):", "def scan(image):"), "error", "arguments"),
    ("scan", _N.replace("    return rows\n", "    if size < 0:\n        return rows\n"), "wrong", "unreached"),
    ("scan", _N.replace("    return rows\n", "    result = rows\n"), "wrong", "no-return"),
    ("scan", _N.replace("    return rows\n", "    print(rows)\n"), "wrong", "prints"),
    ("scan", _N.replace("    return rows\n", "    extra = ...\n    return rows\n"), "wrong", "dots-left"),
    ("scan", "x = 1\n", "wrong", "no-function"),
]
