# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson decide-price-of-health: public bodies put numbers on health and life to share out a fixed budget.
A QALY counts a year in full health as 1 and a year in worse health as its quality; the cost per QALY divides what a new
treatment costs more by the QALYs it adds; the Zorginstituut compares it with a reference value that grows with the
burden of the disease. qalys, cost_per_qaly and reference_value, the functions the learner writes, and their pictures.

The reference values are those of the Zorginstituut: 20,000 euros per QALY for a burden of disease from 0.1 to 0.4,
50,000 up to 0.7 and 80,000 up to 1. The value of a statistical life, 6.3 million euros, is the one of the KiM for
Dutch road safety, in prices of 2020. The six treatments of the block are made up. The code and the pictures are the
course's own."""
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

# --- the course's functions --------------------------------------------------------------------------------------------

VSL = 6_300_000        # euros: the value of a statistical life of the KiM, in prices of 2020
LIGHT = 0.1            # below this burden of disease the Zorginstituut gives no reference value


def qalys(years, quality):
    total = 0
    for i in range(len(years)):
        total = total + years[i] * quality[i]
    return total


def cost_per_qaly(cost_new, cost_old, qalys_new, qalys_old):
    extra_cost = cost_new - cost_old
    extra_qalys = qalys_new - qalys_old
    return extra_cost / extra_qalys


def reference_value(burden):
    if burden < LIGHT:
        return None
    if burden <= 0.4:
        return 20000
    if burden <= 0.7:
        return 50000
    return 80000


def worth(deaths, cost, vsl: float = VSL) -> bool:
    """A road measure is worth its cost by this rule when the deaths it prevents, valued at vsl, are worth more."""
    return deaths * vsl > cost


def micromort_value(vsl: float = VSL) -> float:
    """What one micromort, a chance of death of one in a million, is worth at vsl."""
    return vsl / 1_000_000


# --- the six made-up treatments of the block ---------------------------------------------------------------------------

# name: extra cost per patient (euros), extra QALYs per patient, patients a year, burden of disease
TREATMENTS = {
    "A": (12000, 0.8, 300, 0.3),
    "B": (45000, 0.6, 100, 0.85),
    "C": (30000, 0.5, 200, 0.5),
    "D": (4000, 0.1, 1000, 0.35),
    "E": (90000, 1.2, 40, 0.95),
    "F": (2000, 0.2, 1500, 0.2),
}
RULES = ("burden", "20000", "50000", "80000")   # by the burden of the disease, or one value for every disease


def line_of(rule: str, burden: float, ref_fn=reference_value):
    """The cost per QALY a treatment may have under a rule, or None when the rule gives no value."""
    return ref_fn(burden) if rule == "burden" else int(rule)


def paid(rule: str, cost_fn=cost_per_qaly, ref_fn=reference_value) -> tuple:
    """Which treatments a rule pays for, what they cost together in a year, and the QALYs they add together."""
    names, money, gained = [], 0, 0.0
    for name, (cost, gain, patients, burden) in TREATMENTS.items():
        line = line_of(rule, burden, ref_fn)
        if line is not None and cost_fn(cost, 0, gain, 0) <= line:
            names.append(name)
            money += cost * patients
            gained += gain * patients
    return names, money, gained


# --- the worked example: two treatments of the same disease ------------------------------------------------------------

def example_values() -> tuple:
    """What the worked example prints: the QALYs of the usual and the new treatment, the QALYs added, the cost per QALY."""
    usual = qalys([2, 3], [0.8, 0.6])
    new = qalys([2, 3], [0.9, 0.8])
    return usual, new, new - usual, cost_per_qaly(52000, 12000, new, usual)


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


def thousands(n: float, lang: str) -> str:
    """A whole number with a thousands separator, 80,000 in English and 80.000 in Dutch, and a real minus sign."""
    out = f"{round(n):,d}".replace("-", "−")
    return out.replace(",", ".") if lang == "nl" else out


def millions(n: float, lang: str) -> str:
    """An amount in millions with one decimal: 14.7 in English and 14,7 in Dutch."""
    return number(n / 1_000_000, lang, 1)


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


WORDS = {
    "en": {"burden": "burden of disease", "per_qaly": "thousand euros per QALY", "years": "years",
           "quality": "quality", "extra_qalys": "extra QALYs", "extra_cost": "extra cost (thousand euros)"},
    "nl": {"burden": "ziektelast", "per_qaly": "duizend euro per QALY", "years": "jaren",
           "quality": "kwaliteit", "extra_qalys": "extra QALY's", "extra_cost": "extra kosten (duizend euro)"},
}
BURDENS = [round(k / 20, 2) for k in range(21)]   # the burdens of the picture under the third check: 0, 0.05, ..., 1
STAIRS = ([LIGHT, 0.4, 0.4, 0.7, 0.7, 1.0], [20, 20, 50, 50, 80, 80])   # the reference values, in thousands of euros


def _burden_panel(lang: str, top: float = 100.0, yticks=None) -> chart.Panel:
    w = WORDS[lang]
    extra = {} if yticks is None else {"yticks": yticks}
    p = chart.Panel((0, 1), (0, top), xlabel=w["burden"], ylabel=w["per_qaly"], xticks=[0, 0.2, 0.4, 0.6, 0.8, 1],
                    **extra)
    p.line(*STAIRS, "ink-3", 1.6, dashed=True)
    return p


IDEA_TEXT = {
    "en": {"title": "Six treatments and the reference values",
           "alt": "A dashed staircase over the burden of disease from 0.1 to 1: 20 thousand euros per QALY up to 0.4, 50 up to 0.7 and 80 up to 1. Six dots for the made-up treatments A to F at their burden and cost per QALY: A, B, E and F filled, below the staircase; C and D open, above it.",
           "note": "Dashed: the reference value for every burden of disease. Dots: the six made-up treatments of this lesson; filled within the reference value, open above it. A, B, E and F are within, C and D are not, although D costs less per QALY than B."},
    "nl": {"title": "Zes behandelingen en de referentiewaarden",
           "alt": "Een gestreepte trap over de ziektelast van 0,1 tot 1: 20 duizend euro per QALY tot 0,4, 50 tot 0,7 en 80 tot 1. Zes stippen voor de verzonnen behandelingen A tot en met F bij de eigen ziektelast en de kosten per QALY: A, B, E en F dicht, onder de trap; C en D open, erboven.",
           "note": "Gestreept: de referentiewaarde bij elke ziektelast. Stippen: de zes verzonnen behandelingen van deze les; dicht binnen de referentiewaarde, open erboven. A, B, E en F vallen erbinnen, C en D niet, terwijl D minder kost per QALY dan B."},
}


# where each letter goes beside its dot, clear of the dashed staircase: below, to the left or above on the right
_LABEL_AT = {"A": lambda b, c: (b, c - 9, "middle"), "B": lambda b, c: (b, c - 9, "middle"),
             "C": lambda b, c: (b + 0.03, c + 4, "start"), "D": lambda b, c: (b - 0.05, c, "middle"),
             "E": lambda b, c: (b, c - 9, "middle"), "F": lambda b, c: (b - 0.04, c, "middle")}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    p = _burden_panel(lang)
    inside, outside = [], []
    for name, (cost, gain, _, burden) in TREATMENTS.items():
        per = cost_per_qaly(cost, 0, gain, 0) / 1000
        (inside if per <= reference_value(burden) / 1000 else outside).append((burden, per))
        x, y, anchor = _LABEL_AT[name](burden, per)
        p.text(x, y, name, "ink-2", anchor=anchor, halo=True)
    p.points([b for b, _ in inside], [c for _, c in inside], "ink", 4.5)
    p.points([b for b, _ in outside], [c for _, c in outside], "ink", 4.5, hollow=True)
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


# --- the pictures under the checks -------------------------------------------------------------------------------------

PHASES = ([2, 3], [0.9, 0.5])   # the case the first picture draws: two years at 0.9, then three at 0.5
DEAL = (60000, 20000, 4.5, 4.0)   # the case the second picture draws: 40,000 euros more for 0.5 QALY more

PICTURE_TEXT = {
    "en": {
        "qalys": {
            "title": "Your QALYs as an area",
            "alt": "The quality of life over 5 years: 0.9 for two years, then 0.5 for three, with the area under it in gray. A dashed line at the height of your QALYs spread evenly over the 5 years.",
            "head": "Two years at a quality of 0.9, then three at 0.5. Gray: the area under the line, 3.3 QALYs. Dashed: your QALYs spread evenly over the 5 years.",
            "say": "Your `qalys` gives {v}, so the dashed line lies at {q}.",
            "same": "The area under it equals the gray area.",
            "other": "The area under it differs from the gray area, 3.3.",
            "none": "Your `qalys` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "cost_per_qaly": {
            "title": "Your cost per QALY as a slope",
            "alt": "Extra QALYs from 0 to 1 against extra cost from 0 to 100 thousand euros. A dot at 0.5 QALY and 40 thousand euros: the new treatment against the usual one. A line from 0 with your cost per QALY as its slope.",
            "head": "The new treatment costs 40,000 euros more than the usual one and adds 0.5 QALY: the dot. The line starts at 0 and climbs by your cost per QALY.",
            "say": "Your `cost_per_qaly` gives {v} euros per QALY.",
            "hit": "The line runs through the dot.",
            "miss": "The line misses the dot: the line through the dot climbs by 80,000 euros per QALY.",
            "down": "The line runs down, out of the picture: the dot is up, at 40,000 euros more.",
            "none": "Your `cost_per_qaly` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "reference_value": {
            "title": "Your reference values",
            "alt": "A dashed staircase of the reference values over the burden of disease, and a dot for every burden from 0 to 1 in steps of 0.05 at the value your reference_value gives, open at 0 where it gives None.",
            "head": "Dashed: the reference values of the Zorginstituut. A dot for every burden from 0 to 1 in steps of 0.05: your `reference_value`, open at 0 where it gives `None`.",
            "all": "Your `reference_value` gives the Zorginstituut's value at all 21 burdens.",
            "some": "Your `reference_value` gives the Zorginstituut's value at {k} of the 21 burdens; it differs at {where}.",
            "more": " and {n} more",
            "none": "Your `reference_value` stops with an error, takes too long or gives something other than a number or `None`: there is nothing to draw yet."},
    },
    "nl": {
        "qalys": {
            "title": "Je QALY's als oppervlakte",
            "alt": "De kwaliteit van leven over 5 jaar: 0,9 gedurende twee jaar, daarna 0,5 gedurende drie, met de oppervlakte eronder in grijs. Een gestreepte lijn op de hoogte van je QALY's, gelijk verdeeld over de 5 jaar.",
            "head": "Twee jaar met een kwaliteit van 0,9, daarna drie met 0,5. Grijs: de oppervlakte onder de lijn, 3,3 QALY's. Gestreept: je QALY's, gelijk verdeeld over de 5 jaar.",
            "say": "Je `qalys` geeft {v}, en de gestreepte lijn ligt op {q}.",
            "same": "De oppervlakte eronder is gelijk aan de grijze oppervlakte.",
            "other": "De oppervlakte eronder verschilt van de grijze oppervlakte, 3,3.",
            "none": "Je `qalys` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "cost_per_qaly": {
            "title": "Je kosten per QALY als helling",
            "alt": "Extra QALY's van 0 tot 1 tegen extra kosten van 0 tot 100 duizend euro. Een stip bij 0,5 QALY en 40 duizend euro: de nieuwe behandeling tegen de gewone. Een lijn vanaf 0 met je kosten per QALY als helling.",
            "head": "De nieuwe behandeling kost 40.000 euro meer dan de gewone en voegt 0,5 QALY toe: de stip. De lijn begint bij 0 en stijgt met je kosten per QALY.",
            "say": "Je `cost_per_qaly` geeft {v} euro per QALY.",
            "hit": "De lijn loopt door de stip.",
            "miss": "De lijn mist de stip: de lijn door de stip stijgt met 80.000 euro per QALY.",
            "down": "De lijn daalt, de afbeelding uit: de stip ligt hoger, bij 40.000 euro extra.",
            "none": "Je `cost_per_qaly` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "reference_value": {
            "title": "Je referentiewaarden",
            "alt": "Een gestreepte trap van de referentiewaarden over de ziektelast, en een stip voor elke ziektelast van 0 tot 1 in stappen van 0,05 bij de waarde van je reference_value, open bij 0 waar je functie None geeft.",
            "head": "Gestreept: de referentiewaarden van het Zorginstituut. Een stip voor elke ziektelast van 0 tot 1 in stappen van 0,05: je `reference_value`, open bij 0 waar je functie `None` geeft.",
            "all": "Je `reference_value` geeft bij alle 21 waarden van de ziektelast de waarde van het Zorginstituut.",
            "some": "Je `reference_value` geeft bij {k} van de 21 waarden van de ziektelast de waarde van het Zorginstituut, en wijkt af bij {where}.",
            "more": " en nog {n} andere",
            "none": "Je `reference_value` stopt met een fout, duurt te lang of geeft iets anders dan een getal of `None`: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def qalys_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = PICTURE_TEXT[lang]["qalys"], WORDS[lang]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    v = _finite(_call(lambda: fn(*copy.deepcopy(PHASES))))
    if v is None:
        return _none(w, head)
    level = v / sum(PHASES[0])
    top = max(1.0, min(level, 10.0)) * 1.12
    p = chart.Panel((0, 5), (min(0.0, max(level, -1.0)), top), xlabel=words["years"], ylabel=words["quality"],
                    xticks=[0, 1, 2, 3, 4, 5])
    xs, ys = [0, 2, 2, 5], [0.9, 0.9, 0.5, 0.5]
    p.area(xs, ys, "ink-3")
    p.line(xs, ys, "ink", 2.2)
    shown = min(max(level, -1.0), 10.0)
    p.line([0, 5], [shown, shown], "ink", 1.8, dashed=True)
    right = math.isclose(v, qalys(*PHASES), rel_tol=1e-6)
    say = w["say"].format(v=number(v, lang, 1), q=number(level, lang, 2)) + " " + w["same" if right else "other"]
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def cost_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = PICTURE_TEXT[lang]["cost_per_qaly"], WORDS[lang]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    v = _finite(_call(lambda: fn(*DEAL)))
    if v is None:
        return _none(w, head)
    p = chart.Panel((0, 1), (0, 100), xlabel=words["extra_qalys"], ylabel=words["extra_cost"],
                    xticks=[0, 0.2, 0.4, 0.6, 0.8, 1])
    slope = v / 1000   # thousands of euros per QALY
    if slope > 0:
        end = min(1.0, 100 / slope)
        p.line([0, end], [0, slope * end], "ink", 2.2)
    extra_q, extra_c = DEAL[2] - DEAL[3], (DEAL[0] - DEAL[1]) / 1000
    p.points([extra_q], [extra_c], "ink", 5)
    right = math.isclose(v, cost_per_qaly(*DEAL), rel_tol=1e-6)
    say = w["say"].format(v=thousands(v, lang)) + " " + w["hit" if right else ("down" if slope <= 0 else "miss")]
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


def _value(v):
    """v as a reference value: None, or a finite number; _STOPPED for anything else."""
    if v is None:
        return None
    x = _finite(v)
    return _STOPPED if x is None else x


def _agrees(g, burden: float) -> bool:
    """True when g, a number or None, is the Zorginstituut's reference value for this burden."""
    want = reference_value(burden)
    if g is None or want is None:
        return g is None and want is None
    return math.isclose(g, want)


def ref_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["reference_value"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_value(fn(b)) for b in BURDENS])
    if not isinstance(got, list) or _STOPPED in got:
        return _none(w, head)
    values = [None if g is None else min(max(g / 1000, 0.0), 120.0) for g in got]
    top = max([100.0] + [v for v in values if v is not None]) * 1.05
    p = _burden_panel(lang, top, yticks=[25, 50, 75, 100])   # no 0, where the open dots of None lie
    filled = [(b, v) for b, v in zip(BURDENS, values) if v is not None]
    p.points([b for b, _ in filled], [v for _, v in filled], "ink", 4)
    p.points([b for b, v in zip(BURDENS, values) if v is None], [0] * values.count(None), "ink", 4, hollow=True)
    wrong = [b for b, g in zip(BURDENS, got) if not _agrees(g, b)]
    if not wrong:
        say = w["all"]
    else:
        where = ", ".join(number(b, lang) for b in wrong[:4])
        if len(wrong) > 4:
            where += w["more"].format(n=len(wrong) - 4)
        say = w["some"].format(k=21 - len(wrong), where=where)
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang) + _note(say), alt=w["title"])


# --- the block where the learner picks a rule for six made-up treatments -----------------------------------------------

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


RULE_NAMES = {"en": {"by burden of disease (20,000 to 80,000)": "burden", "20,000 for every disease": "20000",
                     "50,000 for every disease": "50000", "80,000 for every disease": "80000"},
              "nl": {"naar ziektelast (20.000 tot 80.000)": "burden", "20.000 voor elke ziekte": "20000",
                     "50.000 voor elke ziekte": "50000", "80.000 voor elke ziekte": "80000"}}

EXPLORE_TEXT = {
    "en": {"title": "Which treatments the rule pays for",
           "alt": "Six horizontal bars, one for each made-up treatment A to F, of its cost per QALY from 0 to 100 thousand euros, filled when the rule pays for it and open when it does not, with a short upright line at the most the rule allows for it.",
           "head_burden": "Every treatment may cost the reference value of its burden of disease per QALY: the upright line.",
           "head_one": "Every treatment may cost {line} euros per QALY: the upright line.",
           "row": "{name} · burden {b}",
           "say": "Paid for: {names}. Together {money} million euros a year for {q} QALYs.",
           "none_paid": "The rule pays for none of the six.",
           "and": "and",
           "course": "The picture uses the course's `cost_per_qaly` and `reference_value`; once yours pass their checks, it uses them.",
           "yours": "The picture uses your `cost_per_qaly` and your `reference_value`.",
           "half_cost": "The picture uses your `cost_per_qaly` and the course's `reference_value`.",
           "half_ref": "The picture uses the course's `cost_per_qaly` and your `reference_value`."},
    "nl": {"title": "Welke behandelingen de regel betaalt",
           "alt": "Zes liggende balken, één voor elke verzonnen behandeling A tot en met F, van de kosten per QALY van 0 tot 100 duizend euro, dicht als de regel de behandeling betaalt en open als de regel de behandeling niet betaalt, met een kort staand streepje bij het hoogste bedrag dat de regel toestaat.",
           "head_burden": "Elke behandeling mag per QALY de referentiewaarde van de eigen ziektelast kosten: het staande streepje.",
           "head_one": "Elke behandeling mag {line} euro per QALY kosten: het staande streepje.",
           "row": "{name} · ziektelast {b}",
           "say": "Betaald: {names}. Samen {money} miljoen euro per jaar voor {q} QALY's.",
           "none_paid": "De regel betaalt geen van de zes.",
           "and": "en",
           "course": "De afbeelding gebruikt de `cost_per_qaly` en de `reference_value` van de course. Komen je eigen functies door de check, dan gebruikt de afbeelding je eigen functies.",
           "yours": "De afbeelding gebruikt je `cost_per_qaly` en je `reference_value`.",
           "half_cost": "De afbeelding gebruikt je `cost_per_qaly` en de `reference_value` van de course.",
           "half_ref": "De afbeelding gebruikt de `cost_per_qaly` van de course en je `reference_value`."},
}


def _names(names: list, lang: str) -> str:
    """A, B, E and F: the names in a sentence."""
    if len(names) <= 1:
        return "".join(names)
    return ", ".join(names[:-1]) + f" {EXPLORE_TEXT[lang]['and']} " + names[-1]


def _safe_cost(fn):
    """The learner's cost_per_qaly for the six treatments, when it gives a finite number for each; else None."""
    if fn is None:
        return None
    got = _call(lambda: [_finite(fn(c, 0, g, 0)) for c, g, _, _ in TREATMENTS.values()])
    return got if isinstance(got, list) and None not in got else None


def _safe_ref(fn):
    """The learner's reference_value for the six burdens, when it gives a number or None for each; else None."""
    if fn is None:
        return None
    got = _call(lambda: [_value(fn(b)) for _, _, _, b in TREATMENTS.values()])
    return got if isinstance(got, list) and _STOPPED not in got else None


def explore_html(rule, lang: str, cost_fn=None, ref_fn=None) -> str:
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    rule = rule if isinstance(rule, str) and rule in RULES else "burden"
    costs, refs = _safe_cost(cost_fn), _safe_ref(ref_fn)
    mine_cost, mine_ref = costs is not None, refs is not None
    if costs is None:
        costs = [cost_per_qaly(c, 0, g, 0) for c, g, _, _ in TREATMENTS.values()]
    if refs is None:
        refs = [reference_value(b) for _, _, _, b in TREATMENTS.values()]
    lines = [r if rule == "burden" else int(rule) for r in refs]
    p = chart.Panel((0, 112), (0.3, 6.95), xlabel=WORDS[lang]["per_qaly"], xticks=[0, 20, 40, 60, 80, 100], yticks=[])
    names, money, gained = [], 0, 0.0
    for i, (name, (cost, gain, patients, burden)) in enumerate(TREATMENTS.items()):
        y = 6 - i
        per, line = costs[i], lines[i]
        ok = line is not None and per <= line
        if ok:
            names.append(name)
            money += cost * patients
            gained += gain * patients
        shown = min(max(per / 1000, 0.0), 100.0)
        p.rect(0, y - 0.2, shown, y + 0.2, "ink" if ok else "ink-3", solid=ok)
        at = shown + 2   # the value just past the bar, or past the mark when the mark lies just past the bar
        if line is not None and 0 <= line / 1000 <= 100:
            p.line([line / 1000, line / 1000], [y - 0.26, y + 0.26], "ink", 2.0)
            if shown - 1 <= line / 1000 <= shown + 10:
                at = line / 1000 + 2
        p.text(0, y + 0.47, w["row"].format(name=name, b=number(burden, lang)), "ink-2", anchor="start")
        p.text(at, y, thousands(per / 1000, lang), "ink", anchor="start", halo=True)
    head = w["head_burden"] if rule == "burden" else w["head_one"].format(line=thousands(int(rule), lang))
    say = (w["say"].format(names=_names(names, lang), money=millions(money, lang), q=thousands(gained, lang))
           if names else w["none_paid"])
    which = {(False, False): "course", (True, True): "yours", (True, False): "half_cost", (False, True): "half_ref"}
    body = (_note(head) + _svg([p], w["alt"], lang, height=330) + _note(say)
            + _note(w[which[(mine_cost, mine_ref)]]))
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["qalys", "cost_per_qaly", "reference_value", "within", "road"]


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

# exercise 1: two phases, three phases, one long phase in full health, a phase at quality 0, a half year, no phases
Q_CASES = [([2, 3], [0.9, 0.5]), ([1, 1, 1], [0.8, 0.6, 0.4]), ([10], [1.0]), ([5, 5], [0.7, 0.0]),
           ([0.5, 4], [0.2, 0.9]), ([], [])]
_Q_START = ("def qalys(years, quality):\n"
            "    total = 0\n"
            "    for i in range(len(years)):\n"
            "        total = ...   # add the years of phase i times their quality\n"
            "    return total\n")
_Q = _Q_START.replace("total = ...  ", "total = total + years[i] * quality[i]")
_Q_YEARS = _Q.replace("total + years[i] * quality[i]", "total + years[i]")
_Q_QUALITY = _Q.replace("total + years[i] * quality[i]", "total + quality[i]")
_Q_LAST = _Q.replace("total + years[i] * quality[i]", "years[i] * quality[i]")
_Q_TWO = ("def qalys(years, quality):\n"
          "    return years[0] * quality[0] + years[1] * quality[1]\n")

# exercise 2: 40,000 euros for 0.5 QALY, then cheaper ones, a dear one, no extra cost, and a cheaper and better one
C_CASES = [(60000, 20000, 4.5, 4.0), (32000, 20000, 3.3, 2.5), (9000, 5000, 6.2, 6.1), (100000, 10000, 3.0, 1.5),
           (20000, 20000, 5.0, 4.0), (15000, 25000, 4.0, 3.5)]
_C_START = ("def cost_per_qaly(cost_new, cost_old, qalys_new, qalys_old):\n"
            "    extra_cost = ...    # what the new treatment costs more than the usual one\n"
            "    extra_qalys = ...   # the QALYs it adds\n"
            "    return extra_cost / extra_qalys\n")
_C = (_C_START.replace("extra_cost = ...   ", "extra_cost = cost_new - cost_old")
      .replace("extra_qalys = ...  ", "extra_qalys = qalys_new - qalys_old"))
_C_AVERAGE = (_C_START.replace("extra_cost = ...   ", "extra_cost = cost_new")
              .replace("extra_qalys = ...  ", "extra_qalys = qalys_new"))
_C_MINUS = _C.replace("cost_new - cost_old", "cost_old - cost_new")
_C_ALL_QALYS = _C.replace("extra_qalys = qalys_new - qalys_old", "extra_qalys = qalys_new")

# exercise 3: a severe disease, then a light, a middle, both edges, a burden below 0.1, the heaviest and the lightest edge
R_CASES = [(0.85,), (0.3,), (0.5,), (0.4,), (0.7,), (0.05,), (1.0,), (0.1,)]
_R_START = ("def reference_value(burden):\n"
            "    if burden < 0.1:\n"
            "        return None   # a burden below 0.1: no reference value\n"
            "    if burden <= 0.4:\n"
            "        return ...\n"
            "    if ...:           # a burden up to 0.7\n"
            "        return 50000\n"
            "    return ...\n")
_R = (_R_START.replace("    if burden <= 0.4:\n        return ...\n", "    if burden <= 0.4:\n        return 20000\n")
      .replace("    if ...:           # a burden up to 0.7\n", "    if burden <= 0.7:   # a burden up to 0.7\n")
      .replace("    return ...\n", "    return 80000\n"))
_R_EDGES = _R.replace("burden <= 0.4", "burden < 0.4").replace("burden <= 0.7", "burden < 0.7")
_R_SEVENTY = _R.replace("if burden <= 0.7:", "if burden <= 0.4:")
_R_SWAPPED = (_R.replace("        return 20000\n", "        return @\n")
              .replace("\n    return 80000\n", "\n    return 20000\n").replace("@", "80000"))

EXERCISES = {
    "qalys": FunctionBox(
        name="qalys",
        picture=qalys_picture,
        function="qalys",
        names={},
        start=_Q_START,
        solution=_Q,
        show=_show,
        visible=Q_CASES[:1],
        hidden=Q_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("years-only", wrong=_Q_YEARS,
                    en="`{call}` gives {got}, and it should give {want}: you add up the years without their quality, as if every year were in full health. What do you multiply `years[i]` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de jaren op zonder de kwaliteit erbij, alsof elk jaar in volledige gezondheid was. Waarmee vermenigvuldig je `years[i]`?"),
            Mistake("quality-only", wrong=_Q_QUALITY,
                    en="`{call}` gives {got}, and it should give {want}: you add up the qualities, so a phase of three years counts as much as a phase of one. Where do the years come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de kwaliteiten op, en een fase van drie jaar telt dan even zwaar als een fase van één jaar. Waar komen de jaren erbij?"),
            Mistake("last", wrong=_Q_LAST,
                    en="`{call}` gives {got}, and it should give {want}: every round of the loop replaces `total`, so only the last phase is left. How do you add to what `total` already holds?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke ronde van de loop vervangt `total`, en alleen de laatste fase blijft over. Hoe tel je iets op bij wat `total` al bevat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: `total` plus the years of phase `i` times their quality.",
                      "nl": "Vervang de `...`: `total` plus de jaren van fase `i` keer de kwaliteit ervan."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(years, quality)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(years, quality)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every round add `years[i] * quality[i]` to `total`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke ronde `years[i] * quality[i]` op bij `total`?"},
            "almost": {"en": "Right for the two phases. But `{call}` gives {got}, and it should give {want}. Does your function work for any number of phases?",
                       "nl": "Goed voor de twee fasen. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk aantal fasen?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return total`?"},
            "correct": {"en": "Right: two years at 0.9 and three at 0.5 make 3.3 QALYs, against 5 for five years in full health.",
                        "nl": "Goed: twee jaar met 0,9 en drie met 0,5 geven 3,3 QALY's, tegen 5 voor vijf jaar in volledige gezondheid."},
        },
    ),
    "cost_per_qaly": FunctionBox(
        name="cost_per_qaly",
        picture=cost_picture,
        function="cost_per_qaly",
        names={},
        start=_C_START,
        solution=_C,
        show=_show,
        visible=C_CASES[:1],
        hidden=C_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("average", wrong=_C_AVERAGE,
                    en="`{call}` gives {got}, and it should give {want}: you divide all the costs of the new treatment by all its QALYs. The question is what the extra money buys: what does the new treatment cost more, and what does it add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt alle kosten van de nieuwe behandeling door alle QALY's ervan. De vraag is wat het extra geld oplevert: wat kost de nieuwe behandeling meer, en wat voegt de nieuwe behandeling toe?"),
            Mistake("minus", wrong=_C_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: your `extra_cost` is the usual cost minus the new one, so a dearer treatment gets a negative price. Which cost comes first in the subtraction?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `extra_cost` is de gewone prijs min de nieuwe, en een duurdere behandeling krijgt dan een negatieve prijs. Welke prijs komt eerst in de aftrekking?"),
            Mistake("all-qalys", wrong=_C_ALL_QALYS,
                    en="`{call}` gives {got}, and it should give {want}: you divide the extra cost by all the QALYs of the new treatment, and most of those the usual treatment gives too. How many QALYs does the new one add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt de extra kosten door alle QALY's van de nieuwe behandeling, en de meeste daarvan geeft de gewone behandeling ook. Hoeveel QALY's voegt de nieuwe toe?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what the new treatment costs more than the usual one, and the QALYs it adds.",
                      "nl": "Vervang de twee keer `...`: wat de nieuwe behandeling meer kost dan de gewone, en hoeveel QALY's de nieuwe behandeling toevoegt."},
            "arguments": {"en": "The check calls `{call}`, with four values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(cost_new, cost_old, qalys_new, qalys_old)`?",
                          "nl": "De check roept `{call}` aan, met vier waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(cost_new, cost_old, qalys_new, qalys_old)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `extra_cost` the new cost minus the usual one, and `extra_qalys` the new QALYs minus the usual ones?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `extra_cost` de nieuwe prijs min de gewone, en `extra_qalys` de nieuwe QALY's min de gewone?"},
            "almost": {"en": "Right for the first treatment. But `{call}` gives {got}, and it should give {want}. Does your function work for any costs and QALYs?",
                       "nl": "Goed voor de eerste behandeling. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor alle kosten en QALY's?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return extra_cost / extra_qalys`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return extra_cost / extra_qalys`?"},
            "correct": {"en": "Right: 40,000 euros more for 0.5 QALY more is 80,000 euros per QALY. The last case is cheaper and better than the usual treatment, and gets a negative cost per QALY: it saves money and adds health.",
                        "nl": "Goed: 40.000 euro meer voor 0,5 QALY meer is 80.000 euro per QALY. Het laatste geval is goedkoper en beter dan de gewone behandeling, en krijgt negatieve kosten per QALY: het bespaart geld en voegt gezondheid toe."},
        },
    ),
    "reference_value": FunctionBox(
        name="reference_value",
        picture=ref_picture,
        function="reference_value",
        names={},
        start=_R_START,
        solution=_R,
        show=_show,
        visible=R_CASES[:1],
        hidden=R_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("edges", wrong=_R_EDGES, state="almost",
                    en="Right for 0.85. But `{call}` gives {got}, and it should give {want}: a burden of exactly 0.4 still belongs to the first band, and 0.7 to the second. Which comparison takes the edge in?",
                    nl="Goed voor 0,85. Maar `{call}` geeft {got}, en het moet {want} zijn: een ziektelast van precies 0,4 hoort nog bij de eerste band, en 0,7 bij de tweede. Welke vergelijking neemt de grens mee?"),
            Mistake("seventy", wrong=_R_SEVENTY, state="almost",
                    en="Right for 0.85. But `{call}` gives {got}, and it should give {want}: your second condition stops at 0.4 again, so no burden gets `50000`. Up to which burden does `50000` hold?",
                    nl="Goed voor 0,85. Maar `{call}` geeft {got}, en het moet {want} zijn: je tweede voorwaarde stopt weer bij 0,4, en geen enkele ziektelast krijgt `50000`. Tot welke ziektelast geldt `50000`?"),
            Mistake("swapped", wrong=_R_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: the lightest diseases get the highest value and the heaviest the lowest. Which band may cost the most per QALY?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de lichtste ziekten krijgen de hoogste waarde en de zwaarste de laagste. Welke band mag het meest kosten per QALY?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the value up to a burden of 0.4, the condition for a burden up to 0.7, and the value above it.",
                      "nl": "Vervang de drie keer `...`: de waarde tot een ziektelast van 0,4, de voorwaarde voor een ziektelast tot 0,7, en de waarde daarboven."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(burden)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(burden)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function give `20000` up to 0.4, `50000` up to 0.7 and `80000` above it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je functie `20000` tot 0,4, `50000` tot 0,7 en `80000` daarboven?"},
            "almost": {"en": "Right for 0.85. But `{call}` gives {got}, and it should give {want}. Does your function give the right value for every burden: below 0.1, and at the edges 0.4 and 0.7?",
                       "nl": "Goed voor 0,85. Maar `{call}` geeft {got}, en het moet {want} zijn. Geeft je functie bij elke ziektelast de goede waarde: onder 0,1, en bij de grenzen 0,4 en 0,7?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does every band end with its own `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt elke band met een eigen `return`?"},
            "correct": {"en": "Right: 20,000 euros per QALY up to a burden of 0.4, 50,000 up to 0.7 and 80,000 above it, and no reference value below 0.1.",
                        "nl": "Goed: 20.000 euro per QALY tot een ziektelast van 0,4, 50.000 tot 0,7 en 80.000 daarboven, en geen referentiewaarde onder 0,1."},
        },
    ),
}

CASES = [
    ("qalys", _Q_START, "empty", None),
    ("qalys", _Q, "correct", None),
    ("qalys", _Q_YEARS, "wrong", "years-only"),
    ("qalys", _Q_QUALITY, "wrong", "quality-only"),
    ("qalys", _Q_LAST, "wrong", "last"),
    ("qalys", _Q_TWO, "almost", None),
    ("qalys", "def qalys(years, quality):\n    return sum(y * q for y, q in zip(years, quality))\n", "correct", None),
    ("qalys", _Q_START.replace("total = ...  ", "total += years[i] * quality[i]"), "correct", None),
    ("cost_per_qaly", _C_START, "empty", None),
    ("cost_per_qaly", _C, "correct", None),
    ("cost_per_qaly", _C_AVERAGE, "wrong", "average"),
    ("cost_per_qaly", _C_MINUS, "wrong", "minus"),
    ("cost_per_qaly", _C_ALL_QALYS, "wrong", "all-qalys"),
    ("cost_per_qaly", "def cost_per_qaly(cost_new, cost_old, qalys_new, qalys_old):\n"
                      "    return (cost_old - cost_new) / (qalys_old - qalys_new)\n", "correct", None),
    ("cost_per_qaly", _C_START.replace("extra_cost = ...   ", "extra_cost = cost_new - cost_old"), "wrong", "dots-left"),
    ("reference_value", _R_START, "empty", None),
    ("reference_value", _R, "correct", None),
    ("reference_value", _R_EDGES, "almost", "edges"),
    ("reference_value", _R_SEVENTY, "almost", "seventy"),
    ("reference_value", _R_SWAPPED, "wrong", "swapped"),
    ("reference_value", "def reference_value(burden):\n"
                        "    if burden < 0.1:\n        return None\n"
                        "    elif burden <= 0.4:\n        return 20000\n"
                        "    elif burden <= 0.7:\n        return 50000\n"
                        "    else:\n        return 80000\n", "correct", None),
    ("reference_value", "def reference_value(burden):\n    if burden <= 0.4:\n        return 20000\n"
                        "    if burden <= 0.7:\n        return 50000\n    return 80000\n", "almost", None),
]
