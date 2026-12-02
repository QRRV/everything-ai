"""Checks of the lesson law-dutch-policy: per_year gives how many percentage points a share grew per year on average,
from the first year to the last; gap gives, for one year, how far the largest share of a group of companies lies above
the smallest; first_year gives the first year in which a share reached a level.

Sources, read on 2 December 2026. This lesson is not legal advice. Most sources are in Dutch; the course paraphrases
them in English, and quotes only the English ones.
- WRR (Wetenschappelijke Raad voor het Regeringsbeleid), Opgave AI. De nieuwe systeemtechnologie (report 105,
  published 11 November 2021, per ioplus.nl of that day, "Vandaag verschijnt het rapport"), and its English summary,
  Mission AI. The New System Technology, from https://www.wrr.nl (Summary of report R105). Summary, p. 8: "ai is a
  system technology, comparable to the steam engine, electricity, the combustion engine and the computer." The term
  stresses that technology and society change together, more than the economists' general-purpose technology does,
  whose marks are pervasiveness, technical improvement and innovational complementarities. Summary, p. 5 and pp.
  16-19: embedding a system technology in society takes five tasks, with no general order: demystification (what are
  we talking about?), contextualization (how will it work?), engagement (who should be involved?), regulation (what
  kind of framework is necessary?) and positioning (how to relate globally?). Eleven recommendations: two per task,
  among them stimulating "ai wisdom" with algorithm registers, and an AI coordination centre embedded in the
  political process. The Dutch summary in pictures, Opgave ai: De nieuwe systeemtechnologie in beeld: AI compares best
  with "de stoommachine, elektriciteit, de verbrandingsmotor en de computer", which are system technologies; such a
  technology works in many domains and so is everywhere, keeps improving at lower cost, and drives more innovation
  together with other technologies; the five tasks are demystificatie, contextualisering, engagement, regulering and
  positionering.
- Government of the Netherlands, news of 21 April 2021, Innovative projects given additional 1.35 billion boost due to
  funding from National Growth Fund (government.nl), and Security Delta, 10 April 2021: the National Growth Fund
  awards 276 million euros, with conditions, to the first phase of AiNed, the programme of the Netherlands AI
  Coalition (NL AIC), a public-private partnership of more than 250 participants (government.nl).
- Rijksoverheid, news of 18 January 2024, Kabinet presenteert visie op generatieve AI, and the Kamerbrief of that day:
  State Secretary Alexandra van Huffelen (Kingdom Relations and Digitalization), with ministers Adriaansens
  (Economic Affairs and Climate Policy, EZK) and Dijkgraaf (Education, OCW), presents the government-wide vision on
  generative AI (overheidsbrede visie generatieve AI). Generative AI should be developed and used safely, fairly, in
  the service of human wellbeing and autonomy, and for sustainability and prosperity. Six lines of action, among them
  working with all parties, law and regulation, knowledge and skills, the government experimenting safely itself, and
  strong supervision. GPT-NL started in November 2023 with 13.5 million euros from EZK.
- TNO, news of 2 November 2023, The Netherlands starts realisation GPT-NL, its own open AI-language model: TNO, the
  NFI (Netherlands Forensic Institute) and SURF build it; EZK pledged 13.5 million euros. TNO, news of 17 July 2025:
  members of NDP Nieuwsmedia and the news agency ANP open their archives, over 20 billion tokens, with strict
  agreements against extraction and payment when GPT-NL is released; training started in June 2025. NL Times (ANP), 26
  February 2026: four government agencies and TNO are to trial GPT-NL; private users cannot use it yet, and the
  weights stay under a controlled license. Computer Weekly, Netherlands moves GPT-NL from lab to live (spring 2026):
  pre-training is done, five organizations test a beta since late February 2026, the weights are "not fully open
  source", and the small budget compared with Big Tech met "healthy scepticism". Digital Government NL, 10 April 2026:
  GPT-NL is trained only on data with explicit permission, and data owners are paid.
- Rijksoverheid, news of 27 June 2025, Nederland zet in op 200 miljoen euro voor AI-fabriek in Groningen: 200 million
  euros, if the European co-financing is granted: 70 million from the state, 60 million from the region (Nij Begun) and
  70 million from Europe; a place to build and test AI, store data safely and use a supercomputer; planned to be in use
  in 2026.
- Rathenau Instituut, Scan Generative AI (20 March 2024; the Dutch scan Generatieve AI, December 2023), made at the
  request of the Ministry of the Interior (BZK): generative AI amplifies known risks of digitization and adds new ones,
  such as easier disinformation, harder data protection, little transparency, risks to intellectual property, more
  influence of a few large tech companies, and pressure on public debate and democratic control; current and planned
  policy may not be enough. Five options for the government, among them making it possible to take harmful
  applications off the market, and encouraging public debate on whether these systems are desirable.
- CBS (Statistics Netherlands): the share of companies with 10 or more employees that used at least one of seven AI
  technologies, 13.1% in 2021, 15.8% in 2022, 14.0% in 2023 and 22.7% in 2024 (news of 27 February 2025, Increasing
  use of AI by business, and the AI monitor 2024 of 18 June 2025), and 33% in 2025 (Digitalisering en kenniseconomie
  2025, chapter 3, 10 February 2026); the numbers from 2022 on are provisional. The share of companies with 2 or more
  employed persons that used AI, by size, in 2023, 2024 and 2025 (news of 12 December 2025, Bedrijven gebruiken AI
  vaakst voor marketing of verkoop): 2 to 9: 7, 11, 14; 10 to 49: 11, 19, 27; 50 to 249: 20, 31, 45; 250 or more: 42,
  53, 66; all: 8, 13, 17; 2025 is provisional. The two series count different companies and cannot be mixed. People
  of 12 and older who used AI programs such as ChatGPT in 2024 (news of 3 September 2024): 23.4%; by age 34.0 (12-17),
  48.7 (18-24), 41.5 (25-34), 27.6 (35-44), 21.0 (45-54), 12.1 (55-64), 5.2 (65-74) and 1.3 (75 and older).

COMPANIES, SIZES and AGES hold these CBS numbers as the course's dicts. The pictures show the learner's text with
html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-dutch-policy"
LANGS = ("en", "nl")

# CBS: the share of companies with 10 or more employees that used at least one of seven AI technologies, in percent;
# 2022 to 2025 are provisional
COMPANIES = {2021: 13.1, 2022: 15.8, 2023: 14.0, 2024: 22.7, 2025: 33.0}
# CBS, 12 December 2025: the share of companies with 2 or more employed persons that used AI, by number of employed
# persons, in percent; 2025 is provisional
SIZES = {
    "2-9": {2023: 7, 2024: 11, 2025: 14},
    "10-49": {2023: 11, 2024: 19, 2025: 27},
    "50-249": {2023: 20, 2024: 31, 2025: 45},
    "250+": {2023: 42, 2024: 53, 2025: 66},
}
# CBS, 3 September 2024: the share of people of 12 and older who used AI programs such as ChatGPT in 2024, by age
AGES = {"12-17": 34.0, "18-24": 48.7, "25-34": 41.5, "35-44": 27.6, "45-54": 21.0, "55-64": 12.1, "65-74": 5.2,
        "75+": 1.3}
YEARS = [2023, 2024, 2025]   # the years of SIZES


# ======== the course's functions ======================================================================================

def per_year(shares):
    first = min(shares)
    last = max(shares)
    return (shares[last] - shares[first]) / (last - first)


def gap(sizes, year):
    shares = []
    for size in sizes:
        shares.append(sizes[size][year])
    return max(shares) - min(shares)


def first_year(shares, level):
    for year in sorted(shares):
        if shares[year] >= level:
            return year
    return None


def numbers() -> dict:
    """The numbers the lesson's texts use."""
    return {
        "companies_growth": round(COMPANIES[2025] - COMPANIES[2021], 1),
        "per_year_companies": round(per_year(COMPANIES), 3),
        "per_year_sizes": {size: per_year(shares) for size, shares in SIZES.items()},
        "gaps": {year: gap(SIZES, year) for year in YEARS},
        "first_20": first_year(COMPANIES, 20),
        "first_30": first_year(COMPANIES, 30),
        "dip": round(COMPANIES[2023] - COMPANIES[2022], 1),
        "ages_top": max(AGES.values()),
        "ages_bottom": min(AGES.values()),
        "ai_factory": 70 + 60 + 70,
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
        "title": "Five tasks for a system technology",
        "caption": "the WRR, Opgave AI, 11 November 2021",
        "bands": [("1. Demystification", [
                      "What are we talking about?",
                      "beyond images that are too hopeful or too bleak"]),
                  ("2. Contextualization", [
                      "How will it work?",
                      "people, rules and tools that make it work in practice"]),
                  ("3. Engagement", [
                      "Who should be involved?",
                      "civil society, users, and the people it affects"]),
                  ("4. Regulation", [
                      "What kind of framework is necessary?",
                      "rules that protect rights and values in the long run"]),
                  ("5. Positioning", [
                      "How to relate globally?",
                      "competing and staying secure among other countries"])],
        "alt": "Five tasks for a system technology, from the WRR report Opgave AI of 11 November 2021. 1, "
               "demystification: what are we talking about? Beyond images that are too hopeful or too bleak. 2, "
               "contextualization: how will it work? People, rules and tools that make it work in practice. 3, "
               "engagement: who should be involved? Civil society, users, and the people it affects. 4, regulation: "
               "what kind of framework is necessary? Rules that protect rights and values in the long run. 5, "
               "positioning: how to relate globally? Competing and staying secure among other countries.",
    },
    "nl": {
        "title": "Vijf opgaven bij een systeemtechnologie",
        "caption": "de WRR, Opgave AI, 11 november 2021",
        "bands": [("1. Demystificatie", [
                      "Waar hebben we het over?",
                      "voorbij te hoopvolle of te sombere beelden"]),
                  ("2. Contextualisering", [
                      "Hoe gaat het werken?",
                      "wat nodig is om het in de praktijk te laten werken"]),
                  ("3. Engagement", [
                      "Wie moeten er meedoen?",
                      "middenveld, gebruikers, en wie de gevolgen merkt"]),
                  ("4. Regulering", [
                      "Welk kader is er nodig?",
                      "regels om rechten en waarden lang te beschermen"]),
                  ("5. Positionering", [
                      "Hoe verhouden we ons tot de wereld?",
                      "concurreren en veilig blijven tussen andere landen"])],
        "alt": "Vijf opgaven bij een systeemtechnologie, uit het WRR-rapport Opgave AI van 11 november 2021. 1, "
               "demystificatie: waar hebben we het over? Voorbij te hoopvolle of te sombere beelden. 2, "
               "contextualisering: hoe gaat het werken? Wat nodig is om het in de praktijk te laten werken. 3, "
               "engagement: wie moeten er meedoen? Middenveld, gebruikers, en wie de gevolgen merkt. 4, regulering: "
               "welk kader is er nodig? Regels om rechten en waarden lang te beschermen. 5, positionering: hoe "
               "verhouden we ons tot de wereld? Concurreren en veilig blijven tussen andere landen.",
    },
}

_BTOP, _BGAP = 42.0, 7.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 9.0


def idea_picture(lang: str) -> str:
    """The five tasks of the WRR, each with its question and what it is about. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top_ = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top_, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top_ + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top_ + 28 + 11 * j, line, 9, 500 if j else 600, ink2))
        top_ += h + _BGAP
    return _svg(top_, w["alt"], parts)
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


# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "per_year": {
            "title": "Your per_year on the numbers of CBS",
            "intro": "A row for each series: the companies with 10 or more employees from 2021 to 2025, and the four "
                     "sizes of `C.SIZES` from 2023 to 2025. The dots are the shares of CBS; the line starts at the "
                     "first dot and climbs by your `per_year` each year.",
            "none": "Here comes a row for each series, once `per_year(shares)` gives back a number.",
            "right": "Right: the companies with 10 or more employees went from 13.1% to 33%, almost 5 points a "
                     "year. Among the sizes, 50 to 249 grows fastest, 12.5 points a year, and 2 to 9 slowest, 3.5.",
            "off": "The dashed lines miss the last dot. The line should climb, each year, by the growth from the "
                   "first year to the last, divided by the number of years between them.",
            "elsewhere": "Right for these series, where no year is missing, but not for the other cases of the check. "
                         "Does your function divide by the number of years between the first and the last year, "
                         "even when years are missing?",
            "total": "Your lines climb far too steeply: your function gives the whole growth, from the first year to "
                     "the last. Over how many years did it grow?",
            "swapped": "Your lines go down where the dots go up: your function subtracts the other way round. Which "
                       "share comes first in the subtraction?",
        },
        "gap": {
            "title": "Your gap between small and large companies",
            "intro": "A row for each year: the dots are the shares of the four sizes in `C.SIZES`, on a track from 0 "
                     "to 100%. The bar starts at the smallest share and is as long as your `gap`.",
            "none": "Here comes a row for each year, once `gap(sizes, year)` gives back a number.",
            "right": "Right: the gap grows from 35 points in 2023 to 42 in 2024 and 52 in 2025. Every size uses AI "
                     "more often, and the large companies fastest.",
            "off": "The dashed bars do not end at the largest share. The gap is the largest share minus the "
                   "smallest.",
            "elsewhere": "Right for `C.SIZES`, where the sizes run from small to large, but not for the other cases of "
                         "the check. Does your function look for the largest and the smallest share, in any order?",
            "largest": "Your bars run past the largest share: your function gives the largest share itself. What do "
                       "you subtract from it?",
            "negative": "Your bars have no length: your gaps are below zero. Which share comes first in the "
                        "subtraction?",
        },
        "first_year": {
            "title": "Your first year on the numbers of CBS",
            "intro": "A row for each question: a bar for the share in each year, a dashed line at the level, and a "
                     "frame around the year your `first_year` gives.",
            "none": "Here comes a row for each question, once `first_year(shares, level)` gives back a year, or "
                    "`None`.",
            "right": "Right: the companies with 10 or more employees passed 20% in 2024 and 30% in 2025, and did not "
                     "reach 50%. The companies of 10 to 49 reached exactly 19% in 2024.",
            "off": "The dashed frames differ from what the course gives: the first year whose share is at least the "
                   "level, or `None` when no year reaches it.",
            "elsewhere": "Right for these questions, but not for the other cases of the check. Does your function go "
                         "through the years from early to late, and give the first year that reaches the level?",
            "equal": "Your year for 10 to 49 at 19% comes a year late: in 2024 the share is exactly 19. Does a share "
                     "that equals the level count?",
            "below": "Your years are where the share is still below the level: does your function compare the other "
                     "way round?",
        },
        "yours": {"per_year": "yours: per_year", "gap": "yours: gap", "first_year": "yours: first_year"},
        "series": {"companies": "10+ employees", "2-9": "2 to 9", "10-49": "10 to 49", "50-249": "50 to 249",
                   "250+": "250 or more"},
        "years": "{first} to {last}",
        "level": "level {level}%",
        "per": "a year",
        "never": "None",
        "nothing": "no number",
        "alt": {"per_year": "Your per_year for each series: {rows}.",
                "gap": "Your gap for each year: {rows}.",
                "first_year": "Your first_year for each question: {rows}."},
    },
    "nl": {
        "per_year": {
            "title": "Je per_year op de cijfers van het CBS",
            "intro": "Een rij voor elke reeks: de bedrijven met 10 of meer werknemers van 2021 tot en met 2025, en "
                     "de vier groottes van `C.SIZES` van 2023 tot en met 2025. De stippen zijn de aandelen van het "
                     "CBS; de lijn begint bij de eerste stip en stijgt elk jaar met je `per_year`.",
            "none": "Hier komt een rij voor elke reeks, zodra `per_year(shares)` een getal teruggeeft.",
            "right": "Goed: de bedrijven met 10 of meer werknemers gingen van 13,1% naar 33%, bijna 5 punten per "
                     "jaar. Van de groottes groeit 50 tot 249 het snelst, 12,5 punten per jaar, en 2 tot 9 het "
                     "langzaamst, 3,5.",
            "off": "De gestippelde lijnen missen de laatste stip. De lijn hoort elk jaar te stijgen met de groei van "
                   "het eerste tot het laatste jaar, gedeeld door het aantal jaren ertussen.",
            "elsewhere": "Goed voor deze reeksen, waarin geen jaar ontbreekt, maar niet voor de andere gevallen van de "
                         "check. Deelt je functie door het aantal jaren tussen het eerste en het laatste jaar, ook als "
                         "er jaren ontbreken?",
            "total": "Je lijnen stijgen veel te steil: je functie geeft de hele groei, van het eerste tot het laatste "
                     "jaar. Over hoeveel jaren groeide het aandeel?",
            "swapped": "Je lijnen dalen waar de stippen stijgen: je functie trekt andersom af. Welk aandeel komt "
                       "eerst in het verschil?",
        },
        "gap": {
            "title": "Je gap tussen kleine en grote bedrijven",
            "intro": "Een rij voor elk jaar: de stippen zijn de aandelen van de vier groottes in `C.SIZES`, op een "
                     "baan van 0 tot 100%. De balk begint bij het kleinste aandeel en is zo lang als je `gap`.",
            "none": "Hier komt een rij voor elk jaar, zodra `gap(sizes, year)` een getal teruggeeft.",
            "right": "Goed: de kloof groeit van 35 punten in 2023 naar 42 in 2024 en 52 in 2025. Elke grootte "
                     "gebruikt vaker AI, en de grote bedrijven het snelst.",
            "off": "De gestippelde balken eindigen niet bij het grootste aandeel. De kloof is het grootste aandeel "
                   "min het kleinste.",
            "elsewhere": "Goed voor `C.SIZES`, waarin de groottes van klein naar groot lopen, maar niet voor de andere "
                         "gevallen van de check. Zoekt je functie het grootste en het kleinste aandeel, in elke "
                         "volgorde?",
            "largest": "Je balken lopen voorbij het grootste aandeel: je functie geeft het grootste aandeel zelf. Wat "
                       "trek je ervan af?",
            "negative": "Je balken hebben geen lengte: je kloven zijn kleiner dan nul. Welk aandeel komt eerst in het "
                        "verschil?",
        },
        "first_year": {
            "title": "Je eerste jaar op de cijfers van het CBS",
            "intro": "Een rij voor elke vraag: een balk voor het aandeel in elk jaar, een gestippelde lijn op het "
                     "niveau, en een kader om het jaar dat je `first_year` geeft.",
            "none": "Hier komt een rij voor elke vraag, zodra `first_year(shares, level)` een jaar teruggeeft, of "
                    "`None`.",
            "right": "Goed: de bedrijven met 10 of meer werknemers kwamen in 2024 boven 20% en in 2025 boven 30%, en "
                     "haalden 50% niet. De bedrijven van 10 tot 49 kwamen in 2024 op precies 19%.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: het eerste jaar met een aandeel van "
                   "minstens het niveau, of `None` als geen jaar het niveau haalt.",
            "elsewhere": "Goed voor deze vragen, maar niet voor de andere gevallen van de check. Loopt je functie de "
                         "jaren af van vroeg naar laat, en geeft je functie het eerste jaar dat het niveau haalt?",
            "equal": "Je jaar voor 10 tot 49 bij 19% komt een jaar te laat: in 2024 is het aandeel precies 19. Telt "
                     "een aandeel dat gelijk is aan het niveau mee?",
            "below": "Je jaren liggen waar het aandeel nog onder het niveau zit: vergelijkt je functie andersom?",
        },
        "yours": {"per_year": "jouw antwoord: per_year", "gap": "jouw antwoord: gap",
                  "first_year": "jouw antwoord: first_year"},
        "series": {"companies": "10+ werknemers", "2-9": "2 tot 9", "10-49": "10 tot 49", "50-249": "50 tot 249",
                   "250+": "250 of meer"},
        "years": "{first} tot en met {last}",
        "level": "niveau {level}%",
        "per": "per jaar",
        "never": "None",
        "nothing": "geen getal",
        "alt": {"per_year": "Je per_year voor elke reeks: {rows}.",
                "gap": "Je gap voor elk jaar: {rows}.",
                "first_year": "Je first_year voor elke vraag: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _number(v):
    """The learner's value as a float, or None when it is not a number."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    v = float(v)
    return None if math.isnan(v) or math.isinf(v) else v


def _same_number(a, b) -> bool:
    return a is not None and b is not None and abs(a - b) <= 1e-6 * max(1.0, abs(b))


def _num(v: float, lang: str, sign: bool = False) -> str:
    """A number as the pictures write it: at most three decimals, with a decimal comma in Dutch."""
    text_ = f"{round(v, 3) + 0.0:+g}" if sign else f"{round(v, 3) + 0.0:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _shown(v):
    """{got} and {want} in a message: a float rounded to three decimals, anything else as the check writes it."""
    if isinstance(v, float) and not isinstance(v, bool):
        return check._as_rounded(v, 3)
    return check._as_value(v)


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(check.same_value(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _frame(x: float, y: float, w: float, h: float) -> str:
    """The dashed frame around something the learner got wrong."""
    return _rect(x, y, w, h, "none", "var(--ea-ink)", "2 1.5", rx=3)


# the rows of per_year: a key of the series, and its shares
_PSERIES = [("companies", COMPANIES)] + [(size, SIZES[size]) for size in SIZES]
_PROW, _PY0 = 44.0, 22.0                     # the height of a row, and the top of the first row
_CX0, _CDX, _CH, _CTOP = 128.0, 34.0, 32.0, 6.0   # the chart in each row: x of 2021, step per year, height, top
_SMAX = 70.0                                 # the share at the top of a chart


def _cx(year: int) -> float:
    return _CX0 + _CDX * (year - 2021)


def _cy(row_top: float, share: float) -> float:
    return row_top + _CTOP + _CH * (1 - max(-10.0, min(share, _SMAX + 10)) / _SMAX)


def per_year_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["per_year"]
    fn = _fn(seen)
    got = {}
    for key, shares in _PSERIES:
        v = None if fn is None else _number(_call(lambda shares=shares: fn(copy.deepcopy(shares))))
        if v is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[key] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _PY0
    for year in range(2021, 2026):
        parts.append(_t(_cx(year), y + 6, str(year), 8, 500, ink3, "middle"))
    parts.append(_t(322, y + 6, words_["per"], 8, 500, ink3, "end"))
    y += 8
    for key, shares in _PSERIES:
        want, mine = per_year(shares), got[key]
        right_ = _same_number(mine, want)
        off = off or not right_
        first, last = min(shares), max(shares)
        parts += [_t(8, y + 18, words_["series"][key], 9.5, 700, ink),
                  _t(8, y + 30, words_["years"].format(first=first, last=last), 8.5, 500, ink2),
                  _line(_cx(2021) - 6, _cy(y, 0), _cx(2025) + 6, _cy(y, 0), ink3, 0.8)]
        end = shares[first] + mine * (last - first)
        parts.append(_line(_cx(first), _cy(y, shares[first]), _cx(last), _cy(y, end), pred if right_ else loss, 1.6,
                           "" if right_ else "3 2"))
        for year, share in shares.items():
            parts.append(f'<circle cx="{_cx(year):.1f}" cy="{_cy(y, share):.1f}" r="2.6" '
                         f'style="fill:var(--ea-ink-2);stroke:var(--ea-page);stroke-width:0.8"/>')
        shown = _num(mine, lang, sign=True)
        parts.append(_t(322, y + 24, shown, 9, 700, pred if right_ else loss, "end"))
        alt_rows.append(f"{words_['series'][key]}: {shown}")
        y += _PROW
    parts.insert(0, _t(322, 11, words_["yours"]["per_year"], 10.5, 700, loss if off else pred, "end"))
    if off:
        totals = all(_same_number(got[k], s[max(s)] - s[min(s)]) for k, s in _PSERIES)
        swapped = all(_same_number(got[k], -per_year(s)) for k, s in _PSERIES)
        note = _note(w["total"] if totals else w["swapped"] if swapped else w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, per_year):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["per_year"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_GROW2, _GY02, _TX, _TW = 34.0, 24.0, 48.0, 236.0   # the picture of gap: row height, first row, the track's x and width


def _tx(share: float) -> float:
    return _TX + _TW * max(0.0, min(share, 100.0)) / 100


def gap_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["gap"]
    fn = _fn(seen)
    got = {}
    for year in YEARS:
        v = None if fn is None else _number(_call(lambda year=year: fn(copy.deepcopy(SIZES), year)))
        if v is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[year] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _GY02
    for share in (0, 50, 100):
        parts.append(_t(_tx(share), y + 2, f"{share}%", 8, 500, ink3, "middle"))
    y += 6
    for year in YEARS:
        shares = {size: SIZES[size][year] for size in SIZES}
        want, mine = gap(SIZES, year), got[year]
        right_ = _same_number(mine, want)
        off = off or not right_
        low = min(shares.values())
        parts += [_t(8, y + 14, str(year), 10, 700, ink),
                  _rect(_TX, y + 6, _TW, 10, "none", ink3, rx=2),
                  _rect(_tx(low), y + 6, _tx(low + max(mine, 0.0)) - _tx(low), 10,
                        "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss, rx=2)]
        if not right_:
            parts.append(_frame(_tx(low) - 2, y + 4, max(_tx(low + max(mine, 0.0)) - _tx(low), 0.0) + 4, 14))
        for size, share in shares.items():
            parts.append(f'<circle cx="{_tx(share):.1f}" cy="{y + 11:.1f}" r="2.8" '
                         f'style="fill:var(--ea-ink-2);stroke:var(--ea-page);stroke-width:0.8"/>')
        small = min(shares, key=shares.get)
        large = max(shares, key=shares.get)
        parts += [_t(_tx(shares[small]), y + 27, words_["series"][small], 8, 500, ink2, "middle"),
                  _t(_tx(shares[large]), y + 27, words_["series"][large], 8, 500, ink2, "middle")]
        shown = _num(mine, lang)
        parts.append(_t(322, y + 14.5, shown, 9.5, 700, pred if right_ else loss, "end"))
        alt_rows.append(f"{year}: {shown}")
        y += _GROW2
    parts.insert(0, _t(322, 11, words_["yours"]["gap"], 10.5, 700, loss if off else pred, "end"))
    if off:
        if all(_same_number(got[year], max(SIZES[s][year] for s in SIZES)) for year in YEARS):
            note = _note(w["largest"], _LOSS_UI)
        elif all(got[year] < 0 for year in YEARS):
            note = _note(w["negative"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, gap):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["gap"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


# the questions of first_year: the key of a series, its shares, and the level
_QUESTIONS = [("companies", COMPANIES, 20), ("companies", COMPANIES, 30), ("50-249", SIZES["50-249"], 40),
              ("10-49", SIZES["10-49"], 19), ("companies", COMPANIES, 50)]
_FROW, _FY0 = 46.0, 22.0


def _year_of(v):
    """The learner's year as an int, None for None, and False for anything else."""
    if v is None:
        return None
    if isinstance(v, bool) or not isinstance(v, int):
        return False
    return v


def first_year_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["first_year"]
    fn = _fn(seen)
    got = []
    for _, shares, level in _QUESTIONS:
        v = _STOPPED if fn is None else _call(lambda shares=shares, level=level: fn(copy.deepcopy(shares), level))
        v = False if v is _STOPPED else _year_of(v)
        if v is False:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got.append(v)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _FY0
    for year in range(2021, 2026):
        parts.append(_t(_cx(year), y + 6, str(year), 8, 500, ink3, "middle"))
    y += 8
    for (key, shares, level), mine in zip(_QUESTIONS, got):
        want = first_year(shares, level)
        right_ = mine == want
        off = off or not right_
        base = _cy(y, 0)
        parts += [_t(8, y + 18, words_["series"][key], 9.5, 700, ink),
                  _t(8, y + 30, words_["level"].format(level=_num(level, lang)), 8.5, 500, ink2),
                  _line(_cx(2021) - 14, base, _cx(2025) + 14, base, ink3, 0.8)]
        for year, share in shares.items():
            top_ = _cy(y, share)
            mark = year == mine
            parts.append(_rect(_cx(year) - 9, top_, 18, base - top_,
                               ("var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)") if mark else "none",
                               (pred if right_ else loss) if mark else ink3, rx=1))
            if mark and not right_:
                parts.append(_frame(_cx(year) - 12, top_ - 3, 24, base - top_ + 6))
        parts.append(_line(_cx(2021) - 14, _cy(y, level), _cx(2025) + 14, _cy(y, level), ink, 0.9, "3 2"))
        shown = words_["never"] if mine is None else str(mine)
        parts.append(_t(322, y + 24, shown, 9.5, 700, pred if right_ else loss, "end"))
        alt_rows.append(f"{words_['series'][key]}, {words_['level'].format(level=_num(level, lang))}: {shown}")
        y += _FROW
    parts.insert(0, _t(322, 11, words_["yours"]["first_year"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def strict(shares, level):
            for year in sorted(shares):
                if shares[year] > level:
                    return year
            return None

        def below(shares, level):
            for year in sorted(shares):
                if shares[year] <= level:
                    return year
            return None

        if all(m == strict(s, lv) for m, (_, s, lv) in zip(got, _QUESTIONS)):
            note = _note(w["equal"], _LOSS_UI)
        elif all(m == below(s, lv) for m, (_, s, lv) in zip(got, _QUESTIONS)):
            note = _note(w["below"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, first_year):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["first_year"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])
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
    """A value of the lesson's, written in the check's messages by its name, such as C.SIZES["250+"]; the learner's
    function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_COMPANIES = Named(COMPANIES, "C.COMPANIES")
_SIZES = Named(SIZES, "C.SIZES")
_SIZE = {size: Named(shares, f'C.SIZES["{size}"]') for size, shares in SIZES.items()}
_ODD = {2021: 13.1, 2023: 14.0, 2025: 33.0}         # every other year of COMPANIES
_ENDS = {2021: 13.1, 2025: 33.0}                    # only the first and the last year of COMPANIES
_DIP = {2022: 15.8, 2023: 14.0}                     # the one year in which the share went down
_MIXED = {"large": {2025: 66}, "small": {2025: 14}, "medium": {2025: 45}}   # sizes not from small to large
_TWO = {"10-49": {2024: 19}, "50-249": {2024: 31}}
_ONE = {"2-9": {2023: 7}}
_UNSORTED = {2025: 33.0, 2021: 13.1, 2024: 22.7}    # years not from early to late


# exercise 1: per_year, the average growth in percentage points per year
def _py(fill: str) -> str:
    return f"def per_year(shares):\n    first = min(shares)\n    last = max(shares)\n    return {fill}\n"


_PY_START = _py("...")
_PY = _py("(shares[last] - shares[first]) / (last - first)")
_PY_RETURN = "    return (shares[last] - shares[first]) / (last - first)\n"
_PY_STEPS = _py("(shares[last] - shares[first]) / (len(shares) - 1)")
_PY_TOTAL = _py("shares[last] - shares[first]")
_PY_BRACKETS = _py("shares[last] - shares[first] / (last - first)")
_PY_SWAPPED = _py("(shares[first] - shares[last]) / (last - first)")
_PY_UPSIDE = _py("(last - first) / (shares[last] - shares[first])")
_PY_RELATIVE = _py("(shares[last] - shares[first]) / shares[first]")
_PY_POSITIONS = _py("(shares[-1] - shares[0]) / (last - first)")
_PY_QUOTED = _py('(shares["last"] - shares["first"]) / (last - first)')

# exercise 2: gap, the largest share of a year minus the smallest
def _gp(fill: str) -> str:
    return ("def gap(sizes, year):\n    shares = []\n    for size in sizes:\n        shares.append(sizes[size][year])\n"
            f"    return {fill}\n")


_GP_START = _gp("...")
_GP = _gp("max(shares) - min(shares)")
_GP_RETURN = "    return max(shares) - min(shares)\n"
_GP_ENDS = _gp("shares[-1] - shares[0]")
_GP_LARGEST = _gp("max(shares)")
_GP_FLIP = _gp("min(shares) - max(shares)")
_GP_AVERAGE = _gp("sum(shares) / len(shares)")
_GP_SPREAD = _gp("max(shares) - shares[0]")
_GP_NAMES = _gp("max(sizes) - min(sizes)")

# exercise 3: first_year, the first year in which a share reached a level
def _fy(fill: str) -> str:
    return (f"def first_year(shares, level):\n    for year in sorted(shares):\n        if {fill}:\n"
            "            return year\n    return None\n")


_FY_START = _fy("...")
_FY = _fy("shares[year] >= level")
_FY_STRICT = _fy("shares[year] > level")
_FY_BELOW = _fy("shares[year] <= level")
_FY_YEAR = _fy("year >= level")
_FY_EQUAL = _fy("shares[year] == level")
_FY_DICT = _fy("shares >= level")
_FY_LEVEL = _fy("shares[level] >= level")

# In the visible cases of per_year, every year between the first and the last is in the dict, so that dividing by
# len(shares) - 1 gives the same; the hidden cases miss years. The visible cases of gap use C.SIZES, whose sizes run
# from small to large, so that the last share minus the first gives the same; one hidden case has its sizes in
# another order. In the visible cases of first_year, no share equals the level, so that > gives the same as >=; two
# hidden cases have a share exactly at the level.


def _positions(e: BaseException) -> bool:
    """A KeyError from a position, such as shares[-1], in a dict whose keys are years."""
    return isinstance(e, KeyError) and str(e) in ("-1", "0", "1")


def _quoted_key(e: BaseException) -> bool:
    """A KeyError from the text "first" or "last" instead of the year in first or last."""
    return isinstance(e, KeyError) and str(e).strip("'\"") in ("first", "last")


def _names(e: BaseException) -> bool:
    """A TypeError from subtracting two names of sizes, such as "50-249", from each other."""
    return isinstance(e, TypeError) and "'str'" in str(e) and "-" in str(e)


def _dict_compare(e: BaseException) -> bool:
    """A TypeError from comparing the whole dict with a number."""
    return isinstance(e, TypeError) and "'dict'" in str(e)


def _level_key(e: BaseException) -> bool:
    """A KeyError from using the level as a year."""
    return isinstance(e, KeyError)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "per_year": FunctionBox(
        name="per_year",
        function="per_year",
        start=_PY_START,
        solution=_PY,
        visible=[(_COMPANIES,), (_SIZE["250+"],)],
        hidden=[(_SIZE["2-9"],), (_SIZE["50-249"],), (_ODD,), (_DIP,), (_ENDS,)],
        show=_shown,
        first=[_DOTS],
        picture=per_year_picture,
        mistakes=[
            Mistake("positions", error=_positions,
                    en="With `{call}`, your function stops with a `KeyError`: a dict has no positions, so "
                       "`shares[-1]` looks for the key -1, and the keys are years. Which years did `min` and `max` "
                       "give you?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: een dict heeft geen posities, dus "
                       "`shares[-1]` zoekt de key -1, en de keys zijn jaren. Welke jaren gaven `min` en `max` "
                       "je?"),
            Mistake("quoted", error=_quoted_key,
                    en="With `{call}`, your function stops with a `KeyError`: with quotes, `\"last\"` is the piece of "
                       "text last, and the dict has years as keys. How do you use the year in the name `last`?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: met aanhalingstekens is `\"last\"` het stuk "
                       "tekst last, en de dict heeft jaren als keys. Hoe gebruik je het jaar in de naam `last`?"),
            Mistake("total", wrong=_PY_TOTAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the whole growth, "
                       "from the first year to the last. Over how many years did the share grow?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de hele groei, van het "
                       "eerste tot het laatste jaar. Over hoeveel jaren groeide het aandeel?"),
            Mistake("brackets", wrong=_PY_BRACKETS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: Python divides before it subtracts, so "
                       "your function divides only the first share by the number of years. How do you make it "
                       "subtract first?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: Python deelt voordat het aftrekt, dus je "
                       "functie deelt alleen het eerste aandeel door het aantal jaren. Hoe laat je Python eerst "
                       "aftrekken?"),
            Mistake("swapped", wrong=_PY_SWAPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function subtracts the other way "
                       "round, so growth comes out below zero. Which share comes first in the subtraction?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie trekt andersom af, en dan komt "
                       "groei onder nul uit. Welk aandeel komt eerst in het verschil?"),
            Mistake("upside-down", wrong=_PY_UPSIDE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the years by the "
                       "growth, and not the growth by the years. Which of the two goes on top?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de jaren door de groei, en "
                       "niet de groei door de jaren. Welke van de twee staat boven de deelstreep?"),
            Mistake("relative", wrong=_PY_RELATIVE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the growth by the "
                       "first share, which says how many times the share grew. The check asks for points per year: "
                       "what do you divide by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de groei door het eerste "
                       "aandeel, en dat zegt hoeveel keer het aandeel groeide. De check vraagt om punten per jaar: "
                       "waardoor deel je?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the growth from the first year to the last, divided by the number "
                            "of years between them.",
                      "nl": "Vervang de `...` door de groei van het eerste tot het laatste jaar, gedeeld door het "
                            "aantal jaren ertussen."},
            "arguments": _args_text("shares", {"en": "one dict of years and shares", "nl": "één dict met jaren en "
                                                                                          "aandelen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function subtract the "
                            "share of the first year from the share of the last, and divide by the number of years "
                            "between them?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Trekt je functie het aandeel van het "
                            "eerste jaar af van het aandeel van het laatste, en deelt je functie door het aantal jaren "
                            "ertussen?"},
            "almost": {"en": "Right for the series in which no year is missing. But `{call}` gives `{got}`, and it "
                             "should give `{want}`. Does your function divide by the number of years between the "
                             "first and the last year, and not by the number of shares minus one?",
                       "nl": "Goed voor de reeksen waarin geen jaar ontbreekt. Maar `{call}` geeft `{got}`, en het "
                             "moet `{want}` zijn. Deelt je functie door het aantal jaren tussen het eerste en het "
                             "laatste jaar, en niet door het aantal aandelen min één?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which size of company grows fastest?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke grootte van bedrijf groeit het "
                              "snelst?"},
        },
    ),
    "gap": FunctionBox(
        name="gap",
        function="gap",
        start=_GP_START,
        solution=_GP,
        visible=[(_SIZES, 2025), (_SIZES, 2023)],
        hidden=[(_SIZES, 2024), (_MIXED, 2025), (_TWO, 2024), (_ONE, 2023)],
        show=_shown,
        first=[_DOTS],
        picture=gap_picture,
        mistakes=[
            Mistake("names", error=_names,
                    en="With `{call}`, your function stops with a `TypeError`: `max(sizes)` gives the largest name "
                       "of a size, a piece of text, and Python cannot subtract text. Which list holds the shares?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `max(sizes)` geeft de grootste naam van "
                       "een grootte, een stuk tekst, en Python kan geen tekst aftrekken. Welke lijst bevat de "
                       "aandelen?"),
            Mistake("largest", wrong=_GP_LARGEST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the largest share "
                       "itself. What do you subtract from it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het grootste aandeel zelf. "
                       "Wat trek je ervan af?"),
            Mistake("flip", wrong=_GP_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function subtracts the largest "
                       "share from the smallest, so the gap comes out below zero. Which share comes first?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie trekt het grootste aandeel af "
                       "van het kleinste, en dan komt de kloof onder nul uit. Welk aandeel komt eerst?"),
            Mistake("average", wrong=_GP_AVERAGE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the average share. "
                       "The gap is the distance between the largest and the smallest share: how do you find those "
                       "two?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het gemiddelde aandeel. De "
                       "kloof is de afstand tussen het grootste en het kleinste aandeel: hoe vind je deze twee?"),
            Mistake("spread", wrong=_GP_SPREAD,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function subtracts the share of the "
                       "first size, and that is not always the smallest. Which function gives the smallest?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie trekt het aandeel van de eerste "
                       "grootte af, en dat is niet altijd het kleinste. Welke functie geeft het kleinste?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the largest share in `shares` minus the smallest.",
                      "nl": "Vervang de `...` door het grootste aandeel in `shares` min het kleinste."},
            "arguments": _args_text("sizes, year", {"en": "a dict of sizes and a year",
                                                    "nl": "een dict met groottes en een jaar"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function take the largest "
                            "share in `shares` and subtract the smallest?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt je functie het grootste aandeel "
                            "in `shares` en trekt je functie het kleinste ervan af?"},
            "almost": {"en": "Right for `C.SIZES`, where the sizes run from small to large. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Does your function look for the largest and the "
                             "smallest share, in any order?",
                       "nl": "Goed voor `C.SIZES`, waarin de groottes van klein naar groot lopen. Maar `{call}` geeft "
                             "`{got}`, en het moet `{want}` zijn. Zoekt je functie het grootste en het kleinste "
                             "aandeel, in elke volgorde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: does the gap shrink or grow?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wordt de kloof kleiner of groter?"},
        },
    ),
    "first_year": FunctionBox(
        name="first_year",
        function="first_year",
        start=_FY_START,
        solution=_FY,
        visible=[(_COMPANIES, 20), (_SIZE["50-249"], 40)],
        hidden=[(_COMPANIES, 50), (_SIZE["10-49"], 19), (_COMPANIES, 15), (_SIZE["2-9"], 7), (_UNSORTED, 20),
                (_COMPANIES, 10)],
        show=_shown,
        first=[_DOTS],
        picture=first_year_picture,
        mistakes=[
            Mistake("dict", error=_dict_compare,
                    en="With `{call}`, your function stops with a `TypeError`: it compares the whole dict `shares` "
                       "with a number. How do you take the share of one year out of the dict?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie vergelijkt de hele dict "
                       "`shares` met een getal. Hoe haal je het aandeel van één jaar uit de dict?"),
            Mistake("level-key", error=_level_key,
                    en="With `{call}`, your function stops with a `KeyError`: it uses the level as a year. Which name "
                       "holds the year of this round of the loop?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: je functie gebruikt het niveau als jaar. "
                       "Welke naam bevat het jaar van deze ronde van de for-loop?"),
            Mistake("below", wrong=_FY_BELOW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the first year in "
                       "which the share is still at most the level. Which way round does the comparison go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het eerste jaar waarin het "
                       "aandeel nog hoogstens het niveau is. Welke kant op gaat de vergelijking?"),
            Mistake("year", wrong=_FY_YEAR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares the year itself "
                       "with the level, and every year is larger than a percentage. What do you compare instead?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt het jaar zelf met het "
                       "niveau, en elk jaar is groter dan een percentage. Wat vergelijk je in plaats daarvan?"),
            Mistake("equal", wrong=_FY_EQUAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function looks for a share exactly "
                       "at the level. A share above the level also counts: which comparison takes both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zoekt een aandeel van precies "
                       "het niveau. Een aandeel boven het niveau telt ook: welke vergelijking neemt allebei mee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the share of `year` is at least "
                            "`level`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als het aandeel van `year` minstens "
                            "`level` is."},
            "arguments": _args_text("shares, level", {"en": "a dict of years and shares, and a level",
                                                      "nl": "een dict met jaren en aandelen, en een niveau"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when the "
                            "share of `year` is at least `level`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als het aandeel "
                            "van `year` minstens `level` is?"},
            "almost": {"en": "Right when no share equals the level. But `{call}` gives `{got}`, and it should give "
                             "`{want}`: in that case one share is exactly at the level. Does a share that equals the "
                             "level count?",
                       "nl": "Goed als geen aandeel gelijk is aan het niveau. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn: in dat geval is één aandeel precies het niveau. Telt een aandeel dat "
                             "gelijk is aan het niveau mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which year did the companies with 10 or "
                              "more employees pass 30%?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welk jaar kwamen de bedrijven met 10 "
                              "of meer werknemers boven 30%?"},
        },
    ),
}

REQUIRED = ["per_year", "gap", "first_year", "basis"]

CASES = [
    ("per_year", _PY_START, "empty", None),
    ("per_year", "", "empty", None),
    ("per_year", _PY, "correct", None),
    ("per_year", _py("(shares[max(shares)] - shares[min(shares)]) / (max(shares) - min(shares))"), "correct", None),
    ("per_year", _py("(shares[last] - shares[first]) / (last - first) + 0"), "correct", None),
    ("per_year", _PY_STEPS, "almost", None),
    ("per_year", _PY_TOTAL, "wrong", "total"),
    ("per_year", _PY_BRACKETS, "wrong", "brackets"),
    ("per_year", _PY_SWAPPED, "wrong", "swapped"),
    ("per_year", _PY_UPSIDE, "wrong", "upside-down"),
    ("per_year", _PY_RELATIVE, "wrong", "relative"),
    ("per_year", _py("(shares[last] + shares[first]) / (last - first)"), "wrong", None),
    ("per_year", _PY_POSITIONS, "error", "positions"),
    ("per_year", _PY_QUOTED, "error", "quoted"),
    ("per_year", _py("(shares[last] - shares[first] / (last - first)"), "error", None),
    ("per_year", _PY.replace("def per_year(shares):", "def per_year(shares, year):"), "error", "arguments"),
    ("per_year", _PY.replace(_PY_RETURN, "    if last == 0:\n    " + _PY_RETURN), "wrong", "unreached"),
    ("per_year", _PY.replace("return ", "answer = "), "wrong", "no-return"),
    ("per_year", _PY.replace(_PY_RETURN, "    print((shares[last] - shares[first]) / (last - first))\n"), "wrong",
     "prints"),
    ("per_year", _PY + "    more = ...\n", "wrong", "dots-left"),
    ("per_year", "x = 1\n", "wrong", "no-function"),
    ("gap", _GP_START, "empty", None),
    ("gap", "", "empty", None),
    ("gap", _GP, "correct", None),
    ("gap", _gp("max(shares) + (-min(shares))"), "correct", None),
    ("gap", _gp("sorted(shares)[-1] - sorted(shares)[0]"), "correct", None),
    ("gap", _GP_ENDS, "almost", None),
    ("gap", _GP_LARGEST, "wrong", "largest"),
    ("gap", _GP_FLIP, "wrong", "flip"),
    ("gap", _GP_AVERAGE, "wrong", "average"),
    ("gap", _GP_SPREAD, "wrong", "spread"),
    ("gap", _gp("max(shares) - min(shares) + 1"), "wrong", None),
    ("gap", _GP_NAMES, "error", "names"),
    ("gap", _gp("max(shares) - min(shares"), "error", None),
    ("gap", _GP.replace("def gap(sizes, year):", "def gap(sizes):"), "error", "arguments"),
    ("gap", _GP.replace(_GP_RETURN, "    if year == 0:\n    " + _GP_RETURN), "wrong", "unreached"),
    ("gap", _GP.replace("return ", "answer = "), "wrong", "no-return"),
    ("gap", _GP.replace(_GP_RETURN, "    print(max(shares) - min(shares))\n"), "wrong", "prints"),
    ("gap", _GP + "    more = ...\n", "wrong", "dots-left"),
    ("gap", "x = 1\n", "wrong", "no-function"),
    ("first_year", _FY_START, "empty", None),
    ("first_year", "", "empty", None),
    ("first_year", _FY, "correct", None),
    ("first_year", _fy("not shares[year] < level"), "correct", None),
    ("first_year", _fy("level <= shares[year]"), "correct", None),
    ("first_year", _FY_STRICT, "almost", None),
    ("first_year", _FY_BELOW, "wrong", "below"),
    ("first_year", _fy("shares[year] < level"), "wrong", None),
    ("first_year", _FY_YEAR, "wrong", "year"),
    ("first_year", _FY_EQUAL, "wrong", "equal"),
    ("first_year", _fy("shares[year] >= level / 2"), "wrong", None),
    ("first_year", _FY_DICT, "error", "dict"),
    ("first_year", _FY_LEVEL, "error", "level-key"),
    ("first_year", _fy("shares[year] >= level)"), "error", None),
    ("first_year", _FY.replace("def first_year(shares, level):", "def first_year(shares):"), "error", "arguments"),
    ("first_year", _FY.replace("    return None\n", "        return None\n"), "wrong", "unreached"),
    ("first_year", _FY.replace("            return year\n", "            answer = year\n").replace(
        "    return None\n", ""), "wrong", "no-return"),
    ("first_year", _FY.replace("            return year\n", "            print(year)\n"), "wrong", "prints"),
    ("first_year", _FY + "    more = ...\n", "wrong", "dots-left"),
    ("first_year", "x = 1\n", "wrong", "no-function"),
]
