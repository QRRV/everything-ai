# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson causal-diagrams: three small simulated worlds, one for each way a third variable Z can hang
together with a cause X and an outcome Y. In the world of the pill, sport is a confounder: it causes the pill and
fitness. In the world of the app, practice is a mediator: the app makes people practice more, and practice raises the
score. In the world of the academy, admission is a collider: talent and effort both help an athlete get in. within,
role and estimate, the functions the learner writes, their pictures, and the three worlds to explore.

Each world has 2,000 made-up people and an effect built in: the pill adds 3 points of fitness, the app adds 1 point by
itself and 4 through practice, which it makes 50 percentage points more likely (3 on average), and talent adds nothing
to effort. Everything is simulated with a fixed seed, so the learner knows the true answer."""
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

# --- the three worlds and the course's functions -----------------------------------------------------------------------

N = 2000                                                      # people in each world
SEEDS = {"confounder": 310, "mediator": 291, "collider": 7}   # the same three worlds every time
SHAPES = ("confounder", "mediator", "collider")
TRUE = {"confounder": 3.0, "mediator": 3.0, "collider": 0.0}  # the effect of X on Y built into each world


def _pill_world():
    """Sport is a confounder: 40 % are sporty, sporty people take the pill with a chance of 0.7 and the rest with 0.2,
    and fitness is 60, plus 10 for sport, plus 3 for the pill, plus some noise."""
    rng = np.random.default_rng(SEEDS["confounder"])
    sporty = (rng.random(N) < 0.4).astype(int)
    pill = (rng.random(N) < np.where(sporty == 1, 0.7, 0.2)).astype(int)
    fitness = np.round(60 + 3 * pill + 10 * sporty + rng.normal(0, 5, N), 1)
    return pill, fitness, sporty


def _app_world():
    """Practice is a mediator: a coin decides who gets the app, the app raises the chance to practice a lot from 0.3 to
    0.8, and the score is 60, plus 1 for the app, plus 4 for practice, plus some noise."""
    rng = np.random.default_rng(SEEDS["mediator"])
    app = (rng.random(N) < 0.5).astype(int)
    practice = (rng.random(N) < np.where(app == 1, 0.8, 0.3)).astype(int)
    score = np.round(60 + 1 * app + 4 * practice + rng.normal(0, 5, N), 1)
    return app, score, practice


def _academy_world():
    """Admission is a collider: 30 % have talent, effort is a score around 50 on its own, and an athlete gets in when
    15 for talent plus the effort plus some luck comes above 62."""
    rng = np.random.default_rng(SEEDS["collider"])
    talent = (rng.random(N) < 0.3).astype(int)
    effort = np.round(rng.normal(50, 10, N), 1)
    admitted = (15 * talent + effort + rng.normal(0, 5, N) > 62).astype(int)
    return talent, effort, admitted


PILL, FITNESS, SPORTY = _pill_world()
APP, SCORE, PRACTICE = _app_world()
TALENT, EFFORT, ADMITTED = _academy_world()
for _a in (PILL, FITNESS, SPORTY, APP, SCORE, PRACTICE, TALENT, EFFORT, ADMITTED):
    _a.setflags(write=False)
WORLDS = {"confounder": (PILL, FITNESS, SPORTY), "mediator": (APP, SCORE, PRACTICE),
          "collider": (TALENT, EFFORT, ADMITTED)}

# the diagram of each world: every variable with the list of its parents, the variables with an arrow into it
CONFOUNDER = {"X": ["Z"], "Y": ["X", "Z"], "Z": []}
MEDIATOR = {"X": [], "Y": ["X", "Z"], "Z": ["X"]}
COLLIDER = {"X": [], "Y": [], "Z": ["X", "Y"]}
DIAGRAMS = {"confounder": CONFOUNDER, "mediator": MEDIATOR, "collider": COLLIDER}


def seeing(x, y):
    """Everyone together: the mean y of the people with x == 1 minus that of the people with x == 0."""
    return y[x == 1].mean() - y[x == 0].mean()


def within(x, y, z):
    """The course's solution of exercise 1: the gap within each group of z, weighted by the share of the group."""
    total = 0
    for group in (0, 1):
        x_g = x[z == group]
        y_g = y[z == group]
        gap = y_g[x_g == 1].mean() - y_g[x_g == 0].mean()
        total = total + gap * len(x_g) / len(x)
    return total


def role(parents):
    """The course's solution of exercise 3: the role of Z for the effect of X on Y in a diagram."""
    if "Z" in parents["X"] and "Z" in parents["Y"]:
        return "confounder"
    if "X" in parents["Z"] and "Z" in parents["Y"]:
        return "mediator"
    if "X" in parents["Z"] and "Y" in parents["Z"]:
        return "collider"
    return "none"


def estimate(x, y, z, parents):
    """The course's solution of exercise 4: within the groups of z for a confounder, everyone together otherwise."""
    if role(parents) == "confounder":
        return within(x, y, z)
    return seeing(x, y)


def only(x, y, z):
    """Seeing among the people with z == 1 alone: a selection on z."""
    return seeing(x[z == 1], y[z == 1])


EXAMPLE_PILL = [1, 1, 0, 1, 0, 0, 0, 0]
EXAMPLE_SPORTY = [1, 1, 1, 0, 0, 0, 0, 0]
EXAMPLE_FITNESS = [72.0, 74.0, 70.0, 64.0, 58.0, 60.0, 61.0, 61.0]


def example_values():
    """What the worked example prints: everyone together, then the gap and the share of each group of sport."""
    pill, sporty, fitness = np.array(EXAMPLE_PILL), np.array(EXAMPLE_SPORTY), np.array(EXAMPLE_FITNESS)
    out = [float(seeing(pill, fitness))]
    for group in (0, 1):
        p, f = pill[sporty == group], fitness[sporty == group]
        out += [float(seeing(p, f)), len(p) / len(pill)]
    return out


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
    "en": {"difference": "difference", "effort": "effort",
           "confounder": ("sport", "pill", "fitness"), "mediator": ("practice", "app", "score"),
           "collider": ("admitted", "talent", "effort"),
           "talented": "talent", "rest": "no talent"},
    "nl": {"difference": "verschil", "effort": "inzet",
           "confounder": ("sport", "pil", "fitheid"), "mediator": ("oefenen", "app", "score"),
           "collider": ("toegelaten", "talent", "inzet"),
           "talented": "talent", "rest": "geen talent"},
}

BOX_W, BOX_H = 96, 30   # a box of a world's diagram


def _box(cx: float, cy: float, w: float, h: float, label: str, filled: bool, size: float = 12.5) -> str:
    fill = "color-mix(in srgb, var(--ea-data) 22%, var(--ea-page))" if filled else "var(--ea-page)"
    return (f'<rect x="{cx - w / 2 + 0.75:.1f}" y="{cy - h / 2 + 0.75:.1f}" width="{w - 1.5:.1f}" height="{h - 1.5:.1f}" '
            f'rx="6" style="fill:{fill};stroke:var(--ea-ink);stroke-width:1.5"/>'
            f'<text x="{cx:.1f}" y="{cy + size * 0.36:.1f}" style="font-size:{size}px;font-weight:600;fill:var(--ea-ink);'
            f'text-anchor:middle">{html.escape(label)}</text>')


def _arrow(a: tuple, b: tuple, w: float, h: float) -> str:
    """An arrow from the edge of the box around a to the edge of the box around b, both w by h."""
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    t = min(w / 2 / abs(dx) if dx else math.inf, h / 2 / abs(dy) if dy else math.inf)   # where it leaves a box
    sx, sy = x1 + dx * t, y1 + dy * t
    ex, ey = x2 - dx * t, y2 - dy * t
    d = max(math.hypot(ex - sx, ey - sy), 1)
    ux, uy = (ex - sx) / d, (ey - sy) / d
    ex, ey = ex - ux * 2, ey - uy * 2
    head = (f"M{ex - 8 * ux - 4.5 * uy:.1f} {ey - 8 * uy + 4.5 * ux:.1f} L{ex:.1f} {ey:.1f} "
            f"L{ex - 8 * ux + 4.5 * uy:.1f} {ey - 8 * uy - 4.5 * ux:.1f}")
    return (f'<path d="M{sx:.1f} {sy:.1f} L{ex:.1f} {ey:.1f} {head}" style="fill:none;stroke:var(--ea-ink-3);'
            f'stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round"/>')


def _arrows(parents: dict, at: dict, w: float, h: float) -> str:
    return "".join(_arrow(at[p], at[node], w, h) for node in ("X", "Y", "Z") for p in parents[node])


def _world_rows(lang: str, shapes, heads: dict) -> tuple:
    """The diagrams of these worlds, one row each: a heading, then X and Y on one line with Z above them, or below
    them for the collider. Gives the svg parts and the height."""
    parts, top = [], 0
    for shape in shapes:
        z, x, y = WORDS[lang][shape]
        low = shape == "collider"
        base = top + (30 if heads.get(shape) else 2)
        upper, lower = base + 16, base + 64
        at = {"X": (56, upper if low else lower), "Y": (274, upper if low else lower), "Z": (165, lower if low else upper)}
        if heads.get(shape):
            parts.append(f'<text x="0" y="{top + 13}" style="font-size:12px;fill:var(--ea-ink-2)">'
                         f'{_marked(heads[shape])}</text>')
        parts.append(_arrows(DIAGRAMS[shape], at, BOX_W, BOX_H))
        for key, label in (("X", x), ("Y", y), ("Z", z)):
            parts.append(_box(*at[key], BOX_W, BOX_H, label, key == "Z"))
        top = base + 96
    return parts, top - 14


def _diagram_svg(lang: str, shapes, heads: dict, alt: str) -> str:
    parts, h = _world_rows(lang, shapes, heads)
    return (f'<svg viewBox="0 0 330 {h}" role="img" aria-label="{html.escape(alt)}" style="width:100%;max-width:330px;'
            f'height:auto;font-family:var(--ea-font-ui)">{"".join(parts)}</svg>')


IDEA_TEXT = {
    "en": {"title": "Three shapes of a causal diagram",
           "alt": "Three causal diagrams, one row each. Confounder: an arrow from sport to the pill and to fitness, and from the pill to fitness. Mediator: an arrow from the app to practice, from practice to the score, and from the app to the score. Collider: an arrow from talent to admitted and from effort to admitted, and none between talent and effort.",
           "heads": {"confounder": "Confounder: sport causes both", "mediator": "Mediator: practice lies on the path",
                     "collider": "Collider: talent and effort both cause it"},
           "note": "An arrow points from a cause to what it affects. Gray: the third variable, Z. In each row the question is the same: what does the variable on the left do to the variable on the right?"},
    "nl": {"title": "Drie vormen van een causaal diagram",
           "alt": "Drie causale diagrammen, elk op een eigen rij. Confounder: een pijl van sport naar de pil en naar fitheid, en van de pil naar fitheid. Mediator: een pijl van de app naar oefenen, van oefenen naar de score, en van de app naar de score. Collider: een pijl van talent naar toegelaten en van inzet naar toegelaten, en geen pijl tussen talent en inzet.",
           "heads": {"confounder": "Confounder: sport veroorzaakt allebei", "mediator": "Mediator: oefenen ligt op de weg",
                     "collider": "Collider: talent en inzet veroorzaken allebei"},
           "note": "Een pijl wijst van een oorzaak naar wat de oorzaak beïnvloedt. Grijs: de derde variabele, Z. In elke rij is de vraag dezelfde: wat doet de variabele links met de variabele rechts?"},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    return yours.figure(t["title"], _diagram_svg(lang, SHAPES, t["heads"], t["alt"]) + _note(t["note"]), alt=t["title"])


ACADEMY_TEXT = {
    "en": {"title": "Who gets into the academy",
           "alt": "Two rows of dots on an effort scale from 20 to 80: 100 athletes with talent and 100 without, filled for the athletes who got in and open for the rest. A dashed upright line marks the mean effort of each whole row, close to 50 in both. A solid upright line marks the mean effort of the admitted athletes in each row: about 56 with talent and 64 without.",
           "note": "Each dot is one of 100 athletes of a row; filled: admitted, open: not admitted. Dashed: the mean effort of all who applied, {a} with talent and {b} without. Solid: the mean of the admitted, {c} with talent and {d} without. {share} of the admitted have talent, against 30 % of all who applied."},
    "nl": {"title": "Wie de academie binnenkomt",
           "alt": "Twee rijen stippen op een schaal van inzet van 20 tot 80: 100 sporters met talent en 100 zonder, dicht voor de sporters met een plek en open voor de rest. Een gestreept staand streepje geeft de gemiddelde inzet van elke hele rij aan, in beide rijen dicht bij 50. Een doorgetrokken staand streepje geeft de gemiddelde inzet van de toegelaten sporters in elke rij aan: ongeveer 56 met talent en 64 zonder.",
           "note": "Elke stip is een van 100 sporters uit een rij; dicht: toegelaten, open: niet toegelaten. Gestreept: de gemiddelde inzet van iedereen met een aanmelding, {a} met talent en {b} zonder. Doorgetrokken: het gemiddelde van de toegelaten sporters, {c} met talent en {d} zonder. Van de toegelaten sporters heeft {share} talent, tegen 30 % van alle aanmeldingen."},
}


def academy_means() -> dict:
    """The mean effort of everyone and of the admitted, with talent and without, and the share with talent among the
    admitted."""
    t, a = TALENT == 1, ADMITTED == 1
    return {"all_talent": float(EFFORT[t].mean()), "all_rest": float(EFFORT[~t].mean()),
            "in_talent": float(EFFORT[t & a].mean()), "in_rest": float(EFFORT[~t & a].mean()),
            "share": float(TALENT[a].mean())}


def academy_html(lang: str) -> str:
    lang = _lang(lang)
    w, t = WORDS[lang], ACADEMY_TEXT[lang]
    m = academy_means()
    p = chart.Panel((20, 80), (0, 2.45), xlabel=w["effort"], xticks=[20, 30, 40, 50, 60, 70, 80], yticks=[])
    jitter = np.random.default_rng(5).uniform(-0.26, 0.26, N)
    for talent, y, everyone, admitted in ((1, 1.5, m["all_talent"], m["in_talent"]),
                                          (0, 0.5, m["all_rest"], m["in_rest"])):
        people = np.flatnonzero(TALENT == talent)[:100]
        xs = np.clip(EFFORT[people], 20.5, 79.5)
        ys = y + jitter[people]
        got_in = ADMITTED[people] == 1
        p.points(xs[got_in], ys[got_in], "data", 2.6)
        p.points(xs[~got_in], ys[~got_in], "data", 2.6, hollow=True)
        p.line([everyone, everyone], [y - 0.36, y + 0.36], "ink-2", 1.8, dashed=True)
        p.line([admitted, admitted], [y - 0.36, y + 0.36], "ink", 2.5)
        p.text(20, y + 0.5, w["talented"] if talent else w["rest"], "ink-2", anchor="start")
        p.text(admitted, y + 0.5, number(admitted, lang, 1), "ink", halo=True)
    share = f"{round(100 * m['share'])} %"
    note = t["note"].format(a=number(m["all_talent"], lang, 1), b=number(m["all_rest"], lang, 1),
                            c=number(m["in_talent"], lang, 1), d=number(m["in_rest"], lang, 1), share=share)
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
    """v as a finite float, or None; True and False are not numbers here."""
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        x = float(v)
    except Exception:   # noqa: BLE001
        return None
    return x if math.isfinite(x) else None


def _copies(shape: str) -> tuple:
    return tuple(a.copy() for a in WORLDS[shape])


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "within": {
            "title": "Within groups, in three worlds",
            "alt": "Six horizontal bars of a difference, two for each of the three worlds: an open bar for everyone together, and a filled bar worked out with your function, within the groups of the third variable. A short dashed mark on each row at the effect built into its world: 3 for the pill, 3 for the app and 0 for talent.",
            "head": "Open: everyone together. Filled: your `within`, within the groups of the third variable. Dashed: the effect built into each world.",
            "rows": ["pill: everyone together", "pill: within sport", "app: everyone together", "app: within practice",
                     "talent: everyone together", "talent: within admission"],
            "same": "Your `within` gives {a} for the pill, close to the 3 built in, but {b} for the app, where 3 is built in, and {c} for talent, where 0 is built in.",
            "other": "Your `within` gives {a}, {b} and {c}; comparing within the groups gives 3.00, 1.00 and −6.69.",
            "none": "Your `within` stops with an error, takes too long or gives something other than a number: there is nothing to draw yet."},
        "role": {
            "title": "Six diagrams, read by your function",
            "alt": "Six small causal diagrams of X, Y and Z, in two columns. Under each diagram, the role your function gives Z, and, when it is not right, the role it should give.",
            "head": "Each diagram asks what Z is for the effect of X on Y. Under it: what your `role` says.",
            "names": ["MEDIATOR", "COLLIDER", "CONFOUNDER", "a chain", "Z only causes Y", "X only causes Z"],
            "yours": "yours: {r}",
            "should": "should be: {r}",
            "all": "Your `role` reads all 6 diagrams right.",
            "some": "Your `role` reads {k} of the 6 diagrams right.",
            "none": "Your `role` stops with an error, takes too long or gives something other than a word: there is nothing to draw yet."},
        "estimate": {
            "title": "Your estimate in three worlds",
            "alt": "Three horizontal bars of a difference worked out with your function, one for each world: the pill with sport as a confounder, the app with practice as a mediator, and talent with admission as a collider. A short dashed mark on each row at the effect built into its world.",
            "head": "Your `estimate` in each world, with the diagram of that world. Dashed: the effect built in.",
            "rows": ["pill, sport a confounder", "app, practice a mediator", "talent, admission a collider"],
            "same": "Your `estimate` gives {a}, {b} and {c}: close to the effects built in, 3, 3 and 0, in all three worlds.",
            "other": "Your `estimate` gives {a}, {b} and {c}; the effects built in are 3, 3 and 0.",
            "none": "Your `estimate` stops with an error, takes too long or gives something other than a number: there is nothing to draw yet."},
    },
    "nl": {
        "within": {
            "title": "Binnen groepen, in drie werelden",
            "alt": "Zes liggende balken van een verschil, twee voor elk van de drie werelden: een open balk voor iedereen samen, en een dichte balk uitgerekend met je functie, binnen de groepen van de derde variabele. Een kort gestreept streepje op elke rij bij het effect in de wereld van de rij: 3 voor de pil, 3 voor de app en 0 voor talent.",
            "head": "Open: iedereen samen. Dicht: je `within`, binnen de groepen van de derde variabele. Gestreept: het effect in elke wereld.",
            "rows": ["pil: iedereen samen", "pil: binnen sport", "app: iedereen samen", "app: binnen oefenen",
                     "talent: iedereen samen", "talent: binnen toelating"],
            "same": "Je `within` geeft {a} voor de pil, dicht bij de ingebouwde 3. Voor de app geeft je `within` {b}, met 3 ingebouwd, en voor talent {c}, met 0 ingebouwd.",
            "other": "Je `within` geeft {a}, {b} en {c}; binnen de groepen vergelijken geeft 3,00, 1,00 en −6,69.",
            "none": "Je `within` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog niets te tekenen."},
        "role": {
            "title": "Zes diagrammen, gelezen door je functie",
            "alt": "Zes kleine causale diagrammen van X, Y en Z, in twee kolommen. Onder elk diagram de rol volgens je functie, en bij een fout ook de goede rol.",
            "head": "Elk diagram vraagt wat Z is voor het effect van X op Y. Eronder: wat je `role` zegt.",
            "names": ["MEDIATOR", "COLLIDER", "CONFOUNDER", "een keten", "Z veroorzaakt alleen Y",
                      "X veroorzaakt alleen Z"],
            "yours": "jouw rol: {r}",
            "should": "goed: {r}",
            "all": "Je `role` leest alle 6 diagrammen goed.",
            "some": "Je `role` leest {k} van de 6 diagrammen goed.",
            "none": "Je `role` stopt met een fout, duurt te lang of geeft iets anders dan een woord: er valt nog niets te tekenen."},
        "estimate": {
            "title": "Je schatting in drie werelden",
            "alt": "Drie liggende balken van een verschil uitgerekend met je functie, één voor elke wereld: de pil met sport als confounder, de app met oefenen als mediator, en talent met toelating als collider. Een kort gestreept streepje op elke rij bij het effect in de wereld van de rij.",
            "head": "Je `estimate` in elke wereld, met het diagram van de wereld. Gestreept: het ingebouwde effect.",
            "rows": ["pil, sport een confounder", "app, oefenen een mediator", "talent, toelating een collider"],
            "same": "Je `estimate` geeft {a}, {b} en {c}: in alle drie de werelden dicht bij de ingebouwde effecten, 3, 3 en 0.",
            "other": "Je `estimate` geeft {a}, {b} en {c}; de ingebouwde effecten zijn 3, 3 en 0.",
            "none": "Je `estimate` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])


def _bars(rows: list, values: list, lang: str, solid: list, marks: list | None = None) -> chart.Panel:
    """Horizontal bars, one row each from the top, with the row's name above its bar and the value just past its end;
    the value of a bar to the left of 0 sits just right of 0. A short dashed mark on a row at its entry of marks, if
    any. A value beyond 12 gets a bar to the edge."""
    shown = [min(max(v, -12.0), 12.0) for v in values]
    marks = marks or [None] * len(rows)
    lo = min([0.0] + shown) - 0.5
    hi = max([9.0] + shown) * 1.35 + 0.5
    k = len(rows)
    p = chart.Panel((lo, hi), (0.3, k + 0.85), xlabel=WORDS[lang]["difference"], yticks=[])
    for i, (v, full, mark) in enumerate(zip(shown, solid, marks)):
        y = k - i
        p.rect(min(0.0, v), y - 0.18, max(0.0, v), y + 0.18, "ink" if full else "ink-3", solid=full)
        if mark is not None:
            p.line([mark, mark], [y - 0.24, y + 0.24], "ink-2", 1.6, dashed=True)
    for i, (name, v, mark) in enumerate(zip(rows, shown, marks)):
        y = k - i
        at = max(v, 0.0) + 0.3
        if mark is not None and at - 0.3 <= mark <= at + 0.4:   # the value clear of the dashed mark just past the bar
            at = mark + 0.3
        p.text(lo, y + 0.5, name, "ink-2", anchor="start", halo=True)
        digits = 0 if abs(values[i]) >= 100 else 2
        p.text(at, y, number(values[i], lang, digits), "ink", anchor="start", halo=True)
    return p


SEEN = {s: float(seeing(*WORLDS[s][:2])) for s in SHAPES}       # 7.98, 2.99 and 0.00
WITHIN = {s: float(within(*WORLDS[s])) for s in SHAPES}        # 3.00, 1.00 and −6.69
ONLY = {s: float(only(*WORLDS[s])) for s in SHAPES}            # 3.18, 1.01 and −7.56
ESTIMATE = {s: float(estimate(*WORLDS[s], DIAGRAMS[s])) for s in SHAPES}


def within_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["within"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(*_copies(s))) for s in SHAPES])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    values, marks = [], []
    for s, g in zip(SHAPES, got):
        values += [SEEN[s], g]
        marks += [TRUE[s], TRUE[s]]
    p = _bars(w["rows"], values, lang, [False, True] * 3, marks)
    a, b, c = (number(v, lang) for v in got)
    same = all(math.isclose(g, WITHIN[s], abs_tol=1e-6) for g, s in zip(got, SHAPES))
    say = w["same" if same else "other"].format(a=a, b=b, c=c)
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang, height=330) + _note(say), alt=w["title"])


CHAIN = {"X": [], "Y": ["Z"], "Z": ["X"]}             # X → Z → Y, nothing else
ONLY_Y = {"X": [], "Y": ["X", "Z"], "Z": []}          # Z causes Y alone
ONLY_X = {"X": [], "Y": ["X"], "Z": ["X"]}            # X causes Z, and Z causes nothing
SIX = [MEDIATOR, COLLIDER, CONFOUNDER, CHAIN, ONLY_Y, ONLY_X]   # the diagrams of the role picture


def role_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["role"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [fn(copy.deepcopy(d)) for d in SIX])
    if not isinstance(got, list) or not all(isinstance(g, str) for g in got):
        return _none(w, head)
    parts, k = [], 0
    for i, (d, g) in enumerate(zip(SIX, got)):
        left, top = 168 * (i % 2), 136 * (i // 2)
        at = {"X": (left + 22, top + 80), "Y": (left + 140, top + 80), "Z": (left + 81, top + 32)}
        parts.append(f'<text x="{left + 81}" y="{top + 11}" style="font-size:11.5px;fill:var(--ea-ink-3);'
                     f'text-anchor:middle">{html.escape(w["names"][i])}</text>')
        parts.append(_arrows(d, at, 34, 24))
        for key in ("X", "Y", "Z"):
            parts.append(_box(*at[key], 34, 24, key, key == "Z", size=12))
        want = role(d)
        right = g == want
        k += right
        parts.append(f'<text x="{left + 81}" y="{top + 110}" style="font-size:12px;font-weight:600;fill:var(--ea-ink);'
                     f'text-anchor:middle">{html.escape(w["yours"].format(r=g[:14]))}</text>')
        if not right:
            parts.append(f'<text x="{left + 81}" y="{top + 125}" style="font-size:12px;fill:var(--ea-loss-text);'
                         f'text-anchor:middle">{html.escape(w["should"].format(r=want))}</text>')
    svg = (f'<svg viewBox="0 0 330 400" role="img" aria-label="{html.escape(w["alt"])}" style="width:100%;'
           f'max-width:330px;height:auto;font-family:var(--ea-font-ui)">{"".join(parts)}</svg>')
    say = w["all"] if k == 6 else w["some"].format(k=k)
    return yours.figure(w["title"], head + svg + _note(say), alt=w["title"])


def estimate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["estimate"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(*_copies(s), copy.deepcopy(DIAGRAMS[s]))) for s in SHAPES])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    p = _bars(w["rows"], got, lang, [True] * 3, [TRUE[s] for s in SHAPES])
    a, b, c = (number(v, lang) for v in got)
    same = all(math.isclose(g, ESTIMATE[s], abs_tol=1e-6) for g, s in zip(got, SHAPES))
    say = w["same" if same else "other"].format(a=a, b=b, c=c)
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang, height=210) + _note(say), alt=w["title"])


# --- the three worlds to explore ---------------------------------------------------------------------------------------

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


EXPLORE_TEXT = {
    "en": {
        "confounder": {"title": "The pill, with sport as a confounder",
                       "alt": "The causal diagram of the world of the pill, and three horizontal bars of a difference in fitness: everyone together, within the groups of sport, and only sporty people, with a short dashed mark on each row at the 3 points built in.",
                       "head": "What does the pill do to fitness? Dashed: the 3 points built in.",
                       "rows": ["everyone together", "within the groups of sport", "only sporty people"],
                       "say": "Sport makes people take the pill and makes them fitter: everyone together gives {a}, with sport mixed in, and within the groups of sport gives {b}, close to the 3 built in."},
        "mediator": {"title": "The app, with practice as a mediator",
                     "alt": "The causal diagram of the world of the app, and three horizontal bars of a difference in score: everyone together, within the groups of practice, and only people who practice a lot, with a short dashed mark on each row at the 3 points built in on average.",
                     "head": "What does the app do to the score? Dashed: the 3 points built in, on average.",
                     "rows": ["everyone together", "within the groups of practice", "only people who practice a lot"],
                     "say": "The app makes people practice, and practice raises the score: everyone together gives {a}, close to the 3 built in, and within the groups of practice gives {b}, only the part that does not run through practice."},
        "collider": {"title": "Talent, with admission as a collider",
                     "alt": "The causal diagram of the world of the academy, and three horizontal bars of a difference in effort: everyone together, within the groups of admission, and only the admitted athletes, with a short dashed mark on each row at 0, the effect built in.",
                     "head": "What does talent do to effort? Dashed: 0, nothing is built in.",
                     "rows": ["everyone together", "within the groups of admission", "only the admitted athletes"],
                     "say": "Talent and effort both help an athlete get in: everyone together gives {a}, right, but within the groups of admission gives {b}, and only the admitted {c}: an association out of nothing."},
        "course": "The picture uses the course's `within`; once yours passes its check, it uses yours.",
        "yours": "The picture uses your `within`."},
    "nl": {
        "confounder": {"title": "De pil, met sport als confounder",
                       "alt": "Het causale diagram van de wereld van de pil, en drie liggende balken van een verschil in fitheid: iedereen samen, binnen de groepen van sport, en alleen sporters, met een kort gestreept streepje op elke rij bij de ingebouwde 3 punten.",
                       "head": "Wat doet de pil met fitheid? Gestreept: de ingebouwde 3 punten.",
                       "rows": ["iedereen samen", "binnen de groepen van sport", "alleen sporters"],
                       "say": "Sport laat mensen de pil nemen en maakt mensen fitter: iedereen samen geeft {a}, met sport erdoorheen, en binnen de groepen van sport geeft {b}, dicht bij de ingebouwde 3."},
        "mediator": {"title": "De app, met oefenen als mediator",
                     "alt": "Het causale diagram van de wereld van de app, en drie liggende balken van een verschil in score: iedereen samen, binnen de groepen van oefenen, en alleen wie veel oefent, met een kort gestreept streepje op elke rij bij de gemiddeld ingebouwde 3 punten.",
                     "head": "Wat doet de app met de score? Gestreept: de ingebouwde 3 punten, gemiddeld.",
                     "rows": ["iedereen samen", "binnen de groepen van oefenen", "alleen wie veel oefent"],
                     "say": "De app laat mensen oefenen, en oefenen verhoogt de score: iedereen samen geeft {a}, dicht bij de ingebouwde 3, en binnen de groepen van oefenen geeft {b}, alleen het deel buiten het oefenen om."},
        "collider": {"title": "Talent, met toelating als collider",
                     "alt": "Het causale diagram van de wereld van de academie, en drie liggende balken van een verschil in inzet: iedereen samen, binnen de groepen van toelating, en alleen de toegelaten sporters, met een kort gestreept streepje op elke rij bij 0, het ingebouwde effect.",
                     "head": "Wat doet talent met inzet? Gestreept: 0, er is niets ingebouwd.",
                     "rows": ["iedereen samen", "binnen de groepen van toelating", "alleen de toegelaten sporters"],
                     "say": "Talent en inzet helpen allebei om binnen te komen: iedereen samen geeft {a}, goed, maar binnen de groepen van toelating geeft {b}, en alleen de toegelaten sporters {c}: een verband uit het niets."},
        "course": "De afbeelding gebruikt de `within` van de course. Komt je eigen `within` door de check, dan gebruikt de afbeelding je eigen functie.",
        "yours": "De afbeelding gebruikt je `within`."},
}


def _shape_of(world) -> str:
    return world if world in SHAPES else "confounder"


def explore_html(world, lang: str, within_fn=None) -> str:
    lang = _lang(lang)
    shape = _shape_of(world)
    w = EXPLORE_TEXT[lang]
    t = w[shape]
    arrays = WORLDS[shape]
    mine = None
    if within_fn is not None:
        mine = _call(lambda: _finite(within_fn(*_copies(shape))))
        mine = mine if isinstance(mine, float) else None
    inner = WITHIN[shape] if mine is None else mine
    values = [SEEN[shape], inner, ONLY[shape]]
    panel = _bars(t["rows"], values, lang, [True] * 3, [TRUE[shape]] * 3)
    a, b, c = (number(v, lang) for v in values)
    parts, h = _world_rows(lang, [shape], {})
    diagram = (f'<svg viewBox="0 0 330 {h}" role="img" aria-label="{html.escape(t["alt"])}" style="width:100%;'
               f'max-width:330px;height:auto;font-family:var(--ea-font-ui)">{"".join(parts)}</svg>')
    body = (_note(t["head"]) + diagram + _svg([panel], t["alt"], lang, height=220) + _note(t["say"].format(a=a, b=b, c=c))
            + _note(w["course" if mine is None else "yours"]))
    return yours.figure(t["title"], body, alt=t["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["within", "mediator", "role", "estimate", "berkson"]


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


def _dia(parents: dict) -> _Val:
    """A diagram written out the way the lesson writes it, with double quotes."""
    inner = ", ".join(f'"{k}": [{", ".join(chr(34) + p + chr(34) for p in v)}]' for k, v in parents.items())
    return _Val("{" + inner + "}", parents)


def _show(v) -> str:
    """A value the way code writes it, numbers rounded to six decimals, words in double quotes."""
    if isinstance(v, (bool, np.bool_)):
        return repr(bool(v))
    if isinstance(v, str):
        return '"' + (v if len(v) <= 40 else v[:40] + "…") + '"'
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

_EX_PILL, _EX_SPORTY, _EX_FITNESS = _arr(EXAMPLE_PILL), _arr(EXAMPLE_SPORTY), _arr(EXAMPLE_FITNESS)

# exercise 1: the three worlds, the eight people of the worked example, and two small hand-made groups
W_CASES = [(_Val("PILL", PILL), _Val("FITNESS", FITNESS), _Val("SPORTY", SPORTY)),
           (_Val("APP", APP), _Val("SCORE", SCORE), _Val("PRACTICE", PRACTICE)),
           (_Val("TALENT", TALENT), _Val("EFFORT", EFFORT), _Val("ADMITTED", ADMITTED)),
           (_EX_PILL, _EX_FITNESS, _EX_SPORTY),
           (_arr([1, 0, 1, 0, 0, 1]), _arr([3.0, 1.0, 8.0, 2.0, 4.0, 9.0]), _arr([1, 1, 0, 0, 0, 0])),
           (_arr([1, 0, 1, 0]), _arr([5.0, 1.0, 4.0, 4.0]), _arr([0, 0, 1, 1]))]
_W_START = ("def within(x, y, z):\n"
            "    total = 0\n"
            "    for group in (0, 1):\n"
            "        x_g = x[z == group]   # the x of the people in this group\n"
            "        y_g = y[z == group]   # and their y\n"
            "        gap = ...   # mean y with x == 1 minus with x == 0\n"
            "        total = total + gap * ...   # times the share of all people in this group\n"
            "    return total\n")
_W = (_W_START.replace("gap = ...  ", "gap = y_g[x_g == 1].mean() - y_g[x_g == 0].mean()")
      .replace("gap * ...  ", "gap * len(x_g) / len(x)"))
_W_HALF = _W.replace("gap * len(x_g) / len(x)", "gap * 0.5")
_W_COUNT = _W.replace("gap * len(x_g) / len(x)", "gap * len(x_g)")
_W_ONE = _W.replace("gap * len(x_g) / len(x)", "gap * 1")
_W_SWAPPED = _W.replace("y_g[x_g == 1].mean() - y_g[x_g == 0].mean()", "y_g[x_g == 0].mean() - y_g[x_g == 1].mean()")
_W_WHOLE = _W.replace("y_g[x_g == 1].mean() - y_g[x_g == 0].mean()", "y[x == 1].mean() - y[x == 0].mean()")

# exercise 3: the world of the app, then the collider, the confounder and five more diagrams
R_CASES = [(_Val("MEDIATOR", MEDIATOR),), (_Val("COLLIDER", COLLIDER),), (_Val("CONFOUNDER", CONFOUNDER),),
           (_dia(ONLY_Y),), (_dia(ONLY_X),), (_dia(CHAIN),), (_dia({"X": [], "Y": ["X"], "Z": ["X", "Y"]}),),
           (_dia({"X": ["Z"], "Y": ["X"], "Z": []}),), (_dia({"X": [], "Y": ["X"], "Z": []}),)]
_R_START = ("def role(parents):\n"
            '    if "Z" in parents["X"] and "Z" in parents["Y"]:\n'
            '        return "confounder"   # Z causes X and Y\n'
            "    if ...:\n"
            '        return "mediator"     # X causes Z, and Z causes Y\n'
            "    if ...:\n"
            '        return "collider"     # X and Y both cause Z\n'
            '    return "none"\n')
_R_MEDIATOR = '"X" in parents["Z"] and "Z" in parents["Y"]'
_R_COLLIDER = '"X" in parents["Z"] and "Y" in parents["Z"]'


def _role_code(mediator: str, collider: str) -> str:
    out = _R_START.replace("    if ...:\n        return \"mediator\"", f"    if {mediator}:\n        return \"mediator\"")
    return out.replace("    if ...:\n        return \"collider\"", f"    if {collider}:\n        return \"collider\"")


_R = _role_code(_R_MEDIATOR, _R_COLLIDER)
_R_OR = _role_code('"X" in parents["Z"] or "Z" in parents["Y"]', _R_COLLIDER)
_R_X_ONLY = _role_code('"X" in parents["Z"]', _R_COLLIDER)
_R_COLLIDER_OR = _role_code(_R_MEDIATOR, '"X" in parents["Z"] or "Y" in parents["Z"]')
_R_SWAPPED = _role_code(_R_COLLIDER, _R_MEDIATOR)
_R_REVERSED = _role_code('"Z" in parents["X"] and "Y" in parents["Z"]', '"Z" in parents["X"] and "Z" in parents["Y"]')

# exercise 4: the three worlds with their diagrams, the worked example twice, and the pill with no arrows at Z
E_CASES = [(_Val("PILL", PILL), _Val("FITNESS", FITNESS), _Val("SPORTY", SPORTY), _Val("CONFOUNDER", CONFOUNDER)),
           (_Val("APP", APP), _Val("SCORE", SCORE), _Val("PRACTICE", PRACTICE), _Val("MEDIATOR", MEDIATOR)),
           (_Val("TALENT", TALENT), _Val("EFFORT", EFFORT), _Val("ADMITTED", ADMITTED), _Val("COLLIDER", COLLIDER)),
           (_EX_PILL, _EX_FITNESS, _EX_SPORTY, _Val("CONFOUNDER", CONFOUNDER)),
           (_EX_PILL, _EX_FITNESS, _EX_SPORTY, _Val("MEDIATOR", MEDIATOR)),
           (_Val("PILL", PILL), _Val("FITNESS", FITNESS), _Val("SPORTY", SPORTY),
            _dia({"X": [], "Y": ["X"], "Z": []}))]
_E_START = ("def estimate(x, y, z, parents):\n"
            '    if role(parents) == "confounder":\n'
            "        return ...   # compare within the groups of z\n"
            "    return ...       # compare everyone together\n")
_E = (_E_START.replace("        return ...   # compare within", "        return within(x, y, z)   # compare within")
      .replace("    return ...       # compare everyone", "    return seeing(x, y)       # compare everyone"))
_E_WITHIN = _E.replace("return seeing(x, y)", "return within(x, y, z)")
_E_SEEING = _E.replace("return within(x, y, z)", "return seeing(x, y)")
_E_SWAPPED = (_E.replace("return within(x, y, z)", "return @").replace("return seeing(x, y)", "return within(x, y, z)")
              .replace("return @", "return seeing(x, y)"))

EXERCISES = {
    "within": FunctionBox(
        name="within",
        picture=within_picture,
        function="within",
        names={},
        start=_W_START,
        solution=_W,
        show=_show,
        visible=W_CASES[:1],
        hidden=W_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("whole", wrong=_W_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your `gap` compares the whole arrays `y` and `x`, so every group gets the gap of everyone together, sport mixed in. Which arrays hold only the people of this group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `gap` vergelijkt de hele arrays `y` en `x`, en elke groep krijgt dan het verschil van iedereen samen, met sport erdoorheen. In welke arrays staan alleen de mensen van deze groep?"),
            Mistake("swapped", wrong=_W_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your `gap` subtracts the people with `x == 1` from the people with `x == 0`, so the pill seems to cost points. Which mean comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `gap` trekt de mensen met `x == 1` af van de mensen met `x == 0`, en de pil lijkt dan punten te kosten. Welk gemiddelde komt eerst?"),
            Mistake("plain-mean", wrong=_W_HALF,
                    en="`{call}` gives {got}, and it should give {want}: you give both groups the same weight, 0.5, and the group without sport is larger. What share of all people is in this group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft beide groepen hetzelfde gewicht, 0,5, en de groep zonder sport is groter. Welk deel van alle mensen zit in deze groep?"),
            Mistake("no-weight", wrong=_W_ONE,
                    en="`{call}` gives {got}, and it should give {want}: you add the two gaps up without a weight, so the answer is about twice too large. What share of all people is in this group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de twee verschillen op zonder gewicht, en het antwoord wordt dan ongeveer twee keer te groot. Welk deel van alle mensen zit in deze groep?"),
            Mistake("count", wrong=_W_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: you weight each gap by the number of people in the group, `len(x_g)`. A share is that number divided by the number of all people: which array holds all of them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je weegt elk verschil met het aantal mensen in de groep, `len(x_g)`. Een deel is dat aantal gedeeld door het aantal van alle mensen: welke array bevat iedereen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the gap in mean `y` between `x == 1` and `x == 0` within the group, and the share of all people in the group.",
                      "nl": "Vervang de twee keer `...`: het verschil in gemiddelde `y` tussen `x == 1` en `x == 0` binnen de groep, en het deel van alle mensen in de groep."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(x, y, z)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x, y, z)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `gap` compare the mean of `y_g` where `x_g == 1` with the mean where `x_g == 0`, and is the weight `len(x_g)` divided by `len(x)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt `gap` het gemiddelde van `y_g` waar `x_g == 1` met het gemiddelde waar `x_g == 0`, en is het gewicht `len(x_g)` gedeeld door `len(x)`?"},
            "almost": {"en": "Right for the world of the pill. But `{call}` gives {got}, and it should give {want}. Does your function work for any three arrays of the same length?",
                       "nl": "Goed voor de wereld van de pil. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke drie arrays van dezelfde lengte?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return total`, after the loop?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return total`, na de `for`?"},
            "correct": {"en": "Right: within the groups of sport, the pill adds 3.00 to fitness, the effect built into this world. Everyone together gave 7.98. The picture shows what the same comparison does in the other two worlds.",
                        "nl": "Goed: binnen de groepen van sport voegt de pil 3,00 toe aan fitheid, het effect in deze wereld. Iedereen samen gaf 7,98. De afbeelding laat zien wat dezelfde vergelijking doet in de andere twee werelden."},
        },
    ),
    "role": FunctionBox(
        name="role",
        picture=role_picture,
        function="role",
        names={},
        start=_R_START,
        solution=_R,
        show=_show,
        visible=R_CASES[:1],
        hidden=R_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("or", wrong=_R_OR, state="almost",
                    en="Right for `MEDIATOR`. But `{call}` gives {got}, and it should give {want}: your condition for a mediator holds when one of its two parts holds, so a collider passes too. Must both parts hold?",
                    nl="Goed voor `MEDIATOR`. Maar `{call}` geeft {got}, en het moet {want} zijn: je voorwaarde voor een mediator klopt al als een van de twee delen klopt, en een collider komt er dan ook door. Moeten beide delen kloppen?"),
            Mistake("x-only", wrong=_R_X_ONLY, state="almost",
                    en="Right for `MEDIATOR`. But `{call}` gives {got}, and it should give {want}: your condition for a mediator only asks for an arrow from X to Z. In a collider, an arrow goes from X to Z as well: what else does a mediator need?",
                    nl="Goed voor `MEDIATOR`. Maar `{call}` geeft {got}, en het moet {want} zijn: je voorwaarde voor een mediator vraagt alleen om een pijl van X naar Z. In een collider gaat er ook een pijl van X naar Z: wat heeft een mediator nog meer nodig?"),
            Mistake("collider-or", wrong=_R_COLLIDER_OR, state="almost",
                    en="Right for `MEDIATOR`. But `{call}` gives {got}, and it should give {want}: your condition for a collider holds when one arrow goes into Z, from X or from Y. A collider is caused by both: must both arrows be there?",
                    nl="Goed voor `MEDIATOR`. Maar `{call}` geeft {got}, en het moet {want} zijn: je voorwaarde voor een collider klopt al bij één pijl naar Z, van X of van Y. Een collider heeft beide als oorzaak: moeten beide pijlen er zijn?"),
            Mistake("swapped", wrong=_R_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your two conditions are swapped, so the condition of a collider stands above `return \"mediator\"`. Which condition belongs to which `return`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je twee voorwaarden zijn verwisseld, en de voorwaarde van een collider staat boven `return \"mediator\"`. Welke voorwaarde hoort bij welke `return`?"),
            Mistake("reversed", wrong=_R_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: you read the lists the other way around. `parents[\"Z\"]` lists the variables with an arrow into Z: which list says that an arrow goes from X to Z?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je leest de lijsten andersom. `parents[\"Z\"]` noemt de variabelen met een pijl naar Z: welke lijst zegt dat er een pijl van X naar Z gaat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the condition for a mediator, where X causes Z and Z causes Y, and the condition for a collider, where X and Y both cause Z.",
                      "nl": "Vervang de twee keer `...`: de voorwaarde voor een mediator, waar X de oorzaak is van Z en Z van Y, en de voorwaarde voor een collider, waar X en Y allebei Z veroorzaken."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(parents)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(parents)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. For a mediator, is `\"X\"` in `parents[\"Z\"]` and `\"Z\"` in `parents[\"Y\"]`? For a collider, are `\"X\"` and `\"Y\"` both in `parents[\"Z\"]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Staat bij een mediator `\"X\"` in `parents[\"Z\"]` en `\"Z\"` in `parents[\"Y\"]`? Staan bij een collider `\"X\"` en `\"Y\"` allebei in `parents[\"Z\"]`?"},
            "almost": {"en": "Right for `MEDIATOR`. But `{call}` gives {got}, and it should give {want}. Does each condition ask for all the arrows of its shape, and only those?",
                       "nl": "Goed voor `MEDIATOR`. Maar `{call}` geeft {got}, en het moet {want} zijn. Vraagt elke voorwaarde om alle pijlen van de vorm, en om niets meer?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a word. Does it still end with `return \"none\"`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een woord zijn. Eindigt je functie nog met `return \"none\"`?"},
            "correct": {"en": "Right: in `MEDIATOR`, an arrow goes from X to Z and one from Z to Y, so Z is a mediator. Your `role` also reads the other eight diagrams of the check right.",
                        "nl": "Goed: in `MEDIATOR` gaat er een pijl van X naar Z en een van Z naar Y, en Z is dan een mediator. Je `role` leest ook de andere acht diagrammen van de check goed."},
        },
    ),
    "estimate": FunctionBox(
        name="estimate",
        picture=estimate_picture,
        function="estimate",
        names={"role": role, "within": within, "seeing": seeing},
        start=_E_START,
        solution=_E,
        show=_show,
        visible=E_CASES[:1],
        hidden=E_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("always-within", wrong=_E_WITHIN, state="almost",
                    en="Right for the pill. But `{call}` gives {got}, and it should give {want}: your function compares within the groups of `z` for every diagram. For a mediator or a collider, which comparison finds the effect?",
                    nl="Goed voor de pil. Maar `{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt bij elk diagram binnen de groepen van `z`. Welke vergelijking vindt het effect bij een mediator of een collider?"),
            Mistake("always-seeing", wrong=_E_SEEING,
                    en="`{call}` gives {got}, and it should give {want}: your function compares everyone together, even for a confounder, so sport stays mixed in. Which comparison removes a confounder?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt iedereen samen, ook bij een confounder, en sport zit er dan nog doorheen. Welke vergelijking haalt een confounder eruit?"),
            Mistake("swapped", wrong=_E_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your two `return` lines are swapped, so a confounder gets everyone together and the other shapes get `within`. Which one goes with a confounder?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je twee `return`-regels zijn verwisseld, en een confounder krijgt dan iedereen samen en de andere vormen `within`. Welke hoort bij een confounder?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: for a confounder, compare within the groups of `z` with `within`, and otherwise compare everyone together with `seeing`.",
                      "nl": "Vervang de twee keer `...`: vergelijk bij een confounder binnen de groepen van `z` met `within`, en vergelijk anders iedereen samen met `seeing`."},
            "arguments": {"en": "The check calls `{call}`, with four values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(x, y, z, parents)`?",
                          "nl": "De check roept `{call}` aan, met vier waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x, y, z, parents)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a confounder get `within(x, y, z)`, and every other diagram `seeing(x, y)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt een confounder `within(x, y, z)`, en elk ander diagram `seeing(x, y)`?"},
            "almost": {"en": "Right for the pill. But `{call}` gives {got}, and it should give {want}. Does your function use the `x`, `y`, `z` and `parents` it gets?",
                       "nl": "Goed voor de pil. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `x`, `y`, `z` en `parents` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does each way through the `if` end with its own `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt elke weg door de `if` met een eigen `return`?"},
            "correct": {"en": "Right: with the diagram of each world, your `estimate` finds 3.00 for the pill, 2.99 for the app and 0.00 for talent, close to the effects built in. The same data with the wrong comparison gave 7.98, 1.00 and −6.69.",
                        "nl": "Goed: met het diagram van elke wereld vindt je `estimate` 3,00 voor de pil, 2,99 voor de app en 0,00 voor talent, dicht bij de ingebouwde effecten. Dezelfde data met de verkeerde vergelijking gaf 7,98, 1,00 en −6,69."},
        },
    ),
}

CASES = [
    ("within", _W_START, "empty", None),
    ("within", _W, "correct", None),
    ("within", _W_WHOLE, "wrong", "whole"),
    ("within", _W_SWAPPED, "wrong", "swapped"),
    ("within", _W_HALF, "wrong", "plain-mean"),
    ("within", _W_ONE, "wrong", "no-weight"),
    ("within", _W_COUNT, "wrong", "count"),
    ("within", _W_START.replace("gap = ...  ", "gap = y_g[x_g == 1].mean() - y_g[x_g == 0].mean()"), "wrong", "dots-left"),
    ("within", _W.replace("gap * len(x_g) / len(x)", "gap * len(y_g) / len(y)"), "correct", None),
    ("within", f"def within(x, y, z):\n    return {float(within(PILL, FITNESS, SPORTY))!r}\n", "almost", None),
    ("role", _R_START, "empty", None),
    ("role", _R, "correct", None),
    ("role", _R_OR, "almost", "or"),
    ("role", _R_X_ONLY, "almost", "x-only"),
    ("role", _R_COLLIDER_OR, "almost", "collider-or"),
    ("role", _R_SWAPPED, "wrong", "swapped"),
    ("role", _R_REVERSED, "wrong", "reversed"),
    ("role", _role_code(_R_MEDIATOR, "..."), "wrong", "dots-left"),
    ("role", 'def role(parents):\n    return "mediator"\n', "almost", None),
    ("role", "def role(parents):\n"
             '    if "Z" in parents["X"] and "Z" in parents["Y"]:\n        return "confounder"\n'
             '    if "X" in parents["Z"]:\n        return "mediator" if "Z" in parents["Y"] else ("collider" if "Y" in parents["Z"] else "none")\n'
             '    return "none"\n', "correct", None),
    ("estimate", _E_START, "empty", None),
    ("estimate", _E, "correct", None),
    ("estimate", _E_WITHIN, "almost", "always-within"),
    ("estimate", _E_SEEING, "wrong", "always-seeing"),
    ("estimate", _E_SWAPPED, "wrong", "swapped"),
    ("estimate", "def estimate(x, y, z, parents):\n    if role(parents) != \"confounder\":\n        return seeing(x, y)\n"
                 "    return within(x, y, z)\n", "correct", None),
    ("estimate", f"def estimate(x, y, z, parents):\n    return {float(within(PILL, FITNESS, SPORTY))!r}\n", "almost", None),
]
