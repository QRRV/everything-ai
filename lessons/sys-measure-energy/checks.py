# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-measure-energy: the watt-hours of a run from power samples, the grams of CO2 of a run
hour by hour from the carbon intensity of each hour, and the joules per point of accuracy of runs; the pictures of the
learner's functions, the picture of the idea, and the demo in which a tool samples the power of a run more or less
often.

The numbers. CodeCarbon's methodology (docs.codecarbon.io, read November 2026): emissions are the energy in kWh times
the carbon intensity; the power is sampled every 15 seconds by default; on Linux the energy of Intel and AMD processors
is read from the RAPL files under /sys/class/powercap, which on many distributions only root may read; NVIDIA GPUs are
read through NVML, and a GPU it cannot read is not counted at all; without a reading, a processor gets its TDP times a
load factor, or half its TDP, and a processor it does not know gets 4 W per thread as its TDP; the memory gets about 5 W
per module, an estimate; without a location it takes the world average of 475 g CO2 per kWh, from the IEA. Electricity
Maps, Grid in review 2025, the Netherlands: a mean carbon intensity of 262.2 g CO2eq per kWh in 2025 (flow-traced, so
with imports), 57.1 g in the cleanest hour (16 September 2025) and 534.2 g in the dirtiest (22 April 2025). Jae-Won
Chung and others, The ML.ENERGY Benchmark (arXiv 2505.06371v2, October 2025): energy measured with Zeus on A100 and H100
GPUs; estimates from the TDP were up to 4.1 times too high (CodeGemma 2B on H100 GPUs). Jae-Won Chung and others, Where
Do the Joules Go? (arXiv 2601.22076v2, January 2026): 46 models, 7 tasks, 1,858 configurations on H100 and B200 GPUs;
an answer in the task problem solving took 4,625 J on average, one in a text conversation 184 J. AI Energy Score
(Hugging Face; Sasha Luccioni, 11 February 2025; methodology at huggingface.github.io/AIEnergyScore; v2 on 4 December
2025): 166 models on 10 tasks at the start; GPU energy in Wh per 1,000 examples of a task on NVIDIA H100 GPUs; 1 to 5
stars within each task, from the range of GPU energies cut into five equal parts, worked out again at each update.

The power trace, the power samples of the desktop and the server, and the example day of carbon intensities are made
up, as the lesson says. The runs of the digit MLP were measured on the course's computer (4 threads): the median of three
timings each, times 4 W per thread.

Every value a learner's code gives back is shown through html.escape."""
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-measure-energy"
LANGS = ("en", "nl")

# An example: the power of a laptop during a two-minute training, one reading per second, in watts. Idle at first, then
# training with a short pause now and then, then idle again. Made up.
TRACE = [
    14, 14, 14, 14, 14, 14, 42, 41, 44, 42, 40, 43, 43, 42, 43, 41, 44, 40, 43, 42,
    41, 44, 42, 40, 43, 43, 42, 25, 25, 25, 43, 43, 42, 41, 44, 42, 40, 43, 43, 42,
    43, 41, 44, 40, 43, 42, 41, 44, 42, 40, 43, 25, 25, 25, 41, 44, 40, 43, 42, 41,
    44, 42, 40, 43, 43, 42, 43, 41, 44, 40, 43, 42, 41, 44, 25, 25, 25, 25, 42, 43,
    41, 44, 40, 43, 42, 41, 44, 42, 40, 43, 42, 42, 43, 41, 44, 40, 43, 42, 41, 25,
    25, 25, 19, 19, 19, 19, 19, 19, 19, 19, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15,
]
EVERY = 15                     # seconds between two power samples of CodeCarbon, by default
SAMPLES = TRACE[::EVERY]       # [14, 41, 43, 42, 44, 25, 42, 19]
COUNTER_BEFORE = 50000         # the made-up reading of an energy counter before the run, in joules

# The runs of the picture of energy_wh: power samples in watts, made up, and the seconds between them
SAMPLED = [
    {"key": "laptop", "watts": SAMPLES, "every": 15},
    {"key": "desktop", "watts": [80, 290, 305, 310, 300, 308, 302, 306, 298, 85], "every": 60},
    {"key": "server", "watts": [5600, 5800, 5750, 5850], "every": 900},
]

WATTS_PER_THREAD = 4           # CodeCarbon's TDP for a processor it does not know
THREADS = 4                    # the course's computer
NL_2025 = {"mean": 262.2, "low": 57.1, "high": 534.2}   # g CO2 per kWh, the Netherlands in 2025 (Electricity Maps)
WORLD = 475                    # g CO2 per kWh: CodeCarbon's world average, from the IEA
TDP_TIMES = 4.1                # ML.ENERGY: estimates from the TDP up to 4.1 times too high

# Exercise 2: a GPU of 300 W for three hours and a half, in an evening as the grid gets cleaner
EVENING_WH = [300, 300, 300, 150]
EVENING = [420, 380, 300, 260]
# An example day of carbon intensities, g CO2 per kWh for each hour from 0:00, made up; its mean is close to the 262 g
# of the Netherlands in 2025
DAY = [280, 270, 265, 260, 265, 280, 330, 340, 300, 230, 160, 120, 100, 95, 115, 160, 250, 340, 410, 430, 390, 360, 330, 310]
RUN_WH = 300                   # watt-hours in each hour of the run of the picture: a GPU of 300 W
RUN_HOURS = 4
STARTS = [0, 4, 8, 12, 16, 20]

# Exercise 3: runs of the digit MLP on the course's computer (median of three timings), the joules at 16 W
RUNS = [
    {"key": "mlp16", "hidden": 16, "epochs": 10, "seconds": 0.75, "accuracy": 0.902},
    {"key": "mlp64", "hidden": 64, "epochs": 10, "seconds": 0.74, "accuracy": 0.929},
    {"key": "mlp256", "hidden": 256, "epochs": 30, "seconds": 3.12, "accuracy": 0.937},
    {"key": "mlp1024", "hidden": 1024, "epochs": 30, "seconds": 4.91, "accuracy": 0.939},
]
JOULES = {r["key"]: round(WATTS_PER_THREAD * THREADS * r["seconds"], 1) for r in RUNS}
ACCURACY = {r["key"]: r["accuracy"] for r in RUNS}

DEMO_VALUES = [1, 2, 5, 10, 15, 20, 30, 60]
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together


def energy_wh(watts, every):
    joules = 0
    for w in watts:
        joules = joules + w * every
    return joules / 3600


def grams_co2(wh, intensity):
    grams = 0
    for i in range(len(wh)):
        grams = grams + wh[i] / 1000 * intensity[i]
    return grams


def per_point(joules, accuracy):
    result = {}
    for name in joules:
        result[name] = joules[name] / (100 * accuracy[name])
    return result


def demo_wh(every: int) -> float:
    """The demo's count: the power of TRACE read every `every` seconds, each sample held until the next one."""
    return energy_wh(TRACE[::every], every)


def facts() -> dict:
    """The numbers the lesson's texts use, worked out here."""
    true_j = sum(TRACE)
    worked_j = WATTS_PER_THREAD * THREADS * RUNS[1]["seconds"]
    starts = {s: grams_co2([RUN_WH] * RUN_HOURS, DAY[s:s + RUN_HOURS]) for s in STARTS}
    points = per_point(JOULES, ACCURACY)
    return {
        "true_j": true_j, "true_wh": true_j / 3600, "samples_wh": energy_wh(SAMPLES, EVERY),
        "sampled": {r["key"]: energy_wh(r["watts"], r["every"]) for r in SAMPLED},
        "demo": {v: demo_wh(v) for v in DEMO_VALUES},
        "off": {v: (demo_wh(v) - true_j / 3600) / (true_j / 3600) for v in DEMO_VALUES},
        "worked_j": worked_j, "worked_wh": worked_j / 3600, "worked_point": worked_j / (100 * RUNS[1]["accuracy"]),
        "worked_grams": worked_j / 3600 / 1000 * NL_2025["mean"], "kettle_s": worked_j / 2000,
        "evening": grams_co2(EVENING_WH, EVENING), "starts": starts, "day_mean": sum(DAY) / len(DAY),
        "points": points, "point_ratio": points["mlp1024"] / points["mlp64"],
        "server_kettle_h": energy_wh(SAMPLED[2]["watts"], SAMPLED[2]["every"]) / 2000,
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


def _dot(x: float, y: float, r: float, style: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="{style}"/>'


def _polyline(points: list, style: str) -> str:
    return f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in points)}" style="{style}"/>'


def _wh(v: float, lang: str) -> str:
    """Watt-hours for a picture: 0.0033, 1.125, 43.1, 5,750."""
    if abs(v) >= 100:
        return whole(v, lang)
    if abs(v) >= 10:
        return number(v, lang, 1)
    if abs(v) >= 0.01 or v == 0:
        return number(v, lang, 3)
    return _local(f"{v:.2g}", lang)


def _few(x: float, lang: str) -> str:
    """A number for a bar: 369, 43.1, 0.127, 0.0042."""
    if abs(x) >= 1e15:
        return f"{x:.3g}"
    if abs(x) >= 100:
        return whole(x, lang)
    if abs(x) >= 10:
        return number(x, lang, 1)
    if abs(x) >= 0.01 or x == 0:
        return number(x, lang, 3)
    return _local(f"{x:.2g}", lang)


# ======== the power chart of the idea and the demo =============================================================================

_CX0, _CX1, _CTOP, _CBOTTOM, _CMAX = 40, 318, 50, 160, 50


def _cx(t: float) -> float:
    return _CX0 + t / len(TRACE) * (_CX1 - _CX0)


def _cy(w: float) -> float:
    return _CBOTTOM - w / _CMAX * (_CBOTTOM - _CTOP)


def _axes(lang: str, w: dict) -> list:
    """The grid, the ticks and the units of the power chart."""
    parts = []
    for watts in (0, 20, 40):
        parts.append(_line(_CX0, _cy(watts), _CX1, _cy(watts), "var(--ea-line)"))
        parts.append(_t(_CX0 - 5, _cy(watts) + 3.5, str(watts), 9, 400, "var(--ea-ink-3)", "end"))
    for sec in (0, 30, 60, 90, 120):
        parts.append(_t(_cx(sec), _CBOTTOM + 12, str(sec), 9, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(_CX1, _CBOTTOM + 25, w["time"], 9, 400, "var(--ea-ink-3)", "end"))
    parts.append(_t(_CX0 - 5, _CTOP - 8, w["power"], 9, 400, "var(--ea-ink-3)", "end"))
    return parts


def _trace_line(width: float = 1.2, stroke: str = "var(--ea-ink)") -> str:
    """The power each second, as steps: each reading holds for one second."""
    points = []
    for t, watts in enumerate(TRACE):
        points += [(_cx(t), _cy(watts)), (_cx(t + 1), _cy(watts))]
    return _polyline(points, f"fill:none;stroke:{stroke};stroke-width:{width};stroke-linejoin:round")


IDEA_TEXT = {
    "en": {"time": "seconds", "power": "watts",
           "area": "energy = the area under the line", "area2": "{j} J = {wh} Wh",
           "dots": "a sample every 15 s", "before": "counter before:", "after": "counter after:",
           "alt": "A line of the power of a laptop during a two-minute training, second by second: 14 W idle, about "
                  "42 W while it trains with three short pauses, and 15 to 19 W at the end. The area under the line "
                  "is shaded: the energy, 4,208 joules or 1.17 Wh. Dots mark a sample every 15 seconds, and an energy "
                  "counter read before and after differs by the same 4,208 joules."},
    "nl": {"time": "seconden", "power": "watt",
           "area": "energie = de oppervlakte onder de lijn", "area2": "{j} J = {wh} Wh",
           "dots": "elke 15 s een meting", "before": "teller vooraf:", "after": "teller achteraf:",
           "alt": "Een lijn van het vermogen van een laptop tijdens een training van twee minuten, seconde voor "
                  "seconde: 14 W zonder werk, ongeveer 42 W tijdens de training met drie korte pauzes, en 15 tot 19 W "
                  "aan het eind. De oppervlakte onder de lijn is gearceerd: de energie, 4.208 joule of 1,17 Wh. "
                  "Stippen tonen elke 15 seconden een meting, en een energieteller scheelt voor en na de run ook "
                  "4.208 joule."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = _axes(lang, w)
    area = [(_cx(0), _cy(0))]
    for t, watts in enumerate(TRACE):
        area += [(_cx(t), _cy(watts)), (_cx(t + 1), _cy(watts))]
    area.append((_cx(len(TRACE)), _cy(0)))
    parts.insert(0, f'<polygon points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in area)}" '
                    f'style="fill:var(--ea-line);opacity:0.7"/>')
    parts.append(_trace_line())
    for t in range(0, len(TRACE), EVERY):
        parts.append(_dot(_cx(t) + 1, _cy(TRACE[t]), 2.8, "fill:var(--ea-ink);stroke:var(--ea-page);stroke-width:1"))
    joules = sum(TRACE)
    parts.append(_t(_cx(60), _cy(18), w["area"], 9.5, 600, "var(--ea-ink)", "middle", halo=True))
    parts.append(_t(_cx(60), _cy(18) + 13, w["area2"].format(j=whole(joules, lang), wh=number(joules / 3600, lang, 2)),
                    9.5, 400, "var(--ea-ink-2)", "middle", halo=True))
    parts.append(_t(_cx(60), _CTOP - 8, w["dots"], 9, 400, "var(--ea-ink-2)", "middle"))
    parts.append(_t(6, 12, w["before"], 9, 600, "var(--ea-ink-2)"))
    parts.append(_t(6, 24, whole(COUNTER_BEFORE, lang) + " J", 9, 400, "var(--ea-ink-2)"))
    parts.append(_t(324, 12, w["after"], 9, 600, "var(--ea-ink-2)", "end"))
    parts.append(_t(324, 24, whole(COUNTER_BEFORE + joules, lang) + " J", 9, 400, "var(--ea-ink-2)", "end"))
    return _svg(_CBOTTOM + 30, w["alt"], parts)


# ======== the pictures of the learner's work ==================================================================================

YOURS_TEXT = {
    "en": {"energy": {
               "title": "Your watt-hours of three runs",
               "intro": "Three runs, each with its power samples as bars, made up. Your `energy_wh` gives the "
                        "watt-hours of each.",
               "labels": {"laptop": ("laptop, 2 minutes", "a sample every 15 s"),
                          "desktop": ("desktop with a GPU, 10 min", "a sample every 60 s"),
                          "server": ("server with 8 GPUs, 1 hour", "a sample every 15 min")},
               "unit": "Wh, yours",
               "none": "Your `energy_wh` stops with an error, takes too long, or does not give a number for each run, "
                       "so the picture waits.",
               "right": "The two minutes of the laptop take 1.13 Wh, the ten minutes of the desktop 43.1 Wh, and the "
                        "hour of the server 5,750 Wh: 5.75 kWh, as much as a kettle of 2,000 W uses in almost three "
                        "hours.",
               "off": "Your function gives `{got}` for `energy_wh({watts}, {every})`, and those samples give `{want}` "
                      "Wh.",
               "alt": "Three rows, a laptop, a desktop with a GPU and a server with 8 GPUs, each with small bars for its "
                      "power samples and its watt-hours on the right."},
           "grams": {
               "title": "Your grams of CO2 of one run at six times",
               "intro": "A GPU of 300 W runs for four hours on an example day, made up. The bars at the top are the "
                        "carbon intensity of each hour. Your `grams_co2` gives the grams of CO2 for each start.",
               "strip": "grams of CO2 per kWh, each hour", "row": "{a}:00 to {b}:00",
               "unit": "grams of CO2, yours",
               "none": "Your `grams_co2` stops with an error, takes too long, or does not give a number for each "
                       "start, so the picture waits.",
               "right": "Started at 12:00, when the sun gives much of the power, the run emits 141 grams of CO2; "
                        "started at 16:00, it emits 429 grams: three times as much, for the same energy.",
               "off": "Your function gives `{got}` for the start at {a}:00, and that run emits `{want}` grams.",
               "alt": "At the top, 24 thin bars for the carbon intensity of each hour of the example day, lowest around "
                      "noon; below, six rows, one per start time, each with a bar for the grams of CO2 of the same "
                      "four-hour run."},
           "point": {
               "title": "Your joules per point of four runs",
               "intro": "Four runs of the digit MLP on the course's computer, with the joules from their seconds at "
                        "16 W. Your `per_point` gives the joules per point of accuracy.",
               "row": "{h} hidden units, {e} epochs", "sub": "{acc}% right, {j} J",
               "unit": "joules per point, yours",
               "none": "Your `per_point` stops with an error, takes too long, or does not give back a dict, so the "
                       "picture waits.",
               "right": "The MLP with 64 hidden units costs no more than the one with 16, and reads 2.7 points more. "
                        "The one with 1,024 units and 30 epochs costs 6.6 times as much per point, for 1 point more "
                        "than 64 units.",
               "missing": "Your function gives no number for `\"{name}\"`.",
               "off": "Your function gives `{got}` for `\"{name}\"`, and that run costs `{want}` joules per point.",
               "alt": "Four rows, one per run of the digit MLP from 16 to 1,024 hidden units, each with a bar for the "
                      "joules per point of accuracy; the two biggest runs have the longest bars."}},
    "nl": {"energy": {
               "title": "Je wattuur van drie runs",
               "intro": "Drie runs, elk met de metingen van het vermogen als balken, verzonnen. Je `energy_wh` geeft "
                        "het aantal wattuur van elke run.",
               "labels": {"laptop": ("laptop, 2 minuten", "elke 15 s een meting"),
                          "desktop": ("pc met een GPU, 10 min", "elke 60 s een meting"),
                          "server": ("server met 8 GPU's, 1 uur", "elke 15 min een meting")},
               "unit": "Wh, van jou",
               "none": "Je `energy_wh` stopt met een fout, duurt te lang, of geeft niet voor elke run een getal, dus "
                       "wacht het plaatje.",
               "right": "De twee minuten van de laptop kosten 1,13 Wh, de tien minuten van de pc 43,1 Wh, en het uur "
                        "van de server 5.750 Wh: 5,75 kWh, zoveel als een waterkoker van 2.000 W in bijna drie uur "
                        "gebruikt.",
               "off": "Je functie geeft `{got}` voor `energy_wh({watts}, {every})`, en deze metingen geven `{want}` "
                      "Wh.",
               "alt": "Drie rijen, een laptop, een pc met een GPU en een server met 8 GPU's, elk met kleine balken voor "
                      "de metingen van het vermogen en rechts het aantal wattuur."},
           "grams": {
               "title": "Je gram CO2 van één run op zes tijden",
               "intro": "Een GPU van 300 W draait vier uur op een voorbeelddag, verzonnen. De balken bovenaan zijn de "
                        "carbon intensity van elk uur. Je `grams_co2` geeft het aantal gram CO2 voor elk begin.",
               "strip": "gram CO2 per kWh, elk uur", "row": "{a}:00 tot {b}:00",
               "unit": "gram CO2, van jou",
               "none": "Je `grams_co2` stopt met een fout, duurt te lang, of geeft niet voor elk begin een getal, dus "
                       "wacht het plaatje.",
               "right": "Met een begin om 12:00 (als de zon veel van de stroom levert) stoot de run 141 gram CO2 uit; "
                        "met een begin om 16:00 is het 429 gram: drie keer zoveel, voor dezelfde energie.",
               "off": "Je functie geeft `{got}` voor het begin om {a}:00, en deze run stoot `{want}` gram uit.",
               "alt": "Bovenaan 24 dunne balken voor de carbon intensity van elk uur van de voorbeelddag, het laagst "
                      "rond het middaguur; daaronder zes rijen, één per begintijd, elk met een balk voor het aantal "
                      "gram CO2 van dezelfde run van vier uur."},
           "point": {
               "title": "Je joule per punt van vier runs",
               "intro": "Vier runs van het cijfer-MLP op de computer van de course, met het aantal joule uit de "
                        "seconden bij 16 W. Je `per_point` geeft het aantal joule per punt accuracy.",
               "row": "{h} hidden units, {e} epochs", "sub": "{acc}% goed, {j} J",
               "unit": "joule per punt, van jou",
               "none": "Je `per_point` stopt met een fout, duurt te lang, of geeft geen dict terug, dus wacht het "
                       "plaatje.",
               "right": "Het MLP met 64 hidden units kost niet meer dan het MLP met 16, en leest 2,7 punten meer goed. "
                        "Het MLP met 1.024 units en 30 epochs kost 6,6 keer zoveel per punt, voor 1 punt meer dan 64 "
                        "units.",
               "missing": "Je functie geeft geen getal voor `\"{name}\"`.",
               "off": "Je functie geeft `{got}` voor `\"{name}\"`, en deze run kost `{want}` joule per punt.",
               "alt": "Vier rijen, één per run van het cijfer-MLP van 16 tot 1.024 hidden units, elk met een balk voor "
                      "het aantal joule per punt accuracy; de twee grootste runs hebben de langste balken."}},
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


def energy_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["energy"]
    fn = _fn(seen)
    got = _call(lambda: [fn(list(r["watts"]), r["every"]) for r in SAMPLED]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts = [_t(250, 11, w["unit"], 9, 600, "var(--ea-ink-3)")]
    said = w["right"]
    for k, r in enumerate(SAMPLED):
        y = 20 + k * 46
        main, sub = w["labels"][r["key"]]
        parts.append(_t(6, y + 13, main, 9.5, 400, "var(--ea-ink-2)"))
        parts.append(_t(6, y + 26, sub, 8.5, 400, "var(--ea-ink-3)"))
        top = max(r["watts"])
        n = len(r["watts"])
        x0, span = 150, 90
        step = span / n
        for j, watts in enumerate(r["watts"]):
            h = 26 * watts / top
            parts.append(_rect(x0 + j * step + 0.5, y + 30 - h, max(step - 1.5, 1.0), h, "fill:var(--ea-ink-3)", 1))
        parts.append(_line(x0, y + 30.5, x0 + span, y + 30.5, "var(--ea-line)"))
        want = energy_wh(r["watts"], r["every"])
        off = not _close(values[k], want)
        parts.append(_t(250, y + 22, _wh(values[k], lang), 10.5, 700,
                        "var(--ea-loss-text)" if off else "var(--ea-ink)"))
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(values[k]), watts=r["watts"], every=r["every"],
                                   want=_code_number(want))
    body = _note(w["intro"]) + _svg(20 + 3 * 46 - 6, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


def grams_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["grams"]
    fn = _fn(seen)
    got = _call(lambda: [fn([RUN_WH] * RUN_HOURS, DAY[s:s + RUN_HOURS]) for s in STARTS]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    # the example day: one thin bar per hour
    x0, hour_w, strip_bottom = 96, 9.2, 52
    parts = [_t(x0, 11, w["strip"], 9, 600, "var(--ea-ink-3)")]
    for h, g in enumerate(DAY):
        height = 30 * g / 450
        parts.append(_rect(x0 + h * hour_w + 0.5, strip_bottom - height, hour_w - 1.5, height, "fill:var(--ea-ink-3)", 1))
    for h in (0, 6, 12, 18, 24):
        parts.append(_t(x0 + h * hour_w, strip_bottom + 11, f"{h}:00", 8.5, 400, "var(--ea-ink-3)", "middle"))
    for h in (DAY.index(min(DAY)), DAY.index(max(DAY))):
        parts.append(_t(x0 + (h + 0.5) * hour_w, strip_bottom - 30 * DAY[h] / 450 - 3, whole(DAY[h], lang), 8, 400,
                        "var(--ea-ink-2)", "middle", halo=True))
    # the runs: one row per start
    top, row, bar0, scale = 84, 22, 96, 180 / 450
    parts.append(_t(bar0, top - 5, w["unit"], 9, 600, "var(--ea-ink-3)"))
    said = w["right"]
    for k, s in enumerate(STARTS):
        y = top + k * row
        parts.append(_t(6, y + 11, w["row"].format(a=s, b=s + RUN_HOURS), 9.5, 400, "var(--ea-ink-2)"))
        v = values[k]
        want = grams_co2([RUN_WH] * RUN_HOURS, DAY[s:s + RUN_HOURS])
        off = not _close(v, want)
        width = max(min(v, 560) * scale, 1.5) if v > 0 else 1.5
        parts.append(_rect(bar0, y + 3, width, 11, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        _value_label(parts, bar0 + width, y + 12, _few(v, lang), off)
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(v), a=s, want=_code_number(want))
    body = (_note(w["intro"]) + _svg(top + len(STARTS) * row + 2, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


def point_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["point"]
    fn = _fn(seen)
    got = _call(lambda: fn(dict(JOULES), dict(ACCURACY))) if fn else _STOPPED
    if not isinstance(got, dict):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = per_point(JOULES, ACCURACY)
    x0, scale, top, row = 150, 150 / 1.0, 22, 34
    parts = [_t(x0, 11, w["unit"], 9, 600, "var(--ea-ink-3)")]
    said = w["right"]
    for k, r in enumerate(RUNS):
        y = top + k * row
        name = r["key"]
        parts.append(_t(6, y + 10, w["row"].format(h=whole(r["hidden"], lang), e=r["epochs"]), 9.5, 400, "var(--ea-ink-2)"))
        parts.append(_t(6, y + 22, w["sub"].format(acc=number(100 * r["accuracy"], lang, 1), j=number(JOULES[name], lang, 1)),
                        8.5, 400, "var(--ea-ink-3)"))
        mine = _real(got.get(name)) if name in got else None
        if mine is None:
            parts.append(_t(x0 + 4, y + 16, "?", 9.5, 600, "var(--ea-loss-text)"))
            if said == w["right"]:
                said = (w["missing"].format(name=name) if name not in got
                        else w["off"].format(got=_code_number(got[name]), name=name, want=_code_number(want[name])))
            continue
        off = not _close(mine, want[name])
        width = max(min(mine, 1.0) * scale, 1.5) if mine > 0 else 1.5
        parts.append(_rect(x0, y + 6, width, 12, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        _value_label(parts, x0 + width, y + 15.5, _few(mine, lang), off)
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(mine), name=name, want=_code_number(want[name]))
    parts.append(_line(x0, 16, x0, top + len(RUNS) * row - 8, "var(--ea-line)"))
    body = (_note(w["intro"]) + _svg(top + len(RUNS) * row - 4, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: the same run, sampled more or less often ===================================================================

DEMO_TEXT = {
    "en": {"time": "seconds", "power": "watts",
           "counted": "counted: {est} Wh", "whole": "whole line: {true} Wh",
           "said": "Every {v} seconds: {n} samples, {est} Wh, {pct}% {dir} than the {true} Wh of the whole line.",
           "said_one": "Every second: 120 samples, {est} Wh: the whole line itself.",
           "said_close": "Every {v} seconds: {n} samples, {est} Wh: within half a percent of the whole line.",
           "less": "less", "more": "more",
           "alt": "A line of the power of a laptop for two minutes, second by second, from 14 W idle to about 42 W in "
                  "training with three short pauses, and blocks for the samples of the chosen interval, each held "
                  "until the next sample."},
    "nl": {"time": "seconden", "power": "watt",
           "counted": "geteld: {est} Wh", "whole": "hele lijn: {true} Wh",
           "said": "Elke {v} seconden: {n} metingen, {est} Wh, {pct}% {dir} dan de {true} Wh van de hele lijn.",
           "said_one": "Elke seconde: 120 metingen, {est} Wh: de hele lijn zelf.",
           "said_close": "Elke {v} seconden: {n} metingen, {est} Wh: minder dan een half procent naast de hele lijn.",
           "less": "minder", "more": "meer",
           "alt": "Een lijn van het vermogen van een laptop gedurende twee minuten, seconde voor seconde, van 14 W "
                  "zonder werk tot ongeveer 42 W tijdens de training met drie korte pauzes, en blokken voor de "
                  "metingen van de gekozen tussentijd, elk tot de volgende meting."},
}


def frame(v: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    every = min(DEMO_VALUES, key=lambda d: abs(d - float(v)))
    samples = TRACE[::every]
    est = energy_wh(samples, every)
    true = sum(TRACE) / 3600
    parts = _axes(lang, w)
    blocks = []
    for j, watts in enumerate(samples):
        t = j * every
        blocks.append(_rect(_cx(t), _cy(watts), _cx(t + every) - _cx(t), _cy(0) - _cy(watts),
                            "fill:var(--ea-line);opacity:0.8", 0))
    edge = []
    for j, watts in enumerate(samples):
        t = j * every
        edge += [(_cx(t), _cy(watts)), (_cx(t + every), _cy(watts))]
    parts = blocks + parts
    parts.append(_polyline(edge, "fill:none;stroke:var(--ea-ink-2);stroke-width:1.6;stroke-linejoin:round"))
    parts.append(_trace_line(1, "var(--ea-ink-3)"))
    if len(samples) <= 30:
        for j, watts in enumerate(samples):
            parts.append(_dot(_cx(j * every) + 1, _cy(watts), 2.6, "fill:var(--ea-ink);stroke:var(--ea-page);stroke-width:1"))
    parts.append(_t(6, 12, w["counted"].format(est=_wh(est, lang)), 10, 700, "var(--ea-ink)"))
    parts.append(_t(324, 12, w["whole"].format(true=_wh(true, lang)), 10, 400, "var(--ea-ink-2)", "end"))
    off = (est - true) / true
    if every == 1:
        said = w["said_one"].format(est=_wh(est, lang))
    elif abs(off) < 0.005:
        said = w["said_close"].format(v=every, n=len(samples), est=_wh(est, lang), true=_wh(true, lang))
    else:
        said = w["said"].format(v=every, n=len(samples), est=_wh(est, lang), pct=number(100 * abs(off), lang, 1),
                                dir=w["less"] if off < 0 else w["more"], true=_wh(true, lang))
    return _svg(_CBOTTOM + 30, w["alt"], parts), said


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


class _NamedDict(dict):
    """A dict that a check message calls by its name in the lesson, such as JOULES. The learner's code gets a plain
    copy."""

    def __init__(self, items, name):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(dict(self), memo)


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


_SAMPLES = _NamedList(SAMPLES, "SAMPLES")
_JOULES = _NamedDict(JOULES, "JOULES")
_ACCURACY = _NamedDict(ACCURACY, "ACCURACY")


def _short(r: float) -> str:
    """A number for a dict in a message: 0.127, 1, 0.837."""
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r))
    if 1000 <= abs(r) < 1e15:
        return f"{r:.0f}"
    if 1e-3 <= abs(r) < 1000:
        return f"{r:.4g}"
    return f"{r:.3g}"


def _show_dict(v) -> str:
    """A dict the way the check writes it: a few entries, rounded, and how many there are."""
    if not isinstance(v, dict):
        text_ = _code_number(v)
    else:
        items = []
        for key, value in list(v.items())[:4]:
            r = _real(value)
            items.append(f"{check._as_value(key)[:20]}: " + (_short(r) if r is not None else check._as_value(value)[:20]))
        rest = f", … {len(v)} in all" if len(v) > 4 else ""
        text_ = "{" + ", ".join(items) + rest + "}"
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_dict(a, b) -> bool:
    if not isinstance(a, dict) or not isinstance(b, dict) or set(a) != set(b):
        return False
    return all(_real(a[k]) is not None and _same_number(a[k], b[k]) for k in a)


def _e(line: str) -> str:
    return ("def energy_wh(watts, every):\n"
            "    joules = 0                      # the energy so far\n"
            "    for w in watts:                 # one sample each `every` seconds\n"
            f"        joules = {line}\n"
            "    return joules / 3600\n")


_E_START = _e("...")
_E = _e("joules + w * every")
_E_NO_EVERY = _e("joules + w")
_E_LAST = _e("w * every")
_E_DIVIDE = _e("joules + w / every")
_E_HOURS = _e("joules + w * every / 3600")


def _g(line: str) -> str:
    return ("def grams_co2(wh, intensity):\n"
            "    grams = 0                       # the CO2 so far\n"
            "    for i in range(len(wh)):        # hour i\n"
            f"        grams = {line}\n"
            "    return grams\n")


_G_START = _g("...")
_G = _g("grams + wh[i] / 1000 * intensity[i]")
_G_NO_THOUSAND = _g("grams + wh[i] * intensity[i]")
_G_LAST = _g("wh[i] / 1000 * intensity[i]")
_G_DIVIDE = _g("grams + wh[i] / 1000 / intensity[i]")


def _p(value: str) -> str:
    return ("def per_point(joules, accuracy):\n"
            "    result = {}                     # name: joules per point\n"
            "    for name in joules:\n"
            f"        result[name] = {value}\n"
            "    return result\n")


_P_START = _p("...")
_P = _p("joules[name] / (100 * accuracy[name])")
_P_NO_HUNDRED = _p("joules[name] / accuracy[name]")
_P_UPSIDE = _p("100 * accuracy[name] / joules[name]")
_P_BRACKETS = _p("joules[name] / 100 * accuracy[name]")

EXERCISES = {
    "energy": FunctionBox(
        name="energy",
        function="energy_wh",
        start=_E_START,
        solution=_E,
        show=_show_number,
        compare=_same_number,
        visible=[(_SAMPLES, 15)],
        hidden=[([80, 290, 305, 310, 300, 308, 302, 306, 298, 85], 60), ([5600, 5800, 5750, 5850], 900), ([], 15),
                ([10, 20], 3), ([100], 3600)],
        first=[_DOTS],
        picture=energy_picture,
        mistakes=[
            Mistake("no-every", wrong=_E_NO_EVERY,
                    en="`{call}` gives {got}, and it should give {want}: that is the total of the samples divided by 3,600, as if each sample lasted one second. For how many seconds does each sample count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het totaal van de metingen gedeeld door 3.600, alsof elke meting één seconde duurt. Hoeveel seconden telt elke meting mee?"),
            Mistake("last-only", wrong=_E_LAST,
                    en="`{call}` gives {got}, and it should give {want}: that is only the last sample, as each round of the loop puts a new number in `joules`. How do you add the joules of a sample to the joules so far?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is alleen de laatste meting, want elke ronde van de loop zet een nieuw getal in `joules`. Hoe tel je het aantal joule van een meting op bij het aantal tot nu toe?"),
            Mistake("divide", wrong=_E_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: watts divided by seconds do not give energy. Joules are watts times what?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: watt gedeeld door seconden is geen energie. Joule is watt keer wat?"),
            Mistake("hours-twice", wrong=_E_HOURS,
                    en="`{call}` gives {got}, 3,600 times too little, and it should give {want}: the last line already divides by 3,600. Does your line add joules?",
                    nl="`{call}` geeft {got}, 3.600 keer te weinig, en het moet {want} zijn: de laatste regel deelt al door 3.600. Telt je regel joule op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `joules` grows by the joules of each sample.",
                      "nl": "Vervang de `...` zodat `joules` groeit met het aantal joule van elke meting."},
            "arguments": {"en": "The check calls `{call}`, with a list of power samples and the seconds between them, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(watts, every)`?",
                          "nl": "De check roept `{call}` aan, met een lijst van metingen van het vermogen en het aantal seconden ertussen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(watts, every)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `joules` grow in each round by `w` watts for `every` seconds?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `joules` in elke ronde met `w` watt gedurende `every` seconden?"},
            "almost": {"en": "Right for the laptop. But `{call}` gives {got}, and it should give {want}. Does your function use `watts` and `every`, and no fixed numbers?",
                       "nl": "Goed voor de laptop. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `watts` en `every`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return joules / 3600`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return joules / 3600`?"},
            "correct": {"en": "Right in all {n} cases. The two-minute training on the laptop takes about 1.13 Wh. In the picture: how much does the server with 8 GPUs use in an hour?",
                        "nl": "Goed in alle {n} gevallen. De training van twee minuten op de laptop kost ongeveer 1,13 Wh. In het plaatje: hoeveel gebruikt de server met 8 GPU's in een uur?"},
        },
    ),
    "grams": FunctionBox(
        name="grams",
        function="grams_co2",
        start=_G_START,
        solution=_G,
        show=_show_number,
        compare=_same_number,
        visible=[(EVENING_WH, EVENING)],
        hidden=[([1000], [475]), ([], []), ([100, 300], [500, 100]), ([300, 300, 300, 300], [100, 95, 115, 160]),
                ([2.5, 2.5], [57.1, 534.2])],
        first=[_DOTS],
        picture=grams_picture,
        mistakes=[
            Mistake("no-thousand", wrong=_G_NO_THOUSAND,
                    en="`{call}` gives {got}, 1,000 times too much, and it should give {want}: the carbon intensity is in grams per kilowatt-hour, and `wh[i]` is in watt-hours. How many watt-hours make one kilowatt-hour?",
                    nl="`{call}` geeft {got}, 1.000 keer te veel, en het moet {want} zijn: de carbon intensity is in gram per kilowattuur, en `wh[i]` is in wattuur. Hoeveel wattuur is één kilowattuur?"),
            Mistake("last-only", wrong=_G_LAST,
                    en="`{call}` gives {got}, and it should give {want}: that is only the last hour, as each round of the loop puts a new number in `grams`. How do you add the grams of an hour to the grams so far?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is alleen het laatste uur, want elke ronde van de loop zet een nieuw getal in `grams`. Hoe tel je het aantal gram van een uur op bij het aantal tot nu toe?"),
            Mistake("divide", wrong=_G_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: dividing by the carbon intensity makes a dirtier hour give fewer grams. Do you multiply or divide by the grams per kilowatt-hour?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: door te delen door de carbon intensity geeft een vuiler uur minder gram. Vermenigvuldig je met het aantal gram per kilowattuur, of deel je erdoor?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `grams` grows by the grams of CO2 of each hour.",
                      "nl": "Vervang de `...` zodat `grams` groeit met het aantal gram CO2 van elk uur."},
            "arguments": {"en": "The check calls `{call}`, with a list of watt-hours and a list of carbon intensities, one for each hour, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(wh, intensity)`?",
                          "nl": "De check roept `{call}` aan, met een lijst van wattuur en een lijst van carbon intensities, één voor elk uur, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(wh, intensity)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `grams` grow by the kilowatt-hours of hour `i` times `intensity[i]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `grams` met het aantal kilowattuur van uur `i` keer `intensity[i]`?"},
            "almost": {"en": "Right for the evening. But `{call}` gives {got}, and it should give {want}. Does your function use `wh` and `intensity`, and no fixed numbers other than 1,000?",
                       "nl": "Goed voor de avond. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `wh` en `intensity`, en geen vaste getallen behalve 1.000?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return grams`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return grams`?"},
            "correct": {"en": "Right in all {n} cases. The run in the evening emits 369 grams of CO2. In the picture: at which start does the same run emit the least?",
                        "nl": "Goed in alle {n} gevallen. De run in de avond stoot 369 gram CO2 uit. In het plaatje: bij welk begin stoot dezelfde run het minst uit?"},
        },
    ),
    "point": FunctionBox(
        name="point",
        function="per_point",
        start=_P_START,
        solution=_P,
        show=_show_dict,
        compare=_same_dict,
        visible=[(_JOULES, _ACCURACY)],
        hidden=[({"a": 93.0}, {"a": 0.93}), ({}, {}), ({"x": 50, "y": 10}, {"x": 0.5, "y": 1.0})],
        first=[_DOTS],
        picture=point_picture,
        mistakes=[
            Mistake("no-hundred", wrong=_P_NO_HUNDRED,
                    en="`{call}` gives {got}, 100 times too much, and it should give {want}: `accuracy[name]` is a fraction, such as 0.929, and 92.9% is 92.9 points. What do you multiply the accuracy by?",
                    nl="`{call}` geeft {got}, 100 keer te veel, en het moet {want} zijn: `accuracy[name]` is een deel van 1, zoals 0,929, en 92,9% is 92,9 punten. Waarmee vermenigvuldig je de accuracy?"),
            Mistake("upside-down", wrong=_P_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: your numbers are points per joule. Which goes on top for the joules per point?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je getallen zijn punten per joule. Wat komt bovenaan voor het aantal joule per punt?"),
            Mistake("brackets", wrong=_P_BRACKETS,
                    en="`{call}` gives {got}, and it should give {want}: without brackets, Python divides by 100 and then multiplies by the accuracy. How do you make Python divide by 100 times the accuracy?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zonder haakjes deelt Python door 100 en vermenigvuldigt Python daarna met de accuracy. Hoe laat je Python delen door 100 keer de accuracy?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `result[name]` gets the joules per point of accuracy of each run.",
                      "nl": "Vervang de `...` zodat `result[name]` het aantal joule per punt accuracy van elke run krijgt."},
            "arguments": {"en": "The check calls `{call}`, with a dict of joules and a dict of accuracies, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(joules, accuracy)`?",
                          "nl": "De check roept `{call}` aan, met een dict met het aantal joule per run en een dict met de accuracy per run, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(joules, accuracy)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `result[name]` get `joules[name]` divided by the points of accuracy of that run?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt `result[name]` het getal `joules[name]` gedeeld door het aantal punten accuracy van de run?"},
            "almost": {"en": "Right for the four runs of the digit MLP. But `{call}` gives {got}, and it should give {want}. Does your function use `joules` and `accuracy`, and no fixed names or numbers other than 100?",
                       "nl": "Goed voor de vier runs van het cijfer-MLP. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `joules` en `accuracy`, en geen vaste namen of getallen behalve 100?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return result`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return result`?"},
            "correct": {"en": "Right in all {n} cases. The MLP with 64 hidden units costs 0.127 joules per point. In the picture: how many times as much does the one with 1,024 units cost?",
                        "nl": "Goed in alle {n} gevallen. Het MLP met 64 hidden units kost 0,127 joule per punt. In het plaatje: hoeveel keer zoveel kost het MLP met 1.024 units?"},
        },
    ),
}

# The lesson is done when these are correct. "stars" is the choice question after the demo.
REQUIRED = ["energy", "grams", "point", "stars"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("energy", _E_START, "empty", None),
    ("energy", "", "empty", None),
    ("energy", _E, "correct", None),
    ("energy", _e("joules + every * w"), "correct", None),
    ("energy", "def energy_wh(watts, every):\n    return sum(watts) * every / 3600\n", "correct", None),
    ("energy", _E_NO_EVERY, "wrong", "no-every"),
    ("energy", _E_LAST, "wrong", "last-only"),
    ("energy", _E_DIVIDE, "wrong", "divide"),
    ("energy", _E_HOURS, "wrong", "hours-twice"),
    ("energy", "def energy_wh(watts, every):\n    return 1.125\n", "almost", None),
    ("energy", _e("joules + w * evry"), "error", None),
    ("energy", _e("joules + w * every + 1"), "wrong", None),
    ("energy", _E.replace("def energy_wh(watts, every):", "def energy_wh(watts):"), "error", "arguments"),
    ("energy", _E.replace("    return joules / 3600\n", ""), "wrong", "no-return"),
    ("energy", _E.replace("    return joules / 3600\n", "    print(joules / 3600)\n"), "wrong", "prints"),
    ("energy", _E.replace("    return joules / 3600\n", "    extra = ...\n    return joules / 3600\n"), "wrong", "dots-left"),
    ("energy", "x = 1\n", "wrong", "no-function"),
    ("grams", _G_START, "empty", None),
    ("grams", "", "empty", None),
    ("grams", _G, "correct", None),
    ("grams", _g("grams + intensity[i] * wh[i] / 1000"), "correct", None),
    ("grams", _g("grams + wh[i] * intensity[i] / 1000"), "correct", None),
    ("grams", _G_NO_THOUSAND, "wrong", "no-thousand"),
    ("grams", _G_LAST, "wrong", "last-only"),
    ("grams", _G_DIVIDE, "wrong", "divide"),
    ("grams", "def grams_co2(wh, intensity):\n    return 369.0\n", "almost", None),
    ("grams", _g("grams + wh[i] / 1000 * intensities[i]"), "error", None),
    ("grams", _g("grams + wh[i] / 1000 * intensity[i] + 1"), "wrong", None),
    ("grams", _G.replace("def grams_co2(wh, intensity):", "def grams_co2(wh):"), "error", "arguments"),
    ("grams", _G.replace("    return grams\n", ""), "wrong", "no-return"),
    ("grams", _G.replace("    return grams\n", "    print(grams)\n"), "wrong", "prints"),
    ("grams", _G.replace("    return grams\n", "    extra = ...\n    return grams\n"), "wrong", "dots-left"),
    ("grams", "x = 1\n", "wrong", "no-function"),
    ("point", _P_START, "empty", None),
    ("point", "", "empty", None),
    ("point", _P, "correct", None),
    ("point", _p("joules[name] / accuracy[name] / 100"), "correct", None),
    ("point", _p("joules[name] / (accuracy[name] * 100)"), "correct", None),
    ("point", _P_NO_HUNDRED, "wrong", "no-hundred"),
    ("point", _P_UPSIDE, "wrong", "upside-down"),
    ("point", _P_BRACKETS, "wrong", "brackets"),
    ("point", "def per_point(joules, accuracy):\n    return " + repr(per_point(JOULES, ACCURACY)) + "\n", "almost", None),
    ("point", _p("joule[name] / (100 * accuracy[name])"), "error", None),
    ("point", _p("joules[name] / (100 * accuracy[name]) + 1"), "wrong", None),
    ("point", _P.replace("def per_point(joules, accuracy):", "def per_point(joules):"), "error", "arguments"),
    ("point", _P.replace("    return result\n", ""), "wrong", "no-return"),
    ("point", _P.replace("    return result\n", "    print(result)\n"), "wrong", "prints"),
    ("point", _P.replace("    return result\n", "    extra = ...\n    return result\n"), "wrong", "dots-left"),
    ("point", "x = 1\n", "wrong", "no-function"),
]
