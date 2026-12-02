"""Checks of the lesson law-brussels-effect: extra gives what following the EU rules costs a firm in the markets
outside the EU, one_version gives the firms for which one version that follows the EU rules everywhere costs no more
than a second version, and missing gives the conditions of Anu Bradford that are not known to hold.

Sources, read on 1 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, with the changes of the Digital Omnibus on AI, on the AI Act Service Desk of the European
Commission.
- Anu Bradford, "The Brussels Effect", Northwestern University Law Review 107(1), 2012, pp. 1-68, read in the
  journal's own repository. Page 3: "Europe’s unilateral power to regulate global markets." and "This phenomenon—the
  'Brussels Effect'—is the focus of this Article." Page 5: "the following conditions are necessary for a jurisdiction
  to dictate rules for global commerce: the jurisdiction must have a large domestic market, significant regulatory
  capacity, and the propensity to enforce strict rules over inelastic targets (e.g., consumer markets) as opposed to
  elastic targets (e.g., capital)." and "This is the case in particular when the firms’ conduct or production is
  nondivisible, meaning that it is not legally or technically feasible, or economically viable, for the firm to
  maintain different standards in different markets." Page 6: "This converts the EU rule into a global rule—the
  “de facto Brussels Effect.”" and, on firms that lobby their own governments to adopt the EU's standards, "the
  "de jure Brussels Effect."" The book: The Brussels Effect: How the European Union Rules the World, Oxford University
  Press, 2020.
- Julie Brill, Microsoft, "Microsoft’s commitment to GDPR, privacy and putting customers in control of their own data",
  Microsoft On the Issues, 21 May 2018: "we will extend the rights that are at the heart of GDPR to all of our consumer
  customers worldwide." and "they include the right to know what data we collect about you, to correct that data, to
  delete it and even to take it somewhere else."
- OECD, "Brazilian Personal Data Protection Legislation", 14 April 2025: "The Brazilian legislation on personal data
  protection is largely compatible with the European standards set forth in the GDPR framework." The European
  Commission adopted an adequacy decision for Brazil on 26 January 2026 (White & Case, 2 March 2026).
- UNCTAD, page "Data Protection and Privacy Legislation Worldwide" (no date shown): "137 out of 194 countries had put
  in place legislation to secure the protection of data and privacy."
- Charlotte Siegmann and Markus Anderljung, "The Brussels Effect and Artificial Intelligence", Centre for the
  Governance of AI, August 2022 (arXiv:2208.12645): "we tentatively conclude that both de facto and de jure Brussels
  effects are likely for parts of the EU regulatory regime."
- AI Act, Article 2(1)(a): the Regulation applies to "providers placing on the market or putting into service AI
  systems or placing on the market general-purpose AI models in the Union, irrespective of whether those providers are
  established or located within the Union or in a third country;".
- Meta, statement to Axios, 17 July 2024: "We will release a multimodal Llama model over the coming months, but not in
  the EU due to the unpredictable nature of the European regulatory environment".
- Eurostat, news of 10 July 2026: "On 1 January 2026, the EU population was estimated at 452.0 million inhabitants".

The translation app, its users in each market, what following the EU rules costs for each user, what a second
version costs, the firms A to E with their costs and users, and the made-up rules on savings and on AI models are made
up by the course. Which conditions hold for the EU's privacy rules is the course's reading of Bradford.
Everything that comes from the learner's code and goes into a picture is shown as fixed labels, numbers the course
formats, or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-brussels-effect"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def extra(users, per_user):
    total = 0
    for market in users:
        if market != "EU":
            total = total + per_user * users[market]
    return total


def one_version(extra, second):
    firms = []
    for firm in extra:
        if extra[firm] <= second:
            firms.append(firm)
    return firms


def missing(conditions):
    names = []
    for name in conditions:
        if conditions[name] != True:   # noqa: E712   True, False or None: only True holds
            names.append(name)
    return names


# A made-up translation app: millions of users in each market.
USERS = {"EU": 40, "US": 40, "BR": 10, "IN": 25, "JP": 5}
PER_USER = 0.2   # euros a year that following the EU rules costs for each user
SECOND = 20      # millions of euros a year that a second version costs to build and keep up
# Made-up firms: what following the EU rules would cost each of them outside the EU, in millions of euros a year,
# and their millions of users outside the EU. Firm A is the translation app.
FIRMS = {"A": 16, "B": 9, "C": 45, "D": 20, "E": 28}
OUTSIDE = {"A": 80, "B": 30, "C": 90, "D": 50, "E": 70}
# Bradford's conditions, in the order of the course: True when a condition holds, False when it does not, and None
# when nobody knows yet.
CONDITIONS = ("market", "capacity", "strict", "inelastic", "indivisible")
RULES = {
    "privacy": {"market": True, "capacity": True, "strict": True, "inelastic": True, "indivisible": True},
    "savings": {"market": True, "capacity": True, "strict": True, "inelastic": False, "indivisible": True},
    "models": {"market": True, "capacity": True, "strict": True, "inelastic": True, "indivisible": None},
}
COSTS = [0.05 * k for k in range(11)]   # euros a year for each user, from 0 to 0.5, for the picture of extra


def numbers() -> dict:
    """The numbers the lesson's text names."""
    firms = one_version(FIRMS, SECOND)
    outside = sum(n for market, n in USERS.items() if market != "EU")
    return {
        "outside": outside,
        "extra": extra(USERS, PER_USER),
        "even": SECOND / outside,
        "firms": firms,
        "covered": sum(OUTSIDE[f] for f in firms),
        "everyone": sum(OUTSIDE.values()),
        "missing": {name: missing(c) for name, c in RULES.items()},
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:640px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "One version or two",
        "caption": "a firm with users in five markets, one of which has strict rules",
        "one": ("one version", "costs: the strict rules outside the EU too"),
        "two": ("two versions", "costs: a second version to build and keep up"),
        "legend": ("the strict rules of the EU", "each market's own rules"),
        "spread": "When one version costs less, the EU rules spread:",
        "name": "the Brussels effect",
        "alt": "Two rows of five boxes, one for each market of a firm, as wide as its number of users: the EU, the "
               "US, Brazil, India and Japan. In the top row, one version: all five boxes are filled, since the "
               "product follows the strict rules of the EU in every market, which costs something outside the EU "
               "too. In the bottom row, two versions: only the EU box is filled, and the other four follow their own "
               "rules, which costs a second version to build and keep up. When one version costs less, the EU rules "
               "spread: the Brussels effect.",
    },
    "nl": {
        "title": "Eén versie of twee",
        "caption": "een bedrijf met gebruikers in vijf markten, waarvan één strenge regels heeft",
        "one": ("één versie", "kosten: de strenge regels ook buiten de EU"),
        "two": ("twee versies", "kosten: een tweede versie bouwen en bijhouden"),
        "legend": ("de strenge regels van de EU", "de eigen regels van elke markt"),
        "spread": "Kost één versie minder? Dan verspreiden de EU-regels zich:",
        "name": "het Brussel-effect",
        "alt": "Twee rijen van vijf vakken, één voor elke markt van een bedrijf, zo breed als het aantal gebruikers: "
               "de EU, de VS, Brazilië, India en Japan. In de bovenste rij één versie: alle vijf vakken zijn gevuld, "
               "omdat het product in elke markt de strenge regels van de EU volgt, wat ook buiten de EU iets kost. "
               "In de onderste rij twee versies: alleen het vak van de EU is gevuld, en de andere vier volgen de "
               "eigen regels, wat een tweede versie kost om te bouwen en bij te houden. Kost één versie minder? Dan "
               "verspreiden de EU-regels zich: het Brussel-effect.",
    },
}

_BX0, _BX1 = 112.0, 316.0   # where the boxes of the markets start and end


def _boxes() -> list:
    """For each market of the translation app, its name and where its box starts and ends."""
    total = sum(USERS.values())
    gap = 2.0
    width = _BX1 - _BX0 - gap * (len(USERS) - 1)
    out, x = [], _BX0
    for market, n in USERS.items():
        w = width * n / total
        out.append((market, x, x + w))
        x += w + gap
    return out


def idea_picture(lang: str) -> str:
    """Two rows of the five markets of a firm: one version with the strict rules everywhere, and two versions with
    the strict rules in the EU only: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]
    for k, key in enumerate(("one", "two")):
        top = 36 + 32 * k
        parts += [_t(8, top + 9, w[key][0], 6.4, 700, ink), _t(_BX0, top + 23, w[key][1], 5.6, 500, ink2)]
        for market, x0, x1 in _boxes():
            strict = key == "one" or market == "EU"
            parts.append(_rect(x0, top, x1 - x0, 13, ink3 if strict else "var(--ea-page)", ink2, rx=2))
    for market, x0, x1 in _boxes():
        parts.append(_t((x0 + x1) / 2, 32, market, 5.2, 600, ink2, "middle"))
    y = 108
    for k, label in enumerate(w["legend"]):
        x = 8 + 130 * k
        parts += [_rect(x, y - 6, 8, 7, ink3 if k == 0 else "var(--ea-page)", ink2, rx=1.5),
                  _t(x + 12, y, label, 5.8, 500, ink2)]
    parts += [_t(8, y + 16, w["spread"], 6.2, 600, ink), _t(8, y + 25, w["name"], 6.4, 700, ink)]
    return _svg(y + 32, w["alt"], parts)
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
        "extra": {
            "title": "Your extra() for the translation app",
            "intro": "What your `extra` gives for the translation app at costs per user from 0 to 0.5 euros a year, "
                     "beside what a second version costs, 20 million euros a year. Below the line, one version that "
                     "follows the EU rules everywhere is cheaper. The app and its numbers are made up by the course.",
            "none": "Your `extra` does not give a number for each cost per user yet, so there is nothing to draw.",
            "right": "Right: at 0.2 euros per user, following the EU rules outside the EU costs the app 16 million "
                     "euros a year, less than the 20 million of a second version; from 0.25 euros per user on, two "
                     "versions cost no more. Who outside the EU gains when the app keeps one version?",
            "units": "Your `extra` gives 80 at every cost per user: the number of users outside the EU, not what "
                     "they cost. What does each of them cost?",
            "once": "Your `extra` adds the cost of one user for each market, not for each user. How many users are "
                    "there in a market?",
            "off": "Some of your dots differ from the course's, drawn in the color of a mistake beside a dashed line "
                   "where the course puts them. Does your `extra` multiply the users of each market by `per_user`?",
            "elsewhere": "Right for the translation app, but not on the other cases of the check. What does the "
                         "check say?",
        },
        "one_version": {
            "title": "Your one_version() for the firms A to E",
            "intro": "What following the EU rules would cost each made-up firm outside the EU, with a line at the 20 "
                     "million euros of a second version. A filled bar is a firm that your `one_version` gives: it "
                     "sells one version that follows the EU rules everywhere.",
            "none": "Your `one_version` does not give a list of the firms A to E yet, so there is nothing to draw.",
            "right": "Right: firms A, B and D keep one version, so 160 of the 320 million users outside the EU get "
                     "the EU's rules without a law of their own country. Firm D pays the same either way; what "
                     "could tip its choice?",
            "strict": "Your `one_version` leaves out firm D, whose extra cost is exactly the 20 million euros of a "
                      "second version. Which does a firm keep at the same cost?",
            "flipped": "Your `one_version` gives the firms for which one version costs more than a second version. "
                       "Which firms are better off with one version?",
            "off": "Some of your bars differ from the course's, drawn in the color of a mistake, with a dashed box "
                   "where the course has a firm you left out. Which firms pay no more for one version?",
            "elsewhere": "Right for the firms A to E, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "missing": {
            "title": "Your missing() for three rules",
            "intro": "For each rule, a dot when a condition holds, a cross when it does not, and a question mark when "
                     "nobody knows yet, with a box around each condition that your `missing` gives. The first row is "
                     "the course's reading of Bradford; the other two rules are made up by the course.",
            "none": "Your `missing` does not give a list of names of conditions for each rule yet, so there is "
                    "nothing to draw.",
            "right": "Right: nothing is missing for the EU's privacy rules, which spread; for the made-up rule on "
                     "savings, money can move away, and for the made-up rule for AI models, nobody knows yet whether "
                     "firms keep one version. What else can a firm do with a strict market?",
            "false_only": "Your `missing` leaves out a condition that nobody knows about yet: the `None` of the rule "
                          "for AI models. Does a condition that might not hold count as holding?",
            "holds": "Your `missing` gives the conditions that hold, not the ones that are missing. Which value "
                     "means that a condition holds?",
            "all": "Your `missing` gives every condition, the ones that hold among them. Does it look at the value "
                   "of each condition?",
            "off": "Some of your boxes differ from the course's, drawn in the color of a mistake, with a dashed box "
                   "where the course has a condition you left out. Which value means that a condition holds?",
            "elsewhere": "Right for the three rules, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"extra": "your extra()", "one_version": "your one_version()", "missing": "your missing()"},
        "per_user": "euros per user",
        "second": "a second version: 20",
        "app": "the app",
        "million": "millions of euros a year",
        "at": "at 0.2 euros per user: {v} million euros a year, so {which}",
        "which": ("one version is cheaper", "two versions are cheaper"),
        "firm": "firm {f}: {v}",
        "users": "{n} million",
        "heads2": ("extra cost outside the EU, millions of euros a year", "users outside the EU"),
        "covered": "users outside the EU who get the EU rules: {c} of {n} million",
        "rules": {"privacy": "EU privacy rules", "savings": "made-up rule on savings",
                  "models": "made-up rule for AI models"},
        "heads": {"market": ("large", "market"), "capacity": ("capacity", "to enforce"), "strict": ("strict", "rules"),
                  "inelastic": ("targets", "stay"), "indivisible": ("one", "version")},
        "gives": "your missing() gives: {rows}",
        "alt_extra": "your extra gives, for the translation app at 0 to 0.5 euros per user: {rows}",
        "alt_firms": "your one_version gives: {rows}",
        "alt_missing": "your missing gives: {rows}",
    },
    "nl": {
        "extra": {
            "title": "Je extra() voor de vertaalapp",
            "intro": "Wat je `extra` geeft voor de vertaalapp bij kosten per gebruiker van 0 tot 0,5 euro per jaar, "
                     "naast wat een tweede versie kost, 20 miljoen euro per jaar. Onder de lijn is één versie die "
                     "overal de EU-regels volgt goedkoper. De app en de getallen zijn verzonnen door de course.",
            "none": "Je `extra` geeft nog geen getal bij elke prijs per gebruiker, dus er is niets te tekenen.",
            "right": "Goed: bij 0,2 euro per gebruiker kost het volgen van de EU-regels buiten de EU de app 16 "
                     "miljoen euro per jaar, minder dan de 20 miljoen van een tweede versie; vanaf 0,25 euro per "
                     "gebruiker kosten twee versies niet meer. Wie buiten de EU heeft er baat bij als de app één "
                     "versie houdt?",
            "units": "Je `extra` geeft bij elke prijs per gebruiker 80: het aantal gebruikers buiten de EU, en niet "
                     "wat de gebruikers kosten. Wat kost elke gebruiker?",
            "once": "Je `extra` telt per markt de kosten van één gebruiker op, en niet per gebruiker. Hoeveel "
                    "gebruikers heeft een markt?",
            "off": "Sommige stippen wijken af van de course: getekend in de kleur van een fout, naast een gestreepte "
                   "lijn waar de course de stippen zet. Vermenigvuldigt je `extra` de gebruikers van elke markt met "
                   "`per_user`?",
            "elsewhere": "Goed voor de vertaalapp, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "one_version": {
            "title": "Je one_version() voor de bedrijven A tot en met E",
            "intro": "Wat het volgen van de EU-regels elk verzonnen bedrijf buiten de EU zou kosten, met een lijn bij "
                     "de 20 miljoen euro van een tweede versie. Een gevulde balk is een bedrijf dat je `one_version` "
                     "geeft: het bedrijf verkoopt één versie die overal de EU-regels volgt.",
            "none": "Je `one_version` geeft nog geen lijst van de bedrijven A tot en met E, dus er is niets te "
                    "tekenen.",
            "right": "Goed: bedrijf A, B en D houden één versie, zodat 160 van de 320 miljoen gebruikers buiten de EU "
                     "de regels van de EU krijgen zonder een wet van het eigen land. Bedrijf D betaalt in beide "
                     "gevallen hetzelfde; wat kan de keuze van bedrijf D bepalen?",
            "strict": "Je `one_version` laat bedrijf D weg, met extra kosten van precies de 20 miljoen euro van een "
                      "tweede versie. Wat houdt een bedrijf bij gelijke kosten?",
            "flipped": "Je `one_version` geeft de bedrijven waarvoor één versie meer kost dan een tweede versie. Welke "
                       "bedrijven zijn beter uit met één versie?",
            "off": "Sommige balken wijken af van de course: getekend in de kleur van een fout, met een gestreept vak "
                   "waar de course een bedrijf heeft dat je wegliet. Welke bedrijven betalen niet meer voor één "
                   "versie?",
            "elsewhere": "Goed voor de bedrijven A tot en met E, maar niet bij de andere gevallen van de check. Wat "
                         "zegt de check?",
        },
        "missing": {
            "title": "Je missing() voor drie regels",
            "intro": "Per regel een stip als een voorwaarde geldt, een kruis als de voorwaarde niet geldt, en een "
                     "vraagteken als niemand het nog weet, met een vak om elke voorwaarde die je `missing` geeft. De "
                     "eerste rij is de lezing van Bradford door de course; de andere twee regels zijn verzonnen door "
                     "de course.",
            "none": "Je `missing` geeft nog niet bij elke regel een lijst met namen van voorwaarden, dus er is niets "
                    "te tekenen.",
            "right": "Goed: bij de privacyregels van de EU ontbreekt niets, en de regels verspreiden zich; bij de "
                     "verzonnen regel voor spaargeld kan het geld weg, en bij de verzonnen regel voor AI-modellen weet "
                     "niemand nog of bedrijven één versie houden. Wat kan een bedrijf nog meer doen met een strenge "
                     "markt?",
            "false_only": "Je `missing` laat een voorwaarde weg waarover nog niemand iets weet: de `None` van de "
                          "regel voor AI-modellen. Telt een voorwaarde die misschien niet geldt als een voorwaarde "
                          "die geldt?",
            "holds": "Je `missing` geeft de voorwaarden die gelden, en niet de voorwaarden die ontbreken. Welke "
                     "waarde betekent dat een voorwaarde geldt?",
            "all": "Je `missing` geeft elke voorwaarde, ook de voorwaarden die gelden. Kijkt je functie naar de "
                   "waarde van elke voorwaarde?",
            "off": "Sommige vakken wijken af van de course: getekend in de kleur van een fout, met een gestreept vak "
                   "waar je een voorwaarde van de course wegliet. Welke waarde betekent dat een voorwaarde geldt?",
            "elsewhere": "Goed voor de drie regels, maar niet bij de andere gevallen van de check. Wat zegt de check?",
        },
        "yours": {"extra": "je extra()", "one_version": "je one_version()", "missing": "je missing()"},
        "per_user": "euro per gebruiker",
        "second": "een tweede versie: 20",
        "app": "de app",
        "million": "miljoen euro per jaar",
        "at": "bij 0,2 euro per gebruiker: {v} miljoen euro per jaar, dus {which}",
        "which": ("één versie is goedkoper", "twee versies zijn goedkoper"),
        "firm": "bedrijf {f}: {v}",
        "users": "{n} miljoen",
        "heads2": ("extra kosten buiten de EU, miljoen euro per jaar", "gebruikers buiten de EU"),
        "covered": "gebruikers buiten de EU met de EU-regels: {c} van {n} miljoen",
        "rules": {"privacy": "privacyregels van de EU", "savings": "verzonnen regel voor spaargeld",
                  "models": "verzonnen regel voor AI-modellen"},
        "heads": {"market": ("grote", "markt"), "capacity": ("kunnen", "handhaven"), "strict": ("strenge", "regels"),
                  "inelastic": ("doelen", "blijven"), "indivisible": ("één", "versie")},
        "gives": "je missing() geeft: {rows}",
        "alt_extra": "je extra geeft, voor de vertaalapp bij 0 tot 0,5 euro per gebruiker: {rows}",
        "alt_firms": "je one_version geeft: {rows}",
        "alt_missing": "je missing geeft: {rows}",
    },
}


_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _num(x: float, lang: str, digits: int = 2) -> str:
    """x with at most `digits` decimals, without trailing zeros, in the language's notation."""
    out = f"{x:.{digits}f}".rstrip("0").rstrip(".") if digits else f"{x:.0f}"
    return out.replace(".", ",") if lang == "nl" else out


def _is_number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _like(got, args: list, make) -> bool:
    """True when got is what make gives on each of args."""
    return check.same_value(got, [make(*copy.deepcopy(a)) for a in args])


def _names(got, allowed) -> bool:
    """True when got is a list or tuple of names, each one of allowed."""
    return isinstance(got, (list, tuple)) and all(isinstance(g, str) and g in allowed for g in got)


_EX0, _EX1, _EY0, _EY1 = 52.0, 296.0, 34.0, 124.0   # the plane of extra(): 0 to 0.5 euros per user, 0 to 48 million
_ETOP = 48.0


def _px(c: float) -> float:
    return _EX0 + (_EX1 - _EX0) * c / 0.5


def _py(v: float) -> float:
    return _EY1 - (_EY1 - _EY0) * min(max(v, 0.0), _ETOP) / _ETOP


def extra_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["extra"]
    fn = _fn(seen)
    args = [(dict(USERS), c) for c in COSTS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(_is_number(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [extra(*a) for a in args]
    off = not check.same_value(got, want)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["extra"], 6.3, 700, loss if off else pred, "end"),
             _t(8, 24, words_["million"], 5.6, 600, ink2)]
    parts += [_line(_EX0, _EY1, _EX1, _EY1, ink3, 0.6), _line(_EX0, _EY0, _EX0, _EY1, ink3, 0.6)]
    for v in (0, 20, 40):
        parts.append(_t(_EX0 - 5, _py(v) + 2, str(v), 5.2, 500, ink2, "end"))
    for c in (0, 0.25, 0.5):
        parts.append(_t(_px(c), _EY1 + 9, _num(c, lang), 5.2, 500, ink2, "middle"))
    parts.append(_t(_EX1, _EY1 + 18, words_["per_user"], 5.2, 500, ink2, "end"))
    # what a second version costs, and the cost per user of the app
    parts += [_line(_EX0, _py(SECOND), _EX1, _py(SECOND), ink, 0.9),
              _t(_EX1, _py(SECOND) - 3, words_["second"], 5.6, 600, ink, "end"),
              _line(_px(PER_USER), _EY0, _px(PER_USER), _EY1, ink3, 0.5),
              _t(_px(PER_USER) + 3, _EY0 + 5, words_["app"], 5.2, 500, ink2)]
    if off:
        points = " ".join(f"{_px(c):.1f},{_py(v):.1f}" for c, v in zip(COSTS, want))
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:{ink};stroke-width:1;'
                     f'stroke-dasharray:2 1.5"/>')
    points = " ".join(f"{_px(c):.1f},{_py(v):.1f}" for c, v in zip(COSTS, got))
    parts.append(f'<polyline points="{points}" style="fill:none;stroke:{loss if off else pred};stroke-width:1.2"/>')
    for c, v, cv in zip(COSTS, got, want):
        color = pred if math.isclose(v, cv, rel_tol=1e-6, abs_tol=1e-9) else loss
        parts.append(f'<circle cx="{_px(c):.1f}" cy="{_py(v):.1f}" r="2.3" style="fill:{color}"/>')
    mine = got[COSTS.index(PER_USER)]
    y = _EY1 + 32
    parts.append(_t(8, y, words_["at"].format(v=_num(mine, lang), which=words_["which"][0 if mine <= SECOND else 1]),
                    6.3, 700, loss if off else pred))

    def units(users, per_user):
        return sum(n for m, n in users.items() if m != "EU")

    def once(users, per_user):
        return sum(per_user for m in users if m != "EU")

    note = (_note(w["units"], _LOSS_UI) if off and _like(got, args, units) else
            _note(w["once"], _LOSS_UI) if off and _like(got, args, once) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, extra) else _note(w["right"]))
    alt = words_["alt_extra"].format(rows=", ".join(_num(g, lang) for g in got))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_FX0, _FTOP = 64.0, 50.0   # where the bars of the firms start, and the most a bar shows, in millions of euros
_FW = 150.0                # the width of a bar at _FTOP


def _fx(v: float) -> float:
    return _FX0 + _FW * min(max(v, 0.0), _FTOP) / _FTOP


def firms_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["one_version"]
    fn = _fn(seen)
    args = [(dict(FIRMS), SECOND)]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not _names(got[0], FIRMS):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    mine = list(got[0])
    want = one_version(FIRMS, SECOND)
    off = mine != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["one_version"], 6.3, 700, loss if off else pred, "end")]
    parts += [_t(8, 24, words_["heads2"][0], 5.4, 600, ink2), _t(322, 24, words_["heads2"][1], 5.4, 600, ink2, "end")]
    top, row = 30.0, 17.0
    bottom = top + row * len(FIRMS)
    parts += [_line(_fx(SECOND), top - 4, _fx(SECOND), bottom, ink, 0.9),
              _t(_fx(SECOND), bottom + 8, words_["second"], 5.4, 600, ink, "middle")]
    for i, (firm, cost) in enumerate(FIRMS.items()):
        y = top + row * i
        chosen, right_ = firm in mine, firm in want
        color = pred if chosen == right_ else loss
        parts.append(_t(8, y + 8, words_["firm"].format(f=firm, v=cost), 5.9, 600, ink))
        if chosen:
            parts.append(_rect(_FX0, y + 2, _fx(cost) - _FX0, 9, color, color, rx=2))
        else:
            parts.append(_rect(_FX0, y + 2, _fx(cost) - _FX0, 9, "none", loss if right_ else ink3, rx=2))
        if right_ and not chosen:
            parts.append(_rect(_FX0 - 2, y, _fx(cost) - _FX0 + 4, 13, "none", ink, "2 1.5", rx=3))
        parts.append(_t(322, y + 8, words_["users"].format(n=OUTSIDE[firm]), 5.4, 500, ink2, "end"))
    covered = sum(OUTSIDE[f] for f in set(mine))
    y = bottom + 24
    parts.append(_t(8, y, words_["covered"].format(c=covered, n=sum(OUTSIDE.values())), 6.3, 700,
                    loss if off else pred))

    def make(cond):
        return lambda e, s: [f for f in e if cond(e[f], s)]

    note = (_note(w["strict"], _LOSS_UI) if off and _like(got, args, make(lambda v, s: v < s)) else
            _note(w["flipped"], _LOSS_UI) if off and (_like(got, args, make(lambda v, s: v > s))
                                                      or _like(got, args, make(lambda v, s: v >= s))) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, one_version) else _note(w["right"]))
    alt = words_["alt_firms"].format(rows=repr(mine))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_MX0, _MSTEP = 132.0, 38.0   # where the column of the first condition starts, and the width of a column


def missing_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["missing"]
    fn = _fn(seen)
    args = [(dict(c),) for c in RULES.values()]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(_names(g, CONDITIONS) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    got = [list(g) for g in got]
    want = [missing(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["missing"], 6.3, 700, loss if off else pred, "end")]
    for j, name in enumerate(CONDITIONS):
        x = _MX0 + _MSTEP * j + _MSTEP / 2
        head = words_["heads"][name]
        parts += [_t(x, 24, head[0], 5.2, 600, ink2, "middle"), _t(x, 31, head[1], 5.2, 600, ink2, "middle")]
    top, row = 36.0, 18.0
    for i, (rule, g, c) in enumerate(zip(RULES, got, want)):
        y = top + row * i
        parts.append(_t(8, y + 11, words_["rules"][rule], 5.8, 600, ink))
        for j, name in enumerate(CONDITIONS):
            x = _MX0 + _MSTEP * j + _MSTEP / 2
            value = RULES[rule][name]
            if value is True:
                parts.append(f'<circle cx="{x:.1f}" cy="{y + 9:.1f}" r="2.6" style="fill:{ink}"/>')
            else:
                parts.append(_t(x, y + 11.5, "×" if value is False else "?", 7.0, 700, ink, "middle"))
            if name in g:
                parts.append(_rect(x - 12, y + 2, 24, 14, "none", pred if name in c else loss, rx=3))
            elif name in c:
                parts.append(_rect(x - 12, y + 2, 24, 14, "none", ink, "2 1.5", rx=3))
    rows = [repr(g) for g in got]
    y = top + row * len(RULES) + 14
    parts.append(_t(8, y, words_["gives"].format(rows=", ".join(rows)), 6.0, 700, loss if off else pred))

    def make(cond):
        return lambda c: [n for n in c if cond(n, c[n])]

    note = (_note(w["false_only"], _LOSS_UI) if off and _like(got, args, make(lambda n, v: v is False)) else
            _note(w["holds"], _LOSS_UI) if off and _like(got, args, make(lambda n, v: v is True)) else
            _note(w["all"], _LOSS_UI) if off and _like(got, args, make(lambda n, v: True)) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, missing) else _note(w["right"]))
    alt = words_["alt_missing"].format(rows=", ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])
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

# exercise 1: extra, what following the EU rules costs outside the EU
def _ex(fill: str) -> str:
    return ("def extra(users, per_user):\n    total = 0\n    for market in users:\n        if market != \"EU\":\n"
            f"            total = total + {fill}\n    return total\n")


_EX_START = _ex("...")
_EX = _ex("per_user * users[market]")
_EX_UNITS = _ex("users[market]")
_EX_ONCE = _ex("per_user")
_EX_PLUS = _ex("per_user + users[market]")
_EX_DICT = _ex("per_user * users")


# exercise 2: one_version, the firms for which one version costs no more than a second version
def _ov(fill: str) -> str:
    return ("def one_version(extra, second):\n    firms = []\n    for firm in extra:\n"
            f"        if {fill}:\n            firms.append(firm)\n    return firms\n")


_OV_START = _ov("...")
_OV = _ov("extra[firm] <= second")
_OV_STRICT = _ov("extra[firm] < second")
_OV_FLIPPED = _ov("extra[firm] > second")
_OV_KEY = _ov("firm <= second")
_OV_DICT = _ov("extra <= second")


# exercise 3: missing, the conditions that are not known to hold
def _mi(fill: str) -> str:
    return ("def missing(conditions):\n    names = []\n    for name in conditions:\n"
            f"        if {fill}:\n            names.append(name)\n    return names\n")


_MI_START = _mi("...")
_MI = _mi("conditions[name] != True")
_MI_FALSE = _mi("conditions[name] == False")
_MI_HOLDS = _mi("conditions[name] == True")
_MI_ALL = _mi("name != True")
_MI_CALL = _mi("conditions(name) != True")

# In the visible cases of extra, a user costs 1 euro, so that a function that forgets the cost per user gives the
# same; the hidden cases have the translation app, at 0.2 euros per user, and other costs.
# In the visible cases of one_version, no firm's extra cost equals the cost of a second version, so that a function
# with < gives the same; the hidden cases have firm D, whose extra cost is exactly the 20 million of a second version.
# In the visible cases of missing, every value is True or False, so that a function that keeps only False gives the
# same; the hidden cases have the made-up rule for AI models, with a None.


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _dict_math(e: BaseException) -> bool:
    """A TypeError from arithmetic on the whole dictionary: `per_user * users`."""
    return isinstance(e, TypeError) and "'dict'" in str(e) and "*" in str(e)


def _text_compare(e: BaseException) -> bool:
    """A TypeError from comparing the name of a firm with a number: `firm <= second`."""
    return isinstance(e, TypeError) and "'str'" in str(e) and ("<" in str(e) or ">" in str(e))


def _dict_compare(e: BaseException) -> bool:
    """A TypeError from comparing the whole dictionary with a number: `extra <= second`."""
    return isinstance(e, TypeError) and "'dict'" in str(e) and ("<" in str(e) or ">" in str(e))


def _dict_call(e: BaseException) -> bool:
    """A TypeError from calling the dictionary: `conditions(name)`."""
    return isinstance(e, TypeError) and "'dict' object is not callable" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "extra": FunctionBox(
        name="extra",
        function="extra",
        start=_EX_START,
        solution=_EX,
        visible=[({"EU": 4, "US": 3}, 1), ({"EU": 2, "US": 1, "JP": 5}, 1), ({"EU": 7}, 1)],
        hidden=[(dict(USERS), PER_USER), ({"EU": 10, "US": 10}, 0.5), ({"US": 4, "IN": 6}, 2), ({}, 1),
                ({"EU": 3, "BR": 2}, 0.3)],
        first=[_DOTS],
        picture=extra_picture,
        mistakes=[
            Mistake("once", wrong=_EX_ONCE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds `per_user` once for "
                       "each market, so it counts markets, not users. How many users does a market have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt `per_user` één keer per "
                       "markt op, en telt zo markten, geen gebruikers. Hoeveel gebruikers heeft een markt?"),
            Mistake("plus", wrong=_EX_PLUS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the cost per user to "
                       "the number of users. What do the users of one market cost together?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de kosten per gebruiker op "
                       "bij het aantal gebruikers. Wat kosten de gebruikers van één markt samen?"),
            Mistake("dict", error=_dict_math,
                    en="With `{call}`, your function stops with a `TypeError`: `users` is the whole dictionary, and a "
                       "dictionary cannot be multiplied by a number. Which item of `users` belongs to `market`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `users` is de hele dictionary, en een "
                       "dictionary kun je niet met een getal vermenigvuldigen. Welk element van `users` hoort bij "
                       "`market`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what following the EU rules costs in one market: its users times "
                            "the cost for each user.",
                      "nl": "Vervang de `...` door wat het volgen van de EU-regels in één markt kost: de gebruikers "
                            "maal de kosten per gebruiker."},
            "arguments": _args_text("users, per_user", {"en": "a dictionary of users and a number",
                                                        "nl": "een dictionary met gebruikers en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function add, for each "
                            "market outside the EU, its users times `per_user`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je functie voor elke markt buiten "
                            "de EU de gebruikers maal `per_user` op?"},
            "almost": {"en": "Right for the cases the check shows first, in which a user costs 1 euro. But `{call}` "
                             "gives `{got}`, and it should give `{want}`. What does a user cost in this case?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin een gebruiker 1 euro "
                             "kost. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat kost een gebruiker in "
                             "dit geval?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: up to which cost per user is one version "
                              "cheaper for the translation app?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: tot welke kosten per gebruiker is één "
                              "versie goedkoper voor de vertaalapp?"},
        },
    ),
    "one_version": FunctionBox(
        name="one_version",
        function="one_version",
        start=_OV_START,
        solution=_OV,
        visible=[({"A": 5, "B": 30}, 20), ({"A": 25, "B": 10, "C": 3}, 20), ({"A": 40}, 20)],
        hidden=[(dict(FIRMS), SECOND), ({"X": 20}, 20), ({"A": 1, "B": 2}, 0), ({}, 20), ({"P": 12, "Q": 12}, 12)],
        first=[_DOTS],
        picture=firms_picture,
        mistakes=[
            Mistake("flipped", wrong=_OV_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the firms for which "
                       "one version costs more than a second version. Which firms are better off with one version?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de bedrijven over "
                       "waarvoor één versie meer kost dan een tweede versie. Welke bedrijven zijn beter uit met één "
                       "versie?"),
            Mistake("text", error=_text_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `firm` is the name of a firm, a piece "
                       "of text, and a text cannot be compared with a number. Which item of `extra` belongs to "
                       "`firm`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `firm` is de naam van een bedrijf, een "
                       "stuk tekst, en een tekst kun je niet met een getal vergelijken. Welk element van `extra` hoort "
                       "bij `firm`?"),
            Mistake("dict", error=_dict_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `extra` is the whole dictionary, and a "
                       "dictionary cannot be compared with a number. Which item of `extra` belongs to `firm`?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `extra` is de hele dictionary, en een "
                       "dictionary kun je niet met een getal vergelijken. Welk element van `extra` hoort bij `firm`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: one version costs the firm no more than a second "
                            "version.",
                      "nl": "Vervang de `...` door een voorwaarde: één versie kost het bedrijf niet meer dan een "
                            "tweede versie."},
            "arguments": _args_text("extra, second", {"en": "a dictionary of costs and a number",
                                                      "nl": "een dictionary met kosten en een getal"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep a firm only "
                            "when its extra cost is at most `second`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie een bedrijf alleen "
                            "over als de extra kosten hooguit `second` zijn?"},
            "almost": {"en": "Right for the cases the check shows first, in which no extra cost is exactly `second`. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. Which does a firm keep when "
                             "both cost the same?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de extra kosten nooit "
                             "precies `second` zijn. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat houdt "
                             "een bedrijf als allebei evenveel kosten?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many users outside the EU get the EU rules "
                              "from the firms that keep one version?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel gebruikers buiten de EU krijgen de "
                              "EU-regels van de bedrijven met één versie?"},
        },
    ),
    "missing": FunctionBox(
        name="missing",
        function="missing",
        start=_MI_START,
        solution=_MI,
        visible=[({"market": True, "strict": False},), ({"market": True, "capacity": True},),
                 ({"strict": False, "inelastic": False, "market": True},)],
        hidden=[(dict(c),) for c in RULES.values()] + [({"indivisible": None},),
                                                       ({"market": None, "strict": False},), ({},)],
        first=[_DOTS],
        picture=missing_picture,
        mistakes=[
            Mistake("holds", wrong=_MI_HOLDS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the conditions that "
                       "hold, not the ones that are missing. Which values should it keep?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de voorwaarden die "
                       "gelden, en niet de voorwaarden die ontbreken. Welke waarden moet je functie houden?"),
            Mistake("all", wrong=_MI_ALL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function compares `name`, a piece "
                       "of text, with `True`, and a text is never equal to `True`, so every condition stays. Which "
                       "value belongs to `name`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vergelijkt `name`, een stuk "
                       "tekst, met `True`, en een tekst is nooit gelijk aan `True`, zodat elke voorwaarde blijft "
                       "staan. Welke waarde hoort bij `name`?"),
            Mistake("call", error=_dict_call,
                    en="With `{call}`, your function stops with a `TypeError`: round parentheses call a function, "
                       "and `conditions` is a dictionary. How do you look up the value of `name` in a dictionary?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: ronde haakjes roepen een functie aan, en "
                       "`conditions` is een dictionary. Hoe zoek je de waarde van `name` op in een dictionary?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the condition `name` is not known to hold.",
                      "nl": "Vervang de `...` door een voorwaarde: van de voorwaarde `name` is niet bekend dat de "
                            "voorwaarde geldt."},
            "arguments": _args_text("conditions", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep every "
                            "condition whose value is not `True`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie elke voorwaarde over "
                            "met een andere waarde dan `True`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every value is `True` or `False`. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. Does a condition that nobody "
                             "knows about yet count as holding?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke waarde `True` of "
                             "`False` is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Telt een voorwaarde "
                             "waarover nog niemand iets weet als een voorwaarde die geldt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which condition is missing for the made-up "
                              "rule on savings, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke voorwaarde ontbreekt bij de "
                              "verzonnen regel voor spaargeld, en waarom?"},
        },
    ),
}

# The lesson is done when these are correct. "leave" is the choice question at the end.
REQUIRED = ["extra", "one_version", "missing", "leave"]

_EX_RETURN = "    return total"
_OV_RETURN = "    return firms"
_MI_RETURN = "    return names"

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("extra", _EX_START, "empty", None),
    ("extra", "", "empty", None),
    ("extra", _EX, "correct", None),
    ("extra", _ex("users[market] * per_user"), "correct", None),
    ("extra", _ex("per_user * users.get(market)"), "correct", None),
    ("extra", _EX_UNITS, "almost", None),
    ("extra", _ex("users[market] * 1"), "almost", None),
    ("extra", _EX_ONCE, "wrong", "once"),
    ("extra", _EX_PLUS, "wrong", "plus"),
    ("extra", _EX_DICT, "error", "dict"),
    ("extra", _ex("users[market] * 2"), "wrong", None),
    ("extra", _ex("per_user *"), "error", None),
    ("extra", _EX.replace("def extra(users, per_user):", "def extra(users):"), "error", "arguments"),
    ("extra", _EX.replace(_EX_RETURN, "    if total == -1:\n        return total"), "wrong", "unreached"),
    ("extra", _EX.replace(_EX_RETURN, "    found = total"), "wrong", "no-return"),
    ("extra", _EX.replace(_EX_RETURN, "    print(total)"), "wrong", "prints"),
    ("extra", _EX.replace(_EX_RETURN, "    more = ...\n" + _EX_RETURN), "wrong", "dots-left"),
    ("extra", "x = 1\n", "wrong", "no-function"),
    ("one_version", _OV_START, "empty", None),
    ("one_version", "", "empty", None),
    ("one_version", _OV, "correct", None),
    ("one_version", _ov("second >= extra[firm]"), "correct", None),
    ("one_version", _ov("not extra[firm] > second"), "correct", None),
    ("one_version", _OV_STRICT, "almost", None),
    ("one_version", _ov("second > extra[firm]"), "almost", None),
    ("one_version", _OV_FLIPPED, "wrong", "flipped"),
    ("one_version", _ov("extra[firm] >= second"), "wrong", None),
    ("one_version", _OV_KEY, "error", "text"),
    ("one_version", _OV_DICT, "error", "dict"),
    ("one_version", _ov("firm == \"A\""), "wrong", None),
    ("one_version", _ov("extra[firm] <="), "error", None),
    ("one_version", _OV.replace("def one_version(extra, second):", "def one_version(extra):"), "error",
     "arguments"),
    ("one_version", _OV.replace(_OV_RETURN, "    if second == -1:\n        return firms"), "wrong", "unreached"),
    ("one_version", _OV.replace(_OV_RETURN, "    found = firms"), "wrong", "no-return"),
    ("one_version", _OV.replace(_OV_RETURN, "    print(firms)"), "wrong", "prints"),
    ("one_version", _OV.replace(_OV_RETURN, "    more = ...\n" + _OV_RETURN), "wrong", "dots-left"),
    ("one_version", "x = 1\n", "wrong", "no-function"),
    ("missing", _MI_START, "empty", None),
    ("missing", "", "empty", None),
    ("missing", _MI, "correct", None),
    ("missing", _mi("not conditions[name]"), "correct", None),
    ("missing", _mi("conditions[name] is not True"), "correct", None),
    ("missing", _MI_FALSE, "almost", None),
    ("missing", _mi("conditions[name] is False"), "almost", None),
    ("missing", _MI_HOLDS, "wrong", "holds"),
    ("missing", _mi("conditions[name]"), "wrong", "holds"),
    ("missing", _MI_ALL, "wrong", "all"),
    ("missing", _MI_CALL, "error", "call"),
    ("missing", _mi("len(name) > 6"), "wrong", None),
    ("missing", _mi("conditions[name] !="), "error", None),
    ("missing", _MI.replace("def missing(conditions):", "def missing():"), "error", "arguments"),
    ("missing", _MI.replace(_MI_RETURN, "    if names == 1:\n        return names"), "wrong", "unreached"),
    ("missing", _MI.replace(_MI_RETURN, "    found = names"), "wrong", "no-return"),
    ("missing", _MI.replace(_MI_RETURN, "    print(names)"), "wrong", "prints"),
    ("missing", _MI.replace(_MI_RETURN, "    more = ...\n" + _MI_RETURN), "wrong", "dots-left"),
    ("missing", "x = 1\n", "wrong", "no-function"),
]
