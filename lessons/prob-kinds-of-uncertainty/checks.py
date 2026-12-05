# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson prob-kinds-of-uncertainty: a thumbtack dropped many times, the spread of the estimated share
(epistemic uncertainty) beside the spread of one drop (aleatoric uncertainty), and a logistic regression for the 4s and
9s of the course's QMNIST sample that answers with a prediction set; spread_of_estimates, predicted_spread and
prediction_set, the functions the learner writes, and their pictures.

The thumbtack lands point up with probability 0.6. The spread of one drop is sqrt(p(1 - p)), about 0.49; the spread of
the share in n drops is that divided by sqrt(n). The digits are the 4s and 9s of data/qmnist-small.npz, each image
shrunk to 14 by 14 pixels (the mean of every 2 by 2 block) and divided by 255; a logistic regression learns from them
in 200 steps of gradient descent with a learning rate of 1, starting from zero weights. The code and the pictures are
the course's own."""
import ast
import contextlib
import copy
import functools
import html
import io
import math

import numpy as np

from everything_ai import chart, check, paths, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the thumbtack -----------------------------------------------------------------------------------------------------

TACK = 0.6                                  # the share of drops that land point up
SIZES = (1, 3, 10, 30, 100, 300, 1000)      # the numbers of drops in the pictures of exercises 1 and 2
REPEATS = 1000                              # experiments per number of drops in those pictures
SEED = 7                                    # their seed
ROWS = (10, 100, 1000)                      # the numbers of drops in the picture of the idea
ROW_SEEDS = (11, 12, 13)                    # their seeds


def spread_of_estimates(p, n, repeats, seed):
    """The course's solution of exercise 1: the standard deviation of the share of point-up drops, estimated in
    `repeats` experiments of `n` drops each."""
    rng = np.random.default_rng(seed)
    drops = rng.random((repeats, n)) < p
    estimates = drops.mean(axis=1)
    return estimates.std()


def predicted_spread(p, n):
    """The course's solution of exercise 2: the spread of one drop, divided by the square root of the number of
    drops."""
    outcome_spread = (p * (1 - p)) ** 0.5
    return outcome_spread / n ** 0.5


def prediction_set(ranked, mass):
    """The course's solution of exercise 3: the labels from most likely down, while their probabilities together are
    still below `mass`."""
    chosen = []
    total = 0
    for label, p in ranked:
        if total < mass:
            chosen.append(label)
            total = total + p
    return chosen


@functools.cache
def estimates(n: int, seed: int) -> tuple:
    """The estimated shares of REPEATS experiments of n drops, for the picture of the idea."""
    rng = np.random.default_rng(seed)
    return tuple(float(v) for v in (rng.random((REPEATS, n)) < TACK).mean(axis=1))


@functools.cache
def simulated() -> tuple:
    """The course's spread of the estimate for every number of drops in SIZES."""
    return tuple(float(spread_of_estimates(TACK, n, REPEATS, SEED)) for n in SIZES)


# --- the digits --------------------------------------------------------------------------------------------------------

DATA = "data/qmnist-small.npz"           # see data/README.md
FIRST, SECOND = 4, 9                     # the two digits; the model gives the probability of SECOND
STEPS, RATE = 200, 1.0                   # gradient descent of every model
MODELS = 5                               # models in the block where the learner sets the number of training images
TRAIN_SIZES = (20, 50, 100, 200, 400, 600)
MASS = 0.9                               # the mass of every prediction set in the pictures
SHOWN = (1, 7, 6, 3, 151, 110, 77, 16)   # the digits in the pictures: places among the 4s and 9s of the test images


def _small(images) -> np.ndarray:
    """Images of 28 by 28 as rows of 14 by 14: the mean of every 2 by 2 block, from 0 to 1."""
    return np.asarray(images, dtype=float).reshape(-1, 14, 2, 14, 2).mean(axis=(2, 4)).reshape(-1, 196) / 255


@functools.cache
def digits() -> dict:
    """The 4s and 9s of the course's QMNIST sample: the training rows, 1.0 for a 9, the test rows, their digits, and
    the test images as 28 by 28 from 0 to 1 for the pictures."""
    with np.load(paths.ROOT / DATA) as d:
        train_images, train_labels = d["train_images"], d["train_labels"]
        test_images, test_labels = d["test_images"], d["test_labels"]
    keep, keep_test = np.isin(train_labels, (FIRST, SECOND)), np.isin(test_labels, (FIRST, SECOND))
    return {"x": _small(train_images[keep]), "y": (train_labels[keep] == SECOND).astype(float),
            "test_x": _small(test_images[keep_test]), "test_digits": tuple(int(v) for v in test_labels[keep_test]),
            "images": test_images[keep_test].reshape(-1, 28, 28) / 255}


def _train(x, y) -> tuple:
    """A logistic regression: STEPS steps of gradient descent on the cross-entropy, from zero weights."""
    w, b = np.zeros(x.shape[1]), 0.0
    for _ in range(STEPS):
        p = 1 / (1 + np.exp(-(x @ w + b)))
        g = p - y
        w = w - RATE * (x.T @ g) / len(y)
        b = b - RATE * float(g.mean())
    return w, b


def _p_second(model, x) -> tuple:
    w, b = model
    return tuple(float(v) for v in 1 / (1 + np.exp(-(x @ w + b))))


@functools.cache
def full_probs() -> tuple:
    """The probability of a 9 for every test digit, from the model that learned from all the training images."""
    d = digits()
    return _p_second(_train(d["x"], d["y"]), d["test_x"])


@functools.cache
def ensemble(n: int) -> tuple:
    """For every one of MODELS models, each learning from its own random n training images, the probability of a 9
    for every test digit."""
    d = digits()
    rng = np.random.default_rng(1000 + n)
    out = []
    for _ in range(MODELS):
        pick = rng.choice(len(d["y"]), n, replace=False)
        out.append(_p_second(_train(d["x"][pick], d["y"][pick]), d["test_x"]))
    return tuple(out)


def spread_between(n: int) -> float:
    """How far the highest and the lowest of the models' probabilities lie apart, on average over the test digits."""
    rows = np.array(ensemble(n))
    return float((rows.max(axis=0) - rows.min(axis=0)).mean())


def ranked(p_second: float) -> list:
    """The two digits with their probabilities, the most likely first."""
    if p_second >= 0.5:
        return [(SECOND, p_second), (FIRST, 1 - p_second)]
    return [(FIRST, 1 - p_second), (SECOND, p_second)]


def course_sets(probs, mass: float = MASS) -> list:
    return [prediction_set(ranked(p), mass) for p in probs]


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


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


WORDS = {
    "en": {"drops": "{n} drops", "share": "estimated share", "log": "drops (log scale)", "spread": "spread",
           "one_drop": "one drop", "or": " or ", "nothing": "nothing", "p_second": "probability of a 9", "model": "model"},
    "nl": {"drops": "{n} worpen", "share": "geschat aandeel", "log": "worpen (logaritmische schaal)", "spread": "spreiding",
           "one_drop": "één worp", "or": " of ", "nothing": "niets", "p_second": "kans op een 9", "model": "model"},
}


def _count(n: int, lang: str) -> str:
    """A whole number with a thousands separator: 1,000 in English, 1.000 in Dutch."""
    out = f"{n:,}"
    return out.replace(",", ".") if lang == "nl" else out


IDEA_TEXT = {
    "en": {"title": "A thousand estimates, three sizes",
           "alt": "Three rows of bars, for 10, 100 and 1,000 drops: how often each estimated share came out in 1,000 experiments, with a dashed line at the true share 0.6. The bars close in on 0.6 as the number of drops grows.",
           "note": "Orange: how often each estimated share of point-up drops came out, in 1,000 experiments per row. Dashed: the true share, 0.6. The spread of the estimates is {a} at 10 drops, {b} at 100 and {c} at 1,000: the epistemic uncertainty shrinks. Every next drop still lands point up with probability 0.6."},
    "nl": {"title": "Duizend schattingen, drie groottes",
           "alt": "Drie rijen staven, voor 10, 100 en 1.000 worpen: hoe vaak elk geschat aandeel uitkwam in 1.000 experimenten, met een gestreepte lijn bij het echte aandeel 0,6. Hoe meer worpen, hoe dichter de staven bij 0,6 staan.",
           "note": "Oranje: hoe vaak elk geschat aandeel worpen met de punt omhoog uitkwam, in 1.000 experimenten per rij. Gestreept: het echte aandeel, 0,6. De spreiding van de schattingen is {a} bij 10 worpen, {b} bij 100 en {c} bij 1.000: de epistemische onzekerheid krimpt. Elke volgende worp landt nog steeds met kans 0,6 met de punt omhoog."},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    w, t = WORDS[lang], IDEA_TEXT[lang]
    p = chart.Panel((0, 1), (-0.15, 3.0), xlabel=w["share"], xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[])
    spreads = []
    for row, (n, seed) in enumerate(zip(ROWS, ROW_SEEDS)):
        values = np.array(estimates(n, seed))
        spreads.append(float(values.std()))
        counts = np.bincount(np.clip(np.round(values * 50).astype(int), 0, 50), minlength=51)
        base = 2 - row
        for k, c in enumerate(counts):
            if c:
                p.rect(k / 50 - 0.009, base, k / 50 + 0.009, base + 0.72 * c / counts.max(), "param", solid=True)
        p.text(0.02, base + 0.84, w["drops"].format(n=_count(n, lang)), "ink-2", anchor="start")
    p.line([TACK, TACK], [-0.15, 3.0], "ink-3", 1.4, dashed=True)
    note = t["note"].format(**{k: number(s, lang, 3) for k, s in zip("abc", spreads)})
    return yours.figure(t["title"], _svg([p], t["alt"], lang, height=270) + _note(note), alt=t["title"])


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


def _set_of(v) -> tuple | None:
    """v as a tuple of the two digits, each at most once, or None."""
    if not isinstance(v, (list, tuple, set)):
        return None
    out = []
    for x in v:
        if isinstance(x, bool) or not isinstance(x, (int, np.integer)) or int(x) not in (FIRST, SECOND) or int(x) in out:
            return None
        out.append(int(x))
    return tuple(out)


def _sets_with(fn, probs) -> list | None:
    """The learner's prediction set for every probability, as tuples, or None."""
    out = []
    for p in probs:
        s = _set_of(fn(ranked(p), MASS))
        if s is None:
            return None
        out.append(s)
    return out


def _cells(sets: list, lang: str, numbered: bool = True) -> str:
    """The SHOWN digits, each with its set under it: in ink when the right digit is in the set, in the color of
    mistakes when it is not."""
    d, w = digits(), WORDS[lang]
    cells = []
    for k, (i, s) in enumerate(zip(SHOWN, sets), 1):
        right = d["test_digits"][i] in s
        words = w["or"].join(str(x) for x in s) if s else w["nothing"]
        tint = "var(--ea-ink)" if right else "var(--ea-loss-text)"
        number_ = (f'<div style="font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-3)">{k}</div>'
                   if numbered else "")
        cells.append(f'<div style="flex:0 0 auto;min-width:46px;display:flex;flex-direction:column;align-items:center">'
                     f'{number_}{yours._png(d["images"][i], 40) or ""}<div style="font-family:var(--ea-font-ui);'
                     f'font-size:12px;line-height:1.25;margin-top:3px;white-space:nowrap;color:{tint}">'
                     f'{html.escape(words)}</div></div>')
    return f'<div style="display:flex;flex-wrap:wrap;gap:8px 4px;margin:0.3rem 0">{"".join(cells)}</div>'


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "spread_of_estimates": {"title": "Your spread_of_estimates from 1 to 1,000 drops",
                                "alt": "Orange dots joined by a line: the spread of the estimated share, as your spread_of_estimates works it out, for 1 to 1,000 drops on a log scale; a dashed gray line at 0.49 for the spread of one drop.",
                                "head": "Orange: your `spread_of_estimates(0.6, n, 1000, 7)` for every n, on a log scale. Dashed: the spread of one drop, 0.49.",
                                "say": "From 1 to 1,000 drops, your spread goes from {a} to {b}; one drop keeps a spread of 0.49.",
                                "none": "Your `spread_of_estimates` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "predicted_spread": {"title": "Your predicted_spread beside the simulation",
                             "alt": "An orange line: the spread that your predicted_spread predicts for 1 to 1,000 drops, on a log scale; open orange dots: the spread that the simulation measures at seven numbers of drops.",
                             "head": "Line: your `predicted_spread(0.6, n)`. Open dots: the simulated spread of exercise 1, worked out with the course's code.",
                             "say": "At 100 drops, your line gives {a} and the simulation {b}.",
                             "match": "The line goes through all seven dots: dividing by √n predicts the simulation.",
                             "none": "Your `predicted_spread` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "prediction_set": {"title": "Your prediction_set for eight digits",
                           "alt": "Eight handwritten digits, fours and nines, each with the prediction set that your prediction_set makes at a mass of 0.9 under it.",
                           "head": "The course's logistic regression gives every digit a probability of a 9; your `prediction_set` turns that into a set, at a mass of 0.9. In purple: the right digit is not in the set.",
                           "say": "Over all {n} test digits, your sets hold the right digit {k} times; {two} sets have two digits, and {one} have one.",
                           "none": "Your `prediction_set` stops with an error, takes too long or gives no list of digits: there is nothing to draw yet."},
    },
    "nl": {
        "spread_of_estimates": {"title": "Je spread_of_estimates van 1 tot 1.000 worpen",
                                "alt": "Oranje punten verbonden door een lijn: de spreiding van het geschatte aandeel, berekend met je spread_of_estimates, voor 1 tot 1.000 worpen op een logaritmische schaal; een gestreepte grijze lijn bij 0,49 voor de spreiding van één worp.",
                                "head": "Oranje: je `spread_of_estimates(0.6, n, 1000, 7)` voor elke n, op een logaritmische schaal. Gestreept: de spreiding van één worp, 0,49.",
                                "say": "Van 1 tot 1.000 worpen gaat je spreiding van {a} naar {b}; één worp houdt een spreiding van 0,49.",
                                "none": "Je `spread_of_estimates` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "predicted_spread": {"title": "Je predicted_spread naast de simulatie",
                             "alt": "Een oranje lijn: de spreiding volgens je predicted_spread voor 1 tot 1.000 worpen, op een logaritmische schaal; open oranje punten: de spreiding gemeten in de simulatie bij zeven aantallen worpen.",
                             "head": "Lijn: je `predicted_spread(0.6, n)`. Open punten: de gesimuleerde spreiding uit oefening 1, berekend met de code van de course.",
                             "say": "Bij 100 worpen geeft je lijn {a} en de simulatie {b}.",
                             "match": "De lijn gaat door alle zeven punten: delen door √n voorspelt de simulatie.",
                             "none": "Je `predicted_spread` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "prediction_set": {"title": "Je prediction_set voor acht cijfers",
                           "alt": "Acht handgeschreven cijfers, vieren en negens, elk met de set van je prediction_set bij een kansmassa van 0,9 eronder.",
                           "head": "De logistische regressie van de course geeft elk cijfer een kans op een 9; je `prediction_set` maakt daar een set van, bij een kansmassa van 0,9. In paars: het juiste cijfer zit niet in de set.",
                           "say": "Over alle {n} testcijfers bevatten je sets {k} keer het juiste cijfer; {two} sets hebben twee cijfers, en {one} hebben er één.",
                           "none": "Je `prediction_set` stopt met een fout, duurt te lang of geeft geen lijst met cijfers: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def _log_panel(lang: str) -> chart.Panel:
    words = WORDS[lang]
    return chart.Panel((0.8, 1300), (0, 0.56), xlabel=words["log"], ylabel=words["spread"], xlog=True,
                       yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5])


def spread_of_estimates_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = PICTURE_TEXT[lang]["spread_of_estimates"], WORDS[lang]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(TACK, n, REPEATS, SEED)) for n in SIZES])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    one = predicted_spread(TACK, 1)
    p = _log_panel(lang)
    p.line([0.8, 1300], [one, one], "ink-3", 1.4, dashed=True)
    p.text(1.6, one + 0.03, words["one_drop"], "ink-2", anchor="start")
    shown = [min(max(v, 0.0), 0.55) for v in got]
    p.line(SIZES, shown, "param", 2.0)
    p.points(SIZES, shown, "param", r=4.4)
    say = w["say"].format(a=number(got[0], lang), b=number(got[-1], lang, 3))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


CURVE = tuple(round(10 ** (k / 20), 4) for k in range(61))   # 1 to 1,000 drops, evenly on a log scale


def predicted_spread_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["predicted_spread"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(TACK, n)) for n in CURVE])
    at = _call(lambda: [_finite(fn(TACK, n)) for n in SIZES])
    if not isinstance(got, list) or None in got or not isinstance(at, list) or None in at:
        return _none(w, head)
    sim = simulated()
    p = _log_panel(lang)
    p.line(CURVE, [min(max(v, 0.0), 0.55) for v in got], "param", 2.2)
    p.points(SIZES, list(sim), "param", r=4.6, hollow=True)
    say = w["say"].format(a=number(at[SIZES.index(100)], lang, 3), b=number(sim[SIZES.index(100)], lang, 3))
    if all(abs(a - s) <= 0.12 * s for a, s in zip(at, sim)):
        say += " " + w["match"]
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def prediction_set_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["prediction_set"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    probs = full_probs()
    sets = _call(lambda: _sets_with(fn, probs))
    if not isinstance(sets, list):
        return _none(w, head)
    truth = digits()["test_digits"]
    say = w["say"].format(n=len(sets), k=sum(t in s for t, s in zip(truth, sets)),
                          two=sum(len(s) == 2 for s in sets), one=sum(len(s) == 1 for s in sets))
    shown = [sets[i] for i in SHOWN]
    return yours.figure(w["title"], head + f'<div role="img" aria-label="{html.escape(w["alt"], quote=True)}">'
                        f'{_cells(shown, lang, numbered=False)}</div>' + _note(say), alt=w["title"])


# --- the block where the learner sets the number of training images ---------------------------------------------------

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


def _size(v) -> int:
    """A slider's value as one of TRAIN_SIZES; the largest for anything else."""
    x = _finite(v)
    if x is None:
        return TRAIN_SIZES[-1]
    return min(TRAIN_SIZES, key=lambda s: abs(s - x))


EXPLORE_TEXT = {
    "en": {"title": "Five models, {n} training images each",
           "alt": "Eight digits with the prediction set of the five models together, and for each digit a row with five blue dots: the probability of a 9 that each model gives.",
           "head": "Each of five logistic regressions learned from its own random {n} of the {all} training images. Top: the set at a mass of 0.9 from their mean probability. Bottom: each dot is the probability of a 9 from one model.",
           "say": "The highest and the lowest of the five probabilities lie {s} apart, on average over the {t} test digits: that spread is the epistemic uncertainty.",
           "course": "Sets made with the course's `prediction_set`; once yours passes its check, the picture uses yours.",
           "yours": "Sets made with your `prediction_set`."},
    "nl": {"title": "Vijf modellen met elk {n} trainingsbeelden",
           "alt": "Acht cijfers met de prediction set van de vijf modellen samen, en voor elk cijfer een rij met vijf blauwe punten: de kans op een 9 volgens elk model.",
           "head": "Elk van vijf logistische regressies leerde van een eigen willekeurige {n} van de {all} trainingsbeelden. Boven: de set bij een kansmassa van 0,9 uit de gemiddelde kans van de vijf. Onder: elk punt is de kans op een 9 volgens één model.",
           "say": "De hoogste en de laagste van de vijf kansen liggen gemiddeld {s} uit elkaar, over de {t} testcijfers: deze spreiding is de epistemische onzekerheid.",
           "course": "Sets gemaakt met de `prediction_set` van de course. Komt je eigen `prediction_set` door de check, dan gebruikt de afbeelding je eigen functie.",
           "yours": "Sets gemaakt met je `prediction_set`."},
}


def explore_html(n, lang: str, set_fn=None) -> str:
    """The five models that learned from n training images each: their probabilities for the SHOWN digits, and the
    sets from their mean, with the learner's prediction_set where it passes its check and works."""
    lang = _lang(lang)
    w, words = EXPLORE_TEXT[lang], WORDS[lang]
    n = _size(n)
    rows = ensemble(n)
    mean = [sum(r[i] for r in rows) / len(rows) for i in SHOWN]
    sets = None
    if set_fn is not None:
        got = _call(lambda: _sets_with(set_fn, mean))
        sets = got if isinstance(got, list) else None
    mine = sets is not None
    sets = sets or [tuple(s) for s in course_sets(mean)]
    p = chart.Panel((-0.1, 1.0), (0.4, len(SHOWN) + 0.6), xlabel=words["p_second"], xticks=[0, 0.25, 0.5, 0.75, 1],
                    yticks=[])
    p.line([0.5, 0.5], [0.4, len(SHOWN) + 0.6], "ink-3", 1.2, dashed=True)
    for k, i in enumerate(SHOWN, 1):
        y = len(SHOWN) + 1 - k
        p.text(-0.06, y - 0.12, str(k), "ink-2")
        p.line([0, 1], [y, y], "ink-3", 0.6)
        p.points([r[i] for r in rows], [y] * len(rows), "pred", r=4.2)
    head = w["head"].format(n=_count(n, lang), all=_count(len(digits()["y"]), lang))
    say = w["say"].format(s=number(spread_between(n), lang), t=len(digits()["test_digits"]))
    body = (_note(head) + _cells(sets, lang) + _svg([p], w["alt"], lang, height=280) + _note(say)
            + _note(w["yours"] if mine else w["course"]))
    title = w["title"].format(n=_count(n, lang))
    return yours.figure(title, body, alt=title)


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["spread_of_estimates", "predicted_spread", "prediction_set", "ambiguous", "new_style"]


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
    if isinstance(v, (list, tuple)):
        inner = ", ".join(_value(x) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, (float, np.floating)):
        return repr(round(float(v), 6) + 0.0)
    if isinstance(v, np.integer):
        return repr(int(v))
    if isinstance(v, np.ndarray):
        return "array of " + str(v.shape)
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

# exercise 1: spread_of_estimates. 100 drops, then 10, 1,000, a fair thumbtack with 25 drops, a share of 0.9, and one drop
SPREAD_CASES = [(0.6, 100, 1000, 1), (0.6, 10, 1000, 2), (0.6, 1000, 500, 3), (0.5, 25, 2000, 4), (0.9, 50, 1000, 5),
                (0.6, 1, 1000, 6)]
_S_START = ("import numpy as np\n\n\ndef spread_of_estimates(p, n, repeats, seed):\n"
            "    rng = np.random.default_rng(seed)\n"
            "    drops = rng.random((repeats, n)) < p   # one row per experiment of n drops\n"
            "    estimates = ...                        # the share of point-up drops in each row\n"
            "    return estimates.std()\n")
_S = _S_START.replace("estimates = ...", "estimates = drops.mean(axis=1)")
_S_COLUMNS = _S.replace("drops.mean(axis=1)", "drops.mean(axis=0)")
_S_ALL = _S.replace("drops.mean(axis=1)", "drops.mean()")
_S_COUNT = _S.replace("drops.mean(axis=1)", "drops.sum(axis=1)")
_S_DROPS = _S.replace("drops.mean(axis=1)", "drops")
_S_ROW_STD = _S.replace("drops.mean(axis=1)", "drops.std(axis=1)")

# exercise 2: predicted_spread. The same numbers of drops and shares as exercise 1
PREDICT_CASES = [(0.6, 100), (0.6, 10), (0.6, 1000), (0.5, 25), (0.9, 50), (0.6, 1)]
_P_START = ("def predicted_spread(p, n):\n"
            "    outcome_spread = (p * (1 - p)) ** 0.5   # the spread of one drop: it stays\n"
            "    return ...                               # the spread of the share in n drops\n")
_P = _P_START.replace("return ...", "return outcome_spread / n ** 0.5")
_P_BY_N = _P.replace("outcome_spread / n ** 0.5", "outcome_spread / n")
_P_TIMES = _P.replace("outcome_spread / n ** 0.5", "outcome_spread * n ** 0.5")
_P_STAYS = _P.replace("outcome_spread / n ** 0.5", "outcome_spread")
_P_SQUARE = _P.replace("outcome_spread / n ** 0.5", "p * (1 - p) / n")
_P_ROOT = _P.replace("outcome_spread / n ** 0.5", "1 / n ** 0.5")

# exercise 3: prediction_set. An unsure 9, then a sure 4, three labels that reach the mass exactly, two labels that reach
# it exactly, three labels that all count, one label, and a low mass
WEATHER = [("sun", 0.5), ("clouds", 0.25), ("rain", 0.25)]
SET_CASES = [([(9, 0.8), (4, 0.2)], 0.9), ([(4, 0.97), (9, 0.03)], 0.9), (WEATHER, 0.75), ([(9, 0.8), (4, 0.2)], 0.8),
             ([(7, 0.6), (1, 0.3), (9, 0.1)], 0.95), ([(3, 1.0)], 0.9), ([(9, 0.55), (4, 0.45)], 0.5)]
_C_START = ("def prediction_set(ranked, mass):\n    chosen = []\n    total = 0\n"
            "    for label, p in ranked:   # the most likely label first\n"
            "        if ...:               # not enough probability yet\n"
            "            chosen.append(label)\n"
            "            total = ...\n    return chosen\n")
_C = _C_START.replace("if ...:", "if total < mass:").replace("total = ...", "total = total + p")
_C_EQUAL = _C.replace("total < mass", "total <= mass")
_C_OWN = _C.replace("total < mass", "p < mass")
_C_RESET = _C.replace("total = total + p", "total = p")
_C_ABOVE = _C.replace("total < mass", "total > mass")
_C_REST = _C.replace("total < mass", "total < 1 - mass")

EXERCISES = {
    "spread_of_estimates": FunctionBox(
        name="spread_of_estimates",
        picture=spread_of_estimates_picture,
        function="spread_of_estimates",
        start=_S_START,
        solution=_S,
        show=_show,
        visible=SPREAD_CASES[:1],
        hidden=SPREAD_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("columns", wrong=_S_COLUMNS,
                    en="`{call}` gives {got}, and it should give {want}: the mean of every column, so the share at each drop over all the experiments. One experiment is one row of `drops`; which axis goes along a row?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gemiddelde van elke kolom, het aandeel bij elke worp over alle experimenten. Eén experiment is één rij van `drops`; welke axis loopt langs een rij?"),
            Mistake("all", wrong=_S_ALL,
                    en="`{call}` gives {got}, and it should give {want}: one share for the whole table, and one number has no spread. You need one share per experiment; how do you take the mean of every row?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één aandeel voor de hele tabel, en één getal heeft geen spreiding. Je hebt één aandeel per experiment nodig; hoe neem je het gemiddelde van elke rij?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: the number of point-up drops in each row, not the share. What turns a count of `n` drops into a share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het aantal worpen met de punt omhoog in elke rij, en niet het aandeel. Wat maakt van een aantal uit `n` worpen een aandeel?"),
            Mistake("drops", wrong=_S_DROPS,
                    en="`{call}` gives {got}, and it should give {want}: the spread of the single drops, about 0.49 whatever `n` is. That is the aleatoric uncertainty; the spread of the estimate needs one share per row first. How do you get it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de spreiding van losse worpen, ongeveer 0,49 bij elke `n`. Dat is de aleatorische onzekerheid; voor de spreiding van de schatting heb je eerst één aandeel per rij nodig. Hoe krijg je het?"),
            Mistake("row-std", wrong=_S_ROW_STD,
                    en="`{call}` gives {got}, and it should give {want}: the spread within every row, and then the spread of those spreads. The estimate of one experiment is its share of point-up drops; which NumPy method gives the share of `True` in each row?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de spreiding binnen elke rij, en daarna de spreiding van al deze spreidingen. De schatting van één experiment is het aandeel worpen met de punt omhoog; welke methode van NumPy geeft het aandeel `True` in elke rij?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: the share of point-up drops in each row of `drops`.",
                      "nl": "Vervang de `...`: het aandeel worpen met de punt omhoog in elke rij van `drops`."},
            "arguments": {"en": "The check calls `{call}`, with four values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(p, n, repeats, seed)`?",
                          "nl": "De check roept `{call}` aan, met vier waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p, n, repeats, seed)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `estimates` hold one share per row of `drops`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `estimates` één aandeel per rij van `drops`?"},
            "almost": {"en": "Right for 100 drops. But `{call}` gives {got}, and it should give {want}. Does your function work for any number of drops and any share?",
                       "nl": "Goed voor 100 worpen. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aantal worpen en elk aandeel?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return estimates.std()`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return estimates.std()`?"},
            "correct": {"en": "Right: with 100 drops the estimate has a spread of about 0.05, with 10 drops about 0.15, and with 1,000 drops about 0.016. In the picture, your spread falls as the number of drops grows.",
                        "nl": "Goed: met 100 worpen heeft de schatting een spreiding van ongeveer 0,05, met 10 worpen ongeveer 0,15, en met 1.000 worpen ongeveer 0,016. In de afbeelding daalt je spreiding naarmate het aantal worpen groeit."},
        },
    ),
    "predicted_spread": FunctionBox(
        name="predicted_spread",
        picture=predicted_spread_picture,
        function="predicted_spread",
        start=_P_START,
        solution=_P,
        show=_show,
        visible=PREDICT_CASES[:1],
        hidden=PREDICT_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("by-n", wrong=_P_BY_N,
                    en="`{call}` gives {got}, and it should give {want}: divided by `n`, which shrinks the spread much too fast. A hundred times more drops makes the spread ten times smaller; which number is 10 for 100 drops?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: gedeeld door `n`, en dan krimpt de spreiding veel te snel. Honderd keer zoveel worpen maakt de spreiding tien keer zo klein; welk getal is 10 bij 100 worpen?"),
            Mistake("times", wrong=_P_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: the spread grows with more drops. More data makes the estimate surer; do you multiply by √n or divide by it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de spreiding groeit met meer worpen. Meer data maakt de schatting zekerder; vermenigvuldig je met √n of deel je erdoor?"),
            Mistake("stays", wrong=_P_STAYS,
                    en="`{call}` gives {got}, and it should give {want}: the spread of one drop, which does not shrink. The spread of the share does; what does `n` do to it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de spreiding van één worp, en deze spreiding krimpt niet. De spreiding van het aandeel krimpt wel; wat doet `n` ermee?"),
            Mistake("square", wrong=_P_SQUARE,
                    en="`{call}` gives {got}, and it should give {want}: `p * (1 - p) / n` is the square of the spread. `outcome_spread` already has the square root; what do you divide it by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `p * (1 - p) / n` is het kwadraat van de spreiding. `outcome_spread` heeft de wortel al; waardoor deel je het?"),
            Mistake("root", wrong=_P_ROOT,
                    en="`{call}` gives {got}, and it should give {want}: 1 divided by √n, without the spread of one drop. A thumbtack that always lands the same way has no spread at all; where does `outcome_spread` go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: 1 gedeeld door √n, zonder de spreiding van één worp. Een punaise met altijd dezelfde landing heeft helemaal geen spreiding; waar blijft `outcome_spread`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: the spread of one drop, divided by the square root of `n`.",
                      "nl": "Vervang de `...`: de spreiding van één worp, gedeeld door de wortel uit `n`."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(p, n)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(p, n)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function divide `outcome_spread` by the square root of `n`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deelt je functie `outcome_spread` door de wortel uit `n`?"},
            "almost": {"en": "Right for 100 drops. But `{call}` gives {got}, and it should give {want}. Does your function work for any share and any number of drops?",
                       "nl": "Goed voor 100 worpen. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aandeel en elk aantal worpen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: 0.49 divided by √100 = 10 is about 0.049, just what the simulation of exercise 1 measured. In the picture, your line goes through the simulated dots.",
                        "nl": "Goed: 0,49 gedeeld door √100 = 10 is ongeveer 0,049, precies wat de simulatie van oefening 1 mat. In de afbeelding gaat je lijn door de gesimuleerde punten."},
        },
    ),
    "prediction_set": FunctionBox(
        name="prediction_set",
        picture=prediction_set_picture,
        function="prediction_set",
        start=_C_START,
        solution=_C,
        show=_show,
        visible=SET_CASES[:1],
        hidden=SET_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("equal", wrong=_C_EQUAL, state="almost",
                    en="Right for the unsure 9. But `{call}` gives {got}, and it should give {want}: when the total reaches the mass exactly, your function still takes the next label. Enough is enough; which comparison stops at exactly the mass?",
                    nl="Goed voor de onzekere 9. Maar `{call}` geeft {got}, en het moet {want} zijn: als het totaal de kansmassa precies haalt, neemt je functie toch het volgende label. Genoeg is genoeg; welke vergelijking stopt bij precies de kansmassa?"),
            Mistake("own", wrong=_C_OWN, state="almost",
                    en="Right for the unsure 9. But `{call}` gives {got}, and it should give {want}: your function compares the probability of each label on its own with the mass. The set stops when the labels taken so far are enough together; which name holds that?",
                    nl="Goed voor de onzekere 9. Maar `{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt de kans van elk label los met de kansmassa. De set stopt als de labels tot nu toe samen genoeg zijn; welke naam houdt dat bij?"),
            Mistake("reset", wrong=_C_RESET, state="almost",
                    en="Right for the unsure 9. But `{call}` gives {got}, and it should give {want}: `total` holds only the last probability, not all of them together. How do you add `p` to what `total` already holds?",
                    nl="Goed voor de onzekere 9. Maar `{call}` geeft {got}, en het moet {want} zijn: `total` bevat alleen de laatste kans, en niet alle kansen samen. Hoe tel je `p` op bij wat `total` al bevat?"),
            Mistake("above", wrong=_C_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: an empty set, because `total` starts at 0 and never gets above the mass. You take a label while there is not enough probability yet; which comparison says that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een lege set, want `total` begint bij 0 en komt nooit boven de kansmassa. Je neemt een label zolang er nog niet genoeg kans is; welke vergelijking zegt dat?"),
            Mistake("rest", wrong=_C_REST,
                    en="`{call}` gives {got}, and it should give {want}: your function stops at 1 minus the mass, 0.1 here. The set should hold at least the mass itself, 0.9; what do you compare `total` with?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie stopt bij 1 min de kansmassa, hier 0,1. De set moet minstens de kansmassa zelf bevatten, 0,9; waarmee vergelijk je `total`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test for not enough probability yet, and the new total.",
                      "nl": "Vervang de twee keer `...`: de test voor nog niet genoeg kans, en het nieuwe totaal."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(ranked, mass)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(ranked, mass)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function take a label while `total` is below `mass`, and add its `p` to `total`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt je functie een label zolang `total` onder `mass` ligt, en telt de functie de `p` erbij op?"},
            "almost": {"en": "Right for the unsure 9. But `{call}` gives {got}, and it should give {want}. Does your function work for any list of labels and any mass?",
                       "nl": "Goed voor de onzekere 9. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke lijst labels en elke kansmassa?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list. Does it still end with `return chosen`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst zijn. Eindigt je functie nog met `return chosen`?"},
            "correct": {"en": "Right: a 9 at 0.8 is not enough for a mass of 0.9, so the set becomes [9, 4]; a 4 at 0.97 is enough on its own. In the picture, the sure digits get one label and the unsure ones two.",
                        "nl": "Goed: een 9 met 0,8 is niet genoeg voor een kansmassa van 0,9, en de set wordt [9, 4]; een 4 met 0,97 is alleen al genoeg. In de afbeelding krijgen de zekere cijfers één label en de onzekere twee."},
        },
    ),
}

CASES = [
    ("spread_of_estimates", _S_START, "empty", None),
    ("spread_of_estimates", _S, "correct", None),
    ("spread_of_estimates", _S_COLUMNS, "wrong", "columns"),
    ("spread_of_estimates", _S_ALL, "wrong", "all"),
    ("spread_of_estimates", _S_COUNT, "wrong", "count"),
    ("spread_of_estimates", _S_DROPS, "wrong", "drops"),
    ("spread_of_estimates", _S_ROW_STD, "wrong", "row-std"),
    ("spread_of_estimates", _S.replace("drops.mean(axis=1)", "drops.sum(axis=1) / n"), "correct", None),
    ("spread_of_estimates", _S.replace("drops.mean(axis=1)", "np.mean(drops, axis=1)"), "correct", None),
    ("spread_of_estimates", _S.replace("rng.random((repeats, n)) < p", "rng.random((1000, 100)) < 0.6"), "almost", None),
    ("spread_of_estimates", _S.replace("drops.mean(axis=1)", "drops.mean(axis=1) * 2"), "wrong", None),
    ("predicted_spread", _P_START, "empty", None),
    ("predicted_spread", _P, "correct", None),
    ("predicted_spread", _P_BY_N, "wrong", "by-n"),
    ("predicted_spread", _P_TIMES, "wrong", "times"),
    ("predicted_spread", _P_STAYS, "wrong", "stays"),
    ("predicted_spread", _P_SQUARE, "wrong", "square"),
    ("predicted_spread", _P_ROOT, "wrong", "root"),
    ("predicted_spread", "def predicted_spread(p, n):\n    return (p * (1 - p) / n) ** 0.5\n", "correct", None),
    ("predicted_spread", "import math\n\n\ndef predicted_spread(p, n):\n    return math.sqrt(p * (1 - p)) / math.sqrt(n)\n", "correct", None),
    ("predicted_spread", _P_START.replace("return ...", "return outcome_spread / 10"), "almost", None),
    ("predicted_spread", _P.replace("n ** 0.5", "n ** 0.25"), "wrong", None),
    ("prediction_set", _C_START, "empty", None),
    ("prediction_set", _C, "correct", None),
    ("prediction_set", _C_START.replace("if ...:", "if total < mass:"), "wrong", "dots-left"),
    ("prediction_set", _C_EQUAL, "almost", "equal"),
    ("prediction_set", _C_OWN, "almost", "own"),
    ("prediction_set", _C_RESET, "almost", "reset"),
    ("prediction_set", _C_ABOVE, "wrong", "above"),
    ("prediction_set", _C_REST, "wrong", "rest"),
    ("prediction_set", "def prediction_set(ranked, mass):\n    chosen = []\n    total = 0\n    for label, p in ranked:\n        if total >= mass:\n            break\n        chosen.append(label)\n        total += p\n    return chosen\n", "correct", None),
    ("prediction_set", "def prediction_set(ranked, mass):\n    return [9, 4]\n", "almost", None),
    ("prediction_set", _C.replace("chosen.append(label)", "chosen.append(p)"), "wrong", None),
]
