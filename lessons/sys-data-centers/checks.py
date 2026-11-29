# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-data-centers: the energy of a run's computers from its GPU hours, the PUE of a year
from monthly reports, and the site of a run with the least energy within a water limit; the pictures of the learner's
functions, and the demo in which the PUE of Llama 3.1 405B's run goes from 1.0 to 2.0.

The numbers: Llama 3.1 405B took 30.84 million GPU hours on H100-80GB GPUs at 700 W (TDP), 8B 1.46 million and 70B
7.0 million (Meta's model card, 2024); Llama 2 7B took 184,320 GPU hours on the A100 at 400 W (Touvron and others 2023,
table 2). A DGX H100 has 8 H100 GPUs and uses up to 10.2 kW (NVIDIA's DGX H100 user guide). GPT-3's training took
1,287 MWh (Patterson and others 2021); Li and others (2023, Making AI Less "Thirsty", arXiv 2304.03271, table 1) take
the U.S. average on-site WUE as 0.55 L/kWh and PUE as 1.17, which gives 708,000 liters on the site and 5.4 million
liters with the water of the power plants. PUE: the Uptime Institute's survey of 2025 found an average of 1.54;
Google's data centers averaged 1.09 in 2025 (Google, Operating sustainably); Microsoft's 1.17 in its fiscal year 2025,
July 2024 to June 2025, with a WUE of 0.27 L/kWh, 0.30 in fiscal 2024 and 0.49 in 2021 (Microsoft, datacenter
efficiency; Microsoft Cloud blog, 9 December 2024). The Green Grid introduced WUE in 2011. Data centers worldwide used
about 415 TWh in 2024, about 1.5% of the world's electricity, and about 945 TWh in 2030 in the IEA's base case (IEA,
Energy and AI, 2025). The data center of the year and the four sites are made up.

Every value a learner's code gives back is shown through html.escape."""
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-data-centers"
LANGS = ("en", "nl")

H100_WATTS = 700              # the most an H100 is made to use, as Meta counts it
A100_WATTS = 400
DGX_KW, DGX_GPUS = 10.2, 8    # a DGX H100 uses up to 10.2 kW with its 8 GPUs
GPT3_KWH = 1287000            # GPT-3's training, at the computers
US_PUE, US_WUE = 1.17, 0.55   # the average U.S. data center, as Li and others (2023) take it
GOOGLE_PUE = 1.09             # Google's data centers, 2025
MICROSOFT_PUE = 1.17          # Microsoft's data centers, July 2024 to June 2025
SURVEY_PUE = 1.54             # the average of the Uptime Institute's survey, 2025
LLAMA_405B_HOURS = 30840000

RUNS = [   # the runs of the picture of it_kwh: GPU hours and watts per GPU, from Meta's papers and model card
    {"key": "l2-7b", "hours": 184320, "watts": A100_WATTS},
    {"key": "l31-8b", "hours": 1460000, "watts": H100_WATTS},
    {"key": "l31-70b", "hours": 7000000, "watts": H100_WATTS},
    {"key": "l31-405b", "hours": LLAMA_405B_HOURS, "watts": H100_WATTS},
]

YEAR_PUES = [2.00, 1.80, 1.60, 1.50, 1.40, 1.35, 1.30, 1.28, 1.26, 1.24, 1.22, 1.20]
YEAR = [   # a made-up data center that opens in January and fills up over the year
    {"it": 100000 * (k + 1), "pue": p} for k, p in enumerate(YEAR_PUES)
]

SITES = [   # four made-up sites for one run, each with its own cooling
    {"name": "A", "pue": 1.10, "wue": 1.8},    # cooling towers: water evaporates
    {"name": "B", "pue": 1.35, "wue": 0.0},    # chillers, like a fridge
    {"name": "C", "pue": 1.15, "wue": 0.2},    # outside air, with a little water on hot days
    {"name": "D", "pue": 1.20, "wue": 0.0},    # a closed loop of liquid
]
LIMIT = 500000   # the liters of water the site may use for the run

DEMO_KWH = LLAMA_405B_HOURS * H100_WATTS / 1000   # Llama 3.1 405B's run at its GPUs: 21,588,000 kWh
DEMO_VALUES = [round(1 + k / 20, 2) for k in range(21)]   # PUE 1.0 to 2.0
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together


def it_kwh(gpu_hours, watts):
    return gpu_hours * watts / 1000


def yearly_pue(months):
    grid = 0
    it = 0
    for month in months:
        it = it + month["it"]
        grid = grid + month["it"] * month["pue"]
    return grid / it


def pick_site(kwh, sites, max_liters):
    best = None
    best_grid = 0
    for site in sites:
        grid = kwh * site["pue"]
        water = kwh * site["wue"]
        if water <= max_liters and (best is None or grid < best_grid):
            best = site["name"]
            best_grid = grid
    return best


def mean_pue(months) -> float:
    """The plain mean of the monthly PUEs: the mistake the year's PUE is not."""
    return sum(m["pue"] for m in months) / len(months)


def facts() -> dict:
    """The numbers the lesson's texts use, worked out here."""
    year_it = sum(m["it"] for m in YEAR)
    year_grid = sum(m["it"] * m["pue"] for m in YEAR)
    return {
        "gpt3_grid": round(GPT3_KWH * US_PUE), "gpt3_over": round(GPT3_KWH * US_PUE - GPT3_KWH),
        "gpt3_water": round(GPT3_KWH * US_WUE),
        "llama_kwh": it_kwh(LLAMA_405B_HOURS, H100_WATTS), "l2_kwh": it_kwh(184320, A100_WATTS),
        "dgx_per_gpu": DGX_KW * 1000 / DGX_GPUS,
        "year": year_grid / year_it, "year_mean": mean_pue(YEAR), "year_it": year_it, "year_grid": year_grid,
        "site": pick_site(GPT3_KWH, SITES, LIMIT), "site_dry": pick_site(GPT3_KWH, SITES, 0),
        "site_free": pick_site(GPT3_KWH, SITES, 10 ** 9),
        "google_over": 1 - (GOOGLE_PUE - 1) / (SURVEY_PUE - 1),
    }


# ======== numbers and drawing =================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_IT_FILL = "fill:var(--ea-line);stroke:var(--ea-ink-3);stroke-width:0.8"        # energy in the computers
_OVER_FILL = "fill:var(--ea-loss);fill-opacity:0.35;stroke:var(--ea-loss);stroke-width:0.8"   # beside the computers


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


# ======== the picture of the idea: where the power of a data center goes ======================================================

IDEA_TEXT = {
    "en": {"grid": "grid", "power": ["power", "equipment"], "servers": "servers", "cooling": "cooling",
           "heat": "heat", "out": "heat and water vapor out",
           "pue": "PUE = kWh from the grid ÷ kWh in the servers", "wue": "WUE = liters of water ÷ kWh in the servers",
           "legend": "purple: energy beside the servers",
           "alt": "Power flows from the grid through the power equipment to the servers. The servers turn it into "
                  "heat, which the cooling carries outside, with water vapor; the cooling and the power equipment use "
                  "energy too, drawn in purple. Below: PUE is the kWh from the grid divided by the kWh in the servers, "
                  "WUE the liters of water divided by the kWh in the servers."},
    "nl": {"grid": "stroomnet", "power": ["stroom-", "apparatuur"], "servers": "servers", "cooling": "koeling",
           "heat": "warmte", "out": "warmte en waterdamp naar buiten",
           "pue": "PUE = kWh uit het net ÷ kWh in de servers", "wue": "WUE = liter water ÷ kWh in de servers",
           "legend": "paars: energie naast de servers",
           "alt": "Stroom gaat van het stroomnet via de stroomapparatuur naar de servers. De servers maken er warmte "
                  "van, en de koeling brengt de warmte naar buiten, met waterdamp; de koeling en de stroomapparatuur "
                  "gebruiken ook energie, in het paars. Onder: PUE is de kWh uit het net gedeeld door de kWh in de "
                  "servers, WUE het aantal liter water gedeeld door de kWh in de servers."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    box = "fill:var(--ea-page);stroke:var(--ea-ink-3);stroke-width:1"
    parts = [
        _rect(0, 22, 64, 32, box, 3), _t(32, 42, w["grid"], 11, 600, "var(--ea-ink)", "middle"),
        _rect(92, 16, 92, 44, box, 3),
        _t(138, 35, w["power"][0], 11, 600, "var(--ea-ink)", "middle"),
        _t(138, 49, w["power"][1], 11, 600, "var(--ea-ink)", "middle"),
        _rect(214, 22, 112, 32, "fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:2", 3),
        _t(270, 42, w["servers"], 11, 600, "var(--ea-ink)", "middle"),
        _rect(214, 104, 112, 32, "fill:var(--ea-page);stroke:var(--ea-loss);stroke-width:1.6", 3),
        _t(270, 124, w["cooling"], 11, 600, "var(--ea-ink)", "middle"),
        _arrow([(64, 38), (92, 38)]),
        _arrow([(184, 38), (214, 38)]),
        _arrow([(138, 60), (138, 120), (214, 120)], "var(--ea-loss)"),
        _arrow([(270, 54), (270, 104)], "var(--ea-ink-3)"),
        _t(276, 83, w["heat"], 10, 400, "var(--ea-ink-2)"),
        _arrow([(270, 136), (270, 160)], "var(--ea-ink-3)"),
        _t(326, 174, w["out"], 10, 400, "var(--ea-ink-2)", "end"),
        _t(0, 204, w["pue"], 10.5, 600),
        _t(0, 222, w["wue"], 10.5, 600),
        _rect(0, 236, 10, 10, _OVER_FILL, 1.5),
        _t(16, 245, w["legend"], 10, 400, "var(--ea-ink-2)"),
    ]
    return _svg(254, w["alt"], parts)


# ======== the pictures of the learner's work ==================================================================================

YOURS_TEXT = {
    "en": {"energy": {
               "title": "Your energy of four runs",
               "intro": "Four of Meta's runs, with the kWh your `it_kwh` gives for their GPUs, "
                        "on a log scale.",
               "labels": {"l2-7b": "Llama 2 7B: 184,320 h on A100, 400 W",
                          "l31-8b": "Llama 3.1 8B: 1,460,000 h on H100, 700 W",
                          "l31-70b": "Llama 3.1 70B: 7,000,000 h on H100, 700 W",
                          "l31-405b": "Llama 3.1 405B: 30,840,000 h on H100, 700 W"},
               "unit": "kWh",
               "none": "Your `it_kwh` stops with an error, takes too long, or does not give a number above 0 for each "
                       "run, so the picture waits.",
               "right": "Llama 3.1 405B: 21,588,000 kWh at its GPUs, nearly 300 times Llama 2 7B. The rest of each "
                        "server, the cooling and the conversion of power come on top.",
               "off": "Your function gives `{got}` for `it_kwh({hours}, {watts})`, and that run used `{want}` kWh at its "
                      "GPUs.",
               "alt": "Four bars on a log scale with the kWh of four runs at their GPUs, from Llama 2 7B to Llama 3.1 "
                      "405B."},
           "year": {
               "title": "Your PUE of the year",
               "intro": "Each column is a month of the made-up data center: as wide as the energy of its computers, as "
                        "high as its PUE. Its area is then the energy the month takes from the grid; the purple part, "
                        "above 1, goes to cooling and conversion.",
               "yours": "yours: {v}", "mean": "mean of the months: {v}", "right": "the year: {v}",
               "months": "month", "none": "Your `yearly_pue` stops with an error, takes too long, or does not give a "
                                          "number above 0, so the picture waits.",
               "said_right": "The year's PUE is 1.313: the wide months of the full building count for more than the "
                             "narrow first months. The mean of the twelve PUEs, 1.429, counts January as much as "
                             "December, with a twelfth of its energy.",
               "said_mean": "Your function gives the mean of the twelve PUEs, `{got}`, which counts January, with "
                            "100,000 kWh, as much as December, with 1,200,000. The year's PUE is `{want}`.",
               "said_off": "Your function gives `{got}`, and the year's PUE is `{want}`: 10,240,000 kWh from the grid "
                           "for 7,800,000 kWh in the computers.",
               "alt": "Twelve columns, one per month, each as wide as the energy of the computers and as high as the "
                      "month's PUE, from 2.0 in a narrow January to 1.2 in a wide December; lines mark the learner's "
                      "PUE of the year and the mean of the twelve PUEs."},
           "site": {
               "title": "Your site for GPT-3",
               "intro": "The four made-up sites for the 1,287,000 kWh of GPT-3, with the kWh from the grid and the "
                        "liters of water each one takes. The dashed line is the limit of 500,000 liters; a water bar in "
                        "purple goes past it. A thick border marks the site your `pick_site` chooses.",
               "names": {"A": "cooling towers", "B": "chillers", "C": "outside air", "D": "closed loop"},
               "grid": "grid", "water": "water", "limit": "limit", "yours": "your pick", "best": "best",
               "none": "Your `pick_site` stops with an error or takes too long, so the picture waits.",
               "nothing": "Your function chooses no site for the limit of 500,000 liters, and site C fits.",
               "dry": "With `max_liters` at 0, your function chooses {got}; site D fits best.",
               "dry_right": "With `max_liters` at 0, your function chooses D: the best site without water.",
               "said_right": "Site C takes 1,480,050 kWh from the grid and 257,400 liters. A takes the least energy, "
                             "but 2,316,600 liters, far past the limit.",
               "said_off": "Your function chooses {got}, and site C fits the limit with the least energy from the grid.",
               "alt": "Four rows, sites A to D, each with a bar for the kWh from the grid and one for the liters of "
                      "water; a dashed line marks the water limit, and a thick border the learner's pick."}},
    "nl": {"energy": {
               "title": "Je energie van vier runs",
               "intro": "Vier runs van Meta, met de kWh die je `it_kwh` geeft voor de "
                        "GPU's, op een logaritmische schaal.",
               "labels": {"l2-7b": "Llama 2 7B: 184.320 uur op A100, 400 W",
                          "l31-8b": "Llama 3.1 8B: 1.460.000 uur op H100, 700 W",
                          "l31-70b": "Llama 3.1 70B: 7.000.000 uur op H100, 700 W",
                          "l31-405b": "Llama 3.1 405B: 30.840.000 uur op H100, 700 W"},
               "unit": "kWh",
               "none": "Je `it_kwh` stopt met een fout, duurt te lang, of geeft niet voor elke run een getal boven 0, "
                       "dus wacht het plaatje.",
               "right": "Llama 3.1 405B: 21.588.000 kWh in de GPU's, bijna 300 keer Llama 2 7B. De rest van elke "
                        "server, de koeling en de omzetting van stroom komen erbij.",
               "off": "Je functie geeft `{got}` voor `it_kwh({hours}, {watts})`, en deze run gebruikte `{want}` kWh in "
                      "de GPU's.",
               "alt": "Vier balken op een logaritmische schaal met de kWh van vier runs in de GPU's, van Llama 2 7B tot "
                      "Llama 3.1 405B."},
           "year": {
               "title": "Je PUE van het jaar",
               "intro": "Elke kolom is een maand van het verzonnen datacenter: zo breed als de energie van de computers, "
                        "zo hoog als de PUE. De oppervlakte is dan de energie die de maand uit het net haalt; het paarse "
                        "deel, boven 1, gaat naar koeling en omzetting.",
               "yours": "jouw PUE: {v}", "mean": "gemiddelde van de maanden: {v}", "right": "het jaar: {v}",
               "months": "maand", "none": "Je `yearly_pue` stopt met een fout, duurt te lang, of geeft geen getal "
                                          "boven 0, dus wacht het plaatje.",
               "said_right": "De PUE van het jaar is 1,313: de brede maanden van het volle gebouw tellen zwaarder dan de "
                             "smalle eerste maanden. Het gemiddelde van de twaalf PUE's, 1,429, telt januari even zwaar "
                             "als december, met een twaalfde van de energie.",
               "said_mean": "Je functie geeft het gemiddelde van de twaalf PUE's, `{got}`, en dat telt januari, met "
                            "100.000 kWh, even zwaar als december, met 1.200.000. De PUE van het jaar is `{want}`.",
               "said_off": "Je functie geeft `{got}`, en de PUE van het jaar is `{want}`: 10.240.000 kWh uit het net "
                           "voor 7.800.000 kWh in de computers.",
               "alt": "Twaalf kolommen, één per maand, elk zo breed als de energie van de computers en zo hoog als de "
                      "PUE van de maand, van 2,0 in een smalle januari tot 1,2 in een brede december; lijnen markeren de "
                      "PUE van het jaar van de leerling en het gemiddelde van de twaalf PUE's."},
           "site": {
               "title": "Je locatie voor GPT-3",
               "intro": "De vier verzonnen locaties voor de 1.287.000 kWh van GPT-3, met de kWh uit het net en het aantal "
                        "liter water van elke locatie. De onderbroken lijn is de grens van 500.000 liter; een waterbalk in "
                        "het paars gaat erover. Een dikke rand markeert de locatie die je `pick_site` kiest.",
               "names": {"A": "koeltorens", "B": "koelmachines", "C": "buitenlucht", "D": "gesloten circuit"},
               "grid": "net", "water": "water", "limit": "grens", "yours": "jouw keuze", "best": "beste",
               "none": "Je `pick_site` stopt met een fout of duurt te lang, dus wacht het plaatje.",
               "nothing": "Je functie kiest geen locatie bij de grens van 500.000 liter, en locatie C past.",
               "dry": "Met `max_liters` op 0 kiest je functie {got}; locatie D past het best.",
               "dry_right": "Met `max_liters` op 0 kiest je functie D: de beste locatie zonder water.",
               "said_right": "Locatie C haalt 1.480.050 kWh uit het net en gebruikt 257.400 liter. A haalt de minste "
                             "energie uit het net, maar gebruikt 2.316.600 liter, ver over de grens.",
               "said_off": "Je functie kiest {got}, en locatie C past binnen de grens met de minste energie uit het net.",
               "alt": "Vier rijen, locaties A tot D, elk met een balk voor de kWh uit het net en een voor het aantal "
                      "liter water; een onderbroken lijn markeert de grens voor water, en een dikke rand de keuze van "
                      "de leerling."}},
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


def energy_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["energy"]
    fn = _fn(seen)
    got = _call(lambda: [fn(r["hours"], r["watts"]) for r in RUNS]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None or v <= 0 for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1 = 22, 266

    def x(kwh: float) -> float:   # 10^4 to 10^8 kWh
        return x0 + (x1 - x0) * (min(max(math.log10(kwh), 3.6), 8.4) - 4) / 4

    parts = []
    for p in range(4, 9):
        parts.append(_line(x(10.0 ** p), 14, x(10.0 ** p), 158, "var(--ea-line)"))
        parts.append(_t(x(10.0 ** p), 172, whole(10 ** p, lang), 8.5, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(326, 186, w["unit"], 9.5, 400, "var(--ea-ink-2)", "end"))
    said = w["right"]
    for k, (r, v) in enumerate(zip(RUNS, values)):
        y = 24 + k * 36
        want = it_kwh(r["hours"], r["watts"])
        off = not math.isclose(v, want, rel_tol=1e-9)
        parts.append(_t(x0, y, w["labels"][r["key"]], 10, 400, "var(--ea-ink-2)"))
        parts.append(_rect(x0, y + 5, x(v) - x0, 12, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        shown = whole(v, lang) if v >= 10 else number(v, lang, 2)
        if x(v) + 4 + 7 * len(shown) < 330:
            parts.append(_t(x(v) + 4, y + 15, shown, 10, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)"))
        else:   # inside the end of the bar
            parts.append(_t(x(v) - 4, y + 15, shown, 10, 600, "var(--ea-page)", "end"))
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(v), hours=r["hours"], watts=r["watts"], want=_code_number(want))
    body = _note(w["intro"]) + _svg(192, w["alt"], parts) + _note(said, _UI if said == w["right"] else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


def year_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["year"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(YEAR))) if fn else _STOPPED
    v = _real(got) if got is not _STOPPED else None
    if v is None or v <= 0:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want, mean = yearly_pue(YEAR), mean_pue(YEAR)
    right = math.isclose(v, want, rel_tol=1e-9)
    lines = [(v, w["yours"], "var(--ea-ink)", "", "var(--ea-ink)")]
    if not right:
        lines.append((want, w["right"], "var(--ea-ink-3)", "2 3", "var(--ea-ink-2)"))
    lines.append((mean, w["mean"], "var(--ea-loss)", "4 3", "var(--ea-loss-text)"))
    top = 13 * len(lines) + 20
    x0, x1, base = 30, 324, top + 160
    total = sum(m["it"] for m in YEAR)

    def y(pue: float) -> float:   # PUE 0 to 2.2
        return base - (base - top) * min(max(pue, 0.0), 2.2) / 2.2

    parts = []
    for p in (1.0, 1.5, 2.0):
        parts.append(_line(x0, y(p), x1, y(p), "var(--ea-line)"))
        parts.append(_t(x0 - 4, y(p) + 3.5, number(p, lang, 1), 9, 400, "var(--ea-ink-3)", "end"))
    left = x0
    for k, m in enumerate(YEAR):
        width = (x1 - x0) * m["it"] / total
        parts.append(_rect(left, y(1.0), width, base - y(1.0), _IT_FILL, 0))
        parts.append(_rect(left, y(m["pue"]), width, y(1.0) - y(m["pue"]), _OVER_FILL, 0))
        if width >= 14:
            parts.append(_t(left + width / 2, base + 12, str(k + 1), 8.5, 400, "var(--ea-ink-3)", "middle"))
        left += width
    parts.append(_t(x0, base + 26, w["months"], 9, 400, "var(--ea-ink-3)"))
    for k, (value, label, stroke, dash, ink) in reversed(list(enumerate(lines))):
        yy, ky = y(value), 16 + 13 * k
        parts.append(_line(x0, yy, x1, yy, stroke, 2 if not dash else 1.4, dash))
        parts.append(_line(x0, ky - 3.5, x0 + 22, ky - 3.5, stroke, 2 if not dash else 1.4, dash))
        parts.append(_t(x0 + 28, ky, label.format(v=number(value, lang, 3)), 9.5, 600, ink))
    if right:
        said, style = w["said_right"], _UI
    elif math.isclose(v, mean, rel_tol=1e-9):
        said, style = w["said_mean"].format(got=_code_number(v), want=_code_number(want)), _LOSS_UI
    else:
        said, style = w["said_off"].format(got=_code_number(v), want=_code_number(want)), _LOSS_UI
    body = _note(w["intro"]) + _svg(base + 32, w["alt"], parts) + _note(said, style)
    return yours.figure(w["title"], body, alt=w["title"])


def _name(v) -> str:
    """A site the learner's function chose, as the check writes it: "C", or None."""
    return "None" if v is None else check._as_value(v)[:40]


def site_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["site"]
    fn = _fn(seen)
    got = _call(lambda: (fn(GPT3_KWH, copy.deepcopy(SITES), LIMIT), fn(GPT3_KWH, copy.deepcopy(SITES), 0))) if fn \
        else _STOPPED
    if got is _STOPPED:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    mine, mine_dry = got
    best = pick_site(GPT3_KWH, SITES, LIMIT)
    most_grid = max(GPT3_KWH * s["pue"] for s in SITES)
    most_water = max(GPT3_KWH * s["wue"] for s in SITES)
    x0, bar = 104, 150
    parts = [_t(x0, 12, w["grid"], 9.5, 600, "var(--ea-ink-2)"), _t(x0 + 60, 12, w["water"], 9.5, 600, "var(--ea-ink-3)")]
    limit_x = x0 + bar * LIMIT / most_water
    for k, s in enumerate(SITES):
        y = 22 + k * 38
        grid, water = GPT3_KWH * s["pue"], GPT3_KWH * s["wue"]
        chosen = mine == s["name"]
        parts.append(_rect(0, y, 96, 30, "fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:2.5" if chosen
                           else "fill:var(--ea-page);stroke:var(--ea-line);stroke-width:1", 3))
        parts.append(_t(6, y + 13, s["name"], 11, 700))
        parts.append(_t(20, y + 13, w["names"][s["name"]], 9.5, 400, "var(--ea-ink-2)"))
        tag = w["yours"] if chosen else (w["best"] if s["name"] == best and mine != best else "")
        if tag:
            parts.append(_t(6, y + 26, tag, 9, 600, "var(--ea-ink)" if chosen else "var(--ea-ink-2)"))
        parts.append(_rect(x0, y + 3, bar * grid / most_grid, 9, "fill:var(--ea-ink-2)", 1))
        parts.append(_t(x0 + bar * grid / most_grid + 4, y + 11, whole(grid, lang), 9, 400, "var(--ea-ink-2)"))
        over = water > LIMIT
        parts.append(_rect(x0, y + 16, max(bar * water / most_water, 1.5), 9,
                           "fill:var(--ea-loss)" if over else "fill:var(--ea-ink-3)", 1))
        parts.append(_line(limit_x, y + 14, limit_x, y + 27, "var(--ea-ink)", 1.2, "2 2"))
        shown, at = whole(water, lang), x0 + max(bar * water / most_water, 1.5) + 4
        if at - 3 < limit_x < at + 5.2 * len(shown) + 3:   # the label would lie across the limit: right of it
            at = limit_x + 4
        parts.append(_t(at, y + 24, shown, 9, 400, "var(--ea-loss-text)" if over else "var(--ea-ink-3)", halo=True))
    parts.append(_t(limit_x, 22 + 4 * 38 + 6, w["limit"], 9, 400, "var(--ea-ink-2)", "middle"))
    if mine == best:
        said, style = w["said_right"], _UI
    elif mine is None:
        said, style = w["nothing"], _LOSS_UI
    else:
        said, style = w["said_off"].format(got=_name(mine)), _LOSS_UI
    dry = (w["dry_right"] if mine_dry == pick_site(GPT3_KWH, SITES, 0)
           else w["dry"].format(got=_name(mine_dry)))
    body = _note(w["intro"]) + _svg(22 + 4 * 38 + 12, w["alt"], parts) + _note(said, style) + _note(dry)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: the PUE of Llama 3.1 405B's run ===========================================================================

DEMO_TEXT = {
    "en": {"title": "PUE {v}", "it": "GPUs", "over": "cooling and conversion", "axis": "PUE",
           "google": "Google 2025", "microsoft": "Microsoft 2024–25", "survey": "survey average 2025",
           "said1": "PUE 1.0: every kWh from the grid reaches the GPUs, 21.6 million kWh. No data center gets there: "
                    "the heat of the GPUs has to be carried out, and that takes energy too.",
           "said": "PUE {v}: the run takes {grid} million kWh from the grid, and {over} million kWh of it go to cooling "
                   "and conversion: {share}% of all the energy.",
           "alt": "A bar with the energy of Llama 3.1 405B's run from the grid: a fixed part for the GPUs and a purple "
                  "part for cooling and conversion that grows with the PUE; below, a PUE scale from 1.0 to 2.0 with "
                  "Google, Microsoft and the survey average marked."},
    "nl": {"title": "PUE {v}", "it": "GPU's", "over": "koeling en omzetting", "axis": "PUE",
           "google": "Google 2025", "microsoft": "Microsoft 2024–25", "survey": "enquête 2025",
           "said1": "PUE 1,0: elke kWh uit het net komt bij de GPU's aan, 21,6 miljoen kWh. Geen datacenter komt zo ver: "
                    "de warmte van de GPU's moet naar buiten, en dat kost ook energie.",
           "said": "PUE {v}: de run haalt {grid} miljoen kWh uit het net, en {over} miljoen kWh daarvan gaat naar koeling "
                   "en omzetting: {share}% van alle energie.",
           "alt": "Een balk met de energie van de run van Llama 3.1 405B uit het net: een vast deel voor de GPU's en een "
                  "paars deel voor koeling en omzetting dat groeit met de PUE; daaronder een schaal van PUE 1,0 tot 2,0 "
                  "met Google, Microsoft en het gemiddelde van de enquête gemarkeerd."},
}


def frame(v: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    v = min(DEMO_VALUES, key=lambda d: abs(d - float(v)))
    x0, unit = 10, 150   # 1 PUE is 150 px

    def x(pue: float) -> float:
        return x0 + unit * pue

    parts = [_t(0, 14, w["title"].format(v=number(v, lang, 2)), 12.5, 600)]
    parts.append(_rect(x0, 26, unit, 26, _IT_FILL, 0))
    if v > 1:
        parts.append(_rect(x(1.0), 26, unit * (v - 1), 26, _OVER_FILL, 0))
    # the lines first, so that every text after them lies on top with its halo
    parts.append(_line(x(1.0), 56, x(1.0), 70, "var(--ea-loss)", 1))
    for p in (1.0, 1.25, 1.5, 1.75, 2.0):
        parts.append(_line(x(p), 92, x(p), 98, "var(--ea-ink-3)"))
    parts.append(_line(x(0.0) + unit * 1.0, 95, x(2.0), 95, "var(--ea-ink-3)"))
    marks = [(GOOGLE_PUE, w["google"], 126), (MICROSOFT_PUE, w["microsoft"], 140), (SURVEY_PUE, w["survey"], 126)]
    for pue, label, ly in marks:
        parts.append(_line(x(pue), 84, x(pue), ly - 9, "var(--ea-ink-2)", 1, "2 2"))
    parts.append(_line(x(v), 20, x(v), 92, "var(--ea-ink)", 2))
    parts.append(_t(x0 + unit / 2, 43, w["it"], 10.5, 600, "var(--ea-ink)", "middle"))
    parts.append(_t(x(1.0) + 4, 66, w["over"], 9.5, 400, "var(--ea-loss-text)", halo=True))
    for p in (1.0, 1.25, 1.5, 1.75, 2.0):
        parts.append(_t(x(p), 110, number(p, lang, 2), 9, 400, "var(--ea-ink-3)", "middle", halo=True))
    parts.append(_t(x0 + unit - 6, 99, w["axis"], 9, 600, "var(--ea-ink-2)", "end"))
    for pue, label, ly in marks:
        parts.append(_t(x(pue) - 2, ly, label, 9, 600, "var(--ea-ink-2)", halo=True))
    if v == 1:
        said = w["said1"]
    else:
        grid = DEMO_KWH * v
        said = w["said"].format(v=number(v, lang, 2), grid=number(grid / 1e6, lang, 1),
                                over=number((grid - DEMO_KWH) / 1e6, lang, 1), share=round(100 * (v - 1) / v))
    return _svg(148, w["alt"], parts), said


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


_YEAR = _Named(YEAR, "YEAR")
_SITES = _Named(SITES, "SITES")
FLAT = [{"it": 500000, "pue": 1.5}, {"it": 500000, "pue": 1.5}, {"it": 500000, "pue": 1.5}]
TWO_MONTHS = [{"it": 100, "pue": 2.0}, {"it": 300, "pue": 1.2}]
ONE_MONTH = [{"it": 250000, "pue": 1.17}]
MIXED = [{"it": 1200, "pue": 1.1}, {"it": 800, "pue": 1.4}, {"it": 400, "pue": 1.25}]
GROWING = [{"it": 10, "pue": 3.0}, {"it": 90, "pue": 1.1}]
TOWERS = [{"name": "A", "pue": 1.10, "wue": 1.8}]
TWO_DRY = [{"name": "E", "pue": 1.1, "wue": 0.0}, {"name": "F", "pue": 1.3, "wue": 0.0}]
DRY_TWO = [{"name": "F", "pue": 1.3, "wue": 0.0}, {"name": "E", "pue": 1.1, "wue": 0.0}]


def _show_number(v) -> str:
    text_ = _code_number(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_number(a, b) -> bool:
    """The same number, within one part in a billion."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


def _show_name(v) -> str:
    text_ = _name(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_name(a, b) -> bool:
    return type(a) is type(b) and a == b


def _k(line: str) -> str:
    return ("def it_kwh(gpu_hours, watts):\n"
            f"    kwh = {line}\n"
            "    return kwh\n")


_K_START = _k("...")
_K = _k("gpu_hours * watts / 1000")
_K_WH = _k("gpu_hours * watts")
_K_TIMES = _k("gpu_hours * watts * 1000")
_K_NO_HOURS = _k("watts / 1000")


def _y(line: str) -> str:
    return ("def yearly_pue(months):\n"
            "    grid = 0                        # kWh from the grid, all year\n"
            "    it = 0                          # kWh in the computers, all year\n"
            "    for month in months:\n"
            "        it = it + month[\"it\"]\n"
            f"        {line}\n"
            "    return grid / it\n")


_Y_START = _y("...")
_Y = _y("grid = grid + month[\"it\"] * month[\"pue\"]")
_Y_PUE_ONLY = _y("grid = grid + month[\"pue\"]")
_Y_LAST = _y("grid = month[\"it\"] * month[\"pue\"]")
_Y_DIVIDE = _y("grid = grid + month[\"it\"] / month[\"pue\"]")
_Y_MEAN = _Y_PUE_ONLY.replace("    return grid / it\n", "    return grid / len(months)\n")


def _p(test: str) -> str:
    return ("def pick_site(kwh, sites, max_liters):\n"
            "    best = None                     # the name of the best site so far\n"
            "    best_grid = 0                   # the kWh it takes from the grid\n"
            "    for site in sites:\n"
            "        grid = kwh * site[\"pue\"]\n"
            "        water = kwh * site[\"wue\"]\n"
            f"        if {test}:\n"
            "            best = site[\"name\"]\n"
            "            best_grid = grid\n"
            "    return best\n")


_P_START = _p("...")
_P = _p("water <= max_liters and (best is None or grid < best_grid)")
_P_NO_LIMIT = _p("best is None or grid < best_grid")
_P_FIRST = _p("water <= max_liters and best is None")
_P_LAST = _p("water <= max_liters")
_P_BRACKETS = _p("water <= max_liters and best is None or grid < best_grid")

EXERCISES = {
    "energy": FunctionBox(
        name="energy",
        function="it_kwh",
        start=_K_START,
        solution=_K,
        show=_show_number,
        compare=_same_number,
        visible=[(LLAMA_405B_HOURS, H100_WATTS)],
        hidden=[(184320, A100_WATTS), (1, H100_WATTS), (1460000, H100_WATTS), (7000000, H100_WATTS), (1000, 1275)],
        first=[_DOTS],
        picture=energy_picture,
        mistakes=[
            Mistake("watt-hours", wrong=_K_WH,
                    en="`{call}` gives {got}, a thousand times what it should give, {want}: GPU hours times watts gives watt-hours. How many watt-hours make one kilowatt-hour?",
                    nl="`{call}` geeft {got}, duizend keer wat het moet zijn, {want}: GPU-uren keer watt geeft wattuur. Hoeveel wattuur is één kilowattuur?"),
            Mistake("times", wrong=_K_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: a kilowatt-hour is a thousand watt-hours, so there are fewer kilowatt-hours than watt-hours, not more. Do you multiply or divide by 1000?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een kilowattuur is duizend wattuur, dus zijn er minder kilowatturen dan watturen, niet meer. Vermenigvuldig of deel je door 1000?"),
            Mistake("no-hours", wrong=_K_NO_HOURS,
                    en="`{call}` gives {got}, and it should give {want}: that is the power of one GPU in kilowatts, for one hour. How many GPU hours does the run take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het vermogen van één GPU in kilowatt, voor één uur. Hoeveel GPU-uren duurt de run?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `kwh` gets the energy of all the GPU hours, in kilowatt-hours.",
                      "nl": "Vervang de `...` zodat `kwh` de energie van alle GPU-uren krijgt, in kilowattuur."},
            "arguments": {"en": "The check calls `{call}`, with the GPU hours and the watts of one GPU, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(gpu_hours, watts)`?",
                          "nl": "De check roept `{call}` aan, met de GPU-uren en het aantal watt van één GPU, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(gpu_hours, watts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `kwh` multiply the GPU hours by the watts, and turn watt-hours into kilowatt-hours?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldigt `kwh` de GPU-uren met het aantal watt, en maakt de regel van watturen kilowatturen?"},
            "almost": {"en": "Right for Llama 3.1 405B. But `{call}` gives {got}, and it should give {want}. Does your function use `gpu_hours` and `watts`, and no fixed numbers?",
                       "nl": "Goed voor Llama 3.1 405B. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `gpu_hours` en `watts`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return kwh`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return kwh`?"},
            "correct": {"en": "Right in all {n} cases. Llama 3.1 405B used 21,588,000 kWh at its GPUs, about 21.6 million. In the picture: how many times as much as Llama 2 7B is that?",
                        "nl": "Goed in alle {n} gevallen. Llama 3.1 405B gebruikte 21.588.000 kWh in de GPU's, ongeveer 21,6 miljoen. In het plaatje: hoeveel keer zoveel als Llama 2 7B is dat?"},
        },
    ),
    "year": FunctionBox(
        name="year",
        function="yearly_pue",
        start=_Y_START,
        solution=_Y,
        show=_show_number,
        compare=_same_number,
        visible=[(_YEAR,)],
        hidden=[(FLAT,), (TWO_MONTHS,), (ONE_MONTH,), (MIXED,), (GROWING,)],
        first=[_DOTS],
        picture=year_picture,
        mistakes=[
            Mistake("mean", wrong=_Y_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: that is the mean of the monthly PUEs, which counts a month with little energy as much as a full one. Which energy should you add up, month by month?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het gemiddelde van de PUE's per maand, en dat telt een maand met weinig energie even zwaar als een volle maand. Welke energie moet je per maand optellen?"),
            Mistake("pue-only", wrong=_Y_PUE_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: your `grid` adds up the PUEs themselves, and a PUE is not an amount of energy. How many kWh does a month take from the grid?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `grid` telt de PUE's zelf op, en een PUE is geen energie. Hoeveel kWh haalt een maand uit het net?"),
            Mistake("last", wrong=_Y_LAST,
                    en="`{call}` gives {got}, and it should give {want}: each month, your `grid` throws the months before away, so only the last month is left. How does `it` keep the months before?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke maand gooit je `grid` de vorige maanden weg, dus blijft alleen de laatste maand over. Hoe houdt `it` de vorige maanden?"),
            Mistake("divide", wrong=_Y_DIVIDE,
                    en="`{call}` gives {got}, less than 1, and it should give {want}: a data center takes more from the grid than its computers use, not less. What do you do with the PUE?",
                    nl="`{call}` geeft {got}, minder dan 1, en het moet {want} zijn: een datacenter haalt meer uit het net dan de computers gebruiken, niet minder. Wat doe je met de PUE?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the line that adds the kWh of each month from the grid to `grid`.",
                      "nl": "Vervang de `...` door de regel die de kWh van elke maand uit het net optelt bij `grid`."},
            "arguments": {"en": "The check calls `{call}`, with a list of months, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(months)`?",
                          "nl": "De check roept `{call}` aan, met een lijst met maanden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(months)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `grid` add up, month by month, the energy of the computers times that month's PUE?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt `grid` per maand de energie van de computers keer de PUE van de maand op?"},
            "almost": {"en": "Right for the made-up year. But `{call}` gives {got}, and it should give {want}. Does your function use `months`, and no fixed numbers?",
                       "nl": "Goed voor het verzonnen jaar. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `months`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return grid / it`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return grid / it`?"},
            "correct": {"en": "Right in all {n} cases. The made-up year: 10,240,000 kWh from the grid for 7,800,000 kWh in the computers, a PUE of about 1.313. In the picture: why do the first months pull the plain mean up so much?",
                        "nl": "Goed in alle {n} gevallen. Het verzonnen jaar: 10.240.000 kWh uit het net voor 7.800.000 kWh in de computers, een PUE van ongeveer 1,313. In het plaatje: waarom trekken de eerste maanden het gewone gemiddelde zo omhoog?"},
        },
    ),
    "site": FunctionBox(
        name="site",
        function="pick_site",
        start=_P_START,
        solution=_P,
        show=_show_name,
        compare=_same_name,
        visible=[(GPT3_KWH, _SITES, LIMIT)],
        hidden=[(GPT3_KWH, _SITES, 0), (GPT3_KWH, _SITES, 3000000), (1000, TOWERS, 100),
                (21588000, _SITES, 4000000), (500, TWO_DRY, 0), (500, DRY_TWO, 0)],
        first=[_DOTS],
        picture=site_picture,
        mistakes=[
            Mistake("no-limit", wrong=_P_NO_LIMIT,
                    en="`{call}` gives {got}, and it should give {want}: your function picks the site with the least energy from the grid, whatever water it takes. Which sites may it choose from?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie kiest de locatie met de minste energie uit het net, hoeveel water de locatie ook gebruikt. Uit welke locaties mag je functie kiezen?"),
            Mistake("first", wrong=_P_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: your function keeps the first site within the limit, and never looks at the energy of the later ones. When should a later site take its place?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie houdt de eerste locatie binnen de grens, en kijkt nooit naar de energie van de latere locaties. Wanneer moet een latere locatie de plaats innemen?"),
            Mistake("last", wrong=_P_LAST,
                    en="`{call}` gives {got}, and it should give {want}: every site within the limit replaces the one before, so the last one is left. Which of them takes the least energy from the grid?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke locatie binnen de grens vervangt de vorige locatie, dus blijft de laatste over. Welke van deze locaties haalt de minste energie uit het net?"),
            Mistake("brackets", wrong=_P_BRACKETS, state="almost",
                    en="Right for the limit of 500,000 liters. But `{call}` gives {got}, and it should give {want}: Python joins `and` before `or`, so a site with too much water can still win when its `grid` is lower. Where do parentheses keep the `or` together?",
                    nl="Goed voor de grens van 500.000 liter. Maar `{call}` geeft {got}, en het moet {want} zijn: Python koppelt `and` eerder dan `or`, dus kan een locatie met te veel water toch winnen als `grid` lager is. Waar houden haakjes de `or` bij elkaar?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test that lets a site take the place of `best`.",
                      "nl": "Vervang de `...` door de test die een locatie de plaats van `best` laat innemen."},
            "arguments": {"en": "The check calls `{call}`, with the kWh of a run, a list of sites and a limit in liters, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(kwh, sites, max_liters)`?",
                          "nl": "De check roept `{call}` aan, met de kWh van een run, een lijst met locaties en een grens in liter, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(kwh, sites, max_liters)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does a site take the place of `best` only when its water stays within `max_liters`, and either no site was chosen yet or its `grid` is lower than `best_grid`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neemt een locatie de plaats van `best` alleen in als het water binnen `max_liters` blijft, en er nog geen `best` is of `grid` lager is dan `best_grid`?"},
            "almost": {"en": "Right for the limit of 500,000 liters. But `{call}` gives {got}, and it should give {want}. Does your function use `sites` and `max_liters`, and no fixed names?",
                       "nl": "Goed voor de grens van 500.000 liter. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `sites` en `max_liters`, en geen vaste namen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return best`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return best`?"},
            "correct": {"en": "Right in all {n} cases. With 500,000 liters allowed, site C wins; with no water at all, site D; with plenty, site A. In the picture: what does the run pay in energy for each liter it saves?",
                        "nl": "Goed in alle {n} gevallen. Met 500.000 liter wint locatie C; zonder water locatie D; met water genoeg locatie A. In het plaatje: wat betaalt de run aan energie voor elke liter die de run bespaart?"},
        },
    ),
}

# The lesson is done when these are correct. "cooling" is the choice question after the demo.
REQUIRED = ["energy", "year", "site", "cooling"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("energy", _K_START, "empty", None),
    ("energy", "", "empty", None),
    ("energy", _K, "correct", None),
    ("energy", _k("gpu_hours / 1000 * watts"), "correct", None),
    ("energy", _k("watts * gpu_hours / 1000"), "correct", None),
    ("energy", _K_WH, "wrong", "watt-hours"),
    ("energy", _K_TIMES, "wrong", "times"),
    ("energy", _K_NO_HOURS, "wrong", "no-hours"),
    ("energy", _k("21588000"), "almost", None),
    ("energy", _k("gpu_hour * watts / 1000"), "error", None),
    ("energy", _k("gpu_hours * watts / 100"), "wrong", None),
    ("energy", _K.replace("def it_kwh(gpu_hours, watts):", "def it_kwh(gpu_hours):"), "error", "arguments"),
    ("energy", _K.replace("    return kwh\n", ""), "wrong", "no-return"),
    ("energy", _K.replace("    return kwh\n", "    print(kwh)\n"), "wrong", "prints"),
    ("energy", _K.replace("    return kwh\n", "    extra = ...\n    return kwh\n"), "wrong", "dots-left"),
    ("energy", "x = 1\n", "wrong", "no-function"),
    ("year", _Y_START, "empty", None),
    ("year", "", "empty", None),
    ("year", _Y, "correct", None),
    ("year", _y("grid = grid + month[\"pue\"] * month[\"it\"]"), "correct", None),
    ("year", _y("grid = month[\"it\"] * month[\"pue\"] + grid"), "correct", None),
    ("year", _Y_MEAN, "wrong", "mean"),
    ("year", _Y_PUE_ONLY, "wrong", "pue-only"),
    ("year", _Y_LAST, "wrong", "last"),
    ("year", _Y_DIVIDE, "wrong", "divide"),
    ("year", "def yearly_pue(months):\n    return 1.3128205128205128\n", "almost", None),
    ("year", _y("grid = grid + months[\"it\"] * month[\"pue\"]"), "error", None),
    ("year", _y("grid = grid + month[\"it\"] * month[\"pue\"] * 2"), "wrong", None),
    ("year", _Y.replace("def yearly_pue(months):", "def yearly_pue():"), "error", "arguments"),
    ("year", _Y.replace("    return grid / it\n", ""), "wrong", "no-return"),
    ("year", _Y.replace("    return grid / it\n", "    print(grid / it)\n"), "wrong", "prints"),
    ("year", _Y.replace("    return grid / it\n", "    extra = ...\n    return grid / it\n"), "wrong", "dots-left"),
    ("year", "x = 1\n", "wrong", "no-function"),
    ("site", _P_START, "empty", None),
    ("site", "", "empty", None),
    ("site", _P, "correct", None),
    ("site", _p("(best is None or grid < best_grid) and water <= max_liters"), "correct", None),
    ("site", _p("water <= max_liters and (best == None or best_grid > grid)"), "correct", None),
    ("site", _P_NO_LIMIT, "wrong", "no-limit"),
    ("site", _P_FIRST, "wrong", "first"),
    ("site", _P_LAST, "wrong", "last"),
    ("site", _P_BRACKETS, "almost", "brackets"),
    ("site", "def pick_site(kwh, sites, max_liters):\n    return \"C\"\n", "almost", None),
    ("site", _p("water <= max_liter and (best is None or grid < best_grid)"), "error", None),
    ("site", _p("water <= max_liters and (best is None or grid > best_grid)"), "wrong", None),
    ("site", _P.replace("def pick_site(kwh, sites, max_liters):", "def pick_site(kwh, sites):"), "error", "arguments"),
    ("site", _P.replace("    return best\n", ""), "wrong", "no-return"),
    ("site", _P.replace("    return best\n", "    print(best)\n"), "wrong", "prints"),
    ("site", _P.replace("    return best\n", "    extra = ...\n    return best\n"), "wrong", "dots-left"),
    ("site", "x = 1\n", "wrong", "no-function"),
]
