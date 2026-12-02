"""Checks of the lesson law-consumer-law: personalized says whether a shop gave different profiles different prices at
the same hour, unfair says whether a practice is unfair under the Unfair Commercial Practices Directive, and backed says
whether test results support a claimed accuracy of an AI product, as the course simplifies consumer law.

Sources, read on 2 December 2026. This lesson is not legal advice: the laws have more conditions and exceptions than the
course keeps, and courts and authorities weigh each case.
- Directive 2005/29/EC of the European Parliament and of the Council of 11 May 2005, the Unfair Commercial Practices
  Directive (legislation.gov.uk, the text as adopted; an excerpt on jak.ppke.hu). Article 5(1): "Unfair commercial
  practices shall be prohibited." Article 5(2): a practice is unfair if "it is contrary to the requirements of
  professional diligence" and it distorts, or is likely to distort, the economic choices of the average consumer in a
  material way (the course says it in its own words, since the text uses another spelling). Article 5(3): a practice
  aimed at a "clearly identifiable group of consumers who are particularly vulnerable" is judged from the average member
  of that group. Article 5(5): "Annex I contains the list of those commercial practices which shall in all
  circumstances be regarded as unfair." Article 6: "A commercial practice shall be regarded as misleading if it contains
  false information". Article 7: a practice is misleading when "it omits material information that the average consumer
  needs, according to the context". Annex I, point 7: "Falsely stating that a product will only be available for a very
  limited time"; point 10: "Presenting rights given to consumers in law as a distinctive feature of the trader's
  offer."; point 17: "Falsely claiming that a product is able to cure illnesses, dysfunction or malformations."
- The Consumer Rights Directive 2011/83/EU, as Directive (EU) 2019/2161 changed it (the EU's e-Justice portal): it
  requires traders to inform consumers when the price offered was personalized on the basis of automated
  decision-making, and the change applies from 28 May 2022. Garrigues (2020): "Personalized prices should not be
  confused with dynamic prices."; dynamic prices follow market demand and factors not related to the consumer, such as
  the time of day. European Parliamentary Research Service, briefing of 5 October 2026: the Digital Fairness Check of
  3 October 2024 found that EU consumer law "remains relevant and necessary, but only partly effective in the digital
  environment", and put the harm to consumers at 7.9 billion euros per year, as a conservative estimate.
- New York, the Algorithmic Pricing Disclosure Act (the Attorney General, 5 November 2025; Kelley Drye, 18 November
  2025): in effect since 10 November 2025; next to a price set by an algorithm using personal data, a seller must show
  "THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA."; a penalty of 1,000 dollars per violation.
- The Federal Trade Commission, press release of 25 September 2024 on Operation AI Comply (a copy on data.aclum.org):
  five actions, against DoNotPay, Rytr, Ascend Ecom, Ecommerce Empire Builders and FBA Machine; DoNotPay called its
  service "the world's first robot lawyer" and agreed to pay 193,000 dollars; Rytr sold a tool that wrote reviews for
  its users, which the FTC said would in many cases be false. The chair, Lina M. Khan: "there is no AI exemption from
  the laws on the books."
- Workado (Cyberscoop, 29 August 2025; Crowell, 2025): Workado said its AI Content Detector was accurate 98 percent of
  the time; the data of its own developers showed it "correctly detecting AI-generated text merely 53.2% of the time"
  on text outside academic writing. The FTC's order bars claims about what the product can do without "competent and
  reliable evidence", and asks Workado to tell its customers. Chris Mufarrige of the FTC called it "no better than a
  coin toss".
- The Securities and Exchange Commission, press release 2024-36 of 18 March 2024: Delphia (USA) Inc. paid a civil
  penalty of 225,000 dollars and Global Predictions Inc. 175,000 dollars for false claims about their use of AI. The
  chair, Gary Gensler: "Such AI washing hurts investors."
- The European Commission, proposal for a Digital Fairness Act, COM(2026) 1100 of 11 November 2026: a regulation that
  would repeal Directive 2005/29/EC, with a "General prohibition of B2C dark patterns as unfair commercial practices";
  it would forbid personalized prices for minors or based on the vulnerabilities of consumers when they lead to worse
  results (the course says it in its own words, since the text uses another spelling); "It complements the AI Act by
  establishing certain rules with which AI tools should comply when used by consumers." On 2 December 2026 it is a
  proposal, which the European Parliament and the Council still have to agree on.
The shops, visits, practices, claims and test results are made up by the course. The pictures show the learner's text
with html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-consumer-law"
LANGS = ("en", "nl")


def _visits(*rows) -> list:
    return [{"hour": hour, "profile": profile, "price": price} for hour, profile, price in rows]


# what three profiles made up by the course saw for the same product in six shops made up by the course: the hour of
# each visit, the profile, and the price in euros
SHOPS = {
    "atlas": _visits((9, "student", 40), (9, "parent", 40), (20, "student", 46), (20, "parent", 46)),
    "bolt": _visits((9, "student", 40), (9, "parent", 46), (20, "student", 40), (20, "parent", 46)),
    "cove": _visits((14, "student", 42), (14, "parent", 42), (14, "retiree", 42)),
    "dawn": _visits((9, "student", 40), (14, "parent", 44), (20, "retiree", 48)),
    "ember": _visits((9, "student", 40), (9, "parent", 40), (20, "student", 44), (20, "parent", 44),
                     (20, "retiree", 49)),
    "fern": _visits((14, "student", 42), (14, "retiree", 48), (14, "parent", 42)),
}
# Annex I of the Unfair Commercial Practices Directive, three of its points in the course's own words: practices that
# are unfair in all circumstances
BLACKLIST = ["false limited time", "false cure", "rights as a feature"]
# seven practices of shops with AI made up by the course: the kind, whether the practice meets the requirements of
# professional diligence, and whether it distorts the choices of the average consumer, as the course judges them
PRACTICES = [
    {"name": "pressure", "kind": "pressure", "diligent": False, "distorts": True},
    {"name": "default", "kind": "default", "diligent": True, "distorts": True},
    {"name": "rights", "kind": "rights as a feature", "diligent": False, "distorts": False},
    {"name": "upsell", "kind": "upsell", "diligent": False, "distorts": False},
    {"name": "cure", "kind": "false cure", "diligent": False, "distorts": True},
    {"name": "reminder", "kind": "reminder", "diligent": True, "distorts": False},
    {"name": "countdown", "kind": "false limited time", "diligent": False, "distorts": True},
]
# five claims about AI products made up by the course: the accuracy the maker claims, in percent
CLAIMS = [
    {"name": "detector", "accuracy": 98},
    {"name": "translator", "accuracy": 90},
    {"name": "tagger", "accuracy": 95},
    {"name": "reader", "accuracy": 80},
    {"name": "sorter", "accuracy": 99},
]
# the results of a test of each product, made up by the course: True for each right answer, False for each wrong one
TESTS = {
    "detector": [True] * 53 + [False] * 47,
    "translator": [True] * 92 + [False] * 8,
    "tagger": [True] * 95 + [False] * 5,
    "reader": [True] * 40 + [False] * 10,
    "sorter": [True] * 198 + [False] * 2,
}


def personalized(visits):
    prices = {}
    for visit in visits:
        hour = visit["hour"]
        if hour not in prices:
            prices[hour] = []
        prices[hour].append(visit["price"])
    for hour in prices:
        if len(set(prices[hour])) > 1:
            return True
    return False


def unfair(practice):
    if practice["kind"] in BLACKLIST:
        return True
    return not practice["diligent"] and practice["distorts"]


def backed(claim, results):
    right = 0
    for result in results:
        if result:
            right = right + 1
    return 100 * right / len(results) >= claim["accuracy"]


def _hours(visits) -> dict:
    """The prices of each hour, in the order of the visits."""
    out = {}
    for visit in visits:
        out.setdefault(visit["hour"], []).append(visit["price"])
    return out


def _measured(results) -> float:
    """The share of right answers, in percent."""
    return 100 * sum(1 for r in results if r) / len(results)


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    return {
        "personalized": {name: personalized(visits) for name, visits in SHOPS.items()},
        "unfair": [p["name"] for p in PRACTICES if unfair(p)],
        "backed": {c["name"]: backed(c, TESTS[c["name"]]) for c in CLAIMS},
        "measured": {name: _measured(results) for name, results in TESTS.items()},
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
        "title": "Consumer law for AI in the EU and the US",
        "caption": "What each rule asks, as of 2 December 2026",
        "bands": [("Unfair Commercial Practices Directive, 2005", [
                      "Annex I: practices unfair in all circumstances",
                      "else unfair if not diligent and it distorts choices",
                      "misleading actions and omissions are unfair too"]),
                  ("Consumer Rights Directive, since 28 May 2022", [
                      "a price personalized by automated decisions",
                      "must say so; a price that moves by the hour need not",
                      "New York asks the same since 10 November 2025"]),
                  ("Claims about AI in the United States", [
                      "FTC, 2024: no AI exemption from the laws",
                      "Workado, 2025: 98% claimed, 53.2% measured",
                      "SEC, 2024: fines of 400,000 dollars for AI washing"]),
                  ("Digital Fairness Act, proposed 11 November 2026", [
                      "a regulation in place of the directive of 2005",
                      "a general ban on dark patterns",
                      "no personalized prices on vulnerabilities"])],
        "alt": "Consumer law for AI in the EU and the US, and what each rule asks, as of 2 December 2026. The Unfair "
               "Commercial Practices Directive of 2005: Annex I lists practices that are unfair in all circumstances; "
               "any other practice is unfair if it is not diligent and it distorts the choices of the average "
               "consumer; misleading actions and omissions are unfair too. The Consumer Rights Directive, since 28 May "
               "2022: a price personalized by automated decisions must say so, and a price that moves by the hour "
               "need not; New York asks the same since 10 November 2025. Claims about AI in the United States: the "
               "FTC said in 2024 that AI gets no exemption from the laws; Workado claimed 98 percent accuracy in "
               "2025, and its own data showed 53.2 percent; the SEC fined two firms 400,000 dollars for AI washing in "
               "2024. The Digital Fairness Act, proposed on 11 November 2026: a regulation in place of the directive "
               "of 2005, a general ban on dark patterns, and no personalized prices based on vulnerabilities.",
    },
    "nl": {
        "title": "Consumentenrecht voor AI in de EU en de VS",
        "caption": "Wat elke regel vraagt, stand op 2 december 2026",
        "bands": [("Richtlijn oneerlijke handelspraktijken, 2005", [
                      "bijlage I: praktijken die altijd oneerlijk zijn",
                      "anders oneerlijk bij onzorgvuldig en verstorend",
                      "misleidend handelen en misleidend weglaten ook"]),
                  ("Richtlijn consumentenrechten, sinds 28 mei 2022", [
                      "een gepersonaliseerde prijs uit automatische besluiten",
                      "moet dat melden; een prijs per uur van de dag niet",
                      "New York vraagt hetzelfde sinds 10 november 2025"]),
                  ("Claims over AI in de Verenigde Staten", [
                      "FTC, 2024: geen uitzondering op de wet voor AI",
                      "Workado, 2025: 98% beloofd, 53,2% gemeten",
                      "SEC, 2024: boetes van 400.000 dollar voor AI washing"]),
                  ("Digital Fairness Act, voorstel van 11 november 2026", [
                      "een verordening in plaats van de richtlijn van 2005",
                      "een algemeen verbod op dark patterns",
                      "geen gepersonaliseerde prijs op kwetsbaarheden"])],
        "alt": "Consumentenrecht voor AI in de EU en de VS, en wat elke regel vraagt, stand op 2 december 2026. De "
               "richtlijn oneerlijke handelspraktijken van 2005: bijlage I noemt praktijken die altijd oneerlijk zijn; "
               "een andere praktijk is oneerlijk als de praktijk onzorgvuldig is en de keuzes van de gemiddelde "
               "consument verstoort; misleidend handelen en misleidend weglaten zijn ook oneerlijk. De richtlijn "
               "consumentenrechten, sinds 28 mei 2022: een gepersonaliseerde prijs uit automatische besluiten moet "
               "dat melden, en een prijs per uur van de dag hoeft dat niet; New York vraagt hetzelfde sinds 10 november "
               "2025. Claims over AI in de Verenigde Staten: de FTC zei in 2024 dat AI geen uitzondering op de wet "
               "krijgt; Workado beloofde in 2025 een accuracy van 98 procent, en de eigen gegevens lieten 53,2 "
               "procent zien; de SEC beboette in 2024 twee bedrijven met 400.000 dollar voor AI washing. De Digital "
               "Fairness Act, voorgesteld op 11 november 2026: een verordening in plaats van de richtlijn van 2005, "
               "een algemeen verbod op dark patterns, en geen gepersonaliseerde prijzen op basis van kwetsbaarheden.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """The UCPD, the Consumer Rights Directive, claims about AI in the US and the Digital Fairness Act, one band each.
    Ink only."""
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
        "personalized": {
            "title": "Your personalized on six shops",
            "intro": "For each shop of `C.SHOPS`, the prices the profiles saw, grouped by hour, one chip for each "
                     "visit; a filled chip marks an hour with more than one price. The chip on the right is what your "
                     "`personalized` gives: a wash means `True`, personalized prices; a plain chip means `False`.",
            "none": "Here come your answers, once `personalized(visits)` gives back `True` or `False`.",
            "right": "Right: bolt, ember and fern give different profiles different prices at the same hour. Atlas "
                     "moves its price by the hour for everyone, cove asks the same of all, and dawn has one visit in "
                     "each hour.",
            "off": "The chips with a dashed line differ from what the course gives: does one hour have two different "
                   "prices?",
            "list": "Your function says yes as soon as an hour has two visits, even with the same price, as in cove. "
                    "Does it count the different prices?",
            "dynamic": "Your function says yes as soon as a shop has more than one hour, as atlas and dawn, whose "
                       "prices move by the hour for everyone. Does it compare the prices within one hour?",
            "flip": "Your function says yes for an hour in which all profiles pay the same. Does it ask for more than "
                    "one price?",
            "ends": "Your function misses fern, where the student and the parent pay 42 euros and the retiree 48: it "
                    "compares the first and the last price of an hour only. Does it look at every price?",
            "elsewhere": "Right for these shops, but not for the other cases of the check. Does your function use "
                         "`visits`, and nothing fixed?",
        },
        "unfair": {
            "title": "Your unfair on seven practices",
            "intro": "For each practice of `C.PRACTICES`, its kind and three tests: in Annex I, not diligent, and "
                     "distorting the choices of the average consumer. A filled box holds, a plain box does not. The "
                     "chip is what your `unfair` gives: a wash means `True`, unfair; a plain chip means `False`.",
            "none": "Here come your answers, once `unfair(practice)` gives back `True` or `False`.",
            "right": "Right: rights, cure and countdown are in Annex I, and pressure fails both tests of Article 5(2). "
                     "Default, upsell and reminder pass at least one of the two.",
            "off": "The chips with a dashed line differ from what the course gives: is the kind in `BLACKLIST`, or is "
                   "the practice not diligent and distorting as well?",
            "or": "Your function calls default and upsell unfair, though each fails one test only. Must both tests "
                  "fail?",
            "diligent": "Your function calls default unfair and pressure fair: it asks for diligence instead of a lack "
                        "of it. Is a `not` missing?",
            "distorts": "Your function looks only at whether a practice distorts, so it calls default unfair. Does it "
                        "ask about diligence as well?",
            "careless": "Your function calls upsell unfair, which is not diligent but distorts nothing. Does it ask "
                        "whether the practice distorts?",
            "elsewhere": "Right for these practices, but not for the other cases of the check. Does your function use "
                         "`practice` and `BLACKLIST`, and nothing fixed?",
        },
        "backed": {
            "title": "Your backed on five claims",
            "intro": "For each claim of `C.CLAIMS`, the share of right answers in its test of `C.TESTS` as a bar, "
                     "and the claimed accuracy as a line. The chip is what your `backed` gives: a wash means `True`, "
                     "backed by the test; a plain chip means `False`.",
            "none": "Here come your answers, once `backed(claim, results)` gives back `True` or `False`.",
            "right": "Right: the detector claims 98 percent and gets 53, as with Workado. The other four reach their "
                     "claims, the tagger, the reader and the sorter exactly.",
            "off": "The chips with a dashed line differ from what the course gives: is the share of right answers, "
                   "in percent, at least the claim?",
            "fraction": "Your function compares a share between 0 and 1 with a claim in percent, so it backs no "
                        "claim. Does it multiply by 100?",
            "strict": "Your function does not back the tagger, which gets exactly the 95 percent it claims. Is "
                      "reaching the claim enough?",
            "flip": "Your function backs the detector, which gets 53 percent and claims 98. Does it ask whether the "
                    "test reaches the claim?",
            "count": "Your function does not back the reader, with 40 right answers of 50, the 80 percent it claims: "
                     "it compares the number of right answers with the claim, which only works for a test of 100. "
                     "Does it divide by the length of the test?",
            "elsewhere": "Right for these claims, but not for the other cases of the check. Does your function use "
                         "`claim` and `results`, and nothing fixed?",
        },
        "yours": {"personalized": "yours: personalized(visits)",
                  "unfair": "yours: unfair(practice)",
                  "backed": "yours: backed(claim, results)"},
        "yes": "yes",
        "no": "no",
        "hour": "{h}:00",
        "tests": ("Annex I", "not diligent", "distorts"),
        "kind": "kind: {k}",
        "kinds": {},
        "claim": "claim: {a}%",
        "test": "test: {m}%",
        "alt": {"personalized": "Your personalized on six shops: {rows}.",
                "unfair": "Your unfair on seven practices: {rows}.",
                "backed": "Your backed on five claims: {rows}."},
    },
    "nl": {
        "personalized": {
            "title": "Je personalized op zes winkels",
            "intro": "Voor elke winkel van `C.SHOPS` de prijzen van de profielen per uur, met één label per "
                     "bezoek; een gevuld label hoort bij een uur met meer dan één prijs. Het label rechts is wat je "
                     "`personalized` geeft: gekleurd betekent `True`, gepersonaliseerde prijzen; zonder kleur "
                     "betekent `False`.",
            "none": "Hier komen je antwoorden, zodra `personalized(visits)` `True` of `False` teruggeeft.",
            "right": "Goed: bolt, ember en fern geven verschillende profielen op hetzelfde uur verschillende prijzen. "
                     "Atlas verschuift de prijs per uur voor iedereen, cove vraagt iedereen hetzelfde, en dawn heeft "
                     "één bezoek per uur.",
            "off": "De labels met een stippellijn wijken af van wat de course geeft: heeft één uur twee verschillende "
                   "prijzen?",
            "list": "Je functie zegt ja zodra een uur twee bezoeken heeft, ook met dezelfde prijs, zoals bij cove. "
                    "Telt je functie de verschillende prijzen?",
            "dynamic": "Je functie zegt ja zodra een winkel meer dan één uur heeft, zoals atlas en dawn, waar de prijs "
                       "per uur voor iedereen verschuift. Vergelijkt je functie de prijzen binnen één uur?",
            "flip": "Je functie zegt ja bij een uur waarin alle profielen hetzelfde betalen. Vraagt je functie om meer "
                    "dan één prijs?",
            "ends": "Je functie mist fern, waar de student en de ouder 42 euro betalen en de gepensioneerde 48: je "
                    "functie vergelijkt alleen de eerste en de laatste prijs van een uur. Kijkt je functie naar elke "
                    "prijs?",
            "elsewhere": "Goed voor deze winkels, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`visits`, en niets vasts?",
        },
        "unfair": {
            "title": "Je unfair op zeven praktijken",
            "intro": "Voor elke praktijk van `C.PRACTICES` de soort en drie toetsen: in bijlage I, onzorgvuldig, en "
                     "verstorend voor de keuzes van de gemiddelde consument. Een gevuld vakje klopt, een leeg vakje "
                     "niet. Het label is wat je `unfair` geeft: gekleurd betekent `True`, oneerlijk; zonder kleur "
                     "betekent `False`.",
            "none": "Hier komen je antwoorden, zodra `unfair(practice)` `True` of `False` teruggeeft.",
            "right": "Goed: rights, cure en countdown staan in bijlage I, en pressure zakt voor beide toetsen van "
                     "artikel 5, lid 2. Default, upsell en reminder slagen voor minstens één van de twee.",
            "off": "De labels met een stippellijn wijken af van wat de course geeft: staat de soort in `BLACKLIST`, of "
                   "is de praktijk onzorgvuldig en ook verstorend?",
            "or": "Je functie noemt default en upsell oneerlijk, terwijl elk van de twee voor slechts één toets zakt. "
                  "Moeten beide toetsen misgaan?",
            "diligent": "Je functie noemt default oneerlijk en pressure niet: je functie vraagt om zorgvuldigheid in "
                        "plaats van om het gebrek aan zorgvuldigheid. Ontbreekt er een `not`?",
            "distorts": "Je functie kijkt alleen of een praktijk verstoort, en noemt default zo oneerlijk. Vraagt je "
                        "functie ook naar de zorgvuldigheid?",
            "careless": "Je functie noemt upsell oneerlijk, onzorgvuldig maar zonder verstoring. Vraagt je functie of "
                        "de praktijk verstoort?",
            "elsewhere": "Goed voor deze praktijken, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `practice` en `BLACKLIST`, en niets vasts?",
        },
        "backed": {
            "title": "Je backed op vijf claims",
            "intro": "Voor elke claim van `C.CLAIMS` het aandeel goede antwoorden in de test uit `C.TESTS` als balk, "
                     "en de beloofde accuracy als streep. Het label is wat je `backed` geeft: gekleurd betekent "
                     "`True`, onderbouwd door de test; zonder kleur betekent `False`.",
            "none": "Hier komen je antwoorden, zodra `backed(claim, results)` `True` of `False` teruggeeft.",
            "right": "Goed: de detector belooft 98 procent en haalt 53, net als bij Workado. De andere vier halen de "
                     "belofte, de tagger, de reader en de sorter precies.",
            "off": "De labels met een stippellijn wijken af van wat de course geeft: is het aandeel goede antwoorden, "
                   "in procenten, minstens de claim?",
            "fraction": "Je functie vergelijkt een aandeel tussen 0 en 1 met een claim in procenten, en onderbouwt zo "
                        "geen enkele claim. Vermenigvuldigt je functie met 100?",
            "strict": "Je functie onderbouwt de tagger niet, met precies de beloofde 95 procent. Is de belofte halen "
                      "genoeg?",
            "flip": "Je functie onderbouwt de detector, met 53 procent bij een belofte van 98. Vraagt je functie of "
                    "de test de belofte haalt?",
            "count": "Je functie onderbouwt de reader niet, met 40 goede antwoorden van 50, de beloofde 80 procent: je "
                     "functie vergelijkt het aantal goede antwoorden met de claim, en dat klopt alleen bij een test "
                     "van 100. Deelt je functie door de lengte van de test?",
            "elsewhere": "Goed voor deze claims, maar niet voor de andere gevallen van de check. Gebruikt je functie "
                         "`claim` en `results`, en niets vasts?",
        },
        "yours": {"personalized": "jouw antwoord: personalized(visits)",
                  "unfair": "jouw antwoord: unfair(practice)",
                  "backed": "jouw antwoord: backed(claim, results)"},
        "yes": "ja",
        "no": "nee",
        "hour": "{h} uur",
        "tests": ("bijlage I", "onzorgvuldig", "verstoort"),
        "kind": "soort: {k}",
        "kinds": {"pressure": "druk", "default": "standaardkeuze", "rights as a feature": "recht als pluspunt",
                  "upsell": "extra verkoop", "false cure": "valse genezing", "reminder": "herinnering",
                  "false limited time": "valse tijdsdruk"},
        "claim": "claim: {a}%",
        "test": "test: {m}%",
        "alt": {"personalized": "Je personalized op zes winkels: {rows}.",
                "unfair": "Je unfair op zeven praktijken: {rows}.",
                "backed": "Je backed op vijf claims: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_TESTS_AT = ((100.0, 44.0), (148.0, 62.0), (214.0, 44.0))   # where the three boxes of unfair start, and how wide


def _bools(v) -> bool:
    return type(v) is list and all(type(x) is bool for x in v)


def _elsewhere(seen, fn, course, compare) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(compare(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _chip(x: float, y: float, w: float, text_: str, mine: bool, right_: bool) -> list:
    """A chip of an answer: plain when neither the learner's answer nor the course's has it, in the color of the
    learner's answer when the answer is right, in the color of a mistake with a dashed box around it when it is not."""
    pred, loss, ink, ink2, ink3 = _COLORS
    if right_ and not mine:
        return [_rect(x, y, w, 14, "none", ink3, rx=2), _t(x + w / 2, y + 10, text_, 8, 500, ink2, "middle", _MONO)]
    out = [_rect(x, y, w, 14, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - 2, y - 2, w + 4, 18, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + 10, text_, 8, 700, pred if right_ else loss, "middle", _MONO))
    return out


def _yes(words_, v) -> str:
    return words_["yes"] if v else words_["no"]


def _personalized_is(test):
    """personalized with the course's grouping, and `test(prices, hour)` as its condition."""
    def fn(visits):
        prices = {}
        for visit in visits:
            hour = visit["hour"]
            if hour not in prices:
                prices[hour] = []
            prices[hour].append(visit["price"])
        for hour in prices:
            if test(prices, hour):
                return True
        return False
    return fn


def _over_shops(fn) -> list:
    return [fn(copy.deepcopy(visits)) for visits in SHOPS.values()]


def personalized_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["personalized"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _over_shops(fn))
        got = found_ if _bools(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _over_shops(personalized)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["personalized"], 10.5, 700, loss if off else pred, "end")]
    y = 20.0
    alt_rows = []
    for (name, visits), mine, should in zip(SHOPS.items(), got, want):
        parts.append(_t(10, y + 11, name, 9, 700, ink if mine == should else loss, "start", _MONO))
        x = 62.0
        groups = []
        for hour, prices in _hours(visits).items():
            label = words_["hour"].format(h=hour)
            several = len(set(prices)) > 1
            parts.append(_t(x, y + 11, label, 8, 500, ink3))
            for k, price in enumerate(prices):
                cx = x + 30 + 22 * k
                parts += [_rect(cx, y + 2, 20, 13, "var(--ea-inset)" if several else "none",
                                ink2 if several else ink3, rx=2),
                          _t(cx + 10, y + 11.5, str(price), 8, 700 if several else 500, ink if several else ink2,
                             "middle", _MONO)]
            groups.append(f'{label}: {", ".join(str(p) for p in prices)}')
            x += 30 + 22 * len(prices) + 6
        parts += _chip(262, y + 2, 56, _yes(words_, mine), mine, mine == should)
        alt_rows.append(f'{name}, {"; ".join(groups)}: {_yes(words_, mine)}')
        y += 24
    if off:
        if got == _over_shops(_personalized_is(lambda p, h: len(p[h]) > 1)):
            note = _note(w["list"], _LOSS_UI)
        elif got == _over_shops(_personalized_is(lambda p, h: len(p) > 1)):
            note = _note(w["dynamic"], _LOSS_UI)
        elif got == _over_shops(_personalized_is(lambda p, h: len(set(p[h])) == 1)):
            note = _note(w["flip"], _LOSS_UI)
        elif got == _over_shops(_personalized_is(lambda p, h: p[h][0] != p[h][-1])):
            note = _note(w["ends"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, personalized, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["personalized"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


def _unfair_is(test):
    """unfair with the course's first two lines, and `test(practice)` as its answer."""
    def fn(practice):
        if practice["kind"] in BLACKLIST:
            return True
        return test(practice)
    return fn


def _over_practices(fn) -> list:
    return [fn(copy.deepcopy(p)) for p in PRACTICES]


def unfair_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["unfair"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _over_practices(fn))
        got = found_ if _bools(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _over_practices(unfair)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["unfair"], 10.5, 700, loss if off else pred, "end")]
    y = 20.0
    alt_rows = []
    for practice, mine, should in zip(PRACTICES, got, want):
        kind = words_["kind"].format(k=words_["kinds"].get(practice["kind"], practice["kind"]))
        holds = (practice["kind"] in BLACKLIST, not practice["diligent"], practice["distorts"])
        parts += [_t(10, y + 12, practice["name"], 9, 700, ink if mine == should else loss, "start", _MONO),
                  _t(10, y + 25, kind, 8, 500, ink3)]
        for (x, width), label, ok in zip(_TESTS_AT, words_["tests"], holds):
            if ok:
                parts += [_rect(x, y + 3, width, 14, "var(--ea-inset)", ink2, rx=2),
                          _t(x + width / 2, y + 13, label, 8, 700, ink, "middle")]
            else:
                parts += [_rect(x, y + 3, width, 14, "none", ink3, rx=2),
                          _t(x + width / 2, y + 13, label, 8, 400, ink3, "middle")]
        parts += _chip(262, y + 3, 56, _yes(words_, mine), mine, mine == should)
        held = ", ".join(f"{label}: {_yes(words_, ok)}" for label, ok in zip(words_["tests"], holds))
        alt_rows.append(f'{practice["name"]}, {kind}, {held}: {_yes(words_, mine)}')
        y += 32
    if off:
        if got == _over_practices(_unfair_is(lambda p: not p["diligent"] or p["distorts"])):
            note = _note(w["or"], _LOSS_UI)
        elif got == _over_practices(_unfair_is(lambda p: p["diligent"] and p["distorts"])):
            note = _note(w["diligent"], _LOSS_UI)
        elif got == _over_practices(_unfair_is(lambda p: p["distorts"])):
            note = _note(w["distorts"], _LOSS_UI)
        elif got == _over_practices(_unfair_is(lambda p: not p["diligent"])):
            note = _note(w["careless"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, unfair, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["unfair"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


def _backed_is(test):
    """backed with the course's count of right answers, and `test(right, results, claim)` as its answer."""
    def fn(claim, results):
        right = 0
        for result in results:
            if result:
                right = right + 1
        return test(right, results, claim)
    return fn


def _over_claims(fn) -> list:
    return [fn(copy.deepcopy(c), list(TESTS[c["name"]])) for c in CLAIMS]


def backed_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["backed"]
    fn = _fn(seen)
    got = None
    if fn is not None:
        found_ = _call(lambda: _over_claims(fn))
        got = found_ if _bools(found_) else None
    if got is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    pred, loss, ink, ink2, ink3 = _COLORS
    want = _over_claims(backed)
    off = got != want
    parts = [_t(322, 11, words_["yours"]["backed"], 10.5, 700, loss if off else pred, "end")]
    y = 20.0
    alt_rows = []
    for claim, mine, should in zip(CLAIMS, got, want):
        measured = _measured(TESTS[claim["name"]])
        shown = f"{measured:g}" if lang == "en" else f"{measured:g}".replace(".", ",")
        claimed = words_["claim"].format(a=claim["accuracy"])
        tested = words_["test"].format(m=shown)
        parts += [_t(10, y + 12, claim["name"], 9, 700, ink if mine == should else loss, "start", _MONO),
                  _t(10, y + 25, claimed, 8, 500, ink3),
                  _rect(100, y + 4, 150, 12, "none", ink3, rx=2),
                  _rect(100, y + 4, 1.5 * measured, 12, "var(--ea-inset)", ink2, rx=2),
                  _line(100 + 1.5 * claim["accuracy"], y + 1, 100 + 1.5 * claim["accuracy"], y + 19, ink, 1.6),
                  _t(100, y + 28, tested, 8, 500, ink2)]
        parts += _chip(262, y + 3, 56, _yes(words_, mine), mine, mine == should)
        alt_rows.append(f'{claim["name"]}, {claimed}, {tested}: {_yes(words_, mine)}')
        y += 34
    if off:
        if got == _over_claims(_backed_is(lambda r, res, c: r / len(res) >= c["accuracy"])):
            note = _note(w["fraction"], _LOSS_UI)
        elif got == _over_claims(_backed_is(lambda r, res, c: 100 * r / len(res) > c["accuracy"])):
            note = _note(w["strict"], _LOSS_UI)
        elif got == _over_claims(_backed_is(lambda r, res, c: 100 * r / len(res) <= c["accuracy"])):
            note = _note(w["flip"], _LOSS_UI)
        elif got == _over_claims(_backed_is(lambda r, res, c: r >= c["accuracy"])):
            note = _note(w["count"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, backed, check.same_value):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["backed"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y - 2, alt, parts) + note, alt=w["title"])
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
    """A value of the lesson's, written in the check's messages by its name, such as C.PRACTICES[1]; the learner's
    function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_SHOP = {name: Named(visits, f'C.SHOPS["{name}"]') for name, visits in SHOPS.items()}
_PRACTICE = [Named(p, f"C.PRACTICES[{i}]") for i, p in enumerate(PRACTICES)]
_CLAIM = [Named(c, f"C.CLAIMS[{i}]") for i, c in enumerate(CLAIMS)]
_TEST = {name: Named(results, f'C.TESTS["{name}"]') for name, results in TESTS.items()}
_ONE = _visits((9, "student", 40))
_MIXED = _visits((20, "parent", 46), (9, "student", 40), (20, "student", 40), (9, "parent", 46))     # bolt, mixed up
_MOVING = _visits((9, "student", 40), (20, "parent", 46), (9, "parent", 40), (20, "student", 46))    # atlas, mixed up
_PROMISE = {"name": "promise", "kind": "false cure", "diligent": True, "distorts": False}
_SURVEY = {"name": "survey", "kind": "survey", "diligent": False, "distorts": False}
_COIN = {"name": "coin", "accuracy": 50}
_ACADEMIC = Named([True] * 99 + [False], "[True] * 99 + [False]")
_TEN = Named([True] * 9 + [False], "[True] * 9 + [False]")


# exercise 1: personalized, whether a shop gave different profiles different prices at the same hour
def _pz(fill: str) -> str:
    return ('def personalized(visits):\n    prices = {}\n    for visit in visits:\n        hour = visit["hour"]\n'
            '        if hour not in prices:\n            prices[hour] = []\n'
            '        prices[hour].append(visit["price"])\n    for hour in prices:\n'
            f'        if {fill}:\n            return True\n    return False\n')


_PZ_START = _pz("...")
_PZ = _pz("len(set(prices[hour])) > 1")
_PZ_LIST = _pz("len(prices[hour]) > 1")
_PZ_DYNAMIC = _pz("len(prices) > 1")
_PZ_FLIP = _pz("len(set(prices[hour])) == 1")
_PZ_ENDS = _pz("prices[hour][0] != prices[hour][-1]")


# exercise 2: unfair, whether a practice is unfair under the Unfair Commercial Practices Directive
def _uf(fill: str) -> str:
    return f'def unfair(practice):\n    if practice["kind"] in BLACKLIST:\n        return True\n    return {fill}\n'


_UF_START = _uf("...")
_UF = _uf('not practice["diligent"] and practice["distorts"]')
_UF_RETURN = '    return not practice["diligent"] and practice["distorts"]\n'
_UF_CARELESS = _uf('not practice["diligent"]')
_UF_OR = _uf('not practice["diligent"] or practice["distorts"]')
_UF_DILIGENT = _uf('practice["diligent"] and practice["distorts"]')
_UF_DISTORTS = _uf('practice["distorts"]')


# exercise 3: backed, whether the results of a test support the accuracy a claim promises
def _bk(fill: str) -> str:
    return ('def backed(claim, results):\n    right = 0\n    for result in results:\n        if result:\n'
            f'            right = right + 1\n    return {fill}\n')


_BK_START = _bk("...")
_BK = _bk('100 * right / len(results) >= claim["accuracy"]')
_BK_RETURN = '    return 100 * right / len(results) >= claim["accuracy"]\n'
_BK_COUNT = _bk('right >= claim["accuracy"]')
_BK_FRACTION = _bk('right / len(results) >= claim["accuracy"]')
_BK_STRICT = _bk('100 * right / len(results) > claim["accuracy"]')
_BK_FLIP = _bk('100 * right / len(results) <= claim["accuracy"]')

# The visible cases of personalized are atlas, bolt and cove, where the first and the last price of an hour differ
# whenever the hour holds different prices, so that comparing those two gives the same; the hidden cases have fern, where the middle price
# differs. The visible cases of unfair are pressure, default and rights, where every practice that is not diligent
# distorts, so that leaving out the distortion gives the same; the hidden cases have upsell. The visible cases of backed
# are tests of 100 answers, where the number of right answers is the percentage, so that comparing the number with the
# claim gives the same; the hidden cases have the reader, with a test of 50.


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "personalized": FunctionBox(
        name="personalized",
        function="personalized",
        start=_PZ_START,
        solution=_PZ,
        visible=[(_SHOP["atlas"],), (_SHOP["bolt"],), (_SHOP["cove"],)],
        hidden=[(_SHOP["dawn"],), (_SHOP["ember"],), (_SHOP["fern"],), ([],), (_ONE,), (_MIXED,), (_MOVING,)],
        first=[_DOTS],
        picture=personalized_picture,
        mistakes=[
            Mistake("list", wrong=_PZ_LIST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function says yes as soon as an hour "
                       "has two visits, even when both pay the same. Does it count the different prices?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zegt ja zodra een uur twee "
                       "bezoeken heeft, ook als beide hetzelfde betalen. Telt je functie de verschillende prijzen?"),
            Mistake("dynamic", wrong=_PZ_DYNAMIC,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the hours, so a "
                       "price that moves by the hour for everyone counts as personalized. Does it compare the prices "
                       "within one hour?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de uren, en zo telt een "
                       "prijs per uur van de dag, gelijk voor iedereen, als gepersonaliseerd. Vergelijkt je functie de "
                       "prijzen binnen één uur?"),
            Mistake("flip", wrong=_PZ_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function says yes for an hour in "
                       "which everyone pays the same. Does it ask for more than one price?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zegt ja bij een uur waarin "
                       "iedereen hetzelfde betaalt. Vraagt je functie om meer dan één prijs?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the list `prices[hour]` holds more "
                            "than one different price.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als de lijst `prices[hour]` meer dan "
                            "één verschillende prijs bevat."},
            "arguments": _args_text("visits", {"en": "one list of visits", "nl": "één lijst met bezoeken"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your answer `True` only when "
                            "two profiles see different prices at the same hour?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je antwoord alleen `True` als twee "
                            "profielen op hetzelfde uur verschillende prijzen zien?"},
            "almost": {"en": "Right for the cases the check shows first, where no hour has more than two different "
                             "prices. But `{call}` gives `{got}`, and it should give `{want}`. Does your function "
                             "look at every price of an hour?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen uur meer dan twee "
                             "verschillende prijzen heeft. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. "
                             "Kijkt je functie naar elke prijs van een uur?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which shop moves its prices by the hour, and "
                              "still asks everyone the same?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke winkel verschuift de prijs per uur, "
                              "en vraagt toch iedereen hetzelfde?"},
        },
    ),
    "unfair": FunctionBox(
        name="unfair",
        function="unfair",
        start=_UF_START,
        solution=_UF,
        visible=[(_PRACTICE[0],), (_PRACTICE[1],), (_PRACTICE[2],)],
        hidden=[(_PRACTICE[3],), (_PRACTICE[4],), (_PRACTICE[5],), (_PRACTICE[6],), (_PROMISE,), (_SURVEY,)],
        names={"BLACKLIST": BLACKLIST},
        first=[_DOTS],
        picture=unfair_picture,
        mistakes=[
            Mistake("or", wrong=_UF_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function calls a practice unfair as "
                       "soon as one test fails. Must both fail?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie noemt een praktijk oneerlijk "
                       "zodra één toets misgaat. Moeten beide toetsen misgaan?"),
            Mistake("diligent", wrong=_UF_DILIGENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function asks whether the practice "
                       "is diligent, and Article 5(2) asks whether it is not. Is a `not` missing?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vraagt of de praktijk zorgvuldig "
                       "is, en artikel 5, lid 2, vraagt of de praktijk onzorgvuldig is. Ontbreekt er een `not`?"),
            Mistake("distorts", wrong=_UF_DISTORTS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: this practice distorts choices, but it is "
                       "diligent. Does your function look at `practice[\"diligent\"]`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: deze praktijk verstoort keuzes, maar is "
                       "zorgvuldig. Kijkt je functie naar `practice[\"diligent\"]`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `practice` is not diligent and "
                            "distorts the choices of the average consumer.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `practice` onzorgvuldig is en de "
                            "keuzes van de gemiddelde consument verstoort."},
            "arguments": _args_text("practice", {"en": "one practice", "nl": "één praktijk"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your answer `True` for a kind in "
                            "`BLACKLIST`, and otherwise only when the practice is not diligent and distorts?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je antwoord `True` bij een soort in "
                            "`BLACKLIST`, en anders alleen als de praktijk onzorgvuldig is en verstoort?"},
            "almost": {"en": "Right for the cases the check shows first, where every practice that is not diligent "
                             "distorts too. But `{call}` gives `{got}`, and it should give `{want}`. Does your "
                             "function ask whether the practice distorts?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke onzorgvuldige "
                             "praktijk ook verstoort. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt "
                             "je functie of de praktijk verstoort?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which practice is unfair without failing "
                              "either test of Article 5(2)?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke praktijk is oneerlijk zonder voor "
                              "een toets van artikel 5, lid 2, te zakken?"},
        },
    ),
    "backed": FunctionBox(
        name="backed",
        function="backed",
        start=_BK_START,
        solution=_BK,
        visible=[(_CLAIM[0], _TEST["detector"]), (_CLAIM[1], _TEST["translator"]), (_CLAIM[2], _TEST["tagger"])],
        hidden=[(_CLAIM[3], _TEST["reader"]), (_CLAIM[4], _TEST["sorter"]), (_CLAIM[0], _ACADEMIC),
                (_COIN, [True, False]), (_CLAIM[1], _TEN), (_CLAIM[2], _TEST["translator"])],
        first=[_DOTS],
        picture=backed_picture,
        mistakes=[
            Mistake("fraction", wrong=_BK_FRACTION,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares a share between 0 "
                       "and 1 with a claim in percent. Does it multiply by 100?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt een aandeel tussen 0 "
                       "en 1 met een claim in procenten. Vermenigvuldigt je functie met 100?"),
            Mistake("strict", wrong=_BK_STRICT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: the test reaches exactly the accuracy of "
                       "the claim, and your function asks for more. Which sign also lets an equal share through?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: de test haalt precies de accuracy van "
                       "de claim, en je functie vraagt om meer. Welk teken laat een gelijk aandeel ook door?"),
            Mistake("flip", wrong=_BK_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function backs a claim that the test "
                       "does not reach. Does it ask whether the share is at least the claim?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie onderbouwt een claim, terwijl de "
                       "test de claim niet haalt. Vraagt je functie of het aandeel minstens de claim is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when the share of right answers in "
                            "`results`, in percent, is at least the accuracy of `claim`.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als het aandeel goede antwoorden in "
                            "`results`, in procenten, minstens de accuracy van `claim` is."},
            "arguments": _args_text("claim, results", {"en": "a claim and a list of results",
                                                       "nl": "een claim en een lijst met uitkomsten"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function compare the share "
                            "of right answers, in percent, with the accuracy of the claim?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vergelijkt je functie het aandeel goede "
                            "antwoorden, in procenten, met de accuracy van de claim?"},
            "almost": {"en": "Right for the cases the check shows first, where each test has 100 answers, so the "
                             "number of right answers is the percentage. But `{call}` gives `{got}`, and it should "
                             "give `{want}`. Does your function divide by the length of `results`?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke test 100 "
                             "antwoorden heeft, en het aantal goede antwoorden gelijk is aan het percentage. Maar `{call}` "
                             "geeft `{got}`, en het moet `{want}` zijn. Deelt je functie door de lengte van "
                             "`results`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which claim does its test miss, and by how "
                              "much?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke claim haalt de test niet, en met "
                              "hoeveel verschil?"},
        },
    ),
}

REQUIRED = ["personalized", "unfair", "backed", "basis"]

CASES = [
    ("personalized", _PZ_START, "empty", None),
    ("personalized", "", "empty", None),
    ("personalized", _PZ, "correct", None),
    ("personalized", _pz("len(set(prices[hour])) >= 2"), "correct", None),
    ("personalized", _pz("len(set(prices[hour])) != 1"), "correct", None),
    ("personalized", 'def personalized(visits):\n    first = {}\n    for visit in visits:\n'
                     '        hour = visit["hour"]\n        if hour in first and first[hour] != visit["price"]:\n'
                     '            return True\n        first[hour] = visit["price"]\n    return False\n',
     "correct", None),
    ("personalized", _PZ_ENDS, "almost", None),
    ("personalized", _pz("prices[hour][0] != prices[hour][-1] or len(set(prices[hour])) > 2"), "almost", None),
    ("personalized", _PZ_LIST, "wrong", "list"),
    ("personalized", _PZ_DYNAMIC, "wrong", "dynamic"),
    ("personalized", _PZ_FLIP, "wrong", "flip"),
    ("personalized", _pz("True"), "wrong", None),
    ("personalized", _pz("len(set(prices)) > 1"), "wrong", "dynamic"),
    ("personalized", _pz("len(set(price[hour])) > 1"), "error", None),
    ("personalized", _pz("len(set(prices[hour]) > 1"), "error", None),
    ("personalized", _pz("len(set(prices[visit])) > 1"), "error", None),
    ("personalized", _PZ.replace("def personalized(visits):", "def personalized(visits, hours):"), "error",
     "arguments"),
    ("personalized", 'def personalized(visits):\n    if visits == -1:\n        return False\n', "wrong", "unreached"),
    ("personalized", _PZ.replace("return ", "answer = "), "wrong", "no-return"),
    ("personalized", _PZ.replace("            return True\n", "            print(True)\n")
                        .replace("    return False\n", "    print(False)\n"), "wrong", "prints"),
    ("personalized", _PZ + "    more = ...\n", "wrong", "dots-left"),
    ("personalized", "x = 1\n", "wrong", "no-function"),
    ("unfair", _UF_START, "empty", None),
    ("unfair", "", "empty", None),
    ("unfair", _UF, "correct", None),
    ("unfair", _uf('practice["distorts"] and not practice["diligent"]'), "correct", None),
    ("unfair", _uf('not (practice["diligent"] or not practice["distorts"])'), "correct", None),
    ("unfair", 'def unfair(practice):\n    if practice["kind"] in BLACKLIST:\n        return True\n'
               '    if practice["diligent"]:\n        return False\n    return practice["distorts"]\n', "correct", None),
    ("unfair", _UF_CARELESS, "almost", None),
    ("unfair", _uf('not practice["diligent"] and practice["name"] != "upsell"'), "almost", None),
    ("unfair", _UF_OR, "wrong", "or"),
    ("unfair", _UF_DILIGENT, "wrong", "diligent"),
    ("unfair", _UF_DISTORTS, "wrong", "distorts"),
    ("unfair", _uf("True"), "wrong", None),
    ("unfair", _uf('practice["diligent"] or practice["distorts"]'), "wrong", None),
    ("unfair", _uf('not practice["Diligent"] and practice["distorts"]'), "error", None),
    ("unfair", _uf('not practice[diligent] and practice["distorts"]'), "error", None),
    ("unfair", _uf('not practice["diligent"] and practice["distorts"'), "error", None),
    ("unfair", _UF.replace("def unfair(practice):", "def unfair(practice, blacklist):"), "error", "arguments"),
    ("unfair", 'def unfair(practice):\n    if practice == -1:\n        return False\n', "wrong", "unreached"),
    ("unfair", _UF.replace("return ", "answer = "), "wrong", "no-return"),
    ("unfair", _UF.replace("        return True\n", "        print(True)\n")
                  .replace(_UF_RETURN, '    print(not practice["diligent"] and practice["distorts"])\n'), "wrong",
     "prints"),
    ("unfair", _UF + "    more = ...\n", "wrong", "dots-left"),
    ("unfair", "x = 1\n", "wrong", "no-function"),
    ("backed", _BK_START, "empty", None),
    ("backed", "", "empty", None),
    ("backed", _BK, "correct", None),
    ("backed", _bk('right / len(results) * 100 >= claim["accuracy"]'), "correct", None),
    ("backed", _bk('claim["accuracy"] <= 100 * right / len(results)'), "correct", None),
    ("backed", 'def backed(claim, results):\n    right = results.count(True)\n'
               '    return right >= claim["accuracy"] / 100 * len(results)\n', "correct", None),
    ("backed", _BK_COUNT, "almost", None),
    ("backed", _bk('right >= claim["accuracy"] or right >= 99'), "almost", None),
    ("backed", _BK_FRACTION, "wrong", "fraction"),
    ("backed", _BK_STRICT, "wrong", "strict"),
    ("backed", _BK_FLIP, "wrong", "flip"),
    ("backed", _bk("True"), "wrong", None),
    ("backed", _bk('100 * right / len(results) >= 95'), "wrong", None),
    ("backed", _bk('100 * right / len(results) >= claim["Accuracy"]'), "error", None),
    ("backed", _bk('100 * right / len(result) >= claim["accuracy"]'), "error", None),
    ("backed", _bk('100 * right / len(results) >= claim["accuracy"'), "error", None),
    ("backed", _BK.replace("def backed(claim, results):", "def backed(claim):"), "error", "arguments"),
    ("backed", 'def backed(claim, results):\n    if results == -1:\n        return False\n', "wrong", "unreached"),
    ("backed", _BK.replace("    return ", "    answer = "), "wrong", "no-return"),
    ("backed", _BK.replace(_BK_RETURN, '    print(100 * right / len(results) >= claim["accuracy"])\n'), "wrong",
     "prints"),
    ("backed", _BK + "    more = ...\n", "wrong", "dots-left"),
    ("backed", "x = 1\n", "wrong", "no-function"),
]
