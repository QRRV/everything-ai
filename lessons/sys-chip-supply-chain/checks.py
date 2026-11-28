# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-chip-supply-chain: the suppliers of a node in a directed graph, a breadth-first search
that skips a lost node, and the weak links of a supply chain; the pictures of the learner's functions, and the demo in
which one company of the chain drops out.

The chain is a simplified one of today's AI GPUs. The numbers: in 2019, 92% of the world's capacity to make chips below
10 nm was in Taiwan (BCG and SIA 2021, Strengthening the Global Semiconductor Supply Chain in an Uncertain Era). NVIDIA
is fabless and has its GPUs for AI made at TSMC: the H100 on TSMC 4N, 80 billion transistors on 814 mm²; the B200
208 billion in two dies on 4NP. ASML is the only maker of EUV machines (light of 13.5 nm), about 170 million euros
each, High-NA about 350 million (2024). CoWoS: TSMC puts the GPU die and its HBM stacks side by side on a silicon
interposer; in September 2023, TSMC's chairman Mark Liu said TSMC could meet only about 80% of the demand for CoWoS.
HBM in 2024: SK hynix 52.5%, Samsung 42.4%, Micron 5.1% (TrendForce). CUDA came out in 2006, ROCm 1.0 in April 2016,
XLA with TensorFlow 1.0 in February 2017. TSMC's factory in Arizona makes chips of its 4 nm family since late 2024.

Every value a learner's code gives back is shown through html.escape."""
import copy
import html
from collections import Counter, deque

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-chip-supply-chain"
LANGS = ("en", "nl")

CHAIN = {   # an arrow from each node to where its product goes on: the lesson's simplified chain of an AI GPU
    "design": ["NVIDIA", "AMD"],
    "EUV": ["ASML"],
    "HBM": ["SK hynix", "Samsung", "Micron"],
    "NVIDIA": ["TSMC"],
    "AMD": ["TSMC"],
    "ASML": ["TSMC"],
    "SK hynix": ["CoWoS"],
    "Samsung": ["CoWoS"],
    "Micron": ["CoWoS"],
    "TSMC": ["CoWoS"],
    "CoWoS": ["GPU"],
    "GPU": [],
}
STARTS = ["design", "EUV", "HBM"]   # what every GPU needs: a design, EUV machines to print it, and HBM
GOAL = "GPU"
TWO_FOUNDRIES = {   # the chain with a second foundry and a second packaging plant
    "design": ["NVIDIA", "AMD"],
    "EUV": ["ASML"],
    "HBM": ["SK hynix", "Samsung", "Micron"],
    "NVIDIA": ["TSMC", "foundry 2"],
    "AMD": ["TSMC", "foundry 2"],
    "ASML": ["TSMC", "foundry 2"],
    "SK hynix": ["CoWoS", "packaging 2"],
    "Samsung": ["CoWoS", "packaging 2"],
    "Micron": ["CoWoS", "packaging 2"],
    "TSMC": ["CoWoS", "packaging 2"],
    "foundry 2": ["CoWoS", "packaging 2"],
    "CoWoS": ["GPU"],
    "packaging 2": ["GPU"],
    "GPU": [],
}
COMPANIES = ["NVIDIA", "AMD", "ASML", "SK hynix", "Samsung", "Micron", "TSMC", "CoWoS"]   # the nodes that can drop out
DEMO_VALUES = list(range(len(COMPANIES) + 1))   # 0: nobody drops out; 1 to 8: the company of that number
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together


def suppliers(graph, node):
    found = []
    for name, customers in graph.items():
        if node in customers:
            found.append(name)
    return found


def reaches(graph, start, goal, lost):
    seen = {start}
    frontier = deque([start])
    while len(frontier) > 0:
        here = frontier.popleft()
        if here == goal:
            return True
        for nxt in graph[here]:
            if nxt not in seen and nxt != lost:
                seen.add(nxt)
                frontier.append(nxt)
    return False


def weak_links(graph, starts, goal):
    weak = []
    for node in graph:
        if node not in starts and node != goal:
            cut = False
            for start in starts:
                if not reaches(graph, start, goal, node):
                    cut = True
            if cut:
                weak.append(node)
    return weak


def cut_off(lost, graph=None) -> list:
    """The starts that no longer reach the GPU without `lost`."""
    graph = CHAIN if graph is None else graph
    return [s for s in STARTS if not reaches(graph, s, GOAL, lost)]


def first_paths() -> list:
    """What the worked example prints: from each start, the path along the first arrow of every node."""
    out = []
    for start in STARTS:
        path = [start]
        while CHAIN[path[-1]]:
            path.append(CHAIN[path[-1]][0])
        out.append(path)
    return out


def facts() -> dict:
    """The numbers and names the lesson's texts print."""
    return {
        "nodes": len(CHAIN), "arrows": sum(len(v) for v in CHAIN.values()),
        "suppliers": {n: suppliers(CHAIN, n) for n in CHAIN},
        "weak": weak_links(CHAIN, STARTS, GOAL), "weak_two": weak_links(TWO_FOUNDRIES, STARTS, GOAL),
        "cut": {n: cut_off(n) for n in COMPANIES},
        "paths": first_paths(),
    }


# ======== how names and pictures are written ==================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _and(names: list, lang: str) -> str:
    """design, EUV and HBM; in Dutch design, EUV en HBM."""
    names = [str(n) for n in names]
    if len(names) <= 1:
        return "".join(names)
    return ", ".join(names[:-1]) + (" en " if lang == "nl" else " and ") + names[-1]


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre" xml:space="preserve">{html.escape(str(text_))}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _rect(x: float, y: float, w: float, h: float, style: str, rx: float = 3) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" style="{style}"/>'


def _arrow(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-3)", width: float = 1.2,
           dash: str = "") -> str:
    """A line from (x1, y1) to (x2, y2) with a small head at its end."""
    dx, dy = x2 - x1, y2 - y1
    size = (dx * dx + dy * dy) ** 0.5 or 1.0
    ux, uy = dx / size, dy / size
    bx, by = x2 - 6 * ux, y2 - 6 * uy
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" style="stroke:{stroke};stroke-width:{width}'
            f'{dashed}"/><polygon points="{x2:.1f},{y2:.1f} {bx - 3 * uy:.1f},{by + 3 * ux:.1f} '
            f'{bx + 3 * uy:.1f},{by - 3 * ux:.1f}" style="fill:{stroke}"/>')


# Where each node of CHAIN stands in the pictures: the middle of its box. The arrows run from left to right.
LAYOUT = {
    "design": (30, 45), "EUV": (30, 90), "HBM": (30, 150),
    "NVIDIA": (96, 30), "AMD": (96, 60), "ASML": (96, 90), "SK hynix": (96, 120), "Samsung": (96, 150),
    "Micron": (96, 180),
    "TSMC": (162, 60), "CoWoS": (228, 105), "GPU": (296, 105),
}
_BOX_W, _BOX_H = 56, 20
_PLAIN_BOX = "fill:var(--ea-page);stroke:var(--ea-ink-3);stroke-width:1"
_START_BOX = "fill:var(--ea-line);stroke:var(--ea-ink-3);stroke-width:1"
_GOAL_BOX = "fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:2"
_LOSS_BOX = "fill:var(--ea-page);stroke:var(--ea-loss);stroke-width:2"


def _ends(u: str, v: str, dy: float) -> tuple:
    """Where an arrow from u to v starts and ends: from the right edge of u to the left edge of v, or, for an arrow
    that runs back to the left, from the left edge of u to the right edge of v."""
    (xu, yu), (xv, yv) = LAYOUT[u], LAYOUT[v]
    if xv > xu:
        return xu + _BOX_W / 2, yu + dy, xv - _BOX_W / 2 - 1, yv + dy
    if xv < xu:
        return xu - _BOX_W / 2, yu + dy, xv + _BOX_W / 2 + 1, yv + dy
    return xu + _BOX_W / 2, yu + dy, xv + _BOX_W / 2 + 1, yv + dy + (-_BOX_H / 2 if yv > yu else _BOX_H / 2)


def _boxes(dy: float, styles: dict, fills: dict) -> list:
    """A box with its name for every node; `styles` and `fills` override the box and the name of some nodes."""
    parts = []
    for node, (x, y) in LAYOUT.items():
        default = _START_BOX if node in STARTS else _GOAL_BOX if node == GOAL else _PLAIN_BOX
        parts.append(_rect(x - _BOX_W / 2, y + dy - _BOX_H / 2, _BOX_W, _BOX_H, styles.get(node, default), 3))
        weight = 600 if node in STARTS or node == GOAL else 400
        parts.append(_t(x, y + dy + 3.5, node, 10, weight, fills.get(node, "var(--ea-ink)"), "middle"))
    return parts


def _arrows(dy: float, faint: set = frozenset()) -> list:
    """The arrows of CHAIN; an arrow into or out of a node in `faint` is drawn thin and broken."""
    parts = []
    for u, targets in CHAIN.items():
        for v in targets:
            if u in faint or v in faint:
                parts.append(_arrow(*_ends(u, v, dy), "var(--ea-ink-3)", 0.7, "2 3"))
            else:
                parts.append(_arrow(*_ends(u, v, dy)))
    return parts


# ======== the picture of the idea: the chain as a graph ===================================================================

IDEA_TEXT = {
    "en": {"columns": ["needs", "makers", "foundry", "packaging", "chip"],
           "start": "shaded: what every GPU needs", "arrow": "arrow: where a product goes on",
           "alt": "The chain of an AI GPU as a graph, from left to right: the starts design, EUV and HBM; NVIDIA and AMD "
                  "for the design, ASML for the EUV machines, SK hynix, Samsung and Micron for HBM; then TSMC, CoWoS "
                  "and the GPU, with an arrow wherever a product goes on."},
    "nl": {"columns": ["nodig", "makers", "foundry", "packaging", "chip"],
           "start": "gekleurd: wat elke GPU nodig heeft", "arrow": "pijl: waar een product heen gaat",
           "alt": "De keten van een AI-GPU als graaf, van links naar rechts: de starts design, EUV en HBM; NVIDIA en AMD "
                  "voor het design, ASML voor de EUV-machines, SK hynix, Samsung en Micron voor HBM; dan TSMC, CoWoS "
                  "en de GPU, met een pijl overal waar een product verder gaat."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    dy = 20
    parts = []
    for x, label in zip((30, 96, 162, 228, 296), w["columns"]):
        parts.append(_t(x, 12, label, 9.5, 400, "var(--ea-ink-3)", "middle"))
    parts += _arrows(dy) + _boxes(dy, {}, {})
    y_legend = dy + 212
    parts.append(_rect(0, y_legend - 9, 22, 12, _START_BOX, 2))
    parts.append(_t(28, y_legend + 1, w["start"], 10, 400, "var(--ea-ink-2)"))
    parts.append(_arrow(0, y_legend + 15, 22, y_legend + 15))
    parts.append(_t(28, y_legend + 19, w["arrow"], 10, 400, "var(--ea-ink-2)"))
    return _svg(y_legend + 26, w["alt"], parts)


# ======== the pictures of the learner's work ==================================================================================

YOURS_TEXT = {
    "en": {"suppliers": {
               "title": "The chain from your suppliers",
               "intro": "For each of the 12 nodes of `CHAIN`, your `suppliers` names where its arrows come from, and "
                        "the picture draws an arrow from every node it names. A purple arrow is one your function makes "
                        "up; a thin broken arrow is one it misses.",
               "none": "Your `suppliers` stops with an error, takes too long, or does not give a list of names for "
                       "every node, so the picture waits.",
               "right": "Every arrow of the chain is back, and none more: 14 arrows. CoWoS has 4 suppliers, TSMC 3, "
                        "and the GPU only 1. A start has none: that is where the chain begins.",
               "off": "For `suppliers(CHAIN, \"{node}\")` your function gives {got}, and the suppliers of {node} are "
                      "{want}.",
               "alt": "The chain of an AI GPU from left to right: the starts design, EUV and HBM, the companies NVIDIA, "
                      "AMD, ASML, SK hynix, Samsung and Micron, then TSMC, CoWoS and the GPU, with an arrow from every "
                      "supplier the learner's function names; made-up arrows are purple."},
           "reaches": {
               "title": "Your searches, company by company",
               "intro": "For each company that drops out (a row) and each start (a column), your `reaches` answers: "
                        "does the start still reach the GPU? A cell with a purple border differs from the right answer, "
                        "written under it.",
               "yes": "yes", "no": "no", "lost": "without",
               "none": "Your `reaches` stops with an error, takes too long, or does not give `True` or `False` for "
                       "every search, so the picture waits.",
               "right": "Without ASML, EUV no longer reaches the GPU; without TSMC, design and EUV; without CoWoS, none "
                        "of the three. Every other company has a stand-in: HBM still gets through when one of its three "
                        "makers is gone.",
               "off": "Without {lost}, your function says `{got}` for {start}, and the answer is `{want}`.",
               "alt": "A table with a row for each of eight companies and a column for each of the starts design, EUV "
                      "and HBM, with yes or no in each cell from the learner's search; cells that differ from the "
                      "right answer have a purple border."},
           "weak": {
               "title": "Your weak links",
               "intro": "The chain again, with a thick border around every node your `weak_links` gives for `CHAIN`. "
                        "A purple border marks a node your function gets wrong. Under it: what your function gives for "
                        "`TWO_FOUNDRIES`, the chain with a second foundry and a second packaging plant.",
               "two": "With a second foundry and packaging plant:", "missing": "missed",
               "none": "Your `weak_links` stops with an error, takes too long, or does not give a list of names, so "
                       "the picture waits.",
               "right": "Three weak links: ASML, TSMC and CoWoS. With a second foundry and a second packaging plant, "
                        "only ASML is left: both foundries need its EUV machines.",
               "off": "For `weak_links({graph}, STARTS, \"GPU\")` your function gives {got}, and the weak links are "
                      "{want}.",
               "alt": "The chain of an AI GPU from left to right, with a thick border around the nodes the learner's "
                      "function gives as weak links; under it, the weak links it gives for the chain with a second "
                      "foundry."}},
    "nl": {"suppliers": {
               "title": "De keten uit je suppliers",
               "intro": "Voor elk van de 12 nodes van `CHAIN` noemt je `suppliers` waar de pijlen vandaan komen, en "
                        "het plaatje tekent een pijl vanaf elke genoemde node. Een paarse pijl verzint je functie zelf; "
                        "een dunne, onderbroken pijl mist je functie.",
               "none": "Je `suppliers` stopt met een fout, duurt te lang, of geeft niet voor elke node een lijst met "
                       "namen, dus wacht het plaatje.",
               "right": "Elke pijl van de keten is terug, en geen pijl meer: 14 pijlen. CoWoS heeft 4 leveranciers, "
                        "TSMC 3, en de GPU slechts één. Een start heeft er geen: daar begint de keten.",
               "off": "Voor `suppliers(CHAIN, \"{node}\")` geeft je functie {got}, en de leveranciers van {node} zijn "
                      "{want}.",
               "alt": "De keten van een AI-GPU van links naar rechts: de starts design, EUV en HBM, de bedrijven "
                      "NVIDIA, AMD, ASML, SK hynix, Samsung en Micron, dan TSMC, CoWoS en de GPU, met een pijl vanaf "
                      "elke leverancier die de functie van de leerling noemt; verzonnen pijlen zijn paars."},
           "reaches": {
               "title": "Je zoektochten, bedrijf voor bedrijf",
               "intro": "Voor elk bedrijf dat wegvalt (een rij) en elke start (een kolom) geeft je `reaches` antwoord: "
                        "komt de start nog bij de GPU? Een vak met een paarse rand wijkt af van het goede antwoord, dat "
                        "eronder staat.",
               "yes": "ja", "no": "nee", "lost": "zonder",
               "none": "Je `reaches` stopt met een fout, duurt te lang, of geeft niet bij elke zoektocht `True` of "
                       "`False`, dus wacht het plaatje.",
               "right": "Zonder ASML komt EUV niet meer bij de GPU; zonder TSMC design en EUV niet; zonder CoWoS geen "
                        "van de drie. Elk ander bedrijf heeft een vervanger: HBM komt er nog door als een van de drie "
                        "makers wegvalt.",
               "off": "Zonder {lost} zegt je functie `{got}` voor {start}, en het antwoord is `{want}`.",
               "alt": "Een tabel met een rij voor elk van acht bedrijven en een kolom voor elk van de starts design, "
                      "EUV en HBM, met ja of nee in elk vak uit de zoektocht van de leerling; vakken met een ander "
                      "antwoord dan het goede hebben een paarse rand."},
           "weak": {
               "title": "Je zwakke schakels",
               "intro": "Weer de keten, met een dikke rand om elke node die je `weak_links` voor `CHAIN` geeft. Een "
                        "paarse rand markeert een node waar je functie zich vergist. Eronder: wat je functie geeft voor "
                        "`TWO_FOUNDRIES`, de keten met een tweede foundry en een tweede fabriek voor packaging.",
               "two": "Met een tweede foundry en packaging:", "missing": "gemist",
               "none": "Je `weak_links` stopt met een fout, duurt te lang, of geeft geen lijst met namen, dus wacht het "
                       "plaatje.",
               "right": "Drie zwakke schakels: ASML, TSMC en CoWoS. Met een tweede foundry en een tweede fabriek voor "
                        "packaging blijft alleen ASML over: beide foundry's hebben de EUV-machines van ASML nodig.",
               "off": "Voor `weak_links({graph}, STARTS, \"GPU\")` geeft je functie {got}, en de zwakke schakels zijn "
                      "{want}.",
               "alt": "De keten van een AI-GPU van links naar rechts, met een dikke rand om de nodes die de functie van "
                      "de leerling als zwakke schakels geeft; eronder de zwakke schakels die de functie geeft voor de "
                      "keten met een tweede foundry."}},
}

_STOPPED = object()   # what _call gives for a function that stopped with an error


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


def _names(v):
    """v as a list of strings when it is a list or a tuple of strings; else None."""
    if not isinstance(v, (list, tuple)) or not all(isinstance(x, str) for x in v):
        return None
    return list(v)


def _code(v, limit: int = 70) -> str:
    """A value the way code writes it, shortened: ["NVIDIA", "AMD"], or ["design", "EUV", ...] when it is long."""
    if isinstance(v, (list, tuple)):
        items = [check._as_code(x) if isinstance(x, (str, bool, list)) else check._as_value(x) for x in v]
        text_ = "[" + ", ".join(items) + "]"
        if len(text_) <= limit:
            return text_
        kept = []
        for item in items:
            if len("[" + ", ".join(kept + [item]) + ", ...]") > limit:
                break
            kept.append(item)
        return "[" + ", ".join(kept + ["..."]) + "]"
    text_ = check._as_code(v) if isinstance(v, (str, bool)) else check._as_value(v)
    return text_ if len(text_) <= limit else text_[:limit - 3] + "..."


def _shown(v) -> str:
    text_ = _code(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def suppliers_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["suppliers"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(CHAIN), n) for n in CHAIN]) if fn else _STOPPED
    named = [_names(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None for v in named):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    mine = dict(zip(CHAIN, named))
    real = {(u, v) for u, targets in CHAIN.items() for v in targets}
    drawn = {(u, v) for v, names in mine.items() for u in names if u in LAYOUT}
    dy = 4
    parts = []
    for u, v in sorted(real - drawn, key=lambda e: list(LAYOUT).index(e[0])):
        parts.append(_arrow(*_ends(u, v, dy), "var(--ea-ink-3)", 0.8, "3 3"))
    for u, v in sorted(drawn, key=lambda e: list(LAYOUT).index(e[0])):
        if (u, v) in real:
            parts.append(_arrow(*_ends(u, v, dy), "var(--ea-ink-2)", 1.3))
        else:
            parts.append(_arrow(*_ends(u, v, dy), "var(--ea-loss)", 1.6))
    parts += _boxes(dy, {}, {})
    said = w["right"]
    for node in CHAIN:
        if Counter(mine[node]) != Counter(suppliers(CHAIN, node)):
            said = w["off"].format(node=node, got=_shown(mine[node]), want=_shown(suppliers(CHAIN, node)))
            break
    body = _note(w["intro"]) + _svg(200, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


def _yes_no(v):
    """v as a bool when it is one; else None."""
    if isinstance(v, bool):
        return v
    if type(v).__name__ == "bool_":   # NumPy's bool
        return bool(v)
    return None


def reaches_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["reaches"]
    fn = _fn(seen)
    got = _call(lambda: [[fn(copy.deepcopy(CHAIN), s, GOAL, lost) for s in STARTS] for lost in COMPANIES]) if fn \
        else _STOPPED
    table = [[_yes_no(v) for v in row] for row in got] if isinstance(got, list) else [[None]]
    if any(v is None for row in table for v in row):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x_label, x0, col, row, y0 = 0, 112, 72, 24, 26
    parts = [_t(x_label + 1, y0 - 10, w["lost"], 9.5, 400, "var(--ea-ink-3)")]
    for c, start in enumerate(STARTS):
        parts.append(_t(x0 + c * col + (col - 8) / 2, y0 - 10, start, 10.5, 600, "var(--ea-ink)", "middle"))
    said = w["right"]
    for r, lost in enumerate(COMPANIES):
        y = y0 + r * row
        parts.append(_t(x_label, y + 15, lost, 10.5, 400, "var(--ea-ink-2)"))
        for c, start in enumerate(STARTS):
            mine, want = table[r][c], reaches(CHAIN, start, GOAL, lost)
            off = mine != want
            style = _LOSS_BOX if off else _PLAIN_BOX
            cx = x0 + c * col + (col - 8) / 2
            parts.append(_rect(x0 + c * col, y, col - 8, row - 4, style, 3))
            word = w["yes"] if mine else w["no"]
            fill = "var(--ea-ink)" if mine else "var(--ea-ink-2)"
            parts.append(_t(cx - (12 if off else 0), y + 14, word, 10.5, 600 if not mine else 400, fill, "middle"))
            if off:
                parts.append(_t(cx + 16, y + 14, w["yes"] if want else w["no"], 9.5, 600, "var(--ea-loss-text)",
                                "middle"))
                if said == w["right"]:
                    said = w["off"].format(lost=lost, start=start, got=mine, want=want)
    body = _note(w["intro"]) + _svg(y0 + len(COMPANIES) * row, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


def weak_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["weak"]
    fn = _fn(seen)
    got = _call(lambda: (fn(copy.deepcopy(CHAIN), list(STARTS), GOAL),
                         fn(copy.deepcopy(TWO_FOUNDRIES), list(STARTS), GOAL))) if fn else _STOPPED
    pair = (_names(got[0]), _names(got[1])) if isinstance(got, tuple) else (None, None)
    if pair[0] is None or pair[1] is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    mine, mine_two = pair
    want, want_two = weak_links(CHAIN, STARTS, GOAL), weak_links(TWO_FOUNDRIES, STARTS, GOAL)
    styles, fills = {}, {}
    for node in LAYOUT:
        if node in mine and node in want:
            styles[node] = "fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:2.5"
        elif node in mine:
            styles[node], fills[node] = _LOSS_BOX, "var(--ea-loss-text)"
        elif node in want:
            styles[node] = "fill:var(--ea-page);stroke:var(--ea-loss);stroke-width:1.5;stroke-dasharray:3 2"
            fills[node] = "var(--ea-loss-text)"
    dy = 4
    parts = _arrows(dy) + _boxes(dy, styles, fills)
    for node in want:
        if node not in mine:
            x, y = LAYOUT[node]
            parts.append(_t(x, y + dy + _BOX_H / 2 + 10, w["missing"], 9, 600, "var(--ea-loss-text)", "middle"))
    y_two = 222
    parts.append(_t(0, y_two, w["two"], 10.5, 400, "var(--ea-ink-2)"))
    shown_two = _code(mine_two, 46)
    two_fill = "var(--ea-ink)" if Counter(mine_two) == Counter(want_two) else "var(--ea-loss-text)"
    parts.append(_t(0, y_two + 17, shown_two, 11, 600, two_fill))
    said = w["right"]
    if Counter(mine) != Counter(want):
        said = w["off"].format(graph="CHAIN", got=_shown(mine), want=_shown(want))
    elif Counter(mine_two) != Counter(want_two):
        said = w["off"].format(graph="TWO_FOUNDRIES", got=_shown(mine_two), want=_shown(want_two))
    body = _note(w["intro"]) + _svg(y_two + 24, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: one company drops out =====================================================================================

DEMO_TEXT = {
    "en": {"title0": "Nobody drops out", "title": "Without {lost}", "holds": "Every start still reaches the GPU.",
           "cut": "Cut off from the GPU: {starts}.",
           "said0": "With every company in place, each start reaches the GPU: design through NVIDIA or AMD, EUV "
                    "through ASML, HBM through any of its three makers. All of them pass through CoWoS.",
           "said_weak": "Without {lost}, no path is left from {starts} to the GPU: no GPU can be made, so {lost} is a "
                        "weak link.",
           "said_fine": "Without {lost}, every start still reaches the GPU: {start} still comes from {others}.",
           "alt": "The chain of an AI GPU from left to right, with the chosen company crossed out by a broken purple "
                  "border; a start that no longer reaches the GPU has a purple border."},
    "nl": {"title0": "Er valt niemand weg", "title": "Zonder {lost}", "holds": "Elke start komt nog bij de GPU.",
           "cut": "Afgesneden van de GPU: {starts}.",
           "said0": "Met elk bedrijf op de eigen plek komt elke start bij de GPU: design via NVIDIA of AMD, EUV via "
                    "ASML, HBM via elk van de drie makers. Alle paden lopen via CoWoS.",
           "said_weak": "Zonder {lost} loopt er geen pad meer van {starts} naar de GPU: er kan geen GPU worden gemaakt, "
                        "dus is {lost} een zwakke schakel.",
           "said_fine": "Zonder {lost} komt elke start nog bij de GPU: {start} komt nog van {others}.",
           "alt": "De keten van een AI-GPU van links naar rechts, met een streep door het gekozen bedrijf en een "
                  "onderbroken paarse rand eromheen; een start die niet meer bij de GPU komt heeft een paarse rand."},
}


def frame(v: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    k = min(DEMO_VALUES, key=lambda d: abs(d - float(v)))
    lost = COMPANIES[k - 1] if k else None
    cut = cut_off(lost) if lost else []
    dy = 30
    styles, fills = {}, {}
    if lost:
        styles[lost] = "fill:var(--ea-page);stroke:var(--ea-loss);stroke-width:1.5;stroke-dasharray:4 3"
        fills[lost] = "var(--ea-loss-text)"
    for s in cut:
        styles[s], fills[s] = _LOSS_BOX, "var(--ea-loss-text)"
    if cut:
        styles[GOAL], fills[GOAL] = _LOSS_BOX, "var(--ea-loss-text)"
    parts = [_t(0, 14, w["title"].format(lost=lost) if lost else w["title0"], 12.5, 600)]
    parts += _arrows(dy, {lost} if lost else set()) + _boxes(dy, styles, fills)
    if lost:
        x, y = LAYOUT[lost]
        parts.append(f'<line x1="{x - 20:.1f}" y1="{y + dy:.1f}" x2="{x + 20:.1f}" y2="{y + dy:.1f}" '
                     f'style="stroke:var(--ea-loss);stroke-width:1.5"/>')
    line = w["cut"].format(starts=_and(cut, lang)) if cut else w["holds"]
    parts.append(_t(0, dy + 210, line, 10.5, 600 if cut else 400, "var(--ea-loss-text)" if cut else "var(--ea-ink-2)"))
    if not lost:
        said = w["said0"]
    elif cut:
        said = w["said_weak"].format(lost=lost, starts=_and(cut, lang))
    else:
        start = next(s for s in STARTS if lost in CHAIN[s])
        said = w["said_fine"].format(lost=lost, start=start, others=_and([c for c in CHAIN[start] if c != lost], lang))
    return _svg(dy + 218, w["alt"], parts), said


# ======== the exercises =======================================================================================================

def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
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


class _Graph(dict):
    """A graph that a check message calls by its name in the lesson, such as CHAIN. The learner's code gets a plain
    copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: list(v) for k, v in self.items()}


class _List(list):
    """A list that a check message calls by its name in the lesson, such as STARTS. The learner's code gets a plain
    copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return list(self)


_CHAIN = _Graph(CHAIN, "CHAIN")
_TWO = _Graph(TWO_FOUNDRIES, "TWO_FOUNDRIES")
_STARTS = _List(STARTS, "STARTS")
SMALL = {"A": ["B", "C"], "B": ["C"], "C": []}
LINE = {"A": ["B"], "B": ["C"], "C": ["D"], "D": []}
LOOP = {"A": ["B"], "B": ["A", "C"], "C": ["D"], "D": []}   # the arrows between A and B go round in a circle
TWO_STARTS = {"A": ["C"], "B": ["D"], "C": ["D"], "D": []}


def _same_names(a, b) -> bool:
    """The same names, in any order, each as often."""
    na, nb = _names(a), _names(b)
    if na is None or nb is None:
        return check.same_value(a, b)
    return Counter(na) == Counter(nb)


def _same_answer(a, b) -> bool:
    ya, yb = _yes_no(a), _yes_no(b)
    return ya is not None and ya == yb


def _s(body: str) -> str:
    return ("def suppliers(graph, node):\n"
            "    found = []\n"
            "    for name, customers in graph.items():\n"
            f"        {body.replace(chr(10), chr(10) + '        ')}\n"
            "    return found\n")


_S_START = _s("...")
_S = _s("if node in customers:\n    found.append(name)")
_S_NEVER = _s("if customers == node:\n    found.append(name)")
_S_ITSELF = _s("if node in customers:\n    found.append(node)")
_S_CUSTOMERS = "def suppliers(graph, node):\n    return graph[node]\n"


def _r(test: str) -> str:
    return ("from collections import deque\n\n\n"
            "def reaches(graph, start, goal, lost):\n"
            "    seen = {start}\n"
            "    frontier = deque([start])\n"
            "    while len(frontier) > 0:\n"
            "        here = frontier.popleft()\n"
            "        if here == goal:\n"
            "            return True\n"
            "        for nxt in graph[here]:\n"
            f"            if {test}:\n"
            "                seen.add(nxt)\n"
            "                frontier.append(nxt)\n"
            "    return False\n")


_R_START = _r("...")
_R = _r("nxt not in seen and nxt != lost")
_R_NO_LOST = _r("nxt not in seen")
_R_TO_LOST = _r("nxt not in seen and nxt == lost")
_R_NO_SEEN = _r("nxt != lost")


def _w(test: str) -> str:
    return (_R + "\n\n"
            "def weak_links(graph, starts, goal):\n"
            "    weak = []\n"
            "    for node in graph:\n"
            "        if node not in starts and node != goal:\n"
            "            cut = False\n"
            "            for start in starts:\n"
            f"                if {test}:\n"
            "                    cut = True\n"
            "            if cut:\n"
            "                weak.append(node)\n"
            "    return weak\n")


_W_START = _w("...")
_W = _w("not reaches(graph, start, goal, node)")
_W_NO_NOT = _w("reaches(graph, start, goal, node)")
_W_SWAPPED = _w("not reaches(graph, node, goal, start)")

EXERCISES = {
    "suppliers": FunctionBox(
        name="suppliers",
        function="suppliers",
        start=_S_START,
        solution=_S,
        show=_shown,
        compare=_same_names,
        visible=[(_CHAIN, "TSMC")],
        hidden=[(_CHAIN, "CoWoS"), (_CHAIN, "EUV"), (_CHAIN, "GPU"), (SMALL, "C"), (SMALL, "A")],
        first=[_DOTS],
        picture=suppliers_picture,
        mistakes=[
            Mistake("customers", wrong=_S_CUSTOMERS,
                    en="`{call}` gives {got}, and it should give {want}: those are the customers of the node, where its own arrows point. Which nodes have an arrow that points to it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de afnemers van de node, waar de eigen pijlen heen wijzen. Welke nodes hebben een pijl die naar de node wijst?"),
            Mistake("never", wrong=_S_NEVER,
                    en="`{call}` gives {got}, and it should give {want}: `customers` is a list of names, and a list is never equal to one name. Which word asks whether a value is one of the items of a list?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `customers` is een lijst met namen, en een lijst is nooit gelijk aan één naam. Welk woord vraagt of een waarde een van de items van een lijst is?"),
            Mistake("itself", wrong=_S_ITSELF,
                    en="`{call}` gives {got}, and it should give {want}: each time, your function adds `node`, the node you ask about. Which name belongs in `found`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke keer voegt je functie `node` toe, de node waar je naar vraagt. Welke naam hoort in `found`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that every `name` whose `customers` hold `node` goes into `found`.",
                      "nl": "Vervang de `...` zodat elke `name` met `node` tussen de `customers` in `found` komt."},
            "arguments": {"en": "The check calls `{call}`, with a graph and a node, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(graph, node)`?",
                          "nl": "De check roept `{call}` aan, met een graaf en een node, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(graph, node)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function add each `name` whose list `customers` holds `node`, and no other names?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Voegt je functie elke `name` toe met `node` in de lijst `customers`, en geen andere namen?"},
            "almost": {"en": "Right for TSMC. But `{call}` gives {got}, and it should give {want}. Does your function look through `graph`, and use no fixed names?",
                       "nl": "Goed voor TSMC. Maar `{call}` geeft {got}, en het moet {want} zijn. Kijkt je functie in `graph`, en gebruikt je functie geen vaste namen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return found`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return found`?"},
            "correct": {"en": "Right in all {n} cases. TSMC gets something from NVIDIA, AMD and ASML, and CoWoS from four nodes. In the picture: which nodes have no supplier at all, and why?",
                        "nl": "Goed in alle {n} gevallen. TSMC krijgt iets van NVIDIA, AMD en ASML, en CoWoS van vier nodes. In het plaatje: welke nodes hebben helemaal geen leverancier, en waarom?"},
        },
    ),
    "reaches": FunctionBox(
        name="reaches",
        function="reaches",
        start=_R_START,
        solution=_R,
        show=_shown,
        compare=_same_answer,
        visible=[(_CHAIN, "EUV", "GPU", "ASML")],
        hidden=[(_CHAIN, "HBM", "GPU", "Samsung"), (_CHAIN, "design", "GPU", "NVIDIA"), (_CHAIN, "design", "GPU", "TSMC"),
                (_CHAIN, "HBM", "GPU", "TSMC"), (SMALL, "A", "C", "B"), (SMALL, "A", "C", "C"), (LOOP, "B", "D", "A"),
                (LOOP, "A", "D", "C")],
        first=[_DOTS],
        picture=reaches_picture,
        mistakes=[
            Mistake("no-lost", wrong=_R_NO_LOST,
                    en="`{call}` gives {got}, and it should give {want}: your search still walks through the lost node. Which nodes should never go on the frontier?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je zoektocht loopt nog door de weggevallen node. Welke nodes mogen nooit op de frontier komen?"),
            Mistake("to-lost", wrong=_R_TO_LOST,
                    en="`{call}` gives {got}, and it should give {want}: your search only goes to the lost node, and to no other. Which nodes should it skip, and which should it visit?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je zoektocht gaat alleen naar de weggevallen node, en naar geen andere. Welke nodes moet de zoektocht overslaan, en welke bezoeken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that lets `nxt` onto the frontier only when it is new and not the lost node.",
                      "nl": "Vervang de `...` door de test die `nxt` alleen op de frontier laat als de node nieuw is en niet de weggevallen node."},
            "arguments": {"en": "The check calls `{call}`, with a graph, a start, a goal and a lost node, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(graph, start, goal, lost)`?",
                          "nl": "De check roept `{call}` aan, met een graaf, een start, een doel en een weggevallen node, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(graph, start, goal, lost)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `nxt` go on the frontier only when it is not in `seen` yet and is not `lost`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Komt `nxt` alleen op de frontier als de node nog niet in `seen` zit en niet `lost` is?"},
            "almost": {"en": "Right for EUV without ASML. But `{call}` gives {got}, and it should give {want}. Does your function search along the arrows of `graph`, and skip only `lost`?",
                       "nl": "Goed voor EUV zonder ASML. Maar `{call}` geeft {got}, en het moet {want} zijn. Zoekt je functie langs de pijlen van `graph`, en slaat je functie alleen `lost` over?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still give back `True` at the goal and `False` at the end?",
                          "nl": "Met `{call}` geeft je functie niets terug. Geeft je functie nog `True` terug bij het doel en `False` aan het eind?"},
            "unreached": {"en": "With `{call}`, your function gives nothing back: when the frontier runs empty, does it still end with `return False`?",
                          "nl": "Met `{call}` geeft je functie niets terug: als de frontier leeg raakt, eindigt je functie dan nog met `return False`?"},
            "slow": {"en": "On a graph whose arrows go round in a circle, your search is still not done after 2 seconds. Does `nxt` go on the frontier only when it is not in `seen` yet?",
                     "nl": "Je zoektocht is na 2 seconden nog niet klaar op een graaf met pijlen die in een rondje gaan. Komt `nxt` alleen op de frontier als de node nog niet in `seen` zit?"},
            "correct": {"en": "Right in all {n} cases, also on a graph whose arrows go round in a circle. Without ASML, EUV is cut off; without Samsung, HBM still gets through. In the picture: which companies leave a start without a path?",
                        "nl": "Goed in alle {n} gevallen, ook op een graaf met pijlen die in een rondje gaan. Zonder ASML is EUV afgesneden; zonder Samsung komt HBM er nog door. In het plaatje: welke bedrijven laten een start zonder pad achter?"},
        },
    ),
    "weak": FunctionBox(
        name="weak",
        function="weak_links",
        start=_W_START,
        solution=_W,
        show=_shown,
        compare=_same_names,
        visible=[(_CHAIN, _STARTS, "GPU")],
        hidden=[(_TWO, _STARTS, "GPU"), (SMALL, ["A"], "C"), (LINE, ["A"], "D"), (TWO_STARTS, ["A", "B"], "D")],
        first=[_DOTS],
        picture=weak_picture,
        mistakes=[
            Mistake("no-not", wrong=_W_NO_NOT,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the nodes without which a start still gets through. Which way round should the test be?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de nodes waarzonder een start er nog door komt. Hoe moet de test andersom?"),
            Mistake("swapped", wrong=_W_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your search begins at `node` and leaves out `start`. Which node should the search begin at, and which one is lost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je zoektocht begint bij `node` en laat `start` weg. Bij welke node moet de zoektocht beginnen, en welke node is weggevallen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that is true when `start` no longer reaches `goal` without `node`.",
                      "nl": "Vervang de `...` door de test die waar is als `start` zonder `node` niet meer bij `goal` komt."},
            "arguments": {"en": "The check calls `{call}`, with a graph, a list of starts and a goal, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(graph, starts, goal)`?",
                          "nl": "De check roept `{call}` aan, met een graaf, een lijst met starts en een doel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(graph, starts, goal)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `cut` become `True` when your `reaches` says that `start` no longer gets to `goal` with `node` lost?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Wordt `cut` `True` als je `reaches` zegt dat `start` niet meer bij `goal` komt met `node` weggevallen?"},
            "almost": {"en": "Right for the chain. But `{call}` gives {got}, and it should give {want}. Does your function use `graph`, `starts` and `goal`, and no fixed names?",
                       "nl": "Goed voor de keten. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `graph`, `starts` en `goal`, en geen vaste namen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Do `reaches` and `weak_links` still give back their answers with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Geven `reaches` en `weak_links` het antwoord nog terug met `return`?"},
            "unreached": {"en": "With `{call}`, `weak_links` gives nothing back. Does it still end with `return weak`?",
                          "nl": "Met `{call}` geeft `weak_links` niets terug. Eindigt de functie nog met `return weak`?"},
            "correct": {"en": "Right in all {n} cases. Three weak links in the chain: ASML, TSMC and CoWoS, two of them in one company. In the picture: why does ASML stay a weak link with a second foundry?",
                        "nl": "Goed in alle {n} gevallen. Drie zwakke schakels in de keten: ASML, TSMC en CoWoS, waarvan twee in één bedrijf. In het plaatje: waarom blijft ASML een zwakke schakel met een tweede foundry?"},
        },
    ),
}

# The lesson is done when these are correct. "software" is the choice question after the demo.
REQUIRED = ["suppliers", "reaches", "weak", "software"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("suppliers", _S_START, "empty", None),
    ("suppliers", "", "empty", None),
    ("suppliers", _S, "correct", None),
    ("suppliers", _s("if node in graph[name]:\n    found.append(name)"), "correct", None),
    ("suppliers", _s("if customers.count(node) > 0:\n    found.append(name)"), "correct", None),
    ("suppliers", _S_CUSTOMERS, "wrong", "customers"),
    ("suppliers", _S_NEVER, "wrong", "never"),
    ("suppliers", _S_ITSELF, "wrong", "itself"),
    ("suppliers", "def suppliers(graph, node):\n    return [\"NVIDIA\", \"AMD\", \"ASML\"]\n", "almost", None),
    ("suppliers", _s("if node in customer:\n    found.append(name)"), "error", None),
    ("suppliers", _s("if node not in customers:\n    found.append(name)"), "wrong", None),
    ("suppliers", _S.replace("def suppliers(graph, node):", "def suppliers(graph):"), "error", "arguments"),
    ("suppliers", _S.replace("    return found\n", ""), "wrong", "no-return"),
    ("suppliers", _S.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("suppliers", _S.replace("    return found\n", "    extra = ...\n    return found\n"), "wrong", "dots-left"),
    ("suppliers", "x = 1\n", "wrong", "no-function"),
    ("reaches", _R_START, "empty", None),
    ("reaches", "", "empty", None),
    ("reaches", _R, "correct", None),
    ("reaches", _r("nxt != lost and nxt not in seen"), "correct", None),
    ("reaches", _r("not (nxt in seen or nxt == lost)"), "correct", None),
    ("reaches", _R_NO_LOST, "wrong", "no-lost"),
    ("reaches", _R_TO_LOST, "wrong", "to-lost"),
    ("reaches", _R_NO_SEEN, "slow", None),
    ("reaches", "def reaches(graph, start, goal, lost):\n    return False\n", "almost", None),
    ("reaches", _r("nxt not in seen and nxt != lose"), "error", None),
    ("reaches", _R.replace("return True", "return X").replace("return False", "return True").replace("return X", "return False"),
     "wrong", None),
    ("reaches", _R.replace("def reaches(graph, start, goal, lost):", "def reaches(graph, start, goal):"), "error",
     "arguments"),
    ("reaches", _R.replace("return True", "True").replace("    return False\n", ""), "wrong", "no-return"),
    ("reaches", _R.replace("    return False\n", ""), "wrong", "unreached"),
    ("reaches", _R.replace("    return False\n", "    print(False)\n"), "wrong", "prints"),
    ("reaches", _R.replace("    return False\n", "    extra = ...\n    return False\n"), "wrong", "dots-left"),
    ("reaches", "x = 1\n", "wrong", "no-function"),
    ("weak", _W_START, "empty", None),
    ("weak", "", "empty", None),
    ("weak", _W, "correct", None),
    ("weak", _w("reaches(graph, start, goal, node) == False"), "correct", None),
    ("weak", _w("not reaches(graph, start, goal, node) and node not in weak"), "correct", None),
    ("weak", _W_NO_NOT, "wrong", "no-not"),
    ("weak", _W_SWAPPED, "wrong", "swapped"),
    ("weak", "def weak_links(graph, starts, goal):\n    return [\"ASML\", \"TSMC\", \"CoWoS\"]\n", "almost", None),
    ("weak", _w("not reaches(graph, start, goal, nodes)"), "error", None),
    ("weak", _w("not reaches(graph, start, goal, goal)"), "wrong", None),
    ("weak", _W.replace("def weak_links(graph, starts, goal):", "def weak_links(graph, starts):"), "error", "arguments"),
    ("weak", _W.replace("return ", ""), "wrong", "no-return"),
    ("weak", _W.replace("    return weak\n", ""), "wrong", "unreached"),
    ("weak", _W.replace("    return weak\n", "    print(weak)\n"), "wrong", "prints"),
    ("weak", _W.replace("    return weak\n", "    extra = ...\n    return weak\n"), "wrong", "dots-left"),
    ("weak", "x = 1\n", "wrong", "no-function"),
]
