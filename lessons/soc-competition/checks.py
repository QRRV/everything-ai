# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-competition: undercut is a pricing rule that competes, one euro below the rival and never
below cost; punish is a rule that follows and punishes, the high price after a round with equal prices and the cost
after a round without; play lets two rules play against each other, round after round, with a while loop.

Sources, read on 4 December 2026. Amounts in US dollars or euros, as the sources give them.
- Federal Trade Commission, FTC Issues Staff Report on AI Partnerships & Investments Study, 17 January 2025,
  https://ftc.gov/news-events/news/press-releases/2025/01/ftc-issues-staff-report-ai-partnerships-investments-study:
  orders of January 2024 to Alphabet, Amazon, Anthropic, Microsoft and OpenAI about three partnerships, Microsoft and
  OpenAI, Amazon and Anthropic, Alphabet and Anthropic; "the partnerships may impact access to certain inputs, such as
  computing resources and engineering talent"; "the partnerships may increase switching costs for the AI developer
  partners"; the cloud partners get access to sensitive information of the AI developers.
- Competition and Markets Authority, Microsoft / Inflection inquiry, https://www.gov.uk/cma-cases/microsoft-slash-inflection-ai-inquiry,
  and TechCrunch, 4 September 2024,
  https://techcrunch.com/2024/09/04/uk-regulator-greenlights-microsofts-inflection-acquihire-but-also-designates-it-a-merger:
  inquiry from 16 July 2024; on 4 September 2024 the CMA found that Microsoft's hiring of almost all of Inflection's
  team, the two founders among them, with a license to Inflection's technology, was a relevant merger situation, and
  cleared it, as Inflection was not a strong rival to Copilot or ChatGPT; Microsoft reportedly paid about 650 million
  dollars for the license (The Information, March 2024).
- Elizabeth Warren, Ron Wyden and Richard Blumenthal, letter to the Department of Justice and the Federal Trade
  Commission on reverse acqui-hires, 4 February 2026,
  https://www.warren.senate.gov/imo/media/doc/final_-_warren_wyden_blumenthal_letter_to_the_department_of_justice_and_the_federal_trade_commission_on_big_tech_reverse_acqui-hires.pdf:
  Microsoft and Inflection, March 2024, about 650 million; Amazon and Adept, June 2024; Google and Character.AI, August
  2024; Meta and Scale AI, June 2025, more than 14 billion for 49% and the CEO; Google and Windsurf, July 2025, 2.4
  billion for a nonexclusive license, the CEO and a research team; Nvidia and Groq, December 2025, 20 billion for a
  nonexclusive license, the founder and the president; the firms are "swooping in to hire star talent and license
  technology [from smaller competitors], discarding the rest by the wayside."; the chair of the FTC said on 16 January
  2026 that the FTC would examine acqui-hires.
- Amanda Silberling, TechCrunch, 24 December 2025,
  https://techcrunch.com/2025/12/24/nvidia-acquires-ai-chip-challenger-groq-for-20b-report-says/: a non-exclusive
  license; Nvidia hires the founder Jonathan Ross and the president Sunny Madra; Nvidia: "this is not an acquisition of
  the company".
- Court of Justice of the European Union, Eturas and Others, C-74/14, 21 January 2016, after the Lithuanian Supreme
  Administrative Court,
  https://lvat.lt/en/news/court-of-justice-of-the-european-union-has-delivered-its-preliminary-ruling-in-the-travel-agencies-case/367,
  and the Kluwer Competition Law Blog,
  https://legalblogs.wolterskluwer.com/competition-blog/eturas-any-conclusions-on-platform-collusion/: the
  administrator of the booking system E-TURAS sent the travel agencies a message that capped discounts at 3%, and
  then built the cap into the system; agencies that knew of the message may be presumed to have taken part in a
  concerted practice, unless they distanced themselves from it publicly, reported it to the authorities or kept
  giving larger discounts; the Lithuanian Competition Council had fined Eturas and 30 travel agencies.
- US Department of Justice, Justice Department Requires RealPage to End the Sharing of Competitively Sensitive
  Information, 24 November 2025,
  https://www.justice.gov/opa/pr/justice-department-requires-realpage-end-sharing-competitively-sensitive-information-and:
  RealPage's software "has relied on nonpublic, competitively sensitive information shared by landlords to set rental
  prices."; under the proposed settlement, which a court still has to approve, RealPage stops using competitors'
  nonpublic information in its advice, trains its models only on data aged at least 12 months, and removes features
  that limited price decreases.
- Stephanie Assad, Robert Clark, Daniel Ershov and Lei Xu, Algorithmic Pricing and Competition: Empirical Evidence
  from the German Retail Gasoline Market, Journal of Political Economy 132(3), 2024,
  https://ideas.repec.org/a/ucp/jpolec/doi10.1086-726906.html: software for algorithmic pricing became widely
  available in 2017; "Adoption increases margins but only for nonmonopoly stations."; in markets of two or three
  stations, "margins increase only if all stations adopt."
- Emilio Calvano, Giacomo Calzolari, Vincenzo Denicolò and Sergio Pastorello, Artificial Intelligence, Algorithmic
  Pricing, and Collusion, American Economic Review 110(10), 2020: two Q-learning programs that set prices learn to keep
  them high and answer a price cut with a few rounds of low prices, without communicating.
- Court of Justice of the European Union, press release 135/24, 10 September 2024,
  https://curia.europa.eu/jcms/upload/docs/application/pdf/2024-09/cp240135en.pdf: case C-48/22 P, Google and
  Alphabet v Commission; the Commission fined Google 2,424,495,000 euros on 27 June 2017 for favoring its own
  comparison shopping service in 13 countries: its results in boxes at the top, those of rivals as blue links that
  algorithms could push down; the General Court upheld the fine on 10 November 2021 and the Court of Justice on 10
  September 2024: "Google's conduct was discriminatory and did not fall within the scope of competition on the
  merits."
- Florian Heimann, Kluwer Competition Law Blog, The End of the Google Shopping Saga, 28 October 2024,
  https://legalblogs.wolterskluwer.com/competition-blog/the-end-of-the-google-shopping-saga/: rival comparison
  services were "only displayed on page four on average".
- European Commission, Commission fines Google 890 million euros for breaches of the Digital Markets Act, 23 July
  2026, https://digital-markets-act.ec.europa.eu/commission-fines-google-eur890-million-breaches-digital-markets-act-2026-07-23_en:
  460 million for self-preferencing in Google Search and 430 million for anti-steering in Google Play; "Google
  displays its own services more prominently in search results", such as shopping, hotels, transport and sports.

The market of the exercises is the course's own toy: two shops, one product, whole euros, buyers who all go to the
cheaper shop and split evenly at the same price, and rules that see only the prices of the round before.
The values of the learner in the pictures are cut short and written with html.escape.
"""


import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake
LESSON = "soc-competition"
LANGS = ("en", "nl")

# the course's market: two shops sell the same product, round after round; in each round, each shop picks a price in
# whole euros from the prices of both shops in the round before
COST = 4          # what one unit costs a shop: below it, each sale loses money
HIGH = 10         # the most a buyer pays for one unit
CUSTOMERS = 100   # buyers in each round: all go to the cheaper shop, and at the same price half go to each


def profit(mine, theirs):
    """The profit of a shop in one round, in euros, from its own price and the rival's."""
    if mine < theirs:
        return (mine - COST) * CUSTOMERS
    if mine == theirs:
        return (mine - COST) * (CUSTOMERS // 2)
    return 0


def undercut(mine, theirs):
    return max(theirs - 1, COST)


def punish(mine, theirs):
    if mine == theirs:
        return HIGH
    return COST


def play(rule_a, rule_b, a, b, rounds):
    prices = [(a, b)]
    while len(prices) < rounds:
        a, b = rule_a(a, b), rule_b(b, a)
        prices.append((a, b))
    return prices


def totals(prices) -> tuple:
    """The profits of shop A and of shop B over all rounds of a game of play, in euros."""
    return sum(profit(a, b) for a, b in prices), sum(profit(b, a) for a, b in prices)


ROUNDS = 8   # the games of the idea picture and of the text
WAR = (undercut, undercut, HIGH, HIGH)    # two shops that compete: a price war
CUT = (punish, punish, HIGH - 1, HIGH)    # two shops that punish, and shop A starts one euro lower
CALM = (punish, punish, HIGH, HIGH)       # the same two shops without the cut


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    war, cut, calm = (play(*game, ROUNDS) for game in (WAR, CUT, CALM))
    return {
        "together": profit(HIGH, HIGH),
        "cut": profit(HIGH - 1, HIGH),
        "cut_rival": profit(HIGH, HIGH - 1),
        "at_cost": profit(COST, COST),
        "war": war, "cut_game": cut,
        "war_totals": totals(war), "cut_totals": totals(cut), "calm_totals": totals(calm),
        "war_end": war.index((COST, COST)) + 1,   # the round in which the price war reaches the cost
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
        "title": "Two pricing rules, eight rounds",
        "unit": "price in euros",
        "games": ("Both shops undercut: a price war", "Both shops punish, and A starts at 9"),
        "round": "round",
        "cost": "cost",
        "profit": "profit",
        "calm": ("without the cut:", "2,400 each"),
        "punished": "both at cost",
        "legend": ("dots and solid line: shop A", "rings and dashed line: shop B"),
        "source": ("The course's market: a unit costs 4 euros, a buyer pays at",
                   "most 10, and the 100 buyers of a round go to the cheaper shop."),
        "alt": "Two games of eight rounds, the prices of shop A and shop B in each round. Both shops undercut: {war}; "
               "profits {war_a} and {war_b} euros. Both shops punish, and shop A starts at 9: {cut}; profits {cut_a} "
               "and {cut_b} euros, against 2,400 each without the cut.",
        "pair": "round {k}: A {a}, B {b}",
    },
    "nl": {
        "title": "Twee prijsregels, acht rondes",
        "unit": "prijs in euro",
        "games": ("Beide winkels verlagen steeds: een prijsoorlog", "Beide winkels straffen, en A begint bij 9"),
        "round": "ronde",
        "cost": "kostprijs",
        "profit": "winst",
        "calm": ("zonder verlaging:", "2.400 elk"),
        "punished": "allebei op de kostprijs",
        "legend": ("stippen en doorgetrokken lijn: winkel A", "ringen en gestippelde lijn: winkel B"),
        "source": ("De markt van de course: een stuk kost 4 euro, een koper betaalt",
                   "hoogstens 10, en de 100 kopers van een ronde gaan naar de goedkoopste."),
        "alt": "Twee spellen van acht rondes, de prijzen van winkel A en winkel B in elke ronde. Beide winkels "
               "verlagen steeds: {war}; winst {war_a} en {war_b} euro. Beide winkels straffen, en winkel A begint bij 9: "
               "{cut}; winst {cut_a} en {cut_b} euro, tegenover 2.400 elk zonder de verlaging.",
        "pair": "ronde {k}: A {a}, B {b}",
    },
}

_GX0, _GX1, _GH = 62.0, 226.0, 58.0   # idea: where the rounds run, and the height of a chart from cost to HIGH


def _gx(k: int) -> float:
    """Where round k (from 1) of ROUNDS lies."""
    return _GX0 + (k - 1) / (ROUNDS - 1) * (_GX1 - _GX0)


def _gy(top: float, price: float) -> float:
    return top + (HIGH - price) / (HIGH - COST) * _GH


def _euros(v: int, lang: str) -> str:
    """A whole number of euros with a thousands separator: 2,400 in English, 2.400 in Dutch."""
    text_ = f"{v:,}"
    return text_.replace(",", ".") if lang == "nl" else text_


def _path(prices: list, top: float, which: int, stroke: str, dash: str) -> str:
    points = " ".join(f"{_gx(k + 1):.1f},{_gy(top, p[which]):.1f}" for k, p in enumerate(prices))
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return f'<polyline points="{points}" style="fill:none;stroke:{stroke};stroke-width:1.3{dashed}"></polyline>'


def _game(parts: list, w: dict, lang: str, prices: list, top: float, title: str, notes: list) -> None:
    """One game of the idea picture: its title, the prices of both shops round by round, and the profits."""
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts.append(_t(8, top - 10, title, 9.5, 700, ink))
    for p in (COST, (COST + HIGH) // 2, HIGH):
        y = _gy(top, p)
        parts += [_line(_GX0 - 4, y, _GX1 + 4, y, ink3, 0.4, "" if p != COST else "3 2"),
                  _t(_GX0 - 8, y + 3, str(p), 8, 500, ink2, "end")]
    parts.append(_t(8, _gy(top, COST) + 3, w["cost"], 8, 500, ink3))
    parts += [_path(prices, top, 1, ink2, "3 2"), _path(prices, top, 0, ink, "")]
    for k, (a, b) in enumerate(prices):
        x = _gx(k + 1)
        parts += [f'<circle cx="{x:.1f}" cy="{_gy(top, b):.1f}" r="3.8" style="fill:none;stroke:{ink2};'
                  f'stroke-width:1"></circle>',
                  f'<circle cx="{x:.1f}" cy="{_gy(top, a):.1f}" r="2.2" style="fill:{ink}"></circle>']
    bottom = top + _GH
    for k in range(1, ROUNDS + 1):
        parts.append(_t(_gx(k), bottom + 11, str(k), 8, 500, ink2, "middle"))
    parts.append(_t((_GX0 + _GX1) / 2, bottom + 22, w["round"], 8, 500, ink3, "middle"))
    a_total, b_total = totals(prices)
    parts += [_t(240, top + 4, w["profit"], 8, 700, ink2),
              _t(240, top + 17, f"A {_euros(a_total, lang)}", 8.5, 700, ink),
              _t(240, top + 29, f"B {_euros(b_total, lang)}", 8.5, 700, ink2)]
    for j, note in enumerate(notes):
        parts.append(_t(240, top + 43 + 10 * j, note, 8, 500, ink3))


def idea_picture(lang: str) -> str:
    """Ink only: two games of eight rounds between two shops, the prices of both round by round. Above, two shops that
    undercut each other fall to the cost in a price war; below, two shops that punish keep the high price, and a cut
    by shop A costs both shops one round at cost."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    war, cut = play(*WAR, ROUNDS), play(*CUT, ROUNDS)
    parts = [_t(8, 14, w["title"], 11, 700, ink), _t(322, 14, w["unit"], 8, 500, ink2, "end")]
    _game(parts, w, lang, war, 46, w["games"][0], [])
    _game(parts, w, lang, cut, 156, w["games"][1], list(w["calm"]))
    x, y = _gx(2), _gy(156, COST)
    parts.append(_t(x + 7, y - 4, w["punished"], 8, 500, ink2))
    yl = 156 + _GH + 36
    parts += [_t(8, yl, w["legend"][0], 8, 500, ink2), _t(8, yl + 11, w["legend"][1], 8, 500, ink2),
              _line(8, yl + 20, 322, yl + 20, ink3, 0.8),
              _t(8, yl + 32, w["source"][0], 8, 500, ink3), _t(8, yl + 43, w["source"][1], 8, 500, ink3)]

    def listed(prices):
        return "; ".join(w["pair"].format(k=k + 1, a=a, b=b) for k, (a, b) in enumerate(prices))

    (wa, wb), (ca, cb) = totals(war), totals(cut)
    alt = w["alt"].format(war=listed(war), cut=listed(cut), war_a=_euros(wa, lang), war_b=_euros(wb, lang),
                          cut_a=_euros(ca, lang), cut_b=_euros(cb, lang))
    return _svg(yl + 51, alt, parts)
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
        "yours": {"undercut": "your undercut", "punish": "your punish", "play": "your play"},
        "alt": {"undercut": "For seven prices of the rival, the price your undercut asks next: {rows}.",
                "punish": "For each pair of last prices, your own and the rival's, the price your punish asks next, "
                          "row by row: {rows}.",
                "play": "Two games of eight rounds with the course's rules, played by your play: {rows}."},
        "undercut": {
            "title": "Your undercut, seven prices of the rival",
            "intro": "For each price the rival asked in the last round, from 4 to 10 euros, the price your `undercut` "
                     "asks next, with its own last price at 10: a gray ring for the course's answer and a dot for "
                     "yours. The dashed line is the cost.",
            "none": "No picture yet: once your function gives a number for each price of the rival, it appears here.",
            "right": "Right: one euro below the rival, and at the cost the rule stops, as a lower price would lose "
                     "money. Where do two shops with this rule end up after a few rounds?",
            "own": "Your dots lie flat at 9: your rule cuts its own price, whatever the rival asks. Whose price should "
                   "it undercut?",
            "match": "Your dots lie one euro above the rings: your rule asks the rival's price itself, and at the same "
                     "price the buyers split. Which price wins all of them?",
            "up": "Your dots lie two euros above the rings: one euro above the rival, your shop sells nothing. Which "
                  "price wins the buyers?",
            "below": "Your dot at a rival's price of 4 lies below the dashed line: there, each sale loses money. Which "
                     "function keeps the price at the cost or above?",
            "min": "Your dots lie at the cost or below: `min` gives the smaller of two numbers. Which function gives "
                   "the larger?",
            "off": "Some dots differ from the course's rings. Does your rule ask one euro less than the rival, and "
                   "never less than the cost?",
            "elsewhere": "Right for these prices, but not for every case of the check. Does your rule look at the "
                         "rival's price, and never go below the cost?",
            "axis_x": "the rival's price in the last round",
            "axis_y": "your next price",
            "cost": "cost",
            "row": "yours",
            "count": "{n} of 7 prices right",
        },
        "punish": {
            "title": "Your punish, 49 pairs of prices",
            "intro": "For each pair of last prices, your own in the rows and the rival's in the columns, from 4 to 10 "
                     "euros, the price your `punish` asks next. The course asks 10 in the shaded cells, where both "
                     "prices were the same, and the cost of 4 in all others.",
            "none": "No picture yet: once your function gives a price for each pair, it appears here.",
            "right": "Right: the high price after a round with equal prices, the cost after a round without. Why does "
                     "the shop that cut ask the cost too?",
            "flip": "Your cells are the other way round: the cost where the prices were the same, the high price after "
                    "a cut. What should a rule that punishes do when both shops kept the high price?",
            "cheaper": "Your rule punishes only a rival that was cheaper, and asks 10 after a round in which your own "
                       "shop was cheaper. Then after a cut, the shops take turns punishing each other, round after "
                       "round. What makes both shops go back up together?",
            "rival": "Your rule asks 10 only after the rival asked 10. After a round in which both shops asked the "
                     "cost, it stays at the cost, and one cut starts a price war that never ends. What should the "
                     "rule ask after a round with equal prices?",
            "high": "Your rule asks 10 only after a round in which both shops asked 10, so after one round of "
                    "punishment it stays at the cost. What should the rule ask after a round with equal prices, such "
                    "as 4 and 4?",
            "off": "Some cells differ from the course's. Does your rule ask the high price when both prices were the "
                   "same, and the cost when they differ?",
            "elsewhere": "Right for these prices, but not for every case of the check. Does your rule compare both "
                         "prices, whatever they are?",
            "axis_x": "the rival's last price",
            "axis_y": "your last price",
            "count": "{n} of 49 cells right",
        },
        "play": {
            "title": "Your play, two games of eight rounds",
            "intro": "Two games with the course's rules, played by your `play`: both shops punish while shop A starts "
                     "at 9, and both shops undercut from 10 and 7. For each round, the prices of shop A and shop B, "
                     "blue where they are the course's and purple where not.",
            "none": "No picture yet: once your function gives a list of pairs of prices for both games, it appears "
                    "here.",
            "right": "Right: in the first game one round at cost, and then the high price again; in the second, prices "
                     "that jump down and up. Which game earns the shops more?",
            "swap": "The first game is right, but the second differs: shop B gets the rival's price first, as if it "
                    "were its own. With `C.punish` that makes no difference, as `C.punish` only asks whether both "
                    "prices are equal. In which order does a rule take the two prices?",
            "early": "Shop B sees the new price of shop A, of the same round, instead of the price of the round "
                     "before. How do both names get their new value at once?",
            "more": "Your games have one round too many. When should the while loop stop?",
            "off": "Some prices differ from the course's. Does each shop pick its price from both prices of the round "
                   "before, with its own price first?",
            "elsewhere": "Right for these games, but not for every case of the check. Does shop B play with its own "
                         "rule, and does the loop stop after `rounds` rounds?",
            "round": "round",
            "games": ("Both punish, and A starts at 9", "Both undercut, from 10 and 7"),
            "count": "{n} of 32 prices right",
        },
    },
    "nl": {
        "yours": {"undercut": "jouw undercut", "punish": "jouw punish", "play": "jouw play"},
        "alt": {"undercut": "Voor zeven prijzen van de concurrent de volgende prijs van jouw undercut: {rows}.",
                "punish": "Voor elk paar laatste prijzen, de eigen prijs en de prijs van de concurrent, de volgende "
                          "prijs van jouw punish, rij voor rij: {rows}.",
                "play": "Twee spellen van acht rondes met de regels van de course, gespeeld door jouw play: {rows}."},
        "undercut": {
            "title": "Jouw undercut, zeven prijzen van de concurrent",
            "intro": "Voor elke prijs van de concurrent in de vorige ronde, van 4 tot 10 euro, de volgende prijs van "
                     "jouw `undercut`, met de eigen laatste prijs op 10: een grijze ring voor het antwoord van de "
                     "course en een stip voor het jouwe. De gestippelde lijn is de kostprijs.",
            "none": "Nog geen afbeelding: zodra je functie voor elke prijs van de concurrent een getal geeft, "
                    "verschijnt de afbeelding hier.",
            "right": "Goed: één euro onder de concurrent, en bij de kostprijs stopt de regel, want een lagere prijs "
                     "kost geld. Waar komen twee winkels met deze regel na een paar rondes uit?",
            "own": "Je stippen liggen plat op 9: je regel verlaagt de eigen prijs, los van de prijs van de concurrent. "
                   "Onder welke prijs moet de regel gaan zitten?",
            "match": "Je stippen liggen één euro boven de ringen: je regel vraagt precies de prijs van de concurrent, "
                     "en bij dezelfde prijs delen de winkels de kopers. Welke prijs wint alle kopers?",
            "up": "Je stippen liggen twee euro boven de ringen: één euro boven de concurrent verkoopt je winkel "
                  "niets. Welke prijs wint de kopers?",
            "below": "Je stip bij een prijs van 4 van de concurrent ligt onder de gestippelde lijn: daar kost elke "
                     "verkoop geld. Welke functie houdt de prijs op de kostprijs of erboven?",
            "min": "Je stippen liggen op de kostprijs of eronder: `min` geeft het kleinste van twee getallen. Welke "
                   "functie geeft het grootste?",
            "off": "Een paar stippen wijken af van de ringen van de course. Vraagt je regel één euro minder dan de "
                   "concurrent, en nooit minder dan de kostprijs?",
            "elsewhere": "Goed bij deze prijzen, maar niet bij elk geval van de check. Kijkt je regel naar de prijs "
                         "van de concurrent, en blijft de prijs boven de kostprijs of erop?",
            "axis_x": "prijs van de concurrent in de vorige ronde",
            "axis_y": "jouw volgende prijs",
            "cost": "kostprijs",
            "row": "jouw prijs",
            "count": "{n} van de 7 prijzen goed",
        },
        "punish": {
            "title": "Jouw punish, 49 paren van prijzen",
            "intro": "Voor elk paar laatste prijzen, de eigen prijs in de rijen en de prijs van de concurrent in de "
                     "kolommen, van 4 tot 10 euro, de volgende prijs van jouw `punish`. De course vraagt 10 in de "
                     "vakjes met een grijze achtergrond, waar beide prijzen gelijk waren, en de kostprijs van 4 in "
                     "alle andere.",
            "none": "Nog geen afbeelding: zodra je functie voor elk paar een prijs geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: de hoge prijs na een ronde met gelijke prijzen, de kostprijs na een ronde zonder. Waarom "
                     "vraagt de winkel met de verlaging ook de kostprijs?",
            "flip": "Je vakjes zijn precies omgekeerd: de kostprijs bij gelijke prijzen, de hoge prijs na een "
                    "verlaging. Wat moet een straffende regel doen als beide winkels de hoge prijs hielden?",
            "cheaper": "Je regel straft alleen een goedkopere concurrent, en vraagt 10 na een ronde met de eigen "
                       "winkel als goedkoopste. Na een verlaging straffen de winkels elkaar dan om de beurt, ronde na "
                       "ronde. Waardoor gaan beide winkels samen weer omhoog?",
            "rival": "Je regel vraagt alleen 10 na een prijs van 10 bij de concurrent. Na een ronde met beide winkels "
                     "op de kostprijs blijft de regel op de kostprijs, en één verlaging begint een eindeloze "
                     "prijsoorlog. Wat moet de regel vragen na een ronde met gelijke prijzen?",
            "high": "Je regel vraagt alleen 10 na een ronde met beide winkels op 10, en blijft na één ronde straf op "
                    "de kostprijs. Wat moet de regel vragen na een ronde met gelijke prijzen, zoals 4 en 4?",
            "off": "Een paar vakjes wijken af van de course. Vraagt je regel de hoge prijs als beide prijzen gelijk "
                   "waren, en anders de kostprijs?",
            "elsewhere": "Goed bij deze prijzen, maar niet bij elk geval van de check. Vergelijkt je regel beide "
                         "prijzen, wat de prijzen ook zijn?",
            "axis_x": "laatste prijs van de concurrent",
            "axis_y": "jouw laatste prijs",
            "count": "{n} van de 49 vakjes goed",
        },
        "play": {
            "title": "Jouw play, twee spellen van acht rondes",
            "intro": "Twee spellen met de regels van de course, gespeeld door jouw `play`: beide winkels straffen, met "
                     "winkel A vanaf 9, en beide winkels verlagen steeds, vanaf 10 en 7. Voor elke ronde de prijzen van "
                     "winkel A en winkel B, blauw bij de prijs van de course en paars bij een andere.",
            "none": "Nog geen afbeelding: zodra je functie voor beide spellen een lijst met paren prijzen geeft, "
                    "verschijnt de afbeelding hier.",
            "right": "Goed: in het eerste spel één ronde op de kostprijs en daarna weer de hoge prijs; in het tweede "
                     "prijzen met sprongen omlaag en omhoog. Welk spel levert de winkels meer op?",
            "swap": "Het eerste spel klopt, het tweede wijkt af: winkel B krijgt de prijs van de concurrent eerst, "
                    "alsof het de eigen prijs is. Bij `C.punish` maakt dat niets uit: `C.punish` vraagt alleen of "
                    "beide prijzen gelijk zijn. In welke volgorde krijgt een regel de twee prijzen?",
            "early": "Winkel B ziet de nieuwe prijs van winkel A, uit dezelfde ronde, in plaats van de prijs van de "
                     "vorige ronde. Hoe krijgen beide namen tegelijk een nieuwe waarde?",
            "more": "Je spellen hebben één ronde te veel. Wanneer moet de while-loop stoppen?",
            "off": "Een paar prijzen wijken af van de course. Kiest elke winkel een prijs uit beide prijzen van de "
                   "vorige ronde, met de eigen prijs eerst?",
            "elsewhere": "Goed bij deze spellen, maar niet bij elk geval van de check. Speelt winkel B met de eigen "
                         "regel, en stopt de loop na `rounds` rondes?",
            "round": "ronde",
            "games": ("Beide straffen, en A begint bij 9", "Beide verlagen steeds, vanaf 10 en 7"),
            "count": "{n} van de 32 prijzen goed",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _same_values(a, b) -> bool:
    """The same value, the way the check compares: 9 and 9.0 are the same, and so are two lists of the same pairs."""
    return check.same_value(a, b)


def _shown(v):
    """{got} and {want} in a message, with their own backticks, as Python writes the value."""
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


def _num(v) -> str:
    """A price of the learner's in a small cell: a whole number as it is, anything else cut short."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return _cut(str(v), 4)
    if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
        return "nan" if math.isnan(v) else "inf"
    return str(int(v)) if v == int(v) else _cut(f"{v:.2f}".rstrip("0"), 4)


def _price(v) -> float | None:
    """A value of the learner's as a float, or None when it is not one number."""
    if isinstance(v, bool) or not isinstance(v, (int, float)) or isinstance(v, float) and math.isnan(v):
        return None
    return float(v)


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture."""
    names = dict(_RULES)
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


_RIVAL_PRICES = list(range(COST, HIGH + 1))   # undercut: the rival's prices of the picture, with mine at HIGH
_UX0, _UX1, _UY0, _UROW = 74.0, 290.0, 30.0, 10.0   # undercut: the columns, the top (price 11), euros apart


def _ux(theirs: int) -> float:
    return _UX0 + (theirs - COST) / (HIGH - COST) * (_UX1 - _UX0)


def _uy(price: float) -> float:
    price = max(COST - 2, min(price, HIGH + 1))
    return _UY0 + (HIGH + 1 - price) * _UROW


def undercut_picture(seen) -> str:
    """For each price of the rival from the cost to HIGH, with the shop's own price at HIGH, the price the rule asks
    next: a ring for the course's undercut, a dot for the learner's, the cost as a dashed line, and the learner's prices
    in a row of cells."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["undercut"]
    fn = _fn(seen)
    got = _call(lambda: [fn(HIGH, t) for t in _RIVAL_PRICES]) if fn else None
    mine = [_price(v) for v in got] if type(got) is list else None
    if mine is None or any(v is None for v in mine):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    bottom = _uy(COST - 2)
    parts = [_t(_UX0 - 12, _UY0 - 10, w["axis_y"], 8, 700, ink3)]
    for p in range(COST - 2, HIGH + 2):
        parts.append(_line(_UX0 - 6, _uy(p), _UX1 + 6, _uy(p), ink3, 0.8 if p == COST else 0.3,
                           "3 2" if p == COST else ""))
        if p % 2 == 0:
            parts.append(_t(_UX0 - 12, _uy(p) + 3, str(p), 8, 500, ink2, "end"))
    parts.append(_t(_UX1 + 8, _uy(COST) + 3, w["cost"], 8, 500, ink3))
    right_, alt_rows = 0, []
    for theirs, v in zip(_RIVAL_PRICES, mine):
        x, c = _ux(theirs), undercut(HIGH, theirs)
        good = _same_values(v, c)
        right_ += good
        parts += [f'<circle cx="{x:.1f}" cy="{_uy(c):.1f}" r="4.2" style="fill:none;stroke:{ink3};'
                  f'stroke-width:1"></circle>',
                  f'<circle cx="{x:.1f}" cy="{_uy(v):.1f}" r="2.5" style="fill:{pred if good else loss}"></circle>',
                  _t(x, bottom + 12, str(theirs), 8, 500, ink2, "middle")]
        parts += _number_cell(x - 11, bottom + 32, _num(v), good, 22.0)
        alt_rows.append(f"{theirs}: {_num(v)}")
    parts += [_t((_UX0 + _UX1) / 2, bottom + 24, w["axis_x"], 8, 700, ink3, "middle"),
              _t(8, bottom + 40.5, w["row"], 8, 700, ink2)]
    off = right_ < len(_RIVAL_PRICES)
    height = _foot(w, parts, bottom + 52, right_, off, [])
    if off:
        key = _pick(mine, {name: [_variant(code, "undercut")(HIGH, t) for t in _RIVAL_PRICES]
                           for name, code in (("own", _UC_OWN), ("match", _UC_MATCH), ("up", _UC_UP),
                                              ("below", _UC_BELOW), ("min", _UC_MIN))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, undercut):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("undercut", lang, parts, height, off, alt_rows, note_)


_PRICES = list(range(COST, HIGH + 1))
_PX0, _PY0, _PW, _PH = 82.0, 46.0, 32.0, 16.0   # punish: where the grid starts, and the size of a cell


def punish_picture(seen) -> str:
    """A grid of the shop's own last price (rows) against the rival's (columns), each from the cost to HIGH: in each
    cell the price the learner's rule asks next, blue where it is the course's and purple where not, and the cells
    where the course asks HIGH shaded."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["punish"]
    fn = _fn(seen)
    got = _call(lambda: [[fn(m, t) for t in _PRICES] for m in _PRICES]) if fn else None
    if type(got) is not list or any(_price(v) is None for row in got for v in row):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    bottom = _PY0 + _PH * len(_PRICES)
    parts = [_t(_PX0 + _PW * len(_PRICES) / 2, _PY0 - 22, w["axis_x"], 8, 700, ink3, "middle"),
             _t(8, _PY0 - 10, w["axis_y"], 8, 700, ink3)]
    right_, alt_rows, flat = 0, [], []
    for j, t in enumerate(_PRICES):
        parts.append(_t(_PX0 + j * _PW + _PW / 2, _PY0 - 6, str(t), 8, 500, ink2, "middle"))
    for i, m in enumerate(_PRICES):
        y = _PY0 + i * _PH
        parts.append(_t(_PX0 - 10, y + _PH / 2 + 3, str(m), 8, 500, ink2, "end"))
        row = []
        for j, t in enumerate(_PRICES):
            x = _PX0 + j * _PW
            v, c = got[i][j], punish(m, t)
            good = _same_values(v, c)
            right_ += good
            if c == HIGH:
                parts.append(_rect(x + 1, y + 1, _PW - 2, _PH - 2, "var(--ea-inset)", "none", rx=2))
            parts += _number_cell(x + 5, y + 2.5, _num(v), good, _PW - 10)
            row.append(_num(v))
            flat.append(v)
        alt_rows.append(f"{m}: " + " ".join(row))
    n = len(_PRICES) ** 2
    off = right_ < n
    height = _foot(w, parts, bottom + 10, right_, off, [])
    if off:
        key = _pick(flat, {name: [_variant(code, "punish")(m, t) for m in _PRICES for t in _PRICES]
                           for name, code in (("flip", _PN_FLIP), ("cheaper", _PN_CHEAPER), ("rival", _PN_RIVAL),
                                              ("high", _pn("mine == theirs == HIGH")))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, punish):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("punish", lang, parts, height, off, alt_rows, note_)


_GAMES = [(punish, punish, HIGH - 1, HIGH, ROUNDS), (undercut, undercut, HIGH, HIGH - 3, ROUNDS)]
_TX0, _TW = 74.0, 30.0   # play: where the first round starts, and the width of a round


def _pairs(v) -> list | None:
    """The learner's game as a list of pairs of prices, or None when it is not one."""
    if type(v) not in (list, tuple):
        return None
    out = []
    for pair in v:
        if type(pair) not in (list, tuple) or len(pair) != 2:
            return None
        out.append(tuple(pair))
    return out


def play_picture(seen) -> str:
    """Two games of eight rounds with the course's rules, played by the learner's play: for each round the prices of
    shop A and shop B in cells, blue where they are the course's and purple where not."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["play"]
    fn = _fn(seen)
    got = _call(lambda: [fn(*[copy.deepcopy(a) for a in game]) for game in _GAMES]) if fn else None
    games = [_pairs(g) for g in got] if type(got) is list else None
    if games is None or any(g is None for g in games):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(_TX0 - 12, 34, w["round"], 8, 700, ink3, "end")]
    for k in range(ROUNDS):
        parts.append(_t(_TX0 + k * _TW + _TW / 2, 34, str(k + 1), 8, 500, ink2, "middle"))
    right_, alt_rows, y, longer = 0, [], 46.0, False
    for g, (game, mine) in enumerate(zip(_GAMES, games)):
        want = play(*[copy.deepcopy(a) for a in game])
        parts.append(_t(8, y + 8, w["games"][g], 8.5, 700, ink))
        y += 14
        longer = longer or len(mine) > len(want)
        for s, shop in enumerate(("A", "B")):
            parts.append(_t(_TX0 - 12, y + 8.5, shop, 8.5, 700, ink2, "end"))
            row = []
            for k in range(ROUNDS):
                x = _TX0 + k * _TW
                if k < len(mine):
                    good = _same_values(mine[k][s], want[k][s])
                    right_ += good
                    parts += _number_cell(x + 4, y, _num(mine[k][s]), good, _TW - 8)
                    row.append(_num(mine[k][s]))
                else:
                    parts.append(_t(x + _TW / 2, y + 8.5, "-", 8, 500, ink3, "middle"))
            alt_rows.append(f"{w['games'][g]}, {shop}: " + " ".join(row))
            y += 15
        y += 6
    n = 2 * ROUNDS * len(_GAMES)
    off = right_ < n or longer
    height = _foot(w, parts, y + 2, right_, off, [])
    if off:
        key = _pick(games, {name: [_variant(code, "play")(*[copy.deepcopy(a) for a in game]) for game in _GAMES]
                            for name, code in (("swap", _PL_SWAP), ("early", _PL_EARLY), ("more", _PL_MORE))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, play):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("play", lang, parts, height, off, alt_rows, note_)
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
_RULES = {"COST": COST, "HIGH": HIGH}   # the names the boxes of the rules may use
_UNDERCUT = Named(undercut, "C.undercut")
_PUNISH = Named(punish, "C.punish")


def _uc(fill: str) -> str:
    return f"def undercut(mine, theirs):\n    return max({fill}, COST)\n"


_UC_START = _uc("...")
_UC = _uc("theirs - 1")
_UC_OWN = _uc("mine - 1")         # one below its own price, whatever the rival asks
_UC_MATCH = _uc("theirs")         # the rival's price itself: the buyers split
_UC_UP = _uc("theirs + 1")        # one above the rival: no buyers at all
_UC_BELOW = "def undercut(mine, theirs):\n    return theirs - 1\n"   # without max: below the cost
_UC_MIN = "def undercut(mine, theirs):\n    return min(theirs - 1, COST)\n"   # min: never above the cost


def _pn(fill: str) -> str:
    return f"def punish(mine, theirs):\n    if {fill}:\n        return HIGH\n    return COST\n"


_PN_START = _pn("...")
_PN = _pn("mine == theirs")
_PN_FLIP = _pn("mine != theirs")      # the cost when the prices are equal, the high price after a cut
_PN_CHEAPER = _pn("theirs >= mine")   # punishes only a cheaper rival: the shops take turns punishing
_PN_RIVAL = _pn("theirs == HIGH")     # back to the high price only after the rival asked it: one cut, war forever
_PN_ASSIGN = _pn("mine = theirs")     # one = gives a value: a SyntaxError


def _pl(fill: str) -> str:
    return ("def play(rule_a, rule_b, a, b, rounds):\n    prices = [(a, b)]\n    while len(prices) < rounds:\n"
            f"        a, b = rule_a(a, b), {fill}\n        prices.append((a, b))\n    return prices\n")


_PL_START = _pl("...")
_PL = _pl("rule_b(b, a)")
_PL_SWAP = _pl("rule_b(a, b)")   # shop B gets the rival's price first, as if it were its own
_PL_SAME = _pl("rule_a(b, a)")   # shop B plays with the rule of shop A
_PL_EARLY = _PL.replace("        a, b = rule_a(a, b), rule_b(b, a)\n",
                        "        a = rule_a(a, b)\n        b = rule_b(b, a)\n")   # B sees the new price of A
_PL_MORE = _PL.replace("len(prices) < rounds", "len(prices) <= rounds")       # one round too many

_UNDERCUT_HIDDEN = [(10, 7), (6, 8), (4, 5), (9, 10), (7, 10), (10, 5), (8, 8), (4, 4), (10, 3)]
_PUNISH_HIDDEN = [(4, 4), (9, 10), (4, 10), (10, 4), (7, 7), (6, 9), (5, 5), (10, 3)]
_PLAY_HIDDEN = [(_UNDERCUT, _UNDERCUT, 10, 7, 5), (_UNDERCUT, _UNDERCUT, 10, 10, 8), (_PUNISH, _UNDERCUT, 10, 10, 5),
                (_PUNISH, _PUNISH, 10, 10, 3), (_PUNISH, _PUNISH, 6, 8, 1), (_UNDERCUT, _PUNISH, 7, 7, 6),
                (_UNDERCUT, _UNDERCUT, 5, 9, 0)]
EXERCISES = {
    "undercut": FunctionBox(
        name="undercut",
        function="undercut",
        start=_UC_START,
        solution=_UC,
        names=_RULES,
        visible=[(10, 10), (10, 4)],
        hidden=_UNDERCUT_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=undercut_picture,
        mistakes=[
            Mistake("own", wrong=_UC_OWN,
                    en="`{call}` gives {got}, and it should give {want}: `mine - 1` cuts your own price, whatever the "
                       "rival asks. Whose price should the rule undercut?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `mine - 1` verlaagt de eigen prijs, los van de "
                       "prijs van de concurrent. Onder welke prijs moet de regel gaan zitten?"),
            Mistake("match", wrong=_UC_MATCH,
                    en="`{call}` gives {got}, and it should give {want}: your rule asks the rival's price itself, and "
                       "at the same price the buyers split. Which price wins all of them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regel vraagt precies de prijs van de "
                       "concurrent, en bij dezelfde prijs delen de winkels de kopers. Welke prijs wint alle kopers?"),
            Mistake("up", wrong=_UC_UP,
                    en="`{call}` gives {got}, and it should give {want}: one euro above the rival, your shop sells "
                       "nothing. Which way should the price go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één euro boven de concurrent verkoopt je winkel "
                       "niets. Welke kant moet de prijs op?"),
            Mistake("below", wrong=_UC_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: without `max`, your price falls below the "
                       "cost of 4 euros, and each sale loses money. How do you keep the price at `COST` or above?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zonder `max` zakt je prijs onder de kostprijs "
                       "van 4 euro, en kost elke verkoop geld. Hoe houd je de prijs op `COST` of erboven?"),
            Mistake("min", wrong=_UC_MIN,
                    en="`{call}` gives {got}, and it should give {want}: `min` gives the smaller of two numbers, so "
                       "your price is never above the cost. Which function gives the larger?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `min` geeft het kleinste van twee getallen, en "
                       "zo komt je prijs nooit boven de kostprijs. Welke functie geeft het grootste?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the price one euro below `theirs`, the rival's last price.",
                      "nl": "Vervang de `...` door de prijs één euro onder `theirs`, de laatste prijs van de "
                            "concurrent."},
            "arguments": _args_text("mine, theirs", {"en": "the last price of your shop and that of the rival",
                                                     "nl": "de laatste prijs van je winkel en van de concurrent"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your rule ask one euro less than "
                            "`theirs`, and never less than `COST`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt je regel één euro minder dan "
                            "`theirs`, en nooit minder dan `COST`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: below which price of the rival does your rule "
                              "stop following it down?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: onder welke prijs van de concurrent gaat "
                              "je regel niet verder omlaag?"},
        },
    ),
    "punish": FunctionBox(
        name="punish",
        function="punish",
        start=_PN_START,
        solution=_PN,
        names=_RULES,
        visible=[(10, 10), (10, 9)],
        hidden=_PUNISH_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=punish_picture,
        mistakes=[
            Mistake("assign", syntax=r"^\s*if [^=\n]*[^=!<>\n]=[^=\n]*:",
                    en="On the line `{line}`, one `=` gives a name a value; it cannot compare. How do you ask whether "
                       "two values are equal?",
                    nl="Op de regel `{line}` geeft één `=` een naam een waarde; vergelijken kan het niet. Hoe vraag je "
                       "of twee waarden gelijk zijn?"),
            Mistake("flip", wrong=_PN_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your rule asks the cost when both shops asked "
                       "the same price, and the high price after a cut. When should a rule that punishes ask the high "
                       "price?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regel vraagt de kostprijs als beide winkels "
                       "dezelfde prijs vroegen, en de hoge prijs na een verlaging. Wanneer moet een straffende regel "
                       "de hoge prijs vragen?"),
            Mistake("cheaper", wrong=_PN_CHEAPER,
                    en="`{call}` gives {got}, and it should give {want}: your rule punishes only a rival that was "
                       "cheaper, so the shop that cut asks 10 while its rival punishes, and in the next round the roles "
                       "turn. What makes both shops punish in the same round?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regel straft alleen een goedkopere "
                       "concurrent; de winkel met de verlaging vraagt dan 10 terwijl de concurrent straft, en de ronde "
                       "erna draaien de rollen om. Waardoor straffen beide winkels in dezelfde ronde?"),
            Mistake("rival", wrong=_PN_RIVAL,
                    en="`{call}` gives {got}, and it should give {want}: your rule only looks at the rival's price, so "
                       "after a round in which both shops asked the cost, it stays at the cost forever. What should "
                       "the rule ask after a round with equal prices?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regel kijkt alleen naar de prijs van de "
                       "concurrent, en blijft na een ronde met beide winkels op de kostprijs voor altijd op de "
                       "kostprijs. Wat moet de regel vragen na een ronde met gelijke prijzen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is true when both shops asked the same price.",
                      "nl": "Vervang de `...` door een voorwaarde, waar als beide winkels dezelfde prijs vroegen."},
            "arguments": _args_text("mine, theirs", {"en": "the last price of your shop and that of the rival",
                                                     "nl": "de laatste prijs van je winkel en van de concurrent"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your rule ask `HIGH` exactly when "
                            "`mine` and `theirs` are the same, and `COST` when they differ?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt je regel `HIGH` precies als `mine` "
                            "en `theirs` gelijk zijn, en anders `COST`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. What should the rule ask after a round in which both shops asked the cost?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Wat moet de regel vragen na een ronde met beide winkels op de kostprijs?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in how many of the 49 cells does your rule ask "
                              "the high price?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in hoeveel van de 49 vakjes vraagt je "
                              "regel de hoge prijs?"},
        },
    ),
    "play": FunctionBox(
        name="play",
        function="play",
        start=_PL_START,
        solution=_PL,
        visible=[(_PUNISH, _PUNISH, 9, 10, 4), (_UNDERCUT, _PUNISH, 10, 10, 5)],
        hidden=_PLAY_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=play_picture,
        mistakes=[
            Mistake("swap", wrong=_PL_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: shop B gets the rival's price first, as if "
                       "it were its own. Which price should a rule get first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: winkel B krijgt de prijs van de concurrent "
                       "eerst, alsof het de eigen prijs is. Welke prijs moet een regel eerst krijgen?"),
            Mistake("same", wrong=_PL_SAME,
                    en="`{call}` gives {got}, and it should give {want}: shop B plays with the rule of shop A. Which "
                       "name holds the rule of shop B?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: winkel B speelt met de regel van winkel A. "
                       "Welke naam bevat de regel van winkel B?"),
            Mistake("early", wrong=_PL_EARLY,
                    en="`{call}` gives {got}, and it should give {want}: shop B sees the new price of shop A, of the "
                       "same round, and not the price of the round before. How do you give `a` and `b` their new "
                       "values at once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: winkel B ziet de nieuwe prijs van winkel A, uit "
                       "dezelfde ronde, en niet de prijs van de vorige ronde. Hoe geef je `a` en `b` tegelijk een "
                       "nieuwe waarde?"),
            Mistake("more", wrong=_PL_MORE,
                    en="`{call}` gives {got}, and it should give {want}: your list has one pair too many. With `<=`, "
                       "the loop goes on while the list is as long as `rounds`. When should the loop stop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst heeft één paar te veel. Met `<=` gaat "
                       "de loop door terwijl de lijst al even lang is als `rounds`. Wanneer moet de loop stoppen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the price of shop B: its own rule, with its own last price first.",
                      "nl": "Vervang de `...` door de prijs van winkel B: de eigen regel, met de eigen laatste prijs "
                            "eerst."},
            "arguments": _args_text("rule_a, rule_b, a, b, rounds", {"en": "two rules, two prices and a number of "
                                                                           "rounds",
                                                                     "nl": "twee regels, twee prijzen en een aantal "
                                                                           "rondes"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does shop B ask the price of its own "
                            "rule, from its own last price and that of shop A?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt winkel B de prijs van de eigen "
                            "regel, uit de eigen laatste prijs en de laatste prijs van winkel A?"},
            "slow": {"en": "Your function is still not done after a few seconds. Does each round add a pair to "
                           "`prices`, so that `while len(prices) < rounds:` ends?",
                     "nl": "Je functie is na een paar seconden nog niet klaar. Voegt elke ronde een paar toe aan "
                           "`prices`, zodat `while len(prices) < rounds:` stopt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many rounds does the punishment last in "
                              "the first game?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel rondes duurt de straf in het "
                              "eerste spel?"},
        },
    ),
}

REQUIRED = ["undercut", "punish", "play", "recall"]

_PN_HIGH = _pn("mine == theirs == HIGH")   # almost: right for the cases shown first, but no way back after a war
CASES = [
    ("undercut", _UC_START, "empty", None),
    ("undercut", "", "empty", None),
    ("undercut", _UC, "correct", None),
    ("undercut", _uc("theirs + (-1)"), "correct", None),
    ("undercut", "def undercut(mine, theirs):\n    if theirs - 1 < COST:\n        return COST\n    return theirs - 1\n",
     "correct", None),
    ("undercut", _UC_OWN, "wrong", "own"),
    ("undercut", _UC_MATCH, "wrong", "match"),
    ("undercut", _UC_UP, "wrong", "up"),
    ("undercut", _UC_BELOW, "wrong", "below"),
    ("undercut", _UC_MIN, "wrong", "min"),
    ("undercut", _uc("theirs - 2"), "wrong", None),
    ("undercut", _uc("theirs - "), "error", None),
    ("undercut", _UC.replace("def undercut(mine, theirs):", "def undercut(theirs):"), "error", "arguments"),
    ("undercut", _UC.replace("    return max(theirs - 1, COST)\n", "    answer = max(theirs - 1, COST)\n"), "wrong",
     "no-return"),
    ("undercut", _UC.replace("    return max(theirs - 1, COST)\n", "    print(max(theirs - 1, COST))\n"), "wrong",
     "prints"),
    ("undercut", _UC + "    more = ...\n", "wrong", "dots-left"),
    ("undercut", "x = 1\n", "wrong", "no-function"),
    ("punish", _PN_START, "empty", None),
    ("punish", "", "empty", None),
    ("punish", _PN, "correct", None),
    ("punish", _pn("theirs == mine"), "correct", None),
    ("punish", "def punish(mine, theirs):\n    if mine != theirs:\n        return COST\n    return HIGH\n", "correct",
     None),
    ("punish", _PN_HIGH, "almost", None),
    ("punish", _PN_FLIP, "wrong", "flip"),
    ("punish", _PN_CHEAPER, "wrong", "cheaper"),
    ("punish", _PN_RIVAL, "wrong", "rival"),
    ("punish", _PN_ASSIGN, "error", "assign"),
    ("punish", _pn("mine > theirs"), "wrong", None),
    ("punish", _pn("mine == "), "error", None),
    ("punish", _PN.replace("def punish(mine, theirs):", "def punish(mine):"), "error", "arguments"),
    ("punish", _PN.replace("    return COST\n", "    answer = COST\n"), "wrong", "unreached"),
    ("punish", _PN.replace("    return COST\n", "    print(COST)\n"), "wrong", "prints"),
    ("punish", _PN + "    more = ...\n", "wrong", "dots-left"),
    ("punish", "x = 1\n", "wrong", "no-function"),
    ("play", _PL_START, "empty", None),
    ("play", "", "empty", None),
    ("play", _PL, "correct", None),
    ("play", _PL.replace("        a, b = rule_a(a, b), rule_b(b, a)\n",
                         "        new_a = rule_a(a, b)\n        new_b = rule_b(b, a)\n        a = new_a\n"
                         "        b = new_b\n"), "correct", None),
    ("play", _PL_SWAP, "wrong", "swap"),
    ("play", _PL_SAME, "wrong", "same"),
    ("play", _PL_EARLY, "wrong", "early"),
    ("play", _PL_MORE, "wrong", "more"),
    ("play", _pl("rule_b(a, a)"), "wrong", None),
    ("play", _pl("rule_b(b, a"), "error", None),
    ("play", _PL.replace("        prices.append((a, b))\n", ""), "slow", None),
    ("play", _PL.replace("def play(rule_a, rule_b, a, b, rounds):", "def play(rule_a, rule_b, a, b):"), "error",
     "arguments"),
    ("play", _PL.replace("    return prices\n", "    answer = prices\n"), "wrong", "no-return"),
    ("play", _PL.replace("    return prices\n", "    print(prices)\n"), "wrong", "prints"),
    ("play", _PL + "    more = ...\n", "wrong", "dots-left"),
    ("play", "x = 1\n", "wrong", "no-function"),
]
