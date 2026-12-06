# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson causal-ladder: the three rungs of the ladder of causation in a simulated town. Seeing compares
the people who took a vitamin pill with the rest; doing sets the pill for everyone and for no one; a coin experiment
gets the same answer in a world where you cannot do both; imagining asks what one person would have scored with the
other choice. seeing, doing and instead, the functions the learner writes, and their pictures.

The town is the course's own: 2,000 made-up people, 40 % of them sporty. Sporty people take the pill more often, 70 %
against 20 % of the rest, and score 10 points higher anyway; the pill adds 4 points for someone without sport and 2 for
someone with sport. Everything is simulated with a fixed seed, so the learner knows the true answer."""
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

# --- the town and the course's functions -------------------------------------------------------------------------------

N = 2000          # people in the town
SEED = 14         # the seed of the town: the same town every time
SPORTY_SHARE = 0.4
P_REST = 0.2      # the chance that someone without sport takes the pill


def world(pill, sporty, noise):
    """The rule of the town: a fitness of 60, plus 10 for sport, plus what the pill adds (4 without sport, 2 with
    sport), plus a little noise of each person's own. Works on one person and on whole arrays."""
    return 60 + (4 - 2 * sporty) * pill + 10 * sporty + noise


def _make_town():
    rng = np.random.default_rng(SEED)
    sporty = (rng.random(N) < SPORTY_SHARE).astype(int)
    noise = np.round(rng.normal(0, 5, N), 1)
    draw = rng.random(N)    # each person's own draw: who chooses the pill, at any chance
    coin = (rng.random(N) < 0.5).astype(int)
    return sporty, noise, draw, coin


SPORTY, NOISE, _DRAW, COIN = _make_town()


def chooses(p_sporty: float):
    """Who takes the pill when people choose themselves: a sporty person with chance p_sporty, the rest with 0.2."""
    return (_DRAW < np.where(SPORTY == 1, p_sporty, P_REST)).astype(int)


TOOK = chooses(0.7)
FITNESS = world(TOOK, SPORTY, NOISE)
COIN_FITNESS = world(COIN, SPORTY, NOISE)
for _a in (SPORTY, NOISE, _DRAW, COIN, TOOK, FITNESS, COIN_FITNESS):
    _a.setflags(write=False)


def seeing(took, fitness):
    """The course's solution of exercise 1: the mean fitness of the people who took the pill minus that of the rest."""
    with_pill = fitness[took == 1]
    without = fitness[took == 0]
    return with_pill.mean() - without.mean()


def doing(sporty, noise):
    """The course's solution of exercise 2: the mean fitness when everyone takes the pill minus when no one does."""
    everyone = world(1, sporty, noise).mean()
    no_one = world(0, sporty, noise).mean()
    return everyone - no_one


def instead(fitness, took, sporty):
    """The course's solution of exercise 3: what this person would have scored with the other choice."""
    effect = 4 - 2 * sporty
    if took == 1:
        return fitness - effect
    return fitness + effect


EXAMPLE_TOOK = [1, 1, 1, 0, 0, 0]
EXAMPLE_SPORTY = [1, 1, 0, 1, 0, 0]
EXAMPLE_FITNESS = [72.0, 70.0, 62.0, 71.0, 60.0, 58.0]


def example_values():
    """What the worked example prints: the mean fitness with and without the pill, and with and without sport."""
    took, sporty, fitness = np.array(EXAMPLE_TOOK), np.array(EXAMPLE_SPORTY), np.array(EXAMPLE_FITNESS)
    return (round(float(fitness[took == 1].mean()), 2), round(float(fitness[took == 0].mean()), 2),
            round(float(fitness[sporty == 1].mean()), 2), round(float(fitness[sporty == 0].mean()), 2))


# --- words and drawing -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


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
    "en": {"fitness": "fitness", "took": "took the pill", "no_pill": "no pill", "difference": "difference in fitness"},
    "nl": {"fitness": "fitheid", "took": "nam de pil", "no_pill": "geen pil", "difference": "verschil in fitheid"},
}

IDEA_TEXT = {
    "en": {"title": "Who takes the pill in the town",
           "alt": "Two rows of dots on a fitness scale from 40 to 90: 100 people who took the pill and 100 who did not, filled for sporty people and open for the rest. Most dots in the row with the pill are filled. An upright line marks each mean: 69.8 with the pill and 62.2 without.",
           "note": "Each dot is one of 100 people of a group; filled: sporty, open: not sporty. The upright lines are the means of all 2,000 people: 69.8 with the pill and 62.2 without, 7.6 apart. 71 % of the people who took the pill are sporty, against 20 % of the rest."},
    "nl": {"title": "Wie de pil neemt in het dorp",
           "alt": "Twee rijen stippen op een schaal van fitheid van 40 tot 90: 100 mensen met de pil en 100 zonder, dicht voor sporters en open voor de rest. De meeste stippen in de rij met de pil zijn dicht. Een staand streepje geeft elk gemiddelde aan: 69,8 met de pil en 62,2 zonder.",
           "note": "Elke stip is een van 100 mensen uit een groep; dicht: sporter, open: geen sporter. De staande streepjes zijn de gemiddelden van alle 2.000 mensen: 69,8 met de pil en 62,2 zonder, 7,6 uit elkaar. Van de mensen met de pil sport 71 %, van de rest 20 %."},
}


def _shown_people(took, k: int = 100):
    """The first k people of the group with this value of TOOK: always the same dots."""
    return np.flatnonzero(TOOK == took)[:k]


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    w, t = WORDS[lang], IDEA_TEXT[lang]
    p = chart.Panel((40, 90), (0, 2.3), xlabel=w["fitness"], xticks=[40, 50, 60, 70, 80, 90], yticks=[])
    jitter = np.random.default_rng(3).uniform(-0.28, 0.28, N)
    for took, y in ((1, 1.5), (0, 0.5)):
        people = _shown_people(took)
        xs = np.clip(FITNESS[people], 40.5, 89.5)
        ys = y + jitter[people]
        filled = SPORTY[people] == 1
        p.points(xs[filled], ys[filled], "data", 2.6)
        p.points(xs[~filled], ys[~filled], "data", 2.6, hollow=True)
        mean = float(FITNESS[TOOK == took].mean())
        p.line([mean, mean], [y - 0.38, y + 0.38], "ink", 2.5)
        p.text(40, y + 0.52, w["took"] if took else w["no_pill"], "ink-2", anchor="start")
        p.text(mean, y + 0.52, number(mean, lang, 1), "ink", halo=True)
    return yours.figure(t["title"], _svg([p], t["alt"], lang, height=260) + _note(t["note"]), alt=t["title"])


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


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "seeing": {
            "title": "Seeing in four groups",
            "alt": "Four horizontal bars of a difference in fitness, worked out with your function: the whole town, sporty people only, the rest only, and a town where a coin decides. A short dashed mark on each row at the pill's own effect, 3.20.",
            "head": "Your `seeing` compares the people with the pill and without it, in four groups of the town. Dashed: the pill's own effect, 3.20.",
            "rows": ["seeing: the whole town", "seeing: sporty people only", "seeing: the rest only",
                     "seeing: the coin decides"],
            "same": "Your `seeing` gives {a} for the whole town, {b} for sporty people only, {c} for the rest and {d} when the coin decides.",
            "other": "Your `seeing` gives {a}, {b}, {c} and {d}; comparing the means gives 7.63, 2.14, 4.09 and 3.20.",
            "none": "Your `seeing` stops with an error, takes too long or gives something other than a number: there is nothing to draw yet."},
        "doing": {
            "title": "Doing against seeing",
            "alt": "Four horizontal bars of a difference in fitness: an open bar for what seeing gave, 7.63, and three bars worked out with your function: the whole town, sporty people only and the rest only.",
            "head": "Open: what seeing gave, 7.63. Filled: your `doing` on the whole town, on sporty people only and on the rest.",
            "rows": ["seeing: the whole town", "doing: the whole town", "doing: sporty people only", "doing: the rest only"],
            "same": "Your `doing` gives {a} for the whole town: the pill adds {b} for sporty people and {c} for the rest, and 40 % are sporty. Seeing gave 7.63.",
            "other": "Your `doing` gives {a} for the whole town; setting the pill for everyone and for no one gives 3.20.",
            "none": "Your `doing` stops with an error, takes too long or gives something other than a number: there is nothing to draw yet."},
        "instead": {
            "title": "Eight people, the other way",
            "alt": "Eight people of the town in four pairs, one pair for each mix of pill and sport, one row each: a filled dot at the fitness the person had, an open dot at what your function says the person would have had with the other choice, and a line between them.",
            "head": "Filled: what eight people of the town scored. Open: what your `instead` says each would have scored with the other choice.",
            "rows": {(1, 0): "pill · no sport", (1, 1): "pill · sport", (0, 0): "no pill · no sport",
                     (0, 1): "no pill · sport"},
            "all": "Your `instead` agrees with the rule of the town for all 8 people.",
            "some": "Your `instead` agrees with the rule of the town for {k} of the 8 people.",
            "none": "Your `instead` stops with an error, takes too long or gives something other than a number: there is nothing to draw yet."},
    },
    "nl": {
        "seeing": {
            "title": "Zien in vier groepen",
            "alt": "Vier liggende balken van een verschil in fitheid, uitgerekend met je functie: het hele dorp, alleen sporters, alleen de rest, en een dorp waar een munt beslist. Een kort gestreept streepje op elke rij bij het eigen effect van de pil, 3,20.",
            "head": "Je `seeing` vergelijkt de mensen met en zonder de pil, in vier groepen van het dorp. Gestreept: het eigen effect van de pil, 3,20.",
            "rows": ["zien: het hele dorp", "zien: alleen sporters", "zien: alleen de rest", "zien: de munt beslist"],
            "same": "Je `seeing` geeft {a} voor het hele dorp, {b} voor alleen sporters, {c} voor de rest en {d} als de munt beslist.",
            "other": "Je `seeing` geeft {a}, {b}, {c} en {d}; de gemiddelden vergelijken geeft 7,63, 2,14, 4,09 en 3,20.",
            "none": "Je `seeing` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog niets te tekenen."},
        "doing": {
            "title": "Doen tegen zien",
            "alt": "Vier liggende balken van een verschil in fitheid: een open balk voor wat zien gaf, 7,63, en drie balken uitgerekend met je functie: het hele dorp, alleen sporters en alleen de rest.",
            "head": "Open: wat zien gaf, 7,63. Dicht: je `doing` op het hele dorp, op alleen sporters en op de rest.",
            "rows": ["zien: het hele dorp", "doen: het hele dorp", "doen: alleen sporters", "doen: alleen de rest"],
            "same": "Je `doing` geeft {a} voor het hele dorp: de pil voegt {b} toe voor sporters en {c} voor de rest, en 40 % sport. Zien gaf 7,63.",
            "other": "Je `doing` geeft {a} voor het hele dorp; de pil aan iedereen en aan niemand geven levert 3,20 op.",
            "none": "Je `doing` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog niets te tekenen."},
        "instead": {
            "title": "Acht mensen, de andere kant op",
            "alt": "Acht mensen uit het dorp in vier paren, één paar voor elke combinatie van pil en sport, met elk een eigen rij: een dichte stip bij de fitheid van de persoon, een open stip bij wat je functie zegt over de fitheid met de andere keuze, en een lijn ertussen.",
            "head": "Dicht: de fitheid van acht mensen uit het dorp. Open: wat je `instead` zegt over dezelfde mensen met de andere keuze.",
            "rows": {(1, 0): "pil · geen sport", (1, 1): "pil · sport", (0, 0): "geen pil · geen sport",
                     (0, 1): "geen pil · sport"},
            "all": "Je `instead` klopt met de regel van het dorp voor alle 8 mensen.",
            "some": "Je `instead` klopt met de regel van het dorp voor {k} van de 8 mensen.",
            "none": "Je `instead` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])


def _sets():
    """The four groups of the seeing picture: the whole town, sporty people, the rest, and the town of the coin."""
    sporty = SPORTY == 1
    return [(TOOK, FITNESS), (TOOK[sporty], FITNESS[sporty]), (TOOK[~sporty], FITNESS[~sporty]), (COIN, COIN_FITNESS)]


SEEN = [float(seeing(t, f)) for t, f in _sets()]    # 7.63, 2.14, 4.09 and 3.20
DONE = float(doing(SPORTY, NOISE))                    # 3.20


def _bars(rows: list, values: list, lang: str, solid: list, mark: float | None = None) -> chart.Panel:
    """Horizontal bars, one row each from the top, with the row's name above its bar and the value just past its end;
    the value of a bar to the left of 0 sits just right of 0. A value beyond 12 gets a bar to the edge."""
    shown = [min(max(v, -12.0), 12.0) for v in values]
    lo = min([0.0] + shown) - 0.5
    hi = max([9.0] + shown) * 1.35 + 0.5
    k = len(rows)
    p = chart.Panel((lo, hi), (0.3, k + 0.85), xlabel=WORDS[lang]["difference"], yticks=[])
    for i, (v, full) in enumerate(zip(shown, solid)):
        y = k - i
        p.rect(min(0.0, v), y - 0.18, max(0.0, v), y + 0.18, "ink" if full else "ink-3", solid=full)
        if mark is not None:
            p.line([mark, mark], [y - 0.24, y + 0.24], "ink-2", 1.6, dashed=True)
    for i, (name, v) in enumerate(zip(rows, shown)):
        y = k - i
        at = max(v, 0.0) + 0.3
        if mark is not None and at - 0.3 <= mark <= at + 0.4:   # the value clear of the dashed mark just past the bar
            at = mark + 0.3
        p.text(lo, y + 0.5, name, "ink-2", anchor="start", halo=True)
        digits = 0 if abs(values[i]) >= 100 else 2
        p.text(at, y, number(values[i], lang, digits), "ink", anchor="start", halo=True)
    return p


def seeing_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["seeing"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(t.copy(), f.copy())) for t, f in _sets()])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    p = _bars(w["rows"], got, lang, [True] * 4, mark=DONE)
    a, b, c, d = (number(v, lang) for v in got)
    same = all(math.isclose(g, s, abs_tol=1e-6) for g, s in zip(got, SEEN))
    say = w["same" if same else "other"].format(a=a, b=b, c=c, d=d)
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang, height=250) + _note(say), alt=w["title"])


def doing_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["doing"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    sporty = SPORTY == 1
    groups = [(SPORTY, NOISE), (SPORTY[sporty], NOISE[sporty]), (SPORTY[~sporty], NOISE[~sporty])]
    got = _call(lambda: [_finite(fn(s.copy(), n.copy())) for s, n in groups])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    p = _bars(w["rows"], [SEEN[0]] + got, lang, [False, True, True, True])
    a, b, c = (number(v, lang) for v in got)
    same = math.isclose(got[0], DONE, abs_tol=1e-6)
    say = w["same" if same else "other"].format(a=a, b=b, c=c)
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang, height=250) + _note(say), alt=w["title"])


def _eight() -> list:
    """Two people of the town for each mix of pill and sport: always the same eight."""
    out = []
    for took, sporty in ((1, 0), (1, 1), (0, 0), (0, 1)):
        out += list(np.flatnonzero((TOOK == took) & (SPORTY == sporty))[:2])
    return out


EIGHT = _eight()


def instead_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["instead"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    people = [(float(FITNESS[i]), int(TOOK[i]), int(SPORTY[i])) for i in EIGHT]
    got = _call(lambda: [_finite(fn(f, t, s)) for f, t, s in people])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    wants = [float(world(1 - t, s, NOISE[i])) for (f, t, s), i in zip(people, EIGHT)]
    shown = [min(max(g, 20.0), 110.0) for g in got]
    xs = [f for f, _, _ in people] + shown
    lo, hi = math.floor(min(xs) / 5) * 5 - 5, math.ceil(max(xs) / 5) * 5 + 5
    p = chart.Panel((lo, hi), (0.3, 12.2), xlabel=WORDS[lang]["fitness"], yticks=[])
    for k, ((f, t, s), g) in enumerate(zip(people, shown)):
        y = 11.6 - 3 * (k // 2) - 0.9 - (k % 2)   # two people under the name of their group
        p.line([f, g], [y, y], "ink-3", 1.6)
        p.points([f], [y], "ink", 4)
        p.points([g], [y], "ink", 4, hollow=True)
    for g_ in range(4):
        f, t, s = people[2 * g_]
        p.text(lo, 11.6 - 3 * g_, w["rows"][(t, s)], "ink-2", anchor="start", halo=True)
    k = sum(math.isclose(g, want, abs_tol=1e-6) for g, want in zip(got, wants))
    say = w["all"] if k == 8 else w["some"].format(k=k)
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang, height=320) + _note(say), alt=w["title"])


# --- the town to explore -----------------------------------------------------------------------------------------------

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


P_STEPS = [round(0.2 + k / 10, 1) for k in range(8)]   # the chances of the slider: 0.2, 0.3, ..., 0.9

EXPLORE_TEXT = {
    "en": {"title": "When sporty people take the pill more often",
           "alt": "Three horizontal bars of a difference in fitness: what seeing gives in the town, what seeing gives when a coin decides, and what doing gives, with a short dashed mark on each row at what doing gives.",
           "head": "Sporty people take the pill with a chance of {p}, the rest with a chance of 0.2. Dashed: what doing gives.",
           "rows": ["seeing: the town", "seeing: the coin decides", "doing: everyone or no one"],
           "took": "{n} of the 2,000 people take the pill.",
           "gap": "Seeing gives {a}, and the pill itself adds {d}: the other {gap} comes from sport.",
           "close": "Sporty people and the rest now take the pill equally often: seeing gives {a}, close to the {d} of doing.",
           "course": "The picture uses the course's `seeing` and `doing`; once yours pass their checks, it uses them.",
           "yours": "The picture uses your `seeing` and your `doing`.",
           "half_seeing": "The picture uses your `seeing` and the course's `doing`.",
           "half_doing": "The picture uses the course's `seeing` and your `doing`."},
    "nl": {"title": "Als sporters de pil vaker nemen",
           "alt": "Drie liggende balken van een verschil in fitheid: wat zien geeft in het dorp, wat zien geeft als een munt beslist, en wat doen geeft, met een kort gestreept streepje op elke rij bij wat doen geeft.",
           "head": "Sporters nemen de pil met een kans van {p}, de rest met een kans van 0,2. Gestreept: wat doen geeft.",
           "rows": ["zien: het dorp", "zien: de munt beslist", "doen: iedereen of niemand"],
           "took": "{n} van de 2.000 mensen nemen de pil.",
           "gap": "Zien geeft {a}, en de pil zelf voegt {d} toe: de andere {gap} komt van sport.",
           "close": "Sporters en de rest nemen de pil nu even vaak: zien geeft {a}, dicht bij de {d} van doen.",
           "course": "De afbeelding gebruikt de `seeing` en de `doing` van de course. Komen je eigen functies door de check, dan gebruikt de afbeelding je eigen functies.",
           "yours": "De afbeelding gebruikt je `seeing` en je `doing`.",
           "half_seeing": "De afbeelding gebruikt je `seeing` en de `doing` van de course.",
           "half_doing": "De afbeelding gebruikt de `seeing` van de course en je `doing`."},
}


def _p_of(p) -> float:
    """The slider's value as one of P_STEPS; 0.7 for anything else."""
    try:
        x = round(float(p), 1)
    except Exception:   # noqa: BLE001
        return 0.7
    return x if x in P_STEPS else 0.7


def explore_html(p, lang: str, seeing_fn=None, doing_fn=None) -> str:
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    p = _p_of(p)
    took = chooses(p)
    fitness = world(took, SPORTY, NOISE)
    seen = None
    if seeing_fn is not None:
        seen = _call(lambda: [_finite(seeing_fn(took.copy(), fitness.copy())),
                              _finite(seeing_fn(COIN.copy(), COIN_FITNESS.copy()))])
        seen = seen if isinstance(seen, list) and None not in seen else None
    done = None
    if doing_fn is not None:
        done = _call(lambda: _finite(doing_fn(SPORTY.copy(), NOISE.copy())))
        done = done if isinstance(done, float) else None
    mine_seeing, mine_doing = seen is not None, done is not None
    if seen is None:
        seen = [float(seeing(took, fitness)), float(seeing(COIN, COIN_FITNESS))]
    if done is None:
        done = float(doing(SPORTY, NOISE))
    p_text = number(p, lang, 1)
    panel = _bars(w["rows"], seen + [done], lang, [True, True, True], mark=done)
    a, d = number(seen[0], lang), number(done, lang)
    gap = seen[0] - done
    say = w["close"].format(a=a, d=d) if p == P_REST else w["gap"].format(a=a, d=d, gap=number(gap, lang))
    n = int(took.sum())
    n_text = f"{n:,}".replace(",", ".") if lang == "nl" else f"{n:,}"
    which = {(False, False): "course", (True, True): "yours", (True, False): "half_seeing", (False, True): "half_doing"}
    body = (_note(w["head"].format(p=p_text)) + _svg([panel], w["alt"], lang, height=220)
            + _note(w["took"].format(n=n_text) + " " + say) + _note(w[which[(mine_seeing, mine_doing)]]))
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["seeing", "doing", "coin", "instead", "rung"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


def _arr(values: list) -> _Val:
    """A small array as the lessons write it: np.array([1, 0, 1])."""
    return _Val(f"np.array({values!r})", np.array(values))


def _show(v) -> str:
    """A value the way code writes it, numbers rounded to six decimals."""
    if isinstance(v, (bool, np.bool_)):
        return repr(bool(v))
    if isinstance(v, np.ndarray):
        inner = ", ".join(_show(x) for x in v.ravel()[:6]) + (", …" if v.size > 6 else "")
        return f"array([{inner}])"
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

# exercise 1: the town, the town of the coin, the six people of the worked example, two people, a tie, True and False
S_CASES = [(_Val("TOOK", TOOK), _Val("FITNESS", FITNESS)), (_Val("COIN", COIN), _Val("COIN_FITNESS", COIN_FITNESS)),
           (_arr(EXAMPLE_TOOK), _arr(EXAMPLE_FITNESS)), (_arr([0, 1]), _arr([3.0, 5.0])),
           (_arr([1, 0, 0, 1]), _arr([60.0, 70.0, 80.0, 90.0])), (_arr([True, False, True]), _arr([4.0, 1.0, 6.0]))]
_S_START = ("def seeing(took, fitness):\n"
            "    with_pill = ...   # the fitness of everyone who took the pill\n"
            "    without = ...     # the fitness of everyone who did not\n"
            "    return with_pill.mean() - without.mean()\n")
_S = (_S_START.replace("with_pill = ...  ", "with_pill = fitness[took == 1]")
      .replace("without = ...    ", "without = fitness[took == 0]"))
_S_SWAPPED = _S.replace("fitness[took == 1]", "fitness[took == @]").replace("fitness[took == 0]", "fitness[took == 1]")
_S_SWAPPED = _S_SWAPPED.replace("@", "0")
_S_EVERYONE = _S.replace("without = fitness[took == 0]", "without = fitness")
_S_TOOK = _S.replace("fitness[took == 1]", "took[took == 1]").replace("fitness[took == 0]", "took[took == 0]")

# exercise 2: the town, then no one sporty, everyone sporty, half and half, one of five sporty
D_CASES = [(_Val("SPORTY", SPORTY), _Val("NOISE", NOISE)), (_arr([0, 0, 0]), _arr([1.0, -2.0, 0.5])),
           (_arr([1, 1]), _arr([0.0, 3.0])), (_arr([1, 0, 1, 0]), _arr([2.0, -1.0, 0.0, 4.0])),
           (_arr([1, 0, 0, 0, 0]), _arr([0.0, 0.0, 0.0, 0.0, 0.0]))]
_D_START = ("def doing(sporty, noise):\n"
            "    everyone = ...   # the mean fitness if everyone takes the pill\n"
            "    no_one = ...     # the mean fitness if no one does\n"
            "    return everyone - no_one\n")
_D = (_D_START.replace("everyone = ...  ", "everyone = world(1, sporty, noise).mean()")
      .replace("no_one = ...    ", "no_one = world(0, sporty, noise).mean()"))
_D_SWAPPED = _D.replace("return everyone - no_one", "return no_one - everyone")
_D_NO_MEAN = _D.replace(".mean()", "")
_D_SUM = _D.replace(".mean()", ".sum()")

# exercise 3: Sam, then four more people with each mix of pill and sport, and someone half a point off
I_CASES = [(71.6, 1, 0), (66.0, 0, 0), (75.0, 1, 1), (70.0, 0, 1), (60.0, 1, 0), (64.5, 1, 1)]
_I_START = ("def instead(fitness, took, sporty):\n"
            "    effect = 4 - 2 * sporty   # what the pill adds for this person\n"
            "    if took == 1:\n"
            "        return ...   # the fitness without the pill\n"
            "    return ...       # the fitness with the pill\n")
_I = (_I_START.replace("        return ...   # the fitness without", "        return fitness - effect   # the fitness without")
      .replace("    return ...       # the fitness with", "    return fitness + effect   # the fitness with"))
_I_SAME = _I.replace("return fitness + effect", "return fitness - effect")
_I_SWAPPED = (_I.replace("return fitness - effect", "return fitness @ effect")
              .replace("return fitness + effect", "return fitness - effect").replace("@", "+"))
_I_AVERAGE = _I.replace("fitness - effect", "fitness - 3.2").replace("fitness + effect", "fitness + 3.2")

EXERCISES = {
    "seeing": FunctionBox(
        name="seeing",
        picture=seeing_picture,
        function="seeing",
        names={},
        start=_S_START,
        solution=_S,
        show=_show,
        visible=S_CASES[:1],
        hidden=S_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_S_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your `with_pill` holds the people without the pill, and `without` the people with it. Which value of `took` belongs to the people who took the pill?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `with_pill` bevat de mensen zonder de pil, en `without` de mensen met de pil. Welke waarde van `took` hoort bij de mensen met de pil?"),
            Mistake("everyone", wrong=_S_EVERYONE,
                    en="`{call}` gives {got}, and it should give {want}: your `without` holds the whole town, the people with the pill included. How do you pick out only the people with `took == 0`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `without` bevat het hele dorp, met de mensen met de pil erbij. Hoe kies je alleen de mensen met `took == 0`?"),
            Mistake("took-values", wrong=_S_TOOK,
                    en="`{call}` gives {got}, and it should give {want}: you pick from `took` itself, so you compare ones with zeros. Which array holds the fitness?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kiest uit `took` zelf, en vergelijkt enen met nullen. In welke array staat de fitheid?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the fitness of everyone who took the pill, and the fitness of everyone who did not.",
                      "nl": "Vervang de twee keer `...`: de fitheid van iedereen met de pil, en de fitheid van iedereen zonder de pil."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(took, fitness)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(took, fitness)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `with_pill` hold the fitness of the people with `took == 1`, and `without` the fitness of the people with `took == 0`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `with_pill` de fitheid van de mensen met `took == 1`, en `without` de fitheid van de mensen met `took == 0`?"},
            "almost": {"en": "Right for the town. But `{call}` gives {got}, and it should give {want}. Does your function work for any two arrays of the same length?",
                       "nl": "Goed voor het dorp. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke twee arrays van dezelfde lengte?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return with_pill.mean() - without.mean()`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return with_pill.mean() - without.mean()`?"},
            "correct": {"en": "Right: the people with the pill score 7.63 higher on average than the people without. That is what seeing gives. The next exercise works out how much of it comes from the pill itself.",
                        "nl": "Goed: de mensen met de pil scoren gemiddeld 7,63 hoger dan de mensen zonder. Zoveel geeft zien. De volgende oefening rekent uit hoeveel daarvan van de pil zelf komt."},
        },
    ),
    "doing": FunctionBox(
        name="doing",
        picture=doing_picture,
        function="doing",
        names={"world": world},
        start=_D_START,
        solution=_D,
        show=_show,
        visible=D_CASES[:1],
        hidden=D_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_D_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: you subtract the town with the pill from the town without it, so the pill seems to cost points. Which mean comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je trekt het dorp met de pil af van het dorp zonder de pil, en de pil lijkt dan punten te kosten. Welk gemiddelde komt eerst?"),
            Mistake("no-mean", wrong=_D_NO_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: your function gives back an array, the difference for every person apart. How do you turn `world(1, sporty, noise)` into one mean?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft een array terug, het verschil voor elke persoon apart. Hoe maak je van `world(1, sporty, noise)` één gemiddelde?"),
            Mistake("sum", wrong=_D_SUM,
                    en="`{call}` gives {got}, and it should give {want}: you add up the fitness of everyone instead of taking the mean, so the answer grows with the size of the town. Which method of an array gives the mean?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de fitheid van iedereen op in plaats van het gemiddelde te nemen, en het antwoord groeit dan met de grootte van het dorp. Welke methode van een array geeft het gemiddelde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the mean fitness if everyone takes the pill, and if no one does. Use `world`: its first value is the pill, 1 or 0, for everyone at once.",
                      "nl": "Vervang de twee keer `...`: de gemiddelde fitheid als iedereen de pil neemt, en als niemand de pil neemt. Gebruik `world`: de eerste waarde is de pil, 1 of 0, voor iedereen tegelijk."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(sporty, noise)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(sporty, noise)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `everyone` the mean of `world` with the pill set to 1 for everyone, and `no_one` the mean with the pill set to 0?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `everyone` het gemiddelde van `world` met de pil op 1 voor iedereen, en `no_one` het gemiddelde met de pil op 0?"},
            "almost": {"en": "Right for the town. But `{call}` gives {got}, and it should give {want}. Does your function work out the difference from the `sporty` and `noise` it gets?",
                       "nl": "Goed voor het dorp. Maar `{call}` geeft {got}, en het moet {want} zijn. Rekent je functie het verschil uit met de `sporty` en `noise` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return everyone - no_one`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return everyone - no_one`?"},
            "correct": {"en": "Right: if everyone takes the pill, the town scores 3.20 higher on average than if no one does. Seeing gave 7.63: more than half of that came from sport, not from the pill.",
                        "nl": "Goed: het dorp scoort gemiddeld 3,20 hoger als iedereen de pil neemt dan als niemand de pil neemt. Zien gaf 7,63: meer dan de helft daarvan kwam van sport, niet van de pil."},
        },
    ),
    "instead": FunctionBox(
        name="instead",
        picture=instead_picture,
        function="instead",
        names={},
        start=_I_START,
        solution=_I,
        show=_show,
        visible=I_CASES[:1],
        hidden=I_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("same-way", wrong=_I_SAME, state="almost",
                    en="Right for Sam. But `{call}` gives {got}, and it should give {want}: someone without the pill would have scored more with it, and your function takes the effect off both ways. What happens to the fitness when the pill comes in?",
                    nl="Goed voor Sam. Maar `{call}` geeft {got}, en het moet {want} zijn: iemand zonder de pil had met de pil meer gescoord, en je functie trekt het effect er beide keren af. Wat gebeurt er met de fitheid als de pil erbij komt?"),
            Mistake("swapped", wrong=_I_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: Sam took the pill, so without it Sam would have scored less, and your function adds the effect. Which way does the fitness go when the pill goes away?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: Sam nam de pil en had zonder de pil minder gescoord, maar je functie telt het effect erbij op. Welke kant gaat de fitheid op als de pil wegvalt?"),
            Mistake("average", wrong=_I_AVERAGE,
                    en="`{call}` gives {got}, and it should give {want}: you use 3.2, the mean effect over the whole town. The rule of the town says what the pill adds for this one person: what is `effect` for Sam?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gebruikt 3,2, het gemiddelde effect over het hele dorp. De regel van het dorp zegt wat de pil toevoegt voor deze ene persoon: wat is `effect` voor Sam?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the fitness without the pill for someone who took it, and the fitness with the pill for someone who did not.",
                      "nl": "Vervang de twee keer `...`: de fitheid zonder de pil voor iemand met de pil, en de fitheid met de pil voor iemand zonder de pil."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(fitness, took, sporty)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(fitness, took, sporty)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Without the pill, does someone who took it lose `effect` points, and does someone who did not gain `effect` points with it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Trek je bij iemand met de pil het `effect` af, en tel je het bij iemand zonder de pil erbij op?"},
            "almost": {"en": "Right for Sam. But `{call}` gives {got}, and it should give {want}. Does your function use the `effect` of this person: 4 without sport and 2 with sport?",
                       "nl": "Goed voor Sam. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie het `effect` van deze persoon: 4 zonder sport en 2 met sport?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does each way through the `if` end with its own `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt elke weg door de `if` met een eigen `return`?"},
            "correct": {"en": "Right: without the pill, Sam would have scored 67.6 instead of 71.6. No coin and no experiment can show this: it comes from the rule of the town, a model of how fitness comes about.",
                        "nl": "Goed: zonder de pil had Sam 67,6 gescoord in plaats van 71,6. Geen munt en geen experiment kan dat laten zien: het komt uit de regel van het dorp, een model van hoe fitheid ontstaat."},
        },
    ),
}

CASES = [
    ("seeing", _S_START, "empty", None),
    ("seeing", _S, "correct", None),
    ("seeing", _S_SWAPPED, "wrong", "swapped"),
    ("seeing", _S_EVERYONE, "wrong", "everyone"),
    ("seeing", _S_TOOK, "wrong", "took-values"),
    ("seeing", _S_START.replace("with_pill = ...  ", "with_pill = fitness[took == 1]"), "wrong", "dots-left"),
    ("seeing", "def seeing(took, fitness):\n    return fitness[took == 1].mean() - fitness[took != 1].mean()\n", "correct", None),
    ("seeing", f"def seeing(took, fitness):\n    return {float(seeing(TOOK, FITNESS))!r}\n", "almost", None),
    ("doing", _D_START, "empty", None),
    ("doing", _D, "correct", None),
    ("doing", _D_SWAPPED, "wrong", "swapped"),
    ("doing", _D_NO_MEAN, "wrong", "no-mean"),
    ("doing", _D_SUM, "wrong", "sum"),
    ("doing", "def doing(sporty, noise):\n    return (world(1, sporty, noise) - world(0, sporty, noise)).mean()\n", "correct", None),
    ("doing", f"def doing(sporty, noise):\n    return {float(doing(SPORTY, NOISE))!r}\n", "almost", None),
    ("instead", _I_START, "empty", None),
    ("instead", _I, "correct", None),
    ("instead", _I_SAME, "almost", "same-way"),
    ("instead", _I_SWAPPED, "wrong", "swapped"),
    ("instead", _I_AVERAGE, "wrong", "average"),
    ("instead", "def instead(fitness, took, sporty):\n    if took == 1:\n        return fitness - 4\n    return fitness + 4\n",
     "almost", None),
    ("instead", "def instead(fitness, took, sporty):\n    effect = 4 - 2 * sporty\n"
                "    return fitness - effect if took else fitness + effect\n", "correct", None),
]
