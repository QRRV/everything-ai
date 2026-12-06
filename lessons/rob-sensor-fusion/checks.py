# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-sensor-fusion: two readings of the same distance fused by inverse-variance weighting, the
same for any number of sensors with NumPy, and which sensor a self-driving car trusts most in which situation, sorted
by the learner. The figure of two readings and their fusion, the slider over the weight of the sonar with 30 rounds of
readings, and the pictures of what the learner's functions do. The rounds come from a fixed seed: nothing changes from
one run to the next."""
import contextlib
import copy
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the two distance sensors and the car -----------------------------------------------------------------------------

SONAR, SONAR_VAR = 2.30, 0.04   # the sonar's reading of the wall in m, and the variance of its readings: σ = 0.2 m
IR, IR_VAR = 2.05, 0.01         # the infrared sensor's reading and variance: σ = 0.1 m
WALL = 2.0                      # where the wall really is, in the 30 rounds of the slider

# a self-driving car measures the distance to the car ahead with its camera, its radar and its lidar
CAR_READINGS = np.array([41.0, 39.0, 40.2])
CAR_VARIANCES = np.array([4.0, 0.25, 0.04])
FOG_VARIANCES = np.array([4.0, 0.25, 4.0])   # the same in thick fog: the lidar sees as poorly as the camera
for _a in (CAR_READINGS, CAR_VARIANCES, FOG_VARIANCES):
    _a.flags.writeable = False

WEIGHTS = (0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0)   # the stops of the slider: how much the sonar counts
WEIGHT = 0.5                                    # where the slider starts: the plain average
ROUNDS = 30
_rng = np.random.default_rng(15)
SONAR_ROUNDS = WALL + math.sqrt(SONAR_VAR) * _rng.standard_normal(ROUNDS)
IR_ROUNDS = WALL + math.sqrt(IR_VAR) * _rng.standard_normal(ROUNDS)
for _a in (SONAR_ROUNDS, IR_ROUNDS):
    _a.flags.writeable = False


def fuse(z1, var1, z2, var2):
    """Two readings of the same thing, each weighted by 1 / its variance: the estimate and its variance."""
    w1 = 1 / var1
    w2 = 1 / var2
    return (w1 * z1 + w2 * z2) / (w1 + w2), 1 / (w1 + w2)


def fuse_all(readings, variances):
    """The same for any number of readings, given as arrays."""
    weights = 1 / np.asarray(variances, dtype=float)
    return float(np.sum(weights * np.asarray(readings, dtype=float)) / np.sum(weights)), float(1 / np.sum(weights))


def spread(w: float) -> float:
    """The standard deviation of w · sonar + (1 − w) · IR, when both measure the same distance."""
    return math.sqrt(w * w * SONAR_VAR + (1 - w) * (1 - w) * IR_VAR)


def example_lines() -> list:
    """What the worked example prints."""
    return ["25.0 100.0", "2.1 0.008"]


# --- words and numbers -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 2.1, 0.008, 40.04; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _bell(mean: float, var: float, lo: float, hi: float, n: int = 141) -> tuple:
    """The normal curve with this mean and variance, from lo to hi."""
    xs = [lo + (hi - lo) * k / (n - 1) for k in range(n)]
    sd = math.sqrt(var)
    return xs, [math.exp(-0.5 * ((x - mean) / sd) ** 2) / (sd * math.sqrt(2 * math.pi)) for x in xs]


# --- the figure of two readings and their fusion -----------------------------------------------------------------------

_BELL_X = (1.5, 2.9)
_BELL_TOP = 5.0

FUSION_TEXT = {
    "en": {"title": "Two readings and their fusion", "x": "distance to the wall (m)", "sonar": "sonar", "ir": "IR",
           "fused": "fused",
           "alt": "Three bell curves over the distance to the wall. A wide, low curve for the sonar around 2.30 m, a "
                  "narrower one for the infrared sensor around 2.05 m, and the narrowest and highest for the fused "
                  "estimate around 2.10 m, close to the infrared reading."},
    "nl": {"title": "Twee metingen en de fusie", "x": "afstand tot de muur (m)", "sonar": "sonar", "ir": "IR",
           "fused": "fusie",
           "alt": "Drie klokvormen boven de afstand tot de muur. Een brede, lage klok voor de sonar rond 2,30 m, een "
                  "smallere voor de infraroodsensor rond 2,05 m, en de smalste en hoogste voor de gecombineerde "
                  "schatting rond 2,10 m, dicht bij de infraroodmeting."},
}


def fusion_html(lang: str) -> str:
    """The readings of the sonar and the infrared sensor as bell curves, and the curve of their fusion."""
    lang = _lang(lang)
    w = FUSION_TEXT[lang]
    est, var = fuse(SONAR, SONAR_VAR, IR, IR_VAR)
    p = chart.Panel(_BELL_X, (0, _BELL_TOP), title=w["title"], xlabel=w["x"], yticks=[],
                    xticks=[1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8])
    for mean, v, role in ((SONAR, SONAR_VAR, "data"), (IR, IR_VAR, "data"), (est, var, "ink")):
        xs, ys = _bell(mean, v, *_BELL_X)
        p.line(xs, ys, role, 2.2 if role == "ink" else 1.8)
    p.text(2.52, 1.5, w["sonar"], "ink-3", anchor="start", halo=True)
    p.text(IR - 0.24, 3.5, w["ir"], "ink-3")
    p.text(est + 0.2, 4.3, w["fused"], "ink", anchor="start")
    return _svg([p], w["alt"], lang, height=230)


# --- the slider over the weight of the sonar ---------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "Weight of the sonar: {w}", "top": "30 rounds at a wall at 2 m", "rounds": "round", "m": "m",
           "curve": "Spread of the estimate", "weight": "weight of the sonar", "sd": "σ (m)",
           "alt": "30 rounds in which a sonar and an infrared sensor both measure a wall at 2 m, with their combination "
                  "for a sonar weight of {w}, which spreads {s} m around the wall. Below, the spread of the combination "
                  "for every weight from 0 to 1, lowest at 0.2.",
           "said": "**{w}**: the estimate spreads {s} m around the true 2 m. The infrared sensor alone spreads 0.1 m, "
                   "the sonar alone 0.2 m.",
           "least": " No other weight spreads less."},
    "nl": {"title": "Gewicht van de sonar: {w}", "top": "30 rondes bij een muur op 2 m", "rounds": "ronde", "m": "m",
           "curve": "Spreiding van de schatting", "weight": "gewicht van de sonar", "sd": "σ (m)",
           "alt": "30 rondes waarin een sonar en een infraroodsensor allebei een muur op 2 m meten, met de combinatie "
                  "bij een sonargewicht van {w}; de combinatie spreidt {s} m rond de muur. Eronder de spreiding van de "
                  "combinatie bij elk gewicht van 0 tot 1, het laagst bij 0,2.",
           "said": "**{w}**: de schatting spreidt {s} m rond de echte 2 m. De infraroodsensor spreidt zonder hulp "
                   "0,1 m, de sonar zonder hulp 0,2 m.",
           "least": " Geen ander gewicht spreidt minder."},
}


def weight_frame(w, lang: str) -> tuple:
    """For the slider: 30 rounds of both sensors and their combination with sonar weight w, the spread for every
    weight, and the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    try:
        w = float(w)
    except (TypeError, ValueError):
        w = WEIGHT
    w = min(WEIGHTS, key=lambda v: abs(v - w)) if math.isfinite(w) else WEIGHT
    rounds = list(range(1, ROUNDS + 1))
    both = [w * s + (1 - w) * i for s, i in zip(SONAR_ROUNDS, IR_ROUNDS)]
    top = chart.Panel((0.5, ROUNDS + 0.5), (1.4, 2.6), title=t["top"], xticks=[1, 10, 20, 30],
                      yticks=[1.6, 2.0, 2.4],
                      xlabel=t["rounds"], ylabel=t["m"])
    top.line([0.5, ROUNDS + 0.5], [WALL, WALL], "ink", 1.2, dashed=True)
    top.points(rounds, list(SONAR_ROUNDS), "data", r=3, hollow=True)
    top.points(rounds, list(IR_ROUNDS), "data", r=3)
    top.line(rounds, both, "pred", 2.2)
    xs = [k / 50 for k in range(51)]
    curve = chart.Panel((0, 1), (0, 0.22), title=t["curve"], xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
                        yticks=[0, 0.1, 0.2], xlabel=t["weight"], ylabel=t["sd"])
    curve.line(xs, [spread(x) for x in xs], "ink-3", 1.8)
    curve.points([w], [spread(w)], "pred", r=5)
    s = num(spread(w), lang, 3)
    alt = t["alt"].format(w=num(w, lang), s=s)
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(w=num(w, lang)))}</div>')
    body = title + _svg([top], alt, lang, height=190) + _svg([curve], t["curve"], lang, height=180)
    said = t["said"].format(w=num(w, lang), s=s) + (t["least"] if w == 0.2 else "")
    return body, said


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


def _number(v):
    """v as a finite float, or None; True and False are not numbers here."""
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        out = float(v)
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) else None


def _pair(v):
    """v as two finite floats, or None."""
    if not isinstance(v, (tuple, list)) or len(v) != 2:
        return None
    a, b = _number(v[0]), _number(v[1])
    return None if a is None or b is None else (a, b)


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "fuse": {
            "title": "Your fusion",
            "head": "The readings of `fuse(2.30, 0.04, 2.05, 0.01)` as curves: gray, the sonar and the infrared sensor; "
                    "blue, your fused estimate; dashed, the course's.",
            "x": "distance to the wall (m)",
            "same": "Right: the fused curve stands at 2.1 m, close to the infrared reading, and it is narrower than "
                    "both: a standard deviation of 0.089 m.",
            "other": "Yours: {e} m with a variance of {v}. The course's: 2.1 m with a variance of 0.008.",
            "wide": "Your curve is wider than that of the infrared sensor alone, and a fusion should never be worse "
                    "than the best sensor.",
            "off": "Your estimate lies outside this picture.",
            "badvar": "Your variance is {v}, and a variance is always larger than 0: the picture draws no curve for it.",
            "none": "Your `fuse` stops with an error, takes too long or gives something other than two numbers: there "
                    "is nothing to draw yet."},
        "all": {
            "title": "Your fusion of the car's sensors",
            "head": "Each reading of `fuse_all(CAR_READINGS, CAR_VARIANCES)` with a line one standard deviation to "
                    "either side. Blue: your estimate; open dot: the course's.",
            "x": "distance to the car ahead (m)", "names": ["camera", "radar", "lidar", "yours"],
            "same": "Right: 40.04 m with a standard deviation of 0.18 m, narrower than the lidar's 0.2 m.",
            "other": "Yours: {e} m with a variance of {v}. The course's: 40.04 m with a variance of 0.034.",
            "off": "Your estimate lies outside this picture.",
            "badvar": "Your variance is {v}, and a variance is always larger than 0: the picture draws no line for it.",
            "none": "Your `fuse_all` stops with an error, takes too long or gives something other than two numbers: "
                    "there is nothing to draw yet."},
    },
    "nl": {
        "fuse": {
            "title": "Je fusie",
            "head": "De metingen van `fuse(2.30, 0.04, 2.05, 0.01)` als klokken: grijs de sonar en de infraroodsensor, "
                    "blauw je gecombineerde schatting, gestreept de schatting van de course.",
            "x": "afstand tot de muur (m)",
            "same": "Goed: de gecombineerde klok staat op 2,1 m, dicht bij de infraroodmeting, en is smaller dan "
                    "allebei: een standaardafwijking van 0,089 m.",
            "other": "Het jouwe: {e} m met een variantie van {v}. De course: 2,1 m met een variantie van 0,008.",
            "wide": "Je klok is breder dan de klok van de infraroodsensor alleen, en een fusie hoort nooit slechter te zijn "
                    "dan de beste sensor.",
            "off": "Je schatting ligt buiten dit plaatje.",
            "badvar": "Je variantie is {v}, en een variantie is altijd groter dan 0: het plaatje tekent er geen klok bij.",
            "none": "Je `fuse` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt nog "
                    "niets te tekenen."},
        "all": {
            "title": "Je fusie van de sensoren van de auto",
            "head": "Elke meting van `fuse_all(CAR_READINGS, CAR_VARIANCES)` met een lijn van één standaardafwijking "
                    "naar elke kant. Blauw: je schatting; open stip: de schatting van de course.",
            "x": "afstand tot de auto voor je (m)", "names": ["camera", "radar", "lidar", "het jouwe"],
            "same": "Goed: 40,04 m met een standaardafwijking van 0,18 m, smaller dan de 0,2 m van de lidar.",
            "other": "Het jouwe: {e} m met een variantie van {v}. De course: 40,04 m met een variantie van 0,034.",
            "off": "Je schatting ligt buiten dit plaatje.",
            "badvar": "Je variantie is {v}, en een variantie is altijd groter dan 0: het plaatje tekent er geen lijn bij.",
            "none": "Je `fuse_all` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt "
                    "nog niets te tekenen."},
    },
}


def fuse_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["fuse"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: _pair(fn(SONAR, SONAR_VAR, IR, IR_VAR)))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    est, var = got
    right_est, right_var = fuse(SONAR, SONAR_VAR, IR, IR_VAR)
    p = chart.Panel(_BELL_X, (0, _BELL_TOP), xlabel=w["x"], yticks=[], xticks=[1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8])
    for mean, v in ((SONAR, SONAR_VAR), (IR, IR_VAR)):
        p.line(*_bell(mean, v, *_BELL_X), "data", 1.6)
    p.line(*_bell(right_est, right_var, *_BELL_X), "ink-3", 1.6, dashed=True)
    right = math.isclose(est, right_est, rel_tol=1e-6) and math.isclose(var, right_var, rel_tol=1e-6)
    say = w["same"] if right else w["other"].format(e=num(est, lang, 3), v=num(var, lang, 4))
    if var <= 0:
        say += " " + w["badvar"].format(v=num(var, lang, 4))
    elif not _BELL_X[0] <= est <= _BELL_X[1]:
        say += " " + w["off"]
    else:
        xs, ys = _bell(est, var, *_BELL_X)
        inside = [(x, y) for x, y in zip(xs, ys) if y <= _BELL_TOP]
        p.line([x for x, _ in inside], [y for _, y in inside], "pred", 2.2)
        if var > IR_VAR * (1 + 1e-9):
            say += " " + w["wide"]
    body = head + _svg([p], w["title"], lang, height=200) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


_CAR_X = (35.0, 45.0)


def all_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["all"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: _pair(fn(CAR_READINGS.copy(), CAR_VARIANCES.copy())))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    est, var = got
    right_est, right_var = fuse_all(CAR_READINGS, CAR_VARIANCES)
    p = chart.Panel(_CAR_X, (-0.6, 3.6), xlabel=w["x"], yticks=[], xticks=[36, 38, 40, 42, 44])
    for row, (z, v) in enumerate(zip(CAR_READINGS, CAR_VARIANCES)):
        y = 3 - row
        sd = math.sqrt(v)
        p.line([z - sd, z + sd], [y, y], "data", 2.2)
        p.points([z], [y], "data", r=4)
        p.text(_CAR_X[0] + 0.2, y + 0.32, w["names"][row], "ink-3", anchor="start")
    p.text(_CAR_X[0] + 0.2, 0.32, w["names"][3], "pred", anchor="start")
    p.points([right_est], [0], "ink", r=5, hollow=True)
    right = math.isclose(est, right_est, rel_tol=1e-6) and math.isclose(var, right_var, rel_tol=1e-6)
    say = w["same"] if right else w["other"].format(e=num(est, lang), v=num(var, lang, 3))
    if var <= 0:
        say += " " + w["badvar"].format(v=num(var, lang, 3))
    elif not _CAR_X[0] <= est <= _CAR_X[1]:
        say += " " + w["off"]
    else:
        sd = math.sqrt(var)
        p.line([max(est - sd, _CAR_X[0]), min(est + sd, _CAR_X[1])], [0, 0], "pred", 2.6)
        p.points([est], [0], "pred", r=4)
    body = head + _svg([p], w["title"], lang, height=210) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "drift" is the choice question at the end.
REQUIRED = ["fuse", "all", "trust", "drift"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _short(v: float) -> str:
    out = f"{round(float(v), 4) + 0.0:g}"
    return "0" if out == "-0" else out


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to four decimals: a pair as (2.1, 0.008)."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(bool(v)) if v is not None else "None"
    if isinstance(v, (int, float, np.integer, np.floating)):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if isinstance(v, (tuple, list)) and len(v) <= 6 and all(
            isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, (bool, np.bool_)) for x in v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(float(x)) for x in v)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if isinstance(v, np.ndarray):
        return {"en": f"an array of shape {v.shape}", "nl": f"een array met vorm {v.shape}"} if v.size > 6 else \
            "np.array([" + ", ".join(_short(x) for x in v.ravel()) + "])"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 3: which sensor a self-driving car trusts most, in nine situations
_COLOR = {"en": "Is the answer a color, or words and signs painted or printed on something? Which sensor sees those?",
          "nl": "Is het antwoord een kleur, of tekst en tekens op iets geverfd of gedrukt? Welke sensor ziet dat?"}
_DARK = {"en": "It is dark, and you need an exact distance or shape: which sensor brings its own light and measures distance to a few centimeters?",
         "nl": "Het is donker, en je wilt een precieze afstand of vorm: welke sensor heeft eigen licht en meet afstand op een paar centimeter?"}
_WEATHER = {"en": "Fog, rain or a speed: which sensor sees through bad weather and measures speed straight away?",
            "nl": "Mist, regen of een snelheid: welke sensor kijkt door slecht weer heen en meet snelheid meteen?"}

TRUST_SORT = Sort(
    name="trust",
    groups={
        "camera": {"en": "Camera", "nl": "Camera"},
        "lidar": {"en": "Lidar", "nl": "Lidar"},
        "radar": {"en": "Radar", "nl": "Radar"},
    },
    items={
        "light": {"en": "**Traffic light.** Is the light ahead red, orange or green?",
                  "nl": "**Verkeerslicht.** Staat het licht voor je op rood, oranje of groen?"},
        "sign": {"en": "**Road sign.** Which speed does the sign at the side of the road allow?",
                 "nl": "**Verkeersbord.** Welke snelheid staat er op het bord langs de weg?"},
        "arrow": {"en": "**Arrow on the road.** Which way does the white arrow painted in this lane point?",
                  "nl": "**Pijl op de weg.** Welke kant wijst de witte pijl op deze rijstrook op?"},
        "curb": {"en": "**Curb at night.** How far away is the curb, to within a few centimeters, in the dark?",
                 "nl": "**Stoeprand 's nachts.** Hoe ver is de stoeprand, op een paar centimeter, in het donker?"},
        "bike": {"en": "**Parked bike.** What shape does the bike against the pole have, in the dark?",
                 "nl": "**Geparkeerde fiets.** Welke vorm heeft de fiets tegen de paal, in het donker?"},
        "branch": {"en": "**Low branch.** How high above the road does the branch of a tree hang, at night?",
                   "nl": "**Lage tak.** Hoe hoog boven de weg hangt de tak van een boom, 's nachts?"},
        "fog": {"en": "**Car in fog.** How far away is the car ahead, in thick fog?",
                "nl": "**Auto in mist.** Hoe ver is de auto voor je, in dichte mist?"},
        "braking": {"en": "**Braking car.** How fast is the car ahead slowing down?",
                    "nl": "**Remmende auto.** Hoe snel remt de auto voor je af?"},
        "rain": {"en": "**Downpour.** Is there a truck 150 m ahead, in heavy rain?",
                 "nl": "**Hoosbui.** Rijdt er 150 m voor je een vrachtwagen, in een hoosbui?"},
    },
    solution={"light": "camera", "sign": "camera", "arrow": "camera", "curb": "lidar", "bike": "lidar",
              "branch": "lidar", "fog": "radar", "braking": "radar", "rain": "radar"},
    nudge={"light": _COLOR, "sign": _COLOR, "arrow": _COLOR, "curb": _DARK, "bike": _DARK, "branch": _DARK,
           "fog": _WEATHER, "braking": _WEATHER, "rain": _WEATHER},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the nine situations again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de negen situaties opnieuw uit."},
        "empty": {"en": "Give each of the nine situations the sensor you would trust most.",
                  "nl": "Geef elk van de negen situaties de sensor met het meeste vertrouwen."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. The camera reads colors, signs and paint, the lidar measures distance and shape to a few centimeters, even in the dark, and the radar sees through fog and rain and measures speed. Each errs somewhere else, and together they cover each other.",
                    "nl": "Alle {n} kloppen. De camera leest kleuren, borden en verf, de lidar meet afstand en vorm op een paar centimeter, ook in het donker, en de radar kijkt door mist en regen en meet snelheid. Elke sensor faalt ergens anders, en samen dekken de drie elkaar."},
    },
)

# exercise 1: fuse, on the sonar and the infrared sensor first, then other pairs
F_CASES = [(_Val("2.30", 2.30), _Val("0.04", 0.04), _Val("2.05", 2.05), _Val("0.01", 0.01)),
           (_Val("5.0", 5.0), _Val("1.0", 1.0), _Val("7.0", 7.0), _Val("1.0", 1.0)),
           (_Val("10.0", 10.0), _Val("4.0", 4.0), _Val("12.0", 12.0), _Val("1.0", 1.0)),
           (_Val("0.0", 0.0), _Val("0.01", 0.01), _Val("1.0", 1.0), _Val("100.0", 100.0)),
           (_Val("3.0", 3.0), _Val("0.5", 0.5), _Val("3.0", 3.0), _Val("2.0", 2.0)),
           (_Val("-1.0", -1.0), _Val("2.0", 2.0), _Val("1.0", 1.0), _Val("2.0", 2.0))]
_F_START = ("def fuse(z1, var1, z2, var2):\n"
            "    # each reading counts with weight 1 / the variance of its sensor\n"
            "    w1 = 1 / var1\n"
            "    w2 = 1 / var2\n"
            "    estimate = ...\n"
            "    variance = ...\n"
            "    return estimate, variance\n")


def _f(estimate: str = "(w1 * z1 + w2 * z2) / (w1 + w2)", variance: str = "1 / (w1 + w2)") -> str:
    return _F_START.replace("estimate = ...", f"estimate = {estimate}").replace("variance = ...", f"variance = {variance}")


_F = _f()
_F_MEAN = _f(estimate="(z1 + z2) / 2")
_F_SWAPPED = _f(estimate="(w2 * z1 + w1 * z2) / (w1 + w2)")
_F_NO_DIVIDE = _f(estimate="w1 * z1 + w2 * z2")
_F_MEAN_VAR = _f(variance="(var1 + var2) / 2")
_F_SUM_W = _f(variance="w1 + w2")

# exercise 2: fuse_all, on the car first, then other sets of sensors
A_CASES = [(_Val("CAR_READINGS", CAR_READINGS), _Val("CAR_VARIANCES", CAR_VARIANCES)),
           (_Val("np.array([2.30, 2.05])", np.array([2.30, 2.05])), _Val("np.array([0.04, 0.01])", np.array([0.04, 0.01]))),
           (_Val("CAR_READINGS", CAR_READINGS), _Val("FOG_VARIANCES", FOG_VARIANCES)),
           (_Val("np.array([5.0])", np.array([5.0])), _Val("np.array([0.5])", np.array([0.5]))),
           (_Val("np.array([1.0, 2.0, 3.0, 4.0])", np.array([1.0, 2.0, 3.0, 4.0])),
            _Val("np.array([1.0, 1.0, 1.0, 1.0])", np.array([1.0, 1.0, 1.0, 1.0])))]
_A_START = ("import numpy as np\n\n\n"
            "def fuse_all(readings, variances):\n"
            "    # one reading and one variance per sensor; each reading counts with weight 1 / its variance\n"
            "    weights = ...\n"
            "    estimate = ...\n"
            "    variance = ...\n"
            "    return estimate, variance\n")


def _a(weights: str = "1 / variances", estimate: str = "np.sum(weights * readings) / np.sum(weights)",
       variance: str = "1 / np.sum(weights)") -> str:
    return (_A_START.replace("weights = ...", f"weights = {weights}").replace("estimate = ...", f"estimate = {estimate}")
            .replace("variance = ...", f"variance = {variance}"))


_A = _a()
_A_MEAN = _a(estimate="np.mean(readings)")
_A_BY_VARIANCE = _a(weights="variances")
_A_NO_DIVIDE = _a(estimate="np.sum(weights * readings)")
_A_MEAN_VAR = _a(variance="np.mean(variances)")

EXERCISES = {
    "trust": TRUST_SORT,
    "fuse": FunctionBox(
        name="fuse",
        picture=fuse_picture,
        function="fuse",
        names={},
        start=_F_START,
        solution=_F,
        show=_show,
        visible=F_CASES[:1],
        hidden=F_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("mean", wrong=_F_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: your estimate is the plain average, so the poor sonar pulls as hard as the good infrared sensor. Where do `w1` and `w2` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schatting is het gewone gemiddelde, en de slechte sonar trekt even hard als de goede infraroodsensor. Waar komen `w1` en `w2` erin?"),
            Mistake("swapped", wrong=_F_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your estimate lies closer to the sonar, the poorer sensor. Which reading should its own weight multiply?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schatting ligt dichter bij de sonar, de slechtere sensor. Met welk gewicht hoort elke meting vermenigvuldigd te worden?"),
            Mistake("no-divide", wrong=_F_NO_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: your estimate is far larger than both readings. What do you divide by after adding up weight times reading?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schatting is veel groter dan allebei de metingen. Waardoor deel je na het optellen van gewicht keer meting?"),
            Mistake("mean-var", wrong=_F_MEAN_VAR,
                    en="`{call}` gives {got}, and it should give {want}: your variance is the average of the two, worse than the infrared sensor alone. What does adding the weights `w1 + w2` give, and what is 1 divided by that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je variantie is het gemiddelde van de twee, slechter dan de infraroodsensor alleen. Wat geeft `w1 + w2`, en wat is 1 gedeeld door deze som?"),
            Mistake("sum-weights", wrong=_F_SUM_W,
                    en="`{call}` gives {got}, and it should give {want}: your variance is the sum of the weights, a large number. A large weight means a small variance: what turns one into the other?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je variantie is de som van de gewichten, een groot getal. Een groot gewicht hoort bij een kleine variantie: wat maakt van het een het ander?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the fused estimate and its variance.",
                      "nl": "Vervang de twee keer `...`: de gecombineerde schatting en de variantie ervan."},
            "arguments": {"en": "The check calls `{call}`, with four numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(z1, var1, z2, var2)`?",
                          "nl": "De check roept `{call}` aan, met vier getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(z1, var1, z2, var2)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `estimate` the sum of weight times reading divided by `w1 + w2`, and `variance` 1 divided by `w1 + w2`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `estimate` de som van gewicht keer meting gedeeld door `w1 + w2`, en `variance` 1 gedeeld door `w1 + w2`?"},
            "almost": {"en": "Right for the sonar and the infrared sensor. But `{call}` gives {got}, and it should give {want}. Does your function use the `z1`, `var1`, `z2` and `var2` it gets?",
                       "nl": "Goed voor de sonar en de infraroodsensor. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `z1`, `var1`, `z2` en `var2` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two numbers. Does it still end with `return estimate, variance`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee getallen zijn. Eindigt je functie nog met `return estimate, variance`?"},
            "correct": {"en": "Right: 2.1 m with a variance of 0.008. The infrared sensor counts four times as much as the sonar, and the fused variance is smaller than that of either sensor. Two equally good sensors give their average, with half the variance.",
                        "nl": "Goed: 2,1 m met een variantie van 0,008. De infraroodsensor telt vier keer zo zwaar als de sonar, en de gecombineerde variantie is kleiner dan de variantie van elke sensor apart. Bij twee even goede sensoren is de uitkomst het gewone gemiddelde, met de helft van de variantie."},
        },
    ),
    "all": FunctionBox(
        name="all",
        picture=all_picture,
        function="fuse_all",
        names={"CAR_READINGS": CAR_READINGS, "CAR_VARIANCES": CAR_VARIANCES},
        start=_A_START,
        solution=_A,
        show=_show,
        visible=A_CASES[:1],
        hidden=A_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("mean", wrong=_A_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: your estimate is the plain mean of the readings, so the camera counts as much as the lidar. Where do the `weights` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schatting is het gewone gemiddelde van de metingen, en de camera telt even zwaar als de lidar. Waar komen de `weights` erin?"),
            Mistake("by-variance", wrong=_A_BY_VARIANCE,
                    en="`{call}` gives {got}, and it should give {want}: your weights are the variances themselves, so the poorest sensor counts most. Should a sensor with a large variance get a large weight or a small one?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gewichten zijn de varianties zelf, en de slechtste sensor telt het zwaarst. Hoort een sensor met een grote variantie een groot of een klein gewicht te krijgen?"),
            Mistake("no-divide", wrong=_A_NO_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: your estimate is far larger than every reading. What do you divide `np.sum(weights * readings)` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schatting is veel groter dan elke meting. Waardoor deel je `np.sum(weights * readings)`?"),
            Mistake("mean-var", wrong=_A_MEAN_VAR,
                    en="`{call}` gives {got}, and it should give {want}: your variance is the mean of the variances, worse than the lidar alone. What is 1 divided by the sum of the weights?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je variantie is het gemiddelde van de varianties, slechter dan de lidar alleen. Wat is 1 gedeeld door de som van de gewichten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the weights, the estimate and its variance, for all sensors at once.",
                      "nl": "Vervang de drie keer `...`: de gewichten, de schatting en de variantie ervan, voor alle sensoren tegelijk."},
            "arguments": {"en": "The check calls `{call}`, with two arrays, and the `def` line of your function has another number of names between its parentheses. Can you keep `(readings, variances)`?",
                          "nl": "De check roept `{call}` aan, met twee arrays, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(readings, variances)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Are the `weights` 1 divided by the `variances`, the estimate `np.sum` of weights times readings divided by `np.sum(weights)`, and the variance 1 divided by `np.sum(weights)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Zijn de `weights` 1 gedeeld door de `variances`, de schatting `np.sum` van gewichten keer metingen gedeeld door `np.sum(weights)`, en de variantie 1 gedeeld door `np.sum(weights)`?"},
            "almost": {"en": "Right for the car. But `{call}` gives {got}, and it should give {want}. Does your function use the `readings` and `variances` it gets?",
                       "nl": "Goed voor de auto. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `readings` en `variances` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two numbers. Does it still end with `return estimate, variance`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee getallen zijn. Eindigt je functie nog met `return estimate, variance`?"},
            "correct": {"en": "Right: the car ahead is 40.04 m away, with a variance of 0.034, a standard deviation of 0.18 m: better than the lidar alone. The lidar counts 100 times as much as the camera. In fog, your function trusts the radar most: 39.18 m.",
                        "nl": "Goed: de auto voor je staat 40,04 m verderop, met een variantie van 0,034, een standaardafwijking van 0,18 m: beter dan de lidar alleen. De lidar telt 100 keer zo zwaar als de camera. In mist vertrouwt je functie de radar het meest: 39,18 m."},
        },
    ),
}

_RIGHT = dict(TRUST_SORT.solution)

CASES = [
    ("trust", {}, "empty", None),
    ("trust", _RIGHT, "correct", None),
    ("trust", {"light": "camera", "fog": "radar"}, "wrong", "unfinished"),
    ("trust", {**_RIGHT, "arrow": "lidar"}, "wrong", "wrong:arrow"),
    ("trust", {**_RIGHT, "curb": "camera"}, "wrong", "wrong:curb"),
    ("trust", {**_RIGHT, "branch": "radar"}, "wrong", "wrong:branch"),
    ("trust", {**_RIGHT, "fog": "lidar"}, "wrong", "wrong:fog"),
    ("trust", {**_RIGHT, "braking": "camera"}, "wrong", "wrong:braking"),
    ("trust", {**_RIGHT, "rain": "lidar"}, "wrong", "wrong:rain"),
    ("fuse", _F_START, "empty", None),
    ("fuse", _F, "correct", None),
    ("fuse", _F_MEAN, "wrong", "mean"),
    ("fuse", _F_SWAPPED, "wrong", "swapped"),
    ("fuse", _F_NO_DIVIDE, "wrong", "no-divide"),
    ("fuse", _F_MEAN_VAR, "wrong", "mean-var"),
    ("fuse", _F_SUM_W, "wrong", "sum-weights"),
    ("fuse", _f(variance="1 / ..."), "wrong", "dots-left"),
    ("fuse", "def fuse(z1, var1, z2, var2):\n    return (z1 * var2 + z2 * var1) / (var1 + var2), var1 * var2 / (var1 + var2)\n",
     "correct", None),
    ("fuse", "def fuse(z1, var1, z2, var2):\n    return 2.1, 0.008\n", "almost", None),
    ("all", _A_START, "empty", None),
    ("all", _A, "correct", None),
    ("all", _A_MEAN, "wrong", "mean"),
    ("all", _A_BY_VARIANCE, "wrong", "by-variance"),
    ("all", _A_NO_DIVIDE, "wrong", "no-divide"),
    ("all", _A_MEAN_VAR, "wrong", "mean-var"),
    ("all", _a(variance="1 / ..."), "wrong", "dots-left"),
    ("all", "import numpy as np\n\n\ndef fuse_all(readings, variances):\n    w = 1 / variances\n"
            "    return (w @ readings) / w.sum(), 1 / w.sum()\n", "correct", None),
    ("all", "def fuse_all(readings, variances):\n    return 1171.25 / 29.25, 1 / 29.25\n", "almost", None),
]
