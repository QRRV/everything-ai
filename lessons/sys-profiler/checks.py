# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-profiler: the slowest row of a profile, the share of each row, and the time of an epoch
when one operation is made faster; the pictures of the learner's functions, the picture of the idea, and the demo that
profiles an epoch of the digit network with the DataLoader and with its own slices, on the learner's computer.

The numbers. PROFILE is one profile of one epoch of the digit MLP of the lesson (784, 64, 10, ReLU, SGD with lr 0.5, a
DataLoader with mini-batches of 64 over the 6,000 training digits of qmnist-small.npz), recorded with
torch.profiler.profile on the course's computer (4 threads, PyTorch 2.14, CPU) after one epoch to warm up: of seven
runs, the one with the median total self time. Across the seven runs the matrix products (aten::addmm and aten::mm)
took 10.0 to 12.1% of the self time, and the DataLoader's own row 24.6 to 25.8%. One epoch took 0.065 s without the
profiler (fastest of nine) and about 0.19 to 0.31 s with it. COURSE_DEMO is what demo() measured on the same computer
(the median of five runs of demo(), for each number on its own).

The rows of the check are Row objects with the attributes of a row of prof.key_averages() that the lesson uses: key,
count, self_cpu_time_total and cpu_time_total, in µs. Every value a learner's code gives back is shown through
html.escape."""
import copy
import html
import math
import os
import time

from everything_ai import check, paths, yours
from everything_ai.check import FunctionBox, Mistake

# The profiler's library writes its start and stop, and on a computer without an NVIDIA GPU an error about it, to the
# output of the cell; this keeps it quiet, for the worked example and the demo alike.
os.environ.setdefault("KINETO_LOG_LEVEL", "6")

LESSON = "sys-profiler"
LANGS = ("en", "nl")
DIGITS = paths.ROOT / "data" / "qmnist-small.npz"


class Row:
    """One row of prof.key_averages(): the name of an operation, how often it ran, and its self and total time in µs."""

    def __init__(self, key, count, self_cpu_time_total, cpu_time_total):
        self.key = key
        self.count = count
        self.self_cpu_time_total = self_cpu_time_total
        self.cpu_time_total = cpu_time_total

    def __repr__(self):
        return f'Row("{self.key}", {self.count}, {self.self_cpu_time_total}, {self.cpu_time_total})'


# ======== one epoch of the digit network, profiled on the course's computer ===============================================

PROFILE = [   # (key, count, self µs, total µs), in the profiler's order
    ("aten::empty", 4, 23, 23),
    ("aten::random_", 2, 26, 26),
    ("aten::item", 2, 4, 7),
    ("aten::_local_scalar_dense", 2, 3, 3),
    ("enumerate(DataLoader)#_SingleProcessDataLoaderIter.__next__", 95, 20463, 48107),
    ("aten::randperm", 4, 109, 233),
    ("aten::scalar_tensor", 2, 9, 9),
    ("aten::resize_", 4, 3, 3),
    ("aten::resolve_conj", 1036, 128, 128),
    ("aten::resolve_neg", 2, 1, 1),
    ("aten::select", 12000, 10854, 14115),
    ("aten::as_strided", 19128, 5150, 5150),
    ("aten::stack", 188, 3163, 13399),
    ("aten::cat", 188, 5862, 6363),
    ("aten::narrow", 94, 301, 501),
    ("aten::slice", 94, 165, 200),
    ("aten::view", 282, 334, 334),
    ("aten::unsqueeze", 6000, 2399, 3803),
    ("aten::linear", 188, 333, 8520),
    ("aten::t", 846, 1437, 2358),
    ("aten::transpose", 846, 552, 921),
    ("aten::addmm", 188, 6273, 7188),
    ("aten::expand", 188, 227, 308),
    ("aten::copy_", 188, 549, 549),
    ("aten::relu", 94, 487, 1007),
    ("aten::clamp_min", 94, 520, 520),
    ("aten::cross_entropy_loss", 94, 287, 2688),
    ("aten::log_softmax", 94, 206, 1568),
    ("aten::to", 94, 45, 45),
    ("aten::_log_softmax", 94, 1316, 1316),
    ("aten::nll_loss_nd", 94, 151, 833),
    ("aten::nll_loss", 94, 154, 682),
    ("aten::nll_loss_forward", 94, 528, 528),
    ("Optimizer.zero_grad#SGD.zero_grad", 94, 1619, 1619),
    ("aten::ones_like", 94, 187, 623),
    ("aten::empty_like", 94, 138, 374),
    ("aten::empty_strided", 94, 236, 236),
    ("aten::fill_", 282, 264, 264),
    ("autograd::engine::evaluate_function: NllLossBackward0", 94, 378, 1340),
    ("NllLossBackward0", 94, 280, 963),
    ("aten::nll_loss_backward", 94, 642, 682),
    ("aten::zero_", 94, 40, 40),
    ("autograd::engine::evaluate_function: LogSoftmaxBackward0", 94, 195, 1044),
    ("LogSoftmaxBackward0", 94, 231, 849),
    ("aten::_log_softmax_backward_data", 94, 618, 618),
    ("autograd::engine::evaluate_function: AddmmBackward0", 188, 1027, 8008),
    ("AddmmBackward0", 188, 749, 5621),
    ("aten::mm", 282, 3784, 3854),
    ("aten::sum", 188, 892, 1095),
    ("autograd::engine::evaluate_function: torch::autograd::AccumulateGrad", 376, 424, 1401),
    ("torch::autograd::AccumulateGrad", 376, 524, 977),
    ("aten::detach", 376, 235, 454),
    ("detach", 376, 219, 219),
    ("autograd::engine::evaluate_function: TBackward0", 188, 257, 747),
    ("TBackward0", 188, 150, 490),
    ("autograd::engine::evaluate_function: ReluBackward0", 94, 146, 943),
    ("ReluBackward0", 94, 191, 796),
    ("aten::threshold_backward", 94, 606, 606),
    ("Optimizer.step#SGD.step", 94, 4406, 6973),
    ("aten::add_", 376, 2567, 2567),
]

LOADER = "enumerate(DataLoader)#_SingleProcessDataLoaderIter.__next__"
DATA_ROWS = [LOADER, "aten::select", "aten::stack", "aten::cat"]   # the DataLoader's label and what it calls most
MATRIX_ROWS = ["aten::addmm", "aten::mm"]
EXAMPLES = 6000
BATCH = 64
EPOCH_SECONDS = 0.065          # one epoch without the profiler, fastest of nine
PROFILED_SECONDS = (0.19, 0.31)   # one epoch with the profiler on, seven runs
FASTER = 10                    # the speed-up of the picture of exercise 3
TOP = 8                        # the rows of the pictures
PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together

# what demo() measured on the course's computer, the median of five runs for each number: the total time of each label
# with the profiler on, in µs, and the fastest of five epochs without the profiler, in seconds
COURSE_DEMO = {
    "loader": {"parts": {"data": 51020, "forward": 18778, "backward": 30748, "optimizer": 8283}, "seconds": 0.0707},
    "slices": {"parts": {"data": 6359, "forward": 14309, "backward": 25446, "optimizer": 7843}, "seconds": 0.0402},
}
PARTS = ["data", "forward", "backward", "optimizer"]

# ======== the learner's three functions, as the course writes them ==========================================================


def slowest(rows):
    best = rows[0]
    for row in rows:
        if row.self_cpu_time_total > best.self_cpu_time_total:
            best = row
    return best.key


def shares(rows):
    total = 0
    for row in rows:
        total = total + row.self_cpu_time_total
    out = {}
    for row in rows:
        out[row.key] = 100 * row.self_cpu_time_total / total
    return out


def after_speedup(rows, key, faster):
    total = 0
    for row in rows:
        if row.key == key:
            total = total + row.self_cpu_time_total / faster
        else:
            total = total + row.self_cpu_time_total
    return total


def rows() -> list:
    """The profile as Row objects, a new list each time, so that a learner's function cannot change the course's."""
    return [Row(*r) for r in PROFILE]


def top(n: int = TOP) -> list:
    """The n rows with the most self time, the most first."""
    out = []
    left = rows()
    for _ in range(min(n, len(left))):
        best = left[0]
        for r in left:
            if r.self_cpu_time_total > best.self_cpu_time_total:
                best = r
        out.append(best)
        left = [r for r in left if r is not best]
    return out


def facts() -> dict:
    table = {r.key: r for r in rows()}
    whole = sum(r.self_cpu_time_total for r in table.values())
    share = shares(rows())
    return {
        "whole": whole,
        "rows": len(table),
        "slowest": slowest(rows()),
        "share": share,
        "data": sum(share[k] for k in DATA_ROWS),
        "matrix": sum(share[k] for k in MATRIX_ROWS),
        "batches": math.ceil(EXAMPLES / BATCH),
        "last_batch": EXAMPLES - (EXAMPLES // BATCH) * BATCH,
        "saved": {r.key: 100 * (1 - after_speedup(rows(), r.key, FASTER) / whole) for r in top(6)},
        "top_share": sum(share[r.key] for r in top()),
        "linear": (table["aten::linear"].cpu_time_total, table["aten::linear"].self_cpu_time_total),
        "loader": (table[LOADER].cpu_time_total, table[LOADER].self_cpu_time_total),
        "demo_parts": {v: {p: 100 * COURSE_DEMO[v]["parts"][p] / sum(COURSE_DEMO[v]["parts"].values()) for p in PARTS}
                       for v in COURSE_DEMO},
        "demo_speed": COURSE_DEMO["loader"]["seconds"] / COURSE_DEMO["slices"]["seconds"],
    }


# ======== drawing ===========================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _local(text_: str, lang: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else text_


def whole(n: float, lang: str) -> str:
    """A whole number with its thousands marked: 1,287,000, in Dutch 1.287.000."""
    return _local(f"{int(round(n)):,}", lang).replace("-", "−")


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals and its thousands marked: 21.6, in Dutch 21,6."""
    return _local(f"{x:,.{digits}f}", lang).replace("-", "−")


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


_HALO = ";paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", halo: bool = False) -> str:
    """A text; with a halo, a line drawn before it stops short of the letters."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre{_HALO if halo else ""}" '
            f'xml:space="preserve">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, style: str, rx: float = 1.5) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" style="{style}"/>'




def _ms(us: float, lang: str, digits: int = 1) -> str:
    """Microseconds as milliseconds for a picture: 20.5, in Dutch 20,5."""
    return number(us / 1000, lang, digits)


def _short(key: str) -> str:
    """The name of a row, short enough for the left column of a picture."""
    if key.startswith("enumerate(DataLoader)"):
        return "enumerate(DataLoader)…__next__"
    return key if len(key) <= 30 else key[:29] + "…"


def _square(x: float, y: float, style: str) -> str:
    return _rect(x, y, 8, 8, style, 1)


_SELF = "fill:var(--ea-ink-2)"
_INSIDE = "fill:var(--ea-ink-3);opacity:0.45"

IDEA_TEXT = {
    "en": {"self": "self time", "inside": "time in the operations it calls", "total": "total", "self_col": "self",
           "unit": "ms in one epoch",
           "alt": "Bars of one epoch of the digit network: the DataLoader's row takes 48.1 ms in total, of which 20.5 "
                  "ms are its own work and the rest goes to aten::select and aten::stack below it, with their own "
                  "self and total times."},
    "nl": {"self": "self time", "inside": "tijd in de bewerkingen die het aanroept", "total": "totaal",
           "self_col": "self", "unit": "ms in één epoch",
           "alt": "Balken van één epoch van het cijfer-netwerk: de rij van de DataLoader kost in totaal 48,1 ms, "
                  "waarvan 20,5 ms eigen werk is en de rest naar aten::select en aten::stack eronder gaat, "
                  "elk met een eigen self time en totale tijd."},
}


def idea_picture(lang: str) -> str:
    """A flame graph in small: the DataLoader's row on top, the two operations it calls most below it."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    table = {r.key: r for r in rows()}
    loader, select, stack = table[LOADER], table["aten::select"], table["aten::stack"]
    x0, scale = 10, 310 / loader.cpu_time_total
    parts = [_square(x0, 4, _SELF), _t(x0 + 12, 11.5, w["self"], 9, 400, "var(--ea-ink-2)"),
             _square(x0 + 80, 4, _INSIDE), _t(x0 + 92, 11.5, w["inside"], 9, 400, "var(--ea-ink-2)")]

    def bar(x, y, r):
        inside = r.cpu_time_total - r.self_cpu_time_total
        parts.append(_rect(x, y, inside * scale, 18, _INSIDE, 0))
        parts.append(_rect(x + inside * scale, y, r.self_cpu_time_total * scale, 18, _SELF, 0))
        parts.append(_line(x + inside * scale, y, x + inside * scale, y + 18, "var(--ea-page)", 1.5))
        return x + r.cpu_time_total * scale

    parts.append(_t(x0, 34, _short(LOADER), 9, 600, "var(--ea-ink)"))
    bar(x0, 38, loader)
    end = bar(x0, 58, select)
    parts.append(_line(end, 58, end, 76, "var(--ea-page)", 1.5))
    bar(end, 58, stack)
    parts.append(_t(x0, 88, "aten::select", 9, 600, "var(--ea-ink)"))
    parts.append(_t(end + 3, 88, "aten::stack", 9, 600, "var(--ea-ink)"))
    y = 112
    parts.append(_t(250, y, w["total"], 9, 600, "var(--ea-ink-3)", "end"))
    parts.append(_t(320, y, w["self_col"], 9, 600, "var(--ea-ink-3)", "end"))
    parts.append(_line(x0, y + 4, 320, y + 4, "var(--ea-line)", 1))
    for k, r in enumerate((loader, select, stack)):
        yy = y + 18 + k * 14
        parts.append(_t(x0, yy, _short(r.key), 9, 400, "var(--ea-ink-2)"))
        parts.append(_t(250, yy, _ms(r.cpu_time_total, lang) + " ms", 9, 600, "var(--ea-ink)", "end"))
        parts.append(_t(320, yy, _ms(r.self_cpu_time_total, lang) + " ms", 9, 600, "var(--ea-ink)", "end"))
    return _svg(y + 18 + 3 * 14, w["alt"], parts)


# ======== the pictures of the learner's functions =========================================================================

YOURS_TEXT = {
    "en": {
        "slowest": {
            "title": "Your ranking of the slowest operations",
            "intro": "Your `slowest` on the profile of one epoch on the course's computer, six times over: each time "
                     "it picks the slowest of the rows that are left. The bars are their self times.",
            "times": "{n} times", "once": "once",
            "none": "Your `slowest` stops with an error, takes too long, or gives a name that is not in the profile, "
                    "so the picture waits.",
            "right": "The DataLoader's own work comes first, then aten::select, which runs 12,000 times: handing out "
                     "the mini-batches costs more than the matrix product aten::addmm, in third place.",
            "off": "As number {n}, your function picks `{got}`, with {got_ms} ms, and the slowest row left is "
                   "`{want}`, with {want_ms} ms.",
            "alt": "Bars for the six rows your function picks one after the other as the slowest, with their self "
                   "times and how often each ran.",
        },
        "shares": {
            "title": "Your shares",
            "intro": "The eight rows with the most self time in the profile of one epoch, with the share your "
                     "`shares` gives each of them.",
            "all": "all {n} rows together: {s}%",
            "none": "Your `shares` stops with an error, takes too long, or does not give a number for each row, so "
                    "the picture waits.",
            "right": "These eight rows take 72% of the time. The DataLoader's row with aten::select, aten::stack and "
                     "aten::cat takes almost half; the two matrix products, aten::addmm and aten::mm, 12%.",
            "off": "Your function gives `{got}` for `{name}`, and its share is `{want}`.",
            "sum": "Your shares of all {n} rows add up to {s}%, and shares of the whole add up to 100%.",
            "alt": "Bars for the share of the eight slowest rows of the profile, as your function gives it.",
        },
        "speedup": {
            "title": "Your epoch with one operation ten times as fast",
            "intro": "For each of the six slowest rows: the time of the epoch when only that operation is ten times "
                     "as fast, as your `after_speedup` gives it. The line is the epoch as it was: 83.1 ms.",
            "unit": "ms of self time in the epoch",
            "none": "Your `after_speedup` stops with an error, takes too long, or does not give a number for each "
                    "row, so the picture waits.",
            "right": "Ten times as fast, the DataLoader's own work saves 22% of the epoch, and aten::addmm only 7%: "
                     "speed up what takes the most time first.",
            "off": "With `{name}` ten times as fast, your function gives `{got}`, and the epoch then takes `{want}` "
                   "µs.",
            "alt": "Bars for the time of the epoch when one of the six slowest operations is ten times as fast, as "
                   "your function gives it, beside a line for the epoch as it was.",
        },
    },
    "nl": {
        "slowest": {
            "title": "Jouw volgorde van de traagste bewerkingen",
            "intro": "Je `slowest` op het profiel van één epoch op de computer van de course, zes keer achter elkaar: "
                     "elke keer kiest de functie de traagste van de rijen die over zijn. De balken zijn de self "
                     "times.",
            "times": "{n} keer", "once": "één keer",
            "none": "Je `slowest` stopt met een fout, duurt te lang, of geeft een naam die niet in het profiel staat, "
                    "dus wacht het plaatje.",
            "right": "Eerst komt het eigen werk van de DataLoader, daarna aten::select (12.000 keer): de "
                     "mini-batches uitdelen kost meer dan het matrixproduct aten::addmm, op de derde plaats.",
            "off": "Je functie kiest als nummer {n} `{got}` ({got_ms} ms), en de traagste rij die nog over was, is "
                   "`{want}` ({want_ms} ms).",
            "alt": "Balken voor de zes rijen die je functie na elkaar als traagste kiest, elk met de self time en "
                   "hoe vaak de bewerking draaide.",
        },
        "shares": {
            "title": "Jouw aandelen",
            "intro": "De acht rijen met de meeste self time in het profiel van één epoch, met het aandeel dat je "
                     "`shares` elke rij geeft.",
            "all": "alle {n} rijen samen: {s}%",
            "none": "Je `shares` stopt met een fout, duurt te lang, of geeft niet voor elke rij een getal, dus wacht "
                    "het plaatje.",
            "right": "Deze acht rijen nemen 72% van de tijd. De rij van de DataLoader met aten::select, aten::stack "
                     "en aten::cat neemt bijna de helft; de twee matrixproducten (aten::addmm en aten::mm) 12%.",
            "off": "Je functie geeft `{got}` voor `{name}`, en het aandeel is `{want}`.",
            "sum": "Je aandelen van alle {n} rijen tellen op tot {s}%, en aandelen van het geheel tellen op tot "
                   "100%.",
            "alt": "Balken voor het aandeel van de acht traagste rijen van het profiel, zoals je functie het "
                   "uitrekent.",
        },
        "speedup": {
            "title": "Jouw epoch met één bewerking tien keer zo snel",
            "intro": "Voor elk van de zes traagste rijen: de tijd van de epoch met alleen deze bewerking tien keer zo "
                     "snel, zoals je `after_speedup` het uitrekent. De lijn is de epoch zonder versnelling: 83,1 ms.",
            "unit": "ms self time in de epoch",
            "none": "Je `after_speedup` stopt met een fout, duurt te lang, of geeft niet voor elke rij een getal, "
                    "dus wacht het plaatje.",
            "right": "Tien keer zo snel bespaart het eigen werk van de DataLoader 22% van de epoch, en aten::addmm "
                     "slechts 7%: versnel eerst wat de meeste tijd kost.",
            "off": "Met `{name}` tien keer zo snel geeft je functie `{got}`, en de epoch kost dan `{want}` µs.",
            "alt": "Balken voor de tijd van de epoch als een van de zes traagste bewerkingen tien keer zo snel is, "
                   "zoals je functie het uitrekent, naast een lijn voor de epoch zonder versnelling.",
        },
    },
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


def _real(v):
    """v as a float when it is one finite number (not a bool), else None."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        try:
            import numpy as np
            if isinstance(v, np.ndarray) and v.size == 1 and v.dtype.kind in "iuf":
                v = v.item()
            elif isinstance(v, (np.integer, np.floating)):
                v = v.item()
            else:
                return None
        except ImportError:
            return None
    try:
        v = float(v)
    except (OverflowError, ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None


def _code_number(v) -> str:
    """A number the way code writes it: 369.0, 1.125, 0.12701829924650163."""
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r))
    return repr(r) if 1e-4 <= abs(r) < 1e15 or r == 0 else f"{r:.6g}"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-30)


def _value_label(parts: list, x_end: float, y: float, shown: str, off: bool) -> None:
    """The number of a bar: right of its end, or inside its end when it would not fit."""
    if x_end + 4 + 6.2 * len(shown) < 330:
        parts.append(_t(x_end + 4, y, shown, 9.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", halo=True))
    else:
        parts.append(_t(x_end - 4, y, shown, 9.5, 600, "var(--ea-page)", "end"))



def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _copy_rows(rows_: list) -> list:
    return [Row(r.key, r.count, r.self_cpu_time_total, r.cpu_time_total) for r in rows_]


def _ranking(fn):
    """The learner's slowest six times over, each time on the rows that are left: (pick, slowest left) for each round,
    or None as soon as a pick is not one of the rows that are left."""
    left = rows()
    out = []
    for _ in range(6):
        got = fn(_copy_rows(left))
        keys = [r.key for r in left]
        if not isinstance(got, str) or got not in keys:
            return None
        want = left[0]
        for r in left:
            if r.self_cpu_time_total > want.self_cpu_time_total:
                want = r
        out.append((left[keys.index(got)], want))
        left = [r for r in left if r.key != got]
    return out


def slowest_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["slowest"]
    fn = _fn(seen)
    picks = _call(lambda: _ranking(fn)) if fn else _STOPPED
    if not isinstance(picks, list):
        return _none(w)
    scale, row = 250 / top(1)[0].self_cpu_time_total, 30
    parts, said = [], w["right"]
    for k, (pick, want) in enumerate(picks):
        y = k * row
        off = pick.self_cpu_time_total != want.self_cpu_time_total
        parts.append(_t(6, y + 11, f"{k + 1}. {_short(pick.key)}", 9.5, 600, "var(--ea-ink)"))
        times = w["once"] if pick.count == 1 else w["times"].format(n=whole(pick.count, lang))
        parts.append(_t(324, y + 11, times, 9, 400, "var(--ea-ink-3)", "end"))
        width = max(pick.self_cpu_time_total * scale, 1.5)
        parts.append(_rect(6, y + 15, width, 10, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        parts.append(_t(6 + width + 4, y + 24, _ms(pick.self_cpu_time_total, lang) + " ms", 9, 600,
                        "var(--ea-loss-text)" if off else "var(--ea-ink)"))
        if off and said == w["right"]:
            said = w["off"].format(n=k + 1, got=_short(pick.key), got_ms=_ms(pick.self_cpu_time_total, lang, 2),
                                   want=_short(want.key), want_ms=_ms(want.self_cpu_time_total, lang, 2))
    body = (_note(w["intro"]) + _svg(len(picks) * row + 2, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


def shares_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["shares"]
    fn = _fn(seen)
    got = _call(lambda: fn(rows())) if fn else _STOPPED
    want = shares(rows())
    if not isinstance(got, dict):
        return _none(w)
    values = {}
    for key in want:
        values[key] = _real(got[key]) if key in got else None
    if any(v is None for v in values.values()):
        return _none(w)
    row, scale = 28, 300 / 31.5
    parts, said = [], w["right"]
    for k, r in enumerate(top()):
        y = k * row
        v = values[r.key]
        off = not _close(v, want[r.key])
        parts.append(_t(6, y + 11, _short(r.key), 9.5, 600, "var(--ea-ink)"))
        parts.append(_t(324, y + 11, number(v, lang, 1) + "%", 9.5, 600,
                        "var(--ea-loss-text)" if off else "var(--ea-ink)", "end"))
        width = max(min(v, 31.5) * scale, 1.5) if v > 0 else 1.5
        parts.append(_rect(6, y + 15, width, 9, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(v), name=_short(r.key), want=_code_number(want[r.key]))
    total = sum(values.values())
    all_right = all(_close(values[k], want[k]) for k in want)
    if said == w["right"] and not all_right:
        said = w["sum"].format(n=len(want), s=number(total, lang, 1))
    y = len(top()) * row + 12
    parts.append(_t(6, y, w["all"].format(n=len(want), s=number(total, lang, 1)), 9.5, 600,
                    "var(--ea-ink-2)" if all_right else "var(--ea-loss-text)"))
    body = (_note(w["intro"]) + _svg(y + 6, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


def _saved(v: float, whole_: float, lang: str) -> str:
    """How much of the epoch is saved, as the picture writes it: −22%, or +222% when the epoch got longer."""
    p = 100 * (1 - v / whole_)
    return ("−" if p >= 0 else "+") + number(abs(p), lang, 0) + "%"


def speedup_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["speedup"]
    fn = _fn(seen)
    chosen = top(6)
    got = _call(lambda: [fn(rows(), r.key, FASTER) for r in chosen]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None for v in values):
        return _none(w)
    whole_ = sum(r.self_cpu_time_total for r in rows())
    top_, row, scale = 16, 30, 270 / whole_
    x_whole = 6 + whole_ * scale
    bottom = top_ + len(chosen) * row
    parts = [_line(x_whole, 12, x_whole, bottom, "var(--ea-ink-3)", 1),
             _t(x_whole, 9, _ms(whole_, lang) + " ms", 9, 600, "var(--ea-ink-2)", "middle")]
    said = w["right"]
    for k, (r, v) in enumerate(zip(chosen, values)):
        y = top_ + k * row
        want = after_speedup(rows(), r.key, FASTER)
        off = not _close(v, want)
        parts.append(_t(6, y + 11, _short(r.key), 9.5, 600, "var(--ea-ink)", halo=True))
        parts.append(_t(324, y + 11, _ms(v, lang) + " ms, " + _saved(v, whole_, lang), 9.5, 600,
                        "var(--ea-loss-text)" if off else "var(--ea-ink)", "end", halo=True))
        width = max(min(v, 1.18 * whole_) * scale, 1.5) if v > 0 else 1.5
        if not off and v < whole_:
            parts.append(_rect(6 + width, y + 15, x_whole - 6 - width, 10, _INSIDE, 0))
        parts.append(_rect(6, y + 15, width, 10, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(v), name=_short(r.key), want=_code_number(want))
    parts.append(_t(6, bottom + 12, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = (_note(w["intro"]) + _svg(bottom + 18, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: one epoch with the DataLoader and with its own slices, profiled on the learner's computer =============

def demo() -> dict:
    """One epoch of the digit network in four labeled parts (data, forward, backward, optimizer), once with the
    DataLoader and once with slices of the tensors in a shuffled order: the total time of each label with the profiler
    on, in µs, and the fastest of five epochs without the profiler, in seconds."""
    import numpy as np
    import torch
    from torch import nn
    from torch.profiler import profile, record_function
    from torch.utils.data import DataLoader, TensorDataset

    with np.load(DIGITS) as data:
        X = torch.tensor(data["train_images"][:EXAMPLES], dtype=torch.float32) / 255
        y = torch.tensor(data["train_labels"][:EXAMPLES], dtype=torch.int64)
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(784, 64), nn.ReLU(), nn.Linear(64, 10))
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.SGD(model.parameters(), lr=0.5)
    loader = DataLoader(TensorDataset(X, y), batch_size=BATCH, shuffle=True)

    def epoch(version):
        if version == "slices":
            order = torch.randperm(len(X))
            batches = range(0, len(X), BATCH)
        else:
            it = iter(loader)
            batches = range(len(loader))
        for i in batches:
            with record_function("data"):
                if version == "slices":
                    idx = order[i:i + BATCH]
                    xb, yb = X[idx], y[idx]
                else:
                    xb, yb = next(it)
            with record_function("forward"):
                loss = loss_fn(model(xb), yb)
            with record_function("backward"):
                opt.zero_grad()
                loss.backward()
            with record_function("optimizer"):
                opt.step()

    with profile():   # the first profile of a process pays for starting the profiler: not counted
        epoch("loader")
    out = {}
    for version in ("loader", "slices"):
        epoch(version)
        with profile() as prof:
            epoch(version)
        table = {e.key: e for e in prof.key_averages()}
        parts = {p: float(table[p].cpu_time_total) for p in PARTS}
        seconds = []
        for _ in range(5):
            start = time.perf_counter()
            epoch(version)
            seconds.append(time.perf_counter() - start)
        out[version] = {"parts": parts, "seconds": min(seconds)}
    return out


DEMO_TEXT = {
    "en": {"versions": {"loader": "with the DataLoader", "slices": "with own slices"},
           "parts": {"data": "data", "forward": "forward pass", "backward": "backward pass", "optimizer": "optimizer"},
           "unit": "ms with the profiler on",
           "said": "Without the profiler, one epoch takes {loader} ms with the DataLoader and {slices} ms with own "
                   "slices: {speed} times as fast. Handing out the mini-batches took {before}% of the epoch, and "
                   "takes {after}% with the slices.",
           "alt": "Two bars for one epoch of the digit network, with the DataLoader and with own slices, each cut into "
                  "the time for the data, the forward pass, the backward pass and the optimizer, as the profiler "
                  "measured them."},
    "nl": {"versions": {"loader": "met de DataLoader", "slices": "met eigen slices"},
           "parts": {"data": "data", "forward": "forward pass", "backward": "backward pass", "optimizer": "optimizer"},
           "unit": "ms met de profiler aan",
           "said": "Zonder de profiler duurt één epoch {loader} ms met de DataLoader en {slices} ms met eigen slices: "
                   "{speed} keer zo snel. De mini-batches uitdelen kostte {before}% van de epoch, en kost {after}% "
                   "met de slices.",
           "alt": "Twee balken voor één epoch van het cijfer-netwerk, met de DataLoader en met eigen slices, elk "
                  "opgedeeld in de tijd voor de data, de forward pass, de backward pass en de optimizer, gemeten "
                  "door de profiler."},
}

_PART_STYLE = {"data": "fill:var(--ea-ink)", "forward": "fill:var(--ea-ink-2)", "backward": "fill:var(--ea-ink-3)",
               "optimizer": "fill:var(--ea-ink-3);opacity:0.5"}


def _part_share(measured: dict, version: str, part: str) -> float:
    parts = measured[version]["parts"]
    return 100 * parts[part] / sum(parts.values())


def demo_picture(measured: dict, lang: str) -> str:
    """The two epochs as stacked bars of their four parts, in ms with the profiler on."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    longest = max(sum(measured[v]["parts"].values()) for v in measured)
    x0, scale = 6, 250 / longest
    parts = []
    for k, part in enumerate(PARTS):
        x = x0 + k * 80
        parts.append(_square(x, 4, _PART_STYLE[part]))
        parts.append(_t(x + 12, 11.5, w["parts"][part], 9, 400, "var(--ea-ink-2)"))
    for k, version in enumerate(("loader", "slices")):
        y = 26 + k * 40
        parts.append(_t(x0, y + 9, w["versions"][version], 9.5, 600, "var(--ea-ink)"))
        start = 0
        for part in PARTS:
            v = measured[version]["parts"][part]
            parts.append(_rect(x0 + start * scale, y + 14, v * scale, 14, _PART_STYLE[part], 0))
            if start:
                parts.append(_line(x0 + start * scale, y + 14, x0 + start * scale, y + 28, "var(--ea-page)", 1.5))
            start += v
        parts.append(_t(x0 + start * scale + 4, y + 25, _ms(start, lang) + " ms", 9.5, 600, "var(--ea-ink)"))
    parts.append(_t(x0, 26 + 2 * 40 + 6, w["unit"], 9, 600, "var(--ea-ink-3)"))
    return _svg(26 + 2 * 40 + 12, w["alt"], parts)


def demo_say(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    loader, slices = measured["loader"]["seconds"], measured["slices"]["seconds"]
    return w["said"].format(loader=number(1000 * loader, lang, 0), slices=number(1000 * slices, lang, 0),
                            speed=number(loader / slices, lang, 1),
                            before=number(_part_share(measured, "loader", "data"), lang, 0),
                            after=number(_part_share(measured, "slices", "data"), lang, 0))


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


def _show_number(v) -> str:
    text_ = _code_number(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_number(a, b) -> bool:
    """The same number, within one part in a billion."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


class _NamedList(list):
    """A list that a check message calls by its name in the lesson, such as SAMPLES. The learner's code gets a plain
    copy."""

    def __init__(self, items, name):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(list(self), memo)


def _show_list(v, limit: int = 0) -> str:
    """A list of numbers the way code writes it, such as [192000.0, 144000.0], shortened past `limit` characters."""
    if isinstance(v, (list, tuple)):
        text_ = "[" + ", ".join(repr(x) if type(x) is float and math.isfinite(x) else _code_number(x) for x in v) + "]"
    else:
        text_ = _code_number(v)
    if limit and len(text_) > limit:
        text_ = text_[:limit - 3] + "..."
    return text_




def _show_key(v) -> str:
    """A name the function gave back, the way code writes it: "aten::addmm"."""
    text_ = check._as_value(v)
    if len(text_) > 90:
        text_ = text_[:87] + "..."
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_key(a, b) -> bool:
    return isinstance(a, str) and a == b


def _short_number(v) -> str:
    """A share as a message shows it: four digits, such as 24.63 or 0.0002769, or a whole number from 1,000 on."""
    r = _real(v)
    if r is None:
        return _code_number(v)
    return str(int(round(r))) if abs(r) >= 1000 else f"{r:.4g}"


def _show_shares(v) -> str:
    """A dict of shares, the largest first, each with four digits, shortened past 90 characters:
    {"enumerate(DataLoader)…__next__": 24.63, "aten::select": 13.07, ...}. Only the order and the digits are the
    message's own: the check compares the whole dict."""
    if type(v) is dict:
        items = list(v.items())
        if all(_real(x) is not None for _, x in items):
            items = sorted(items, key=lambda kv: -_real(kv[1]))
        text_ = "{" + ", ".join(f"{check._as_value(_short(k) if isinstance(k, str) else k)}: {_short_number(x)}"
                                for k, x in items) + "}"
    else:
        text_ = check._as_value(v)
    if len(text_) > 90:
        text_ = text_[:87] + "..."
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_shares(a, b) -> bool:
    """The same names, each with the same share within one part in a billion."""
    if not isinstance(a, dict) or not isinstance(b, dict) or set(a) != set(b):
        return False
    for k in b:
        ra, rb = _real(a[k]), _real(b[k])
        if ra is None or rb is None or not math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-9):
            return False
    return True


_ROWS = _NamedList(rows(), "ROWS")

# small made-up tables for the hidden cases: the most self time, the most total time and the most calls are three
# different rows, so a check of the wrong one of the three gives another answer
_THREE = [Row("load", 10, 20, 900), Row("mm", 2, 300, 310), Row("add", 5000, 40, 60)]
_TWO = [Row("a", 1, 30, 30), Row("b", 2, 10, 50)]
_LAST = [Row("x", 3, 70, 75), Row("y", 1, 10, 200), Row("z", 40, 90, 95)]
_ONE = [Row("only", 1, 5, 5)]


def _slow(line: str) -> str:
    return ("def slowest(rows):\n"
            "    best = rows[0]                  # the slowest row so far\n"
            "    for row in rows:\n"
            f"        if {line}:\n"
            "            best = row\n"
            "    return best.key\n")


_S_START = _slow("...")
_S = _slow("row.self_cpu_time_total > best.self_cpu_time_total")
_S_TOTAL = _slow("row.cpu_time_total > best.cpu_time_total")
_S_COUNT = _slow("row.count > best.count")
_S_FASTEST = _slow("row.self_cpu_time_total < best.self_cpu_time_total")


def _share(line: str) -> str:
    return ("def shares(rows):\n"
            "    total = 0                       # the self time of all rows together\n"
            "    for row in rows:\n"
            "        total = total + row.self_cpu_time_total\n"
            "    out = {}                        # the share of each row, in percent\n"
            "    for row in rows:\n"
            f"        out[row.key] = {line}\n"
            "    return out\n")


_H_START = _share("...")
_H = _share("100 * row.self_cpu_time_total / total")
_H_NO_100 = _share("row.self_cpu_time_total / total")
_H_TOTAL = _share("100 * row.cpu_time_total / total")
_H_UPSIDE = _share("100 * total / row.self_cpu_time_total")


def _speed(line: str) -> str:
    return ("def after_speedup(rows, key, faster):\n"
            "    total = 0                       # the self time of the epoch, with one operation faster\n"
            "    for row in rows:\n"
            "        if row.key == key:\n"
            f"            total = {line}\n"
            "        else:\n"
            "            total = total + row.self_cpu_time_total\n"
            "    return total\n")


_P_START = _speed("...")
_P = _speed("total + row.self_cpu_time_total / faster")
_P_TIMES = _speed("total + row.self_cpu_time_total * faster")
_P_GONE = _speed("total")
_P_SAVED = _speed("total + row.self_cpu_time_total - row.self_cpu_time_total / faster")
_P_RESET = _speed("row.self_cpu_time_total / faster")

EXERCISES = {
    "slowest": FunctionBox(
        name="slowest",
        function="slowest",
        start=_S_START,
        solution=_S,
        show=_show_key,
        compare=_same_key,
        visible=[(_ROWS,)],
        hidden=[(_THREE,), (_TWO,), (_LAST,), (_ONE,)],
        first=[_DOTS],
        picture=slowest_picture,
        mistakes=[
            Mistake("total-time", wrong=_S_TOTAL,
                    en="`{call}` gives {got}, and it should give {want}: that is the row with the most total time, which counts the operations it calls as well. Which time does an operation spend on its own work?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de rij met de meeste totale tijd, en de totale tijd telt de bewerkingen die de rij aanroept ook mee. Welke tijd besteedt een bewerking aan eigen werk?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: that is the row that ran the most times. Does the operation that runs most often take the most time?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de rij die het vaakst draaide. Is een bewerking die vaak draait ook de bewerking die de meeste tijd kost?"),
            Mistake("fastest", wrong=_S_FASTEST,
                    en="`{call}` gives {got}, and it should give {want}: that is the row with the least self time. Should `best` change when a row takes less time, or more?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de rij met de minste self time. Moet `best` veranderen als een rij minder tijd kost, of meer?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is true when `row` has more self time than `best`.",
                      "nl": "Vervang de `...` door een voorwaarde die waar is als `row` meer self time heeft dan `best`."},
            "arguments": {"en": "The check calls `{call}`, with one list of rows, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rows)`?",
                          "nl": "De check roept `{call}` aan, met één lijst rijen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rows)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `best` become `row` each time `row` has more self time than `best`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Wordt `best` elke keer `row` als `row` meer self time heeft dan `best`?"},
            "almost": {"en": "Right for the profile of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function compare the self times of the rows it gets, and give no fixed name?",
                       "nl": "Goed voor het profiel van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je functie de self times van de rijen die de functie krijgt, en geeft de functie geen vaste naam?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return best.key`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return best.key`?"},
            "correct": {"en": "Right in all {n} cases. The slowest row of the profile is the DataLoader's own work, with 20.5 ms. In the picture: which row comes second, and how often did it run?",
                        "nl": "Goed in alle {n} gevallen. De traagste rij van het profiel is het eigen werk van de DataLoader, met 20,5 ms. In het plaatje: welke rij staat op twee, en hoeveel keer draaide de bewerking?"},
        },
    ),
    "shares": FunctionBox(
        name="shares",
        function="shares",
        start=_H_START,
        solution=_H,
        show=_show_shares,
        compare=_same_shares,
        visible=[(_ROWS,)],
        hidden=[(_TWO,), (_THREE,), (_ONE,)],
        first=[_DOTS],
        picture=shares_picture,
        mistakes=[
            Mistake("no-hundred", wrong=_H_NO_100,
                    en="`{call}` gives {got}, and it should give {want}: those are parts of 1, such as 0.25 for a quarter. How do you turn a part of 1 into a percentage?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn delen van 1, zoals 0,25 voor een kwart. Hoe maak je van een deel van 1 een percentage?"),
            Mistake("total-time", wrong=_H_TOTAL,
                    en="`{call}` gives {got}, and it should give {want}: the total time of a row counts the operations it calls too, so the time of one operation is counted in several rows. Which time of a row adds up to the whole epoch?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de totale tijd van een rij telt de bewerkingen die de rij aanroept ook mee, dus telt de tijd van één bewerking in meer rijen mee. Welke tijd van een rij telt op tot de hele epoch?"),
            Mistake("upside", wrong=_H_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: that divides the whole by the part, so the smallest rows get the largest numbers. Which of the two goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo deel je het geheel door het deel, dus krijgen de kleinste rijen de grootste getallen. Welke van de twee staat boven de deelstreep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of `row` in percent: its self time as a part of `total`, times 100.",
                      "nl": "Vervang de `...` door het aandeel van `row` in procenten: de self time als deel van `total`, keer 100."},
            "arguments": {"en": "The check calls `{call}`, with one list of rows, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rows)`?",
                          "nl": "De check roept `{call}` aan, met één lijst rijen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rows)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the share of each row its self time divided by `total`, times 100?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is het aandeel van elke rij de self time gedeeld door `total`, keer 100?"},
            "almost": {"en": "Right for the profile of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function work out the shares from the rows it gets, and give no fixed numbers?",
                       "nl": "Goed voor het profiel van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Rekent je functie de aandelen uit met de rijen die de functie krijgt, en geeft de functie geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return out`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return out`?"},
            "correct": {"en": "Right in all {n} cases. The DataLoader's own work takes 24.6% of the epoch. In the picture: how much do the two matrix products, aten::addmm and aten::mm, take together?",
                        "nl": "Goed in alle {n} gevallen. Het eigen werk van de DataLoader neemt 24,6% van de epoch. In het plaatje: hoeveel nemen de twee matrixproducten, aten::addmm en aten::mm, samen?"},
        },
    ),
    "speedup": FunctionBox(
        name="speedup",
        function="after_speedup",
        start=_P_START,
        solution=_P,
        show=_show_number,
        compare=_same_number,
        visible=[(_ROWS, "aten::addmm", FASTER)],
        hidden=[(_THREE, "mm", 10), (_THREE, "load", 2), (_THREE, "conv", 10), (_TWO, "b", 1), (_ONE, "only", 5)],
        first=[_DOTS],
        picture=speedup_picture,
        mistakes=[
            Mistake("times", wrong=_P_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: that makes the operation `faster` times as slow. What happens to the time of an operation that runs ten times as fast?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo wordt de bewerking `faster` keer zo traag. Wat gebeurt er met de tijd van een bewerking die tien keer zo snel draait?"),
            Mistake("gone", wrong=_P_GONE,
                    en="`{call}` gives {got}, and it should give {want}: that leaves the operation out, as if it took no time at all. How much time is left of an operation that runs `faster` times as fast?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo valt de bewerking weg, alsof de bewerking helemaal geen tijd kost. Hoeveel tijd blijft er over van een bewerking die `faster` keer zo snel draait?"),
            Mistake("reset", wrong=_P_RESET,
                    en="`{call}` gives {got}, and it should give {want}: that puts a new number in `total`, so the self time of the rows before it is gone. How do you add to the total so far?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo zet je een nieuw getal in `total`, dus is de self time van de eerdere rijen weg. Hoe tel je op bij het totaal tot nu toe?"),
            Mistake("saved", wrong=_P_SAVED,
                    en="`{call}` gives {got}, and it should give {want}: that adds the time the speed-up saves, not the time that is left. How long does the faster operation still take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de bespaarde tijd op, niet de tijd die overblijft. Hoe lang duurt de snellere bewerking nog?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `total` grows by what is left of the self time of `row` when it runs `faster` times as fast.",
                      "nl": "Vervang de `...` zodat `total` groeit met wat er over is van de self time van `row` als de bewerking `faster` keer zo snel draait."},
            "arguments": {"en": "The check calls `{call}`, with a list of rows, the name of one operation and how many times as fast it gets, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rows, key, faster)`?",
                          "nl": "De check roept `{call}` aan, met een lijst rijen, de naam van één bewerking en hoeveel keer zo snel de bewerking wordt, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rows, key, faster)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the row with the name `key` add its self time divided by `faster`, and every other row its whole self time?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt de rij met de naam `key` de self time gedeeld door `faster` op, en elke andere rij de hele self time?"},
            "almost": {"en": "Right for the profile of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function use `rows`, `key` and `faster`, and no fixed numbers?",
                       "nl": "Goed voor het profiel van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `rows`, `key` en `faster`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return total`?"},
            "correct": {"en": "Right in all {n} cases. With the matrix product aten::addmm ten times as fast, the epoch goes from 83.1 to 77.4 ms. In the picture: which operation saves the most?",
                        "nl": "Goed in alle {n} gevallen. Met het matrixproduct aten::addmm tien keer zo snel gaat de epoch van 83,1 naar 77,4 ms. In het plaatje: welke bewerking bespaart het meest?"},
        },
    ),
}

# The lesson is done when these are correct. "gpu" is the choice question after the demo.
REQUIRED = ["slowest", "shares", "speedup", "gpu"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("slowest", _S_START, "empty", None),
    ("slowest", "", "empty", None),
    ("slowest", _S, "correct", None),
    ("slowest", _slow("best.self_cpu_time_total < row.self_cpu_time_total"), "correct", None),
    ("slowest", "def slowest(rows):\n    times = [row.self_cpu_time_total for row in rows]\n"
                "    return rows[times.index(max(times))].key\n", "correct", None),
    ("slowest", _S_TOTAL, "wrong", "total-time"),
    ("slowest", _S_COUNT, "wrong", "count"),
    ("slowest", _S_FASTEST, "wrong", "fastest"),
    ("slowest", 'def slowest(rows):\n    return "' + LOADER + '"\n', "almost", None),
    ("slowest", _slow("row.self_time > best.self_time"), "error", None),
    ("slowest", _slow("row.self_cpu_time_total > 25"), "wrong", None),
    ("slowest", _S.replace("def slowest(rows):", "def slowest():"), "error", "arguments"),
    ("slowest", _S.replace("    return best.key\n", ""), "wrong", "no-return"),
    ("slowest", _S.replace("    return best.key\n", "    print(best.key)\n"), "wrong", "prints"),
    ("slowest", _S.replace("    return best.key\n", "    extra = ...\n    return best.key\n"), "wrong", "dots-left"),
    ("slowest", "x = 1\n", "wrong", "no-function"),
    ("shares", _H_START, "empty", None),
    ("shares", "", "empty", None),
    ("shares", _H, "correct", None),
    ("shares", _share("row.self_cpu_time_total / total * 100"), "correct", None),
    ("shares", "def shares(rows):\n    total = sum([row.self_cpu_time_total for row in rows])\n"
               "    return {row.key: 100 * row.self_cpu_time_total / total for row in rows}\n", "correct", None),
    ("shares", _H_NO_100, "wrong", "no-hundred"),
    ("shares", _H_TOTAL, "wrong", "total-time"),
    ("shares", _H_UPSIDE, "wrong", "upside"),
    ("shares", "def shares(rows):\n    return " + repr(shares(rows())) + "\n", "almost", None),
    ("shares", _share("100 * row.self_cpu_time_total / totaal"), "error", None),
    ("shares", _share("100 * row.self_cpu_time_total / total + 1"), "wrong", None),
    ("shares", _H.replace("def shares(rows):", "def shares():"), "error", "arguments"),
    ("shares", _H.replace("    return out\n", ""), "wrong", "no-return"),
    ("shares", _H.replace("    return out\n", "    print(out)\n"), "wrong", "prints"),
    ("shares", _H.replace("    return out\n", "    extra = ...\n    return out\n"), "wrong", "dots-left"),
    ("shares", "x = 1\n", "wrong", "no-function"),
    ("speedup", _P_START, "empty", None),
    ("speedup", "", "empty", None),
    ("speedup", _P, "correct", None),
    ("speedup", _speed("total + row.self_cpu_time_total * (1 / faster)"), "correct", None),
    ("speedup", "def after_speedup(rows, key, faster):\n    total = 0\n    for row in rows:\n        total = total + row.self_cpu_time_total\n"
                "        if row.key == key:\n            total = total - row.self_cpu_time_total + row.self_cpu_time_total / faster\n"
                "    return total\n", "correct", None),
    ("speedup", _P_TIMES, "wrong", "times"),
    ("speedup", _P_GONE, "wrong", "gone"),
    ("speedup", _P_SAVED, "wrong", "saved"),
    ("speedup", _P_RESET, "wrong", "reset"),
    ("speedup", "def after_speedup(rows, key, faster):\n    return " + repr(after_speedup(rows(), "aten::addmm", FASTER)) + "\n",
     "almost", None),
    ("speedup", _speed("total + row.self_cpu_time_total / fast"), "error", None),
    ("speedup", _speed("total + row.self_cpu_time_total / faster + 1"), "wrong", None),
    ("speedup", _P.replace("def after_speedup(rows, key, faster):", "def after_speedup(rows, key):"), "error", "arguments"),
    ("speedup", _P.replace("    return total\n", ""), "wrong", "no-return"),
    ("speedup", _P.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("speedup", _P.replace("    return total\n", "    extra = ...\n    return total\n"), "wrong", "dots-left"),
    ("speedup", "x = 1\n", "wrong", "no-function"),
]
