# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson prob-bayes-network: five yes-no variables in one picture. Rain and the sprinkler can make the
grass wet; rain also makes the street wet and puts drops on the window. A table per node gives the probability of yes
for every combination of its parents, ten numbers in all, where a table of all 32 situations needs 31. count, joint and
ask, the functions the learner writes, and their pictures.

The probabilities are the course's own, chosen so the numbers stay readable: rain on 1 morning in 5, the sprinkler on
3 mornings in 10, independent of the rain. The code and the pictures are the course's own."""
import ast
import contextlib
import copy
import html
import io
import itertools
import math
from types import MappingProxyType

from everything_ai import check, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the network -------------------------------------------------------------------------------------------------------

NAMES = ("rain", "sprinkler", "grass", "street", "drops")
PARENTS = {"rain": [], "sprinkler": [], "grass": ["rain", "sprinkler"], "street": ["rain"], "drops": ["rain"]}
RAIN = 0.2                     # P(rain)
SPRINKLER = 0.3                # P(sprinkler on)
GRASS = {(True, True): 0.99,   # P(wet grass | rain, sprinkler), for every combination of rain and sprinkler
         (True, False): 0.9,
         (False, True): 0.8,
         (False, False): 0.05}
STREET = {True: 0.9, False: 0.1}   # P(wet street | rain)
DROPS = {True: 0.8, False: 0.02}   # P(drops on the window | rain)


def chance(p_yes, value):
    """The probability of `value` (True or False) when the probability of True is p_yes."""
    return p_yes if value else 1 - p_yes


def count(parents):
    """The course's solution of exercise 1: the numbers the tables of a network need, one per combination of the
    parents of each node."""
    total = 0
    for node in parents:
        total = total + 2 ** len(parents[node])   # the numbers in the table of node
    return total


def joint(rain, sprinkler, grass, street, drops):
    """The course's solution of exercise 2: the probability of one whole situation, one number from each table."""
    p = chance(RAIN, rain) * chance(SPRINKLER, sprinkler)
    p = p * chance(GRASS[(rain, sprinkler)], grass)   # grass, given rain and sprinkler
    p = p * chance(STREET[rain], street)              # the street, given rain
    p = p * chance(DROPS[rain], drops)                # the drops, given rain
    return p


SITUATIONS = [dict(zip(NAMES, values)) for values in itertools.product([True, False], repeat=5)]   # all 32


def prob(situation):
    """The probability of a situation, given as a dict from the names to True or False."""
    return joint(*(situation[name] for name in NAMES))


def fits(situation, evidence):
    """True when the situation agrees with everything in evidence, a dict from some of the names to True or False."""
    for name in evidence:
        if situation[name] != evidence[name]:
            return False
    return True


def ask(name, evidence):
    """The course's solution of exercise 3: the probability that `name` is True, given the evidence."""
    top = 0
    bottom = 0
    for situation in SITUATIONS:
        if fits(situation, evidence):
            bottom = bottom + prob(situation)   # every situation that fits the evidence
            if situation[name]:
                top = top + prob(situation)     # and the ones where name is True
    return top / bottom


def beliefs(evidence: dict, ask_fn=ask) -> dict:
    """The probability of yes of every node, given the evidence."""
    return {name: ask_fn(name, evidence) for name in NAMES}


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


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number for the text: a decimal comma in Dutch, and a real minus sign."""
    out = f"{x + 0.0:.{digits}f}".replace("-", "−")
    out = out[1:] if out.startswith("−") and set(out[1:]) <= set("0.") else out   # no "−0.0"
    return out.replace(".", ",") if lang == "nl" else out


def percent(p: float, lang: str) -> str:
    return number(100 * p, lang) + " %"


WORDS = {
    "en": {"rain": "rain", "sprinkler": "sprinkler", "grass": "wet grass", "street": "wet street", "drops": "drops",
           "yes": "seen: yes", "no": "seen: no", "one": "1 number", "more": "{n} numbers"},
    "nl": {"rain": "regen", "sprinkler": "sproeier", "grass": "nat gras", "street": "natte straat", "drops": "druppels",
           "yes": "gezien: ja", "no": "gezien: nee", "one": "1 getal", "more": "{n} getallen"},
}

W, H = 330, 206          # the picture of the network
BOX_W, BOX_H = 104, 46   # one node
AT = {"rain": (58, 8), "sprinkler": (226, 8), "drops": (0, 152), "street": (113, 152), "grass": (226, 152)}


def _center(name: str, side: str) -> tuple:
    x, y = AT[name]
    return (x + BOX_W / 2, y + BOX_H if side == "bottom" else y)


def _arrow(a: str, b: str) -> str:
    (x1, y1), (x2, y2) = _center(a, "bottom"), _center(b, "top")
    d = max(math.hypot(x2 - x1, y2 - y1), 1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    ex, ey = x2 - ux * 2, y2 - uy * 2
    head = (f"M{ex - 8 * ux - 4.5 * uy:.1f} {ey - 8 * uy + 4.5 * ux:.1f} L{ex:.1f} {ey:.1f} "
            f"L{ex - 8 * ux + 4.5 * uy:.1f} {ey - 8 * uy - 4.5 * ux:.1f}")
    return (f'<path d="M{x1:.1f} {y1:.1f} L{ex:.1f} {ey:.1f} {head}" style="fill:none;stroke:var(--ea-ink-3);'
            f'stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round"/>')


def network_svg(lang: str, inside: dict, alt: str) -> str:
    """The network: a box per node with its name and what `inside` gives it, an arrow from every parent. `inside` maps
    a name to ("bar", p) for a belief in blue, ("seen", True or False) for evidence, filled gray, or ("table", n) for
    the n numbers of its table, in orange."""
    w = WORDS[lang]
    parts = [_arrow(parent, node) for node in NAMES for parent in PARENTS[node]]
    for name in NAMES:
        x, y = AT[name]
        kind, value = inside.get(name, ("table", 2 ** len(PARENTS[name])))
        fill = "color-mix(in srgb, var(--ea-data) 22%, var(--ea-page))" if kind == "seen" else "var(--ea-page)"
        parts.append(f'<rect x="{x + 0.75}" y="{y + 0.75}" width="{BOX_W - 1.5}" height="{BOX_H - 1.5}" rx="6" '
                     f'style="fill:{fill};stroke:var(--ea-ink);stroke-width:1.5"/>')
        parts.append(f'<text x="{x + BOX_W / 2}" y="{y + 17}" style="font-size:12.5px;font-weight:600;fill:var(--ea-ink);'
                     f'text-anchor:middle">{html.escape(w[name])}</text>')
        if kind == "bar":
            p = min(max(value, 0.0), 1.0)
            parts.append(f'<rect x="{x + 8}" y="{y + 26}" width="42" height="10" rx="2" style="fill:var(--ea-inset);'
                         f'stroke:var(--ea-line);stroke-width:1"/>'
                         f'<rect x="{x + 8}" y="{y + 26}" width="{42 * p:.1f}" height="10" rx="2" style="fill:var(--ea-pred)"/>'
                         f'<text x="{x + BOX_W - 7}" y="{y + 35}" style="font-size:12px;fill:var(--ea-ink);'
                         f'text-anchor:end;font-variant-numeric:tabular-nums">{html.escape(percent(value, lang))}</text>')
        elif kind == "seen":
            parts.append(f'<text x="{x + BOX_W / 2}" y="{y + 35}" style="font-size:12px;fill:var(--ea-ink-2);'
                         f'text-anchor:middle">{html.escape(w["yes" if value else "no"])}</text>')
        else:
            words = w["one"] if value == 1 else w["more"].format(n=value)
            parts.append(f'<text x="{x + BOX_W / 2}" y="{y + 35}" style="font-size:12px;font-weight:600;'
                         f'fill:var(--ea-param);text-anchor:middle">{html.escape(words)}</text>')
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(alt)}" style="width:100%;max-width:{W}px;'
            f'height:auto;font-family:var(--ea-font-ui)">{"".join(parts)}</svg>')


IDEA_TEXT = {
    "en": {"title": "Five yes-no variables, ten numbers",
           "alt": "A network of five boxes. Rain and sprinkler at the top; drops, wet street and wet grass below. Arrows go from rain to drops, wet street and wet grass, and from sprinkler to wet grass. Each box says how many numbers its table holds: 1 for rain, 1 for sprinkler, 4 for wet grass, 2 for wet street and 2 for drops.",
           "note": "An arrow points from a cause to what it affects. Orange: the numbers in the table of each node, one for every combination of its parents; 10 in all, where a table of all 32 situations needs 31."},
    "nl": {"title": "Vijf ja-neevariabelen, tien getallen",
           "alt": "Een netwerk van vijf vakken. Regen en sproeier bovenaan; druppels, natte straat en nat gras eronder. Pijlen gaan van regen naar druppels, natte straat en nat gras, en van sproeier naar nat gras. Elk vak zegt hoeveel getallen de tabel bevat: 1 voor regen, 1 voor sproeier, 4 voor nat gras, 2 voor natte straat en 2 voor druppels.",
           "note": "Een pijl wijst van een oorzaak naar wat de oorzaak beïnvloedt. Oranje: de getallen in de tabel van elke node, één voor elke combinatie van de ouders; 10 in totaal, en een tabel van alle 32 situaties heeft er 31 nodig."},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    return yours.figure(t["title"], network_svg(lang, {}, t["alt"]) + _note(t["note"]), alt=t["title"])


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


# --- the pictures under the checks -------------------------------------------------------------------------------------

# exercise 1: the networks of the hidden cases, with the size of a table of all their situations
NETWORKS = {
    "course": PARENTS,
    "chain": {"a": [], "b": ["a"], "c": ["b"]},
    "three": {"a": [], "b": [], "c": [], "d": ["a", "b", "c"]},
    "full": {"a": [], "b": ["a"], "c": ["a", "b"], "d": ["a", "b", "c"], "e": ["a", "b", "c", "d"]},
}
NETWORK_WORDS = {
    "en": {"course": "rain network", "chain": "chain of 3", "three": "3 parents, 1 child", "full": "every earlier node"},
    "nl": {"course": "regennetwerk", "chain": "keten van 3", "three": "3 ouders, 1 kind", "full": "elke eerdere node"},
}

PICTURE_TEXT = {
    "en": {
        "count": {"title": "Your count for four networks",
                  "alt": "Four pairs of bars: orange, the numbers your count gives for a network; gray, the numbers a table of all its situations needs.",
                  "head": "Orange: what your `count` gives. Gray: a table of all situations, 2 to the power of the number of nodes, minus 1.",
                  "say": "Your count gives {a} for the rain network, where a table of all 32 situations needs 31.",
                  "none": "Your `count` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
        "joint": {"title": "Your joint for all 32 situations",
                  "alt": "32 blue bars, one per situation, from the most probable to the least probable, as your joint gives them.",
                  "head": "Blue: what your `joint` gives for each of the 32 situations, from the most probable to the least probable.",
                  "say": "Your joint gives a dry morning without anything {a}, the most probable situation. Your 32 numbers add up to {b}.",
                  "sum_off": "A probability for every situation should add up to 1 over all 32 situations.",
                  "none": "Your `joint` stops with an error, takes too long or gives no numbers: there is nothing to draw yet."},
        "ask": {"title": "Your ask, when the grass is wet",
                "alt": "The network of five boxes with wet grass seen, and a blue bar in every other box: the probability of yes that your ask gives.",
                "head": "Gray: what is seen, wet grass. Blue: what your `ask` gives for every other node.",
                "say": "With wet grass, your ask gives rain {a} and sprinkler {b}.",
                "none": "Your `ask` stops with an error, takes too long or gives no probabilities: there is nothing to draw yet."},
    },
    "nl": {
        "count": {"title": "Je count voor vier netwerken",
                  "alt": "Vier paren balken: oranje, wat je count geeft voor een netwerk; grijs, de getallen voor een tabel van alle situaties van het netwerk.",
                  "head": "Oranje: wat je `count` geeft. Grijs: een tabel van alle situaties, 2 tot de macht het aantal nodes, min 1.",
                  "say": "Je count geeft {a} voor het regennetwerk, en een tabel van alle 32 situaties heeft er 31 nodig.",
                  "none": "Je `count` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
        "joint": {"title": "Je joint voor alle 32 situaties",
                  "alt": "32 blauwe balken, één per situatie, van de meest waarschijnlijke naar de minst waarschijnlijke, zoals je joint de kansen geeft.",
                  "head": "Blauw: wat je `joint` geeft voor elk van de 32 situaties, van de meest waarschijnlijke naar de minst waarschijnlijke.",
                  "say": "Je joint geeft een droge ochtend zonder iets {a}, de meest waarschijnlijke situatie. Je 32 getallen tellen op tot {b}.",
                  "sum_off": "Een kans voor elke situatie hoort over alle 32 situaties op te tellen tot 1.",
                  "none": "Je `joint` stopt met een fout, duurt te lang of geeft geen getallen: er valt nog niets te tekenen."},
        "ask": {"title": "Je ask, als het gras nat is",
                "alt": "Het netwerk van vijf vakken met nat gras gezien, en een blauwe balk in elk ander vak: de kans op ja volgens je ask.",
                "head": "Grijs: wat gezien is, nat gras. Blauw: wat je `ask` geeft voor elke andere node.",
                "say": "Met nat gras geeft je ask regen {a} en sproeier {b}.",
                "none": "Je `ask` stopt met een fout, duurt te lang of geeft geen kansen: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def _bars_svg(rows: list, alt: str) -> str:
    """Pairs of horizontal bars: a label, the learner's number in orange and the full table in gray."""
    top = max(max(a, b) for _, a, b in rows) or 1
    parts, y = [], 4
    for label, mine, full in rows:
        parts.append(f'<text x="0" y="{y + 12}" style="font-size:12px;fill:var(--ea-ink)">{html.escape(label)}</text>')
        for k, (v, style, value) in enumerate(((mine, "fill:var(--ea-param)", mine),
                                               (full, "fill:color-mix(in srgb, var(--ea-data) 45%, var(--ea-page))", full))):
            yy = y + 18 + k * 13
            width = 230 * min(max(v, 0), top) / top
            parts.append(f'<rect x="0" y="{yy}" width="{width:.1f}" height="10" rx="2" style="{style}"/>'
                         f'<text x="{width + 5:.1f}" y="{yy + 9}" style="font-size:11.5px;fill:var(--ea-ink-2);'
                         f'font-variant-numeric:tabular-nums">{html.escape(_short(value))}</text>')
        y += 50
    return (f'<svg viewBox="0 0 330 {y}" role="img" aria-label="{html.escape(alt)}" style="width:100%;max-width:330px;'
            f'height:auto;font-family:var(--ea-font-ui)">{"".join(parts)}</svg>')


def _short(v) -> str:
    v = float(v)
    return str(int(v)) if v == int(v) and abs(v) < 1e9 else f"{v:.3g}"


def count_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["count"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(copy.deepcopy(net))) for net in NETWORKS.values()])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    rows = [(NETWORK_WORDS[lang][key], v, 2 ** len(net) - 1) for (key, net), v in zip(NETWORKS.items(), got)]
    say = w["say"].format(a=_short(got[0]).replace(".", "," if lang == "nl" else "."))
    return yours.figure(w["title"], head + _bars_svg(rows, w["alt"]) + _note(say), alt=w["title"])


def joint_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["joint"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn(*(s[n] for n in NAMES))) for s in SITUATIONS])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    ps = sorted(got, reverse=True)
    top = max(max(ps), 1e-9)
    bar, gap, height = 8, 2, 120
    parts = [f'<line x1="0" y1="{height + 0.5}" x2="{32 * (bar + gap)}" y2="{height + 0.5}" style="stroke:var(--ea-axis);stroke-width:1"/>']
    for k, p in enumerate(ps):
        h = height * min(max(p, 0.0), top) / top
        parts.append(f'<rect x="{k * (bar + gap)}" y="{height - h:.1f}" width="{bar}" height="{h:.1f}" style="fill:var(--ea-pred)"/>')
    svg = (f'<svg viewBox="0 0 330 {height + 4}" role="img" aria-label="{html.escape(w["alt"])}" style="width:100%;'
           f'max-width:330px;height:auto">{"".join(parts)}</svg>')
    total = sum(got)
    a, b = number(got[SITUATIONS.index(dict.fromkeys(NAMES, False))], lang, 4), number(total, lang, 3)
    body = head + svg + _note(w["say"].format(a=a, b=b))
    if abs(total - 1) > 1e-6:
        body += _note(w["sum_off"], _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


def ask_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["ask"]
    fn = _fn(seen)
    head = _note(w["head"])
    if fn is None:
        return _none(w, head)
    evidence = {"grass": True}
    others = [n for n in NAMES if n not in evidence]
    got = _call(lambda: [_finite(fn(n, dict(evidence))) for n in others])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    inside = {n: ("bar", p) for n, p in zip(others, got)} | {n: ("seen", v) for n, v in evidence.items()}
    say = w["say"].format(a=percent(got[0], lang), b=percent(got[1], lang))
    return yours.figure(w["title"], head + network_svg(lang, inside, w["alt"]) + _note(say), alt=w["title"])


# --- the block where the learner sets what is seen ---------------------------------------------------------------------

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


CHOICES = {"en": {"unknown": None, "yes": True, "no": False}, "nl": {"onbekend": None, "ja": True, "nee": False}}
UNKNOWN = {"en": "unknown", "nl": "onbekend"}


def _evidence(values) -> dict:
    """What is seen: the names whose value is True or False; anything else counts as unknown."""
    if not isinstance(values, dict):
        return {}
    return {n: values[n] for n in NAMES if n in values and isinstance(values[n], bool)}


EXPLORE_TEXT = {
    "en": {"title": "What you believe, given what you see",
           "alt": "The network of five boxes. Gray boxes are seen, with yes or no; the other boxes have a blue bar with the probability of yes, given what is seen.",
           "head": "Gray: what you set as seen. Blue: the probability of yes of every other node, given what is seen.",
           "nothing": "Nothing seen yet: these are the probabilities before you look.",
           "course": "Worked out with the course's ask; once your `ask` passes its check, the picture uses yours.",
           "yours": "Worked out with your `ask`."},
    "nl": {"title": "Wat je gelooft, gegeven wat je ziet",
           "alt": "Het netwerk van vijf vakken. Grijze vakken zijn gezien, met ja of nee; de andere vakken hebben een blauwe balk met de kans op ja, gegeven wat gezien is.",
           "head": "Grijs: wat je als gezien instelt. Blauw: de kans op ja van elke andere node, gegeven wat gezien is.",
           "nothing": "Nog niets gezien: dit zijn de kansen voordat je kijkt.",
           "course": "Uitgerekend met de ask van de course. Komt je eigen `ask` door de check, dan gebruikt de afbeelding je eigen functie.",
           "yours": "Uitgerekend met je `ask`."},
}


def explore_html(values, lang: str, ask_fn=None) -> str:
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    evidence = _evidence(values)
    others = [n for n in NAMES if n not in evidence]
    got, mine = None, False
    if ask_fn is not None:
        got = _call(lambda: [_finite(ask_fn(n, dict(evidence))) for n in others])
        mine = isinstance(got, list) and None not in got
    if not mine:
        got = [ask(n, evidence) for n in others]
    inside = {n: ("bar", p) for n, p in zip(others, got)} | {n: ("seen", v) for n, v in evidence.items()}
    body = _note(w["head"]) + network_svg(lang, inside, w["alt"])
    if not evidence:
        body += _note(w["nothing"])
    body += _note(w["yours"] if mine else w["course"])
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["count", "joint", "ask", "explain", "screen"]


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

# The learner's code gets its own copies of the course's network, read-only where it can be, so code that changes what
# it gets cannot change the course's own answers.
_NET_NAMES = {"PARENTS": copy.deepcopy(PARENTS)}
_TABLE_NAMES = {"chance": chance, "RAIN": RAIN, "SPRINKLER": SPRINKLER, "GRASS": MappingProxyType(dict(GRASS)),
                "STREET": MappingProxyType(dict(STREET)), "DROPS": MappingProxyType(dict(DROPS))}
_ASK_NAMES = {"SITUATIONS": tuple(MappingProxyType(dict(s)) for s in SITUATIONS), "fits": fits, "prob": prob}

# exercise 1: the rain network, then a chain, three parents of one child, every earlier node a parent, one node, none
COUNT_CASES = [(_Val("PARENTS", PARENTS),), (NETWORKS["chain"],), (NETWORKS["three"],), (NETWORKS["full"],),
               ({"a": []},), ({},)]
_K_START = ("def count(parents):\n"
            "    total = 0\n"
            "    for node in parents:\n"
            "        total = total + ...   # one number per combination of the parents of node\n"
            "    return total\n")
_K = _K_START.replace("total + ...", "total + 2 ** len(parents[node])")
_K_PARENTS = _K.replace("2 ** len(parents[node])", "len(parents[node])")
_K_DOUBLE = _K.replace("2 ** len(parents[node])", "2 * len(parents[node])")
_K_PLUS = _K.replace("2 ** len(parents[node])", "len(parents[node]) + 1")
_K_NODES = _K.replace("2 ** len(parents[node])", "2 ** len(parents)")
_K_FIXED = _K.replace("    return total\n", "    return 10\n")

# exercise 2: this morning (rain, no sprinkler, all wet, drops), then a dry morning, everything yes, the sprinkler only,
# rain on a dry street, and the least likely of the six
JOINT_CASES = [(True, False, True, True, True), (False, False, False, False, False), (True, True, True, True, True),
               (False, True, True, False, False), (True, False, False, False, True), (False, False, True, True, True)]
_J_START = ("def joint(rain, sprinkler, grass, street, drops):\n"
            "    p = chance(RAIN, rain) * chance(SPRINKLER, sprinkler)\n"
            "    p = p * ...   # grass, given rain and sprinkler\n"
            "    p = p * ...   # the street, given rain\n"
            "    p = p * ...   # the drops, given rain\n"
            "    return p\n")
_J = (_J_START.replace("p * ...   # grass", "p * chance(GRASS[(rain, sprinkler)], grass)   # grass")
      .replace("p * ...   # the street", "p * chance(STREET[rain], street)   # the street")
      .replace("p * ...   # the drops", "p * chance(DROPS[rain], drops)   # the drops"))
_J_YES = (_J.replace("chance(GRASS[(rain, sprinkler)], grass)", "GRASS[(rain, sprinkler)]")
          .replace("chance(STREET[rain], street)", "STREET[rain]").replace("chance(DROPS[rain], drops)", "DROPS[rain]"))
_J_SWAP = _J.replace("GRASS[(rain, sprinkler)]", "GRASS[(sprinkler, rain)]")
_J_FIXED = _J.replace("STREET[rain]", "STREET[True]").replace("DROPS[rain]", "DROPS[True]")
_J_SUM = (_J.replace("p = p * chance(GRASS", "p = p + chance(GRASS").replace("p = p * chance(STREET", "p = p + chance(STREET")
          .replace("p = p * chance(DROPS", "p = p + chance(DROPS"))

# exercise 3: rain given wet grass, then with the sprinkler on as well, nothing seen, the street given drops, the
# sprinkler given wet grass without drops, and the drops given a wet street
ASK_CASES = [("rain", {"grass": True}), ("rain", {"grass": True, "sprinkler": True}), ("rain", {}),
             ("street", {"drops": True}), ("sprinkler", {"grass": True, "drops": False}), ("drops", {"street": True})]
_A_START = ("def ask(name, evidence):\n"
            "    top = 0\n"
            "    bottom = 0\n"
            "    for situation in SITUATIONS:\n"
            "        if fits(situation, evidence):\n"
            "            bottom = bottom + ...   # every situation that fits the evidence\n"
            "            if situation[name]:\n"
            "                top = top + ...     # and the ones where name is True\n"
            "    return top / bottom\n")
_A = (_A_START.replace("bottom + ...   #", "bottom + prob(situation)   #")
      .replace("top + ...     #", "top + prob(situation)     #"))
_A_COUNT = _A.replace("bottom + prob(situation)", "bottom + 1").replace("top + prob(situation)", "top + 1")
_A_NO_DIVIDE = _A.replace("return top / bottom", "return top")
_A_UPSIDE = _A.replace("return top / bottom", "return bottom / top")
_A_FIXED = _A.replace("return top / bottom", "return top / 0.4054")

EXERCISES = {
    "count": FunctionBox(
        name="count",
        picture=count_picture,
        function="count",
        names=_NET_NAMES,
        start=_K_START,
        solution=_K,
        show=_show,
        visible=COUNT_CASES[:1],
        hidden=COUNT_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("parents", wrong=_K_PARENTS,
                    en="`{call}` gives {got}, and it should give {want}: that counts the parents, not the combinations of their values. With two yes-no parents, how many combinations are there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de ouders, en niet de combinaties van de waarden van de ouders. Hoeveel combinaties hebben twee ja-neeouders?"),
            Mistake("double", wrong=_K_DOUBLE,
                    en="`{call}` gives {got}, and it should give {want}: two parents give 2 × 2 = 4 combinations, three parents 2 × 2 × 2 = 8. Which operator multiplies 2 by itself?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: twee ouders geven 2 × 2 = 4 combinaties, drie ouders 2 × 2 × 2 = 8. Welke operator vermenigvuldigt 2 met zichzelf?"),
            Mistake("plus-one", wrong=_K_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: a node with two parents gets 3 from your code, and its table has 4 rows, one per combination. How does the number of combinations grow with every extra parent?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een node met twee ouders krijgt 3 van je code, en de tabel heeft 4 rijen, één per combinatie. Hoe groeit het aantal combinaties met elke extra ouder?"),
            Mistake("nodes", wrong=_K_NODES,
                    en="`{call}` gives {got}, and it should give {want}: `len(parents)` is the number of nodes in the network, not the number of parents of `node`. Which list holds the parents of `node`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(parents)` is het aantal nodes in het netwerk, en niet het aantal ouders van `node`. Welke lijst bevat de ouders van `node`?"),
            Mistake("fixed", wrong=_K_FIXED, state="almost",
                    en="Right for the rain network. But `{call}` gives {got}, and it should give {want}: your function gives 10 for every network. What does the table of each node of this network need?",
                    nl="Goed voor het regennetwerk. Maar `{call}` geeft {got}, en het moet {want} zijn: je functie geeft 10 voor elk netwerk. Wat heeft de tabel van elke node van dit netwerk nodig?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the numbers in the table of `node`: 2 to the power of its number of parents.",
                      "nl": "Vervang de `...` door de getallen in de tabel van `node`: 2 tot de macht het aantal ouders."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has another number of names between its parentheses. Can you keep `(parents)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(parents)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every node add `2 ** len(parents[node])` to `total`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke node `2 ** len(parents[node])` op bij `total`?"},
            "almost": {"en": "Right for the rain network. But `{call}` gives {got}, and it should give {want}. Does your function work for any network?",
                       "nl": "Goed voor het regennetwerk. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk netwerk?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: the rain network needs 1 + 1 + 4 + 2 + 2 = 10 numbers. A network where every node has all earlier nodes as parents needs 1 + 2 + 4 + 8 + 16 = 31, as many as a table of all 32 situations.",
                        "nl": "Goed: het regennetwerk heeft 1 + 1 + 4 + 2 + 2 = 10 getallen nodig. Een netwerk met alle eerdere nodes als ouders van elke node heeft 1 + 2 + 4 + 8 + 16 = 31 getallen nodig, net zoveel als een tabel van alle 32 situaties."},
        },
    ),
    "joint": FunctionBox(
        name="joint",
        picture=joint_picture,
        function="joint",
        names=_TABLE_NAMES,
        start=_J_START,
        solution=_J,
        show=_show,
        visible=JOINT_CASES[:1],
        hidden=JOINT_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("yes-only", wrong=_J_YES, state="almost",
                    en="Right for this morning, where grass, street and drops are all yes. But `{call}` gives {got}, and it should give {want}: `GRASS[(rain, sprinkler)]` is the probability of wet grass. Which function turns it into the probability of dry grass when `grass` is `False`?",
                    nl="Goed voor deze ochtend, met ja voor gras, straat en druppels. Maar `{call}` geeft {got}, en het moet {want} zijn: `GRASS[(rain, sprinkler)]` is de kans op nat gras. Welke functie maakt hier de kans op droog gras van als `grass` `False` is?"),
            Mistake("swap", wrong=_J_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: the keys of `GRASS` are `(rain, sprinkler)`, in that order, and `(sprinkler, rain)` picks the row of the other combination. Which order do the keys have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de keys van `GRASS` zijn `(rain, sprinkler)`, in deze volgorde, en `(sprinkler, rain)` kiest de rij van de andere combinatie. Welke volgorde hebben de keys?"),
            Mistake("fixed", wrong=_J_FIXED, state="almost",
                    en="Right for this morning, with rain. But `{call}` gives {got}, and it should give {want}: your code reads the street and the drops at rain, also on a dry morning. Which value of `STREET` belongs to this situation?",
                    nl="Goed voor deze ochtend, met regen. Maar `{call}` geeft {got}, en het moet {want} zijn: je code leest de straat en de druppels af bij regen, ook op een droge ochtend. Welke waarde van `STREET` hoort bij deze situatie?"),
            Mistake("sum", wrong=_J_SUM,
                    en="`{call}` gives {got}, and it should give {want}: probabilities of things that all happen together multiply, and adding them can give more than 1. Which operator puts the factors together?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: kansen van gelijktijdige gebeurtenissen vermenigvuldig je, en optellen kan meer dan 1 geven. Welke operator zet de factoren samen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...` with one number from each table: `chance` of the table's number for the situation, and the value of the node.",
                      "nl": "Vervang de drie keer `...` door één getal uit elke tabel: `chance` van het getal van de tabel bij deze situatie, en de waarde van de node."},
            "arguments": {"en": "The check calls `{call}`, with five values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(rain, sprinkler, grass, street, drops)`?",
                          "nl": "De check roept `{call}` aan, met vijf waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rain, sprinkler, grass, street, drops)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you multiply `p` by `chance(GRASS[(rain, sprinkler)], grass)`, `chance(STREET[rain], street)` and `chance(DROPS[rain], drops)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldig je `p` met `chance(GRASS[(rain, sprinkler)], grass)`, `chance(STREET[rain], street)` en `chance(DROPS[rain], drops)`?"},
            "almost": {"en": "Right for this morning. But `{call}` gives {got}, and it should give {want}. Does your function work for any situation?",
                       "nl": "Goed voor deze ochtend. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke situatie?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: 0.2 × 0.7 × 0.9 × 0.9 × 0.8 = 0.09072 for this morning. In the picture, the 32 probabilities of your joint add up to 1, as the probabilities of all situations must.",
                        "nl": "Goed: 0,2 × 0,7 × 0,9 × 0,9 × 0,8 = 0,09072 voor deze ochtend. In de afbeelding tellen de 32 kansen van je joint op tot 1, zoals de kansen van alle situaties moeten doen."},
        },
    ),
    "ask": FunctionBox(
        name="ask",
        picture=ask_picture,
        function="ask",
        names=_ASK_NAMES,
        start=_A_START,
        solution=_A,
        show=_show,
        visible=ASK_CASES[:1],
        hidden=ASK_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("count", wrong=_A_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: adding 1 per situation counts the situations, as if each one were just as probable. How probable is each situation?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: 1 optellen per situatie telt de situaties, alsof elke situatie even waarschijnlijk is. Hoe waarschijnlijk is elke situatie?"),
            Mistake("no-divide", wrong=_A_NO_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: `top` alone is the probability of rain and wet grass together. Divided by what does it become the probability of rain, given wet grass?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `top` alleen is de kans op regen en nat gras samen. Gedeeld door welk getal wordt dit de kans op regen, gegeven nat gras?"),
            Mistake("upside", wrong=_A_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: a probability is never more than 1. Which of `top` and `bottom` is the smaller one, and which goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een kans is nooit meer dan 1. Welke van `top` en `bottom` is de kleinste, en welke staat boven de streep?"),
            Mistake("fixed", wrong=_A_FIXED, state="almost",
                    en="Right for wet grass. But `{call}` gives {got}, and it should give {want}: your code divides by 0.4054, the probability of wet grass only. Which sum changes with the evidence?",
                    nl="Goed voor nat gras. Maar `{call}` geeft {got}, en het moet {want} zijn: je code deelt door 0,4054, alleen de kans op nat gras. Welke som verandert met wat je ziet?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...` with `prob(situation)`: the probability of each situation that fits the evidence goes into `bottom`, and also into `top` when `name` is `True`.",
                      "nl": "Vervang de twee keer `...` door `prob(situation)`: de kans van elke passende situatie gaat in `bottom`, en ook in `top` als `name` `True` is."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(name, evidence)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(name, evidence)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you add `prob(situation)` to `bottom` for every situation that fits, and to `top` when `situation[name]` is `True`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je `prob(situation)` op bij `bottom` voor elke passende situatie, en bij `top` als `situation[name]` `True` is?"},
            "almost": {"en": "Right for wet grass. But `{call}` gives {got}, and it should give {want}. Does your function work for any question?",
                       "nl": "Goed voor nat gras. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke vraag?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a probability. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een kans zijn. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right: with wet grass, rain goes from 20 % to about 45.7 %, and the sprinkler from 30 % to 62.0 %. Both causes became more likely, because each one explains the wet grass.",
                        "nl": "Goed: met nat gras gaat regen van 20 % naar ongeveer 45,7 %, en de sproeier van 30 % naar 62,0 %. Beide oorzaken worden waarschijnlijker, want elk van de twee verklaart het natte gras."},
        },
    ),
}

CASES = [
    ("count", _K_START, "empty", None),
    ("count", _K, "correct", None),
    ("count", _K_PARENTS, "wrong", "parents"),
    ("count", _K_DOUBLE, "wrong", "double"),
    ("count", _K_PLUS, "wrong", "plus-one"),
    ("count", _K_NODES, "wrong", "nodes"),
    ("count", _K_FIXED, "almost", "fixed"),
    ("count", "def count(parents):\n    return sum(2 ** len(p) for p in parents.values())\n", "correct", None),
    ("count", _K.replace("2 ** len", "3 ** len"), "wrong", None),
    ("joint", _J_START, "empty", None),
    ("joint", _J, "correct", None),
    ("joint", _J_YES, "almost", "yes-only"),
    ("joint", _J_SWAP, "wrong", "swap"),
    ("joint", _J_FIXED, "almost", "fixed"),
    ("joint", _J_SUM, "wrong", "sum"),
    ("joint", "def joint(rain, sprinkler, grass, street, drops):\n"
              "    p = chance(RAIN, rain) * chance(SPRINKLER, sprinkler) * chance(GRASS[(rain, sprinkler)], grass)\n"
              "    return p * chance(STREET[rain], street) * chance(DROPS[rain], drops)\n", "correct", None),
    ("joint", _J_START.replace("p * ...   # grass", "p * chance(GRASS[(rain, sprinkler)], grass)   # grass"), "wrong",
     "dots-left"),
    ("ask", _A_START, "empty", None),
    ("ask", _A, "correct", None),
    ("ask", _A_COUNT, "wrong", "count"),
    ("ask", _A_NO_DIVIDE, "wrong", "no-divide"),
    ("ask", _A_UPSIDE, "wrong", "upside"),
    ("ask", _A_FIXED, "almost", "fixed"),
    ("ask", "def ask(name, evidence):\n    fit = [s for s in SITUATIONS if fits(s, evidence)]\n"
            "    return sum(prob(s) for s in fit if s[name]) / sum(prob(s) for s in fit)\n", "correct", None),
    ("ask", _A_START.replace("bottom + ...   #", "bottom + prob(situation)   #"), "wrong", "dots-left"),
]
