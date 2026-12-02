"""Checks of the lesson law-other-countries: regulators gives the UK regulators that oversee an AI system, each once;
needs_representative gives whether a company, made up by the course, must appoint a domestic representative under
South Korea's AI Basic Act; share_done gives the share of the applicable process checks that a system passed for one
principle of AI Verify.

Sources, read on 2 December 2026. This lesson is not legal advice; the course paraphrases the sources.
- Department for Science, Innovation and Technology, A pro-innovation approach to AI regulation, 29 March 2023,
  https://www.gov.uk/government/publications/ai-regulation-a-pro-innovation-approach/white-paper: five principles,
  safety, security and robustness; appropriate transparency and explainability; fairness; accountability and
  governance; contestability and redress; "the principles will be issued on a non-statutory basis and implemented by
  existing regulators".
- CMS, 30 April 2026, https://cms.law/en/int/expert-guides/ai-regulation-scanner/uk: "There is currently
  no dedicated AI law in force in the United Kingdom"; regulators such as the ICO, FCA, MHRA, Ofcom, CMA, Ofgem and HSE
  apply the principles in their sectors.
- IAPP, 14 May 2026, https://iapp.org/news/a/king-s-speech-signals-diffuse-uk-digital-policy-agenda-but-no-ai-bill:
  the King's Speech of 13 May 2026 had no AI bill.
- GOV.UK, 14 February 2025,
  https://www.gov.uk/government/news/tackling-ai-security-risks-to-unleash-growth-and-deliver-plan-for-change: the AI
  Safety Institute becomes the AI Security Institute, on "serious AI risks with security implications"; "It will not
  focus on bias or freedom of speech."
- Gowling WLG, https://gowlingwlg.com/en-ca/insights-resources/articles/2024/bill-c27-timeline-of-developments: Bill
  C-27, with the Artificial Intelligence and Data Act (AIDA) as its third part, introduced on 16 June 2022, studied in
  committee from September 2023 until the spring of 2024; Parliament was prorogued on 6 January 2025, and "Bill C-27
  died at the time of prorogation along with all other legislation on the Order Paper". Torys, 16 January 2025,
  https://www.torys.com/en/our-latest-thinking/publications/2025/01/the-canadian-privacy-and-ai-landscape-without-bill-c-27:
  Quebec's privacy law, Law 25, and Ontario's laws on AI in the public sector and in hiring.
- Government of Canada, 5 June 2026,
  https://www.canada.ca/en/innovation-science-economic-development/news/2026/06/minister-solomon-highlights-canadas-national-artificial-intelligence.html,
  and Baker McKenzie, June 2026,
  https://www.bakermckenzie.com/en/insight/publications/2026/06/canada-federal-government-releases-refreshed-national-ai-strategy:
  Canada's National Artificial Intelligence Strategy, AI for All, announced on 4 June 2026, with Evan Solomon as
  Minister of Artificial Intelligence and Digital Innovation; "legislative intervention by the government on select
  issues" rather than "national comprehensive AI legislation".
- Future of Privacy Forum, https://fpf.org/blog/understanding-japans-ai-promotion-act/, White & Case,
  https://www.whitecase.com/insight-alert/japans-first-ai-legislation-becomes-law-focus-promoting-research-and-development-no,
  and Bird & Bird,
  https://cm.twobirds.com/en/insights/2025/japan/japan's-ai-governance-major-government-steps-since-the-ai-act: Japan's
  AI Promotion Act, passed by
  the Diet on 28 May 2025, mostly in effect from 4 June 2025 and fully from 1 September 2025; an AI Strategic
  Headquarters led by the Prime Minister with all ministers; businesses only "endeavor to cooperate" with the
  government; the act "contains no explicit penalties"; the government can gather information, look into cases that
  harm people's rights and "provide guidance or advice"; an AI Basic Plan approved on 23 December 2025.
- Foley & Lardner, January 2025,
  https://www.foley.com/insights/publications/2025/01/south-korea-national-assembly-passes-new-ai-bill/: the National
  Assembly passed the AI Basic Act on 26 December 2024. Cooley, 27 January 2026,
  https://www.cooley.com/news/insight/2026/2026-01-27-south-koreas-ai-basic-act-overview-and-key-takeaways, and the International
  Trade Administration, 29 May 2026,
  https://www.trade.gov/market-intelligence/south-korea-ai-basic-act: in effect from 22 January 2026
  with its Enforcement Decree; high-impact AI "significantly affects human life, safety or fundamental rights", in
  sectors such as health care, energy, transport, hiring and biometric analysis, with duties of risk management,
  explanation, user protection, human oversight and documentation; notice in advance that a product uses generative or
  high-impact AI, and labels on generated output; high-performance AI, trained with at least 10^26 floating-point
  operations; a domestic representative for a foreign company without an address or office in Korea that has revenues
  above 1 trillion won in the year before, revenues from AI services above 10 billion won, or "Average daily users in
  Korea exceeding one million users" over the last three months of the year; fines of up to 30 million won, about 21,000
  dollars; a grace period of at least one year in 2026, with fines "generally deferred" except in cases of serious
  social harm; the Ministry of Science and ICT enforces it.
- AI Verify Foundation, https://aiverifyfoundation.sg/tools/ai-verify-testing-framework/: AI Verify, launched by the
  IMDA and the PDPC on 25 May 2022 "as a Minimum Viable Product (MVP) for international pilot and feedback", made open
  source on 7 June 2023 and updated for generative AI on 29 May 2025; "11 internationally recognised AI governance
  principles"; technical tests where they apply, and process checks "validated by documentary evidence".

REGULATORS is the course's choice of eleven sectors and the UK regulator of each; SYSTEMS are made up by the course,
each with the sectors where it is used. COMPANIES are made up by the course, with revenues in billions of won. REPORT is
a report that the course made up: for each of the 11 principles, the answers to its process checks, simplified to
"yes", "no" or "n/a" (not applicable). The course shortens two principles to "Human Agency and Oversight" and
"Inclusive Growth". The pictures show the learner's text with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-other-countries"
LANGS = ("en", "nl")

# the course's choice of eleven sectors, and the UK regulator that oversees each
REGULATORS = {
    "personal data": "ICO",
    "banking": "FCA",
    "insurance": "FCA",
    "medicines": "MHRA",
    "medical devices": "MHRA",
    "online safety": "Ofcom",
    "broadcasting": "Ofcom",
    "consumers": "CMA",
    "competition": "CMA",
    "energy": "Ofgem",
    "workplace safety": "HSE",
}
# the UK regulators in REGULATORS, in the order of the picture
UK = ["ICO", "FCA", "MHRA", "Ofcom", "CMA", "Ofgem", "HSE"]
# AI systems made up by the course, each with the sectors where it is used
SYSTEMS = {
    "loan chatbot": ["banking", "personal data", "consumers"],
    "scan reader": ["medical devices", "personal data"],
    "feed ranker": ["online safety", "personal data", "competition"],
    "claims checker": ["insurance", "personal data", "banking"],
    "grid forecaster": ["energy"],
    "robot arm": ["workplace safety"],
    "pharmacy helper": ["medicines", "medical devices", "consumers", "personal data"],
    "news picker": ["broadcasting", "online safety", "personal data"],
}
# companies made up by the course: an office in Korea or not, revenues in the year before and revenues from AI services,
# both in billions of won, and the average number of daily users in Korea
COMPANIES = {
    "search giant": {"office": False, "revenue": 250000, "ai_revenue": 900, "users": 3000000},
    "photo app": {"office": False, "revenue": 80, "ai_revenue": 40, "users": 300000},
    "game studio": {"office": False, "revenue": 600, "ai_revenue": 2, "users": 1500000},
    "cloud seller": {"office": False, "revenue": 5000, "ai_revenue": 6, "users": 50000},
    "small startup": {"office": False, "revenue": 3, "ai_revenue": 1, "users": 20000},
    "translation site": {"office": False, "revenue": 20, "ai_revenue": 8, "users": 400000},
    "local bank": {"office": True, "revenue": 9000, "ai_revenue": 15, "users": 2000000},
    "car maker": {"office": True, "revenue": 50000, "ai_revenue": 3, "users": 100000},
}
# a made-up report of AI Verify: for each of the 11 principles, the answers to its process checks
REPORT = {
    "Transparency": ["yes", "yes", "no"],
    "Explainability": ["yes", "n/a", "no", "no"],
    "Reproducibility": ["yes", "yes", "yes", "n/a"],
    "Safety": ["yes", "no"],
    "Security": ["yes", "yes", "no", "n/a", "yes"],
    "Robustness": ["no", "yes", "n/a"],
    "Fairness": ["yes", "no", "no", "yes"],
    "Data Governance": ["yes", "yes"],
    "Accountability": ["yes", "yes", "yes", "no"],
    "Human Agency and Oversight": ["yes", "n/a", "n/a", "yes"],
    "Inclusive Growth": ["n/a", "yes", "no"],
}


# ======== the course's functions ======================================================================================

def regulators(sectors, table):
    found = []
    for sector in sectors:
        regulator = table[sector]
        if regulator not in found:
            found.append(regulator)
    return found


def needs_representative(company):
    big = company["revenue"] > 1000
    ai = company["ai_revenue"] > 10
    many = company["users"] > 1000000
    return not company["office"] and (big or ai or many)


def share_done(answers):
    done = answers.count("yes")
    applicable = 0
    for answer in answers:
        if answer != "n/a":
            applicable = applicable + 1
    return done / applicable


def numbers() -> dict:
    """The numbers the lesson's texts use."""
    found = {name: regulators(sectors, REGULATORS) for name, sectors in SYSTEMS.items()}
    shares = {p: share_done(a) for p, a in REPORT.items()}
    return {
        "found": found,
        "ico": sum("ICO" in f for f in found.values()),
        "most": max(len(f) for f in found.values()),
        "repeats": [n for n, s in SYSTEMS.items() if len(found[n]) < len(s)],
        "representative": [n for n, c in COMPANIES.items() if needs_representative(c)],
        "shares": shares,
        "full": [p for p, s in shares.items() if s == 1.0],
        "lowest": min(shares, key=shares.get),
        "na": sum(a.count("n/a") for a in REPORT.values()),
        "checks": sum(len(a) for a in REPORT.values()),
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
        "title": "Five countries, five kinds of AI rules",
        "caption": "the main AI rules of each country, on 2 December 2026",
        "bands": [("United Kingdom: no AI law, existing regulators", [
                      "five principles of 2023, applied by regulators such as",
                      "the ICO, FCA, Ofcom and CMA, each in its own sector"]),
                  ("Canada: the AI bill died in January 2025", [
                      "AIDA was part of Bill C-27; the AI strategy of June 2026",
                      "brings plans and money, not one broad AI law"]),
                  ("Japan: the AI Promotion Act of 2025", [
                      "a law to promote AI, with a headquarters led by the",
                      "Prime Minister; it sets no fines"]),
                  ("South Korea: the AI Basic Act, from 22 January 2026", [
                      "duties for high-impact and generative AI, fines up to",
                      "30 million won, and at least a year of grace"]),
                  ("Singapore: AI Verify, a toolkit to test", [
                      "11 principles, technical tests and process checks;",
                      "companies use it of their own accord"])],
        "alt": "Five countries, five kinds of AI rules, on 2 December 2026. United Kingdom: no AI law; five principles "
               "of 2023, applied by existing regulators such as the ICO, FCA, Ofcom and CMA, each in its own sector. "
               "Canada: the AI bill, AIDA, part of Bill C-27, died in January 2025; the AI strategy of June 2026 "
               "brings plans and money, not one broad AI law. Japan: the AI Promotion Act of 2025, a law to promote "
               "AI, with a headquarters led by the Prime Minister; it sets no fines. South Korea: the AI Basic Act, in "
               "effect from 22 January 2026, with duties for high-impact and generative AI, fines up to 30 million "
               "won, and at least a year of grace. Singapore: AI Verify, a toolkit to test systems against 11 "
               "principles with technical tests and process checks, which companies use of their own accord.",
    },
    "nl": {
        "title": "Vijf landen, vijf soorten AI-regels",
        "caption": "de belangrijkste AI-regels per land, op 2 december 2026",
        "bands": [("Verenigd Koninkrijk: bestaande toezichthouders", [
                      "vijf principes uit 2023, toegepast door toezichthouders",
                      "zoals ICO, FCA, Ofcom en CMA, elk in de eigen sector"]),
                  ("Canada: het wetsvoorstel stierf in januari 2025", [
                      "AIDA hoorde bij Bill C-27; de AI-strategie van juni 2026",
                      "brengt plannen en geld, geen brede wet voor AI"]),
                  ("Japan: de AI Promotion Act van 2025", [
                      "een wet om AI te bevorderen, met een hoofdkwartier",
                      "onder leiding van de premier; zonder boetes"]),
                  ("Zuid-Korea: de AI Basic Act, vanaf 22 januari 2026", [
                      "plichten voor high-impact en generatieve AI, boetes tot",
                      "30 miljoen won, met minstens een jaar respijt"]),
                  ("Singapore: AI Verify, een toolkit om te testen", [
                      "11 principes, technische tests en procescontroles;",
                      "bedrijven gebruiken AI Verify vrijwillig"])],
        "alt": "Vijf landen, vijf soorten AI-regels, op 2 december 2026. Verenigd Koninkrijk: geen aparte wet voor AI; "
               "vijf principes uit 2023, toegepast door bestaande toezichthouders zoals ICO, FCA, Ofcom en CMA, elk "
               "in de eigen sector. Canada: het wetsvoorstel voor AI, AIDA, onderdeel van Bill C-27, stierf in "
               "januari 2025; de AI-strategie van juni 2026 brengt plannen en geld, geen brede wet voor AI. Japan: de "
               "AI Promotion Act van 2025, een wet om AI te bevorderen, met een hoofdkwartier onder leiding van de "
               "premier, zonder boetes. Zuid-Korea: de AI Basic Act, van kracht sinds 22 januari 2026, met plichten "
               "voor high-impact en generatieve AI, boetes tot 30 miljoen won en minstens een jaar respijt. "
               "Singapore: AI Verify, een toolkit om systemen te testen aan 11 principes met technische tests en "
               "procescontroles, vrijwillig te gebruiken door bedrijven.",
    },
}

_BTOP, _BGAP = 42.0, 7.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 9.0


def idea_picture(lang: str) -> str:
    """Five countries, five kinds of AI rules: a band for each country. Ink only."""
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
        "regulators": {
            "title": "Your UK regulators per system",
            "intro": "A row for each system in `C.SYSTEMS`, and a column for each regulator, with a filled cell where "
                     "the list that your `regulators` gives holds the regulator. The last column counts the names in "
                     "your list.",
            "none": "Here comes a row for each system, once `regulators(sectors, table)` gives back a list.",
            "right": "Right: the ICO oversees six of the eight systems, since six use personal data, and no system "
                     "answers to more than three regulators. The claims checker, the pharmacy helper and the news "
                     "picker each have two sectors with the same regulator.",
            "off": "The dashed frames differ from what the course gives: the regulator of each sector in `sectors`, "
                   "each once, in the order of the sectors.",
            "elsewhere": "Right for these eight systems, but not in the other cases of the check. Does your function "
                         "work for any list of sectors?",
            "twice": "Your counts are too high for the claims checker, the pharmacy helper and the news picker: your "
                     "list names a regulator twice when two sectors share it. Does your condition look at `found`?",
            "empty": "Your lists stay empty: a regulator gets added only when it is already in `found`, and at the "
                     "start, `found` is empty. Which way round should the condition go?",
        },
        "needs_representative": {
            "title": "Your representatives in Korea",
            "intro": "A row for each company in `C.COMPANIES`, with a dot under `big`, `ai` and `many` where the "
                     "start code's threshold holds, and under office where the company has an office in Korea. The "
                     "last column is filled where your `needs_representative` gives `True`.",
            "none": "Here comes a row for each company, once `needs_representative(company)` gives back `True` or "
                    "`False`.",
            "right": "Right: four of the eight companies must appoint a representative in Korea, and each of the four "
                     "meets one or more of the three thresholds. The local bank and the car maker meet thresholds as "
                     "well, but they have an office in Korea.",
            "off": "The dashed frames differ from what the course gives: `True` for a company without an office in "
                   "Korea that meets one or more of the three thresholds, and `False` for any other.",
            "elsewhere": "Right for these eight companies, but not in the other cases of the check. Does your "
                         "function work for every company?",
            "office": "Your function marks the local bank and the car maker as well, and both have an office in "
                      "Korea. Does your condition look at `company[\"office\"]`?",
            "parentheses": "Your function marks the local bank as well, which has an office in Korea: without "
                           "parentheses, Python works out `and` before `or`, so `ai` or `many` alone is enough. Where "
                           "do the parentheses go?",
            "inverted": "Your function marks only companies with an office in Korea, and such companies never need a "
                        "representative. Does `not` come before `company[\"office\"]`?",
            "all": "Your function marks only the search giant, the one company that meets all three thresholds. Is "
                   "one threshold enough?",
        },
        "share_done": {
            "title": "Your scores per principle of AI Verify",
            "intro": "A bar for each principle in `C.REPORT`, as long as the share that your `share_done` gives for "
                     "its answers, from 0 to 1. The number at the right is your share, and a thin line marks 1.",
            "none": "Here comes a bar for each principle, once `share_done(answers)` gives back a number.",
            "right": "Right: three principles have every applicable check done, and explainability has the lowest "
                     "share, one in three. Seven of the 38 answers are n/a, and none of them counts.",
            "off": "The dashed frames differ from what the course gives: the number of answers `\"yes\"`, divided by "
                   "the number of answers that are not `\"n/a\"`.",
            "elsewhere": "Right for this report, but not in the other cases of the check. Does your function work for "
                         "any list of answers?",
            "na": "Your shares are too low for the principles with an answer `\"n/a\"`, such as explainability: your "
                  "function counts every answer as applicable. Which answers should `applicable` leave out?",
            "yes": "All your shares are 1: your function counts only the answers `\"yes\"` as applicable, the same "
                   "answers that `done` counts. Which answers should `applicable` count?",
        },
        "yours": {"regulators": "yours: regulators", "needs_representative": "yours: needs_representative",
                  "share_done": "yours: share_done"},
        "count": "how many",
        "office": "office",
        "mine": "yours",
        "alt": {"regulators": "Your regulators for each system: {rows}.",
                "needs_representative": "Your companies that need a representative: {rows}.",
                "share_done": "Your shares for each principle: {rows}."},
        "nothing": "nothing",
        "yes": "yes",
        "no": "no",
        "stopped": "stopped",
    },
    "nl": {
        "regulators": {
            "title": "Je Britse toezichthouders per systeem",
            "intro": "Een rij voor elk systeem in `C.SYSTEMS`, en een kolom voor elke toezichthouder, met een gevuld "
                     "vakje waar de lijst van je `regulators` de toezichthouder bevat. De laatste kolom telt de namen "
                     "in je lijst.",
            "none": "Hier komt een rij voor elk systeem, zodra `regulators(sectors, table)` een lijst teruggeeft.",
            "right": "Goed: de ICO houdt toezicht op zes van de acht systemen, omdat zes systemen persoonsgegevens "
                     "gebruiken, en geen enkel systeem valt onder meer dan drie toezichthouders. De `claims checker`, "
                     "de `pharmacy helper` en de `news picker` hebben elk twee sectoren met dezelfde toezichthouder.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: de toezichthouder van elke sector in "
                   "`sectors`, elke toezichthouder één keer, in de volgorde van de sectoren.",
            "elsewhere": "Goed voor deze acht systemen, maar niet in de andere gevallen van de check. Werkt je functie "
                         "bij elke lijst van sectoren?",
            "twice": "Je aantallen zijn te hoog bij de `claims checker`, de `pharmacy helper` en de `news picker`: je "
                     "lijst noemt een toezichthouder twee keer als twee sectoren dezelfde toezichthouder hebben. Kijkt "
                     "je voorwaarde naar `found`?",
            "empty": "Je lijsten blijven leeg: een toezichthouder komt er alleen bij als de toezichthouder al in "
                     "`found` staat, en aan het begin is `found` leeg. Welke kant moet de voorwaarde op?",
        },
        "needs_representative": {
            "title": "Je vertegenwoordigers in Korea",
            "intro": "Een rij voor elk bedrijf in `C.COMPANIES`, met een stip onder `big`, `ai` en `many` waar het "
                     "bedrijf de drempel uit de startcode haalt, en onder kantoor waar het bedrijf een kantoor in Korea "
                     "heeft. De laatste kolom is gevuld waar je `needs_representative` `True` geeft.",
            "none": "Hier komt een rij voor elk bedrijf, zodra `needs_representative(company)` `True` of `False` "
                    "teruggeeft.",
            "right": "Goed: vier van de acht bedrijven moeten een vertegenwoordiger in Korea aanwijzen, en elk van de "
                     "vier haalt een of meer van de drie drempels. De `local bank` en de `car maker` halen ook "
                     "drempels, maar hebben een kantoor in Korea.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: `True` bij een bedrijf zonder kantoor in "
                   "Korea dat een of meer van de drie drempels haalt, en `False` bij elk ander bedrijf.",
            "elsewhere": "Goed voor deze acht bedrijven, maar niet in de andere gevallen van de check. Werkt je "
                         "functie bij elk bedrijf?",
            "office": "Je functie markeert ook de `local bank` en de `car maker`, en allebei hebben een kantoor in "
                      "Korea. Kijkt je voorwaarde naar `company[\"office\"]`?",
            "parentheses": "Je functie markeert ook de `local bank`, met een kantoor in Korea: zonder haakjes rekent "
                           "Python `and` uit voor `or`, dus is `ai` of `many` alleen al genoeg. Waar horen de "
                           "haakjes?",
            "inverted": "Je functie markeert alleen bedrijven met een kantoor in Korea, en zulke bedrijven hebben "
                        "nooit een vertegenwoordiger nodig. Staat `not` voor `company[\"office\"]`?",
            "all": "Je functie markeert alleen de `search giant`, het enige bedrijf dat alle drie de drempels haalt. "
                   "Is één drempel genoeg?",
        },
        "share_done": {
            "title": "Je scores per principe van AI Verify",
            "intro": "Een balk voor elk principe in `C.REPORT`, zo lang als het deel dat je `share_done` voor de "
                     "antwoorden geeft, van 0 tot 1. Het getal rechts is je uitkomst, en een dun lijntje markeert 1.",
            "none": "Hier komt een balk voor elk principe, zodra `share_done(answers)` een getal teruggeeft.",
            "right": "Goed: bij drie principes zijn alle geldende controles gedaan, en uitlegbaarheid heeft het "
                     "laagste deel, één op drie. Zeven van de 38 antwoorden zijn n/a, en zulke antwoorden tellen "
                     "nergens mee.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: het aantal antwoorden `\"yes\"`, gedeeld "
                   "door het aantal antwoorden dat niet `\"n/a\"` is.",
            "elsewhere": "Goed voor dit rapport, maar niet in de andere gevallen van de check. Werkt je functie bij "
                         "elke lijst van antwoorden?",
            "na": "Je uitkomsten zijn te klein bij de principes met een antwoord `\"n/a\"`, zoals uitlegbaarheid: je "
                  "functie telt elk antwoord als geldend. Welke antwoorden moet `applicable` overslaan?",
            "yes": "Al je uitkomsten zijn 1: je functie telt alleen de antwoorden `\"yes\"` als geldend, dezelfde "
                   "antwoorden als `done`. Welke antwoorden moet `applicable` tellen?",
        },
        "yours": {"regulators": "jouw antwoord: regulators",
                  "needs_representative": "jouw antwoord: needs_representative",
                  "share_done": "jouw antwoord: share_done"},
        "count": "hoeveel",
        "office": "kantoor",
        "mine": "jij",
        "alt": {"regulators": "Je toezichthouders per systeem: {rows}.",
                "needs_representative": "Je bedrijven met een vertegenwoordiger: {rows}.",
                "share_done": "Je scores per principe: {rows}."},
        "nothing": "niets",
        "yes": "ja",
        "no": "nee",
        "stopped": "gestopt",
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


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


def _cell(cx: float, top_: float, have: bool, should: bool, w: float = 26.0) -> list:
    """A cell of a grid: filled when the learner's answer holds it, framed when that differs from the course."""
    pred, loss, ink, ink2, ink3 = _COLORS
    fill = ("var(--ea-pred-wash)" if have == should else "var(--ea-loss-wash)") if have else "none"
    stroke = (pred if have == should else loss) if have else ink3
    parts = [_rect(cx - w / 2, top_ + 1, w, 13, fill, stroke, rx=2)]
    if have != should:
        parts.append(_frame(cx - w / 2 - 3, top_ - 1, w + 6, 17))
    return parts


def _fact(cx: float, cy: float, on: bool) -> str:
    """A small dot for a fact of the table: filled when it holds."""
    fill = "var(--ea-ink-2)" if on else "none"
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.2" style="fill:{fill};stroke:var(--ea-ink-3);stroke-width:1"/>'


_RROW, _RY0, _RX0, _RDX = 18.0, 34.0, 110.0, 26.0   # regulators: rows, the first column, the step between columns


def regulators_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["regulators"]
    fn = _fn(seen)
    got = {}
    for name, sectors in SYSTEMS.items():
        v = _STOPPED if fn is None else _call(lambda s=sectors: fn(list(s), dict(REGULATORS)))
        if not isinstance(v, list):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for k, regulator in enumerate(UK):
        parts.append(_t(_RX0 + _RDX * k, 28, regulator, 8, 600, ink2, "middle"))
    parts.append(_t(322, 28, words_["count"], 8, 600, ink2, "end"))
    y = _RY0
    for name, sectors in SYSTEMS.items():
        want, mine = regulators(sectors, REGULATORS), got[name]
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, name, 8.5, 600, ink)]
        for k, regulator in enumerate(UK):
            parts += _cell(_RX0 + _RDX * k, y, regulator in mine, regulator in want, 20.0)
        right_ = check.same_value(mine, want)
        off = off or not right_
        parts.append(_t(308, y + 10, str(len(mine)), 8.5, 700, pred if right_ else loss, "middle"))
        alt_rows.append(f"{name}: {', '.join(str(x) for x in mine) or words_['nothing']}")
        y += _RROW
    parts.insert(0, _t(322, 11, words_["yours"]["regulators"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(check.same_value(got[n], rule(s)) for n, s in SYSTEMS.items())

        if like(lambda s: [REGULATORS[x] for x in s]):
            note = _note(w["twice"], _LOSS_UI)
        elif like(lambda s: []):
            note = _note(w["empty"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, regulators):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["regulators"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_NROW, _NY0 = 18.0, 34.0
_NCOLS = (150.0, 190.0, 222.0, 254.0, 300.0)   # needs_representative: office, big, ai, many, and the learner's answer


def _facts(company: dict) -> list:
    """Whether a company has an office in Korea, and whether it meets each of the three thresholds."""
    return [company["office"], company["revenue"] > 1000, company["ai_revenue"] > 10, company["users"] > 1000000]


def needs_representative_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["needs_representative"]
    fn = _fn(seen)
    got = {}
    for name, company in COMPANIES.items():
        v = _STOPPED if fn is None else _call(lambda c=company: fn(copy.deepcopy(c)))
        if v is not True and v is not False:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts = [_t(_NCOLS[0], 28, words_["office"], 8, 600, ink2, "middle")]
    for x, head in zip(_NCOLS[1:4], ("big", "ai", "many")):
        parts.append(_t(x, 28, head, 8, 600, ink2, "middle", font=_MONO))
    parts.append(_t(_NCOLS[4], 28, words_["mine"], 8, 600, ink2, "middle"))
    alt_rows = []
    y = _NY0
    for name, company in COMPANIES.items():
        want, mine = needs_representative(company), got[name]
        off = off or mine is not want
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, name, 8.5, 600, ink)]
        for x, on in zip(_NCOLS[:4], _facts(company)):
            parts.append(_fact(x, y + 7, on))
        parts += _cell(_NCOLS[4], y, mine, want, 22.0)
        alt_rows.append(f"{name}: {words_['yes'] if mine else words_['no']}")
        y += _NROW
    parts.insert(0, _t(322, 11, words_["yours"]["needs_representative"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(got[n] is rule(*_facts(c)) for n, c in COMPANIES.items())

        if like(lambda o, b, a, m: b or a or m):
            note = _note(w["office"], _LOSS_UI)
        elif like(lambda o, b, a, m: (not o and b) or a or m):
            note = _note(w["parentheses"], _LOSS_UI)
        elif like(lambda o, b, a, m: o and (b or a or m)):
            note = _note(w["inverted"], _LOSS_UI)
        elif like(lambda o, b, a, m: not o and b and a and m):
            note = _note(w["all"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, needs_representative):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["needs_representative"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_SROW, _SY0, _SX0, _SW = 17.0, 32.0, 140.0, 140.0   # share_done: rows, where the bars start, and how long 1 is


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v == v


def share_done_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["share_done"]
    fn = _fn(seen)
    got = {}
    for principle, answers in REPORT.items():
        v = _STOPPED if fn is None else _call(lambda a=answers: fn(list(a)))
        if not _number(v):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[principle] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _SY0
    for principle, answers in REPORT.items():
        want, mine = share_done(answers), got[principle]
        right_ = check.same_value(mine, want)
        off = off or not right_
        long_ = _SW * min(max(mine, 0.0), 1.2)
        parts += [_t(8, y + 10, principle, 8.5, 600, ink),
                  _rect(_SX0, y + 2, max(long_, 1.0), 11, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                        pred if right_ else loss, rx=1.5),
                  _t(322, y + 10, f"{mine:.2f}", 8.5, 700, pred if right_ else loss, "end")]
        if not right_:
            parts.append(_frame(_SX0 - 3, y, max(long_, 1.0) + 6, 15))
        alt_rows.append(f"{principle}: {mine:.2f}")
        y += _SROW
    parts += [_line(_SX0, _SY0 - 4, _SX0, y, ink2, 1.0), _line(_SX0 + _SW, _SY0 - 4, _SX0 + _SW, y, ink3, 0.8),
              _t(_SX0, _SY0 - 7, "0", 8, 600, ink2, "middle"), _t(_SX0 + _SW, _SY0 - 7, "1", 8, 600, ink2, "middle")]
    parts.insert(0, _t(322, 11, words_["yours"]["share_done"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(check.same_value(got[p], rule(a)) for p, a in REPORT.items())

        if like(lambda a: a.count("yes") / len(a)):
            note = _note(w["na"], _LOSS_UI)
        elif like(lambda a: 1.0):
            note = _note(w["yes"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, share_done):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["share_done"].format(rows="; ".join(alt_rows))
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
    """A value of the lesson's, written in the check's messages by its name, such as C.REGULATORS; the learner's
    function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_TABLE = Named(REGULATORS, "C.REGULATORS")
_SYSTEM = {name: Named(sectors, f'C.SYSTEMS["{name}"]') for name, sectors in SYSTEMS.items()}
_COMPANY = {name: Named(company, f'C.COMPANIES["{name}"]') for name, company in COMPANIES.items()}
_PRINCIPLE = {name: Named(answers, f'C.REPORT["{name}"]') for name, answers in REPORT.items()}


def _as_code(value) -> Named:
    """A value of the check's own, written in its messages as Python would write it."""
    return Named(value, repr(value).replace("'", '"'))


# exercise 1: regulators, the UK regulators of a system, each once
def _rg(fill: str) -> str:
    return ("def regulators(sectors, table):\n    found = []\n    for sector in sectors:\n        regulator = table[sector]\n"
            f"        if {fill}:\n            found.append(regulator)\n    return found\n")


_RG_START = _rg("...")
_RG = _rg("regulator not in found")
_RG_EVERY = _rg("True")
_RG_IN = _rg("regulator in found")
_RG_LAST = _rg("regulator != found[-1]")

# exercise 2: needs_representative, whether a company must appoint a domestic representative in Korea
def _nr(fill: str) -> str:
    return ('def needs_representative(company):\n    big = company["revenue"] > 1000\n'
            f'    ai = company["ai_revenue"] > 10\n    many = company["users"] > 1000000\n    return {fill}\n')


_NR_START = _nr("...")
_NR = _nr('not company["office"] and (big or ai or many)')
_NR_RETURN = '    return not company["office"] and (big or ai or many)\n'
_NR_ANY = _nr("big or ai or many")
_NR_PARENTHESES = _nr('not company["office"] and big or ai or many')
_NR_INVERTED = _nr('company["office"] and (big or ai or many)')
_NR_ALL = _nr('not company["office"] and big and ai and many')
_NR_BARE = _nr("not company[office] and (big or ai or many)")

# exercise 3: share_done, the share of the applicable process checks that were answered "yes"
def _sd(fill: str) -> str:
    return ('def share_done(answers):\n    done = answers.count("yes")\n    applicable = 0\n    for answer in answers:\n'
            f"        if {fill}:\n            applicable = applicable + 1\n    return done / applicable\n")


_SD_START = _sd("...")
_SD = _sd('answer != "n/a"')
_SD_EVERY = _sd("True")
_SD_INVERTED = _sd('answer == "n/a"')
_SD_YES = _sd('answer == "yes"')

# In the visible cases of regulators, no two sectors share a regulator, so that adding every regulator gives the same;
# the hidden cases have the claims checker, the pharmacy helper and the news picker. In the visible cases of
# needs_representative, no company has an office in Korea, so that leaving out the office gives the same; the hidden
# cases have the local bank and the car maker. In the visible cases of share_done, no answer is "n/a", so that counting
# every answer gives the same; the hidden cases have answers "n/a".


def _unknown(e: BaseException) -> bool:
    """A NameError from a name that the function does not have, such as office."""
    return isinstance(e, NameError)


def _empty_list(e: BaseException) -> bool:
    """An IndexError from found[-1] while found is still empty."""
    return isinstance(e, IndexError)


def _nothing_counted(e: BaseException) -> bool:
    """A ZeroDivisionError: the condition never held, so applicable stayed 0."""
    return isinstance(e, ZeroDivisionError)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "regulators": FunctionBox(
        name="regulators",
        function="regulators",
        start=_RG_START,
        solution=_RG,
        visible=[(_SYSTEM["loan chatbot"], _TABLE), (_SYSTEM["grid forecaster"], _TABLE)],
        hidden=[(_SYSTEM["claims checker"], _TABLE), (_SYSTEM["pharmacy helper"], _TABLE),
                (_SYSTEM["news picker"], _TABLE), (_SYSTEM["scan reader"], _TABLE), (_SYSTEM["feed ranker"], _TABLE),
                (_SYSTEM["robot arm"], _TABLE), (_as_code(["banking", "insurance", "banking"]), _TABLE),
                (_as_code([]), _TABLE)],
        show=_shown,
        first=[_DOTS],
        picture=regulators_picture,
        mistakes=[
            Mistake("last", error=_empty_list,
                    en="With `{call}`, your function stops with an `IndexError`: at the start, `found` is empty, so "
                       "`found[-1]` does not exist, and a regulator can be in `found` without being the last one. "
                       "How do you ask whether a value is anywhere in a list?",
                    nl="Met `{call}` stopt je functie met een `IndexError`: aan het begin is `found` leeg, dus bestaat "
                       "`found[-1]` niet, en een toezichthouder kan in `found` staan zonder de laatste te zijn. Hoe "
                       "vraag je of een waarde ergens in een lijst staat?"),
            Mistake("in", wrong=_RG_IN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, a regulator gets added "
                       "only when it is already in `found`, and at the start, `found` is empty. Which way round should "
                       "the condition go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde komt een "
                       "toezichthouder er alleen bij als de toezichthouder al in `found` staat, en aan het begin is "
                       "`found` leeg. Welke kant moet de voorwaarde op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `regulator` is not yet in "
                            "`found`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `regulator` nog niet in `found` "
                            "staat."},
            "arguments": _args_text("sectors, table", {"en": "a list of sectors and the table of regulators",
                                                       "nl": "een lijst van sectoren en de tabel van toezichthouders"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "`regulator` is not yet in `found`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als "
                            "`regulator` nog niet in `found` staat?"},
            "almost": {"en": "Right for the loan chatbot and the grid forecaster. But `{call}` gives `{got}`, and it "
                             "should give `{want}`. Can a regulator end up twice in your list?",
                       "nl": "Goed voor de `loan chatbot` en de `grid forecaster`. Maar `{call}` geeft `{got}`, en het "
                             "moet `{want}` zijn. Kan een toezichthouder twee keer in je lijst komen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which regulator oversees the most systems, and "
                              "why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke toezichthouder houdt toezicht op de "
                              "meeste systemen, en waarom?"},
        },
    ),
    "needs_representative": FunctionBox(
        name="needs_representative",
        function="needs_representative",
        start=_NR_START,
        solution=_NR,
        visible=[(_COMPANY["photo app"],), (_COMPANY["small startup"],)],
        hidden=[(_COMPANY["search giant"],), (_COMPANY["game studio"],), (_COMPANY["cloud seller"],),
                (_COMPANY["translation site"],), (_COMPANY["local bank"],), (_COMPANY["car maker"],),
                (_as_code({"office": True, "revenue": 2, "ai_revenue": 0, "users": 900}),)],
        show=_shown,
        first=[_DOTS],
        picture=needs_representative_picture,
        mistakes=[
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `office` is a name "
                       "that your function does not have. How do you write a key of a dict as a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `office` een "
                       "naam die je functie niet heeft. Hoe schrijf je een key van een dict als stuk tekst?"),
            Mistake("parentheses", wrong=_NR_PARENTHESES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: without parentheses, Python works out "
                       "`and` before `or`, so `ai` or `many` alone is enough, even for a company with an office in "
                       "Korea. Where do the parentheses go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zonder haakjes rekent Python `and` uit voor "
                       "`or`, dus is `ai` of `many` alleen al genoeg, zelfs bij een bedrijf met een kantoor in Korea. "
                       "Waar horen de haakjes?"),
            Mistake("inverted", wrong=_NR_INVERTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, only a company with an "
                       "office in Korea needs a representative, and it is the other way round. Which word turns "
                       "`True` into `False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde heeft alleen een "
                       "bedrijf met een kantoor in Korea een vertegenwoordiger nodig, en het is andersom. Welk woord "
                       "maakt van `True` `False`?"),
            Mistake("all", wrong=_NR_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: by your condition, a company must meet all "
                       "three thresholds, and one is enough. Which word asks for one of them?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: volgens je voorwaarde moet een bedrijf alle "
                       "drie de drempels halen, en één drempel is genoeg. Welk woord vraagt om een van de drie?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `company` has no office in Korea, "
                            "and `big`, `ai` or `many` holds.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `company` geen kantoor in Korea "
                            "heeft, en `big`, `ai` of `many` geldt."},
            "arguments": _args_text("company", {"en": "one company", "nl": "één bedrijf"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "`company` has no office in Korea, and `big`, `ai` or `many` holds?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als `company` "
                            "geen kantoor in Korea heeft, en `big`, `ai` of `many` geldt?"},
            "almost": {"en": "Right for the photo app and the small startup. But `{call}` gives `{got}`, and it should "
                             "give `{want}`. Does your condition look at whether the company has an office in Korea?",
                       "nl": "Goed voor de `photo app` en de `small startup`. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Kijkt je voorwaarde of het bedrijf een kantoor in Korea heeft?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which companies meet a threshold but need no "
                              "representative?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke bedrijven halen een drempel maar "
                              "hebben geen vertegenwoordiger nodig?"},
        },
    ),
    "share_done": FunctionBox(
        name="share_done",
        function="share_done",
        start=_SD_START,
        solution=_SD,
        visible=[(_as_code(["yes", "yes", "no", "yes"]),), (_as_code(["yes", "no"]),)],
        hidden=[(_PRINCIPLE["Explainability"],), (_PRINCIPLE["Human Agency and Oversight"],),
                (_as_code(["no", "no", "n/a"]),), (_as_code(["n/a", "yes"]),), (_PRINCIPLE["Security"],),
                (_as_code(["yes"]),)],
        show=_shown,
        first=[_DOTS],
        picture=share_done_picture,
        mistakes=[
            Mistake("nothing-counted", error=_nothing_counted,
                    en="With `{call}`, your function stops with a `ZeroDivisionError`: your condition is never "
                       "`True` for these answers, so `applicable` stays 0, and Python cannot divide by 0. Which "
                       "answers should `applicable` count?",
                    nl="Met `{call}` stopt je functie met een `ZeroDivisionError`: je voorwaarde is nooit `True` bij "
                       "deze antwoorden, dus blijft `applicable` 0, en Python kan niet delen door 0. Welke antwoorden "
                       "moet `applicable` tellen?"),
            Mistake("yes", wrong=_SD_YES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts only the answers "
                       "`\"yes\"` as applicable, the same answers that `done` counts, so the share is always 1. Does an "
                       "answer `\"no\"` count as applicable?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen de antwoorden "
                       "`\"yes\"` als geldend, dezelfde antwoorden als `done`, dus is de uitkomst altijd 1. Telt een "
                       "antwoord `\"no\"` als geldend?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `answer` is not `\"n/a\"`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `answer` niet `\"n/a\"` is."},
            "arguments": _args_text("answers", {"en": "one list of answers", "nl": "één lijst met antwoorden"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "`answer` is not `\"n/a\"`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als `answer` "
                            "niet `\"n/a\"` is?"},
            "almost": {"en": "Right for the two lists without `\"n/a\"`. But `{call}` gives `{got}`, and it should give "
                             "`{want}`. Does your condition skip the answers `\"n/a\"`?",
                       "nl": "Goed voor de twee lijsten zonder `\"n/a\"`. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Slaat je voorwaarde de antwoorden `\"n/a\"` over?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which principle has the lowest share, and how "
                              "many of its checks apply?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk principe heeft het laagste deel, en "
                              "hoeveel controles gelden er bij dat principe?"},
        },
    ),
}

REQUIRED = ["regulators", "needs_representative", "share_done", "basis"]

CASES = [
    ("regulators", _RG_START, "empty", None),
    ("regulators", "", "empty", None),
    ("regulators", _RG, "correct", None),
    ("regulators", _rg("not regulator in found"), "correct", None),
    ("regulators", _rg("found.count(regulator) == 0"), "correct", None),
    ("regulators", _RG_EVERY, "almost", None),
    ("regulators", _RG_IN, "wrong", "in"),
    ("regulators", _RG_LAST, "error", "last"),
    ("regulators", _rg("len(found) < 2"), "wrong", None),
    ("regulators", _rg("regulator not in found)"), "error", None),
    ("regulators", _RG.replace("def regulators(sectors, table):", "def regulators(sectors):"), "error", "arguments"),
    ("regulators", _RG.replace("    return found\n", "    if sectors == 0:\n        return found\n"), "wrong",
     "unreached"),
    ("regulators", _RG.replace("    return found\n", "    answer = found\n"), "wrong", "no-return"),
    ("regulators", _RG.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("regulators", _RG + "    more = ...\n", "wrong", "dots-left"),
    ("regulators", "x = 1\n", "wrong", "no-function"),
    ("needs_representative", _NR_START, "empty", None),
    ("needs_representative", "", "empty", None),
    ("needs_representative", _NR, "correct", None),
    ("needs_representative", _nr('(big or ai or many) and not company["office"]'), "correct", None),
    ("needs_representative", _nr('company["office"] == False and (big or ai or many)'), "correct", None),
    ("needs_representative", _NR_ANY, "almost", None),
    ("needs_representative", _NR_PARENTHESES, "wrong", "parentheses"),
    ("needs_representative", _NR_INVERTED, "wrong", "inverted"),
    ("needs_representative", _NR_ALL, "wrong", "all"),
    ("needs_representative", _nr("not big"), "wrong", None),
    ("needs_representative", _NR_BARE, "error", "bare"),
    ("needs_representative", _nr('not company["office"] and (big or ai or many))'), "error", None),
    ("needs_representative", _NR.replace("def needs_representative(company):", "def needs_representative():"), "error",
     "arguments"),
    ("needs_representative", _NR.replace(_NR_RETURN, "    if big == 7:\n    " + _NR_RETURN), "wrong", "unreached"),
    ("needs_representative", _NR.replace(_NR_RETURN, _NR_RETURN.replace("return", "answer =")), "wrong", "no-return"),
    ("needs_representative", _NR.replace(_NR_RETURN, _NR_RETURN.replace("return ", "print(").rstrip() + ")\n"),
     "wrong", "prints"),
    ("needs_representative", _NR + "    more = ...\n", "wrong", "dots-left"),
    ("needs_representative", "x = 1\n", "wrong", "no-function"),
    ("share_done", _SD_START, "empty", None),
    ("share_done", "", "empty", None),
    ("share_done", _SD, "correct", None),
    ("share_done", _sd('answer == "yes" or answer == "no"'), "correct", None),
    ("share_done", _sd('answer in ["yes", "no"]'), "correct", None),
    ("share_done", _SD_EVERY, "almost", None),
    ("share_done", _SD_INVERTED, "error", "nothing-counted"),
    ("share_done", _SD_YES, "wrong", "yes"),
    ("share_done", _sd('answer == "no"'), "wrong", None),
    ("share_done", _sd('answer != "n/a")'), "error", None),
    ("share_done", _SD.replace("def share_done(answers):", "def share_done(answers, report):"), "error", "arguments"),
    ("share_done", _SD.replace("    return done / applicable\n", "    if done == -1:\n        return done / applicable\n"),
     "wrong", "unreached"),
    ("share_done", _SD.replace("    return done / applicable\n", "    answer = done / applicable\n"), "wrong",
     "no-return"),
    ("share_done", _SD.replace("    return done / applicable\n", "    print(done / applicable)\n"), "wrong", "prints"),
    ("share_done", _SD + "    more = ...\n", "wrong", "dots-left"),
    ("share_done", "x = 1\n", "wrong", "no-function"),
]
