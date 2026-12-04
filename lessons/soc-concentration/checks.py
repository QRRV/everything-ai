# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-concentration: hhi gives the Herfindahl index of a market, the sum of the squared market
shares in percent; level names how concentrated a market is by that index; merged gives the shares of a market after
two of its firms merge.

Sources, read on 4 December 2026.
- Synergy Research Group, John Dinsdale, 19 November 2025,
  https://srgresearch.com/articles/cloud-market-share-trends-big-three-together-hold-63-while-oracle-and-the-neoclouds-inch-higher:
  "Amazon, Microsoft and Google together accounted for 63% of enterprise spending on cloud infrastructure services in
  Q3."; "In Q3 their worldwide market shares were 29%, 20% and 13% respectively."; the revenues of the quarter were
  106.9 billion dollars, and those of the last twelve months 390 billion dollars; "third-placed Google remains nearly
  four times the size of fourth-placed Alibaba".
- US Department of Justice, Antitrust Division, Herfindahl-Hirschman Index, updated 17 January 2024,
  https://www.justice.gov/atr/Herfindahl-hirschman-index: the HHI is "calculated by squaring the market share of each
  firm competing in the market and then summing the resulting numbers."; "for example, for a market consisting of four
  firms with shares of 30, 30, 20, and 20 percent, the HHI is 2,600"; it reaches "10,000 points when a market is
  controlled by a single firm."; the agencies "consider markets in which the HHI is between 1,000 and 1,800 points to
  be moderately concentrated" and "consider markets in which the HHI is in excess of 1,800 points to be highly
  concentrated."; mergers that "increase the HHI by more than 100 points in highly concentrated markets are presumed
  likely to enhance market power". The page gives no name for an index below 1,000; the course calls it low.
- Harvard Gazette, John Laidler, 4 March 2019,
  https://news.harvard.edu/gazette/story/2019/03/harvard-professor-says-surveillance-capitalism-is-undermining-democracy/,
  on the book The Age of Surveillance Capitalism (2019) by Shoshana Zuboff: surveillance capitalism is "the unilateral
  claiming of private human experience as free raw material for translation into behavioral data"; "These data are
  then computed and packaged as prediction products and sold into behavioral futures markets"; "It was Google that
  first learned how to capture surplus behavioral data, more than what they needed for services".
- Nick Couldry and Ulises A. Mejias, The Costs of Connection, Stanford University Press, 2019, preface,
  https://sup.org/books/sociology/costs-connection/excerpt/preface: data colonialism is "an emerging order for the
  appropriation of human life so that data can be continuously extracted from it for profit"; "instead of natural
  resources and labor, what is now being appropriated is human life through its conversion into data".
- AI Now Institute, Computational Power and AI, https://ainowinstitute.org/publication/policy/computational-power-and-ai:
  "The overwhelming trajectory of AI development over the past decade has trended toward larger and larger scale";
  power over compute lies with "the small handful of companies which have amassed control over these resources";
  "small companies must secure compute credits or make other contractual arrangements with Big Tech firms"; "Talent
  is thus a significant barrier to entry related to high compute costs."

The shares in CLOUD are the rounded shares of Synergy for the third quarter of 2025. The firms and shares in TREES
and in the other markets of the cases are made up by the course, and so are the mergers. The pictures show the
learner's values with html.escape.
"""


import ast
import copy
import html
import math
import re

import numpy as np
import pandas as pd

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-concentration"
LANGS = ("en", "nl")

# the worldwide market for cloud infrastructure services in the third quarter of 2025: the shares of the three largest
# providers, in percent, rounded (Synergy Research Group); together the three had 63%, and the rounded shares add up
# to 62
CLOUD = {"Amazon": 29, "Microsoft": 20, "Google": 13}
REST = 100 - sum(CLOUD.values())   # 38: all other providers together, by the rounded shares
BIGGEST_REST = 4                    # the fourth, Alibaba, rounded up: Google is nearly four times its size

# a made-up market of seven firms, named after trees
TREES = {"Ash": 20, "Birch": 20, "Cedar": 15, "Elm": 15, "Oak": 10, "Pine": 10, "Yew": 10}

# the example of the Department of Justice: four firms with 30, 30, 20 and 20 percent, 2,600 points
FOUR = {"A": 30, "B": 30, "C": 20, "D": 20}

# a made-up market of ten firms of 10% each
TEN = {f"F{k}": 10 for k in range(1, 11)}

# the thresholds of the US Department of Justice, in points of the Herfindahl index
HIGH = 1800        # above this, a market is highly concentrated
MODERATE = 1000    # from this up to HIGH, a market is moderately concentrated; below it, the course says low
RISE = 100         # a merger that raises the index by more than this, in a highly concentrated market, is presumed to
                   # enhance market power
MONOPOLY = 10000   # the index of a market with one firm: 100 squared


def hhi(shares):
    total = 0
    for firm, share in shares.items():
        total = total + share ** 2
    return total


def level(index):
    if index > 1800:
        return "high"
    if index >= 1000:
        return "moderate"
    return "low"


def merged(shares, a, b):
    out = {}
    for firm, share in shares.items():
        if firm != b:
            out[firm] = share
    out[a] = shares[a] + shares[b]
    return out


def rest_most(rest: int, biggest: int) -> int:
    """The most points that a rest of the market can add to the index when no firm in it has more than `biggest`
    percent: as many firms of `biggest` as fit, and one with what is left."""
    return (rest // biggest) * biggest ** 2 + (rest % biggest) ** 2


CLOUD_HHI = hhi(CLOUD)                                     # 1410: the three largest alone
CLOUD_MOST = CLOUD_HHI + rest_most(REST, BIGGEST_REST)     # 1558: with the rest as large as it can be
TREES_HHI = hhi(TREES)                                     # 1550
TREES_MERGED = merged(TREES, "Cedar", "Elm")               # Cedar and Elm become one firm of 30%
CLOUD_MERGED = merged(CLOUD, "Microsoft", "Google")       # a made-up merger: one firm of 33%


def numbers() -> dict:
    """The numbers the text uses, worked out from the shares."""
    return {
        "cloud": CLOUD_HHI,
        "together": sum(CLOUD.values()),
        "rest": REST,
        "rest_most": rest_most(REST, BIGGEST_REST),
        "cloud_most": CLOUD_MOST,
        "levels": (level(CLOUD_HHI), level(CLOUD_MOST)),
        "squares": {f: s ** 2 for f, s in CLOUD.items()},
        "four": hhi(FOUR),
        "trees": TREES_HHI,
        "trees_merged": hhi(TREES_MERGED),
        "trees_rise": hhi(TREES_MERGED) - TREES_HHI,
        "trees_levels": (level(TREES_HHI), level(hhi(TREES_MERGED))),
        "cloud_merged": hhi(CLOUD_MERGED),
        "cloud_rise": hhi(CLOUD_MERGED) - CLOUD_HHI,
        "cloud_merged_level": level(hhi(CLOUD_MERGED)),
        "share_fill": round(hhi(CLOUD) / MONOPOLY * 100, 1),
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
        "title": "How concentrated is the cloud? Squares of the shares",
        "firm": "{firm}, {share}%: {share} × {share} = {points}",
        "rest": ("{rest}% others, each at most {big}%:", "at most {n} × {sq} + {r} × {r} = {points}"),
        "sum": ("together: {low} to {high}", "of {top} points"),
        "frame": "the frame: one firm with 100%, 100 × 100 = {top}",
        "levels": ("low", "moderate", "high"),
        "cloud": "cloud: {low} to {high}",
        "source": ("Shares: Synergy Research Group, third quarter of 2025.",
                   "Thresholds: the US Department of Justice."),
        "alt": "A frame of 100 by 100 stands for a market held by one firm: {top} points. Inside it, a square for "
               "each of the three largest cloud providers in the third quarter of 2025, with its share as its side: "
               "{rows}. Small dashed squares of {big} by {big} show the other {rest}% at most, {most} points. "
               "Together, the squares fill {low} to {high} of the {top} points. Below, a scale of the Herfindahl "
               "index from 0 to 3,000, with low below 1,000, moderate from 1,000 to 1,800 and high above 1,800; the "
               "cloud lies from {low} to {high}, in the moderate part.",
    },
    "nl": {
        "title": "Hoe geconcentreerd is de cloud? Vierkanten van aandelen",
        "firm": "{firm}, {share}%: {share} × {share} = {points}",
        "rest": ("{rest}% overige, elk hoogstens {big}%:", "hoogstens {n} × {sq} + {r} × {r} = {points}"),
        "sum": ("samen: {low} tot {high}", "van de {top} punten"),
        "frame": "het kader: één bedrijf met 100%, 100 × 100 = {top}",
        "levels": ("gering", "matig", "sterk"),
        "cloud": "cloud: {low} tot {high}",
        "source": ("Aandelen: Synergy Research Group, derde kwartaal 2025.",
                   "Grenzen: het ministerie van Justitie van de VS."),
        "alt": "Een kader van 100 bij 100 staat voor een markt in handen van één bedrijf: {top} punten. Daarin een "
               "vierkant voor elk van de drie grootste cloudaanbieders in het derde kwartaal van 2025, met het "
               "aandeel als zijde: {rows}. Kleine gestippelde vierkanten van {big} bij {big} tonen de overige {rest}% "
               "op zijn hoogst, {most} punten. Samen vullen de vierkanten {low} tot {high} van de {top} punten. "
               "Onder het kader een schaal van de Herfindahl-index van 0 tot 3.000, met gering onder 1.000, matig "
               "van 1.000 tot 1.800 en sterk boven 1.800; de cloud ligt van {low} tot {high}, in het matige deel.",
    },
}


def _pts(n: float, lang: str) -> str:
    """A number of points as the language writes it: 1,410 in English, 1.410 in Dutch."""
    text_ = f"{n:,.0f}" if n == int(n) else f"{n:,.1f}"
    return text_.replace(",", ".") if lang == "nl" else text_


_SIDE = 1.6               # the idea picture: pixels per percent of the side of a square
_SX0, _SX1 = 8.0, 322.0   # the scale of levels: from 0 to _STOP points
_STOP = 3000.0


def _sx(v: float) -> float:
    v = 0.0 if math.isnan(v) else max(0.0, min(v, _STOP))
    return _SX0 + v / _STOP * (_SX1 - _SX0)


def _scale(parts: list, y: float, labels: tuple, lang: str) -> None:
    """The scale of the Herfindahl index from 0 to _STOP, with the moderate part shaded and the three levels named."""
    ink2, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts += [_rect(_sx(MODERATE), y, _sx(HIGH) - _sx(MODERATE), 12, "var(--ea-inset)", "none", rx=0),
              _line(_SX0, y + 12, _SX1, y + 12, ink3, 0.8)]
    for v in (MODERATE, HIGH):
        parts.append(_line(_sx(v), y - 2, _sx(v), y + 15, ink2, 0.9, "3 2"))
    for v, anchor in ((0, "start"), (MODERATE, "middle"), (HIGH, "middle"), (_STOP, "end")):
        parts.append(_t(_sx(v), y + 24, _pts(v, lang), 8, 500, ink3, anchor))
    for (a, b), name in zip(((0, MODERATE), (MODERATE, HIGH), (HIGH, _STOP)), labels):
        parts.append(_t((_sx(a) + _sx(b)) / 2, y + 9, name, 8, 600, ink2, "middle"))


def idea_picture(lang: str) -> str:
    """Ink only: a frame of 100 by 100 for one firm with the whole market, a square for each of the three largest cloud
    providers with its share as its side, dashed squares for the most that the rest can add, and below, the scale of
    levels with the cloud's range on it."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink)]
    x0, y0, frame = 8.0, 26.0, 100 * _SIDE
    parts.append(_rect(x0, y0, frame, frame, "none", ink3, "3 2", rx=0))
    x = x0
    for firm, share in CLOUD.items():
        side = share * _SIDE
        parts += [_rect(x, y0, side, side, "var(--ea-inset)", ink, rx=0),
                  _t(x + side / 2, y0 + side / 2 + 3, _pts(share ** 2, lang), 8, 700, ink, "middle")]
        x += side + 3
    big, n, r = BIGGEST_REST, REST // BIGGEST_REST, REST % BIGGEST_REST
    y_rest = y0 + max(CLOUD.values()) * _SIDE + 5
    for k in range(n + (1 if r else 0)):
        side = (big if k < n else r) * _SIDE
        parts.append(_rect(x0 + k * (big * _SIDE + 2.5), y_rest, side, side, "none", ink2, "2 1.5", rx=0))
    lx, ly = 178.0, 40.0
    for k, (firm, share) in enumerate(CLOUD.items()):
        parts.append(_t(lx, ly + k * 13, w["firm"].format(firm=firm, share=share, points=_pts(share ** 2, lang)),
                        8, 500, ink))
    most = rest_most(REST, big)
    parts += [_t(lx, ly + 47, w["rest"][0].format(rest=REST, big=big), 8, 500, ink2),
              _t(lx, ly + 58, w["rest"][1].format(n=n, sq=big ** 2, r=r, points=most), 8, 500, ink2),
              _t(lx, ly + 84, w["sum"][0].format(low=_pts(CLOUD_HHI, lang), high=_pts(CLOUD_MOST, lang)), 8.5, 700,
                 ink),
              _t(lx, ly + 96, w["sum"][1].format(top=_pts(MONOPOLY, lang)), 8.5, 700, ink),
              _t(x0, y0 + frame + 12, w["frame"].format(top=_pts(MONOPOLY, lang)), 8, 500, ink3)]
    ys = y0 + frame + 34
    _scale(parts, ys, w["levels"], lang)
    parts += [_rect(_sx(CLOUD_HHI), ys - 9, _sx(CLOUD_MOST) - _sx(CLOUD_HHI), 6, ink, "none", rx=1),
              _t(_sx(CLOUD_HHI) - 3, ys - 4, w["cloud"].format(low=_pts(CLOUD_HHI, lang),
                                                             high=_pts(CLOUD_MOST, lang)), 8, 700, ink, "end"),
              _line(8, ys + 36, 322, ys + 36, ink3, 0.8),
              _t(8, ys + 48, w["source"][0], 8, 500, ink3),
              _t(8, ys + 59, w["source"][1], 8, 500, ink3)]
    rows = ", ".join(f"{firm} {share} by {share}, {_pts(share ** 2, lang)} points" if lang == "en"
                     else f"{firm} {share} bij {share}, {_pts(share ** 2, lang)} punten" for firm, share in CLOUD.items())
    alt = w["alt"].format(top=_pts(MONOPOLY, lang), rows=rows, big=big, rest=REST, most=most,
                          low=_pts(CLOUD_HHI, lang), high=_pts(CLOUD_MOST, lang))
    return _svg(ys + 67, alt, parts)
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
        "yours": {"hhi": "your hhi", "level": "your level", "merged": "your merged"},
        "alt": {"hhi": "For four markets, the Herfindahl index as your hhi gives it, in points: {rows}.",
                "level": "For each index from 0 to 3,000 in steps of 50, the level your level gives it: {rows}.",
                "merged": "Two mergers, with the shares after the merger as your merged gives them, and the index "
                          "before and after: {rows}."},
        "hhi": {
            "title": "Your hhi, four markets",
            "intro": "For each market, the Herfindahl index on a scale from 0 to 3,000 points: a gray ring for the "
                     "course's index and a dot for the index your `hhi` gives. The shaded part is moderately "
                     "concentrated.",
            "none": "No picture yet: once your function gives a number for each market, it appears here.",
            "right": "Right: ten firms of 10% give 1,000 points, where moderate begins, and the four firms of the "
                     "Department of Justice give 2,600, highly concentrated. One firm of 30% adds 900 points, as "
                     "much as nine firms of 10%. Why does the index square the shares, instead of just adding them?",
            "share": "Your dots lie near 0: the shares of a whole market add up to 100, however the market is "
                     "split, so every market looks the same. What does the index do with each share?",
            "double": "Your dots lie near 0: twice the shares of a whole market is always 200. What does the index "
                      "do with each share?",
            "off": "Some dots differ from the course's rings. Do you add up the square of each share?",
            "elsewhere": "Right for these markets, but not for every case of the check. Do you add up the square of "
                         "each share?",
            "labels": {"ten": "10 firms of 10%", "cloud": "cloud, top three", "trees": "made-up trees",
                       "four": "4 firms: 30, 30, 20, 20"},
            "axis_x": "Herfindahl index, in points",
            "count": "right for {n} of 4 markets",
        },
        "level": {
            "title": "Your level, from 0 to 3,000 points",
            "intro": "A dot for each index from 0 to 3,000, in steps of 50, in the row of the level your `level` "
                     "gives it. The gray bands show where the course puts each level.",
            "none": "No picture yet: once your function gives a level for each index, it appears here.",
            "right": "Right: moderate begins at 1,000 itself and ends at 1,800 itself. The three largest cloud "
                     "providers alone give 1,410 points: which level is that, and what could a merger change?",
            "strict": "One dot is off: at exactly 1,000, your `level` says low. Does `>` count 1,000 itself?",
            "upper": "Your dots of the low part sit in the row of moderate: `index <= 1800` is true for every index "
                     "that gets past the first `if`. Where does moderate begin?",
            "flip": "Your dots of low and moderate are swapped: the low markets get moderate, and the moderate ones "
                    "low. Which way does the comparison go?",
            "off": "Some dots are not in the row of the course's band. Is your comparison true from 1,000 up to "
                   "1,800?",
            "elsewhere": "Right for these indices, but not for every case of the check. Is your comparison true for "
                         "every index from 1,000 up to 1,800?",
            "other": "other",
            "axis_x": "Herfindahl index, in points",
            "count": "right for {n} of 61 indices",
        },
        "merged": {
            "title": "Your merged, two mergers",
            "intro": "For each merger, a bar of the shares before, from the course, and a bar of the shares after, "
                     "from your `merged`, with the Herfindahl index beside each bar. The merged firm is in blue when "
                     "right; the dashed part is the rest of the market.",
            "none": "No picture yet: once your function gives a dict of numbers for each merger, it appears here.",
            "right": "Right: Cedar and Elm become one firm of 30%, and the index rises by 450 points, from 1,550 to "
                     "2,000: from moderately to highly concentrated, and by far more than 100 points. A merger of "
                     "Microsoft and Google would raise the index of the three by 520. Why does a merger of two small "
                     "firms raise the index less?",
            "keep": "Your bars after the merger are shorter: the share of `b` vanished, where it should go to `a`. "
                    "What does `a` get?",
            "other": "Your merged firm has only the share of `b`, and its own share is gone. Which two shares does "
                     "it get?",
            "off": "Some shares differ from the course's. Does `a` get its own share plus the share of `b`?",
            "elsewhere": "Right for these mergers, but not for every case of the check. Does `a` get its own share "
                         "plus the share of `b`?",
            "titles": {"trees": "Made-up trees: {a} and {b} merge", "cloud": "Cloud, top three: {a} and {b} merge"},
            "before": "before",
            "after": "after",
            "extra": "Not in the course's market: {names}",
            "count": "right for {n} of 2 mergers",
        },
    },
    "nl": {
        "yours": {"hhi": "jouw hhi", "level": "jouw level", "merged": "jouw merged"},
        "alt": {"hhi": "Voor vier markten de Herfindahl-index zoals jouw hhi de index geeft, in punten: {rows}.",
                "level": "Voor elke index van 0 tot 3.000 in stappen van 50 het niveau van jouw level: {rows}.",
                "merged": "Twee fusies, met de aandelen na de fusie zoals jouw merged de aandelen geeft, en de index "
                          "eerst en daarna: {rows}."},
        "hhi": {
            "title": "Jouw hhi, vier markten",
            "intro": "Voor elke markt de Herfindahl-index op een schaal van 0 tot 3.000 punten: een grijze ring voor "
                     "de index van de course en een stip voor de index van jouw `hhi`. Het lichte deel is matig "
                     "geconcentreerd.",
            "none": "Nog geen afbeelding: zodra je functie voor elke markt een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: tien bedrijven van 10% geven 1.000 punten, waar matig begint, en de vier bedrijven van "
                     "het ministerie van Justitie geven 2.600, sterk geconcentreerd. Eén bedrijf van 30% telt voor "
                     "900 punten, net zoveel als negen bedrijven van 10%. Waarom neemt de index het kwadraat van de "
                     "aandelen, in plaats van de aandelen gewoon op te tellen?",
            "share": "Je stippen liggen bij 0: de aandelen van een hele markt zijn samen 100, hoe de markt ook "
                     "verdeeld is, en zo lijkt elke markt hetzelfde. Wat doet de index met elk aandeel?",
            "double": "Je stippen liggen bij 0: twee keer de aandelen van een hele markt is altijd 200. Wat doet de "
                      "index met elk aandeel?",
            "off": "Sommige stippen wijken af van de ringen van de course. Tel je het kwadraat van elk aandeel op?",
            "elsewhere": "Goed voor deze markten, alleen niet voor elk geval van de check. Tel je het kwadraat van "
                         "elk aandeel op?",
            "labels": {"ten": "10 bedrijven van 10%", "cloud": "cloud, de grootste drie", "trees": "verzonnen bomen",
                       "four": "4 van 30, 30, 20 en 20%"},
            "axis_x": "Herfindahl-index, in punten",
            "count": "goed voor {n} van de 4 markten",
        },
        "level": {
            "title": "Jouw level, van 0 tot 3.000 punten",
            "intro": "Een stip voor elke index van 0 tot 3.000, in stappen van 50, in de rij van het niveau dat jouw "
                     "`level` geeft. De grijze banden tonen waar de course elk niveau zet.",
            "none": "Nog geen afbeelding: zodra je functie voor elke index een niveau geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: matig begint bij 1.000 zelf en eindigt bij 1.800 zelf. De drie grootste cloudaanbieders "
                     "alleen geven 1.410 punten: welk niveau is dat, en wat zou een fusie veranderen?",
            "strict": "Eén stip wijkt af: bij precies 1.000 zegt jouw `level` gering. Telt `>` de 1.000 zelf mee?",
            "upper": "Je stippen van het geringe deel staan in de rij van matig: `index <= 1800` is waar voor elke "
                     "index na de eerste `if`. Waar begint matig?",
            "flip": "Je stippen van gering en matig zijn omgewisseld: de geringe markten krijgen matig, en de matige "
                    "gering. Welke kant op gaat de vergelijking?",
            "off": "Sommige stippen staan in een andere rij dan de band van de course. Is je vergelijking waar van "
                   "1.000 tot en met 1.800?",
            "elsewhere": "Goed voor deze indexen, alleen niet voor elk geval van de check. Is je vergelijking waar "
                         "voor elke index van 1.000 tot en met 1.800?",
            "other": "anders",
            "axis_x": "Herfindahl-index, in punten",
            "count": "goed voor {n} van de 61 indexen",
        },
        "merged": {
            "title": "Jouw merged, twee fusies",
            "intro": "Voor elke fusie een balk met de aandelen eerst, van de course, en een balk met de aandelen "
                     "daarna, van jouw `merged`, met de Herfindahl-index naast elke balk. Het samengevoegde bedrijf "
                     "is blauw als het klopt; het gestippelde deel is de rest van de markt.",
            "none": "Nog geen afbeelding: zodra je functie voor elke fusie een dict met getallen geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: Cedar en Elm worden één bedrijf van 30%, en de index stijgt 450 punten, van 1.550 naar "
                     "2.000: van matig naar sterk geconcentreerd, en veel meer dan 100 punten. Een fusie van "
                     "Microsoft en Google zou de index van de drie 520 punten laten stijgen. Waarom laat een fusie van "
                     "twee kleine bedrijven de index minder stijgen?",
            "keep": "Je balken na de fusie zijn korter: het aandeel van `b` is verdwenen, terwijl het naar `a` moet "
                    "gaan. Wat krijgt `a`?",
            "other": "Je samengevoegde bedrijf heeft alleen het aandeel van `b`, en het eigen aandeel is weg. Welke "
                     "twee aandelen krijgt het bedrijf?",
            "off": "Sommige aandelen wijken af van de course. Krijgt `a` het eigen aandeel plus het aandeel van `b`?",
            "elsewhere": "Goed voor deze fusies, alleen niet voor elk geval van de check. Krijgt `a` het eigen "
                         "aandeel plus het aandeel van `b`?",
            "titles": {"trees": "Verzonnen bomen: {a} en {b} fuseren",
                       "cloud": "Cloud, de grootste drie: {a} en {b} fuseren"},
            "before": "eerst",
            "after": "daarna",
            "extra": "Niet in de markt van de course: {names}",
            "count": "goed voor {n} van de 2 fusies",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int or a float, an array as a list, a Series as
    a dict."""
    if isinstance(v, pd.Series):
        return {_py(k): _py(x) for k, x in v.items()}
    if isinstance(v, np.ndarray):
        return [_py(x) for x in v.tolist()]
    return v.item() if isinstance(v, np.generic) else v


def _values(got) -> dict | None:
    """The learner's Series or dict as {group: number}, or None when it is not one with numbers."""
    if not isinstance(got, (pd.Series, dict)):
        return None
    out = {}
    for k, v in got.items():
        v = _py(v)
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return None
        out[_py(k)] = float(v)
    return out


def _close(a, b) -> bool:
    """Two numbers that are the same, up to the last digits of a float."""
    if math.isnan(a) or math.isnan(b):
        return math.isnan(a) and math.isnan(b)
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


def _same_values(a, b) -> bool:
    """The same groups with the same numbers, in any order: two Series or dicts of numbers. A table compares as a
    table, a grouped table never matches, and anything else compares as a value."""
    if isinstance(a, pd.DataFrame) and isinstance(b, pd.DataFrame):
        return check.same_value(a, b)
    if hasattr(a, "ngroups") or hasattr(b, "ngroups"):
        return False
    va, vb = _values(a), _values(b)
    if va is None or vb is None:
        if isinstance(a, dict) and isinstance(b, dict):
            return set(a) == set(b) and all(check.same_value(_py(a[k]), _py(b[k])) for k in b)
        if isinstance(a, (pd.Series, pd.DataFrame, dict)) or isinstance(b, (pd.Series, pd.DataFrame, dict)):
            return False
        return check.same_value(_py(a), _py(b))
    return set(va) == set(vb) and all(_close(va[k], vb[k]) for k in vb)


def _round4(v):
    """A value with its floats rounded to four decimals, also inside a list or dict, so that a message shows no float
    noise: 1.38, not 1.3800000000000001."""
    if isinstance(v, float) and not (math.isnan(v) or math.isinf(v)):
        return round(v, 4) + 0.0
    if isinstance(v, list):
        return [_round4(x) for x in v]
    if isinstance(v, dict):
        return {k: _round4(x) for k, x in v.items()}
    return v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a Series as its groups and numbers, a table and a
    grouped table in words, anything else as Python prints it. Text with a backtick or a brace goes in a code element
    with the braces as entities, so it cannot read as a placeholder."""
    if hasattr(v, "ngroups"):
        return {"en": "a grouped table, not yet counted", "nl": "een gegroepeerde tabel, nog niet geteld"}
    if isinstance(v, pd.DataFrame):
        return {"en": f"a table of {len(v)} rows and {len(v.columns)} columns",
                "nl": f"een tabel van {len(v)} rijen en {len(v.columns)} kolommen"}
    text_ = _written(_round4(_py(v))) if isinstance(v, (pd.Series, dict, list)) else check._as_python(_round4(_py(v)))
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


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


def _num(v: float) -> str:
    """A number of the learner's: a whole number without a fraction, anything else to two digits."""
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return str(int(v)) if v == int(v) else _cut(f"{v:.2f}".rstrip("0"))


def _number(v) -> float | None:
    """A value of the learner's as a float, or None when it is not one number."""
    v = _py(v)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v)


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if rows is not None and len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


_HH_MARKETS = {"ten": TEN, "cloud": CLOUD, "trees": TREES, "four": FOUR}
_HX0, _HX1 = 118.0, 272.0   # hhi: the scale from 0 to _STOP points


def _hx(v: float) -> float:
    v = 0.0 if math.isnan(v) else max(0.0, min(v, _STOP))
    return _HX0 + v / _STOP * (_HX1 - _HX0)


def _indexes(fn) -> list | None:
    """The learner's index of each market of the picture, or None when it is not one number each."""
    got = _call(lambda: [fn(dict(m)) for m in _HH_MARKETS.values()])
    if type(got) is not list:
        return None
    out = [_number(v) for v in got]
    return None if any(v is None for v in out) else out


def _bands(parts: list, x, y0: float, bottom: float, labels: tuple, x0: float, x1: float) -> None:
    """The moderate part shaded from y0 to bottom, dashed lines at its two ends, and the three levels named above."""
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts.append(_rect(x(MODERATE), y0, x(HIGH) - x(MODERATE), bottom - y0, "var(--ea-inset)", "none", rx=0))
    for v in (MODERATE, HIGH):
        parts.append(_line(x(v), y0, x(v), bottom, ink3, 0.8, "3 2"))
    for (a, b), name in zip(((0, MODERATE), (MODERATE, HIGH), (HIGH, _STOP)), labels):
        parts.append(_t((x(a) + x(b)) / 2, y0 - 4, name, 8, 600, ink2, "middle"))


def hhi_picture(seen) -> str:
    """For four markets, a scale of the index from 0 to _STOP with the moderate part shaded: a ring for the course's
    index, a dot and a number for the learner's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["hhi"]
    fn = _fn(seen)
    mine = _indexes(fn) if fn else None
    if mine is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    y0, row = 46.0, 24.0
    bottom = y0 + row * len(_HH_MARKETS)
    parts = []
    _bands(parts, _hx, y0, bottom, IDEA_TEXT[lang]["levels"], _HX0, _HX1)
    for v in (0, MODERATE, HIGH, _STOP):
        parts.append(_t(_hx(v), bottom + 11, _pts(v, lang), 8, 500, ink3, "middle"))
    parts.append(_t((_HX0 + _HX1) / 2, bottom + 23, w["axis_x"], 8, 700, ink2, "middle"))
    right_ = 0
    alt_rows = []
    for k, (key, market) in enumerate(_HH_MARKETS.items()):
        y = y0 + k * row + 12
        c, v = float(hhi(market)), mine[k]
        good = _close(v, c)
        right_ += good
        parts += [_t(8, y + 3, w["labels"][key], 8.5, 500, ink),
                  _line(_HX0, y, _HX1, y, ink3, 0.5),
                  f'<circle cx="{_hx(c):.1f}" cy="{y:.1f}" r="4" style="fill:none;stroke:{ink3};stroke-width:1">'
                  f'</circle>']
        if not math.isnan(v):
            parts.append(f'<circle cx="{_hx(v):.1f}" cy="{y:.1f}" r="2.4" style="fill:{pred if good else loss}">'
                         f'</circle>')
        parts += _number_cell(280, y - 5.5, _num(v), good, 40.0)
        alt_rows.append(f"{w['labels'][key]}: {_num(v)}")
    off = right_ < len(_HH_MARKETS)
    height = _foot(w, parts, bottom + 32, right_, off, [])
    if off:
        key = _pick(mine, {"share": [float(sum(m.values())) for m in _HH_MARKETS.values()],
                           "double": [float(sum(2 * s for s in m.values())) for m in _HH_MARKETS.values()]})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, hhi):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("hhi", lang, parts, height, off, alt_rows, note_)


_LEVEL_AT = list(range(0, int(_STOP) + 1, 50))   # level: the indices of the picture
_LEVELS = ("high", "moderate", "low")
_LX0, _LX1 = 74.0, 316.0                         # level: the scale from 0 to _STOP points


def _lx(v: float) -> float:
    return _LX0 + max(0.0, min(v, _STOP)) / _STOP * (_LX1 - _LX0)


def _labels_of(fn) -> list | None:
    """What the learner's level gives for each index of the picture, or None when it stops or gives no string at
    all."""
    got = _call(lambda: [fn(i) for i in _LEVEL_AT])
    return got if type(got) is list and any(isinstance(v, str) for v in got) else None


def _runs(values: list, lang: str) -> list:
    """The indices of the picture grouped in runs of the same value, as "low: 0 to 950"."""
    out, start = [], 0
    for k in range(1, len(values) + 1):
        if k == len(values) or values[k] != values[start]:
            a, b = _pts(_LEVEL_AT[start], lang), _pts(_LEVEL_AT[k - 1], lang)
            name = _cut(str(_py(values[start])), 16)
            out.append(f"{name}: {a}" if a == b else f"{name}: {a} {'to' if lang == 'en' else 'tot'} {b}")
            start = k
    return out


def level_picture(seen) -> str:
    """A dot for each index of _LEVEL_AT in the row of the level the learner's level gives it, blue where it is the
    course's level and purple where it is not; gray bands where the course puts each level."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["level"]
    fn = _fn(seen)
    mine = _labels_of(fn) if fn else None
    if mine is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [level(i) for i in _LEVEL_AT]
    rows = list(_LEVELS) + (["other"] if any(v not in _LEVELS for v in mine) else [])
    y0, row = 28.0, 18.0
    bottom = y0 + row * len(rows)
    parts = []
    for v in (MODERATE, HIGH):
        parts.append(_line(_lx(v), y0 - 2, _lx(v), bottom, ink3, 0.8, "3 2"))
    spans = {"high": (HIGH + 1, _STOP), "moderate": (MODERATE, HIGH), "low": (0, MODERATE - 1)}
    for k, name in enumerate(rows):
        y = y0 + k * row + row / 2
        label = f'"{name}"' if name in _LEVELS else w["other"]
        parts += [_t(8, y + 3, label, 8.5, 500, ink, font=_MONO if name in _LEVELS else ""),
                  _line(_LX0, y, _LX1, y, ink3, 0.4)]
        if name in spans:
            a, b = spans[name]
            parts.append(_rect(_lx(a) - 3, y - 5, _lx(b) - _lx(a) + 6, 10, "var(--ea-inset)", "none", rx=5))
    right_ = 0
    for i, v, c in zip(_LEVEL_AT, mine, want):
        good = isinstance(v, str) and v == c
        right_ += good
        k = rows.index(v) if isinstance(v, str) and v in _LEVELS else len(rows) - 1
        y = y0 + k * row + row / 2
        parts.append(f'<circle cx="{_lx(i):.1f}" cy="{y:.1f}" r="{1.7 if good else 2.3}" '
                     f'style="fill:{pred if good else loss}"></circle>')
    for v in (0, MODERATE, HIGH, _STOP):
        parts.append(_t(_lx(v), bottom + 11, _pts(v, lang), 8, 500, ink3, "middle"))
    parts.append(_t((_LX0 + _LX1) / 2, bottom + 23, w["axis_x"], 8, 700, ink2, "middle"))
    off = right_ < len(_LEVEL_AT)
    height = _foot(w, parts, bottom + 32, right_, off, [])
    if off:
        def as_(f):
            return [f(i) for i in _LEVEL_AT]
        key = _pick(mine, {"strict": as_(lambda i: "high" if i > HIGH else "moderate" if i > MODERATE else "low"),
                           "upper": as_(lambda i: "high" if i > HIGH else "moderate"),
                           "flip": as_(lambda i: "high" if i > HIGH else "moderate" if i < MODERATE else "low")})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, level):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("level", lang, parts, height, off, _runs(mine, lang), note_)


_MERGERS = {"trees": (TREES, "Cedar", "Elm"), "cloud": (CLOUD, "Microsoft", "Google")}
_BX0, _BW = 40.0, 228.0   # merged: where a bar starts, and the width of 100%


def _merged_of(fn) -> list | None:
    """The learner's shares after each merger of the picture, as {firm: share}, or None when they are not numbers."""
    got = _call(lambda: [fn(dict(m), a, b) for m, a, b in _MERGERS.values()])
    if type(got) is not list:
        return None
    out = [_values(g) for g in got]
    return None if any(v is None for v in out) else out


def _bar(parts: list, y: float, shares: dict, rest: float, merged_firm: str | None, good: bool) -> None:
    """A bar of 100%: a segment for each firm, its name inside when it fits, and a dashed segment for the rest; the
    merged firm in the colors of a model's answer. Shares beyond 100% are cut off at the end of the bar."""
    pred, loss, ink, ink2, ink3 = _COLORS
    x, end = _BX0, _BX0 + _BW
    for firm, share in list(shares.items()) + ([(None, rest)] if rest > 0 else []):
        if math.isnan(share) or share <= 0 or x >= end:
            continue
        width = min(share / 100 * _BW, end - x)
        if firm is None:
            parts.append(_rect(x, y, width, 13, "none", ink3, "2 1.5", rx=0))
        elif firm == merged_firm:
            parts.append(_rect(x, y, width, 13, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                               pred if good else loss, rx=0))
        else:
            parts.append(_rect(x, y, width, 13, "var(--ea-inset)", ink3, rx=0))
        name = _cut(str(firm), max(1, int((width - 2) / 4.6))) if firm is not None else ""
        if name and width >= 14:
            fill = (_PRED_TEXT if good else loss) if firm == merged_firm else ink
            parts.append(_t(x + width / 2, y + 9.5, name, 8, 600, fill, "middle"))
        x += width


def merged_picture(seen) -> str:
    """For each merger, a bar of the course's shares before and a bar of the learner's shares after, with the index of
    each; the merged firm blue when right, purple when not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["merged"]
    fn = _fn(seen)
    mine = _merged_of(fn) if fn else None
    if mine is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts, y, right_, alt_rows, extra = [], 32.0, 0, [], set()
    for (key, (market, a, b)), after in zip(_MERGERS.items(), mine):
        want = {f: float(s) for f, s in merged(market, a, b).items()}
        good = _same_values(after, want)
        right_ += good
        rest = 100.0 - sum(market.values())
        before_hhi, after_hhi = hhi(market), sum(v ** 2 for v in after.values() if not math.isnan(v))
        rise = after_hhi - before_hhi
        sign = "+" if rise >= 0 else "−"
        parts.append(_t(8, y, w["titles"][key].format(a=a, b=b), 8.5, 700, ink))
        parts.append(_t(8, y + 15, w["before"], 8, 500, ink2))
        _bar(parts, y + 5, {f: float(s) for f, s in market.items()}, rest, None, True)
        parts.append(_t(_BX0 + _BW + 5, y + 15, _pts(before_hhi, lang), 8, 600, ink2))
        parts.append(_t(8, y + 33, w["after"], 8, 500, ink2))
        _bar(parts, y + 23, after, rest, a, good)
        after_text = (f"{_pts(after_hhi, lang)} {sign}{_pts(abs(rise), lang)}" if after_hhi <= MONOPOLY
                      else f"> {_pts(MONOPOLY, lang)}")
        parts.append(_t(_BX0 + _BW + 5, y + 33, after_text, 8, 700, _PRED_TEXT if good else loss))
        extra |= {f for f in after if f not in market}
        alt_rows.append(f"{w['titles'][key].format(a=a, b=b)}: "
                        + ", ".join(f"{_cut(str(f), 16)} {_num(v)}" for f, v in after.items())
                        + f"; {_pts(before_hhi, lang)} → {_cut(_pts(after_hhi, lang), 9)}")
        y += 54
    off = right_ < len(_MERGERS)
    height = _foot(w, parts, y - 10, right_, off, [_cut(str(x), 16) for x in extra])
    if off:
        def as_(f):
            return [{k: float(v) for k, v in f(m, a, b).items()} for m, a, b in _MERGERS.values()]
        key = _pick(mine, {"keep": as_(lambda m, a, b: {k: v for k, v in m.items() if k != b}),
                           "other": as_(lambda m, a, b: {**{k: v for k, v in m.items() if k != b}, a: m[b]})})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, merged):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("merged", lang, parts, height, off, alt_rows, note_)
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


class Table:
    """A table of the lesson's, written in the check's messages by its name, such as C.TEAM; the learner's function
    gets its own copy."""

    def __init__(self, df: pd.DataFrame, name: str):
        self.df, self.name = df, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.df.copy()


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


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_CLOUD = Named(CLOUD, "C.CLOUD")
_TREES = Named(TREES, "C.TREES")
_FOUR = Named(FOUR, "C.FOUR")
_TEN = Named(TEN, "C.TEN")


def _hh(fill: str) -> str:
    return (f"def hhi(shares):\n    total = 0\n    for firm, share in shares.items():\n        total = total + {fill}\n"
            "    return total\n")


_HH_START = _hh("...")
_HH = _hh("share ** 2")
_HH_SHARE = _hh("share")            # the shares themselves: 100 for every whole market
_HH_DOUBLE = _hh("share * 2")       # twice each share, not its square
_HH_FIRM = _hh("firm ** 2")         # the name of the firm, not its share


def _lv(fill: str) -> str:
    return (f'def level(index):\n    if index > 1800:\n        return "high"\n    if {fill}:\n        return "moderate"\n'
            '    return "low"\n')


_LV_START = _lv("...")
_LV = _lv("index >= 1000")
_LV_STRICT = _lv("index > 1000")    # almost: wrong only at exactly 1,000
_LV_UPPER = _lv("index <= 1800")    # every index up to 1,800 counts as moderate
_LV_FLIP = _lv("index < 1000")      # the low part named moderate, and the moderate part low


def _mg(fill: str) -> str:
    return ("def merged(shares, a, b):\n    out = {}\n    for firm, share in shares.items():\n        if firm != b:\n"
            f"            out[firm] = share\n    out[a] = {fill}\n    return out\n")


_MG_START = _mg("...")
_MG = _mg("shares[a] + shares[b]")
_MG_KEEP = _mg("shares[a]")         # the share of b vanishes
_MG_OTHER = _mg("shares[b]")        # a gets the share of b and loses its own
_MG_NAMES = _mg("a + b")            # the two names glued together
_MG_OUT = _mg("out[a] + out[b]")    # b is not in out: a KeyError
def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a key the dict does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _type_error(*parts: str):
    """A test on a TypeError whose message holds all of parts, such as 'set' and 'str'."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and all(p in str(e) for p in parts)
    return test


def _attr_error(name: str):
    """A test on an AttributeError for the attribute name, such as a method a list does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, AttributeError) and f"'{name}'" in str(e)
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a key written without its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and getattr(e, "name", None) in names
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _grouped(got, text_) -> bool:
    """The learner's function gives the grouped column itself, before a number per group."""
    return hasattr(got, "ngroups")


def _method(got, text_) -> bool:
    """The learner's function gives a method of pandas itself, without the parentheses that call it."""
    return callable(got) and hasattr(got, "__self__")
_MERGE_CASES = [(_TREES, "Cedar", "Elm"), (_CLOUD, "Microsoft", "Google")]
_MERGE_HIDDEN = [({"A": 50, "B": 30, "C": 20}, "C", "A"), ({"A": 60, "B": 40}, "A", "B"),
                 ({"A": 12.5, "B": 7.5, "C": 80}, "B", "C"), (_FOUR, "D", "A"), ({"Big": 70, "Small": 30}, "Small", "Big")]

EXERCISES = {
    "hhi": FunctionBox(
        name="hhi",
        function="hhi",
        start=_HH_START,
        solution=_HH,
        visible=[(_CLOUD,), (_TREES,)],
        hidden=[(_FOUR,), ({"Solo": 100},), ({"A": 50, "B": 50},), ({},), ({"A": 12.5, "B": 87.5},), (_TEN,)],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=hhi_picture,
        mistakes=[
            Mistake("share", wrong=_HH_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: you add up the shares themselves, and the "
                       "shares of a whole market always add up to 100, however it is split. What does the index do "
                       "with each share first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de aandelen zelf op, en de aandelen van "
                       "een hele markt zijn samen altijd 100, hoe de markt ook verdeeld is. Wat doet de index eerst "
                       "met elk aandeel?"),
            Mistake("double", wrong=_HH_DOUBLE,
                    en="`{call}` gives {got}, and it should give {want}: `share * 2` doubles a share, and the index "
                       "squares it: the share times itself. Which operator raises a number to a power?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `share * 2` verdubbelt een aandeel, en de index "
                       "neemt het kwadraat: het aandeel keer zichzelf. Welke operator verheft een getal tot een "
                       "macht?"),
            Mistake("firm", error=_type_error("'str'", "'int'"),
                    en="With `{call}`, your function stops with a `TypeError`: `firm` holds the name of a firm, a "
                       "string, and Python cannot square a string. Which of the two names in the `for` line holds the "
                       "share?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `firm` bevat de naam van een bedrijf, een "
                       "string, en Python kan een string niet kwadrateren. Welke van de twee namen in de `for`-regel "
                       "bevat het aandeel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what one firm adds to the index: its share, squared.",
                      "nl": "Vervang de `...` door wat één bedrijf bijdraagt aan de index: het aandeel in het "
                            "kwadraat."},
            "arguments": _args_text("shares", {"en": "a dict of firms and their shares",
                                               "nl": "een dict met bedrijven en aandelen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you add up the square of each "
                            "share?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je het kwadraat van elk aandeel op?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the four markets is highly "
                              "concentrated?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke van de vier markten is sterk "
                              "geconcentreerd?"},
        },
    ),
    "level": FunctionBox(
        name="level",
        function="level",
        start=_LV_START,
        solution=_LV,
        visible=[(1410,), (500,)],
        hidden=[(1000,), (1800,), (1800.5,), (999,), (2600,), (0,), (10000,), (1558,)],
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=level_picture,
        mistakes=[
            Mistake("upper", wrong=_LV_UPPER,
                    en="`{call}` gives {got}, and it should give {want}: `index <= 1800` is true for every index that "
                       "gets past the first `if`, so no market is low. At which number does moderate begin?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `index <= 1800` is waar voor elke index na de "
                       "eerste `if`, en zo is geen enkele markt gering. Bij welk getal begint matig?"),
            Mistake("flip", wrong=_LV_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: `index < 1000` is true in the low part, so "
                       "the low markets get `\"moderate\"` and the moderate ones `\"low\"`. Which way does the "
                       "comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `index < 1000` is waar in het geringe deel, en "
                       "zo krijgen de geringe markten `\"moderate\"` en de matige `\"low\"`. Welke kant op gaat de "
                       "vergelijking?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` after the second `if` with the comparison for a moderately "
                            "concentrated market.",
                      "nl": "Vervang de `...` na de tweede `if` door de vergelijking voor een matig geconcentreerde "
                            "markt."},
            "arguments": _args_text("index", {"en": "one number", "nl": "één getal"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your comparison true for every "
                            "index from 1,000 up to 1,800?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je vergelijking waar voor elke index "
                            "van 1.000 tot en met 1.800?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Does your comparison count the boundary itself, an index of exactly 1,000?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, "
                             "en het moet {want} zijn. Telt je vergelijking de grens zelf mee, een index van precies "
                             "1.000?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: where does moderate begin, and where does it "
                              "end?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar begint matig, en waar eindigt matig?"},
        },
    ),
    "merged": FunctionBox(
        name="merged",
        function="merged",
        start=_MG_START,
        solution=_MG,
        visible=_MERGE_CASES,
        hidden=_MERGE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=merged_picture,
        mistakes=[
            Mistake("keep", wrong=_MG_KEEP,
                    en="`{call}` gives {got}, and it should give {want}: `a` keeps only its own share, so the "
                       "customers of `b` vanish from the market. What does `a` get from `b`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `a` houdt alleen het eigen aandeel, en zo "
                       "verdwijnen de klanten van `b` uit de markt. Wat krijgt `a` van `b` erbij?"),
            Mistake("other", wrong=_MG_OTHER,
                    en="`{call}` gives {got}, and it should give {want}: `a` gets the share of `b` and loses its own. "
                       "Which two shares make up the merged firm?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `a` krijgt het aandeel van `b`, en het eigen "
                       "aandeel verdwijnt. Welke twee aandelen samen vormen het nieuwe bedrijf?"),
            Mistake("names", wrong=_MG_NAMES,
                    en="`{call}` gives {got}, and it should give {want}: `a + b` glues the two names together. Where "
                       "do you find the shares of the firms named `a` and `b`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `a + b` plakt de twee namen aan elkaar. Waar "
                       "vind je de aandelen van de bedrijven met de namen `a` en `b`?"),
            Mistake("out", error=_key_error(tuple(c[2] for c in _MERGE_CASES + _MERGE_HIDDEN)),
                    en="With `{call}`, your function stops with a `KeyError`: the loop left `b` out of `out`, so "
                       "`out` has no key for it. Which dict still holds the share of `b`?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: de kringloop liet `b` weg uit `out`, en zo "
                       "heeft `out` geen key voor `b`. Welke dict bevat het aandeel van `b` nog?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of the merged firm: the shares of `a` and `b` "
                            "together.",
                      "nl": "Vervang de `...` door het aandeel van het samengevoegde bedrijf: de aandelen van `a` en "
                            "`b` samen."},
            "arguments": _args_text("shares, a, b", {"en": "a dict and two names", "nl": "een dict en twee namen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `a` get its own share plus the "
                            "share of `b`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt `a` het eigen aandeel plus het "
                            "aandeel van `b`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how much does the index rise, and at which "
                              "level does each market end up?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel stijgt de index, en op welk "
                              "niveau komt elke markt uit?"},
        },
    ),
}

REQUIRED = ["hhi", "level", "merged", "recall"]

CASES = [
    ("hhi", _HH_START, "empty", None),
    ("hhi", "", "empty", None),
    ("hhi", _HH, "correct", None),
    ("hhi", _hh("share * share"), "correct", None),
    ("hhi", _hh("pow(share, 2)"), "correct", None),
    ("hhi", _hh("shares[firm] ** 2"), "correct", None),
    ("hhi", _HH_SHARE, "wrong", "share"),
    ("hhi", _HH_DOUBLE, "wrong", "double"),
    ("hhi", _HH_FIRM, "error", "firm"),
    ("hhi", _hh("share ** 3"), "wrong", None),
    ("hhi", _hh("(share ** 2"), "error", None),
    ("hhi", _HH.replace("def hhi(shares):", "def hhi(shares, n):"), "error", "arguments"),
    ("hhi", _HH.replace("    return total\n", "    answer = total\n"), "wrong", "no-return"),
    ("hhi", _HH.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("hhi", _HH + "    more = ...\n", "wrong", "dots-left"),
    ("hhi", "x = 1\n", "wrong", "no-function"),
    ("level", _LV_START, "empty", None),
    ("level", "", "empty", None),
    ("level", _LV, "correct", None),
    ("level", _lv("1000 <= index"), "correct", None),
    ("level", _lv("index >= 1000 and index <= 1800"), "correct", None),
    ("level", _LV_STRICT, "almost", None),
    ("level", _LV_UPPER, "wrong", "upper"),
    ("level", _LV_FLIP, "wrong", "flip"),
    ("level", _lv("index >= 100"), "wrong", None),
    ("level", _lv("index >= 1000:"), "error", None),
    ("level", _LV.replace("def level(index):", "def level(index, top):"), "error", "arguments"),
    ("level", _LV.replace('    return "low"\n', '    answer = "low"\n'), "wrong", "unreached"),
    ("level", _LV.replace('    return "low"\n', '    print("low")\n'), "wrong", "prints"),
    ("level", _LV + "    more = ...\n", "wrong", "dots-left"),
    ("level", "x = 1\n", "wrong", "no-function"),
    ("merged", _MG_START, "empty", None),
    ("merged", "", "empty", None),
    ("merged", _MG, "correct", None),
    ("merged", _mg("shares[b] + shares[a]"), "correct", None),
    ("merged", _mg("out[a] + shares[b]"), "correct", None),
    ("merged", _MG_KEEP, "wrong", "keep"),
    ("merged", _MG_OTHER, "wrong", "other"),
    ("merged", _MG_NAMES, "wrong", "names"),
    ("merged", _MG_OUT, "error", "out"),
    ("merged", _mg("shares[a] * shares[b]"), "wrong", None),
    ("merged", _mg("shares[a] + shares[b"), "error", None),
    ("merged", _MG.replace("def merged(shares, a, b):", "def merged(shares, a):"), "error", "arguments"),
    ("merged", _MG.replace("    return out\n", "    answer = out\n"), "wrong", "no-return"),
    ("merged", _MG.replace("    return out\n", "    print(out)\n"), "wrong", "prints"),
    ("merged", _MG + "    more = ...\n", "wrong", "dots-left"),
    ("merged", "x = 1\n", "wrong", "no-function"),
]
