# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson decide-expected-utility: a decision combines what you believe with what you want. Every outcome
gets a utility, the expected utility of a choice is each utility weighed by its probability, and the best choice is the
one with the highest expected utility. expected_utility, best and to_spam, the functions the learner writes, and their
pictures.

The umbrella: 75 with it in the rain, 80 with it on a dry day, 0 without it in the rain and 100 without it on a dry day;
the umbrella wins from a chance of rain of 20/95, about 0.21. The weather of the block where the learner follows a
forecaster is the weather of prob-degrees-of-belief: the same seed, 1,095 days with rain on 437, and the climate,
careful and bold forecasters. The code and the pictures are the course's own."""
import ast
import contextlib
import copy
import html
import io
import math

import numpy as np

from everything_ai import chart, check, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the umbrella and the course's functions ---------------------------------------------------------------------------

UMBRELLA = {"umbrella": [75, 80], "none": [0, 100]}   # for each choice: its utility when it rains, and when it stays dry
RAIN = 0.3                                             # the chance of rain of the weather app in the lesson


def expected_utility(probs, utilities):
    """The course's solution of exercise 1: every utility weighed by its probability, added up."""
    total = 0
    for i in range(len(probs)):
        total = total + probs[i] * utilities[i]
    return total


def best(rain, table):
    """The course's solution of exercise 2: the choice of `table` with the highest expected utility at this chance of
    rain; the first one of the table when two are equally good."""
    choice, highest = None, None
    for option in table:
        value = expected_utility([rain, 1 - rain], table[option])
        if highest is None or value > highest:
            choice, highest = option, value
    return choice


def flip(table: dict) -> float:
    """The chance of rain where the umbrella and no umbrella have the same expected utility."""
    (ur, ud), (nr, nd) = table["umbrella"], table["none"]
    return (nd - ud) / ((ur - ud) - (nr - nd))


def to_spam(p, lost, missed):
    """The course's solution of exercise 3: move a mail to the spam folder when that costs less, on average, than
    keeping it."""
    move = (1 - p) * lost   # a real mail with chance 1 - p, and then it is lost
    keep = p * missed       # spam with chance p, and then it is missed
    return move < keep


def spam_line(lost: float, missed: float) -> float:
    """The probability of spam from where moving costs less than keeping."""
    return lost / (lost + missed)


# --- the weather of prob-degrees-of-belief, and the forecasters ---------------------------------------------------------

DAYS = 1095                  # three years of forecasts, one a day
SEED = 277                   # the course's weather, the same as in prob-degrees-of-belief
BASE = 40                    # the climate forecaster's percent
BOLDNESS = {"climate": 0.0, "careful": 1.0, "bold": 1.6}
WET_STEPS = tuple(range(0, 80, 10))   # the utility of getting soaked, in the block


def _weather() -> tuple:
    """The real chance of rain of every day, and whether it rained (1) or not (0)."""
    rng = np.random.default_rng(SEED)
    chance = rng.beta(0.7, 1.05, DAYS)
    rained = (rng.random(DAYS) < chance).astype(int)
    return chance, rained


CHANCE, RAINED = _weather()


def forecasts(boldness: float) -> np.ndarray:
    """A forecaster's chances, multiples of 0.1: the real chance moved away from 0.4 by `boldness`, cut off at 0 and 1."""
    p = np.clip(BASE / 100 + boldness * (CHANCE - BASE / 100), 0.0, 1.0)
    return np.round(p * 10).astype(int) / 10


FORECAST = {name: forecasts(b) for name, b in BOLDNESS.items()}
LEVELS = tuple(round(k / 10, 1) for k in range(11))   # the chances a forecaster can say


def with_wet(wet: float) -> dict:
    """The umbrella's table with another utility for getting soaked."""
    return {"umbrella": [75, 80], "none": [wet, 100]}


def per_day(take, wet: float = 0) -> float:
    """The mean utility a day over the three years, for a day-by-day choice: True takes the umbrella."""
    take = np.asarray(take, dtype=bool)
    return float(np.where(take, np.where(RAINED, 75, 80), np.where(RAINED, wet, 100)).mean())


def follow(name: str, wet: float = 0, best_fn=best) -> tuple:
    """Follow a forecaster with best_fn every day: the days with the umbrella, and the mean utility a day."""
    table = with_wet(wet)
    takes = {level: best_fn(level, table) == "umbrella" for level in LEVELS}
    take = np.array([takes[round(float(p), 1)] for p in FORECAST[name]])
    return int(take.sum()), per_day(take, wet)


# --- the worked example: the umbrella at a chance of rain of 0.3 --------------------------------------------------------

def example_values() -> dict:
    """What the worked example prints: the expected utility of each choice at RAIN."""
    return {option: expected_utility([RAIN, 1 - RAIN], u) for option, u in UMBRELLA.items()}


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
    out = out[1:] if out.startswith("−") and set(out[1:]) <= set("0.") else out   # no "−0.00"
    return out.replace(".", ",") if lang == "nl" else out


def percent(p: float, lang: str) -> str:
    """A probability as a percentage with no decimals, such as 71 %."""
    return f"{round(100 * p):d} %"


def thousands(n: int, lang: str) -> str:
    """A count with a thousands separator: 1,000 in English and 1.000 in Dutch."""
    out = f"{n:,d}"
    return out.replace(",", ".") if lang == "nl" else out


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out




WORDS = {
    "en": {"rain": "chance of rain", "eu": "expected utility", "umbrella": "umbrella", "none": "no umbrella",
           "spam": "probability of spam", "move": "spam folder", "keep": "inbox", "day": "utility a day"},
    "nl": {"rain": "kans op regen", "eu": "verwachte utiliteit", "umbrella": "paraplu", "none": "geen paraplu",
           "spam": "kans op spam", "move": "spammap", "keep": "inbox", "day": "utiliteit per dag"},
}
STEPS = [round(k / 20, 2) for k in range(21)]   # the chances of the pictures under the checks: 0, 0.05, ..., 1


def _eu_panel(lang: str, lo: float = 0.0, hi: float = 100.0) -> chart.Panel:
    w = WORDS[lang]
    return chart.Panel((0, 1), (lo, hi), xlabel=w["rain"], ylabel=w["eu"], xticks=[0, 0.2, 0.4, 0.6, 0.8, 1])


IDEA_TEXT = {
    "en": {"title": "Umbrella or not",
           "alt": "Two lines over the chance of rain from 0 to 1. Solid: the expected utility with the umbrella, almost flat from 80 down to 75. Dashed: without the umbrella, from 100 straight down to 0. They cross at about 0.21, marked by a dashed gray line; at 0.3 two dots show 78.5 and 70.",
           "note": "Solid: with the umbrella, 75 × chance + 80 × (1 − chance). Dashed: without it, 0 × chance + 100 × (1 − chance). They cross at about 0.21; above that chance the umbrella wins. At 0.3: 78.5 against 70."},
    "nl": {"title": "Paraplu of niet",
           "alt": "Twee lijnen over de kans op regen van 0 tot 1. Doorgetrokken: de verwachte utiliteit met paraplu, bijna vlak van 80 naar 75. Gestreept: zonder paraplu, van 100 recht omlaag naar 0. Bij ongeveer 0,21 snijden de lijnen elkaar, gemarkeerd met een gestreepte grijze lijn; bij 0,3 tonen twee stippen 78,5 en 70.",
           "note": "Doorgetrokken: met paraplu, 75 × kans + 80 × (1 − kans). Gestreept: zonder paraplu, 0 × kans + 100 × (1 − kans). Bij ongeveer 0,21 snijden de lijnen elkaar; daarboven wint de paraplu. Bij 0,3: 78,5 tegen 70."},
}


def _clear(xs: list, other: list, x_lo: float, x_hi: float, y: float, span: float) -> bool:
    """True when the line `other` stays out of the band of a label written at height y between x_lo and x_hi."""
    return all(not (y - span * 0.02 <= v <= y + span * 0.08) for x, v in zip(xs, other) if x_lo <= x <= x_hi)


def _two_lines(p: chart.Panel, xs: list, take: list, leave: list, lang: str) -> None:
    w = WORDS[lang]
    span = max([100.0] + take + leave) - min([0.0] + take + leave)
    p.line(xs, take, "ink", 2.4)
    p.line(xs, leave, "ink", 2.0, dashed=True)
    # each label above its own line, the umbrella's near the right end and the other at 0.6, and only where it stays
    # clear of the other line and of the other label: lines that lie close together keep their labels out
    up = take[xs.index(0.85)] + span * 0.06
    shown = _clear(xs, leave, 0.7, 1.0, up, span)
    if shown:
        p.text(0.86, up, w["umbrella"], "ink-2", halo=True)
    down = leave[xs.index(0.6)] + span * 0.08
    if _clear(xs, take, 0.6, 0.9, down, span) and (not shown or abs(up - down) > span * 0.1):
        p.text(0.6, down, w["none"], "ink-2", anchor="start", halo=True)


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    xs = STEPS
    take = [expected_utility([x, 1 - x], UMBRELLA["umbrella"]) for x in xs]
    leave = [expected_utility([x, 1 - x], UMBRELLA["none"]) for x in xs]
    p = _eu_panel(lang)
    edge = flip(UMBRELLA)
    p.line([edge, edge], [0, 96], "ink-3", 1.2, dashed=True)
    _two_lines(p, xs, take, leave, lang)
    p.points([RAIN, RAIN], [expected_utility([RAIN, 1 - RAIN], UMBRELLA["umbrella"]),
                            expected_utility([RAIN, 1 - RAIN], UMBRELLA["none"])], "ink", 4.5)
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
    """v as a finite float, or None; True and False are not numbers here."""
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        x = float(v)
    except Exception:   # noqa: BLE001
        return None
    return x if math.isfinite(x) else None


def _choice(v, table: dict):
    """v when it is one of the choices of table, else None."""
    return v if isinstance(v, str) and v in table else None


def _yes(v):
    """v as True or False when it is a boolean, else None."""
    return bool(v) if isinstance(v, (bool, np.bool_)) else None


def _where(xs: list, marks: list) -> str:
    """The run of xs where marks is True, as a key of the pictures' texts: never, always, from or some."""
    on = [x for x, m in zip(xs, marks) if m]
    if not on:
        return "never"
    if len(on) == len(xs):
        return "always"
    first = xs.index(on[0])
    return "from" if all(marks[first:]) else "some"


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "expected_utility": {
            "title": "Your expected utility of each choice",
            "alt": "Two lines over the chance of rain from 0 to 1, drawn with your expected_utility: solid for the umbrella, dashed for no umbrella.",
            "head": "Your `expected_utility` at 21 chances of rain, for the umbrella (solid) and for no umbrella (dashed).",
            "say": "At a chance of rain of 0.3, your `expected_utility` gives {a} with the umbrella and {b} without it.",
            "none": "Your `expected_utility` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "best": {
            "title": "Your choice at every chance of rain",
            "alt": "A dot for every chance of rain from 0 to 1 in steps of 0.05, in the upper row when your best takes the umbrella and in the lower row when it does not, with a dashed gray line at about 0.21, where the two choices are equally good.",
            "head": "A dot for every chance of rain: upper row, your `best` takes the umbrella; lower row, it does not. Dashed: about 0.21, where both are equally good.",
            "never": "Your `best` never takes the umbrella.",
            "always": "Your `best` takes the umbrella at every chance of rain.",
            "from": "Your `best` takes the umbrella from a chance of rain of {c} on.",
            "some": "Your `best` takes the umbrella at {k} of the 21 chances of rain, but not from one chance on.",
            "none": "Your `best` stops with an error, takes too long or gives something other than `'umbrella'` or `'none'`: there is nothing to draw yet."},
        "to_spam": {
            "title": "Your spam filter at every probability",
            "alt": "A dot for every probability of spam from 0 to 1 in steps of 0.05, in the upper row when your to_spam moves the mail to the spam folder and in the lower row when it keeps it, for lost 10 and missed 1, with a dashed gray line at about 0.91.",
            "head": "A dot for every probability of spam, with `lost` 10 and `missed` 1: upper row, your `to_spam` moves the mail; lower row, it keeps it. Dashed: about 0.91.",
            "never": "With `lost` 10 and `missed` 1, your `to_spam` never moves a mail.",
            "always": "With `lost` 10 and `missed` 1, your `to_spam` moves every mail.",
            "from": "With `lost` 10 and `missed` 1, your `to_spam` moves a mail from a probability of spam of {c} on.",
            "some": "With `lost` 10 and `missed` 1, your `to_spam` moves a mail at {k} of the 21 probabilities, but not from one probability on.",
            "even": {"never": "With both costs 1, it never moves a mail.",
                     "always": "With both costs 1, it moves every mail.",
                     "from": "With both costs 1, it moves a mail from {c} on.",
                     "some": "With both costs 1, it moves a mail at {k} of the 21 probabilities."},
            "none": "Your `to_spam` stops with an error, takes too long or gives no `True` or `False`: there is nothing to draw yet."},
    },
    "nl": {
        "expected_utility": {
            "title": "Je verwachte utiliteit van elke keuze",
            "alt": "Twee lijnen over de kans op regen van 0 tot 1, getekend met je expected_utility: doorgetrokken voor de paraplu, gestreept voor geen paraplu.",
            "head": "Je `expected_utility` bij 21 kansen op regen, voor de paraplu (doorgetrokken) en voor geen paraplu (gestreept).",
            "say": "Bij een kans op regen van 0,3 geeft je `expected_utility` {a} met paraplu en {b} zonder.",
            "none": "Je `expected_utility` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "best": {
            "title": "Je keuze bij elke kans op regen",
            "alt": "Een stip voor elke kans op regen van 0 tot 1 in stappen van 0,05, in de bovenste rij als je best de paraplu neemt en in de onderste rij als je best de paraplu thuislaat, met een gestreepte grijze lijn bij ongeveer 0,21, waar beide keuzes even goed zijn.",
            "head": "Een stip voor elke kans op regen: bovenste rij, je `best` neemt de paraplu; onderste rij, je `best` laat de paraplu thuis. Gestreept: ongeveer 0,21, waar beide even goed zijn.",
            "never": "Je `best` neemt nooit de paraplu.",
            "always": "Je `best` neemt bij elke kans op regen de paraplu.",
            "from": "Je `best` neemt de paraplu vanaf een kans op regen van {c}.",
            "some": "Je `best` neemt de paraplu bij {k} van de 21 kansen op regen, en niet vanaf één bepaalde kans.",
            "none": "Je `best` stopt met een fout, duurt te lang of geeft iets anders dan `'umbrella'` of `'none'`: er valt nog niets te tekenen."},
        "to_spam": {
            "title": "Je spamfilter bij elke kans",
            "alt": "Een stip voor elke kans op spam van 0 tot 1 in stappen van 0,05, in de bovenste rij als je to_spam de mail naar de spammap verplaatst en in de onderste rij als je to_spam de mail houdt, voor lost 10 en missed 1, met een gestreepte grijze lijn bij ongeveer 0,91.",
            "head": "Een stip voor elke kans op spam, met `lost` 10 en `missed` 1: bovenste rij, je `to_spam` verplaatst de mail; onderste rij, je `to_spam` houdt de mail. Gestreept: ongeveer 0,91.",
            "never": "Met `lost` 10 en `missed` 1 verplaatst je `to_spam` nooit een mail.",
            "always": "Met `lost` 10 en `missed` 1 verplaatst je `to_spam` elke mail.",
            "from": "Met `lost` 10 en `missed` 1 verplaatst je `to_spam` een mail vanaf een kans op spam van {c}.",
            "some": "Met `lost` 10 en `missed` 1 verplaatst je `to_spam` een mail bij {k} van de 21 kansen, en niet vanaf één bepaalde kans.",
            "even": {"never": "Met beide kosten 1 verplaatst je `to_spam` nooit een mail.",
                     "always": "Met beide kosten 1 verplaatst je `to_spam` elke mail.",
                     "from": "Met beide kosten 1 verplaatst je `to_spam` een mail vanaf {c}.",
                     "some": "Met beide kosten 1 verplaatst je `to_spam` een mail bij {k} van de 21 kansen."},
            "none": "Je `to_spam` stopt met een fout, duurt te lang of geeft geen `True` of `False`: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def eu_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["expected_utility"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [[_finite(fn([x, 1 - x], list(UMBRELLA[o]))) for x in STEPS] for o in ("umbrella", "none")])
    if not isinstance(got, list) or None in got[0] + got[1]:
        return _none(w, head)
    take, leave = got
    lo, hi = min([0.0] + take + leave), max([100.0] + take + leave)
    lo, hi = max(lo, -1000.0), min(hi, 1000.0)
    take = [min(max(v, lo), hi) for v in take]
    leave = [min(max(v, lo), hi) for v in leave]
    p = _eu_panel(lang, lo, hi + (hi - lo) * 0.08)
    _two_lines(p, STEPS, take, leave, lang)
    at = STEPS.index(RAIN)
    say = w["say"].format(a=number(got[0][at], lang, 1), b=number(got[1][at], lang, 1))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def _rows(xlabel: str) -> chart.Panel:
    return chart.Panel((0, 1), (-0.6, 1.9), xlabel=xlabel, xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[])


def _row_names(p: chart.Panel, up: str, down: str) -> None:
    """The names of the two rows, written last so their halo keeps the dashed line out of the letters."""
    p.text(0, 1.45, up, "ink-2", anchor="start", halo=True)
    p.text(0, 0.45, down, "ink-2", anchor="start", halo=True)


def _dots(p: chart.Panel, marks: list) -> None:
    p.points([x for x, m in zip(STEPS, marks) if m], [1] * sum(marks), "ink", 4.5)
    p.points([x for x, m in zip(STEPS, marks) if not m], [0] * (len(marks) - sum(marks)), "ink", 4.5, hollow=True)


def _run_text(w: dict, marks: list, lang: str) -> str:
    key = _where(STEPS, marks)
    first = next((x for x, m in zip(STEPS, marks) if m), 0.0)
    return w[key].format(c=number(first, lang), k=sum(marks))


def best_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = PICTURE_TEXT[lang]["best"], WORDS[lang]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_choice(fn(x, copy.deepcopy(UMBRELLA)), UMBRELLA) for x in STEPS])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    marks = [g == "umbrella" for g in got]
    p = _rows(words["rain"])
    edge = flip(UMBRELLA)
    p.line([edge, edge], [-0.4, 1.75], "ink-3", 1.2, dashed=True)
    _dots(p, marks)
    _row_names(p, words["umbrella"], words["none"])
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang, height=190) + _note(_run_text(w, marks, lang)),
                        alt=w["title"])


def spam_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = PICTURE_TEXT[lang]["to_spam"], WORDS[lang]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [[_yes(fn(x, lost, 1)) for x in STEPS] for lost in (10, 1)])
    if not isinstance(got, list) or None in got[0] + got[1]:
        return _none(w, head)
    marks, even = got
    p = _rows(words["spam"])
    edge = spam_line(10, 1)
    p.line([edge, edge], [-0.4, 1.75], "ink-3", 1.2, dashed=True)
    _dots(p, marks)
    _row_names(p, words["move"], words["keep"])
    say = _run_text(w, marks, lang) + " " + _run_text(w["even"], even, lang)
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang, height=190) + _note(say), alt=w["title"])


# --- the block where the learner follows a forecaster for three years --------------------------------------------------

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


def _wet(v) -> int:
    """A slider's value as one of WET_STEPS; 0 for anything else."""
    x = _finite(v)
    if x is None:
        return 0
    return min(WET_STEPS, key=lambda s: abs(s - x))


FORECASTER_NAMES = {"en": {"careful": "careful", "bold": "bold", "climate (40 % every day)": "climate"},
                    "nl": {"zorgvuldig": "careful", "stellig": "bold", "klimaat (elke dag 40 %)": "climate"}}
NAME_OF = {"en": {"climate": "climate forecaster", "careful": "careful forecaster", "bold": "bold forecaster"},
           "nl": {"climate": "klimaatvoorspeller", "careful": "zorgvuldige voorspeller", "bold": "stellige voorspeller"}}

EXPLORE_TEXT = {
    "en": {"title": "Three years with the {name}",
           "alt": "Four horizontal bars of the mean utility a day over 1,095 days, on a scale from 0 to 100: always the umbrella, never the umbrella, following the forecaster with best, and knowing the weather in advance.",
           "head": "The mean utility a day over the 1,095 days of the course's weather, with a utility of {wet} for getting soaked.",
           "always": "always the umbrella", "never": "never the umbrella", "follow": "the {name} and best",
           "know": "knowing the weather in advance",
           "say": "Following the {name}, you take the umbrella on {k} of the 1,095 days and get {u} a day.",
           "course": "The picture uses the course's `best`; once your `best` passes its check, it uses yours.",
           "yours": "The picture uses your `best`."},
    "nl": {"title": "Drie jaar met de {name}",
           "alt": "Vier liggende balken van de gemiddelde utiliteit per dag over 1.095 dagen, op een schaal van 0 tot 100: altijd de paraplu, nooit de paraplu, de voorspeller volgen met best, en het weer van tevoren weten.",
           "head": "De gemiddelde utiliteit per dag over de 1.095 dagen van het weer van de course, met een utiliteit van {wet} voor nat worden.",
           "always": "altijd de paraplu", "never": "nooit de paraplu", "follow": "de {name} en best",
           "know": "het weer van tevoren weten",
           "say": "Volg je de {name}, dan neem je de paraplu op {k} van de 1.095 dagen mee en krijg je {u} per dag.",
           "course": "De afbeelding gebruikt de `best` van de course. Komt je eigen `best` door de check, dan gebruikt de afbeelding je eigen functie.",
           "yours": "De afbeelding gebruikt je `best`."},
}


def explore_html(name, wet, lang: str, best_fn=None) -> str:
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    name = name if isinstance(name, str) and name in BOLDNESS else "careful"
    wet = _wet(wet)
    (k, u), mine = follow(name, wet), False
    if best_fn is not None:
        got = _call(lambda: follow(name, wet, lambda r, t: _choice(best_fn(r, copy.deepcopy(t)), t)))
        if isinstance(got, tuple):
            (k, u), mine = got, True
    who = NAME_OF[lang][name]
    rows = [(w["always"], per_day(np.ones(DAYS), wet), False), (w["never"], per_day(np.zeros(DAYS), wet), False),
            (w["follow"].format(name=who), u, True), (w["know"], per_day(RAINED == 1, wet), False)]
    p = chart.Panel((0, 112), (0.3, 4.95), xlabel=WORDS[lang]["day"], xticks=[0, 20, 40, 60, 80, 100], yticks=[])
    for i, (label, value, solid) in enumerate(rows):
        y = 4 - i
        p.rect(0, y - 0.2, value, y + 0.2, "ink" if solid else "ink-3", solid=solid)
        p.text(0, y + 0.47, label, "ink-2", anchor="start")
        p.text(value + 2, y, number(value, lang, 1), "ink", anchor="start")
    body = (_note(w["head"].format(wet=wet)) + _svg([p], w["alt"], lang, height=270)
            + _note(w["say"].format(name=who, k=thousands(k, lang), u=number(u, lang, 1)))
            + _note(w["yours" if mine else "course"]))
    return yours.figure(w["title"].format(name=who), body, alt=w["title"].format(name=who))


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["expected_utility", "best", "flip", "to_spam", "threshold"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


def _show(v) -> str:
    """A value the way code writes it, numbers rounded to six decimals."""
    if isinstance(v, (bool, np.bool_)):
        return repr(bool(v))
    if isinstance(v, (list, tuple)):
        inner = ", ".join(_show(x) for x in v[:8]) + (", …" if len(v) > 8 else "")
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, (float, np.floating)):
        return repr(round(float(v), 6) + 0.0)
    if isinstance(v, np.integer):
        return repr(int(v))
    out = repr(v)
    return out if len(out) <= 200 else out[:200] + "…"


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

# exercise 1: the umbrella at 0.3, no umbrella at 0.3, three outcomes, one outcome, a sure outcome, a negative utility
EU_CASES = [([0.3, 0.7], [75, 80]), ([0.3, 0.7], [0, 100]), ([0.5, 0.25, 0.25], [10, 20, 40]), ([1.0], [5]),
            ([0, 1], [-50, 30]), ([0.9, 0.1], [-10, 100])]
_E_START = ("def expected_utility(probs, utilities):\n"
            "    total = 0\n"
            "    for i in range(len(probs)):\n"
            "        total = ...   # add the probability of outcome i times its utility\n"
            "    return total\n")
_E = _E_START.replace("total = ...  ", "total = total + probs[i] * utilities[i]")
_E_NO_PROBS = _E.replace("total + probs[i] * utilities[i]", "total + utilities[i]")
_E_ONLY_PROBS = _E.replace("total + probs[i] * utilities[i]", "total + probs[i]")
_E_LAST = _E.replace("total + probs[i] * utilities[i]", "probs[i] * utilities[i]")
_E_TWO = ("def expected_utility(probs, utilities):\n"
          "    return probs[0] * utilities[0] + probs[1] * utilities[1]\n")

# exercise 2: 0.3, then 0.1, 0.9, 0.2 and 0.25 with the umbrella, three ways to travel, and a table with one choice
_UMB = _Val("UMBRELLA", UMBRELLA)
TRAVEL = {"bike": [10, 90], "bus": [60, 60], "walk": [0, 100]}
STAY = {"stay": [5, 5]}
BEST_CASES = [(0.3, _UMB), (0.1, _UMB), (0.9, _UMB), (0.2, _UMB), (0.25, _UMB), (0.5, _Val(repr(TRAVEL), TRAVEL)),
              (0.0, _Val(repr(STAY), STAY))]
_B_START = ("def best(rain, table):\n"
            "    choice, highest = None, None\n"
            "    for option in table:\n"
            "        value = ...   # the expected utility of option, with the chances rain and 1 - rain\n"
            "        if highest is None or value > highest:\n"
            "            choice, highest = ...   # remember this option and its value\n"
            "    return choice\n")
_B = (_B_START.replace("value = ...   # the expected utility of option, with the chances rain and 1 - rain",
                       "value = expected_utility([rain, 1 - rain], table[option])   # its expected utility")
      .replace("choice, highest = ...  ", "choice, highest = option, value"))
_B_FLIPPED = _B.replace("[rain, 1 - rain]", "[1 - rain, rain]")
_B_RAIN_ONLY = _B.replace("[rain, 1 - rain]", "[rain]")
_B_VALUE = _B.replace("choice, highest = option, value", "choice, highest = value, value")

# exercise 4: losing a real mail costs 10 and a missed spam 1, both 1, the other way round, and an even case
SPAM_CASES = [(0.8, 10, 1), (0.95, 10, 1), (0.8, 1, 1), (0.95, 1, 10), (0.05, 1, 10), (0.5, 1, 1)]
_S_START = ("def to_spam(p, lost, missed):\n"
            "    move = ...   # cost of moving, on average: a real mail with chance 1 - p, and then it is lost\n"
            "    keep = ...   # cost of keeping, on average: spam with chance p, and then it is missed\n"
            "    return move < keep\n")
_S = _S_START.replace("move = ...", "move = (1 - p) * lost").replace("keep = ...", "keep = p * missed")
_S_SWAPPED = _S.replace("(1 - p) * lost", "p * lost").replace("keep = p * missed", "keep = (1 - p) * missed")
_S_NO_CHANCE = _S.replace("(1 - p) * lost", "lost").replace("keep = p * missed", "keep = missed")
_S_TIE = _S.replace("return move < keep", "return move <= keep")

EXERCISES = {
    "expected_utility": FunctionBox(
        name="expected_utility",
        picture=eu_picture,
        function="expected_utility",
        names={},
        start=_E_START,
        solution=_E,
        show=_show,
        visible=EU_CASES[:1],
        hidden=EU_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-probs", wrong=_E_NO_PROBS,
                    en="`{call}` gives {got}, and it should give {want}: you add up the utilities without their probabilities, as if every outcome were certain. What do you multiply `utilities[i]` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de utiliteiten op zonder de kansen erbij, alsof elke uitkomst zeker was. Waarmee vermenigvuldig je `utilities[i]`?"),
            Mistake("only-probs", wrong=_E_ONLY_PROBS,
                    en="`{call}` gives {got}, and it should give {want}: you add up the probabilities, and they always come to 1. Where do the utilities come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de kansen op, en de som van de kansen is altijd 1. Waar komen de utiliteiten erbij?"),
            Mistake("last", wrong=_E_LAST,
                    en="`{call}` gives {got}, and it should give {want}: every round of the loop replaces `total`, so only the last outcome is left. How do you add to what `total` already holds?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke ronde van de loop vervangt `total`, en alleen de laatste uitkomst blijft over. Hoe tel je iets op bij wat `total` al bevat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: `total` plus the probability of outcome `i` times its utility.",
                      "nl": "Vervang de `...`: `total` plus de kans op uitkomst `i` keer de utiliteit ervan."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(probs, utilities)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(probs, utilities)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every round add `probs[i] * utilities[i]` to `total`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke ronde `probs[i] * utilities[i]` op bij `total`?"},
            "almost": {"en": "Right for the umbrella at 0.3. But `{call}` gives {got}, and it should give {want}. Does your function work for any number of outcomes?",
                       "nl": "Goed voor de paraplu bij 0,3. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aantal uitkomsten?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return total`?"},
            "correct": {"en": "Right: at a chance of rain of 0.3 the umbrella is worth 78.5 on average, and no umbrella 70. Take it, although rain is less likely than dry.",
                        "nl": "Goed: bij een kans op regen van 0,3 is de paraplu gemiddeld 78,5 waard, en geen paraplu 70. Neem de paraplu mee, ook al is regen minder waarschijnlijk dan droog weer."},
        },
    ),
    "best": FunctionBox(
        name="best",
        picture=best_picture,
        function="best",
        names={"expected_utility": expected_utility},
        start=_B_START,
        solution=_B,
        show=_show,
        visible=BEST_CASES[:1],
        hidden=BEST_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("flipped", wrong=_B_FLIPPED, state="almost",
                    en="Right for 0.3. But `{call}` gives {got}, and it should give {want}: `[1 - rain, rain]` gives the chance of a dry day to the utility of rain. Which chance goes with the first utility of each choice?",
                    nl="Goed voor 0,3. Maar `{call}` geeft {got}, en het moet {want} zijn: `[1 - rain, rain]` geeft de kans op een droge dag aan de utiliteit bij regen. Welke kans hoort bij de eerste utiliteit van elke keuze?"),
            Mistake("rain-only", wrong=_B_RAIN_ONLY, state="almost",
                    en="Right for 0.3. But `{call}` gives {got}, and it should give {want}: with only `[rain]`, the dry days count for nothing. Which second chance belongs in the list?",
                    nl="Goed voor 0,3. Maar `{call}` geeft {got}, en het moet {want} zijn: met alleen `[rain]` tellen de droge dagen niet mee. Welke tweede kans hoort in de lijst?"),
            Mistake("value", wrong=_B_VALUE,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the highest expected utility, and the question is which choice has it. What does `choice` have to remember?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de hoogste verwachte utiliteit, en de vraag is welke keuze deze waarde heeft. Wat moet `choice` onthouden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the expected utility of `table[option]` with the chances `[rain, 1 - rain]`, and the option and its value to remember.",
                      "nl": "Vervang de twee keer `...`: de verwachte utiliteit van `table[option]` met de kansen `[rain, 1 - rain]`, en de keuze en de waarde ervan om te onthouden."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(rain, table)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rain, table)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `value` the expected utility `expected_utility([rain, 1 - rain], table[option])`, and do you remember `option, value`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `value` de verwachte utiliteit `expected_utility([rain, 1 - rain], table[option])`, en onthoud je `option, value`?"},
            "almost": {"en": "Right for 0.3. But `{call}` gives {got}, and it should give {want}. Does your function work for any chance of rain and any table?",
                       "nl": "Goed voor 0,3. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke kans op regen en elke tabel?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give the name of a choice. Does `choice` get a value in the loop?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet de naam van een keuze zijn. Krijgt `choice` een waarde in de loop?"},
            "correct": {"en": "Right: `best` takes the umbrella at 0.3 and at 0.25, and leaves it at home at 0.2 and at 0.1. The two choices are equally good at 20/95, about 0.21.",
                        "nl": "Goed: `best` neemt de paraplu bij 0,3 en bij 0,25, en laat de paraplu thuis bij 0,2 en bij 0,1. Beide keuzes zijn even goed bij 20/95, ongeveer 0,21."},
        },
    ),
    "to_spam": FunctionBox(
        name="to_spam",
        picture=spam_picture,
        function="to_spam",
        names={},
        start=_S_START,
        solution=_S,
        show=_show,
        visible=SPAM_CASES[:1],
        hidden=SPAM_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_S_SWAPPED, state="almost",
                    en="Right for 0.8. But `{call}` gives {got}, and it should give {want}: your `move` uses the chance of spam and your `keep` the chance of a real mail. When does moving cost something: when the mail is spam, or when it is real?",
                    nl="Goed voor 0,8. Maar `{call}` geeft {got}, en het moet {want} zijn: je `move` gebruikt de kans op spam en je `keep` de kans op een echte mail. Wanneer kost verplaatsen iets: als de mail spam is, of als de mail echt is?"),
            Mistake("no-chance", wrong=_S_NO_CHANCE, state="almost",
                    en="Right for 0.8. But `{call}` gives {got}, and it should give {want}: your costs leave `p` out, so every mail gets the same decision. How likely is it that moving goes wrong?",
                    nl="Goed voor 0,8. Maar `{call}` geeft {got}, en het moet {want} zijn: je kosten laten `p` weg, en elke mail krijgt dezelfde beslissing. Hoe waarschijnlijk is het dat verplaatsen verkeerd uitpakt?"),
            Mistake("tie", wrong=_S_TIE, state="almost",
                    en="Right for 0.8. But `{call}` gives {got}, and it should give {want}: when both cost the same, moving gains nothing, and the mail stays. Which comparison keeps it?",
                    nl="Goed voor 0,8. Maar `{call}` geeft {got}, en het moet {want} zijn: kosten beide evenveel, dan levert verplaatsen niets op, en de mail blijft. Welke vergelijking houdt de mail?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the cost of moving on average, `1 - p` times `lost`, and the cost of keeping on average, `p` times `missed`.",
                      "nl": "Vervang de twee keer `...`: de gemiddelde kosten van verplaatsen, `1 - p` keer `lost`, en de gemiddelde kosten van houden, `p` keer `missed`."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(p, lost, missed)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p, lost, missed)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `move` the chance of a real mail times `lost`, and `keep` the chance of spam times `missed`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `move` de kans op een echte mail keer `lost`, en `keep` de kans op spam keer `missed`?"},
            "almost": {"en": "Right for 0.8. But `{call}` gives {got}, and it should give {want}. Does your function work for any probability and any costs?",
                       "nl": "Goed voor 0,8. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke kans en alle kosten?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give `True` or `False`. Does it still end with `return move < keep`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet `True` of `False` zijn. Eindigt je functie nog met `return move < keep`?"},
            "correct": {"en": "Right: a mail that is spam with probability 0.8 stays in the inbox when losing a real mail costs ten times as much as a spam in the inbox. From 10/11, about 0.91, it moves.",
                        "nl": "Goed: een mail met een kans op spam van 0,8 blijft in de inbox als een verloren echte mail tien keer zoveel kost als een spam in de inbox. De mail gaat naar de spammap vanaf 10/11, ongeveer 0,91."},
        },
    ),
}

CASES = [
    ("expected_utility", _E_START, "empty", None),
    ("expected_utility", _E, "correct", None),
    ("expected_utility", _E_NO_PROBS, "wrong", "no-probs"),
    ("expected_utility", _E_ONLY_PROBS, "wrong", "only-probs"),
    ("expected_utility", _E_LAST, "wrong", "last"),
    ("expected_utility", _E_TWO, "almost", None),
    ("expected_utility", "def expected_utility(probs, utilities):\n"
                         "    return sum(p * u for p, u in zip(probs, utilities))\n", "correct", None),
    ("expected_utility", "import numpy as np\n\ndef expected_utility(probs, utilities):\n"
                         "    return float(np.dot(probs, utilities))\n", "correct", None),
    ("expected_utility", _E_START.replace("total = ...  ", "total += probs[i] * utilities[i]"), "correct", None),
    ("best", _B_START, "empty", None),
    ("best", _B, "correct", None),
    ("best", _B_FLIPPED, "almost", "flipped"),
    ("best", _B_RAIN_ONLY, "almost", "rain-only"),
    ("best", _B_VALUE, "wrong", "value"),
    ("best", "def best(rain, table):\n"
             "    return max(table, key=lambda o: expected_utility([rain, 1 - rain], table[o]))\n", "correct", None),
    ("best", _B_START.replace("choice, highest = ...  ", "choice, highest = option, value"), "wrong", "dots-left"),
    ("to_spam", _S_START, "empty", None),
    ("to_spam", _S, "correct", None),
    ("to_spam", _S_SWAPPED, "almost", "swapped"),
    ("to_spam", _S_NO_CHANCE, "almost", "no-chance"),
    ("to_spam", _S_TIE, "almost", "tie"),
    ("to_spam", "def to_spam(p, lost, missed):\n    return p > lost / (lost + missed)\n", "correct", None),
    ("to_spam", _S_START.replace("move = ...", "move = (1 - p) * lost"), "wrong", "dots-left"),
]
