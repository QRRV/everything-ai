# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-benchmarks: the GPU hours of MLPerf results, the FLOP/s per watt of the ten fastest
systems of the TOP500, and their places on the Green500; the pictures of the learner's functions, and the demo in which
one MLPerf run goes from 8 to 1,024 GPUs.

The numbers. MLPerf Training v6.1 (MLCommons, 16 November 2026; 250 results on 153 systems), closed division, Llama 3.1
8B: AMD with 8 MI355X GPUs 72.942202 minutes (6.1-0062); Crusoe with 8, 16 and 128 MI355X GPUs 78.339421 (6.1-0004),
43.225950 (6.1-0005) and 14.073931 minutes (6.1-0003) (AMD's blog of November 2026, footnotes 1 and 9; MLCommons'
v6.1 insights, results cited). DeepSeek-V3 on NVIDIA GB300 GPUs: 256 GPUs 31.40 minutes (6.1-0039, MLCommons' v6.1
insights), 1,024 GPUs 8.03 minutes (6.1-0030) and 10,240 GPUs 1.38 minutes (6.1-0029) (NVIDIA's technical blog on
v6.1). The TOP500 of November 2026, the 68th list (top500.org): Rmax in PFLOP/s and power in kW as the list gives them;
Eagle reports no power. LineShine (National Supercomputing Center in Shenzhen) has been first since June 2026, with
2,198.40 PFLOP/s on 42,220 kW, 52.07 GFLOP/s per watt, on processors without GPUs; El Capitan 1,809.00 PFLOP/s. The
Green500 of November 2026: KAIROS first with 73.282 GFLOP/s per watt, place 472 of the TOP500.
The demo's curve is a simple model through Crusoe's results with 8 and 128 GPUs: minutes = A / GPUs + B.

Every value a learner's code gives back is shown through html.escape."""
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-benchmarks"
LANGS = ("en", "nl")

# MLPerf Training v6.1, closed division: training Llama 3.1 8B to MLPerf's quality target
RUNS = [
    {"key": "amd-8", "who": "AMD", "gpus": 8, "minutes": 72.942202},
    {"key": "crusoe-8", "who": "Crusoe", "gpus": 8, "minutes": 78.339421},
    {"key": "crusoe-16", "who": "Crusoe", "gpus": 16, "minutes": 43.225950},
    {"key": "crusoe-128", "who": "Crusoe", "gpus": 128, "minutes": 14.073931},
]
# MLPerf Training v6.1: DeepSeek-V3 on NVIDIA GB300 GPUs, (GPUs, minutes)
DEEPSEEK = [(256, 31.40), (1024, 8.03), (10240, 1.38)]

# The TOP500 of November 2026, the ten fastest: Rmax in PFLOP/s on HPL, power in kW, 0 when not reported
TOP10 = [
    {"name": "LineShine", "rmax": 2198.40, "power": 42220},
    {"name": "El Capitan", "rmax": 1809.00, "power": 29685},
    {"name": "Frontier", "rmax": 1353.00, "power": 24607},
    {"name": "Aurora", "rmax": 1012.00, "power": 38698},
    {"name": "JUPITER Booster", "rmax": 1000.00, "power": 15794},
    {"name": "HPC7", "rmax": 571.50, "power": 8735},
    {"name": "Eagle", "rmax": 561.20, "power": 0},
    {"name": "HPC6", "rmax": 477.90, "power": 8461},
    {"name": "Fugaku", "rmax": 442.01, "power": 29899},
    {"name": "Alps", "rmax": 434.90, "power": 7124},
]

# The demo: minutes = A / GPUs + B through Crusoe's results with 8 and 128 GPUs
_SMALL, _BIG = RUNS[1], RUNS[3]
A = (_SMALL["minutes"] - _BIG["minutes"]) / (1 / _SMALL["gpus"] - 1 / _BIG["gpus"])
B = _SMALL["minutes"] - A / _SMALL["gpus"]
DEMO_VALUES = [8, 16, 32, 64, 128, 256, 512, 1024]
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together


def gpu_hours(gpus, minutes):
    hours = gpus * minutes / 60
    return hours


def per_watt(systems):
    result = {}
    for s in systems:
        if s["power"] > 0:
            result[s["name"]] = 1000 * s["rmax"] / s["power"]
    return result


def green_rank(efficiency, name):
    rank = 1
    for other in efficiency:
        if efficiency[other] > efficiency[name]:
            rank = rank + 1
    return rank


def model_minutes(gpus: float) -> float:
    """The demo's simple model of Crusoe's run: a part that shrinks with the GPUs, and B minutes that do not."""
    return A / gpus + B


def facts() -> dict:
    """The numbers the lesson's texts use, worked out here."""
    eff = per_watt(TOP10)
    hours = {r["key"]: gpu_hours(r["gpus"], r["minutes"]) for r in RUNS}
    (g0, m0), (g1, m1), (g2, m2) = DEEPSEEK
    return {
        "hours": hours, "per_watt": eff, "ranks": {name: green_rank(eff, name) for name in eff},
        "deepseek_speed": m1 / m2, "deepseek_share_1024": (m0 / m1) / (g1 / g0),
        "deepseek_share_10240": (m0 / m2) / (g2 / g0),
        "deepseek_hours": [gpu_hours(g, m) for g, m in DEEPSEEK],
        "a": A, "b": B, "model_16": model_minutes(16),
        "demo_hours": {g: gpu_hours(g, model_minutes(g)) for g in DEMO_VALUES},
    }


# ======== numbers and drawing =================================================================================================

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


def _arrow(points: list, stroke: str = "var(--ea-ink-2)", width: float = 1.4) -> str:
    """A line through `points` with an arrowhead at the last one."""
    (xa, ya), (xb, yb) = points[-2], points[-1]
    d = math.hypot(xb - xa, yb - ya) or 1.0
    ux, uy = (xb - xa) / d, (yb - ya) / d
    tip, back, side = (xb, yb), (xb - 7 * ux, yb - 7 * uy), (-uy * 3.5, ux * 3.5)
    shaft = points[:-1] + [back]
    head = (f"{tip[0]:.1f},{tip[1]:.1f} {back[0] + side[0]:.1f},{back[1] + side[1]:.1f} "
            f"{back[0] - side[0]:.1f},{back[1] - side[1]:.1f}")
    return (f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in shaft)}" '
            f'style="fill:none;stroke:{stroke};stroke-width:{width}"/>'
            f'<polygon points="{head}" style="fill:{stroke}"/>')


# ======== the picture of the idea: three lists, what each measures ===========================================================

IDEA_TEXT = {
    "en": {"cols": [
               {"head": "MLPerf", "test": ["train a fixed model", "to a fixed quality"], "number": "minutes",
                "better": "fewer is better", "who": ["only who sends in", "results"]},
               {"head": "TOP500", "test": ["HPL: a huge set of", "equations, with", "64-bit numbers"],
                "number": "FLOP/s (Rmax)", "better": "more is better", "who": ["only who runs HPL", "and sends it in"]},
               {"head": "Green500", "test": ["the same HPL runs,", "of the systems that", "report their power"],
                "number": "FLOP/s per watt", "better": "more is better", "who": ["only who also", "reports the power"]}],
           "who": "who is on it", "divide": "÷ watts",
           "alt": "Three columns. MLPerf trains a fixed model to a fixed quality and counts the minutes; fewer is better. "
                  "The TOP500 runs HPL, a huge set of equations with 64-bit numbers, and counts the FLOP/s; more is "
                  "better. The Green500 divides those FLOP/s by the watts of the systems that report their power. Each "
                  "list holds only the systems whose owners took part."},
    "nl": {"cols": [
               {"head": "MLPerf", "test": ["een vast model", "trainen tot een", "vaste kwaliteit"], "number": "minuten",
                "better": "minder is beter", "who": ["alleen wie", "resultaten stuurt"]},
               {"head": "TOP500", "test": ["HPL: een enorm", "stelsel", "vergelijkingen, met", "64-bit getallen"],
                "number": "FLOP/s (Rmax)", "better": "meer is beter", "who": ["alleen wie HPL", "draait en stuurt"]},
               {"head": "Green500", "test": ["dezelfde HPL-runs,", "van systemen met", "gemeld vermogen"],
                "number": "FLOP/s per watt", "better": "meer is beter", "who": ["alleen wie ook", "het vermogen meldt"]}],
           "who": "wie erin staat", "divide": "÷ watt",
           "alt": "Drie kolommen. MLPerf traint een vast model tot een vaste kwaliteit en telt de minuten; minder is "
                  "beter. De TOP500 draait HPL, een enorm stelsel vergelijkingen met 64-bit getallen, en telt de FLOP/s; "
                  "meer is beter. De Green500 deelt deze FLOP/s door het aantal watt van de systemen met gemeld "
                  "vermogen. Elke lijst bevat alleen de systemen van eigenaren die meededen."},
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    width, gap = 104, 9
    parts = []
    for k, col in enumerate(w["cols"]):
        x = k * (width + gap)
        mid = x + width / 2
        parts.append(_t(mid, 14, col["head"], 12.5, 700, "var(--ea-ink)", "middle"))
        parts.append(_rect(x, 24, width, 64, "fill:var(--ea-page);stroke:var(--ea-line);stroke-width:1", 3))
        for n, line in enumerate(col["test"]):
            parts.append(_t(mid, 40 + n * 12, line, 9.5, 400, "var(--ea-ink-2)", "middle"))
        parts.append(_arrow([(mid, 89), (mid, 106)], "var(--ea-ink-3)", 1.2))
        parts.append(_rect(x, 107, width, 26, "fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:1.4", 3))
        parts.append(_t(mid, 124, col["number"], 10.5, 700, "var(--ea-ink)", "middle"))
        parts.append(_t(mid, 148, col["better"], 9.5, 400, "var(--ea-ink-2)", "middle"))
        for n, line in enumerate(col["who"]):
            parts.append(_t(mid, 178 + n * 12, line, 9.5, 400, "var(--ea-ink-3)", "middle"))
    # the TOP500's FLOP/s, divided by watts, give the Green500's number
    x1, x2 = width + gap + width, 2 * (width + gap)
    parts.append(_arrow([(x1 + 1, 120), (x2 - 1, 120)], "var(--ea-ink-2)", 1.2))
    parts.append(_t((x1 + x2) / 2, 103, w["divide"], 9, 600, "var(--ea-ink-2)", "middle"))
    parts.append(_t(2, 166, w["who"] + ":", 9, 600, "var(--ea-ink-3)"))
    return _svg(206, w["alt"], parts)


# ======== the pictures of the learner's work ==================================================================================

YOURS_TEXT = {
    "en": {"hours": {
               "title": "Your GPU hours of four results",
               "intro": "Four results of MLPerf Training v6.1 for Llama 3.1 8B, all on MI355X GPUs. Left the minutes the "
                        "run took, right the GPU hours your `gpu_hours` gives.",
               "labels": {"amd-8": "AMD, 8 GPUs", "crusoe-8": "Crusoe, 8 GPUs", "crusoe-16": "Crusoe, 16 GPUs",
                          "crusoe-128": "Crusoe, 128 GPUs"},
               "minutes": "minutes", "hours": "GPU hours, yours",
               "none": "Your `gpu_hours` stops with an error, takes too long, or does not give a number above 0 for "
                       "each result, so the picture waits.",
               "right": "Crusoe's 128 GPUs finish first, in 14.1 minutes, but use 30.02 GPU hours: about three times "
                        "the 9.73 of AMD's 8 GPUs, which take 72.9 minutes.",
               "off": "Your function gives `{got}` for `gpu_hours({gpus}, {minutes})`, and that run used `{want}` GPU "
                      "hours.",
               "alt": "Four rows, one per MLPerf result, each with a bar for the minutes the run took and a bar for its "
                      "GPU hours; the fastest run, on 128 GPUs, has the longest bar of GPU hours."},
           "watt": {
               "title": "Your FLOP/s per watt of the top ten",
               "intro": "The ten fastest systems of the TOP500 of November 2026, in their order on the list. Left their "
                        "Rmax, right the GFLOP/s per watt your `per_watt` gives each one.",
               "rmax": "Rmax, PFLOP/s", "eff": "GFLOP/s per watt, yours", "nopower": "no power reported",
               "none": "Your `per_watt` stops with an error, takes too long, or does not give back a dict, so the "
                       "picture waits.",
               "right": "HPC7, sixth on the TOP500, does the most per watt: 65.43 GFLOP/s per watt. LineShine, the "
                        "first, does 52.07, and Fugaku 14.78. Eagle reported no power, so the Green500 leaves it out.",
               "missing": "Your function gives no number for {name}, and {name} reported {power} kW.",
               "extra": "Your function gives Eagle `{got}`, but Eagle reported no power, so the Green500 leaves it out.",
               "off": "Your function gives `{got}` for {name}, and {name} does `{want}` GFLOP/s per watt.",
               "alt": "Ten rows, the ten fastest systems of the TOP500 of November 2026, each with a bar for its Rmax "
                      "and a bar for the learner's GFLOP/s per watt; Eagle has no power reported."},
           "rank": {
               "title": "Your Green500 places of the top ten",
               "intro": "Left the ten fastest systems in their order on the TOP500 of November 2026; right the place "
                        "your `green_rank` gives each one among the nine that report their power.",
               "top": "TOP500", "green": "Green500, yours", "nopower": "(no power)",
               "none": "Your `green_rank` stops with an error, takes too long, or does not give a whole number from 1 "
                       "to 10 for each system, so the picture waits.",
               "right": "LineShine is first on the TOP500 and seventh of the nine on the Green500; HPC7, sixth on the "
                        "TOP500, comes first. Ordered by FLOP/s per watt, the same systems make another list.",
               "off": "Your function gives `{got}` for `green_rank(PER_WATT, \"{name}\")`, and {name} is number "
                      "`{want}` of the nine.",
               "alt": "Two columns of places joined by lines: left the order of the TOP500, right the learner's order "
                      "by FLOP/s per watt; many lines cross."}},
    "nl": {"hours": {
               "title": "Je GPU-uren van vier resultaten",
               "intro": "Vier resultaten van MLPerf Training v6.1 voor Llama 3.1 8B, allemaal op MI355X-GPU's. Links het "
                        "aantal minuten van de run, rechts de GPU-uren volgens je `gpu_hours`.",
               "labels": {"amd-8": "AMD, 8 GPU's", "crusoe-8": "Crusoe, 8 GPU's", "crusoe-16": "Crusoe, 16 GPU's",
                          "crusoe-128": "Crusoe, 128 GPU's"},
               "minutes": "minuten", "hours": "GPU-uren, van jou",
               "none": "Je `gpu_hours` stopt met een fout, duurt te lang, of geeft niet voor elk resultaat een getal "
                       "boven 0, dus wacht het plaatje.",
               "right": "De 128 GPU's van Crusoe zijn het eerst klaar, in 14,1 minuten, maar gebruiken 30,02 GPU-uren: "
                        "ongeveer drie keer de 9,73 van de 8 GPU's van AMD, met 72,9 minuten.",
               "off": "Je functie geeft `{got}` voor `gpu_hours({gpus}, {minutes})`, en deze run gebruikte `{want}` "
                      "GPU-uren.",
               "alt": "Vier rijen, één per resultaat van MLPerf, elk met een balk voor het aantal minuten van de run en "
                      "een balk voor de GPU-uren; de snelste run, op 128 GPU's, heeft de langste balk aan GPU-uren."},
           "watt": {
               "title": "Je FLOP/s per watt van de top tien",
               "intro": "De tien snelste systemen van de TOP500 van november 2026, in de volgorde van de lijst. Links "
                        "de Rmax, rechts het aantal GFLOP/s per watt dat je `per_watt` voor elk systeem geeft.",
               "rmax": "Rmax, PFLOP/s", "eff": "GFLOP/s per watt, van jou", "nopower": "geen vermogen gemeld",
               "none": "Je `per_watt` stopt met een fout, duurt te lang, of geeft geen dict terug, dus wacht het "
                       "plaatje.",
               "right": "HPC7, zesde op de TOP500, doet het meest per watt: 65,43 GFLOP/s per watt. LineShine, de "
                        "eerste, doet 52,07, en Fugaku 14,78. Eagle meldde geen vermogen, dus laat de Green500 Eagle "
                        "weg.",
               "missing": "Je functie geeft geen getal voor {name}, en {name} meldde {power} kW.",
               "extra": "Je functie geeft Eagle `{got}`, maar Eagle meldde geen vermogen, dus laat de Green500 Eagle "
                        "weg.",
               "off": "Je functie geeft `{got}` voor {name}, en {name} doet `{want}` GFLOP/s per watt.",
               "alt": "Tien rijen, de tien snelste systemen van de TOP500 van november 2026, elk met een balk voor de "
                      "Rmax en een balk voor het aantal GFLOP/s per watt van de leerling; Eagle heeft geen vermogen "
                      "gemeld."},
           "rank": {
               "title": "Je plekken op de Green500 van de top tien",
               "intro": "Links de tien snelste systemen in de volgorde van de TOP500 van november 2026; rechts de plek "
                        "volgens je `green_rank` voor elk systeem onder de negen met gemeld vermogen.",
               "top": "TOP500", "green": "Green500, van jou", "nopower": "(geen vermogen)",
               "none": "Je `green_rank` stopt met een fout, duurt te lang, of geeft niet voor elk systeem een heel getal "
                       "van 1 tot 10, dus wacht het plaatje.",
               "right": "LineShine is eerste op de TOP500 en zevende van de negen op de Green500; HPC7, zesde op de "
                        "TOP500, komt eerst. Op volgorde van FLOP/s per watt maken dezelfde systemen een andere lijst.",
               "off": "Je functie geeft `{got}` voor `green_rank(PER_WATT, \"{name}\")`, en {name} staat op plek "
                      "`{want}` van de negen.",
               "alt": "Twee kolommen met plekken, verbonden door lijnen: links de volgorde van de TOP500, rechts de "
                      "volgorde van de leerling op FLOP/s per watt; veel lijnen kruisen elkaar."}},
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
    """A number the way code writes it: 21588000, 0.7, 1.3128205128205128."""
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r))
    return repr(r) if 1e-4 <= abs(r) < 1e15 else f"{r:.6g}"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def _value_label(parts: list, x_end: float, y: float, shown: str, off: bool) -> None:
    """The number of a bar: right of its end, or inside its end when it would not fit."""
    if x_end + 4 + 6.2 * len(shown) < 330:
        parts.append(_t(x_end + 4, y, shown, 9.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)"))
    else:
        parts.append(_t(x_end - 4, y, shown, 9.5, 600, "var(--ea-page)", "end"))


def hours_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["hours"]
    fn = _fn(seen)
    got = _call(lambda: [fn(r["gpus"], r["minutes"]) for r in RUNS]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None or v <= 0 for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1 = 6, 178
    parts = [_t(x0, 12, w["minutes"], 9.5, 600, "var(--ea-ink-2)"), _t(x1, 12, w["hours"], 9.5, 600, "var(--ea-ink-2)")]
    said = w["right"]
    for k, (r, v) in enumerate(zip(RUNS, values)):
        y = 30 + k * 38
        want = gpu_hours(r["gpus"], r["minutes"])
        off = not _close(v, want)
        parts.append(_t(x0, y, w["labels"][r["key"]], 9.5, 400, "var(--ea-ink-2)"))
        width_m = 120 * r["minutes"] / 80
        parts.append(_rect(x0, y + 5, width_m, 11, "fill:var(--ea-ink-3)", 1.5))
        parts.append(_t(x0 + width_m + 4, y + 14, number(r["minutes"], lang, 1), 9.5, 400, "var(--ea-ink-2)"))
        width_h = 110 * min(v, 40) / 32
        parts.append(_rect(x1, y + 5, width_h, 11, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        _value_label(parts, x1 + width_h, y + 14, number(v, lang, 2) if v < 10 ** 6 else _code_number(v), off)
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(v), gpus=r["gpus"], minutes=r["minutes"], want=_code_number(want))
    parts.append(_line(x1 - 6, 20, x1 - 6, 30 + 4 * 38 - 14, "var(--ea-line)"))
    body = _note(w["intro"]) + _svg(30 + 4 * 38 - 8, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


def watt_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["watt"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(TOP10))) if fn else _STOPPED
    if not isinstance(got, dict):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = per_watt(TOP10)
    x0, x1, x2 = 6, 98, 196
    parts = [_t(x1, 12, w["rmax"], 9, 600, "var(--ea-ink-3)"), _t(x2, 12, w["eff"], 9, 600, "var(--ea-ink-2)")]
    said = w["right"]
    for k, s in enumerate(TOP10):
        y = 30 + k * 16
        name = s["name"]
        parts.append(_t(x0, y, f"{k + 1}  {name}", 9.5, 400, "var(--ea-ink-2)"))
        parts.append(_rect(x1, y - 8, 84 * s["rmax"] / 2200, 9, "fill:var(--ea-ink-3)", 1))
        mine = _real(got.get(name)) if name in got else None
        if name not in want:   # Eagle: no power reported
            if name in got:
                parts.append(_t(x2, y, _code_number(got[name])[:24], 9.5, 600, "var(--ea-loss-text)"))
                if said == w["right"]:
                    said = w["extra"].format(got=_code_number(got[name]))
            else:
                parts.append(_t(x2, y, w["nopower"], 9, 400, "var(--ea-ink-3)"))
            continue
        if mine is None:
            parts.append(_t(x2, y, "?", 9.5, 600, "var(--ea-loss-text)"))
            if said == w["right"]:
                said = (w["missing"].format(name=name, power=whole(s["power"], lang)) if name not in got
                        else w["off"].format(got=_code_number(got[name]), name=name, want=_code_number(want[name])))
            continue
        off = not _close(mine, want[name])
        width = 90 * min(max(mine, 0), 100) / 70
        parts.append(_rect(x2, y - 8, max(width, 1.5), 9, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1))
        shown = number(mine, lang, 2) if abs(mine) < 10 ** 6 else _code_number(mine)
        _value_label(parts, x2 + max(width, 1.5), y, shown, off)
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(mine), name=name, want=_code_number(want[name]))
    body = _note(w["intro"]) + _svg(30 + 10 * 16 - 6, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


def rank_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["rank"]
    fn = _fn(seen)
    eff = per_watt(TOP10)
    got = _call(lambda: {name: fn(copy.deepcopy(eff), name) for name in eff}) if fn else _STOPPED
    ranks = {}
    if isinstance(got, dict):
        for name, v in got.items():
            r = _real(v)
            if r is None or not r.is_integer() or not 1 <= r <= 10:
                break
            ranks[name] = int(r)
    if len(ranks) != len(eff):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = {name: green_rank(eff, name) for name in eff}
    xl, xr = 120, 206

    def y(place: int) -> float:
        return 30 + (place - 1) * 16

    parts = [_t(xl, 12, w["top"], 9.5, 600, "var(--ea-ink-2)", "end"), _t(xr, 12, w["green"], 9.5, 600, "var(--ea-ink-2)")]
    said = w["right"]
    at_right = {}
    for k, s in enumerate(TOP10):
        name = s["name"]
        if name not in eff:
            parts.append(_t(xl - 6, y(k + 1), f"{w['nopower']} {name}  {k + 1}", 9, 400, "var(--ea-ink-3)", "end"))
            continue
        off = ranks[name] != want[name]
        stroke = "var(--ea-loss)" if off else ("var(--ea-ink)" if name == "LineShine" else "var(--ea-ink-3)")
        parts.append(_line(xl, y(k + 1) - 3.5, xr, y(ranks[name]) - 3.5, stroke, 2 if name == "LineShine" else 1.2))
        parts.append(_t(xl - 6, y(k + 1), f"{name}  {k + 1}", 9.5, 600 if name == "LineShine" else 400,
                        "var(--ea-ink)" if name == "LineShine" else "var(--ea-ink-2)", "end"))
        at_right.setdefault(ranks[name], []).append((name, off))
        if off and said == w["right"]:
            said = w["off"].format(got=ranks[name], name=name, want=want[name])
    for place, names in at_right.items():
        label = f"{place}  " + ", ".join(n for n, _ in names[:2]) + (" …" if len(names) > 2 else "")
        off = any(o for _, o in names)
        bold = any(n == "LineShine" for n, _ in names)
        parts.append(_t(xr + 6, y(place), label, 9.5, 600 if bold else 400,
                        "var(--ea-loss-text)" if off else ("var(--ea-ink)" if bold else "var(--ea-ink-2)")))
    body = _note(w["intro"]) + _svg(30 + 10 * 16 - 6, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: one MLPerf run from 8 to 1,024 GPUs =======================================================================

DEMO_TEXT = {
    "en": {"axis": "minutes, log scale", "gpus": "GPUs, each step doubles them", "measured": "Crusoe's results",
           "model": "model", "ideal": "ideal", "hours": "GPU hours",
           "eight": "8 GPUs",
           "said8": "8 GPUs: Crusoe measured 78.3 minutes, 10.4 GPU hours. Each step to the right doubles the GPUs; "
                    "on the dashed line, twice the GPUs would take half the time.",
           "said": "{g} GPUs: about {m} minutes in the model, {speed} times as fast as with 8 GPUs, where the ideal is "
                   "{ideal} times. {h} GPU hours, {more} times as many as with 8.",
           "measured_said": " Crusoe measured {m} minutes.",
           "alt": "A chart with the GPUs from 8 to 1,024 across and the minutes on a log scale up: the dots of "
                  "Crusoe's results, the curve of a simple model through them, and a dashed ideal line that keeps "
                  "falling; the purple gap between curve and line grows with the GPUs. Below, a bar with the GPU hours."},
    "nl": {"axis": "minuten, logaritmische schaal", "gpus": "GPU's, elke stap verdubbelt", "measured": "resultaten van Crusoe",
           "model": "model", "ideal": "ideaal", "hours": "GPU-uren",
           "eight": "8 GPU's",
           "said8": "8 GPU's: Crusoe mat 78,3 minuten, 10,4 GPU-uren. Elke stap naar rechts verdubbelt het aantal "
                    "GPU's; op de lijn van streepjes zouden twee keer zoveel GPU's de helft van de tijd kosten.",
           "said": "{g} GPU's: ongeveer {m} minuten in het model, {speed} keer zo snel als met 8 GPU's, waar het ideaal "
                   "{ideal} keer is. {h} GPU-uren, {more} keer zoveel als met 8.",
           "measured_said": " Crusoe mat {m} minuten.",
           "alt": "Een grafiek met het aantal GPU's van 8 tot 1.024 horizontaal en de minuten op een logaritmische "
                  "schaal verticaal: de stippen van de resultaten van Crusoe, de kromme van een eenvoudig model "
                  "erdoorheen, en een dalende ideale lijn van streepjes; het paarse gat tussen kromme en lijn "
                  "groeit met het aantal GPU's. Daaronder een balk met de GPU-uren."},
}


def frame(v: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    g = min(DEMO_VALUES, key=lambda d: abs(d - float(v)))
    base = RUNS[1]["minutes"]   # Crusoe with 8 GPUs

    def px(gpus: float) -> float:
        return 46 + (math.log2(gpus) - 3) / 7 * 272

    def py(minutes: float) -> float:
        return 22 + (2 - math.log10(minutes)) / (2 - math.log10(0.5)) * 128

    def ideal(gpus: float) -> float:
        return base * 8 / gpus

    steps = [8 * 2 ** (k / 10) for k in range(71)]
    parts = [_t(0, 11, w["axis"], 9, 600, "var(--ea-ink-3)")]
    for m in (1, 10, 100):
        parts.append(_line(46, py(m), 318, py(m), "var(--ea-line)"))
        parts.append(_t(41, py(m) + 3.5, whole(m, lang), 9, 400, "var(--ea-ink-3)", "end"))
    # the gap between the model and the ideal: time the GPUs do not win
    gap = [(px(s), py(model_minutes(s))) for s in steps] + [(px(s), py(ideal(s))) for s in reversed(steps)]
    parts.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in gap) + '" '
                 'style="fill:var(--ea-loss);fill-opacity:0.18;stroke:none"/>')
    parts.append(_line(px(8), py(ideal(8)), px(1024), py(ideal(1024)), "var(--ea-ink-3)", 1.3, "4 3"))
    parts.append('<polyline points="' + " ".join(f"{px(s):.1f},{py(model_minutes(s)):.1f}" for s in steps) + '" '
                 'style="fill:none;stroke:var(--ea-ink);stroke-width:1.8"/>')
    parts.append(_line(px(g), 18, px(g), 152, "var(--ea-ink-2)", 1, "2 2"))
    for r in RUNS[1:]:
        parts.append(f'<circle cx="{px(r["gpus"]):.1f}" cy="{py(r["minutes"]):.1f}" r="3.4" style="fill:var(--ea-ink)"/>')
    parts.append(f'<circle cx="{px(g):.1f}" cy="{py(model_minutes(g)):.1f}" r="5" '
                 'style="fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:2"/>')
    for d in DEMO_VALUES:
        parts.append(_t(px(d), 164, whole(d, lang), 9, 600 if d == g else 400,
                        "var(--ea-ink)" if d == g else "var(--ea-ink-3)", "middle", halo=True))
    parts.append(_t(318, 177, w["gpus"], 9, 400, "var(--ea-ink-3)", "end"))
    # the key, top right
    parts.append(f'<circle cx="190" cy="29" r="3.4" style="fill:var(--ea-ink)"/>')
    parts.append(_t(197, 32, w["measured"], 9, 400, "var(--ea-ink-2)", halo=True))
    parts.append(_line(184, 42, 196, 42, "var(--ea-ink)", 1.8))
    parts.append(_t(200, 45, w["model"], 9, 400, "var(--ea-ink-2)", halo=True))
    parts.append(_line(184, 55, 196, 55, "var(--ea-ink-3)", 1.3, "4 3"))
    parts.append(_t(200, 58, w["ideal"], 9, 400, "var(--ea-ink-2)", halo=True))
    # the GPU hours of the chosen number of GPUs, beside those of 8
    hours, hours8 = gpu_hours(g, model_minutes(g)), gpu_hours(8, base)
    scale = 236 / gpu_hours(1024, model_minutes(1024))
    parts.append(_t(0, 202, w["hours"], 9.5, 600, "var(--ea-ink-2)"))
    parts.append(_rect(64, 193, hours * scale, 12, "fill:var(--ea-ink-2)", 1.5))
    _value_label(parts, 64 + hours * scale, 203, number(hours, lang, 1), False)
    parts.append(_line(64 + hours8 * scale, 188, 64 + hours8 * scale, 210, "var(--ea-ink)", 1.2))
    parts.append(_t(64 + hours8 * scale, 220, w["eight"], 8.5, 400, "var(--ea-ink-3)", "middle"))
    if g == 8:
        said = w["said8"]
    else:
        m = model_minutes(g)
        said = w["said"].format(g=whole(g, lang), m=number(m, lang, 1), speed=number(base / m, lang, 1),
                                ideal=whole(g / 8, lang), h=number(hours, lang, 1), more=number(hours / hours8, lang, 1))
        for r in RUNS[1:]:
            if r["gpus"] == g:
                said += w["measured_said"].format(m=number(r["minutes"], lang, 1))
    return _svg(224, w["alt"], parts), said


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


class _Named(list):
    """A list that a check message calls by its name in the lesson, such as YEAR. The learner's code gets a plain
    copy."""

    def __init__(self, items, name):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(list(self), memo)


def _show_number(v) -> str:
    text_ = _code_number(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_number(a, b) -> bool:
    """The same number, within one part in a billion."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


class _NamedDict(dict):
    """A dict that a check message calls by its name in the lesson, such as PER_WATT. The learner's code gets a plain
    copy."""

    def __init__(self, items, name):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(dict(self), memo)


_TOP10 = _Named(TOP10, "TOP10")
PER_WATT = per_watt(TOP10)
_PER_WATT = _NamedDict(PER_WATT, "PER_WATT")
ONE = [{"name": "A", "rmax": 100.0, "power": 2000}]
NONE_REPORTED = [{"name": "X", "rmax": 50.0, "power": 0}]
TWO = [{"name": "Big", "rmax": 1000, "power": 20000}, {"name": "Small", "rmax": 3, "power": 46}]
MIXED = [{"name": "P", "rmax": 20.0, "power": 400}, {"name": "Q", "rmax": 35.5, "power": 0},
         {"name": "R", "rmax": 8.4, "power": 120}]
TIES = {"A": 50.0, "B": 60.0, "C": 60.0}


def _show_dict(v) -> str:
    """A dict the way the check writes it: a few entries, rounded, and how many there are."""
    if not isinstance(v, dict):
        text_ = _code_number(v)
    else:
        items = []
        for key, value in list(v.items())[:3]:
            r = _real(value)
            items.append(f"{key!r}: " + (f"{r:.2f}" if r is not None and abs(r) < 1e9 else check._as_value(value)[:20]))
        rest = f", … {len(v)} in all" if len(v) > 3 else ""
        text_ = "{" + ", ".join(items) + rest + "}"
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_dict(a, b) -> bool:
    if not isinstance(a, dict) or not isinstance(b, dict) or set(a) != set(b):
        return False
    return all(_real(a[k]) is not None and _same_number(a[k], b[k]) for k in a)


def _same_place(a, b) -> bool:
    ra, rb = _real(a), _real(b)
    return ra is not None and rb is not None and ra == rb


def _h(line: str) -> str:
    return ("def gpu_hours(gpus, minutes):\n"
            f"    hours = {line}\n"
            "    return hours\n")


_H_START = _h("...")
_H = _h("gpus * minutes / 60")
_H_MINUTES = _h("gpus * minutes")
_H_NO_GPUS = _h("minutes / 60")
_H_DIVIDE = _h("minutes / gpus / 60")
_H_SECONDS = _h("gpus * minutes * 60")


def _w(body: str) -> str:
    return ("def per_watt(systems):\n"
            "    result = {}                     # name: GFLOP/s per watt\n"
            "    for s in systems:\n"
            f"{body}"
            "    return result\n")


def _wi(value: str) -> str:
    """per_watt with the test for the power, and `value` for each system that reports it."""
    return _w("        if s[\"power\"] > 0:\n"
              f"            result[s[\"name\"]] = {value}\n")


_W_START = _w("        ...\n")
_W = _wi("1000 * s[\"rmax\"] / s[\"power\"]")
_W_NO_1000 = _wi("s[\"rmax\"] / s[\"power\"]")
_W_UPSIDE = _wi("1000 * s[\"power\"] / s[\"rmax\"]")
_W_MILLION = _wi("1000000 * s[\"rmax\"] / s[\"power\"]")
_W_ZERO = _w("        if s[\"power\"] > 0:\n"
             "            result[s[\"name\"]] = 1000 * s[\"rmax\"] / s[\"power\"]\n"
             "        else:\n"
             "            result[s[\"name\"]] = 0\n")
_W_NO_IF = _w("        result[s[\"name\"]] = 1000 * s[\"rmax\"] / s[\"power\"]\n")


def _r(test: str) -> str:
    return ("def green_rank(efficiency, name):\n"
            "    rank = 1\n"
            "    for other in efficiency:\n"
            f"        if {test}:\n"
            "            rank = rank + 1\n"
            "    return rank\n")


_R_START = _r("...")
_R = _r("efficiency[other] > efficiency[name]")
_R_ITSELF = _r("efficiency[other] >= efficiency[name]")
_R_BELOW = _r("efficiency[other] < efficiency[name]")
_R_NAMES = _r("other > name")

EXERCISES = {
    "hours": FunctionBox(
        name="hours",
        function="gpu_hours",
        start=_H_START,
        solution=_H,
        show=_show_number,
        compare=_same_number,
        visible=[(128, 14.073931)],
        hidden=[(8, 78.339421), (16, 43.22595), (8, 72.942202), (1024, 8.03), (10240, 1.38), (1, 60)],
        first=[_DOTS],
        picture=hours_picture,
        mistakes=[
            Mistake("minutes", wrong=_H_MINUTES,
                    en="`{call}` gives {got}, sixty times what it should give, {want}: GPUs times minutes gives GPU minutes. How many minutes make one hour?",
                    nl="`{call}` geeft {got}, zestig keer wat het moet zijn, {want}: GPU's keer minuten geeft GPU-minuten. Hoeveel minuten is één uur?"),
            Mistake("no-gpus", wrong=_H_NO_GPUS,
                    en="`{call}` gives {got}, and it should give {want}: that is how long the run took in hours, as if it ran on one GPU. How many GPUs counted every one of those hours?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo lang duurde de run in uren, alsof de run op één GPU draaide. Hoeveel GPU's telden elk uur van de run mee?"),
            Mistake("divide", wrong=_H_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: dividing by the GPUs makes a bigger system look cheaper, while every one of its GPUs counts every minute. Do you divide or multiply by `gpus`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen door het aantal GPU's laat een groter systeem goedkoper lijken, terwijl elke GPU elke minuut meetelt. Deel of vermenigvuldig je met `gpus`?"),
            Mistake("seconds", wrong=_H_SECONDS,
                    en="`{call}` gives {got}, and it should give {want}: an hour is 60 minutes, so there are fewer hours than minutes, not more. Do you multiply or divide by 60?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een uur is 60 minuten, dus zijn er minder uren dan minuten, niet meer. Vermenigvuldig of deel je door 60?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `hours` gets the GPU hours of the run.",
                      "nl": "Vervang de `...` zodat `hours` de GPU-uren van de run krijgt."},
            "arguments": {"en": "The check calls `{call}`, with the number of GPUs and the minutes, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(gpus, minutes)`?",
                          "nl": "De check roept `{call}` aan, met het aantal GPU's en de minuten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(gpus, minutes)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `hours` multiply the GPUs by the minutes, and turn minutes into hours?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldigt `hours` het aantal GPU's met de minuten, en maakt de regel van minuten uren?"},
            "almost": {"en": "Right for Crusoe's 128 GPUs. But `{call}` gives {got}, and it should give {want}. Does your function use `gpus` and `minutes`, and no fixed numbers?",
                       "nl": "Goed voor de 128 GPU's van Crusoe. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `gpus` en `minutes`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return hours`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return hours`?"},
            "correct": {"en": "Right in all {n} cases. Crusoe's 128 GPUs used about 30.02 GPU hours for a run of 14.1 minutes. In the picture: which run used the fewest GPU hours?",
                        "nl": "Goed in alle {n} gevallen. De 128 GPU's van Crusoe gebruikten ongeveer 30,02 GPU-uren voor een run van 14,1 minuten. In het plaatje: welke run gebruikte de minste GPU-uren?"},
        },
    ),
    "watt": FunctionBox(
        name="watt",
        function="per_watt",
        start=_W_START,
        solution=_W,
        show=_show_dict,
        compare=_same_dict,
        visible=[(_TOP10,)],
        hidden=[(ONE,), (NONE_REPORTED,), (TWO,), (MIXED,), ([],)],
        first=[_DOTS],
        picture=watt_picture,
        mistakes=[
            Mistake("no-1000", wrong=_W_NO_1000,
                    en="`{call}` gives {got}, a thousand times too little, and it should give {want}: PFLOP/s divided by kW gives TFLOP/s per watt. How many GFLOP/s are there in one TFLOP/s?",
                    nl="`{call}` geeft {got}, duizend keer te weinig, en het moet {want} zijn: PFLOP/s gedeeld door kW geeft TFLOP/s per watt. Hoeveel GFLOP/s zitten er in één TFLOP/s?"),
            Mistake("upside-down", wrong=_W_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: your numbers are watts per FLOP/s, so a system that wastes more power gets a higher number. Which of the two goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je getallen zijn watt per FLOP/s, dus krijgt een systeem dat meer vermogen verspilt een hoger getal. Welke van de twee komt bovenaan?"),
            Mistake("million", wrong=_W_MILLION,
                    en="`{call}` gives {got}, a thousand times too much, and it should give {want}: a PFLOP/s is a million GFLOP/s, and a kW is a thousand watts. What is left of the million after dividing by the thousand?",
                    nl="`{call}` geeft {got}, duizend keer te veel, en het moet {want} zijn: een PFLOP/s is een miljoen GFLOP/s, en een kW is duizend watt. Wat blijft er van het miljoen over na het delen door de duizend?"),
            Mistake("zero-kept", wrong=_W_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: a system that reported no power gets 0 from your function, which would put it last on the Green500. The Green500 leaves such a system out. What should your function do with it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een systeem zonder gemeld vermogen krijgt 0 van je functie, en dat zou het systeem laatste maken op de Green500. De Green500 laat zo'n systeem weg. Wat moet je functie met het systeem doen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the lines that give each system with reported power its GFLOP/s per watt in `result`.",
                      "nl": "Vervang de `...` door de regels die elk systeem met gemeld vermogen het aantal GFLOP/s per watt geven in `result`."},
            "arguments": {"en": "The check calls `{call}`, with a list of systems, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(systems)`?",
                          "nl": "De check roept `{call}` aan, met een lijst met systemen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(systems)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `result` get, for each system with `s[\"power\"]` above 0, its Rmax in GFLOP/s divided by its power in watts?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt `result` voor elk systeem met `s[\"power\"]` boven 0 de Rmax in GFLOP/s gedeeld door het vermogen in watt?"},
            "almost": {"en": "Right for the top ten. But `{call}` gives {got}, and it should give {want}. Does your function use `systems`, and no fixed names or numbers?",
                       "nl": "Goed voor de top tien. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `systems`, en geen vaste namen of getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return result`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return result`?"},
            "correct": {"en": "Right in all {n} cases. LineShine does 52.07 GFLOP/s per watt, and nine of the ten get a number; Eagle reported no power. In the picture: which system does the most per watt?",
                        "nl": "Goed in alle {n} gevallen. LineShine doet 52,07 GFLOP/s per watt, en negen van de tien krijgen een getal; Eagle meldde geen vermogen. In het plaatje: welk systeem doet het meest per watt?"},
        },
    ),
    "rank": FunctionBox(
        name="rank",
        function="green_rank",
        start=_R_START,
        solution=_R,
        show=_show_number,
        compare=_same_place,
        visible=[(_PER_WATT, "LineShine")],
        hidden=[(_PER_WATT, "El Capitan"), (_PER_WATT, "HPC7"), (_PER_WATT, "Fugaku"), ({"A": 50.0}, "A"),
                (TIES, "B"), (TIES, "A"), (TIES, "C")],
        first=[_DOTS],
        picture=rank_picture,
        mistakes=[
            Mistake("itself", wrong=_R_ITSELF,
                    en="`{call}` gives {got}, and it should give {want}: with `>=`, the system also counts itself, and every system with exactly the same number. Which systems push it down a place?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>=` telt het systeem ook zichzelf mee, en elk systeem met precies hetzelfde getal. Welke systemen duwen het een plek omlaag?"),
            Mistake("below", wrong=_R_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your function counts the systems that do less per watt, so it counts from the bottom of the list. Which systems come before it on the Green500?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt de systemen die minder per watt doen, dus telt je functie vanaf de onderkant van de lijst. Welke systemen staan voor het systeem op de Green500?"),
            Mistake("names", wrong=_R_NAMES,
                    en="`{call}` gives {got}, and it should give {want}: your function compares the names themselves, as words. Which numbers in `efficiency` should it compare?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt de namen zelf, als woorden. Welke getallen in `efficiency` moet je functie vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that is true for each system that does more per watt than `name`.",
                      "nl": "Vervang de `...` door de test die waar is voor elk systeem dat meer per watt doet dan `name`."},
            "arguments": {"en": "The check calls `{call}`, with a dict of GFLOP/s per watt and a name, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(efficiency, name)`?",
                          "nl": "De check roept `{call}` aan, met een dict met GFLOP/s per watt en een naam, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(efficiency, name)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `rank` go up by one for each `other` whose number in `efficiency` is higher than the number of `name`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat `rank` één omhoog voor elke `other` met een hoger getal in `efficiency` dan het getal van `name`?"},
            "almost": {"en": "Right for LineShine. But `{call}` gives {got}, and it should give {want}. Does your function use `efficiency` and `name`, and no fixed places?",
                       "nl": "Goed voor LineShine. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `efficiency` en `name`, en geen vaste plekken?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return rank`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return rank`?"},
            "correct": {"en": "Right in all {n} cases. LineShine, first on the TOP500, is seventh of the nine per watt. In the picture: how many lines keep their height?",
                        "nl": "Goed in alle {n} gevallen. LineShine, eerste op de TOP500, staat per watt zevende van de negen. In het plaatje: hoeveel lijnen blijven op dezelfde hoogte?"},
        },
    ),
}

# The lesson is done when these are correct. "hpl" is the choice question after the demo.
REQUIRED = ["hours", "watt", "rank", "hpl"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("hours", _H_START, "empty", None),
    ("hours", "", "empty", None),
    ("hours", _H, "correct", None),
    ("hours", _h("minutes / 60 * gpus"), "correct", None),
    ("hours", _h("gpus * (minutes / 60)"), "correct", None),
    ("hours", _H_MINUTES, "wrong", "minutes"),
    ("hours", _H_NO_GPUS, "wrong", "no-gpus"),
    ("hours", _H_DIVIDE, "wrong", "divide"),
    ("hours", _H_SECONDS, "wrong", "seconds"),
    ("hours", _h("30.024386133333334"), "almost", None),
    ("hours", _h("gpu * minutes / 60"), "error", None),
    ("hours", _h("gpus * minutes / 6"), "wrong", None),
    ("hours", _H.replace("def gpu_hours(gpus, minutes):", "def gpu_hours(gpus):"), "error", "arguments"),
    ("hours", _H.replace("    return hours\n", ""), "wrong", "no-return"),
    ("hours", _H.replace("    return hours\n", "    print(hours)\n"), "wrong", "prints"),
    ("hours", _H.replace("    return hours\n", "    extra = ...\n    return hours\n"), "wrong", "dots-left"),
    ("hours", "x = 1\n", "wrong", "no-function"),
    ("watt", _W_START, "empty", None),
    ("watt", "", "empty", None),
    ("watt", _W, "correct", None),
    ("watt", _wi("s[\"rmax\"] * 1000 / s[\"power\"]"), "correct", None),
    ("watt", _w("        if s[\"power\"] != 0:\n            result[s[\"name\"]] = s[\"rmax\"] / (s[\"power\"] / 1000)\n"),
     "correct", None),
    ("watt", _W_NO_1000, "wrong", "no-1000"),
    ("watt", _W_UPSIDE, "wrong", "upside-down"),
    ("watt", _W_MILLION, "wrong", "million"),
    ("watt", _W_ZERO, "wrong", "zero-kept"),
    ("watt", _W_NO_IF, "error", None),
    ("watt", "def per_watt(systems):\n    return " + repr(PER_WATT) + "\n", "almost", None),
    ("watt", _wi("1000 * s[\"rmax\"] / s[\"power\"] + 1"), "wrong", None),
    ("watt", _wi("1000 * s[\"rmax\"] / power"), "error", None),
    ("watt", _W.replace("def per_watt(systems):", "def per_watt():"), "error", "arguments"),
    ("watt", _W.replace("    return result\n", ""), "wrong", "no-return"),
    ("watt", _W.replace("    return result\n", "    print(result)\n"), "wrong", "prints"),
    ("watt", _W.replace("    return result\n", "    extra = ...\n    return result\n"), "wrong", "dots-left"),
    ("watt", "x = 1\n", "wrong", "no-function"),
    ("rank", _R_START, "empty", None),
    ("rank", "", "empty", None),
    ("rank", _R, "correct", None),
    ("rank", _r("efficiency[name] < efficiency[other]"), "correct", None),
    ("rank", _r("efficiency[other] - efficiency[name] > 0"), "correct", None),
    ("rank", _R_ITSELF, "wrong", "itself"),
    ("rank", _R_BELOW, "wrong", "below"),
    ("rank", _R_NAMES, "wrong", "names"),
    ("rank", "def green_rank(efficiency, name):\n    return 7\n", "almost", None),
    ("rank", _r("efficiency[others] > efficiency[name]"), "error", None),
    ("rank", _r("efficiency[other] > efficiency[name] + 5"), "wrong", None),
    ("rank", _R.replace("def green_rank(efficiency, name):", "def green_rank(efficiency):"), "error", "arguments"),
    ("rank", _R.replace("    return rank\n", ""), "wrong", "no-return"),
    ("rank", _R.replace("    return rank\n", "    print(rank)\n"), "wrong", "prints"),
    ("rank", _R.replace("    return rank\n", "    extra = ...\n    return rank\n"), "wrong", "dots-left"),
    ("rank", "x = 1\n", "wrong", "no-function"),
]
