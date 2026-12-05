# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson prob-dutch-book: tickets that pay 1 euro when something happens, bought and sold at the
learner's own prices; expected_gain, buy_all and fix, the functions the learner writes, and their pictures.

A price is a degree of belief: the price at which a ticket's expected gain is 0. Prices for outcomes of which exactly
one happens must add up to 1, or a bookmaker can buy or sell every ticket and win whatever happens: a Dutch book. The
argument goes back to Ramsey, "Truth and Probability" (written 1926, published 1931), and de Finetti (1930s). The
code and the pictures are the course's own."""
import ast
import contextlib
import copy
import html
import io
import math

from everything_ai import chart, check, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the prices --------------------------------------------------------------------------------------------------------

PRICES = {"rain": 0.6, "dry": 0.5}                    # the lesson's beliefs: together 1.10
THREE = {"sun": 0.5, "clouds": 0.3, "rain": 0.35}     # three outcomes: together 1.15
LOW = {"rain": 0.3, "dry": 0.5}                       # together 0.80
FAIR = {"rain": 0.4, "dry": 0.6}                      # together 1: no Dutch book
SETS = (("prices", PRICES), ("three", THREE), ("low", LOW), ("fair", FAIR))
BELIEFS = (0.6, 0.3)                                  # the two beliefs of the picture of exercise 1
STEPS = tuple(round(i * 0.05, 2) for i in range(21))  # the prices of that picture, from 0 to 1
SLIDER = (0.0, 1.0, 0.05)                             # the two sliders of the block where the learner sets prices


def total(prices: dict) -> float:
    out = 0
    for event in prices:
        out = out + prices[event]
    return out


def expected_gain(belief, price):
    """The course's solution of exercise 1: what a ticket bought at `price` gains on average, for a belief `belief`."""
    win = 1 - price
    lose = 0 - price
    return belief * win + (1 - belief) * lose


def buy_all(prices, outcome):
    """The course's solution of exercise 2: what you gain when you buy every ticket at your prices and `outcome`
    happens."""
    gain = 0
    for event in prices:
        gain = gain - prices[event]
        if event == outcome:
            gain = gain + 1
    return gain


def fix(prices):
    """The course's solution of exercise 3: every price divided by the total, so that the prices add up to 1."""
    t = total(prices)
    fixed = {}
    for event in prices:
        fixed[event] = prices[event] / t
    return fixed


def bookmaker(prices: dict) -> tuple:
    """What a bookmaker does with these prices, and what it wins whatever happens."""
    t = total(prices)
    if t > 1 + 1e-9:
        return "sell", t - 1
    if t < 1 - 1e-9:
        return "buy", 1 - t
    return "none", 0.0


# --- words and drawing -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def number(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text: a decimal comma in Dutch, and a real minus sign."""
    out = f"{x + 0.0:.{digits}f}".replace("-", "−")
    out = "0.00" if out in ("−0.00",) else out
    return out.replace(".", ",") if lang == "nl" else out


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


WORDS = {
    "en": {"rain": "rain", "dry": "dry", "sun": "sun", "clouds": "clouds", "euro": "euro", "price": "price (euro)",
           "gain": "expected gain (euro)", "rains": "it rains", "stays_dry": "it stays dry"},
    "nl": {"rain": "regen", "dry": "droog", "sun": "zon", "clouds": "wolken", "euro": "euro", "price": "prijs (euro)",
           "gain": "verwachte winst (euro)", "rains": "het regent", "stays_dry": "het blijft droog"},
}

IDEA_TEXT = {
    "en": {"title": "Two tickets at your own prices",
           "alt": "For each outcome, it rains and it stays dry: an open bar down to −1.10 for what you paid, a gray bar up to 1 for what the ticket of that outcome pays, and a purple bar down to −0.10 for what is left.",
           "note": "Open: the 1.10 euro you paid for both tickets. Gray: the 1 euro that the ticket of what happened pays. Purple: what is left, −0.10 euro, whatever the weather."},
    "nl": {"title": "Twee loten tegen je eigen prijzen",
           "alt": "Voor elke uitkomst, het regent en het blijft droog: een open staaf omlaag tot −1,10 voor wat je betaalde, een grijze staaf omhoog tot 1 voor wat het lot van deze uitkomst uitbetaalt, en een paarse staaf omlaag tot −0,10 voor wat er overblijft.",
           "note": "Open: de 1,10 euro voor beide loten. Grijs: de 1 euro van het lot van wat er gebeurde. Paars: wat er overblijft, −0,10 euro, wat het weer ook doet."},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    w, t = WORDS[lang], IDEA_TEXT[lang]
    paid = total(PRICES)
    p = chart.Panel((0.4, 2.6), (-1.3, 1.2), ylabel=w["euro"], xticks=[1, 2], xtick_labels=[w["rains"], w["stays_dry"]],
                    yticks=[-1, 0, 1])
    p.line([0.4, 2.6], [0, 0], "ink-3", 1.2)
    for x in (1, 2):
        p.rect(x - 0.33, -paid, x - 0.11, 0, "ink-3")
        p.rect(x - 0.11, 0, x + 0.11, 1, "data", solid=True)
        p.rect(x + 0.11, 1 - paid, x + 0.33, 0, "loss", solid=True)
    return yours.figure(t["title"], _svg([p], t["alt"], lang) + _note(t["note"]), alt=t["title"])


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds: float = PICTURE_SECONDS):
    """make() within a time limit, with what it prints thrown away; _SLOW when the time runs out, _STOPPED when it
    stops with an error."""
    from everything_ai.check import Timeout, with_time_limit
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return with_time_limit(make, max(seconds, 0.05))
    except Timeout:
        return _SLOW
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


def _finite(v) -> float | None:
    """v as a finite float, or None."""
    if isinstance(v, bool):
        return None
    try:
        x = float(v)
    except Exception:   # noqa: BLE001
        return None
    return x if math.isfinite(x) else None


def _prices_of(v, keys) -> dict | None:
    """v as a dict with these keys and finite numbers, or None."""
    if not isinstance(v, dict) or list(v) != list(keys):
        return None
    out = {k: _finite(v[k]) for k in keys}
    return None if None in out.values() else out


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "expected_gain": {"title": "Your expected_gain at every price",
                          "alt": "Two lines: the expected gain of a ticket at every price from 0 to 1, as your expected_gain works it out, solid for a belief of 0.6 and dashed for 0.3, with a dashed line at 0.",
                          "head": "Your `expected_gain` at every price from 0 to 1 euro: solid for a belief of 0.6, dashed for 0.3. Above the zero line you would buy the ticket; below it you would sell.",
                          "say": "With a belief of 0.6, the line crosses 0 at the price {a}; with a belief of 0.3, at {b}.",
                          "none": "Your `expected_gain` stops with an error, takes too long or gives no number at these prices: there is nothing to draw yet."},
        "buy_all": {"title": "Your buy_all for four sets of prices",
                    "alt": "Bars in four groups, one group per set of prices: for every outcome, what you gain when you buy every ticket and that outcome happens, as your buy_all works it out, with the total of the prices above each group.",
                    "head": "Four sets of prices, with their total above them. Each bar is your `buy_all` for one outcome: what you gain when you buy every ticket and that outcome happens.",
                    "same": "Within each group, every outcome gives the same gain. The total decides, not the weather: {a}, {b}, {c} and {d}.",
                    "differ": "Within a group your outcomes differ, but you pay for every ticket and exactly one of them pays 1 euro. Can the weather change what you gain?",
                    "none": "Your `buy_all` stops with an error, takes too long or gives no number for these prices: there is nothing to draw yet."},
        "fix": {"title": "Your fix of two sets of prices",
                "alt": "For every outcome of two sets of prices, an open bar for the price before and a filled blue bar for the price your fix makes of it, with the totals before and after above each group.",
                "head": "Open: your prices before; blue: what your `fix` makes of them. Above each group, the total before and after.",
                "say": "The totals become {a} and {b}.",
                "safe": "No bookmaker can win from you for sure with these prices.",
                "none": "Your `fix` stops with an error, takes too long or gives no dict with a number for every outcome: there is nothing to draw yet."},
    },
    "nl": {
        "expected_gain": {"title": "Je expected_gain bij elke prijs",
                          "alt": "Twee lijnen: de verwachte winst van een lot bij elke prijs van 0 tot 1, berekend met je expected_gain, doorgetrokken voor een geloof van 0,6 en gestreept voor 0,3, met een gestreepte lijn bij 0.",
                          "head": "Je `expected_gain` bij elke prijs van 0 tot 1 euro: doorgetrokken voor een geloof van 0,6, gestreept voor 0,3. Boven de nullijn zou je het lot kopen; eronder zou je het verkopen.",
                          "say": "Bij een geloof van 0,6 snijdt de lijn de 0 bij de prijs {a}; bij een geloof van 0,3 bij {b}.",
                          "none": "Je `expected_gain` stopt met een fout, duurt te lang of geeft bij deze prijzen geen getal: er valt nog niets te tekenen."},
        "buy_all": {"title": "Je buy_all voor vier rijen prijzen",
                    "alt": "Staven in vier groepen, één groep per rij prijzen: voor elke uitkomst wat je wint als je elk lot koopt en deze uitkomst gebeurt, zoals je buy_all dat uitrekent, met het totaal van de prijzen boven elke groep.",
                    "head": "Vier rijen prijzen, met het totaal erboven. Elke staaf is je `buy_all` voor één uitkomst: wat je wint als je elk lot koopt en deze uitkomst gebeurt.",
                    "same": "Binnen elke groep geeft elke uitkomst dezelfde winst. Het totaal beslist, niet het weer: {a}, {b}, {c} en {d}.",
                    "differ": "Binnen een groep verschillen je uitkomsten, maar je betaalt voor elk lot en precies één lot betaalt 1 euro uit. Kan het weer veranderen wat je wint?",
                    "none": "Je `buy_all` stopt met een fout, duurt te lang of geeft voor deze prijzen geen getal: er valt nog niets te tekenen."},
        "fix": {"title": "Je fix van twee rijen prijzen",
                "alt": "Voor elke uitkomst van twee rijen prijzen een open staaf voor de oude prijs en een gevulde blauwe staaf voor de prijs gemaakt door je fix, met het oude en het nieuwe totaal boven elke groep.",
                "head": "Open: je oude prijzen; blauw: wat je `fix` ervan maakt. Boven elke groep het oude en het nieuwe totaal.",
                "say": "De totalen worden {a} en {b}.",
                "safe": "Met deze prijzen kan geen bookmaker zeker van je winnen.",
                "none": "Je `fix` stopt met een fout, duurt te lang of geeft geen dict met een getal voor elke uitkomst: er valt nog niets te tekenen."},
    },
}


def expected_gain_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = PICTURE_TEXT[lang]["expected_gain"], WORDS[lang]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    got = _call(lambda: [[_finite(fn(b, s)) for s in STEPS] for b in BELIEFS])
    if not isinstance(got, list) or any(v is None for row in got for v in row):
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    p = chart.Panel((0, 1), (-1, 1), xlabel=words["price"], ylabel=words["gain"], xticks=[0, 0.2, 0.4, 0.6, 0.8, 1],
                    yticks=[-1, -0.5, 0, 0.5, 1])
    p.line([0, 1], [0, 0], "ink-3", 1.2, dashed=True)
    crossings = []
    for row, dashed in zip(got, (False, True)):
        p.line(STEPS, [min(max(v, -1.0), 1.0) for v in row], "pred", 2.2, dashed=dashed)
        i = min(range(len(STEPS)), key=lambda k: abs(row[k]))
        crossings.append(STEPS[i])
        if abs(row[i]) <= 1:
            p.points([STEPS[i]], [row[i]], "pred", r=4.6, hollow=dashed)
    say = w["say"].format(a=number(crossings[0], lang), b=number(crossings[1], lang))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def _gains(fn) -> list | None:
    """For every set of prices, the learner's buy_all for each of its outcomes, or None."""
    out = []
    for _, prices in SETS:
        row = [_finite(fn(dict(prices), outcome)) for outcome in prices]
        if None in row:
            return None
        out.append(row)
    return out


def buy_all_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = PICTURE_TEXT[lang]["buy_all"], WORDS[lang]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    got = _call(lambda: _gains(fn))
    if not isinstance(got, list):
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    xs, labels, x = [], [], 1
    p = chart.Panel((0.3, 12.7), (-0.32, 0.32), ylabel=words["euro"], yticks=[-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3])
    p.line([0.3, 12.7], [0, 0], "ink-3", 1.2)
    for (_, prices), row in zip(SETS, got):
        start = x
        for outcome, g in zip(prices, row):
            g = min(max(g, -0.3), 0.3)
            if abs(g) > 1e-9:
                p.rect(x - 0.36, min(g, 0), x + 0.36, max(g, 0), "loss" if g < 0 else "ink-2", solid=True)
            xs.append(x)
            labels.append(words[outcome])
            x += 1
        p.text((start + x - 1) / 2, 0.27, number(total(prices), lang), "ink-2")
        x += 1
    p.xticks, p.xtick_labels = xs, labels
    if all(max(row) - min(row) < 1e-6 for row in got):
        say = w["same"].format(**{k: number(row[0], lang) for k, row in zip("abcd", got)})
        note = _note(say)
    else:
        note = _note(w["differ"])
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + note, alt=w["title"])


def fix_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = PICTURE_TEXT[lang]["fix"], WORDS[lang]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    sets = (PRICES, THREE)
    got = _call(lambda: [_prices_of(fn(dict(prices)), list(prices)) for prices in sets])
    if not isinstance(got, list) or None in got:
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    p = chart.Panel((0.3, 6.7), (0, 1.0), ylabel=words["euro"], yticks=[0, 0.5, 1])
    xs, labels, x = [], [], 1
    for prices, fixed in zip(sets, got):
        start = x
        for outcome in prices:
            p.rect(x - 0.34, 0, x - 0.02, min(prices[outcome], 0.9), "ink-3")
            v = min(max(fixed[outcome], 0.0), 0.9)
            if v > 0:
                p.rect(x + 0.02, 0, x + 0.34, v, "pred", solid=True)
            xs.append(x)
            labels.append(words[outcome])
            x += 1
        p.text((start + x - 1) / 2, 0.95, f"{number(total(prices), lang)} → {number(total(fixed), lang)}", "ink-2")
        x += 1
    p.xticks, p.xtick_labels = xs, labels
    totals = [total(f) for f in got]
    say = w["say"].format(a=number(totals[0], lang), b=number(totals[1], lang))
    if all(abs(t - 1) < 1e-6 for t in totals) and all(v >= 0 for f in got for v in f.values()):
        say += " " + w["safe"]
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


# --- the block where the learner sets prices ---------------------------------------------------------------------------

_LEARNER: dict = {}


def learner_fn(key: str, text):
    """The learner's function of an exercise, once it passes its check; else None. Kept per text."""
    if text is MISSING or not isinstance(text, str):
        return None
    if (key, text) not in _LEARNER:
        ex = EXERCISES[key]
        fn = None
        if ex.check(text).state == "correct":
            fn = check.run_code(text, dict(ex.names)).names.get(ex.function)
        if len(_LEARNER) > 32:
            _LEARNER.clear()
        _LEARNER[(key, text)] = fn if callable(fn) else None
    return _LEARNER[(key, text)]


def _slider_value(v, default: float) -> float:
    """A slider's value as a price from 0 to 1 on the slider's steps; the default for anything else."""
    x = _finite(v)
    if x is None:
        return default
    return round(min(max(x, 0.0), 1.0) / SLIDER[2]) * SLIDER[2]


EXPLORE_TEXT = {
    "en": {"title": "A bookmaker and your prices",
           "alt": "Two bars, for it rains and it stays dry: what you gain tomorrow after the bookmaker has bought or sold every ticket at your prices.",
           "sell": "Your prices add up to {t}: the bookmaker sells you both tickets and wins {g} euro, whatever the weather.",
           "buy": "Your prices add up to {t}: the bookmaker buys both tickets from you and wins {g} euro, whatever the weather.",
           "none": "Your prices add up to 1: no bets at your prices win from you whatever the weather.",
           "fixed": "Your `fix` makes of them: rain {r}, dry {d}.",
           "course": "Drawn with the course's `buy_all`; once your `buy_all` passes its check, the picture uses yours, and once your `fix` passes, it fixes your prices too.",
           "yours": "Drawn with your `buy_all`."},
    "nl": {"title": "Een bookmaker en je prijzen",
           "alt": "Twee staven, voor het regent en het blijft droog: wat je morgen wint nadat de bookmaker elk lot tegen je prijzen heeft gekocht of verkocht.",
           "sell": "Je prijzen tellen op tot {t}: de bookmaker verkoopt je beide loten en wint {g} euro, wat het weer ook doet.",
           "buy": "Je prijzen tellen op tot {t}: de bookmaker koopt beide loten van je en wint {g} euro, wat het weer ook doet.",
           "none": "Je prijzen tellen op tot 1: geen enkele combinatie van weddenschappen tegen je prijzen wint van je, wat het weer ook doet.",
           "fixed": "Je `fix` maakt ervan: regen {r}, droog {d}.",
           "course": "Getekend met de `buy_all` van de course. Komt je `buy_all` door de check, dan gebruikt de afbeelding je eigen functie, en komt je `fix` erdoor, dan verbetert de afbeelding ook je prijzen.",
           "yours": "Getekend met je `buy_all`."},
}


def explore_html(rain, dry, lang: str, buy_fn=None, fix_fn=None) -> str:
    """The bookmaker against the prices `rain` and `dry`: what it does, and what the learner gains for each outcome,
    with the learner's buy_all and fix where they pass their checks and work."""
    lang = _lang(lang)
    w, words = EXPLORE_TEXT[lang], WORDS[lang]
    prices = {"rain": _slider_value(rain, PRICES["rain"]), "dry": _slider_value(dry, PRICES["dry"])}
    gains = None
    if buy_fn is not None:
        got = _call(lambda: [_finite(buy_fn(dict(prices), o)) for o in prices])
        gains = got if isinstance(got, list) and None not in got else None
    mine = gains is not None
    gains = gains or [buy_all(prices, o) for o in prices]
    side, won = bookmaker(prices)
    yours_ = [-abs(g) if side != "none" else 0.0 for g in gains]
    p = chart.Panel((0.4, 2.6), (-1.05, 0.15), ylabel=words["euro"], xticks=[1, 2],
                    xtick_labels=[words["rains"], words["stays_dry"]], yticks=[-1, -0.5, 0])
    p.line([0.4, 2.6], [0, 0], "ink-3", 1.2)
    for x, g in zip((1, 2), yours_):
        if g < -1e-9:
            p.rect(x - 0.3, max(g, -1.0), x + 0.3, 0, "loss", solid=True)
    t = number(total(prices), lang)
    say = w[side].format(t=t, g=number(won, lang)) if side != "none" else w["none"]
    notes = _note(say)
    if fix_fn is not None and side != "none":
        got = _call(lambda: _prices_of(fix_fn(dict(prices)), list(prices)))
        if isinstance(got, dict):
            notes += _note(w["fixed"].format(r=number(got["rain"], lang), d=number(got["dry"], lang)))
    notes += _note(w["yours"] if mine else w["course"])
    return yours.figure(w["title"], _svg([p], w["alt"], lang) + notes, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["expected_gain", "buy_all", "fix", "low", "wind"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


def _value(v) -> str:
    """A value the way code writes it, numbers rounded to six decimals."""
    if isinstance(v, dict):
        return "{" + ", ".join(f"{_value(k)}: {_value(x)}" for k, x in v.items()) + "}"
    if isinstance(v, (list, tuple)):
        inner = ", ".join(_value(x) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, float):
        return repr(round(v, 6) + 0.0)
    return repr(v)


def _show(v):
    out = _value(v)
    return out if len(out) <= 300 else out[:300] + "…"


def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: expected_gain. A belief of 0.6 at the price 0.5, then at its own price, too high, never, always, and
# a low belief at a lower price
GAIN_CASES = [(0.6, 0.5), (0.6, 0.6), (0.6, 0.75), (0.0, 0.2), (1.0, 0.9), (0.25, 0.1)]
_G_START = ("def expected_gain(belief, price):\n    win = 1 - price    # what you gain when it happens\n"
            "    lose = 0 - price   # what you gain when it does not\n    return ...\n")
_G = _G_START.replace("return ...", "return belief * win + (1 - belief) * lose")
_G_SUM = _G_START.replace("return ...", "return win + lose")
_G_WIN = _G_START.replace("return ...", "return belief * win")
_G_SWAP = _G_START.replace("return ...", "return (1 - belief) * win + belief * lose")
_G_HALF = _G_START.replace("return ...", "return belief * win + lose")
_G_MEAN = _G_START.replace("return ...", "return (win + lose) / 2")

# exercise 2: buy_all. The lesson's prices for rain, then dry, three outcomes, prices below 1 and prices that add up to 1
PRICES_V, THREE_V, LOW_V, FAIR_V = (_Val(name, prices) for name, prices in SETS)
BUY_CASES = [(PRICES_V, "rain"), (PRICES_V, "dry"), (THREE_V, "clouds"), (LOW_V, "rain"), (FAIR_V, "dry")]
_B_START = ("def buy_all(prices, outcome):\n    gain = 0\n    for event in prices:\n"
            "        gain = gain - ...      # you pay the price of every ticket\n"
            "        if ...:                # the ticket of what happened pays 1\n"
            "            gain = gain + 1\n    return gain\n")
_B = _B_START.replace("gain - ...", "gain - prices[event]").replace("if ...:", "if event == outcome:")
_B_OTHER = _B.replace("event == outcome", "event != outcome")
_B_FREE = _B.replace("gain - prices[event]", "gain - 0")
_B_ALWAYS = _B.replace("if event == outcome:", "if True:")
_B_PLUS = _B.replace("gain - prices[event]", "gain + prices[event]")
_B_ONLY = _B.replace("gain - prices[event]", "gain - prices[outcome]")

# exercise 3: fix. The lesson's prices, then three outcomes, prices below 1, prices that already add up to 1, and one
# outcome alone
ONE = {"yes": 0.8}
FIX_CASES = [(PRICES_V,), (THREE_V,), (LOW_V,), (FAIR_V,), (_Val("{'yes': 0.8}", ONE),)]
_F_START = ("def fix(prices):\n    total = 0\n    for event in prices:\n        total = total + prices[event]\n"
            "    fixed = {}\n    for event in prices:\n        fixed[event] = ...\n    return fixed\n")
_F = _F_START.replace("fixed[event] = ...", "fixed[event] = prices[event] / total")
_F_MINUS = _F.replace("prices[event] / total", "prices[event] - (total - 1)")
_F_SPLIT = _F.replace("prices[event] / total", "prices[event] - (total - 1) / len(prices)")
_F_TIMES = _F.replace("prices[event] / total", "prices[event] * total")
_F_TOTAL = _F.replace("prices[event] / total", "total")
_F_FLIP = _F.replace("prices[event] / total", "total / prices[event]")

EXERCISES = {
    "expected_gain": FunctionBox(
        name="expected_gain",
        picture=expected_gain_picture,
        function="expected_gain",
        start=_G_START,
        solution=_G,
        show=_show,
        visible=GAIN_CASES[:1],
        hidden=GAIN_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("sum", wrong=_G_SUM,
                    en="`{call}` gives {got}, and it should give {want}: the gain when it happens plus the gain when it does not, as if both happened. An expected value weighs every value with its probability; what is the probability of `win`, and of `lose`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de winst als het gebeurt plus de winst als het niet gebeurt, alsof beide gebeuren. Een verwachtingswaarde weegt elke waarde met de kans erop; wat is de kans op `win`, en op `lose`?"),
            Mistake("win-only", wrong=_G_WIN,
                    en="`{call}` gives {got}, and it should give {want}: only the case where it happens. With probability `1 - belief` it does not happen, and you have paid the price for nothing; where is that case in your sum?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: alleen het geval waarin het gebeurt. Met kans `1 - belief` gebeurt het niet, en betaalde je de prijs voor niets; waar staat dat geval in je som?"),
            Mistake("swapped", wrong=_G_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: the probabilities are swapped. `belief` is the probability that it happens; which of `win` and `lose` goes with it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de kansen zijn verwisseld. `belief` is de kans dat het gebeurt; welke van `win` en `lose` hoort erbij?"),
            Mistake("half", wrong=_G_HALF,
                    en="`{call}` gives {got}, and it should give {want}: `lose` counts in full, as if it always happened. With which probability do you get `lose`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `lose` telt helemaal mee, alsof het altijd gebeurt. Met welke kans krijg je `lose`?"),
            Mistake("mean", wrong=_G_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: the plain mean of `win` and `lose`, as if both had probability 0.5. Which probabilities does `belief` give them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gewone gemiddelde van `win` en `lose`, alsof beide kans 0,5 hebben. Welke kans hoort volgens `belief` bij `win`, en welke bij `lose`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: each gain times its probability, added up.",
                      "nl": "Vervang de `...`: elke winst keer de kans erop, opgeteld."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(belief, price)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(belief, price)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function weigh `win` with `belief`, and `lose` with `1 - belief`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Weegt je functie `win` met `belief`, en `lose` met `1 - belief`?"},
            "almost": {"en": "Right for a belief of 0.6 at 0.50 euro. But `{call}` gives {got}, and it should give {want}. Does your function work for every belief and every price?",
                       "nl": "Goed voor een geloof van 0,6 bij 0,50 euro. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk geloof en elke prijs?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: at 0.50 euro, a ticket you believe in at 0.6 gains 0.10 on average, and at 0.60 it gains 0. In the picture, your line crosses 0 exactly at your belief: that price is fair to you.",
                        "nl": "Goed: bij 0,50 euro wint een lot met een geloof van 0,6 gemiddeld 0,10, en bij 0,60 wint het 0. In de afbeelding snijdt je lijn de 0 precies bij je geloof: deze prijs vind je redelijk."},
        },
    ),
    "buy_all": FunctionBox(
        name="buy_all",
        picture=buy_all_picture,
        function="buy_all",
        start=_B_START,
        solution=_B,
        show=_show,
        visible=BUY_CASES[:1],
        hidden=BUY_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("other", wrong=_B_OTHER, state="almost",
                    en="Right for rain with two outcomes. But `{call}` gives {got}, and it should give {want}: the tickets of what did not happen pay out. With two outcomes that happens to come out the same; with three it does not. Which ticket pays 1?",
                    nl="Goed voor regen met twee uitkomsten. Maar `{call}` geeft {got}, en het moet {want} zijn: de loten van wat er niet gebeurde betalen uit. Met twee uitkomsten komt dat toevallig op hetzelfde neer; met drie niet. Welk lot betaalt 1 uit?"),
            Mistake("free", wrong=_B_FREE,
                    en="`{call}` gives {got}, and it should give {want}: you get the ticket of what happened for free. Every ticket costs its price; where in `prices` is the price of `event`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je krijgt het lot van wat er gebeurde gratis. Elk lot kost de eigen prijs; waar in `prices` staat de prijs van `event`?"),
            Mistake("always", wrong=_B_ALWAYS,
                    en="`{call}` gives {got}, and it should give {want}: every ticket pays 1. Only the ticket of what happened pays; how do you compare `event` with `outcome`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk lot betaalt 1 uit. Alleen het lot van wat er gebeurde betaalt uit; hoe vergelijk je `event` met `outcome`?"),
            Mistake("plus", wrong=_B_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: you receive the prices instead of paying them. You buy every ticket; does a price go into `gain` or out of it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je ontvangt de prijzen, terwijl een koper betaalt. Je koopt elk lot; gaat een prijs bij `gain` erbij of eraf?"),
            Mistake("only", wrong=_B_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: you pay the price of `outcome` for every ticket. Each ticket has its own price; which name in the loop says which ticket it is?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je betaalt voor elk lot de prijs van `outcome`. Elk lot heeft een eigen prijs; welke naam in de herhaling zegt om welk lot het gaat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the price of every ticket, and the test for the ticket of what happened.",
                      "nl": "Vervang de twee keer `...`: de prijs van elk lot, en de test voor het lot van wat er gebeurde."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(prices, outcome)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(prices, outcome)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function pay `prices[event]` for every ticket, and add 1 only when `event` is `outcome`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Betaalt je functie `prices[event]` voor elk lot, en telt de functie alleen 1 op als `event` gelijk is aan `outcome`?"},
            "almost": {"en": "Right for rain with the lesson's prices. But `{call}` gives {got}, and it should give {want}. Does your function work for every outcome and every set of prices?",
                       "nl": "Goed voor regen met de prijzen van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke uitkomst en elke rij prijzen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return gain`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return gain`?"},
            "correct": {"en": "Right: you pay 1.10 euro and get 1 euro back, so you lose 0.10 when it rains, and just as much when it stays dry. In the picture, every outcome of a set of prices gives the same: only the total counts.",
                        "nl": "Goed: je betaalt 1,10 euro en krijgt 1 euro terug, en je raakt 0,10 kwijt als het regent, en net zo goed als het droog blijft. In de afbeelding geeft elke uitkomst van een rij prijzen hetzelfde: alleen het totaal telt."},
        },
    ),
    "fix": FunctionBox(
        name="fix",
        picture=fix_picture,
        function="fix",
        start=_F_START,
        solution=_F,
        show=_show,
        visible=FIX_CASES[:1],
        hidden=FIX_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("minus", wrong=_F_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: the whole excess comes off every price, so it comes off twice with two outcomes. Which division makes the prices add up to 1?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het hele teveel gaat van elke prijs af, en met twee uitkomsten twee keer. Welke deling laat de prijzen optellen tot 1?"),
            Mistake("split", wrong=_F_SPLIT,
                    en="`{call}` gives {got}, and it should give {want}: the same amount off every price. That adds up to 1 too, but a small price can drop below 0: with three outcomes and a total of 1.30, a price of 0.05 becomes −0.05. The recipe divides every price by the total; how do you write that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: van elke prijs hetzelfde bedrag af. Dat telt ook op tot 1, alleen kan een kleine prijs onder 0 zakken: met drie uitkomsten en een totaal van 1,30 wordt een prijs van 0,05 gelijk aan −0,05. Het recept deelt elke prijs door het totaal; hoe schrijf je dat?"),
            Mistake("times", wrong=_F_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: every price times the total, which makes the total larger still. What undoes a total of 1.10?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke prijs keer het totaal, en het totaal wordt nog groter. Wat maakt een totaal van 1,10 ongedaan?"),
            Mistake("total", wrong=_F_TOTAL,
                    en="`{call}` gives {got}, and it should give {want}: the total for every outcome. Each outcome keeps its own share of the total; which price do you divide?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het totaal voor elke uitkomst. Elke uitkomst houdt een eigen deel van het totaal; welke prijs deel je?"),
            Mistake("flip", wrong=_F_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: the total divided by every price, upside down. Which goes on top: `prices[event]` or `total`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het totaal gedeeld door elke prijs, omgekeerd. Wat staat boven de streep: `prices[event]` of `total`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: the price of `event`, divided by the total.",
                      "nl": "Vervang de `...`: de prijs van `event`, gedeeld door het totaal."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(prices)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(prices)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function divide every price by the total of all the prices?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je functie elke prijs door het totaal van alle prijzen?"},
            "almost": {"en": "Right for the lesson's prices. But `{call}` gives {got}, and it should give {want}. Does your function work for any number of outcomes?",
                       "nl": "Goed voor de prijzen van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aantal uitkomsten?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a dict. Does it still end with `return fixed`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een dict zijn. Eindigt je functie nog met `return fixed`?"},
            "correct": {"en": "Right: 0.60 and 0.50 become about 0.545 and 0.455, which add up to 1, and rain stays more likely than dry. In the picture, both sets of prices now add up to 1.",
                        "nl": "Goed: 0,60 en 0,50 worden ongeveer 0,545 en 0,455, samen 1, en regen blijft waarschijnlijker dan droog. In de afbeelding tellen beide rijen prijzen nu op tot 1."},
        },
    ),
}

CASES = [
    ("expected_gain", _G_START, "empty", None),
    ("expected_gain", _G, "correct", None),
    ("expected_gain", _G_SUM, "wrong", "sum"),
    ("expected_gain", _G_WIN, "wrong", "win-only"),
    ("expected_gain", _G_SWAP, "wrong", "swapped"),
    ("expected_gain", _G_HALF, "wrong", "half"),
    ("expected_gain", _G_MEAN, "wrong", "mean"),
    ("expected_gain", "def expected_gain(belief, price):\n    return belief - price\n", "correct", None),
    ("expected_gain", "def expected_gain(belief, price):\n    return belief * 1 + (1 - belief) * 0 - price\n", "correct", None),
    ("expected_gain", _G_START.replace("return ...", "return 0.1"), "almost", None),
    ("expected_gain", _G_START.replace("return ...", "return belief * win - lose"), "wrong", None),
    ("buy_all", _B_START, "empty", None),
    ("buy_all", _B, "correct", None),
    ("buy_all", _B_START.replace("gain - ...", "gain - prices[event]"), "wrong", "dots-left"),
    ("buy_all", _B_OTHER, "almost", "other"),
    ("buy_all", _B_FREE, "wrong", "free"),
    ("buy_all", _B_ALWAYS, "wrong", "always"),
    ("buy_all", _B_PLUS, "wrong", "plus"),
    ("buy_all", _B_ONLY, "wrong", "only"),
    ("buy_all", "def buy_all(prices, outcome):\n    paid = 0\n    for event in prices:\n        paid = paid + prices[event]\n    return 1 - paid\n", "correct", None),
    ("buy_all", "def buy_all(prices, outcome):\n    return prices[outcome] - 0.7\n", "almost", None),
    ("buy_all", _B.replace("gain + 1", "gain + 2"), "wrong", None),
    ("fix", _F_START, "empty", None),
    ("fix", _F, "correct", None),
    ("fix", _F_MINUS, "wrong", "minus"),
    ("fix", _F_SPLIT, "wrong", "split"),
    ("fix", _F_TIMES, "wrong", "times"),
    ("fix", _F_TOTAL, "wrong", "total"),
    ("fix", _F_FLIP, "wrong", "flip"),
    ("fix", "def fix(prices):\n    total = 0\n    for event in prices:\n        total = total + prices[event]\n    return {event: prices[event] / total for event in prices}\n", "correct", None),
    ("fix", "def fix(prices):\n    return {'rain': 0.6 / 1.1, 'dry': 0.5 / 1.1}\n", "almost", None),
    ("fix", _F.replace("prices[event] / total", "prices[event] / 2"), "wrong", None),
]
