# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-ai-bubble: needed gives the revenue that a spending on GPUs asks for, by the rule of thumb
of David Cahn; back gives the companies that pay a company back directly; comes_back says whether the money of a
company comes back to it through a chain of deals, with breadth-first search.

Sources, read on 4 December 2026. Amounts are in billions of US dollars.
- Axios, The AI investment surge is getting even bigger, 6 February 2026,
  https://www.axios.com/2026/02/06/amazon-microsoft-meta-ai-investment: Alphabet, Amazon, Meta and Microsoft "are
  together anticipating capital spending of around" 650 billion "this year, per Bloomberg's calculations", up from
  "only" 359 billion in 2025; "A decade ago, that number was only" 31 billion.
- Matt Day (Bloomberg) in Data Center Knowledge, Big Tech to Spend 650B This Year as AI Race Intensifies, 6 February
  2026, https://www.datacenterknowledge.com/hyperscalers/big-tech-to-spend-650b-this-year-as-ai-race-intensifies:
  Alphabet plans to spend as much as 185 billion, Amazon plans 200 billion, Meta as much as 135 billion; analysts
  project almost 105 billion for Microsoft in the fiscal year ending in June; the spending "is a boom without a
  parallel this century"; the article compares it with the telecommunications bubble of the 1990s and the US
  railroads of the 19th century.
- Meta, Fourth Quarter and Full Year 2025 Results, 28 January 2026,
  https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Fourth-Quarter-and-Full-Year-2025-Results/:
  capital expenditures of 72.22 billion and revenue of 200.97 billion in 2025; 2026 capital expenditures "in the range
  of" 115 to 135 billion.
- David Cahn, Sequoia, AI's 600B Question, 20 June 2024, https://www.sequoiacap.com/article/ais-600b-question/: "take
  Nvidia's run-rate revenue forecast and multiply it by 2x to reflect the total cost of AI data centers"; GPUs are
  "half of the total cost of ownership"; "Then you multiply by 2x again, to reflect a 50% gross margin for the
  end-user of the GPU"; "The AI bubble is reaching a tipping point."; "speculative investment frenzies often lead to
  high rates of capital incineration."; "Speculative frenzies are part of technology, and so they are not something to
  be afraid of." The run rate behind the 600 billion is in a chart only: the rule turns 150 billion into 600 billion.
- Tim Fernholz, TechCrunch, Can AI answer the 3 trillion question?, 9 July 2026,
  https://techcrunch.com/2026/07/09/can-ai-answer-the-3-trillion-question/: in 2023 Cahn took a yearly GPU revenue of
  Nvidia of 50 billion and found that 200 billion of revenue would be needed; in 2026 Cahn counts 1.5 trillion of AI
  infrastructure spending for the year and finds the industry must earn 3 trillion, "probably an underestimate";
  OpenAI reportedly earned 13 billion in 2025 and said in November 2025 that it was at 20 billion of yearly revenue
  (ARR); Anthropic "is thought to have hit" 60 billion of ARR; Torsten Slok of Apollo: the four firms are "all
  predicting massive accelerations in their free-cash flow in 2028", and a slower payoff "would risk tipping the economy
  into recession".
- NVIDIA newsroom, OpenAI and NVIDIA Announce Strategic Partnership to Deploy 10 Gigawatts of NVIDIA Systems,
  22 September 2025,
  https://nvidianews.nvidia.com/news/openai-and-nvidia-announce-strategic-partnership-to-deploy-10gw-of-nvidia-systems:
  a "letter of intent"; OpenAI deploys "at least 10 gigawatts of AI data centers with NVIDIA systems representing
  millions of GPUs"; NVIDIA intends to invest up to 100 billion in OpenAI "progressively as each gigawatt is deployed."
- AMD, AMD and OpenAI Announce Strategic Partnership to Deploy 6 Gigawatts of AMD GPUs, 6 October 2025,
  https://ir.amd.com/news-events/press-releases/detail/1260/amd-and-openai-announce-strategic-partnership-to-deploy-6-gigawatts-of-amd-gpus:
  AMD "has issued OpenAI a warrant for up to 160 million shares of AMD common stock, structured to vest as specific
  milestones are achieved."; "The first tranche vests with the initial 1 gigawatt deployment".
- NBC News, The AI boom's reliance on circular deals is raising fears of a bubble, October 2025 (the date is not on
  the page; the deal with AMD was announced "Monday"),
  https://www.nbcnews.com/business/economy/openai-nvidia-amd-deals-risks-rcna234806: "Nvidia plans to invest in
  OpenAI, which is buying cloud computing from Oracle, which is buying chips from Nvidia"; Oracle will spend about 40
  billion on Nvidia chips for an OpenAI data center; "there is also a risk that the money flowing between these
  companies is creating a mirage of growth."
- Abhishek Jadhav, The Register, AI's trillion dollar deal wheel bubbling around Nvidia, OpenAI, 4 November 2025,
  https://www.theregister.com/2025/11/04/the_circular_economy_of_ai/: "The arrangement of these deals is so circular
  that dollars spent by one player often return as revenue for another."; OpenAI's deal with Oracle of 300 billion
  over five years; OpenAI's commitments to CoreWeave of 22.4 billion; Nvidia holds more than 5% of CoreWeave and agreed
  to buy 6.3 billion of cloud services from it, paying for GPU time that CoreWeave does not sell to others; Microsoft
  invested 1 billion in OpenAI in 2019 and about 10 billion in 2023, and OpenAI uses Azure.

The map of deals in DEALS is the course's simplification: an arrow from one company to another stands for money,
as an investment or for chips or cloud; CoreWeave's arrow to Nvidia stands for the
Nvidia GPUs it buys and rents out, and AMD's arrow to OpenAI for the warrant, paid in shares. The
names a learner's function gives are escaped with html.escape before a picture shows them.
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
LESSON = "soc-ai-bubble"
LANGS = ("en", "nl")

# the capital expenditures of Alphabet, Amazon, Meta and Microsoft together, in billions of dollars, after Axios and
# Bloomberg on 6 February 2026: a decade earlier, in 2025, and the plans for 2026
CAPEX = {2016: 31, 2025: 359, 2026: 650}
# David Cahn's rule of thumb (Sequoia, 2024): GPUs are half of the cost of an AI data center, and the user of a GPU
# wants a gross margin of 50%
GPU_SHARE = 0.5
MARGIN = 0.5

# money between AI companies, as the course simplifies the deals of 2025: each company, and the companies it pays,
# as an investment or for chips or cloud; "customers" stands for the people and firms that pay OpenAI
DEALS = {
    "Nvidia": ["OpenAI", "CoreWeave"],
    "OpenAI": ["Nvidia", "AMD", "Oracle", "CoreWeave", "Microsoft"],
    "AMD": ["OpenAI"],
    "Oracle": ["Nvidia"],
    "CoreWeave": ["Nvidia"],
    "Microsoft": ["OpenAI"],
    "customers": ["OpenAI"],
}


def needed(spend, gpu_share, margin):
    cost = spend / gpu_share
    return cost / (1 - margin)


def back(deals, a):
    found = []
    for b in deals[a]:
        if a in deals[b]:
            found.append(b)
    return found


def comes_back(deals, start):
    seen = []
    frontier = list(deals[start])
    while len(frontier) > 0:
        company = frontier.pop(0)
        if company == start:
            return True
        if company not in seen:
            seen.append(company)
            frontier = frontier + deals[company]
    return False


def loop(deals, start) -> list | None:
    """A shortest way for the money of start to come back to start, as a list of companies that begins and ends with
    start, or None when it never comes back; for the pictures."""
    frontier = [[start, b] for b in deals[start]]
    seen = []
    while frontier:
        path = frontier.pop(0)
        if path[-1] == start:
            return path
        if path[-1] not in seen:
            seen.append(path[-1])
            frontier += [path + [b] for b in deals[path[-1]]]
    return None


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "growth": round(CAPEX[2026] / CAPEX[2025], 2),
        "decade": round(CAPEX[2025] / CAPEX[2016], 1),
        "cahn_2023": needed(50, GPU_SHARE, MARGIN),
        "cahn_2024": needed(150, GPU_SHARE, MARGIN),
        "cahn_2026": needed(1500, 1, MARGIN),
        "times": needed(1, GPU_SHARE, MARGIN),
        "pairs": {a: back(DEALS, a) for a in DEALS},
        "back": {a: comes_back(DEALS, a) for a in DEALS},
        "loops": {a: loop(DEALS, a) for a in DEALS},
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
        "title": "Capex of four big tech companies",
        "unit": "billions of dollars",
        "years": {2016: "2016", 2025: "2025", 2026: "2026, planned"},
        "graph": "Money that goes round, simplified",
        "outside": "money from outside",
        "legend": ("arrow: money, as an investment or a payment",
                   "bold arrows: one loop, Oracle, Nvidia, OpenAI"),
        "source": ("Capex: Alphabet, Amazon, Meta and Microsoft, Axios,",
                   "6 Feb 2026. Deals: reports of 2025, simplified."),
        "alt": "Capex of Alphabet, Amazon, Meta and Microsoft together, in billions of dollars: {bars}. Below, a map "
               "of deals: {deals}. The only money from outside the map comes from customers.",
        "pays": "{a} pays {b}",
    },
    "nl": {
        "title": "Capex van vier grote techbedrijven",
        "unit": "miljarden dollars",
        "years": {2016: "2016", 2025: "2025", 2026: "2026, gepland"},
        "graph": "Geld dat rondgaat, vereenvoudigd",
        "outside": "geld van buiten",
        "legend": ("pijl: geld, als investering of als betaling",
                   "vette pijlen: één kring, Oracle, Nvidia, OpenAI"),
        "source": ("Capex: Alphabet, Amazon, Meta en Microsoft, Axios,",
                   "6 feb. 2026. Deals: berichten uit 2025, vereenvoudigd."),
        "alt": "Capex van Alphabet, Amazon, Meta en Microsoft samen, in miljarden dollars: {bars}. Daaronder een kaart "
               "van deals: {deals}. Het enige geld van buiten de kaart komt van de klanten, in de code customers.",
        "pays": "{a} betaalt {b}",
    },
}

_SPOTS = {"Nvidia": (165, 20), "Oracle": (55, 70), "CoreWeave": (275, 70), "OpenAI": (165, 120),
          "AMD": (55, 170), "Microsoft": (275, 170), "customers": (165, 215)}   # idea: the middle of each company


def _half(name: str) -> tuple:
    """Half the width and half the height of a company's box in the idea picture."""
    return len(name) * 2.6 + 7, 8.0


def _arrow(parts: list, a: str, b: str, top: float, shift: float, stroke: str, width: float) -> None:
    """An arrow from the box of a to the box of b, moved `shift` sideways so two arrows between the same boxes lie
    apart, with a head at b."""
    (xa, ya), (xb, yb) = _SPOTS[a], _SPOTS[b]
    ya, yb = ya + top, yb + top
    dx, dy = xb - xa, yb - ya
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    nx, ny = -uy * shift, ux * shift

    def edge(name: str) -> float:
        hw, hh = _half(name)
        return min(hw / abs(ux) if ux else 1e9, hh / abs(uy) if uy else 1e9)

    sa, sb = edge(a) + 1, edge(b) + 2
    x1, y1 = xa + ux * sa + nx, ya + uy * sa + ny
    x2, y2 = xb - ux * sb + nx, yb - uy * sb + ny
    parts.append(_line(x1, y1, x2 - ux * 4, y2 - uy * 4, stroke, width))
    head = [(x2, y2), (x2 - ux * 6 - uy * 3, y2 - uy * 6 + ux * 3), (x2 - ux * 6 + uy * 3, y2 - uy * 6 - ux * 3)]
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in head)
    parts.append(f'<polygon points="{points}" style="fill:{stroke}"></polygon>')


def idea_picture(lang: str) -> str:
    """Ink only: bars of the capex of four big tech companies in 2016, 2025 and planned for 2026, and below them a
    map of the course's simplified deals, with the loop of three through Oracle drawn bold and the customers as the
    one source of money from outside."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    most = max(CAPEX.values())
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(322, 14, w["unit"], 8, 500, ink2, "end")]
    x0, x1 = 84.0, 280.0
    for k, (year, v) in enumerate(CAPEX.items()):
        y = 26 + k * 18
        planned = year == max(CAPEX)
        parts += [_t(8, y + 9, w["years"][year], 8.5, 500, ink),
                  _rect(x0, y, max(1.0, v / most * (x1 - x0)), 12, "var(--ea-inset)" if planned else ink2,
                        ink2, "3 2" if planned else "", rx=1),
                  _t(x0 + v / most * (x1 - x0) + 4, y + 9, str(v), 8.5, 700, ink)]
    top = 112.0
    parts += [_line(8, 88, 322, 88, ink3, 0.6), _t(8, 104, w["graph"], 11, 700, ink)]
    loop_ = loop(DEALS, "Oracle")
    dark = set(zip(loop_, loop_[1:]))
    for a, payees in DEALS.items():
        for b in payees:
            on_loop = (a, b) in dark   # two arrows between the same boxes each move to their own left side
            _arrow(parts, a, b, top, 4.0 if a in DEALS[b] else 0.0, ink if on_loop else ink3, 1.9 if on_loop else 1.0)
    for name, (x, y) in _SPOTS.items():
        hw, hh = _half(name)
        outside = name not in {b for payees in DEALS.values() for b in payees}
        parts += [_rect(x - hw, top + y - hh, 2 * hw, 2 * hh, "var(--ea-page)", ink2, "3 2" if outside else "", rx=3),
                  _t(x, top + y + 3, name, 8.5, 600, ink, "middle", _MONO if outside else "")]
        if outside:
            parts.append(_t(x + hw + 6, top + y + 3, w["outside"], 8, 500, ink2))
    yl = top + 240
    parts += [_t(8, yl, w["legend"][0], 8, 500, ink2), _t(8, yl + 11, w["legend"][1], 8, 500, ink2),
              _line(8, yl + 20, 322, yl + 20, ink3, 0.8),
              _t(8, yl + 32, w["source"][0], 8, 500, ink3), _t(8, yl + 43, w["source"][1], 8, 500, ink3)]
    bars = ", ".join(f"{w['years'][year]}: {v}" for year, v in CAPEX.items())
    deals = "; ".join(w["pays"].format(a=a, b=b) for a, payees in DEALS.items() for b in payees)
    return _svg(yl + 51, w["alt"].format(bars=bars, deals=deals), parts)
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
        "yours": {"needed": "your needed", "back": "your back", "comes_back": "your comes_back"},
        "alt": {"needed": "For six calls, the revenue your needed gives, in billions of dollars: {rows}.",
                "back": "For seven companies in the course's deals, the companies your back gives: {rows}.",
                "comes_back": "For seven companies in the course's deals, whether the money comes back by your "
                              "comes_back: {rows}."},
        "needed": {
            "title": "Your needed, six calls",
            "intro": "For each call, the revenue as a multiple of the spending on GPUs: a gray ring for the course's "
                     "answer and a dot for the answer of your `needed`. The number on the right is your answer in "
                     "billions of dollars. The first three rows are Cahn's sums of 2023, 2024 and 2026.",
            "none": "No picture yet: once your function gives a number for each call, it appears here.",
            "right": "Right: with half of the cost for GPUs and a margin of 50%, the revenue is four times the "
                     "spending on GPUs, and 150 billion asks for 600 billion. What does a margin of 25% do to the "
                     "revenue the data centers need?",
            "markup": "Your dots lie left of the rings: `cost * (1 + margin)` puts the margin on top of the cost, "
                      "and the margin is then a third of the revenue. Which revenue leaves exactly the cost when "
                      "you take the margin off?",
            "times": "Your dots lie far left, under 1: the revenue would not even pay for the GPUs. Which part of "
                     "the revenue is left for the cost?",
            "spend": "Your dots lie at half of the rings: your function starts from the GPUs alone and leaves out "
                     "the rest of the cost. Which name holds the whole cost?",
            "half": "Your dots meet the rings where the margin is 50%, but not elsewhere. Which part of the revenue "
                    "is left for the cost when the margin is 60%?",
            "off": "Some dots differ from the course's rings. Does your function divide the cost by the part of the "
                   "revenue that is left for it?",
            "elsewhere": "Right for these calls, but not for every case of the check. Does your function divide the "
                         "cost by the part of the revenue that is left for it?",
            "axis_x": "dollars of revenue per dollar for GPUs",
            "count": "right for {n} of 6 calls",
        },
        "back": {
            "title": "Your back, seven companies",
            "intro": "Each row is a company that pays, each column a company it pays: a shaded cell is a deal. A "
                     "gray ring marks a company that pays the row back, and a dot is a company in the list of your "
                     "`back`. The number on the right is how many names your list holds.",
            "none": "No picture yet: once your function gives a list for each company, it appears here.",
            "right": "Right: four pairs pay each other, such as Nvidia and OpenAI. Oracle pays Nvidia, but Nvidia "
                     "does not pay Oracle directly. Does the money of Oracle come back by another way?",
            "all": "Your dots fill every shaded cell: your function keeps every company that the row pays. Whose "
                   "list should hold the row's company?",
            "never": "Your rows have no dots: your function finds no company. How do you ask whether a name is in "
                     "a list?",
            "off": "Some dots differ from the course's rings. Do you keep only the companies whose own list holds "
                   "`a`?",
            "elsewhere": "Right for these companies, but not for every case of the check. Do you keep only the "
                         "companies whose own list holds `a`?",
            "extra": "Not among the companies: {names}",
            "count": "right for {n} of 7 companies",
        },
        "comes_back": {
            "title": "Your comes_back, seven companies",
            "intro": "For each company, a shortest way its money comes back, as the course finds it, and on the "
                     "right what your `comes_back` gives.",
            "none": "No picture yet: once your function gives True or False for each company, it appears here.",
            "right": "Right: the money of every company in the map comes back, some of it over three steps. Only "
                     "the customers pay without getting money back. Which money keeps the whole map going?",
            "never": "Your function gives False for every company: the search never comes back to `start`. Whose "
                     "deals come next after `company`?",
            "always": "Your function gives True for every company, even for the customers, who get no money back. "
                      "Does the search add only the deals of the company it takes off the frontier?",
            "off": "Some answers differ from the course's. Does the search add the deals of each company it takes "
                   "off the frontier?",
            "elsewhere": "Right for these companies, but not for every case of the check. Does the search add the "
                         "deals of each company it takes off the frontier?",
            "no_way": "no way back",
            "count": "right for {n} of 7 companies",
        },
    },
    "nl": {
        "yours": {"needed": "jouw needed", "back": "jouw back", "comes_back": "jouw comes_back"},
        "alt": {"needed": "Voor zes aanroepen de omzet van jouw needed, in miljarden dollars: {rows}.",
                "back": "Voor zeven bedrijven in de deals van de course de bedrijven van jouw back: {rows}.",
                "comes_back": "Voor zeven bedrijven in de deals van de course of het geld terugkomt volgens jouw "
                              "comes_back: {rows}."},
        "needed": {
            "title": "Jouw needed, zes aanroepen",
            "intro": "Voor elke aanroep de omzet als veelvoud van de uitgave aan GPU's: een grijze ring voor het "
                     "antwoord van de course en een stip voor het antwoord van jouw `needed`. Het getal rechts is "
                     "jouw antwoord in miljarden dollars. De eerste drie rijen zijn de sommen van Cahn uit 2023, "
                     "2024 en 2026.",
            "none": "Nog geen afbeelding: zodra je functie voor elke aanroep een getal geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: met de helft van de kosten voor GPU's en een marge van 50% is de omzet vier keer de "
                     "uitgave aan GPU's, en 150 miljard vraagt om 600 miljard. Wat doet een marge van 25% met de "
                     "omzet voor de datacenters?",
            "markup": "Je stippen liggen links van de ringen: `cost * (1 + margin)` zet de marge bovenop de kosten, "
                      "en dan is de marge een derde van de omzet. Welke omzet houdt precies de kosten over als je "
                      "de marge eraf haalt?",
            "times": "Je stippen liggen ver links, onder 1: de omzet betaalt niet eens de GPU's. Welk deel van de "
                     "omzet blijft over voor de kosten?",
            "spend": "Je stippen liggen op de helft van de ringen: je functie begint bij alleen de GPU's, zonder de "
                     "rest van de kosten. Welke naam bevat de hele kosten?",
            "half": "Je stippen raken de ringen bij een marge van 50%, en verder niet. Welk deel van de omzet blijft "
                    "over voor de kosten bij een marge van 60%?",
            "off": "Een paar stippen wijken af van de ringen van de course. Deelt je functie de kosten door het deel "
                   "van de omzet voor de kosten?",
            "elsewhere": "Goed voor deze aanroepen, maar niet voor elk geval van de check. Deelt je functie de "
                         "kosten door het deel van de omzet voor de kosten?",
            "axis_x": "dollar omzet per dollar voor GPU's",
            "count": "goed voor {n} van de 6 aanroepen",
        },
        "back": {
            "title": "Jouw back, zeven bedrijven",
            "intro": "Elke rij is een bedrijf als betaler, elke kolom een bedrijf als ontvanger: een licht vakje is "
                     "een deal. Een grijze ring toont een bedrijf met een betaling terug aan de rij, en een stip een "
                     "bedrijf in de lijst van jouw `back`. Het getal rechts is het aantal namen in jouw lijst.",
            "none": "Nog geen afbeelding: zodra je functie voor elk bedrijf een lijst geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: vier paren betalen elkaar, zoals Nvidia en OpenAI. Oracle betaalt Nvidia, alleen betaalt "
                     "Nvidia Oracle niet direct. Komt het geld van Oracle via een andere weg terug?",
            "all": "Je stippen vullen elk licht vakje: je functie houdt elk bedrijf over met een betaling van de "
                   "rij. In welke lijst moet het bedrijf van de rij staan?",
            "never": "Je rijen hebben geen stippen: je functie vindt geen enkel bedrijf. Hoe vraag je of een naam in "
                     "een lijst staat?",
            "off": "Een paar stippen wijken af van de ringen van de course. Houd je alleen de bedrijven over met `a` "
                   "in de eigen lijst?",
            "elsewhere": "Goed voor deze bedrijven, maar niet voor elk geval van de check. Houd je alleen de "
                         "bedrijven over met `a` in de eigen lijst?",
            "extra": "Niet bij de bedrijven: {names}",
            "count": "goed voor {n} van de 7 bedrijven",
        },
        "comes_back": {
            "title": "Jouw comes_back, zeven bedrijven",
            "intro": "Voor elk bedrijf een kortste weg terug voor het geld, zoals de course de weg vindt, en rechts "
                     "het antwoord van jouw `comes_back`.",
            "none": "Nog geen afbeelding: zodra je functie voor elk bedrijf True of False geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: het geld van elk bedrijf op de kaart komt terug, soms pas na drie stappen. Alleen de "
                     "klanten betalen zonder geld terug. Welk geld houdt de hele kaart draaiende?",
            "never": "Je functie geeft False voor elk bedrijf: de zoektocht komt nooit terug bij `start`. Van welk "
                     "bedrijf komen de deals na `company`?",
            "always": "Je functie geeft True voor elk bedrijf, ook voor de klanten, zonder geld terug. Voegt de "
                      "zoektocht alleen de deals toe van het bedrijf van de frontier?",
            "off": "Een paar antwoorden wijken af van de course. Voegt de zoektocht de deals toe van elk bedrijf van "
                   "de frontier?",
            "elsewhere": "Goed voor deze bedrijven, maar niet voor elk geval van de check. Voegt de zoektocht de "
                         "deals toe van elk bedrijf van de frontier?",
            "no_way": "geen weg terug",
            "count": "goed voor {n} van de 7 bedrijven",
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


_NEED_ROWS = [(50, 0.5, 0.5), (150, 0.5, 0.5), (1500, 1, 0.5), (100, 0.5, 0.6), (100, 0.5, 0.25), (60, 0.6, 0.5)]
_MX0, _MX1, _MOST_TIMES = 84.0, 262.0, 6   # needed: the scale from 0 to six times the spending on GPUs


def _mx(v: float) -> float:
    v = 0.0 if math.isnan(v) else max(0.0, min(v, float(_MOST_TIMES)))
    return _MX0 + v / _MOST_TIMES * (_MX1 - _MX0)


def _call_text(args: tuple) -> str:
    return ", ".join(f"{a:g}" for a in args)


def needed_picture(seen) -> str:
    """For six calls, a scale of the revenue as a multiple of the spending on GPUs: a ring for the course's answer, a
    dot for the learner's, and the learner's answer in billions of dollars in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["needed"]
    fn = _fn(seen)
    got = _call(lambda: [fn(*args) for args in _NEED_ROWS]) if fn else None
    mine = [_number(v) for v in got] if type(got) is list else None
    if mine is None or any(v is None for v in mine):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    y0, row = 26.0, 20.0
    bottom = y0 + row * len(_NEED_ROWS)
    parts = [_line(_mx(v), y0, _mx(v), bottom, ink3, 0.4) for v in range(_MOST_TIMES + 1)]
    right_, alt_rows = 0, []
    for k, args in enumerate(_NEED_ROWS):
        y = y0 + k * row + row / 2
        c, v = needed(*args), mine[k]
        good = _close(v, c)
        right_ += good
        parts += [_t(8, y + 3, _call_text(args), 8, 500, ink, font=_MONO),
                  f'<circle cx="{_mx(c / args[0]):.1f}" cy="{y:.1f}" r="4" style="fill:none;stroke:{ink3};'
                  f'stroke-width:1"></circle>']
        if not math.isnan(v):
            parts.append(f'<circle cx="{_mx(v / args[0]):.1f}" cy="{y:.1f}" r="2.4" '
                         f'style="fill:{pred if good else loss}"></circle>')
        parts += _number_cell(280, y - 5.5, _num(v), good, 40.0)
        alt_rows.append(f"{_call_text(args)}: {_num(v)}")
    for v in range(_MOST_TIMES + 1):
        parts.append(_t(_mx(v), bottom + 11, str(v), 8, 500, ink2, "middle"))
    parts.append(_t((_MX0 + _MX1) / 2, bottom + 23, w["axis_x"], 8, 700, ink3, "middle"))
    off = right_ < len(_NEED_ROWS)
    height = _foot(w, parts, bottom + 32, right_, off, [])
    if off:
        course = [needed(*args) for args in _NEED_ROWS]
        key = _pick(mine, {"markup": [s / g * (1 + m) for s, g, m in _NEED_ROWS],
                           "times": [s / g * m for s, g, m in _NEED_ROWS],
                           "spend": [s / (1 - m) for s, g, m in _NEED_ROWS]})
        if key == "off" and all(_close(v, c) for v, c, args in zip(mine, course, _NEED_ROWS) if args[2] == 0.5):
            key = "half"
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, needed):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("needed", lang, parts, height, off, alt_rows, note_)


_NAMES = list(DEALS)
_BX0, _BW, _BH = 70.0, 30.0, 18.0   # back: where the first column starts, and the size of a cell


def back_picture(seen) -> str:
    """For the seven companies of DEALS, a grid with a row for each company that pays and a column for each company
    it pays: shaded where there is a deal, a ring where the course's back finds a payment back, a dot for each name
    in the learner's list, and the length of that list in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["back"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(DEALS), a) for a in _NAMES]) if fn else None
    if type(got) is not list or any(type(g) not in (list, tuple) for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    y0 = 40.0
    bottom = y0 + _BH * len(_NAMES)
    parts, right_, alt_rows, extra = [], 0, [], []
    for j, name in enumerate(_NAMES):
        x = _BX0 + j * _BW + _BW / 2
        parts.append(_t(x, y0 - 16 if j % 2 == 0 else y0 - 5, name, 8, 500, ink2, "middle",
                        _MONO if name == "customers" else ""))
    for i, a in enumerate(_NAMES):
        y = y0 + i * _BH
        mine = list(got[i])
        want = back(DEALS, a)
        good = _same_values(mine, want)
        right_ += good
        parts.append(_t(8, y + _BH / 2 + 3, a, 8.5, 500, ink, font=_MONO if a == "customers" else ""))
        for j, b in enumerate(_NAMES):
            x = _BX0 + j * _BW
            cx, cy = x + _BW / 2, y + _BH / 2
            parts.append(_rect(x + 1, y + 1, _BW - 2, _BH - 2, "var(--ea-inset)" if b in DEALS[a] else "none",
                               ink3 if b in DEALS[a] else "var(--ea-line)", rx=1.5))
            if b in want:
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" style="fill:none;stroke:{ink3};'
                             f'stroke-width:1"></circle>')
            if b in mine:
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.6" style="fill:{pred if b in want else loss}">'
                             f'</circle>')
        parts += _number_cell(296, y + _BH / 2 - 5.5, str(len(mine)), good, 24.0)
        extra += [_cut(str(x), 16) for x in mine if not (isinstance(x, str) and x in DEALS)]
        alt_rows.append(f"{a}: {', '.join(_cut(str(x), 16) for x in mine) or '-'}")
    off = right_ < len(_NAMES)
    height = _foot(w, parts, bottom + 10, right_, off, sorted(set(extra)))
    if off:
        lists = [[_py(x) for x in g] for g in got]
        if all(_same_values(m, list(DEALS[a])) for m, a in zip(lists, _NAMES)):
            key = "all"
        elif all(len(m) == 0 for m in lists):
            key = "never"
        else:
            key = "off"
        note_ = _note(w[key], _LOSS_UI)
    elif extra or _elsewhere(seen, fn, back):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("back", lang, parts, height, off, alt_rows, note_)


def comes_back_picture(seen) -> str:
    """For the seven companies of DEALS, a shortest loop that brings the money back, as the course finds it, and the
    learner's True or False in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["comes_back"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(DEALS), a) for a in _NAMES]) if fn else None
    if type(got) is not list or any(not isinstance(_py(g), bool) for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    y0, row = 26.0, 18.0
    bottom = y0 + row * len(_NAMES)
    parts, right_, alt_rows = [], 0, []
    for i, a in enumerate(_NAMES):
        y = y0 + i * row + row / 2
        v = _py(got[i])
        want = comes_back(DEALS, a)
        good = v == want
        right_ += good
        path = loop(DEALS, a)
        parts += [_t(8, y + 3, a, 8.5, 500, ink, font=_MONO if a == "customers" else ""),
                  _t(78, y + 3, " → ".join(path) if path else w["no_way"], 8, 500, ink2 if path else ink3)]
        parts += _number_cell(280, y - 5.5, str(v), good, 40.0)
        alt_rows.append(f"{a}: {v}")
    off = right_ < len(_NAMES)
    height = _foot(w, parts, bottom + 8, right_, off, [])
    if off:
        values = [_py(g) for g in got]
        if all(v is False for v in values):
            key = "never"
        elif all(v is True for v in values):
            key = "always"
        else:
            key = "off"
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, comes_back):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("comes_back", lang, parts, height, off, alt_rows, note_)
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


_DEALS = Named(DEALS, "C.DEALS")


def _nd(fill: str) -> str:
    return f"def needed(spend, gpu_share, margin):\n    cost = spend / gpu_share\n    return {fill}\n"


_ND_START = _nd("...")
_ND = _nd("cost / (1 - margin)")
_ND_MARKUP = _nd("cost * (1 + margin)")   # a markup of 50% on the cost, not a margin of 50% of the revenue
_ND_TIMES = _nd("cost * margin")          # the margin itself, a part of the revenue, not the revenue
_ND_SPEND = _nd("spend / (1 - margin)")   # the spending on GPUs alone, without the other half of the cost
_ND_FLIP = _nd("cost / margin")           # almost: the same as long as the margin is 50%
_ND_DOUBLE = _nd("cost * 2")              # almost: twice the cost, whatever the margin
_ND_QUOTES = _nd('cost / (1 - "margin")')  # the word margin, not its value: a TypeError


def _bk(fill: str) -> str:
    return (f"def back(deals, a):\n    found = []\n    for b in deals[a]:\n        if {fill}:\n"
            "            found.append(b)\n    return found\n")


_BK_START = _bk("...")
_BK = _bk("a in deals[b]")
_BK_ALL = _bk("b in deals[a]")        # always true: every company that a pays
_BK_NEVER = _bk("deals[b] == a")      # a list is never a name: nobody
_BK_INDEX = _bk("deals[b][a]")        # a list looked up by a name: a TypeError


def _cb(fill: str) -> str:
    return ("def comes_back(deals, start):\n    seen = []\n    frontier = list(deals[start])\n"
            "    while len(frontier) > 0:\n        company = frontier.pop(0)\n        if company == start:\n"
            "            return True\n        if company not in seen:\n            seen.append(company)\n"
            f"            frontier = frontier + {fill}\n    return False\n")


_CB_START = _cb("...")
_CB = _cb("deals[company]")
_CB_START_AGAIN = _cb("deals[start]")   # the deals of start again: only a direct way back is ever found
_CB_TEXT = _cb("company")               # a list plus a name: a TypeError
_CB_WHOLE = _cb("deals")                # a list plus the whole dict: a TypeError

_NEED_HIDDEN = [(150, 0.5, 0.5), (100, 0.5, 0.6), (100, 0.5, 0.25), (60, 0.6, 0.5), (80, 0.4, 0.75), (0, 0.5, 0.5),
                (13, 1, 0.5)]
_BACK_HIDDEN = [(_DEALS, "Nvidia"), (_DEALS, "AMD"), (_DEALS, "customers"), (_named({"A": [], "B": []}), "A"),
                (_named({"A": ["B", "C"], "B": ["A"], "C": ["A"]}), "A"), (_named({"A": ["A"]}), "A"),
                (_named({"X": ["Y"], "Y": []}), "X")]
_COMES_HIDDEN = [(_DEALS, "Nvidia"), (_DEALS, "AMD"), (_named({"A": ["B"], "B": ["C"], "C": ["A"]}), "A"),
                 (_named({"A": ["B"], "B": ["C"], "C": []}), "A"), (_named({"A": []}), "A"),
                 (_named({"A": ["B", "C"], "B": ["B"], "C": ["A"]}), "A"),
                 (_named({"A": ["B"], "B": ["C"], "C": ["B"]}), "A")]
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
EXERCISES = {
    "needed": FunctionBox(
        name="needed",
        function="needed",
        start=_ND_START,
        solution=_ND,
        visible=[(50, 0.5, 0.5), (1500, 1, 0.5)],
        hidden=_NEED_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=needed_picture,
        mistakes=[
            Mistake("markup", wrong=_ND_MARKUP,
                    en="`{call}` gives {got}, and it should give {want}: `cost * (1 + margin)` puts half of the cost on "
                       "top of the cost. Then the margin is a third of the revenue, not half. Which revenue leaves "
                       "exactly the cost when you take the margin off?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `cost * (1 + margin)` zet de helft van de "
                       "kosten bovenop de kosten. Dan is de marge een derde van de omzet, geen helft. Welke omzet "
                       "houdt precies de kosten over als je de marge eraf haalt?"),
            Mistake("times", wrong=_ND_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: `cost * margin` is smaller than the cost "
                       "itself, so the revenue would not even pay for the data centers. Which part of the revenue is "
                       "left for the cost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `cost * margin` is kleiner dan de kosten zelf, "
                       "en zo betaalt de omzet niet eens de datacenters. Welk deel van de omzet blijft over voor de "
                       "kosten?"),
            Mistake("spend", wrong=_ND_SPEND,
                    en="`{call}` gives {got}, and it should give {want}: your function starts from `spend`, the GPUs "
                       "alone, and leaves out the energy, buildings and the rest of the cost. Which name holds the "
                       "whole cost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie begint bij `spend`, alleen de GPU's, "
                       "zonder de energie, de gebouwen en de rest van de kosten. Welke naam bevat de hele kosten?"),
            Mistake("quotes", error=_type_error("'int'", "'str'"),
                    en="With `{call}`, your function stops with a `TypeError`: `\"margin\"` in quotes is a word, and "
                       "Python cannot take a word away from a number. How do you use the value of `margin`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `\"margin\"` tussen aanhalingstekens is een "
                       "woord, en Python kan een woord niet van een getal aftrekken. Hoe gebruik je de waarde van "
                       "`margin`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the revenue that leaves the margin `margin` on top of the cost "
                            "`cost`.",
                      "nl": "Vervang de `...` door de omzet met de marge `margin` bovenop de kosten `cost`."},
            "arguments": _args_text("spend, gpu_share, margin", {"en": "a spending on GPUs, a share and a margin",
                                                                 "nl": "een uitgave aan GPU's, een aandeel en een "
                                                                       "marge"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Which part of the revenue is left for "
                            "the cost when the margin is `margin`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Welk deel van de omzet blijft over voor de "
                            "kosten bij een marge `margin`?"},
            "almost": {"en": "Right for the cases the check shows first, both with a margin of 50%. But `{call}` gives "
                             "{got}, and it should give {want}. Which part of the revenue is left for the cost when "
                             "the margin is 60%?",
                       "nl": "Goed voor de eerste gevallen van de check, allebei met een marge van 50%. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Welk deel van de omzet blijft over voor de "
                             "kosten bij een marge van 60%?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many dollars of revenue does one dollar "
                              "for GPUs ask for by the rule of thumb?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel dollar omzet vraagt één dollar "
                              "aan GPU's volgens de vuistregel?"},
        },
    ),
    "back": FunctionBox(
        name="back",
        function="back",
        start=_BK_START,
        solution=_BK,
        visible=[(_DEALS, "OpenAI"), (_DEALS, "Oracle")],
        hidden=_BACK_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=back_picture,
        mistakes=[
            Mistake("all", wrong=_BK_ALL,
                    en="`{call}` gives {got}, and it should give {want}: `b in deals[a]` is always true, as `b` comes "
                       "from `deals[a]`, so you keep every company that `a` pays. Whose list should hold `a`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `b in deals[a]` is altijd waar, want `b` komt "
                       "uit `deals[a]`, en zo houd je elk bedrijf over dat `a` betaalt. In welke lijst moet `a` "
                       "staan?"),
            Mistake("never", wrong=_BK_NEVER,
                    en="`{call}` gives {got}, and it should give {want}: `deals[b]` is a list of names, and a list is "
                       "never equal to one name. How do you ask whether a name is in a list?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `deals[b]` is een lijst met namen, en een lijst "
                       "is nooit gelijk aan één naam. Hoe vraag je of een naam in een lijst staat?"),
            Mistake("index", error=_type_error("list indices"),
                    en="With `{call}`, your function stops with a `TypeError`: `deals[b]` is a list, and a list takes "
                       "a number between its square brackets, not a name. How do you ask whether `a` is in that "
                       "list?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `deals[b]` is een lijst, en een lijst wil "
                       "een getal tussen de vierkante haken, geen naam. Hoe vraag je of `a` in deze lijst staat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is true when `b` pays `a` in turn.",
                      "nl": "Vervang de `...` door een voorwaarde, waar als `b` ook `a` betaalt."},
            "arguments": _args_text("deals, a", {"en": "a dict of deals and the name of a company",
                                                 "nl": "een dict met deals en de naam van een bedrijf"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you keep only the companies whose "
                            "own list holds `a`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houd je alleen de bedrijven over met `a` "
                            "in de eigen lijst?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which company pays others, while nobody it "
                              "pays pays it back directly?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk bedrijf betaalt anderen, zonder "
                              "directe betaling terug van een bedrijf op de eigen lijst?"},
        },
    ),
    "comes_back": FunctionBox(
        name="comes_back",
        function="comes_back",
        start=_CB_START,
        solution=_CB,
        visible=[(_DEALS, "Oracle"), (_DEALS, "customers")],
        hidden=_COMES_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=comes_back_picture,
        mistakes=[
            Mistake("start", wrong=_CB_START_AGAIN,
                    en="`{call}` gives {got}, and it should give {want}: `deals[start]` puts the deals of `start` on "
                       "the frontier again and again, so the search never goes further than one step. Whose deals "
                       "come next after `company`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `deals[start]` zet steeds opnieuw de deals van "
                       "`start` op de frontier, en zo komt de zoektocht nooit verder dan één stap. Van welk bedrijf "
                       "komen de deals na `company`?"),
            Mistake("text", error=_type_error('"str"'),
                    en="With `{call}`, your function stops with a `TypeError`: `company` is one name, and Python can "
                       "only add a list to a list. Which list holds the companies that `company` pays?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `company` is één naam, en Python kan alleen "
                       "een lijst bij een lijst optellen. Welke lijst bevat de ontvangers van geld van `company`?"),
            Mistake("whole", error=_type_error('"dict"'),
                    en="With `{call}`, your function stops with a `TypeError`: `deals` is the whole dict, and Python "
                       "can only add a list to a list. Which list in `deals` belongs to `company`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `deals` is de hele dict, en Python kan "
                       "alleen een lijst bij een lijst optellen. Welke lijst in `deals` hoort bij `company`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the list of companies that `company` pays.",
                      "nl": "Vervang de `...` door de lijst met bedrijven, betaald door `company`."},
            "arguments": _args_text("deals, start", {"en": "a dict of deals and the name of a company",
                                                     "nl": "een dict met deals en de naam van een bedrijf"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the search add the deals of each "
                            "company it takes off the frontier?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Voegt de zoektocht de deals toe van elk "
                            "bedrijf van de frontier?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: the money of which company does not come back?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: van welk bedrijf komt het geld niet "
                              "terug?"},
        },
    ),
}

REQUIRED = ["needed", "back", "comes_back", "recall"]

CASES = [
    ("needed", _ND_START, "empty", None),
    ("needed", "", "empty", None),
    ("needed", _ND, "correct", None),
    ("needed", _nd("cost / (1.0 - margin)"), "correct", None),
    ("needed", _nd("spend / gpu_share / (1 - margin)"), "correct", None),
    ("needed", _nd("cost * 1 / (1 - margin)"), "correct", None),
    ("needed", _ND_FLIP, "almost", None),
    ("needed", _ND_DOUBLE, "almost", None),
    ("needed", _ND_MARKUP, "wrong", "markup"),
    ("needed", _ND_TIMES, "wrong", "times"),
    ("needed", _ND_SPEND, "wrong", "spend"),
    ("needed", _ND_QUOTES, "error", "quotes"),
    ("needed", _nd("cost - margin"), "wrong", None),
    ("needed", _nd("cost / (1 - margin"), "error", None),
    ("needed", _ND.replace("def needed(spend, gpu_share, margin):", "def needed(spend, margin):"), "error",
     "arguments"),
    ("needed", _ND.replace("    return cost / (1 - margin)\n", "    answer = cost / (1 - margin)\n"), "wrong",
     "no-return"),
    ("needed", _ND.replace("    return cost / (1 - margin)\n", "    print(cost / (1 - margin))\n"), "wrong", "prints"),
    ("needed", _ND + "    more = ...\n", "wrong", "dots-left"),
    ("needed", "x = 1\n", "wrong", "no-function"),
    ("back", _BK_START, "empty", None),
    ("back", "", "empty", None),
    ("back", _BK, "correct", None),
    ("back", _bk("deals[b].count(a) > 0"), "correct", None),
    ("back", _bk("a in deals.get(b, [])"), "correct", None),
    ("back", _BK_ALL, "wrong", "all"),
    ("back", _BK_NEVER, "wrong", "never"),
    ("back", _BK_INDEX, "error", "index"),
    ("back", _bk("a not in deals[b]"), "wrong", None),
    ("back", _bk("a in deals[b"), "error", None),
    ("back", _BK.replace("def back(deals, a):", "def back(deals):"), "error", "arguments"),
    ("back", _BK.replace("    return found\n", "    answer = found\n"), "wrong", "no-return"),
    ("back", _BK.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("back", _BK + "    more = ...\n", "wrong", "dots-left"),
    ("back", "x = 1\n", "wrong", "no-function"),
    ("comes_back", _CB_START, "empty", None),
    ("comes_back", "", "empty", None),
    ("comes_back", _CB, "correct", None),
    ("comes_back", _cb("list(deals[company])"), "correct", None),
    ("comes_back", _cb("deals.get(company, [])"), "correct", None),
    ("comes_back", _CB_START_AGAIN, "wrong", "start"),
    ("comes_back", _CB_TEXT, "error", "text"),
    ("comes_back", _CB_WHOLE, "error", "whole"),
    ("comes_back", _cb("deals[company][:1]"), "wrong", None),
    ("comes_back", _cb("deals[company"), "error", None),
    ("comes_back", _CB.replace("def comes_back(deals, start):", "def comes_back(deals):"), "error", "arguments"),
    ("comes_back", _CB.replace("    return False\n", "    answer = False\n"), "wrong", "unreached"),
    ("comes_back", _CB.replace("    return False\n", "").replace("            return True\n", "            answer = True\n"),
     "wrong", "no-return"),
    ("comes_back", _CB.replace("    return False\n", "    print(False)\n"), "wrong", "prints"),
    ("comes_back", _CB + "    more = ...\n", "wrong", "dots-left"),
    ("comes_back", "x = 1\n", "wrong", "no-function"),
]
