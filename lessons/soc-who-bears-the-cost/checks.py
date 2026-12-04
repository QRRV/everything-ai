# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-who-bears-the-cost: first_year finds the first year in which data centers used at least a
given share of a country's electricity; covered works out which share of the electricity of a region's data centers
falls under a duty to report that starts at a limit of IT power; and net weighs what AI saves elsewhere, minus a
rebound, against the CO2 of AI itself.

Sources, read on 4 December 2026.
- CSO, the statistics office of Ireland, Data Centres Metered Electricity Consumption 2024, key findings, 10 June
  2025, https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2024/keyfindings:
  "The percentage share of metered electricity consumption used by data centres rose to 22% in 2024 from 5% in 2015";
  data centers used 10% more, from 6,335 GWh in 2023 to 6,969 GWh in 2024; "In 2024, urban households accounted for 18% and rural households for 10% of total metered
  electricity consumption"; large energy users used 31%. Table 1 gives for each year from 2015 to 2024 the GWh of
  data centers and of all metered customers, the rows of IRELAND, with the share in whole percent: 5, 6, 7, 8, 9, 11,
  14, 18, 21 and 22.
- Irish Examiner, 7 July 2026, on the CSO's numbers for 2025,
  https://www.irishexaminer.com/business/companies/arid-41875214.html: data centers used 23% of Ireland's metered
  electricity in 2025, 7,663 GWh; all homes together, in towns and in the country, used 28%.
- Government of Ireland, Data centre energy and sustainability performance reporting obligations,
  https://www.gov.ie/en/publication/c1553-data-centre-energy-and-sustainability-performance-reporting-obligations:
  the duty holds for a data center with an "installed information technology (IT) power demand of at least 500 kW";
  "The first reporting period was due by 15 September 2024 and covers the 2023 calendar year."; after that, the
  operators report by 15 May each year, to a European database.
- CMS, Specification of the European publication obligations for data centres, 3 May 2024,
  https://cms.law/en/int/blogs/law-now-blog/specification-of-the-european-publication-obligations-for-data-centres:
  on Delegated Regulation (EU) 2024/1364, "A total of 24 performance indicators are to be reported", on energy, water,
  waste heat, cooling, renewable energy, floor area and data traffic, with derived indicators such as PUE and WUE;
  "The performance indicators collected in this manner are published at European Union level and Member State level."
- European Commission, Energy performance of data centres,
  https://energy.ec.europa.eu/topics/energy-efficiency/energy-efficiency-targets-directive-and-rules/energy-efficiency-directive/energy-performance-data-centres_en:
  the European database collects data on the energy performance and water footprint of data centers with a
  significant energy consumption; the EU aims to triple the capacity of its data centers by 2035.
- European Commission, news, 21 September 2026,
  https://commission.europa.eu/news-and-media/news/making-data-centres-energy-efficient-thanks-new-eu-rating-system-2026-09-21_en:
  a proposed common rating scheme that "will cover individual data centres with a capacity above 500 kW"; "The first
  sustainability labels for individual data centres are expected to be displayed in 2027."
- AI Act, Annex XI, section 1, point 2, AI Act Service Desk of the European Commission,
  https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-11: the technical documentation of a general-purpose AI
  model gives "the computational resources used to train the model (e.g. number of floating point operations)" and
  the "known or estimated energy consumption of the model"; where it is unknown, "the energy consumption may be based
  on information about computational resources used."
- IEA, Energy and AI, AI and climate change, 2025, https://www.iea.org/reports/energy-and-ai/ai-and-climate-change:
  the widespread adoption of existing AI applications "could lead to 1 400 Mt of CO2 emissions reductions in 2035 in
  the Widespread Adoption Case", three times the emissions of all data centers in its Lift-off Case and four times
  those in its Base Case; "Data centres account for around 180 Mt of indirect CO2 emissions today"; "an optimised
  heating, ventilation and air conditioning control can save around 10% in energy consumption"; better routes give
  5 to 10% in transport; "there is currently no momentum that could ensure the widespread adoption" of these
  applications; "They could be negated by rebound effects", such as people leaving public transport for self-driving
  cars.
- IEA, Key questions on energy and AI, 2026, executive summary,
  https://iea.org/reports/key-questions-on-energy-and-ai/executive-summary: the emissions of data centers reach
  around 350 million tons of CO2 in 2035.

The shares per year, the part of the growth that went to data centers, the region of CENTERS and the cases of net are
worked out or made up for the lesson, not given by the sources. The values of the learner in the pictures are cut
short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-who-bears-the-cost"
LANGS = ("en", "nl")

# The metered electricity of Ireland by the CSO, Table 1: each row a year, the GWh of data centers and the GWh of all
# metered customers together.
IRELAND = [(2015, 1238, 24600), (2016, 1480, 25356), (2017, 1760, 25725), (2018, 2180, 26730), (2019, 2488, 26505),
           (2020, 3028, 27056), (2021, 4010, 28506), (2022, 5270, 29824), (2023, 6335, 30581), (2024, 6969, 31903)]
WORLD_SHARE = 1.5   # data centers in 2024, in percent of the world's electricity (IEA)
URBAN = 18          # urban households in 2024, in percent of Ireland's metered electricity (CSO)
LIMIT = 500         # from this IT power in kW, a data center reports under the EU's Energy Efficiency Directive
# Eight data centers of a made-up region: each row a name, the IT power in kW and the electricity of a year in MWh.
CENTERS = [("A", 60000, 440000), ("B", 20000, 150000), ("C", 8000, 62000), ("D", 1500, 12000), ("E", 600, 4800),
           ("F", 400, 3300), ("G", 150, 1300), ("H", 40, 350)]
SAVED = 1400        # millions of tons of CO2 that existing AI applications could save in 2035 if widely used (IEA)
OWN_2024 = 180      # millions of tons of CO2 of data centers in 2024 (IEA)
OWN_2035 = 350      # the same in 2035, as the IEA expected in 2026


def first_year(rows, level):
    for year, dc_gwh, total_gwh in rows:
        if 100 * dc_gwh / total_gwh >= level:
            return year
    return None


def covered(centers, limit):
    reported = 0
    total = 0
    for name, it_kw, mwh in centers:
        total = total + mwh
        if it_kw >= limit:
            reported = reported + mwh
    return 100 * reported / total


def net(saved, rebound, own):
    return saved * (1 - rebound) - own


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    first, last = IRELAND[0], IRELAND[-1]
    year_2022, year_2023 = IRELAND[7], IRELAND[8]
    return {
        "share_2015": round(100 * first[1] / first[2], 2),                       # 5.03%
        "share_2022": round(100 * year_2022[1] / year_2022[2], 2),               # 17.67%, printed as 18
        "share_2024": round(100 * last[1] / last[2], 2),                         # 21.84%
        "times_world": round(100 * last[1] / last[2] / WORLD_SHARE, 1),          # 14.6 times the world's share
        "dc_growth": round(last[1] / first[1], 1),                               # 5.6 times as much as in 2015
        "extra_dc": last[1] - first[1],                                          # 5,731 GWh more
        "extra_all": last[2] - first[2],                                         # 7,303 GWh more
        "extra_share": round(100 * (last[1] - first[1]) / (last[2] - first[2]), 1),             # 78.5%
        "extra_2024": round(100 * (last[1] - year_2023[1]) / (last[2] - year_2023[2]), 1),      # 48.0%
        "first_10": first_year(IRELAND, 10),                                     # 2020
        "first_20": first_year(IRELAND, 20),                                     # 2023
        "first_18": first_year(IRELAND, 18),                                     # 2023
        "first_22": first_year(IRELAND, 22),                                     # None
        "covered_500": round(covered(CENTERS, LIMIT), 2),                        # 99.27%
        "covered_10000": round(covered(CENTERS, 10000), 2),                      # 87.57%
        "reporting": sum(1 for _, kw, _ in CENTERS if kw >= LIMIT),              # 5 of the 8
        "net_0": net(SAVED, 0, OWN_2035),                                        # 1050
        "net_half": net(SAVED, 0.5, OWN_2035),                                   # 350.0
        "break_even": round(1 - OWN_2035 / SAVED, 2),                            # 0.75
        "times_own": round(SAVED / OWN_2035, 1),                                 # 4.0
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
        "title": "Who bears the cost of data centers",
        "shares": "Data centers in Ireland's metered electricity, in percent (CSO)",
        "urban": "urban households, 2024: 18%",
        "world": "The world's data centers: 1.5% of all electricity in 2024 (IEA)",
        "rule": "The EU's rule: data centers from 500 kW report every year",
        "rule_lines": ("The data of 2023 by 15 September 2024, then each year by 15 May",
                       "24 indicators: energy, water, waste heat, renewables, PUE, WUE",
                       "Published as totals for the EU and each country; labels from 2027",
                       "AI Act: a general-purpose model documents its energy use"),
        "co2": "CO2 in millions of tons a year (IEA)",
        "bars": ("What AI could save in 2035, if it were widely used",
                 "What data centers emitted in 2024",
                 "What data centers emit in 2035, as expected"),
        "source": ("CSO 2025, Government of Ireland, CMS, European Commission,",
                   "AI Act, IEA 2025 and 2026; read on 4 December 2026."),
        "alt": "Three parts. Data centers used {a}% of Ireland's metered electricity in 2015 and {b}% in 2024, more "
               "than the 18% of urban households, while the world's data centers used 1.5% of all electricity. In "
               "the EU, data centers from 500 kW report their energy and water each year. By the IEA, AI could save "
               "1,400 million tons of CO2 in 2035 if it were widely used, against 180 million tons of data centers "
               "in 2024 and about 350 in 2035.",
    },
    "nl": {
        "title": "Wie draagt de kosten van datacenters",
        "shares": "Datacenters in de gemeten stroom van Ierland, in procenten (CSO)",
        "urban": "huishoudens in steden, 2024: 18%",
        "world": "De datacenters van de wereld: 1,5% van alle stroom in 2024 (IEA)",
        "rule": "De regel van de EU: datacenters vanaf 500 kW melden elk jaar",
        "rule_lines": ("Over 2023 uiterlijk 15 september 2024, daarna elk jaar op 15 mei",
                       "24 indicatoren: energie, water, restwarmte, groene stroom, PUE, WUE",
                       "Gepubliceerd als totalen voor de EU en elk land; labels vanaf 2027",
                       "AI Act: een model voor algemene doeleinden meldt het stroomgebruik"),
        "co2": "CO2 in miljoenen tonnen per jaar (IEA)",
        "bars": ("Wat AI in 2035 kan besparen, bij breed gebruik",
                 "Wat datacenters in 2024 uitstootten",
                 "Wat datacenters in 2035 uitstoten, naar verwachting"),
        "source": ("CSO 2025, Ierse overheid, CMS, Europese Commissie,",
                   "AI Act, IEA 2025 en 2026; gelezen op 4 december 2026."),
        "alt": "Drie delen. Datacenters gebruikten {a}% van de gemeten stroom van Ierland in 2015 en {b}% in 2024, "
               "meer dan de 18% van de huishoudens in steden, terwijl de datacenters van de wereld 1,5% van alle "
               "stroom gebruikten. In de EU melden datacenters vanaf 500 kW elk jaar het gebruik van energie en water. Volgens "
               "het IEA kan AI in 2035 1.400 miljoen ton CO2 besparen bij breed gebruik, tegenover 180 miljoen ton "
               "van datacenters in 2024 en ongeveer 350 in 2035.",
    },
}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def idea_picture(lang) -> str:
    """Ireland's share of data centers for each year from 2015 to 2024 as bars, against the world's 1.5%; the EU's
    duty to report in four lines; and what AI could save in CO2 against what data centers emit, as bars."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    f = numbers()
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700)]
    y = _share_bars(w, lang, parts, 34)
    parts += [_t(8, y + 6, w["world"], 8, 500, ink2), _line(8, y + 16, 322, y + 16, ink3, 0.6),
              _t(8, y + 32, w["rule"], 8.5, 700, ink2)]
    for i, line in enumerate(w["rule_lines"]):
        parts.append(_t(8, y + 46 + i * 12, line, 8, 500, ink))
    y += 46 + 4 * 12
    parts += [_line(8, y, 322, y, ink3, 0.6), _t(8, y + 16, w["co2"], 8.5, 700, ink2)]
    for i, (label, v) in enumerate(zip(w["bars"], (SAVED, OWN_2024, OWN_2035))):
        top = y + 30 + i * 26
        bar = v / SAVED * 260
        parts += [_t(8, top, label, 8, 500, ink2),
                  _rect(8, top + 4, bar, 9, "var(--ea-line)", ink2, "" if i == 1 else "4 2", rx=1),
                  _t(8 + bar + 4, top + 12, _num(v, 0, lang), 8.5, 700, ink)]
    y += 30 + 3 * 26
    parts += [_t(8, y + 4, w["source"][0], 8, 500, ink3), _t(8, y + 15, w["source"][1], 8, 500, ink3)]
    alt = w["alt"].format(a=_num(f["share_2015"], 1, lang), b=_num(f["share_2024"], 1, lang))
    return _svg(y + 24, alt, parts)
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
        "yours": {"first_year": "your first_year", "covered": "your covered", "net": "your net"},
        "alt": {"first_year": "Ireland's share of data centers from 2015 to 2024, and for seven levels the first year "
                              "your first_year gives: {rows}.",
                "covered": "For six limits, the share of the electricity of data centers that reports, as your "
                           "covered gives it: {rows}.",
                "net": "For six rows of a rebound and the CO2 of AI itself, the net effect your net gives: {rows}."},
        "first_year": {
            "title": "Your first_year, for seven levels",
            "intro": "At the top, the share of data centers in Ireland's metered electricity for each year, worked "
                     "out from the GWh of the CSO. Under it, for each level, the first year your `first_year` gives, "
                     "and the course's.",
            "none": "No picture yet: once your function gives an answer for each level, it appears here.",
            "right": "Right: data centers passed a tenth of Ireland's electricity in 2020 and a fifth in 2023, and "
                     "never reached 22% by 2024, though the CSO prints 22%: the share was 21.84%. In which year did "
                     "they pass the 18% of urban households?",
            "fraction": "Your function finds no year for any level. Does it give a year back, and does it compare "
                        "a percent, such as 20, not a fraction, such as 0.2?",
            "early": "Your function gives 2015 for every level: what it compares is far above any level from the "
                     "first year on, such as the GWh themselves, or all the GWh divided by those of data centers. "
                     "Which share do you compare?",
            "round": "Your years come too early at 18% and 22%: you round the share first, so 17.67% counts as 18 "
                     "and 21.84% as 22. Do you compare the share itself?",
            "off": "Some years differ from the course's. Does each row test whether `100 * dc_gwh / total_gwh` is at "
                   "least `level`, and give its year back?",
            "elsewhere": "Right for these levels, but not for every case of the check. Does a share of exactly the "
                         "level count?",
            "shares": "Data centers in Ireland's metered electricity, in percent (CSO)",
            "urban": "urban households, 2024: 18%",
            "level": "level",
            "at_least": "at least {n}%",
            "mine": "yours",
            "course": "course",
            "count": "{n} of 7 years right",
        },
        "covered": {
            "title": "Your covered, for six limits",
            "intro": "A made-up region with eight data centers, from 60,000 kW of IT power down to 40 kW. For each "
                     "limit, how many of them report, then the share of their electricity your `covered` gives, in "
                     "percent, and the course's.",
            "none": "No picture yet: once your function gives a number for each limit, it appears here.",
            "right": "Right: at the limit of 500 kW, five of the eight data centers report, and they hold 99.27% of "
                     "the electricity; at 10,000 kW, two still hold 87.57%. Why does a rule for large data centers "
                     "see nearly all of the electricity?",
            "energy": "Your values are too high for most limits: you compare the MWh of a year with a limit in kW. "
                      "Which name holds the IT power?",
            "small": "Your values are the share of the data centers below the limit, the ones that need not report. "
                     "Which side of the limit reports?",
            "fixed": "Your values stay the same for every limit from 40 kW to 60,000 kW: your test always uses 500. "
                     "Which name holds the limit?",
            "more": "Your values are too low at 40 kW and at 60,000 kW, where a data center has exactly the limit. "
                    "Does a data center of exactly the limit count?",
            "off": "Some values differ from the course's. Does each data center count when its `it_kw` is at least "
                   "`limit`?",
            "elsewhere": "Right for these limits, but not for every case of the check. Does your `covered` work for "
                         "any region and any limit?",
            "limit": "{n} kW",
            "of": "{n} of {m}",
            "report": "report",
            "region": "Data centers below the limit need not report.",
            "mine": "yours",
            "course": "course",
            "count": "{n} of 6 values right",
        },
        "net": {
            "title": "Your net, for six rows",
            "intro": "AI could save 1,400 million tons of CO2 in 2035, by the IEA, if it were widely used. Each row "
                     "takes off a rebound, as a share of the saving, and the CO2 of data centers in 2035 or in 2024, "
                     "in millions of tons. Then the net effect your `net` gives, and the course's.",
            "none": "No picture yet: once your function gives a number for each row, it appears here.",
            "right": "Right: without a rebound, AI saves four times its own CO2 of 2035; at a rebound of 75%, the "
                     "saving and the cost are equal, and above it, AI costs more than it saves. What would make a "
                     "rebound small?",
            "amount": "Your values hardly change with the rebound: you take it off as an amount, and it is a share "
                      "of the saving. What do you multiply `saved` by?",
            "kept": "Your values grow with the rebound: `saved * rebound` is the part that the rebound eats. What is "
                    "left of the saving?",
            "late": "Your values take the rebound off the CO2 of AI itself too, and that CO2 stays whole. What do "
                    "you take `own` off?",
            "gross": "Your values leave out the CO2 of AI itself. Where does `own` come in?",
            "floor": "Your value at a rebound of 90% is 0, and AI then costs 210 million tons more than it saves. "
                     "Can the net effect be below zero?",
            "off": "Some values differ from the course's. Do you multiply `saved` by `1 - rebound`, and take `own` "
                   "off?",
            "elsewhere": "Right for these rows, but not for every case of the check. Does your `net` work for any "
                         "saving, rebound and CO2?",
            "own_year": "CO2 of {year}",
            "rebound": "rebound",
            "left": "left",
            "own": "own",
            "mine": "yours",
            "course": "course",
            "count": "{n} of 6 values right",
        },
    },
    "nl": {
        "yours": {"first_year": "jouw first_year", "covered": "jouw covered", "net": "jouw net"},
        "alt": {"first_year": "Het aandeel van datacenters in Ierland van 2015 tot 2024, en voor zeven niveaus het "
                              "eerste jaar volgens jouw first_year: {rows}.",
                "covered": "Voor zes grenzen het deel van de stroom van datacenters dat rapporteert, volgens jouw "
                           "covered: {rows}.",
                "net": "Voor zes rijen met een terugslag en de CO2 van AI zelf het netto-effect volgens jouw net: "
                       "{rows}."},
        "first_year": {
            "title": "Jouw first_year, voor zeven niveaus",
            "intro": "Bovenaan het aandeel van datacenters in de gemeten stroom van Ierland voor elk jaar, "
                     "uitgerekend uit de GWh van het CSO. Daaronder voor elk niveau het eerste jaar volgens jouw "
                     "`first_year`, en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elk niveau een antwoord geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: datacenters kwamen in 2020 boven een tiende van de stroom van Ierland en in 2023 boven "
                     "een vijfde, en haalden tot 2024 nooit 22%, ook al drukt het CSO 22% af: het aandeel was 21,84%. "
                     "In welk jaar kwamen de datacenters boven de 18% van de huishoudens in de steden?",
            "fraction": "Je functie vindt voor geen enkel niveau een jaar. Geeft je functie een jaar terug, en "
                        "vergelijk je een percentage, zoals 20, niet een fractie, zoals 0,2?",
            "early": "Je functie geeft 2015 voor elk niveau: wat je vergelijkt ligt vanaf het eerste jaar ver boven "
                     "elk niveau, zoals de GWh zelf, of alle GWh gedeeld door de GWh van de datacenters. Welk aandeel "
                     "vergelijk je?",
            "round": "Je jaren komen te vroeg bij 18% en 22%: je rondt het aandeel eerst af, en zo telt 17,67% als 18 "
                     "en 21,84% als 22. Vergelijk je het aandeel zelf?",
            "off": "Sommige jaren wijken af van de course. Test elke rij of `100 * dc_gwh / total_gwh` minstens "
                   "`level` is, en geeft de rij dan het eigen jaar terug?",
            "elsewhere": "Goed voor deze niveaus, alleen niet voor elk geval van de check. Telt een aandeel van "
                         "precies het niveau mee?",
            "shares": "Datacenters in de gemeten stroom van Ierland, in procenten (CSO)",
            "urban": "huishoudens in steden, 2024: 18%",
            "level": "niveau",
            "at_least": "minstens {n}%",
            "mine": "jouw",
            "course": "course",
            "count": "{n} van de 7 jaren goed",
        },
        "covered": {
            "title": "Jouw covered, voor zes grenzen",
            "intro": "Een verzonnen regio met acht datacenters, van 60.000 kW IT-vermogen tot 40 kW. Voor elke grens "
                     "het aantal datacenters dat rapporteert, en het deel van de stroom in procenten volgens jouw "
                     "`covered`, en volgens de course.",
            "none": "Nog geen afbeelding: zodra je functie voor elke grens een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: bij de grens van 500 kW rapporteren vijf van de acht datacenters, met samen 99,27% van de "
                     "stroom; bij 10.000 kW zijn het er nog twee, met 87,57%. Hoe ziet een regel voor grote "
                     "datacenters bijna alle stroom?",
            "energy": "Je waarden zijn bij de meeste grenzen te hoog: je vergelijkt de MWh van een jaar met een grens "
                      "in kW. Welke naam bevat het IT-vermogen?",
            "small": "Je waarden zijn het deel van de datacenters onder de grens, en deze hoeven niets te melden. "
                     "Welke kant van de grens rapporteert?",
            "fixed": "Je waarden blijven gelijk voor elke grens van 40 kW tot 60.000 kW: je test gebruikt altijd 500. "
                     "Welke naam bevat de grens?",
            "more": "Je waarden zijn te klein bij 40 kW en bij 60.000 kW, waar een datacenter precies op de grens "
                    "zit. Telt een datacenter van precies de grens mee?",
            "off": "Sommige waarden wijken af van de course. Telt elk datacenter mee als `it_kw` minstens `limit` "
                   "is?",
            "elsewhere": "Goed voor deze grenzen, alleen niet voor elk geval van de check. Werkt je `covered` voor "
                         "elke regio en elke grens?",
            "limit": "{n} kW",
            "of": "{n} van {m}",
            "report": "melden",
            "region": "Datacenters onder de grens hoeven niets te melden.",
            "mine": "jouw",
            "course": "course",
            "count": "{n} van de 6 waarden goed",
        },
        "net": {
            "title": "Jouw net, voor zes rijen",
            "intro": "Volgens het IEA kan AI in 2035 1.400 miljoen ton CO2 besparen, als het breed gebruikt wordt. "
                     "Elke rij haalt er een terugslag af, als deel van de besparing, en de CO2 van datacenters in "
                     "2035 of in 2024, in miljoenen tonnen. Dan het netto-effect volgens jouw `net`, en volgens de "
                     "course.",
            "none": "Nog geen afbeelding: zodra je functie voor elke rij een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: zonder terugslag bespaart AI vier keer de eigen CO2 van 2035; bij een terugslag van 75% "
                     "zijn besparing en kosten gelijk, en daarboven kost AI meer dan het bespaart. Wat maakt een "
                     "terugslag klein?",
            "amount": "Je waarden veranderen nauwelijks met de terugslag: je haalt de terugslag eraf als "
                      "hoeveelheid, terwijl het een deel van de besparing is. Waarmee vermenigvuldig je `saved`?",
            "kept": "Je waarden groeien met de terugslag: `saved * rebound` is het deel dat de terugslag opeet. Wat "
                    "blijft er over van de besparing?",
            "late": "Je waarden halen de terugslag ook van de CO2 van AI zelf af, en deze CO2 blijft heel. Waarvan "
                    "haal je `own` af?",
            "gross": "Je waarden laten de CO2 van AI zelf weg. Waar doet `own` mee?",
            "floor": "Je waarde bij een terugslag van 90% is 0, terwijl AI dan 210 miljoen ton meer kost dan het "
                     "bespaart. Kan het netto-effect onder nul liggen?",
            "off": "Sommige waarden wijken af van de course. Vermenigvuldig je `saved` met `1 - rebound`, en haal je "
                   "`own` eraf?",
            "elsewhere": "Goed voor deze rijen, alleen niet voor elk geval van de check. Werkt je `net` voor elke "
                         "besparing, elke terugslag en elke hoeveelheid CO2?",
            "own_year": "CO2 van {year}",
            "rebound": "terugslag",
            "left": "over",
            "own": "eigen",
            "mine": "jouw",
            "course": "course",
            "count": "{n} van de 6 waarden goed",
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


def _year_text(v) -> str:
    """A year of the learner's in a small cell, as Python writes it, without a thousands mark."""
    if v is None or (isinstance(v, int) and not isinstance(v, bool)):
        return _cut(str(v), 10)
    return _value_text(v, "en", 2)


def _share_bars(w, lang: str, parts: list, y0: float) -> float:
    """Ireland's share of data centers for each year as a bar, with its share above it and its year below, and a
    dashed line at the 18% of urban households in 2024; gives the y under the years."""
    ink, ink2, ink3 = _COLORS[2], _COLORS[3], _COLORS[4]
    parts.append(_t(8, y0, w["shares"], 8.5, 700, ink2))
    base, scale, slot = y0 + 78, 2.6, 314 / len(IRELAND)
    y = base - URBAN * scale
    parts += [_line(8, y, 322, y, ink3, 0.8, "3 2"), _t(8, y - 3, w["urban"], 8, 500, ink2)]
    for i, (year, dc, total) in enumerate(IRELAND):
        share = 100 * dc / total
        x, h = 8 + i * slot + 4.7, share * scale
        parts += [_rect(x, base - h, 22, h, "var(--ea-line)", ink2, rx=1),
                  _rect(x + 1, base - h - 11, 20, 9, "var(--ea-page)", rx=1),
                  _t(x + 11, base - h - 3, _num(share, 1, lang), 8, 500, ink, "middle"),
                  _t(x + 11, base + 11, str(year), 8, 500, ink2, "middle")]
    return base + 16


# first_year: the levels of the picture, in percent
_FY_ROWS = [5, 10, 15, 18, 20, 22, 25]


def first_year_picture(seen) -> str:
    """Ireland's share of data centers for each year from 2015 to 2024 as bars; under them, for seven levels, the
    first year the learner's first_year gives, blue where it is the course's and purple where not, next to the
    course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["first_year"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(IRELAND), level) for level in _FY_ROWS]) if fn else None
    if type(got) is not list:
        return _none(w)
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts = []
    y0 = _share_bars(w, lang, parts, 34)
    parts += [_t(8, y0 + 8, w["level"], 8, 500, ink3), _t(234, y0 + 8, w["mine"], 8, 500, ink3, "middle"),
              _t(322, y0 + 8, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, (level, v) in enumerate(zip(_FY_ROWS, got)):
        y = y0 + 16 + i * 17
        c = first_year(IRELAND, level)
        good = _same_values(v, c) and not isinstance(v, bool)
        right_ += good
        shown = _year_text(v)
        label = w["at_least"].format(n=level)
        parts.append(_t(8, y + 8.5, label, 8.5, 500, ink2))
        parts += _number_cell(204, y, shown, good, 60.0)
        parts.append(_t(322, y + 8.5, str(c), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {shown}")
    off = right_ < len(_FY_ROWS)
    height = _foot(w, parts, y0 + 16 + len(_FY_ROWS) * 17 + 4, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "first_year")(copy.deepcopy(IRELAND), level) for level in _FY_ROWS]
                          for name, code in (("fraction", _FY_FRACTION), ("early", _FY_UPSIDE), ("early", _FY_GWH),
                                             ("round", _FY_ROUND))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, first_year):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("first_year", lang, parts, height, off, alt_rows, note_)


# covered: the limits of the picture, in kW
_CO_ROWS = [0, 40, 500, 1000, 10000, 60000]


def covered_picture(seen) -> str:
    """For six limits of IT power, how many of the eight data centers of the made-up region report, and the share of
    their electricity the learner's covered gives, blue where it is the course's and purple where not, next to the
    course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["covered"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(CENTERS), limit) for limit in _CO_ROWS]) if fn else None
    if type(got) is not list or any(v is None for v in got):
        return _none(w)
    rows = [(w["limit"].format(n=_num(limit, 0, lang)),
             w["of"].format(n=sum(1 for _, kw, _ in CENTERS if kw >= limit), m=len(CENTERS))) for limit in _CO_ROWS]
    course = [covered(CENTERS, limit) for limit in _CO_ROWS]
    parts, right_, alt_rows = _cells(w, lang, [w["report"]], rows, got, course, 2)
    y = 44 + len(_CO_ROWS) * 17 + 6
    parts.append(_t(8, y + 8, w["region"], 8.5, 500, _COLORS[3]))
    off = right_ < len(_CO_ROWS)
    height = _foot(w, parts, y + 16, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "covered")(copy.deepcopy(CENTERS), limit) for limit in _CO_ROWS]
                          for name, code in (("energy", _CO_ENERGY), ("small", _CO_SMALL), ("fixed", _CO_FIXED),
                                             ("more", _CO_MORE))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, covered):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("covered", lang, parts, height, off, alt_rows, note_)


# net: the rebounds of the picture with the CO2 of AI itself in 2035, and no rebound with that of 2024
_NE_ROWS = [("2035", 0, OWN_2035), ("2035", 0.25, OWN_2035), ("2035", 0.5, OWN_2035), ("2035", 0.75, OWN_2035),
            ("2035", 0.9, OWN_2035), ("2024", 0, OWN_2024)]


def net_picture(seen) -> str:
    """For six rows of a rebound and the CO2 of data centers, with the 1,400 million tons that AI could save, the
    net effect the learner's net gives, blue where it is the course's and purple where not, next to the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["net"]
    fn = _fn(seen)
    got = _call(lambda: [fn(SAVED, r, own) for _, r, own in _NE_ROWS]) if fn else None
    if type(got) is not list or any(v is None for v in got):
        return _none(w)
    rows = [(w["own_year"].format(year=year), f"{_num(r * 100, 0, lang)}%", _num(SAVED * (1 - r), 0, lang),
             _num(own, 0, lang)) for year, r, own in _NE_ROWS]
    course = [net(SAVED, r, own) for _, r, own in _NE_ROWS]
    parts, right_, alt_rows = _cells(w, lang, [w["rebound"], w["left"], w["own"]], rows, got, course, 0)
    off = right_ < len(_NE_ROWS)
    height = _foot(w, parts, 44 + len(_NE_ROWS) * 17 + 4, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "net")(SAVED, r, own) for _, r, own in _NE_ROWS]
                          for name, code in (("amount", _NE_AMOUNT), ("kept", _NE_KEPT), ("late", _NE_LATE),
                                             ("gross", _NE_GROSS), ("floor", _NE_FLOOR))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, net):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("net", lang, parts, height, off, alt_rows, note_)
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
_IRELAND = Named(IRELAND, "C.IRELAND")
_CENTERS = Named(CENTERS, "C.CENTERS")


def _named(value) -> Named:
    """A list made up for a case, written as Python writes it."""
    return Named(value, _written(value))


def _fy(fill: str) -> str:
    return (f"def first_year(rows, level):\n    for year, dc_gwh, total_gwh in rows:\n        if {fill}:\n"
            "            return year\n    return None\n")


_FY_START = _fy("...")
_FY = _fy("100 * dc_gwh / total_gwh >= level")
_FY_FRACTION = _fy("dc_gwh / total_gwh >= level")          # the share as a fraction, compared with a percent
_FY_UPSIDE = _fy("100 * total_gwh / dc_gwh >= level")      # the whole divided by the part
_FY_GWH = _fy("dc_gwh >= level")                           # the GWh themselves, not the share
_FY_ROUND = _fy("round(100 * dc_gwh / total_gwh) >= level")   # almost: the share rounded, as the CSO prints it
_FY_MORE = _fy("100 * dc_gwh / total_gwh > level")          # almost: more than the level, not at least


def _co(fill: str) -> str:
    return ("def covered(centers, limit):\n    reported = 0\n    total = 0\n    for name, it_kw, mwh in centers:\n"
            f"        total = total + mwh\n        if {fill}:\n            reported = reported + mwh\n"
            "    return 100 * reported / total\n")


_CO_START = _co("...")
_CO = _co("it_kw >= limit")
_CO_ENERGY = _co("mwh >= limit")      # the MWh of a year compared with the limit of power
_CO_SMALL = _co("it_kw < limit")      # the data centers below the limit
_CO_FIXED = _co("it_kw >= 500")       # always the limit of the directive
_CO_MORE = _co("it_kw > limit")       # almost: a data center of exactly the limit left out


def _ne(fill: str) -> str:
    return f"def net(saved, rebound, own):\n    return {fill}\n"


_NE_START = _ne("...")
_NE = _ne("saved * (1 - rebound) - own")
_NE_AMOUNT = _ne("saved - rebound - own")              # the rebound taken off as an amount, not as a share
_NE_KEPT = _ne("saved * rebound - own")                # the rebound taken as the part that is kept
_NE_LATE = _ne("(saved - own) * (1 - rebound)")        # the rebound also taken off the CO2 of AI itself
_NE_GROSS = _ne("saved * (1 - rebound)")               # the CO2 of AI itself left out
_NE_FLOOR = _ne("max(0, saved * (1 - rebound) - own)")   # almost: a net cost shown as zero

_FY_HIDDEN = [(_IRELAND, 18), (_IRELAND, 22), (_IRELAND, 5), (_IRELAND, 15), (_IRELAND, 25),
              (_named([(2030, 25, 100)]), 25), (_named([(2001, 1, 100), (2002, 30, 100)]), 20), (_IRELAND, 0)]
_CO_HIDDEN = [(_CENTERS, 0), (_CENTERS, 1000), (_CENTERS, 60000), (_CENTERS, 40), (_CENTERS, 100000),
              (_named([("X", 500, 100), ("Y", 100, 100)]), 500), (_named([("X", 600, 30), ("Y", 400, 10)]), 500),
              (_named([("X", 450, 10)]), 500)]
_NE_HIDDEN = [(1400, 0.75, 350), (1400, 0.9, 350), (1400, 0.2, 467), (100, 0, 0), (0, 0, 180), (1400, 1, 350),
              (500, 0.1, 100), (1400, 0.25, 180)]
EXERCISES = {
    "first_year": FunctionBox(
        name="first_year",
        function="first_year",
        start=_FY_START,
        solution=_FY,
        visible=[(_IRELAND, 10), (_IRELAND, 20)],
        hidden=_FY_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=first_year_picture,
        mistakes=[
            Mistake("fraction", wrong=_FY_FRACTION,
                    en="`{call}` gives {got}, and it should give {want}: `dc_gwh / total_gwh` is a fraction, such as "
                       "0.2, and `level` a percent, such as 20, so the fraction never reaches it. What do you "
                       "multiply the fraction by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `dc_gwh / total_gwh` is een fractie, zoals "
                       "0,2, en `level` een percentage, zoals 20, en zo haalt de fractie het nooit. Waarmee "
                       "vermenigvuldig je de fractie?"),
            Mistake("upside", wrong=_FY_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: you divide all the electricity by the "
                       "electricity of data centers, which is far above any level from the first year on. Which "
                       "number goes on top in a share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt alle stroom door de stroom van de "
                       "datacenters, en dat ligt vanaf het eerste jaar ver boven elk niveau. Welk getal komt boven de "
                       "streep in een aandeel?"),
            Mistake("gwh", wrong=_FY_GWH,
                    en="`{call}` gives {got}, and it should give {want}: you compare the GWh of data centers with a "
                       "percent, and 1,238 GWh is already more than 20. What part of all the electricity do the GWh "
                       "make?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt de GWh van de datacenters met "
                       "een percentage, en 1.238 GWh is al meer dan 20. Welk deel van alle stroom vormen de GWh?"),
            Mistake("more", wrong=_FY_MORE, state="almost",
                    en="Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                       "{want}: the share of that row is exactly the level, and at least means the level itself "
                       "counts too. Which comparison also holds for an equal share?",
                    nl="Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet {want} "
                       "zijn: het aandeel van deze rij is precies het niveau, en bij minstens telt het niveau zelf "
                       "ook mee. Welke vergelijking klopt ook bij een gelijk aandeel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test of a row: the share of data centers in percent, "
                            "`100 * dc_gwh / total_gwh`, at least `level`.",
                      "nl": "Vervang de `...` door de test van een rij: het aandeel van de datacenters in procenten, "
                            "`100 * dc_gwh / total_gwh`, minstens `level`."},
            "arguments": _args_text("rows, level", {"en": "the rows of a country and a level",
                                                    "nl": "de rijen van een land en een niveau"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each row test whether "
                            "`100 * dc_gwh / total_gwh` is at least `level`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Test elke rij of "
                            "`100 * dc_gwh / total_gwh` minstens `level` is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Do you compare the share itself, or a rounded share, as the CSO prints it?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Vergelijk je het aandeel zelf, of een afgerond aandeel, zoals het CSO het "
                             "afdrukt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which year did data centers pass the 18% "
                              "of all urban households?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk jaar kwamen de datacenters boven "
                              "de 18% van alle huishoudens in de steden?"},
        },
    ),
    "covered": FunctionBox(
        name="covered",
        function="covered",
        start=_CO_START,
        solution=_CO,
        visible=[(_CENTERS, 500), (_CENTERS, 10000)],
        hidden=_CO_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=covered_picture,
        mistakes=[
            Mistake("energy", wrong=_CO_ENERGY,
                    en="`{call}` gives {got}, and it should give {want}: you compare the MWh of a year with the "
                       "limit, and the limit is a power in kW. Which name holds the IT power of a data center?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt de MWh van een jaar met de "
                       "grens, en de grens is een vermogen in kW. Welke naam bevat het IT-vermogen van een "
                       "datacenter?"),
            Mistake("small", wrong=_CO_SMALL,
                    en="`{call}` gives {got}, and it should give {want}: that is the share of the data centers below "
                       "the limit, the ones that need not report. Which side of the limit reports?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het aandeel van de datacenters onder de "
                       "grens, en deze hoeven niets te melden. Welke kant van de grens rapporteert?"),
            Mistake("fixed", wrong=_CO_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your test always uses 500 kW. Which name "
                       "holds the limit of the case?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test gebruikt altijd 500 kW. Welke naam "
                       "bevat de grens van het geval?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test of a data center: its IT power, `it_kw`, at least "
                            "`limit`.",
                      "nl": "Vervang de `...` door de test van een datacenter: het IT-vermogen, `it_kw`, minstens "
                            "`limit`."},
            "arguments": _args_text("centers, limit", {"en": "the data centers of a region and a limit",
                                                       "nl": "de datacenters van een regio en een grens"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each data center count when its "
                            "`it_kw` is at least `limit`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elk datacenter mee als `it_kw` "
                            "minstens `limit` is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. The rule holds from 500 kW on: does a data center of exactly the limit count?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. De regel geldt vanaf 500 kW: telt een datacenter van precies de grens "
                             "mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the eight data centers report, and "
                              "which share of the electricity do they hold?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de acht datacenters "
                              "rapporteren, en welk deel van de stroom gebruiken deze samen?"},
        },
    ),
    "net": FunctionBox(
        name="net",
        function="net",
        start=_NE_START,
        solution=_NE,
        visible=[(1400, 0, 350), (1400, 0.5, 350)],
        hidden=_NE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=net_picture,
        mistakes=[
            Mistake("amount", wrong=_NE_AMOUNT,
                    en="`{call}` gives {got}, and it should give {want}: you take `rebound` off as an amount, and it "
                       "is a share of the saving, such as 0.5 for half. What do you multiply `saved` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je haalt `rebound` eraf als een hoeveelheid, "
                       "terwijl het een deel van de besparing is, zoals 0,5 voor de helft. Waarmee vermenigvuldig je "
                       "`saved`?"),
            Mistake("kept", wrong=_NE_KEPT,
                    en="`{call}` gives {got}, and it should give {want}: `saved * rebound` is the part that the "
                       "rebound eats, not the part that is left. What is left of the saving?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `saved * rebound` is het deel dat het "
                       "terugslageffect opeet, niet het deel dat overblijft. Wat blijft er over van de besparing?"),
            Mistake("late", wrong=_NE_LATE,
                    en="`{call}` gives {got}, and it should give {want}: the rebound eats a part of the saving, but "
                       "not of the CO2 of AI itself, which stays whole. What do you take `own` off?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het terugslageffect eet een deel van de "
                       "besparing op, alleen niet van de CO2 van AI zelf: deze blijft heel. Waarvan haal je `own` "
                       "af?"),
            Mistake("gross", wrong=_NE_GROSS,
                    en="`{call}` gives {got}, and it should give {want}: the CO2 of AI itself is left out. Where "
                       "does `own` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de CO2 van AI zelf ontbreekt. Waar doet "
                       "`own` mee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what is left of `saved` after the rebound, minus `own`.",
                      "nl": "Vervang de `...` door wat er van `saved` overblijft na het terugslageffect, min "
                            "`own`."},
            "arguments": _args_text("saved, rebound, own", {"en": "a saving, a rebound and the CO2 of AI itself",
                                                            "nl": "een besparing, een terugslag en de CO2 van AI "
                                                                  "zelf"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you multiply `saved` by "
                            "`1 - rebound`, and take `own` off?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldig je `saved` met "
                            "`1 - rebound`, en haal je `own` eraf?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Can the net effect be below zero, when AI costs more CO2 than it saves?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Kan het netto-effect onder nul liggen, als AI meer CO2 kost dan het "
                             "bespaart?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: from which rebound on does AI cost more CO2 "
                              "than it saves?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: vanaf welk terugslageffect kost AI meer "
                              "CO2 dan het bespaart?"},
        },
    ),
}

REQUIRED = ["first_year", "covered", "net", "recall"]

CASES = [
    ("first_year", _FY_START, "empty", None),
    ("first_year", "", "empty", None),
    ("first_year", _FY, "correct", None),
    ("first_year", _fy("dc_gwh / total_gwh * 100 >= level"), "correct", None),
    ("first_year", _fy("level <= 100 * dc_gwh / total_gwh"), "correct", None),
    ("first_year", "def first_year(rows, level):\n    for year, dc_gwh, total_gwh in rows:\n"
                   "        if 100 * dc_gwh / total_gwh >= level:\n            return year\n", "correct", None),
    ("first_year", _FY_FRACTION, "wrong", "fraction"),
    ("first_year", _FY_UPSIDE, "wrong", "upside"),
    ("first_year", _FY_GWH, "wrong", "gwh"),
    ("first_year", _FY_ROUND, "almost", None),
    ("first_year", _FY_MORE, "almost", "more"),
    ("first_year", _fy("100 * dc_gwh / total_gwh < level"), "wrong", None),
    ("first_year", _fy("100 * dc_gwh /"), "error", None),
    ("first_year", _FY.replace("def first_year(rows, level):", "def first_year(rows):"), "error", "arguments"),
    ("first_year", _FY.replace("            return year\n", "            print(year)\n"), "wrong", "prints"),
    ("first_year", _FY + "    more = ...\n", "wrong", "dots-left"),
    ("first_year", "x = 1\n", "wrong", "no-function"),
    ("first_year", _FY.replace("            return year\n", "            answer = year\n"), "wrong", "unreached"),
    ("covered", _CO_START, "empty", None),
    ("covered", "", "empty", None),
    ("covered", _CO, "correct", None),
    ("covered", _co("limit <= it_kw"), "correct", None),
    ("covered", _co("not it_kw < limit"), "correct", None),
    ("covered", _CO_ENERGY, "wrong", "energy"),
    ("covered", _CO_SMALL, "wrong", "small"),
    ("covered", _CO_FIXED, "wrong", "fixed"),
    ("covered", _CO_MORE, "almost", None),
    ("covered", _co("it_kw <= limit"), "wrong", None),
    ("covered", _co("it_kw >="), "error", None),
    ("covered", _CO.replace("def covered(centers, limit):", "def covered(centers):"), "error", "arguments"),
    ("covered", _CO.replace("    return 100 * reported / total\n", "    answer = 100 * reported / total\n"), "wrong",
     "no-return"),
    ("covered", _CO.replace("    return 100 * reported / total\n", "    print(100 * reported / total)\n"), "wrong",
     "prints"),
    ("covered", _CO + "    more = ...\n", "wrong", "dots-left"),
    ("covered", "x = 1\n", "wrong", "no-function"),
    ("net", _NE_START, "empty", None),
    ("net", "", "empty", None),
    ("net", _NE, "correct", None),
    ("net", _ne("saved - saved * rebound - own"), "correct", None),
    ("net", _ne("(1 - rebound) * saved - own"), "correct", None),
    ("net", _NE_AMOUNT, "wrong", "amount"),
    ("net", _NE_KEPT, "wrong", "kept"),
    ("net", _NE_LATE, "wrong", "late"),
    ("net", _NE_GROSS, "wrong", "gross"),
    ("net", _NE_FLOOR, "almost", None),
    ("net", _ne("saved * (1 + rebound) - own"), "wrong", None),
    ("net", _ne("saved * (1 -"), "error", None),
    ("net", _NE.replace("def net(saved, rebound, own):", "def net(saved, rebound):"), "error", "arguments"),
    ("net", _NE.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("net", _NE.replace("    return saved * (1 - rebound) - own\n", "    print(saved * (1 - rebound) - own)\n"),
     "wrong", "prints"),
    ("net", _NE + "    more = ...\n", "wrong", "dots-left"),
    ("net", "x = 1\n", "wrong", "no-function"),
]
