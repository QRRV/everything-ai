# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson prob-grid-posterior: Bayes' rule learns a whole number. Every possible share of point-up drops
of a thumbtack goes on a grid from 0 to 1, with a prior; times the likelihood of the drops, divided by the sum, gives
the posterior, and adding it up from the left gives a credible interval. posterior and interval, the functions the
learner writes, and their pictures.

The grid has 101 shares, 0 to 1 in steps of 0.01. FLAT gives each share 1/101; HUNCH leans to the middle, in
proportion to p(1 - p). The course's thumbtack lands point up with a share of 0.6; its drops in the block where the
learner sets how many they see come from a fixed seed, and begin with three drops point up, 6 of the first 10 and 60 of
the first 100. The code and the pictures are the course's own."""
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

# --- the grid, the priors and the course's functions -------------------------------------------------------------------

GRID = np.linspace(0, 1, 101)                    # every share from 0 to 1, in steps of 0.01
FLAT = np.ones(101) / 101                        # the flat prior: every share equally believable
HUNCH = GRID * (1 - GRID) / (GRID * (1 - GRID)).sum()   # a prior that leans to the middle, and gives 0 and 1 nothing
MASS = 0.9                                       # the probability of the credible interval in the lesson
for _a in (GRID, FLAT, HUNCH):
    _a.flags.writeable = False   # the learner's code may read them, and gets an error when it tries to change them


def posterior(prior, ups, drops):
    """The course's solution of exercise 1: prior times likelihood, divided by the sum."""
    likelihood = GRID ** ups * (1 - GRID) ** (drops - ups)   # for each share: the probability of the drops
    unscaled = prior * likelihood                            # prior times likelihood
    return unscaled / unscaled.sum()                         # divided by its sum, so that it adds up to 1


def interval(post, mass):
    """The course's solution of exercise 2: the credible interval with probability mass, as two shares."""
    total = np.cumsum(post)    # the posterior added up from the left
    tail = (1 - mass) / 2      # what stays outside on each side
    low = GRID[np.argmax(total >= tail)]        # the first share where total reaches tail
    high = GRID[np.argmax(total >= 1 - tail)]   # the first share where total reaches 1 - tail
    return low, high


def above(post, share: float = 0.5) -> float:
    """The posterior probability that the share lies above `share`."""
    return float(np.asarray(post)[GRID > share + 1e-9].sum())


def chance_better(post_a, post_b) -> float:
    """The probability that the share of a is higher than the share of b, for two independent posteriors."""
    below_a = np.concatenate([[0.0], np.cumsum(post_b)[:-1]])   # for each share: the probability that b lies below it
    return float((np.asarray(post_a) * below_a).sum())


# --- the course's thumbtack, dropped again and again -------------------------------------------------------------------

TRUE_SHARE = 0.6
SEED = 139
FALLS = np.random.default_rng(SEED).random(1000) < TRUE_SHARE   # True: the drop lands point up
DROP_STEPS = (0, 1, 2, 3, 5, 10, 20, 50, 100, 200, 500, 1000)   # the numbers of drops of the block


def ups_in(drops: int) -> int:
    """How many of the first `drops` drops of the course's thumbtack land point up."""
    return int(FALLS[:drops].sum())


# --- the worked example: a grid of five shares -------------------------------------------------------------------------

FIVE = [0, 0.25, 0.5, 0.75, 1]


def five_example() -> list:
    """The posterior of the worked example: a flat prior over five shares, then up, up, side."""
    unscaled = [0.2 * p * p * (1 - p) for p in FIVE]
    return [u / sum(unscaled) for u in unscaled]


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
    "en": {"share": "share point up", "prob": "probability", "prior": "prior", "true": "true share"},
    "nl": {"share": "aandeel punt omhoog", "prob": "kans", "prior": "prior", "true": "echt aandeel"},
}


def _top(values: list) -> float:
    """A round top for the y-axis, a little above the highest value."""
    high = max(max(values), 0.01) * 1.18
    step = chart.ticks(0, high)[1] if len(chart.ticks(0, high)) > 1 else high
    return math.ceil(high / step) * step


def _panel(lang: str, top: float) -> chart.Panel:
    w = WORDS[lang]
    return chart.Panel((0, 1), (0, top), xlabel=w["share"], ylabel=w["prob"], xticks=[0, 0.2, 0.4, 0.6, 0.8, 1])


def _bars(p: chart.Panel, post: list, role: str = "param", width: float = 1.6) -> None:
    """The posterior as a bar for every share of the grid."""
    for x, y in zip(GRID, post):
        if y > 0:
            p.line([float(x), float(x)], [0, y], role, width)


def _band(p: chart.Panel, post: list, low: float, high: float, top: float) -> None:
    """The credible interval: a light wash under the posterior between low and high, with dashed edges."""
    inside = [(float(x), y) for x, y in zip(GRID, post) if low - 1e-9 <= x <= high + 1e-9]
    if inside:
        p.area([x for x, _ in inside], [y for _, y in inside], "param")
    for edge in (low, high):
        p.line([edge, edge], [0, top * 0.9], "ink-3", 1.2, dashed=True)


def _clip(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return min(max(v, lo), hi)


IDEA_TEXT = {
    "en": {"title": "What 6 of 10 and 60 of 100 drops say",
           "alt": "Two posteriors over the share point up from 0 to 1. A dashed orange curve after 6 of 10 drops point up, low and wide around 0.6; a solid orange curve after 60 of 100, high and narrow around 0.6. A flat gray line near 0: the flat prior.",
           "note": "Gray: the flat prior, 1/101 for every share. Dashed orange: the posterior after 6 of 10 drops point up; its 90 % interval runs from 0.35 to 0.80. Solid orange: after 60 of 100, from 0.52 to 0.68.",
           "few": "6 of 10", "many": "60 of 100"},
    "nl": {"title": "Wat 6 van 10 en 60 van 100 worpen zeggen",
           "alt": "Twee posteriors over het aandeel met de punt omhoog van 0 tot 1. Een gestreepte oranje curve na 6 van 10 worpen met de punt omhoog, plat en breed rond 0,6; een doorgetrokken oranje curve na 60 van 100, hoog en smal rond 0,6. Een vlakke grijze lijn bij 0: de vlakke prior.",
           "note": "Grijs: de vlakke prior, 1/101 voor elk aandeel. Gestreept oranje: de posterior na 6 van 10 worpen met de punt omhoog; het interval van 90 % loopt van 0,35 tot 0,80. Doorgetrokken oranje: na 60 van 100, van 0,52 tot 0,68.",
           "few": "6 van 10", "many": "60 van 100"},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    few, many = posterior(FLAT, 6, 10), posterior(FLAT, 60, 100)
    top = _top(list(many))
    p = _panel(lang, top)
    p.line(list(GRID), list(FLAT), "ink-3", 1.6, dashed=True)
    p.area(list(GRID), list(many), "param")
    p.line(list(GRID), list(many), "param", 2.4)
    p.line(list(GRID), list(few), "param", 2.0, dashed=True)
    p.text(0.6, float(many.max()) + top * 0.06, t["many"], "ink-2")
    p.text(0.86, float(few[86]) + top * 0.15, t["few"], "ink-2", halo=True)   # above the line of the prior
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


def _belief(v) -> list | None:
    """v as a list of 101 finite numbers, none of them negative, or None."""
    if not isinstance(v, (list, tuple, np.ndarray)):
        return None
    try:
        out = [_finite(x) for x in np.asarray(v, dtype=float).ravel()]
    except Exception:   # noqa: BLE001
        return None
    if len(out) != 101 or None in out or min(out) < 0:
        return None
    return out


def _ends(v) -> tuple | None:
    """v as two finite shares (low, high), or None."""
    if not isinstance(v, (list, tuple, np.ndarray)):
        return None
    try:
        out = [_finite(x) for x in np.asarray(v, dtype=float).ravel()]
    except Exception:   # noqa: BLE001
        return None
    return (out[0], out[1]) if len(out) == 2 and None not in out else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "posterior": {"title": "Your posterior after 6 of 10",
                      "alt": "Your posterior after 6 of 10 drops point up, with the flat prior: an orange bar for each of the 101 shares from 0 to 1, beside a dashed gray line for the prior.",
                      "head": "Your `posterior(FLAT, 6, 10)`: an orange bar for every share. Dashed gray: the flat prior.",
                      "say": "Your posterior is highest at {top}, adds up to {total}, and gives {up} to shares above 0.5.",
                      "none": "Your `posterior` stops with an error, takes too long or gives no array of 101 numbers that are 0 or more: there is nothing to draw yet."},
        "interval": {"title": "Your 90 % interval after 6 of 10",
                     "alt": "The posterior after 6 of 10 drops point up as orange bars, with the stretch between the two ends of your interval washed in orange and marked by dashed lines.",
                     "head": "The posterior after 6 of 10, with your `interval(..., 0.9)` washed in orange between the dashed lines.",
                     "say": "Your 90 % interval runs from {a} to {b} after 6 of 10, and from {c} to {d} after 60 of 100.",
                     "none": "Your `interval` stops with an error, takes too long or gives no two numbers: there is nothing to draw yet."},
    },
    "nl": {
        "posterior": {"title": "Je posterior na 6 van 10",
                      "alt": "Je posterior na 6 van 10 worpen met de punt omhoog, met de vlakke prior: een oranje staafje voor elk van de 101 aandelen van 0 tot 1, naast een gestreepte grijze lijn voor de prior.",
                      "head": "Je `posterior(FLAT, 6, 10)`: een oranje staafje voor elk aandeel. Gestreept grijs: de vlakke prior.",
                      "say": "Je posterior is het hoogst bij {top}, telt op tot {total}, en geeft {up} aan de aandelen boven 0,5.",
                      "none": "Je `posterior` stopt met een fout, duurt te lang of geeft geen array met 101 getallen van 0 of meer: er valt nog niets te tekenen."},
        "interval": {"title": "Je interval van 90 % na 6 van 10",
                     "alt": "De posterior na 6 van 10 worpen met de punt omhoog als oranje staafjes; het stuk tussen de twee uiteinden van je interval is oranje gekleurd en gemarkeerd met gestreepte lijnen.",
                     "head": "De posterior na 6 van 10, met je `interval(..., 0.9)` oranje gekleurd tussen de gestreepte lijnen.",
                     "say": "Je interval van 90 % loopt van {a} tot {b} na 6 van 10, en van {c} tot {d} na 60 van 100.",
                     "none": "Je `interval` stopt met een fout, duurt te lang of geeft geen twee getallen: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def posterior_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["posterior"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: _belief(fn(FLAT.copy(), 6, 10)))
    if not isinstance(got, list):
        return _none(w, head)
    top = _top(got)
    p = _panel(lang, top)
    p.line(list(GRID), [_clip(v, 0, top) for v in FLAT], "ink-3", 1.4, dashed=True)
    _bars(p, [_clip(v, 0, top) for v in got])
    total = sum(got)
    say = w["say"].format(top=number(float(GRID[int(np.argmax(got))]), lang), total=number(total, lang),
                          up=percent(above(got) / total if total > 0 else 0.0, lang))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def interval_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["interval"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    few, many = posterior(FLAT, 6, 10), posterior(FLAT, 60, 100)
    got = _call(lambda: [_ends(fn(post.copy(), MASS)) for post in (few, many)])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    (a, b), (c, d) = got
    top = _top(list(few))
    p = _panel(lang, top)
    lo, hi = sorted((_clip(a), _clip(b)))
    _band(p, list(few), lo, hi, top)
    _bars(p, list(few))
    say = w["say"].format(a=number(a, lang), b=number(b, lang), c=number(c, lang), d=number(d, lang))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


# --- the block where the learner picks how many drops they see ---------------------------------------------------------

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


def _drops(v) -> int:
    """A slider's value as one of DROP_STEPS; 10 for anything else."""
    x = _finite(v)
    if x is None:
        return 10
    return min(DROP_STEPS, key=lambda s: abs(s - x))


PRIORS = {"flat": FLAT, "hunch": HUNCH}
PRIOR_NAMES = {"en": {"flat": "flat", "leaning to the middle": "hunch"},
               "nl": {"vlak": "flat", "naar het midden": "hunch"}}

EXPLORE_TEXT = {
    "en": {"title": "{u} of {n} drops point up",
           "title_none": "No drops yet",
           "alt": "The posterior over the share point up after the chosen number of drops of the course's thumbtack, as orange bars, with the 90 % interval washed in orange between dashed lines, a dashed gray line for the prior, and a gray line at the true share 0.6.",
           "head": "Orange: the posterior after the first {n} drops, {u} of them point up. Dashed gray: the prior. Gray: the true share, 0.6.",
           "say": "The 90 % interval runs from {a} to {b}; the share in the data is {s}.",
           "say_none": "Without drops, the posterior is the prior: the 90 % interval runs from {a} to {b}.",
           "course": "The picture uses the course's functions; once your `posterior` and `interval` pass their checks, it uses yours.",
           "yours": "The picture uses your `posterior` and your `interval`.",
           "half": "The picture uses your `posterior` and the course's `interval`; once your `interval` passes its check, it uses yours.",
           "half2": "The picture uses your `interval` and the course's `posterior`; once your `posterior` passes its check, it uses yours."},
    "nl": {"title": "{u} van {n} worpen met de punt omhoog",
           "title_none": "Nog geen worpen",
           "alt": "De posterior over het aandeel met de punt omhoog na het gekozen aantal worpen van de punaise van de course, als oranje staafjes, met het interval van 90 % oranje gekleurd tussen gestreepte lijnen, een gestreepte grijze lijn voor de prior, en een grijze lijn bij het echte aandeel 0,6.",
           "head": "Oranje: de posterior na de eerste {n} worpen, {u} ervan met de punt omhoog. Gestreept grijs: de prior. Grijs: het echte aandeel, 0,6.",
           "say": "Het interval van 90 % loopt van {a} tot {b}; het aandeel in de data is {s}.",
           "say_none": "Zonder worpen is de posterior de prior: het interval van 90 % loopt van {a} tot {b}.",
           "course": "De afbeelding gebruikt de functies van de course. Komen je eigen `posterior` en `interval` door de check, dan gebruikt de afbeelding je eigen functies.",
           "yours": "De afbeelding gebruikt je `posterior` en je `interval`.",
           "half": "De afbeelding gebruikt je `posterior` en het `interval` van de course. Komt je eigen `interval` door de check, dan gebruikt de afbeelding je eigen functie.",
           "half2": "De afbeelding gebruikt je `interval` en de `posterior` van de course. Komt je eigen `posterior` door de check, dan gebruikt de afbeelding je eigen functie."},
}


def explore_html(n, prior_key, lang: str, posterior_fn=None, interval_fn=None) -> str:
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    n = _drops(n)
    prior = PRIORS.get(prior_key, FLAT)
    u = ups_in(n)
    post, mine_post = posterior(prior, u, n), False
    if posterior_fn is not None:
        got = _call(lambda: _belief(posterior_fn(prior.copy(), u, n)))
        if isinstance(got, list) and abs(sum(got) - 1) < 1e-6:
            post, mine_post = np.array(got), True
    ends, mine_int = interval(post, MASS), False
    if interval_fn is not None:
        got = _call(lambda: _ends(interval_fn(post.copy(), MASS)))
        if isinstance(got, tuple):
            ends, mine_int = got, True
    lo, hi = sorted((_clip(float(ends[0])), _clip(float(ends[1]))))
    top = _top(list(post) + list(prior))
    p = _panel(lang, top)
    p.line([TRUE_SHARE, TRUE_SHARE], [0, top * 0.97], "data", 1.6)
    _band(p, list(post), lo, hi, top)
    p.line(list(GRID), list(prior), "ink-3", 1.4, dashed=True)
    _bars(p, list(post))
    a, b = number(float(ends[0]), lang), number(float(ends[1]), lang)
    if n:
        say = w["say"].format(a=a, b=b, s=number(u / n, lang))
        title = w["title"].format(u=thousands(u, lang), n=thousands(n, lang))
    else:
        say, title = w["say_none"].format(a=a, b=b), w["title_none"]
    whose = {(True, True): "yours", (True, False): "half", (False, True): "half2"}.get((mine_post, mine_int), "course")
    body = (_note(w["head"].format(n=thousands(n, lang), u=thousands(u, lang))) + _svg([p], w["alt"], lang)
            + _note(say) + _note(w[whose]))
    return yours.figure(title, body, alt=title)


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["posterior", "interval", "narrow", "classifier"]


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
        if len(v) > 12:
            return "[" + ", ".join(_value(x) for x in v[:4]) + ", …]"
        inner = ", ".join(_value(x) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, (float, np.floating)):
        return repr(round(float(v), 6) + 0.0)
    if isinstance(v, np.integer):
        return repr(int(v))
    if isinstance(v, np.ndarray) and v.size <= 12:
        return "array(" + _value(v.round(6).tolist()) + ")"
    return repr(v)


def _show(v):
    """How a check message shows a value: an array of 101 numbers by its sum and its highest value, in words of the
    learner's language; anything else as code."""
    if isinstance(v, np.ndarray) and v.ndim == 1 and v.size == 101 and v.dtype.kind in "biuf":
        total = float(v.sum())
        flat = bool(np.ptp(v) < 1e-12)
        if not math.isfinite(total):
            return {"en": "an array of 101 numbers with `nan` or `inf` in it",
                    "nl": "een array van 101 getallen met `nan` of `inf` erin"}
        t_en, t_nl = number(round(total, 6), "en", 6).rstrip("0").rstrip("."), number(round(total, 6), "nl", 6).rstrip("0").rstrip(",")
        if flat:
            return {"en": f"an array of 101 equal numbers that adds up to {t_en}",
                    "nl": f"een array van 101 gelijke getallen met som {t_nl}"}
        g, h = float(GRID[int(np.argmax(v))]), float(v.max())
        return {"en": f"an array of 101 numbers that adds up to {t_en}, with its highest value {number(h, 'en', 4)} at the share {number(g, 'en')}",
                "nl": f"een array van 101 getallen met som {t_nl} en de hoogste waarde {number(h, 'nl', 4)} bij het aandeel {number(g, 'nl')}"}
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

_NAMES = {"np": np, "GRID": GRID, "FLAT": FLAT, "HUNCH": HUNCH}

_FLAT, _HUNCH = _Val("FLAT", FLAT), _Val("HUNCH", HUNCH)

# exercise 1: 6 of 10 with the flat prior, then 3 of 3, no drops, 6 of 10 with HUNCH, 60 of 100 and 0 of 5
POSTERIOR_CASES = [(_FLAT, 6, 10), (_FLAT, 3, 3), (_FLAT, 0, 0), (_HUNCH, 6, 10), (_FLAT, 60, 100), (_FLAT, 0, 5)]
_P_START = ("def posterior(prior, ups, drops):\n"
            "    likelihood = ...   # for each share: the probability of the drops\n"
            "    unscaled = ...     # prior times likelihood\n"
            "    return ...         # divided by its sum, so that it adds up to 1\n")
_P = ("def posterior(prior, ups, drops):\n"
      "    likelihood = GRID ** ups * (1 - GRID) ** (drops - ups)  # for each share: the probability of the drops\n"
      "    unscaled = prior * likelihood  # prior times likelihood\n"
      "    return unscaled / unscaled.sum()  # divided by its sum, so that it adds up to 1\n")
_P_NO_DIVIDE = _P.replace("return unscaled / unscaled.sum()", "return unscaled")
_P_FLIPPED = _P.replace("GRID ** ups * (1 - GRID) ** (drops - ups)", "GRID ** (drops - ups) * (1 - GRID) ** ups")
_P_ALL_DROPS = _P.replace("(1 - GRID) ** (drops - ups)", "(1 - GRID) ** drops")
_P_NO_PRIOR = _P.replace("unscaled = prior * likelihood", "unscaled = likelihood")


def _post(prior, ups, drops) -> _Val:
    name = "FLAT" if prior is FLAT else "HUNCH"
    return _Val(f"posterior({name}, {ups}, {drops})", posterior(prior, ups, drops))


# exercise 2: 6 of 10 with 0.9, then 60 of 100, the flat prior itself, 0.5 and 0.99, and 3 of 3
INTERVAL_CASES = [(_post(FLAT, 6, 10), 0.9), (_post(FLAT, 60, 100), 0.9), (_FLAT, 0.9), (_post(FLAT, 6, 10), 0.5),
                  (_post(FLAT, 6, 10), 0.99), (_post(FLAT, 3, 3), 0.9)]
_I_START = ("def interval(post, mass):\n"
            "    total = np.cumsum(post)    # the posterior added up from the left\n"
            "    tail = (1 - mass) / 2      # what stays outside on each side\n"
            "    low = ...                  # the first share where total reaches tail\n"
            "    high = ...                 # the first share where total reaches 1 - tail\n"
            "    return low, high\n")
_I = ("def interval(post, mass):\n"
      "    total = np.cumsum(post)    # the posterior added up from the left\n"
      "    tail = (1 - mass) / 2      # what stays outside on each side\n"
      "    low = GRID[np.argmax(total >= tail)]        # the first share where total reaches tail\n"
      "    high = GRID[np.argmax(total >= 1 - tail)]   # the first share where total reaches 1 - tail\n"
      "    return low, high\n")
_I_POSITIONS = (_I.replace("low = GRID[np.argmax(total >= tail)]", "low = np.argmax(total >= tail)")
                .replace("high = GRID[np.argmax(total >= 1 - tail)]", "high = np.argmax(total >= 1 - tail)"))
_I_MASS = _I.replace("total >= 1 - tail", "total >= mass")
_I_POST = _I.replace("total >= tail", "post >= tail").replace("total >= 1 - tail", "post >= 1 - tail")

EXERCISES = {
    "posterior": FunctionBox(
        name="posterior",
        picture=posterior_picture,
        function="posterior",
        names=_NAMES,
        start=_P_START,
        solution=_P,
        show=_show,
        visible=POSTERIOR_CASES[:1],
        hidden=POSTERIOR_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-divide", wrong=_P_NO_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: prior times likelihood does not add up to 1 yet, so it is not a posterior yet. What do you divide `unscaled` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: prior keer likelihood telt nog niet op tot 1, en is nog geen posterior. Door welk getal deel je `unscaled`?"),
            Mistake("flipped", wrong=_P_FLIPPED,
                    en="`{call}` gives {got}, and it should give {want}: your likelihood swaps the two kinds of drops, as if every drop point up landed on its side. Which goes with a drop point up, `GRID` or `1 - GRID`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je likelihood verwisselt de twee soorten worpen, alsof elke worp met de punt omhoog op de zijkant landde. Wat hoort bij een worp met de punt omhoog, `GRID` of `1 - GRID`?"),
            Mistake("all-drops", wrong=_P_ALL_DROPS,
                    en="`{call}` gives {got}, and it should give {want}: `(1 - GRID) ** drops` counts every drop as a drop on its side, the drops point up as well. How many drops landed on their side?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `(1 - GRID) ** drops` telt elke worp als een worp op de zijkant, ook de worpen met de punt omhoog. Hoeveel worpen landden op de zijkant?"),
            Mistake("no-prior", wrong=_P_NO_PRIOR, state="almost",
                    en="Right for the flat prior. But `{call}` gives {got}, and it should give {want}: your posterior leaves the prior out, and with a flat prior that makes no difference. Where does `prior` come in?",
                    nl="Goed voor de vlakke prior. Maar `{call}` geeft {got}, en het moet {want} zijn: je posterior laat de prior weg, en bij een vlakke prior maakt dat niets uit. Waar komt `prior` erbij?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the likelihood of the drops for every share in `GRID`, the prior times the likelihood, and that divided by its sum.",
                      "nl": "Vervang de drie keer `...`: de likelihood van de worpen voor elk aandeel in `GRID`, de prior keer de likelihood, en dat gedeeld door de som."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(prior, ups, drops)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(prior, ups, drops)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `likelihood` the array `GRID ** ups * (1 - GRID) ** (drops - ups)`, `unscaled` the prior times it, and do you divide `unscaled` by its sum?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `likelihood` de array `GRID ** ups * (1 - GRID) ** (drops - ups)`, `unscaled` de prior keer deze array, en deel je `unscaled` door de som?"},
            "almost": {"en": "Right for 6 of 10 with the flat prior. But `{call}` gives {got}, and it should give {want}. Does your function work for any prior and any drops?",
                       "nl": "Goed voor 6 van 10 met de vlakke prior. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke prior en alle worpen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give an array. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een array zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: after 6 of 10 drops point up, the posterior is highest at 0.6, but 0.4 and 0.8 are still quite believable. In the picture, it gives 71 % to shares above 0.5.",
                        "nl": "Goed: na 6 van 10 worpen met de punt omhoog is de posterior het hoogst bij 0,6, en toch zijn 0,4 en 0,8 nog best geloofwaardig. In de afbeelding geeft de posterior 71 % aan de aandelen boven 0,5."},
        },
    ),
    "interval": FunctionBox(
        name="interval",
        picture=interval_picture,
        function="interval",
        names=_NAMES,
        start=_I_START,
        solution=_I,
        show=_show,
        visible=INTERVAL_CASES[:1],
        hidden=INTERVAL_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("positions", wrong=_I_POSITIONS,
                    en="`{call}` gives {got}, and it should give {want}: those are positions in the grid, not shares. Which array turns a position into a share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn plaatsen in het rooster, en geen aandelen. Welke array maakt van een plaats een aandeel?"),
            Mistake("mass", wrong=_I_MASS,
                    en="`{call}` gives {got}, and it should give {want}: `total >= mass` leaves a whole `1 - mass` outside on the right, and only `tail` belongs there. Where does the right tail start?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `total >= mass` laat rechts een hele `1 - mass` buiten het interval, en daar hoort alleen `tail`. Waar begint de rechterstaart?"),
            Mistake("post", wrong=_I_POST,
                    en="`{call}` gives {got}, and it should give {want}: `post` holds the belief of one share at a time, and never reaches `tail` by itself. Which array adds the posterior up from the left?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `post` bevat het geloof van één aandeel tegelijk, en komt per aandeel nooit tot `tail`. Welke array telt de posterior op van links af?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the share in `GRID` where `total` first reaches `tail`, and the share where it first reaches `1 - tail`.",
                      "nl": "Vervang de twee keer `...`: het aandeel in `GRID` waar `total` voor het eerst `tail` haalt, en het aandeel waar `total` voor het eerst `1 - tail` haalt."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(post, mass)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(post, mass)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `low` the share `GRID[np.argmax(total >= tail)]`, and `high` the same with `1 - tail`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `low` het aandeel `GRID[np.argmax(total >= tail)]`, en `high` hetzelfde met `1 - tail`?"},
            "almost": {"en": "Right for 6 of 10 with 0.9. But `{call}` gives {got}, and it should give {want}. Does your function work for any posterior and any mass?",
                       "nl": "Goed voor 6 van 10 met 0,9. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke posterior en elke kans?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two shares. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee aandelen zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: after 6 of 10 drops point up, the share lies between 0.35 and 0.80 with probability 0.9. After 60 of 100 the interval runs from 0.52 to 0.68: ten times the drops, about three times narrower.",
                        "nl": "Goed: na 6 van 10 worpen met de punt omhoog ligt het aandeel met kans 0,9 tussen 0,35 en 0,80. Na 60 van 100 loopt het interval van 0,52 tot 0,68: tien keer zoveel worpen, ongeveer drie keer zo smal."},
        },
    ),
}

CASES = [
    ("posterior", _P_START, "empty", None),
    ("posterior", _P, "correct", None),
    ("posterior", _P_NO_DIVIDE, "wrong", "no-divide"),
    ("posterior", _P_FLIPPED, "wrong", "flipped"),
    ("posterior", _P_ALL_DROPS, "wrong", "all-drops"),
    ("posterior", _P_NO_PRIOR, "almost", "no-prior"),
    ("posterior", "def posterior(prior, ups, drops):\n    u = prior * GRID ** ups * (1 - GRID) ** (drops - ups)\n"
                  "    return u / np.sum(u)\n", "correct", None),
    ("posterior", "def posterior(prior, ups, drops):\n    out = []\n    for i in range(len(GRID)):\n"
                  "        p = GRID[i]\n        out.append(prior[i] * p ** ups * (1 - p) ** (drops - ups))\n"
                  "    out = np.array(out)\n    return out / out.sum()\n", "correct", None),
    ("posterior", _P_START.replace("unscaled = ...  ", "unscaled = prior * likelihood"), "wrong", "dots-left"),
    ("posterior", _P.replace("prior * likelihood", "prior + likelihood"), "wrong", None),
    ("interval", _I_START, "empty", None),
    ("interval", _I, "correct", None),
    ("interval", _I_POSITIONS, "wrong", "positions"),
    ("interval", _I_MASS, "wrong", "mass"),
    ("interval", _I_POST, "wrong", "post"),
    ("interval", _I.replace("total >= tail", "total > tail").replace("total >= 1 - tail", "total > 1 - tail"),
     "correct", None),
    ("interval", "def interval(post, mass):\n    total = np.cumsum(post)\n    tail = (1 - mass) / 2\n"
                 "    low = GRID[total >= tail][0]\n    high = GRID[total >= 1 - tail][0]\n    return low, high\n",
     "correct", None),
    ("interval", _I_START.replace("low = ...         ", "low = GRID[np.argmax(total >= tail)]"),
     "wrong", "dots-left"),
    ("interval", _I.replace("return low, high", "return high, low"), "wrong", None),
]
