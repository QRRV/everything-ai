"""Checks of the lesson law-dutch-supervision: supervisor gives, as the course simplifies the draft implementation act
of the AI Act, which Dutch authority would supervise an AI system; share gives what percent of all AI systems that the
Court of Audit counted falls in one group; rules_on gives which parts of the AI Act apply on a day.

Sources, read on 2 December 2026. This lesson is not legal advice. Most sources are in Dutch; the course paraphrases
them in English, and quotes only the English ones.
- Autoriteit Persoonsgegevens (AP, the Dutch Data Protection Authority), Department for the Coordination of
  Algorithmic Oversight (DCA), https://www.autoriteitpersoonsgegevens.nl/en/themes/algorithms-ai/coordination-of-
  algorithmic-and-ai-supervision/department-for-the-coordination-of-algorithmic-oversight-dca: "Since early 2023, the
  AP is the coordinating authority" for algorithms and AI; the DCA is to "identify and analyse high-level algorithmic
  and AI risks and to share the resulting knowledge", to "strengthen collaboration around algorithmic and AI
  oversight", and to "promote guidance and create an overall view in relevant frameworks"; "1 million euros in
  funding for the DCA's activities" from 2023, rising to 3.6 million by 2026. Binnenlands Bestuur, 16 January 2023:
  the new directorate started that year, with about ten people, after the childcare benefits scandal.
- AP, Report AI & Algorithms Netherlands (RAN): "Every six months, the Dutch Data Protection Authority (AP) publishes
  its Report AI & Algorithms Netherlands (RAN)." The sixth edition, February 2026 (Computable, 5 March 2026): four of
  the nine gauges of the AI impact barometer red, against two in the fifth edition; 370 algorithms at the ministries
  in an inventory for the AI Act, against 199 in the Algorithm Register in the summer of 2025.
- AP, Input on prohibited AI systems: "The prohibitions have been in effect since the 2nd of February 2025." AP, EU AI
  Act: "The extent to which the Dutch Data Protection Authority (AP) will supervise the AI Act is therefore not yet
  fixed." Binnenlands Bestuur, 12 October 2026: the AP set up a new directorate for AI supervision; it is not yet
  formally a market surveillance authority, since the act that makes it one is not yet in force.
- AP and RDI (Rijksinspectie Digitale Infrastructuur, the Dutch Authority for Digital Infrastructure), three advices on
  how to set up AI supervision, made with about 20 other supervisors: 7 November 2023, 16 May 2024 (public on 12 June
  2024), and the final advice of 7 November 2024, https://rdi.nl/binaries/rdi/documenten/publicaties/2024/11/7/
  eindadvies-inrichting-ai-toezicht-nederland/2024-11-07_Eindadvies_Inrichting_AI-toezicht_Nederland.pdf. RDI, 12
  June 2024: "The supervisory authorities propose that the AP be responsible for supervising forbidden AI." The AP
  for most systems of Annex III; for financial institutions the AFM and DNB; for critical infrastructure the RDI or
  the ILT; for the products of Annex I the supervisors they already have, such as the NVWA for toys, the IGJ for
  medical devices, the NLA for lifts, the ILT for cable cars and the RDI for radio equipment; the RDI coordinates for
  Annex I, the AP for Annex III.
- Rijksoverheid, news of 20 April 2026, Kabinet zet stap met toezicht op Europese AI-regels,
  https://www.rijksoverheid.nl/actueel/nieuws/2026/04/20/kabinet-zet-stap-met-toezicht-op-europese-ai-regels, and the
  letter to parliament of that day (Kamerstuk 22112, nr. 4318): the draft Uitvoeringswet AI-verordening, the
  implementation act of the AI Act, open for consultation from 20 April to 1 June 2026. It names ten market
  surveillance authorities: the AP (prohibited practices, most of Annex III, transparency), the RDI and the ILT
  (critical infrastructure), the ILT, the NVWA, the NLA, the IGJ and the RDI (Annex I), the AFM and DNB (financial
  institutions), and the Procurator General at the Supreme Court and the president of the Administrative Jurisdiction
  Division of the Council of State (AI in the judiciary). The RDI is the single point of contact. The act is to take
  effect later than the timetable of the AI Act. Stibbe, 21 April 2026: "the August 2025 deadline for appointing
  national supervisory authorities was not met". The course found no sign that the bill reached parliament by
  2 December 2026.
- Netherlands Court of Audit (Algemene Rekenkamer): "an independent institution, separate from the government and
  parliament". Understanding algorithms (26 January 2021): an audit framework for algorithms. An Audit of 9 Algorithms
  used by the Dutch Government (18 May 2022): three of the nine met all basic requirements. Focus on AI in central
  government (16 October 2024), https://english.rekenkamer.nl/site/binaries/site-content/collections/documents/2024/
  10/16/focus-on-ai-in-central-government/Focus+on+AI+in+the+Dutch+central+government.pdf: "40 of the 69 government
  organisations said they were using AI"; "In total, the organisations named 433 AI systems": 120 in use, 167
  experiments, 141 terminated, 5 unknown; "Only 22 (5%) of the 433 reported systems have been entered in the Algorithm
  Register"; a risk assessment for "132 (46%) of the 287 reported AI systems" in use or in an experiment, 81 without,
  74 unknown; of the 287, 155 minimal risk, 60 limited, 30 high and 42 unknown, by the organizations' own judgment.
- European Commission, AI omnibus enters into force (27 July 2026): the rules for the high-risk systems of Annex III
  apply from 2 December 2027, those of Annex I from 2 August 2028.

SYSTEMS are course-made AI systems, not real ones. STATUS, RISK, ASSESSED and REGISTERED hold the numbers of the Court
of Audit as the course's dicts, and STARTS the dates from which parts of the AI Act apply, as whole numbers of the form
YYYYMMDD. The pictures show the learner's text with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-dutch-supervision"
LANGS = ("en", "nl")

# The draft implementation act of 20 April 2026, as the course simplifies it: the products of Annex I keep their own
# supervisor
PRODUCTS = {"toy": "NVWA", "medical device": "IGJ", "lift": "NLA", "radio equipment": "RDI", "cable car": "ILT"}
# the users that count as financial institutions in this lesson: their AI goes to the AFM and DNB
FINANCIAL = {"bank", "insurer", "pension fund", "investment firm"}
# course-made AI systems: the product they are part of (None when they are none), who uses them, and in which area
SYSTEMS = {
    "credit scoring": {"product": None, "user": "bank", "area": "credit"},
    "CV screening": {"product": None, "user": "employment agency", "area": "employment"},
    "talking doll": {"product": "toy", "user": "family", "area": "play"},
    "scan reader": {"product": "medical device", "user": "hospital", "area": "health care"},
    "grid control": {"product": None, "user": "grid operator", "area": "critical infrastructure"},
    "premium pricing": {"product": None, "user": "insurer", "area": "insurance"},
    "exam proctoring": {"product": None, "user": "university", "area": "education"},
    "smart lift": {"product": "lift", "user": "building owner", "area": "buildings"},
}
# Court of Audit, Focus on AI in central government (16 October 2024): the 433 AI systems that 69 organizations named,
# by status; the 287 in use or in an experiment, by risk class and by whether a risk assessment was made; and the 433,
# by whether they are in the Algorithm Register
STATUS = {"in use": 120, "experiment": 167, "terminated": 141, "unknown": 5}
RISK = {"minimal": 155, "limited": 60, "high": 30, "unknown": 42}
ASSESSED = {"assessed": 132, "not assessed": 81, "unknown": 74}
REGISTERED = {"in register": 22, "not in register": 411}
# the AI Act after the Digital Omnibus: the day from which each part applies, as YYYYMMDD
STARTS = {"prohibited practices": 20250202, "general-purpose AI": 20250802, "transparency": 20260802,
          "Annex III high-risk": 20271202, "Annex I high-risk": 20280802}
TODAY = 20261202   # the day the course read its sources


# ======== the course's functions ======================================================================================

def supervisor(system, products, financial):
    if system["product"] in products:
        return products[system["product"]]
    if system["user"] in financial:
        return "AFM and DNB"
    if system["area"] == "critical infrastructure":
        return "RDI and ILT"
    return "AP"


def share(counts, key):
    total = 0
    for part in counts:
        total = total + counts[part]
    return 100 * counts[key] / total


def rules_on(starts, day):
    parts = []
    for part in starts:
        if starts[part] <= day:
            parts.append(part)
    return parts


def numbers() -> dict:
    """The numbers the lesson's texts use."""
    return {
        "supervisors": {name: supervisor(s, PRODUCTS, FINANCIAL) for name, s in SYSTEMS.items()},
        "systems": sum(STATUS.values()),
        "in_play": STATUS["in use"] + STATUS["experiment"],
        "in_use": round(share(STATUS, "in use"), 3),
        "terminated": round(share(STATUS, "terminated"), 3),
        "high": round(share(RISK, "high"), 3),
        "assessed": round(share(ASSESSED, "assessed"), 3),
        "registered": round(share(REGISTERED, "in register"), 3),
        "today": rules_on(STARTS, TODAY),
        "annex_iii_day": rules_on(STARTS, 20271202),
        "before": rules_on(STARTS, 20250101),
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
        "title": "Who supervises AI in the Netherlands",
        "caption": "the draft implementation act of 20 April 2026, simplified",
        "bands": [("AP, the Dutch Data Protection Authority", [
                      "prohibited practices, most of Annex III, transparency",
                      "coordinates algorithm supervision since 2023 (DCA)"]),
                  ("RDI and ILT", [
                      "AI in critical infrastructure, such as the power grid",
                      "the RDI: single point of contact for the AI Act"]),
                  ("Supervisors of products", [
                      "AI in a product of Annex I keeps its supervisor:",
                      "NVWA toys, IGJ medical devices, NLA lifts"]),
                  ("AFM and DNB", [
                      "AI used by banks, insurers and other",
                      "financial institutions"]),
                  ("Court of Audit", [
                      "audits the government's own algorithms and AI,",
                      "independent of government and parliament"])],
        "alt": "Who supervises AI in the Netherlands, by the draft implementation act of 20 April 2026, simplified. The "
               "AP, the Dutch Data Protection Authority: prohibited practices, most of Annex III and transparency; it "
               "coordinates algorithm supervision since 2023, through its DCA. The RDI and the ILT: AI in critical "
               "infrastructure, such as the power grid; the RDI is the single point of contact for the AI Act. "
               "Supervisors of products: AI in a product of Annex I keeps its supervisor, such as the NVWA for toys, "
               "the IGJ for medical devices and the NLA for lifts. The AFM and DNB: AI used by banks, insurers and "
               "other financial institutions. The Court of Audit: audits the government's own algorithms and AI, "
               "independent of government and parliament.",
    },
    "nl": {
        "title": "Wie houdt toezicht op AI in Nederland",
        "caption": "de ontwerp-uitvoeringswet van 20 april 2026, vereenvoudigd",
        "bands": [("AP, de Autoriteit Persoonsgegevens", [
                      "verboden AI, het meeste van bijlage III, transparantie",
                      "coördineert sinds 2023 het algoritmetoezicht (DCA)"]),
                  ("RDI en ILT", [
                      "AI in kritieke infrastructuur, zoals het stroomnet",
                      "de RDI: centraal contactpunt voor de AI Act"]),
                  ("Toezichthouders van producten", [
                      "AI in een product uit bijlage I: de vaste toezichthouder",
                      "NVWA speelgoed, IGJ medische hulpmiddelen, NLA liften"]),
                  ("AFM en DNB", [
                      "AI van banken, verzekeraars en andere",
                      "financiële instellingen"]),
                  ("Algemene Rekenkamer", [
                      "controleert de algoritmes en AI van de overheid zelf,",
                      "onafhankelijk van regering en parlement"])],
        "alt": "Wie houdt toezicht op AI in Nederland, volgens de ontwerp-uitvoeringswet van 20 april 2026, "
               "vereenvoudigd. De AP, de Autoriteit Persoonsgegevens: verboden AI, het meeste van bijlage III en "
               "transparantie; de AP coördineert sinds 2023 het algoritmetoezicht, met de DCA. De RDI en de ILT: AI in "
               "kritieke infrastructuur, zoals het stroomnet; de RDI is het centrale contactpunt voor de AI Act. "
               "Toezichthouders van producten: AI in een product uit bijlage I houdt de vaste toezichthouder, zoals de "
               "NVWA voor speelgoed, de IGJ voor medische hulpmiddelen en de NLA voor liften. De AFM en DNB: AI van "
               "banken, verzekeraars en andere financiële instellingen. De Algemene Rekenkamer: controleert de "
               "algoritmes en AI van de overheid zelf, onafhankelijk van regering en parlement.",
    },
}

_BTOP, _BGAP = 42.0, 7.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 9.0


def idea_picture(lang: str) -> str:
    """Who supervises AI in the Netherlands, by the draft implementation act, and the Court of Audit. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top_ = _BTOP
    for head, lines in w["bands"]:
        h = _band_height(lines)
        parts += [_rect(8, top_, 314, h, "var(--ea-page)", ink3, rx=4), _t(16, top_ + 15, head, 10, 700, ink)]
        for j, line in enumerate(lines):
            parts.append(_t(16, top_ + 28 + 11 * j, line, 9, 500, ink2))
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
        "supervisor": {
            "title": "Your supervisor for each system",
            "intro": "A row for each course-made system in `C.SYSTEMS`: its product and its user, and the supervisor "
                     "your `supervisor` gives with `C.PRODUCTS` and `C.FINANCIAL`.",
            "none": "Here comes a row for each system, once `supervisor(system, products, financial)` gives back a "
                    "piece of text.",
            "right": "Right: the doll, the scan reader and the lift keep the supervisor of their product, the bank "
                     "and the insurer go to the AFM and DNB, the grid operator to the RDI and ILT, and the rest to the "
                     "AP.",
            "off": "The dashed frames differ from what the course gives. A product keeps its own supervisor; after "
                   "that, a financial institution goes to the AFM and DNB, critical infrastructure to the RDI and "
                   "ILT, and the rest to the AP.",
            "elsewhere": "Right for these systems, but not for the other cases of the check. Does your condition look "
                         "up the user of `system` in `financial`, whatever that set holds?",
            "never": "Your function sends the bank and the insurer to the AP: your condition is never `True`. Which "
                     "key of `system` holds who uses the system?",
            "always": "Your function sends every system that is not part of a product to the AFM and DNB, the CV "
                      "screening of an employment agency as well. Does your condition look at who uses the system?",
            "swapped": "Your function sends the bank and the insurer to the AP, and the rest to the AFM and DNB: your "
                       "condition holds when the user is not in `financial`. Which way round should it go?",
            "bank": "Your function sends the insurer to the AP, and only the bank to the AFM and DNB. Does your "
                    "condition look up the user in `financial`, so that every financial institution counts?",
        },
        "share": {
            "title": "Your share of the AI systems",
            "intro": "A row for each group that the Court of Audit counted: a bar from 0 to 100% as long as your "
                     "`share`, with the count of the group and the total of its dict.",
            "none": "Here comes a row for each group, once `share(counts, key)` gives back a number.",
            "right": "Right: 120 of the 433 systems were in use, about 28%, and only 22, about 5%, were in the "
                     "Algorithm Register. A risk assessment was made for 46% of the 287 systems in use or in an "
                     "experiment.",
            "off": "The dashed bars differ from what the course gives: the count of `key` as a percentage of the "
                   "total of all counts in the dict.",
            "elsewhere": "Right for these groups, but not for the other cases of the check. Does your function divide "
                         "by the total of `counts` that it adds up?",
            "fraction": "Your bars are hardly there: your function gives a fraction between 0 and 1. How do you turn "
                        "a fraction into a percentage?",
            "fixed": "Your bars for the risk classes and the assessments are too short: your function divides by 433, "
                     "even for a dict whose counts add up to 287. Which name holds the total of `counts`?",
        },
        "rules_on": {
            "title": "Your parts of the AI Act on five days",
            "intro": "A row for each part in `C.STARTS`, a column for each day, and a filled cell where the list "
                     "that your `rules_on` gives for that day holds the part.",
            "none": "Here comes a grid of parts and days, once `rules_on(starts, day)` gives back a list.",
            "right": "Right: on 2 December 2026, the prohibitions, the rules for general-purpose AI models "
                     "and the transparency duties apply. The rules for Annex III join them on 2 December 2027, and those for "
                     "Annex I on 2 August 2028.",
            "off": "The dashed frames differ from what the course gives: every part whose start day is on or before "
                   "`day`.",
            "elsewhere": "Right for these days, but not for the other cases of the check. Does your function go "
                         "through every part of `starts`, and keep each part that has started on `day`?",
            "equal": "On 2 December 2027, your list misses the rules for Annex III, which start that very day. Does a "
                     "part that starts on `day` itself count?",
            "later": "Your cells are filled where the rules have not started yet: does your function compare the "
                     "other way round?",
        },
        "yours": {"supervisor": "yours: supervisor", "share": "yours: share", "rules_on": "yours: rules_on"},
        "used": "{count} of {total}",
        "months": ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"),
        "alt": {"supervisor": "Your supervisor for each system: {rows}.",
                "share": "Your share for each group: {rows}.",
                "rules_on": "Your parts of the AI Act for each day: {rows}."},
        "nothing": "nothing",
    },
    "nl": {
        "supervisor": {
            "title": "Je toezichthouder voor elk systeem",
            "intro": "Een rij voor elk systeem in `C.SYSTEMS`, door de course bedacht: het product en de gebruiker, "
                     "en de toezichthouder die je `supervisor` geeft met `C.PRODUCTS` en `C.FINANCIAL`.",
            "none": "Hier komt een rij voor elk systeem, zodra `supervisor(system, products, financial)` een stuk "
                    "tekst teruggeeft.",
            "right": "Goed: de pop, de scanlezer en de lift houden de toezichthouder van het product, de bank en de "
                     "verzekeraar gaan naar de AFM en DNB, de netbeheerder naar de RDI en ILT, en de rest naar de AP.",
            "off": "De gestippelde kaders wijken af van wat de course geeft. Een product houdt de eigen "
                   "toezichthouder; daarna gaat een financiële instelling naar de AFM en DNB, kritieke "
                   "infrastructuur naar de RDI en ILT, en de rest naar de AP.",
            "elsewhere": "Goed voor deze systemen, maar niet voor de andere gevallen van de check. Zoekt je "
                         "voorwaarde de gebruiker van `system` op in `financial`, wat deze set ook bevat?",
            "never": "Je functie stuurt de bank en de verzekeraar naar de AP: je voorwaarde is nooit `True`. Welke "
                     "key van `system` bevat wie het systeem gebruikt?",
            "always": "Je functie stuurt elk systeem dat geen deel van een product is naar de AFM en DNB, ook de "
                      "cv-selectie van een uitzendbureau. Kijkt je voorwaarde naar wie het systeem gebruikt?",
            "swapped": "Je functie stuurt de bank en de verzekeraar naar de AP, en de rest naar de AFM en DNB: je "
                       "voorwaarde geldt als de gebruiker niet in `financial` staat. Welke kant moet het op?",
            "bank": "Je functie stuurt de verzekeraar naar de AP, en alleen de bank naar de AFM en DNB. Zoekt je "
                    "voorwaarde de gebruiker op in `financial`, zodat elke financiële instelling meetelt?",
        },
        "share": {
            "title": "Je aandeel van de AI-systemen",
            "intro": "Een rij voor elke groep die de Algemene Rekenkamer telde: een balk van 0 tot 100%, zo lang "
                     "als je `share`, met het aantal van de groep en het totaal van de dict.",
            "none": "Hier komt een rij voor elke groep, zodra `share(counts, key)` een getal teruggeeft.",
            "right": "Goed: 120 van de 433 systemen waren in gebruik, ongeveer 28%, en slechts 22, ongeveer 5%, "
                     "stonden in het Algoritmeregister. Voor 46% van de 287 systemen in gebruik of in een experiment "
                     "was er een risicoafweging.",
            "off": "De gestippelde balken wijken af van wat de course geeft: het aantal van `key` als percentage van "
                   "het totaal van alle aantallen in de dict.",
            "elsewhere": "Goed voor deze groepen, maar niet voor de andere gevallen van de check. Deelt je functie "
                         "door het totaal van `counts` dat je functie optelt?",
            "fraction": "Je balken zijn bijna niet te zien: je functie geeft een breuk tussen 0 en 1. Hoe maak je van "
                        "een breuk een percentage?",
            "fixed": "Je balken voor de risicoklassen en de risicoafwegingen zijn te kort: je functie deelt door 433, "
                     "ook bij een dict met aantallen die samen 287 zijn. Welke naam bevat het totaal van `counts`?",
        },
        "rules_on": {
            "title": "Je delen van de AI Act op vijf dagen",
            "intro": "Een rij voor elk deel in `C.STARTS`, een kolom voor elke dag, en een gevuld vakje waar de lijst "
                     "die je `rules_on` voor deze dag geeft het deel bevat.",
            "none": "Hier komt een rooster van delen en dagen, zodra `rules_on(starts, day)` een lijst teruggeeft.",
            "right": "Goed: op 2 december 2026 gelden de verboden, de regels voor AI-modellen voor algemene doeleinden "
                     "en de transparantieplichten. Op 2 december 2027 komen de regels voor bijlage III erbij, en op 2 "
                     "augustus 2028 de regels voor bijlage I.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: elk deel met een begindag "
                   "uiterlijk op `day`.",
            "elsewhere": "Goed voor deze dagen, maar niet voor de andere gevallen van de check. Loopt je functie elk "
                         "deel van `starts` af, en houdt je functie elk deel dat op `day` begonnen is?",
            "equal": "Op 2 december 2027 mist je lijst de regels voor bijlage III, terwijl deze regels precies op "
                     "deze dag beginnen. Telt een deel dat op `day` zelf begint mee?",
            "later": "Je vakjes zijn gevuld waar de regels nog niet begonnen zijn: vergelijkt je functie andersom?",
        },
        "yours": {"supervisor": "jouw antwoord: supervisor", "share": "jouw antwoord: share",
                  "rules_on": "jouw antwoord: rules_on"},
        "used": "{count} van {total}",
        "months": ("jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"),
        "alt": {"supervisor": "Je toezichthouder voor elk systeem: {rows}.",
                "share": "Je aandeel voor elke groep: {rows}.",
                "rules_on": "Je delen van de AI Act voor elke dag: {rows}."},
        "nothing": "niets",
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


def _num(v: float, lang: str) -> str:
    """A number as the pictures write it: at most one decimal, with a decimal comma in Dutch."""
    text_ = f"{round(v, 1) + 0.0:g}"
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


def _short(text_: str, n: int = 20) -> str:
    """The learner's text on one line, at most n characters."""
    text_ = " ".join(str(text_).split())
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def _with_rule(rule):
    """The course's supervisor with another condition for the financial institutions, to name what the learner did."""
    def fn(system, products, financial):
        if system["product"] in products:
            return products[system["product"]]
        if rule(system, financial):
            return "AFM and DNB"
        if system["area"] == "critical infrastructure":
            return "RDI and ILT"
        return "AP"
    return fn


_SROW, _SY0 = 27.0, 24.0   # the picture of supervisor: row height, and the top of the first row


def supervisor_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["supervisor"]
    fn = _fn(seen)
    got = {}
    for name, system in SYSTEMS.items():
        v = _STOPPED if fn is None else _call(
            lambda system=system: fn(copy.deepcopy(system), copy.deepcopy(PRODUCTS), copy.deepcopy(FINANCIAL)))
        if not isinstance(v, str):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _SY0
    for name, system in SYSTEMS.items():
        want, mine = supervisor(system, PRODUCTS, FINANCIAL), got[name]
        right_ = mine == want
        off = off or not right_
        about = f'user "{system["user"]}"'
        if system["product"] is not None:
            about = f'product "{system["product"]}", ' + about
        shown = _short(mine)
        parts += [_line(8, y - 2, 322, y - 2, ink3, 0.5),
                  _t(8, y + 10, name, 9.5, 700, ink),
                  _t(8, y + 21, about, 8, 500, ink2, font=_MONO),
                  _t(318, y + 12, shown, 9.5, 700, pred if right_ else loss, "end")]
        if not right_:
            width = 5.6 * len(shown) + 8
            parts.append(_frame(322 - width, y + 1, width, 15))
        alt_rows.append(f"{name}: {mine}")
        y += _SROW
    parts.insert(0, _t(322, 11, words_["yours"]["supervisor"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            other = _with_rule(rule)
            return all(got[n] == other(s, PRODUCTS, FINANCIAL) for n, s in SYSTEMS.items())

        if like(lambda s, f: False):
            note = _note(w["never"], _LOSS_UI)
        elif like(lambda s, f: True):
            note = _note(w["always"], _LOSS_UI)
        elif like(lambda s, f: s["user"] not in f):
            note = _note(w["swapped"], _LOSS_UI)
        elif like(lambda s, f: s["user"] == "bank"):
            note = _note(w["bank"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, supervisor):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["supervisor"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


# the rows of share: the name of the dict, the dict, and the key
_GROUPS = [("STATUS", STATUS, "in use"), ("STATUS", STATUS, "experiment"), ("STATUS", STATUS, "terminated"),
           ("RISK", RISK, "high"), ("ASSESSED", ASSESSED, "assessed"), ("REGISTERED", REGISTERED, "in register")]
_HROW, _HY0, _HX, _HW = 30.0, 24.0, 144.0, 138.0   # the picture of share: row height, first row, the track's x, width


def _hx(percent: float) -> float:
    return _HX + _HW * max(0.0, min(percent, 100.0)) / 100


def share_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["share"]
    fn = _fn(seen)
    got = []
    for _, counts, key in _GROUPS:
        v = None if fn is None else _number(_call(lambda counts=counts, key=key: fn(copy.deepcopy(counts), key)))
        if v is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got.append(v)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _HY0
    for percent in (0, 50, 100):
        parts.append(_t(_hx(percent), y + 2, f"{percent}%", 8, 500, ink3, "middle"))
    y += 6
    for (dict_name, counts, key), mine in zip(_GROUPS, got):
        want = share(counts, key)
        right_ = _same_number(mine, want)
        off = off or not right_
        total = sum(counts.values())
        parts += [_t(8, y + 12, f'{dict_name}["{key}"]', 8, 700, ink, font=_MONO),
                  _t(8, y + 23, words_["used"].format(count=counts[key], total=total), 8.5, 500, ink2),
                  _rect(_HX, y + 5, _HW, 10, "none", ink3, rx=2),
                  _rect(_HX, y + 5, _hx(mine) - _HX, 10, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                        pred if right_ else loss, "" if right_ else "3 2", rx=2)]
        if not right_:
            parts.append(_frame(_HX - 2, y + 3, max(_hx(mine) - _HX, 0.0) + 4, 14))
        shown = _num(mine, lang) + "%"
        parts.append(_t(322, y + 13.5, shown, 9.5, 700, pred if right_ else loss, "end"))
        alt_rows.append(f"{dict_name} {key}: {shown}")
        y += _HROW
    parts.insert(0, _t(322, 11, words_["yours"]["share"], 10.5, 700, loss if off else pred, "end"))
    if off:
        if all(_same_number(m, share(c, k) / 100) for m, (_, c, k) in zip(got, _GROUPS)):
            note = _note(w["fraction"], _LOSS_UI)
        elif all(_same_number(m, 100 * c[k] / 433) for m, (_, c, k) in zip(got, _GROUPS)):
            note = _note(w["fixed"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, share):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["share"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_DAYS = [20250601, 20251201, 20261202, 20271202, 20290101]   # the columns of rules_on
_RROW, _RY0, _RX0, _RDX = 22.0, 52.0, 140.0, 37.0   # row height, the top of the first row, x of the first column, step


def _day(day: int, lang: str) -> list:
    """A day of the form YYYYMMDD as two short lines: the day and month, and the year."""
    return [f"{day % 100} {YOURS_TEXT[lang]['months'][day // 100 % 100 - 1]}", str(day // 10000)]


def rules_on_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["rules_on"]
    fn = _fn(seen)
    got = []
    for day in _DAYS:
        v = _STOPPED if fn is None else _call(lambda day=day: fn(copy.deepcopy(STARTS), day))
        if not isinstance(v, list):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got.append(v)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for j, day in enumerate(_DAYS):
        cx = _RX0 + _RDX * j
        for k, line in enumerate(_day(day, lang)):
            parts.append(_t(cx, 32 + 10 * k, line, 8, 600 if k == 0 else 500, ink2, "middle"))
    y = _RY0
    for part in STARTS:
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, part, 8, 600, ink, font=_MONO)]
        y += _RROW
    for j, (day, mine) in enumerate(zip(_DAYS, got)):
        want = rules_on(STARTS, day)
        right_ = check.same_value(mine, want)
        off = off or not right_
        cx = _RX0 + _RDX * j
        for i, part in enumerate(STARTS):
            top_ = _RY0 + _RROW * i
            have, should = part in mine, part in want
            fill = ("var(--ea-pred-wash)" if have == should else "var(--ea-loss-wash)") if have else "none"
            stroke = (pred if have == should else loss) if have else ink3
            parts.append(_rect(cx - 13, top_ + 1, 26, 13, fill, stroke, rx=2))
            if have != should:
                parts.append(_frame(cx - 16, top_ - 1, 32, 17))
        alt_rows.append(f"{_day(day, lang)[0]} {day // 10000}: {', '.join(map(str, mine)) or words_['nothing']}")
    parts.insert(0, _t(322, 11, words_["yours"]["rules_on"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def strict(starts, day):
            return [p for p in starts if starts[p] < day]

        def later(starts, day):
            return [p for p in starts if starts[p] >= day]

        if all(check.same_value(m, strict(STARTS, d)) for m, d in zip(got, _DAYS)):
            note = _note(w["equal"], _LOSS_UI)
        elif all(check.same_value(m, later(STARTS, d)) for m, d in zip(got, _DAYS)):
            note = _note(w["later"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, rules_on):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["rules_on"].format(rows="; ".join(alt_rows))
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
    """A value of the lesson's, written in the check's messages by its name, such as C.SYSTEMS["CV screening"]; the
    learner's function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_SYSTEM = {name: Named(system, f'C.SYSTEMS["{name}"]') for name, system in SYSTEMS.items()}
_PRODUCTS = Named(PRODUCTS, "C.PRODUCTS")
_FINANCIAL = Named(FINANCIAL, "C.FINANCIAL")
_PENSION = {"product": None, "user": "pension fund", "area": "pensions"}
_BANK_LIFT = {"product": "lift", "user": "bank", "area": "buildings"}   # a product comes first, whoever uses it
_STATUS = Named(STATUS, "C.STATUS")
_RISK = Named(RISK, "C.RISK")
_ASSESSED = Named(ASSESSED, "C.ASSESSED")
_REGISTERED = Named(REGISTERED, "C.REGISTERED")
_STARTS = Named(STARTS, "C.STARTS")
_INSURER = Named({"insurer"}, '{"insurer"}')   # a set of one, written as code
_LATE_FIRST = {"Annex I high-risk": 20280802, "prohibited practices": 20250202, "transparency": 20260802}


# exercise 1: supervisor, which Dutch authority would supervise an AI system
def _sv(fill: str) -> str:
    return ('def supervisor(system, products, financial):\n    if system["product"] in products:\n'
            f'        return products[system["product"]]\n    if {fill}:\n        return "AFM and DNB"\n'
            '    if system["area"] == "critical infrastructure":\n        return "RDI and ILT"\n    return "AP"\n')


_SV_START = _sv("...")
_SV = _sv('system["user"] in financial')
_SV_BANK = _sv('system["user"] == "bank"')
_SV_NEVER = _sv('"user" in financial')
_SV_ALWAYS = _sv("financial")
_SV_NOT = _sv('system["user"] not in financial')
_SV_WHOLE = _sv("system in financial")
_SV_FLIPPED = _sv('financial in system["user"]')

# exercise 2: share, the count of one group as a percentage of all
def _sh(fill: str) -> str:
    return ("def share(counts, key):\n    total = 0\n    for part in counts:\n        total = total + counts[part]\n"
            f"    return {fill}\n")


_SH_START = _sh("...")
_SH = _sh("100 * counts[key] / total")
_SH_RETURN = "    return 100 * counts[key] / total\n"
_SH_FIXED = _sh("100 * counts[key] / 433")
_SH_FRACTION = _sh("counts[key] / total")
_SH_UPSIDE = _sh("100 * total / counts[key]")
_SH_ROUNDED = _sh("round(100 * counts[key] / total)")
_SH_KEY = _sh("100 * key / total")
_SH_QUOTED = _sh('100 * counts["key"] / total')
_SH_TOTAL = _sh("100 * counts[key] / counts")

# exercise 3: rules_on, the parts of the AI Act that apply on a day
def _ro(fill: str) -> str:
    return (f"def rules_on(starts, day):\n    parts = []\n    for part in starts:\n        if {fill}:\n"
            "            parts.append(part)\n    return parts\n")


_RO_START = _ro("...")
_RO = _ro("starts[part] <= day")
_RO_STRICT = _ro("starts[part] < day")
_RO_LATER = _ro("starts[part] >= day")
_RO_EQUAL = _ro("starts[part] == day")
_RO_PART = _ro("part <= day")
_RO_DICT = _ro("starts <= day")
_RO_DAY = _ro("starts[day] <= day")

# In the visible cases of supervisor, the only financial institution is a bank, so that comparing the user with "bank"
# gives the same; the hidden cases have an insurer and a pension fund. In the visible cases of share, both counts are
# from C.STATUS, whose counts add up to 433, so that dividing by 433 gives the same; the hidden cases add up to 287
# and others. In the visible cases of rules_on, no part starts on the day itself, so that < gives the same as <=; two
# hidden cases fall on a start day.


def _unhashable(e: BaseException) -> bool:
    """A TypeError from looking up a whole dict in a set."""
    return isinstance(e, TypeError) and "unhashable" in str(e)


def _left_operand(e: BaseException) -> bool:
    """A TypeError from looking up a set in a piece of text, the wrong way round."""
    return isinstance(e, TypeError) and "left operand" in str(e)


def _text_number(e: BaseException) -> bool:
    """A TypeError from dividing or comparing a piece of text, such as the key itself, with a number."""
    return isinstance(e, TypeError) and "'str'" in str(e) and "'int'" in str(e)


def _quoted_key(e: BaseException) -> bool:
    """A KeyError from the text "key" instead of the key in the name key."""
    return isinstance(e, KeyError) and str(e).strip("'\"") == "key"


def _dict_number(e: BaseException) -> bool:
    """A TypeError from dividing a number by a dict, or comparing a dict with a number."""
    return isinstance(e, TypeError) and "'dict'" in str(e)


def _day_key(e: BaseException) -> bool:
    """A KeyError from using the day as a part."""
    return isinstance(e, KeyError) and str(e).isdigit()


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "supervisor": FunctionBox(
        name="supervisor",
        function="supervisor",
        start=_SV_START,
        solution=_SV,
        visible=[(_SYSTEM["credit scoring"], _PRODUCTS, _FINANCIAL), (_SYSTEM["CV screening"], _PRODUCTS, _FINANCIAL)],
        hidden=[(_SYSTEM["premium pricing"], _PRODUCTS, _FINANCIAL), (_SYSTEM["talking doll"], _PRODUCTS, _FINANCIAL),
                (_SYSTEM["scan reader"], _PRODUCTS, _FINANCIAL), (_SYSTEM["grid control"], _PRODUCTS, _FINANCIAL),
                (_SYSTEM["exam proctoring"], _PRODUCTS, _FINANCIAL), (_PENSION, _PRODUCTS, _FINANCIAL),
                (_BANK_LIFT, _PRODUCTS, _FINANCIAL), (_SYSTEM["credit scoring"], _PRODUCTS, _INSURER)],
        show=_shown,
        first=[_DOTS],
        picture=supervisor_picture,
        mistakes=[
            Mistake("whole", error=_unhashable,
                    en="With `{call}`, your function stops with a `TypeError`: it looks up the whole dict `system` "
                       "in the set `financial`, and a set holds no dicts. Which value of `system` should be in the "
                       "set?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie zoekt de hele dict `system` op "
                       "in de set `financial`, en een set bevat geen dicts. Welke waarde van `system` hoort in de set "
                       "te staan?"),
            Mistake("flipped", error=_left_operand,
                    en="With `{call}`, your function stops with a `TypeError`: it looks for the set `financial` in a "
                       "piece of text. Which of the two goes on the left of `in`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie zoekt de set `financial` in een "
                       "stuk tekst. Welke van de twee staat links van `in`?"),
            Mistake("never", wrong=_SV_NEVER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition is never `True`, so the "
                       "bank goes to the AP as well. Which key of `system` holds who uses the system?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde is nooit `True`, dus gaat de "
                       "bank ook naar de AP. Welke key van `system` bevat wie het systeem gebruikt?"),
            Mistake("always", wrong=_SV_ALWAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition is `True` for every "
                       "system that is not part of a product, so the employment agency goes to the AFM and DNB as "
                       "well. Does your condition look at who uses the system?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde is `True` voor elk systeem "
                       "dat geen deel van een product is, dus gaat het uitzendbureau ook naar de AFM en DNB. Kijkt je "
                       "voorwaarde naar wie het systeem gebruikt?"),
            Mistake("not-in", wrong=_SV_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition holds when the user is "
                       "not in `financial`. Which way round should it go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde geldt als de gebruiker niet "
                       "in `financial` staat. Welke kant moet het op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the user of `system` is in "
                            "`financial`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de gebruiker van `system` in "
                            "`financial` staat."},
            "arguments": _args_text("system, products, financial",
                                    {"en": "a system, a dict of products and a set of users",
                                     "nl": "een systeem, een dict met producten en een set met gebruikers"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when the "
                            "user of `system` is in `financial`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als de "
                            "gebruiker van `system` in `financial` staat?"},
            "almost": {"en": "Right for the bank. But `{call}` gives `{got}`, and it should give `{want}`. Does your "
                             "condition look up the user in `financial`, so that an insurer or a pension fund counts "
                             "as well?",
                       "nl": "Goed voor de bank. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Zoekt je "
                             "voorwaarde de gebruiker op in `financial`, zodat een verzekeraar of een pensioenfonds "
                             "ook meetelt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the eight systems go to the AP?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de acht systemen gaan naar de "
                              "AP?"},
        },
    ),
    "share": FunctionBox(
        name="share",
        function="share",
        start=_SH_START,
        solution=_SH,
        visible=[(_STATUS, "in use"), (_STATUS, "terminated")],
        hidden=[(_RISK, "high"), (_ASSESSED, "assessed"), (_REGISTERED, "in register"), (_STATUS, "unknown"),
                ({"a": 1, "b": 3}, "a")],
        show=_shown,
        first=[_DOTS],
        picture=share_picture,
        mistakes=[
            Mistake("key-itself", error=_text_number,
                    en="With `{call}`, your function stops with a `TypeError`: `key` is the name of a group, a piece "
                       "of text, and Python cannot divide text by a number. How do you get the count of `key` out "
                       "of `counts`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `key` is de naam van een groep, een stuk "
                       "tekst, en Python kan geen tekst door een getal delen. Hoe haal je het aantal van `key` uit "
                       "`counts`?"),
            Mistake("quoted", error=_quoted_key,
                    en="With `{call}`, your function stops with a `KeyError`: with quotes, `\"key\"` is the piece of "
                       "text key, and the dict has no group of that name. How do you use the group in the name "
                       "`key`?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: met aanhalingstekens is `\"key\"` het stuk "
                       "tekst key, en de dict heeft geen groep met deze naam. Hoe gebruik je de groep in de naam "
                       "`key`?"),
            Mistake("whole-dict", error=_dict_number,
                    en="With `{call}`, your function stops with a `TypeError`: it divides by the whole dict "
                       "`counts`. Which name holds the total that the for-loop adds up?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie deelt door de hele dict "
                       "`counts`. Welke naam bevat het totaal dat de for-loop optelt?"),
            Mistake("fraction", wrong=_SH_FRACTION,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a fraction between "
                       "0 and 1. How do you turn a fraction into a percentage?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een breuk tussen 0 en 1. "
                       "Hoe maak je van een breuk een percentage?"),
            Mistake("upside-down", wrong=_SH_UPSIDE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the total by the "
                       "count of the group, and not the count by the total. Which of the two goes on top?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt het totaal door het aantal "
                       "van de groep, en niet het aantal door het totaal. Welke van de twee staat boven de "
                       "deelstreep?"),
            Mistake("rounded", wrong=_SH_ROUNDED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function rounds to a whole "
                       "percentage. The check wants the percentage as it is: can you leave out the rounding?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie rondt af op een heel "
                       "percentage. De check wil het percentage zoals het is: kun je het afronden weglaten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the count of `key` as a percentage of `total`.",
                      "nl": "Vervang de `...` door het aantal van `key` als percentage van `total`."},
            "arguments": _args_text("counts, key", {"en": "a dict of groups and counts, and a group",
                                                   "nl": "een dict met groepen en aantallen, en een groep"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function divide the count "
                            "of `key` by `total`, and multiply by 100?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deelt je functie het aantal van `key` "
                            "door `total`, en vermenigvuldigt je functie met 100?"},
            "almost": {"en": "Right for `C.STATUS`, whose counts add up to 433. But `{call}` gives `{got}`, and it "
                             "should give `{want}`. Does your function divide by `total`, the sum of the counts of "
                             "this dict?",
                       "nl": "Goed voor `C.STATUS`, met aantallen die samen 433 zijn. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn. Deelt je functie door `total`, de som van de aantallen van deze "
                             "dict?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: what share of the systems was in the Algorithm "
                              "Register?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk aandeel van de systemen stond in het "
                              "Algoritmeregister?"},
        },
    ),
    "rules_on": FunctionBox(
        name="rules_on",
        function="rules_on",
        start=_RO_START,
        solution=_RO,
        visible=[(_STARTS, 20261202), (_STARTS, 20250601)],
        hidden=[(_STARTS, 20271202), (_STARTS, 20240101), (_STARTS, 20300101), (_STARTS, 20250202),
                (_LATE_FIRST, 20270101)],
        show=_shown,
        first=[_DOTS],
        picture=rules_on_picture,
        mistakes=[
            Mistake("part-itself", error=_text_number,
                    en="With `{call}`, your function stops with a `TypeError`: `part` is the name of a part, a piece "
                       "of text, and Python cannot compare text with a number. How do you get the start day of "
                       "`part` out of `starts`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `part` is de naam van een deel, een stuk "
                       "tekst, en Python kan tekst niet met een getal vergelijken. Hoe haal je de begindag van `part` "
                       "uit `starts`?"),
            Mistake("whole-dict", error=_dict_number,
                    en="With `{call}`, your function stops with a `TypeError`: it compares the whole dict `starts` "
                       "with a number. How do you take the start day of one part out of the dict?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie vergelijkt de hele dict "
                       "`starts` met een getal. Hoe haal je de begindag van één deel uit de dict?"),
            Mistake("day-key", error=_day_key,
                    en="With `{call}`, your function stops with a `KeyError`: it uses the day as a part. Which name "
                       "holds the part of this round of the for-loop?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: je functie gebruikt de dag als deel. Welke "
                       "naam bevat het deel van deze ronde van de for-loop?"),
            Mistake("later", wrong=_RO_LATER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the parts that have "
                       "not started yet. Which way round does the comparison go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de delen die nog niet "
                       "begonnen zijn. Welke kant op gaat de vergelijking?"),
            Mistake("equal", wrong=_RO_EQUAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps only a part that "
                       "starts on `day` itself. A part that started earlier applies as well: which comparison takes "
                       "both?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt alleen een deel dat op "
                       "`day` zelf begint. Een deel dat eerder begon, geldt ook: welke vergelijking neemt allebei "
                       "mee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the start day of `part` is on or "
                            "before `day`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de begindag van `part` uiterlijk "
                            "op `day` valt."},
            "arguments": _args_text("starts, day", {"en": "a dict of parts and start days, and a day",
                                                   "nl": "een dict met delen en begindagen, en een dag"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when the "
                            "start day of `part` is on or before `day`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als de begindag "
                            "van `part` uiterlijk op `day` valt?"},
            "almost": {"en": "Right when no part starts on the day itself. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: on that day, a part starts. Does a part that starts on `day` itself "
                             "count?",
                       "nl": "Goed als geen deel op de dag zelf begint. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn: op deze dag begint een deel. Telt een deel dat op `day` zelf begint mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: on which of the five days do all five parts "
                              "apply?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke van de vijf dagen gelden alle "
                              "vijf de delen?"},
        },
    ),
}

REQUIRED = ["supervisor", "share", "rules_on", "basis"]

CASES = [
    ("supervisor", _SV_START, "empty", None),
    ("supervisor", "", "empty", None),
    ("supervisor", _SV, "correct", None),
    ("supervisor", _sv('financial.__contains__(system["user"])'), "correct", None),
    ("supervisor", _sv('system["user"] in financial and system["user"] != ""'), "correct", None),
    ("supervisor", _SV_BANK, "almost", None),
    ("supervisor", _SV_NEVER, "wrong", "never"),
    ("supervisor", _sv('system["area"] in financial'), "wrong", "never"),
    ("supervisor", _SV_ALWAYS, "wrong", "always"),
    ("supervisor", _SV_NOT, "wrong", "not-in"),
    ("supervisor", _sv('system["user"] in financial or system["user"] == "employment agency"'), "wrong",
     None),
    ("supervisor", _SV_WHOLE, "error", "whole"),
    ("supervisor", _SV_FLIPPED, "error", "flipped"),
    ("supervisor", _sv('system["user"] in financial)'), "error", None),
    ("supervisor", _SV.replace("def supervisor(system, products, financial):", "def supervisor(system, products):"),
     "error", "arguments"),
    ("supervisor", _SV.replace('    return "AP"\n', ""), "wrong", "unreached"),
    ("supervisor", _SV.replace('    return "AP"\n', '    answer = "AP"\n').replace("return ", "answer = "), "wrong",
     "no-return"),
    ("supervisor", _SV.replace('    return "AP"\n', '    print("AP")\n').replace(
        '        return "AFM and DNB"\n', '        print("AFM and DNB")\n'), "wrong", "prints"),
    ("supervisor", _SV + "    more = ...\n", "wrong", "dots-left"),
    ("supervisor", "x = 1\n", "wrong", "no-function"),
    ("share", _SH_START, "empty", None),
    ("share", "", "empty", None),
    ("share", _SH, "correct", None),
    ("share", _sh("counts[key] / total * 100"), "correct", None),
    ("share", _sh("counts[key] * 100 / total"), "correct", None),
    ("share", _SH_FIXED, "almost", None),
    ("share", _SH_FRACTION, "wrong", "fraction"),
    ("share", _SH_UPSIDE, "wrong", "upside-down"),
    ("share", _SH_ROUNDED, "wrong", "rounded"),
    ("share", _sh("100 * counts[key] / total + 1"), "wrong", None),
    ("share", _SH_KEY, "error", "key-itself"),
    ("share", _SH_QUOTED, "error", "quoted"),
    ("share", _SH_TOTAL, "error", "whole-dict"),
    ("share", _sh("100 * counts[key] / total)"), "error", None),
    ("share", _SH.replace("def share(counts, key):", "def share(counts):"), "error", "arguments"),
    ("share", _SH.replace(_SH_RETURN, "    if total == 0:\n    " + _SH_RETURN), "wrong", "unreached"),
    ("share", _SH.replace(_SH_RETURN, "    answer = 100 * counts[key] / total\n"), "wrong", "no-return"),
    ("share", _SH.replace(_SH_RETURN, "    print(100 * counts[key] / total)\n"), "wrong", "prints"),
    ("share", _SH + "    more = ...\n", "wrong", "dots-left"),
    ("share", "x = 1\n", "wrong", "no-function"),
    ("rules_on", _RO_START, "empty", None),
    ("rules_on", "", "empty", None),
    ("rules_on", _RO, "correct", None),
    ("rules_on", _ro("day >= starts[part]"), "correct", None),
    ("rules_on", _ro("not starts[part] > day"), "correct", None),
    ("rules_on", _RO_STRICT, "almost", None),
    ("rules_on", _RO_LATER, "wrong", "later"),
    ("rules_on", _ro("starts[part] > day"), "wrong", None),
    ("rules_on", _RO_EQUAL, "wrong", "equal"),
    ("rules_on", _RO_PART, "error", "part-itself"),
    ("rules_on", _RO_DICT, "error", "whole-dict"),
    ("rules_on", _RO_DAY, "error", "day-key"),
    ("rules_on", _ro("starts[part] <= day)"), "error", None),
    ("rules_on", _RO.replace("def rules_on(starts, day):", "def rules_on(starts):"), "error", "arguments"),
    ("rules_on", _RO.replace("    return parts\n", "    if day == 0:\n        return parts\n"), "wrong", "unreached"),
    ("rules_on", _RO.replace("    return parts\n", "    answer = parts\n"), "wrong", "no-return"),
    ("rules_on", _RO.replace("    return parts\n", "    print(parts)\n"), "wrong", "prints"),
    ("rules_on", _RO + "    more = ...\n", "wrong", "dots-left"),
    ("rules_on", "x = 1\n", "wrong", "no-function"),
]
