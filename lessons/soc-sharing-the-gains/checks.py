# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-sharing-the-gains: part gives the slice of a profit that falls inside one bracket; owed
adds up what a firm owes under the example schedule of the windfall clause, bracket by bracket, as an income tax does;
months counts how many whole months a fund can pay everyone a fixed amount, with a while loop.

Sources, read on 4 December 2026. Amounts in US dollars or euros, as the sources give them.
- Cullen O'Keefe, Peter Cihon, Ben Garfinkel, Carrick Flynn, Jade Leung and Allan Dafoe, The Windfall Clause:
  Distributing the Benefits of AI for the Common Good, arXiv:1912.11595, version 1 of 25 December 2019, version 2 of
  24 January 2020, a short version for the proceedings of AIES, https://arxiv.org/abs/1912.11595: the clause is "an
  ex ante commitment by AI firms to donate a significant amount of any eventual extremely large profits"; windfall
  means "profits that a firm could not earn without achieving fundamental, economically transformative breakthroughs
  in AI capabilities"; table 2, profits as a portion of gross world product (GWP) and the marginal obligation: 0% up
  to 0.1%, 1% from 0.1% to 1%, 20% from 1% to 10%, 50% from 10% to 100%; the function "would operate similar to an
  income tax"; section 4: a firm that earns 5 trillion dollars (2010 dollars) of profit in 2060, when GWP is 268
  trillion, would owe 488.12 billion; discounted at 10% a year, its present cost is 64.934 billion, and with a chance
  of windfall of 1%, the expected present cost is 649.34 million; "the expected cost of the commitment should be quite
  low"; "it depends only on convincing individual firms, not political majorities"; "Crafting a Clause with
  meaningful monitoring and enforcement mechanisms is a significant task"; "We do worry that the Clause could be
  circumvented".
- Ministry of Social Affairs and Health of Finland and Kela, press release of 6 May 2020,
  https://stm.fi/en/-/perustulokokeilun-tulokset-tyollisyysvaikutukset-vahaisia-toimeentulo-ja-psyykkinen-terveys-koettiin-paremmaksi:
  from 1 January 2017 to 31 December 2018, 2,000 unemployed people, picked at random from those who got an
  unemployment benefit from Kela in November 2016, got a monthly tax-exempt basic income of 560 euros, whatever else
  they earned; from November 2017 to October 2018, the basic income "increased the number of days of employment by 6
  days and the basic income recipients were employed for 78 days on average"; "The basic income recipients were more
  satisfied with their lives and experienced less mental strain than the control group."; Hämäläinen of the research
  institute VATT: "All in all, the employment effects were small."
- Chabeli Carrazana, The 19th, reprinted by Route Fifty, 23 July 2024,
  https://www.route-fifty.com/management/2024/07/results-biggest-study-guaranteed-income-programs-are-finally/398260/:
  the study of OpenResearch followed 3,000 people aged 21 to 40 in Illinois and Texas from 2020 to 2023; 1,000 of them
  got 1,000 dollars a month for three years, the rest 50 dollars a month; Sam Altman and OpenAI gave more than 24
  million dollars; those with 1,000 dollars spent 67 dollars a month more on food, 52 more on rent and 50 more on
  transport, and worked about 1.3 hours a week less; Luke Shaefer: "It's hard to find the employment impacts as
  anything but modest"; Elizabeth Rhodes: "We are learning that cash is an imprecise instrument if you want to move the
  same outcome for everyone".
- Kevin J. Delaney, Quartz, reprinted by the World Economic Forum on 20 February 2017,
  https://www.weforum.org/stories/emerging-technologies/bill-gates-this-is-why-we-should-tax-robots/: Bill Gates: "If a
  robot comes in to do the same thing, you'd think that we'd tax the robot at a similar level."; the money could pay
  for care of the elderly, smaller classes and help for children with special needs; "You ought to be willing to raise
  the tax level and even slow down the speed"; the European Parliament rejected a tax on owners of robots on 16
  February 2017.
- Tech Times, 18 March 2021,
  https://www.techtimes.com/articles/258148/20210318/openai-give-13-500-american-adult-anually-sam-altman-world.htm:
  Sam Altman's essay Moore's Law for Everything proposes an American Equity Fund, paid by 2.5% of the market value of
  large companies each year and 2.5% of the value of land, and 13,500 dollars a year for every American adult.
- Bret Taylor, OpenAI, Built to benefit everyone, 28 October 2025, https://openai.com/index/built-to-benefit-everyone:
  the nonprofit, now the OpenAI Foundation, holds equity in the for-profit valued at about 130 billion dollars and keeps
  control of the for-profit, now OpenAI Group PBC; "The nonprofit remains in control of the for-profit, and now has a
  direct path to major resources before AGI arrives."; the foundation starts with a commitment of 25 billion dollars
  across two areas, health and AI resilience.
- James O'Donnell, MIT Technology Review, 6 July 2026,
  https://www.technologyreview.com/2026/07/06/1140176/your-familys-300-stake-in-openai/: a reported government stake of
  5% in OpenAI, valued at 852 billion dollars, would be about 42.6 billion, or about 320 dollars of equity for each of
  roughly 133 million American households; "My main takeaway is that these plans currently function more as a story
  than a policy."
- United Nations, Day of Eight Billion, https://www.un.org/development/desa/pd/node/4259: on 15 November 2022, the world
  population was projected to reach 8 billion.

The amounts of the exercises are the paper's example in billions of 2010 dollars, and the fund of exercise 3 is the
course's own sum: nobody has promised to pay a basic income from a windfall clause.
The values of the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-sharing-the-gains"
LANGS = ("en", "nl")

# The example schedule of the windfall clause (table 2 of the paper): from and to, as a share of gross world product,
# and the share of the profits inside that bracket that the firm owes.
BRACKETS = [(0.0, 0.001, 0.0), (0.001, 0.01, 0.01), (0.01, 0.1, 0.2), (0.1, 1.0, 0.5)]
GWP = 268_000      # gross world product in 2060 in the paper's example, in billions of 2010 dollars
PROFIT = 5_000     # the profit of the firm in the paper's example, in billions of 2010 dollars
PEOPLE = 8         # people in the world, in billions: about 8 billion since November 2022


def part(profit, low, high):
    return max(min(profit, high) - low, 0)


def owed(profit, gwp):
    total = 0
    for low, high, rate in BRACKETS:
        amount = part(profit, low * gwp, high * gwp)
        total = total + amount * rate
    return total


def months(fund, people, amount):
    count = 0
    while fund >= people * amount:
        fund = fund - people * amount
        count = count + 1
    return count


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    payment = owed(PROFIT, GWP)
    return {
        "share": round(PROFIT / GWP * 100, 2),                       # the firm's profit, in % of GWP
        "edges": [round(high * GWP) for _, high, _ in BRACKETS[:3]],  # 268, 2,680 and 26,800 billion
        "parts": [round(part(PROFIT, low * GWP, high * GWP), 2) for low, high, _ in BRACKETS],
        "slices": [round(part(PROFIT, low * GWP, high * GWP) * rate, 2) for low, high, rate in BRACKETS],
        "payment": round(payment, 2),                                 # 488.12 billion
        "rate": round(payment / PROFIT * 100, 1),                     # what share of its profit the firm gives
        "per_person": round(payment / PEOPLE, 2),                     # dollars for each person in the world
        "months_5": months(payment, PEOPLE, 5),                       # 5 dollars a month for everyone
        "months_50": months(payment, PEOPLE, 50),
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
        "title": "The windfall clause, bracket by bracket",
        "steps": "Share of the profit owed in each bracket",
        "axis": "profit as a share of gross world product",
        "firm": "the example: {share}%",
        "example": "The paper's example, in billions of 2010 dollars",
        "profit": "profit",
        "owed": "owed",
        "total": "{payment}, or {rate}% of the profit",
        "source": ("Table 2 and section 4 of O'Keefe and others (2020):",
                   "gross world product 268,000 billion in 2060."),
        "alt": "Two charts. The share of the profit owed in each bracket: 0% up to 0.1% of gross world product, 1% "
               "from 0.1% to 1%, 20% from 1% to 10%, and 50% above. The paper's example, a profit of 5,000 billion "
               "dollars, {share}% of gross world product: {slices}; owed in all {payment} billion, {rate}% of the "
               "profit.",
        "slice": "from {low} to {high} at {rate}%, {owed}",
    },
    "nl": {
        "title": "De windfall clause, schijf voor schijf",
        "steps": "Deel van de winst per schijf voor de afdracht",
        "axis": "winst als deel van het bruto wereldproduct",
        "firm": "het voorbeeld: {share}%",
        "example": "Het voorbeeld uit het paper, in miljard dollar van 2010",
        "profit": "winst",
        "owed": "afdracht",
        "total": "{payment}, of {rate}% van de winst",
        "source": ("Tabel 2 en paragraaf 4 van O'Keefe en anderen (2020):",
                   "bruto wereldproduct 268.000 miljard in 2060."),
        "alt": "Twee grafieken. Het deel van de winst per schijf voor de afdracht: 0% tot 0,1% van het bruto "
               "wereldproduct, 1% van 0,1% tot 1%, 20% van 1% tot 10%, en 50% daarboven. Het voorbeeld uit het "
               "paper, een winst van 5.000 miljard dollar, {share}% van het bruto wereldproduct: {slices}; in totaal "
               "een afdracht van {payment} miljard, {rate}% van de winst.",
        "slice": "van {low} tot {high} tegen {rate}%, {owed}",
    },
}

_LX0, _LX1 = 40.0, 300.0     # idea: the log axis of the steps, from 0.01% to 100% of GWP
_BX0, _BX1 = 50.0, 300.0     # idea: the bar of the example, from 0 to PROFIT


def _num_text(v: float, lang: str, digits: int = 2) -> str:
    """A number as the lesson writes it: 2,680 and 24.12 in English, 2.680 and 24,12 in Dutch."""
    text_ = f"{v:,.{digits}f}" if v != int(v) else f"{int(v):,}"
    if lang == "nl":
        text_ = text_.replace(",", "_").replace(".", ",").replace("_", ".")
    return text_


def _percent(share: float, lang: str) -> str:
    """A share of GWP as a percentage: 0.1 or 0,1."""
    text_ = f"{share * 100:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _lx(share: float) -> float:
    return _LX0 + (math.log10(share) + 4) / 4 * (_LX1 - _LX0)


def _bx(v: float) -> float:
    return _BX0 + v / PROFIT * (_BX1 - _BX0)


def idea_picture(lang: str) -> str:
    """Ink only: above, the share of the profit owed in each bracket, as steps over a log axis of the profit as a
    share of gross world product, with the paper's example firm marked; below, the example's profit of 5,000 billion
    as one bar cut at the edges of the brackets, and what it owes as a much shorter bar."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    f = numbers()
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(8, 34, w["steps"], 9.5, 700, ink)]
    top, bottom = 58.0, 120.0

    def ry(rate):
        return bottom - rate / 0.5 * (bottom - top)

    for rate in (0.0, 0.2, 0.5):
        parts.append(_line(_LX0, ry(rate), _LX1, ry(rate), ink3, 0.4))
    for k in range(5):
        share = 10.0 ** (k - 4)
        x = _lx(share)
        parts += [_line(x, bottom, x, bottom + 3, ink3, 0.8),
                  _t(x, bottom + 13, _percent(share, lang) + "%", 8, 500, ink2, "middle")]
    parts.append(_t((_LX0 + _LX1) / 2, bottom + 25, w["axis"], 8, 500, ink3, "middle"))
    points = []
    for low, high, rate in BRACKETS:
        x0, x1 = _lx(max(low, 1e-4)), _lx(high)
        points += [f"{x0:.1f},{ry(rate):.1f}", f"{x1:.1f},{ry(rate):.1f}"]
        label_y = ry(rate) - 4 if rate < 0.5 else ry(rate) + 11
        parts.append(_t((x0 + x1) / 2, label_y, f"{rate * 100:g}%", 8.5, 700, ink, "middle"))
    parts.append(f'<polyline points="{" ".join(points)}" style="fill:none;stroke:{ink};stroke-width:1.6"></polyline>')
    share = PROFIT / GWP
    xf = _lx(share)
    parts += [_line(xf, top - 4, xf, bottom, ink2, 1, "3 2"),
              _t(xf - 4, top - 6, w["firm"].format(share=_num_text(f["share"], lang)), 8, 500, ink2, "end")]
    # the example: the profit cut at the edges of the brackets, and what it owes
    y0 = 176.0
    parts.append(_t(8, y0 - 14, w["example"], 9.5, 700, ink))
    parts.append(_t(_BX0 - 6, y0 + 10, w["profit"], 8, 700, ink2, "end"))
    edges = [0, *[e for e in f["edges"] if e < PROFIT], PROFIT]
    for (a, b), rate, slice_ in zip(zip(edges, edges[1:]), [r for _, _, r in BRACKETS], f["slices"]):
        parts.append(_rect(_bx(a), y0, _bx(b) - _bx(a), 14, "var(--ea-inset)", ink2, rx=1))
        label = f"{rate * 100:g}%" if not slice_ else f"{rate * 100:g}%: {_num_text(slice_, lang)}"
        if b - a > 600:
            parts.append(_t((_bx(a) + _bx(b)) / 2, y0 + 10, label, 8, 700, ink, "middle"))
    for e in edges[1:]:
        parts.append(_t(_bx(e), y0 + 26, _num_text(e, lang), 8, 500, ink2, "middle"))
    parts.append(_t(_bx(0) + 2, y0 - 3, "0%", 8, 500, ink3))
    yo = y0 + 38
    parts += [_t(_BX0 - 6, yo + 10, w["owed"], 8, 700, ink2, "end"),
              _rect(_bx(0), yo, _bx(f["payment"]) - _bx(0), 14, ink, ink, rx=1),
              _t(_bx(f["payment"]) + 5, yo + 10, w["total"].format(payment=_num_text(f["payment"], lang),
                                                                      rate=_num_text(f["rate"], lang, 1)),
                 8.5, 700, ink)]
    ys = yo + 34
    parts += [_line(8, ys - 10, 322, ys - 10, ink3, 0.8),
              _t(8, ys, w["source"][0], 8, 500, ink3), _t(8, ys + 11, w["source"][1], 8, 500, ink3)]
    rates = [r for _, _, r in BRACKETS]
    slices = "; ".join(w["slice"].format(low=_num_text(a, lang), high=_num_text(b, lang), rate=f"{rate * 100:g}",
                                         owed=_num_text(s, lang))
                       for (a, b), rate, s in zip(zip(edges, edges[1:]), rates, f["slices"]))
    alt = w["alt"].format(share=_num_text(f["share"], lang), slices=slices, payment=_num_text(f["payment"], lang),
                          rate=_num_text(f["rate"], lang, 1))
    return _svg(ys + 19, alt, parts)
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
        "yours": {"part": "your part", "owed": "your owed", "months": "your months"},
        "alt": {"part": "For three profits, the slices your part gives in the four brackets of the example, and their "
                        "sum: {rows}.",
                "owed": "For eight profits, from 0.1% to 50% of gross world product, the share of the profit your owed "
                        "says the firm gives: {rows}.",
                "months": "For eight funds, the months your months says the fund pays 8 billion people 5 dollars "
                          "each: {rows}."},
        "part": {
            "title": "Your part, three profits in four brackets",
            "intro": "For three profits, 1,000, 5,000 and 30,000 billion, the slice your `part` gives in each bracket "
                     "of the example, with gross world product at 268,000 billion. The last column adds up your "
                     "slices: the course's slices of a profit always add up to the profit.",
            "none": "No picture yet: once your function gives a number for each profit and bracket, it appears here.",
            "right": "Right: each profit is cut into slices that add up to the profit, and a bracket above the profit "
                     "gets nothing. In which bracket lies most of the profit of 30,000?",
            "whole": "Your slices run on past the top of their bracket, so they add up to more than the profit. Which "
                     "number stops a slice at `high`?",
            "width": "Your slices fill every bracket, even above the profit: a profit of 1,000 gets a slice in all "
                     "four. Where does the profit end?",
            "zero": "Your slices count from zero, not from the bottom of their bracket, so they add up to far more than "
                    "the profit. What do you take off?",
            "max": "Your slices are at least as wide as their bracket: `max` gives the larger of two numbers. Which "
                   "function gives the smaller?",
            "off": "Some cells differ from the course's. Does each slice start at `low`, stop at the profit or at "
                   "`high`, and never go below zero?",
            "elsewhere": "Right for these profits, but not for every case of the check. Does your slice also work for "
                         "a profit below `low`?",
            "axis": "bracket, in billions",
            "from": "from {low}",
            "to": "to {high}",
            "profit": "profit",
            "sum": "sum",
            "count": "{n} of 12 slices right",
        },
        "owed": {
            "title": "Your owed, eight profits",
            "intro": "For eight profits, from 0.1% to 50% of gross world product, the share of the profit your `owed` "
                     "says the firm gives: a gray ring for the course's share and a dot for yours. The dashed line is "
                     "the top rate of 50%.",
            "none": "No picture yet: once your function gives a number for each profit, it appears here.",
            "right": "Right: the share rises with the profit, and stays below the top rate, as the lower brackets owe "
                     "less. Why does a firm with half the world's product still give less than half of its profit?",
            "all": "Your dots lie at 100%: the firm gives its whole profit. What does each slice owe?",
            "rates": "Your dots lie on zero: your total adds up the four rates, 0.71 whatever the profit, and next to "
                     "a profit of billions that is close to nothing. Of what is each rate a share?",
            "flat": "Your dots lie flat at 71%: every rate falls on the whole profit. Which amount belongs to each "
                    "rate?",
            "percent": "Your dots lie close to zero: a rate of `0.2` is already 20%, and dividing by 100 makes it 100 "
                       "times too small. What do you multiply by?",
            "off": "Some dots differ from the course's rings. Does each slice owe the rate of its own bracket, and "
                   "does your function add up all four?",
            "elsewhere": "Right for these profits, but not for every case of the check. Does your total also work for "
                         "a small profit, or for a smaller `gwp`?",
            "axis_x": "profit as a share of gross world product",
            "axis_y": "share of the profit owed",
            "top": "top rate",
            "row": "yours",
            "count": "{n} of 8 profits right",
        },
        "months": {
            "title": "Your months, eight funds",
            "intro": "For eight funds, from 0 to the paper's 488.12 billion, how many whole months your `months` says "
                     "the fund pays 8 billion people 5 dollars each: a gray ring for the course's count and a dot for "
                     "yours. One month costs 40 billion.",
            "none": "No picture yet: once your function gives a number for each fund, it appears here.",
            "right": "Right: the count goes up by one at every 40 billion, and the paper's 488.12 billion lasts 12 "
                     "months. How do 5 dollars a month compare with the 560 euros of the trial in Finland?",
            "strict": "Your dots lie one month short where the fund holds an exact number of months, such as 40 and "
                      "80: with `>`, the last full month is never paid. Which comparison pays it?",
            "people": "Your dots lie one month over at 39 and 488.12: your loop goes on while the fund holds "
                      "`amount`, enough for one person, while a month for everyone costs 40 billion. What must the "
                      "fund hold for one more month?",
            "zero": "Your dots lie one month over where a little money is left, such as at 3 and 42: your loop pays a last month "
                    "the fund cannot pay in full. When can the fund pay one more month?",
            "off": "Some dots differ from the course's rings. Does your loop go on exactly while the fund holds "
                   "`people * amount` or more?",
            "elsewhere": "Right for these funds, but not for every case of the check. Does your loop also work for "
                         "another number of people, or another amount?",
            "axis_x": "fund, in billions of dollars",
            "axis_y": "months",
            "row": "yours",
            "count": "{n} of 8 funds right",
        },
    },
    "nl": {
        "yours": {"part": "jouw part", "owed": "jouw owed", "months": "jouw months"},
        "alt": {"part": "Voor drie winsten de stukken van jouw part in de vier schijven van het voorbeeld, en de som daarvan: "
                        "{rows}.",
                "owed": "Voor acht winsten, van 0,1% tot 50% van het bruto wereldproduct, het deel van de winst voor "
                        "de afdracht volgens jouw owed: {rows}.",
                "months": "Voor acht fondsen het aantal maanden van jouw months, met 5 dollar per persoon voor 8 "
                          "miljard mensen: {rows}."},
        "part": {
            "title": "Jouw part, drie winsten in vier schijven",
            "intro": "Voor drie winsten, 1.000, 5.000 en 30.000 miljard, het stuk van jouw `part` in elke schijf van "
                     "het voorbeeld, met een bruto wereldproduct van 268.000 miljard. De laatste kolom telt je stukken "
                     "op: de stukken van de course tellen altijd op tot de winst.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elke winst en schijf, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: elke winst valt uiteen in stukken met de winst als som, en een schijf boven de winst krijgt "
                     "niets. In welke schijf valt het grootste deel van de winst van 30.000?",
            "whole": "Je stukken lopen door voorbij de bovenkant van de schijf, en tellen zo op tot meer dan de winst. "
                     "Welk getal laat een stuk stoppen bij `high`?",
            "width": "Je stukken vullen elke schijf, ook boven de winst: een winst van 1.000 krijgt een stuk in alle "
                     "vier. Waar houdt de winst op?",
            "zero": "Je stukken tellen vanaf nul, niet vanaf de onderkant van de schijf, en tellen zo op tot veel meer "
                    "dan de winst. Wat haal je eraf?",
            "max": "Je stukken zijn minstens zo breed als de schijf: `max` geeft het grootste van twee getallen. "
                   "Welke functie geeft het kleinste?",
            "off": "Een paar vakjes wijken af van de course. Begint elk stuk bij `low`, stopt het bij de winst of bij "
                   "`high`, en komt het nooit onder nul?",
            "elsewhere": "Goed voor deze winsten, maar niet voor elk geval van de check. Klopt je stuk ook bij een "
                         "winst onder `low`?",
            "axis": "schijf, in miljarden",
            "from": "van {low}",
            "to": "tot {high}",
            "profit": "winst",
            "sum": "som",
            "count": "{n} van de 12 stukken goed",
        },
        "owed": {
            "title": "Jouw owed, acht winsten",
            "intro": "Voor acht winsten, van 0,1% tot 50% van het bruto wereldproduct, het deel van de winst voor de "
                     "afdracht volgens jouw `owed`: een grijze ring voor het deel van de course en een stip voor het "
                     "jouwe. De gestreepte lijn is het hoogste tarief van 50%.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elke winst, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: het deel stijgt met de winst, en blijft onder het hoogste tarief, want de eerste schijven "
                     "dragen minder af. Waarom geeft een bedrijf met de helft van het wereldproduct toch minder dan de "
                     "helft van de winst?",
            "all": "Je stippen liggen op 100%: het bedrijf geeft de hele winst. Wat moet er van elk stuk af?",
            "rates": "Je stippen liggen op nul: je totaal telt de vier tarieven op, 0,71 bij elke winst, en naast een "
                     "winst van miljarden is dat bijna niets. Van welk bedrag is elk tarief een deel?",
            "flat": "Je stippen liggen vlak op 71%: elk tarief valt op de hele winst. Welk bedrag hoort bij elk "
                    "tarief?",
            "percent": "Je stippen liggen vlak bij nul: een tarief van `0.2` is al 20%, en door 100 delen maakt het "
                       "100 keer te klein. Waarmee vermenigvuldig je?",
            "off": "Een paar stippen wijken af van de ringen van de course. Draagt elk stuk af tegen het tarief van de "
                   "eigen schijf, en telt je functie alle vier op?",
            "elsewhere": "Goed voor deze winsten, maar niet voor elk geval van de check. Klopt je totaal ook bij een "
                         "kleine winst, of bij een kleiner `gwp`?",
            "axis_x": "winst als deel van het bruto wereldproduct",
            "axis_y": "deel van de winst voor de afdracht",
            "top": "hoogste tarief",
            "row": "jouw",
            "count": "{n} van de 8 winsten goed",
        },
        "months": {
            "title": "Jouw months, acht fondsen",
            "intro": "Voor acht fondsen, van 0 tot de 488,12 miljard uit het paper, het aantal hele maanden van jouw "
                     "`months` met 5 dollar per persoon voor 8 miljard mensen: een grijze ring voor de telling van de "
                     "course en een stip voor de jouwe. Een maand kost 40 miljard.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elk fonds, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: de telling stijgt met één bij elke 40 miljard, en de 488,12 miljard uit het paper is "
                     "genoeg voor 12 maanden. Hoe verhoudt 5 dollar per maand zich tot de 560 euro van de proef in "
                     "Finland?",
            "strict": "Je stippen liggen een maand te weinig bij een fonds van een heel aantal maanden, zoals 40 en "
                      "80: met `>` komt de laatste volle maand nooit aan de beurt. Welke vergelijking betaalt de "
                      "laatste maand wel?",
            "people": "Je stippen liggen een maand te veel bij 39 en 488,12: je loop gaat door zolang het fonds "
                      "`amount` bevat, genoeg voor één persoon, terwijl een maand voor iedereen 40 miljard kost. "
                      "Hoeveel moet het fonds bevatten voor nog een maand?",
            "zero": "Je stippen liggen een maand te veel bij een fonds met een klein restje geld, zoals bij 3 en 42: je loop "
                    "betaalt een laatste maand zonder genoeg geld. Wanneer kan het fonds nog een maand betalen?",
            "off": "Een paar stippen wijken af van de ringen van de course. Gaat je loop precies door zolang het fonds "
                   "`people * amount` of meer bevat?",
            "elsewhere": "Goed voor deze fondsen, maar niet voor elk geval van de check. Klopt je loop ook bij een "
                         "ander aantal mensen, of een ander bedrag?",
            "axis_x": "fonds, in miljarden dollar",
            "axis_y": "maanden",
            "row": "jouw",
            "count": "{n} van de 8 fondsen goed",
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


def _value(v) -> float | None:
    """A value of the learner's as a float, or None when it is not one finite number."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    if isinstance(v, float) and not math.isfinite(v):
        return None
    return float(v)


def _cell(v, lang: str) -> str:
    """A number of the learner's in a small cell, as the lesson writes numbers: 2,412 and 24.12 in English, 2.412 and
    24,12 in Dutch; a very large number or anything else cut short."""
    x = _value(v)
    if x is None:
        return _cut(str(v), 6)
    x = round(x, 2) + 0.0
    if abs(x) >= 1e7:
        return _cut(f"{x:.3g}", 7)
    return _cut(_num_text(x, lang), 7)


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture; the wrong owed uses the
    course's own part."""
    names = dict(_OWED_NAMES)
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


_PROFITS = [1_000, 5_000, 30_000]                                   # part: the profits of the rows
_EDGES = [(low * GWP, high * GWP) for low, high, _ in BRACKETS]     # part: the brackets in billions
_GX0, _GW, _GGAP, _GY0, _GH = 72.0, 48.0, 3.0, 58.0, 18.0          # part: the grid of cells


def _gx(j: int) -> float:
    return _GX0 + j * (_GW + _GGAP)


def part_picture(seen) -> str:
    """A grid of three profits (rows) against the four brackets of the example (columns): in each cell the slice the
    learner's part gives, blue where it is the course's and purple where not, and in the last column the sum of the
    learner's slices, which for the course is the profit itself."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["part"]
    fn = _fn(seen)
    got = _call(lambda: [[fn(p, low, high) for low, high in _EDGES] for p in _PROFITS]) if fn else None
    if type(got) is not list or any(_value(v) is None for row in got for v in row):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t((_gx(0) + _gx(4) - _GGAP) / 2, _GY0 - 38, w["axis"], 8, 700, ink3, "middle"),
             _t(8, _GY0 - 6, w["profit"], 8, 700, ink3)]
    for j, (low, high) in enumerate(_EDGES):
        x = _gx(j) + _GW / 2
        parts += [_t(x, _GY0 - 22, w["from"].format(low=_num_text(low, lang)), 8, 500, ink2, "middle"),
                  _t(x, _GY0 - 11, w["to"].format(high=_num_text(high, lang)), 8, 500, ink2, "middle")]
    xs = _gx(4) + 4
    parts.append(_t(xs + 21, _GY0 - 11, w["sum"], 8, 700, ink2, "middle"))
    right_, alt_rows = 0, []
    for i, p in enumerate(_PROFITS):
        y = _GY0 + i * _GH
        parts.append(_t(8, y + 9, _num_text(p, lang), 8, 500, ink2))
        row = []
        for j, (low, high) in enumerate(_EDGES):
            v, c = got[i][j], part(p, low, high)
            good = _same_values(v, c)
            right_ += good
            parts += _number_cell(_gx(j), y, _cell(v, lang), good, _GW)
            row.append(_cell(v, lang))
        total = sum(_value(v) for v in got[i])
        parts += _number_cell(xs, y, _cell(total, lang), _same_values(total, p), 42.0)
        alt_rows.append(f"{_num_text(p, lang)}: {' / '.join(row)} = {_cell(total, lang)}")
    off = right_ < len(_PROFITS) * len(_EDGES)
    height = _foot(w, parts, _GY0 + _GH * len(_PROFITS) + 4, right_, off, [])
    if off:
        mine = [v for row in got for v in row]
        key = _pick(mine, {name: [_variant(code, "part")(p, low, high) for p in _PROFITS for low, high in _EDGES]
                           for name, code in (("whole", _PT_WHOLE), ("width", _PT_WIDTH), ("zero", _PT_ZERO),
                                              ("max", _PT_MAX))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, part):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("part", lang, parts, height, off, alt_rows, note_)


_SHARES = [0.001, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5]   # owed: profits as a share of GWP
_OX0, _OX1, _OY0, _OY1 = 72.0, 306.0, 34.0, 144.0           # owed: the columns, and 100% and 0% of the profit


def _ox(j: int) -> float:
    return _OX0 + j * (_OX1 - _OX0) / (len(_SHARES) - 1)


def _oy(percent: float) -> float:
    percent = max(-4.0, min(percent, 104.0))
    return _OY1 - percent / 100 * (_OY1 - _OY0)


def owed_picture(seen) -> str:
    """For eight profits, from 0.1% to 50% of GWP, the share of the profit owed: a ring for the course's owed, a dot for
    the learner's, the top rate of 50% as a dashed line, and the learner's shares in a row of cells."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["owed"]
    fn = _fn(seen)
    profits = [s * GWP for s in _SHARES]
    got = _call(lambda: [fn(p, GWP) for p in profits]) if fn else None
    if type(got) is not list or any(_value(v) is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(8, _OY0 - 16, w["axis_y"], 8, 700, ink3)]
    for percent in (0, 25, 50, 75, 100):
        top = percent == 50
        parts += [_line(_OX0 - 10, _oy(percent), _OX1 + 8, _oy(percent), ink3, 0.8 if top else 0.3,
                        "3 2" if top else ""),
                  _t(_OX0 - 14, _oy(percent) + 3, f"{percent}%", 8, 500, ink2, "end")]
    parts.append(_t(_OX1 + 8, _oy(50) - 4, w["top"], 8, 500, ink3, "end"))
    right_, alt_rows, mine = 0, [], []
    for j, (share, p, v) in enumerate(zip(_SHARES, profits, got)):
        x, c = _ox(j), owed(p, GWP) / p * 100
        rate = _value(v) / p * 100
        good = _same_values(v, owed(p, GWP))
        right_ += good
        mine.append(v)
        parts += [f'<circle cx="{x:.1f}" cy="{_oy(c):.1f}" r="4.2" style="fill:none;stroke:{ink3};'
                  f'stroke-width:1"></circle>',
                  f'<circle cx="{x:.1f}" cy="{_oy(rate):.1f}" r="2.5" style="fill:{pred if good else loss}"></circle>',
                  _t(x, _OY1 + 13, _percent(share, lang) + "%", 8, 500, ink2, "middle")]
        parts += _number_cell(x - 14, _OY1 + 32, _cell(rate, lang), good, 28.0)
        alt_rows.append(f"{_percent(share, lang)}%: {_cell(rate, lang)}%")
    parts += [_t((_OX0 + _OX1) / 2, _OY1 + 25, w["axis_x"], 8, 700, ink3, "middle"),
              _t(8, _OY1 + 40.5, w["row"], 8, 700, ink2)]
    off = right_ < len(_SHARES)
    height = _foot(w, parts, _OY1 + 52, right_, off, [])
    if off:
        key = _pick(mine, {name: [_variant(code, "owed")(p, GWP) for p in profits]
                           for name, code in (("all", _OW_ALL), ("rates", _OW_RATES), ("flat", _OW_FLAT),
                                              ("percent", _OW_PERCENT))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, owed):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("owed", lang, parts, height, off, alt_rows, note_)


_FUNDS = [0, 3, 39, 40, 42, 80, 400, 488.12]   # months: the funds, in billions, for 8 billion people at 5 dollars
_MX0, _MX1, _MY0, _MROW = 72.0, 306.0, 34.0, 7.5   # months: the columns, the top (14 months), pixels per month


def _mx(j: int) -> float:
    return _MX0 + j * (_MX1 - _MX0) / (len(_FUNDS) - 1)


def _my(count: float) -> float:
    count = max(-1.0, min(count, 15.0))
    return _MY0 + (14 - count) * _MROW


def months_picture(seen) -> str:
    """For eight funds, the number of whole months it pays 8 billion people 5 dollars each: a ring for the course's
    months, a dot for the learner's, and the learner's counts in a row of cells."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["months"]
    fn = _fn(seen)
    got = _call(lambda: [fn(f, PEOPLE, 5) for f in _FUNDS]) if fn else None
    if type(got) is not list or any(_value(v) is None for v in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    bottom = _my(0)
    parts = [_t(8, _MY0 - 16, w["axis_y"], 8, 700, ink3)]
    for count in range(0, 15, 2):
        parts += [_line(_MX0 - 10, _my(count), _MX1 + 8, _my(count), ink3, 0.8 if count == 0 else 0.3),
                  _t(_MX0 - 14, _my(count) + 3, str(count), 8, 500, ink2, "end")]
    right_, alt_rows, mine = 0, [], []
    for j, (fund, v) in enumerate(zip(_FUNDS, got)):
        x, c = _mx(j), months(fund, PEOPLE, 5)
        good = _same_values(v, c)
        right_ += good
        mine.append(v)
        parts += [f'<circle cx="{x:.1f}" cy="{_my(c):.1f}" r="4.2" style="fill:none;stroke:{ink3};'
                  f'stroke-width:1"></circle>',
                  f'<circle cx="{x:.1f}" cy="{_my(_value(v)):.1f}" r="2.5" style="fill:{pred if good else loss}">'
                  f'</circle>',
                  _t(x, bottom + 13, _num_text(fund, lang), 8, 500, ink2, "middle")]
        parts += _number_cell(x - 13, bottom + 32, _cell(v, lang), good, 26.0)
        alt_rows.append(f"{_num_text(fund, lang)}: {_cell(v, lang)}")
    parts += [_t((_MX0 + _MX1) / 2, bottom + 25, w["axis_x"], 8, 700, ink3, "middle"),
              _t(8, bottom + 40.5, w["row"], 8, 700, ink2)]
    off = right_ < len(_FUNDS)
    height = _foot(w, parts, bottom + 52, right_, off, [])
    if off:
        key = _pick(mine, {name: [_variant(code, "months")(f, PEOPLE, 5) for f in _FUNDS]
                           for name, code in (("strict", _MO_STRICT), ("people", _MO_PEOPLE), ("zero", _MO_ZERO))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, months):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("months", lang, parts, height, off, alt_rows, note_)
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
_OWED_NAMES = {"BRACKETS": BRACKETS, "part": part}   # what the box of owed may use


def _pt(fill: str) -> str:
    return f"def part(profit, low, high):\n    return max({fill}, 0)\n"


_PT_START = _pt("...")
_PT = _pt("min(profit, high) - low")
_PT_WHOLE = _pt("profit - low")            # no cap at the top of the bracket
_PT_WIDTH = _pt("high - low")              # always the whole bracket, whatever the profit
_PT_ZERO = _pt("min(profit, high)")        # counts from zero instead of from the bottom of the bracket
_PT_MAX = _pt("max(profit, high) - low")   # max instead of min: at least the whole bracket
_PT_ABS = _pt("abs(min(profit, high) - low)")   # almost: a profit below the bracket gets a slice of its own


def _ow(fill: str) -> str:
    return ("def owed(profit, gwp):\n    total = 0\n    for low, high, rate in BRACKETS:\n"
            "        amount = part(profit, low * gwp, high * gwp)\n"
            f"        total = total + {fill}\n    return total\n")


_OW_START = _ow("...")
_OW = _ow("amount * rate")
_OW_ALL = _ow("amount")                  # the whole profit, at no rate
_OW_RATES = _ow("rate")                  # the rates added up: 0.71, whatever the profit
_OW_FLAT = _ow("profit * rate")          # every rate on the whole profit
_OW_PERCENT = _ow("amount * rate / 100")   # the rates are already shares, not percentages
_OW_FIXED = _OW.replace("low * gwp, high * gwp", "low * 268000, high * 268000")   # almost: the example's gwp only


def _mo(fill: str) -> str:
    return ("def months(fund, people, amount):\n    count = 0\n    while " + fill + ":\n"
            "        fund = fund - people * amount\n        count = count + 1\n    return count\n")


_MO_START = _mo("...")
_MO = _mo("fund >= people * amount")
_MO_STRICT = _mo("fund > people * amount")   # a fund of exactly one month's payment pays nothing
_MO_PEOPLE = _mo("fund >= amount")           # one person's amount instead of everyone's
_MO_ZERO = _mo("fund > 0")                   # pays a last month that the fund cannot pay in full
_MO_YEAR = _mo("fund >= people * amount and count < 12")   # almost: stops after a year, whatever is left

_PART_HIDDEN = [(5000, 0, 268), (5000, 26800, 268000), (100, 268, 2680), (1000, 268, 2680), (2680, 268, 2680),
                (50, 0, 10), (5, 0, 10), (30000, 2680, 26800)]
_OWED_HIDDEN = [(268, 268000), (2680, 268000), (26800, 268000), (53600, 268000), (0, 268000), (50, 1000),
                (500, 1000), (1000, 1000)]
_MONTHS_HIDDEN = [(480, 8, 5), (39, 8, 5), (40, 8, 5), (100, 1, 10), (64.934, 8, 1), (0, 8, 5), (1000, 0.5, 100),
                  (488.12, 8, 1)]
EXERCISES = {
    "part": FunctionBox(
        name="part",
        function="part",
        start=_PT_START,
        solution=_PT,
        visible=[(5000, 268, 2680), (5000, 2680, 26800)],
        hidden=_PART_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=part_picture,
        mistakes=[
            Mistake("whole", wrong=_PT_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: `profit - low` counts the whole profit above "
                       "the bottom of the bracket, even the part above its top. Which number stops at `high`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `profit - low` telt de hele winst boven de "
                       "onderkant van de schijf, ook het stuk boven de bovenkant. Welk getal stopt bij `high`?"),
            Mistake("width", wrong=_PT_WIDTH,
                    en="`{call}` gives {got}, and it should give {want}: `high - low` is the whole bracket, even when "
                       "the profit ends inside it. Where does the profit end?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `high - low` is de hele schijf, ook als de "
                       "winst halverwege de schijf ophoudt. Waar houdt de winst op?"),
            Mistake("zero", wrong=_PT_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: your slice starts at zero, not at the bottom "
                       "of the bracket. What do you take off?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stuk begint bij nul, niet bij de onderkant "
                       "van de schijf. Wat haal je eraf?"),
            Mistake("max", wrong=_PT_MAX,
                    en="`{call}` gives {got}, and it should give {want}: `max` gives the larger of two numbers, so "
                       "your slice runs at least to `high`. Which function gives the smaller?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `max` geeft het grootste van twee getallen, en "
                       "zo loopt je stuk minstens tot `high`. Welke functie geeft het kleinste?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the part of `profit` between `low` and `high`.",
                      "nl": "Vervang de `...` door het stuk van `profit` tussen `low` en `high`."},
            "arguments": _args_text("profit, low, high", {"en": "a profit and the bottom and top of a bracket",
                                                          "nl": "een winst en de onderkant en bovenkant van een "
                                                                "schijf"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your slice stop at `high`, and "
                            "start at `low`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Stopt je stuk bij `high`, en begint het "
                            "bij `low`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. What should your slice be for a profit below `low`, or above `high`?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Hoe groot moet je stuk zijn bij een winst onder `low`, of boven `high`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: do the slices of each profit add up to the "
                              "profit?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: tellen de stukken van elke winst op tot "
                              "de winst?"},
        },
    ),
    "owed": FunctionBox(
        name="owed",
        function="owed",
        start=_OW_START,
        solution=_OW,
        names=_OWED_NAMES,
        visible=[(5000, 268000), (1000, 268000)],
        hidden=_OWED_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=owed_picture,
        mistakes=[
            Mistake("all", wrong=_OW_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your total adds up the slices themselves, so "
                       "the firm owes its whole profit. What does each slice owe?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je totaal telt de stukken zelf op, en zo draagt "
                       "het bedrijf de hele winst af. Wat moet er van elk stuk af?"),
            Mistake("rates", wrong=_OW_RATES,
                    en="`{call}` gives {got}, and it should give {want}: your total adds up the four rates, whatever "
                       "the profit. Of what is each rate a share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je totaal telt de vier tarieven op, los van de "
                       "winst. Van welk bedrag is elk tarief een deel?"),
            Mistake("flat", wrong=_OW_FLAT,
                    en="`{call}` gives {got}, and it should give {want}: every rate falls on the whole profit, not on "
                       "the slice inside its bracket. Which amount belongs to each rate?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk tarief valt op de hele winst, niet op het "
                       "stuk in de eigen schijf. Welk bedrag hoort bij elk tarief?"),
            Mistake("percent", wrong=_OW_PERCENT,
                    en="`{call}` gives {got}, and it should give {want}: a rate of `0.2` is already a share, 20%, so "
                       "dividing by 100 makes it 100 times too small. What do you multiply by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een tarief van `0.2` is al een deel, 20%, en "
                       "door 100 delen maakt het 100 keer te klein. Waarmee vermenigvuldig je?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what the slice `amount` owes at the bracket's `rate`.",
                      "nl": "Vervang de `...` door de afdracht over het stuk `amount` tegen het tarief `rate` van de "
                            "schijf."},
            "arguments": _args_text("profit, gwp", {"en": "a profit and a gross world product",
                                                    "nl": "een winst en een bruto wereldproduct"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each slice owe its own bracket's "
                            "rate?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Draagt elk stuk af tegen het tarief van "
                            "de eigen schijf?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Does your total also work for a small profit, or a smaller `gwp`?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Klopt je totaal ook bij een kleine winst, of een kleiner `gwp`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: does the share of the profit a firm gives ever "
                              "reach 50%?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: komt het deel van de winst voor de "
                              "afdracht ooit op 50%?"},
        },
    ),
    "months": FunctionBox(
        name="months",
        function="months",
        start=_MO_START,
        solution=_MO,
        visible=[(488.12, 8, 5), (488.12, 8, 50)],
        hidden=_MONTHS_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=months_picture,
        mistakes=[
            Mistake("strict", wrong=_MO_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: with `>`, a fund of exactly one month's "
                       "payment pays nothing. Which comparison also lets the fund pay its last full month?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>` betaalt een fonds van precies één "
                       "maand niets. Welke vergelijking laat het fonds ook de laatste volle maand betalen?"),
            Mistake("people", wrong=_MO_PEOPLE,
                    en="`{call}` gives {got}, and it should give {want}: your loop checks the amount for one person, "
                       "while a month costs `people * amount`. What must the fund hold for one more month?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loop toetst het bedrag voor één persoon, "
                       "terwijl een maand `people * amount` kost. Hoeveel moet het fonds bevatten voor nog een "
                       "maand?"),
            Mistake("zero", wrong=_MO_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: your loop goes on while any money is left, "
                       "and so pays a last month that the fund cannot pay in full. When can the fund pay one more "
                       "month?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loop gaat door zolang er nog geld over is, "
                       "en betaalt zo een laatste maand zonder genoeg geld. Wanneer kan het fonds nog een maand "
                       "betalen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is true while the fund can pay everyone one more "
                            "month.",
                      "nl": "Vervang de `...` door een voorwaarde, waar zolang het fonds iedereen nog een maand kan "
                            "betalen."},
            "arguments": _args_text("fund, people, amount", {"en": "a fund, a number of people and an amount",
                                                             "nl": "een fonds, een aantal mensen en een bedrag"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your loop go on exactly while the "
                            "fund holds `people * amount` or more?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat je loop precies door zolang het "
                            "fonds `people * amount` of meer bevat?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Does your loop stop only when the fund cannot pay a full month, however many months that is?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Stopt je loop pas als het fonds geen volle maand meer kan betalen, hoeveel maanden dat ook zijn?"},
            "slow": {"en": "Your function is still not done after a few seconds. Does each month take money out of "
                           "the fund?",
                     "nl": "Je functie is na een paar seconden nog niet klaar. Haalt elke maand geld uit het fonds?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how much more must the fund hold for one more "
                              "month?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel meer moet het fonds bevatten voor "
                              "nog een maand?"},
        },
    ),
}

REQUIRED = ["part", "owed", "months", "recall"]

CASES = [
    ("part", _PT_START, "empty", None),
    ("part", "", "empty", None),
    ("part", _PT, "correct", None),
    ("part", _pt("min(high, profit) - low"), "correct", None),
    ("part", "def part(profit, low, high):\n    if profit < low:\n        return 0\n    if profit > high:\n"
             "        return high - low\n    return profit - low\n", "correct", None),
    ("part", _PT_WHOLE, "wrong", "whole"),
    ("part", _PT_WIDTH, "wrong", "width"),
    ("part", _PT_ZERO, "wrong", "zero"),
    ("part", _PT_MAX, "wrong", "max"),
    ("part", _PT_ABS, "almost", None),
    ("part", _pt("min(profit, high) - low + 1"), "wrong", None),
    ("part", _pt("min(profit, high) - "), "error", None),
    ("part", _PT.replace("def part(profit, low, high):", "def part(profit, high):"), "error", "arguments"),
    ("part", _PT.replace("    return max(", "    answer = max("), "wrong", "no-return"),
    ("part", _PT.replace("    return max(min(profit, high) - low, 0)\n",
                         "    print(max(min(profit, high) - low, 0))\n"), "wrong", "prints"),
    ("part", _PT + "    more = ...\n", "wrong", "dots-left"),
    ("part", "x = 1\n", "wrong", "no-function"),
    ("owed", _OW_START, "empty", None),
    ("owed", "", "empty", None),
    ("owed", _OW, "correct", None),
    ("owed", _ow("rate * amount"), "correct", None),
    ("owed", _OW.replace("        total = total + amount * rate\n", "        total += amount * rate\n"), "correct",
     None),
    ("owed", _OW_ALL, "wrong", "all"),
    ("owed", _OW_RATES, "wrong", "rates"),
    ("owed", _OW_FLAT, "wrong", "flat"),
    ("owed", _OW_PERCENT, "wrong", "percent"),
    ("owed", _OW_FIXED, "almost", None),
    ("owed", _ow("amount * rate * 2"), "wrong", None),
    ("owed", _ow("amount * "), "error", None),
    ("owed", _OW.replace("def owed(profit, gwp):", "def owed(profit):"), "error", "arguments"),
    ("owed", _OW.replace("    return total\n", "    answer = total\n"), "wrong", "no-return"),
    ("owed", _OW.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("owed", _OW + "    more = ...\n", "wrong", "dots-left"),
    ("owed", "x = 1\n", "wrong", "no-function"),
    ("months", _MO_START, "empty", None),
    ("months", "", "empty", None),
    ("months", _MO, "correct", None),
    ("months", _mo("people * amount <= fund"), "correct", None),
    ("months", _MO_STRICT, "wrong", "strict"),
    ("months", _MO_PEOPLE, "wrong", "people"),
    ("months", _MO_ZERO, "wrong", "zero"),
    ("months", _MO_YEAR, "almost", None),
    ("months", _mo("fund >= people * amount * 2"), "wrong", None),
    ("months", _mo("fund >= people *"), "error", None),
    ("months", _MO.replace("        fund = fund - people * amount\n", ""), "slow", None),
    ("months", _MO.replace("def months(fund, people, amount):", "def months(fund, amount):"), "error",
     "arguments"),
    ("months", _MO.replace("    return count\n", "    answer = count\n"), "wrong", "no-return"),
    ("months", _MO.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("months", _MO + "    more = ...\n", "wrong", "dots-left"),
    ("months", "x = 1\n", "wrong", "no-function"),
]
