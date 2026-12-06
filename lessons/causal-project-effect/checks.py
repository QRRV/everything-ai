# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson causal-project-effect: the second step of the project prob. The learner writes a world of
causes and effects as a network in work/projects/prob/world.py, draws simulated people from it with draw, sets a cause
with intervene (to yes, to no, or by a coin), and compares within groups of a confounder with within. The report puts
the raw comparison, the comparison within groups and the experiment with a coin next to the effect built into the
tables, and saves it as work/projects/prob/report.md.

The course's world asks whether tutoring helps a student pass. Being behind makes tutoring more likely and passing less
likely, so the students with tutoring pass less often, while tutoring raises the chance to pass by 0.13. The numbers of
the world are the course's own, chosen so the association points the other way from the effect. Everything is
simulated with a fixed seed, so the learner knows the true answer. The code and the pictures are the course's own."""
import contextlib
import copy
import html
import io
import itertools
import math
from pathlib import Path

from everything_ai import chart, paths, projects, yours
from everything_ai.check import CodeBox, FunctionBox, Mistake, run_code

LANGS = ("en", "nl")
LESSON = "causal-project-effect"
STEP_ONE = "prob-project-network"
projects.provide(STEP_ONE)   # prob/tools.py (situations, fits and row), even when the first step was skipped
projects.provide(LESSON)     # prob/sim.py (order, numbers, simulate and gap)

# --- the tools in the project ------------------------------------------------------------------------------------------

_TOOLS_TEXT = (paths.LESSONS / STEP_ONE / "project" / "prob" / "tools.py").read_text(encoding="utf-8")
_SIM_TEXT = (Path(__file__).parent / "project" / "prob" / "sim.py").read_text(encoding="utf-8")
_TOOLS: dict = {}
exec(compile(_TOOLS_TEXT, "prob/tools.py", "exec"), _TOOLS)   # noqa: S102   the course's own file
_SIM: dict = {}
exec(compile(_SIM_TEXT, "prob/sim.py", "exec"), _SIM)         # noqa: S102   the course's own file
situations, fits, row = _TOOLS["situations"], _TOOLS["fits"], _TOOLS["row"]
order, numbers, simulate, gap = _SIM["order"], _SIM["numbers"], _SIM["simulate"], _SIM["gap"]

# --- the course's world: does tutoring help a student pass? -------------------------------------------------------------

PARENTS = {"behind": [], "tutoring": ["behind"], "passes": ["tutoring", "behind"]}
TABLES = {
    "behind": {(): {True: 0.3, False: 0.7}},                                         # behind with the subject
    "tutoring": {(True,): {True: 0.7, False: 0.3}, (False,): {True: 0.1, False: 0.9}},
    "passes": {(True, True): {True: 0.6, False: 0.4}, (True, False): {True: 0.95, False: 0.05},
               (False, True): {True: 0.4, False: 0.6}, (False, False): {True: 0.85, False: 0.15}},
}
WORLD = {"parents": PARENTS, "tables": TABLES}
CAUSE, EFFECT, GROUPS = "tutoring", "passes", ["behind"]
N, SEED = 5000, 215   # 5,000 simulated students; a seed whose estimates lie close to what the tables give

# the train network of prob-project-network, and one coin
TRAIN_PARENTS = {"storm": [], "tree": ["storm"], "works": [], "late": ["tree", "works"], "crowded": ["late"]}
TRAIN_TABLES = {
    "storm": {(): {True: 0.1, False: 0.9}},
    "tree": {(True,): {True: 0.3, False: 0.7}, (False,): {True: 0.01, False: 0.99}},
    "works": {(): {True: 0.1, False: 0.9}},
    "late": {(True, True): {True: 0.99, False: 0.01}, (True, False): {True: 0.9, False: 0.1},
             (False, True): {True: 0.6, False: 0.4}, (False, False): {True: 0.05, False: 0.95}},
    "crowded": {(True,): {True: 0.8, False: 0.2}, (False,): {True: 0.1, False: 0.9}},
}
TRAIN = {"parents": TRAIN_PARENTS, "tables": TRAIN_TABLES}
COIN = {"parents": {"coin": []}, "tables": {"coin": {(): {True: 0.5, False: 0.5}}}}
# the course's world written the other way round: the student who passes first, so a loop over the dict alone fails
BACKWARDS = {"parents": {"passes": ["tutoring", "behind"], "tutoring": ["behind"], "behind": []},
             "tables": {"passes": TABLES["passes"], "tutoring": TABLES["tutoring"], "behind": TABLES["behind"]}}
MAX_NODES = 12   # 4,096 situations: ask stays quick
MAX_GROUPS = 4   # at most 16 groups in the report


def draw(network, numbers):
    parents = network["parents"]
    tables = network["tables"]
    person = {}
    for node in order(parents):
        p = tables[node][row(person, parents[node])][True]
        person[node] = numbers[node] < p
    return person


def intervene(network, cause, p):
    parents = dict(network["parents"])
    tables = dict(network["tables"])
    parents[cause] = []
    tables[cause] = {(): {True: p, False: 1 - p}}
    return {"parents": parents, "tables": tables}


def within(people, cause, effect, confounders):
    total = 0
    for values in situations(confounders):
        group = [person for person in people if fits(person, values)]
        total = total + len(group) / len(people) * gap(group, cause, effect)
    return total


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


def built_in(world, cause, effect, ask_fn=ask, intervene_fn=intervene) -> float:
    """The effect built into the tables: the probability of effect when everyone gets cause, minus when nobody does."""
    yes, no = intervene_fn(world, cause, 1.0), intervene_fn(world, cause, 0.0)
    return ask_fn(yes["parents"], yes["tables"], effect, {}) - ask_fn(no["parents"], no["tables"], effect, {})


def adds_up(table):
    for combination in table:
        values = table[combination].values()
        if min(values) < 0 or max(values) > 1:
            return False
        if abs(sum(values) - 1) > 1e-9:
            return False
    return True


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
    """What is wrong with a network, as (key, details), or None when the course can use it (as in
    prob-project-network): "parents", from every name to the list of its parents, and "tables", from every name to its
    table, with a row for every combination of the values of its parents and numbers of True and False that add up to 1."""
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
        for r, values in table.items():
            if not isinstance(values, dict) or set(values) != {True, False} or not all(
                    isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
                    for v in values.values()):
                return ("values", {"node": n, "row": r})
        if not adds_up(table):
            bad = next(r for r in table if not adds_up({r: table[r]}))
            return ("adds", {"node": n, "row": bad})
    return None


# --- the course's simulated students -----------------------------------------------------------------------------------

PEOPLE = simulate(WORLD, draw, N, SEED)                               # the world as it is
COIN_PEOPLE = simulate(intervene(WORLD, CAUSE, 0.5), draw, N, SEED)   # the same numbers, tutoring by a coin
TRAIN_PEOPLE = simulate(TRAIN, draw, 2000, 9)
RAW = gap(PEOPLE, CAUSE, EFFECT)                  # −0.107: the students with tutoring pass less often
WITHIN = within(PEOPLE, CAUSE, EFFECT, GROUPS)    # 0.134
BY_COIN = gap(COIN_PEOPLE, CAUSE, EFFECT)          # 0.130
BUILT_IN = built_in(WORLD, CAUSE, EFFECT)         # 0.845 − 0.715 = 0.13


def share(people, effect, where=None) -> float:
    """The share of people with effect True, among those that fit `where`."""
    some = [p for p in people if fits(p, where or {})]
    return sum(p[effect] for p in some) / len(some)


def group_gap(people, cause, effect, values: dict) -> tuple:
    """The gap within one group, and the group's share of all people."""
    some = [p for p in people if fits(p, values)]
    return gap(some, cause, effect), len(some) / len(people)


# the worked example: one student drawn by hand, from five random numbers
ONE = {"behind": 0.12, "tutoring": 0.62, "passes": 0.55}


def example_values() -> list:
    """What the worked example prints: behind, tutoring and passes, then tutoring and passes when a coin decides."""
    behind = ONE["behind"] < TABLES["behind"][()][True]
    tutoring = ONE["tutoring"] < TABLES["tutoring"][(behind,)][True]
    passes = ONE["passes"] < TABLES["passes"][(tutoring, behind)][True]
    coin = ONE["tutoring"] < 0.5
    coin_passes = ONE["passes"] < TABLES["passes"][(coin, behind)][True]
    return [behind, tutoring, passes, coin, coin_passes]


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
    return number(100 * p, lang, 1) + " %"


def thousands(n: int, lang: str) -> str:
    """A whole number with thousands separators: 5,000, in Dutch 5.000."""
    out = f"{n:,}"
    return out.replace(",", ".") if lang == "nl" else out


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


WORDS = {
    "en": {"yes": "yes", "no": "no", "difference": "difference in the share that is yes", "share": "share of yes",
           "cause": "cause", "effect": "effect", "group": "groups"},
    "nl": {"yes": "ja", "no": "nee", "difference": "verschil in het aandeel ja", "share": "aandeel ja",
           "cause": "oorzaak", "effect": "gevolg", "group": "groepen"},
}

W = 330
BOX_H, ROW_GAP, BOX_GAP, PER_ROW = 46, 34, 8, 4


def _depths(parents: dict) -> dict:
    """The longest path of arrows from a node without parents to each node. Assumes no circle."""
    out: dict = {}

    def depth(n):
        if n not in out:
            out[n] = 1 + max((depth(p) for p in parents[n]), default=-1)
        return out[n]

    for n in parents:
        depth(n)
    return out


def _rows(parents: dict) -> dict:
    """The row of each node in the picture: its depth, except that a node without parents sits just above its
    highest child, so that its arrows never pass behind another box."""
    d = _depths(parents)
    out = dict(d)
    for n, ps in parents.items():
        children = [d[c] for c, cps in parents.items() if n in cps]
        if not ps and children:
            out[n] = min(children) - 1
    return out


def _crosses(a: tuple, b: tuple, box: tuple) -> bool:
    """Whether the straight line from a to b passes through a box (x, y, width), with a little room around it."""
    (x1, y1), (x2, y2) = a, b
    x, y, bw = box
    for k in range(1, 40):
        t = k / 40
        px, py = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
        if x - 6 <= px <= x + bw + 6 and y - 2 <= py <= y + BOX_H + 2:
            return True
    return False


def _layout(parents: dict) -> dict:
    """Where each node goes: rows from _rows, at most four boxes in a row, centered. An arrow that skips a row and
    would run through a box there moves the row of that box to one side and the row of its start to the other, a few
    times if needed. name -> (x, y, width)."""
    d = _rows(parents)
    rows: list = []
    for level in range(max(d.values()) + 1):
        names = [n for n in parents if d[n] == level]
        rows += [names[i:i + PER_ROW] for i in range(0, len(names), PER_ROW)]
    out, row_of = {}, {}
    for k, names in enumerate(rows):
        bw = min(104.0, (W - BOX_GAP * (len(names) - 1)) / len(names))
        x0 = (W - len(names) * bw - BOX_GAP * (len(names) - 1)) / 2
        for i, n in enumerate(names):
            out[n], row_of[n] = [x0 + i * (bw + BOX_GAP), 4 + k * (BOX_H + ROW_GAP), bw], k

    def shift(k, dx):
        """Moves a whole row sideways, as far as the picture allows."""
        lo, hi = min(out[n][0] for n in rows[k]), max(out[n][0] + out[n][2] for n in rows[k])
        dx = max(-lo, min(W - hi, dx))
        for n in rows[k]:
            out[n][0] += dx

    for _ in range(8):
        moved = False
        for n, ps in parents.items():
            for p in ps:
                for m, box in out.items():
                    if m in (n, p) or not out[p][1] < box[1] < out[n][1]:
                        continue
                    a = (out[p][0] + out[p][2] / 2, out[p][1] + BOX_H)
                    b = (out[n][0] + out[n][2] / 2, out[n][1])
                    if _crosses(a, b, tuple(box)):
                        t = (box[1] + BOX_H / 2 - a[1]) / (b[1] - a[1])
                        side = 1 if box[0] + box[2] / 2 > a[0] + t * (b[0] - a[0]) else -1   # away from the arrow
                        shift(row_of[m], side * 0.3 * box[2])
                        shift(row_of[p], -side * 0.3 * out[p][2])
                        moved = True
        if not moved:
            break
    return {n: tuple(v) for n, v in out.items()}


def _arrow(a: tuple, b: tuple) -> str:
    (x1, y1), (x2, y2) = a, b
    dist = max(math.hypot(x2 - x1, y2 - y1), 1)
    ux, uy = (x2 - x1) / dist, (y2 - y1) / dist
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
    a name to ("bar", p) for the share of yes in blue, or ("label", words, filled) for a word under the name, in a box
    filled gray when `filled`."""
    at = _layout(parents)
    parts = []
    for n, ps in parents.items():
        x, y, bw = at[n]
        for p in ps:
            px, py, pw = at[p]
            parts.append(_arrow((px + pw / 2, py + BOX_H), (x + bw / 2, y)))
    for n in parents:
        x, y, bw = at[n]
        kind, *value = inside.get(n, ("label", "", False))
        filled = kind == "label" and value[1]
        fill = "color-mix(in srgb, var(--ea-data) 22%, var(--ea-page))" if filled else "var(--ea-page)"
        parts.append(f'<rect x="{x + 0.75:.1f}" y="{y + 0.75:.1f}" width="{bw - 1.5:.1f}" height="{BOX_H - 1.5}" rx="6" '
                     f'style="fill:{fill};stroke:var(--ea-ink);stroke-width:1.5"/>')
        parts.append(f'<text x="{x + bw / 2:.1f}" y="{y + 17}" style="font-size:12px;font-weight:600;fill:var(--ea-ink);'
                     f'text-anchor:middle">{html.escape(_fit(n, bw))}</text>')
        if kind == "bar":
            p = min(max(value[0], 0.0), 1.0)
            bar = max(bw - 60, 14)
            parts.append(f'<rect x="{x + 6:.1f}" y="{y + 26}" width="{bar:.1f}" height="10" rx="2" style="fill:var(--ea-inset);'
                         f'stroke:var(--ea-line);stroke-width:1"/>'
                         f'<rect x="{x + 6:.1f}" y="{y + 26}" width="{bar * p:.1f}" height="10" rx="2" style="fill:var(--ea-pred)"/>'
                         f'<text x="{x + bw - 5:.1f}" y="{y + 35}" style="font-size:11px;fill:var(--ea-ink);'
                         f'text-anchor:end;font-variant-numeric:tabular-nums">{html.escape(percent(value[0], lang))}</text>')
        elif value[0]:
            parts.append(f'<text x="{x + bw / 2:.1f}" y="{y + 35}" style="font-size:11px;fill:var(--ea-ink-2);'
                         f'text-anchor:middle">{html.escape(_fit(value[0], bw))}</text>')
    h = max(y + BOX_H for x, y, bw in at.values()) + 4
    return (f'<svg viewBox="0 0 {W} {h:.0f}" role="img" aria-label="{html.escape(alt)}" style="width:100%;'
            f'max-width:{W}px;height:auto;font-family:var(--ea-font-ui)">{"".join(parts)}</svg>')


def beliefs(world: dict, ask_fn=ask) -> dict:
    """The probability of yes of every node of a world, with nothing seen: the inside of network_svg."""
    parents, tables = world["parents"], world["tables"]
    return {n: ("bar", ask_fn(parents, tables, n, {})) for n in parents}


IDEA_TEXT = {
    "en": {"title": "Two worlds from one table",
           "as_is": "The world as it is:",
           "coin": "The experiment: a coin decides who gets tutoring.",
           "alt_as_is": "Three boxes: behind, tutoring and passes. Arrows from behind to tutoring, from behind to passes and from tutoring to passes. Blue bars: behind 30 %, tutoring 28 %, passes 76.4 %.",
           "alt_coin": "The same three boxes without the arrow from behind to tutoring. Blue bars: behind 30 %, tutoring 50 %, passes 78 %.",
           "note": "Blue: the share of yes that each world gives a node. In the experiment the arrow into `tutoring` is gone: being behind no longer changes who gets tutoring."},
    "nl": {"title": "Twee werelden uit één tabel",
           "as_is": "De wereld zonder experiment:",
           "coin": "Het experiment: een munt beslist wie bijles krijgt.",
           "alt_as_is": "Drie vakken: behind, tutoring en passes. Pijlen van behind naar tutoring, van behind naar passes en van tutoring naar passes. Blauwe balken: behind 30 %, tutoring 28 %, passes 76,4 %.",
           "alt_coin": "Dezelfde drie vakken zonder de pijl van behind naar tutoring. Blauwe balken: behind 30 %, tutoring 50 %, passes 78 %.",
           "note": "Blauw: het aandeel ja dat elke wereld een node geeft. In het experiment is de pijl naar `tutoring` weg: achterlopen verandert niet meer wie bijles krijgt."},
}


def idea_html(lang: str) -> str:
    lang = _lang(lang)
    t = IDEA_TEXT[lang]
    coin = intervene(WORLD, CAUSE, 0.5)
    body = (_note(t["as_is"]) + network_svg(PARENTS, beliefs(WORLD), lang, t["alt_as_is"])
            + _note(t["coin"]) + network_svg(coin["parents"], beliefs(coin), lang, t["alt_coin"]) + _note(t["note"]))
    return yours.figure(t["title"], body, alt=t["title"])


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together
REPORT_SECONDS = 10   # what the functions of the project get for the report together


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


def _bars(rows: list, values: list, lang: str, solid: list, marks: list | None = None) -> chart.Panel:
    """Horizontal bars of differences, one row each from the top, with the row's name above its bar and the value just
    past its end; the value of a bar to the left of 0 sits just right of 0. A short dashed mark on a row at its entry of
    marks, if any. A value beyond ±1 gets a bar to the edge."""
    shown = [min(max(v, -1.0), 1.0) for v in values]
    marks = marks or [None] * len(rows)
    seen_ = shown + [m for m in marks if m is not None]
    lo = min([0.0] + seen_) - 0.04
    hi = max([0.2] + seen_) * 1.55 + 0.06
    room = (hi - lo) * 0.02
    k = len(rows)
    p = chart.Panel((lo, hi), (0.3, k + 0.85), xlabel=WORDS[lang]["difference"], yticks=[])
    for i, (v, full, mark) in enumerate(zip(shown, solid, marks)):
        y = k - i
        p.rect(min(0.0, v), y - 0.18, max(0.0, v), y + 0.18, "ink" if full else "ink-3", solid=full)
        if mark is not None:
            p.line([mark, mark], [y - 0.24, y + 0.24], "ink-2", 1.6, dashed=True)
    for i, (name, v, mark) in enumerate(zip(rows, shown, marks)):
        y = k - i
        label = number(values[i], lang, 3)
        at = max(v, 0.0) + room * 1.5
        wide = len(label) * 0.028 * (hi - lo)   # about how much of the axis the value takes
        if mark is not None and at - room * 1.5 <= mark <= at + wide + room:   # the value clear of the dashed mark
            at = mark + room * 1.5
        p.text(lo, y + 0.5, name, "ink-2", anchor="start", halo=True)
        p.text(at, y, label, "ink", anchor="start", halo=True)
    return p


def _share_bars(rows: list, values: list, marks: list, lang: str) -> chart.Panel:
    """Horizontal bars of shares between 0 and 1, gray for what is counted in the data, with a dashed mark at the
    share the tables give."""
    k = len(rows)
    p = chart.Panel((0.0, 1.32), (0.3, k + 0.85), xlabel=WORDS[lang]["share"], yticks=[])
    for i, (v, mark) in enumerate(zip(values, marks)):
        y = k - i
        p.rect(0.0, y - 0.18, min(max(v, 0.0), 1.0), y + 0.18, "data", solid=True)
        p.line([mark, mark], [y - 0.26, y + 0.26], "ink-2", 1.6, dashed=True)
    for i, (name, v) in enumerate(zip(rows, values)):
        y = k - i
        p.text(0.0, y + 0.5, name, "ink-2", anchor="start", halo=True)
        p.text(max(min(v, 1.0), marks[i]) + 0.03, y, percent(v, lang), "ink", anchor="start", halo=True)
    return p


# --- the pictures under the checks -------------------------------------------------------------------------------------

NUMBERS = numbers(list(PARENTS), N, SEED)   # the random numbers of the course's students, one dict per student
FIRST = 5                                   # the students the picture of draw lists one by one

PICTURE_TEXT = {
    "en": {
        "world": {"title": "Your world",
                  "alt": "Your world as boxes in rows, with an arrow from every parent to its child, and in each box a blue bar: how often the node is yes.",
                  "head": "Blue: how often your world makes each node yes, worked out from the tables.",
                  "say": "{n} nodes and {k} arrows.",
                  "none": "Your world cannot be drawn yet: what the check says comes first."},
        "draw": {"title": "Your draw, 5,000 times",
                 "alt": "A table of the first five students your draw made, then a gray bar for each node: the share of the 5,000 students with yes, with a dashed mark at the share the tables give.",
                 "head": "Your first five students:",
                 "bars": "Gray: the share of yes among the 5,000 students of your `draw`. Dashed: the share the tables give.",
                 "say": "Of your students with tutoring, {a} pass; of those without, {b}.",
                 "none": "Your `draw` stops with an error, takes too long or gives no student with yes or no for every node: there is nothing to draw yet."},
        "intervene": {"title": "Your intervene, with a coin",
                      "alt": "The course's world after your intervene with tutoring and 0.5, and a blue bar in every box: how often the node is yes.",
                      "head": "The course's world after `intervene(WORLD, \"tutoring\", 0.5)`. Blue: how often each node is yes.",
                      "say": "With your `intervene`, `passes` is yes for {a} when everyone gets tutoring, and for {b} when nobody does: the effect built in is {e}.",
                      "still": "The arrow from `behind` into `tutoring` is still there: does the cause lose its parents?",
                      "none": "Your `intervene` stops with an error, takes too long or gives a world the course cannot use: there is nothing to draw yet."},
        "within": {"title": "Your within, on 5,000 students",
                   "alt": "Four bars: the gap among the students behind alone, among the rest alone, your within with the groups of behind, and your within with no groups. Dashed: the effect built in for each row.",
                   "head": "Open: one group alone, or everyone at once. Filled: your `within` with the groups of `behind`. Dashed: the effect built in.",
                   "rows": ["the students behind alone", "the rest alone", "your within: groups of behind", "your within: no groups"],
                   "same": "Your `within` gives {w} within the groups of `behind`, close to the 0.130 built in, and {r} with no groups: the raw comparison.",
                   "other": "Your `within` gives {w} within the groups of `behind` and {r} with no groups, where the course's gives {cw} and {cr}.",
                   "none": "Your `within` stops with an error, takes too long or gives no number: there is nothing to draw yet."},
    },
    "nl": {
        "world": {"title": "Je wereld",
                  "alt": "Je wereld als vakken in rijen, met een pijl van elke ouder naar het kind, en in elk vak een blauwe balk: hoe vaak de node ja is.",
                  "head": "Blauw: hoe vaak je wereld elke node ja maakt, berekend uit de tabellen.",
                  "say": "{n} nodes en {k} pijlen.",
                  "none": "Er is nog geen wereld om te tekenen: eerst wat de check zegt."},
        "draw": {"title": "Je draw, 5.000 keer",
                 "alt": "Een tabel met de eerste vijf leerlingen van je draw, dan een grijze balk voor elke node: het aandeel van de 5.000 leerlingen met ja, met een streepjeslijn bij het aandeel volgens de tabellen.",
                 "head": "Je eerste vijf leerlingen:",
                 "bars": "Grijs: het aandeel ja onder de 5.000 leerlingen van je `draw`. Gestreept: het aandeel volgens de tabellen.",
                 "say": "Van je leerlingen met bijles slaagt {a}; van de leerlingen zonder bijles {b}.",
                 "none": "Je `draw` stopt met een fout, duurt te lang of geeft geen leerling met ja of nee voor elke node: er valt nog niets te tekenen."},
        "intervene": {"title": "Je intervene, met een munt",
                      "alt": "De wereld van de course na je intervene met tutoring en 0,5, en een blauwe balk in elk vak: hoe vaak de node ja is.",
                      "head": "De wereld van de course na `intervene(WORLD, \"tutoring\", 0.5)`. Blauw: hoe vaak elke node ja is.",
                      "say": "Met je `intervene` is `passes` ja voor {a} als iedereen bijles krijgt, en voor {b} als niemand bijles krijgt: het ingebouwde effect is {e}.",
                      "still": "De pijl van `behind` naar `tutoring` staat er nog: raakt de oorzaak de ouders kwijt?",
                      "none": "Je `intervene` stopt met een fout, duurt te lang of geeft een wereld waar de course niets mee kan: er valt nog niets te tekenen."},
        "within": {"title": "Je within, op 5.000 leerlingen",
                   "alt": "Vier balken: het verschil bij alleen de leerlingen met een achterstand, bij alleen de rest, je within met de groepen van behind, en je within zonder groepen. Gestreept: het ingebouwde effect voor elke rij.",
                   "head": "Open: één groep alleen, of iedereen tegelijk. Gevuld: je `within` met de groepen van `behind`. Gestreept: het ingebouwde effect.",
                   "rows": ["alleen de leerlingen met achterstand", "alleen de rest", "je within: groepen van behind", "je within: geen groepen"],
                   "same": "Je `within` geeft {w} binnen de groepen van `behind`, dicht bij het ingebouwde 0,130, en {r} zonder groepen: de ruwe vergelijking.",
                   "other": "Je `within` geeft {w} binnen de groepen van `behind` en {r} zonder groepen, en de within van de course geeft {cw} en {cr}.",
                   "none": "Je `within` stopt met een fout, duurt te lang of geeft geen getal: er valt nog niets te tekenen."},
    },
}


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"], _LOSS_UI), alt=w["title"])


def world_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["world"]
    head = _note(w["head"])
    run_ = seen.mine
    got = run_.value if run_ is not None else None
    if problem(got) is not None:
        return _none(w, head)
    inside = beliefs(got)
    svg = network_svg(got["parents"], inside, lang, w["alt"])
    say = w["say"].format(n=len(got["parents"]), k=sum(len(ps) for ps in got["parents"].values()))
    return yours.figure(w["title"], head + svg + _note(say), alt=w["title"])


def _person(v) -> bool:
    """Whether v is a student the course can use: a dict with yes or no for every node of the course's world."""
    return isinstance(v, dict) and set(v) == set(PARENTS) and all(x is True or x is False for x in map(_yes_no, v.values()))


def _yes_no(x):
    """True or False for a value that is one, also NumPy's; None otherwise."""
    if isinstance(x, bool):
        return x
    if type(x).__name__ == "bool_":
        return bool(x)
    return None


def _people_table(people: list, lang: str) -> str:
    names = list(PARENTS)
    head = "".join(f'<th style="padding:0.1rem 0.6rem 0.1rem 0;text-align:left;font-weight:600;color:var(--ea-ink-2)">'
                   f'{html.escape(n)}</th>' for n in names)
    rows = []
    for person in people:
        cells = "".join(f'<td style="padding:0.1rem 0.6rem 0.1rem 0;color:var(--ea-ink)">'
                        f'{WORDS[lang]["yes" if _yes_no(person[n]) else "no"]}</td>' for n in names)
        rows.append(f"<tr>{cells}</tr>")
    return (f'<table style="border-collapse:collapse;font-family:var(--ea-font-ui);font-size:0.85rem;max-width:330px">'
            f'<tr>{head}</tr>{"".join(rows)}</table>')


def draw_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["draw"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)

    def run_all():
        world = copy.deepcopy(WORLD)
        return [fn(world, dict(x)) for x in NUMBERS]

    got = _call(run_all)
    if not isinstance(got, list) or not all(_person(g) for g in got):
        return _none(w, head)
    people = [{n: _yes_no(v) for n, v in g.items()} for g in got]
    shares = [share(people, n) for n in PARENTS]
    marks = [ask(PARENTS, TABLES, n, {}) for n in PARENTS]
    p = _share_bars(list(PARENTS), shares, marks, lang)
    a, b = (percent(share(people, EFFECT, {CAUSE: v}), lang) if any(q[CAUSE] is v for q in people) else "–"
            for v in (True, False))
    body = (head + _people_table(people[:FIRST], lang) + _note(w["bars"]) + _svg([p], w["alt"], lang, height=230)
            + _note(w["say"].format(a=a, b=b)))
    return yours.figure(w["title"], body, alt=w["title"])


def intervene_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["intervene"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [fn(copy.deepcopy(WORLD), CAUSE, p) for p in (0.5, 1.0, 0.0)])
    if not isinstance(got, list) or any(problem(g) is not None for g in got):
        return _none(w, head)
    coin, yes, no = got
    svg = network_svg(coin["parents"], beliefs(coin), lang, w["alt"])
    a, b = ask(yes["parents"], yes["tables"], EFFECT, {}), ask(no["parents"], no["tables"], EFFECT, {})
    say = _note(w["say"].format(a=percent(a, lang), b=percent(b, lang), e=number(a - b, lang, 3)))
    if list(coin["parents"][CAUSE]):
        say += _note(w["still"], _LOSS_UI)
    return yours.figure(w["title"], head + svg + say, alt=w["title"])


GROUP_GAPS = [group_gap(PEOPLE, CAUSE, EFFECT, {"behind": v}) for v in (True, False)]   # (gap, share) per group
GROUP_TRUE = [TABLES["passes"][(True, v)][True] - TABLES["passes"][(False, v)][True] for v in (True, False)]   # 0.2, 0.1


def within_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["within"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    got = _call(lambda: [_finite(fn([dict(p) for p in PEOPLE], CAUSE, EFFECT, list(g))) for g in (GROUPS, [])])
    if not isinstance(got, list) or None in got:
        return _none(w, head)
    values = [GROUP_GAPS[0][0], GROUP_GAPS[1][0]] + got
    p = _bars(w["rows"], values, lang, [False, False, True, False], GROUP_TRUE + [BUILT_IN, BUILT_IN])
    same = math.isclose(got[0], WITHIN, abs_tol=1e-9) and math.isclose(got[1], RAW, abs_tol=1e-9)
    say = w["same" if same else "other"].format(w=number(got[0], lang, 3), r=number(got[1], lang, 3),
                                                 cw=number(WITHIN, lang, 3), cr=number(RAW, lang, 3))
    return yours.figure(w["title"], head + _svg([p], w["alt"], lang, height=300) + _note(say), alt=w["title"])


# --- what your project can do now: the report --------------------------------------------------------------------------

REPORT = "report.md"
MODULES = ("world", "draw", "intervene", "within", "ask")   # ask is the one of the first step


def project_parts() -> dict:
    """The world of prob/world.py and the functions of prob/draw.py, prob/intervene.py, prob/within.py and prob/ask.py
    when they are there and work, else the course's: a dict with which of them are yours, and the files of yours that
    the course cannot use."""
    out = {"world": WORLD, "draw": draw, "intervene": intervene, "within": within, "ask": ask, "yours": [], "broken": []}
    for module in MODULES:
        if not (projects.folder() / "prob" / f"{module}.py").exists():
            continue
        got = run_code(f"from prob.{module} import {module}")
        value = got.names.get(module)
        good = got.error is None and (problem(value) is None if module == "world" else callable(value))
        if good:
            out[module] = value
            out["yours"].append(module)
        else:
            out["broken"].append(f"work/projects/prob/{module}.py")
    return out


def report_choices() -> dict:
    """The nodes of the project's world, and what the three menus of the report start on: tutoring, passes and behind
    in the course's world; in a world of your own, the last node as the effect, the parent of it with the most parents
    as the cause, and the parents of the cause as the groups."""
    parents = project_parts()["world"]["parents"]
    names = list(parents)
    if {CAUSE, EFFECT, *GROUPS} <= set(names):
        return {"names": names, "cause": CAUSE, "effect": EFFECT, "groups": list(GROUPS)}
    effect = order(parents)[-1]
    candidates = list(parents[effect]) or [n for n in names if n != effect]
    cause = max(candidates, key=lambda n: len(parents[n])) if candidates else effect
    groups = [g for g in parents[cause] if g != effect][:MAX_GROUPS]
    return {"names": names, "cause": cause, "effect": effect, "groups": groups}


def _as_people(got, names) -> list | None:
    """Students the course can use: a list of dicts with True or False for every node, or None."""
    if not isinstance(got, list) or not got:
        return None
    out = []
    for g in got:
        if not isinstance(g, dict) or set(g) != set(names):
            return None
        person = {n: _yes_no(v) for n, v in g.items()}
        if None in person.values():
            return None
        out.append(person)
    return out


def _number_or_nan(v) -> float | None:
    """v as a float, nan included; None when it is not a number at all."""
    if isinstance(v, bool):
        return None
    try:
        return float(v)
    except Exception:   # noqa: BLE001
        return None


def report_values(cause, effect, groups) -> dict:
    """The three estimates and the effect built in, for the project's world: the raw comparison, the comparison within
    the groups, the experiment with a coin, each with the project's functions where they work. A cause, an effect or
    groups of None are the ones the menus start on."""
    parts = project_parts()
    world = parts["world"]
    names = list(world["parents"])
    start = report_choices()
    cause = cause if cause in names else start["cause"]
    effect = effect if effect in names else start["effect"]
    out = {"parts": parts, "cause": cause, "effect": effect, "stopped": [], "dropped": [], "too_many": False,
           "same": cause == effect}
    if out["same"]:
        return out
    groups = start["groups"] if groups is None else groups
    groups = [g for g in dict.fromkeys(groups) if g in names]
    out["dropped"] = [g for g in groups if g in (cause, effect)]
    groups = [g for g in groups if g not in (cause, effect)]
    if len(groups) > MAX_GROUPS:
        groups, out["too_many"] = groups[:MAX_GROUPS], True
    out["groups"] = groups

    def set_cause(p):
        got = _call(lambda: parts["intervene"](copy.deepcopy(world), cause, p), REPORT_SECONDS)
        if problem(got) is not None:
            out["stopped"].append("intervene")
            got = intervene(world, cause, p)
        return got

    def people_of(network):
        got = _as_people(_call(lambda: simulate(copy.deepcopy(network), parts["draw"], N, SEED), REPORT_SECONDS), names)
        if got is None:
            out["stopped"].append("draw")
            got = simulate(network, draw, N, SEED)
        return got

    coin_world, yes, no = set_cause(0.5), set_cause(1.0), set_cause(0.0)
    built = _call(lambda: [_finite(parts["ask"](copy.deepcopy(w["parents"]), copy.deepcopy(w["tables"]), effect, {}))
                           for w in (yes, no)], REPORT_SECONDS)
    if not isinstance(built, list) or None in built:
        out["stopped"].append("ask")
        built = [ask(w["parents"], w["tables"], effect, {}) for w in (yes, no)]
    out["built"] = built[0] - built[1]
    people, coin_people = people_of(world), people_of(coin_world)
    out["raw"] = gap(people, cause, effect)
    out["coin"] = gap(coin_people, cause, effect)
    got = _number_or_nan(_call(lambda: parts["within"]([dict(p) for p in people], cause, effect, list(groups)),
                               REPORT_SECONDS))
    course = within(people, cause, effect, groups)
    if got is None or (math.isnan(got) and not math.isnan(course)):
        out["stopped"].append("within")
        got = course
    out["within"] = got
    out["stopped"] = list(dict.fromkeys(out["stopped"]))
    return out


REPORT_TEXT = {
    "en": {"title": "Association or cause?",
           "alt": "Your world with the cause, the effect and the groups marked, then three bars: the raw comparison, the comparison within the groups and the experiment with a coin, with a dashed mark at the effect built in.",
           "rows": ["raw comparison", "within groups of {groups}", "within, with no groups", "experiment with a coin"],
           "head": "Open: the raw comparison. Filled: within the groups, and the experiment. Dashed: the effect built into your tables, {built}.",
           "off": "Off by: the raw comparison {raw}, within the groups {within}, the experiment {coin}.",
           "closest": "Closest to the effect built in: {name}.",
           "names": {"raw": "the raw comparison", "within": "within the groups", "coin": "the experiment with a coin"},
           "nan": "Within the groups there is nothing to compare: some group has nobody with `{cause}`, or nobody without it.",
           "same": "The cause and the effect are the same node: pick two different nodes.",
           "dropped": "Left out of the groups: {names}, the cause or the effect itself.",
           "too_many": "The report takes at most four groups at once: it uses the first four.",
           "yours": "Yours, from `work/projects/prob/`: {names}.",
           "course": "The course's, since yours is not in your project yet: {names}.",
           "broken": "The course cannot use {files}, so it uses its own version instead. What does the check of that exercise say?",
           "stopped": "Your {names} stopped with an error, took too long or gave nothing the course can use, so the course's took over.",
           "file_title": "# Association or cause?",
           "file_world": "World: `work/projects/prob/world.py`{course}, {n} simulated people, seed {seed}.",
           "file_course": " (the course's world, since yours is not in your project yet)",
           "file_question": "Cause: `{cause}`. Effect: `{effect}`. Compared within groups of: {groups}.",
           "file_none": "nothing",
           "file_head": "| Estimate | Effect | Off by |",
           "file_built": "| Built into the tables | {built} | |",
           "file_closest": "Closest to the effect built in: {name}.",
           "file_nan": "nothing to compare"},
    "nl": {"title": "Verband of oorzaak?",
           "alt": "Je wereld met de oorzaak, het gevolg en de groepen gemarkeerd, dan drie balken: de ruwe vergelijking, de vergelijking binnen de groepen en het experiment met een munt, met een streepjeslijn bij het ingebouwde effect.",
           "rows": ["ruwe vergelijking", "binnen groepen van {groups}", "binnen, zonder groepen", "experiment met een munt"],
           "head": "Open: de ruwe vergelijking. Gevuld: binnen de groepen, en het experiment. Gestreept: het effect in je tabellen, {built}.",
           "off": "Afwijking: de ruwe vergelijking {raw}, binnen de groepen {within}, het experiment {coin}.",
           "closest": "Het dichtst bij het ingebouwde effect: {name}.",
           "names": {"raw": "de ruwe vergelijking", "within": "binnen de groepen", "coin": "het experiment met een munt"},
           "nan": "Binnen de groepen valt niets te vergelijken: een groep heeft niemand met `{cause}`, of niemand zonder.",
           "same": "De oorzaak en het gevolg zijn dezelfde node: kies twee verschillende nodes.",
           "dropped": "Weggelaten uit de groepen: {names}, de oorzaak of het gevolg zelf.",
           "too_many": "Het verslag neemt hoogstens vier groepen tegelijk: het gebruikt de eerste vier.",
           "yours": "Van jou, uit `work/projects/prob/`: {names}.",
           "course": "Van de course, want je eigen versie staat nog niet in je project: {names}.",
           "broken": "De course kan {files} niet gebruiken, en gebruikt in plaats daarvan de eigen versie. Wat zegt de check van deze oefening?",
           "stopped": "Je {names} stopte met een fout, duurde te lang of gaf niets bruikbaars, en de course nam het over.",
           "file_title": "# Verband of oorzaak?",
           "file_world": "Wereld: `work/projects/prob/world.py`{course}, {n} gesimuleerde mensen, seed {seed}.",
           "file_course": " (de wereld van de course, want je eigen wereld staat nog niet in je project)",
           "file_question": "Oorzaak: `{cause}`. Gevolg: `{effect}`. Vergeleken binnen groepen van: {groups}.",
           "file_none": "niets",
           "file_head": "| Schatting | Effect | Afwijking |",
           "file_built": "| Ingebouwd in de tabellen | {built} | |",
           "file_closest": "Het dichtst bij het ingebouwde effect: {name}.",
           "file_nan": "niets te vergelijken"},
}


def _codes(names: list) -> str:
    return ", ".join(f"`{n}`" for n in names)


def _estimates(v: dict) -> list:
    """(key, value) of the three estimates, nan included."""
    return [("raw", v["raw"]), ("within", v["within"]), ("coin", v["coin"])]


def _closest(v: dict):
    found = [(abs(x - v["built"]), k) for k, x in _estimates(v) if math.isfinite(x)]
    return min(found)[1] if found else None


def _sources(v: dict, lang: str) -> str:
    w = REPORT_TEXT[lang]
    parts = v["parts"]
    mine = [m for m in MODULES if m in parts["yours"]]
    course = [m for m in MODULES if m not in parts["yours"]]
    out = ""
    if mine:
        out += _note(w["yours"].format(names=_codes(mine)))
    if course:
        out += _note(w["course"].format(names=_codes(course)))
    if parts["broken"]:
        out += _note(w["broken"].format(files=_codes(parts["broken"])), _LOSS_UI)
    if v["stopped"]:
        out += _note(w["stopped"].format(names=_codes(v["stopped"])), _LOSS_UI)
    return out


def report(lang: str, cause=None, effect=None, groups=None) -> str:
    """The project's world with the cause, the effect and the groups marked, and the three estimates next to the
    effect built in."""
    lang = _lang(lang)
    w = REPORT_TEXT[lang]
    v = report_values(cause, effect, groups)
    world = v["parts"]["world"]
    if v["same"]:
        svg = network_svg(world["parents"], {}, lang, w["alt"])
        return yours.figure(w["title"], svg + _note(w["same"], _LOSS_UI) + _sources(v, lang), alt=w["title"])
    words = WORDS[lang]
    inside = {g: ("label", words["group"], True) for g in v["groups"]}
    inside |= {v["cause"]: ("label", words["cause"], False), v["effect"]: ("label", words["effect"], False)}
    svg = network_svg(world["parents"], inside, lang, w["alt"])
    rows = [w["rows"][0], w["rows"][1].format(groups=", ".join(v["groups"])) if v["groups"] else w["rows"][2], w["rows"][3]]
    values = [x if math.isfinite(x) else 0.0 for _, x in _estimates(v)]
    p = _bars(rows, values, lang, [False, True, True], [v["built"]] * 3)
    off = {k: (number(abs(x - v["built"]), lang, 3) if math.isfinite(x) else "–") for k, x in _estimates(v)}
    body = _note(w["head"].format(built=number(v["built"], lang, 3))) + svg + _svg([p], w["alt"], lang, height=230)
    body += _note(w["off"].format(**off), _LOSS_UI)
    near = _closest(v)
    if near:
        body += _note(w["closest"].format(name=w["names"][near]))
    if not math.isfinite(v["within"]):
        body += _note(w["nan"].format(cause=v["cause"]), _LOSS_UI)
    if v["dropped"]:
        body += _note(w["dropped"].format(names=_codes(v["dropped"])))
    if v["too_many"]:
        body += _note(w["too_many"])
    return yours.figure(w["title"], body + _sources(v, lang), alt=w["title"])


def report_text(lang: str, cause=None, effect=None, groups=None) -> str:
    """The report as Markdown, for work/projects/prob/report.md."""
    lang = _lang(lang)
    w = REPORT_TEXT[lang]
    v = report_values(cause, effect, groups)
    course = "" if "world" in v["parts"]["yours"] else w["file_course"]
    lines = [w["file_title"], "", w["file_world"].format(course=course, n=thousands(N, lang), seed=SEED), ""]
    if v["same"]:
        return "\n".join(lines + [w["same"], ""])
    lines += [w["file_question"].format(cause=v["cause"], effect=v["effect"],
                                        groups=_codes(v["groups"]) if v["groups"] else w["file_none"]), ""]
    lines += [w["file_head"], "|---|---|---|"]
    for key, x in _estimates(v):
        shown = number(x, lang, 3) if math.isfinite(x) else w["file_nan"]
        off = number(abs(x - v["built"]), lang, 3) if math.isfinite(x) else ""
        lines.append(f"| {w['names'][key][0].upper() + w['names'][key][1:]} | {shown} | {off} |")
    lines += [w["file_built"].format(built=number(v["built"], lang, 3)), ""]
    near = _closest(v)
    if near:
        lines += [w["file_closest"].format(name=w["names"][near]), ""]
    return "\n".join(lines)


def save(text: str) -> str:
    """Saves the report as work/projects/prob/report.md; gives back where."""
    path = projects.folder() / "prob" / REPORT
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return f"work/projects/prob/{REPORT}"


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["world", "draw", "intervene", "within", "coin"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


def _code(v) -> str:
    """A value written the way the lesson's code writes it: strings in double quotes, numbers rounded to six decimals."""
    if isinstance(v, str):
        return '"' + v + '"'
    if isinstance(v, float):
        return repr(round(v, 6) + 0.0)
    if isinstance(v, list):
        return "[" + ", ".join(_code(x) for x in v) + "]"
    if isinstance(v, tuple):
        return "(" + ", ".join(_code(x) for x in v) + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, dict):
        return "{" + ", ".join(f"{_code(k)}: {_code(x)}" for k, x in v.items()) + "}"
    return repr(v)


def _cut(text_: str, n: int = 300) -> str:
    return text_ if len(text_) <= n else text_[:n] + "…"


def _show(v):
    return _cut(_code(v))


_UNCHANGED = {"en": "the world unchanged", "nl": "de wereld zonder verandering"}


def _show_world(v):
    """A world from intervene, by what differs from the world it came from: `parents["tutoring"] = []` and the like."""
    if not (isinstance(v, dict) and set(v) == {"parents", "tables"} and isinstance(v["parents"], dict)
            and isinstance(v["tables"], dict)):
        return f"`{_show(v)}`"
    base = next((b for b in (WORLD, TRAIN) if set(b["parents"]) == set(v["parents"]) == set(v["tables"])), None)
    if base is None:
        return f"`{_show(v)}`"
    changed = []
    for n in base["parents"]:
        mine = v["parents"][n]
        if not isinstance(mine, (list, tuple)) or list(mine) != base["parents"][n]:
            changed.append(f'`parents["{n}"] = {_cut(_code(mine), 80)}`')
    for n in base["tables"]:
        if v["tables"][n] != base["tables"][n]:
            changed.append(f'`tables["{n}"] = {_cut(_code(v["tables"][n]), 120)}`')
    if not changed:
        return _UNCHANGED
    return {"en": " and ".join(changed), "nl": " en ".join(changed)}


def _same_world(got, want) -> bool:
    """The same world: the same parents, even when a list is a tuple, and the same tables, up to rounding. Two worlds
    the course cannot use are the same when they are equal, as two outcomes of known wrong versions."""
    if problem(got) is not None or problem(want) is not None:
        return got == want
    if {n: list(ps) for n, ps in got["parents"].items()} != {n: list(ps) for n, ps in want["parents"].items()}:
        return False
    if set(got["tables"]) != set(want["tables"]):
        return False
    for n, table in want["tables"].items():
        if set(got["tables"][n]) != set(table):
            return False
        for r, values in table.items():
            if any(abs(got["tables"][n][r][k] - x) > 1e-9 for k, x in values.items()):
                return False
    return True


def _close(got, want) -> bool:
    try:
        return math.isclose(float(got), float(want), abs_tol=1e-9)
    except (TypeError, ValueError):
        return False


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

_NO_TOOLS = {"en": "Python cannot import the tools. The first lines import them from `prob.sim` and `prob.tools`; are those lines still the same as at the start of the box? Then a file that the course put in your project, `work/projects/prob/sim.py` or `work/projects/prob/tools.py`, is gone or changed. The course puts a file back when you open the lesson again while it is gone; can you delete a changed one and open the lesson again?",
             "nl": "Python kan de hulpfuncties niet importeren. De eerste regels importeren de hulpfuncties uit `prob.sim` en `prob.tools`; staan deze regels er nog zoals aan het begin van het vak? Dan is een bestand van de course in je project weg of veranderd: `work/projects/prob/sim.py` of `work/projects/prob/tools.py`. De course zet een bestand terug als je de les opnieuw opent terwijl het bestand weg is; kun je een veranderd bestand verwijderen en de les opnieuw openen?"}


def _import_error(e) -> bool:
    return isinstance(e, ImportError)


def _key_error(e) -> bool:
    return isinstance(e, KeyError)


def _type_error(e) -> bool:
    return isinstance(e, TypeError)


# exercise 1: the learner's world, the course's world of tutoring to start from
_WORLD_START = (
    "world = {\n"
    "    \"parents\": {\"behind\": [], \"tutoring\": ..., \"passes\": ...},\n"
    "    \"tables\": {\n"
    "        \"behind\": {(): {True: 0.3, False: 0.7}},\n"
    "        \"tutoring\": {(True,): {True: 0.7, False: 0.3}, (False,): {True: 0.1, False: 0.9}},\n"
    "        \"passes\": {(True, True): {True: 0.6, False: 0.4}, (True, False): {True: 0.95, False: 0.05},\n"
    "                   (False, True): {True: 0.4, False: 0.6}, (False, False): {True: 0.85, False: 0.15}},\n"
    "    },\n"
    "}\n"
    "world\n")
_WORLD = (_WORLD_START.replace("\"tutoring\": ...", "\"tutoring\": [\"behind\"]")
          .replace("\"passes\": ...", "\"passes\": [\"tutoring\", \"behind\"]"))
_WORLD_SWAPPED = _WORLD.replace("[\"tutoring\", \"behind\"]", "[\"behind\", \"tutoring\"]")
_WORLD_ALONE = _WORLD.replace("\"tutoring\": [\"behind\"]", "\"tutoring\": []")
_WORLD_ONE = _WORLD.replace("[\"tutoring\", \"behind\"]", "[\"tutoring\"]")
SWAPPED = {"parents": {"behind": [], "tutoring": ["behind"], "passes": ["behind", "tutoring"]}, "tables": TABLES}


def _problem_is(*keys):
    return lambda got, text_=None: (problem(got) or ("",))[0] in keys


def _parent_count(got, text_=None) -> bool:
    """A table with rows for k parents, where the list of parents holds another number: an arrow left out or too many."""
    p = problem(got)
    if not p or p[0] != "rows":
        return False
    table = got["tables"][p[1]["node"]]
    sizes = {len(r) for r in table} if isinstance(table, dict) and all(isinstance(r, tuple) for r in table) else set()
    return len(sizes) == 1 and set(table) == _all_rows(sizes.pop())


def _detail(got, text_=None) -> dict:
    p = problem(got)
    info = dict(p[1]) if p else {}
    out = {k: _code(v) if k == "row" else v for k, v in info.items()}
    if "keys" in out:
        out["keys"] = ", ".join(f"`\"{k}\"`" for k in out["keys"])
    if p and p[0] == "rows" and _parent_count(got):
        node = info["node"]
        out["k"] = len(next(iter(got["tables"][node])))
        out["m"] = len(got["parents"][node])
    return out


# exercise 2: one student of the course's world, two more, the world written backwards, the train network of the first
# step and a single coin
D_CASES = [(_Val("WORLD", WORLD), {"behind": 0.12, "tutoring": 0.62, "passes": 0.55}),
           (_Val("WORLD", WORLD), {"behind": 0.52, "tutoring": 0.05, "passes": 0.71}),
           (_Val("WORLD", WORLD), {"behind": 0.25, "tutoring": 0.75, "passes": 0.39}),
           (_Val("BACKWARDS", BACKWARDS), {"behind": 0.12, "tutoring": 0.62, "passes": 0.55}),
           (_Val("TRAIN", TRAIN), {"storm": 0.05, "tree": 0.2, "works": 0.5, "late": 0.8, "crowded": 0.3}),
           (_Val("COIN", COIN), {"coin": 0.5})]
_D_START = ("from prob.sim import order\n"
            "from prob.tools import row\n\n\n"
            "def draw(network, numbers):\n"
            "    parents = network[\"parents\"]\n"
            "    tables = network[\"tables\"]\n"
            "    person = {}\n"
            "    for node in order(parents):\n"
            "        p = ...   # the probability that node is yes, from the row of its parents\n"
            "        person[node] = numbers[node] < p\n"
            "    return person\n")
_D = _D_START.replace("p = ...   # the probability that node is yes, from the row of its parents",
                      "p = tables[node][row(person, parents[node])][True]")
_D_NO = _D.replace("[row(person, parents[node])][True]", "[row(person, parents[node])][False]")
_D_EMPTY = _D.replace("[row(person, parents[node])]", "[()]")
_D_ALL = _D.replace("row(person, parents[node])", "row(person, parents)")
_D_WHOLE = _D.replace("[row(person, parents[node])][True]", "[row(person, parents[node])]")
_D_OWN = _D.replace("p = tables[node][row(person, parents[node])][True]", "p = numbers[node]")
_D_LOOP = _D.replace("for node in order(parents):", "for node in parents:")

# exercise 3: tutoring by a coin, for everyone and for nobody, then passing, being behind, and the late train
I_CASES = [(_Val("WORLD", WORLD), "tutoring", 0.5), (_Val("WORLD", WORLD), "tutoring", 1.0),
           (_Val("WORLD", WORLD), "tutoring", 0.0), (_Val("WORLD", WORLD), "passes", 0.25),
           (_Val("WORLD", WORLD), "behind", 0.5), (_Val("TRAIN", TRAIN), "late", 1.0)]
_I_START = ("def intervene(network, cause, p):\n"
            "    parents = dict(network[\"parents\"])\n"
            "    tables = dict(network[\"tables\"])\n"
            "    parents[cause] = ...   # no more arrows into the cause\n"
            "    tables[cause] = ...    # one row: yes with probability p\n"
            "    return {\"parents\": parents, \"tables\": tables}\n")
_I = (_I_START.replace("parents[cause] = ...   # no more arrows into the cause", "parents[cause] = []")
      .replace("tables[cause] = ...    # one row: yes with probability p", "tables[cause] = {(): {True: p, False: 1 - p}}"))
_I_KEEP = _I.replace("parents[cause] = []", "parents[cause] = network[\"parents\"][cause]")
_I_FLIP = _I.replace("{True: p, False: 1 - p}", "{True: 1 - p, False: p}")
_I_NO_ROW = _I.replace("{(): {True: p, False: 1 - p}}", "{True: p, False: 1 - p}")
_I_HALF = _I.replace("{True: p, False: 1 - p}", "{True: 0.5, False: 0.5}")
_I_YES = _I.replace("{True: p, False: 1 - p}", "{True: p}")
_I_ROWS = (_I.replace("parents[cause] = []", "parents[cause] = parents[cause]")
           .replace("tables[cause] = {(): {True: p, False: 1 - p}}",
                    "tables[cause] = {r: {True: p, False: 1 - p} for r in tables[cause]}"))

# exercise 4: within the groups of behind, then no groups, the experiment, the effect of being behind within groups
# of tutoring, and the train with two groups and with one
WI_CASES = [(_Val("PEOPLE", PEOPLE), "tutoring", "passes", ["behind"]),
            (_Val("PEOPLE", PEOPLE), "tutoring", "passes", []),
            (_Val("COIN_PEOPLE", COIN_PEOPLE), "tutoring", "passes", ["behind"]),
            (_Val("PEOPLE", PEOPLE), "behind", "passes", ["tutoring"]),
            (_Val("TRAIN_PEOPLE", TRAIN_PEOPLE), "late", "crowded", ["storm", "works"]),
            (_Val("TRAIN_PEOPLE", TRAIN_PEOPLE), "tree", "late", ["works"])]
_WI_START = ("from prob.sim import gap\n"
             "from prob.tools import fits, situations\n\n\n"
             "def within(people, cause, effect, confounders):\n"
             "    total = 0\n"
             "    for values in situations(confounders):\n"
             "        group = ...   # the people who fit these values\n"
             "        total = total + ... * gap(group, cause, effect)   # weighted by its share\n"
             "    return total\n")
_WI = (_WI_START.replace("group = ...   # the people who fit these values",
                         "group = [person for person in people if fits(person, values)]")
       .replace("total + ... * gap", "total + len(group) / len(people) * gap"))
_WI_WHOLE = _WI.replace("[person for person in people if fits(person, values)]", "people")
_WI_HALF = _WI.replace("len(group) / len(people) * gap", "0.5 * gap")
_WI_ONE = _WI.replace("len(group) / len(people) * gap", "1 * gap")
_WI_COUNT = _WI.replace("len(group) / len(people) * gap", "len(group) * gap")
_WI_FLIP = _WI.replace("len(group) / len(people) * gap", "len(people) / len(group) * gap")

_WORLD_MISTAKES = [
    Mistake("swapped", matches=lambda got, text_=None: problem(got) is None and _same_world(got, SWAPPED),
            en="Your world can be read, but the parents of `passes` are `[\"behind\", \"tutoring\"]`, while its rows were written for tutoring first: `(True, False)` was a student with tutoring who is not behind, and it now reads as a student behind without tutoring. Which order do the rows of `passes` follow?",
            nl="Je wereld is te lezen, alleen staan bij `passes` de ouders `[\"behind\", \"tutoring\"]`, en de rijen zijn geschreven met `tutoring` als eerste waarde: `(True, False)` was een leerling met bijles zonder achterstand, en leest nu als een leerling met achterstand zonder bijles. Welke volgorde volgen de rijen van `passes`?"),
    Mistake("not-a-dictionary", matches=_problem_is("not-a-dictionary"),
            en="Your last line does not give a dictionary. Did you keep the curly brackets of `world`, with `world` on the last line?",
            nl="Je laatste regel geeft geen dictionary. Heb je de accolades van `world` gehouden, met `world` op de laatste regel?"),
    Mistake("keys", matches=_problem_is("keys"), detail=_detail,
            en="Your `world` has no {keys} yet. Is each key spelled as in the start of the box, between quotes, with a colon after it?",
            nl="Je `world` heeft nog geen {keys}. Staat elke key gespeld zoals aan het begin van het vak, tussen aanhalingstekens, met een dubbele punt erachter?"),
    Mistake("parents-shape", matches=_problem_is("parents-shape"),
            en="Under `\"parents\"` comes a dictionary from the name of every node, between quotes, to the list of its parents, such as `\"tutoring\": [\"behind\"]`. Does every node have a list, also an empty one `[]`?",
            nl="Onder `\"parents\"` hoort een dictionary van de naam van elke node, tussen aanhalingstekens, naar de lijst van de ouders, zoals `\"tutoring\": [\"behind\"]`. Heeft elke node een lijst, ook een lege `[]`?"),
    Mistake("too-many", matches=_problem_is("too-many"), detail=_detail,
            en="Your world has {n} nodes, and the course takes at most 12. Can you leave out the nodes that matter least?",
            nl="Je wereld heeft {n} nodes, en de course neemt er hoogstens 12. Kun je de minst belangrijke nodes weglaten?"),
    Mistake("unknown-parent", matches=_problem_is("unknown-parent"), detail=_detail,
            en="`{parent}`, a parent of `{node}`, is not a node of your world. Is the name spelled the same in both places?",
            nl="`{parent}`, een ouder van `{node}`, is geen node van je wereld. Staat de naam op beide plekken hetzelfde gespeld?"),
    Mistake("twice", matches=_problem_is("twice"), detail=_detail,
            en="The list of parents of `{node}` holds the same name twice. Which parents does `{node}` really have?",
            nl="De lijst met ouders van `{node}` bevat dezelfde naam twee keer. Welke ouders heeft `{node}` echt?"),
    Mistake("circle", matches=_problem_is("circle"), detail=_detail,
            en="Your arrows go round in a circle through `{node}`: `{node}` ends up as a cause of itself. Which arrow of the circle can go?",
            nl="Je pijlen gaan in een kring rond via `{node}`: `{node}` wordt een oorzaak van zichzelf. Welke pijl van de kring kan weg?"),
    Mistake("tables-shape", matches=_problem_is("tables-shape"),
            en="Under `\"tables\"` comes a dictionary from the name of every node to its table. Did you keep the curly brackets after `\"tables\":`?",
            nl="Onder `\"tables\"` hoort een dictionary van de naam van elke node naar de tabel. Heb je de accolades na `\"tables\":` gehouden?"),
    Mistake("no-table", matches=_problem_is("no-table"), detail=_detail,
            en="`{node}` has no table under `\"tables\"`. Does every node of `\"parents\"` have a table, with the same name?",
            nl="`{node}` heeft geen tabel onder `\"tables\"`. Heeft elke node van `\"parents\"` een tabel, met dezelfde naam?"),
    Mistake("extra-table", matches=_problem_is("extra-table"), detail=_detail,
            en="Under `\"tables\"` is a table for `{node}`, which is not a node of `\"parents\"`. Is the name spelled the same in both places?",
            nl="Onder `\"tables\"` staat een tabel voor `{node}`, en dat is geen node van `\"parents\"`. Staat de naam op beide plekken hetzelfde gespeld?"),
    Mistake("parents-rows", matches=_parent_count, detail=_detail,
            en="Each row of the table of `{node}` is a tuple of length {k}, one value for each parent, and the list of parents of `{node}` has length {m}. Which nodes have an arrow into `{node}`, in the order of the values in its rows?",
            nl="Elke rij van de tabel van `{node}` is een tuple van lengte {k}, één waarde voor elke ouder, en de lijst met ouders van `{node}` heeft lengte {m}. Welke nodes hebben een pijl naar `{node}`, in de volgorde van de waarden in de rijen?"),
    Mistake("rows", matches=_problem_is("rows"), detail=_detail,
            en="The table of `{node}` should have {n} rows, one for every combination of the values of its parents, each a tuple such as `(True, False)`, `(True,)` or `()`. Which row is missing or different?",
            nl="De tabel van `{node}` hoort {n} rijen te hebben, één voor elke combinatie van de waarden van de ouders, elk een tuple zoals `(True, False)`, `(True,)` of `()`. Welke rij ontbreekt of is anders?"),
    Mistake("values", matches=_problem_is("values"), detail=_detail,
            en="Row `{row}` of the table of `{node}` should be a dictionary with a number for `True` and a number for `False`, such as `{{True: 0.3, False: 0.7}}`. What does yours hold?",
            nl="Rij `{row}` van de tabel van `{node}` hoort een dictionary te zijn met een getal voor `True` en een getal voor `False`, zoals `{{True: 0.3, False: 0.7}}`. Wat staat er in de jouwe?"),
    Mistake("adds", matches=_problem_is("adds"), detail=_detail,
            en="Row `{row}` of the table of `{node}` does not add up to 1, or has a number outside 0 to 1. With the number of yes, which number of no makes 1?",
            nl="Rij `{row}` van de tabel van `{node}` telt niet op tot 1, of heeft een getal buiten 0 tot 1. Welk getal voor nee maakt samen met het getal voor ja 1?"),
]

EXERCISES = {
    "world": CodeBox(
        name="world",
        start=_WORLD_START,
        solution=_WORLD,
        compare=lambda got, want: problem(got) is None and not _same_world(got, SWAPPED),
        save_as=("prob", "world"),
        first=[_DOTS],
        picture=world_picture,
        mistakes=_WORLD_MISTAKES,
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace each `...` with the list of parents of that node: the nodes with an arrow into it, in the order of the values in the rows of its table.",
                      "nl": "Vervang elke `...` door de lijst met ouders van deze node: de nodes met een pijl ernaartoe, in de volgorde van de waarden in de rijen van de tabel."},
            "no_value": {"en": "The last line of the box shows nothing. Put `world` on the last line, so the check can see it.",
                         "nl": "De laatste regel van het vak laat niets zien. Zet `world` op de laatste regel, zodat de check de wereld kan zien."},
            "wrong": {"en": "Your last line gives `{got}`, and it should be a dictionary with `\"parents\"` and `\"tables\"`.",
                      "nl": "Je laatste regel geeft `{got}`, en dat moet een dictionary zijn met `\"parents\"` en `\"tables\"`."},
            "correct": {"en": "Your world can be read, every row adds up, and it is now in your project, as `{saved}`. The numbers are yours: the check only reads whether the course can use them. In the picture: how often does a student in your world get tutoring?",
                        "nl": "Je wereld is te lezen, elke rij telt op, en de wereld staat nu in je project, als `{saved}`. De getallen kies je zelf: de check kijkt alleen of de course de getallen kan gebruiken. In de afbeelding: hoe vaak krijgt een leerling in je wereld bijles?"},
            "kept": {"en": "Your world is right. You changed `{saved}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
                     "nl": "Je wereld klopt. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."},
        },
    ),
    "draw": FunctionBox(
        name="draw",
        picture=draw_picture,
        function="draw",
        names={"order": order, "row": row},
        start=_D_START,
        solution=_D,
        show=_show,
        visible=D_CASES[:1],
        hidden=D_CASES[1:],
        first=[_DOTS],
        save_as=("prob", "draw"),
        mistakes=[
            Mistake("no", wrong=_D_NO,
                    en="`{call}` gives {got}, and it should give {want}: your `p` is the probability of no, so a node is yes as often as it should be no. Which value of the row belongs to yes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `p` is de kans op nee, en een node wordt dan ja met de kans op nee. Welke waarde van de rij hoort bij ja?"),
            Mistake("own-number", wrong=_D_OWN,
                    en="`{call}` gives {got}, and it should give {want}: a number is never smaller than itself, so every node comes out no. The random number of the student goes on the left of the `<`; what goes on the right?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een getal is nooit kleiner dan zichzelf, en elke node wordt nee. Het willekeurige getal van de leerling staat links van de `<`; wat staat er rechts?"),
            Mistake("no-tools", error=_import_error, en=_NO_TOOLS["en"], nl=_NO_TOOLS["nl"]),
            Mistake("key", error=_key_error,
                    en="With `{call}`, your function stops with a `KeyError`: it asks a table, a row or `person` for a key that is not there. A table first takes the row of the parents of the node, `row(person, parents[node])`, then `True`; and `person` holds only the nodes drawn so far. Does your loop still go through `order(parents)`?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: je functie vraagt een tabel, een rij of `person` om een onbekende key. Een tabel neemt eerst de rij van de ouders van de node, `row(person, parents[node])`, en dan `True`; en `person` bevat alleen de nodes van tot nu toe. Gaat je loop nog door `order(parents)`?"),
            Mistake("whole-row", error=_type_error,
                    en="With `{call}`, your function stops with a `TypeError`: Python cannot compare the random number with what your `p` holds. A row is a dictionary with a probability of yes and one of no; which of the two does `p` need?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: Python kan het willekeurige getal niet vergelijken met wat je `p` bevat. Een rij is een dictionary met een kans op ja en een kans op nee; welke van de twee heeft `p` nodig?"),
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `p` take `tables[node]`, then the row of the parents of the node, then the probability of yes?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt `p` eerst `tables[node]`, dan de rij van de ouders van de node, dan de kans op ja?"},
            "almost": {"en": "Right for the first student. But `{call}` gives {got}, and it should give {want}. Does your function work for any network?",
                       "nl": "Goed voor de eerste leerling. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elk netwerk?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a student. Does it still end with `return person`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een leerling zijn. Eindigt je functie nog met `return person`?"},
            "empty": {"en": "Replace the `...` with the probability that the node is yes: `tables[node]`, then the row of its parents, then `True`.",
                      "nl": "Vervang de `...` door de kans dat de node ja is: `tables[node]`, dan de rij van de ouders, dan `True`."},
            "correct": {"en": "Right in all {n} cases. Your `draw` is now in your project, as `{saved}`, and draws a person from any network. In the picture: do the students with tutoring pass more often?",
                        "nl": "Goed in alle {n} gevallen. Je `draw` staat nu in je project, als `{saved}`, en trekt een persoon uit elk netwerk. In de afbeelding: slagen de leerlingen met bijles vaker?"},
            "kept": {"en": "Your `draw` is right. You changed `{saved}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
                     "nl": "Je `draw` klopt. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."},
        },
    ),
    "intervene": FunctionBox(
        name="intervene",
        picture=intervene_picture,
        function="intervene",
        names={},
        start=_I_START,
        solution=_I,
        compare=_same_world,
        show=_show_world,
        visible=I_CASES[:1],
        hidden=I_CASES[1:],
        first=[_DOTS],
        save_as=("prob", "intervene"),
        mistakes=[
            Mistake("keep-parents", wrong=_I_KEEP,
                    en="`{call}` gives {got}, and it should give {want}: the cause keeps its parents, so its table should still have a row for each of their values. Once you set the cause, does anything still decide it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de oorzaak houdt de ouders, en de tabel zou dan nog een rij voor elke waarde van de ouders moeten hebben. Beslist er nog iets over de oorzaak na het vastzetten?"),
            Mistake("same-rows", wrong=_I_ROWS,
                    en="`{call}` gives {got}: the same chance in every row, so the parents no longer change the cause, and that part is right. But the arrows into the cause are still there, while nothing goes through them any more. Can the cause lose its parents and keep one row, `()`?",
                    nl="`{call}` geeft {got}: dezelfde kans in elke rij: de ouders veranderen niets meer aan de oorzaak, en dat deel klopt. Maar de pijlen naar de oorzaak staan er nog, terwijl er niets meer doorheen gaat. Kan de oorzaak de ouders kwijtraken en één rij houden, `()`?"),
            Mistake("flip", wrong=_I_FLIP, state="almost",
                    en="Almost: right for a coin, where yes and no are both 0.5. But `{call}` gives {got}, and it should give {want}. Which of the two is yes with probability `p`?",
                    nl="Bijna: goed voor een munt, met 0,5 voor ja en voor nee. Maar `{call}` geeft {got}, en het moet {want} zijn. Welke van de twee is ja met kans `p`?"),
            Mistake("half", wrong=_I_HALF, state="almost",
                    en="Almost: right for a coin. But `{call}` gives {got}, and it should give {want}: the probability of yes is `p`, which need not be 0.5. Where does `p` go in the row?",
                    nl="Bijna: goed voor een munt. Maar `{call}` geeft {got}, en het moet {want} zijn: de kans op ja is `p`, en dat hoeft geen 0,5 te zijn. Waar komt `p` in de rij?"),
            Mistake("no-row", wrong=_I_NO_ROW,
                    en="`{call}` gives {got}, and it should give {want}: a table maps each row to its probabilities, and a node without parents has one row, the empty tuple `()`. Where does the key `()` go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een tabel koppelt elke rij aan de kansen, en een node zonder ouders heeft één rij, het lege tuple `()`. Waar komt de key `()`?"),
            Mistake("yes-only", wrong=_I_YES,
                    en="`{call}` gives {got}, and it should give {want}: a row holds the probability of yes and the probability of no, which add up to 1. What is the probability of no?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een rij bevat de kans op ja en de kans op nee, samen 1. Wat is de kans op nee?"),
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. After `intervene`, does the cause have no parents, `[]`, and one row `()` with `p` for yes and `1 - p` for no?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Heeft de oorzaak na `intervene` geen ouders, `[]`, en één rij `()` met `p` voor ja en `1 - p` voor nee?"},
            "almost": {"en": "Right for a coin. But `{call}` gives {got}, and it should give {want}. Does your function work for any probability and any cause?",
                       "nl": "Goed voor een munt. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke kans en elke oorzaak?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a network. Does it still end with its `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een netwerk zijn. Eindigt je functie nog met de `return`?"},
            "empty": {"en": "Replace the two `...`: the cause gets no parents, `[]`, and a table with one row, `()`, in which yes has probability `p` and no `1 - p`.",
                      "nl": "Vervang de twee `...`: de oorzaak krijgt geen ouders, `[]`, en een tabel met één rij, `()`, met kans `p` voor ja en `1 - p` voor nee."},
            "correct": {"en": "Right in all {n} cases. Your `intervene` is now in your project, as `{saved}`: with `p` 1 or 0 it sets the cause for everyone, with 0.5 a coin decides. In the picture: which arrow is gone?",
                        "nl": "Goed in alle {n} gevallen. Je `intervene` staat nu in je project, als `{saved}`: met `p` 1 of 0 zet de functie de oorzaak vast voor iedereen, met 0,5 beslist een munt. In de afbeelding: welke pijl is weg?"},
            "kept": {"en": "Your `intervene` is right. You changed `{saved}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
                     "nl": "Je `intervene` klopt. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."},
        },
    ),
    "within": FunctionBox(
        name="within",
        picture=within_picture,
        function="within",
        names={"gap": gap, "fits": fits, "situations": situations},
        start=_WI_START,
        solution=_WI,
        compare=_close,
        show=_show,
        visible=WI_CASES[:1],
        hidden=WI_CASES[1:],
        first=[_DOTS],
        save_as=("prob", "within"),
        mistakes=[
            Mistake("whole", wrong=_WI_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: each `group` holds everyone, so you add up the raw comparison once for every group. Which people belong to the group of these `values`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke `group` bevat iedereen, en je telt de ruwe vergelijking op voor elke groep. Welke mensen horen bij de groep van deze `values`?"),
            Mistake("half", wrong=_WI_HALF,
                    en="`{call}` gives {got}, and it should give {want}: every group now counts for one half, also a group with few people. How large a share of all people is in the group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke groep telt nu voor de helft, ook een groep met weinig mensen. Hoe groot is het aandeel van alle mensen in de groep?"),
            Mistake("one", wrong=_WI_ONE,
                    en="`{call}` gives {got}, and it should give {want}: you add up the gaps of the groups without a weight. How large a share of all people is in the group?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de verschillen van de groepen op zonder gewicht. Hoe groot is het aandeel van alle mensen in de groep?"),
            Mistake("count", wrong=_WI_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: the weight is the number of people in the group, not their share. What do you divide it by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gewicht is het aantal mensen in de groep, en niet het aandeel. Waar deel je het aantal door?"),
            Mistake("flip", wrong=_WI_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: your weight is upside down, so a small group counts most. Which number goes on top: the people in the group, or all people?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gewicht is omgekeerd, en een kleine groep telt het zwaarst. Welk getal komt boven de streep: de mensen in de groep, of alle mensen?"),
            Mistake("no-tools", error=_import_error, en=_NO_TOOLS["en"], nl=_NO_TOOLS["nl"]),
        ],
        texts=_SAME_TEXTS | {
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `group` hold the people for whom `fits(person, values)` is true, and is its weight `len(group) / len(people)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `group` de mensen waarvoor `fits(person, values)` waar is, en is het gewicht `len(group) / len(people)`?"},
            "almost": {"en": "Right for `tutoring` within the groups of `behind`. But `{call}` gives {got}, and it should give {want}. Does your function work for any list of confounders, also an empty one?",
                       "nl": "Goed voor `tutoring` binnen de groepen van `behind`. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je functie voor elke lijst met confounders, ook een lege?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return total`?"},
            "empty": {"en": "Replace the two `...`: `group` holds the people who fit these `values`, and the weight of the group is its share of all people.",
                      "nl": "Vervang de twee `...`: `group` bevat de mensen bij deze `values`, en het gewicht van de groep is het aandeel van alle mensen."},
            "correct": {"en": "Right in all {n} cases. Your `within` is now in your project, as `{saved}`, and compares within the groups of any list of confounders. In the picture: how far is the comparison with no groups from the effect built in?",
                        "nl": "Goed in alle {n} gevallen. Je `within` staat nu in je project, als `{saved}`, en vergelijkt binnen de groepen van elke lijst met confounders. In de afbeelding: hoe ver zit de vergelijking zonder groepen van het ingebouwde effect?"},
            "kept": {"en": "Your `within` is right. You changed `{saved}` yourself, so the check leaves that file as it is. To save this version, delete the file and check again.",
                     "nl": "Je `within` klopt. Je hebt `{saved}` zelf veranderd, en de check laat dat bestand zoals het is. Wil je deze versie bewaren, verwijder dan het bestand en check opnieuw."},
        },
    ),
}

CASES = [
    ("world", _WORLD, "correct", None),
    ("world", _WORLD_START, "empty", None),
    ("world", _WORLD_START.replace("\"tutoring\": ...", "\"tutoring\": [\"behind\"]"), "wrong", "dots-left"),
    ("world", _WORLD_SWAPPED, "wrong", "swapped"),
    ("world", _WORLD_ALONE, "wrong", "parents-rows"),
    ("world", _WORLD_ONE, "wrong", "parents-rows"),
    ("world", _WORLD.replace("\"behind\": []", "\"behind\": [\"passes\"]"), "wrong", "circle"),
    ("world", _WORLD.replace("[\"tutoring\", \"behind\"]", "[\"tutoring\", \"behnd\"]"), "wrong", "unknown-parent"),
    ("world", _WORLD.replace("{True: 0.6, False: 0.4}", "{True: 0.6, False: 0.6}"), "wrong", "adds"),
    ("world", _WORLD.replace("world\n", "PEOPLE = 3\n"), "wrong", "no-value"),
    ("world", _WORLD.replace("0.6, False: 0.4", "0.9, False: 0.1"), "correct", None),   # numbers of the learner's own
    ("world", _WORLD.replace("\"passes\": [\"tutoring\", \"behind\"]", "\"passes\": (\"tutoring\", \"behind\")"),
     "correct", None),
    ("draw", _D, "correct", None),
    ("draw", _D_START, "empty", None),
    ("draw", _D_NO, "wrong", "no"),
    ("draw", _D_OWN, "wrong", "own-number"),
    ("draw", _D_EMPTY, "error", "key"),
    ("draw", _D_ALL, "error", "key"),
    ("draw", _D_LOOP, "error", "key"),
    ("draw", _D_WHOLE, "error", "whole-row"),
    ("draw", _D.replace("from prob.sim import order\nfrom prob.tools import row\n\n\n", ""), "correct", None),
    ("draw", _D.replace("from prob.sim import", "from prob.simulation import"), "error", "no-tools"),
    ("draw", _D.replace("p = tables[node][row(person, parents[node])][True]",
                        "p = 1 - tables[node][row(person, parents[node])][False]"), "correct", None),
    ("intervene", _I, "correct", None),
    ("intervene", _I_START, "empty", None),
    ("intervene", _I_KEEP, "wrong", "keep-parents"),
    ("intervene", _I_FLIP, "almost", "flip"),
    ("intervene", _I_HALF, "almost", "half"),
    ("intervene", _I_NO_ROW, "wrong", "no-row"),
    ("intervene", _I_ROWS, "wrong", "same-rows"),
    ("intervene", _I_YES, "wrong", "yes-only"),
    ("intervene", _I.replace("parents[cause] = []", "parents[cause] = ()"), "correct", None),
    ("within", _WI, "correct", None),
    ("within", _WI_START, "empty", None),
    ("within", _WI_WHOLE, "wrong", "whole"),
    ("within", _WI_HALF, "wrong", "half"),
    ("within", _WI_ONE, "wrong", "one"),
    ("within", _WI_COUNT, "wrong", "count"),
    ("within", _WI_FLIP, "wrong", "flip"),
    ("within", _WI.replace("from prob.sim import gap\nfrom prob.tools import fits, situations\n\n\n", ""), "correct", None),
    ("within", _WI.replace("from prob.tools import", "from prob.helpers import"), "error", "no-tools"),
]
