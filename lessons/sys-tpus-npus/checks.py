# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-tpus-npus: the peak operations per second of a systolic array, a systolic array in
NumPy, and the energy of a matrix multiplication with and without reuse; the pictures of the learner's functions, and
the demo that runs a systolic array of 4 by 4 cells tick by tick.

The numbers: the first TPU (Jouppi and others 2017, In-Datacenter Performance Analysis of a Tensor Processing Unit,
ISCA, arXiv 1704.04760): in Google's datacenters since 2015, 256 x 256 = 65,536 multiply-adders of 8 bits at 700 MHz,
92 TOPS, 28 MiB on the chip, 40 W busy (75 W TDP), 28 nm; on inference 15 to 30 times as fast as the K80 GPU and a
Haswell CPU, with 30 to 80 times the TOPS per watt; its matrix unit "uses systolic execution". Energy per operation
at 45 nm (Pedram and others 2016, Dark Memory and Accelerator-Rich System Optimization, Table I, after Horowitz 2014):
a 16-bit integer multiply 0.62 pJ and add 0.18 pJ, a 16-bit read from DRAM 640 pJ. Copilot+ PCs (Microsoft, 20 May
2024) need an NPU of at least 40 TOPS. Apple's Neural Engine came with the A11 of the iPhone X (September 2017). The
systolic array: H. T. Kung and Charles Leiserson, 1978.

Every value a learner's code gives back is shown through html.escape."""
import html
import math
import re

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-tpus-npus"
LANGS = ("en", "nl")

TPU_V1 = {"rows": 256, "cols": 256, "hertz": 700e6, "busy_watts": 40, "memory_mib": 28, "year": 2015}
COPILOT_TOPS = 40   # the NPU a Copilot+ PC needs at least, in TOPS
MAC_PJ = 0.8        # one multiply-add of 16 bits at 45 nm: 0.62 pJ to multiply and 0.18 pJ to add
READ_PJ = 640       # one number of 16 bits read from DRAM at 45 nm
DEMO_A = np.array([[1, 2, 0, 1], [0, 1, 3, 2], [2, 0, 1, 1], [1, 3, 0, 2]])
DEMO_B = np.array([[2, 0, 1, 1], [1, 1, 0, 2], [0, 2, 1, 0], [1, 0, 2, 1]])
DEMO_N = 4
DEMO_TICKS = list(range(3 * DEMO_N - 1))   # 0, before the first tick, up to 10, after the last
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together


def peak_ops(rows, cols, hertz):
    return 2 * rows * cols * hertz


def systolic(A, B):
    n = len(A)
    acc = np.zeros((n, n))
    a = np.zeros((n, n))
    b = np.zeros((n, n))
    for t in range(3 * n - 2):
        a[:, 1:] = a[:, :-1]
        b[1:, :] = b[:-1, :]
        for i in range(n):
            a[i, 0] = 0
            b[0, i] = 0
            if t - i >= 0 and t - i < n:
                a[i, 0] = A[i, t - i]
                b[0, i] = B[t - i, i]
        acc = acc + a * b
    return acc


def energy_pj(macs, reads):
    return macs * MAC_PJ + reads * READ_PJ


def busy(t: int, n: int = DEMO_N) -> list:
    """The cells that multiply a real pair at tick t (1 to 3n - 2), with the k of the pair: A[i, k] times B[k, j]."""
    return [(i, j, t - 1 - i - j) for i in range(n) for j in range(n) if 0 <= t - 1 - i - j < n]


def state(t: int) -> np.ndarray:
    """The sums of the demo's array after tick t."""
    acc = np.zeros((DEMO_N, DEMO_N))
    for s in range(1, t + 1):
        for i, j, k in busy(s):
            acc[i, j] += DEMO_A[i, k] * DEMO_B[k, j]
    return acc


def facts() -> dict:
    """The numbers the lesson's texts print."""
    n = 256
    plain, array = energy_pj(n ** 3, 2 * n ** 3), energy_pj(n ** 3, 2 * n ** 2)
    return {
        "cells": TPU_V1["rows"] * TPU_V1["cols"],
        "peak": peak_ops(TPU_V1["rows"], TPU_V1["cols"], TPU_V1["hertz"]),
        "npu": peak_ops(128, 128, 1.25e9),
        "macs": n ** 3, "plain_reads": 2 * n ** 3, "array_reads": 2 * n ** 2,
        "plain_pj": plain, "array_pj": array, "ratio": plain / array,
        "per_mac": {"plain": plain / n ** 3, "array": array / n ** 3},
        "read_vs_mac": READ_PJ / MAC_PJ,
        "busy": [len(busy(t)) for t in range(1, 3 * DEMO_N - 1)],
        "product": (DEMO_A @ DEMO_B).tolist(),
    }


# ======== how numbers are written =============================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_SUPER = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
_PLAIN = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789−")
_RAISED = re.compile("[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+")   # an exponent, which a picture draws raised and smaller


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _dutch(text_: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".")


def _local(text_: str, lang: str) -> str:
    return _dutch(text_) if lang == "nl" else text_


def whole(n: int, lang: str) -> str:
    """A whole number with its thousands marked: 65,536, in Dutch 65.536; a minus as a real minus."""
    return _local(f"{n:,}", lang).replace("-", "−")


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals and its thousands marked: 1,280.8, in Dutch 1.280,8."""
    return _local(f"{x:,.{digits}f}", lang).replace("-", "−")


def power(p: int) -> str:
    """10 to the power p, as a label: 1, 10, 10⁴, 10⁻¹."""
    return {0: "1", 1: "10"}.get(p, "10" + str(p).translate(_SUPER))


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code, and 10¹² gets a raised 12: fonts draw ¹ and ² unlike others."""
    text_ = "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))
    return _RAISED.sub(lambda m: f"<sup>{m.group().translate(_PLAIN)}</sup>", text_)


def _raised(text_: str, size_: float) -> str:
    """Escaped SVG text in which an exponent such as the ⁴ of 10⁴ is drawn raised and smaller."""
    pieces = _RAISED.split(html.escape(text_))
    powers = _RAISED.findall(html.escape(text_))
    out = pieces[0]
    lift = 0.4 * size_
    for power_, rest in zip(powers, pieces[1:]):
        out += (f'<tspan dy="{-lift:.1f}" style="font-size:{0.72 * size_:.1f}px">{power_.translate(_PLAIN)}</tspan>'
                f'<tspan dy="{lift:.1f}">{rest}</tspan>')
    return out


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre" xml:space="preserve">{_raised(text_, size_)}</text>')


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


def _dot(x: float, y: float, r: float, style: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="{style}"/>'


def _value(v: float, lang: str) -> str:
    """A sum in a cell: 7, or 7.5 in Dutch 7,5."""
    return whole(int(round(v)), lang) if float(v).is_integer() else _local(f"{v:.3g}", lang).replace("-", "−")


# ======== the picture of the idea: a systolic array of 3 by 3 =================================================================

IDEA_TEXT = {
    "en": {"cell": "+ a · b", "a": "a number of A, moving one cell right per tick",
           "b": "a number of B, moving one cell down per tick",
           "alt": "A grid of 3 by 3 cells. The numbers of A wait at the left, row by row, each row one place further "
                  "back than the row above; the numbers of B wait at the top, column by column, in the same staircase. "
                  "Each cell adds a times b to its sum."},
    "nl": {"cell": "+ a · b", "a": "een getal van A, per tik één cel naar rechts",
           "b": "een getal van B, per tik één cel omlaag",
           "alt": "Een rooster van 3 bij 3 cellen. De getallen van A wachten links, rij voor rij, elke rij één plek "
                  "verder terug dan de rij erboven; de getallen van B wachten boven, kolom voor kolom, in dezelfde trap. "
                  "Elke cel telt a keer b op bij het eigen totaal."},
}
_A_FILL, _B_FILL = "var(--ea-ink-2)", "var(--ea-ink-3)"


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    n, cell, slot = 3, 46, 16
    x0, y0 = 140, 108
    parts = []
    for i in range(n):
        for k in range(n):
            # A[i, k] enters at tick i + k: the later, the further left it waits
            parts.append(_rect(x0 - 12 - (i + k) * slot - 12, y0 + i * cell + cell / 2 - 6, 12, 12, f"fill:{_A_FILL}", 2))
            parts.append(_rect(x0 + i * cell + cell / 2 - 6, y0 - 12 - (i + k) * slot - 12, 12, 12, f"fill:{_B_FILL}", 2))
    for i in range(n):
        for j in range(n):
            parts.append(_rect(x0 + j * cell, y0 + i * cell, cell - 3, cell - 3,
                               "fill:var(--ea-page);stroke:var(--ea-ink-3);stroke-width:1", 3))
            parts.append(_t(x0 + j * cell + (cell - 3) / 2, y0 + i * cell + cell / 2 + 2, w["cell"], 10, 400,
                            "var(--ea-ink-2)", "middle"))
    y_legend = y0 + n * cell + 18
    parts.append(_rect(0, y_legend - 10, 12, 12, f"fill:{_A_FILL}", 2))
    parts.append(_t(18, y_legend, w["a"], 10.5, 400, "var(--ea-ink-2)"))
    parts.append(_rect(0, y_legend + 8, 12, 12, f"fill:{_B_FILL}", 2))
    parts.append(_t(18, y_legend + 18, w["b"], 10.5, 400, "var(--ea-ink-2)"))
    return _svg(y_legend + 26, w["alt"], parts)


# ======== the pictures of the learner's work ==================================================================================

CHIPS = [   # the arrays of the picture of peak_ops: rows, cols, hertz, and how the call is written
    {"key": "small", "args": (16, 16, 1e9), "call": "peak_ops(16, 16, 1e9)"},
    {"key": "mid", "args": (64, 64, 1e9), "call": "peak_ops(64, 64, 1e9)"},
    {"key": "npu", "args": (128, 128, 1.25e9), "call": "peak_ops(128, 128, 1.25e9)"},
    {"key": "tpu", "args": (256, 256, 700e6), "call": "peak_ops(256, 256, 700e6)"},
]
ENERGY_SIDES = [2 ** p for p in range(9)]   # the arrays of the picture of energy_pj: 1 by 1 up to 256 by 256

YOURS_TEXT = {
    "en": {"peak": {
               "title": "Your peaks, in TOPS",
               "intro": "Four square arrays, with the peak your `peak_ops` gives each one, in TOPS: 10¹² operations per "
                        "second, on a log scale. The line marks the 40 TOPS a Copilot+ PC needs from its NPU.",
               "labels": {"small": "16 × 16 at 1 GHz", "mid": "64 × 64 at 1 GHz", "npu": "128 × 128 at 1.25 GHz",
                          "tpu": "first TPU: 256 × 256 at 700 MHz"},
               "line": "Copilot+ PC: 40", "unit": "TOPS",
               "none": "Your `peak_ops` stops with an error, takes too long, or does not give a number above 0 for each "
                       "array, so the picture waits.",
               "right": "The first TPU reaches 92 TOPS with its 65,536 multiply-adders at 700 MHz. An array of 128 by "
                        "128 needs 1.25 GHz for 41 TOPS, just past the line.",
               "off": "Your function gives `{got}` for `{call}`, and that array does `{want}` operations per second.",
               "alt": "Four bars on a log scale with the peak of four square arrays in TOPS, from 16 by 16 at 1 GHz to "
                      "the first TPU, and a line at 40 TOPS."},
           "systolic": {
               "title": "Your array's sums",
               "intro": "Two 4 by 4 matrices A and B, the ones of the demo below, through your `systolic`: the sum each "
                        "cell holds after the last tick. A cell with a purple border differs from `A @ B`, with the right "
                        "number under it.",
               "none": "Your `systolic` stops with an error, takes too long, or does not give 4 by 4 numbers for these "
                       "matrices, so the picture waits.",
               "right": "Every cell holds its number of `A @ B`: cell (i, j) added row i of A times column j of B, one "
                        "multiply-add per tick, 64 in 10 ticks.",
               "off": "{wrong} of the 16 cells differ from `A @ B`: cell ({i}, {j}) holds `{got}`, and it should hold "
                      "`{want}`.",
               "alt": "A grid of 4 by 4 cells with the sums of the learner's systolic array; a cell that differs from "
                      "the matrix product has a purple border."},
           "energy": {
               "title": "Your energy per multiply-add",
               "intro": "Two n by n matrices multiplied in n³ multiply-adds, with your `energy_pj`: the picojoules per "
                        "multiply-add when every multiply-add reads two numbers, and when an n by n array reads each "
                        "number once. Both axes are log scales.",
               "x": "n", "y": "pJ per multiply-add", "plain": "without reuse", "array": "systolic array",
               "none": "Your `energy_pj` stops with an error, takes too long, or does not give a number above 0 for "
                       "each job, so the picture waits.",
               "right": "Without reuse, every multiply-add costs 1,280.8 pJ, nearly all of it reading. An array of 256 "
                        "by 256 uses each number 256 times: 5.8 pJ per multiply-add, 221 times less.",
               "off": "For `energy_pj({macs}, {reads})` your function gives `{got}`, and that job takes `{want}` pJ.",
               "alt": "Two lines on log scales: the picojoules per multiply-add without reuse, flat at about 1,281, and "
                      "in a systolic array, falling as the array grows from 1 by 1 to 256 by 256."}},
    "nl": {"peak": {
               "title": "Je pieken, in TOPS",
               "intro": "Vier vierkante arrays, met de piek die je `peak_ops` voor elk geeft, in TOPS: 10¹² bewerkingen "
                        "per seconde, op een logaritmische schaal. De lijn markeert de 40 TOPS die een Copilot+ pc van de "
                        "NPU vraagt.",
               "labels": {"small": "16 × 16 bij 1 GHz", "mid": "64 × 64 bij 1 GHz", "npu": "128 × 128 bij 1,25 GHz",
                          "tpu": "eerste TPU: 256 × 256 bij 700 MHz"},
               "line": "Copilot+ pc: 40", "unit": "TOPS",
               "none": "Je `peak_ops` stopt met een fout, duurt te lang, of geeft niet voor elke array een getal boven 0, "
                       "dus wacht het plaatje.",
               "right": "De eerste TPU haalt 92 TOPS met 65.536 vermenigvuldig-optellers op 700 MHz. Een array van 128 "
                        "bij 128 heeft 1,25 GHz nodig voor 41 TOPS, net voorbij de lijn.",
               "off": "Je functie geeft `{got}` voor `{call}`, en deze array doet `{want}` bewerkingen per seconde.",
               "alt": "Vier balken op een logaritmische schaal met de piek van vier vierkante arrays in TOPS, van 16 bij "
                      "16 op 1 GHz tot de eerste TPU, en een lijn bij 40 TOPS."},
           "systolic": {
               "title": "De totalen van je array",
               "intro": "Twee matrices A en B van 4 bij 4, dezelfde als in de demo hieronder, door je `systolic`: het totaal "
                        "in elke cel na de laatste tik. Een cel met een paarse rand verschilt van `A @ B`, met het goede "
                        "getal eronder.",
               "none": "Je `systolic` stopt met een fout, duurt te lang, of geeft geen 4 bij 4 getallen voor deze "
                       "matrices, dus wacht het plaatje.",
               "right": "Elke cel bevat het eigen getal van `A @ B`: cel (i, j) telde rij i van A keer kolom j van B op, "
                        "één vermenigvuldig-optelling per tik, 64 in 10 tikken.",
               "off": "{wrong} van de 16 cellen verschillen van `A @ B`: cel ({i}, {j}) bevat `{got}`, en het moet "
                      "`{want}` zijn.",
               "alt": "Een rooster van 4 bij 4 cellen met de totalen van de systolic array van de leerling; een cel met "
                      "een ander getal dan het matrixproduct heeft een paarse rand."},
           "energy": {
               "title": "Je energie per vermenigvuldig-optelling",
               "intro": "Twee matrices van n bij n vermenigvuldigd in n³ vermenigvuldig-optellingen, met je `energy_pj`: "
                        "de picojoules per vermenigvuldig-optelling als elke vermenigvuldig-optelling twee getallen "
                        "leest, en als een array van n bij n elk getal één keer leest. Beide assen zijn logaritmisch.",
               "x": "n", "y": "pJ per vermenigvuldig-optelling", "plain": "zonder hergebruik",
               "array": "systolic array",
               "none": "Je `energy_pj` stopt met een fout, duurt te lang, of geeft niet voor elke taak een getal boven 0, "
                       "dus wacht het plaatje.",
               "right": "Zonder hergebruik kost elke vermenigvuldig-optelling 1.280,8 pJ, bijna alles aan lezen. Een "
                        "array van 256 bij 256 gebruikt elk getal 256 keer: 5,8 pJ per vermenigvuldig-optelling, 221 "
                        "keer minder.",
               "off": "Voor `energy_pj({macs}, {reads})` geeft je functie `{got}`, en deze taak kost `{want}` pJ.",
               "alt": "Twee lijnen op logaritmische schalen: de picojoules per vermenigvuldig-optelling zonder "
                      "hergebruik, vlak rond 1.281, en in een systolic array, dalend naarmate de array groeit van 1 bij "
                      "1 tot 256 bij 256."}},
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


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_))


def _positive(v):
    """v as a float when it is one finite number above 0: a number, or an array holding one; else _STOPPED."""
    if isinstance(v, np.ndarray):
        if v.size != 1 or v.dtype == bool or np.iscomplexobj(v):
            return _STOPPED
        v = v.item()
    if not _number(v):
        return _STOPPED
    try:
        v = float(v)
    except OverflowError:
        return _STOPPED
    return v if math.isfinite(v) and v > 0 else _STOPPED


def _code_number(v) -> str:
    """A number the way code writes it: 131072, 9.175e+13, 5126.4."""
    if isinstance(v, np.ndarray) and v.size == 1:
        v = v.item()
    if isinstance(v, (int, np.integer)) and not isinstance(v, (bool, np.bool_)):
        return str(int(v)) if abs(int(v)) < 10 ** 15 else f"{float(v):.4g}"
    if _number(v):
        v = float(v)
        if v.is_integer() and abs(v) < 1e7:
            return str(int(v))
        return f"{v:.4g}" if abs(v) >= 1e7 or abs(v) < 1e-3 else f"{v:.6g}"
    text_ = check._as_value(v)
    return text_ if len(text_) <= 60 else text_[:57] + "..."


def peak_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["peak"]
    fn = _fn(seen)
    got = _call(lambda: [fn(*c["args"]) for c in CHIPS]) if fn else _STOPPED
    values = [_positive(v) for v in got] if isinstance(got, list) else [_STOPPED]
    if any(v is _STOPPED for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1 = 12, 272

    def x(tops: float) -> float:
        return x0 + (x1 - x0) * (min(max(math.log10(tops), -1.0), 3.0) + 1) / 4

    parts = []
    for p in (-1, 0, 1, 2, 3):
        parts.append(_line(x(10.0 ** p), 18, x(10.0 ** p), 166, "var(--ea-line)"))
        label = {-1: _local("0.1", lang), 0: "1", 1: "10", 2: "100", 3: whole(1000, lang)}[p]
        parts.append(_t(x(10.0 ** p), 180, label, 9.5, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(x1 + 20, 180, w["unit"], 9.5, 400, "var(--ea-ink-2)"))
    for r, (c, v) in enumerate(zip(CHIPS, values)):
        y = 34 + r * 36
        tops = v / 1e12
        parts.append(_t(x0, y, w["labels"][c["key"]], 10.5, 400, "var(--ea-ink-2)"))
        parts.append(_rect(x0, y + 5, x(tops) - x0, 12, "fill:var(--ea-ink-2)", 1.5))
        shown = number(tops, lang, 1) if tops < 1000 else whole(round(tops), lang)
        parts.append(_t(min(x(tops) + 4, 296), y + 15, shown, 10.5, 600))
    parts.append(_line(x(COPILOT_TOPS), 14, x(COPILOT_TOPS), 166, "var(--ea-ink)", 1.2, "4 3"))
    parts.append(_t(x(COPILOT_TOPS) + 4, 12, w["line"], 9.5, 600, "var(--ea-ink)"))
    said = w["right"]
    for c, v in zip(CHIPS, values):
        want = peak_ops(*c["args"])
        if not math.isclose(v, want, rel_tol=1e-9):
            said = w["off"].format(got=_code_number(v), call=c["call"], want=_code_number(want))
            break
    body = _note(w["intro"]) + _svg(188, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


def _grid(v, n: int):
    """v as n by n finite floats, or None."""
    if isinstance(v, (str, bytes, dict)) or v is None:
        return None
    try:
        g = np.asarray(v)
        if g.dtype == bool or np.iscomplexobj(g) or g.dtype == object:
            return None
        g = g.astype(float)
    except (TypeError, ValueError, OverflowError):
        return None
    return g if g.shape == (n, n) and bool(np.isfinite(g).all()) else None


def systolic_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["systolic"]
    fn = _fn(seen)
    got = _call(lambda: fn(DEMO_A.copy(), DEMO_B.copy())) if fn else _STOPPED
    mine = _grid(got, DEMO_N) if got is not _STOPPED else None
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = (DEMO_A @ DEMO_B).astype(float)
    wrong = ~np.isclose(mine, want, rtol=1e-9, atol=1e-9)
    cell, x0, y0 = 52, 61, 20
    parts = []
    for j in range(DEMO_N):
        parts.append(_t(x0 + j * cell + (cell - 4) / 2, y0 - 6, f"j = {j}", 9.5, 400, "var(--ea-ink-3)", "middle"))
    for i in range(DEMO_N):
        parts.append(_t(x0 - 8, y0 + i * cell + cell / 2 + 2, f"i = {i}", 9.5, 400, "var(--ea-ink-3)", "end"))
        for j in range(DEMO_N):
            off = bool(wrong[i, j])
            style = ("fill:var(--ea-page);stroke:var(--ea-loss);stroke-width:2" if off
                     else "fill:var(--ea-page);stroke:var(--ea-ink-3);stroke-width:1")
            cx, cy = x0 + j * cell + (cell - 4) / 2, y0 + i * cell + (cell - 4) / 2
            parts.append(_rect(x0 + j * cell, y0 + i * cell, cell - 4, cell - 4, style, 3))
            parts.append(_t(cx, cy + (1 if off else 5), _value(mine[i, j], lang), 14, 600, "var(--ea-ink)", "middle"))
            if off:
                parts.append(_t(cx, cy + 15, _value(want[i, j], lang), 9.5, 600, "var(--ea-loss-text)", "middle"))
    said = w["right"]
    if bool(wrong.any()):
        i, j = (int(v) for v in np.argwhere(wrong)[0])
        said = w["off"].format(wrong=int(wrong.sum()), i=i, j=j, got=_code_number(mine[i, j]),
                               want=_code_number(want[i, j]))
    body = _note(w["intro"]) + _svg(y0 + DEMO_N * cell + 4, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


def _jobs() -> list:
    """The jobs of the picture of energy_pj: for each side n, the multiply-adds and the reads without reuse and in an
    array."""
    return [(n, n ** 3, 2 * n ** 3, 2 * n ** 2) for n in ENERGY_SIDES]


def energy_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["energy"]
    fn = _fn(seen)
    got = _call(lambda: [(fn(m, plain), fn(m, array)) for _, m, plain, array in _jobs()]) if fn else _STOPPED
    values = [(_positive(p), _positive(a)) for p, a in got] if isinstance(got, list) else [(_STOPPED, _STOPPED)]
    if any(v is _STOPPED for pair in values for v in pair):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1, y0, y1 = 50, 230, 160, 28

    def x(n: int) -> float:
        return x0 + (x1 - x0) * math.log2(n) / 8

    def y(pj: float) -> float:
        return y0 - (y0 - y1) * (min(max(math.log10(pj), -1.0), 4.0) + 1) / 5

    parts = []
    for p in range(-1, 5):
        parts.append(_line(x0, y(10.0 ** p), x1, y(10.0 ** p), "var(--ea-line)"))
        label = _local("0.1", lang) if p == -1 else power(p)
        parts.append(_t(x0 - 4, y(10.0 ** p) + 3.5, label, 9.5, 400, "var(--ea-ink-3)", "end"))
    for n in (1, 4, 16, 64, 256):
        parts.append(_t(x(n), y0 + 14, str(n), 9.5, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(x1, y0 + 28, w["x"], 9.5, 400, "var(--ea-ink-2)", "end"))
    parts.append(_t(0, 10, w["y"], 9.5, 400, "var(--ea-ink-2)"))
    lines = {"plain": ("var(--ea-ink-3)", 0), "array": ("var(--ea-ink)", 1)}
    label_y = {}
    for key, (stroke, k) in lines.items():
        points = [(x(n), y(v[k] / m)) for (n, m, _, _), v in zip(_jobs(), values)]
        parts.append(f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in points)}" '
                     f'style="fill:none;stroke:{stroke};stroke-width:1.8"/>')
        for px, py in points:
            parts.append(_dot(px, py, 2.4, f"fill:{stroke}"))
        label_y[key] = points[-1][1] + 3.5
        if key == "array" and abs(label_y["array"] - label_y["plain"]) < 13:   # two labels at one height
            label_y["array"] = label_y["plain"] + 13
        parts.append(_t(points[-1][0] + 6, label_y[key], w[key], 10.5, 600, stroke))
    said = w["right"]
    for (_, m, plain, array), (vp, va) in zip(_jobs(), values):
        for reads, v in ((plain, vp), (array, va)):
            want = energy_pj(m, reads)
            if not math.isclose(v, want, rel_tol=1e-9):
                said = w["off"].format(macs=m, reads=reads, got=_code_number(v), want=_code_number(want))
                break
        if said != w["right"]:
            break
    body = _note(w["intro"]) + _svg(y0 + 34, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: a systolic array of 4 by 4, tick by tick ==================================================================

DEMO_TEXT = {
    "en": {"title": "Tick {t} of {last}", "sum": "large: the sum", "pair": "small: a · b now",
           "waiting": "next in", "said0": "Tick 0: the array is empty. Row 0 of A and column 0 of B wait at the edges; "
                                          "every next row and column waits one tick longer.",
           "said1": "Tick 1: the first pair meets in the top-left cell: {a} · {b} = {p}, its first sum.",
           "said": "Tick {t}: {busy} of the 16 cells multiply a pair and add it to their sum; {done} of the 64 "
                   "multiply-adds are done.",
           "said_last": "Tick {t}: the last pair meets in the bottom-right cell. Every cell now holds its number of "
                        "A @ B: 64 multiply-adds in {t} ticks.",
           "alt": "A grid of 4 by 4 cells with the sum of each cell after the chosen tick; the busy cells are shaded "
                  "and show the pair they multiply, and the next numbers of A and B wait at the left and top."},
    "nl": {"title": "Tik {t} van {last}", "sum": "groot: het totaal", "pair": "klein: a · b nu",
           "waiting": "volgende", "said0": "Tik 0: de array is leeg. Rij 0 van A en kolom 0 van B wachten aan de "
                                           "randen; elke volgende rij en kolom wacht een tik langer.",
           "said1": "Tik 1: het eerste paar ontmoet elkaar in de cel linksboven: {a} · {b} = {p}, het eerste totaal.",
           "said": "Tik {t}: {busy} van de 16 cellen vermenigvuldigen een paar en tellen het op bij het totaal; {done} van "
                   "de 64 vermenigvuldig-optellingen zijn klaar.",
           "said_last": "Tik {t}: het laatste paar ontmoet elkaar in de cel rechtsonder. Elke cel bevat nu het eigen "
                        "getal van A @ B: 64 vermenigvuldig-optellingen in {t} tikken.",
           "alt": "Een rooster van 4 bij 4 cellen met het totaal van elke cel na de gekozen tik; de cellen aan het werk "
                  "zijn gekleurd en tonen elk het paar dat de cel vermenigvuldigt, en de volgende getallen van A en B "
                  "wachten links en boven."},
}


def frame(t: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    t = min(DEMO_TICKS, key=lambda v: abs(v - float(t)))
    last = DEMO_TICKS[-1]
    acc = state(t)
    now = {(i, j): k for i, j, k in (busy(t) if t >= 1 else [])}
    cell, x0, y0 = 46, 46, 50
    parts = [_t(0, 14, w["title"].format(t=t, last=last), 12.5, 600)]
    for i in range(DEMO_N):
        for j in range(DEMO_N):
            k = now.get((i, j))
            style = ("fill:var(--ea-line);stroke:var(--ea-ink-2);stroke-width:1.2" if k is not None
                     else "fill:var(--ea-page);stroke:var(--ea-ink-3);stroke-width:1")
            cx = x0 + j * cell + (cell - 4) / 2
            parts.append(_rect(x0 + j * cell, y0 + i * cell, cell - 4, cell - 4, style, 3))
            parts.append(_t(cx, y0 + i * cell + 32, _value(acc[i, j], lang), 14, 600, "var(--ea-ink)", "middle"))
            if k is not None:
                parts.append(_t(cx, y0 + i * cell + 13, f"{DEMO_A[i, k]} · {DEMO_B[k, j]}", 9.5, 400,
                                "var(--ea-ink-2)", "middle"))
    for i in range(DEMO_N):   # what enters at the next tick: A[i, t - i] at the left, B[t - j, j] at the top
        k = t - i
        if 0 <= k < DEMO_N:
            parts.append(_t(x0 - 10, y0 + i * cell + 27, str(DEMO_A[i, k]), 11.5, 600, _A_FILL, "end"))
            parts.append(_t(x0 + i * cell + (cell - 4) / 2, y0 - 8, str(DEMO_B[k, i]), 11.5, 600, _B_FILL, "middle"))
    parts.append(_t(0, y0 - 8, w["waiting"], 9.5, 400, "var(--ea-ink-3)"))
    lx = x0 + DEMO_N * cell + 10
    parts.append(_t(lx, y0 + 12, w["sum"], 9.5, 400, "var(--ea-ink-2)"))
    parts.append(_t(lx, y0 + 28, w["pair"], 9.5, 400, "var(--ea-ink-2)"))
    if t == 0:
        said = w["said0"]
    elif t == 1:
        said = w["said1"].format(a=DEMO_A[0, 0], b=DEMO_B[0, 0], p=DEMO_A[0, 0] * DEMO_B[0, 0])
    elif t == last:
        said = w["said_last"].format(t=t)
    else:
        done = sum(len(busy(s)) for s in range(1, t + 1))
        said = w["said"].format(t=t, busy=len(now), done=done)
    return _svg(y0 + DEMO_N * cell + 2, w["alt"], parts), said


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


class _Array(np.ndarray):
    """Numbers that a check message writes the way the lesson's code does: np.array([[1, 2], [3, 4]]). The
    learner's code gets a plain copy."""

    def __repr__(self):
        return f"np.array({np.asarray(self).tolist()})"

    def __deepcopy__(self, memo):
        return np.array(self)


def _a(values) -> np.ndarray:
    return np.array(values).view(_Array)


class _Float(float):
    """A number that a check message writes the way the lesson's code does, such as 700e6. The learner's code gets a
    plain float."""

    def __new__(cls, value, code):
        self = super().__new__(cls, value)
        self.code = code
        return self

    def __repr__(self):
        return self.code

    def __deepcopy__(self, memo):
        return float(self)


class _Int(int):
    """A whole number that a check message writes the way the lesson's code does, such as 256 ** 3. The learner's
    code gets a plain int."""

    def __new__(cls, value, code):
        self = super().__new__(cls, value)
        self.code = code
        return self

    def __repr__(self):
        return self.code

    def __deepcopy__(self, memo):
        return int(self)


def _show_number(v) -> str:
    if _number(v) or (isinstance(v, np.ndarray) and v.size == 1 and v.dtype != bool):
        return f"`{_code_number(v)}`"
    text_ = check._as_value(v)
    text_ = text_ if len(text_) <= 60 else text_[:57] + "..."
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _show_grid(v) -> str:
    """A small 2D array the way the lesson writes it: [[19, 22], [43, 50]]."""
    g = None
    if isinstance(v, np.ndarray) and v.ndim == 2 and v.dtype != bool and not np.iscomplexobj(v) and v.dtype != object:
        g = v.astype(float)
    if g is None:
        text_ = check._as_value(v)
        text_ = text_ if len(text_) <= 60 else text_[:57] + "..."
        return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"
    rows = ["[" + ", ".join(_code_number(x) for x in row[:4]) + (", ..." if len(row) > 4 else "") + "]" for row in g[:3]]
    return "`[" + ", ".join(rows) + (", ..." if len(g) > 3 else "") + "]`"


def _same_number(a, b) -> bool:
    """The same number, within one part in a billion: a number, or an array that holds one."""
    sa, sb = _positive(a), _positive(b)
    if sa is _STOPPED or sb is _STOPPED:
        return check.same_value(a, b)
    return math.isclose(sa, sb, rel_tol=1e-9)


def _same_grid(a, b) -> bool:
    """The same numbers in the same shape, within one part in a billion."""
    if not isinstance(a, np.ndarray) or not isinstance(b, np.ndarray) or a.shape != b.shape:
        return False
    if a.dtype == bool or a.dtype == object or np.iscomplexobj(a):
        return False
    return bool(np.allclose(a.astype(float), b.astype(float), rtol=1e-9, atol=1e-9))


def _p(line: str) -> str:
    return ("def peak_ops(rows, cols, hertz):\n"
            f"    return {line}\n")


_P_START = _p("...")
_P = _p("2 * rows * cols * hertz")
_P_NO_TWO = _p("rows * cols * hertz")
_P_PLUS = _p("2 * (rows + cols) * hertz")
_P_NO_HERTZ = _p("2 * rows * cols")
_P_DIVIDE = _p("2 * rows * cols / hertz")


def _y(line: str) -> str:
    return ("import numpy as np\n\n\n"
            "def systolic(A, B):\n"
            "    n = len(A)\n"
            "    acc = np.zeros((n, n))      # the sum of each cell\n"
            "    a = np.zeros((n, n))        # the number of A in each cell\n"
            "    b = np.zeros((n, n))        # the number of B in each cell\n"
            "    for t in range(3 * n - 2):\n"
            "        a[:, 1:] = a[:, :-1]    # every number of A moves one cell to the right\n"
            "        b[1:, :] = b[:-1, :]    # every number of B moves one cell down\n"
            "        for i in range(n):\n"
            "            a[i, 0] = 0\n"
            "            b[0, i] = 0\n"
            "            if t - i >= 0 and t - i < n:    # row i of A and column i of B enter i ticks late\n"
            "                a[i, 0] = A[i, t - i]\n"
            "                b[0, i] = B[t - i, i]\n"
            f"        acc = {line}\n"
            "    return acc\n")


_Y_START = _y("...")
_Y = _y("acc + a * b")
_Y_ADD = _y("acc + a + b")
_Y_NO_SUM = _y("a * b")
_Y_MATMUL = _y("acc + a @ b")
_Y_TIMES = _y("acc * a * b")


def _e(line: str) -> str:
    return ("MAC_PJ = 0.8     # one multiply-add of 16 bits, in picojoules\n"
            "READ_PJ = 640    # one number of 16 bits read from DRAM, in picojoules\n\n\n"
            "def energy_pj(macs, reads):\n"
            f"    return {line}\n")


_E_START = _e("...")
_E = _e("macs * MAC_PJ + reads * READ_PJ")
_E_NO_READS = _e("macs * MAC_PJ")
_E_SWAPPED = _e("macs * READ_PJ + reads * MAC_PJ")
_E_COUNTS = _e("macs + reads")
_E_TIMES = _e("macs * MAC_PJ * reads * READ_PJ")

EXAMPLE_A = _a([[1, 2], [3, 4]])   # the example of systolic
EXAMPLE_B = _a([[5, 6], [7, 8]])

EXERCISES = {
    "peak": FunctionBox(
        name="peak",
        function="peak_ops",
        start=_P_START,
        solution=_P,
        show=_show_number,
        compare=_same_number,
        visible=[(256, 256, _Float(700e6, "700e6"))],
        hidden=[(128, 128, _Float(1.25e9, "1.25e9")), (16, 16, _Float(1e9, "1e9")), (1, 1, 1),
                (32, 64, _Float(2e9, "2e9")), (8, 4, 3)],
        first=[_DOTS],
        picture=peak_picture,
        mistakes=[
            Mistake("no-two", wrong=_P_NO_TWO,
                    en="`{call}` gives {got}, half of what it should give, {want}: at every tick each cell multiplies and adds. How many operations is that per cell?",
                    nl="`{call}` geeft {got}, de helft van wat het moet zijn, {want}: bij elke tik vermenigvuldigt en telt elke cel. Hoeveel bewerkingen zijn dat per cel?"),
            Mistake("plus", wrong=_P_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: the cells form a grid, rows by columns, and `rows + cols` counts only one row and one column. How many cells does the grid have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de cellen vormen een rooster, rijen bij kolommen, en `rows + cols` telt slechts één rij en één kolom. Hoeveel cellen heeft het rooster?"),
            Mistake("no-hertz", wrong=_P_NO_HERTZ,
                    en="`{call}` gives {got}, and it should give {want}: those are the operations of one tick. How many ticks does the clock give per second?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de bewerkingen van één tik. Hoeveel tikken geeft de klok per seconde?"),
            Mistake("divide", wrong=_P_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: a faster clock gives more operations per second, not fewer. What do you do with `hertz`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een snellere klok geeft meer bewerkingen per seconde, niet minder. Wat doe je met `hertz`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `peak_ops` gives back the operations per second of every cell together.",
                      "nl": "Vervang de `...` zodat `peak_ops` de bewerkingen per seconde van alle cellen samen teruggeeft."},
            "arguments": {"en": "The check calls `{call}`, with the rows, the columns and the ticks per second, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(rows, cols, hertz)`?",
                          "nl": "De check roept `{call}` aan, met de rijen, de kolommen en de tikken per seconde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rows, cols, hertz)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every cell do 2 operations at each of the `hertz` ticks per second?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Doet elke cel 2 bewerkingen bij elk van de `hertz` tikken per seconde?"},
            "almost": {"en": "Right for the first TPU. But `{call}` gives {got}, and it should give {want}. Does your function use `rows`, `cols` and `hertz`, and no fixed numbers?",
                       "nl": "Goed voor de eerste TPU. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `rows`, `cols` en `hertz`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. The first TPU: 2 × 65,536 × 700 million = 91,750,400,000,000 operations per second, about 92 TOPS. In the picture: which arrays pass the 40 TOPS of a Copilot+ PC?",
                        "nl": "Goed in alle {n} gevallen. De eerste TPU: 2 × 65.536 × 700 miljoen = 91.750.400.000.000 bewerkingen per seconde, ongeveer 92 TOPS. In het plaatje: welke arrays komen voorbij de 40 TOPS van een Copilot+ pc?"},
        },
    ),
    "systolic": FunctionBox(
        name="systolic",
        function="systolic",
        start=_Y_START,
        solution=_Y,
        show=_show_grid,
        compare=_same_grid,
        visible=[(EXAMPLE_A, EXAMPLE_B)],
        hidden=[(_a([[7]]), _a([[6]])),
                (_a([[2, -1, 0], [1, 3, 1], [0, 1, -2]]), _a([[1, 0, 2], [0, 1, 1], [3, 1, 0]])),
                (_a(DEMO_A.tolist()), _a(DEMO_B.tolist())),
                (_a([[0.5, 1.5], [-2.0, 0.25]]), _a([[4.0, -1.0], [2.0, 8.0]])),
                (_a(np.eye(5).tolist()), _a(np.arange(25.0).reshape(5, 5).tolist()))],
        first=[_DOTS],
        picture=systolic_picture,
        mistakes=[
            Mistake("add", wrong=_Y_ADD,
                    en="`{call}` gives {got}, and it should give {want}: your cells add their two numbers to the sum, instead of their product. Which operator multiplies?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je cellen tellen de twee getallen op bij het totaal, in plaats van het product. Welke operator vermenigvuldigt?"),
            Mistake("no-sum", wrong=_Y_NO_SUM,
                    en="`{call}` gives {got}, and it should give {want}: at every tick your cells throw their sum away and keep only the newest product. What should each product be added to?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij elke tik gooien je cellen het totaal weg en houden alleen het nieuwste product. Waarbij moet elk product worden opgeteld?"),
            Mistake("matmul", wrong=_Y_MATMUL,
                    en="`{call}` gives {got}, and it should give {want}: `@` multiplies the whole grids as matrices, and each cell should multiply only its own two numbers. Which operator multiplies two arrays number by number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `@` vermenigvuldigt de hele roosters als matrices, en elke cel moet slechts de eigen twee getallen vermenigvuldigen. Welke operator vermenigvuldigt twee arrays getal voor getal?"),
            Mistake("times", wrong=_Y_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: the sums start at 0, and 0 times anything stays 0. How does a sum grow by one product?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de totalen beginnen bij 0, en 0 keer iets blijft 0. Hoe groeit een totaal met één product?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that every cell adds the product of its two numbers to its sum.",
                      "nl": "Vervang de `...` zodat elke cel het product van de twee getallen optelt bij het eigen totaal."},
            "arguments": {"en": "The check calls `{call}`, with two arrays, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(A, B)`?",
                          "nl": "De check roept `{call}` aan, met twee arrays, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(A, B)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does every cell add the product of its numbers in `a` and `b` to its sum in `acc`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke cel het product van de getallen in `a` en `b` op bij het totaal in `acc`?"},
            "almost": {"en": "Right for the 2 by 2 example. But `{call}` gives {got}, and it should give {want}. Does `acc` come from `acc`, `a` and `b`, and no fixed numbers?",
                       "nl": "Goed voor het voorbeeld van 2 bij 2. Maar `{call}` geeft {got}, en het moet {want} zijn. Komt `acc` uit `acc`, `a` en `b`, en niet uit vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return acc`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return acc`?"},
            "correct": {"en": "Right in all {n} cases: your array gives `A @ B` for 1 by 1 up to 5 by 5. Which cell gets its last pair at the last tick, and why that one?",
                        "nl": "Goed in alle {n} gevallen: je array geeft `A @ B` voor 1 bij 1 tot 5 bij 5. Welke cel krijgt het laatste paar bij de laatste tik, en waarom juist deze cel?"},
        },
    ),
    "energy": FunctionBox(
        name="energy",
        function="energy_pj",
        start=_E_START,
        solution=_E,
        show=_show_number,
        compare=_same_number,
        visible=[(_Int(256 ** 3, "256 ** 3"), _Int(2 * 256 ** 2, "2 * 256 ** 2"))],
        hidden=[(_Int(256 ** 3, "256 ** 3"), _Int(2 * 256 ** 3, "2 * 256 ** 3")), (8, 8), (1, 2), (64, 32), (10, 0)],
        first=[_DOTS],
        picture=energy_picture,
        mistakes=[
            Mistake("no-reads", wrong=_E_NO_READS,
                    en="`{call}` gives {got}, and it should give {want}: your function counts only the multiply-adds. What does each of the `reads` cost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt alleen de vermenigvuldig-optellingen. Wat kost elk van de `reads`?"),
            Mistake("swapped", wrong=_E_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your multiply-adds cost what a read costs, and your reads what a multiply-add costs. Which energy goes with which count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vermenigvuldig-optellingen kosten wat het lezen van een getal kost, en het lezen van een getal kost wat een vermenigvuldig-optelling kost. Welke energie hoort bij welk aantal?"),
            Mistake("counts", wrong=_E_COUNTS,
                    en="`{call}` gives {got}, and it should give {want}: that adds up the operations, and not their energy. What does one of each cost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de bewerkingen op, en niet de energie. Wat kost elk één keer?"),
            Mistake("times", wrong=_E_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: the energy of the multiply-adds and that of the reads are multiplied. How do two costs combine into one total?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de energie van de vermenigvuldig-optellingen en de energie van het lezen worden vermenigvuldigd. Hoe worden twee kosten één totaal?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `energy_pj` adds up the energy of the multiply-adds and the energy of the reads.",
                      "nl": "Vervang de `...` zodat `energy_pj` de energie van de vermenigvuldig-optellingen en de energie van het lezen optelt."},
            "arguments": {"en": "The check calls `{call}`, with the multiply-adds and the reads, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(macs, reads)`?",
                          "nl": "De check roept `{call}` aan, met de vermenigvuldig-optellingen en de gelezen getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(macs, reads)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do the multiply-adds cost `MAC_PJ` each and the reads `READ_PJ` each?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Kosten de vermenigvuldig-optellingen elk `MAC_PJ` en de gelezen getallen elk `READ_PJ`?"},
            "almost": {"en": "Right for the 256 by 256 array. But `{call}` gives {got}, and it should give {want}. Does your function use `macs` and `reads`, and no fixed numbers?",
                       "nl": "Goed voor de array van 256 bij 256. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `macs` en `reads`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its last line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. Two 256 by 256 matrices in an array: about 97 million pJ, 97 microjoules; without reuse 221 times as much. In the picture: of the 5.8 pJ per multiply-add at 256, how much is still reading?",
                        "nl": "Goed in alle {n} gevallen. Twee matrices van 256 bij 256 in een array: ongeveer 97 miljoen pJ, 97 microjoule; zonder hergebruik 221 keer zoveel. In het plaatje: hoeveel van de 5,8 pJ per vermenigvuldig-optelling bij 256 is nog steeds lezen?"},
        },
    ),
}

# The lesson is done when these are correct. "flex" is the choice question after the demo.
REQUIRED = ["peak", "systolic", "energy", "flex"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("peak", _P_START, "empty", None),
    ("peak", "", "empty", None),
    ("peak", _P, "correct", None),
    ("peak", _p("rows * cols * hertz * 2"), "correct", None),
    ("peak", "def peak_ops(rows, cols, hertz):\n    cells = rows * cols\n    return cells * 2 * hertz\n", "correct", None),
    ("peak", _P_NO_TWO, "wrong", "no-two"),
    ("peak", _P_PLUS, "wrong", "plus"),
    ("peak", _P_NO_HERTZ, "wrong", "no-hertz"),
    ("peak", _P_DIVIDE, "wrong", "divide"),
    ("peak", _p("91750400000000.0"), "almost", None),
    ("peak", _p("2 * row * cols * hertz"), "error", None),
    ("peak", _p("4 * rows * cols * hertz"), "wrong", None),
    ("peak", _P.replace("def peak_ops(rows, cols, hertz):", "def peak_ops(rows, cols):"), "error", "arguments"),
    ("peak", _P.replace("    return 2", "    2"), "wrong", "no-return"),
    ("peak", _P.replace("    return 2 * rows * cols * hertz", "    print(2 * rows * cols * hertz)"), "wrong", "prints"),
    ("peak", _P.replace("    return 2", "    extra = ...\n    return 2"), "wrong", "dots-left"),
    ("peak", "x = 1\n", "wrong", "no-function"),
    ("systolic", _Y_START, "empty", None),
    ("systolic", "", "empty", None),
    ("systolic", _Y, "correct", None),
    ("systolic", _y("acc + b * a"), "correct", None),
    ("systolic", _y("acc + np.multiply(a, b)"), "correct", None),
    ("systolic", _Y_ADD, "wrong", "add"),
    ("systolic", _Y_NO_SUM, "wrong", "no-sum"),
    ("systolic", _Y_MATMUL, "wrong", "matmul"),
    ("systolic", _Y_TIMES, "wrong", "times"),
    ("systolic", _y("np.array([[19.0, 22.0], [43.0, 50.0]])"), "almost", None),
    ("systolic", _y("acc + a * bb"), "error", None),
    ("systolic", _y("acc - a * b"), "wrong", None),
    ("systolic", _Y.replace("def systolic(A, B):", "def systolic(A):"), "error", "arguments"),
    ("systolic", _Y.replace("    return acc\n", ""), "wrong", "no-return"),
    ("systolic", _Y.replace("    return acc\n", "    print(acc)\n"), "wrong", "prints"),
    ("systolic", _Y.replace("    return acc\n", "    extra = ...\n    return acc\n"), "wrong", "dots-left"),
    ("systolic", "x = 1\n", "wrong", "no-function"),
    ("energy", _E_START, "empty", None),
    ("energy", "", "empty", None),
    ("energy", _E, "correct", None),
    ("energy", _e("reads * READ_PJ + macs * MAC_PJ"), "correct", None),
    ("energy", _e("macs * 0.8 + reads * 640"), "correct", None),
    ("energy", _E_NO_READS, "wrong", "no-reads"),
    ("energy", _E_SWAPPED, "wrong", "swapped"),
    ("energy", _E_COUNTS, "wrong", "counts"),
    ("energy", _E_TIMES, "wrong", "times"),
    ("energy", _e("97307852.8"), "almost", None),
    ("energy", _e("macs * MAC_PJ + read * READ_PJ"), "error", None),
    ("energy", _e("macs * MAC_PJ - reads * READ_PJ"), "wrong", None),
    ("energy", _E.replace("def energy_pj(macs, reads):", "def energy_pj(macs):"), "error", "arguments"),
    ("energy", _E.replace("    return macs", "    macs"), "wrong", "no-return"),
    ("energy", _E.replace("    return macs * MAC_PJ + reads * READ_PJ", "    print(macs * MAC_PJ + reads * READ_PJ)"),
     "wrong", "prints"),
    ("energy", _E.replace("    return macs", "    extra = ...\n    return macs"), "wrong", "dots-left"),
    ("energy", "x = 1\n", "wrong", "no-function"),
]
