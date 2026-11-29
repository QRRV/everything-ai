# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-tco: the total cost of ownership of a server, the price of one busy GPU hour at a given
GPU utilization, and the book values of straight-line depreciation; the pictures of the learner's functions, the picture
of the idea, and the demo in which the same server is used for 1 to 8 years.

The numbers. The server, its price and its yearly costs are made up, as the lesson says: 8 GPUs for 240,000 dollars,
8 kW on average in a data center with a PUE of 1.5, at 0.10 dollars per kWh (10,512 dollars of power and cooling a
year), support 12,000, space 6,000 and a share of the staff 20,000 dollars a year. The cloud prices of a GPU hour (4.00
on demand, 2.40 reserved, 1.20 spot) are the made-up prices of the lesson sys-cloud-costs.

Published facts. Useful lives of servers: Microsoft from four to six years, from its fiscal year 2023 (July 2022);
Alphabet from four to six years for servers from 2023 (Form 10-K for 2023); Meta 5.5 years for most servers and network
assets, and Amazon from six to five years for a subset of its servers and networking equipment, citing the pace of
artificial intelligence and machine learning, both from 1 January 2025. AWS, Announcing up to
45% price reduction for Amazon EC2 NVIDIA GPU-accelerated instances (5 June 2025): P5 (H100) on demand 44% lower, for
on-demand use from 1 June 2025. NVML, nvmlUtilization_t: gpu is the "percent of time over the past sample period during
which one or more kernels was executing on the GPU". Llama 3 Herd of Models (2024), section on reliability: up to 16K
H100 GPUs; 466 job interruptions in a 54-day snapshot, 419 of them unexpected; more than 90% effective training time.

Every value a learner's code gives back is shown through html.escape."""
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-tco"
LANGS = ("en", "nl")

# ======== the server of the lesson, made up =================================================================================

PRICE = 240000                 # dollars for the server with 8 GPUs
GPUS = 8
KW = 8                         # what the server draws on average, in kilowatts
PUE = 1.5                      # the data center around it
PER_KWH = 0.10                 # dollars per kilowatt-hour
HOURS = 8760                   # the hours of a year: 365 × 24
YEARLY = {"power": 10512, "support": 12000, "space": 6000, "staff": 20000}   # dollars per year
YEARS = 5
UTILIZATION = 0.6              # the GPU utilization of the worked example, the exercise and the demo
CLOUD = {"spot": 1.20, "reserved": 2.40, "on demand": 4.00}   # dollars per GPU hour, from sys-cloud-costs
TOTAL_YEARS = [3, 5, 6]        # the rows of the picture of exercise 1
LEVELS = [1.0, 0.8, 0.6, 0.4, 0.2]   # the rows of the picture of exercise 2
BOOK_YEARS = [3, 5, 6]         # the rows of the picture of exercise 3
GUESS_UTILIZATION = 0.3        # the guess: a busy GPU hour at 30%

# ======== published facts ===================================================================================================

LIVES = {"Microsoft": 6, "Alphabet": 6, "Meta": 5.5, "Amazon": 5}   # useful lives of servers in years
AWS_CUT = 44                   # percent off P5 (H100) on demand, from 1 June 2025
LLAMA_GPUS = 16384
LLAMA_STOPS = 466
LLAMA_DAYS = 54
LLAMA_USEFUL = 90              # more than 90% effective training time

DEMO_VALUES = [1, 2, 3, 4, 5, 6, 7, 8]
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together


def total_cost(price, yearly, years):
    total = price
    for name in yearly:
        total = total + yearly[name] * years
    return total


def per_busy_hour(total, gpus, years, utilization):
    busy = gpus * years * HOURS * utilization
    return total / busy


def book_values(price, years):
    values = []
    value = price
    for year in range(years):
        value = value - price / years
        values.append(value)
    return values


def parts_per_hour(years: int, utilization: float = UTILIZATION) -> dict:
    """What one busy GPU hour pays for, in dollars: the price over the years, and each yearly cost."""
    busy_per_year = GPUS * HOURS * utilization
    out = {"price": PRICE / (years * busy_per_year)}
    for name in YEARLY:
        out[name] = YEARLY[name] / busy_per_year
    return out


def break_even(price_per_hour: float) -> float:
    """The GPU utilization from which the own server costs less per busy hour than a cloud price."""
    return per_busy_hour(total_cost(PRICE, YEARLY, YEARS), GPUS, YEARS, 1.0) / price_per_hour


def facts() -> dict:
    total = total_cost(PRICE, YEARLY, YEARS)
    running = sum(YEARLY.values())
    return {
        "power": KW * PUE * HOURS * PER_KWH,
        "running": running,
        "total": total,
        "running_total": YEARS * running,
        "price_share": {y: PRICE / total_cost(PRICE, YEARLY, y) for y in TOTAL_YEARS},
        "totals": {y: total_cost(PRICE, YEARLY, y) for y in TOTAL_YEARS},
        "full": per_busy_hour(total, GPUS, YEARS, 1.0),
        "levels": {u: per_busy_hour(total, GPUS, YEARS, u) for u in LEVELS},
        "guess": per_busy_hour(total, GPUS, YEARS, GUESS_UTILIZATION),
        "at": per_busy_hour(total, GPUS, YEARS, UTILIZATION),
        "even": {name: break_even(p) for name, p in CLOUD.items()},
        "book": {y: book_values(PRICE, y) for y in BOOK_YEARS},
        "per_year": {y: PRICE / y for y in BOOK_YEARS},
        "demo": {y: sum(parts_per_hour(y).values()) for y in DEMO_VALUES},
        "running_hour": sum(YEARLY.values()) / (GPUS * HOURS * UTILIZATION),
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


def _money(x: float, lang: str) -> str:
    """Dollars for a picture: 482,560 or 2.30, and the way code shows numbers far outside."""
    if abs(x) >= 1e12:
        return f"{x:.3g}"
    if abs(x) >= 1000:
        return whole(x, lang)
    if abs(x) >= 0.01 or x == 0:
        return number(x, lang, 2)
    return _local(f"{x:.2g}", lang)


IDEA_TEXT = {
    "en": {"unit": "dollars over 5 years",
           "rows": {"price": "price", "power": "power and cooling", "support": "support", "space": "space",
                    "staff": "staff"},
           "total": "total over 5 years",
           "alt": "Bars that add up the cost of the server of this lesson over 5 years: the price of 240,000 dollars, "
                  "then 52,560 for power and cooling, 60,000 for support, 30,000 for space and 100,000 for staff, "
                  "together 482,560 dollars."},
    "nl": {"unit": "dollar over 5 jaar",
           "rows": {"price": "prijs", "power": "stroom en koeling", "support": "onderhoud", "space": "ruimte",
                    "staff": "personeel"},
           "total": "totaal over 5 jaar",
           "alt": "Balken die de kosten van de server van deze les over 5 jaar optellen: de prijs van 240.000 dollar, "
                  "dan 52.560 voor stroom en koeling, 60.000 voor onderhoud, 30.000 voor ruimte en 100.000 voor "
                  "personeel, samen 482.560 dollar."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    x0, scale, top, row = 112, 165 / 500000, 22, 22
    parts = [_t(x0, 11, w["unit"], 9, 600, "var(--ea-ink-3)")]
    items = [("price", PRICE)] + [(name, YEARLY[name] * YEARS) for name in YEARLY]
    start = 0
    for k, (name, amount) in enumerate(items):
        y = top + k * row
        if k:
            parts.append(_line(x0 + start * scale, y - row + 15, x0 + start * scale, y + 1, "var(--ea-ink-3)", 0.8))
        style = "fill:var(--ea-ink-2)" if name == "price" else "fill:var(--ea-ink-3)"
        parts.append(_rect(x0 + start * scale, y + 1, amount * scale, 14, style, 1.5))
        parts.append(_t(6, y + 12, w["rows"][name], 9.5, 400, "var(--ea-ink-2)"))
        parts.append(_t(x0 + (start + amount) * scale + 4, y + 12, whole(amount, lang), 9.5, 600, "var(--ea-ink)",
                        halo=True))
        start += amount
    y = top + len(items) * row + 4
    parts.append(_line(x0, y - 3, 324, y - 3, "var(--ea-line)", 1))
    parts.append(_rect(x0, y + 1, start * scale, 14, "fill:var(--ea-ink)", 1.5))
    parts.append(_t(6, y + 12, w["total"], 9.5, 600, "var(--ea-ink)"))
    parts.append(_t(x0 + start * scale + 4, y + 12, whole(start, lang), 9.5, 700, "var(--ea-ink)", halo=True))
    return _svg(y + 20, w["alt"], parts)


# ======== the pictures of the learner's functions =========================================================================

YOURS_TEXT = {
    "en": {
        "total": {
            "title": "Your total cost of ownership",
            "intro": "The server of this lesson over 3, 5 and 6 years: its price of 240,000 dollars once, and its yearly "
                     "costs every year. Your `total_cost` gives the length of each bar.",
            "row": "{y} years", "price": "price", "running": "running costs",
            "none": "Your `total_cost` stops with an error, takes too long, or does not give a number for each number "
                    "of years, so the picture waits.",
            "right": "Over 5 years, the running costs of 242,560 dollars weigh as much as the price; over 6 years, the "
                     "price is only 45% of the total.",
            "off": "Your function gives `{got}` for {y} years, and the server costs `{want}` dollars over {y} years.",
            "alt": "Bars for the total cost of ownership of the server over 3, 5 and 6 years, as your function gives it.",
        },
        "busy": {
            "title": "Your price per busy GPU hour",
            "intro": "The 482,560 dollars of the server over 5 years, at five levels of GPU utilization, beside the "
                     "made-up cloud prices of a GPU hour. Your `per_busy_hour` gives the length of each bar.",
            "row": "{p}%", "unit": "dollars per busy GPU hour, yours",
            "cloud": {"spot": "spot {p}", "reserved": "reserved {p}", "on demand": "on demand {p}"},
            "none": "Your `per_busy_hour` stops with an error, takes too long, or does not give a number for each "
                    "level, so the picture waits.",
            "right": "From 35% on, the own server costs less than renting on demand, and from 58% on, less than "
                     "reserved. It never gets below spot: even busy every hour, a GPU hour costs 1.38 dollars.",
            "off": "Your function gives `{got}` at {p}% GPU utilization, and a busy GPU hour then costs `{want}` "
                   "dollars.",
            "alt": "Bars for the price of a busy GPU hour at 100, 80, 60, 40 and 20% GPU utilization, as your function "
                   "gives it, with lines for the cloud prices of spot, reserved and on demand.",
        },
        "book": {
            "title": "Your book values",
            "intro": "The server of 240,000 dollars, written off over 3, 5 and 6 years. The first bar of each row is "
                     "the price; your `book_values` gives the bars after it, one for the end of each year.",
            "row": "{y} years", "per": "−{v} a year", "ends": "ends at {v}",
            "none": "Your `book_values` stops with an error, takes too long, or does not give a list of numbers for "
                    "each number of years, so the picture waits.",
            "right": "Over 6 years, 40,000 dollars a year are written off instead of 48,000 over 5: each year looks "
                     "cheaper. Microsoft and Alphabet chose 6 years for their servers, and Amazon went back to 5 for "
                     "part of them.",
            "off": "For {y} years, your function gives `{got}`, and the book values are `{want}`.",
            "alt": "Rows of bars for the book value of the server at the end of each year, written off over 3, 5 and "
                   "6 years, as your function gives it.",
        },
    },
    "nl": {
        "total": {
            "title": "Jouw total cost of ownership",
            "intro": "De server van deze les over 3, 5 en 6 jaar: de prijs van 240.000 dollar één keer, en de kosten "
                     "per jaar elk jaar. Je `total_cost` geeft de lengte van elke balk.",
            "row": "{y} jaar", "price": "prijs", "running": "lopende kosten",
            "none": "Je `total_cost` stopt met een fout, duurt te lang, of geeft niet voor elk aantal jaren een getal, "
                    "dus wacht het plaatje.",
            "right": "Over 5 jaar wegen de lopende kosten van 242.560 dollar even zwaar als de prijs; over 6 jaar is "
                     "de prijs slechts 45% van het totaal.",
            "off": "Je functie geeft `{got}` voor {y} jaar, en de server kost `{want}` dollar over {y} jaar.",
            "alt": "Balken voor de total cost of ownership van de server over 3, 5 en 6 jaar, zoals je functie het "
                   "uitrekent.",
        },
        "busy": {
            "title": "Jouw prijs per bezet GPU-uur",
            "intro": "De 482.560 dollar van de server over 5 jaar, bij vijf niveaus van GPU utilization, naast de "
                     "verzonnen cloudprijzen van een GPU-uur. Je `per_busy_hour` geeft de lengte van elke balk.",
            "row": "{p}%", "unit": "dollar per bezet GPU-uur, van jou",
            "cloud": {"spot": "spot {p}", "reserved": "reserved {p}", "on demand": "on demand {p}"},
            "none": "Je `per_busy_hour` stopt met een fout, duurt te lang, of geeft niet voor elk niveau een getal, "
                    "dus wacht het plaatje.",
            "right": "Vanaf 35% kost de eigen server minder dan on demand huren, en vanaf 58% minder dan reserved. "
                     "Onder spot komt de server nooit: zelfs elk uur bezet kost een GPU-uur 1,38 dollar.",
            "off": "Je functie geeft `{got}` bij {p}% GPU utilization, en een bezet GPU-uur kost dan `{want}` dollar.",
            "alt": "Balken voor de prijs van een bezet GPU-uur bij 100, 80, 60, 40 en 20% GPU utilization, zoals je "
                   "functie het uitrekent, met lijnen voor de cloudprijzen van spot, reserved en on demand.",
        },
        "book": {
            "title": "Jouw boekwaarden",
            "intro": "De server van 240.000 dollar, afgeschreven over 3, 5 en 6 jaar. De eerste balk van elke rij is "
                     "de prijs; je `book_values` geeft de volgende balken: de boekwaarde aan het eind van elk jaar.",
            "row": "{y} jaar", "per": "−{v} per jaar", "ends": "eindigt op {v}",
            "none": "Je `book_values` stopt met een fout, duurt te lang, of geeft niet voor elk aantal jaren een lijst "
                    "met getallen, dus wacht het plaatje.",
            "right": "Over 6 jaar wordt er 40.000 dollar per jaar afgeschreven in plaats van 48.000 over 5: elk jaar "
                     "lijkt goedkoper. Microsoft en Alphabet kozen 6 jaar voor de servers, en Amazon ging terug naar "
                     "5 voor een deel van de servers.",
            "off": "Voor {y} jaar geeft je functie `{got}`, en de boekwaarden zijn `{want}`.",
            "alt": "Rijen balken voor de boekwaarde van de server aan het eind van elk jaar, afgeschreven over 3, 5 en "
                   "6 jaar, zoals je functie het uitrekent.",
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


def _square(x: float, y: float, style: str) -> str:
    return _rect(x, y, 8, 8, style, 1)


def total_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["total"]
    fn = _fn(seen)
    got = _call(lambda: [fn(PRICE, dict(YEARLY), y) for y in TOTAL_YEARS]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, scale, top, row = 70, 200 / 600000, 24, 30
    parts = [_square(x0, 4, "fill:var(--ea-ink-2)"), _t(x0 + 12, 11.5, w["price"], 9, 400, "var(--ea-ink-2)"),
             _square(x0 + 70, 4, "fill:var(--ea-ink-3)"), _t(x0 + 82, 11.5, w["running"], 9, 400, "var(--ea-ink-2)")]
    said = w["right"]
    for k, (y, v) in enumerate(zip(TOTAL_YEARS, values)):
        top_y = top + k * row
        want = total_cost(PRICE, YEARLY, y)
        off = not _close(v, want)
        parts.append(_t(6, top_y + 12, w["row"].format(y=y), 9.5, 400, "var(--ea-ink-2)"))
        width = max(min(v, 720000) * scale, 1.5) if v > 0 else 1.5
        if off:
            parts.append(_rect(x0, top_y + 2, width, 14, "fill:var(--ea-loss)", 1.5))
        else:
            parts.append(_rect(x0, top_y + 2, PRICE * scale, 14, "fill:var(--ea-ink-2)", 1.5))
            parts.append(_rect(x0 + PRICE * scale + 1, top_y + 2, width - PRICE * scale - 1, 14, "fill:var(--ea-ink-3)", 1.5))
        _value_label(parts, x0 + width, top_y + 13, _money(v, lang), off)
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(v), y=y, want=_code_number(want))
    body = (_note(w["intro"]) + _svg(top + len(TOTAL_YEARS) * row, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


def _cloud_lines(parts: list, x0: float, scale: float, y_top: float, y_bottom: float, labels: dict, lang: str) -> None:
    """A thin line at each cloud price, with its name above: spot and on demand on the first row, reserved below."""
    for k, (name, p) in enumerate(CLOUD.items()):
        x = x0 + p * scale
        parts.append(_line(x, y_top, x, y_bottom, "var(--ea-ink-3)", 1))
        parts.append(_t(x, 10 if k != 1 else 21, labels[name].format(p=number(p, lang, 2)), 9, 600, "var(--ea-ink-2)",
                        "middle"))


def busy_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["busy"]
    fn = _fn(seen)
    total = total_cost(PRICE, YEARLY, YEARS)
    got = _call(lambda: [fn(total, GPUS, YEARS, u) for u in LEVELS]) if fn else _STOPPED
    values = [_real(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None for v in values):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, scale, top, row = 44, 230 / 8, 30, 22
    bottom = top + len(LEVELS) * row
    parts = []
    _cloud_lines(parts, x0, scale, 25, bottom, w["cloud"], lang)
    said = w["right"]
    for k, (u, v) in enumerate(zip(LEVELS, values)):
        y = top + k * row
        want = per_busy_hour(total, GPUS, YEARS, u)
        off = not _close(v, want)
        parts.append(_t(6, y + 12, w["row"].format(p=int(round(100 * u))), 9.5, 400, "var(--ea-ink-2)"))
        width = max(min(v, 9) * scale, 1.5) if v > 0 else 1.5
        parts.append(_rect(x0, y + 3, width, 12, "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)", 1.5))
        _value_label(parts, x0 + width, y + 12.5, _money(v, lang), off)
        if off and said == w["right"]:
            said = w["off"].format(got=_code_number(v), p=int(round(100 * u)), want=_code_number(want))
    parts.append(_t(x0, bottom + 12, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = (_note(w["intro"]) + _svg(bottom + 18, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


def _numbers(v):
    """v as a list of floats when it is a list or tuple of finite numbers, else None."""
    if not isinstance(v, (list, tuple)):
        return None
    out = [_real(x) for x in v]
    return None if any(x is None for x in out) else out


def book_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["book"]
    fn = _fn(seen)
    got = _call(lambda: [fn(PRICE, y) for y in BOOK_YEARS]) if fn else _STOPPED
    lists = [_numbers(v) for v in got] if isinstance(got, list) else [None]
    if any(v is None for v in lists):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, bar, gap, top, row, high = 64, 14, 4, 8, 42, 28
    parts = []
    said = w["right"]
    for k, (y, vs) in enumerate(zip(BOOK_YEARS, lists)):
        base = top + k * row + high
        want = book_values(PRICE, y)
        off = len(vs) != len(want) or not all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-6) for a, b in zip(vs, want))
        parts.append(_line(x0 - 2, base, x0 + 8 * (bar + gap), base, "var(--ea-line)", 1))
        parts.append(_t(6, base - 4, w["row"].format(y=y), 9.5, 400, "var(--ea-ink-2)"))
        parts.append(_rect(x0, base - high, bar, high, "fill:var(--ea-ink-3)", 1))
        for j, v in enumerate(vs[:7]):
            h = high * min(max(v, 0), PRICE) / PRICE
            x = x0 + (j + 1) * (bar + gap)
            style = "fill:var(--ea-loss)" if off else "fill:var(--ea-ink-2)"
            parts.append(_rect(x, base - max(h, 1.5), bar, max(h, 1.5), style, 1))
        if off:
            last = _money(vs[-1], lang) if vs else "[ ]"
            parts.append(_t(x0 + 8 * (bar + gap) + 6, base - 4, w["ends"].format(v=last), 9.5, 600,
                            "var(--ea-loss-text)"))
            if said == w["right"]:
                said = w["off"].format(got=_show_list(got[k], 60), y=y, want=_show_list(want, 60))
        else:
            parts.append(_t(x0 + 8 * (bar + gap) + 6, base - 4, w["per"].format(v=whole(PRICE / y, lang)), 9.5, 600,
                            "var(--ea-ink)"))
    body = (_note(w["intro"]) + _svg(top + len(BOOK_YEARS) * row, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: the same server over 1 to 8 years =====================================================================

DEMO_TEXT = {
    "en": {"parts": {"price": "the price, over {y} {years}", "power": "power and cooling", "support": "support",
                     "space": "space", "staff": "staff"},
           "hour": "one busy GPU hour", "year": "year", "years": "years",
           "cloud": {"spot": "spot {p}", "reserved": "reserved {p}", "on demand": "on demand {p}"},
           "said": "Over {y} {years} at 60% GPU utilization: {cost} dollars per busy GPU hour, {part} of it for the "
                   "price. {cmp}",
           "above": "More than renting on demand.", "between": "Less than on demand, more than reserved.",
           "below": "Less than reserved.",
           "alt": "A bar for one busy GPU hour of the server at 60% GPU utilization, cut into the price spread over "
                  "the chosen years, power and cooling, support, space and staff, with lines for the cloud prices of "
                  "spot, reserved and on demand."},
    "nl": {"parts": {"price": "de prijs, over {y} {years}", "power": "stroom en koeling", "support": "onderhoud",
                     "space": "ruimte", "staff": "personeel"},
           "hour": "één bezet GPU-uur", "year": "jaar", "years": "jaar",
           "cloud": {"spot": "spot {p}", "reserved": "reserved {p}", "on demand": "on demand {p}"},
           "said": "Over {y} {years} bij 60% GPU utilization: {cost} dollar per bezet GPU-uur, waarvan {part} voor de "
                   "prijs. {cmp}",
           "above": "Meer dan on demand huren.", "between": "Minder dan on demand, meer dan reserved.",
           "below": "Minder dan reserved.",
           "alt": "Een balk voor één bezet GPU-uur van de server bij 60% GPU utilization, opgedeeld in de prijs "
                  "verdeeld over de gekozen jaren, stroom en koeling, onderhoud, ruimte en personeel, met lijnen voor de "
                  "cloudprijzen van spot, reserved en on demand."},
}


# the price in ink, each running cost in a lighter shade, so the legend tells the parts of the bar apart
_PART_STYLE = {"price": "fill:var(--ea-ink-2)", "power": "fill:var(--ea-ink-3)",
               "support": "fill:var(--ea-ink-3);opacity:0.75", "space": "fill:var(--ea-ink-3);opacity:0.55",
               "staff": "fill:var(--ea-ink-3);opacity:0.38"}


def frame(v: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    y = min(DEMO_VALUES, key=lambda d: abs(d - float(v)))
    years = w["year"] if y == 1 else w["years"]
    pieces = parts_per_hour(y)
    cost = sum(pieces.values())
    x0, scale, bar_top, bar_h = 14, 300 / 8, 30, 24
    parts = []
    start = 0
    for name, amount in pieces.items():
        parts.append(_rect(x0 + start * scale, bar_top, amount * scale, bar_h, _PART_STYLE[name], 0))
        if start:
            parts.append(_line(x0 + start * scale, bar_top, x0 + start * scale, bar_top + bar_h, "var(--ea-page)", 1.5))
        start += amount
    _cloud_lines(parts, x0, scale, 25, bar_top + bar_h + 6, w["cloud"], lang)
    top = bar_top + bar_h + 22
    for k, (name, amount) in enumerate(pieces.items()):
        yy = top + k * 14
        parts.append(_square(x0, yy - 8, _PART_STYLE[name]))
        parts.append(_t(x0 + 13, yy, w["parts"][name].format(y=y, years=years), 9.5, 400, "var(--ea-ink-2)"))
        parts.append(_t(250, yy, number(amount, lang, 2), 9.5, 600, "var(--ea-ink)", "end"))
    yy = top + len(pieces) * 14 + 4
    parts.append(_line(x0, yy - 10, 252, yy - 10, "var(--ea-line)", 1))
    parts.append(_t(x0 + 13, yy, w["hour"], 9.5, 700, "var(--ea-ink)"))
    parts.append(_t(250, yy, number(cost, lang, 2), 9.5, 700, "var(--ea-ink)", "end"))
    rounded = round(cost, 2)
    if rounded > CLOUD["on demand"]:
        cmp = w["above"]
    elif rounded > CLOUD["reserved"]:
        cmp = w["between"]
    else:
        cmp = w["below"]
    said = w["said"].format(y=y, years=years, cost=number(cost, lang, 2), part=number(pieces["price"], lang, 2), cmp=cmp)
    return _svg(yy + 8, w["alt"], parts), said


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


_YEARLY = _NamedDict(YEARLY, "YEARLY")


def _show_list(v, limit: int = 0) -> str:
    """A list of numbers the way code writes it, such as [192000.0, 144000.0], shortened past `limit` characters."""
    if isinstance(v, (list, tuple)):
        text_ = "[" + ", ".join(repr(x) if type(x) is float and math.isfinite(x) else _code_number(x) for x in v) + "]"
    else:
        text_ = _code_number(v)
    if limit and len(text_) > limit:
        text_ = text_[:limit - 3] + "..."
    return text_


def _show_values(v) -> str:
    text_ = _show_list(v, 90)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_list(a, b) -> bool:
    """The same numbers in the same order, each within one part in a billion."""
    if not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)) or len(a) != len(b):
        return False
    for x, y in zip(a, b):
        rx, ry = _real(x), _real(y)
        if rx is None or ry is None or not math.isclose(rx, ry, rel_tol=1e-9, abs_tol=1e-6):
            return False
    return True


def _total(line: str) -> str:
    return ("def total_cost(price, yearly, years):\n"
            "    total = price                   # the purchase, once\n"
            "    for name in yearly:             # power, support, space, staff\n"
            f"        total = {line}\n"
            "    return total\n")


_T_START = _total("...")
_T = _total("total + yearly[name] * years")
_T_NO_YEARS = _total("total + yearly[name]")
_T_LAST = _total("yearly[name] * years")
_T_PLUS = _total("total + yearly[name] + years")


def _busy(line: str) -> str:
    return ("def per_busy_hour(total, gpus, years, utilization):\n"
            "    # busy: the GPU hours in which the GPUs really compute\n"
            f"    busy = {line}\n"
            "    return total / busy\n")


_B_START = _busy("...")
_B = _busy("gpus * years * 8760 * utilization")
_B_ALL = _busy("gpus * years * 8760")
_B_DIVIDE = _busy("gpus * years * 8760 / utilization")
_B_ONE_GPU = _busy("years * 8760 * utilization")
_B_DAYS = _busy("gpus * years * 365 * utilization")


def _book(line: str) -> str:
    return ("def book_values(price, years):\n"
            "    values = []                     # the book value at the end of each year\n"
            "    value = price\n"
            "    for year in range(years):\n"
            f"        value = {line}\n"
            "        values.append(value)\n"
            "    return values\n")


_K_START = _book("...")
_K = _book("value - price / years")
_K_WHOLE = _book("value - price")
_K_SHARE = _book("value - value / years")
_K_SAME = _book("price - price / years")
_K_PART = _book("price / years")

EXERCISES = {
    "total": FunctionBox(
        name="total",
        function="total_cost",
        start=_T_START,
        solution=_T,
        show=_show_number,
        compare=_same_number,
        visible=[(PRICE, _YEARLY, YEARS)],
        hidden=[(PRICE, YEARLY, 6), (100, {}, 3), (1000, {"x": 10, "y": 5}, 4), (500, {"a": 50}, 0), (0, {"a": 1.5}, 2)],
        first=[_DOTS],
        picture=total_picture,
        mistakes=[
            Mistake("no-years", wrong=_T_NO_YEARS,
                    en="`{call}` gives {got}, and it should give {want}: that counts each yearly cost once, as if the server lasted one year. For how many years does each cost come back?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo telt elke jaarlijkse post één keer mee, alsof de server één jaar meegaat. Hoeveel jaar komt elke post terug?"),
            Mistake("last-only", wrong=_T_LAST,
                    en="`{call}` gives {got}, and it should give {want}: that is only the last cost, as each round of the loop puts a new number in `total`, and the price is gone too. How do you add to the total so far?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is alleen de laatste post, want elke ronde van de loop zet een nieuw getal in `total`, en ook de prijs is weg. Hoe tel je op bij het totaal tot nu toe?"),
            Mistake("plus-years", wrong=_T_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: adding `years` adds a few dollars, not the cost of more years. Do you add or multiply by the number of years?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `years` optellen voegt een paar dollar toe, niet de kosten van meer jaren. Tel je het aantal jaren op, of vermenigvuldig je ermee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `total` grows by what each cost comes to over all the years.",
                      "nl": "Vervang de `...` zodat `total` groeit met wat elke post over alle jaren kost."},
            "arguments": {"en": "The check calls `{call}`, with a price, a dict of yearly costs and a number of years, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(price, yearly, years)`?",
                          "nl": "De check roept `{call}` aan, met een prijs, een dict met kosten per jaar en een aantal jaren, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(price, yearly, years)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `total` grow by each yearly cost times `years`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `total` met elke jaarlijkse post keer `years`?"},
            "almost": {"en": "Right for the server over 5 years. But `{call}` gives {got}, and it should give {want}. Does your function use `price`, `yearly` and `years`, and no fixed numbers?",
                       "nl": "Goed voor de server over 5 jaar. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `price`, `yearly` en `years`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return total`?"},
            "correct": {"en": "Right in all {n} cases. Over 5 years the server costs 482,560 dollars, twice its price. In the picture: how large is the price over 6 years, beside the running costs?",
                        "nl": "Goed in alle {n} gevallen. Over 5 jaar kost de server 482.560 dollar, twee keer de prijs. In het plaatje: hoe groot is de prijs over 6 jaar, naast de lopende kosten?"},
        },
    ),
    "busy": FunctionBox(
        name="busy",
        function="per_busy_hour",
        start=_B_START,
        solution=_B,
        show=_show_number,
        compare=_same_number,
        visible=[(482560, GPUS, YEARS, UTILIZATION)],
        hidden=[(8760, 1, 1, 1.0), (87600, 1, 1, 0.5), (0, 8, 5, 0.6), (482560, 8, 5, 1.0), (100000, 4, 3, 0.25)],
        first=[_DOTS],
        picture=busy_picture,
        mistakes=[
            Mistake("all-hours", wrong=_B_ALL,
                    en="`{call}` gives {got}, and it should give {want}: that spreads the total over every hour, as if the GPUs computed all the time. In which share of the hours do they really compute?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo verdeel je het totaal over elk uur, alsof de GPU's de hele tijd rekenen. In welk deel van de uren rekenen de GPU's echt?"),
            Mistake("divide", wrong=_B_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: dividing by `utilization` gives more busy hours than there are hours. Are the busy hours more or fewer than all hours?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: door te delen door `utilization` krijg je meer bezette uren dan er uren zijn. Zijn de bezette uren meer of minder dan alle uren?"),
            Mistake("one-gpu", wrong=_B_ONE_GPU,
                    en="`{call}` gives {got}, 8 times too much, and it should give {want}: those are the hours of one GPU, and the server has `gpus` of them. How many GPU hours does a year of 8 GPUs give?",
                    nl="`{call}` geeft {got}, 8 keer te veel, en het moet {want} zijn: dat zijn de uren van één GPU, en de server heeft er `gpus`. Hoeveel GPU-uren geeft een jaar van 8 GPU's?"),
            Mistake("days", wrong=_B_DAYS,
                    en="`{call}` gives {got}, 24 times too much, and it should give {want}: 365 counts the days of a year. How many hours does a year have?",
                    nl="`{call}` geeft {got}, 24 keer te veel, en het moet {want} zijn: 365 telt de dagen van een jaar. Hoeveel uur heeft een jaar?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `busy` is the number of GPU hours in which the GPUs really compute.",
                      "nl": "Vervang de `...` zodat `busy` het aantal GPU-uren is waarin de GPU's echt rekenen."},
            "arguments": {"en": "The check calls `{call}`, with a total in dollars, a number of GPUs, a number of years and a GPU utilization, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(total, gpus, years, utilization)`?",
                          "nl": "De check roept `{call}` aan, met een totaal in dollar, een aantal GPU's, een aantal jaren en een GPU utilization, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(total, gpus, years, utilization)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `busy` the GPUs times all the hours of the years, times the share in which they compute?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `busy` het aantal GPU's keer alle uren van de jaren, keer het deel waarin de GPU's rekenen?"},
            "almost": {"en": "Right for the server at 60%. But `{call}` gives {got}, and it should give {want}. Does your function use `total`, `gpus`, `years` and `utilization`, and no fixed numbers other than the hours of a year?",
                       "nl": "Goed voor de server bij 60%. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `total`, `gpus`, `years` en `utilization`, en geen vaste getallen behalve de uren van een jaar?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total / busy`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return total / busy`?"},
            "correct": {"en": "Right in all {n} cases. At 60%, a busy GPU hour costs 2.30 dollars. In the picture: from which GPU utilization is the own server cheaper than renting on demand?",
                        "nl": "Goed in alle {n} gevallen. Bij 60% kost een bezet GPU-uur 2,30 dollar. In het plaatje: vanaf welke GPU utilization is de eigen server goedkoper dan on demand huren?"},
        },
    ),
    "book": FunctionBox(
        name="book",
        function="book_values",
        start=_K_START,
        solution=_K,
        show=_show_values,
        compare=_same_list,
        visible=[(PRICE, YEARS)],
        hidden=[(PRICE, 6), (PRICE, 3), (900, 3), (100, 1), (50, 0)],
        first=[_DOTS],
        picture=book_picture,
        mistakes=[
            Mistake("whole-price", wrong=_K_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: the whole price goes off in the first year, and then again. Which part of the price goes off each year?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de hele prijs gaat er het eerste jaar af, en daarna nog eens. Welk deel van de prijs gaat er elk jaar af?"),
            Mistake("share-left", wrong=_K_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: that takes a part of what is left, so less goes off each year and the value never reaches 0. Which amount goes off each year with straight-line depreciation?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo gaat er een deel af van wat er over is, dus elk jaar minder, en de waarde komt nooit op 0. Welk bedrag gaat er bij lineaire afschrijving elk jaar af?"),
            Mistake("same-each", wrong=_K_SAME,
                    en="`{call}` gives {got}, and it should give {want}: each year starts again from `price`, so every year gets the value of the first. From which value does each year go on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk jaar begint opnieuw bij `price`, dus krijgt elk jaar de waarde van het eerste. Vanaf welke waarde gaat elk jaar verder?"),
            Mistake("part-only", wrong=_K_PART,
                    en="`{call}` gives {got}, and it should give {want}: that is the part that goes off each year, not what is left. What is left after a year?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het deel dat er elk jaar af gaat, niet wat er over is. Wat is er na een jaar over?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `value` becomes the book value at the end of each year.",
                      "nl": "Vervang de `...` zodat `value` de boekwaarde aan het eind van elk jaar wordt."},
            "arguments": {"en": "The check calls `{call}`, with a price and a number of years, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(price, years)`?",
                          "nl": "De check roept `{call}` aan, met een prijs en een aantal jaren, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(price, years)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `value` lose the same part of the price each year, until 0 is left after `years` years?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat er elk jaar hetzelfde deel van de prijs af van `value`, tot er na `years` jaar 0 over is?"},
            "almost": {"en": "Right for the server over 5 years. But `{call}` gives {got}, and it should give {want}. Does your function use `price` and `years`, and no fixed numbers?",
                       "nl": "Goed voor de server over 5 jaar. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `price` en `years`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return values`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return values`?"},
            "correct": {"en": "Right in all {n} cases. Over 5 years, 48,000 dollars go off each year. In the picture: how much a year over 6 years?",
                        "nl": "Goed in alle {n} gevallen. Over 5 jaar gaat er elk jaar 48.000 dollar af. In het plaatje: hoeveel per jaar over 6 jaar?"},
        },
    ),
}

# The lesson is done when these are correct. "util" is the choice question after the demo.
REQUIRED = ["total", "busy", "book", "util"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("total", _T_START, "empty", None),
    ("total", "", "empty", None),
    ("total", _T, "correct", None),
    ("total", _total("total + years * yearly[name]"), "correct", None),
    ("total", "def total_cost(price, yearly, years):\n    return price + years * sum(yearly.values())\n", "correct", None),
    ("total", _T_NO_YEARS, "wrong", "no-years"),
    ("total", _T_LAST, "wrong", "last-only"),
    ("total", _T_PLUS, "wrong", "plus-years"),
    ("total", "def total_cost(price, yearly, years):\n    return 482560\n", "almost", None),
    ("total", _total("total + yearly[name] * year"), "error", None),
    ("total", _total("total + yearly[name] * years + 1"), "wrong", None),
    ("total", _T.replace("def total_cost(price, yearly, years):", "def total_cost(price, yearly):"), "error", "arguments"),
    ("total", _T.replace("    return total\n", ""), "wrong", "no-return"),
    ("total", _T.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("total", _T.replace("    return total\n", "    extra = ...\n    return total\n"), "wrong", "dots-left"),
    ("total", "x = 1\n", "wrong", "no-function"),
    ("busy", _B_START, "empty", None),
    ("busy", "", "empty", None),
    ("busy", _B, "correct", None),
    ("busy", _busy("utilization * 8760 * years * gpus"), "correct", None),
    ("busy", "def per_busy_hour(total, gpus, years, utilization):\n    return total / gpus / years / 8760 / utilization\n",
     "correct", None),
    ("busy", _B_ALL, "wrong", "all-hours"),
    ("busy", _B_DIVIDE, "wrong", "divide"),
    ("busy", _B_ONE_GPU, "wrong", "one-gpu"),
    ("busy", _B_DAYS, "wrong", "days"),
    ("busy", "def per_busy_hour(total, gpus, years, utilization):\n    return " + repr(per_busy_hour(482560, 8, 5, 0.6)) + "\n",
     "almost", None),
    ("busy", _busy("gpus * years * 8760 * utilisation"), "error", None),
    ("busy", _busy("gpus * years * 8760 * utilization + 1"), "wrong", None),
    ("busy", _B.replace("def per_busy_hour(total, gpus, years, utilization):", "def per_busy_hour(total, gpus, years):"),
     "error", "arguments"),
    ("busy", _B.replace("    return total / busy\n", ""), "wrong", "no-return"),
    ("busy", _B.replace("    return total / busy\n", "    print(total / busy)\n"), "wrong", "prints"),
    ("busy", _B.replace("    return total / busy\n", "    extra = ...\n    return total / busy\n"), "wrong", "dots-left"),
    ("busy", "x = 1\n", "wrong", "no-function"),
    ("book", _K_START, "empty", None),
    ("book", "", "empty", None),
    ("book", _K, "correct", None),
    ("book", _book("value - (price / years)"), "correct", None),
    ("book", "def book_values(price, years):\n    return [price - price * (y + 1) / years for y in range(years)]\n",
     "correct", None),
    ("book", _K_WHOLE, "wrong", "whole-price"),
    ("book", _K_SHARE, "wrong", "share-left"),
    ("book", _K_SAME, "wrong", "same-each"),
    ("book", _K_PART, "wrong", "part-only"),
    ("book", "def book_values(price, years):\n    return [192000.0, 144000.0, 96000.0, 48000.0, 0.0]\n", "almost", None),
    ("book", _book("value - prices / years"), "error", None),
    ("book", _book("value - price / years + 1"), "wrong", None),
    ("book", _K.replace("def book_values(price, years):", "def book_values(price):"), "error", "arguments"),
    ("book", _K.replace("    return values\n", ""), "wrong", "no-return"),
    ("book", _K.replace("    return values\n", "    print(values)\n"), "wrong", "prints"),
    ("book", _K.replace("    return values\n", "    extra = ...\n    return values\n"), "wrong", "dots-left"),
    ("book", "x = 1\n", "wrong", "no-function"),
]
