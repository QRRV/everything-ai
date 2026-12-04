# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-digital-sovereignty: per_person turns an amount in billions of euros into euros per person
for a population in millions; per_person_eur first turns an amount in dollars into euros at an exchange rate; and
outside adds up the parts of a market that belong to providers from outside a home region.

Sources, read on 4 December 2026. The sources write their own amounts in euros or in dollars.
- Synergy Research Group, European Cloud Providers' Local Market Share Now Holds Steady at 15%, 24 July 2025,
  https://www.srgresearch.com/articles/european-cloud-providers-local-market-share-now-holds-steady-at-15:
  "European cloud providers’ market share dropped from 29% in 2017 to 15% in 2022", "though it has stayed relatively
  constant at around 15% since then"; Amazon, Microsoft and Google: "These three leading global cloud providers now
  account for 70% of the regional market."; the market in Europe grew to 61 billion euros in 2024.
- Stanford HAI, Artificial Intelligence Index Report 2025, April 2025, as a PDF at
  https://epale.ec.europa.eu/system/files/2025-04/hai_ai_index_report_2025.pdf: "In 2024, U.S.-based institutions
  produced 40 notable AI models, compared to China’s 15 and Europe’s three."
- European Commission, The Draghi report on EU competitiveness, last reviewed on 26 June 2026,
  https://commission.europa.eu/topics/eu-competitiveness/draghi-report_en: in September 2023, Ursula von der Leyen,
  President of the European Commission, asked Mario Draghi to prepare a report on the future of European
  competitiveness; its parts A and B are dated 9 September 2024.
- Mario Draghi, speech to the European Parliament, 17 September 2024,
  https://commission.europa.eu/document/download/fcbc7ada-213b-4679-83f7-69a4c2127a25_en:
  "EUR 750-800 billion in additional investment will be required each year."; "The effort would be more than double
  that of Marshall Plan."; Europeans "import over 80% of our digital technology."; "Only four of the world's top
  50 tech companies are European."; the EU could support AI by "making available its unique network of
  high-performance computers."; "The cost of training frontier AI models is still high".
- Mario Draghi, The future of European competitiveness, Part A: A competitiveness strategy for Europe, September
  2024,
  https://commission.europa.eu/document/download/97e481fd-2dc3-412d-be4c-f152a8232961_en?filename=The%20future%20of%20European%20competitiveness%20_%20A%20competitiveness%20strategy%20for%20Europe.pdf:
  "the investment share in Europe will have to rise by around 5 percentage points of GDP to levels last seen in the
  1960s and 70s."; "the additional investments provided by the Marshall Plan between 1948-51 amounted to around 1-2%
  of GDP annually."; "For chips production, 75-90% of global wafer fabrication capacity is in Asia."; from 2013 to
  2023, the share of the EU in global tech revenues dropped from 22% to 18%, while the share of the US rose from 30%
  to 38%.
- The White House, Fact Sheet: CHIPS and Science Act Will Lower Costs, Create Jobs, Strengthen Supply Chains, and
  Counter China, 9 August 2022,
  https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2022/08/09/fact-sheet-chips-and-science-act-will-lower-costs-create-jobs-strengthen-supply-chains-and-counter-china:
  "Today, President Biden will sign into law the bipartisan CHIPS and Science Act of 2022"; the act provides 52.7
  billion dollars for American semiconductor research, development, manufacturing and workforce development, among
  them 39 billion dollars in manufacturing incentives and 13.2 billion dollars in R&D and workforce development, and
  500 million dollars for international security of information and communications technology; it creates a 25
  percent investment tax credit for semiconductor manufacturing; the US "today produces about 10 percent of the
  world's supply" of chips, and "we rely on East Asia for 75 percent of global production."; the act comes with
  guardrails, "ensuring that recipients do not build certain facilities in China and other countries of concern".
- European Central Bank reference rates, as reproduced by Pound Sterling Live,
  https://www.poundsterlinglive.com/ecb/exchange-rates/eurusd?year=2022: on 9 August 2022, one euro was worth 1.0234
  dollars.
- European Commission, European Chips Act, last updated on 24 July 2024,
  https://digital-strategy.ec.europa.eu/en/factpages/chips-act: "The Chips Act entered into force on 21 September
  2023."; "The Chips Act should result in public investments of more than €43 billion."; "more than €100 billion of
  policy-driven investment will support the Chips Act until 2030"; the goal is "doubling our global market share to
  20% in 2030", while "the EU has only roughly 10% of global market share".
- European Commission, news of 21 September 2023,
  https://digital-strategy.ec.europa.eu/en/news/digital-sovereignty-european-chips-act-enters-force: its title is
  "Digital sovereignty: European Chips Act enters into force".
- Council of the European Union, EU chips industry, last reviewed on 11 September 2026,
  https://www.consilium.europa.eu/en/policies/eu-chips-industry/: "the chips act has helped mobilise more than €52
  billion in public and private investment"; "the EU produces less than 10% of global semiconductors"; for the most
  advanced chips, the EU is "almost entirely dependent on the United States and Asia"; the Commission proposed a
  chips act 2.0 on 3 June 2026.
- European Court of Auditors, Microchips: EU off the pace in a global race, press release on special report 12/2025,
  https://www.eca.europa.eu/ECAHTMLNews/NEWS-SR-2025-12/en/body.html: "It is very unlikely that the EU will meet its
  target of a 20 % share of the global market for microchips by 2030"; the forecast of the Commission of July 2024
  puts the share of the EU "from 9.8 % in 2022 to just 11.7 % by 2030"; the target "was essentially aspirational";
  "The Commission is responsible for only 5 % (€4.5 billion)" of "the €86 billion in estimated funding for the Chips
  Act up to 2030", and "The remainder is expected to come from member states and industry."; "The EU urgently needs a
  reality check in its strategy for the microchips sector"; Annemie Turtelboom is the member of the Court in charge
  of the audit.
- European Commission, AI Factories, last updated on 20 October 2026,
  https://digital-strategy.ec.europa.eu/en/policies/ai-factories: "AI Factories are dynamic ecosystems that foster
  innovation, collaboration, and development"; "Currently, 19 AI Factories and 13 Antennas" in 16 countries, among
  them the Netherlands; the investment "will reach €10 billion through the EuroHPC JU" from 2021 to 2027; the plan is
  "to establish up to seven AI Gigafactories across Europe", with "over 100,000 advanced AI processors".
- EuroHPC Joint Undertaking, news of 10 October 2025,
  https://www.eurohpc-ju.europa.eu/eurohpc-ju-selects-six-additional-ai-factories-expand-europes-ai-capabilities-2025-10-10_en:
  "So far, 19 sites across Europe have been selected to host AI Factories."; the Dutch AI factory is run by the
  AIFNL Foundation, SURF, Samenwerking Noord, TNO and AIC4NL.
- Rijksoverheid, Nederland zet in op 200 miljoen euro voor AI-fabriek in Groningen, 27 June 2025,
  https://www.rijksoverheid.nl/actueel/nieuws/2025/06/27/nederland-zet-in-op-200-miljoen-euro-voor-aifabriek-in-groningen:
  the cabinet and the region together put 200 million euros into a Dutch AI factory in Groningen: 70 million from the
  cabinet, 60 million from the region, and 70 million asked from the EU; the factory should be in use in 2026, at full
  power early in 2027, if the application goes as planned.
- European Commission, EU launches InvestAI initiative to mobilise €200 billion of investment in artificial
  intelligence, 11 February 2025,
  https://digital-strategy.ec.europa.eu/en/news/eu-launches-investai-initiative-mobilise-eu200-billion-investment-artificial-intelligence:
  "an initiative to mobilise €200 billion for investment in AI"; "a new European fund of €20 billion for AI
  gigafactories"; Ursula von der Leyen: "we will mobilise unprecedented capital through InvestAI for European AI
  gigafactories."
- European Commission, AI Gigafactories,
  https://commission.europa.eu/topics/competitiveness/competitiveness-coordination-tool-projects/ai-gigafactories_en:
  "EUR 20 billion will be mobilised to finance the deployment of several AIGF across the EU"; a call for interest
  "produced 77 proposals to set up AIGFs in 16 Member States across 60 different sites"; "The European
  High-Performance Computing Joint Undertaking published the official call in July 2026."
- Eurostat, news of 11 July 2025, https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20250711-1: "On 1
  January 2025, the EU population was estimated at 450.4 million inhabitants".
- US Census Bureau, news of 22 December 2022,
  https://www.census.gov/newsroom/press-releases/2022/2022-population-estimates.html: the US resident population grew
  by 0.4% "to 333,287,557 in 2022".

The plans are written per person to compare their size, not what they buy: they cover different years, and some
count private investment too. The values of the learner in the pictures are cut short and written with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-digital-sovereignty"
LANGS = ("en", "nl")

EU = 450.4      # people in the EU on 1 January 2025, in millions (Eurostat)
US = 333.3      # people in the US in 2022, in millions (US Census Bureau: 333,287,557)
RATE = 1.0234   # dollars for one euro on 9 August 2022, the day the US CHIPS and Science Act was signed (ECB)

# The cloud market in Europe in 2024, by Synergy Research Group: each row holds a provider or a group of providers,
# the region its companies come from, and its part of the market in percent. The others are neither the three large
# providers nor European.
CLOUD = [("Amazon, Microsoft and Google", "US", 70), ("European providers", "EU", 15), ("others", "other", 15)]
# Notable AI models of 2024 by the AI Index 2025, for the three regions it names: here the part is a number of models.
MODELS = [("United States", "US", 40), ("China", "China", 15), ("Europe", "EU", 3)]

# Plans of the text, with their amounts in billions: the public investment the EU Chips Act should bring, what the
# AI factories get through EuroHPC from 2021 to 2027, what InvestAI should mobilize, and the extra investment the
# Draghi report asks for each year, at the top of its range of 750 to 800 billion euros.
EU_CHIPS = 43
FACTORIES = 10
INVESTAI = 200
DRAGHI = 800
# The US CHIPS and Science Act in billions of dollars: all of it, and its two largest parts.
US_CHIPS = 52.7
US_MAKING = 39
US_RESEARCH = 13.2


def per_person(amount, people):
    return amount * 1000 / people


def per_person_eur(dollars, rate, people):
    euros = dollars / rate
    return per_person(euros, people)


def outside(market, home):
    total = 0
    for name, region, part in market:
        if region != home:
            total = total + part
    return total


def numbers() -> dict:
    """The numbers the text uses, worked out from the lesson's data."""
    return {
        "eu_chips": round(per_person(EU_CHIPS, EU), 2),                  # 95.47 euros per European
        "factories": round(per_person(FACTORIES, EU), 2),                # 22.2
        "investai": round(per_person(INVESTAI, EU), 2),                  # 444.05
        "draghi": round(per_person(DRAGHI, EU), 2),                      # 1,776.2 a year, at 800 billion
        "draghi_low": round(per_person(750, EU), 2),                     # 1,665.19 a year, at 750 billion
        "us_chips_eur": round(US_CHIPS / RATE, 1),                       # 51.5 billion euros
        "us_chips": round(per_person_eur(US_CHIPS, RATE, US), 2),        # 154.5 euros per American
        "us_making": round(per_person_eur(US_MAKING, RATE, US), 2),      # 114.34
        "us_research": round(per_person_eur(US_RESEARCH, RATE, US), 2),  # 38.7
        "chips_funding": round(per_person(86, EU), 2),                   # 190.94: the 86 billion of the auditors
        "cloud_outside": outside(CLOUD, "EU"),                           # 85%
        "models_outside": outside(MODELS, "EU"),                         # 55 of 58 models
        "models_total": outside(MODELS, "nowhere"),                      # 58
        "cloud_us_outside": outside(CLOUD, "US"),                        # 30%
        "nl_factory": 70 + 60 + 70,                                      # 200 million euros in Groningen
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
        "title": "Who Europe depends on, and what it spends",
        "cloud": "The cloud market in Europe in 2024",
        "three": "70%: Amazon, Microsoft, Google",
        "eu": "EU 15%",
        "other": "rest 15%",
        "cloud_out": "outside Europe: {n}%",
        "models": "Notable AI models of 2024",
        "us": "US {n}",
        "china": "China {n}",
        "models_out": "outside Europe: {n} of {total}",
        "europe": "Europe",
        "money": "Per person in its own region, in euros",
        "rows": ("US CHIPS Act", "EU Chips Act", "AI factories", "InvestAI"),
        "draghi": ("Draghi: 750 to 800 billion euros more each year,",
                   "up to {n} euros per European, every year."),
        "source": ("Synergy, AI Index 2025, the White House, the EC,",
                   "Eurostat and US Census; read on 4 December 2026."),
        "alt": "Three parts. In 2024, Amazon, Microsoft and Google held 70% of the cloud market in Europe, European "
               "providers 15% and others 15%, so {cloud}% was outside Europe. Of the notable AI models of 2024, 40 "
               "came from the US, 15 from China and 3 from Europe: {models} of {total} outside Europe. Per person in "
               "its own region: the US CHIPS Act {us} euros, the EU Chips Act {eu}, the AI factories {factories} "
               "and InvestAI {investai}; the Draghi report asks up to {draghi} euros per European every year.",
    },
    "nl": {
        "title": "Waar Europa van afhangt, en wat het uitgeeft",
        "cloud": "De cloudmarkt in Europa in 2024",
        "three": "70%: Amazon, Microsoft, Google",
        "eu": "EU 15%",
        "other": "rest 15%",
        "cloud_out": "buiten Europa: {n}%",
        "models": "Opvallende AI-modellen van 2024",
        "us": "VS {n}",
        "china": "China {n}",
        "models_out": "buiten Europa: {n} van {total}",
        "europe": "Europa",
        "money": "Per persoon in de eigen regio, in euro",
        "rows": ("US CHIPS Act", "EU Chips Act", "AI-fabrieken", "InvestAI"),
        "draghi": ("Draghi: elk jaar 750 tot 800 miljard euro extra,",
                   "tot {n} euro per Europeaan, elk jaar weer."),
        "source": ("Synergy, AI Index 2025, het Witte Huis, de EC,",
                   "Eurostat en US Census; gelezen op 4 december 2026."),
        "alt": "Drie delen. In 2024 hadden Amazon, Microsoft en Google 70% van de cloudmarkt in Europa, Europese "
               "aanbieders 15% en overige aanbieders 15%: {cloud}% lag buiten Europa. Van de opvallende AI-modellen "
               "van 2024 kwamen er 40 uit de VS, 15 uit China en 3 uit Europa: {models} van de {total} buiten "
               "Europa. Per persoon in de eigen regio: de US CHIPS Act {us} euro, de EU Chips Act {eu}, de "
               "AI-fabrieken {factories} en InvestAI {investai}; het rapport-Draghi vraagt elk jaar tot {draghi} "
               "euro per Europeaan.",
    },
}


def _num(x, digits: int, lang: str) -> str:
    """A number as the text writes it: 1,776.20 in English, 1.776,20 in Dutch."""
    text_ = f"{x:,.{digits}f}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def _stacked(y: float, market: list, home: str, x0: float = 8.0, width: float = 314.0, labels: list | None = None
             ) -> list:
    """A market as one bar of height 14: a part for each row, in the order of the market; the parts of the home region
    framed in ink on a light ground, the parts from outside it filled. labels gives the text inside each part, or None
    for the region, in code type, and the part, when they fit."""
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    total = sum(r[2] for r in market) or 1
    parts, x = [], x0
    for k, (name, region, part) in enumerate(market):
        w = part / total * width
        mine = region == home
        parts.append(_rect(x, y, w, 14, "var(--ea-inset)" if mine else "var(--ea-line)", ink if mine else ink2, rx=1))
        text_ = labels[k] if labels else f"{region} {part:g}"
        if text_ and len(text_) * 4.6 + 6 <= w:
            parts.append(_t(x + (4 if k == 0 and labels else w / 2), y + 10, text_, 8, 700 if mine else 500, ink,
                            "start" if k == 0 and labels else "middle", "" if labels else _MONO))
        x += w
    return parts


def idea_picture(lang) -> str:
    """The cloud market in Europe and the notable AI models of 2024 as two bars, with the parts from outside Europe
    filled; below them what four plans come to per person in their own region, and the yearly sum of the Draghi
    report per European."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    f = numbers()
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 10.5, 700),
             _t(8, 34, w["cloud"], 8.5, 700, ink2)]
    parts += _stacked(40, CLOUD, "EU", labels=[w["three"], w["eu"], w["other"]])
    parts.append(_t(8, 67, w["cloud_out"].format(n=f["cloud_outside"]), 8.5, 700))
    parts.append(_t(8, 88, w["models"], 8.5, 700, ink2))
    parts += _stacked(94, MODELS, "EU", labels=[w["us"].format(n=40), w["china"].format(n=15), "3"])
    parts += [_t(8, 121, w["models_out"].format(n=f["models_outside"], total=f["models_total"]), 8.5, 700),
              _t(322, 121, w["europe"], 8, 500, ink2, "end"),
              _line(8, 132, 322, 132, ink3, 0.6),
              _t(8, 148, w["money"], 8.5, 700, ink2)]
    values = (f["us_chips"], f["eu_chips"], f["factories"], f["investai"])
    top = max(values)
    for i, (name, v) in enumerate(zip(w["rows"], values)):
        y = 156 + i * 18
        bar = v / top * 170
        parts += [_t(8, y + 9, name, 8.5, 500, ink2),
                  _rect(92, y, bar, 12, "var(--ea-line)", ink2, rx=1),
                  _t(92 + bar + 4, y + 9, _num(v, 2, lang), 8.5, 700, ink)]
    parts += [_t(8, 241, w["draghi"][0], 8.5, 700, ink),
              _t(8, 253, w["draghi"][1].format(n=_num(round(f["draghi"]), 0, lang)), 8.5, 700, ink),
              _t(8, 276, w["source"][0], 8, 500, ink3), _t(8, 287, w["source"][1], 8, 500, ink3)]
    alt = w["alt"].format(cloud=f["cloud_outside"], models=f["models_outside"], total=f["models_total"],
                          us=_num(f["us_chips"], 2, lang), eu=_num(f["eu_chips"], 2, lang),
                          factories=_num(f["factories"], 2, lang), investai=_num(f["investai"], 2, lang),
                          draghi=_num(round(f["draghi"]), 0, lang))
    return _svg(296, alt, parts)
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
        "yours": {"per_person": "your per_person", "per_person_eur": "your per_person_eur", "outside": "your outside"},
        "alt": {"per_person": "For five plans, the euros per person your per_person gives: {rows}.",
                "per_person_eur": "For the US CHIPS Act and its parts, the euros per American your per_person_eur "
                                  "gives: {rows}.",
                "outside": "For two markets and two home regions, the total your outside gives: {rows}."},
        "per_person": {
            "title": "Your per_person, for five plans",
            "intro": "For each plan, its amount in billions of euros and the people of its region in millions, then "
                     "what your `per_person` gives, in euros per person, and what the course's gives. The US CHIPS "
                     "Act is already in euros here.",
            "none": "No picture yet: once your function gives a number for each plan, it appears here.",
            "right": "Right: the EU Chips Act comes to about 95 euros per European, and the yearly sum of the Draghi "
                     "report to about 1,776. Why does an amount say little until you divide it by the number of "
                     "people?",
            "thousands": "Your values are a thousand times too small: billions divided by millions of people give "
                         "thousands of euros per person. By how much must you multiply the amount first?",
            "upside": "Your values are people per euro, not euros per person: you divide the people by the amount. "
                      "Which number goes on top?",
            "million": "Your values are a thousand times too large: a billion is a thousand millions, not a million "
                       "millions. By how much must you multiply the amount?",
            "fixed": "Your values are right for the plans of the EU, but not for the US CHIPS Act: your function "
                     "always divides by the people of the EU. Which name holds the number of people?",
            "off": "Some values differ from the course's. Do you turn the billions into millions, and divide by "
                   "`people`?",
            "elsewhere": "Right for these plans, but not for every case of the check. Does your `per_person` work for "
                         "any amount and any number of people?",
            "rows": {"eu_chips": "EU Chips Act", "factories": "AI factories", "investai": "InvestAI",
                     "draghi": "Draghi, a year", "us_chips": "US CHIPS Act"},
            "amount": "billions",
            "people": "millions",
            "mine": "yours",
            "course": "course",
            "count": "{n} of 5 values right",
        },
        "per_person_eur": {
            "title": "Your per_person_eur, for the US CHIPS Act",
            "intro": "For the US CHIPS Act and its two largest parts, the amount in billions of dollars and the rate "
                     "in dollars for one euro, then what your `per_person_eur` gives, in euros per American, and what "
                     "the course's gives. The last row takes a rate of 1.10, made up to compare.",
            "none": "No picture yet: once your function gives a number for each row, it appears here.",
            "right": "Right: the US CHIPS Act comes to about 155 euros per American, against about 95 euros per "
                     "European for the EU Chips Act; at 1.10 dollars for one euro, it would be about 144. Does more "
                     "money per person mean that an act works better?",
            "times": "Your values grow when one euro costs more dollars: you multiply by `rate`. If one euro costs "
                     "`rate` dollars, how many euros do you get for `dollars`?",
            "same": "Your values take the dollars as euros: `euros` gets the amount as it is. What do you do with "
                    "`rate`?",
            "upside": "Your values are tiny: you divide `rate` by `dollars`. Which of the two goes on top?",
            "fixed": "Your values are right at the rate of 9 August 2022, but not at another rate: your function always "
                     "uses 1.0234. Which name holds the rate?",
            "off": "Some values differ from the course's. Do you turn `dollars` into euros with `rate`, and give the "
                   "euros to `per_person`?",
            "elsewhere": "Right for these rows, but not for every case of the check. Does your `per_person_eur` work "
                         "for any rate and any number of people?",
            "rows": {"whole": "the whole act", "making": "manufacturing", "research": "research, workers",
                     "made_up": "whole act, 1.10"},
            "amount": "billions",
            "rate": "rate",
            "mine": "yours",
            "course": "course",
            "eu": "For comparison, the EU Chips Act: {n} euros per European.",
            "count": "{n} of 4 values right",
        },
        "outside": {
            "title": "Your outside, for two markets",
            "intro": "For `C.CLOUD` and `C.MODELS`, each with its home region, a bar with a part for each row: the "
                     "parts of the home region framed, the parts from outside it filled. On the right, the total your "
                     "`outside` gives, and the course's.",
            "none": "No picture yet: once your function gives a total for each market, it appears here.",
            "right": "Right: 85% of the cloud market in Europe and 55 of the 58 models come from outside Europe, while "
                     "seen from the US, only 30% of the cloud market in Europe is in other hands. What would digital "
                     "sovereignty ask of these numbers?",
            "inside": "Your totals count the home region itself, not the rest: with `==`, a row counts when its region "
                      "is `home`. Which sign counts the other regions?",
            "all": "Your totals count every row: you compare `name` with `home`, and no name is a region. Which value "
                   "of the row holds the region?",
            "fixed": "Your totals are right for Europe, but not with the US as home: your condition always compares "
                     "with `\"EU\"`. Which name holds the home region?",
            "off": "Some totals differ from the course's. Does your condition count a row when its region is not "
                   "`home`?",
            "elsewhere": "Right for these markets, but not for every case of the check. Does your `outside` work for "
                         "an empty market, or for a home that is not in the market?",
            "home": "home",
            "mine": "yours",
            "course": "course",
            "count": "{n} of 3 totals right",
        },
    },
    "nl": {
        "yours": {"per_person": "jouw per_person", "per_person_eur": "jouw per_person_eur", "outside": "jouw outside"},
        "alt": {"per_person": "Voor vijf plannen, de euro's per persoon van jouw per_person: {rows}.",
                "per_person_eur": "Voor de US CHIPS Act en de delen ervan, de euro's per Amerikaan van jouw "
                                  "per_person_eur: {rows}.",
                "outside": "Voor twee markten en twee thuisregio's, het totaal van jouw outside: {rows}."},
        "per_person": {
            "title": "Jouw per_person, voor vijf plannen",
            "intro": "Voor elk plan het bedrag in miljarden euro en de inwoners van de regio in miljoenen, dan de "
                     "uitkomst van jouw `per_person`, in euro per persoon, en de uitkomst van de course. De US CHIPS Act staat "
                     "hier al in euro.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elk plan, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: de EU Chips Act komt neer op ongeveer 95 euro per Europeaan, en het jaarbedrag van het "
                     "rapport-Draghi op ongeveer 1.776. Waarom zegt een bedrag weinig tot je het deelt door het aantal "
                     "mensen?",
            "thousands": "Je waarden zijn duizend keer te klein: miljarden gedeeld door miljoenen mensen geven "
                         "duizenden euro's per persoon. Met hoeveel moet je het bedrag eerst vermenigvuldigen?",
            "upside": "Je waarden zijn mensen per euro, geen euro's per persoon: je deelt de mensen door het bedrag. "
                      "Welk getal komt boven de streep?",
            "million": "Je waarden zijn duizend keer te groot: een miljard is duizend miljoen, geen miljoen miljoen. "
                       "Met hoeveel moet je het bedrag vermenigvuldigen?",
            "fixed": "Je waarden kloppen voor de plannen van de EU, niet voor de US CHIPS Act: je functie deelt altijd "
                     "door de inwoners van de EU. Welke naam bevat het aantal mensen?",
            "off": "Een paar waarden wijken af van de course. Maak je van de miljarden eerst miljoenen, en deel je "
                   "door `people`?",
            "elsewhere": "Goed voor deze plannen, alleen niet voor elk geval van de check. Werkt je `per_person` voor "
                         "elk bedrag en elk aantal mensen?",
            "rows": {"eu_chips": "EU Chips Act", "factories": "AI-fabrieken", "investai": "InvestAI",
                     "draghi": "Draghi, per jaar", "us_chips": "US CHIPS Act"},
            "amount": "miljard",
            "people": "miljoen",
            "mine": "jouw",
            "course": "course",
            "count": "{n} van 5 waarden goed",
        },
        "per_person_eur": {
            "title": "Jouw per_person_eur, voor de US CHIPS Act",
            "intro": "Voor de US CHIPS Act en de twee grootste delen ervan het bedrag in miljarden dollar en de koers "
                     "in dollar voor één euro, dan de uitkomst van jouw `per_person_eur`, in euro per Amerikaan, en "
                     "de uitkomst van de course. De laatste rij neemt een bedachte koers van 1,10, om te vergelijken.",
            "none": "Nog geen afbeelding: zodra je functie een getal geeft voor elke rij, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: de US CHIPS Act komt neer op ongeveer 155 euro per Amerikaan, tegen ongeveer 95 euro per "
                     "Europeaan voor de EU Chips Act; bij 1,10 dollar voor één euro zou het ongeveer 144 zijn. Betekent "
                     "meer geld per persoon dat een wet beter werkt?",
            "times": "Je waarden groeien als één euro meer dollars kost: je vermenigvuldigt met `rate`. Als één euro "
                     "`rate` dollar kost, hoeveel euro krijg je dan voor `dollars`?",
            "same": "Je waarden nemen de dollars als euro's: `euros` krijgt het bedrag zoals het is. Wat doe je met "
                    "`rate`?",
            "upside": "Je waarden zijn piepklein: je deelt `rate` door `dollars`. Welke van de twee komt boven de "
                      "streep?",
            "fixed": "Je waarden kloppen bij de koers van 9 augustus 2022, niet bij een andere koers: je functie "
                     "gebruikt altijd 1,0234. Welke naam bevat de koers?",
            "off": "Een paar waarden wijken af van de course. Maak je van `dollars` euro's met `rate`, en geef je de "
                   "euro's aan `per_person`?",
            "elsewhere": "Goed voor deze rijen, alleen niet voor elk geval van de check. Werkt je `per_person_eur` "
                         "voor elke koers en elk aantal mensen?",
            "rows": {"whole": "de hele wet", "making": "fabrieken", "research": "onderzoek, mensen",
                     "made_up": "hele wet, 1,10"},
            "amount": "miljard",
            "rate": "koers",
            "mine": "jouw",
            "course": "course",
            "eu": "Ter vergelijking, de EU Chips Act: {n} euro per Europeaan.",
            "count": "{n} van 4 waarden goed",
        },
        "outside": {
            "title": "Jouw outside, voor twee markten",
            "intro": "Voor `C.CLOUD` en `C.MODELS`, elk met een thuisregio, een balk met een deel voor elke rij: de "
                     "delen van de thuisregio omlijst, de delen van buiten de regio gevuld. Rechts het totaal van jouw "
                     "`outside`, en dat van de course.",
            "none": "Nog geen afbeelding: zodra je functie een totaal geeft voor elke markt, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: 85% van de cloudmarkt in Europa en 55 van de 58 modellen komen van buiten Europa, en "
                     "vanuit de VS gezien is slechts 30% van de cloudmarkt in Europa in andere handen. Wat vraagt "
                     "digitale soevereiniteit van deze getallen?",
            "inside": "Je totalen tellen de thuisregio zelf, niet de rest: met `==` telt een rij mee als de regio "
                      "`home` is. Welk teken telt de andere regio's?",
            "all": "Je totalen tellen elke rij: je vergelijkt `name` met `home`, en geen naam is een regio. Welke "
                   "waarde van de rij bevat de regio?",
            "fixed": "Je totalen kloppen voor Europa, niet met de VS als thuisregio: je voorwaarde vergelijkt altijd "
                     "met `\"EU\"`. Welke naam bevat de thuisregio?",
            "off": "Een paar totalen wijken af van de course. Telt je voorwaarde een rij mee als de regio niet "
                   "`home` is?",
            "elsewhere": "Goed voor deze markten, alleen niet voor elk geval van de check. Werkt je `outside` voor een "
                         "lege markt, of voor een thuisregio buiten de markt?",
            "home": "thuis",
            "mine": "jouw",
            "course": "course",
            "count": "{n} van 3 totalen goed",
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
    """A known wrong version of an exercise, as a function, for the notes under a picture; the wrong per_person_eur
    uses the course's own per_person."""
    names = dict(_EUR_NAMES)
    exec(code, names)   # noqa: S102   the course's own code text
    return names[name]


def _pick(mine: list, variants: dict) -> str:
    """The key of the first known answer whose values are the learner's, or "off"."""
    for key, rows in variants.items():
        if len(rows) == len(mine) and all(_same_values(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _value_text(v, lang: str) -> str:
    """A value of the learner's in a small cell: a number with two decimals, as the text writes it, anything else as
    Python writes it, cut short."""
    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and abs(v) < 1e9:
        return _cut(_num(v, 2, lang), 11)
    return _cut(_written(v), 11)


_PEOPLE = {"EU": EU, "US": US}
# per_person: the plans of the picture, with their amounts in billions of euros and their regions
_PP_ROWS = [("eu_chips", EU_CHIPS, "EU"), ("factories", FACTORIES, "EU"), ("investai", INVESTAI, "EU"),
            ("draghi", DRAGHI, "EU"), ("us_chips", US_CHIPS / RATE, "US")]
# per_person_eur: the US CHIPS Act and its two largest parts in billions of dollars, with a rate, and the whole act
# again at a rate made up to compare
_PE_ROWS = [("whole", US_CHIPS, RATE), ("making", US_MAKING, RATE), ("research", US_RESEARCH, RATE),
            ("made_up", US_CHIPS, 1.1)]


def _table(w, lang: str, heads: tuple, rows: list, got: list, course: list) -> tuple:
    """A table of rows: a name, two numbers of the course, the learner's value in a cell, blue where it is the
    course's and purple where not, and the course's value. Gives the parts, the number of right values and the alt
    rows."""
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts = [_t(150, 36, heads[0], 8, 500, ink3, "end"), _t(204, 36, heads[1], 8, 500, ink3, "end"),
             _t(243, 36, w["mine"], 8, 500, ink3, "middle"), _t(322, 36, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, ((label, a, b), v, c) in enumerate(zip(rows, got, course)):
        y = 44 + i * 17
        good = _same_values(v, c) and not isinstance(v, bool)
        right_ += good
        shown = _value_text(v, lang)
        parts += [_t(8, y + 8.5, label, 8.5, 500, ink2), _t(150, y + 8.5, a, 8.5, 500, ink2, "end"),
                  _t(204, y + 8.5, b, 8.5, 500, ink2, "end")]
        parts += _number_cell(214, y, shown, good, 58.0)
        parts.append(_t(322, y + 8.5, _num(c, 2, lang), 8.5, 500, ink2, "end"))
        alt_rows.append(f"{label}: {shown}")
    return parts, right_, alt_rows


def per_person_picture(seen) -> str:
    """For five plans, their amounts and the people of their regions, the euros per person the learner's per_person
    gives, blue where it is the course's and purple where not, next to the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["per_person"]
    fn = _fn(seen)
    got = _call(lambda: [fn(a, _PEOPLE[r]) for _, a, r in _PP_ROWS]) if fn else None
    if type(got) is not list or any(v is None for v in got):
        return _none(w)
    course = [per_person(a, _PEOPLE[r]) for _, a, r in _PP_ROWS]
    rows = [(w["rows"][k], _num(a, 1 if a % 1 else 0, lang), _num(_PEOPLE[r], 1, lang)) for k, a, r in _PP_ROWS]
    parts, right_, alt_rows = _table(w, lang, (w["amount"], w["people"]), rows, got, course)
    off = right_ < len(_PP_ROWS)
    height = _foot(w, parts, 44 + len(_PP_ROWS) * 17 + 4, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "per_person")(a, _PEOPLE[r]) for _, a, r in _PP_ROWS]
                          for name, code in (("thousands", _PP_THOUSANDS), ("upside", _PP_UPSIDE),
                                             ("million", _PP_MILLION), ("fixed", _PP_FIXED))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, per_person):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("per_person", lang, parts, height, off, alt_rows, note_)


def per_person_eur_picture(seen) -> str:
    """For the US CHIPS Act and its two largest parts, in dollars at the rate of the day it was signed, and the whole
    act at a rate made up to compare, the euros per American the learner's per_person_eur gives, blue where it is the
    course's and purple where not, next to the course's; below, the EU Chips Act per European."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["per_person_eur"]
    fn = _fn(seen)
    got = _call(lambda: [fn(d, r, US) for _, d, r in _PE_ROWS]) if fn else None
    if type(got) is not list or any(v is None for v in got):
        return _none(w)
    course = [per_person_eur(d, r, US) for _, d, r in _PE_ROWS]
    rows = [(w["rows"][k], _num(d, 1, lang), _num(r, 4 if r == RATE else 2, lang)) for k, d, r in _PE_ROWS]
    parts, right_, alt_rows = _table(w, lang, (w["amount"], w["rate"]), rows, got, course)
    y = 44 + len(_PE_ROWS) * 17 + 6
    parts.append(_t(8, y + 8, w["eu"].format(n=_num(per_person(EU_CHIPS, EU), 2, lang)), 8.5, 500, _COLORS[3]))
    off = right_ < len(_PE_ROWS)
    height = _foot(w, parts, y + 16, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "per_person_eur")(d, r, US) for _, d, r in _PE_ROWS]
                          for name, code in (("times", _PE_TIMES), ("same", _PE_SAME), ("upside", _PE_UPSIDE),
                                             ("fixed", _PE_FIXED))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, per_person_eur):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("per_person_eur", lang, parts, height, off, alt_rows, note_)


# outside: the markets of the picture, by their names, with a home region each
_OUT_ROWS = [("CLOUD", CLOUD, "EU"), ("MODELS", MODELS, "EU"), ("CLOUD", CLOUD, "US")]


def outside_picture(seen) -> str:
    """For C.CLOUD and C.MODELS with Europe as home, and C.CLOUD with the US as home, a bar with a part for each row,
    the home parts framed; on the right the total the learner's outside gives, blue where it is the course's and
    purple where not, and the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["outside"]
    fn = _fn(seen)
    got = _call(lambda: [fn(copy.deepcopy(m), h) for _, m, h in _OUT_ROWS]) if fn else None
    if type(got) is not list or any(v is None for v in got):
        return _none(w)
    ink2, ink3 = _COLORS[3], _COLORS[4]
    parts = [_t(262, 34, w["mine"], 8, 500, ink3, "middle"), _t(322, 34, w["course"], 8, 500, ink3, "end")]
    right_, alt_rows = 0, []
    for i, ((name, market, home), v) in enumerate(zip(_OUT_ROWS, got)):
        y = 44 + i * 40
        c = outside(market, home)
        good = _same_values(v, c) and not isinstance(v, bool)
        right_ += good
        shown = _cut(f"{v:g}" if isinstance(v, (int, float)) and not isinstance(v, bool) else _written(v), 8)
        parts.append(_t(8, y, f"C.{name}, {w['home']} \"{home}\"", 8.5, 700, ink2, "start", _MONO))
        parts += _stacked(y + 6, market, home, width=226.0)
        parts += _number_cell(240, y + 7.5, shown, good, 44.0)
        parts.append(_t(322, y + 16, f"{c:g}", 8.5, 500, ink2, "end"))
        alt_rows.append(f"C.{name} {home}: {shown}")
    off = right_ < len(_OUT_ROWS)
    height = _foot(w, parts, 44 + len(_OUT_ROWS) * 40 - 8, right_, off, [])
    if off:
        key = _pick(got, {name: [_variant(code, "outside")(copy.deepcopy(m), h) for _, m, h in _OUT_ROWS]
                          for name, code in (("inside", _OUT_INSIDE), ("all", _OUT_ALL), ("fixed", _OUT_FIXED))})
        note_ = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, outside):
        note_ = _note(w["elsewhere"], _LOSS_UI)
    else:
        note_ = _note(w["right"])
    return _figure("outside", lang, parts, height, off, alt_rows, note_)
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
_EU = Named(EU, "C.EU")
_US = Named(US, "C.US")
_RATE = Named(RATE, "C.RATE")
_CLOUD = Named(CLOUD, "C.CLOUD")
_MODELS = Named(MODELS, "C.MODELS")
_EUR_NAMES = {"per_person": per_person}   # what the box of per_person_eur may use


def _named(value) -> Named:
    """A market made up for a case, written as Python writes it."""
    return Named(value, _written(value))


def _pp(fill: str) -> str:
    return f"def per_person(amount, people):\n    return {fill}\n"


_PP_START = _pp("...")
_PP = _pp("amount * 1000 / people")
_PP_THOUSANDS = _pp("amount / people")             # thousands of euros per person
_PP_UPSIDE = _pp("people / amount")                # people per euro
_PP_MILLION = _pp("amount * 1000000 / people")     # a billion as a million millions
_PP_FIXED = _pp("amount * 1000 / 450.4")           # almost: always the people of the EU


def _pe(fill: str) -> str:
    return (f"def per_person_eur(dollars, rate, people):\n    euros = {fill}\n"
            "    return per_person(euros, people)\n")


_PE_START = _pe("...")
_PE = _pe("dollars / rate")
_PE_TIMES = _pe("dollars * rate")      # times the rate instead of divided by it
_PE_SAME = _pe("dollars")              # dollars taken as euros
_PE_UPSIDE = _pe("rate / dollars")     # the rate divided by the dollars
_PE_FIXED = _pe("dollars / 1.0234")    # almost: always the rate of 9 August 2022


def _out(fill: str) -> str:
    return ("def outside(market, home):\n    total = 0\n    for name, region, part in market:\n"
            f"        if {fill}:\n            total = total + part\n    return total\n")


_OUT_START = _out("...")
_OUT = _out("region != home")
_OUT_INSIDE = _out("region == home")   # the home region instead of the rest
_OUT_ALL = _out("name != home")        # the name instead of the region: every row counts
_OUT_FIXED = _out('region != "EU"')    # almost: always Europe as home

_SMALL = _named([("Alpha", "NL", 5), ("Beta", "NL", 7), ("Gamma", "DE", 2)])
_PP_HIDDEN = [(10, _EU), (200, _EU), (51.5, _US), (39, _US), (0.5, _EU), (1, 1), (2.5, 0.5), (750, _EU)]
_PE_HIDDEN = [(39, _RATE, _US), (0.5, _RATE, _US), (52.7, 1.1, _US), (10, 2, 1), (100, 0.5, 100), (1, 1, 1),
              (43, 0.9, _EU), (8, 1.25, 2)]
_OUT_HIDDEN = [(_CLOUD, "US"), (_MODELS, "US"), (_MODELS, "China"), (_CLOUD, "other"), (_named([]), "EU"),
               (_CLOUD, "Japan"), (_SMALL, "NL"), (_SMALL, "DE")]
EXERCISES = {
    "per_person": FunctionBox(
        name="per_person",
        function="per_person",
        start=_PP_START,
        solution=_PP,
        visible=[(43, _EU), (800, _EU)],
        hidden=_PP_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=per_person_picture,
        mistakes=[
            Mistake("thousands", wrong=_PP_THOUSANDS,
                    en="`{call}` gives {got}, and it should give {want}: billions divided by millions of people give "
                       "thousands of euros per person, not euros. How many millions are there in a billion?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: miljarden gedeeld door miljoenen mensen geven "
                       "duizenden euro's per persoon, geen euro's. Hoeveel miljoen gaat er in een miljard?"),
            Mistake("upside", wrong=_PP_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: you divide the people by the amount, which "
                       "gives people per euro. Which of the two goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt de mensen door het bedrag, en dat "
                       "geeft mensen per euro. Welke van de twee komt boven de streep?"),
            Mistake("million", wrong=_PP_MILLION,
                    en="`{call}` gives {got}, and it should give {want}: a billion is a thousand millions, and "
                       "`people` already counts in millions. By how much must you multiply the amount?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een miljard is duizend miljoen, en `people` "
                       "telt al in miljoenen. Met hoeveel moet je het bedrag vermenigvuldigen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the amount in millions of euros, divided by `people`.",
                      "nl": "Vervang de `...` door het bedrag in miljoenen euro, gedeeld door `people`."},
            "arguments": _args_text("amount, people", {"en": "an amount and a number of people",
                                                       "nl": "een bedrag en een aantal mensen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you turn the billions into millions, "
                            "and divide by `people`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Maak je van de miljarden miljoenen, en "
                            "deel je door `people`?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Does your function use `people`, or always the people of the EU?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Gebruikt je functie `people`, of altijd de inwoners van de EU?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many times as large per person is the "
                              "yearly sum of Draghi as the EU Chips Act?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel keer zo groot per persoon is het "
                              "jaarbedrag van Draghi als de EU Chips Act?"},
        },
    ),
    "per_person_eur": FunctionBox(
        name="per_person_eur",
        function="per_person_eur",
        start=_PE_START,
        solution=_PE,
        names=_EUR_NAMES,
        visible=[(52.7, _RATE, _US), (13.2, _RATE, _US)],
        hidden=_PE_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=per_person_eur_picture,
        mistakes=[
            Mistake("times", wrong=_PE_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: you multiply by `rate`, so the euros grow "
                       "when one euro costs more dollars. If one euro costs `rate` dollars, how many euros do you get?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vermenigvuldigt met `rate`, en zo groeien de "
                       "euro's als één euro meer dollars kost. Als één euro `rate` dollar kost, hoeveel euro krijg je "
                       "dan?"),
            Mistake("same", wrong=_PE_SAME,
                    en="`{call}` gives {got}, and it should give {want}: `euros` gets the dollars as they are, and "
                       "`rate` is not used. What does one euro cost in dollars?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `euros` krijgt de dollars ongewijzigd, en "
                       "`rate` doet niet mee. Wat kost één euro in dollars?"),
            Mistake("upside", wrong=_PE_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: you divide `rate` by `dollars`, and that is "
                       "not an amount in euros. Which of the two goes on top?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt `rate` door `dollars`, en dat is geen "
                       "bedrag in euro. Welke van de twee komt boven de streep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the amount in euros: `dollars` at the rate `rate`.",
                      "nl": "Vervang de `...` door het bedrag in euro: `dollars` tegen de koers `rate`."},
            "arguments": _args_text("dollars, rate, people", {"en": "an amount in dollars, a rate and a number of "
                                                                    "people",
                                                              "nl": "een bedrag in dollar, een koers en een aantal "
                                                                    "mensen"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. If one euro costs `rate` dollars, how "
                            "many euros are `dollars` dollars?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Als één euro `rate` dollar kost, hoeveel "
                            "euro is dan `dollars` dollar?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Does your function use `rate`, or always the rate of 9 August 2022?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Gebruikt je functie `rate`, of altijd de koers van 9 augustus 2022?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: does the US CHIPS Act spend more per person "
                              "than the EU Chips Act?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: geeft de US CHIPS Act per persoon meer uit "
                              "dan de EU Chips Act?"},
        },
    ),
    "outside": FunctionBox(
        name="outside",
        function="outside",
        start=_OUT_START,
        solution=_OUT,
        visible=[(_CLOUD, "EU"), (_MODELS, "EU")],
        hidden=_OUT_HIDDEN,
        compare=_same_values,
        show=_shown,
        first=[_DOTS],
        picture=outside_picture,
        mistakes=[
            Mistake("inside", wrong=_OUT_INSIDE,
                    en="`{call}` gives {got}, and it should give {want}: with `==`, a row counts when its region is "
                       "`home`, so you add up the home region itself. Which sign counts the other regions?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `==` telt een rij mee als de regio `home` "
                       "is, en zo tel je de thuisregio zelf. Welk teken telt de andere regio's?"),
            Mistake("all", wrong=_OUT_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you compare `name` with `home`, and no name "
                       "is a region, so every row counts. Which value of the row holds the region?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt `name` met `home`, en geen naam "
                       "is een regio, en zo telt elke rij mee. Welke waarde van de rij bevat de regio?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is true when `region` is not `home`.",
                      "nl": "Vervang de `...` door een voorwaarde: waar als `region` niet `home` is."},
            "arguments": _args_text("market, home", {"en": "a market and a home region",
                                                     "nl": "een markt en een thuisregio"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition count a row when "
                            "its region is not `home`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt je voorwaarde een rij mee als de "
                            "regio niet `home` is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives {got}, and it should give "
                             "{want}. Does your condition use `home`, or always Europe?",
                       "nl": "Goed voor de eerste gevallen van de check. Alleen geeft `{call}` {got}, en het moet "
                             "{want} zijn. Gebruikt je voorwaarde `home`, of altijd Europa?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how much of the cloud market in Europe is in "
                              "other hands, seen from Europe and seen from the US?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de cloudmarkt in Europa is in "
                              "andere handen, vanuit Europa gezien en vanuit de VS?"},
        },
    ),
}

REQUIRED = ["per_person", "per_person_eur", "outside", "recall"]

CASES = [
    ("per_person", _PP_START, "empty", None),
    ("per_person", "", "empty", None),
    ("per_person", _PP, "correct", None),
    ("per_person", _pp("amount / people * 1000"), "correct", None),
    ("per_person", _pp("1000 * amount / people"), "correct", None),
    ("per_person", _PP_THOUSANDS, "wrong", "thousands"),
    ("per_person", _PP_UPSIDE, "wrong", "upside"),
    ("per_person", _PP_MILLION, "wrong", "million"),
    ("per_person", _PP_FIXED, "almost", None),
    ("per_person", _pp("amount * 100 / people"), "wrong", None),
    ("per_person", _pp("amount * 1000 /"), "error", None),
    ("per_person", _PP.replace("def per_person(amount, people):", "def per_person(amount):"), "error", "arguments"),
    ("per_person", _PP.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("per_person", _PP.replace("    return amount * 1000 / people\n", "    print(amount * 1000 / people)\n"), "wrong",
     "prints"),
    ("per_person", _PP + "    more = ...\n", "wrong", "dots-left"),
    ("per_person", "x = 1\n", "wrong", "no-function"),
    ("per_person_eur", _PE_START, "empty", None),
    ("per_person_eur", "", "empty", None),
    ("per_person_eur", _PE, "correct", None),
    ("per_person_eur", _pe("dollars * (1 / rate)"), "correct", None),
    ("per_person_eur", "def per_person_eur(dollars, rate, people):\n    return dollars / rate * 1000 / people\n",
     "correct", None),
    ("per_person_eur", _PE_TIMES, "wrong", "times"),
    ("per_person_eur", _PE_SAME, "wrong", "same"),
    ("per_person_eur", _PE_UPSIDE, "wrong", "upside"),
    ("per_person_eur", _PE_FIXED, "almost", None),
    ("per_person_eur", _pe("dollars - rate"), "wrong", None),
    ("per_person_eur", _pe("dollars /"), "error", None),
    ("per_person_eur", _PE.replace("def per_person_eur(dollars, rate, people):", "def per_person_eur(dollars, rate):"),
     "error", "arguments"),
    ("per_person_eur", _PE.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("per_person_eur", _PE.replace("    return per_person(euros, people)\n", "    print(per_person(euros, people))\n"),
     "wrong", "prints"),
    ("per_person_eur", _PE + "    more = ...\n", "wrong", "dots-left"),
    ("per_person_eur", "x = 1\n", "wrong", "no-function"),
    ("outside", _OUT_START, "empty", None),
    ("outside", "", "empty", None),
    ("outside", _OUT, "correct", None),
    ("outside", _out("not region == home"), "correct", None),
    ("outside", _out("home != region"), "correct", None),
    ("outside", _OUT_INSIDE, "wrong", "inside"),
    ("outside", _OUT_ALL, "wrong", "all"),
    ("outside", _OUT_FIXED, "almost", None),
    ("outside", _out("part > 10"), "wrong", None),
    ("outside", _out("region !="), "error", None),
    ("outside", _OUT.replace("def outside(market, home):", "def outside(market):"), "error", "arguments"),
    ("outside", _OUT.replace("    return total\n", "    answer = total\n"), "wrong", "no-return"),
    ("outside", _OUT.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("outside", _OUT + "    more = ...\n", "wrong", "dots-left"),
    ("outside", "x = 1\n", "wrong", "no-function"),
]
