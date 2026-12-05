# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson prob-project-network: the first step of the project prob, a Bayesian network of the learner's
own in work/projects/prob/. adds_up says whether every row of a table adds up to 1; network is the learner's network
as a dictionary of parents and tables, checked with the course's own `problem`; ask answers any question about any
network by summing over everything not seen. The course's example asks why the morning train is late: a storm at
night can blow a tree onto the track, and a tree or works on the track can make the train late, which makes the
platform crowded. The tools in project/prob/tools.py (situations, fits and row) go into the learner's project.

The probabilities of the example are the course's own, chosen so the numbers stay readable. The code and the pictures
are the course's own."""
import contextlib
import copy
import html
import io
import itertools
import math
from pathlib import Path

from everything_ai import projects, yours
from everything_ai.check import CodeBox, FunctionBox, Mistake, run_code

LANGS = ("en", "nl")
LESSON = "prob-project-network"
projects.provide(LESSON)   # prob/tools.py, which the lesson gives, even when only the checks are loaded

# --- the tools the course puts in the project, and the course's example ------------------------------------------------

_TOOLS_TEXT = (Path(__file__).parent / "project" / "prob" / "tools.py").read_text(encoding="utf-8")
_TOOLS: dict = {}
exec(compile(_TOOLS_TEXT, "prob/tools.py", "exec"), _TOOLS)   # noqa: S102   the course's own file
situations, fits, row = _TOOLS["situations"], _TOOLS["fits"], _TOOLS["row"]

PARENTS = {"storm": [], "tree": ["storm"], "works": [], "late": ["tree", "works"], "crowded": ["late"]}
TABLES = {
    "storm": {(): {True: 0.1, False: 0.9}},                                       # a storm at night
    "tree": {(True,): {True: 0.3, False: 0.7}, (False,): {True: 0.01, False: 0.99}},   # a tree on the track
    "works": {(): {True: 0.1, False: 0.9}},                                       # works on the track
    "late": {(True, True): {True: 0.99, False: 0.01}, (True, False): {True: 0.9, False: 0.1},
             (False, True): {True: 0.6, False: 0.4}, (False, False): {True: 0.05, False: 0.95}},
    "crowded": {(True,): {True: 0.8, False: 0.2}, (False,): {True: 0.1, False: 0.9}},   # a crowded platform
}
TRAIN = {"parents": PARENTS, "tables": TABLES}

# the rain network of prob-bayes-network, written the same way
RAIN_PARENTS = {"rain": [], "sprinkler": [], "grass": ["rain", "sprinkler"], "street": ["rain"], "drops": ["rain"]}
RAIN_TABLES = {
    "rain": {(): {True: 0.2, False: 0.8}},
    "sprinkler": {(): {True: 0.3, False: 0.7}},
    "grass": {(True, True): {True: 0.99, False: 0.01}, (True, False): {True: 0.9, False: 0.1},
              (False, True): {True: 0.8, False: 0.2}, (False, False): {True: 0.05, False: 0.95}},
    "street": {(True,): {True: 0.9, False: 0.1}, (False,): {True: 0.1, False: 0.9}},
    "drops": {(True,): {True: 0.8, False: 0.2}, (False,): {True: 0.02, False: 0.98}},
}
COIN_PARENTS = {"coin": []}
COIN_TABLES = {"coin": {(): {True: 0.5, False: 0.5}}}

# tables for adds_up: tomorrow's weather has three values in a row; the others go wrong in their own way
WEATHER = {(): {"sun": 0.7, "clouds": 0.29, "rain": 0.01}}   # sum gives 0.9999999999999999 for these three
SHORT = {(): {True: 0.6, False: 0.3}}                       # adds up to 0.9
OVER = {(True,): {True: 0.7, False: 0.3}, (False,): {True: 0.7, False: 0.4}}   # the second row adds up to 1.1
NEGATIVE = {(): {True: 1.2, False: -0.2}}                   # adds up to 1, with a number below 0
MAX_NODES = 12   # 4,096 situations: ask stays quick


def adds_up(table):
    for combination in table:
        numbers = table[combination].values()
        if min(numbers) < 0 or max(numbers) > 1:
            return False
        total = sum(numbers)
        if abs(total - 1) > 1e-9:
            return False
    return True


def ask(parents, tables, name, evidence):
    top = 0
    bottom = 0
    for situation in situations(list(parents)):
        if fits(situation, evidence):
            p = 1
            for node in parents:
                p = p * tables[node][row(situation, parents[node])][situation[node]]
            bottom = bottom + p
            if situation[name]:
                top = top + p
    return top / bottom


def depths(parents: dict) -> dict:
    """The longest path of arrows from a node without parents to each node: how deep it lies. Assumes no
    circle."""
    out: dict = {}

    def depth(n):
        if n not in out:
            out[n] = 1 + max((depth(p) for p in parents[n]), default=-1)
        return out[n]

    for n in parents:
        depth(n)
    return out


def _circle(parents: dict):
    """A node that is its own ancestor, or None."""
    state: dict = {}

    def visit(n) -> object:
        state[n] = "open"
        for p in parents[n]:
            if state.get(p) == "open":
                return p
            if p not in state:
                hit = visit(p)
                if hit is not None:
                    return hit
        state[n] = "done"
        return None

    for n in parents:
        if n not in state:
            hit = visit(n)
            if hit is not None:
                return hit
    return None


def _all_rows(k: int) -> set:
    return set(itertools.product((True, False), repeat=k))


def problem(network):
    """What is wrong with a network, as (key, details), or None when the course can use it: a dictionary with
    "parents", a dictionary from every name to the list of its parents, and "tables", a dictionary from every name to
    its table, with a row for every combination of the values of its parents and the numbers of True and False in
    every row, which add up to 1."""
    if not isinstance(network, dict):
        return ("not-a-dictionary", {})
    lacking = [k for k in ("parents", "tables") if k not in network]
    if lacking:
        return ("keys", {"keys": lacking})
    parents, tables = network["parents"], network["tables"]
    if not isinstance(parents, dict) or not parents or not all(
            isinstance(n, str) and isinstance(ps, (list, tuple)) and all(isinstance(p, str) for p in ps)
            for n, ps in parents.items()):
        return ("parents-shape", {})
    if len(parents) > MAX_NODES:
        return ("too-many", {"n": len(parents)})
    for n, ps in parents.items():
        for p in ps:
            if p not in parents:
                return ("unknown-parent", {"node": n, "parent": p})
        if len(set(ps)) != len(ps):
            return ("twice", {"node": n})
    hit = _circle(parents)
    if hit is not None:
        return ("circle", {"node": hit})
    if not isinstance(tables, dict):
        return ("tables-shape", {})
    for n in parents:
        if n not in tables:
            return ("no-table", {"node": n})
    for n in tables:
        if n not in parents:
            return ("extra-table", {"node": n})
    for n, ps in parents.items():
        table = tables[n]
        if not isinstance(table, dict) or set(table) != _all_rows(len(ps)):
            return ("rows", {"node": n, "n": 2 ** len(ps)})
        for r, numbers in table.items():
            if not isinstance(numbers, dict) or set(numbers) != {True, False} or not all(
                    isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
                    for v in numbers.values()):
                return ("values", {"node": n, "row": r})
        if not adds_up(table):
            bad = next(r for r in table if not adds_up({r: table[r]}))
            return ("adds", {"node": n, "row": bad})
    return None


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


def thousands(n: int, lang: str) -> str:
    """A whole number with thousands separators: 1,048,576, in Dutch 1.048.576."""
    out = f"{n:,}"
    return out.replace(",", ".") if lang == "nl" else out


def _code(v) -> str:
    """A value the way code writes it, numbers rounded to six decimals; at most 60 characters."""
    out = repr(round(v, 6) + 0.0) if isinstance(v, float) else repr(v)
    return out if len(out) <= 60 else out[:59] + "…"


WORDS = {
    "en": {"yes": "seen: yes", "no": "seen: no", "one": "1 number", "more": "{n} numbers", "adds": "adds up",
           "not": "does not add up", "nothing": "gives no yes or no"},
    "nl": {"yes": "gezien: ja", "no": "gezien: nee", "one": "1 getal", "more": "{n} getallen", "adds": "telt op",
           "not": "telt niet op", "nothing": "geeft geen ja of nee"},
}

W = 330
BOX_H, ROW_GAP, BOX_GAP, PER_ROW = 46, 34, 8, 4


def _rows(parents: dict) -> dict:
    """The row of each node in the picture: its depth, except that a node without parents sits just above its
    highest child, so that its arrows never pass behind another box."""
    d = depths(parents)
    out = dict(d)
    for n, ps in parents.items():
        children = [d[c] for c, cps in parents.items() if n in cps]
        if not ps and children:
            out[n] = min(children) - 1
    return out


def _layout(parents: dict) -> dict:
    """Where each node goes: rows from _rows, at most four boxes in a row, centered. name -> (x, y, width)."""
    d = _rows(parents)
    rows: list = []
    for level in range(max(d.values()) + 1):
        names = [n for n in parents if d[n] == level]
        rows += [names[i:i + PER_ROW] for i in range(0, len(names), PER_ROW)]
    out = {}
    for k, names in enumerate(rows):
        bw = min(104.0, (W - BOX_GAP * (len(names) - 1)) / len(names))
        x0 = (W - len(names) * bw - BOX_GAP * (len(names) - 1)) / 2
        for i, n in enumerate(names):
            out[n] = (x0 + i * (bw + BOX_GAP), 4 + k * (BOX_H + ROW_GAP), bw)
    return out


def _arrow(a: tuple, b: tuple) -> str:
    (x1, y1), (x2, y2) = a, b
    d = max(math.hypot(x2 - x1, y2 - y1), 1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    ex, ey = x2 - ux * 2, y2 - uy * 2
    head = (f"M{ex - 8 * ux - 4.5 * uy:.1f} {ey - 8 * uy + 4.5 * ux:.1f} L{ex:.1f} {ey:.1f} "
            f"L{ex - 8 * ux + 4.5 * uy:.1f} {ey - 8 * uy - 4.5 * ux:.1f}")
    return (f'<path d="M{x1:.1f} {y1:.1f} L{ex:.1f} {ey:.1f} {head}" style="fill:none;stroke:var(--ea-ink-3);'
            f'stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round"/>')


def _fit(name: str, width: float) -> str:
    """A name short enough for its box, with … when it is cut."""
    room = max(3, int((width - 8) / 7))
    return name if len(name) <= room else name[:room - 1] + "…"


def network_svg(parents: dict, inside: dict, lang: str, alt: str) -> str:
    """A network: a box per node with its name and what `inside` gives it, an arrow from every parent. `inside` maps
    a name to ("bar", p) for a belief in blue, ("seen", True or False) for what is seen, filled gray, or nothing for
    the numbers of its table, in orange."""
    w = WORDS[lang]
    at = _layout(parents)
    parts = []
    for n, ps in parents.items():
        x, y, bw = at[n]
        for p in ps:
            px, py, pw = at[p]
            parts.append(_arrow((px + pw / 2, py + BOX_H), (x + bw / 2, y)))
    for n, ps in parents.items():
        x, y, bw = at[n]
        kind, value = inside.get(n, ("table", 2 ** len(ps)))
        fill = "color-mix(in srgb, var(--ea-data) 22%, var(--ea-page))" if kind == "seen" else "var(--ea-page)"
        parts.append(f'<rect x="{x + 0.75:.1f}" y="{y + 0.75:.1f}" width="{bw - 1.5:.1f}" height="{BOX_H - 1.5}" rx="6" '
                     f'style="fill:{fill};stroke:var(--ea-ink);stroke-width:1.5"/>')
        parts.append(f'<text x="{x + bw / 2:.1f}" y="{y + 17}" style="font-size:12px;font-weight:600;fill:var(--ea-ink);'
                     f'text-anchor:middle">{html.escape(_fit(n, bw))}</text>')
        if kind == "bar":
            p = min(max(value, 0.0), 1.0)
            bar = max(bw - 60, 14)
            parts.append(f'<rect x="{x + 6:.1f}" y="{y + 26}" width="{bar:.1f}" height="10" rx="2" style="fill:var(--ea-inset);'
                         f'stroke:var(--ea-line);stroke-width:1"/>'
                         f'<rect x="{x + 6:.1f}" y="{y + 26}" width="{bar * p:.1f}" height="10" rx="2" style="fill:var(--ea-pred)"/>'
                         f'<text x="{x + bw - 5:.1f}" y="{y + 35}" style="font-size:11px;fill:var(--ea-ink);'
                         f'text-anchor:end;font-variant-numeric:tabular-nums">{html.escape(percent(value, lang))}</text>')
        elif kind == "seen":
            parts.append(f'<text x="{x + bw / 2:.1f}" y="{y + 35}" style="font-size:11px;fill:var(--ea-ink-2);'
                         f'text-anchor:middle">{html.escape(w["yes" if value else "no"])}</text>')
        else:
            words = w["one"] if value == 1 else w["more"].format(n=value)
            parts.append(f'<text x="{x + bw / 2:.1f}" y="{y + 35}" style="font-size:11px;font-weight:600;'
                         f'fill:var(--ea-param);text-anchor:middle">{html.escape(_fit(words, bw))}</text>')
    h = max(y + BOX_H for x, y, bw in at.values()) + 4
    return (f'<svg viewBox="0 0 {W} {h:.0f}" role="img" aria-label="{html.escape(alt)}" style="width:100%;'
            f'max-width:{W}px;height:auto;font-family:var(--ea-font-ui)">{"".join(parts)}</svg>')


IDEA_TEXT = {
    "en": {"title": "Why is the morning train late?",
           "alt": "A network of five boxes in four rows. Storm at the top; tree below storm, with works beside it; late below tree and works; crowded at the bottom. Arrows go from storm to tree, from tree and works to late, and from late to crowded. Each box says how many numbers of yes its table holds: 1 for storm, 2 for tree, 1 for works, 4 for late and 2 for crowded.",
           "note": "A storm at night (`storm`) can blow a tree onto the track (`tree`); a tree or works on the track (`works`) can make the train late (`late`), and a late train makes the platform crowded (`crowded`). Orange: the rows of each table, one for every combination of the values of its parents, 10 in all."},
    "nl": {"title": "Waarom is de ochtendtrein te laat?",
           "alt": "Een netwerk van vijf vakken in vier rijen. storm bovenaan; tree onder storm, met works ernaast; late onder tree en works; crowded onderaan. Pijlen gaan van storm naar tree, van tree en works naar late, en van late naar crowded. Elk vak zegt hoeveel getallen voor ja de tabel bevat: 1 voor storm, 2 voor tree, 1 voor works, 4 voor late en 2 voor crowded.",
           "note": "Een storm in de nacht (`storm`) kan een boom op het spoor blazen (`tree`); een boom of werk aan het spoor (`works`) kan de trein vertragen (`late`), en een late trein maakt het perron druk (`crowded`). Oranje: de rijen van elke tabel, één voor elke combinatie van de waarden van de ouders, 10 in totaal."},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    return yours.figure(t["title"], network_svg(PARENTS, {}, lang, t["alt"]) + _note(t["note"]), alt=t["title"])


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

TEST_TABLES = (("late", TABLES["late"]), ("weather", WEATHER), ("short", SHORT), ("over", OVER),
               ("negative", NEGATIVE))

PICTURE_TEXT = {
    "en": {
        "adds_up": {"title": "Your adds_up on five tables",
                    "alt": "A list of five tables, with what your adds_up says of each: adds up, or does not add up.",
                    "head": "Blue: what your `adds_up` says of each table.",
                    "names": {"late": "late, from the train", "weather": "weather: 0.7, 0.29, 0.01",
                              "short": "a row of 0.6 and 0.3", "over": "a second row of 0.7 and 0.4",
                              "negative": "a row of 1.2 and −0.2"},
                    "off": "{n} of the five should be the other way: the ones marked ✗.",
                    "good": "All five are right: two tables add up, three do not.",
                    "none": "Your `adds_up` stops with an error, takes too long or gives no `True` or `False`: there is nothing to show yet."},
        "network": {"title": "Your network",
                    "alt": "Your network as boxes in rows, with an arrow from every parent to its child, and in each box the number of rows of its table.",
                    "head": "Orange: the rows of each table, one for every combination of the values of the parents.",
                    "say": "{n} nodes and {k} numbers of yes, where a table of all {m} situations needs {m1}.",
                    "none": "Your network cannot be drawn yet: what the check says comes first."},
        "ask": {"title": "Your ask, when the train is late",
                "alt": "The network of the train with late seen, and a blue bar in every other box: the probability of yes that your ask gives.",
                "head": "Gray: what is seen, a late train. Blue: what your `ask` gives for every other node.",
                "say": "With a late train, your `ask` gives `storm` {a}, `tree` {b} and `works` {c}.",
                "none": "Your `ask` stops with an error, takes too long or gives no probabilities: there is nothing to draw yet."},
    },
    "nl": {
        "adds_up": {"title": "Je adds_up op vijf tabellen",
                    "alt": "Een lijst van vijf tabellen, met wat je adds_up van elke tabel zegt: telt op, of telt niet op.",
                    "head": "Blauw: wat je `adds_up` van elke tabel zegt.",
                    "names": {"late": "laat, van de trein", "weather": "weer: 0,7, 0,29, 0,01",
                              "short": "een rij van 0,6 en 0,3", "over": "een tweede rij van 0,7 en 0,4",
                              "negative": "een rij van 1,2 en −0,2"},
                    "off": "{n} van de vijf zouden andersom moeten zijn: de tabellen met ✗.",
                    "good": "Alle vijf kloppen: twee tabellen tellen op, drie niet.",
                    "none": "Je `adds_up` stopt met een fout, duurt te lang of geeft geen `True` of `False`: er valt nog niets te laten zien."},
        "network": {"title": "Je netwerk",
                    "alt": "Je netwerk als vakken in rijen, met een pijl van elke ouder naar het kind, en in elk vak het aantal rijen van de tabel.",
                    "head": "Oranje: de rijen van elke tabel, één voor elke combinatie van de waarden van de ouders.",
                    "say": "{n} nodes en {k} getallen voor ja, en een tabel van alle {m} situaties heeft er {m1} nodig.",
                    "none": "Er is nog geen netwerk om te tekenen: eerst wat de check zegt."},
        "ask": {"title": "Je ask, als de trein te laat is",
                "alt": "Het netwerk van de trein met laat gezien, en een blauwe balk in elk ander vak: de kans op ja volgens je ask.",
                "head": "Grijs: wat gezien is, een late trein. Blauw: wat je `ask` geeft voor elke andere node.",
                "say": "Met een late trein geeft je `ask` voor `storm` {a}, voor `tree` {b} en voor `works` {c}.",
                "none": "Je `ask` stopt met een fout, duurt te lang of geeft geen kansen: er valt nog niets te tekenen."},
    },
}

def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def adds_up_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["adds_up"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [fn(copy.deepcopy(t)) for _, t in TEST_TABLES])
    if not isinstance(got, list) or not all(isinstance(g, bool) for g in got):
        return _none(w, head)
    rows, off = [], 0
    for (key, table), mine in zip(TEST_TABLES, got):
        right = mine == adds_up(table)
        off += not right
        verdict = WORDS[lang]["adds" if mine else "not"]
        mark = "" if right else ' <span style="color:var(--ea-loss-text)">✗</span>'
        rows.append(f'<tr><td style="padding:0.15rem 0.8rem 0.15rem 0;color:var(--ea-ink-2)">{html.escape(w["names"][key])}</td>'
                    f'<td style="padding:0.15rem 0;color:var(--ea-pred);font-weight:600">{html.escape(verdict)}{mark}</td></tr>')
    table_html = (f'<table style="border-collapse:collapse;font-family:var(--ea-font-ui);font-size:0.85rem;'
                  f'max-width:330px" aria-label="{html.escape(w["alt"])}">{"".join(rows)}</table>')
    say = _note(w["off"].format(n=off), _LOSS_UI) if off else _note(w["good"])
    return yours.figure(w["title"], head + table_html + say, alt=w["title"])


def network_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["network"]
    head = _note(w["head"])
    run_ = seen.mine
    got = run_.value if run_ is not None else None
    if problem(got) is not None:
        return _none(w, head)
    parents = got["parents"]
    k = sum(2 ** len(ps) for ps in parents.values())
    m = 2 ** len(parents)
    svg = network_svg(parents, {}, lang, w["alt"])
    say = w["say"].format(n=len(parents), k=thousands(k, lang), m=thousands(m, lang), m1=thousands(m - 1, lang))
    return yours.figure(w["title"], head + svg + _note(say), alt=w["title"])


def ask_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["ask"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    others = [n for n in PARENTS if n != "late"]
    got = _call(lambda: [_finite(fn(copy.deepcopy(PARENTS), copy.deepcopy(TABLES), n, {"late": True})) for n in others])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    inside = {n: ("bar", p) for n, p in zip(others, got)} | {"late": ("seen", True)}
    svg = network_svg(PARENTS, inside, lang, w["alt"])
    a, b, c = (percent(got[others.index(n)], lang) for n in ("storm", "tree", "works"))
    return yours.figure(w["title"], head + svg + _note(w["say"].format(a=a, b=b, c=c)), alt=w["title"])


# --- what your project can do now --------------------------------------------------------------------------------------

def project_parts() -> dict:
    """The network of prob/network.py and the ask of prob/ask.py when they are there and work, else the course's:
    a dict with which of them are yours, and the files of yours that the course cannot use."""
    out = {"network": TRAIN, "ask": ask, "yours": [], "broken": []}
    for module in ("network", "ask"):
        if not (projects.folder() / "prob" / f"{module}.py").exists():
            continue
        got = run_code(f"from prob.{module} import {module}")
        value = got.names.get(module)
        good = got.error is None and (problem(value) is None if module == "network" else callable(value))
        if good:
            out[module] = value
            out["yours"].append(module)
        else:
            out["broken"].append(f"work/projects/prob/{module}.py")
    return out


def report_nodes() -> list:
    """The names of the nodes of the project's network, for the dropdown of what is seen."""
    return list(project_parts()["network"]["parents"])


def report_start(names: list) -> str:
    """What the dropdown starts on: the late train, or the last node of a network of your own."""
    return "late" if "late" in names else names[-1]


SEEN = {"en": {"yes": True, "no": False}, "nl": {"ja": True, "nee": False}}

REPORT_TEXT = {
    "en": {"title": "Your network answers",
           "alt": "Your network twice: first with nothing seen, then with one node seen, each other node with a blue bar of the probability of yes.",
           "before": "Before you look at anything:",
           "after": "When you see `{node}` as {value}:",
           "yes": "yes", "no": "no",
           "both": "Your network from `work/projects/prob/network.py`, with your `ask` from `work/projects/prob/ask.py`.",
           "network": "Your network from `work/projects/prob/network.py`, with the course's ask: your `ask` is not in your project yet.",
           "ask": "The course's train network, since your network is not in your project yet, with your `ask` from `work/projects/prob/ask.py`.",
           "none": "The course's train network and the course's ask: your network and your `ask` are not in your project yet.",
           "broken": "The course cannot use {files}, so it uses its own version instead. What does the check of that exercise say?",
           "stopped": "Your `ask` stopped with an error, took too long or gave no probability, so these numbers come from the course's ask.",
           "impossible": "Your network gives that a probability of 0, so there is nothing to divide by: pick another value."},
    "nl": {"title": "Je netwerk geeft antwoord",
           "alt": "Je netwerk twee keer: eerst zonder iets gezien, dan met één node gezien, elke andere node met een blauwe balk voor de kans op ja.",
           "before": "Voordat je iets ziet:",
           "after": "Als je `{node}` ziet als {value}:",
           "yes": "ja", "no": "nee",
           "both": "Je netwerk uit `work/projects/prob/network.py`, met je `ask` uit `work/projects/prob/ask.py`.",
           "network": "Je netwerk uit `work/projects/prob/network.py`, met de ask van de course: je `ask` staat nog niet in je project.",
           "ask": "Het treinnetwerk van de course, want je netwerk staat nog niet in je project, met je `ask` uit `work/projects/prob/ask.py`.",
           "none": "Het treinnetwerk en de ask van de course: je netwerk en je `ask` staan nog niet in je project.",
           "broken": "De course kan {files} niet gebruiken, en gebruikt in plaats daarvan de eigen versie. Wat zegt de check van deze oefening?",
           "stopped": "Je `ask` stopte met een fout, duurde te lang of gaf geen kans, en deze getallen komen van de ask van de course.",
           "impossible": "Je netwerk geeft deze waarde een kans van 0, en er is niets om door te delen: kies een andere waarde."},
}


def _beliefs(fn, parents, tables, evidence) -> list | None:
    others = [n for n in parents if n not in evidence]
    got = _call(lambda: [_finite(fn(copy.deepcopy(parents), copy.deepcopy(tables), n, dict(evidence))) for n in others])
    return got if isinstance(got, list) and None not in got else None


def report(lang: str, node=None, value=True) -> str:
    """The project's network twice, with the beliefs before anything is seen and once `node` is seen as `value`."""
    lang = _lang(lang)
    w = REPORT_TEXT[lang]
    parts = project_parts()
    parents, tables = parts["network"]["parents"], parts["network"]["tables"]
    node = node if node in parents else report_start(list(parents))
    value = bool(value) if isinstance(value, bool) else True
    body = ""
    stopped = False
    for evidence, head in (({}, w["before"]), ({node: value}, w["after"].format(node=node, value=w["yes" if value else "no"]))):
        if evidence and sum(ask_prob(parents, tables, s) for s in situations(list(parents)) if fits(s, evidence)) <= 0:
            body += _note(head) + _note(w["impossible"], _LOSS_UI)
            continue
        got = _beliefs(parts["ask"], parents, tables, evidence)
        if got is None:
            stopped = True
            got = _beliefs(ask, parents, tables, evidence)
        others = [n for n in parents if n not in evidence]
        inside = {n: ("bar", p) for n, p in zip(others, got)} | {n: ("seen", v) for n, v in evidence.items()}
        body += _note(head) + network_svg(parents, inside, lang, w["alt"])
    which = {("network", "ask"): "both", ("network",): "network", ("ask",): "ask", (): "none"}[
        tuple(m for m in ("network", "ask") if m in parts["yours"])]
    body += _note(w[which])
    if parts["broken"]:
        body += _note(w["broken"].format(files=", ".join(f"`{f}`" for f in parts["broken"])), _LOSS_UI)
    if stopped:
        body += _note(w["stopped"], _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


def ask_prob(parents, tables, situation) -> float:
    """The probability of one whole situation: one number from each table."""
    p = 1.0
    for node in parents:
        p *= tables[node][row(situation, parents[node])][situation[node]]
    return p


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["adds_up", "network", "ask", "grow"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


def _show(v):
    out = repr(round(v, 6) + 0.0) if isinstance(v, float) else repr(v)
    return out if len(out) <= 300 else out[:300] + "…"


def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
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

_TOOL_NAMES = {"situations": situations, "fits": fits, "row": row}

# exercise 1: the train's late table and tomorrow's weather, then a short row, a second row over 1, a number below 0,
# an empty table and the storm table
ADDS_CASES = [(_Val('TABLES["late"]', TABLES["late"]),), (_Val("WEATHER", WEATHER),), (SHORT,), (OVER,), (NEGATIVE,),
              ({},), (TABLES["storm"],)]
_S_START = ("def adds_up(table):\n"
            "    for combination in table:\n"
            "        numbers = table[combination].values()\n"
            "        if min(numbers) < 0 or max(numbers) > 1:\n"
            "            return False\n"
            "        total = sum(numbers)\n"
            "        if ...:   # the numbers of this row do not add up to 1\n"
            "            return False\n"
            "    return True\n")
_S = _S_START.replace("if ...:", "if abs(total - 1) > 1e-9:")
_S_EXACT = _S.replace("abs(total - 1) > 1e-9", "total != 1")
_S_OVER = _S.replace("abs(total - 1) > 1e-9", "total - 1 > 1e-9")
_S_FLIP = _S.replace("abs(total - 1) > 1e-9", "abs(total - 1) < 1e-9")
_S_EARLY = _S.replace("            return False\n    return True\n", "            return False\n        return True\n")

# exercise 2: the learner's network, the course's train network to start from
_N_START = (
    "network = {\n"
    "    \"parents\": {\"storm\": [], \"tree\": [\"storm\"], \"works\": [], \"late\": [\"tree\", \"works\"], \"crowded\": [\"late\"]},\n"
    "    \"tables\": {\n"
    "        \"storm\": {(): {True: 0.1, False: 0.9}},\n"
    "        \"tree\": {(True,): {True: 0.3, False: 0.7}, (False,): {True: 0.01, False: 0.99}},\n"
    "        \"works\": {(): {True: 0.1, False: 0.9}},\n"
    "        \"late\": {(True, True): {True: 0.99, False: ...}, (True, False): {True: 0.9, False: ...},\n"
    "                 (False, True): {True: 0.6, False: ...}, (False, False): {True: 0.05, False: ...}},\n"
    "        \"crowded\": {(True,): {True: 0.8, False: 0.2}, (False,): {True: 0.1, False: 0.9}},\n"
    "    },\n"
    "}\n"
    "network\n")
_N = (_N_START.replace("0.99, False: ...", "0.99, False: 0.01").replace("0.9, False: ...", "0.9, False: 0.1")
      .replace("0.6, False: ...", "0.6, False: 0.4").replace("0.05, False: ...", "0.05, False: 0.95"))
_N_SWAP = _N.replace("0.99, False: 0.01", "0.01, False: 0.99")
_N_SAME = _N.replace("False: 0.4}", "False: 0.6}")
_N_ONE = _N.replace("(True,): {True: 0.3", "True: {True: 0.3").replace("(False,): {True: 0.01", "False: {True: 0.01")
_N_CIRCLE = _N.replace("\"storm\": []", "\"storm\": [\"crowded\"]", 1)
_N_TYPO = _N.replace("[\"tree\", \"works\"]", "[\"tree\", \"work\"]")


def _problem_is(*keys):
    return lambda got, text_=None: (problem(got) or ("",))[0] in keys


def _detail(got, text_=None) -> dict:
    p = problem(got)
    info = dict(p[1]) if p else {}
    out = {k: _code(v) if k == "row" else v for k, v in info.items()}
    if "keys" in out:
        out["keys"] = ", ".join(f"`\"{k}\"`" for k in out["keys"])
    return out


# exercise 3: storm given a late train, then works, storm with nothing seen, tree given late without works, the rain
# network of prob-bayes-network, one coin, and the train given a tree on the track
ASK_CASES = [(_Val("PARENTS", PARENTS), _Val("TABLES", TABLES), "storm", {"late": True}),
             (_Val("PARENTS", PARENTS), _Val("TABLES", TABLES), "works", {"late": True}),
             (_Val("PARENTS", PARENTS), _Val("TABLES", TABLES), "storm", {}),
             (_Val("PARENTS", PARENTS), _Val("TABLES", TABLES), "tree", {"late": True, "works": False}),
             (_Val("RAIN_PARENTS", RAIN_PARENTS), _Val("RAIN_TABLES", RAIN_TABLES), "rain", {"grass": True}),
             (COIN_PARENTS, COIN_TABLES, "coin", {}),
             (_Val("PARENTS", PARENTS), _Val("TABLES", TABLES), "late", {"tree": True})]
_A_START = ("from prob.tools import fits, row, situations\n\n\n"
            "def ask(parents, tables, name, evidence):\n"
            "    top = 0\n"
            "    bottom = 0\n"
            "    for situation in situations(list(parents)):\n"
            "        if fits(situation, evidence):\n"
            "            p = 1\n"
            "            for node in parents:\n"
            "                p = p * ...   # one number from the table of node, for this situation\n"
            "            bottom = bottom + p\n"
            "            if situation[name]:\n"
            "                top = top + p\n"
            "    return top / bottom\n")
_A = _A_START.replace("p * ...   # one number from the table of node, for this situation",
                      "p * tables[node][row(situation, parents[node])][situation[node]]")
_A_YES = _A.replace("[situation[node]]", "[True]")
_A_SUM = _A.replace("p = p * tables", "p = p + tables")
_A_UPSIDE = _A.replace("return top / bottom", "return bottom / top")
_A_NO_ROW = _A.replace("tables[node][row(situation, parents[node])][situation[node]]", "tables[node][situation[node]]")
_A_ALL = _A.replace("row(situation, parents[node])", "row(situation, parents)")


def _key_error(e) -> bool:
    return isinstance(e, KeyError)


EXERCISES = {
    "adds_up": FunctionBox(
        name="adds_up",
        picture=adds_up_picture,
        function="adds_up",
        names={},
        start=_S_START,
        solution=_S,
        show=_show,
        visible=ADDS_CASES[:2],
        hidden=ADDS_CASES[2:],
        first=[_DOTS],
        save_as=("prob", "tables"),
        mistakes=[
            Mistake("exact", wrong=_S_EXACT,
                    en="`{call}` gives {got}, and it should give {want}: `sum` of 0.7, 0.29 and 0.01 gives 0.9999999999999999, not exactly 1. How far from 1 may a total be, with `abs(total - 1)`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `sum` van 0,7, 0,29 en 0,01 geeft 0,9999999999999999, en niet precies 1. Hoe ver van 1 mag een totaal liggen, met `abs(total - 1)`?"),
            Mistake("over", wrong=_S_OVER, state="almost",
                    en="Almost: right for a row that adds up to more than 1. But `{call}` gives {got}, and it should give {want}: this row adds up to less than 1. What does `abs` do with a total below 1?",
                    nl="Bijna: goed voor een rij met een totaal boven 1. Maar `{call}` geeft {got}, en het moet {want} zijn: deze rij telt op tot minder dan 1. Wat doet `abs` met een totaal onder 1?"),
            Mistake("flip", wrong=_S_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your condition holds for a row that does add up, so `return False` comes for the good rows. Which way round should the comparison with `1e-9` go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt voor een rij met een goed totaal, en `return False` komt bij de goede rijen. Welke kant op hoort de vergelijking met `1e-9`?"),
            Mistake("early", wrong=_S_EARLY, state="almost",
                    en="Almost: right for a table with one row. But `{call}` gives {got}, and it should give {want}: the second row of this table does not add up. Does `return True` come after the loop, or inside it?",
                    nl="Bijna: goed voor een tabel met één rij. Maar `{call}` geeft {got}, en het moet {want} zijn: de tweede rij van deze tabel telt niet op. Komt `return True` na de loop, of erin?"),
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition give `return False` for a row whose `total` lies further than `1e-9` from 1, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je voorwaarde `return False` voor een rij met een `total` verder dan `1e-9` van 1, en alleen dan?"},
            "almost": {"en": "Right for the two tables the check shows first. But `{call}` gives {got}, and it should give {want}. Does your function work for any table?",
                       "nl": "Goed voor de twee tabellen van het begin. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke tabel?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give `True` or `False`. Does it still end with `return True`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet `True` of `False` zijn. Eindigt je functie nog met `return True`?"},
            "empty": {"en": "Replace the `...` with the condition for a row that does not add up: its `total` lies further than `1e-9` from 1.",
                      "nl": "Vervang de `...` door de voorwaarde voor een rij met een verkeerd totaal: het `total` ligt verder dan `1e-9` van 1."},
            "correct": {"en": "Right in all {n} cases. Your `adds_up` is now in your project, as `{saved}`. In the picture: which tables add up?",
                        "nl": "Goed in alle {n} gevallen. Je `adds_up` staat nu in je project, als `{saved}`. In de afbeelding: welke tabellen tellen op?"},
            "kept": {"en": "Your `adds_up` is right. You changed `{saved}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
                     "nl": "Je `adds_up` klopt. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."},
        },
    ),
    "network": CodeBox(
        name="network",
        start=_N_START,
        solution=_N,
        compare=lambda got, want: problem(got) is None,
        save_as=("prob", "network"),
        first=[_DOTS],
        picture=network_picture,
        mistakes=[
            Mistake("not-a-dictionary", matches=_problem_is("not-a-dictionary"),
                    en="Your last line does not give a dictionary. Did you keep the curly brackets of `network`, with `network` on the last line?",
                    nl="Je laatste regel geeft geen dictionary. Heb je de accolades van `network` gehouden, met `network` op de laatste regel?"),
            Mistake("keys", matches=_problem_is("keys"), detail=_detail,
                    en="Your `network` has no {keys} yet. Is each key spelled as in the start of the box, between quotes, with a colon after it?",
                    nl="Je `network` heeft nog geen {keys}. Staat elke key gespeld zoals aan het begin van het vak, tussen aanhalingstekens, met een dubbele punt erachter?"),
            Mistake("parents-shape", matches=_problem_is("parents-shape"),
                    en="Under `\"parents\"` comes a dictionary from the name of every node, between quotes, to the list of its parents, such as `\"tree\": [\"storm\"]`. Does every node have a list, also an empty one `[]`?",
                    nl="Onder `\"parents\"` hoort een dictionary van de naam van elke node, tussen aanhalingstekens, naar de lijst van de ouders, zoals `\"tree\": [\"storm\"]`. Heeft elke node een lijst, ook een lege `[]`?"),
            Mistake("too-many", matches=_problem_is("too-many"), detail=_detail,
                    en="Your network has {n} nodes, and the course takes at most 12: with more, `ask` has to go through too many situations. Can you leave out the nodes that matter least?",
                    nl="Je netwerk heeft {n} nodes, en de course neemt er hoogstens 12: met meer moet `ask` te veel situaties langs. Kun je de minst belangrijke nodes weglaten?"),
            Mistake("unknown-parent", matches=_problem_is("unknown-parent"), detail=_detail,
                    en="`{parent}`, a parent of `{node}`, is not a node of your network. Is the name spelled the same in both places?",
                    nl="`{parent}`, een ouder van `{node}`, is geen node van je netwerk. Staat de naam op beide plekken hetzelfde gespeld?"),
            Mistake("twice", matches=_problem_is("twice"), detail=_detail,
                    en="The list of parents of `{node}` holds the same name twice. Which parents does `{node}` really have?",
                    nl="De lijst met ouders van `{node}` bevat dezelfde naam twee keer. Welke ouders heeft `{node}` echt?"),
            Mistake("circle", matches=_problem_is("circle"), detail=_detail,
                    en="Your arrows go round in a circle through `{node}`: `{node}` ends up as a parent of itself. In a Bayesian network the arrows never come back to where they started. Which arrow of the circle can go?",
                    nl="Je pijlen gaan in een kring rond via `{node}`: `{node}` wordt een ouder van zichzelf. In een Bayesian network komen de pijlen nooit terug bij het begin. Welke pijl van de kring kan weg?"),
            Mistake("tables-shape", matches=_problem_is("tables-shape"),
                    en="Under `\"tables\"` comes a dictionary from the name of every node to its table. Did you keep the curly brackets after `\"tables\":`?",
                    nl="Onder `\"tables\"` hoort een dictionary van de naam van elke node naar de tabel. Heb je de accolades na `\"tables\":` gehouden?"),
            Mistake("no-table", matches=_problem_is("no-table"), detail=_detail,
                    en="`{node}` has no table under `\"tables\"`. Does every node of `\"parents\"` have a table, with the same name?",
                    nl="`{node}` heeft geen tabel onder `\"tables\"`. Heeft elke node van `\"parents\"` een tabel, met dezelfde naam?"),
            Mistake("extra-table", matches=_problem_is("extra-table"), detail=_detail,
                    en="Under `\"tables\"` is a table for `{node}`, which is not a node of `\"parents\"`. Is the name spelled the same in both places?",
                    nl="Onder `\"tables\"` staat een tabel voor `{node}`, en dat is geen node van `\"parents\"`. Staat de naam op beide plekken hetzelfde gespeld?"),
            Mistake("rows", matches=_problem_is("rows"), detail=_detail,
                    en="The table of `{node}` should have {n} rows, one for every combination of the values of its parents, each a tuple such as `(True, False)`, `(True,)` or `()`. Which row is missing or different?",
                    nl="De tabel van `{node}` hoort {n} rijen te hebben, één voor elke combinatie van de waarden van de ouders, elk een tuple zoals `(True, False)`, `(True,)` of `()`. Welke rij ontbreekt of is anders?"),
            Mistake("values", matches=_problem_is("values"), detail=_detail,
                    en="Row `{row}` of the table of `{node}` should be a dictionary with a number for `True` and a number for `False`, such as `{{True: 0.3, False: 0.7}}`. What does yours hold?",
                    nl="Rij `{row}` van de tabel van `{node}` hoort een dictionary te zijn met een getal voor `True` en een getal voor `False`, zoals `{{True: 0.3, False: 0.7}}`. Wat staat er in de jouwe?"),
            Mistake("adds", matches=_problem_is("adds"), detail=_detail,
                    en="Row `{row}` of the table of `{node}` does not add up to 1, or has a number outside 0 to 1. With the number of yes, which number of no makes 1?",
                    nl="Rij `{row}` van de tabel van `{node}` telt niet op tot 1, of heeft een getal buiten 0 tot 1. Welk getal voor nee maakt samen met het getal voor ja 1?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace each `...` with the probability of no in that row: 1 minus the probability of yes in the same row.",
                      "nl": "Vervang elke `...` door de kans op nee in deze rij: 1 min de kans op ja in dezelfde rij."},
            "no_value": {"en": "The last line of the box shows nothing. Put `network` on the last line, so the check can see it.",
                         "nl": "De laatste regel van het vak laat niets zien. Zet `network` op de laatste regel, zodat de check het netwerk kan zien."},
            "wrong": {"en": "Your last line gives `{got}`, and it should be a dictionary with `\"parents\"` and `\"tables\"`.",
                      "nl": "Je laatste regel geeft `{got}`, en dat moet een dictionary zijn met `\"parents\"` en `\"tables\"`."},
            "correct": {"en": "Your network can be read, every row adds up, and it is now in your project, as `{saved}`. The numbers are yours: the check only reads whether the course can use them. In the picture: how many numbers does your network need?",
                        "nl": "Je netwerk is te lezen, elke rij telt op, en het staat nu in je project, als `{saved}`. De getallen kies je zelf: de check kijkt alleen of de course de getallen kan gebruiken. In de afbeelding: hoeveel getallen heeft je netwerk nodig?"},
            "kept": {"en": "Your network is right. You changed `{saved}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
                     "nl": "Je netwerk klopt. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."},
        },
    ),
    "ask": FunctionBox(
        name="ask",
        picture=ask_picture,
        function="ask",
        names=_TOOL_NAMES,
        start=_A_START,
        solution=_A,
        show=_show,
        visible=ASK_CASES[:1],
        hidden=ASK_CASES[1:],
        first=[_DOTS],
        save_as=("prob", "ask"),
        mistakes=[
            Mistake("yes-only", wrong=_A_YES,
                    en="`{call}` gives {got}, and it should give {want}: your code takes the number of yes of every table, even for a node whose value is `False` in this situation. Which value of the row belongs to `situation[node]`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je code neemt van elke tabel het getal voor ja, ook voor een node met de waarde `False` in deze situatie. Welke waarde van de rij hoort bij `situation[node]`?"),
            Mistake("sum", wrong=_A_SUM,
                    en="`{call}` gives {got}, and it should give {want}: the probability of a whole situation is a product of one number per table, and your code adds them up. Which operator joins the factors?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de kans op een hele situatie is een product van één getal per tabel, en je code telt de factoren op. Welke operator zet de factoren samen?"),
            Mistake("upside", wrong=_A_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: a probability above 1. Which sum belongs on top: the situations where `name` is `True`, or all of them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een kans boven 1. Welke som hoort bovenaan: de situaties waarin `name` `True` is, of alle situaties?"),
            Mistake("no-tools", error=lambda e: isinstance(e, ImportError),
                    en="Python cannot import the tools. The first line imports them with `from prob.tools import fits, row, situations`; is that line still the same as at the start of the box? Then the file `work/projects/prob/tools.py` that the course put in your project is gone or changed. The course puts the file back when you open the lesson again while it is gone; can you delete a changed one and open the lesson again?",
                    nl="Python kan de hulpfuncties niet importeren. De eerste regel importeert de hulpfuncties met `from prob.tools import fits, row, situations`; staat deze regel er nog zoals aan het begin van het vak? Dan is het bestand `work/projects/prob/tools.py` van de course weg of veranderd. De course zet het bestand terug als je de les opnieuw opent terwijl het bestand weg is; kun je een veranderd bestand verwijderen en de les opnieuw openen?"),
            Mistake("no-row", error=_key_error,
                    en="With `{call}`, your function stops with a `KeyError`: it asks a table or a row for a key that it does not have. A table first takes the row of the parents, `row(situation, parents[node])`, and then the value of the node: is that the order of your brackets?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: je functie vraagt een tabel of een rij om een onbekende key. Een tabel neemt eerst de rij van de ouders, `row(situation, parents[node])`, en dan de waarde van de node: is dat de volgorde van je haken?"),
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `p` take, for every node, `tables[node][row(situation, parents[node])][situation[node]]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt `p` voor elke node `tables[node][row(situation, parents[node])][situation[node]]`?"},
            "almost": {"en": "Right for the train with a late train. But `{call}` gives {got}, and it should give {want}. Does your function work for any question about any network?",
                       "nl": "Goed voor de trein met een late trein. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke vraag over elk netwerk?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return top / bottom`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return top / bottom`?"},
            "empty": {"en": "Replace the `...` with the number of the table of `node` for this situation: `tables[node]`, then the row of its parents, then the value of `node`.",
                      "nl": "Vervang de `...` door het getal uit de tabel van `node` voor deze situatie: `tables[node]`, dan de rij van de ouders, dan de waarde van `node`."},
            "correct": {"en": "Right in all {n} cases. Your `ask` is now in your project, as `{saved}`, and answers any question about any network. In the picture: which cause does a late train point to most?",
                        "nl": "Goed in alle {n} gevallen. Je `ask` staat nu in je project, als `{saved}`, en beantwoordt elke vraag over elk netwerk. In de afbeelding: naar welke oorzaak wijst een late trein het meest?"},
            "kept": {"en": "Your `ask` is right. You changed `{saved}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
                     "nl": "Je `ask` klopt. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."},
        },
    ),
}

CASES = [
    ("adds_up", _S, "correct", None),
    ("adds_up", _S_START, "empty", None),
    ("adds_up", _S_EXACT, "wrong", "exact"),
    ("adds_up", _S_OVER, "almost", "over"),
    ("adds_up", _S_FLIP, "wrong", "flip"),
    ("adds_up", _S_EARLY, "almost", "early"),
    ("adds_up", _S.replace("1e-9", "0.000000001"), "correct", None),
    ("adds_up", _S.replace("abs(total - 1) > 1e-9", "not 0.999999 < total < 1.000001"), "correct", None),
    ("network", _N, "correct", None),
    ("network", _N_START, "empty", None),
    ("network", _N_START.replace("False: ...}, (True, False)", "False: 0.01}, (True, False)"), "wrong", "dots-left"),
    ("network", _N_SWAP, "correct", None),   # other numbers are the learner's own
    ("network", _N.replace("False: 0.01}", "False: 1 - 0.99}"), "correct", None),
    ("network", _N_SAME, "wrong", "adds"),
    ("network", _N_ONE, "wrong", "rows"),
    ("network", _N_CIRCLE, "wrong", "circle"),
    ("network", _N_TYPO, "wrong", "unknown-parent"),
    ("network", _N.replace("\"tables\"", "\"table\""), "wrong", "keys"),
    ("network", _N.replace("        \"works\": {(): {True: 0.1, False: 0.9}},\n", ""), "wrong", "no-table"),
    ("network", _N.replace("network\n", "PARENTS = 3\n"), "wrong", "no-value"),
    ("network", _N.replace("{True: 0.8, False: 0.2}", "{\"yes\": 0.8, \"no\": 0.2}"), "wrong", "values"),
    ("network", _N.replace("[\"tree\", \"works\"]", "[\"tree\", \"tree\"]"), "wrong", "twice"),
    ("network", "network = [1, 2]\nnetwork\n", "wrong", "not-a-dictionary"),
    ("ask", _A, "correct", None),
    ("ask", _A_START, "empty", None),
    ("ask", _A_YES, "wrong", "yes-only"),
    ("ask", _A_SUM, "wrong", "sum"),
    ("ask", _A_UPSIDE, "wrong", "upside"),
    ("ask", _A_NO_ROW, "error", "no-row"),
    ("ask", _A_ALL, "error", "no-row"),
    ("ask", _A.replace("from prob.tools import fits, row, situations\n\n\n", ""), "correct", None),
    ("ask", _A.replace("from prob.tools import", "from prob.helpers import"), "error", "no-tools"),
]
