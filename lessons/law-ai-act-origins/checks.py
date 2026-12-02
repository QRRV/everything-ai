"""Checks of the lesson law-ai-act-origins: applies gives the parts of the AI Act that apply on a date, postponed gives
the parts whose date a later text moved to a later day, and next_part gives the part that starts to apply soonest after
a date.

Sources, read on 2 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, after the changes of the Digital Omnibus on AI (Regulation (EU) 2026/1744 of 8 July
2026).
- European Commission, "Artificial Intelligence for Europe", COM(2018) 237 final, Brussels, 25.4.2018, read as Council
  document ST 8507 2018 INIT at data.consilium.europa.eu. Page 4: "This Communication sets out a European initiative on
  AI, which aims to:" with three aims, the first "Boost the EU's technological and industrial capacity and AI uptake
  across the economy", the second to prepare for the socio-economic changes AI brings, and the third "Ensure an
  appropriate ethical and legal framework, based on the Union's values". Page 4 also sets up a European AI Alliance
  "for the development of AI ethics guidelines."
- High-Level Expert Group on AI, Ethics Guidelines for Trustworthy AI, read at digital-strategy.ec.europa.eu: "On 8
  April 2019, the High-Level Expert Group on AI presented Ethics Guidelines for Trustworthy Artificial Intelligence."
  Trustworthy AI should be "(1) lawful - respecting all applicable laws and regulations", "(2) ethical - respecting
  ethical principles and values" and robust; "The Guidelines put forward a set of 7 key requirements that AI systems
  should meet in order to be deemed trustworthy." The seven: human agency and oversight; technical robustness and
  safety; privacy and data governance; transparency; diversity, non-discrimination and fairness; societal and
  environmental well-being; accountability. A first draft came out in December 2018 and drew more than 500 comments.
- European Commission, White Paper on Artificial Intelligence: A European approach to excellence and trust, COM(2020)
  65 final, 19 February 2020 (the date from its page at commission.europa.eu; the paper itself was not read, so the
  lesson does not quote it).
- European Commission, Proposal for a Regulation laying down harmonised rules on artificial intelligence (Artificial
  Intelligence Act), COM(2021) 206 final, Brussels, 21.4.2021, read as Council document ST 8115 2021 INIT. Page 2: "This
  proposal aims to implement the second objective for the development of an ecosystem of trust by proposing a legal
  framework for trustworthy AI." Page 7: "The legal basis for the proposal is in the first place Article 114 of the
  Treaty on the Functioning of the European Union (TFEU)", and for some specific rules "it is appropriate to base this
  regulation, in as far as those specific rules are concerned, on Article 16 of the TFEU." Page 8: "it follows a
  risk-based approach and imposes regulatory burdens only when an AI system is likely to pose high risks".
- Regulation (EU) 2024/1689 of 13 June 2024, OJ L, 2024/1689, 12.7.2024 (the date as springlex.eu and Kennedys show
  it: "Published in the Official Journal of the European Union on 12 July 2024"). Article 113, read at the AI Act
  Service Desk of the European Commission as consolidated on 27 July 2026: "This Regulation shall enter into force on
  the twentieth day following that of its publication in the Official Journal of the European Union." and "It shall
  apply from 2 August 2026." Chapters I and II apply from 2 February 2025; Chapter III Section 4, Chapter V, Chapter
  VII, Chapter XII and Article 78 from 2 August 2025, except Article 101; as amended, the rules for high-risk systems
  apply from "2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III;
  and" from "2 August 2028 as regards AI systems classified as high-risk pursuant to Article 6(1) and Annex I;", and a
  new point (d) reads "Articles 102 to 110 shall apply from 27 July 2026." Before the amendment, the general date
  covered the systems of Annex III, and Kennedys writes of the text of 2024: "with Article 6(1) and the corresponding
  obligations applying later, from 2 August 2027." The lesson says this in its own words.
- European Parliamentary Research Service, "Digital Omnibus on AI", briefing PE 782.651, June 2026: "On 19 November
  2025, the European Commission published a proposal for a Digital Omnibus on AI" (COM(2025) 836 final); the AI Act is
  "(in force since 1 August 2024)"; the Commission proposed "to amend the date of application of high-risk AI rules
  (initially 2 August 2026)"; Parliament's plenary approved the agreement on 16 June 2026; the final dates are "2
  December 2027 for stand-alone high-risk AI systems, and 2 August 2028 for high-risk AI systems embedded in products."
- Future of Privacy Forum, EU AI Act Timeline (July 2026): "Application postponed from 2 August 2026 to 2 December
  2027." (Annex III) and "Application postponed from 2 August 2027 to 2 August 2028." (Annex I); "Publication of the AI
  Omnibus in the Official Journal of the European Union on 24 July 2026." and "The Regulation enters into force three
  days after its publication, on 27 July 2026."
- Digital Omnibus on AI, final text PE-CONS 30/1/26 REV 1, "of 8 July 2026", "amending Regulations (EU) 2024/1689, (EU)
  2018/1139 and (EU) 2023/1230", recital (1): "Regulation (EU) 2024/1689 entered into force on 1 August 2024."
The dates of the parts are the dates of these texts; the grouping into six parts and their short names are the
course's. Everything that comes from the learner's code and goes into a picture is shown as fixed labels, dates the
course formats, or passed through html.escape.
"""
import ast
import copy
import datetime
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-ai-act-origins"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def applies(parts, date):
    found = []
    for name in parts:
        if parts[name] <= date:
            found.append(name)
    return found


def postponed(before, after):
    moved = []
    for name in before:
        if after[name] > before[name]:
            moved.append(name)
    return moved


def next_part(parts, date):
    best = None
    soonest = 99999999
    for name in parts:
        if parts[name] > date and parts[name] < soonest:
            best = name
            soonest = parts[name]
    return best


# The day from which each part applies, as a whole number: year, month and day one after another. PARTS_2024 is the
# text as published on 12 July 2024, PARTS the text as amended by the Digital Omnibus on AI, as it read on 27 July 2026.
PARTS_2024 = {"prohibited practices": 20250202, "general-purpose AI": 20250802, "changes to other laws": 20260802,
              "transparency": 20260802, "high-risk, Annex III": 20260802, "high-risk, Annex I": 20270802}
PARTS = {"prohibited practices": 20250202, "general-purpose AI": 20250802, "changes to other laws": 20260727,
         "transparency": 20260802, "high-risk, Annex III": 20271202, "high-risk, Annex I": 20280802}
PROPOSED = 20210421   # the proposal of the Commission
IN_FORCE = 20240801   # the AI Act entered into force
# the days the picture of applies looks at: the day it entered into force, and each day on which a part starts
CHECKPOINTS = [20240801, 20250202, 20250802, 20260727, 20260802, 20271202, 20280802]
# the days the picture of next_part looks at
SAMPLES = [20240801, 20250301, 20250802, 20260730, 20270101, 20280101, 20290101]


def _day(date: int) -> datetime.date:
    """The whole number 20260802 as the date 2 August 2026."""
    return datetime.date(date // 10000, date // 100 % 100, date % 100)


def months_between(old: int, new: int) -> int:
    """Whole months from old to new, for days of the month that are the same."""
    return (new // 10000 - old // 10000) * 12 + (new // 100 % 100 - old // 100 % 100)


def days_between(old: int, new: int) -> int:
    return (_day(new) - _day(old)).days


def numbers() -> dict:
    """The numbers the lesson's text names."""
    return {
        "at": {d: applies(PARTS, d) for d in CHECKPOINTS},
        "postponed": postponed(PARTS_2024, PARTS),
        "changed": [name for name in PARTS_2024 if PARTS[name] != PARTS_2024[name]],
        "next": [next_part(PARTS, d) for d in SAMPLES],
        "months": {name: months_between(PARTS_2024[name], PARTS[name]) for name in postponed(PARTS_2024, PARTS)},
        "earlier": days_between(PARTS["changes to other laws"], PARTS_2024["changes to other laws"]),
        "waited": days_between(PROPOSED, max(PARTS.values())),
        "in_force_days": days_between(20240712, IN_FORCE),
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

MONTHS = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
          "nl": ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]}

# the short names of the parts in each language
PART_NAMES = {
    "en": {"prohibited practices": "prohibited practices", "general-purpose AI": "general-purpose AI",
           "changes to other laws": "changes to other laws", "transparency": "transparency",
           "high-risk, Annex III": "high-risk, Annex III", "high-risk, Annex I": "high-risk, Annex I"},
    "nl": {"prohibited practices": "verboden praktijken", "general-purpose AI": "AI voor algemene doeleinden",
           "changes to other laws": "wijzigingen van andere wetten", "transparency": "transparantie",
           "high-risk, Annex III": "hoog risico, bijlage III", "high-risk, Annex I": "hoog risico, bijlage I"},
}


def shown_day(date: int, lang: str) -> str:
    """The whole number 20260802 as "2 Aug 2026", or "2 aug 2026" in Dutch."""
    return f"{date % 100} {MONTHS[_lang(lang)][date // 100 % 100 - 1]} {date // 10000}"


IDEA_TEXT = {
    "en": {
        "title": "From a strategy to a law that applies in steps",
        "caption": "the dates of the texts, and the days on which parts of the AI Act start to apply",
        "made": "how the law was made",
        "starts": "a part starts to apply",
        "events": [(20180425, "made", "strategy Artificial Intelligence for Europe"),
                   (20190408, "made", "ethics guidelines of the expert group"),
                   (20200219, "made", "White Paper on AI"),
                   (20210421, "made", "proposal of the Commission"),
                   (20240712, "made", "published in the Official Journal"),
                   (20240801, "made", "in force"),
                   (20250202, "starts", "prohibited practices"),
                   (20250802, "starts", "general-purpose AI"),
                   (20251119, "made", "Digital Omnibus proposed"),
                   (20260727, "made", "Digital Omnibus in force"),
                   (20260802, "starts", "most of the Act, such as transparency"),
                   (20271202, "starts", "high-risk systems of Annex III"),
                   (20280802, "starts", "high-risk systems in products, Annex I")],
        "alt": "A timeline from top to bottom. The strategy Artificial Intelligence for Europe of 25 April 2018, the "
               "ethics guidelines of 8 April 2019, the White Paper of 19 February 2020 and the proposal of 21 April "
               "2021; published on 12 July 2024 and in force on 1 August 2024. Then the parts start to apply: "
               "prohibited practices on 2 February 2025 and general-purpose AI on 2 August 2025. The Digital Omnibus "
               "was proposed on 19 November 2025 and came into force on 27 July 2026. Most of the Act applies from 2 "
               "August 2026, the high-risk systems of Annex III from 2 December 2027, and those in products from 2 "
               "August 2028.",
    },
    "nl": {
        "title": "Van een strategie naar een wet die in stappen gaat gelden",
        "caption": "de datums van de teksten, en de dagen waarop delen van de AI Act gaan gelden",
        "made": "hoe de wet tot stand kwam",
        "starts": "een deel gaat gelden",
        "events": [(20180425, "made", "strategie Artificial Intelligence for Europe"),
                   (20190408, "made", "ethische richtlijnen van de expertgroep"),
                   (20200219, "made", "witboek over AI"),
                   (20210421, "made", "voorstel van de Commissie"),
                   (20240712, "made", "gepubliceerd in het Publicatieblad"),
                   (20240801, "made", "in werking"),
                   (20250202, "starts", "verboden praktijken"),
                   (20250802, "starts", "AI voor algemene doeleinden"),
                   (20251119, "made", "Digital Omnibus voorgesteld"),
                   (20260727, "made", "Digital Omnibus in werking"),
                   (20260802, "starts", "het grootste deel, zoals transparantie"),
                   (20271202, "starts", "systemen met hoog risico uit bijlage III"),
                   (20280802, "starts", "systemen met hoog risico in producten, bijlage I")],
        "alt": "Een tijdlijn van boven naar beneden. De strategie Artificial Intelligence for Europe van 25 april 2018, "
               "de ethische richtlijnen van 8 april 2019, het witboek van 19 februari 2020 en het voorstel van 21 "
               "april 2021; gepubliceerd op 12 juli 2024 en in werking op 1 augustus 2024. Daarna gaan de delen "
               "gelden: verboden praktijken op 2 februari 2025 en AI voor algemene doeleinden op 2 augustus 2025. De "
               "Digital Omnibus werd voorgesteld op 19 november 2025 en trad in werking op 27 juli 2026. Het grootste "
               "deel geldt vanaf 2 augustus 2026, de systemen met hoog risico uit bijlage III vanaf 2 december 2027, "
               "en de systemen in producten vanaf 2 augustus 2028.",
    },
}

_IX, _IY0, _IROW = 84.0, 40.0, 12.5   # the x of the line, the y of the first event, the space per event


def idea_picture(lang: str) -> str:
    """The dates of the AI Act from top to bottom: a filled dot for how the law was made, a ring for a part that starts
    to apply. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    events = w["events"]
    last = _IY0 + _IROW * (len(events) - 1)
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2),
             _line(_IX, _IY0, _IX, last, ink3, 0.8)]
    for k, (date, kind, label) in enumerate(events):
        y = _IY0 + _IROW * k
        dot = (f'<circle cx="{_IX:.1f}" cy="{y:.1f}" r="2.6" style="fill:{ink}"/>' if kind == "made" else
               f'<circle cx="{_IX:.1f}" cy="{y:.1f}" r="2.6" style="fill:var(--ea-page);stroke:{ink};stroke-width:1"/>')
        parts += [_t(_IX - 8, y + 2, shown_day(date, lang), 5.8, 500, ink2, "end", _MONO), dot,
                  _t(_IX + 8, y + 2, label, 5.8, 600 if kind == "starts" else 500, ink)]
    y = last + 16
    parts += [f'<circle cx="12.0" cy="{y:.1f}" r="2.6" style="fill:{ink}"/>', _t(18, y + 2, w["made"], 5.6, 500, ink2),
              f'<circle cx="140.0" cy="{y:.1f}" r="2.6" style="fill:var(--ea-page);stroke:{ink};stroke-width:1"/>',
              _t(146, y + 2, w["starts"], 5.6, 500, ink2)]
    return _svg(y + 8, w["alt"], parts)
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
        "applies": {
            "title": "Your applies() on seven days",
            "intro": "Which parts of the AI Act apply by your `applies`, on the day it entered into force and on each "
                     "day on which a part starts to apply. A filled box is a part your function gives; under each day "
                     "is how many parts it gives.",
            "none": "Your `applies` does not give a list of parts for each day yet, so there is nothing to draw.",
            "right": "Right: on 1 August 2024, the day the AI Act entered into force, not one part applied yet. The "
                     "prohibited practices followed on 2 February 2025 and the rules for general-purpose AI on 2 "
                     "August 2025; only on 2 August 2028 does every part apply. Why would a law give firms years "
                     "before its rules apply?",
            "same_day": "Your `applies` leaves out each part on the very day it starts: on 2 February 2025, it gives "
                        "no prohibited practices, although they apply from that day. Does a rule apply on the day it "
                        "starts?",
            "off": "Some of your boxes differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course puts one. Does your `applies` give a part when its date is not later than the "
                   "day you ask about?",
            "elsewhere": "Right for the seven days, but not on the other cases of the check. What does the check say?",
        },
        "postponed": {
            "title": "Your postponed() for the Digital Omnibus",
            "intro": "Each part of the AI Act with its date in the text of 2024 (a ring) and now, after the Digital "
                     "Omnibus on AI (a dot). A frame around a name marks a part your `postponed` gives.",
            "none": "Your `postponed` does not give a list of parts yet, so there is nothing to draw.",
            "right": "Right: the Digital Omnibus moved the high-risk rules of Annex III 16 months later and those of "
                     "Annex I 12 months later. The changes to other laws moved too, but six days earlier, so they are "
                     "not postponed. Who gains from the extra months, and who waits longer for protection?",
            "changed": "Your `postponed` also gives the changes to other laws, which moved six days earlier, to 27 "
                       "July 2026. Is a part postponed when its date comes sooner?",
            "off": "Some of your frames differ from the course's: drawn in the color of a mistake, with a dashed frame "
                   "where the course puts one. Does your `postponed` give a part only when its new date is later than "
                   "its old one?",
            "elsewhere": "Right for the AI Act, but not on the other cases of the check. What does the check say?",
        },
        "next_part": {
            "title": "Your next_part() on seven days",
            "intro": "For each of seven days, the part of the AI Act that starts to apply soonest after it, by your "
                     "`next_part`: an arrow from the day to the date of that part. A dash means no part is left.",
            "none": "Your `next_part` does not give a part or `None` for each day yet, so there is nothing to draw.",
            "right": "Right: on 1 August 2024, the first part to come was the prohibited practices; on 2 August 2025, "
                     "the day the rules for general-purpose AI started, the next were the changes to other laws, on "
                     "27 July 2026. From 2 August 2028 on, every part applies, so your function gives `None`. How "
                     "much time does a firm have, on each day, before the next part applies?",
            "same_day": "Your `next_part` gives a part that starts on the very day you ask about: on 2 August 2025, "
                        "it gives general-purpose AI, which applies from that day. Which part comes after that day?",
            "off": "Some of your arrows differ from the course's: drawn in the color of a mistake, with a dashed ring "
                   "at the date of the course's part. Does your `next_part` keep the part with the earliest date "
                   "after the day?",
            "elsewhere": "Right for the seven days, but not on the other cases of the check. What does the check say?",
        },
        "yours": {"applies": "your applies()", "postponed": "your postponed()", "next_part": "your next_part()"},
        "given": "parts given",
        "old": "text of 2024",
        "new": "now",
        "later": "+{n} months",
        "earlier": "{n} days earlier",
        "left": "none left",
        "alt_applies": "your applies gives, on the seven days: {rows} parts",
        "alt_postponed": "your postponed gives: {rows}",
        "alt_next_part": "your next_part gives, on the seven days: {rows}",
    },
    "nl": {
        "applies": {
            "title": "Je applies() op zeven dagen",
            "intro": "Welke delen van de AI Act gelden volgens je `applies`, op de dag dat de wet in werking trad en "
                     "op elke dag waarop een deel gaat gelden. Een gevuld vak is een deel dat je functie geeft; onder "
                     "elke dag staat hoeveel delen je functie geeft.",
            "none": "Je `applies` geeft nog geen lijst met delen voor elke dag, dus er is niets te tekenen.",
            "right": "Goed: op 1 augustus 2024, de dag dat de AI Act in werking trad, gold nog geen enkel deel. De "
                     "verboden praktijken volgden op 2 februari 2025 en de regels voor AI voor algemene doeleinden op "
                     "2 augustus 2025; pas op 2 augustus 2028 geldt elk deel. Waarom zou een wet bedrijven jaren "
                     "geven voordat de regels gelden?",
            "same_day": "Je `applies` laat elk deel weg op de dag dat het deel gaat gelden: op 2 februari 2025 geeft "
                        "je functie geen verboden praktijken, terwijl deze regels vanaf deze dag gelden. Geldt een "
                        "regel op de dag dat de regel ingaat?",
            "off": "Sommige vakken wijken af van de course: getekend in de kleur van een fout, met een gestreept vak "
                   "waar de course een vak zet. Geeft je `applies` een deel als de datum van het deel niet later is "
                   "dan de dag waar je naar vraagt?",
            "elsewhere": "Goed voor de zeven dagen, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "postponed": {
            "title": "Je postponed() voor de Digital Omnibus",
            "intro": "Elk deel van de AI Act met de datum in de tekst van 2024 (een ring) en nu, na de Digital Omnibus "
                     "over AI (een stip). Een kader om een naam betekent dat je `postponed` het deel geeft.",
            "none": "Je `postponed` geeft nog geen lijst met delen, dus er is niets te tekenen.",
            "right": "Goed: de Digital Omnibus schoof de regels voor hoog risico uit bijlage III 16 maanden op, en de "
                     "regels uit bijlage I 12 maanden. Ook de wijzigingen van andere wetten schoven op, maar zes dagen "
                     "naar voren, dus zijn deze wijzigingen niet uitgesteld. Wie wint er bij de extra maanden, en wie "
                     "wacht langer op bescherming?",
            "changed": "Je `postponed` geeft ook de wijzigingen van andere wetten, en deze wijzigingen schoven zes "
                       "dagen naar voren, naar 27 juli 2026. Is een deel uitgesteld als de datum eerder komt?",
            "off": "Sommige kaders wijken af van de course: getekend in de kleur van een fout, met een gestreept kader "
                   "waar de course een kader zet. Geeft je `postponed` een deel alleen als de nieuwe datum later is "
                   "dan de oude?",
            "elsewhere": "Goed voor de AI Act, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "next_part": {
            "title": "Je next_part() op zeven dagen",
            "intro": "Voor elk van zeven dagen het deel van de AI Act dat het eerst gaat gelden na deze dag, volgens je "
                     "`next_part`: een pijl van de dag naar de datum van dat deel. Een streepje betekent dat er geen "
                     "deel meer over is.",
            "none": "Je `next_part` geeft nog geen deel of `None` voor elke dag, dus er is niets te tekenen.",
            "right": "Goed: op 1 augustus 2024 kwamen eerst de verboden praktijken; op 2 augustus 2025, de dag dat de "
                     "regels voor AI voor algemene doeleinden ingingen, kwamen daarna de wijzigingen van andere "
                     "wetten, op 27 juli 2026. Vanaf 2 augustus 2028 geldt elk deel, dus geeft je functie `None`. "
                     "Hoeveel tijd heeft een bedrijf op elke dag nog voordat het volgende deel gaat gelden?",
            "same_day": "Je `next_part` geeft een deel dat ingaat op precies de dag waar je naar vraagt: op 2 "
                        "augustus 2025 geeft je functie AI voor algemene doeleinden, en dat deel geldt al vanaf deze "
                        "dag. Welk deel komt na deze dag?",
            "off": "Sommige pijlen wijken af van de course: getekend in de kleur van een fout, met een gestreepte ring "
                   "bij de datum van het deel van de course. Houdt je `next_part` het deel met de vroegste datum na "
                   "de dag?",
            "elsewhere": "Goed voor de zeven dagen, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "yours": {"applies": "je applies()", "postponed": "je postponed()", "next_part": "je next_part()"},
        "given": "aantal delen",
        "old": "tekst van 2024",
        "new": "nu",
        "later": "+{n} maanden",
        "earlier": "{n} dagen eerder",
        "left": "geen deel meer",
        "alt_applies": "je applies geeft, op de zeven dagen: {rows} delen",
        "alt_postponed": "je postponed geeft: {rows}",
        "alt_next_part": "je next_part geeft, op de zeven dagen: {rows}",
    },
}


_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _like(got, args: list, make) -> bool:
    """True when got is what make gives on each of args."""
    return check.same_value(got, [make(*copy.deepcopy(a)) for a in args])


def _names(v) -> bool:
    """True for a list of names of the course's parts, each at most once."""
    return type(v) is list and all(isinstance(x, str) and x in PARTS for x in v) and len(set(v)) == len(v)


def _year(date: int) -> float:
    """The date as a year with a fraction, for the time axes."""
    d = _day(date)
    start = datetime.date(d.year, 1, 1)
    return d.year + (d - start).days / (datetime.date(d.year + 1, 1, 1) - start).days


def _arrow(x1: float, x2: float, y: float, color: str, width: float = 1.1) -> list:
    """A line from x1 to x2 at height y, with a head at x2."""
    d = 3.2 if x2 > x1 else -3.2
    head = f"{x2 - d:.1f},{y - 2.2:.1f} {x2 - d:.1f},{y + 2.2:.1f} {x2:.1f},{y:.1f}"
    return [_line(x1, y, x2 - d, y, color, width), f'<polygon points="{head}" style="fill:{color}"/>']


_GX0, _GW, _GY0, _GH = 112.0, 30.0, 34.0, 14.0   # the grid of applies(): first column, column width, first row, row


def applies_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["applies"]
    fn = _fn(seen)
    args = [(dict(PARTS), d) for d in CHECKPOINTS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(_names(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [applies(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["applies"], 6.3, 700, loss if off else pred, "end")]
    for j, d in enumerate(CHECKPOINTS):
        x = _GX0 + _GW * j + (_GW - 4) / 2
        parts += [_t(x, 20, shown_day(d, lang)[: -5], 5.2, 600, ink2, "middle"),
                  _t(x, 27, str(d // 10000), 5.2, 500, ink3, "middle")]
    names = list(PARTS)
    for i, name in enumerate(names):
        y = _GY0 + _GH * i
        parts.append(_t(8, y + 7.5, PART_NAMES[lang][name], 5.4, 600, ink))
        for j in range(len(CHECKPOINTS)):
            x = _GX0 + _GW * j
            mine, right_ = name in got[j], name in want[j]
            if mine:
                parts.append(_rect(x, y, _GW - 4, _GH - 4, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                                   pred if right_ else loss, rx=2))
            elif right_:
                parts.append(_rect(x, y, _GW - 4, _GH - 4, "var(--ea-page)", ink, "2 1.5", rx=2))
            else:
                parts.append(_rect(x, y, _GW - 4, _GH - 4, "var(--ea-page)", "var(--ea-line)", rx=2))
    y = _GY0 + _GH * len(names) + 6
    parts.append(_t(8, y, words_["given"], 5.4, 500, ink2))
    for j in range(len(CHECKPOINTS)):
        parts.append(_t(_GX0 + _GW * j + (_GW - 4) / 2, y, str(len(got[j])), 5.8, 700,
                        pred if got[j] == want[j] else loss, "middle", _MONO))

    def same_day(parts_, date):
        return applies(parts_, date - 1)

    note = (_note(w["same_day"], _LOSS_UI) if off and _like(got, args, same_day) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, applies) else _note(w["right"]))
    alt = words_["alt_applies"].format(rows=", ".join(str(len(g)) for g in got))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_PX0, _PX1, _PY0, _PH = 116.0, 314.0, 34.0, 18.0   # the axis of postponed(): 2025 and 2029, first row, row height


def _px(date: int) -> float:
    return _PX0 + (_PX1 - _PX0) * (_year(date) - 2025) / 4


def postponed_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["postponed"]
    fn = _fn(seen)
    args = [(dict(PARTS_2024), dict(PARTS))]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not _names(got[0]):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [postponed(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["postponed"], 6.3, 700, loss if off else pred, "end")]
    names = list(PARTS)
    bottom = _PY0 + _PH * len(names) - 6
    for year in range(2025, 2030):
        x = _px(year * 10000 + 101)
        parts += [_line(x, _PY0 - 8, x, bottom, "var(--ea-line)", 0.5),
                  _t(x, bottom + 8, str(year), 5.2, 500, ink2, "middle")]
    for i, name in enumerate(names):
        y = _PY0 + _PH * i
        mine, right_ = name in got[0], name in want[0]
        if mine:
            parts.append(_rect(4, y - 6.5, 106, 10, "none", pred if right_ else loss, rx=2))
        elif right_:
            parts.append(_rect(4, y - 6.5, 106, 10, "none", ink, "2 1.5", rx=2))
        parts.append(_t(8, y + 1.5, PART_NAMES[lang][name], 5.4, 600, ink))
        old, new = PARTS_2024[name], PARTS[name]
        x_old, x_new = _px(old), _px(new)
        if new != old:
            parts += _arrow(x_old, x_new, y, ink2, 0.9)
            label = (words_["later"].format(n=months_between(old, new)) if new > old else
                     words_["earlier"].format(n=days_between(new, old)))
            parts.append(_t(max(x_old, x_new) + 4 if new > old else min(x_old, x_new) - 4, y + 1.8, label, 4.8,
                            500, ink2, "start" if new > old else "end"))
        parts += [f'<circle cx="{x_old:.1f}" cy="{y:.1f}" r="2.4" style="fill:var(--ea-page);stroke:{ink3};'
                  f'stroke-width:0.9"/>',
                  f'<circle cx="{x_new:.1f}" cy="{y:.1f}" r="2.0" style="fill:{ink}"/>']
    y = bottom + 20
    parts += [f'<circle cx="12.0" cy="{y:.1f}" r="2.4" style="fill:var(--ea-page);stroke:{ink3};stroke-width:0.9"/>',
              _t(18, y + 2, words_["old"], 5.4, 500, ink2),
              f'<circle cx="100.0" cy="{y:.1f}" r="2.0" style="fill:{ink}"/>',
              _t(106, y + 2, words_["new"], 5.4, 500, ink2)]

    def changed(before, after):
        return [name for name in before if after[name] != before[name]]

    note = (_note(w["changed"], _LOSS_UI) if off and _like(got, args, changed) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, postponed) else _note(w["right"]))
    alt = words_["alt_postponed"].format(rows=", ".join(PART_NAMES[lang][n] for n in got[0]) or "[]")
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_NX0, _NX1, _NY0, _NH = 62.0, 226.0, 30.0, 14.0   # the axis of next_part(): mid 2024 to early 2029, rows
_NSTART, _NEND = 2024.5, 2029.1


def _nx(date: int) -> float:
    return _NX0 + (_NX1 - _NX0) * (_year(date) - _NSTART) / (_NEND - _NSTART)


def next_part_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["next_part"]
    fn = _fn(seen)
    args = [(dict(PARTS), d) for d in SAMPLES]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(g is None or (isinstance(g, str) and g in PARTS) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [next_part(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["next_part"], 6.3, 700, loss if off else pred, "end")]
    bottom = _NY0 + _NH * (len(SAMPLES) - 1) + 6
    for year in range(2025, 2030):
        x = _nx(year * 10000 + 101)
        parts += [_line(x, _NY0 - 8, x, bottom, "var(--ea-line)", 0.5),
                  _t(x, _NY0 - 11, str(year), 5.2, 500, ink2, "middle")]
    for k, (d, mine, right_) in enumerate(zip(SAMPLES, got, want)):
        y = _NY0 + _NH * k
        same = mine == right_
        color = pred if same else loss
        parts += [_t(8, y + 2, shown_day(d, lang), 5.4, 500, ink2, font=_MONO),
                  f'<circle cx="{_nx(d):.1f}" cy="{y:.1f}" r="1.8" style="fill:{ink3}"/>']
        if not same and right_ is not None:
            parts.append(f'<circle cx="{_nx(PARTS[right_]):.1f}" cy="{y:.1f}" r="3.4" style="fill:none;stroke:{ink};'
                         f'stroke-width:0.9;stroke-dasharray:2 1.5"/>')
        if mine is None:
            parts.append(_t(234, y + 2, "–", 5.6, 700, color))
        else:
            if abs(_nx(PARTS[mine]) - _nx(d)) > 6:
                parts += _arrow(_nx(d), _nx(PARTS[mine]), y, color)
            parts.append(f'<circle cx="{_nx(PARTS[mine]):.1f}" cy="{y:.1f}" r="2.2" style="fill:{color}"/>')
            parts.append(_t(234, y + 2, PART_NAMES[lang][mine], 5.0, 600, color))
    y = bottom + 4

    def same_day(parts_, date):
        return next_part(parts_, date - 1)

    note = (_note(w["same_day"], _LOSS_UI) if off and _like(got, args, same_day) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, next_part) else _note(w["right"]))
    alt = words_["alt_next_part"].format(rows=", ".join(words_["left"] if g is None else PART_NAMES[lang][g]
                                                        for g in got))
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

# exercise 1: applies, the parts of the AI Act that apply on a day
def _ap(fill: str) -> str:
    return ("def applies(parts, date):\n    found = []\n    for name in parts:\n"
            f"        if {fill}:\n            found.append(name)\n    return found\n")


_AP_START = _ap("...")
_AP = _ap("parts[name] <= date")
_AP_SAME_DAY = _ap("parts[name] < date")
_AP_FLIPPED = _ap("parts[name] > date")
_AP_NAME = _ap("name <= date")
_AP_DICT = _ap("parts <= date")


# exercise 2: postponed, the parts whose day a later text moved to a later day
def _po(fill: str) -> str:
    return ("def postponed(before, after):\n    moved = []\n    for name in before:\n"
            f"        if {fill}:\n            moved.append(name)\n    return moved\n")


_PO_START = _po("...")
_PO = _po("after[name] > before[name]")
_PO_CHANGED = _po("after[name] != before[name]")
_PO_FLIPPED = _po("after[name] < before[name]")
_PO_SAME = _po("after[name] >= before[name]")
_PO_DICT = _po("after > before")


# exercise 3: next_part, the part that starts to apply soonest after a day
def _ne(fill: str) -> str:
    return ("def next_part(parts, date):\n    best = None\n    soonest = 99999999\n    for name in parts:\n"
            f"        if {fill}:\n            best = name\n            soonest = parts[name]\n    return best\n")


_NE_START = _ne("...")
_NE = _ne("parts[name] > date and parts[name] < soonest")
_NE_SAME_DAY = _ne("parts[name] >= date and parts[name] < soonest")
_NE_ANYTIME = _ne("parts[name] < soonest")
_NE_FLIPPED = _ne("parts[name] < date and parts[name] < soonest")
_NE_OR = _ne("parts[name] > date or parts[name] < soonest")
_NE_LAST = _ne("parts[name] > date")

# In the visible cases of applies and next_part, no part starts on the day the check asks about, so that a function
# that leaves out the day itself (applies) or keeps it (next_part) gives the same; the hidden cases have the parts of
# the AI Act on each day on which a part starts.
# In the visible cases of postponed, no day moves earlier, so that a function that gives every part whose day changed
# gives the same; the hidden cases have the Digital Omnibus, which moved the changes to other laws six days earlier.
_TWO = {"bans": 20250202, "high-risk": 20260802}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _text_and_number(e: BaseException) -> bool:
    """A TypeError from comparing a name with a day: `name <= date`."""
    return isinstance(e, TypeError) and "'str'" in str(e) and "'int'" in str(e)


def _whole_dict(e: BaseException) -> bool:
    """A TypeError from comparing a whole dictionary: `parts <= date` or `after > before`."""
    return isinstance(e, TypeError) and "'dict'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

_NAME_TEXT = {"en": "With `{call}`, your function stops with a `TypeError`: `name` is the name of a part, a piece of "
                    "text, and Python cannot compare a piece of text with a number. How do you get the day of the "
                    "part `name`?",
              "nl": "Met `{call}` stopt je functie met een `TypeError`: `name` is de naam van een deel, een stuk "
                    "tekst, en Python kan een stuk tekst niet met een getal vergelijken. Hoe krijg je de dag van het "
                    "deel `name`?"}

EXERCISES = {
    "applies": FunctionBox(
        name="applies",
        function="applies",
        start=_AP_START,
        solution=_AP,
        visible=[(dict(_TWO), 20250601), (dict(_TWO), 20240101),
                 ({"codes": 20250502, "bans": 20250202, "high-risk": 20260802}, 20270101)],
        hidden=[(dict(PARTS), d) for d in CHECKPOINTS] + [(dict(PARTS_2024), 20260802), (dict(_TWO), 20250202),
                                                           ({}, 20250101)],
        first=[_DOTS],
        picture=applies_picture,
        mistakes=[
            Mistake("flipped", wrong=_AP_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the parts that do "
                       "not apply yet, the ones whose day comes after `date`. Which parts have already started on "
                       "`date`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de delen die nog niet "
                       "gelden, de delen met een dag na `date`. Welke delen zijn op `date` al begonnen?"),
            Mistake("name", error=_text_and_number, **_NAME_TEXT),
            Mistake("dict", error=_whole_dict,
                    en="With `{call}`, your function stops with a `TypeError`: `parts` is the whole dictionary, and "
                       "Python cannot compare a dictionary with a number. How do you get the day of one part?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `parts` is de hele dictionary, en Python "
                       "kan een dictionary niet met een getal vergelijken. Hoe krijg je de dag van één deel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a part that applies on `date`: its day is not "
                            "later than `date`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een deel dat op `date` geldt: de dag van het "
                            "deel is niet later dan `date`."},
            "arguments": _args_text("parts, date", {"en": "a dictionary and a number",
                                                    "nl": "een dictionary en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give each part "
                            "whose day, `parts[name]`, is not later than `date`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie elk deel waarvan de "
                            "dag, `parts[name]`, niet later is dan `date`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no part starts on the day the check "
                             "asks about. But `{call}` gives `{got}`, and it should give `{want}`. Does a part apply "
                             "on the day it starts?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen deel begint op de "
                             "dag waar de check naar vraagt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. "
                             "Geldt een deel op de dag dat het deel begint?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many parts applied on the day the AI Act "
                              "entered into force, and from which day does every part apply?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel delen golden er op de dag dat de "
                              "AI Act in werking trad, en vanaf welke dag geldt elk deel?"},
        },
    ),
    "postponed": FunctionBox(
        name="postponed",
        function="postponed",
        start=_PO_START,
        solution=_PO,
        visible=[(dict(_TWO), {"bans": 20250202, "high-risk": 20271202}),
                 ({"bans": 20250202, "codes": 20250502}, {"bans": 20250202, "codes": 20250502}),
                 ({"codes": 20250502, "high-risk": 20260802, "products": 20270802},
                  {"codes": 20250502, "high-risk": 20271202, "products": 20280802})],
        hidden=[(dict(PARTS_2024), dict(PARTS)), (dict(PARTS), dict(PARTS_2024)),
                ({"rules": 20260802}, {"rules": 20260727}), ({}, {})],
        first=[_DOTS],
        picture=postponed_picture,
        mistakes=[
            Mistake("flipped", wrong=_PO_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the parts whose new "
                       "day comes sooner than the old one. Is a part postponed when its day comes sooner or later?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de delen waarvan de nieuwe "
                       "dag eerder komt dan de oude. Is een deel uitgesteld als de dag eerder of later komt?"),
            Mistake("same", wrong=_PO_SAME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function also gives the parts whose "
                       "day stayed the same. Is a part postponed when nothing about its day changed?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft ook de delen waarvan de dag "
                       "gelijk bleef. Is een deel uitgesteld als er aan de dag niets veranderde?"),
            Mistake("dict", error=_whole_dict,
                    en="With `{call}`, your function stops with a `TypeError`: `before` and `after` are whole "
                       "dictionaries, and Python cannot say which of two dictionaries is larger. How do you get the "
                       "old and the new day of one part?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `before` en `after` zijn hele dictionaries, "
                       "en Python kan niet zeggen welke van twee dictionaries groter is. Hoe krijg je de oude en de "
                       "nieuwe dag van één deel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a part that was postponed: its new day is later "
                            "than its old day.",
                      "nl": "Vervang de `...` door de voorwaarde voor een deel dat is uitgesteld: de nieuwe dag is "
                            "later dan de oude dag."},
            "arguments": _args_text("before, after", {"en": "two dictionaries", "nl": "twee dictionaries"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give each part "
                            "whose day in `after` is later than its day in `before`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie elk deel waarvan de "
                            "dag in `after` later is dan de dag in `before`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no day moves earlier. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. Is a part postponed when its day moves "
                             "earlier?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen dag naar voren "
                             "schuift. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Is een deel uitgesteld "
                             "als de dag naar voren schuift?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which parts did the Digital Omnibus postpone, "
                              "and by how many months?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke delen stelde de Digital Omnibus "
                              "uit, en met hoeveel maanden?"},
        },
    ),
    "next_part": FunctionBox(
        name="next_part",
        function="next_part",
        start=_NE_START,
        solution=_NE,
        visible=[(dict(_TWO), 20250601), ({"high-risk": 20260802, "bans": 20250202, "codes": 20250502}, 20240101),
                 (dict(_TWO), 20270101)],
        hidden=[(dict(PARTS), d) for d in sorted(set(SAMPLES + CHECKPOINTS))] + [(dict(_TWO), 20250202),
                                                                               ({}, 20250101)],
        first=[_DOTS],
        picture=next_part_picture,
        mistakes=[
            Mistake("anytime", wrong=_NE_ANYTIME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the part with the "
                       "earliest day of all, even when that day has already passed. Which parts can still come after "
                       "`date`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het deel met de vroegste "
                       "dag van allemaal, ook als deze dag al voorbij is. Welke delen kunnen na `date` nog komen?"),
            Mistake("flipped", wrong=_NE_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only looks at the parts "
                       "whose day comes before `date`, the ones that already apply. Which side of `date` should the "
                       "next part be on?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie kijkt alleen naar de delen met "
                       "een dag voor `date`, de delen die al gelden. Aan welke kant van `date` ligt het volgende "
                       "deel?"),
            Mistake("or", wrong=_NE_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, your function takes every "
                       "part that comes after `date`, even one later than the best so far. Which two things must both "
                       "hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` neemt je functie elk deel dat na "
                       "`date` komt, ook een deel dat later is dan het beste tot nu toe. Welke twee dingen moeten "
                       "allebei gelden?"),
            Mistake("last", wrong=_NE_LAST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the last part after "
                       "`date` in the dictionary, not the one that comes soonest. What does `soonest` hold, and when "
                       "should a part replace `best`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt het laatste deel na `date` "
                       "in de dictionary, niet het deel dat het eerst komt. Wat houdt `soonest` bij, en wanneer moet "
                       "een deel `best` vervangen?"),
            Mistake("name", error=_text_and_number, **_NAME_TEXT),
            Mistake("dict", error=_whole_dict,
                    en="With `{call}`, your function stops with a `TypeError`: `parts` is the whole dictionary, and "
                       "Python cannot compare a dictionary with a number. How do you get the day of one part?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `parts` is de hele dictionary, en Python "
                       "kan een dictionary niet met een getal vergelijken. Hoe krijg je de dag van één deel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a better next part: its day comes after `date`, "
                            "and sooner than `soonest`.",
                      "nl": "Vervang de `...` door de voorwaarde voor een beter volgend deel: de dag van het deel komt "
                            "na `date`, en eerder dan `soonest`."},
            "arguments": _args_text("parts, date", {"en": "a dictionary and a number",
                                                    "nl": "een dictionary en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function take a part only "
                            "when its day comes after `date` and before `soonest`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt je functie een deel alleen als de "
                            "dag van het deel na `date` en voor `soonest` komt?"},
            "almost": {"en": "Right for the cases the check shows first, in which no part starts on the day the check "
                             "asks about. But `{call}` gives `{got}`, and it should give `{want}`. Does a part that "
                             "starts on `date` itself come after `date`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen deel begint op de "
                             "dag waar de check naar vraagt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. "
                             "Komt een deel dat op `date` zelf begint na `date`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which part came next on the day the rules for "
                              "general-purpose AI started, and from which day does it give `None`?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk deel kwam daarna op de dag dat de "
                              "regels voor AI voor algemene doeleinden ingingen, en vanaf welke dag geeft je functie "
                              "`None`?"},
        },
    ),
}

# The lesson is done when these are correct. "basis" is the choice question at the end.
REQUIRED = ["applies", "postponed", "next_part", "basis"]

_AP_RETURN = "    return found\n"
_PO_RETURN = "    return moved\n"
_NE_RETURN = "    return best\n"

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("applies", _AP_START, "empty", None),
    ("applies", "", "empty", None),
    ("applies", _AP, "correct", None),
    ("applies", _ap("date >= parts[name]"), "correct", None),
    ("applies", _ap("not parts[name] > date"), "correct", None),
    ("applies", _AP_SAME_DAY, "almost", None),
    ("applies", _ap("date > parts[name]"), "almost", None),
    ("applies", _AP_FLIPPED, "wrong", "flipped"),
    ("applies", _ap("parts[name] >= date"), "wrong", None),
    ("applies", _AP_NAME, "error", "name"),
    ("applies", _AP_DICT, "error", "dict"),
    ("applies", _ap("parts[name] <="), "error", None),
    ("applies", _AP.replace("def applies(parts, date):", "def applies(parts):"), "error", "arguments"),
    ("applies", _AP.replace(_AP_RETURN, "    if len(found) == -1:\n        return found\n"), "wrong", "unreached"),
    ("applies", _AP.replace(_AP_RETURN, "    result = found\n"), "wrong", "no-return"),
    ("applies", _AP.replace(_AP_RETURN, "    print(found)\n"), "wrong", "prints"),
    ("applies", _AP.replace(_AP_RETURN, "    more = ...\n" + _AP_RETURN), "wrong", "dots-left"),
    ("applies", "x = 1\n", "wrong", "no-function"),
    ("postponed", _PO_START, "empty", None),
    ("postponed", "", "empty", None),
    ("postponed", _PO, "correct", None),
    ("postponed", _po("before[name] < after[name]"), "correct", None),
    ("postponed", _po("after[name] - before[name] > 0"), "correct", None),
    ("postponed", _PO_CHANGED, "almost", None),
    ("postponed", _po("before[name] != after[name]"), "almost", None),
    ("postponed", _PO_FLIPPED, "wrong", "flipped"),
    ("postponed", _PO_SAME, "wrong", "same"),
    ("postponed", _PO_DICT, "error", "dict"),
    ("postponed", _po("after[name] > before"), "error", "dict"),
    ("postponed", _po("after[name] >"), "error", None),
    ("postponed", _PO.replace("def postponed(before, after):", "def postponed(before):"), "error", "arguments"),
    ("postponed", _PO.replace(_PO_RETURN, "    if len(moved) == -1:\n        return moved\n"), "wrong", "unreached"),
    ("postponed", _PO.replace(_PO_RETURN, "    result = moved\n"), "wrong", "no-return"),
    ("postponed", _PO.replace(_PO_RETURN, "    print(moved)\n"), "wrong", "prints"),
    ("postponed", _PO.replace(_PO_RETURN, "    more = ...\n" + _PO_RETURN), "wrong", "dots-left"),
    ("postponed", "x = 1\n", "wrong", "no-function"),
    ("next_part", _NE_START, "empty", None),
    ("next_part", "", "empty", None),
    ("next_part", _NE, "correct", None),
    ("next_part", _ne("date < parts[name] < soonest"), "correct", None),
    ("next_part", _ne("parts[name] < soonest and parts[name] > date"), "correct", None),
    ("next_part", _NE_SAME_DAY, "almost", None),
    ("next_part", _ne("date <= parts[name] < soonest"), "almost", None),
    ("next_part", _NE_ANYTIME, "wrong", "anytime"),
    ("next_part", _NE_FLIPPED, "wrong", "flipped"),
    ("next_part", _NE_OR, "wrong", "or"),
    ("next_part", _NE_LAST, "wrong", "last"),
    ("next_part", _ne("name > date and parts[name] < soonest"), "error", "name"),
    ("next_part", _ne("parts > date and parts[name] < soonest"), "error", "dict"),
    ("next_part", _ne("parts[name] > date and"), "error", None),
    ("next_part", _NE.replace("def next_part(parts, date):", "def next_part(parts):"), "error", "arguments"),
    ("next_part", _NE.replace(_NE_RETURN, "    if best == -1:\n        return best\n"), "wrong", "unreached"),
    ("next_part", _NE.replace(_NE_RETURN, "    result = best\n"), "wrong", "no-return"),
    ("next_part", _NE.replace(_NE_RETURN, "    print(best)\n"), "wrong", "prints"),
    ("next_part", _NE.replace(_NE_RETURN, "    more = ...\n" + _NE_RETURN), "wrong", "dots-left"),
    ("next_part", "x = 1\n", "wrong", "no-function"),
]
