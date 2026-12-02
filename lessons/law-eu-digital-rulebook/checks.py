"""Checks of the lesson law-eu-digital-rulebook: very_large says whether an online service reaches the threshold of a
very large online platform or search engine under the Digital Services Act, gatekeeper says whether a firm meets the
thresholds of a gatekeeper under the Digital Markets Act, and overdue gives the reports under the Cyber Resilience Act
that a maker of a connected product is late with, as the course simplifies the three laws.

Sources, read on 2 December 2026. This lesson is not legal advice: the laws have more conditions and exceptions than the
course keeps, and the Commission decides on each designation.
- Digital Services Act (DSA), Regulation (EU) 2022/2065 (the text on springlex.eu). Article 33(1): the rules for very
  large online platforms and search engines apply to services with "a number of average monthly active recipients of the
  service in the Union equal to or higher than 45 million"; the Commission designates them by a decision, and the
  obligations apply "from four months after the notification to the provider concerned". The Commission's questions and
  answers on counting users (February 2023, gouvernement.lu): Article 24(2), the number is "calculated as an average
  over the period of the past six months", and providers publish it. Article 27(1): providers of online platforms that
  use recommender systems "shall set out in their terms and conditions, in plain and intelligible language," "the main
  parameters used in their recommender systems," "as well as any options for the recipients of the service to modify or
  influence those main parameters." Article 38: providers of very large online platforms and search engines that use
  recommender systems "shall provide at least one option for each of their recommender systems which is not based on
  profiling" as defined in Article 4(4) of the GDPR. Article 74(1): a fine "not exceeding 6 % of its total worldwide
  annual turnover in the preceding financial year". The Commission's page on VLOPs and VLOSEs: they must identify and
  assess the systemic risks linked to their services, put measures in place that mitigate them, are audited by an
  independent auditor at least once a year, "allow vetted researchers to access platform data", "provide an option in
  their recommender systems that is not based on user profiling" and keep "a publicly available repository of
  advertisements". The Commission, 16 February 2024: the DSA applies to all online platforms from 17 February 2024, and
  "Since end of August 2023, the DSA has already applied to the 19 Very Large Online Platforms" and search engines
  designated in April 2023. The Commission's list of designated services (updated 17 November 2026): the first
  designations of 25 April 2023, among them Google Search, YouTube, Facebook, Instagram, TikTok and Amazon Store;
  ChatGPT, Reddit and Roblox on 31 August 2026. The Commission, 31 August 2026: ChatGPT is designated as a very large
  online search engine, and Reddit and Roblox as very large online platforms, with four months to comply, until January
  2027; Euronews, 31 August 2026: the search function of ChatGPT "averaged about 159 million monthly active users in the
  bloc for the six months ending March 2026", as OpenAI reported. The Commission, 2 July 2025: a delegated act on data
  access under Article 40, "Before accessing internal data, researchers must be vetted by a DSC", a Digital Services
  Coordinator. The Commission, 5 December 2025: a fine of 120 million euros to X, for the deceptive design of its blue
  checkmark, the lack of transparency of its advertising repository and the failure to give researchers access to public
  data, "the first non-compliance decision under the DSA".
- Digital Markets Act (DMA), Regulation (EU) 2022/1925 (Council of the EU, last reviewed 20 November 2025; Linklaters on
  the designation of gatekeepers): it applies since 2 May 2023. Article 3(2): a firm is presumed to be a gatekeeper when
  its annual turnover in the Union was at least 7.5 billion euros in each of the last three financial years, or its
  average market capitalization or fair market value was at least 75 billion euros in the last financial year, and it
  provides the same core platform service in at least three member states; and when that service had at least 45 million
  monthly active end users and at least 10,000 yearly active business users in the Union, in each of the last three
  financial years. A firm can argue that it is no gatekeeper despite the thresholds, and the Commission can designate a
  firm below them after a market investigation. The Commission "has so far designated seven gatekeepers, providing 23
  core platform services": Alphabet, Amazon, Apple, Booking, ByteDance, Meta and Microsoft. Among the rules: "They
  cannot rank their own products or services higher than those of other companies." Fines "up to 10% of its total
  worldwide turnover", and up to 20% for a repeat offence. The Commission, 23 April 2025: Apple fined 500 million euros
  for its rules against steering users to offers outside the App Store, and Meta 200 million euros for not giving users
  the choice of a service that uses less of their personal data.
- Data Act, Regulation (EU) 2023/2854 (the Commission's Data Act explained, updated 15 December 2025, and its news of 12
  September 2025; Article 5 on springlex.eu): it "applies since 12 September 2025". Users of a connected product can get
  the data they generate through its use, for free, directly or by asking the data holder to share it with a third party
  of their choice, "excluding gatekeepers under the Digital Markets Act"; Article 5(3): "Any undertaking designated as a
  gatekeeper, pursuant to Article 3 of Regulation (EU) 2022/1925, shall not be an eligible third party"; "the data
  obtained cannot be used to develop a competing connected product". Charges for switching between cloud providers end
  on 12 January 2027. Addleshaw Goddard, 26 October 2026: the Council agreed its position on the Digital Omnibus, which
  would change the Data Act, on 21 October 2026; it is not adopted, and the negotiations with the Parliament are not
  expected before March 2027.
- Cyber Resilience Act (CRA), Regulation (EU) 2024/2847 (the Commission's page on CRA reporting and its news of 11
  September 2026): it covers "all products with digital elements made available in the EU, including those already on
  the market", hardware and software. Since 11 September 2026, manufacturers report actively exploited vulnerabilities
  and severe incidents, through a single reporting platform to the CSIRT of their main establishment and to ENISA: they
  "submit an early warning within 24 hours of becoming aware, and a full notification within 72 hours."; a final report
  follows no later than 14 days after a corrective measure is available, or within a month for a severe incident. "The
  main obligations introduced by the Act will apply from 11 December 2027", and the CE marking shows that a product
  complies.
The services, firms and incidents are made up by the course. The pictures show the learner's text with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-eu-digital-rulebook"
LANGS = ("en", "nl")

# DSA, Article 33(1): from this many average monthly active recipients in the EU, a platform or search engine counts
# as very large
VLOP_USERS = 45_000_000
# six online services made up by the course, with their active recipients in the EU in each of the past six months
SERVICES = [
    {"name": "chirp", "kind": "platform",
     "months": [50_000_000, 48_000_000, 47_000_000, 46_000_000, 44_000_000, 45_000_000]},
    {"name": "lookup", "kind": "search engine",
     "months": [30_000_000, 31_000_000, 29_000_000, 32_000_000, 30_000_000, 28_000_000]},
    {"name": "stall", "kind": "platform",
     "months": [44_000_000, 46_000_000, 45_000_000, 45_000_000, 44_000_000, 46_000_000]},
    {"name": "pixa", "kind": "platform",
     "months": [20_000_000, 22_000_000, 25_000_000, 30_000_000, 38_000_000, 60_000_000]},
    {"name": "forum", "kind": "platform",
     "months": [70_000_000, 65_000_000, 55_000_000, 44_000_000, 40_000_000, 38_000_000]},
    {"name": "askbot", "kind": "search engine",
     "months": [40_000_000, 43_000_000, 46_000_000, 49_000_000, 52_000_000, 55_000_000]},
]
# DMA, Article 3(2): the thresholds of a gatekeeper; turnover and market value in billions of euros
DMA = {"turnover": 7.5, "value": 75, "countries": 3, "users": 45_000_000, "business": 10_000}
# six firms made up by the course: the lowest EU turnover and the lowest numbers of users of the last three financial
# years, the market value of the last one, and the number of EU countries with their service
FIRMS = [
    {"name": "atlas", "turnover": 40, "value": 900, "countries": 27, "users": 250_000_000, "business": 2_000_000},
    {"name": "nest", "turnover": 9, "value": 20, "countries": 27, "users": 60_000_000, "business": 50_000},
    {"name": "pebble", "turnover": 2, "value": 10, "countries": 12, "users": 50_000_000, "business": 20_000},
    {"name": "comet", "turnover": 3, "value": 300, "countries": 27, "users": 80_000_000, "business": 40_000},
    {"name": "local", "turnover": 12, "value": 90, "countries": 2, "users": 46_000_000, "business": 15_000},
    {"name": "quiet", "turnover": 20, "value": 150, "countries": 27, "users": 30_000_000, "business": 100_000},
]
# CRA: the hours after a maker becomes aware of an actively exploited vulnerability, for each of the first two reports
DEADLINES = {"early warning": 24, "notification": 72}
# seven incidents made up by the course: a connected product, the hours since its maker became aware, the reports sent
INCIDENTS = [
    {"name": "router", "hours": 30, "sent": []},
    {"name": "speaker", "hours": 100, "sent": []},
    {"name": "lamp", "hours": 24, "sent": []},
    {"name": "camera", "hours": 80, "sent": ["early warning"]},
    {"name": "kettle", "hours": 50, "sent": ["early warning"]},
    {"name": "watch", "hours": 72, "sent": ["early warning"]},
    {"name": "printer", "hours": 200, "sent": ["early warning", "notification"]},
]


def very_large(service):
    total = 0
    for users in service["months"]:
        total = total + users
    return total / len(service["months"]) >= VLOP_USERS


def gatekeeper(firm):
    big = firm["turnover"] >= DMA["turnover"] or firm["value"] >= DMA["value"]
    wide = firm["countries"] >= DMA["countries"]
    many = firm["users"] >= DMA["users"] and firm["business"] >= DMA["business"]
    return big and wide and many


def overdue(case):
    late = []
    for report in DEADLINES:
        if report not in case["sent"] and case["hours"] > DEADLINES[report]:
            late.append(report)
    return late


def _average(service) -> float:
    return sum(service["months"]) / len(service["months"])


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "averages": {s["name"]: _average(s) for s in SERVICES},
        "very_large": [s["name"] for s in SERVICES if very_large(s)],
        "gatekeepers": [f["name"] for f in FIRMS if gatekeeper(f)],
        "overdue": {c["name"]: overdue(c) for c in INCIDENTS},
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


# ======== the picture of the idea =====================================================================================

IDEA_TEXT = {
    "en": {
        "title": "Four EU laws beside the AI Act",
        "caption": "What each one asks, as of 2 December 2026",
        "bands": [("Digital Services Act (DSA): online platforms", [
                      "all platforms: explain how their recommenders rank",
                      "45 million users a month or more: very large",
                      "risk checks, audits, a feed without profiling"]),
                  ("Digital Markets Act (DMA): gatekeepers", [
                      "large turnover or value, 45 million users, 3 countries",
                      "may not rank their own products above those of others",
                      "seven so far, such as Alphabet, Apple and Meta"]),
                  ("Data Act: data from connected products", [
                      "users get the data their devices make, for free",
                      "and may share it with a third party, not a gatekeeper",
                      "applies since 12 September 2025"]),
                  ("Cyber Resilience Act (CRA): connected products", [
                      "security for hardware and software, with CE marking",
                      "exploited vulnerability: report within 24 and 72 hours",
                      "reports since 11 September 2026, the rest from 2027"])],
        "alt": "Four EU laws beside the AI Act, and what each one asks, as of 2 December 2026. The Digital Services "
               "Act, DSA, for online platforms: all platforms explain how their recommenders rank; with 45 million "
               "users a month or more, a platform is very large; very large platforms check risks, are audited and "
               "offer a feed without profiling. The Digital Markets Act, DMA, for gatekeepers: a large turnover or "
               "value, 45 million users and 3 countries; they may not rank their own products above those of others; "
               "seven so far, such as Alphabet, Apple and Meta. The Data Act, for data from connected products: users "
               "get the data their devices make, for free, and may share it with a third party that is not a "
               "gatekeeper; it applies since 12 September 2025. The Cyber Resilience Act, CRA, for connected "
               "products: security for hardware and software, with CE marking; an exploited vulnerability is "
               "reported within 24 and 72 hours; the reports since 11 September 2026, the rest from 2027.",
    },
    "nl": {
        "title": "Vier EU-wetten naast de AI Act",
        "caption": "Wat elke wet vraagt, stand op 2 december 2026",
        "bands": [("Digital Services Act (DSA): onlineplatforms", [
                      "elk platform: leg uit hoe de recommenders ordenen",
                      "vanaf 45 miljoen gebruikers per maand: zeer groot",
                      "risico's beoordelen, audits, een feed zonder profilering"]),
                  ("Digital Markets Act (DMA): poortwachters", [
                      "grote omzet of waarde, 45 miljoen gebruikers, 3 landen",
                      "eigen producten niet hoger zetten dan andere producten",
                      "tot nu toe zeven, zoals Alphabet, Apple en Meta"]),
                  ("Dataverordening: data van verbonden producten", [
                      "gebruikers krijgen de data van het apparaat, gratis",
                      "en mogen de data delen met een derde, geen poortwachter",
                      "van toepassing sinds 12 september 2025"]),
                  ("Cyber Resilience Act (CRA): verbonden producten", [
                      "beveiliging voor hardware en software, met CE-markering",
                      "uitgebuite kwetsbaarheid: meld binnen 24 en 72 uur",
                      "meldingen sinds 11 september 2026, de rest vanaf 2027"])],
        "alt": "Vier EU-wetten naast de AI Act, en wat elke wet vraagt, stand op 2 december 2026. De Digital Services "
               "Act, DSA, voor onlineplatforms: elk platform legt uit hoe de recommenders ordenen; vanaf 45 miljoen "
               "gebruikers per maand is een platform zeer groot; zeer grote platforms beoordelen risico's, krijgen "
               "audits en bieden een feed zonder profilering. De Digital Markets Act, DMA, voor poortwachters: een "
               "grote omzet of waarde, 45 miljoen gebruikers en 3 landen; eigen producten mogen niet hoger staan dan "
               "andere producten; tot nu toe zeven, zoals Alphabet, Apple en Meta. De dataverordening, voor data van "
               "verbonden producten: gebruikers krijgen de data van het apparaat, gratis, en mogen de data delen met "
               "een derde die geen poortwachter is; van toepassing sinds 12 september 2025. De Cyber Resilience Act, "
               "CRA, voor verbonden producten: beveiliging voor hardware en software, met CE-markering; een "
               "uitgebuite kwetsbaarheid meld je binnen 24 en 72 uur; de meldingen sinds 11 september 2026, de rest "
               "vanaf 2027.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """The DSA, the DMA, the Data Act and the Cyber Resilience Act, one band each. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top + 28 + 11 * j, line, 9, 500, ink2))
        top += h + _BGAP
    return _svg(top, w["alt"], parts)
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


# ======== the pictures of the learner's own functions =================================================================

YOURS_TEXT = {
    "en": {
        "very_large": {
            "title": "Your very_large on six services",
            "intro": "For each service of `C.SERVICES`, its active recipients in each of the past six months, the "
                     "dashed line at 45 million, the average, and what your `very_large` gives. A wash means `True`, "
                     "very large; a plain chip means `False`.",
            "none": "Here come your answers, once `very_large(service)` gives back `True` or `False`.",
            "right": "Right: chirp, stall, forum and askbot reach 45 million on average, stall exactly. Pixa ends "
                     "above the line, but its average stays below it.",
            "off": "The chips with a dashed line differ from what the course gives: is the average of the six months "
                   "at least `VLOP_USERS`?",
            "all": "Your function calls every service very large, lookup too, with about 30 million a month. Does it "
                   "divide the total by the number of months, and compare with `VLOP_USERS`?",
            "above": "Your function leaves out stall, whose average is exactly 45 million. Does it ask for equal to or "
                     "higher?",
            "last": "Your function looks at the last month only: pixa counts and forum does not. Does it take the "
                    "average of all six months?",
            "elsewhere": "Right for these services, but not for the other cases of the check. Does your function use "
                         "every month of `service`, and nothing fixed?",
        },
        "gatekeeper": {
            "title": "Your gatekeeper on six firms",
            "intro": "For each firm of `C.FIRMS`, its turnover and market value in billions of euros, its countries "
                     "and its users, with what your `gatekeeper` gives. A wash means `True`, a gatekeeper; a plain "
                     "chip means `False`.",
            "none": "Here come your answers, once `gatekeeper(firm)` gives back `True` or `False`.",
            "right": "Right: atlas, nest and comet are gatekeepers. Nest gets there by its turnover and comet by its "
                     "market value; local lacks countries and quiet lacks users.",
            "off": "The chips with a dashed line differ from what the course gives: does the firm have the turnover "
                   "or the market value, the countries and the users?",
            "turnover": "Your function leaves out comet, with a small turnover and a market value of 300 billion. "
                        "Does `big` also ask for the market value?",
            "both": "Your function only keeps atlas, which has both the turnover and the market value. Is one of "
                    "the two enough?",
            "value": "Your function leaves out nest, with a turnover of 9 billion and a small market value. Does "
                     "`big` also ask for the turnover?",
            "elsewhere": "Right for these firms, but not for the other cases of the check. Does your function use "
                         "`firm` and `DMA`, and nothing fixed?",
        },
        "overdue": {
            "title": "Your overdue on seven incidents",
            "intro": "For each incident of `C.INCIDENTS`, the hours since the maker became aware, on a line with "
                     "the deadlines of 24 and 72 hours, and the two reports. A wash marks a report in the list that "
                     "your `overdue` gives; sent marks a report that was sent.",
            "none": "Here come your lists, once `overdue(case)` gives back a list of reports.",
            "right": "Right: the router is late with its early warning, the speaker with both reports, and the camera "
                     "with its notification. The lamp is just in time, at hour 24.",
            "off": "The chips with a dashed line differ from what the course gives: is the report unsent, and is its "
                   "deadline past?",
            "sent": "Your list holds reports that were sent already, such as the early warning of the camera. Does "
                    "your function look in `case[\"sent\"]`?",
            "opposite": "Your list holds the reports that were sent, and misses the ones that were not. Is there a "
                        "`not` too few?",
            "either": "Your list holds a report as soon as it is unsent or its deadline is past, the lamp too. Must "
                      "both hold?",
            "boundary": "Your list holds the lamp at hour 24 and the watch at hour 72, which are still in time. Is "
                        "a report late at its deadline, or only after it?",
            "order": "Your lists hold the right reports, but not in the order of `DEADLINES`, or a report twice. "
                     "Does your function go through `DEADLINES` once, in its own order?",
            "elsewhere": "Right for these incidents, but not for the other cases of the check. Does your function "
                         "use `case` and `DEADLINES`, and nothing fixed?",
        },
        "yours": {"very_large": "yours: very_large(service)",
                  "gatekeeper": "yours: gatekeeper(firm)",
                  "overdue": "yours: overdue(case)"},
        "yes": "yes",
        "no": "no",
        "sent": "sent",
        "kinds": {"platform": "platform", "search engine": "search engine"},
        "line": "dashed: 45 million",
        "average": "avg {n}M",
        "money": "turnover {t} bn, value {v} bn, {c} countries",
        "people": "{u} million users, {b} business users",
        "hours": "{n} h",
        "decimal": ".",
        "thousands": ",",
        "alt": {"very_large": "Your very_large on six services: {rows}.",
                "gatekeeper": "Your gatekeeper on six firms: {rows}.",
                "overdue": "Your overdue on seven incidents: {rows}."},
    },
    "nl": {
        "very_large": {
            "title": "Je very_large op zes diensten",
            "intro": "Voor elke dienst van `C.SERVICES` de actieve afnemers in elk van de afgelopen zes maanden, de "
                     "stippellijn bij 45 miljoen, het gemiddelde, en wat je `very_large` geeft. Gekleurd betekent "
                     "`True`, zeer groot; zonder kleur betekent `False`.",
            "none": "Hier komen je antwoorden, zodra `very_large(service)` `True` of `False` teruggeeft.",
            "right": "Goed: chirp, stall, forum en askbot halen gemiddeld 45 miljoen, stall precies. Pixa eindigt "
                     "boven de lijn, maar het gemiddelde blijft eronder.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: is het gemiddelde van de zes "
                   "maanden minstens `VLOP_USERS`?",
            "all": "Je functie noemt elke dienst zeer groot, ook lookup, met ongeveer 30 miljoen per maand. Deelt je "
                   "functie het totaal door het aantal maanden, en vergelijkt je functie met `VLOP_USERS`?",
            "above": "Je functie laat stall weg, met een gemiddelde van precies 45 miljoen. Vraagt je functie om "
                     "gelijk aan of hoger?",
            "last": "Je functie kijkt alleen naar de laatste maand: pixa telt mee en forum niet. Neemt je functie het "
                    "gemiddelde van alle zes de maanden?",
            "elsewhere": "Goed voor deze diensten, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "elke maand van `service`, en niets vasts?",
        },
        "gatekeeper": {
            "title": "Je gatekeeper op zes bedrijven",
            "intro": "Voor elk bedrijf van `C.FIRMS` de omzet en de beurswaarde in miljarden euro, de landen en de "
                     "gebruikers, met wat je `gatekeeper` geeft. Gekleurd betekent `True`, een poortwachter; zonder "
                     "kleur betekent `False`.",
            "none": "Hier komen je antwoorden, zodra `gatekeeper(firm)` `True` of `False` teruggeeft.",
            "right": "Goed: atlas, nest en comet zijn poortwachters. Nest komt er met de omzet, comet met de "
                     "beurswaarde; local heeft te weinig landen en quiet te weinig gebruikers.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: heeft het bedrijf de omzet of "
                   "de beurswaarde, de landen en de gebruikers?",
            "turnover": "Je functie laat comet weg, met een kleine omzet en een beurswaarde van 300 miljard. Vraagt "
                        "`big` ook naar de beurswaarde?",
            "both": "Je functie houdt alleen atlas over, met de omzet en de beurswaarde allebei. Is één van de twee "
                    "genoeg?",
            "value": "Je functie laat nest weg, met een omzet van 9 miljard en een kleine beurswaarde. Vraagt `big` "
                     "ook naar de omzet?",
            "elsewhere": "Goed voor deze bedrijven, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `firm` en `DMA`, en niets vasts?",
        },
        "overdue": {
            "title": "Je overdue op zeven incidenten",
            "intro": "Voor elk incident van `C.INCIDENTS` de uren sinds de maker het wist, op een lijn met de "
                     "termijnen van 24 en 72 uur, en de twee meldingen. Gekleurd is een melding in de lijst van je "
                     "`overdue`; verstuurd is een melding die al weg is.",
            "none": "Hier komen je lijsten, zodra `overdue(case)` een lijst met meldingen teruggeeft.",
            "right": "Goed: de router is te laat met de vroegtijdige waarschuwing, de speaker met beide meldingen, en "
                     "de camera met de kennisgeving. De lamp is net op tijd, op uur 24.",
            "off": "De vakjes met een stippellijn wijken af van wat de course geeft: is de melding nog niet "
                   "verstuurd, en is de termijn voorbij?",
            "sent": "Je lijst bevat meldingen die al verstuurd zijn, zoals de vroegtijdige waarschuwing van de "
                    "camera. Kijkt je functie in `case[\"sent\"]`?",
            "opposite": "Je lijst bevat de meldingen die verstuurd zijn, en mist de andere. Ontbreekt er een `not`?",
            "either": "Je lijst bevat een melding zodra de melding niet verstuurd is of de termijn voorbij is, ook "
                      "bij de lamp. Moeten beide gelden?",
            "boundary": "Je lijst bevat de lamp op uur 24 en het horloge op uur 72, en beide zijn nog op tijd. Is "
                        "een melding te laat op de termijn zelf, of pas erna?",
            "order": "Je lijsten bevatten de goede meldingen, maar niet in de volgorde van `DEADLINES`, of een "
                     "melding twee keer. Loopt je functie één keer door `DEADLINES`, in de volgorde van `DEADLINES`?",
            "elsewhere": "Goed voor deze incidenten, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `case` en `DEADLINES`, en niets vasts?",
        },
        "yours": {"very_large": "jouw antwoord: very_large(service)",
                  "gatekeeper": "jouw antwoord: gatekeeper(firm)",
                  "overdue": "jouw antwoord: overdue(case)"},
        "yes": "ja",
        "no": "nee",
        "sent": "verstuurd",
        "kinds": {"platform": "platform", "search engine": "zoekmachine"},
        "line": "stippellijn: 45 miljoen",
        "average": "gem. {n} mln",
        "money": "omzet {t} mld, waarde {v} mld, {c} landen",
        "people": "{u} miljoen gebruikers, {b} zakelijke gebruikers",
        "hours": "{n} uur",
        "decimal": ",",
        "thousands": ".",
        "alt": {"very_large": "Je very_large op zes diensten: {rows}.",
                "gatekeeper": "Je gatekeeper op zes bedrijven: {rows}.",
                "overdue": "Je overdue op zeven incidenten: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_TOP = 70_000_000    # the users a bar of very_large shows at its full height
_BAR = 26.0          # the full height of a bar
_X0 = 84.0           # where the bars of very_large start
_AXIS = (58.0, 158.0)   # where the line of hours of overdue starts and ends: 0 to 120 hours


def _bools(v) -> bool:
    return type(v) is list and all(type(x) is bool for x in v)


def _lists(v) -> bool:
    return type(v) is list and all(type(x) is list and all(isinstance(r, str) for r in x) for x in v)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _chip(x: float, y: float, w: float, text_: str, mine: bool, right_: bool) -> list:
    """A chip of an answer or a report: plain when neither the learner's answer nor the course's has it, in the color
    of the learner's answer when the answer is right, in the color of a mistake with a dashed box around it when it is
    not."""
    pred, loss, ink, ink2, ink3 = _COLORS
    if right_ and not mine:
        return [_rect(x, y, w, 14, "none", ink3, rx=2), _t(x + w / 2, y + 10, text_, 8, 500, ink2, "middle", _MONO)]
    out = [_rect(x, y, w, 14, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - 2, y - 2, w + 4, 18, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + 10, text_, 8, 700, pred if right_ else loss, "middle", _MONO))
    return out


def _number(n: float, words_: dict, digits: int = 0) -> str:
    text_ = f"{n:,.{digits}f}"
    return text_.translate(str.maketrans({",": words_["thousands"], ".": words_["decimal"]}))


def _answers(fn, items) -> list:
    return [fn(copy.deepcopy(item)) for item in items]


def _average_is(test):
    """very_large with the course's loop, and `test(total, service)` as its last line."""
    def fn(service):
        total = 0
        for users in service["months"]:
            total = total + users
        return test(total, service)
    return fn


def very_large_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["very_large"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _answers(fn, SERVICES))
        got = found_ if _bools(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _answers(very_large, SERVICES)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["very_large"], 10.5, 700, loss if off else pred, "end"),
             _t(10, 11, words_["line"], 8.5, 500, ink2)]
    y = 20.0
    alt_rows = []
    line_y = _BAR * VLOP_USERS / _TOP
    for service, mine, should in zip(SERVICES, got, want):
        base = y + 30
        parts += [_t(10, y + 13, service["name"], 9, 700, ink if mine == should else loss, "start", _MONO),
                  _t(10, y + 25, words_["kinds"].get(service["kind"], service["kind"]), 8, 500, ink3)]
        for k, users in enumerate(service["months"]):
            h = _BAR * min(users, _TOP) / _TOP
            parts.append(_rect(_X0 + 15 * k, base - h, 11, h, "var(--ea-ink-3)", rx=1))
        parts.append(_line(_X0 - 3, base - line_y, _X0 + 90, base - line_y, ink, 1.1, "3 2"))
        average = sum(service["months"]) / len(service["months"])
        parts.append(_t(182, y + 21, words_["average"].format(n=_number(average / 1e6, words_, 1)), 8.5, 500, ink2,
                        "start", _MONO))
        parts += _chip(262, y + 10, 56, words_["yes"] if mine else words_["no"], mine, mine == should)
        alt_rows.append(f'{service["name"]}, {words_["average"].format(n=_number(average / 1e6, words_, 1))}: '
                        + (words_["yes"] if mine else words_["no"]))
        y += 38
    if off:
        if got == [True] * len(SERVICES):
            note = _note(w["all"], _LOSS_UI)
        elif got == _answers(_average_is(lambda t, s: t / len(s["months"]) > VLOP_USERS), SERVICES):
            note = _note(w["above"], _LOSS_UI)
        elif got == [s["months"][-1] >= VLOP_USERS for s in SERVICES]:
            note = _note(w["last"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, very_large, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["very_large"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


def _big_is(test):
    """gatekeeper with the course's last three lines, and `test(firm)` for big."""
    def fn(firm):
        big = test(firm)
        wide = firm["countries"] >= DMA["countries"]
        many = firm["users"] >= DMA["users"] and firm["business"] >= DMA["business"]
        return big and wide and many
    return fn


def gatekeeper_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["gatekeeper"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _answers(fn, FIRMS))
        got = found_ if _bools(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _answers(gatekeeper, FIRMS)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["gatekeeper"], 10.5, 700, loss if off else pred, "end")]
    y = 20.0
    alt_rows = []
    for firm, mine, should in zip(FIRMS, got, want):
        money = words_["money"].format(t=_number(firm["turnover"], words_), v=_number(firm["value"], words_),
                                       c=firm["countries"])
        people = words_["people"].format(u=_number(firm["users"] / 1e6, words_), b=_number(firm["business"], words_))
        parts += [_t(10, y + 11, firm["name"], 9, 700, ink if mine == should else loss, "start", _MONO),
                  _t(10, y + 23, money, 8, 500, ink2, "start", _MONO),
                  _t(10, y + 34, people, 8, 500, ink3, "start", _MONO)]
        parts += _chip(262, y + 1, 56, words_["yes"] if mine else words_["no"], mine, mine == should)
        alt_rows.append(f'{firm["name"]}, {money}, {people}: ' + (words_["yes"] if mine else words_["no"]))
        y += 42
    if off:
        if got == _answers(_big_is(lambda f: f["turnover"] >= DMA["turnover"]), FIRMS):
            note = _note(w["turnover"], _LOSS_UI)
        elif got == _answers(_big_is(lambda f: f["turnover"] >= DMA["turnover"] and f["value"] >= DMA["value"]),
                             FIRMS):
            note = _note(w["both"], _LOSS_UI)
        elif got == _answers(_big_is(lambda f: f["value"] >= DMA["value"]), FIRMS):
            note = _note(w["value"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, gatekeeper, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["gatekeeper"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _late_is(test):
    """overdue with the course's loop, and `test(report, case)` as its condition."""
    def fn(case):
        late = []
        for report in DEADLINES:
            if test(report, case):
                late.append(report)
        return late
    return fn


def _hour_x(hours) -> float:
    x0, x1 = _AXIS
    return x0 + (x1 - x0) * min(max(hours, 0), 120) / 120


def overdue_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["overdue"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _answers(fn, INCIDENTS))
        got = found_ if _lists(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _answers(overdue, INCIDENTS)
    off = got != want
    x0, x1 = _AXIS
    top, bottom = 34.0, 36.0 + 24 * len(INCIDENTS)
    parts = [_t(322, 11, words_["yours"]["overdue"], 10.5, 700, loss if off else pred, "end")]
    parts.append(_line(x0, top, x0, bottom, ink3, 1))
    for hours in (24, 72, 120):
        x = _hour_x(hours)
        parts.append(_t(x, 28, words_["hours"].format(n=hours), 8, 600, ink2, "middle", _MONO))
        if hours in DEADLINES.values():
            parts.append(_line(x, top, x, bottom, ink3, 1, "3 2"))
    y = 38.0
    alt_rows = []
    for case, mine in zip(INCIDENTS, got):
        should = overdue(copy.deepcopy(case))
        parts += [_t(10, y + 9, case["name"], 8.5, 700, ink if mine == should else loss, "start", _MONO),
                  _t(10, y + 19, words_["hours"].format(n=case["hours"]), 8, 500, ink3, "start", _MONO),
                  _line(x0, y + 8, x1, y + 8, ink3, 1)]
        x = _hour_x(case["hours"])
        parts.append(f'<circle cx="{x:.1f}" cy="{y + 8:.1f}" r="3" style="fill:{ink}"/>')
        for k, report in enumerate(DEADLINES):
            label = words_["sent"] if report in case["sent"] else report
            parts += _chip(176 + 74 * k, y + 1, 68, label, report in mine, (report in mine) == (report in should))
        alt_rows.append(f'{case["name"]}, {words_["hours"].format(n=case["hours"])}: {check._as_value(mine)}')
        y += 24
    if off:
        if got == _answers(_late_is(lambda r, c: c["hours"] > DEADLINES[r]), INCIDENTS):
            note = _note(w["sent"], _LOSS_UI)
        elif got == _answers(_late_is(lambda r, c: r in c["sent"] and c["hours"] > DEADLINES[r]), INCIDENTS):
            note = _note(w["opposite"], _LOSS_UI)
        elif got == _answers(_late_is(lambda r, c: r not in c["sent"] or c["hours"] > DEADLINES[r]), INCIDENTS):
            note = _note(w["either"], _LOSS_UI)
        elif got == _answers(_late_is(lambda r, c: r not in c["sent"] and c["hours"] >= DEADLINES[r]), INCIDENTS):
            note = _note(w["boundary"], _LOSS_UI)
        elif all(set(g) == set(s) for g, s in zip(got, want)):
            note = _note(w["order"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, overdue, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["overdue"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 4, alt, parts) + note, alt=w["title"])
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
    """A value of the lesson's, written in the check's messages by its name, such as C.SERVICES[1]; the learner's
    function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_SERVICE = [Named(s, f"C.SERVICES[{i}]") for i, s in enumerate(SERVICES)]
_FIRM = [Named(f, f"C.FIRMS[{i}]") for i, f in enumerate(FIRMS)]
_INCIDENT = [Named(c, f"C.INCIDENTS[{i}]") for i, c in enumerate(INCIDENTS)]
_FLAT = {"name": "flat", "kind": "platform", "months": [45_000_000] * 6}                  # 45 million each month
_TINY = {"name": "tiny", "kind": "platform", "months": [1_000, 2_000, 1_000, 2_000, 1_000, 2_000]}
_SHORT = {"name": "short", "kind": "platform",                                            # just under 45 million
          "months": [45_000_000, 45_000_000, 45_000_000, 45_000_000, 45_000_000, 44_999_994]}
_NICHE = {"name": "niche", "turnover": 8, "value": 80, "countries": 10, "users": 47_000_000, "business": 9_000}
_EDGE = {"name": "edge", "turnover": 7.5, "value": 0, "countries": 3, "users": 45_000_000, "business": 10_000}
_DRONE = {"name": "drone", "hours": 30, "sent": ["notification"]}
_TOY = {"name": "toy", "hours": 0, "sent": []}


# exercise 1: very_large, whether a service reaches 45 million on average
def _vl(fill: str) -> str:
    return ('def very_large(service):\n    total = 0\n    for users in service["months"]:\n'
            f'        total = total + users\n    return {fill}\n')


_VL_START = _vl("...")
_VL = _vl('total / len(service["months"]) >= VLOP_USERS')
_VL_RETURN = '    return total / len(service["months"]) >= VLOP_USERS\n'
_VL_LAST = _vl('service["months"][-1] >= VLOP_USERS')
_VL_TOTAL = _vl("total >= VLOP_USERS")
_VL_ABOVE = _vl('total / len(service["months"]) > VLOP_USERS')
_VL_MILLIONS = _vl('total / len(service["months"]) >= 45')


# exercise 2: gatekeeper, whether a firm meets the thresholds of the DMA
def _gk(fill: str) -> str:
    return (f'def gatekeeper(firm):\n    big = {fill}\n    wide = firm["countries"] >= DMA["countries"]\n'
            '    many = firm["users"] >= DMA["users"] and firm["business"] >= DMA["business"]\n'
            '    return big and wide and many\n')


_GK_START = _gk("...")
_GK = _gk('firm["turnover"] >= DMA["turnover"] or firm["value"] >= DMA["value"]')
_GK_BIG = '    big = firm["turnover"] >= DMA["turnover"] or firm["value"] >= DMA["value"]\n'
_GK_TURNOVER = _gk('firm["turnover"] >= DMA["turnover"]')
_GK_BOTH = _gk('firm["turnover"] >= DMA["turnover"] and firm["value"] >= DMA["value"]')
_GK_VALUE = _gk('firm["value"] >= DMA["value"]')


# exercise 3: overdue, the reports a maker is late with
def _od(fill: str) -> str:
    return ('def overdue(case):\n    late = []\n    for report in DEADLINES:\n'
            f'        if {fill}:\n            late.append(report)\n    return late\n')


_OD_START = _od("...")
_OD = _od('report not in case["sent"] and case["hours"] > DEADLINES[report]')
_OD_IF = '        if report not in case["sent"] and case["hours"] > DEADLINES[report]:\n'
_OD_SENT = _od('case["hours"] > DEADLINES[report]')
_OD_OPPOSITE = _od('report in case["sent"] and case["hours"] > DEADLINES[report]')
_OD_EITHER = _od('report not in case["sent"] or case["hours"] > DEADLINES[report]')
_OD_BOUNDARY = _od('report not in case["sent"] and case["hours"] >= DEADLINES[report]')

# The visible cases of very_large are chirp, lookup and stall, whose last month is on the same side of 45 million as
# their average, so that looking at the last month only gives the same; the hidden cases have pixa and forum. The
# visible cases of gatekeeper are atlas, nest and pebble, where the turnover alone decides big, so that asking only for
# the turnover gives the same; the hidden cases have comet. In the visible cases of overdue, nothing was sent yet, so
# that leaving out the sent reports gives the same; the hidden cases have the camera, the kettle and the watch.


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "very_large": FunctionBox(
        name="very_large",
        function="very_large",
        start=_VL_START,
        solution=_VL,
        visible=[(_SERVICE[0],), (_SERVICE[1],), (_SERVICE[2],)],
        hidden=[(_SERVICE[3],), (_SERVICE[4],), (_SERVICE[5],), (_FLAT,), (_TINY,), (_SHORT,)],
        names={"VLOP_USERS": VLOP_USERS},
        first=[_DOTS],
        picture=very_large_picture,
        mistakes=[
            Mistake("total", wrong=_VL_TOTAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares the total of six "
                       "months with 45 million. Does it divide by the number of months first?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt het totaal van zes "
                       "maanden met 45 miljoen. Deelt je functie eerst door het aantal maanden?"),
            Mistake("above", wrong=_VL_ABOVE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the average is exactly 45 million, and "
                       "Article 33 says equal to or higher than 45 million. Which sign also lets equal through?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: het gemiddelde is precies 45 miljoen, en "
                       "artikel 33 zegt gelijk aan of hoger dan 45 miljoen. Welk teken laat gelijk ook door?"),
            Mistake("millions", wrong=_VL_MILLIONS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares with 45, and the "
                       "months count people, not millions. Can you compare with `VLOP_USERS`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt met 45, en de "
                       "maanden tellen mensen, geen miljoenen. Kun je vergelijken met `VLOP_USERS`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the average of the months of "
                            "`service` is at least `VLOP_USERS`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als het gemiddelde van de maanden van "
                            "`service` minstens `VLOP_USERS` is."},
            "arguments": _args_text("service", {"en": "one service", "nl": "één dienst"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function compare the "
                            "average of the six months with `VLOP_USERS`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vergelijkt je functie het gemiddelde "
                            "van de zes maanden met `VLOP_USERS`?"},
            "almost": {"en": "Right for the cases the check shows first, where the last month is on the same side of "
                             "45 million as the average. But `{call}` gives `{got}`, and it should give `{want}`. "
                             "Does your function take the average of all six months?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de laatste maand aan "
                             "dezelfde kant van 45 miljoen ligt als het gemiddelde. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn. Neemt je functie het gemiddelde van alle zes de maanden?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which service ends above the line, and still "
                              "stays below it on average?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke dienst eindigt boven de lijn, en "
                              "blijft er gemiddeld toch onder?"},
        },
    ),
    "gatekeeper": FunctionBox(
        name="gatekeeper",
        function="gatekeeper",
        start=_GK_START,
        solution=_GK,
        visible=[(_FIRM[0],), (_FIRM[1],), (_FIRM[2],)],
        hidden=[(_FIRM[3],), (_FIRM[4],), (_FIRM[5],), (_NICHE,), (_EDGE,)],
        names={"DMA": DMA},
        first=[_DOTS],
        picture=gatekeeper_picture,
        mistakes=[
            Mistake("both", wrong=_GK_BOTH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks for the turnover and "
                       "the market value both. Is one of the two enough?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt om de omzet en de "
                       "beurswaarde allebei. Is één van de twee genoeg?"),
            Mistake("value", wrong=_GK_VALUE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only asks for the market "
                       "value, and this firm has the turnover. Does `big` also ask for the turnover?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt alleen naar de "
                       "beurswaarde, en dit bedrijf heeft de omzet. Vraagt `big` ook naar de omzet?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `firm` has at least the turnover "
                            "or at least the market value of `DMA`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `firm` minstens de omzet of "
                            "minstens de beurswaarde van `DMA` heeft."},
            "arguments": _args_text("firm", {"en": "one firm", "nl": "één bedrijf"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is `big` `True` when the firm has "
                            "the turnover, the market value, or both?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is `big` `True` als het bedrijf de "
                            "omzet heeft, de beurswaarde, of beide?"},
            "almost": {"en": "Right for the cases the check shows first, where the turnover alone decides. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does `big` also ask for the market "
                             "value?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de omzet alleen "
                             "beslist. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt `big` ook naar "
                             "de beurswaarde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which gatekeeper gets there by its market value "
                              "alone?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke poortwachter komt er alleen met de "
                              "beurswaarde?"},
        },
    ),
    "overdue": FunctionBox(
        name="overdue",
        function="overdue",
        start=_OD_START,
        solution=_OD,
        visible=[(_INCIDENT[0],), (_INCIDENT[1],), (_INCIDENT[2],)],
        hidden=[(_INCIDENT[3],), (_INCIDENT[4],), (_INCIDENT[5],), (_INCIDENT[6],), (_DRONE,), (_TOY,)],
        names={"DEADLINES": DEADLINES},
        first=[_DOTS],
        picture=overdue_picture,
        mistakes=[
            Mistake("opposite", wrong=_OD_OPPOSITE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list keeps the reports that were "
                       "sent. Is there a `not` too few?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst houdt de verstuurde meldingen "
                       "over. Ontbreekt er een `not`?"),
            Mistake("either", wrong=_OD_EITHER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list keeps a report as soon as it is "
                       "unsent, before its deadline too. Must both conditions hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst houdt een melding over zodra de "
                       "melding niet verstuurd is, ook voor de termijn. Moeten beide voorwaarden gelden?"),
            Mistake("boundary", wrong=_OD_BOUNDARY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: within 24 hours includes hour 24 itself. "
                       "Is a report late at its deadline, or only after it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: binnen 24 uur telt uur 24 zelf nog mee. Is "
                       "een melding te laat op de termijn zelf, of pas erna?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `report` was not sent and the "
                            "hours of `case` are past its deadline.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `report` niet verstuurd is en de "
                            "uren van `case` voorbij de termijn zijn."},
            "arguments": _args_text("case", {"en": "one incident", "nl": "één incident"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep each report "
                            "that was not sent and whose deadline is past?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie elke niet verstuurde "
                            "melding over waarvan de termijn voorbij is?"},
            "almost": {"en": "Right for the cases the check shows first, where nothing was sent yet. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Does your function look at what was sent?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin nog niets verstuurd is. "
                             "Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Kijkt je functie naar wat al "
                             "verstuurd is?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which product is just in time, and which one "
                              "is late with both reports?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk product is net op tijd, en welk "
                              "product is met beide meldingen te laat?"},
        },
    ),
}

REQUIRED = ["very_large", "gatekeeper", "overdue", "basis"]

CASES = [
    ("very_large", _VL_START, "empty", None),
    ("very_large", "", "empty", None),
    ("very_large", _VL, "correct", None),
    ("very_large", _vl("total / 6 >= VLOP_USERS"), "correct", None),
    ("very_large", _vl('not total / len(service["months"]) < VLOP_USERS'), "correct", None),
    ("very_large", _vl('total >= VLOP_USERS * len(service["months"])'), "correct", None),
    ("very_large", 'def very_large(service):\n'
                   '    return sum(service["months"]) / len(service["months"]) >= VLOP_USERS\n', "correct", None),
    ("very_large", _VL_LAST, "almost", None),
    ("very_large", _vl('service["months"][-1] > VLOP_USERS or service["months"][2] >= VLOP_USERS'), "almost", None),
    ("very_large", _VL_TOTAL, "wrong", "total"),
    ("very_large", _VL_ABOVE, "wrong", "above"),
    ("very_large", _VL_MILLIONS, "wrong", "millions"),
    ("very_large", _vl('total / len(service["months"]) <= VLOP_USERS'), "wrong", None),
    ("very_large", _vl("False"), "wrong", None),
    ("very_large", _vl('total / len(service["Months"]) >= VLOP_USERS'), "error", None),
    ("very_large", _vl("total / len(months) >= VLOP_USERS"), "error", None),
    ("very_large", _vl('total / len(service["months"] >= VLOP_USERS'), "error", None),
    ("very_large", _VL.replace("def very_large(service):", "def very_large(service, users):"), "error",
     "arguments"),
    ("very_large", 'def very_large(service):\n    if service == -1:\n        return False\n', "wrong", "unreached"),
    ("very_large", _VL.replace("return ", "answer = "), "wrong", "no-return"),
    ("very_large", _VL.replace(_VL_RETURN, '    print(total / len(service["months"]) >= VLOP_USERS)\n'), "wrong",
     "prints"),
    ("very_large", _VL + "    more = ...\n", "wrong", "dots-left"),
    ("very_large", "x = 1\n", "wrong", "no-function"),
    ("gatekeeper", _GK_START, "empty", None),
    ("gatekeeper", "", "empty", None),
    ("gatekeeper", _GK, "correct", None),
    ("gatekeeper", _gk('firm["value"] >= DMA["value"] or firm["turnover"] >= DMA["turnover"]'), "correct", None),
    ("gatekeeper", _gk('not (firm["turnover"] < DMA["turnover"] and firm["value"] < DMA["value"])'), "correct",
     None),
    ("gatekeeper", 'def gatekeeper(firm):\n    if firm["countries"] < DMA["countries"]:\n        return False\n'
                   '    if firm["users"] < DMA["users"] or firm["business"] < DMA["business"]:\n        return False\n'
                   '    return firm["turnover"] >= DMA["turnover"] or firm["value"] >= DMA["value"]\n', "correct",
     None),
    ("gatekeeper", _GK_TURNOVER, "almost", None),
    ("gatekeeper", _gk('firm["turnover"] > 8'), "almost", None),
    ("gatekeeper", _GK_BOTH, "wrong", "both"),
    ("gatekeeper", _GK_VALUE, "wrong", "value"),
    ("gatekeeper", _gk("True"), "wrong", None),
    ("gatekeeper", _gk("False"), "wrong", None),
    ("gatekeeper", _gk('firm["Turnover"] >= DMA["turnover"] or firm["value"] >= DMA["value"]'), "error", None),
    ("gatekeeper", _gk('firm[turnover] >= DMA["turnover"] or firm["value"] >= DMA["value"]'), "error", None),
    ("gatekeeper", _gk('firm["turnover"] >= DMA["turnover"] or firm["value"] >= DMA["value"'), "error", None),
    ("gatekeeper", _GK.replace("def gatekeeper(firm):", "def gatekeeper(firm, dma):"), "error", "arguments"),
    ("gatekeeper", 'def gatekeeper(firm):\n    if firm == -1:\n        return False\n', "wrong", "unreached"),
    ("gatekeeper", _GK.replace("return ", "answer = "), "wrong", "no-return"),
    ("gatekeeper", _GK.replace("    return big and wide and many\n", "    print(big and wide and many)\n"), "wrong",
     "prints"),
    ("gatekeeper", _GK + "    more = ...\n", "wrong", "dots-left"),
    ("gatekeeper", "x = 1\n", "wrong", "no-function"),
    ("overdue", _OD_START, "empty", None),
    ("overdue", "", "empty", None),
    ("overdue", _OD, "correct", None),
    ("overdue", _od('case["hours"] > DEADLINES[report] and report not in case["sent"]'), "correct", None),
    ("overdue", _od('not report in case["sent"] and not case["hours"] <= DEADLINES[report]'), "correct", None),
    ("overdue", 'def overdue(case):\n    return [report for report in DEADLINES\n'
                '            if report not in case["sent"] and case["hours"] > DEADLINES[report]]\n', "correct", None),
    ("overdue", _OD_SENT, "almost", None),
    ("overdue", _od('case["sent"] == [] and case["hours"] > DEADLINES[report]'), "almost", None),
    ("overdue", _OD_OPPOSITE, "wrong", "opposite"),
    ("overdue", _OD_EITHER, "wrong", "either"),
    ("overdue", _OD_BOUNDARY, "wrong", "boundary"),
    ("overdue", _od('report not in case["sent"]'), "wrong", None),
    ("overdue", _od('report not in case["sent"] and case["hours"] > DEADLINES'), "error", None),
    ("overdue", _od('report not in case["Sent"] and case["hours"] > DEADLINES[report]'), "error", None),
    ("overdue", _od('report not in case["sent"] and case["hours"] > DEADLINES[report'), "error", None),
    ("overdue", _OD.replace("def overdue(case):", "def overdue(case, deadlines):"), "error", "arguments"),
    ("overdue", _OD.replace("    return late\n", "    if case == -1:\n        return late\n"), "wrong", "unreached"),
    ("overdue", _OD.replace("    return late\n", "    answer = late\n"), "wrong", "no-return"),
    ("overdue", _OD.replace("    return late\n", "    print(late)\n"), "wrong", "prints"),
    ("overdue", _OD + "    more = ...\n", "wrong", "dots-left"),
    ("overdue", "x = 1\n", "wrong", "no-function"),
]
