# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson prob-degrees-of-belief: the course's weather service of three years, the three forecasters
that give a chance of rain every day, brier, brier_each and rain_share, the functions the learner writes, and their
pictures.

The weather is simulated: every day has its own real chance of rain, drawn from a beta distribution, and it rains on
that day with that chance. The careful forecaster says the real chance, rounded to 10%; the climate forecaster says
40% every day; the bold forecaster moves every forecast further from 40%. So the lesson knows how good each one really
is. The Brier score follows Brier, "Verification of forecasts expressed in terms of probability", Monthly Weather
Review 78 (1950). The code, the weather and the pictures are the course's own."""
import ast
import contextlib
import copy
import html
import io
import math

import numpy as np

from everything_ai import chart, check, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

DAYS = 1095                  # three years of forecasts, one a day
SEED = 277                   # the course's weather
BASE = 40                    # the climate forecaster's percent: the middle the others move away from
BOLDNESS = {"climate": 0.0, "careful": 1.0, "bold": 1.6}
LEVELS = tuple(range(0, 101, 10))   # the percentages a forecaster can say
WEEK = slice(0, 7)           # the first week, of exercise 1
IDEA_DAYS = 21               # the days of the picture of the idea
RANGE = (0.0, 2.0, 0.2)      # the slider of the block where the learner makes a forecaster bolder
LANGS = ("en", "nl")


# --- the weather and the forecasters -----------------------------------------------------------------------------------

def _weather() -> tuple:
    """The real chance of rain of every day, and whether it rained (1) or not (0)."""
    rng = np.random.default_rng(SEED)
    chance = rng.beta(0.7, 1.05, DAYS)
    rained = (rng.random(DAYS) < chance).astype(int)
    return chance, rained


CHANCE, RAINED = _weather()


def forecasts(boldness: float) -> np.ndarray:
    """A forecaster's whole percentages, multiples of 10: the real chance moved away from 40% by `boldness` (0 gives
    40% every day, 1 the real chance), cut off at 0% and 100%, and rounded to 10%."""
    p = np.clip(BASE / 100 + boldness * (CHANCE - BASE / 100), 0.0, 1.0)
    return (np.round(p * 10) * 10).astype(int)


PERCENT = {name: forecasts(b) for name, b in BOLDNESS.items()}
P = np.stack([PERCENT[name] for name in BOLDNESS]) / 100   # a row per forecaster, as numbers between 0 and 1


def brier(p, rained):
    """The course's solution of exercise 1: the mean of the squared differences between forecast and outcome."""
    errors = (p - rained) ** 2
    return float(errors.mean())


def brier_each(p, rained):
    """The course's solution of exercise 2: one Brier score per row of `p`, one row per forecaster."""
    errors = (p - rained) ** 2
    return errors.mean(axis=1)


def rain_share(percent, rained, level):
    """The course's solution of exercise 3: the share of rainy days among the days with the forecast `level`."""
    days = percent == level
    return float(rained[days].mean())


def score(name: str) -> float:
    """The Brier score of a forecaster over the three years."""
    return brier(PERCENT[name] / 100, RAINED)


def days_at(name: str, level: int) -> tuple:
    """How many days the forecaster said `level` percent, and on how many of them it rained."""
    days = PERCENT[name] == level
    return int(days.sum()), int(RAINED[days].sum())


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


def number(x: float, lang: str, digits: int = 3) -> str:
    """A number for the text: a decimal comma in Dutch."""
    out = f"{x:.{digits}f}"
    return out.replace(".", ",") if lang == "nl" else out


def percent(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x * 100:.{digits}f}%"
    return out.replace(".", ",") if lang == "nl" else out


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


WORDS = {
    "en": {"day": "day", "forecast": "forecast (%)", "rained": "it rained (%)", "error": "squared difference",
           "brier": "Brier score", "boldness": "boldness", "rain": "rain", "dry": "dry",
           "climate": "climate", "careful": "careful", "bold": "bold", "fifty": "50% every day"},
    "nl": {"day": "dag", "forecast": "voorspelling (%)", "rained": "het regende (%)", "error": "kwadratisch verschil",
           "brier": "Brier score", "boldness": "stelligheid", "rain": "regen", "dry": "droog",
           "climate": "klimaat", "careful": "zorgvuldig", "bold": "stellig", "fifty": "elke dag 50%"},
}

IDEA_TEXT = {
    "en": {"title": "Three weeks of the careful forecaster",
           "alt": "Twenty-one days: for every day the careful forecaster's chance of rain as a blue bar, and under it a dot, filled when it rained and open when it stayed dry.",
           "note": "Blue: the forecast of every day. The dot under it: filled when it rained, open when it stayed dry. On the 5 days called 70% or more it rained 4 times; on the 4 days called 0% or 10% it never rained."},
    "nl": {"title": "Drie weken van de zorgvuldige voorspeller",
           "alt": "Eenentwintig dagen: voor elke dag de regenkans van de zorgvuldige voorspeller als blauwe staaf, met eronder een stip, gevuld als het regende en open als het droog bleef.",
           "note": "Blauw: de voorspelling van elke dag. De stip eronder: gevuld als het regende, open als het droog bleef. Op de 5 dagen met 70% of meer regende het 4 keer; op de 4 dagen met 0% of 10% regende het nooit."},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    w, t = WORDS[lang], IDEA_TEXT[lang]
    pc, rained = PERCENT["careful"][:IDEA_DAYS], RAINED[:IDEA_DAYS]
    p = chart.Panel((0.4, IDEA_DAYS + 0.6), (-24, 100), xlabel=w["day"], ylabel=w["forecast"],
                    xticks=[1, 7, 14, 21], yticks=[0, 50, 100])
    for d, v in enumerate(pc.tolist(), start=1):
        if v > 0:
            p.rect(d - 0.36, 0, d + 0.36, v, "pred", solid=True)
    days = list(range(1, IDEA_DAYS + 1))
    p.points([d for d in days if rained[d - 1]], [-14] * int(rained.sum()), "data", r=4.2)
    p.points([d for d in days if not rained[d - 1]], [-14] * int(IDEA_DAYS - rained.sum()), "data", r=4.2, hollow=True)
    return yours.figure(t["title"], _svg([p], t["alt"], lang) + _note(t["note"]), alt=t["title"])


def idea_counts() -> tuple:
    """For the note of the idea: of the days called 70% or more, how many and how many rained; the same for the days
    called 0% or 10%."""
    pc, rained = PERCENT["careful"][:IDEA_DAYS], RAINED[:IDEA_DAYS]
    high, low = pc >= 70, pc <= 10
    return int(high.sum()), int(rained[high].sum()), int(low.sum()), int(rained[low].sum())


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
    try:
        x = float(v)
    except Exception:   # noqa: BLE001
        return None
    return x if math.isfinite(x) else None


def _numbers(v, n: int) -> list | None:
    """v as a list of n finite floats, or None."""
    try:
        out = [float(x) for x in np.asarray(v, dtype=float).ravel()]
    except Exception:   # noqa: BLE001
        return None
    return out if len(out) == n and all(math.isfinite(x) for x in out) else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "brier": {"title": "Your brier on the first week",
                  "alt": "Seven bars, one for every day of the first week: the squared difference between the careful forecaster's chance and what happened, as your brier works it out for that day alone.",
                  "head": "The careful forecaster's first week. Under each bar its forecast; above it, a filled dot for rain and an open one for a dry day. Each bar is your `brier` of that day alone.",
                  "say": "Your Brier score of the week: {b}. The 80% on the dry sixth day costs most. A forecaster who says 50% every day gets {f} from your function.",
                  "none": "Your `brier` stops with an error, takes too long or gives no number for these days, so there is nothing to draw yet."},
        "brier_each": {"title": "Your brier_each on three years",
                       "alt": "Three bars, one per forecaster: the Brier score of the climate, the careful and the bold forecaster over 1,095 days, as your brier_each works it out, with a dashed line at 0.25.",
                       "head": "The three forecasters over all 1,095 days, scored by your `brier_each`. Lower is better; the dashed line is a forecaster who says 50% every day.",
                       "say": "Climate {a}, careful {b}, bold {c}.",
                       "none": "Your `brier_each` stops with an error, takes too long or gives no three numbers for the three forecasters, so there is nothing to draw yet."},
        "rain_share": {"title": "Your rain_share as a calibration diagram",
                       "alt": "A calibration diagram: for every forecast from 0% to 100% the share of days on which it rained, as your rain_share works it out, filled dots for the careful forecaster and open dots for the bold one, with the diagonal dashed.",
                       "head": "Your `rain_share` for every forecast from 0% to 100%: filled dots for the careful forecaster, open dots for the bold one. On the dashed diagonal, what was said is what happened.",
                       "say": "The careful forecaster: said 70%, it rained on {c}. The bold forecaster: said 100%, it rained on {b}; said 0%, on {z}.",
                       "none": "Your `rain_share` stops with an error, takes too long or gives no share between 0 and 1 for these days, so there is nothing to draw yet."},
    },
    "nl": {
        "brier": {"title": "Je brier op de eerste week",
                  "alt": "Zeven staven, één voor elke dag van de eerste week: het kwadratische verschil tussen de regenkans van de zorgvuldige voorspeller en wat er gebeurde, zoals je brier dat uitrekent voor alleen deze dag.",
                  "head": "De eerste week van de zorgvuldige voorspeller. Onder elke staaf de voorspelling; erboven een gevulde stip voor regen en een open stip voor een droge dag. Elke staaf is je `brier` van alleen deze dag.",
                  "say": "Je Brier score van de week: {b}. De 80% op de droge zesde dag kost het meest. Een voorspeller met elke dag 50% krijgt {f} van je functie.",
                  "none": "Je `brier` stopt met een fout, duurt te lang of geeft voor deze dagen geen getal: er valt nog niets te tekenen."},
        "brier_each": {"title": "Je brier_each op drie jaar",
                       "alt": "Drie staven, één per voorspeller: de Brier score van de klimaatvoorspeller, de zorgvuldige en de stellige voorspeller over 1.095 dagen, zoals je brier_each de scores uitrekent, met een gestreepte lijn bij 0,25.",
                       "head": "De drie voorspellers over alle 1.095 dagen, gescoord door je `brier_each`. Lager is beter; de gestreepte lijn is een voorspeller met elke dag 50%.",
                       "say": "Klimaat {a}, zorgvuldig {b}, stellig {c}.",
                       "none": "Je `brier_each` stopt met een fout, duurt te lang of geeft geen drie getallen voor de drie voorspellers: er valt nog niets te tekenen."},
        "rain_share": {"title": "Je rain_share als kalibratiediagram",
                       "alt": "Een kalibratiediagram: voor elke voorspelling van 0% tot 100% het deel van de dagen waarop het regende, zoals je rain_share dat uitrekent, gevulde stippen voor de zorgvuldige voorspeller en open stippen voor de stellige, met de diagonaal gestreept.",
                       "head": "Je `rain_share` voor elke voorspelling van 0% tot 100%: gevulde stippen voor de zorgvuldige voorspeller, open stippen voor de stellige. Op de gestreepte diagonaal is wat er gezegd werd ook wat er gebeurde.",
                       "say": "De zorgvuldige voorspeller: 70% gezegd, het regende op {c}. De stellige voorspeller: 100% gezegd, het regende op {b}; 0% gezegd, op {z}.",
                       "none": "Je `rain_share` stopt met een fout, duurt te lang of geeft voor deze dagen geen aandeel tussen 0 en 1: er valt nog niets te tekenen."},
    },
}


def _week_panel(errors: list, lang: str) -> chart.Panel:
    w = WORDS[lang]
    pc, rained = PERCENT["careful"][WEEK].tolist(), RAINED[WEEK].tolist()
    p = chart.Panel((0.4, 7.6), (0, 1.12), ylabel=w["error"], xticks=list(range(1, 8)),
                    xtick_labels=[f"{v}%" for v in pc], yticks=[0, 0.5, 1])
    for d, e in enumerate(errors, start=1):
        if e > 0:
            p.rect(d - 0.34, 0, d + 0.34, min(e, 1.0), "loss", solid=True)
    p.points([d for d in range(1, 8) if rained[d - 1]], [1.06] * sum(rained), "data", r=4.2)
    p.points([d for d in range(1, 8) if not rained[d - 1]], [1.06] * (7 - sum(rained)), "data", r=4.2, hollow=True)
    return p


def brier_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["brier"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    p, o = PERCENT["careful"][WEEK] / 100, RAINED[WEEK].astype(float)

    def make():
        days = [_finite(fn(p[i:i + 1].copy(), o[i:i + 1].copy())) for i in range(7)]
        week = _finite(fn(p.copy(), o.copy()))
        fifty = _finite(fn(np.full(7, 0.5), o.copy()))
        return days, week, fifty

    got = _call(make)
    if not isinstance(got, tuple) or None in got[0] or got[1] is None or got[2] is None \
            or any(not 0 <= x <= 1 for x in got[0]):
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    days, week, fifty = got
    body = head + _svg([_week_panel(days, lang)], w["alt"], lang)
    return yours.figure(w["title"], body + _note(w["say"].format(b=number(week, lang), f=number(fifty, lang, 2))), alt=w["title"])


def _scores_panel(scores: list, lang: str) -> chart.Panel:
    w = WORDS[lang]
    p = chart.Panel((0.4, 3.6), (0, 0.3), ylabel=w["brier"], xticks=[1, 2, 3],
                    xtick_labels=[w["climate"], w["careful"], w["bold"]], yticks=[0, 0.1, 0.2, 0.3])
    p.line([0.4, 3.6], [0.25, 0.25], "ink-3", 1.4, dashed=True)
    for i, s in enumerate(scores, start=1):
        p.rect(i - 0.3, 0, i + 0.3, min(max(s, 0.0), 0.3), "loss", solid=True)
    return p


def brier_each_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["brier_each"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    got = _call(lambda: _numbers(fn(P.copy(), RAINED.copy()), 3))
    if not isinstance(got, list):
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    body = head + _svg([_scores_panel(got, lang)], w["alt"], lang)
    say = w["say"].format(a=number(got[0], lang), b=number(got[1], lang), c=number(got[2], lang))
    return yours.figure(w["title"], body + _note(say), alt=w["title"])


def _calibration_panel(series: list, lang: str) -> chart.Panel:
    """A calibration diagram: for each (levels, shares, hollow), a dot per level at its share of rainy days."""
    w = WORDS[lang]
    p = chart.Panel((-5, 105), (-5, 105), xlabel=w["forecast"], ylabel=w["rained"], xticks=[0, 20, 40, 60, 80, 100],
                    yticks=[0, 20, 40, 60, 80, 100])
    p.line([0, 100], [0, 100], "ink-3", 1.4, dashed=True)
    for levels, shares, hollow in series:
        p.points(levels, [s * 100 for s in shares], "pred", r=4.6 if hollow else 5, hollow=hollow)
    return p


def shares_of(fn, name: str, boldness: float | None = None) -> tuple:
    """The levels a forecaster said, and the share of rainy days at each, by `fn` (the learner's or the course's)."""
    pc = PERCENT[name] if boldness is None else forecasts(boldness)
    levels = [L for L in LEVELS if (pc == L).any()]
    return levels, [fn(pc.copy(), RAINED.copy(), L) for L in levels]


def rain_share_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["rain_share"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])

    def make():
        out = []
        for name in ("careful", "bold"):
            levels, shares = shares_of(fn, name)
            shares = [_finite(s) for s in shares]
            if any(s is None or not 0 <= s <= 1 for s in shares):
                return None
            out.append((levels, shares))
        return out

    got = _call(make)
    if not isinstance(got, list):
        return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])
    (lc, sc), (lb, sb) = got
    panel = _calibration_panel([(lc, sc, False), (lb, sb, True)], lang)
    say = w["say"].format(c=percent(sc[lc.index(70)], lang), b=percent(sb[lb.index(100)], lang),
                          z=percent(sb[lb.index(0)], lang))
    return yours.figure(w["title"], head + _svg([panel], w["alt"], lang) + _note(say), alt=w["title"])


BOLD_TEXT = {
    "en": {"title": "The bold forecaster's calibration diagram",
           "alt": "A calibration diagram of the bold forecaster: open dots under the dashed diagonal on the right and over it on the left.",
           "note": "Open dots: for every forecast of the bold forecaster, the share of those days on which it rained. Dashed: what was said is what happened."},
    "nl": {"title": "Het kalibratiediagram van de stellige voorspeller",
           "alt": "Een kalibratiediagram van de stellige voorspeller: open stippen onder de gestreepte diagonaal rechts en erboven links.",
           "note": "Open stippen: voor elke voorspelling van de stellige voorspeller het deel van deze dagen waarop het regende. Gestreept: de lijn waarop wat er gezegd werd ook gebeurde."},
}


def bold_html(lang: str) -> str:
    lang = _lang(lang)
    t = BOLD_TEXT[lang]
    levels, shares = shares_of(rain_share, "bold")
    panel = _calibration_panel([(levels, shares, True)], lang)
    return yours.figure(t["title"], _svg([panel], t["alt"], lang) + _note(t["note"]), alt=t["title"])


# --- the block where the learner makes a forecaster bolder -------------------------------------------------------------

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


def boldness_steps() -> list:
    lo, hi, step = RANGE
    return [round(lo + i * step, 1) for i in range(int(round((hi - lo) / step)) + 1)]


def bold_scores(fn=brier) -> list:
    """The Brier score at every boldness of the slider."""
    return [fn(forecasts(b) / 100, RAINED.copy()) for b in boldness_steps()]


EXPLORE_TEXT = {
    "en": {"title": "A forecaster as bold as you like",
           "alt": "Left, the calibration diagram of a forecaster with the chosen boldness; right, the Brier score at every boldness from 0 to 2, with the chosen one marked.",
           "say": "Boldness {b}: Brier score {s}. At 0 the forecaster is the climate forecaster, at 1 the careful one, at 1.6 the bold one.",
           "course": "Drawn with the course's functions; once your `brier` and `rain_share` pass their checks, the picture uses yours.",
           "yours": "Drawn with your `brier` and your `rain_share`.",
           "some": "Drawn with your {mine} and the course's other function."},
    "nl": {"title": "Een voorspeller zo stellig als je wilt",
           "alt": "Links het kalibratiediagram van een voorspeller met de gekozen stelligheid; rechts de Brier score bij elke stelligheid van 0 tot 2, met de gekozen stelligheid gemarkeerd.",
           "say": "Stelligheid {b}: Brier score {s}. Bij 0 is de voorspeller de klimaatvoorspeller, bij 1 de zorgvuldige, bij 1,6 de stellige.",
           "course": "Getekend met de functies van de course. Komen je `brier` en `rain_share` door de check, dan gebruikt de afbeelding je eigen functies.",
           "yours": "Getekend met je `brier` en je `rain_share`.",
           "some": "Getekend met je {mine} en de andere functie van de course."},
}


def explore_html(boldness, lang: str, brier_fn=None, share_fn=None) -> str:
    """The forecaster with `boldness`: its calibration diagram and the Brier score at every boldness, with the
    learner's functions where they pass their checks and work."""
    lang = _lang(lang)
    w, words = EXPLORE_TEXT[lang], WORDS[lang]
    try:
        b = min(boldness_steps(), key=lambda s: abs(s - float(boldness)))
    except (TypeError, ValueError):
        b = 1.0
    scores = None
    if brier_fn is not None:
        got = _call(lambda: [_finite(brier_fn(forecasts(s) / 100, RAINED.copy())) for s in boldness_steps()])
        scores = got if isinstance(got, list) and None not in got else None
    shares = None
    if share_fn is not None:
        got = _call(lambda: shares_of(share_fn, "careful", b))
        if isinstance(got, tuple):
            vals = [_finite(s) for s in got[1]]
            shares = (got[0], vals) if all(v is not None and 0 <= v <= 1 for v in vals) else None
    used = [n for n, v in (("`brier`", scores), ("`rain_share`", shares)) if v is not None]
    scores = scores or bold_scores()
    shares = shares or shares_of(rain_share, "careful", b)
    left = _calibration_panel([(shares[0], shares[1], False)], lang)
    steps = boldness_steps()
    right = chart.Panel((0, 2), (0.14, 0.25), xlabel=words["boldness"], ylabel=words["brier"],
                        xticks=[0, 0.5, 1, 1.5, 2], yticks=[0.15, 0.2, 0.25])
    right.line(steps, scores, "loss", 2.2)
    right.points([b], [scores[steps.index(b)]], "loss", r=5.5)
    say = w["say"].format(b=number(b, lang, 1), s=number(scores[steps.index(b)], lang))
    whose = w["yours"] if len(used) == 2 else (w["some"].format(mine=used[0]) if used else w["course"])
    return yours.figure(w["title"], _svg([left, right], w["alt"], lang) + _note(say) + _note(whose), alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["brier", "brier_each", "rain_share", "bold", "climate"]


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
    if isinstance(v, np.ndarray):
        return _value(v.tolist())
    if isinstance(v, (list, tuple)):
        inner = ", ".join(_value(x) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, (bool, np.bool_)):
        return repr(bool(v))
    if isinstance(v, (float, np.floating)):
        return repr(round(float(v), 6) + 0.0)
    if isinstance(v, np.integer):
        return repr(int(v))
    return repr(v)


def _written(v) -> _Val:
    if isinstance(v, np.ndarray):   # as the learner would write it, so that the call can be tried in a cell
        return _Val(f"np.array({_value(v)})", v)
    return _Val(_value(v), v)


def _show(v):
    if isinstance(v, np.ndarray) and v.size > 12:
        head = ", ".join(_value(x) for x in v.ravel()[:4].tolist())
        size = f"{v.size:,}"
        return {"en": f"an array of {size} values that starts with {head}",
                "nl": f"een array van {size.replace(',', '.')} waarden, beginnend met {head}"}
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

# exercise 1: brier. The first week of the careful forecaster, then sure and right, 50% every day, sure and wrong,
# and the careful forecaster over three years
WEEK_P = PERCENT["careful"][WEEK] / 100
WEEK_RAINED = RAINED[WEEK].copy()
BRIER_CASES = [
    (_Val("week", WEEK_P), _Val("week_rained", WEEK_RAINED)),
    (_written(np.array([1.0, 0.0, 1.0])), _written(np.array([1, 0, 1]))),
    (_written(np.array([0.5, 0.5, 0.5, 0.5])), _written(np.array([1, 0, 0, 1]))),
    (_written(np.array([0.0, 1.0])), _written(np.array([1, 0]))),
    (_Val("careful", PERCENT["careful"] / 100), _Val("rained", RAINED.copy())),
]

_B_START = "def brier(p, rained):\n    errors = ...\n    return float(errors.mean())\n"
_B = "def brier(p, rained):\n    errors = (p - rained) ** 2\n    return float(errors.mean())\n"
_B_PLAIN = _B.replace("(p - rained) ** 2", "p - rained")
_B_ABS = _B.replace("(p - rained) ** 2", "abs(p - rained)")
_B_SUM = _B.replace("errors.mean()", "errors.sum()")
_B_PERCENT = _B.replace("(p - rained) ** 2", "(100 * p - rained) ** 2")
_B_ROOT = _B.replace("float(errors.mean())", "float(errors.mean() ** 0.5)")

# exercise 2: brier_each. The three forecasters over three years, then a small case of two rows, one row, and the
# three forecasters' first week
SMALL_P = np.array([[0.9, 0.2, 0.6], [0.5, 0.5, 0.5]])
SMALL_RAINED = np.array([1, 0, 0])
EACH_CASES = [
    (_Val("p", P.copy()), _Val("rained", RAINED.copy())),
    (_written(SMALL_P), _written(SMALL_RAINED)),
    (_written(np.array([[0.7, 0.1, 0.4, 1.0]])), _written(np.array([1, 0, 0, 1]))),
    (_Val("p_week", P[:, WEEK].copy()), _Val("week_rained", WEEK_RAINED)),
]

_E_START = "def brier_each(p, rained):\n    errors = ...\n    return ...\n"
_E = "def brier_each(p, rained):\n    errors = (p - rained) ** 2\n    return errors.mean(axis=1)\n"
_E_COLUMNS = _E.replace("axis=1", "axis=0")
_E_ONE = _E.replace("errors.mean(axis=1)", "errors.mean()")
_E_PLAIN = _E.replace("(p - rained) ** 2", "p - rained")
_E_SUM = _E.replace("errors.mean(axis=1)", "errors.sum(axis=1)")
_E_ERRORS = _E.replace("errors.mean(axis=1)", "errors")

# exercise 3: rain_share. The careful forecaster at 70%, then the bold one at 100% and at 0%, the climate forecaster
# at 40%, and a small case
SMALL_PERCENT = np.array([70, 70, 30, 70, 30])
SMALL_OUT = np.array([1, 0, 0, 1, 1])
SHARE_CASES = [
    (_Val("careful", PERCENT["careful"].copy()), _Val("rained", RAINED.copy()), _written(70)),
    (_Val("bold", PERCENT["bold"].copy()), _Val("rained", RAINED.copy()), _written(100)),
    (_Val("bold", PERCENT["bold"].copy()), _Val("rained", RAINED.copy()), _written(0)),
    (_Val("climate", PERCENT["climate"].copy()), _Val("rained", RAINED.copy()), _written(40)),
    (_written(SMALL_PERCENT), _written(SMALL_OUT), _written(30)),
]

_S_START = "def rain_share(percent, rained, level):\n    days = ...\n    return float(...)\n"
_S = "def rain_share(percent, rained, level):\n    days = percent == level\n    return float(rained[days].mean())\n"
_S_ABOVE = _S.replace("percent == level", "percent >= level")
_S_COUNT = _S.replace("rained[days].mean()", "rained[days].sum()")
_S_DAYS = _S.replace("rained[days].mean()", "days.mean()")
_S_FORECAST = _S.replace("rained[days].mean()", "percent[days].mean()")
_S_ALL = _S.replace("rained[days].mean()", "rained.mean()")


def _is_nan(got, text_) -> bool:
    return isinstance(got, (float, np.floating)) and math.isnan(float(got))


EXERCISES = {
    "brier": FunctionBox(
        name="brier",
        picture=brier_picture,
        function="brier",
        names={"np": np},
        start=_B_START,
        solution=_B,
        show=_show,
        visible=BRIER_CASES[:1],
        hidden=BRIER_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("plain", wrong=_B_PLAIN,
                    en="`{call}` gives {got}, and it should give {want}: the mean of the plain differences. On a rainy day called 30%, `p - rained` is −0.7, a negative cost, so days that are too low cancel days that are too high. What makes every difference count as a cost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gemiddelde van de verschillen zelf. Op een regendag met 30% is `p - rained` gelijk aan −0,7, een negatieve kost, en te lage dagen heffen dan te hoge dagen op. Waardoor telt elk verschil als een kost?"),
            Mistake("abs", wrong=_B_ABS,
                    en="`{call}` gives {got}, and it should give {want}: the mean of the differences without their sign. The Brier score squares each difference; how do you square in Python?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gemiddelde van de verschillen zonder teken. De Brier score neemt het kwadraat van elk verschil; hoe neem je een kwadraat in Python?"),
            Mistake("sum", wrong=_B_SUM,
                    en="`{call}` gives {got}, and it should give {want}: the sum of the squared differences. The Brier score is a mean, so that a week and three years give numbers on the same scale; which method of an array gives the mean?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de som van de kwadratische verschillen. De Brier score is een gemiddelde, zodat een week en drie jaar getallen op dezelfde schaal geven; welke methode van een array geeft het gemiddelde?"),
            Mistake("percent", wrong=_B_PERCENT,
                    en="`{call}` gives {got}, and it should give {want}: you turn the forecasts back into percentages. `p` is already a number between 0 and 1, like `rained`; can you take the difference of the two as they are?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je maakt van de voorspellingen weer percentages. `p` is al een getal tussen 0 en 1, net als `rained`; kun je het verschil van de twee direct nemen?"),
            Mistake("root", wrong=_B_ROOT,
                    en="`{call}` gives {got}, and it should give {want}: the square root of the mean. The Brier score stops at the mean of the squared differences; can you give back that mean itself?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de wortel uit het gemiddelde. De Brier score stopt bij het gemiddelde van de kwadratische verschillen; kun je dat gemiddelde zelf teruggeven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: the squared difference between forecast and outcome, for every day at once.",
                      "nl": "Vervang de `...`: het kwadratische verschil tussen voorspelling en uitkomst, voor alle dagen tegelijk."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(p, rained)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p, rained)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `errors` hold, for every day, the difference between `p` and `rained`, squared?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `errors` voor elke dag het verschil tussen `p` en `rained`, in het kwadraat?"},
            "almost": {"en": "Right for the first week. But `{call}` gives {got}, and it should give {want}. Does your function work for any number of days?",
                       "nl": "Goed voor de eerste week. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aantal dagen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line of the start code?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel van de startcode?"},
            "correct": {"en": "Right: the first week scores 0.177. Day 3 was called 100% and it rained, so it costs nothing; day 6 was called 80% and stayed dry, and costs 0.64. In the picture, each bar is your function on one day.",
                        "nl": "Goed: de eerste week scoort 0,177. Dag 3 kreeg 100% en het regende: deze dag kost niets; dag 6 kreeg 80% en bleef droog, en kost 0,64. In de afbeelding is elke staaf je functie op één dag."},
        },
    ),
    "brier_each": FunctionBox(
        name="brier_each",
        picture=brier_each_picture,
        function="brier_each",
        names={"np": np},
        start=_E_START,
        solution=_E,
        show=_show,
        visible=EACH_CASES[:1],
        hidden=EACH_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("columns", wrong=_E_COLUMNS,
                    en="`{call}` gives {got}, and it should give {want}: one number per day, the mean down every column. The forecasters are the rows; along which axis do you go to get one number per row?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één getal per dag, het gemiddelde langs elke kolom omlaag. De voorspellers zijn de rijen; langs welke axis ga je voor één getal per rij?"),
            Mistake("one-number", wrong=_E_ONE,
                    en="`{call}` gives {got}, and it should give {want}: one number for all the forecasters together. The check wants a score per forecaster; which keyword argument of `.mean()` keeps the rows apart?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één getal voor alle voorspellers samen. De check wil een score per voorspeller; welk keyword-argument van `.mean()` houdt de rijen apart?"),
            Mistake("plain", wrong=_E_PLAIN,
                    en="`{call}` gives {got}, and it should give {want}: the mean of the plain differences per row. Days that are too high and too low cancel each other out; what makes every difference a cost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gemiddelde van de verschillen zelf, per rij. Te hoge en te lage dagen heffen elkaar dan op; waardoor wordt elk verschil een kost?"),
            Mistake("sum", wrong=_E_SUM,
                    en="`{call}` gives {got}, and it should give {want}: the sum of every row. A Brier score is a mean over the days; which method gives that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de som van elke rij. Een Brier score is een gemiddelde over de dagen; welke methode geeft dat?"),
            Mistake("errors", wrong=_E_ERRORS,
                    en="`{call}` gives {got}, and it should give {want}: the squared differences themselves, one for every day of every forecaster. What do you do with each row to get one score?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de kwadratische verschillen zelf, één voor elke dag van elke voorspeller. Wat doe je met elke rij om één score te krijgen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the squared differences, and the mean of every row.",
                      "nl": "Vervang de twee keer `...`: de kwadratische verschillen, en het gemiddelde van elke rij."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(p, rained)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p, rained)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function square the difference of every day, and take the mean along each row?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt je functie het kwadraat van het verschil op elke dag, en het gemiddelde langs elke rij?"},
            "almost": {"en": "Right for the three forecasters over three years. But `{call}` gives {got}, and it should give {want}. Does your function work for any number of rows and days?",
                       "nl": "Goed voor de drie voorspellers over drie jaar. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aantal rijen en dagen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give an array. Does it end with a `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een array zijn. Eindigt je functie met een `return`?"},
            "correct": {"en": "Right: climate 0.240, careful 0.152 and bold 0.163. The careful forecaster is best, and the climate forecaster, with its 40% every day, scores almost as badly as 50% every day.",
                        "nl": "Goed: klimaat 0,240, zorgvuldig 0,152 en stellig 0,163. De zorgvuldige voorspeller is het best. De klimaatvoorspeller zegt elke dag 40% en scoort bijna even slecht als elke dag 50%."},
        },
    ),
    "rain_share": FunctionBox(
        name="rain_share",
        picture=rain_share_picture,
        function="rain_share",
        names={"np": np},
        start=_S_START,
        solution=_S,
        show=_show,
        visible=SHARE_CASES[:1],
        hidden=SHARE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("above", wrong=_S_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: the share of rainy days among all the days called `level` or more. The check wants only the days with exactly that forecast; which comparison picks them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het deel van de regendagen onder alle dagen met `level` of meer. De check wil alleen de dagen met precies deze voorspelling; welke vergelijking kiest deze dagen?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: the number of rainy days with this forecast. A share is that number divided by the number of those days; which method does both at once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het aantal regendagen met deze voorspelling. Een aandeel is dat aantal gedeeld door het aantal van deze dagen; welke methode doet beide in één keer?"),
            Mistake("days", wrong=_S_DAYS,
                    en="`{call}` gives {got}, and it should give {want}: the share of all days on which the forecaster said `level`. Which array says whether it rained on those days?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het deel van alle dagen waarop de voorspeller `level` zei. Welke array zegt of het op deze dagen regende?"),
            Mistake("forecast", wrong=_S_FORECAST,
                    en="`{call}` gives {got}, and it should give {want}: the mean forecast on those days, which is `level` itself. What happened on those days is in another array; which one?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de gemiddelde voorspelling op deze dagen, en dat is `level` zelf. Wat er op deze dagen gebeurde staat in een andere array; welke?"),
            Mistake("all", wrong=_S_ALL,
                    en="`{call}` gives {got}, and it should give {want}: the share of rainy days over all the days, whatever the forecast. How do you keep only the days of the mask `days`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het deel van de regendagen over alle dagen, wat de voorspelling ook was. Hoe houd je alleen de dagen van de mask `days`?"),
            Mistake("empty", matches=_is_nan,
                    en="`{call}` gives `nan`, not a number: the mean of no days at all. Does `days` compare `percent` with `level`, so that it is `True` on the days with that forecast?",
                    nl="`{call}` geeft `nan`, geen getal: het gemiddelde van helemaal geen dagen. Vergelijkt `days` de array `percent` met `level`, zodat de mask `True` is op de dagen met deze voorspelling?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the mask of the days with the forecast `level`, and the mean of `rained` on those days.",
                      "nl": "Vervang de twee keer `...`: de mask van de dagen met de voorspelling `level`, en het gemiddelde van `rained` op deze dagen."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(percent, rained, level)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(percent, rained, level)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `days` pick the days on which `percent` equals `level`, and does your function take the mean of `rained` on those days?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Kiest `days` de dagen waarop `percent` gelijk is aan `level`, en neemt je functie het gemiddelde van `rained` op deze dagen?"},
            "almost": {"en": "Right for the careful forecaster at 70%. But `{call}` gives {got}, and it should give {want}. Does your function work for any forecaster and any level?",
                       "nl": "Goed voor de zorgvuldige voorspeller bij 70%. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke voorspeller en elk percentage?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line of the start code?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel van de startcode?"},
            "correct": {"en": "Right: on the 77 days called 70%, it rained 55 times: 71%. In the picture, your function gives a dot for every forecast of two forecasters. Which one stays close to the diagonal?",
                        "nl": "Goed: op de 77 dagen met 70% regende het 55 keer: 71%. In de afbeelding geeft je functie een stip voor elke voorspelling van twee voorspellers. Welke blijft dicht bij de diagonaal?"},
        },
    ),
}

CASES = [
    ("brier", _B_START, "empty", None),
    ("brier", _B, "correct", None),
    ("brier", "def brier(p, rained):\n    errors = (p - rained) ** 2\n    return float(...)\n", "wrong", "dots-left"),
    ("brier", _B_PLAIN, "wrong", "plain"),
    ("brier", _B_ABS, "wrong", "abs"),
    ("brier", _B_SUM, "wrong", "sum"),
    ("brier", _B_PERCENT, "wrong", "percent"),
    ("brier", _B_ROOT, "wrong", "root"),
    ("brier", "def brier(p, rained):\n    return float(np.mean((rained - p) ** 2))\n", "correct", None),
    ("brier", "def brier(p, rained):\n    total = 0.0\n    for i in range(len(p)):\n        total += (p[i] - rained[i]) ** 2\n    return total / len(p)\n", "correct", None),
    ("brier", _B.replace("errors.mean()", "errors.sum() / 7"), "almost", None),
    ("brier", _B.replace("** 2", "** 3"), "wrong", None),
    ("brier_each", _E_START, "empty", None),
    ("brier_each", _E, "correct", None),
    ("brier_each", "def brier_each(p, rained):\n    errors = (p - rained) ** 2\n    return ...\n", "wrong", "dots-left"),
    ("brier_each", _E_COLUMNS, "wrong", "columns"),
    ("brier_each", _E_ONE, "wrong", "one-number"),
    ("brier_each", _E_PLAIN, "wrong", "plain"),
    ("brier_each", _E_SUM, "wrong", "sum"),
    ("brier_each", _E_ERRORS, "wrong", "errors"),
    ("brier_each", "def brier_each(p, rained):\n    return np.mean((p - rained) ** 2, axis=1)\n", "correct", None),
    ("brier_each", "def brier_each(p, rained):\n    scores = []\n    for row in p:\n        scores.append(np.mean((row - rained) ** 2))\n    return scores\n", "correct", None),
    ("brier_each", _E.replace("errors.mean(axis=1)", "errors.sum(axis=1) / 1095"), "almost", None),
    ("brier_each", _E.replace("** 2", "** 4"), "wrong", None),
    ("rain_share", _S_START, "empty", None),
    ("rain_share", _S, "correct", None),
    ("rain_share", "def rain_share(percent, rained, level):\n    days = percent == level\n    return float(...)\n", "wrong", "dots-left"),
    ("rain_share", _S_ABOVE, "wrong", "above"),
    ("rain_share", _S_COUNT, "wrong", "count"),
    ("rain_share", _S_DAYS, "wrong", "days"),
    ("rain_share", _S_FORECAST, "wrong", "forecast"),
    ("rain_share", _S_ALL, "wrong", "all"),
    ("rain_share", _S.replace("percent == level", "rained == level"), "wrong", "empty"),
    ("rain_share", "def rain_share(percent, rained, level):\n    return float(np.mean(rained[percent == level]))\n", "correct", None),
    ("rain_share", "def rain_share(percent, rained, level):\n    days = percent == level\n    return float(rained[days].sum() / days.sum())\n", "correct", None),
    ("rain_share", _S.replace("rained[days].mean()", "rained[days].sum() / 77"), "almost", None),
    ("rain_share", _S.replace("rained[days].mean()", "rained[days].mean() / 2"), "wrong", None),
]
