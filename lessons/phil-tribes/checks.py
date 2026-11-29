# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-tribes: the schools of AI that each bet on one way to intelligence. Symbolic AI with
rules and logic that people can read (Newell and Simon's physical symbol system, 1976; Haugeland's good old-fashioned
AI, 1985), statistical AI with probabilities counted from data, and connectionism with networks of simple units whose
weights are learned; the neats, who wanted one formal method with proof, and the scruffies, who used whatever worked;
and today's systems, such as AlphaGo, that mix them. One question, will it rain this afternoon, answered three ways
on a log of 44 mornings that the course made up: a rule a person wrote, a chance counted from the log, and a neuron.
The learner writes chance, the part of the mornings of one kind with a rainy afternoon, and sets the bias term of
network, a neuron with given weights, so that it agrees with the log. The pictures show the three answers side by
side, the learner's chances, and where the learner's bias term puts the line between rain and dry. And a choice:
which of two teams works like the neats.

Sources, read on 29 November 2026: Wikipedia, Neats and scruffies (the distinction from Roger Schank in the
mid-1970s, a scruffy by Schank's own words, discussed until the mid-1980s; neats with one formal paradigm such as
logic, mathematical optimization or neural networks, and programs verified by mathematical theory; scruffies with any
number of methods and incremental testing; McCarthy, Simon and Newell as neats, MIT under Minsky in the 1970s as
scruffy; Nils Nilsson's 1983 address: the field needed both; Russell and Norvig in 2003, "the victory of the neats",
and by 2021 a change of mind); Wikipedia, Physical symbol system (Newell and Simon, "Computer Science as Empirical
Inquiry: Symbols and Search", 1976: "A physical symbol system has the necessary and sufficient means for general
intelligent action."); Wikipedia, GOFAI (John Haugeland, "Artificial Intelligence: The Very Idea", 1985); ACM, a talk
by Pedro Domingos on "The Master Algorithm" (2015) and its five tribes; Google Research, Silver and others, "Mastering
the game of Go with deep neural networks and tree search", Nature 529 (2016) (value and policy networks, a search
that combines Monte Carlo simulation with the networks, 5 games to 0 against the European Go champion). The log of
44 mornings is the course's own. Every value a learner's code gives back is shown through html.escape."""
import ast
import html

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-tribes"
LANGS = ("en", "nl")

# ======== the log =========================================================================================================

# A log of 44 mornings, made up by the course. Each kind of morning is a key (cloudy, falling): cloudy is 1 for a
# cloudy morning and 0 for a clear one, falling is 1 when the air pressure is falling and 0 when it is steady.
KINDS = [(0, 0), (0, 1), (1, 0), (1, 1)]
RAIN = {(0, 0): 1, (0, 1): 7, (1, 0): 4, (1, 1): 9}    # mornings of each kind with a rainy afternoon
DRY = {(0, 0): 11, (0, 1): 3, (1, 0): 8, (1, 1): 1}    # and with a dry afternoon
WEIGHTS = [1, 2]   # the weights of the course's neuron: falling pressure counts twice as much as clouds


def rule(cloudy, falling):
    """Symbolic AI: a rule a person wrote down. Rain (1) when the morning is cloudy and the pressure is falling."""
    if cloudy == 1 and falling == 1:
        return 1
    return 0


def chance(rain, dry, key):
    """Statistical AI: the part of the mornings of the kind `key` with a rainy afternoon."""
    days = rain[key] + dry[key]
    return rain[key] / days


def vote(rain, dry, key):
    """The statistical answer: rain (1) when more than half of the mornings of this kind had a rainy afternoon."""
    if chance(rain, dry, key) > 0.5:
        return 1
    return 0


def network(x):
    """Connectionism: one neuron with the course's weights; rain (1) when the weighted sum plus the bias term is
    above 0."""
    w = np.array([1, 2])
    b = -1.5
    z = np.dot(w, x) + b
    if z > 0:
        return 1
    return 0


def trained(steps: int = 20000, rate: float = 1.0) -> tuple:
    """A neuron with a sigmoid, trained by gradient descent on the 44 mornings: its weights and its bias term."""
    xs, ys = [], []
    for key in KINDS:
        xs += [key] * (RAIN[key] + DRY[key])
        ys += [1] * RAIN[key] + [0] * DRY[key]
    x, y = np.array(xs, dtype=float), np.array(ys, dtype=float)
    w, b = np.zeros(2), 0.0
    for _ in range(steps):
        p = 1 / (1 + np.exp(-(x @ w + b)))
        w = w - rate * x.T @ (p - y) / len(y)
        b = b - rate * float(np.mean(p - y))
    return [float(v) for v in w], b


def numbers() -> dict:
    sums = [int(np.dot(WEIGHTS, key)) for key in KINDS]
    rules = [rule(key[0], key[1]) for key in KINDS]
    votes = [vote(RAIN, DRY, key) for key in KINDS]
    return {"mornings": sum(RAIN.values()) + sum(DRY.values()), "rainy": sum(RAIN.values()),
            "chances": [chance(RAIN, DRY, key) for key in KINDS], "rules": rules, "votes": votes,
            "networks": [network(list(key)) for key in KINDS], "sums": sums,
            "differ": [key for key, r, v in zip(KINDS, rules, votes) if r != v]}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="2" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "var(--ea-page)", width: float = 1.2,
         dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _decimal(x: float, lang: str, digits: int = 2) -> str:
    text_ = f"{x:.{digits}f}"
    return text_.replace(".", ",") if lang == "nl" else text_


# the names of the four kinds of morning, as two short lines: the sky, and the air pressure
KIND_NAMES = {
    "en": {(0, 0): ("clear", "steady"), (0, 1): ("clear", "falling"), (1, 0): ("cloudy", "steady"),
           (1, 1): ("cloudy", "falling")},
    "nl": {(0, 0): ("helder", "stabiel"), (0, 1): ("helder", "dalend"), (1, 0): ("bewolkt", "stabiel"),
           (1, 1): ("bewolkt", "dalend")},
}

IDEA_TEXT = {
    "en": {
        "log": "log", "rainy": "rainy",
        "symbols": "symbols", "a_rule": "a rule",
        "statistics": "statistics", "counts": "counts",
        "networks": "networks", "weights": "weights",
        "of": "{rain} of {all}",
        "rain": "rain", "dry": "dry",
        "missed": "the rule says dry, but {rain} of the {all} afternoons were rainy",
        "alt": "A table with a row for each kind of morning: clear or cloudy, with steady or falling air pressure. The first column gives how many afternoons of that kind were rainy in the log; then the answer of a rule a person wrote, of counting, and of a neuron. Counting and the neuron agree with the log everywhere; the rule says dry on clear mornings with falling pressure, although 7 of the 10 afternoons were rainy.",
    },
    "nl": {
        "log": "logboek", "rainy": "met regen",
        "symbols": "symbolen", "a_rule": "een regel",
        "statistics": "statistiek", "counts": "tellingen",
        "networks": "netwerken", "weights": "weights",
        "of": "{rain} van {all}",
        "rain": "regen", "dry": "droog",
        "missed": "de regel zegt droog, terwijl {rain} van de {all} middagen regen brachten",
        "alt": "Een tabel met een rij voor elke soort ochtend: helder of bewolkt, met stabiele of dalende luchtdruk. De eerste kolom geeft hoeveel middagen van deze soort regen brachten in het logboek; daarna het antwoord van een regel die iemand opschreef, van tellen en van een neuron. Tellen en het neuron kloppen overal met het logboek. De regel zegt droog op heldere ochtenden met dalende luchtdruk, terwijl 7 van de 10 middagen regen brachten.",
    },
}

# the table: a column of names, then the log and the three tribes
_I_LOG, _I_RULE, _I_STATS, _I_NET = 128, 178, 236, 298
_I_TOP, _I_ROW = 56, 22


def _iy(i: int) -> float:
    return _I_TOP + i * _I_ROW


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    f = numbers()
    parts = []
    heads = ((_I_LOG, "log", "rainy"), (_I_RULE, "symbols", "a_rule"), (_I_STATS, "statistics", "counts"),
             (_I_NET, "networks", "weights"))
    for x, top, sub in heads:
        parts += [_t(x, 16, w[top], 10, 600, "var(--ea-ink)", "middle"),
                  _t(x, 29, w[sub], 9.5, 400, "var(--ea-ink-2)", "middle")]
    parts.append(_line(4, 37, 326, 37, "var(--ea-line)", 1))
    for i, key in enumerate(KINDS):
        y = _iy(i)
        sky, air = KIND_NAMES[lang][key]
        parts += [_t(4, y + 4, f"{sky}, {air}", 11, 400, "var(--ea-ink)"),
                  _t(_I_LOG, y + 4, w["of"].format(rain=RAIN[key], all=RAIN[key] + DRY[key]), 10.5, 400,
                     "var(--ea-ink-2)", "middle")]
        answers = ((_I_RULE, f["rules"][i], "var(--ea-ink)"), (_I_STATS, f["votes"][i], "var(--ea-param-text)"),
                   (_I_NET, f["networks"][i], "var(--ea-param-text)"))
        for x, said, color in answers:
            if x == _I_RULE and key in f["differ"]:
                parts += [_rect(x - 19, y - 9, 38, 18, "none", "var(--ea-loss)", "2 2"),
                          _t(x, y + 4, w["dry"] if said == 0 else w["rain"], 10.5, 600, "var(--ea-loss-text)", "middle")]
            elif said == 1:
                parts.append(_t(x, y + 4, w["rain"], 10.5, 600, color, "middle"))
            else:
                parts.append(_t(x, y + 4, w["dry"], 10.5, 400, "var(--ea-ink-2)", "middle"))
    key = f["differ"][0]
    parts.append(_t(4, _iy(4) + 4, w["missed"].format(rain=RAIN[key], all=RAIN[key] + DRY[key]), 10, 400,
                    "var(--ea-loss-text)"))
    return _svg(_iy(4) + 12, w["alt"], parts)


# ======== what the learner's function makes ==============================================================================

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


def _number(x) -> bool:
    return isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, bool) and x == x and -1e9 < x < 1e9


def _bit(x):
    """1 or 0 from what a neuron gave back, also as True, False or a number from NumPy; None for anything else."""
    if isinstance(x, (bool, np.bool_, int, float, np.integer, np.floating)) and x in (0, 1):
        return int(x)
    return None


YOURS_TEXT = {
    "en": {
        "chance": {
            "title": "Your chances of rain",
            "intro": "Your `chance` on the four kinds of morning in the log: a bar for each chance, from 0 to 1, with a mark where the course's chance is.",
            "none": "Your `chance` does not give back a number for every kind of morning yet: the picture appears when it does.",
            "right": "Your chances are the course's. On {n} of the 4 kinds of morning, the chance of rain is above one half: the mornings with falling pressure. There, the statistical tribe says rain.",
            "off": "A purple bar is a chance that differs from the course's. Do you divide the rainy afternoons of each kind by all its mornings?",
            "half": "one half",
            "rain": "rain", "dry": "dry",
            "course": "the course's",
            "alt": "A bar for each of the four kinds of morning, as long as the chance of rain that your function gives, from 0 to 1, with a dashed line at one half and a mark at the course's chance. To the right, the chance as a number, and rain or dry.",
        },
        "network": {
            "title": "Your neuron",
            "intro": "Your `network` on the four kinds of morning, placed by the weighted sum `np.dot(w, x)` with `w = np.array([1, 2])`: above each morning what your neuron says, below it how many afternoons were rainy in the log.",
            "none": "Your `network` does not give back 1 or 0 for every kind of morning yet: the picture appears when it does.",
            "right": "Your neuron agrees with the log on all four kinds of morning: rain where most afternoons were rainy. The bias term puts the line between rain and dry: everything to the right of it is rain.",
            "off": "A purple mark is a kind of morning where your neuron differs from most afternoons in the log. Should the line of your bias term move to the left or to the right?",
            "sum": "weighted sum",
            "rain": "rain", "dry": "dry",
            "of": "{rain} of {all}",
            "line": "your b = {b}",
            "alt": "Four dots on a line, one for each kind of morning, at its weighted sum: 0 for clear with steady pressure, 1 for cloudy with steady pressure, 2 for clear with falling pressure, 3 for cloudy with falling pressure. Above each dot, rain or dry, as your neuron says; below it, how many afternoons were rainy in the log. A dashed line marks where your bias term puts the border between dry and rain.",
        },
    },
    "nl": {
        "chance": {
            "title": "Jouw kansen op regen",
            "intro": "Jouw `chance` op de vier soorten ochtend in het logboek: een balk voor elke kans, van 0 tot 1, met een streepje waar de kans van de course ligt.",
            "none": "Je `chance` geeft nog niet voor elke soort ochtend een getal terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je kansen zijn gelijk aan de kansen van de course. Bij {n} van de 4 soorten ochtend is de kans op regen groter dan de helft: de ochtenden met dalende luchtdruk. Daar zegt de statistische stroming regen.",
            "off": "Een paarse balk is een kans die verschilt van de kans van de course. Deel je bij elke soort de middagen met regen door alle ochtenden van deze soort?",
            "half": "de helft",
            "rain": "regen", "dry": "droog",
            "course": "de course",
            "alt": "Een balk voor elk van de vier soorten ochtend, zo lang als de kans op regen volgens je functie, van 0 tot 1, met een gestippelde lijn bij de helft en een streepje bij de kans van de course. Rechts de kans als getal, en regen of droog.",
        },
        "network": {
            "title": "Jouw neuron",
            "intro": "Jouw `network` op de vier soorten ochtend, geplaatst volgens de gewogen som `np.dot(w, x)` met `w = np.array([1, 2])`: boven elke ochtend wat je neuron zegt, eronder hoeveel middagen regen brachten in het logboek.",
            "none": "Je `network` geeft nog niet voor elke soort ochtend 1 of 0 terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je neuron klopt bij alle vier de soorten ochtend met het logboek: regen waar de meeste middagen regen brachten. De bias term legt de grens tussen regen en droog: alles rechts van de grens is regen.",
            "off": "Een paarse markering is een soort ochtend waar je neuron verschilt van de meeste middagen in het logboek. Moet de grens van je bias term naar links of naar rechts?",
            "sum": "gewogen som",
            "rain": "regen", "dry": "droog",
            "of": "{rain} van {all}",
            "line": "jouw b = {b}",
            "alt": "Vier stippen op een lijn, een voor elke soort ochtend, bij de gewogen som: 0 voor helder met stabiele luchtdruk, 1 voor bewolkt met stabiele luchtdruk, 2 voor helder met dalende luchtdruk, 3 voor bewolkt met dalende luchtdruk. Boven elke stip regen of droog, zoals je neuron zegt; eronder hoeveel middagen regen brachten in het logboek. Een gestippelde lijn geeft aan waar je bias term de grens tussen droog en regen legt.",
        },
    },
}

# the chance picture: a row for each kind of morning, 0 to 1 from left to right
_CX0, _CX1, _C_TOP, _C_ROW = 112, 262, 44, 26
_C_NUMBER, _C_SAID = 268, 328


def _cx(p: float) -> float:
    return _CX0 + min(max(p, 0), 1) * (_CX1 - _CX0)


def _cy(i: int) -> float:
    return _C_TOP + i * _C_ROW


def _shown(x: float, lang: str) -> str:
    """A chance as the picture writes it: two decimals, and only a rough size when it is far outside 0 to 1."""
    if x >= 10:
        return "≥ 10"
    if x <= -10:
        return "≤ −10"
    return _decimal(x, lang)


def chance_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["chance"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(dict(RAIN), dict(DRY), key) for key in KINDS])
    if type(got) is not list or not all(_number(v) for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = [chance(RAIN, DRY, key) for key in KINDS]
    bottom = _cy(3) + 14
    parts = [_line(_cx(0.5), _C_TOP - 16, _cx(0.5), bottom, "var(--ea-ink-3)", 1, "3 2"),
             _t(_cx(0.5), _C_TOP - 20, w["half"], 10, 400, "var(--ea-ink-2)", "middle"),
             _line(_CX0, _C_TOP - 16, _CX0, bottom, "var(--ea-line)", 1),
             _line(4, 12, 14, 12, "var(--ea-ink)", 1.6),
             _t(18, 16, w["course"], 10, 400, "var(--ea-ink-2)")]
    for p in (0, 0.5, 1):
        parts.append(_t(_cx(p), bottom + 13, _decimal(p, lang, 1) if p == 0.5 else str(p), 10, 400, "var(--ea-ink-2)",
                        "middle"))
    for i, key in enumerate(KINDS):
        y = _cy(i)
        sky, air = KIND_NAMES[lang][key]
        mine, theirs = float(got[i]), course[i]
        same = check.same_value(mine, theirs)
        parts += [_t(4, y + 4, f"{sky}, {air}", 11, 400, "var(--ea-ink)"),
                  _rect(_CX0, y - 5, _cx(mine) - _CX0, 10, "var(--ea-param)" if same else "var(--ea-loss)"),
                  _line(_cx(theirs), y - 9, _cx(theirs), y + 9, "var(--ea-ink)", 1.6),
                  _t(_C_NUMBER, y + 4, _shown(mine, lang), 10.5, 400,
                     "var(--ea-ink)" if same else "var(--ea-loss-text)")]
        rain = mine > 0.5
        right = rain == (theirs > 0.5)
        color = "var(--ea-loss-text)" if not right else "var(--ea-param-text)" if rain else "var(--ea-ink-2)"
        parts.append(_t(_C_SAID, y + 4, w["rain"] if rain else w["dry"], 10.5, 600 if rain else 400, color, "end"))
    svg = _svg(bottom + 20, w["alt"], parts)
    if all(check.same_value(float(a), b) for a, b in zip(got, course)):
        said = _note(w["right"].format(n=sum(1 for p in course if p > 0.5)))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# the neuron picture: the weighted sum from -0.5 to 3.5 from left to right
_NX0, _NX1, _N_AXIS = 40, 300, 84


def _nx(s: float) -> float:
    return _NX0 + (min(max(s, -0.5), 3.5) + 0.5) * (_NX1 - _NX0) / 4


def _bias_in(text_) -> object:
    """The number the learner gave `b` in `network`, when it is a plain number; None otherwise."""
    if not isinstance(text_, str):
        return None
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return None
    found = None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "network":
            for inner in node.body:
                if isinstance(inner, ast.Assign) and [getattr(t, "id", None) for t in inner.targets] == ["b"]:
                    try:
                        value = ast.literal_eval(inner.value)
                    except (ValueError, TypeError, SyntaxError, MemoryError, RecursionError):
                        return None
                    found = value if _number(value) else None
    return found


def network_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["network"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(list(key)) for key in KINDS])
    bits = [_bit(v) for v in got] if type(got) is list else []
    if len(bits) != len(KINDS) or None in bits:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    parts = [_line(_NX0, _N_AXIS, _NX1, _N_AXIS, "var(--ea-ink-3)", 1.2),
             _t(_NX1, _N_AXIS + 80, w["sum"], 10, 400, "var(--ea-ink-2)", "end")]
    b = _bias_in(seen.text)
    if b is not None and bits == [1 if s + b > 0 else 0 for s in f["sums"]]:
        label = w["line"].format(b=f"{b:g}")
        if -b < -0.5:     # the line lies left of every morning: all four are rain
            parts.append(_t(_NX0, 26, "← " + label, 10, 600, "var(--ea-param-text)", "start", "var(--ea-font-code)"))
        elif -b > 3.5:    # right of every morning: all four are dry
            parts.append(_t(_NX1, 26, label + " →", 10, 600, "var(--ea-param-text)", "end", "var(--ea-font-code)"))
        else:
            x = _nx(-b)
            anchor = "start" if x < 180 else "end"
            parts += [_line(x, 30, x, _N_AXIS - 27, "var(--ea-param)", 1.6, "4 3"),
                      _line(x, _N_AXIS - 8, x, _N_AXIS + 8, "var(--ea-param)", 1.6, "4 3"),
                      _t(x + (5 if anchor == "start" else -5), 26, label, 10, 600, "var(--ea-param-text)", anchor,
                         "var(--ea-font-code)")]
    for s in range(4):
        parts.append(_line(_nx(s), _N_AXIS - 3, _nx(s), _N_AXIS + 3, "var(--ea-ink-3)", 1))
    for i, key in enumerate(KINDS):
        s = f["sums"][i]
        x = _nx(s)
        sky, air = KIND_NAMES[lang][key]
        mine, want = bits[i], f["votes"][i]
        right = mine == want
        fill = "var(--ea-param)" if mine == 1 else "var(--ea-page)"
        stroke = "var(--ea-loss)" if not right else "var(--ea-param)" if mine == 1 else "var(--ea-ink-2)"
        color = "var(--ea-loss-text)" if not right else "var(--ea-param-text)" if mine == 1 else "var(--ea-ink-2)"
        parts += [_dot(x, _N_AXIS, 5, fill, stroke, 1.6),
                  _t(x, _N_AXIS - 14, w["rain"] if mine == 1 else w["dry"], 10.5, 600 if mine == 1 else 400, color,
                     "middle"),
                  _t(x, _N_AXIS + 34, sky, 10, 400, "var(--ea-ink)", "middle"),
                  _t(x, _N_AXIS + 47, air, 10, 400, "var(--ea-ink)", "middle"),
                  _t(x, _N_AXIS + 62, w["of"].format(rain=RAIN[key], all=RAIN[key] + DRY[key]), 10, 400,
                     "var(--ea-ink-2)", "middle"),
                  _t(x, _N_AXIS + 20, str(s), 10, 400, "var(--ea-ink-2)", "middle")]
        if not right:
            parts.append(_dot(x, _N_AXIS, 9, "none", "var(--ea-loss)", 1.2, "2 2"))
    svg = _svg(_N_AXIS + 86, w["alt"], parts)
    if bits == f["votes"]:
        said = _note(w["right"])
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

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

# the log the check shows first: two kinds of morning
SHOWN_RAIN = {(0, 1): 7, (1, 1): 9}
SHOWN_DRY = {(0, 1): 3, (1, 1): 1}

# exercise 1: chance
_C_HEAD = ("def chance(rain, dry, key):\n"
           "    days = rain[key] + dry[key]\n")


def _c(fill: str) -> str:
    return _C_HEAD + f"    return {fill}\n"


_C_START = _c("...")
_C = _c("rain[key] / days")
_C_DRY = _c("dry[key] / days")
_C_ODDS = _c("rain[key] / dry[key]")
_C_FLIPPED = _c("days / rain[key]")

# exercise 2: network
_N_HEAD = ("import numpy as np\n"
           "\n"
           "\n"
           "def network(x):\n"
           "    w = np.array([1, 2])\n")
_N_TAIL = ("    z = np.dot(w, x) + b\n"
           "    if z > 0:\n"
           "        return 1\n"
           "    return 0\n")


def _n(fill: str) -> str:
    return _N_HEAD + f"    b = {fill}\n" + _N_TAIL


_N_START = _n("...")
_N = _n("-1.5")
_N_RULE = _n("-2.5")
_N_CLOUDY = _n("-0.5")
_N_ALWAYS = _n("1.5")

EXERCISES = {
    "chance": FunctionBox(
        name="chance",
        function="chance",
        start=_C_START,
        solution=_C,
        visible=[(dict(SHOWN_RAIN), dict(SHOWN_DRY), (0, 1))],
        hidden=[(dict(SHOWN_RAIN), dict(SHOWN_DRY), (1, 1)),
                ({"a": 3}, {"a": 1}, "a"),
                ({"b": 0}, {"b": 4}, "b"),
                ({"c": 5}, {"c": 0}, "c"),
                (dict(RAIN), dict(DRY), (0, 0)),
                (dict(RAIN), dict(DRY), (1, 0))],
        first=[_DOTS],
        picture=chance_picture,
        mistakes=[
            Mistake("dry", wrong=_C_DRY,
                    en="`{call}` gives {got}, and it should give {want}: that is the chance of a dry afternoon. Which of the two dictionaries counts the rainy afternoons?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de kans op een droge middag. Welke van de twee dictionaries telt de middagen met regen?"),
            Mistake("odds", wrong=_C_ODDS,
                    en="`{call}` gives {got}, and it should give {want}: you divide the rainy afternoons by the dry ones, not by all mornings of this kind. Which name holds all of them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt de middagen met regen door de droge middagen, niet door alle ochtenden van deze soort. Welke naam bevat alle ochtenden?"),
            Mistake("flipped", wrong=_C_FLIPPED,
                    en="`{call}` gives {got}, and it should give {want}: your fraction is upside down, so it comes out above 1, and a chance is never above 1. Which number goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je breuk staat ondersteboven. De uitkomst is groter dan 1, en een kans is nooit groter dan 1. Welk getal hoort boven de streep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the chance of rain: the rainy afternoons of the kind `key`, divided by all its mornings.",
                      "nl": "Vervang de `...` door de kans op regen: de middagen met regen van de soort `key`, gedeeld door alle ochtenden van deze soort."},
            "arguments": {"en": "The check calls `{call}`, with two dictionaries and a kind of morning, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rain, dry, key)`?",
                          "nl": "De check roept `{call}` aan, met twee dictionaries en een soort ochtend, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rain, dry, key)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you divide the rainy afternoons of this kind by all its mornings?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Deel je de middagen met regen van deze soort door alle ochtenden van deze soort?"},
            "almost": {"en": "Right for the case the check shows first. But `{call}` gives {got}, and it should give {want}. Do you use the numbers of `key` itself, so that it works for every kind of morning?",
                       "nl": "Goed voor het geval dat de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruik je de getallen van `key` zelf, zodat het werkt voor elke soort ochtend?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: on which kinds of morning is the chance of rain above one half?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke soorten ochtend is de kans op regen groter dan de helft?"},
        },
    ),
    "network": FunctionBox(
        name="network",
        function="network",
        start=_N_START,
        solution=_N,
        visible=[([0, 1],), ([1, 0],)],
        hidden=[([0, 0],), ([1, 1],), ((0, 1),), ((1, 0),)],
        first=[_DOTS],
        picture=network_picture,
        mistakes=[
            Mistake("rule", wrong=_N_RULE,
                    en="`{call}` gives {got}, and it should give {want}: your neuron says rain only on cloudy mornings with falling pressure, like the rule a person wrote. Should `b` be larger or smaller, so that a clear morning with falling pressure comes out above 0?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neuron zegt alleen regen op bewolkte ochtenden met dalende luchtdruk, net als de regel die iemand opschreef. Moet `b` groter of kleiner, zodat een heldere ochtend met dalende luchtdruk boven 0 uitkomt?"),
            Mistake("cloudy", wrong=_N_CLOUDY,
                    en="`{call}` gives {got}, and it should give {want}: your neuron says rain on a cloudy morning with steady pressure as well, where most afternoons were dry. Should `b` be larger or smaller?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neuron zegt ook regen op een bewolkte ochtend met stabiele luchtdruk, waar de meeste middagen droog bleven. Moet `b` groter of kleiner?"),
            Mistake("always", wrong=_N_ALWAYS,
                    en="`{call}` gives {got}, and it should give {want}: with a bias term above 0, your neuron says rain on every morning, even a clear one with steady pressure. Is the sign of your `b` right?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met een bias term boven 0 zegt je neuron op elke ochtend regen, zelfs op een heldere ochtend met stabiele luchtdruk. Klopt het teken van je `b`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a number for the bias term `b`: one that puts the weighted sum plus `b` above 0 only on the mornings with falling pressure.",
                      "nl": "Vervang de `...` door een getal voor de bias term `b`: een getal dat de gewogen som plus `b` alleen boven 0 brengt op de ochtenden met dalende luchtdruk."},
            "arguments": {"en": "The check calls `{call}`, with one morning, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(x)`?",
                          "nl": "De check roept `{call}` aan, met één ochtend, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Work out `np.dot(w, x) + b` for this morning: is it above 0 only when the pressure is falling?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Reken `np.dot(w, x) + b` uit voor deze ochtend: komt het alleen boven 0 als de luchtdruk daalt?"},
            "almost": {"en": "Right for the two mornings the check shows first. But `{call}` gives {got}, and it should give {want}. Does your neuron still compute `np.dot(w, x) + b` with the weights `w`?",
                       "nl": "Goed voor de twee ochtenden die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Rekent je neuron nog `np.dot(w, x) + b` uit, met de weights `w`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does every way through it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt elke weg door je functie nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where does your bias term put the line between rain and dry?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar legt je bias term de grens tussen regen en droog?"},
        },
    ),
}

# The lesson is done when these are correct. "neat" is the choice question at the end.
REQUIRED = ["chance", "network", "neat"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("chance", _C_START, "empty", None),
    ("chance", "", "empty", None),
    ("chance", _C, "correct", None),
    ("chance", _c("rain[key] / (rain[key] + dry[key])"), "correct", None),
    ("chance", _c("1 - dry[key] / days"), "correct", None),
    ("chance", _C_DRY, "wrong", "dry"),
    ("chance", _C_ODDS, "wrong", "odds"),
    ("chance", _C_FLIPPED, "wrong", "flipped"),
    ("chance", _c("days"), "wrong", None),
    ("chance", _c("rain[key] / 10"), "almost", None),
    ("chance", _c("rain[keys] / days"), "error", None),
    ("chance", _C.replace("def chance(rain, dry, key):", "def chance(rain, dry):"), "error", "arguments"),
    ("chance", _C.replace("    return rain[key] / days\n", "    if days > 99:\n        return rain[key] / days\n"), "wrong",
     "unreached"),
    ("chance", _C.replace("    return rain[key] / days\n", "    x = rain[key] / days\n"), "wrong", "no-return"),
    ("chance", _C.replace("    return rain[key] / days\n", "    print(rain[key] / days)\n"), "wrong", "prints"),
    ("chance", _C.replace("    return rain[key] / days\n", "    extra = ...\n    return rain[key] / days\n"), "wrong",
     "dots-left"),
    ("chance", "x = 1\n", "wrong", "no-function"),
    ("network", _N_START, "empty", None),
    ("network", "", "empty", None),
    ("network", _N, "correct", None),
    ("network", _n("-1.2"), "correct", None),
    ("network", _n("-1"), "correct", None),
    ("network", _n("-0.5").replace("np.array([1, 2])", "np.array([0, 1])"), "correct", None),
    ("network", _N_RULE, "wrong", "rule"),
    ("network", _n("-2"), "wrong", "rule"),
    ("network", _N_CLOUDY, "wrong", "cloudy"),
    ("network", _N_ALWAYS, "wrong", "always"),
    ("network", _n("-5"), "wrong", None),
    ("network", _N.replace("np.dot(w, x) + b", "2 * x[1] - 2 * x[0] + b"), "almost", None),
    ("network", _N.replace("np.dot(w, x)", "np.dott(w, x)"), "error", None),
    ("network", _N.replace("def network(x):", "def network(x, w):"), "error", "arguments"),
    ("network", _N.replace("    return 0\n", "    if z > 99:\n        return 0\n"), "wrong", "unreached"),
    ("network", _N.replace("        return 1\n    return 0\n", "        out = 1\n    out = 0\n"), "wrong", "no-return"),
    ("network", _N.replace("        return 1\n    return 0\n", "        print(1)\n    print(0)\n"), "wrong", "prints"),
    ("network", _N.replace("    return 0\n", "    extra = ...\n    return 0\n"), "wrong", "dots-left"),
    ("network", "x = 1\n", "wrong", "no-function"),
]
