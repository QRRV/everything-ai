# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-energy-water-minerals: per_year works out the growth per year that takes an amount from
start to end in a number of years; share_in follows the share of data centers in the world's electricity year by
year, when both grow at their own rate; and intensity works out the grams of CO2 per kWh of a grid from its mix.

Sources, read on 4 December 2026.
- International Energy Agency (IEA), Energy and AI, April 2025, as reported by Scientific American, first published
  on 10 April 2025, https://scientificamerican.com/article/ai-will-drive-doubling-of-data-center-energy-demand-by-2030:
  "data centres consumed 415 TWh in 2024", "roughly 1.5% of the world’s total electricity consumption"; data centers
  "will use 945 terawatt-hours (TWh) in 2030", "roughly equivalent to the current annual electricity consumption of
  Japan"; "servers for AI accounted for 24% of server electricity demand and 15% of total data centre energy demand
  in 2024."; "US, Europe, and China are collectively responsible for 85% of data centres’ current energy
  consumption."
- IEA, Energy and AI, as reported by DatacenterDynamics,
  https://datacenterdynamics.com/en/news/iea-data-center-energy-consumption-set-to-double-by-2030-to-945twh: to 2030,
  in the US "consumption is expected to increase by up to 240TWh, up 130 percent compared to 2024 levels"; "China is
  expected to grow by 175TWh, up 170 percent compared to 2024"; "In Europe, a 45TWh growth is projected, up 70
  percent"; renewables "account for 27 percent of the electricity consumed by data centers", natural gas "accounts
  for 26 percent", "nuclear energy holding a 15 percent share", and renewables should reach "a 50 percent share" by
  2030; CO2 "grows from 180 million tons (Mt) today to 300Mt in the Base Case by 2035"; data centers make up "around
  10 percent of global electricity demand growth by 2030, which is less than industrial motors".
- IEA, Energy and AI: AI and energy security, 2025, https://www.iea.org/reports/energy-and-ai/ai-and-energy-security:
  data centers need minerals "such as copper, aluminium, silicon, gallium, rare earth elements and battery
  minerals"; "data centre demand for gallium could equal up to 10% of today’s supply" in 2030, and "China accounts
  for 95% of gallium refining"; "grid constraints could delay around 20% of global data centre capacity planned for
  construction by 2030".
- IEA, Key questions on energy and AI, 2026, executive summary,
  https://iea.org/reports/key-questions-on-energy-and-ai/executive-summary: the electricity of data centers "grew by
  17% in 2025", "roughly doubling from 485 TWh in 2025 to 950 TWh in 2030", "accounting for around 3% of global
  electricity demand by that date"; "Electricity consumption from AI-focused data centres grew even faster, surging
  50% in 2025."; the emissions of data centers reach "around 350 million tonnes in 2035", "about 2% of global
  electricity sector emissions by that date".
- IEA, news, 2026,
  https://iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions:
  the tech sector "accounted for around 40% of all corporate power purchase agreements for renewables signed in
  2025".
- Ember, Global Electricity Review 2025, last changed on 13 April 2026,
  https://ember-energy.org/latest-insights/global-electricity-review-2025/global-electricity-trends/: "Global
  electricity demand increased by 4% (+1,172 TWh) in 2024."; "Emissions intensity dropped by 2.3% to 473 grams of CO2
  per kilowatt hour (gCO2/kWh)"; in 2024 coal gave 34.4%, gas 22%, hydropower 14.3%, nuclear 9%, wind 8.1% and solar
  6.9% of the world's electricity, and coal fell "from 40.8% in 2007 to 34.4% in 2024"; "The share of fossil sources
  declined to 59.1% in 2024".
- Ember, European Electricity Review 2025, 2024 at a glance, last changed on 13 April 2026,
  https://ember-energy.org/latest-insights/european-electricity-review-2025/2024-at-a-glance/: in 2024 nuclear gave
  24%, wind 17%, gas 16%, hydro 13%, solar 11% and coal 9.8% of the EU's electricity; "renewables accounted for
  nearly half (47%) of EU power generation".
- IPCC, Climate Change 2014: Mitigation of Climate Change, Annex III, table A.III.2, as given on Wikipedia, Life-cycle
  greenhouse gas emissions of energy sources,
  https://en.wikipedia.org/wiki/Life-cycle_greenhouse_gas_emissions_of_energy_sources: the medians in grams of CO2
  equivalent per kWh over the life of a plant: coal 820, gas in a combined cycle 490, solar on a large scale 48,
  hydropower 24, nuclear 12, onshore wind 11 and offshore wind 12.
- RTE, Annual electricity review 2025, greenhouse gas emissions, April 2026,
  https://analysesetdonnees.rte-france.com/en/annual-review-2025/ghg-emissions: France "with 19.6 gCO2e per kWh
  generated in 2025, well ahead of most other countries"; "the average in the European Union (plus Switzerland, Norway
  and the United Kingdom) is 175 gCO2e per kWh"; over the life cycle in France, coal 941 and gas in a combined
  cycle 389 grams per kWh.
- CBS, Energie- en emissiefactoren elektriciteit, update 2024, 5 December 2025,
  https://www.cbs.nl/nl-nl/achtergrond/2025/49/energie-en-emissiefactoren-elektriciteit-update-2024: the CO2 of
  Dutch electricity fell in 2024 to 0.20 kg per kWh, 200 grams.
- Down To Earth, 28 August 2026, on estimates of Rystad Energy,
  https://www.downtoearth.org.in/science-technology/data-centre-water-consumption-could-triple-to-644-billion-litres-by-2030:
  "data centres consumed 222 billion litres of water directly for cooling in 2025", which "could nearly triple to
  just under 644 billion litres by 2030"; "These figures only capture direct cooling-water consumption".
- The Business Standard, 6 June 2026, on a report of the United Nations University Institute for Water, Environment
  and Health (UNU-INWEH),
  https://www.tbsnews.net/tech/ai-data-centres-could-use-much-water-13-billion-people-2030-un-report-1455656: with
  the water used to make the electricity, the water footprint of data centers "could reach 9.3 trillion litres" in
  2030, as much as "the annual domestic water needs of 1.3 billion people".

The growth per year is worked out from the sources' amounts, not given by them. The medians of the IPCC count the
whole life of a plant and are the same for every country; Ember counts the CO2 that the world's plants emit, which is
why the world's mix gives 399 grams per kWh here and 473 at Ember. The rows of a mix leave out the other sources,
5.3% of the world's electricity and 9.2% of the EU's, so their grams are left out too. The values of the learner in
the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-energy-water-minerals"
LANGS = ("en", "nl")

# The electricity of the world's data centers in TWh, by the IEA: 2024 and the expectation for 2030 from Energy and
# AI (2025), and 2025 and the new expectation for 2030 from Key questions on energy and AI (2026).
TWH_2024 = 415
TWH_2030 = 945
TWH_2025 = 485
TWH_2030_NEW = 950
SHARE = 1.5            # data centers in 2024, in percent of the world's electricity (IEA)
WORLD_GROWTH = 0.04    # the growth of the world's electricity in 2024 (Ember)
GROWTH = 0.147         # the growth per year of data centers from 2024 to 2030, worked out with per_year, rounded
CO2 = 180              # the CO2 of data centers in 2024, in millions of tonnes (IEA)
# The growth of data centers from 2024 to 2030 by region, as the IEA expects it, in percent.
REGIONS = [("US", 130), ("China", 170), ("Europe", 70)]
# The mix of a grid: each row holds a source, its share of the grid's electricity in percent, and its grams of CO2
# equivalent per kWh over the life of a plant, the medians of the IPCC (2014). The world's mix and the EU's in 2024
# are Ember's, in the same order; the rows leave out the other sources, 5.3% of the world's electricity and 9.2% of
# the EU's.
WORLD = [("coal", 34.4, 820), ("gas", 22, 490), ("hydro", 14.3, 24), ("nuclear", 9, 12), ("wind", 8.1, 11),
         ("solar", 6.9, 48)]
EU = [("coal", 9.8, 820), ("gas", 16, 490), ("hydro", 13, 24), ("nuclear", 24, 12), ("wind", 17, 11),
      ("solar", 11, 48)]
FOSSIL = {"coal", "gas"}
# two mixes made up for the check, each adding up to 100%
_COAL_GAS = [("coal", 60, 820), ("gas", 40, 490)]
_WIND_SOLAR = [("wind", 50, 11), ("solar", 50, 48)]
WATER_2025 = 222      # billions of liters of water for cooling in 2025 (Rystad Energy)
WATER_2030 = 644      # the same in 2030, in Rystad Energy's central case
GALLIUM = 95          # China's share of gallium refining, in percent (IEA)


def per_year(start, end, years):
    return (end / start) ** (1 / years) - 1


def share_in(share, dc_rate, world_rate, years):
    for year in range(years):
        share = share * (1 + dc_rate) / (1 + world_rate)
    return share


def intensity(mix):
    grams = 0
    for source, share, per_kwh in mix:
        grams = grams + share / 100 * per_kwh
    return grams


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "growth": round(per_year(TWH_2024, TWH_2030, 6), 4),             # 0.147: 14.7% a year from 2024 to 2030
        "growth_new": round(per_year(TWH_2025, TWH_2030_NEW, 5), 4),     # 0.1439 from 2025 to 2030
        "growth_2025": round(per_year(TWH_2024, TWH_2025, 1), 4),        # 0.1687 from 2024 to 2025
        "us": round(per_year(100, 100 + 130, 6), 4),                     # 0.1489
        "china": round(per_year(100, 100 + 170, 6), 4),                  # 0.1798
        "europe": round(per_year(100, 100 + 70, 6), 4),                  # 0.0925
        "share_2030": round(share_in(SHARE, GROWTH, WORLD_GROWTH, 6), 2),   # 2.7% of the world's electricity
        "share_same": round(share_in(SHARE, GROWTH, GROWTH, 6), 2),         # 1.5: the same growth, the same share
        "share_2034": round(share_in(SHARE, GROWTH, WORLD_GROWTH, 10), 2),  # 3.99
        "world": round(intensity(WORLD), 1),                              # 398.6 grams per kWh
        "eu": round(intensity(EU), 1),                                    # 171.9
        "world_rows": round(sum(r[1] for r in WORLD), 1),                 # 94.7% of the world's electricity
        "eu_rows": round(sum(r[1] for r in EU), 1),                       # 90.8% of the EU's
        "world_mt": round(TWH_2024 * intensity(WORLD) / 1000),            # 165 million tonnes for 415 TWh
        "eu_mt": round(TWH_2024 * intensity(EU) / 1000),                  # 71
        "nl_mt": round(TWH_2024 * 200 / 1000),                            # 83 at the 200 grams of CBS
        "water_times": round(WATER_2030 / WATER_2025, 1),                 # 2.9
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_MONO = "var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", font: str = "") -> str:
    family = f"font-family:{font};" if font else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{family}font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "", rx: float = 3) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{rx:.0f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)", width: float = 1.2,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


IDEA_TEXT = {
    "en": {
        "title": "Data centers: electricity, CO2, water and minerals",
        "power": "Electricity of the world's data centers, in TWh (IEA)",
        "years": ("2024", "2025", "2030, expected"),
        "growth": "{n}% a year from 2024 to 2030; 945 TWh is about what Japan uses now",
        "mix": "Mix of the grid in 2024, and grams of CO2 per kWh (IPCC medians)",
        "world": "World",
        "eu": "EU",
        "grams": "{n} g",
        "legend": "From the left: coal, gas, hydro, nuclear, wind, solar; dashed: the rest",
        "water": "Water for cooling: {a} billion liters in 2025, up to {b} in 2030",
        "gallium": "Gallium for chips: China refines {n}% of it",
        "source": ("IEA 2025 and 2026, Ember, IPCC 2014, Rystad Energy;",
                   "read on 4 December 2026."),
        "alt": "Three parts. The world's data centers used 415 TWh of electricity in 2024 and 485 in 2025, and the IEA "
               "expects 945 in 2030: {growth}% a year. In 2024 the world's grid gave {world} grams of CO2 per kWh by "
               "the medians of the IPCC, the EU's {eu}; the bars show the share of each source. Data centers used "
               "222 billion liters of water for cooling in 2025, up to 644 in 2030, and China refines 95% of the "
               "gallium for chips.",
    },
    "nl": {
        "title": "Datacenters: stroom, CO2, water en mineralen",
        "power": "Stroom van de datacenters van de wereld, in TWh (IEA)",
        "years": ("2024", "2025", "2030, verwacht"),
        "growth": "{n}% per jaar tot 2030; 945 TWh is ongeveer wat Japan nu gebruikt",
        "mix": "Mix van het stroomnet in 2024, en gram CO2 per kWh (IPCC-medianen)",
        "world": "Wereld",
        "eu": "EU",
        "grams": "{n} g",
        "legend": "Van links: kolen, gas, waterkracht, kernenergie, wind, zon; gestippeld: de rest",
        "water": "Water voor koeling: {a} miljard liter in 2025, tot {b} in 2030",
        "gallium": "Gallium voor chips: China raffineert {n}% ervan",
        "source": ("IEA 2025 en 2026, Ember, IPCC 2014, Rystad Energy;",
                   "gelezen op 4 december 2026."),
        "alt": "Drie delen. De datacenters van de wereld gebruikten 415 TWh stroom in 2024 en 485 in 2025, en het "
               "IEA verwacht 945 in 2030: {growth}% per jaar. In 2024 gaf het stroomnet van de wereld {world} gram "
               "CO2 per kWh volgens de medianen van het IPCC, dat van de EU {eu}; de balken tonen het aandeel van elke "
               "bron. Datacenters gebruikten in 2025 222 miljard liter water voor koeling, tot 644 in 2030, en China "
               "raffineert 95% van het gallium voor chips.",
    },
}
# the names of the sources in the bars of a mix
SOURCES = {"en": {"coal": "coal", "gas": "gas", "hydro": "hydro", "nuclear": "nuclear", "wind": "wind",
                  "solar": "solar"},
           "nl": {"coal": "kolen", "gas": "gas", "hydro": "water", "nuclear": "kern", "wind": "wind",
                  "solar": "zon"}}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def _mix_bar(y: float, mix: list, lang: str, x0: float = 8.0, width: float = 240.0) -> list:
    """A mix as one bar of height 14: a part for each row as wide as its share, coal and gas filled, the other sources
    framed on a light ground, with the source and its share inside when they fit. The rows left out are the empty end
    of the bar."""
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts, x = [_rect(x0, y, width, 14, "none", ink3, "2 2", rx=1)], x0
    for source, share, _ in mix:
        w = share / 100 * width
        fossil = source in FOSSIL
        parts.append(_rect(x, y, w, 14, "var(--ea-line)" if fossil else "var(--ea-inset)", ink2 if fossil else ink,
                           rx=1))
        name = SOURCES[lang].get(source, source)
        text_ = f"{name} {_num(share, 1 if share % 1 else 0, lang)}"
        if len(text_) * 4.6 + 4 > w:
            text_ = _num(share, 0, lang) if len(_num(share, 0, lang)) * 4.6 + 4 <= w else ""
        if text_:
            parts.append(_t(x + w / 2, y + 10, text_, 8, 700 if fossil else 500, ink, "middle"))
        x += w
    return parts


def idea_picture(lang) -> str:
    """The electricity of the world's data centers in 2024, 2025 and 2030 as bars; the world's mix and the EU's in
    2024 as bars of their sources with the grams of CO2 per kWh they give; the water for cooling and the refining of
    gallium in a line each."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    f = numbers()
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700),
             _t(8, 34, w["power"], 8.5, 700, ink2)]
    for i, (year, v) in enumerate(zip(w["years"], (TWH_2024, TWH_2025, TWH_2030))):
        y = 40 + i * 17
        bar = v / TWH_2030 * 180
        parts += [_t(8, y + 9, year, 8.5, 500, ink2),
                  _rect(84, y, bar, 12, "var(--ea-line)", ink2, "4 2" if i == 2 else "", rx=1),
                  _t(84 + bar + 4, y + 9, _num(v, 0, lang), 8.5, 700, ink)]
    parts += [_t(8, 103, w["growth"].format(n=_num(f["growth"] * 100, 1, lang)), 8.5, 700),
              _line(8, 114, 322, 114, ink3, 0.6),
              _t(8, 130, w["mix"], 8.5, 700, ink2)]
    for i, (label, mix, value) in enumerate(((w["world"], WORLD, f["world"]), (w["eu"], EU, f["eu"]))):
        y = 138 + i * 22
        parts += [_t(8, y + 10, label, 8.5, 700, ink2)]
        parts += _mix_bar(y, mix, lang, x0=48.0, width=232.0)
        parts.append(_t(322, y + 10, w["grams"].format(n=_num(round(value), 0, lang)), 8.5, 700, ink, "end"))
    parts += [_t(8, 192, w["legend"], 8, 500, ink2),
              _line(8, 202, 322, 202, ink3, 0.6),
              _t(8, 218, w["water"].format(a=WATER_2025, b=WATER_2030), 8.5, 700),
              _rect(8, 224, WATER_2025 / WATER_2030 * 314, 8, "var(--ea-line)", ink2, rx=1),
              _rect(8, 235, 314, 8, "var(--ea-line)", ink2, "4 2", rx=1),
              _t(8, 260, w["gallium"].format(n=GALLIUM), 8.5, 700),
              _t(8, 284, w["source"][0], 8, 500, ink3), _t(8, 295, w["source"][1], 8, 500, ink3)]
    alt = w["alt"].format(growth=_num(f["growth"] * 100, 1, lang), world=_num(f["world"], 1, lang),
                          eu=_num(f["eu"], 1, lang))
    return _svg(304, alt, parts)
_STOPPED = object()   # what _call gives for a function that stopped with an error
PICTURE_SECONDS = 3   # what the learner's function gets for each picture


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


# ======== the pictures of the learner's functions =======================================================================

YOURS_TEXT = {
    "en": {
        "yours": {"per_year": "your per_year", "share_in": "your share_in", "intensity": "your intensity"},
        "alt": {"per_year": "For seven growths, the growth per year your per_year gives: {rows}.",
                "share_in": "For the years 2025 to 2030, the share of data centers your share_in gives: {rows}.",
                "intensity": "For four mixes, the grams of CO2 per kWh your intensity gives: {rows}."},
        "per_year": {
            "title": "Your per_year, for seven growths",
            "intro": "For each row, where it starts, where it ends and in how many years, then the growth per year "
                     "your `per_year` gives, and the course's. The regions start at 100 and end at 100 plus the "
                     "growth the IEA expects to 2030; the last row is the share of coal in the world's electricity, "
                     "from 2007 to 2024.",
            "none": "No picture yet: once your function gives a number for each row, it appears here.",
            "right": "Right: data centers grow 14.7% a year from 2024 to 2030, and 14.4% from 2025 by the newer "
                     "numbers; China 18% a year and Europe 9.2%, while the share of coal fell 1% a year. How many "
                     "years does a doubling take at 14.7%?",
            "simple": "Your values share the growth out evenly over the years, and are too large: each year grows on "
                      "top of the year before. Which number, multiplied by itself `years` times, gives "
                      "`end / start`?",
            "no_minus": "Your values are factors, such as 1.147, not growths, such as 0.147. What do you take off?",
            "percent": "Your values are in percent, such as 14.7, and the check asks for fractions, such as 0.147. "
                       "What do you leave out?",
            "abs": "Your value for the share of coal is positive, though the share fell. What does your function do "
                   "with a fall?",
            "off": "Some values differ from the course's. Do you take the root of `end / start` with "
                   "`** (1 / years)`, and take 1 off?",
            "elsewhere": "Right for these rows, but not for every case of the check. Does your `per_year` work for any "
                         "start, end and number of years?",
            "rows": {"all_6": "all, 2024-2030", "all_5": "all, 2025-2030", "all_1": "all, 2024-2025",
                     "us": "US, +130%", "china": "China, +170%", "europe": "Europe, +70%",
                     "coal": "share of coal"},
            "start": "start",
            "end": "end",
            "years": "years",
            "mine": "yours",
            "course": "course",
            "count": "{n} of 7 values right",
        },
        "share_in": {
            "title": "Your share_in, year by year",
            "intro": "From 1.5% in 2024, with data centers growing 14.7% a year and the world's electricity 4%, the "
                     "share of data centers in each year to 2030 that your `share_in` gives, and the course's. The "
                     "last row lets the world grow 14.7% too.",
            "none": "No picture yet: once your function gives a number for each year, it appears here.",
            "right": "Right: the share grows from 1.5% to 2.7% in 2030, and when the world grows as fast as data "
                     "centers, it stays 1.5%. Why does the share grow more slowly than the electricity of data "
                     "centers itself?",
            "diff": "Your values grow a little too fast: you add the difference of the rates, and a share divides. "
                    "What do you divide `(1 + dc_rate)` by?",
            "own": "Your values grow as fast as data centers: the world's electricity stays the same. Where does "
                   "`world_rate` come in?",
            "upside": "Your values shrink, though data centers grow faster than the world: the rates are swapped. "
                      "Which growth goes on top?",
            "fixed": "Every year shows the share of 2030: your loop always runs six times. Which name holds the "
                     "number of years?",
            "off": "Some values differ from the course's. Does each year multiply `share` by `1 + dc_rate` and divide "
                   "it by `1 + world_rate`?",
            "elsewhere": "Right for these years, but not for every case of the check. Does your `share_in` work for "
                         "any share, rates and number of years?",
            "same": "2030, world too",
            "year": "year",
            "dc": "data centers",
            "world": "world",
            "mine": "yours",
            "course": "course",
            "iea": "The IEA expects around 3% in 2030.",
            "count": "{n} of 7 values right",
        },
        "intensity": {
            "title": "Your intensity, for four mixes",
            "intro": "For each mix, a bar with a part for each source, as wide as its share: coal and gas filled, the "
                     "other sources framed, the rest of the grid dashed. On the right, the grams of CO2 per kWh "
                     "your `intensity` gives, and the course's.",
            "none": "No picture yet: once your function gives a number for each mix, it appears here.",
            "right": "Right: the world's mix gives about 399 grams of CO2 per kWh and the EU's about 172, so the 415 "
                     "TWh of 2024 give about 165 million tons at the world's mix and 71 at the EU's. Why does Ember "
                     "count 473 grams for the world?",
            "percent": "Your values are a hundred times too large: `share` is in percent. What do you divide it by?",
            "factors": "Your values add up the grams of every source, as if each gave all the electricity. How much "
                       "of the electricity does a source give?",
            "shares": "Your values add up the shares, and the grams do not come in. What do you multiply the part of "
                      "a source by?",
            "mean": "Your values are right for the two mixes that add up to 100%, but too large for the world and the "
                    "EU: you divide by the sum of the shares. What happens to the rest of the grid?",
            "off": "Some values differ from the course's. Does each row add `share / 100` times its `per_kwh`?",
            "elsewhere": "Right for these mixes, but not for every case of the check. Does your `intensity` work for "
                         "any mix?",
            "rows": {"world": "C.WORLD", "eu": "C.EU", "coal_gas": "60% coal, 40% gas",
                     "wind_solar": "half wind, half solar"},
            "mine": "yours",
            "course": "course",
            "count": "{n} of 4 values right",
        },
    },
    "nl": {
        "yours": {"per_year": "jouw per_year", "share_in": "jouw share_in", "intensity": "jouw intensity"},
        "alt": {"per_year": "Voor zeven groeicijfers de groei per jaar die jouw per_year geeft: {rows}.",
                "share_in": "Voor de jaren 2025 tot 2030 het aandeel van datacenters dat jouw share_in geeft: {rows}.",
                "intensity": "Voor vier mixen de gram CO2 per kWh die jouw intensity geeft: {rows}."},
        "per_year": {
            "title": "Jouw per_year, voor zeven groeicijfers",
            "intro": "Voor elke rij het begin, het eind en het aantal jaren, en dan de groei per jaar die jouw "
                     "`per_year` geeft, en de uitkomst van de course. De regio's beginnen bij 100 en eindigen bij 100 plus de "
                     "groei die het IEA tot 2030 verwacht; de laatste rij is het aandeel van kolen in de stroom van de "
                     "wereld, van 2007 tot 2024.",
            "none": "Nog geen afbeelding: zodra je functie voor elke rij een getal geeft, verschijnt de afbeelding hier.",
            "right": "Goed: datacenters groeien van 2024 tot 2030 14,7% per jaar, en vanaf 2025 volgens de nieuwere "
                     "cijfers 14,4%; China 18% per jaar en Europa 9,2%, terwijl het aandeel van kolen 1% per jaar "
                     "daalde. Hoeveel jaar duurt een verdubbeling bij 14,7%?",
            "simple": "Je waarden verdelen de groei gelijk over de jaren, en zijn te groot: elk jaar groeit bovenop "
                      "het voorgaande jaar. Welk getal geeft `end / start` als je het `years` keer met zichzelf "
                      "vermenigvuldigt?",
            "no_minus": "Je waarden zijn factoren, zoals 1,147, geen groeicijfers, zoals 0,147. Wat haal je eraf?",
            "percent": "Je waarden zijn in procenten, zoals 14,7, en de check vraagt fracties, zoals 0,147. Wat laat je "
                       "weg?",
            "abs": "Je waarde voor het aandeel van kolen is positief, terwijl het aandeel daalde. Wat doet je functie "
                   "met een daling?",
            "off": "Sommige waarden wijken af van de uitkomst van de course. Neem je de wortel van `end / start` met "
                   "`** (1 / years)`, en haal je er 1 af?",
            "elsewhere": "Goed voor deze rijen, alleen niet voor elk geval van de check. Werkt je `per_year` voor elk "
                         "begin, elk eind en elk aantal jaren?",
            "rows": {"all_6": "alle, 2024-2030", "all_5": "alle, 2025-2030", "all_1": "alle, 2024-2025",
                     "us": "VS, +130%", "china": "China, +170%", "europe": "Europa, +70%",
                     "coal": "aandeel kolen"},
            "start": "begin",
            "end": "eind",
            "years": "jaren",
            "mine": "jouw",
            "course": "course",
            "count": "{n} van de 7 waarden goed",
        },
        "share_in": {
            "title": "Jouw share_in, jaar na jaar",
            "intro": "Vanaf 1,5% in 2024, als datacenters 14,7% per jaar groeien en de stroom van de wereld 4%, het "
                     "aandeel van datacenters in elk jaar tot 2030 dat jouw `share_in` geeft, en dat van de course. "
                     "De laatste rij laat ook de wereld 14,7% groeien.",
            "none": "Nog geen afbeelding: zodra je functie voor elk jaar een getal geeft, verschijnt de afbeelding hier.",
            "right": "Goed: het aandeel groeit van 1,5% naar 2,7% in 2030, en als de wereld net zo snel groeit als "
                     "de datacenters, blijft het 1,5%. Waarom groeit het aandeel langzamer dan de stroom van de "
                     "datacenters zelf?",
            "diff": "Je waarden groeien iets te snel: je telt het verschil van de groeicijfers op, en een aandeel is "
                    "een deling. Waardoor deel je `(1 + dc_rate)`?",
            "own": "Je waarden groeien even snel als de datacenters: de stroom van de wereld blijft gelijk. Waar doet "
                   "`world_rate` mee?",
            "upside": "Je waarden krimpen, terwijl datacenters sneller groeien dan de wereld: de groeicijfers staan "
                      "omgekeerd. Welke groei komt boven de streep?",
            "fixed": "Elk jaar toont het aandeel van 2030: je herhaling gaat altijd zes keer rond. Welke naam bevat "
                     "het aantal jaren?",
            "off": "Sommige waarden wijken af van de uitkomst van de course. Vermenigvuldigt elk jaar `share` met "
                   "`1 + dc_rate` en deelt het door `1 + world_rate`?",
            "elsewhere": "Goed voor deze jaren, alleen niet voor elk geval van de check. Werkt je `share_in` voor elk "
                         "aandeel, elke groei en elk aantal jaren?",
            "same": "2030, wereld ook",
            "year": "jaar",
            "dc": "datacenters",
            "world": "wereld",
            "mine": "jouw",
            "course": "course",
            "iea": "Het IEA verwacht ongeveer 3% in 2030.",
            "count": "{n} van de 7 waarden goed",
        },
        "intensity": {
            "title": "Jouw intensity, voor vier mixen",
            "intro": "Voor elke mix een balk met een deel voor elke bron, zo breed als het aandeel: kolen en gas "
                     "gevuld, de andere bronnen omlijnd, de rest van het stroomnet gestippeld. Rechts de gram CO2 per "
                     "kWh die jouw `intensity` geeft, en de uitkomst van de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elke mix een getal geeft, verschijnt de afbeelding hier.",
            "right": "Goed: de mix van de wereld geeft ongeveer 399 gram CO2 per kWh en de mix van de EU ongeveer 172: "
                     "de 415 TWh van 2024 geven ongeveer 165 miljoen ton bij de mix van de wereld en 71 bij de mix "
                     "van de EU. Waarom telt Ember 473 gram voor de wereld?",
            "percent": "Je waarden zijn honderd keer te groot: `share` is in procenten. Waardoor deel je het?",
            "factors": "Je waarden tellen de grammen van elke bron op, alsof elke bron alle stroom gaf. Hoeveel van de "
                       "stroom geeft een bron?",
            "shares": "Je waarden tellen de aandelen op, en de grammen doen niet mee. Waarmee vermenigvuldig je het "
                      "deel van een bron?",
            "mean": "Je waarden kloppen voor de twee mixen die optellen tot 100%, alleen zijn de waarden te groot voor de "
                    "wereld en de EU: je deelt door de som van de aandelen. Wat gebeurt er met de rest van het "
                    "stroomnet?",
            "off": "Sommige waarden wijken af van de uitkomst van de course. Telt elke rij `share / 100` keer de eigen "
                   "`per_kwh` op?",
            "elsewhere": "Goed voor deze mixen, alleen niet voor elk geval van de check. Werkt je `intensity` voor elke "
                         "mix?",
            "rows": {"world": "C.WORLD", "eu": "C.EU", "coal_gas": "60% kolen, 40% gas",
                     "wind_solar": "half wind, half zon"},
            "mine": "jouw",
            "course": "course",
            "count": "{n} van de 4 waarden goed",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _same_values(a, b) -> bool:
    """The same value, the way the check compares: 9 and 9.0 are the same, and so are two lists of the same pairs."""
    return check.same_value(a, b)


def _shown(v):
    """{got} and {want} in a message, with their own backticks, as Python writes the value; a float rounded to four
    decimals, so that 488.12000000000006 shows as 488.12, and a whole float as a whole number."""
    if isinstance(v, float) and math.isfinite(v):
        v = round(v, 4) + 0.0
        v = int(v) if v.is_integer() else v
    return f"`{_written(v)}`"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same_values(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _number_cell(x: float, y: float, text_: str, good: bool, w: float = 24.0) -> list:
    """The learner's value in a cell, in the colors of a model's answer: blue when right, purple with a dashed
    outline when it differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = [_rect(x, y, w, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss, rx=2),
           _t(x + w / 2, y + 8.5, text_, 8, 700, _PRED_TEXT if good else _COLORS[1], "middle")]
    if not good:
        out.append(_rect(x - 2, y - 2, w + 4, 15, "none", ink, "2 1.5", rx=3))
    return out


def _cut(text_: str, n: int = 6) -> str:
    """A value of the learner's in a small cell: at most n characters, cut with an ellipsis."""
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def _wrap(text_: str, width: int = 64, lines: int = 2) -> list:
    """text_ in lines of at most `width` characters, broken at spaces; at most `lines` lines, the last one cut with
    an ellipsis when more is left."""
    out, line = [], ""
    for word in text_.split(" "):
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    out.append(line)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][:width - 1] + "…"
    return [x[:width] for x in out]


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(str(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


def _variant(code: str, name: str):
    """A known wrong version of an exercise, as a function, for the notes under a picture."""
    names = {}
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _value_text(v, lang: str, digits: int) -> str:
    """A value of the learner's in a small cell: a number with the digits of its column, anything else as Python
    writes it, cut short."""
    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and abs(v) < 1e9:
        return _cut(_num(v, digits, lang), 10)
    return _cut(_written(v), 10)


def _cells(w, lang: str, heads: list, rows: list, got: list, course: list, digits: int) -> tuple:
    """A table: a name and up to three numbers of the course for each row, the learner's value in a cell, blue where
    it is the course's and purple where not, and the course's value. Gives the parts, the number of right values and
    the alt rows."""
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts = [_t(x, 36, head, 8, 500, ink3, "end") for x, head in zip((128, 162, 194), heads)]
    parts += [_t(234, 36, w["mine"], 8, 500, ink3, "middle"), _t(322, 36, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, ((label, *columns), v, c) in enumerate(zip(rows, got, course)):
        y = 44 + i * 17
        good = _same_values(v, c) and not isinstance(v, bool)
        right_ += good
        shown = _value_text(v, lang, digits)
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink2))
        parts += [_t(x, y + 8.5, text_, 8.5, 500, ink2, "end") for x, text_ in zip((128, 162, 194), columns)]
        parts += _number_cell(204, y, shown, good, 60.0)
        parts.append(_t(322, y + 8.5, _num(c, digits, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {shown}")
    return parts, right_, alt_rows


def _short(x, lang: str) -> str:
    """A number of a row as the text writes it, without decimals when it is whole."""
    return _num(x, 0, lang) if float(x).is_integer() else _num(x, 1, lang)


# per_year: the growths of the picture, with where they start, where they end and in how many years
_PY_ROWS = [("all_6", TWH_2024, TWH_2030, 6), ("all_5", TWH_2025, TWH_2030_NEW, 5), ("all_1", TWH_2024, TWH_2025, 1),
            ("us", 100, 230, 6), ("china", 100, 270, 6), ("europe", 100, 170, 6), ("coal", 40.8, 34.4, 17)]


def per_year_picture(seen) -> str:
    """For the growth of data centers in three periods and three regions, and the falling share of coal, the growth
    per year the learner's per_year gives, blue where it is the course's and purple where not, next to the
    course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["per_year"]
    fn = _fn(seen)
    got = _call(lambda: [fn(a, b, n) for _, a, b, n in _PY_ROWS]) if fn else None
    if type(got) is not list or any(v is None for v in got):
        return _none(w)
    course = [per_year(a, b, n) for _, a, b, n in _PY_ROWS]
    rows = [(w["rows"][k], _short(a, lang), _short(b, lang), str(n)) for k, a, b, n in _PY_ROWS]
    parts, right_, alt_rows = _cells(w, lang, [w["start"], w["end"], w["years"]], rows, got, course, 4)
    off = right_ < len(_PY_ROWS)
    height = _foot(w, parts, 44 + len(_PY_ROWS) * 17 + 4, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "per_year")(a, b, n) for _, a, b, n in _PY_ROWS]
                          for name, code in (("simple", _PY_SIMPLE), ("no_minus", _PY_NO_MINUS),
                                             ("percent", _PY_PERCENT), ("abs", _PY_ABS))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, per_year):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("per_year", lang, parts, height, off, alt_rows, note_)


# share_in: the years 2025 to 2030 from 1.5% in 2024, and 2030 with the world growing as fast as data centers
_SH_ROWS = [(str(2024 + k), GROWTH, WORLD_GROWTH, k) for k in range(1, 7)] + [("same", GROWTH, GROWTH, 6)]


def share_in_picture(seen) -> str:
    """For each year from 2025 to 2030, and for 2030 with the world growing as fast, the share of data centers in
    the world's electricity the learner's share_in gives, blue where it is the course's and purple where not, next to
    the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["share_in"]
    fn = _fn(seen)
    got = _call(lambda: [fn(SHARE, d, r, n) for _, d, r, n in _SH_ROWS]) if fn else None
    if type(got) is not list or any(v is None for v in got):
        return _none(w)
    course = [share_in(SHARE, d, r, n) for _, d, r, n in _SH_ROWS]
    rows = [(w["same"] if k == "same" else k, f"{_num(d * 100, 1, lang)}%", f"{_num(r * 100, 1, lang)}%")
            for k, d, r, _ in _SH_ROWS]
    parts, right_, alt_rows = _cells(w, lang, [w["dc"], w["world"]], rows, got, course, 2)
    y = 44 + len(_SH_ROWS) * 17 + 6
    parts.append(_t(8, y + 8, w["iea"], 8.5, 500, _COLORS[3]))
    off = right_ < len(_SH_ROWS)
    height = _foot(w, parts, y + 16, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "share_in")(SHARE, d, r, n) for _, d, r, n in _SH_ROWS]
                          for name, code in (("diff", _SH_DIFF), ("own", _SH_OWN), ("upside", _SH_UPSIDE),
                                             ("fixed", _SH_FIXED))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, share_in):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("share_in", lang, parts, height, off, alt_rows, note_)


# intensity: the mixes of the picture, by their names
_IN_ROWS = [("world", WORLD), ("eu", EU), ("coal_gas", _COAL_GAS), ("wind_solar", _WIND_SOLAR)]


def intensity_picture(seen) -> str:
    """For the world's mix and the EU's in 2024 and the two mixes of the check, a bar with a part for each source;
    on the right the grams of CO2 per kWh the learner's intensity gives, blue where it is the course's and purple
    where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["intensity"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(m)) for _, m in _IN_ROWS]) if fn else None
    if type(got) is not list or any(v is None for v in got):
        return _none(w)
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts = [_t(262, 34, w["mine"], 8, 500, ink3, "middle"), _t(322, 34, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, ((key, mix), v) in enumerate(zip(_IN_ROWS, got)):
        y = 44 + i * 38
        c = intensity(mix)
        good = _same_values(v, c) and not isinstance(v, bool)
        right_ += good
        shown = _value_text(v, lang, 1)
        code_ = key in ("world", "eu")
        parts.append(_t(8, y, w["rows"][key], 8.5, 700, ink2, "start", _MONO if code_ else ""))
        parts += _mix_bar(y + 6, mix, lang, x0=8.0, width=224.0)
        parts += _number_cell(240, y + 7.5, shown, good, 44.0)
        parts.append(_t(322, y + 16, _num(c, 1, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{w['rows'][key]}: {shown}")
    off = right_ < len(_IN_ROWS)
    height = _foot(w, parts, 44 + len(_IN_ROWS) * 38 - 8, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "intensity")(copy.deepcopy(m)) for _, m in _IN_ROWS]
                          for name, code in (("percent", _IN_PERCENT), ("factors", _IN_FACTORS),
                                             ("shares", _IN_SHARES), ("mean", _IN_MEAN))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, intensity):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("intensity", lang, parts, height, off, alt_rows, note_)
def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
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

# ======== the exercises ===============================================================================================

class Named:
    """A list or dict of the lesson's, written in the check's messages by its name, such as C.BOARD; the learner's
    function gets its own plain copy."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _written(value) -> str:
    """A value as Python writes it, with double quotes, and the names of a set from A to Z, so that a message reads
    the same in every run."""
    if isinstance(value, (set, frozenset)):
        return "{" + ", ".join(_written(v) for v in sorted(value)) + "}" if value else "set()"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{_written(k)}: {_written(v)}" for k, v in value.items()) + "}"
    if isinstance(value, list):
        return "[" + ", ".join(_written(v) for v in value) + "]"
    if isinstance(value, tuple):
        return "(" + ", ".join(_written(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    return repr(value).replace("'", '"')


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}
_WORLD = Named(WORLD, "C.WORLD")
_EU = Named(EU, "C.EU")


def _named(value) -> Named:
    """A mix made up for a case, written as Python writes it."""
    return Named(value, _written(value))


def _py(fill: str) -> str:
    return f"def per_year(start, end, years):\n    return {fill}\n"


_PY_START = _py("...")
_PY = _py("(end / start) ** (1 / years) - 1")
_PY_SIMPLE = _py("(end - start) / start / years")             # the whole growth shared out evenly over the years
_PY_NO_MINUS = _py("(end / start) ** (1 / years)")            # the factor per year, not the growth
_PY_PERCENT = _py("((end / start) ** (1 / years) - 1) * 100")   # in percent, not as a fraction
_PY_ABS = _py("abs((end / start) ** (1 / years) - 1)")       # almost: a fall counts as growth


def _sh(fill: str, years: str = "years") -> str:
    return (f"def share_in(share, dc_rate, world_rate, years):\n    for year in range({years}):\n"
            f"        share = {fill}\n    return share\n")


_SH_START = _sh("...")
_SH = _sh("share * (1 + dc_rate) / (1 + world_rate)")
_SH_DIFF = _sh("share * (1 + dc_rate - world_rate)")        # the difference of the rates instead of their ratio
_SH_OWN = _sh("share * (1 + dc_rate)")                      # the world's electricity stays the same
_SH_UPSIDE = _sh("share * (1 + world_rate) / (1 + dc_rate)")   # the two rates swapped
_SH_FIXED = _sh("share * (1 + dc_rate) / (1 + world_rate)", "6")   # almost: always six years


def _in(fill: str) -> str:
    return ("def intensity(mix):\n    grams = 0\n    for source, share, per_kwh in mix:\n"
            f"        grams = grams + {fill}\n    return grams\n")


_IN_START = _in("...")
_IN = _in("share / 100 * per_kwh")
_IN_PERCENT = _in("share * per_kwh")      # the share in percent taken as a fraction
_IN_FACTORS = _in("per_kwh")              # the grams of every source added up
_IN_SHARES = _in("share / 100")           # the shares added up
# almost: the mean of the grams weighed by the shares, which is the same when the shares add up to 100
_IN_MEAN = ("def intensity(mix):\n    grams = 0\n    total = 0\n    for source, share, per_kwh in mix:\n"
            "        grams = grams + share * per_kwh\n        total = total + share\n    return grams / total\n")

_PY_HIDDEN = [(415, 485, 1), (100, 230, 6), (40.8, 34.4, 17), (200, 100, 1), (100, 100, 5), (1, 8, 3), (2, 32, 4),
              (50, 72, 2)]
_SH_HIDDEN = [(1.5, 0.147, 0.04, 1), (1.5, 0.147, 0.04, 10), (2, 0, 0.1, 3), (10, 1, 0, 2), (1, 0.5, 0.5, 4),
              (3, 0.2, 0, 0), (1.5, 0.169, 0.04, 1), (4, 0.1, 0.21, 2)]
_IN_HIDDEN = [(_WORLD,), (_EU,), (_named([("coal", 100, 820)]),), (_named([("gas", 50, 490)]),),
              (_named([("coal", 34.4, 941), ("gas", 22, 389)]),), (_named([("solar", 100, 41)]),),
              (_named([("wind", 30, 11), ("wind", 20, 12)]),), (_named([("nuclear", 24, 12), ("coal", 9.8, 820)]),)]
EXERCISES = {
    "per_year": FunctionBox(
        name="per_year",
        function="per_year",
        start=_PY_START,
        solution=_PY,
        visible=[(415, 945, 6), (485, 950, 5)],
        hidden=_PY_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=per_year_picture,
        mistakes=[
            Mistake("simple", wrong=_PY_SIMPLE,
                    en="`{call}` gives {got}, and it should give {want}: you share the whole growth out evenly over "
                       "the years, but each year grows on top of the year before. Which number, multiplied by itself "
                       "`years` times, gives `end / start`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verdeelt de hele groei gelijk over de jaren, "
                       "terwijl elk jaar groeit bovenop het voorgaande jaar. Welk getal geeft `end / start` als je het "
                       "`years` keer met zichzelf vermenigvuldigt?"),
            Mistake("no_minus", wrong=_PY_NO_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: that is the factor per year, such as 1.147, "
                       "not the growth, such as 0.147. What do you take off the factor to get the growth?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de factor per jaar, zoals 1,147, niet de "
                       "groei, zoals 0,147. Wat haal je van de factor af om de groei te krijgen?"),
            Mistake("percent", wrong=_PY_PERCENT,
                    en="`{call}` gives {got}, and it should give {want}: that is the growth in percent, and the check "
                       "asks for a fraction, such as 0.147 for 14.7%. What do you leave out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de groei in procenten, en de check vraagt "
                       "een fractie, zoals 0,147 voor 14,7%. Wat laat je weg?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the growth per year, worked out from `end / start` and `years`.",
                      "nl": "Vervang de `...` door de groei per jaar, uitgerekend uit `end / start` en `years`."},
            "arguments": _args_text("start, end, years", {"en": "a start, an end and a number of years",
                                                          "nl": "een begin, een eind en een aantal jaren"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you take the root of `end / start` "
                            "with `** (1 / years)`, and take 1 off?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neem je de wortel van `end / start` met "
                            "`** (1 / years)`, en haal je er 1 af?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. What does your function give when the end is smaller than the start?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Wat geeft je functie als het eind kleiner is dan het begin?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: where do data centers grow fastest, and what "
                              "does a negative growth mean?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar groeien datacenters het snelst, en wat "
                              "betekent een negatieve groei?"},
        },
    ),
    "share_in": FunctionBox(
        name="share_in",
        function="share_in",
        start=_SH_START,
        solution=_SH,
        visible=[(1.5, 0.147, 0.04, 6), (1.5, 0.147, 0.147, 6)],
        hidden=_SH_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=share_in_picture,
        mistakes=[
            Mistake("diff", wrong=_SH_DIFF,
                    en="`{call}` gives {got}, and it should give {want}: you add the difference of the two rates, "
                       "but a share is a division, so the two growth factors divide too. What do you divide "
                       "`(1 + dc_rate)` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt het verschil van de twee groeicijfers "
                       "op, alleen is een aandeel een deling, en zo delen de twee groeifactoren ook. Waardoor deel je "
                       "`(1 + dc_rate)`?"),
            Mistake("own", wrong=_SH_OWN,
                    en="`{call}` gives {got}, and it should give {want}: the share grows as if the world's "
                       "electricity stayed the same. Where does `world_rate` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het aandeel groeit alsof de stroom van de "
                       "wereld gelijk blijft. Waar doet `world_rate` mee?"),
            Mistake("upside", wrong=_SH_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: the share shrinks when data centers grow "
                       "faster, so the two rates are swapped. Which growth goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het aandeel krimpt als datacenters sneller "
                       "groeien, en zo staan de twee groeicijfers omgekeerd. Welke groei komt boven de streep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share after one more year: `share` times the growth of data "
                            "centers, divided by the growth of the world.",
                      "nl": "Vervang de `...` door het aandeel na nog een jaar: `share` keer de groei van de "
                            "datacenters, gedeeld door de groei van de wereld."},
            "arguments": _args_text("share, dc_rate, world_rate, years",
                                    {"en": "a share, two rates and a number of years",
                                     "nl": "een aandeel, twee groeicijfers en een aantal jaren"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each year multiply `share` by "
                            "`1 + dc_rate` and divide it by `1 + world_rate`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldigt elk jaar `share` met "
                            "`1 + dc_rate` en deelt het door `1 + world_rate`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Does your loop run `years` times, or always six?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Gaat je herhaling `years` keer rond, of altijd zes keer?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which year does the share pass 2%?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk jaar komt het aandeel boven 2%?"},
        },
    ),
    "intensity": FunctionBox(
        name="intensity",
        function="intensity",
        start=_IN_START,
        solution=_IN,
        visible=[(_named(_COAL_GAS),), (_named(_WIND_SOLAR),)],
        hidden=_IN_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=intensity_picture,
        mistakes=[
            Mistake("percent", wrong=_IN_PERCENT,
                    en="`{call}` gives {got}, and it should give {want}: a hundred times too much, as `share` is in "
                       "percent. What do you divide `share` by to get the part of the electricity?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: honderd keer te veel, want `share` is in "
                       "procenten. Waardoor deel je `share` om het deel van de stroom te krijgen?"),
            Mistake("factors", wrong=_IN_FACTORS,
                    en="`{call}` gives {got}, and it should give {want}: you add up the grams of every source, as "
                       "if each gave all the electricity. How much of the electricity does a source give?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de grammen van elke bron op, alsof "
                       "elke bron alle stroom gaf. Hoeveel van de stroom geeft een bron?"),
            Mistake("shares", wrong=_IN_SHARES,
                    en="`{call}` gives {got}, and it should give {want}: you add up the shares, and the grams do not "
                       "come in. What do you multiply the part of a source by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de aandelen op, en de grammen doen niet "
                       "mee. Waarmee vermenigvuldig je het deel van een bron?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the grams that the row adds: its part of the electricity, "
                            "`share` divided by 100, times `per_kwh`.",
                      "nl": "Vervang de `...` door de grammen die de rij toevoegt: het deel van de stroom, `share` "
                            "gedeeld door 100, keer `per_kwh`."},
            "arguments": _args_text("mix", {"en": "a mix", "nl": "een mix"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each row add `share / 100` times "
                            "its `per_kwh`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke rij `share / 100` keer de "
                            "eigen `per_kwh` op?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. The rows of a mix need not add up to 100, as the rest is left out. Do you divide by "
                             "100, or by the sum of the shares?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. De rijen van een mix hoeven niet op te tellen tot 100, want de rest blijft "
                             "buiten beschouwing. Deel je door 100, of door de som van de aandelen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many times as much CO2 per kWh does the "
                              "world's grid give as the EU's?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel keer zoveel CO2 per kWh geeft het "
                              "stroomnet van de wereld als dat van de EU?"},
        },
    ),
}

REQUIRED = ["per_year", "share_in", "intensity", "recall"]

CASES = [
    ("per_year", _PY_START, "empty", None),
    ("per_year", "", "empty", None),
    ("per_year", _PY, "correct", None),
    ("per_year", _py("(end / start) ** (1 / years) - 1.0"), "correct", None),
    ("per_year", _py("pow(end / start, 1 / years) - 1"), "correct", None),
    ("per_year", _PY_SIMPLE, "wrong", "simple"),
    ("per_year", _PY_NO_MINUS, "wrong", "no_minus"),
    ("per_year", _PY_PERCENT, "wrong", "percent"),
    ("per_year", _PY_ABS, "almost", None),
    ("per_year", _py("(end / start) ** years - 1"), "wrong", None),
    ("per_year", _py("(end / start) ** (1 /"), "error", None),
    ("per_year", _PY.replace("def per_year(start, end, years):", "def per_year(start, end):"), "error", "arguments"),
    ("per_year", _PY.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("per_year", _PY.replace("    return (end / start) ** (1 / years) - 1\n",
                             "    print((end / start) ** (1 / years) - 1)\n"), "wrong", "prints"),
    ("per_year", _PY + "    more = ...\n", "wrong", "dots-left"),
    ("per_year", "x = 1\n", "wrong", "no-function"),
    ("share_in", _SH_START, "empty", None),
    ("share_in", "", "empty", None),
    ("share_in", _SH, "correct", None),
    ("share_in", _sh("share * (1 + dc_rate) / (world_rate + 1)"), "correct", None),
    ("share_in", "def share_in(share, dc_rate, world_rate, years):\n"
                 "    return share * ((1 + dc_rate) / (1 + world_rate)) ** years\n", "correct", None),
    ("share_in", _SH_DIFF, "wrong", "diff"),
    ("share_in", _SH_OWN, "wrong", "own"),
    ("share_in", _SH_UPSIDE, "wrong", "upside"),
    ("share_in", _SH_FIXED, "almost", None),
    ("share_in", _sh("share * dc_rate / world_rate"), "wrong", None),
    ("share_in", _sh("share * (1 +"), "error", None),
    ("share_in", _SH.replace("def share_in(share, dc_rate, world_rate, years):",
                             "def share_in(share, dc_rate, world_rate):"), "error", "arguments"),
    ("share_in", _SH.replace("    return share\n", "    answer = share\n"), "wrong", "no-return"),
    ("share_in", _SH.replace("    return share\n", "    print(share)\n"), "wrong", "prints"),
    ("share_in", _SH + "    more = ...\n", "wrong", "dots-left"),
    ("share_in", "x = 1\n", "wrong", "no-function"),
    ("intensity", _IN_START, "empty", None),
    ("intensity", "", "empty", None),
    ("intensity", _IN, "correct", None),
    ("intensity", _in("per_kwh * share / 100"), "correct", None),
    ("intensity", "def intensity(mix):\n    return sum(share / 100 * per_kwh for source, share, per_kwh in mix)\n",
     "correct", None),
    ("intensity", _IN_PERCENT, "wrong", "percent"),
    ("intensity", _IN_FACTORS, "wrong", "factors"),
    ("intensity", _IN_SHARES, "wrong", "shares"),
    ("intensity", _IN_MEAN, "almost", None),
    ("intensity", _in("share + per_kwh"), "wrong", None),
    ("intensity", _in("share /"), "error", None),
    ("intensity", _IN.replace("def intensity(mix):", "def intensity():"), "error", "arguments"),
    ("intensity", _IN.replace("    return grams\n", "    answer = grams\n"), "wrong", "no-return"),
    ("intensity", _IN.replace("    return grams\n", "    print(grams)\n"), "wrong", "prints"),
    ("intensity", _IN + "    more = ...\n", "wrong", "dots-left"),
    ("intensity", "x = 1\n", "wrong", "no-function"),
]
