# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-general-purpose-technology: first_year gives the first year in which a made-up share of
use of a technology reaches a level; era_growth gives the average yearly growth, in percent, of a made-up productivity
index between two years; j_curve gives the measured productivity of a made-up firm, year by year, while part of its
work goes into reorganizing that the statistics do not count.

Sources, read on 3 December 2026.
- Timothy F. Bresnahan and Manuel Trajtenberg, General Purpose Technologies 'Engines of Growth?', NBER Working Paper
  4148, August 1992, https://www.nber.org/papers/w4148; published in the Journal of Econometrics 65(1), January 1995,
  83-108: "a few key technologies, which we call General Purpose Technologies (GPT's)"; "GPT's are characterized by
  pervasiveness (they are used as inputs by many downstream sectors), inherent potential for technical improvements,
  and innovational complementarities"; "Thus the steam engine and the electric motor may have played such a role in
  the past".
- Robert M. Solow, We'd Better Watch Out, New York Times Book Review, 12 July 1987, p. 36, as cited by Stephen D.
  Oliner and Daniel E. Sichel, Brookings Papers on Economic Activity 2:1994,
  https://www.brookings.edu/wp-content/uploads/1994/06/1994b_bpea_oliner_sichel_triplett_gordon.pdf, and by Jack E.
  Triplett, The Solow Productivity Paradox: What Do Computers Do to Productivity?, Brookings, 1 March 1999,
  https://www.brookings.edu/articles/the-solow-productivity-paradox/: "You can see the computer age everywhere but in
  the productivity statistics."
- Paul A. David, The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox, American
  Economic Review 80(2), Papers and Proceedings, May 1990, 355-361, read on a scan of the printed article: in 1899,
  electric motors "represented less than 5 percent of factory mechanical drive"; before the early 1920s there was
  little effect on productivity growth in manufacturing, and "At that time only slightly more than half of factory
  mechanical drive capacity had been electrified."; "This was four decades after the first central power station
  opened for business."
- Erik Brynjolfsson, Daniel Rock and Chad Syverson, Artificial Intelligence and the Modern Productivity Paradox: A
  Clash of Expectations and Statistics, NBER Working Paper 24001, November 2017, https://www.nber.org/papers/w24001:
  "measured productivity growth has declined by half over the past decade"; "we argue that lags have likely been the
  biggest contributor to the paradox."; "their full effects won't be realized until waves of complementary
  innovations are developed and implemented."; "The required adjustment costs, organizational changes, and new skills
  can be modeled as a kind of intangible capital."
- Erik Brynjolfsson, Daniel Rock and Chad Syverson, The Productivity J-Curve: How Intangibles Complement General
  Purpose Technologies, American Economic Journal: Macroeconomics 13(1), January 2021, 333-372,
  https://www.aeaweb.org/doi/10.1257/mac.20180386 (NBER Working Paper 25148, 2018): "These investments are often
  intangible and poorly measured in national accounts."; "We call this phenomenon the Productivity J-curve.";
  adjusting for the intangibles that go with computer hardware and software "yields a TFP level that is 15.9 percent
  higher than official measures by the end of 2017."
- Nicholas Crafts, Steam as a General Purpose Technology: A Growth Accounting Perspective, The Economic Journal
  114(495), 2004, 338-351, https://doi.org/10.1111/j.1468-0297.2003.00200.x (abstract at
  https://econpapers.repec.org/RePEc:ecj:econjl:v:114:y:2004:i:495:p:338-351): "steam contributed little to growth
  before 1830" and "had its peak impact about a hundred years after Watt's famous invention."

The shares of electric motors and computers, the productivity index of a made-up country and the plans and payoffs of
the made-up firms are made up by the course: the curve of electric motors goes through David's two numbers, and the
rest shows the ideas of the sources, not their measurements. The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake


LESSON = "soc-general-purpose-technology"
LANGS = ("en", "nl")

# the made-up share of factory machinery driven by electric motors, in percent, drawn through David's two numbers:
# under 5 percent in 1899, and just over half in the early 1920s
YEARS = [1899, 1903, 1907, 1911, 1915, 1919, 1923, 1927]
ELECTRIC = [4, 8, 14, 22, 32, 44, 53, 66]
# the made-up share of workers who use a computer at work, in percent
COMPUTER_YEARS = [1975, 1980, 1985, 1990, 1995, 2000, 2005]
COMPUTERS = [2, 8, 20, 32, 45, 55, 62]
LEVELS = [10, 25, 50, 75]
# the made-up productivity index of a made-up country: output per hour worked, 100 in 1950
INDEX = {1950: 100, 1973: 160, 1995: 200, 2005: 260, 2019: 300}
ERAS = [(1950, 1973), (1973, 1995), (1995, 2005), (2005, 2019)]
# made-up plans of three firms: the share of each year's work that goes into reorganizing, training and new ways of
# working, which the statistics do not count as output
PLANS = {"steady": [0.0, 0.1, 0.2, 0.2, 0.1, 0.0, 0.0, 0.0], "big": [0.0, 0.3, 0.3, 0.0, 0.0, 0.0, 0.0, 0.0],
         "none": [0.0] * 8}
PAYOFF = 50   # the points of measured productivity that all the reorganizing of one whole year adds, every year after


def first_year(years, shares, level):
    """The first year in which the share reaches the level, or None."""
    for i in range(len(years)):
        if shares[i] >= level:
            return years[i]
    return None


def era_growth(index, start, end):
    """The average growth per year of the index from start to end, in percent, rounded to 2 decimals."""
    years = end - start
    growth = 100 * (index[end] / index[start] - 1)
    return round(growth / years, 2)


def j_curve(invest, payoff):
    """The measured productivity of a firm in each year: 100 for the share of the work that makes output, plus the
    payoff of the reorganizing of earlier years."""
    stock = 0
    measured = []
    for share in invest:
        measured.append(round(100 * (1 - share) + payoff * stock, 1))
        stock = stock + share
    return measured


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "electric": {level: first_year(YEARS, ELECTRIC, level) for level in LEVELS},
        "computers": {level: first_year(COMPUTER_YEARS, COMPUTERS, level) for level in LEVELS},
        "half_lag": first_year(YEARS, ELECTRIC, 50) - YEARS[0],
        "eras": {f"{a}-{b}": era_growth(INDEX, a, b) for a, b in ERAS},
        "whole": era_growth(INDEX, 1950, 2019),
        "plans": {p: j_curve(v, PAYOFF) for p, v in PLANS.items()},
        "lowest": {p: min(j_curve(v, PAYOFF)) for p, v in PLANS.items()},
        "back": {p: next(i for i, m in enumerate(j_curve(PLANS[p], PAYOFF)) if i > 0 and m >= 100) for p in ("steady", "big")},
        "invested": {p: round(sum(v), 1) for p, v in PLANS.items()},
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
        "title": "A new technology takes time to pay off",
        "top": "Electric motors: share of factory drive, in %",
        "first": "under 5% in 1899",
        "half": "just over half, early 1920s",
        "bottom": "A firm that reorganizes: measured productivity",
        "dip": "dip while it reorganizes",
        "payoff": "payoff",
        "year": "year {n}",
        "sources": ["Electric motors: made-up curve through Paul A. David (1990)",
                    "J-curve: after Brynjolfsson, Rock and Syverson (2021)"],
        "alt": "Two charts. On top, a made-up share of factory drive by electric motors from 1899 to 1927, through "
               "the two numbers of Paul David: under 5 percent in 1899 and just over half in the early 1920s; it "
               "passes half in {half}. Below, the measured productivity of a made-up firm year by year: {rows}; it "
               "dips to {low} while the firm reorganizes and ends at {end}.",
    },
    "nl": {
        "title": "Een nieuwe technologie heeft tijd nodig",
        "top": "Elektromotoren: aandeel van de aandrijving in fabrieken, in %",
        "first": "onder 5% in 1899",
        "half": "net over de helft, begin jaren 1920",
        "bottom": "Een bedrijf in verandering: gemeten productiviteit",
        "dip": "dip tijdens het reorganiseren",
        "payoff": "opbrengst",
        "year": "jaar {n}",
        "sources": ["Elektromotoren: verzonnen lijn door de getallen van Paul A. David (1990)",
                    "J-curve: naar Brynjolfsson, Rock en Syverson (2021)"],
        "alt": "Twee grafieken. Boven een verzonnen aandeel van elektromotoren in de aandrijving van fabrieken van "
               "1899 tot 1927, door de twee getallen van Paul David: onder 5 procent in 1899 en net over de helft "
               "begin jaren 1920; de lijn gaat in {half} over de helft. Onder de gemeten productiviteit van een "
               "verzonnen bedrijf, jaar voor jaar: {rows}; een dip tot {low} tijdens het reorganiseren, en aan het "
               "eind {end}.",
    },
}


def idea_picture(lang: str) -> str:
    """Two small charts in ink only: the made-up share of electric motors through David's two numbers, and the
    measured productivity of the made-up firm with the plan steady, the J-curve."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    left, right = 40.0, 300.0
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(8, 32, w["top"], 8.5, 600, ink2)]
    top, bot = 42.0, 112.0

    def ex(year) -> float:
        return left + (year - YEARS[0]) / (YEARS[-1] - YEARS[0]) * (right - left)

    def ey(share) -> float:
        return bot - share * (bot - top) / 100
    for value in (0, 50, 100):
        parts.append(_t(left - 5, ey(value) + 3, str(value), 8, 500, ink3, "end"))
    half = first_year(YEARS, ELECTRIC, 50)
    parts += [_line(left, bot, right, bot, ink3, 0.8), _line(left, ey(50), right, ey(50), ink3, 0.7, "2 2"),
              _poly([(ex(y), ey(s)) for y, s in zip(YEARS, ELECTRIC)], ink2, 1.6),
              f'<circle cx="{ex(YEARS[0]):.1f}" cy="{ey(ELECTRIC[0]):.1f}" r="3" style="fill:{ink}"/>',
              f'<circle cx="{ex(half):.1f}" cy="{ey(ELECTRIC[YEARS.index(half)]):.1f}" r="3" style="fill:{ink}"/>',
              _t(ex(YEARS[0]) + 6, ey(22), w["first"], 8, 600, ink),
              _t(ex(half) - 7, ey(ELECTRIC[YEARS.index(half)]) - 6, w["half"], 8, 600, ink, "end"),
              _t(left, bot + 11, str(YEARS[0]), 8, 500, ink3), _t(right, bot + 11, str(YEARS[-1]), 8, 500, ink3, "end")]
    steady = j_curve(PLANS["steady"], PAYOFF)
    parts.append(_t(8, 144, w["bottom"], 8.5, 600, ink2))
    top2, bot2 = 156.0, 216.0

    def jx(i) -> float:
        return left + i * (right - left) / (len(steady) - 1)

    def jy(v) -> float:
        return bot2 - (v - 60) * (bot2 - top2) / 80
    for value in (60, 100, 140):
        parts.append(_t(left - 5, jy(value) + 3, str(value), 8, 500, ink3, "end"))
    low = min(steady)
    i_low = steady.index(low)
    parts += [_line(left, jy(100), right, jy(100), ink3, 0.7, "2 2"),
              _poly([(jx(i), jy(v)) for i, v in enumerate(steady)], ink2, 1.6)]
    for i, v in enumerate(steady):
        parts.append(f'<circle cx="{jx(i):.1f}" cy="{jy(v):.1f}" r="2.2" style="fill:{ink}"/>')
    parts += [_t(jx(i_low), jy(low) + 13, w["dip"], 8, 600, ink, "middle"),
              _t(jx(len(steady) - 2), jy(steady[-1]) - 6, w["payoff"], 8, 600, ink, "middle"),
              _t(left, bot2 + 11, w["year"].format(n=1), 8, 500, ink3),
              _t(right, bot2 + 11, w["year"].format(n=len(steady)), 8, 500, ink3, "end"),
              _line(8, bot2 + 20, 322, bot2 + 20, ink3, 0.8),
              _t(8, bot2 + 33, w["sources"][0], 8, 500, ink3), _t(8, bot2 + 44, w["sources"][1], 8, 500, ink3)]
    alt = w["alt"].format(half=half, rows=", ".join(f"{v:g}" for v in steady), low=f"{low:g}", end=f"{steady[-1]:g}")
    return _svg(bot2 + 52, alt, parts)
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
        "yours": {"first_year": "your first_year", "era_growth": "your era_growth", "j_curve": "your j_curve"},
        "alt": {"first_year": "For the made-up share of electric motors and of computers, the year your first_year "
                              "gives for each level: {rows}.",
                "era_growth": "The growth per year of the made-up productivity index in each era, as your era_growth "
                              "gives it: {rows}.",
                "j_curve": "The measured productivity of three made-up firms, year by year, as your j_curve gives it "
                           "with a payoff of 50: {rows}."},
        "first_year": {
            "title": "Your first_year, level by level",
            "intro": "For each made-up series, its share over the years, with a dashed line at each level, and a dot "
                     "where your first_year(years, shares, level) says the share reaches it. The cells list your "
                     "years.",
            "none": "No picture yet: once your function gives a year or None for each series and level, it appears "
                    "here.",
            "right": "Right: electric motors passed 10 percent in 1907 and half in 1923, 24 years after 1899; "
                     "computers passed half in 2000. Neither series reached 75 percent in the years shown.",
            "first": "Every level gets the first year of its series: your condition holds at once. Does it compare "
                     "the share of year i with the level?",
            "fixed": "Every level gets the same year, the one where the share reaches 50. Does your condition use "
                     "`level`?",
            "never": "Every level gets None: your condition never holds for these shares. Does it hold once the share "
                     "is at or above the level?",
            "off": "Some years differ from the course. Does your function give the first year whose share is at or "
                   "above the level?",
            "elsewhere": "Right for these levels, but not in every case of the check. What happens when a share is "
                         "exactly the level?",
            "series": {"electric": "electric motors in factories", "computers": "computers at work"},
            "count": "right for {n} of 8 years",
        },
        "era_growth": {
            "title": "Your era_growth, era by era",
            "intro": "A bar for each era of the made-up productivity index, as high as the growth per year your "
                     "era_growth(C.INDEX, start, end) gives, with a gray line at the course's answer and your number "
                     "below.",
            "none": "No picture yet: once your function gives a number for each era, it appears here.",
            "right": "Right: 2.61 percent a year from 1950 to 1973, only 1.14 while computers spread, 3.0 from 1995 "
                     "to 2005, and 1.1 after 2005. The made-up index has the shape of the Solow paradox: slow years "
                     "first, fast ones later.",
            "hundred": "Each era grows from 100, the level of 1950, so the later eras grow too fast. Which value is "
                       "the level at the start of the era?",
            "upside": "Every bar falls below 0 while the index rose: the division is upside down. Which level goes on "
                      "top?",
            "points": "The bars shoot far above the top: a difference in points is not a ratio. Which sign gives how "
                      "many times larger the index got?",
            "level": "The bars shoot far above the top: the level at the end alone is not a growth. What do you "
                     "divide it by?",
            "years": "The bars are almost 0: dividing the years is not dividing the index. Where is the level of the "
                     "index in a year?",
            "fixed": "Every era uses the levels of 1950 and 1973. Does your ratio use `start` and `end`?",
            "off": "Some bars differ from the course. Does your ratio divide the level at the end by the level at the "
                   "start?",
            "elsewhere": "Right for these eras, but not in every case of the check. Does your function work for any "
                         "index and any two years?",
            "head": "growth per year, in percent",
            "count": "right for {n} of 4 eras",
        },
        "j_curve": {
            "title": "Your j_curve, firm by firm",
            "intro": "The measured productivity of the three made-up firms, year by year, as your "
                     "j_curve(C.PLANS[name], 50) gives it: your dots and lines, the course's lines in gray, and a "
                     "dashed line at 100.",
            "none": "No picture yet: once your function gives a list of 8 numbers for each plan, it appears here.",
            "right": "Right: the firm with the plan `big` dips to 70 and is back above 100 in year 4; the one with "
                     "`steady` dips to 85 and is back in year 5. Both end at 130, while the firm with `none` stays at "
                     "100.",
            "never": "Productivity only dips and comes back to 100: the reorganizing never pays off. Which name holds "
                     "what the earlier years built up?",
            "share": "The payoff comes in the same year as the reorganizing, and never builds up. Which name adds up "
                     "the shares of the years before?",
            "unscaled": "The payoff adds less than one point, since `stock` is a share. What is a whole year of "
                        "reorganizing worth?",
            "plus": "Every year starts far above 100, even before any reorganizing. Which sign makes the payoff grow "
                    "with `stock`?",
            "off": "Some points differ from the course. Does each year add `payoff` points for each whole year of "
                   "reorganizing before it?",
            "elsewhere": "Right for a payoff of 50, but not in every case of the check. Does your function use "
                         "`payoff`, for any payoff?",
            "head": "measured productivity",
            "year": "year",
            "count": "right for {n} of 24 years",
        },
    },
    "nl": {
        "yours": {"first_year": "jouw first_year", "era_growth": "jouw era_growth", "j_curve": "jouw j_curve"},
        "alt": {"first_year": "Voor het verzonnen aandeel van elektromotoren en van computers het jaar van jouw "
                              "first_year voor elk niveau: {rows}.",
                "era_growth": "De groei per jaar van de verzonnen productiviteitsindex in elk tijdvak, volgens jouw "
                              "era_growth: {rows}.",
                "j_curve": "De gemeten productiviteit van drie verzonnen bedrijven, jaar voor jaar, volgens jouw "
                           "j_curve met een opbrengst van 50: {rows}."},
        "first_year": {
            "title": "Jouw first_year, per niveau",
            "intro": "Voor elke verzonnen reeks het aandeel door de jaren heen, met een gestippelde lijn bij elk "
                     "niveau, en een stip waar het aandeel het niveau haalt volgens jouw first_year(years, shares, "
                     "level). De vakjes tonen jouw jaren.",
            "none": "Nog geen afbeelding: zodra je functie een jaar of None geeft voor elke reeks en elk niveau, "
                    "verschijnt de afbeelding hier.",
            "right": "Goed: elektromotoren gingen in 1907 over de 10 procent en in 1923 over de helft, 24 jaar na "
                     "1899; computers gingen in 2000 over de helft. Geen van beide reeksen haalde 75 procent in de "
                     "getoonde jaren.",
            "first": "Elk niveau krijgt het eerste jaar van de reeks: je voorwaarde klopt meteen. Vergelijkt je "
                     "voorwaarde het aandeel van jaar i met het niveau?",
            "fixed": "Elk niveau krijgt hetzelfde jaar, het jaar waarin het aandeel 50 haalt. Gebruikt je voorwaarde "
                     "`level`?",
            "never": "Elk niveau krijgt None: je voorwaarde klopt nooit bij deze aandelen. Klopt je voorwaarde zodra "
                     "het aandeel op of boven het niveau ligt?",
            "off": "Sommige jaren wijken af van de course. Geeft je functie het eerste jaar met een aandeel op of "
                   "boven het niveau?",
            "elsewhere": "Goed voor deze niveaus, alleen niet in elk geval van de check. Wat gebeurt er bij een "
                         "aandeel precies op het niveau?",
            "series": {"electric": "elektromotoren in fabrieken", "computers": "computers op het werk"},
            "count": "goed voor {n} van de 8 jaren",
        },
        "era_growth": {
            "title": "Jouw era_growth, per tijdvak",
            "intro": "Een staaf voor elk tijdvak van de verzonnen productiviteitsindex, zo hoog als de groei per jaar "
                     "van jouw era_growth(C.INDEX, start, end), met een grijze lijn bij het antwoord van de course en "
                     "jouw getal eronder.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elk tijdvak, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: 2,61 procent per jaar van 1950 tot 1973, slechts 1,14 terwijl computers zich verspreidden, "
                     "3,0 van 1995 tot 2005, en 1,1 na 2005. De verzonnen index heeft de vorm van de Solow-paradox: "
                     "eerst trage jaren, later snelle.",
            "hundred": "Elk tijdvak groeit vanaf 100, de stand van 1950, en zo groeien de latere tijdvakken te snel. "
                       "Welke waarde is de stand aan het begin van het tijdvak?",
            "upside": "Elke staaf zakt onder 0 terwijl de index steeg: de deling staat omgekeerd. Welke stand hoort "
                      "bovenaan?",
            "points": "De staven schieten ver boven de rand uit: een verschil in punten is geen verhouding. Welk "
                      "teken geeft hoeveel keer zo groot de index werd?",
            "level": "De staven schieten ver boven de rand uit: de stand aan het eind alleen is geen groei. Waardoor "
                     "deel je deze stand?",
            "years": "De staven zijn bijna 0: de jaren delen is iets anders dan de index delen. Waar staat de stand "
                     "van de index in een jaar?",
            "fixed": "Elk tijdvak gebruikt de standen van 1950 en 1973. Gebruikt je verhouding `start` en `end`?",
            "off": "Sommige staven wijken af van de course. Deelt je verhouding de stand aan het eind door de stand "
                   "aan het begin?",
            "elsewhere": "Goed voor deze tijdvakken, alleen niet in elk geval van de check. Werkt je functie voor elke "
                         "index en elke twee jaren?",
            "head": "groei per jaar, in procent",
            "count": "goed voor {n} van de 4 tijdvakken",
        },
        "j_curve": {
            "title": "Jouw j_curve, per bedrijf",
            "intro": "De gemeten productiviteit van de drie verzonnen bedrijven, jaar voor jaar, volgens jouw "
                     "j_curve(C.PLANS[name], 50): jouw stippen en lijnen, de lijnen van de course in grijs, en een "
                     "gestippelde lijn bij 100.",
            "none": "Nog geen afbeelding: zodra je functie een lijst met 8 getallen geeft voor elk plan, verschijnt "
                    "de afbeelding hier.",
            "right": "Goed: het bedrijf met het plan `big` zakt tot 70 en zit in jaar 4 weer boven 100; het bedrijf "
                     "met `steady` zakt tot 85 en zit in jaar 5 weer boven 100. Allebei eindigen op 130, en het "
                     "bedrijf met `none` blijft op 100.",
            "never": "De productiviteit zakt alleen en komt terug op 100: het reorganiseren levert nooit iets op. "
                     "Welke naam bevat wat de eerdere jaren opbouwden?",
            "share": "De opbrengst komt in hetzelfde jaar als het reorganiseren, en bouwt nooit op. Welke naam telt de "
                     "aandelen van de eerdere jaren op?",
            "unscaled": "De opbrengst voegt minder dan één punt toe, want `stock` is een aandeel. Wat is een heel jaar "
                        "reorganiseren waard?",
            "plus": "Elk jaar begint ver boven 100, ook zonder eerder reorganiseren. Welk teken laat de opbrengst "
                    "meegroeien met `stock`?",
            "off": "Sommige punten wijken af van de course. Telt elk jaar `payoff` punten op voor elk heel jaar "
                   "reorganiseren in de eerdere jaren?",
            "elsewhere": "Goed voor een opbrengst van 50, alleen niet in elk geval van de check. Gebruikt je functie "
                         "`payoff`, voor elke opbrengst?",
            "head": "gemeten productiviteit",
            "year": "jaar",
            "count": "goed voor {n} van de 24 jaren",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a value as Python prints it, a float with its decimal point. Text with a backtick or a
    brace goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    text_ = _written(_py(v)) if isinstance(_py(v), (dict, list, tuple, set, frozenset, float)) else check._as_value(_py(v))
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(check.same_value(_py(g), course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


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




def _poly(points: list, stroke: str, width: float = 1.2) -> str:
    """A line through points, as a polyline without fill."""
    coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{coords}" style="fill:none;stroke:{stroke};stroke-width:{width}"/>'


def _dot(x: float, y: float, good: bool, r: float = 3.0) -> list:
    """A value of the learner's as a dot: blue when right, purple with a dashed ring when it differs from the
    course's."""
    pred, loss, ink = _COLORS[0], _COLORS[1], _COLORS[2]
    out = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="fill:{pred if good else "var(--ea-loss-wash)"};'
           f'stroke:{pred if good else loss};stroke-width:1.2"/>']
    if not good:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 2.5:.1f}" style="fill:none;stroke:{ink};'
                   f'stroke-width:1;stroke-dasharray:2 1.5"/>')
    return out
def _number(v) -> bool:
    """True for a finite number that is not True or False."""
    v = _py(v)
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if mine == rows:
            return key
    return "off"



def _series() -> dict:
    """The two made-up series of first_year: the years and the shares of electric motors and of computers."""
    return {"electric": (YEARS, ELECTRIC), "computers": (COMPUTER_YEARS, COMPUTERS)}


def _year_or_none(v) -> bool:
    """True for None or a whole number that is not True or False."""
    v = _py(v)
    return v is None or (isinstance(v, int) and not isinstance(v, bool))


def _first_with(years, shares, level, holds) -> int:
    """first_year, with holds(year, share, level) as the condition in the loop."""
    for i in range(len(years)):
        if holds(years[i], shares[i], level):
            return years[i]
    return None


_FX = (8.0, 172.0)            # first_year: the left edge of each panel
_FTOP, _FBOT = 44.0, 114.0    # first_year: the height of 100 percent and of 0 percent


def _fy_y(share: float) -> float:
    return _FBOT - min(max(share, 0), 100) * (_FBOT - _FTOP) / 100


def first_year_picture(seen) -> str:
    """For each made-up series, a small line chart of its share with a dashed line at each level, a dot where the
    learner's first_year says the share reaches it, and the learner's years in cells below."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["first_year"]
    fn = _fn(seen)
    series = _series()
    got = _call(lambda: [[fn(list(ys), list(ss), lv) for lv in LEVELS] for ys, ss in series.values()]) if fn else None
    if type(got) is not list or len(got) != len(series) or not all(
            type(r) is list and len(r) == len(LEVELS) and all(_year_or_none(v) for v in r) for r in got):
        return _none(w)
    got = [[_py(v) for v in r] for r in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [[first_year(ys, ss, lv) for lv in LEVELS] for ys, ss in series.values()]
    good = [[g == v for g, v in zip(gr, wr)] for gr, wr in zip(got, want)]
    off = not all(all(r) for r in good)
    parts = []
    alt_rows = []
    for k, (key, (ys, ss)) in enumerate(series.items()):
        x0 = _FX[k]
        left, right = x0 + 24, x0 + 146

        def x_of(year, ys=ys, left=left, right=right) -> float:
            return left + (year - ys[0]) / (ys[-1] - ys[0]) * (right - left)
        parts.append(_t(x0, 32, w["series"][key], 8.5, 700, ink2))
        for value in (0, 50, 100):
            parts.append(_t(left - 4, _fy_y(value) + 3, str(value), 8, 500, ink3, "end"))
        parts.append(_line(left, _FBOT, right, _FBOT, ink3, 0.8))
        for lv in LEVELS:
            parts.append(_line(left, _fy_y(lv), right, _fy_y(lv), ink3, 0.7, "2 2"))
        parts += [_t(left, _FBOT + 11, str(ys[0]), 8, 500, ink3), _t(right, _FBOT + 11, str(ys[-1]), 8, 500, ink3, "end"),
                  _poly([(x_of(y), _fy_y(s)) for y, s in zip(ys, ss)], ink2, 1.4)]
        for j, lv in enumerate(LEVELS):
            g = got[k][j]
            if g is not None and ys[0] <= g <= ys[-1]:
                parts += _dot(x_of(g), _fy_y(lv), good[k][j])
            cx, cy = x0 + (j % 2) * 76, _FBOT + 20 + (j // 2) * 16
            parts.append(_t(cx, cy + 8.5, f"{lv}%", 8, 600, ink3))
            parts += _number_cell(cx + 26, cy, "None" if g is None else _cut(str(g)), good[k][j], 34)
        alt_rows.append(w["series"][key] + " " + ", ".join(f"{lv}% {g}" for lv, g in zip(LEVELS, got[k])))
    height = _foot(w, parts, _FBOT + 56, sum(sum(r) for r in good), off, [])
    if off:
        def each(holds) -> list:
            return [[_first_with(ys, ss, lv, holds) for lv in LEVELS] for ys, ss in series.values()]
        key_ = _which(got, {"first": each(lambda y, s, lv: True), "fixed": each(lambda y, s, lv: s >= 50),
                            "never": each(lambda y, s, lv: False)})
        note = _note(w[key_], _LOSS_UI)
    elif _elsewhere(seen, fn, first_year):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("first_year", lang, parts, height, off, alt_rows, note)


_EB, _EPX = 124.0, 20.0   # era_growth: the zero line, and the pixels for one percent a year


def _eg_y(growth: float) -> float:
    return _EB - min(max(growth, -0.9), 4.3) * _EPX


def _growths(ratio) -> list:
    """era_growth for each era, with ratio(index, start, end) in the place of the ratio."""
    return [round(100 * (ratio(INDEX, a, b) - 1) / (b - a), 2) for a, b in ERAS]


def era_growth_picture(seen) -> str:
    """A bar for each era of the made-up index, as high as the learner's growth per year, with a gray line at the
    course's answer and the learner's number below."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["era_growth"]
    fn = _fn(seen)
    got = _call(lambda: [fn(dict(INDEX), a, b) for a, b in ERAS]) if fn else None
    if type(got) is not list or len(got) != len(ERAS) or not all(_number(g) for g in got):
        return _none(w)
    got = [_py(g) for g in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [era_growth(INDEX, a, b) for a, b in ERAS]
    good_ = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good_)
    parts = [_t(8, 32, w["head"], 8, 700, ink2)]
    for value in (0, 2, 4):
        parts += [_t(30, _eg_y(value) + 3, str(value), 8, 500, ink3, "end"),
                  _line(36, _eg_y(value), 312, _eg_y(value), ink3, 0.8 if value == 0 else 0.6, "" if value == 0 else "2 2")]
    alt_rows = []
    for k, (a, b) in enumerate(ERAS):
        cx = 74 + 69 * k
        top = _eg_y(got[k])
        parts += [_rect(cx - 17, min(top, _EB), 34, abs(_EB - top), "var(--ea-pred-wash)" if good_[k]
                        else "var(--ea-loss-wash)", pred if good_[k] else loss, rx=2),
                  _line(cx - 22, _eg_y(want[k]), cx + 22, _eg_y(want[k]), ink3, 1.6),
                  _t(cx, _EB + 30, f"{a}–{b}", 8, 600, ink2, "middle")]
        parts += _number_cell(cx - 17, _EB + 35, _cut(_written(got[k])), good_[k], 34)
        alt_rows.append(f"{a}-{b} {got[k]:g}")
    height = _foot(w, parts, _EB + 56, sum(good_), off, [])
    if off:
        key = _which(got, {"hundred": _growths(lambda ix, a, b: ix[b] / 100),
                           "upside": _growths(lambda ix, a, b: ix[a] / ix[b]),
                           "points": _growths(lambda ix, a, b: ix[b] - ix[a]),
                           "level": _growths(lambda ix, a, b: ix[b]),
                           "years": _growths(lambda ix, a, b: b / a),
                           "fixed": _growths(lambda ix, a, b: ix[1973] / ix[1950])})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, era_growth):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("era_growth", lang, parts, height, off, alt_rows, note)


_JL, _JR = 44.0, 276.0      # j_curve: the left and the right end of the years
_JTOP, _JBOT = 46.0, 146.0  # j_curve: the height of 160 and of 60


def _jx(i: int) -> float:
    return _JL + i * (_JR - _JL) / 7


def _jy(v: float) -> float:
    return _JBOT - (min(max(v, 55), 165) - 60) * (_JBOT - _JTOP) / 100


def _measured_with(invest, extra) -> list:
    """j_curve, with extra(stock, share) in the place of the payoff of the earlier years."""
    stock, out = 0, []
    for share in invest:
        out.append(round(100 * (1 - share) + extra(stock, share), 1))
        stock = stock + share
    return out


def j_curve_picture(seen) -> str:
    """The measured productivity of the three made-up firms at a payoff of 50: the course's lines in gray, the
    learner's dots and lines on top, and a dashed line at 100."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["j_curve"]
    fn = _fn(seen)
    plans = list(PLANS)
    got = _call(lambda: [fn(list(PLANS[p]), PAYOFF) for p in plans]) if fn else None
    if type(got) is not list or len(got) != len(plans) or not all(
            type(r) is list and len(r) == len(PLANS[p]) and all(_number(v) for v in r) for r, p in zip(got, plans)):
        return _none(w)
    got = [[_py(v) for v in r] for r in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [j_curve(PLANS[p], PAYOFF) for p in plans]
    good = [[check.same_value(g, v) for g, v in zip(gr, wr)] for gr, wr in zip(got, want)]
    off = not all(all(r) for r in good)
    parts = [_t(8, 32, w["head"], 8, 700, ink2)]
    for value in (60, 100, 140):
        parts.append(_t(_JL - 6, _jy(value) + 3, str(value), 8, 500, ink3, "end"))
    parts += [_line(_JL, _jy(100), _JR, _jy(100), ink3, 0.8, "2 2"),
              _t(_JL, _JBOT + 13, "1", 8, 500, ink3, "middle"), _t(_JR, _JBOT + 13, "8", 8, 500, ink3, "middle"),
              _t((_JL + _JR) / 2, _JBOT + 13, w["year"], 8, 500, ink3, "middle")]
    for r in want:
        parts.append(_poly([(_jx(i), _jy(v)) for i, v in enumerate(r)], ink3, 1.2))
    alt_rows = []
    for r, p in enumerate(plans):
        right_ = all(good[r])
        parts.append(_poly([(_jx(i), _jy(v)) for i, v in enumerate(got[r])], pred if right_ else loss, 1.3))
        for i, v in enumerate(got[r]):
            parts += _dot(_jx(i), _jy(v), good[r][i], 2.4)
        alt_rows.append(f"{p} " + " ".join(f"{v:g}" for v in got[r]))
    ends = sorted(range(len(plans)), key=lambda r: -want[r][-1])
    y_label = -100.0
    for r in ends:
        y_label = max(_jy(want[r][-1]) + 3, y_label + 10)
        parts.append(_t(_JR + 8, y_label, plans[r], 8, 600, ink2, font=_MONO))
    height = _foot(w, parts, _JBOT + 22, sum(sum(r) for r in good), off, [])
    if off:
        def each(extra) -> list:
            return [_measured_with(PLANS[p], extra) for p in plans]
        key = _which(got, {"never": each(lambda st, sh: 0), "share": each(lambda st, sh: PAYOFF * sh),
                           "unscaled": each(lambda st, sh: st), "plus": each(lambda st, sh: PAYOFF + st)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, j_curve):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("j_curve", lang, parts, height, off, alt_rows, note)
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


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))




_ELECTRIC = (Named(YEARS, "C.YEARS"), Named(ELECTRIC, "C.ELECTRIC"))
_COMPUTERS = (Named(COMPUTER_YEARS, "C.COMPUTER_YEARS"), Named(COMPUTERS, "C.COMPUTERS"))
_INDEX = Named(INDEX, "C.INDEX")


def _plan(name: str) -> Named:
    return Named(PLANS[name], f'C.PLANS["{name}"]')
# exercise 1: first_year, the first year in which a share of use reaches a level
def _fy(fill: str) -> str:
    return ("def first_year(years, shares, level):\n    for i in range(len(years)):\n"
            f"        if {fill}:\n            return years[i]\n    return None\n")


_FY_START = _fy("...")
_FY = _fy("shares[i] >= level")
_FY_ABOVE = _fy("shares[i] > level")
_FY_OPPOSITE = _fy("shares[i] <= level")
_FY_FIXED = _fy("shares[i] >= 50")
_FY_YEARS = _fy("years[i] >= level")
_FY_EXACT = _fy("shares[i] == level")
_FY_LIST = _fy("shares >= level")
_FY_CALL = _fy("shares(i) >= level")
_FY_QUOTED = _fy('shares[i] >= "level"')


# exercise 2: era_growth, the average growth per year of a productivity index in an era
def _eg(fill: str) -> str:
    return ("def era_growth(index, start, end):\n    years = end - start\n"
            f"    growth = 100 * ({fill} - 1)\n    return round(growth / years, 2)\n")


_EG_START = _eg("...")
_EG = _eg("index[end] / index[start]")
_EG_HUNDRED = _eg("index[end] / 100")
_EG_UPSIDE = _eg("index[start] / index[end]")
_EG_POINTS = _eg("index[end] - index[start]")
_EG_LEVEL = _eg("index[end]")
_EG_YEARS = _eg("end / start")
_EG_FIXED = _eg("index[1973] / index[1950]")
_EG_CALL = _eg("index(end) / index(start)")
_EG_KEY = _eg('index["end"] / index["start"]')


# exercise 3: j_curve, the measured productivity of a firm that puts part of its work into reorganizing
def _jc(fill: str) -> str:
    return ("def j_curve(invest, payoff):\n    stock = 0\n    measured = []\n    for share in invest:\n"
            f"        now = 100 * (1 - share) + {fill}\n        measured.append(round(now, 1))\n"
            "        stock = stock + share\n    return measured\n")


_JC_START = _jc("...")
_JC = _jc("payoff * stock")
_JC_FIFTY = _jc("50 * stock")
_JC_SHARE = _jc("payoff * share")
_JC_NEVER = _jc("0")
_JC_UNSCALED = _jc("stock")
_JC_PLUS = _jc("payoff + stock")
_JC_LIST = _jc("payoff * invest")
_JC_QUOTED = _jc('payoff * "stock"')

# The visible cases of first_year ask for levels that no share hits exactly, so that > gives the same as >=; the hidden
# cases add a share of exactly 14, a first share of exactly 2 and a level that is never reached. The visible cases of
# era_growth both start in 1950, when the index is 100, so that dividing by 100 gives the same; the hidden cases add the
# later eras. The visible cases of j_curve both have a payoff of 50, so that 50 written in gives the same; the hidden
# cases add payoffs of 20, 0 and 100.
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


_TEXT_MISTAKE = {
    "en": "`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of text, and Python "
          "takes any text that is not empty as true. What happens without the quotes?",
    "nl": "`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk tekst, en "
          "Python ziet elke tekst met inhoud als waar. Wat gebeurt er zonder de aanhalingstekens?",
}


EXERCISES = {
    "first_year": FunctionBox(
        name="first_year",
        function="first_year",
        start=_FY_START,
        solution=_FY,
        visible=[(*_ELECTRIC, 50), (*_ELECTRIC, 25)],
        hidden=[(*_ELECTRIC, 14), (*_ELECTRIC, 3), (*_ELECTRIC, 90), (*_COMPUTERS, 50), (*_COMPUTERS, 10),
                (*_COMPUTERS, 2), (_named([2000, 2010]), _named([30, 60]), 40), (_named([]), _named([]), 10)],
        show=_shown,
        first=[_DOTS],
        picture=first_year_picture,
        mistakes=[
            Mistake("opposite", wrong=_FY_OPPOSITE,
                    en="`{call}` gives {got}, and it should give {want}: your condition holds for a share at or below "
                       "the level, so your function stops at the first year. Should the share be above the level, or "
                       "below it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt bij een aandeel op of onder "
                       "het niveau, en zo stopt je functie bij het eerste jaar. Moet het aandeel boven het niveau "
                       "liggen, of eronder?"),
            Mistake("years", wrong=_FY_YEARS,
                    en="`{call}` gives {got}, and it should give {want}: `years[i]` is a year, like 1899, and every "
                       "year is far above any level. Which list holds the shares?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `years[i]` is een jaar, zoals 1899, en elk jaar "
                       "ligt ver boven elk niveau. Welke lijst bevat de aandelen?"),
            Mistake("fixed", wrong=_FY_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your condition always looks for 50, whatever "
                       "the level. Which name holds the level the check asks for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde zoekt altijd naar 50, welk niveau "
                       "de check ook vraagt. Welke naam bevat het gevraagde niveau?"),
            Mistake("exact", wrong=_FY_EXACT,
                    en="`{call}` gives {got}, and it should give {want}: with `==`, your condition holds only for a "
                       "share exactly at the level, and few shares hit it. Does a share above the level reach it too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `==` klopt je voorwaarde alleen bij een "
                       "aandeel precies op het niveau, en weinig aandelen komen daar precies uit. Haalt een aandeel "
                       "boven het niveau dit niveau ook?"),
            Mistake("list", error=_type_error("'>='", "'list'"),
                    en="With `{call}`, your function stops with a `TypeError`: `shares` is the whole list, and Python "
                       "cannot compare a list with a number. Which share belongs to year `i`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `shares` is de hele lijst, en Python kan een "
                       "lijst niet vergelijken met een getal. Welk aandeel hoort bij jaar `i`?"),
            Mistake("call", error=_type_error("not callable"),
                    en="With `{call}`, your function stops with a `TypeError`: round brackets call a function, and "
                       "`shares` is a list. Which brackets pick one item of a list?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: ronde haakjes roepen een functie aan, en "
                       "`shares` is een lijst. Met welke haakjes kies je één item uit een lijst?"),
            Mistake("quoted", error=_type_error("'>='", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `\"level\"` with quotes is a piece of "
                       "text, and Python cannot compare a number with text. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `\"level\"` met aanhalingstekens is een stuk "
                       "tekst, en Python kan een getal niet vergelijken met tekst. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the share of year `i` reaches `level`.",
                      "nl": "Vervang de `...` door een voorwaarde: het aandeel van jaar `i` haalt `level`."},
            "arguments": _args_text("years, shares, level", {"en": "a list of years, a list of shares and a level",
                                                             "nl": "een lijst met jaren, een lijst met aandelen en "
                                                                   "een niveau"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold once the share "
                            "of year `i` is at or above `level`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde zodra het aandeel van "
                            "jaar `i` op of boven `level` ligt?"},
            "almost": {"en": "Right for the cases the check shows first, where no share is exactly the level. But "
                             "`{call}` gives {got}, and it should give {want}. Does a share equal to `level` reach "
                             "it?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder aandeel precies op het "
                             "niveau. Alleen geeft `{call}` {got}, en het moet {want} zijn. Haalt een aandeel gelijk "
                             "aan `level` dit niveau?"},
            "unreached": {"en": "With `{call}`, your function gives `None`, and it should give a year: it never gets "
                                "to a `return years[i]`. Is that line still under the condition, and is `return None` "
                                "after the loop, not inside it?",
                          "nl": "Met `{call}` geeft je functie `None`, en het moet een jaar zijn: je functie komt "
                                "nooit bij een `return years[i]`. Staat deze regel nog onder de voorwaarde, en staat "
                                "`return None` na de loop, en niet erin?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many years did each series take to go "
                              "from 10 percent to half?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel jaar deed elke reeks over de weg "
                              "van 10 procent naar de helft?"},
        },
    ),
    "era_growth": FunctionBox(
        name="era_growth",
        function="era_growth",
        start=_EG_START,
        solution=_EG,
        visible=[(_INDEX, 1950, 1973), (_INDEX, 1950, 1995)],
        hidden=[(_INDEX, 1973, 1995), (_INDEX, 1995, 2005), (_INDEX, 2005, 2019), (_INDEX, 1950, 2019),
                (_named({2000: 50, 2010: 55}), 2000, 2010)],
        show=_shown,
        first=[_DOTS],
        picture=era_growth_picture,
        mistakes=[
            Mistake("upside", wrong=_EG_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: your growth comes out below 0 while the index "
                       "rose, since the division is upside down. Which level goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je groei komt onder 0 uit terwijl de index "
                       "steeg, want de deling staat omgekeerd. Welke stand hoort bovenaan?"),
            Mistake("points", wrong=_EG_POINTS,
                    en="`{call}` gives {got}, and it should give {want}: minus gives the difference in points, like "
                       "60, and the formula needs a ratio, like 1.6. Which sign gives how many times larger the index "
                       "got?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: min geeft het verschil in punten, zoals 60, en "
                       "de formule vraagt een verhouding, zoals 1,6. Welk teken geeft hoeveel keer zo groot de index "
                       "werd?"),
            Mistake("level", wrong=_EG_LEVEL,
                    en="`{call}` gives {got}, and it should give {want}: the level at the end alone, like 160, is not "
                       "a ratio. What do you divide it by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de stand aan het eind alleen, zoals 160, is "
                       "geen verhouding. Waardoor deel je deze stand?"),
            Mistake("years", wrong=_EG_YEARS,
                    en="`{call}` gives {got}, and it should give {want}: `end / start` divides the years, like 1973 by "
                       "1950, and not the index. Where is the level of the index in a year?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `end / start` deelt de jaren, zoals 1973 door "
                       "1950, en niet de index. Waar staat de stand van de index in een jaar?"),
            Mistake("fixed", wrong=_EG_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your ratio always uses 1950 and 1973, "
                       "whatever the era. Which names hold the years of the era?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verhouding gebruikt altijd 1950 en 1973, "
                       "welk tijdvak de check ook vraagt. Welke namen bevatten de jaren van het tijdvak?"),
            Mistake("call", error=_type_error("not callable"),
                    en="With `{call}`, your function stops with a `TypeError`: round brackets call a function, and "
                       "`index` is a dict. Which brackets look up a value by its key?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: ronde haakjes roepen een functie aan, en "
                       "`index` is een dict. Met welke haakjes zoek je een waarde op bij een key?"),
            Mistake("key", error=_key_error(("end", "start")),
                    en="With `{call}`, your function stops with a `KeyError`: `\"end\"` with quotes is the word *end*, "
                       "and the keys of the index are years. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"end\"` met aanhalingstekens is het woord "
                       "*end*, en de keys van de index zijn jaren. Wat gebeurt er zonder de aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the level of `end` divided by the level of `start`.",
                      "nl": "Vervang de `...` door de stand van `end` gedeeld door de stand van `start`."},
            "arguments": _args_text("index, start, end", {"en": "an index and two years",
                                                          "nl": "een index en twee jaren"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your ratio divide the level of the "
                            "index at `end` by its level at `start`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je verhouding de stand van de index "
                            "bij `end` door de stand bij `start`?"},
            "almost": {"en": "Right for the cases the check shows first, which both start in 1950, when the index is "
                             "100. But `{call}` gives {got}, and it should give {want}. Does your ratio use the level "
                             "at `start`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, allebei met een start in 1950, "
                             "bij een index van 100. Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je "
                             "verhouding de stand bij `start`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which two eras did productivity grow slowly "
                              "while a new technology spread?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke twee tijdvakken groeide de "
                              "productiviteit langzaam, terwijl een nieuwe technologie zich verspreidde?"},
        },
    ),
    "j_curve": FunctionBox(
        name="j_curve",
        function="j_curve",
        start=_JC_START,
        solution=_JC,
        visible=[(_plan("steady"), 50), (_plan("big"), 50)],
        hidden=[(_plan("steady"), 20), (_plan("big"), 0), (_plan("none"), 50), (_plan("steady"), 100),
                (_named([]), 50)],
        show=_shown,
        first=[_DOTS],
        picture=j_curve_picture,
        mistakes=[
            Mistake("share", wrong=_JC_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: with `share`, the reorganizing of this year "
                       "pays off in the same year, and never builds up. Which name adds up the shares of the years "
                       "before?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `share` levert het reorganiseren van dit "
                       "jaar meteen in hetzelfde jaar op, en bouwt het nooit op. Welke naam telt de aandelen van de "
                       "eerdere jaren op?"),
            Mistake("never", wrong=_JC_NEVER,
                    en="`{call}` gives {got}, and it should give {want}: with 0, the reorganizing never pays off, so "
                       "productivity only dips and comes back to 100. What do the earlier years add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met 0 levert het reorganiseren nooit iets op: "
                       "de productiviteit zakt alleen en komt terug op 100. Wat voegen de eerdere jaren toe?"),
            Mistake("unscaled", wrong=_JC_UNSCALED,
                    en="`{call}` gives {got}, and it should give {want}: `stock` is a share, like 0.3, so alone it "
                       "adds less than one point. What is each whole year of reorganizing worth?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `stock` is een aandeel, zoals 0,3, en zonder "
                       "`payoff` voegt het minder dan één punt toe. Wat is elk heel jaar reorganiseren waard?"),
            Mistake("plus", wrong=_JC_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: plus adds `payoff` points in every year, "
                       "even before any reorganizing. Which sign makes the payoff grow with `stock`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: plus telt in elk jaar `payoff` punten op, ook "
                       "zonder eerder reorganiseren. Welk teken laat de opbrengst meegroeien met `stock`?"),
            Mistake("list", error=_type_error("'float'", "'list'"),
                    en="With `{call}`, your function stops with a `TypeError`: `invest` is the whole plan, a list, "
                       "and Python cannot add a list to a number. Which name holds the shares of the years before, "
                       "added up?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `invest` is het hele plan, een lijst, en "
                       "Python kan een lijst niet optellen bij een getal. Welke naam bevat de opgetelde aandelen van "
                       "de eerdere jaren?"),
            Mistake("quoted", error=_type_error("'float'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `\"stock\"` with quotes is a piece of "
                       "text, and Python cannot add text to a number. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `\"stock\"` met aanhalingstekens is een stuk "
                       "tekst, en Python kan tekst niet optellen bij een getal. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the payoff of the earlier years: `payoff` points for each whole "
                            "year in `stock`.",
                      "nl": "Vervang de `...` door de opbrengst van de eerdere jaren: `payoff` punten voor elk heel "
                            "jaar in `stock`."},
            "arguments": _args_text("invest, payoff", {"en": "a plan and a payoff", "nl": "een plan en een opbrengst"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each year add `payoff` points for "
                            "each whole year of reorganizing before it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elk jaar `payoff` punten op voor elk "
                            "heel jaar reorganiseren in de eerdere jaren?"},
            "almost": {"en": "Right for the cases the check shows first, which both have a payoff of 50. But `{call}` "
                             "gives {got}, and it should give {want}. Does your function use `payoff`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, allebei met een opbrengst van "
                             "50. Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je functie "
                             "`payoff`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which firm dips deepest, and which is back "
                              "above 100 first?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk bedrijf zakt het diepst, en welk zit "
                              "als eerste weer boven 100?"},
        },
    ),
}

REQUIRED = ["first_year", "era_growth", "j_curve", "recall"]

CASES = [
    ("first_year", _FY_START, "empty", None),
    ("first_year", "", "empty", None),
    ("first_year", _FY, "correct", None),
    ("first_year", _fy("level <= shares[i]"), "correct", None),
    ("first_year", _fy("not shares[i] < level"), "correct", None),
    ("first_year", _FY_ABOVE, "almost", None),
    ("first_year", _FY_OPPOSITE, "wrong", "opposite"),
    ("first_year", _fy("shares[i] < level"), "wrong", None),
    ("first_year", _FY_YEARS, "wrong", "years"),
    ("first_year", _FY_FIXED, "wrong", "fixed"),
    ("first_year", _FY_EXACT, "wrong", "exact"),
    ("first_year", _FY_LIST, "error", "list"),
    ("first_year", _FY_CALL, "error", "call"),
    ("first_year", _FY_QUOTED, "error", "quoted"),
    ("first_year", _fy("shares[j] >= level"), "error", None),
    ("first_year", _fy("shares[i] >= level)"), "error", None),
    ("first_year", _FY.replace("def first_year(years, shares, level):", "def first_year(years, shares):"), "error",
     "arguments"),
    ("first_year", _FY.replace("            return years[i]\n", "            answer = years[i]\n"), "wrong",
     "unreached"),
    ("first_year", _FY.replace("    return None\n", "        return None\n"), "wrong", "unreached"),
    ("first_year", _FY.replace("            return years[i]\n", "            print(years[i])\n"), "wrong", "prints"),
    ("first_year", _FY + "    more = ...\n", "wrong", "dots-left"),
    ("first_year", "x = 1\n", "wrong", "no-function"),
    ("era_growth", _EG_START, "empty", None),
    ("era_growth", "", "empty", None),
    ("era_growth", _EG, "correct", None),
    ("era_growth", _eg("(index[end] / index[start])"), "correct", None),
    ("era_growth", "def era_growth(index, start, end):\n    ratio = index[end] / index[start]\n"
                   "    return round(100 * (ratio - 1) / (end - start), 2)\n", "correct", None),
    ("era_growth", _EG_HUNDRED, "almost", None),
    ("era_growth", _EG_UPSIDE, "wrong", "upside"),
    ("era_growth", _EG_POINTS, "wrong", "points"),
    ("era_growth", _EG_LEVEL, "wrong", "level"),
    ("era_growth", _EG_YEARS, "wrong", "years"),
    ("era_growth", _EG_FIXED, "wrong", "fixed"),
    ("era_growth", _EG_CALL, "error", "call"),
    ("era_growth", _EG_KEY, "error", "key"),
    ("era_growth", _eg("index[ende] / index[start]"), "error", None),
    ("era_growth", _eg("index[end] / index[start])"), "error", None),
    ("era_growth", _EG.replace("def era_growth(index, start, end):", "def era_growth(index, start):"), "error",
     "arguments"),
    ("era_growth", _EG.replace("return round(growth / years, 2)", "answer = round(growth / years, 2)"), "wrong",
     "no-return"),
    ("era_growth", _EG.replace("return round(growth / years, 2)", "print(round(growth / years, 2))"), "wrong",
     "prints"),
    ("era_growth", _EG + "    more = ...\n", "wrong", "dots-left"),
    ("era_growth", "x = 1\n", "wrong", "no-function"),
    ("j_curve", _JC_START, "empty", None),
    ("j_curve", "", "empty", None),
    ("j_curve", _JC, "correct", None),
    ("j_curve", _jc("stock * payoff"), "correct", None),
    ("j_curve", _jc("(payoff * stock)"), "correct", None),
    ("j_curve", _JC_FIFTY, "almost", None),
    ("j_curve", _JC_SHARE, "wrong", "share"),
    ("j_curve", _JC_NEVER, "wrong", "never"),
    ("j_curve", _JC_UNSCALED, "wrong", "unscaled"),
    ("j_curve", _JC_PLUS, "wrong", "plus"),
    ("j_curve", _JC_LIST, "error", "list"),
    ("j_curve", _JC_QUOTED, "error", "quoted"),
    ("j_curve", _jc("payoff * Stock"), "error", None),
    ("j_curve", _jc("payoff * stock)"), "error", None),
    ("j_curve", _JC.replace("def j_curve(invest, payoff):", "def j_curve(invest):"), "error", "arguments"),
    ("j_curve", _JC.replace("    return measured\n", "    answer = measured\n"), "wrong", "no-return"),
    ("j_curve", _JC.replace("    return measured\n", "    print(measured)\n"), "wrong", "prints"),
    ("j_curve", _JC + "    more = ...\n", "wrong", "dots-left"),
    ("j_curve", "x = 1\n", "wrong", "no-function"),
]
