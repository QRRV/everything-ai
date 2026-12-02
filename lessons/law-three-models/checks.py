"""Checks of the lesson law-three-models: agree gives the features of the course's table on which two regions, the EU,
the US and China, have the same value; must_file gives whether a generative AI service, made up by the course, needs an
algorithm filing in China; months gives how many months lie between two dates, such as when a rule is issued and when it
applies.

Sources, read on 2 December 2026. This lesson is not legal advice. The Chinese rules are read in English translations
and summaries; the course paraphrases them.
- M. Sheehan, Tracing the roots of China's AI regulations, Carnegie Endowment for International Peace, 27 February 2024,
  https://carnegieendowment.org/research/2024/02/tracing-the-roots-of-chinas-ai-regulations: China built "a series of
  targeted and binding regulations". The provisions on algorithmic recommendations in internet information services
  (CAC, MIIT, MPS and SAMR), signed on 31 December 2021, in force from 1 March 2022: users can turn off algorithmic
  recommendations for an app or website, no unreasonable price discrimination, and a filing in the algorithm registry,
  with basic facts and a security self-assessment, for algorithms with public opinion attributes or social
  mobilization capabilities. The provisions on deep synthesis internet information services (CAC, MIIT and MPS),
  signed on 25 November 2022, in force from 10 January 2023: no fake news, generated content carries a digital
  watermark, a conspicuous label where it might mislead, and content is to "adhere to the correct political direction".
- Comparative AI, Interim Measures for the Management of Generative AI Services (updated 2 July 2026),
  https://comparativeai.org/rules/china/generative-ai-interim-measures/: issued on 13 July 2023 by the CAC and six other
  bodies, in force from 15 August 2023, after a draft of 11 April 2023; the measures cover services provided to the
  public within the People's Republic of China, and leave out research and in-house use, the largest change from the
  draft; by Article 17, a service with public-opinion attributes or social-mobilization capacity needs a security
  assessment and an algorithm filing.
- PANews, 20 November 2026, https://panews.io/articles/01a1f834-6bb7-73f7-9d04-0afdc5e6fc41, on a notice of the CAC of
  that day: by 31 October 2026, 1,245 generative AI services had completed the filing and 955 apps and functions were
  registered; in September and October 2026, 133 services and 224 apps and functions were added.
- Loeb & Loeb, March 2025, https://loeb.com/en/insights/publications/2025/03/chinas-ai-labeling-measures-and-mandatory-
  national-standards-take-effect-september-1: the measures for labeling AI-generated synthetic content (CAC, MIIT, MPS
  and NRTA), issued on 14 March 2025, in force from 1 September 2025, with labels that people see and labels in the
  metadata.
- China Briefing, 24 October 2026, https://www.china-briefing.com/news/china-ai-regulation-2026-new-laws-rules/: since
  2022, China has regulated AI through a series of targeted rules; it placed comprehensive AI legislation on its
  legislative agenda in 2026, and no draft law has been published; the interim measures for anthropomorphic AI
  interactive services, issued on 10 April 2026, in force from 15 July 2026, forbid virtual partner and relative
  services for minors; the amended Cybersecurity Law, in force from 1 January 2026, supports AI research in a new
  Article 20.
- Executive Order 14179 of 23 January 2025, Removing Barriers to American Leadership in Artificial Intelligence,
  https://www.govinfo.gov/content/pkg/DCPD-202500170/html/DCPD-202500170.htm: the policy "to sustain and enhance
  America's global AI dominance"; section 5 speaks of "the revoked Executive Order 14110 of October 30, 2023".
- AI Governance, on Executive Order 14365 (updated 1 October 2026),
  https://aigovernance.com/policy/us-eo-national-ai-policy-framework-2025: the order, signed on 11 December 2025, set
  up a task force of the Department of Justice to challenge state AI laws, and itself preempts no state law.
- BeevR, 13 November 2026, https://beevr.ai/blog/us-ai-preemption-state-laws-2026: no federal law preempts state AI
  laws yet; in July 2025, the Senate voted 99 to 1 to strip a ten-year freeze on state AI laws from a bill.
- MeshLaw, 22 September 2026, https://meshlaw.ai/en/blog/us-state-ai-laws-2026-guide-en: the Colorado AI Act of 2024
  (SB 24-205) never took effect; SB 26-189, signed on 14 May 2026, replaces it from 1 January 2027; California's SB 53,
  on frontier AI developers, signed on 29 September 2025, applies from 1 January 2026; laws such as the Equal Credit
  Opportunity Act, the Fair Credit Reporting Act and the Fair Housing Act already apply to AI.
- Regulation (EU) 2024/1689, the AI Act, published in the Official Journal on 12 July 2024, as amended by the Digital
  Omnibus on AI, Regulation (EU) 2026/1744, as the course read them for earlier lessons: the bans apply from 2
  February 2025, the rules for general-purpose AI models from 2 August 2025, most rules from 2 August 2026, the
  high-risk rules of Annex III, with the registration in the EU database of Article 71, from 2 December 2027, and those
  of Annex I from 2 August 2028.

MODELS is the course's simplification: for each region, the rules of the union or the country as a whole on 2 December
2026, not of US states or Chinese provinces. SERVICES are made up by the course. The pictures show the learner's text
with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-three-models"
LANGS = ("en", "nl")

# the course's table: for each region, whether the rules of the union or the country as a whole have each feature, on
# 2 December 2026, as the course simplifies them; "rules from the executive" means rules made by a president or by
# ministries, not by a parliament
MODELS = {
    "EU": {"existing laws apply": True, "one broad AI law": True, "rules for generative AI": True,
           "labels on AI content": True, "register of AI systems": True, "rules from the executive": False},
    "US": {"existing laws apply": True, "one broad AI law": False, "rules for generative AI": False,
           "labels on AI content": False, "register of AI systems": False, "rules from the executive": True},
    "China": {"existing laws apply": True, "one broad AI law": False, "rules for generative AI": True,
              "labels on AI content": True, "register of AI systems": True, "rules from the executive": True},
}
REGIONS = ["EU", "US", "China"]
PAIRS = [("EU", "US"), ("EU", "China"), ("US", "China")]
# course-made generative AI services: offered to the public in China, able to sway public opinion, able to mobilize
# people
SERVICES = {
    "chat assistant": {"public": True, "opinion": True, "mobilizing": True},
    "news app abroad": {"public": False, "opinion": True, "mobilizing": False},
    "photo filter": {"public": True, "opinion": False, "mobilizing": False},
    "video feed": {"public": True, "opinion": True, "mobilizing": False},
    "group chat bot": {"public": True, "opinion": False, "mobilizing": True},
    "in-house coder": {"public": False, "opinion": False, "mobilizing": False},
    "chat app abroad": {"public": False, "opinion": True, "mobilizing": True},
}


def _ym(year: int, month: int) -> dict:
    return {"year": year, "month": month}


# rules of the three regions: when each was issued (signed or published) and when it applies
RULES = {
    "recommendation": {"region": "China", "issued": _ym(2021, 12), "applies": _ym(2022, 3)},
    "deep synthesis": {"region": "China", "issued": _ym(2022, 11), "applies": _ym(2023, 1)},
    "generative AI": {"region": "China", "issued": _ym(2023, 7), "applies": _ym(2023, 8)},
    "labels": {"region": "China", "issued": _ym(2025, 3), "applies": _ym(2025, 9)},
    "human-like AI": {"region": "China", "issued": _ym(2026, 4), "applies": _ym(2026, 7)},
    "AI Act bans": {"region": "EU", "issued": _ym(2024, 7), "applies": _ym(2025, 2)},
    "AI Act general-purpose": {"region": "EU", "issued": _ym(2024, 7), "applies": _ym(2025, 8)},
    "AI Act most rules": {"region": "EU", "issued": _ym(2024, 7), "applies": _ym(2026, 8)},
    "AI Act Annex III": {"region": "EU", "issued": _ym(2024, 7), "applies": _ym(2027, 12)},
    "AI Act Annex I": {"region": "EU", "issued": _ym(2024, 7), "applies": _ym(2028, 8)},
    "California SB 53": {"region": "US", "issued": _ym(2025, 9), "applies": _ym(2026, 1)},
    "Colorado SB 26-189": {"region": "US", "issued": _ym(2026, 5), "applies": _ym(2027, 1)},
}


# ======== the course's functions ======================================================================================

def agree(models, a, b):
    same = []
    for feature in models[a]:
        if models[a][feature] == models[b][feature]:
            same.append(feature)
    return same


def must_file(service):
    return service["public"] and (service["opinion"] or service["mobilizing"])


def months(start, end):
    years = end["year"] - start["year"]
    return 12 * years + end["month"] - start["month"]


def numbers() -> dict:
    """The numbers the lesson's texts use."""
    return {
        "agree": {f"{a}-{b}": agree(MODELS, a, b) for a, b in PAIRS},
        "must_file": [name for name, s in SERVICES.items() if must_file(s)],
        "months": {name: months(r["issued"], r["applies"]) for name, r in RULES.items()},
        "no_brackets": [name for name, s in SERVICES.items()
                        if (s["public"] and s["opinion"] or s["mobilizing"]) != must_file(s)],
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
        "title": "Three ways to regulate AI",
        "caption": "the rules of the union or the country, on 2 December 2026",
        "bands": [("EU: one broad law", [
                      "the AI Act of 2024 covers AI in every sector,",
                      "sorted by risk, and applies in steps up to 2028"]),
                  ("US: existing laws, orders and the states", [
                      "no broad federal law: laws it already had,",
                      "orders of the president, and laws of the states"]),
                  ("China: a rule for each technology", [
                      "recommendation 2022, deep synthesis 2023,",
                      "generative AI 2023: filing, labels, content rules"])],
        "alt": "Three ways to regulate AI, by the rules of the union or the country as a whole, on 2 December 2026. "
               "The EU: one broad law, the AI Act of 2024, which covers AI in every sector, sorted by risk, and applies "
               "in steps up to 2028. The US: no broad federal law, but laws it already had, orders of the president, "
               "and laws of the states. China: a rule for each technology, for recommendation algorithms in 2022, deep "
               "synthesis in 2023 and generative AI in 2023, with an algorithm filing, labels and rules for content.",
    },
    "nl": {
        "title": "Drie manieren om AI te reguleren",
        "caption": "de regels van de unie of het land, op 2 december 2026",
        "bands": [("EU: één brede wet", [
                      "de AI Act van 2024 dekt AI in elke sector, naar",
                      "risico ingedeeld, en geldt in stappen tot 2028"]),
                  ("VS: bestaande wetten, decreten en staten", [
                      "geen brede federale wet: bestaande wetten,",
                      "decreten van de president en wetten van staten"]),
                  ("China: een regel per technologie", [
                      "aanbevelingen 2022, deep synthesis 2023,",
                      "generatieve AI 2023: registratie, labels, inhoud"])],
        "alt": "Drie manieren om AI te reguleren, volgens de regels van de unie of het land als geheel, op 2 december "
               "2026. De EU: één brede wet, de AI Act van 2024; de wet dekt AI in elke sector, naar risico ingedeeld, "
               "en gaat in stappen tot 2028 gelden. De VS: geen brede federale wet, maar bestaande wetten, decreten van "
               "de president en wetten van de staten. China: een regel per technologie, voor aanbevelingsalgoritmes in "
               "2022, deep synthesis in 2023 en generatieve AI in 2023, met een algoritmeregistratie, labels en regels "
               "voor de inhoud.",
    },
}

_BTOP, _BGAP = 42.0, 7.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 9.0


def idea_picture(lang: str) -> str:
    """Three ways to regulate AI: a band for the EU, the US and China. Ink only."""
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
        "agree": {
            "title": "Your agreements between three regions",
            "intro": "A row for each feature of `C.MODELS`, with a filled square where a region has it, and a column "
                     "for each pair of regions, with a filled cell where the list that your `agree` gives for the "
                     "pair holds the feature.",
            "none": "Here comes a table of features and pairs, once `agree(models, a, b)` gives back a list.",
            "right": "Right: the EU and China agree on four of the six features, the US and China on three, and the "
                     "EU and the US on one only: that the laws they already had apply.",
            "off": "The dashed frames differ from what the course gives: each feature on which the two regions have "
                   "the same value, `True` or `False`.",
            "elsewhere": "Right for these three regions, but not for the other cases of the check. Does your function "
                         "compare the value of each feature for `a` with the value for `b`, whatever the dict holds?",
            "both": "Your cells are filled only where both regions have the feature. But the US and China agree where "
                    "neither has it too, such as one broad AI law. Does your condition hold when both values are "
                    "`False`?",
            "swapped": "Your cells are filled where the two regions differ. Which way round should the comparison "
                       "go?",
            "all": "Your function gives every feature for every pair, as if the three regions agree on everything. "
                   "Does your condition compare the values of the two regions?",
        },
        "must_file": {
            "title": "Your algorithm filings for seven services",
            "intro": "A row for each course-made service in `C.SERVICES`, with a filled square for each of "
                     "`\"public\"`, `\"opinion\"` and `\"mobilizing\"` that it has, and at the end what your "
                     "`must_file` gives.",
            "none": "Here comes a row for each service, once `must_file(service)` gives back `True` or `False`.",
            "right": "Right: three of the seven services must be filed. The news app abroad can sway opinion, but it "
                     "is not offered to the public in China, so the rules do not cover it; the photo filter is "
                     "public, but can do neither.",
            "off": "The dashed frames differ from what the course gives: `True` for a public service that can sway "
                   "opinion or mobilize people, and `False` for any other service.",
            "elsewhere": "Right for these services, but not for the other cases of the check. Does your condition ask "
                         "for a public service, and for one of the two capacities, whatever the service holds?",
            "brackets": "Your function files the chat app abroad as well, which is not offered to the public in "
                        "China. Python joins with `and` first: which part of your condition should Python work out "
                        "first?",
            "draft": "Your function files every service that can sway opinion or mobilize people, even the ones "
                     "abroad. Does your condition ask that the service is offered to the public in China?",
            "public": "Your function files every public service, even the photo filter, which can neither sway "
                      "opinion nor mobilize people. Does your condition look at `\"opinion\"` and `\"mobilizing\"` "
                      "as well?",
            "all": "Your function files only the services that can do both, and leaves out the video feed, which "
                   "can sway opinion. Is one of the two capacities enough?",
        },
        "months": {
            "title": "Your months from issued to applies",
            "intro": "A row for each rule in `C.RULES`, by region: the bar is what your `months` gives, from the "
                     "date the rule was issued to the date it applies.",
            "none": "Here comes a row for each rule, once `months(start, end)` gives back a number.",
            "right": "Right: each of China's five rules applied within half a year of being issued. The AI Act "
                     "applies in five steps, the last 49 months after it was published.",
            "off": "The dashed bars differ from what the course gives: the months between the two dates, counting "
                   "12 for each year between them.",
            "elsewhere": "Right for these rules, but not for the other cases of the check. Does your function work "
                         "for any two dates, in the same year or years apart?",
            "same_year": "Your bars are right for rules that were issued and applied in the same year, but the bans "
                         "of the AI Act get -5 months instead of 7. Does your function count the years in `years` "
                         "as well?",
            "one_each": "Your function counts each year as one month: the bans of the AI Act get -4 months instead "
                        "of 7. How many months does a year have?",
            "reversed": "Your function counts the months the wrong way round: from July to August 2023 gives -1. "
                        "Which month comes off which?",
        },
        "yours": {"agree": "yours: agree", "must_file": "yours: must_file", "months": "yours: months"},
        "count": "how many",
        "yes": "yes",
        "no": "no",
        "alt": {"agree": "Your agreements for each pair of regions: {rows}.",
                "must_file": "Your filings for each service: {rows}.",
                "months": "Your months for each rule: {rows}."},
        "nothing": "nothing",
    },
    "nl": {
        "agree": {
            "title": "Je overeenkomsten tussen drie regio's",
            "intro": "Een rij voor elke eigenschap van `C.MODELS`, met een gevuld vierkantje waar een regio de eigenschap "
                     "heeft, en een kolom voor elk paar regio's, met een gevuld vakje waar de lijst die je `agree` voor "
                     "het paar geeft de eigenschap bevat.",
            "none": "Hier komt een tabel van eigenschappen en paren, zodra `agree(models, a, b)` een lijst teruggeeft.",
            "right": "Goed: de EU en China zijn het eens over vier van de zes eigenschappen, de VS en China over drie, en "
                     "de EU en de VS over slechts één: dat de wetten die er al waren gelden.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: elke eigenschap waarbij de twee regio's "
                   "dezelfde waarde hebben, `True` of `False`.",
            "elsewhere": "Goed voor deze drie regio's, maar niet voor de andere gevallen van de check. Vergelijkt je "
                         "functie de waarde van elke eigenschap bij `a` met de waarde bij `b`, wat de dict ook bevat?",
            "both": "Je vakjes zijn alleen gevuld waar beide regio's de eigenschap hebben. Maar de VS en China zijn het "
                    "ook eens waar geen van beide de eigenschap heeft, zoals één brede wet voor AI. Geldt je voorwaarde als "
                    "beide waarden `False` zijn?",
            "swapped": "Je vakjes zijn gevuld waar de twee regio's verschillen. Welke kant moet de vergelijking op?",
            "all": "Je functie geeft elke eigenschap bij elk paar, alsof de drie regio's het over alles eens zijn. "
                   "Vergelijkt je voorwaarde de waarden van de twee regio's?",
        },
        "must_file": {
            "title": "Je algoritmeregistraties voor zeven diensten",
            "intro": "Een rij voor elke dienst in `C.SERVICES`, door de course bedacht, met een gevuld vierkantje "
                     "voor elk van `\"public\"`, `\"opinion\"` en `\"mobilizing\"` die de dienst heeft, en aan het "
                     "eind wat je `must_file` geeft.",
            "none": "Hier komt een rij voor elke dienst, zodra `must_file(service)` `True` of `False` teruggeeft.",
            "right": "Goed: drie van de zeven diensten moeten geregistreerd worden. De nieuwsapp in het buitenland kan "
                     "de publieke opinie sturen, maar wordt niet aan het publiek in China aangeboden, dus vallen de "
                     "regels niet op deze dienst; het fotofilter is openbaar, maar kan geen van beide.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: `True` bij een openbare dienst die de "
                   "publieke opinie kan sturen of mensen kan mobiliseren, en `False` bij elke andere dienst.",
            "elsewhere": "Goed voor deze diensten, maar niet voor de andere gevallen van de check. Vraagt je "
                         "voorwaarde om een openbare dienst, en om een van de twee vermogens, wat de dienst ook "
                         "bevat?",
            "brackets": "Je functie registreert ook de chatapp in het buitenland, en deze dienst wordt niet aan het "
                        "publiek in China aangeboden. Python verbindt eerst met `and`: welk deel van je voorwaarde "
                        "moet Python als eerste uitrekenen?",
            "draft": "Je functie registreert elke dienst die de publieke opinie kan sturen of mensen kan "
                     "mobiliseren, zelfs in het buitenland. Vraagt je voorwaarde of de dienst aan het publiek in "
                     "China wordt aangeboden?",
            "public": "Je functie registreert elke openbare dienst, zelfs het fotofilter, dat de publieke opinie niet "
                      "kan sturen en mensen niet kan mobiliseren. Kijkt je voorwaarde ook naar `\"opinion\"` en "
                      "`\"mobilizing\"`?",
            "all": "Je functie registreert alleen de diensten die allebei kunnen, en laat de videofeed weg, al kan de "
                   "videofeed de publieke opinie sturen. Is een van de twee vermogens genoeg?",
        },
        "months": {
            "title": "Je maanden van uitgifte tot gelding",
            "intro": "Een rij voor elke regel in `C.RULES`, per regio: de balk is wat je `months` geeft, van de datum "
                     "waarop de regel is uitgevaardigd tot de datum waarop de regel geldt.",
            "none": "Hier komt een rij voor elke regel, zodra `months(start, end)` een getal teruggeeft.",
            "right": "Goed: elk van de vijf regels van China gold binnen een half jaar na de uitgifte. De AI Act gaat "
                     "in vijf stappen gelden, de laatste 49 maanden na de publicatie.",
            "off": "De gestippelde balken wijken af van wat de course geeft: de maanden tussen de twee datums, met 12 "
                   "voor elk jaar ertussen.",
            "elsewhere": "Goed voor deze regels, maar niet voor de andere gevallen van de check. Werkt je functie bij "
                         "elke twee datums, in hetzelfde jaar of jaren uit elkaar?",
            "same_year": "Je balken kloppen bij regels die in hetzelfde jaar zijn uitgevaardigd en gingen gelden, terwijl "
                         "de verboden van de AI Act -5 maanden krijgen in plaats van 7. Telt je functie ook de jaren "
                         "in `years` mee?",
            "one_each": "Je functie telt elk jaar als één maand: de verboden van de AI Act krijgen -4 maanden in "
                        "plaats van 7. Hoeveel maanden heeft een jaar?",
            "reversed": "Je functie telt de maanden andersom: van juli tot augustus 2023 geeft -1. Welke maand gaat "
                        "van welke af?",
        },
        "yours": {"agree": "jouw antwoord: agree", "must_file": "jouw antwoord: must_file",
                  "months": "jouw antwoord: months"},
        "count": "hoeveel",
        "yes": "ja",
        "no": "nee",
        "alt": {"agree": "Je overeenkomsten voor elk paar regio's: {rows}.",
                "must_file": "Je registraties voor elke dienst: {rows}.",
                "months": "Je maanden voor elke regel: {rows}."},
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


def _cell(cx: float, top_: float, have: bool, should: bool, w: float = 26.0) -> list:
    """A cell of a grid: filled when the learner's list holds it, framed when that differs from the course."""
    pred, loss, ink, ink2, ink3 = _COLORS
    fill = ("var(--ea-pred-wash)" if have == should else "var(--ea-loss-wash)") if have else "none"
    stroke = (pred if have == should else loss) if have else ink3
    parts = [_rect(cx - w / 2, top_ + 1, w, 13, fill, stroke, rx=2)]
    if have != should:
        parts.append(_frame(cx - w / 2 - 3, top_ - 1, w + 6, 17))
    return parts


def _mark(cx: float, top_: float, on: bool) -> str:
    """A square of the course's table: filled in ink where a region or a service has the feature."""
    ink, ink3 = "var(--ea-ink-2)", "var(--ea-ink-3)"
    return _rect(cx - 5, top_ + 3, 10, 10, ink if on else "none", ink if on else ink3, rx=1.5)


_AROW, _AY0, _AXR, _ADR, _AXP, _ADP = 22.0, 46.0, 142.0, 22.0, 226.0, 42.0   # agree: rows, regions, pairs


def agree_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["agree"]
    fn = _fn(seen)
    got = {}
    for a, b in PAIRS:
        v = _STOPPED if fn is None else _call(lambda a=a, b=b: fn(copy.deepcopy(MODELS), a, b))
        if not isinstance(v, list):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[(a, b)] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for k, region in enumerate(REGIONS):
        parts.append(_t(_AXR + _ADR * k, 38, region, 8, 600, ink2, "middle"))
    for k, (a, b) in enumerate(PAIRS):
        parts += [_t(_AXP + _ADP * k, 27, a, 8, 600, ink2, "middle"), _t(_AXP + _ADP * k, 38, b, 8, 600, ink2,
                                                                          "middle")]
    features = list(MODELS["EU"])
    y = _AY0
    for feature in features:
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, feature, 8, 600, ink, font=_MONO)]
        for k, region in enumerate(REGIONS):
            parts.append(_mark(_AXR + _ADR * k, y, MODELS[region][feature]))
        y += _AROW
    for k, (a, b) in enumerate(PAIRS):
        want, mine = agree(MODELS, a, b), got[(a, b)]
        off = off or not check.same_value(mine, want)
        for i, feature in enumerate(features):
            parts += _cell(_AXP + _ADP * k, _AY0 + _AROW * i, feature in mine, feature in want, 30.0)
        parts.append(_t(_AXP + _ADP * k, y + 10, str(len(mine)), 9.5, 700, pred if len(mine) == len(want) else loss,
                        "middle"))
        alt_rows.append(f"{a} {b}: {', '.join(map(str, mine)) or words_['nothing']}")
    parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, words_["count"], 8.5, 600, ink2)]
    y += 16
    parts.insert(0, _t(322, 11, words_["yours"]["agree"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(check.same_value(got[(a, b)], [f for f in features if rule(MODELS[a][f], MODELS[b][f])])
                       for a, b in PAIRS)

        if like(lambda x, z: x and z):
            note = _note(w["both"], _LOSS_UI)
        elif like(lambda x, z: x != z):
            note = _note(w["swapped"], _LOSS_UI)
        elif like(lambda x, z: True):
            note = _note(w["all"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, agree):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["agree"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_FROW, _FY0, _FX0, _FDX, _FXR = 22.0, 46.0, 140.0, 49.0, 293.0   # must_file: rows, columns, the result
_KEYS = ("public", "opinion", "mobilizing")


def must_file_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["must_file"]
    fn = _fn(seen)
    got = {}
    for name, service in SERVICES.items():
        v = _STOPPED if fn is None else _call(lambda s=service: fn(copy.deepcopy(s)))
        if v is _STOPPED or v is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for j, key in enumerate(_KEYS):
        parts.append(_t(_FX0 + _FDX * j, 38, key, 8, 600, ink2, "middle", font=_MONO))
    parts.append(_t(_FXR, 38, "must_file", 8, 600, ink2, "middle", font=_MONO))
    y = _FY0
    for name, service in SERVICES.items():
        want, mine = must_file(service), got[name]
        right_ = mine is want
        off = off or not right_
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, name, 9, 700, ink)]
        for j, key in enumerate(_KEYS):
            parts.append(_mark(_FX0 + _FDX * j, y, service[key]))
        shown = words_["yes"] if mine is True else words_["no"] if mine is False else _short(repr(mine), 7)
        filled = mine is True
        parts += [_rect(_FXR - 17, y + 1, 34, 13, ("var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)")
                        if filled else "none", (pred if right_ else loss) if filled else ink3, rx=6),
                  _t(_FXR, y + 11, shown, 8.5, 700, pred if right_ else loss, "middle")]
        if not right_:
            parts.append(_frame(_FXR - 20, y - 1, 40, 17))
        alt_rows.append(f"{name}: {shown}")
        y += _FROW
    parts.insert(0, _t(322, 11, words_["yours"]["must_file"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(got[n] is rule(s) for n, s in SERVICES.items())

        if like(lambda s: s["public"] and s["opinion"] or s["mobilizing"]):
            note = _note(w["brackets"], _LOSS_UI)
        elif like(lambda s: s["opinion"] or s["mobilizing"]):
            note = _note(w["draft"], _LOSS_UI)
        elif like(lambda s: s["public"]):
            note = _note(w["public"], _LOSS_UI)
        elif like(lambda s: s["public"] and s["opinion"] and s["mobilizing"]):
            note = _note(w["all"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, must_file):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["must_file"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_MROW, _MHEAD, _MY0, _MX, _MW, _MMAX = 17.0, 18.0, 26.0, 132.0, 160.0, 50.0   # months: rows, bar x, width, top


def _mx(n: float) -> float:
    return _MX + _MW * max(0.0, min(n, _MMAX)) / _MMAX


def months_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["months"]
    fn = _fn(seen)
    got = {}
    for name, rule in RULES.items():
        v = None if fn is None else _number(_call(lambda r=rule: fn(copy.deepcopy(r["issued"]),
                                                                    copy.deepcopy(r["applies"]))))
        if v is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _MY0
    for n in (0, 12, 24, 36, 48):
        parts += [_t(_mx(n), y, str(n), 8, 500, ink3, "middle")]
    y += 4
    for region in ("China", "EU", "US"):
        parts += [_line(8, y + 2, 322, y + 2, ink3, 0.5), _t(8, y + 14, region, 9.5, 700, ink)]
        y += _MHEAD
        for name, rule in RULES.items():
            if rule["region"] != region:
                continue
            want, mine = months(rule["issued"], rule["applies"]), got[name]
            right_ = abs(mine - want) < 1e-9
            off = off or not right_
            parts += [_t(16, y + 10, name, 8.5, 500, ink2),
                      _rect(_MX, y + 3, _mx(mine) - _MX, 9, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                            pred if right_ else loss, "" if right_ else "3 2", rx=2)]
            shown = f"{mine:g}"
            parts.append(_t(max(_mx(mine), _MX) + 4, y + 11, shown, 8.5, 700, pred if right_ else loss))
            if not right_:
                parts.append(_frame(_MX - 2, y + 1, max(_mx(mine) - _MX, 0.0) + 4, 13))
            alt_rows.append(f"{name}: {shown}")
            y += _MROW
    parts.insert(0, _t(322, 11, words_["yours"]["months"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule_) -> bool:
            return all(abs(got[n] - rule_(r["issued"], r["applies"])) < 1e-9 for n, r in RULES.items())

        if like(lambda s, e: e["month"] - s["month"]):
            note = _note(w["same_year"], _LOSS_UI)
        elif like(lambda s, e: e["year"] - s["year"] + e["month"] - s["month"]):
            note = _note(w["one_each"], _LOSS_UI)
        elif like(lambda s, e: 12 * (e["year"] - s["year"]) + s["month"] - e["month"]):
            note = _note(w["reversed"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, months):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["months"].format(rows="; ".join(alt_rows))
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
    """A value of the lesson's, written in the check's messages by its name, such as C.SERVICES["video feed"]; the
    learner's function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


def _dated(year: int, month: int) -> Named:
    """A date as the check writes it, with double quotes: {"year": 2023, "month": 7}."""
    return Named({"year": year, "month": month}, f'{{"year": {year}, "month": {month}}}')


_MODELS = Named(MODELS, "C.MODELS")
_SERVICE = {name: Named(service, f'C.SERVICES["{name}"]') for name, service in SERVICES.items()}
# two made-up regions, with a feature that neither has
_AB = Named({"A": {"fines": True, "labels": False, "register": False},
             "B": {"fines": True, "labels": True, "register": False}},
            '{"A": {"fines": True, "labels": False, "register": False}, '
            '"B": {"fines": True, "labels": True, "register": False}}')
# a service that can mobilize people, and is not offered to the public in China
_ONLY_MOBILIZING = Named({"public": False, "opinion": False, "mobilizing": True},
                         '{"public": False, "opinion": False, "mobilizing": True}')


# exercise 1: agree, the features on which two regions have the same value
def _ag(fill: str) -> str:
    return (f"def agree(models, a, b):\n    same = []\n    for feature in models[a]:\n        if {fill}:\n"
            "            same.append(feature)\n    return same\n")


_AG_START = _ag("...")
_AG = _ag("models[a][feature] == models[b][feature]")
_AG_BOTH = _ag("models[a][feature] and models[b][feature]")
_AG_SWAPPED = _ag("models[a][feature] != models[b][feature]")
_AG_WHOLE = _ag("models[a] == models[b]")
_AG_IN = _ag("feature in models[b]")
_AG_QUOTED = _ag('models["a"][feature] == models["b"][feature]')

# exercise 2: must_file, whether a service needs an algorithm filing
def _mf(fill: str) -> str:
    return f"def must_file(service):\n    return {fill}\n"


_MF_START = _mf("...")
_MF = _mf('service["public"] and (service["opinion"] or service["mobilizing"])')
_MF_BRACKETS = _mf('service["public"] and service["opinion"] or service["mobilizing"]')
_MF_DRAFT = _mf('service["opinion"] or service["mobilizing"]')
_MF_PUBLIC = _mf('service["public"]')
_MF_ALL = _mf('service["public"] and service["opinion"] and service["mobilizing"]')
_MF_ANY = _mf('service["public"] or service["opinion"] or service["mobilizing"]')
_MF_BARE = _mf("service[public] and (service[opinion] or service[mobilizing])")

# exercise 3: months, the months between two dates
def _mo(fill: str) -> str:
    return f'def months(start, end):\n    years = end["year"] - start["year"]\n    return {fill}\n'


_MO_START = _mo("...")
_MO = _mo('12 * years + end["month"] - start["month"]')
_MO_RETURN = '    return 12 * years + end["month"] - start["month"]\n'
_MO_SAME = _mo('end["month"] - start["month"]')
_MO_ONE = _mo('years + end["month"] - start["month"]')
_MO_YEARS = _mo("12 * years")
_MO_REVERSED = _mo('12 * years + start["month"] - end["month"]')
_MO_BARE = _mo("12 * years + end[month] - start[month]")

# In the visible cases of agree, no feature is False for both regions, so that asking whether both have it, with and,
# gives the same; the hidden cases have features that neither region has. In the visible cases of must_file, the
# service is public with both capacities, or not public and not mobilizing, so that leaving out the brackets gives the
# same; the hidden cases have a service abroad that can mobilize. In the visible cases of months, both dates fall in
# the same year, so that the difference of the months alone gives the same; the hidden cases span years.


def _quoted_key(word: str):
    """A KeyError from the text of a name, such as "a", instead of the value in the name."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and str(e).strip("'\"") == word
    return test


def _unknown(e: BaseException) -> bool:
    """A NameError from a name that the function does not have, such as public or month."""
    return isinstance(e, NameError)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "agree": FunctionBox(
        name="agree",
        function="agree",
        start=_AG_START,
        solution=_AG,
        visible=[(_MODELS, "EU", "China"), (_MODELS, "EU", "US")],
        hidden=[(_MODELS, "US", "China"), (_MODELS, "China", "US"), (_MODELS, "US", "EU"), (_MODELS, "EU", "EU"),
                (_MODELS, "China", "EU"), (_AB, "A", "B")],
        show=_shown,
        first=[_DOTS],
        picture=agree_picture,
        mistakes=[
            Mistake("quoted", error=_quoted_key("a"),
                    en="With `{call}`, your function stops with a `KeyError`: with quotes, `\"a\"` is the piece of "
                       "text a, and no region has that name. How do you use the region in the name `a`?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: met aanhalingstekens is `\"a\"` het stuk "
                       "tekst a, en geen regio heeft deze naam. Hoe gebruik je de regio in de naam `a`?"),
            Mistake("swapped", wrong=_AG_SWAPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the features on "
                       "which the two regions differ. Which way round should the comparison go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de eigenschappen waarbij "
                       "de twee regio's verschillen. Welke kant moet de vergelijking op?"),
            Mistake("whole", wrong=_AG_WHOLE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition compares the whole dicts "
                       "of the two regions, which are the same only for a region with itself. How do you look at "
                       "one feature of each?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde vergelijkt de hele dicts "
                       "van de twee regio's, en deze zijn alleen gelijk bij een regio met zichzelf. Hoe kijk je naar "
                       "één eigenschap van elke regio?"),
            Mistake("in-dict", wrong=_AG_IN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: every feature is a key of each region, "
                       "so your condition is always `True`. How do you look at the value of the feature?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elke eigenschap is een key van elke regio, "
                       "dus is je voorwaarde altijd `True`. Hoe kijk je naar de waarde van de eigenschap?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when regions `a` and `b` have the same "
                            "value for `feature`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de regio's `a` en `b` dezelfde "
                            "waarde hebben voor `feature`."},
            "arguments": _args_text("models, a, b", {"en": "the table and two regions",
                                                     "nl": "de tabel en twee regio's"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "regions `a` and `b` have the same value for `feature`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als de "
                            "regio's `a` en `b` dezelfde waarde hebben voor `feature`?"},
            "almost": {"en": "Right for the EU with China and with the US. But `{call}` gives `{got}`, and it should "
                             "give `{want}`. Does your condition hold when both regions have `False` for the "
                             "feature?",
                       "nl": "Goed voor de EU met China en met de VS. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Geldt je voorwaarde als beide regio's `False` hebben bij de "
                             "eigenschap?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two regions agree the most?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee regio's zijn het het meest "
                              "eens?"},
        },
    ),
    "must_file": FunctionBox(
        name="must_file",
        function="must_file",
        start=_MF_START,
        solution=_MF,
        visible=[(_SERVICE["chat assistant"],), (_SERVICE["news app abroad"],)],
        hidden=[(_SERVICE["video feed"],), (_SERVICE["group chat bot"],), (_SERVICE["photo filter"],),
                (_SERVICE["in-house coder"],), (_SERVICE["chat app abroad"],), (_ONLY_MOBILIZING,)],
        show=_shown,
        first=[_DOTS],
        picture=must_file_picture,
        mistakes=[
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `public` is a name "
                       "that your function does not have. How do you write a key of a dict as a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `public` een "
                       "naam die je functie niet heeft. Hoe schrijf je een key van een dict als stuk tekst?"),
            Mistake("draft", wrong=_MF_DRAFT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function files every service that "
                       "can sway opinion or mobilize people, even one that is not offered to the public in China. "
                       "What else must hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie registreert elke dienst die de "
                       "publieke opinie kan sturen of mensen kan mobiliseren, zelfs een dienst die niet aan het "
                       "publiek in China wordt aangeboden. Wat moet er nog meer gelden?"),
            Mistake("public", wrong=_MF_PUBLIC,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function files every public "
                       "service, even one that can neither sway opinion nor mobilize people. What else must hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie registreert elke openbare "
                       "dienst, zelfs een dienst die de publieke opinie niet kan sturen en mensen niet kan "
                       "mobiliseren. Wat moet er nog meer gelden?"),
            Mistake("all", wrong=_MF_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks for both capacities, "
                       "and one of the two is enough. Which word joins two conditions of which one is enough?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt om beide vermogens, en "
                       "een van de twee is genoeg. Welk woord verbindt twee voorwaarden waarvan er één genoeg is?"),
            Mistake("any", wrong=_MF_ANY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, any one of the three "
                       "is enough, even a service abroad. Which of the three must always hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde is elk van de drie "
                       "genoeg, zelfs bij een dienst in het buitenland. Welke van de drie moet altijd gelden?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `service` is public and can sway "
                            "opinion or mobilize people.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `service` openbaar is en de "
                            "publieke opinie kan sturen of mensen kan mobiliseren."},
            "arguments": _args_text("service", {"en": "one service", "nl": "één dienst"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "`service` is public and can sway opinion or mobilize people?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als `service` "
                            "openbaar is en de publieke opinie kan sturen of mensen kan mobiliseren?"},
            "almost": {"en": "Right for the chat assistant and the news app abroad. But `{call}` gives `{got}`, and "
                             "it should give `{want}`. Python joins with `and` first: does your condition always ask "
                             "for a public service?",
                       "nl": "Goed voor de chatassistent en de nieuwsapp in het buitenland. Maar `{call}` geeft "
                             "`{got}`, en het moet `{want}` zijn. Python verbindt eerst met `and`: vraagt je "
                             "voorwaarde altijd om een openbare dienst?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which services can sway opinion, and still "
                              "need no filing?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke diensten kunnen de publieke opinie "
                              "sturen, en hoeven toch niet geregistreerd te worden?"},
        },
    ),
    "months": FunctionBox(
        name="months",
        function="months",
        start=_MO_START,
        solution=_MO,
        visible=[(_dated(2023, 7), _dated(2023, 8)), (_dated(2025, 3), _dated(2025, 9))],
        hidden=[(_dated(2024, 7), _dated(2025, 2)), (_dated(2024, 7), _dated(2026, 8)),
                (_dated(2022, 11), _dated(2023, 1)), (_dated(2021, 12), _dated(2022, 3)),
                (_dated(2024, 7), _dated(2028, 8)), (_dated(2026, 5), _dated(2026, 5))],
        show=_shown,
        first=[_DOTS],
        picture=months_picture,
        mistakes=[
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `month` is a name "
                       "that your function does not have. How do you write a key of a dict as a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `month` een "
                       "naam die je functie niet heeft. Hoe schrijf je een key van een dict als stuk tekst?"),
            Mistake("one-each", wrong=_MO_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts each year between "
                       "the dates as one month. How many months does a year have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elk jaar tussen de datums "
                       "als één maand. Hoeveel maanden heeft een jaar?"),
            Mistake("years-only", wrong=_MO_YEARS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the months of the "
                       "years, but not the months within the year. What do `end[\"month\"]` and "
                       "`start[\"month\"]` add?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de maanden van de jaren, "
                       "maar niet de maanden binnen het jaar. Wat voegen `end[\"month\"]` en `start[\"month\"]` "
                       "toe?"),
            Mistake("reversed", wrong=_MO_REVERSED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function takes the month of `end` "
                       "off the month of `start`. Which month comes off which?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie haalt de maand van `end` van de "
                       "maand van `start` af. Welke maand gaat van welke af?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of months from `start` to `end`, using `years`.",
                      "nl": "Vervang de `...` door het aantal maanden van `start` tot `end`, met `years`."},
            "arguments": _args_text("start, end", {"en": "two dates", "nl": "twee datums"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give the number "
                            "of months from `start` to `end`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie het aantal maanden "
                            "van `start` tot `end`?"},
            "almost": {"en": "Right for two dates in the same year. But `{call}` gives `{got}`, and it should give "
                             "`{want}`. Does your function count the months of the years between the two dates?",
                       "nl": "Goed voor twee datums in hetzelfde jaar. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Telt je functie de maanden van de jaren tussen de twee datums mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which region's rules applied fastest, and "
                              "which rule waits the longest?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: de regels van welke regio gingen het "
                              "snelst gelden, en welke regel wacht het langst?"},
        },
    ),
}

REQUIRED = ["agree", "must_file", "months", "basis"]

CASES = [
    ("agree", _AG_START, "empty", None),
    ("agree", "", "empty", None),
    ("agree", _AG, "correct", None),
    ("agree", _ag("models[b][feature] == models[a][feature]"), "correct", None),
    ("agree", _ag("not models[a][feature] != models[b][feature]"), "correct", None),
    ("agree", _AG_BOTH, "almost", None),
    ("agree", _AG_SWAPPED, "wrong", "swapped"),
    ("agree", _AG_WHOLE, "wrong", "whole"),
    ("agree", _AG_IN, "wrong", "in-dict"),
    ("agree", _ag("models[a][feature] == models[b][feature] and feature != \"existing laws apply\""), "wrong", None),
    ("agree", _AG_QUOTED, "error", "quoted"),
    ("agree", _ag("models[a][feature] == models[b][feature])"), "error", None),
    ("agree", _AG.replace("def agree(models, a, b):", "def agree(models, a):"), "error", "arguments"),
    ("agree", _AG.replace("    return same\n", "    if a == \"none\":\n        return same\n"), "wrong", "unreached"),
    ("agree", _AG.replace("    return same\n", "    answer = same\n"), "wrong", "no-return"),
    ("agree", _AG.replace("    return same\n", "    print(same)\n"), "wrong", "prints"),
    ("agree", _AG + "    more = ...\n", "wrong", "dots-left"),
    ("agree", "x = 1\n", "wrong", "no-function"),
    ("must_file", _MF_START, "empty", None),
    ("must_file", "", "empty", None),
    ("must_file", _MF, "correct", None),
    ("must_file", _mf('(service["opinion"] or service["mobilizing"]) and service["public"]'), "correct", None),
    ("must_file", _mf('service["public"] and service["opinion"] or service["public"] and service["mobilizing"]'),
     "correct", None),
    ("must_file", _MF_BRACKETS, "almost", None),
    ("must_file", _MF_DRAFT, "wrong", "draft"),
    ("must_file", _MF_PUBLIC, "wrong", "public"),
    ("must_file", _MF_ALL, "wrong", "all"),
    ("must_file", _MF_ANY, "wrong", "any"),
    ("must_file", _mf('not service["public"]'), "wrong", None),
    ("must_file", _MF_BARE, "error", "bare"),
    ("must_file", _mf('service["public"] and (service["opinion"] or service["mobilizing"]))'), "error", None),
    ("must_file", _MF.replace("def must_file(service):", "def must_file():"), "error", "arguments"),
    ("must_file", _MF.replace("    return ", "    if service == 0:\n        return "), "wrong", "unreached"),
    ("must_file", _MF.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("must_file", _MF.replace("    return ", "    print(").replace('"])\n', '"]))\n'), "wrong", "prints"),
    ("must_file", _MF + "    more = ...\n", "wrong", "dots-left"),
    ("must_file", "x = 1\n", "wrong", "no-function"),
    ("months", _MO_START, "empty", None),
    ("months", "", "empty", None),
    ("months", _MO, "correct", None),
    ("months", _mo('years * 12 + (end["month"] - start["month"])'), "correct", None),
    ("months", _mo('12 * (end["year"] - start["year"]) + end["month"] - start["month"]'), "correct", None),
    ("months", _MO_SAME, "almost", None),
    ("months", _MO_ONE, "wrong", "one-each"),
    ("months", _MO_YEARS, "wrong", "years-only"),
    ("months", _MO_REVERSED, "wrong", "reversed"),
    ("months", _mo('12 * years + end["month"] - start["month"] + 1'), "wrong", None),
    ("months", _MO_BARE, "error", "bare"),
    ("months", _mo('12 * years + end["month"] - start["month"])'), "error", None),
    ("months", _MO.replace("def months(start, end):", "def months(start):"), "error", "arguments"),
    ("months", _MO.replace(_MO_RETURN, "    if years == 99:\n    " + _MO_RETURN), "wrong", "unreached"),
    ("months", _MO.replace(_MO_RETURN, '    answer = 12 * years + end["month"] - start["month"]\n'), "wrong",
     "no-return"),
    ("months", _MO.replace(_MO_RETURN, '    print(12 * years + end["month"] - start["month"])\n'), "wrong",
     "prints"),
    ("months", _MO + "    more = ...\n", "wrong", "dots-left"),
    ("months", "x = 1\n", "wrong", "no-function"),
]
