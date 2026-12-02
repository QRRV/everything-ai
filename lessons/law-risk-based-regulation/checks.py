"""Checks of the lesson law-risk-based-regulation: expected_harm adds up probability times severity over the harms of
a use, risk_class puts a score in the class whose lowest score it reaches, and liability_cost says what a company
expects to pay when the rules only act after the harm, through liability.

Sources, read on 1 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, with the changes of the Digital Omnibus on AI.
- AI Act, Article 3(2), on the AI Act Service Desk of the European Commission (consolidated text of 27 July 2026):
  "'risk' means the combination of the probability of an occurrence of harm and the severity of that harm;".
- AI Act, recital 26 (official version of 13 June 2024): "In order to introduce a proportionate and effective set of
  binding rules for AI systems, a clearly defined risk-based approach should be followed." The rest of the recital,
  in the course's words: the type and content of the rules follow the intensity and scope of the risks, which
  justifies banning some practices, requirements for high-risk systems and transparency duties for others.
- Steven Shavell, "Liability for Harm versus Regulation of Safety", The Journal of Legal Studies 13 (June 1984)
  357-374, doi:10.1086/467745 (NBER Working Paper 1218, 1983), the abstract: "Four general determinants of the
  relative social desirability of liability and regulation are first identified": "differences in knowledge about
  risky activities as between a social authority and private parties", "the possibility that parties would not be
  able to pay fully for harm done", "the chance that they would not face suit for harm done", and "administrative
  costs". The paper finds the choices observed broadly rational: liability for the usual risks of accidents, direct
  rules for activities with large risks to health or the environment.
- Louis Anthony Cox Jr., "What's Wrong with Risk Matrices?", Risk Analysis 28(2) (2008) 497-512,
  doi:10.1111/j.1539-6924.2008.01030.x, the abstract: "Typical risk matrices can correctly and unambiguously compare
  only a small fraction (e.g., less than 10%) of randomly selected pairs of hazards."; "They can assign identical
  ratings to quantitatively very different risks"; they "can be "worse than useless," leading to worse-than-random
  decisions."; "different users may obtain opposite ratings of the same quantitative risks."
- Directive (EU) 2024/2853 on liability for defective products, as the European Parliament's Legislative Train
  describes it (updated 15 December 2024): "no fault-based liability of producers for damage caused by defective
  products"; the definition of a product extends to "digital manufacturing files and software"; "The new rules will
  apply to products placed on the market 24 months after the directive comes into force (9 December 2026)."
- The levels of the AI Act and the maximum fine for a prohibited practice, as in soc-people-and-machines.

The eight uses with their harms, the probabilities and severities, the two sets of limits and the three companies are
made up by the course. The AI Act does not compute a score for each system: it lists kinds of use, and the score
here only shows the idea behind those lists. Everything that comes from the learner's code and goes into a picture
is shown as fixed labels or numbers, or passed through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-risk-based-regulation"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def expected_harm(harms):
    total = 0
    for probability, severity in harms:
        total = total + probability * severity
    return total


def risk_class(score, limits):
    found = limits[0][0]
    for name, lowest in limits:
        if score >= lowest:
            found = name
    return found


def liability_cost(probability, damage, chance_sued, assets):
    paid = min(damage, assets)
    return probability * chance_sued * paid


# Eight uses of AI, each with the harms it can do: (probability, severity). The probability is the chance of the harm
# each time the system is used, the severity runs from 1 (a small nuisance) to 100 (the worst). All made up.
USES = {
    "spam filter": [(0.01, 2)],
    "game opponent": [(0.001, 1)],
    "route planner": [(0.02, 5)],
    "customer chatbot": [(0.05, 3), (0.01, 10)],
    "CV screening": [(0.1, 30)],
    "credit scoring": [(0.08, 40)],
    "medical triage": [(0.02, 80), (0.1, 20)],
    "social scoring": [(0.5, 60)],
}
# The course's limits: each class with the lowest expected harm that puts a use in it, from low to high.
LIMITS = [["minimal", 0], ["limited", 0.2], ["high", 1], ["unacceptable", 20]]
# Other limits, lower for limited and high, and a lower step to unacceptable.
NEW_LIMITS = [["minimal", 0], ["limited", 0.05], ["high", 0.2], ["unacceptable", 3.5]]

# Three companies under liability alone. damage is the harm of one accident in euros, chance_sued the chance that the
# company is taken to court for it, assets what the company could pay. All made up.
FIRMS = [
    {"name": "large company", "probability": 0.01, "damage": 50000, "chance_sued": 0.9, "assets": 10000000},
    {"name": "small start-up", "probability": 0.01, "damage": 50000, "chance_sued": 0.9, "assets": 5000},
    {"name": "harm spread thin", "probability": 0.5, "damage": 20, "chance_sued": 0.01, "assets": 10000000},
]


def _firm_args(f: dict) -> tuple:
    return f["probability"], f["damage"], f["chance_sued"], f["assets"]


def numbers() -> dict:
    """The numbers the lesson's text names."""
    scores = {u: round(expected_harm(h), 6) for u, h in USES.items()}
    classes = {u: risk_class(s, LIMITS) for u, s in scores.items()}
    new = {u: risk_class(s, NEW_LIMITS) for u, s in scores.items()}
    harm = {f["name"]: round(f["probability"] * f["damage"], 6) for f in FIRMS}
    paid = {f["name"]: round(liability_cost(*_firm_args(f)), 6) for f in FIRMS}
    return {
        "scores": scores,
        "classes": classes,
        "per_class": {n: list(classes.values()).count(n) for n, _ in LIMITS},
        "new_classes": new,
        "moved": [u for u in USES if classes[u] != new[u]],
        "harm": harm,
        "paid": paid,
        "share": {k: round(paid[k] / harm[k], 4) for k in harm},
        "example": scores["customer chatbot"],
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:630px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "Risk: probability times severity",
        "caption": "both axes grow tenfold per step",
        "x": "probability of the harm",
        "y": "severity",
        "xticks": ("0.001", "0.01", "0.1", "1"),
        "yticks": ("1", "10", "100"),
        "limits": ("0.2", "1", "20"),
        "classes": ("minimal", "limited", "high", "unacceptable"),
        "market": "on the market",
        "harm": "harm",
        "before": ("before: ex ante", "checks, approval, bans"),
        "after": ("after: ex post", "liability, fines"),
        "alt": "Left, a plane with the probability of a harm across, from 0.001 to 1, and its severity up, from 1 to "
               "100, both growing tenfold per step. Three diagonal lines mark where probability times severity is "
               "0.2, 1 and 20; they split the plane into four classes, from minimal at the bottom left through "
               "limited and high to unacceptable at the top right. Below, a line through time: rules before a "
               "system is on the market act ex ante, with checks, approval and bans; rules after a harm act ex post, "
               "with liability and fines.",
    },
    "nl": {
        "title": "Risico: kans maal ernst",
        "caption": "beide assen worden per stap tien keer zo groot",
        "x": "kans op de schade",
        "y": "ernst",
        "xticks": ("0,001", "0,01", "0,1", "1"),
        "yticks": ("1", "10", "100"),
        "limits": ("0,2", "1", "20"),
        "classes": ("minimaal", "beperkt", "hoog", "onaanvaardbaar"),
        "market": "op de markt",
        "harm": "schade",
        "before": ("vooraf: ex ante", "controles, goedkeuring, verboden"),
        "after": ("achteraf: ex post", "aansprakelijkheid, boetes"),
        "alt": "Links een vlak met de kans op een schade naar rechts, van 0,001 tot 1, en de ernst omhoog, van 1 tot "
               "100, allebei per stap tien keer zo groot. Drie schuine lijnen geven aan waar kans maal ernst 0,2, 1 "
               "en 20 is; de lijnen verdelen het vlak in vier klassen, van minimaal linksonder via beperkt en hoog "
               "naar onaanvaardbaar rechtsboven. Daaronder een lijn door de tijd: regels voordat een systeem op de "
               "markt is werken ex ante, met controles, goedkeuring en verboden; regels na een schade werken ex "
               "post, met aansprakelijkheid en boetes.",
    },
}

_PX0, _PX1, _PY0, _PY1 = 64.0, 250.0, 40.0, 150.0   # the plane: x for probability 0.001 to 1, y for severity 100 to 1


def _plane(u: float, v: float) -> tuple:
    """Where log10(probability) u and log10(severity) v are drawn."""
    return _PX0 + (u + 3) / 3 * (_PX1 - _PX0), _PY1 - v / 2 * (_PY1 - _PY0)


def idea_picture(lang: str) -> str:
    """The plane of probability and severity on log scales, with the lines of the course's limits and the four
    classes between them, and below it a line through time from rules before the market to rules after a harm: ink
    only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2),
             _rect(_PX0, _PY0, _PX1 - _PX0, _PY1 - _PY0, "none", ink3, rx=0)]
    for k, label in enumerate(w["xticks"]):
        x, _ = _plane(k - 3, 0)
        parts += [_line(x, _PY1, x, _PY1 + 3, ink2, 1.0), _t(x, _PY1 + 11, label, 5.8, 500, ink2, "middle")]
    for k, label in enumerate(w["yticks"]):
        _, y = _plane(-3, k)
        parts += [_line(_PX0 - 3, y, _PX0, y, ink2, 1.0), _t(_PX0 - 5, y + 2, label, 5.8, 500, ink2, "end")]
    parts += [_t((_PX0 + _PX1) / 2, _PY1 + 20, w["x"], 6.0, 600, ink, "middle"),
              _t(8, (_PY0 + _PY1) / 2, w["y"], 6.0, 600, ink)]
    for limit, label in zip((0.2, 1, 20), w["limits"]):
        c = math.log10(limit)
        u0, u1 = max(-3.0, c - 2), min(0.0, c)
        (xa, ya), (xb, yb) = _plane(u0, c - u0), _plane(u1, c - u1)
        parts += [_line(xa, ya, xb, yb, ink, 1.2), _t(xa, _PY0 - 4, "= " + label, 5.8, 600, ink, "middle")]
    # the first three classes inside the plane, the last one beside it, at the height where it meets the edge
    for (u, v, anchor), label in zip(((-2.95, 0.15, "start"), (-1.1, 0.72, "middle"), (-0.75, 1.3, "middle"),
                                      (0.06, 1.68, "start")), w["classes"]):
        x, y = _plane(u, v)
        parts.append(_t(x, y, label, 6.0, 700, ink, anchor))
    top = _PY1 + 40
    parts += [_line(8, top, 322, top, ink2, 1.0), _line(150, top - 5, 150, top + 5, ink, 1.4),
              _line(248, top - 5, 248, top + 5, ink, 1.4),
              _t(150, top - 8, w["market"], 6.0, 600, ink, "middle"), _t(248, top - 8, w["harm"], 6.0, 600, ink, "middle"),
              _t(8, top + 14, w["before"][0], 6.4, 700, ink), _t(8, top + 23, w["before"][1], 5.8, 500, ink2),
              _t(322, top + 14, w["after"][0], 6.4, 700, ink, "end"),
              _t(322, top + 23, w["after"][1], 5.8, 500, ink2, "end")]
    return _svg(top + 30, w["alt"], parts)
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

USE_NAMES = {
    "en": {u: u for u in USES},
    "nl": {"spam filter": "spamfilter", "game opponent": "tegenstander in een game", "route planner": "routeplanner",
           "customer chatbot": "klantenchatbot", "CV screening": "cv-selectie", "credit scoring": "kredietscore",
           "medical triage": "medische triage", "social scoring": "sociale scoring"},
}
CLASS_NAMES = {"en": {n: n for n, _ in LIMITS},
               "nl": {"minimal": "minimaal", "limited": "beperkt", "high": "hoog", "unacceptable": "onaanvaardbaar"}}
FIRM_NAMES = {"en": {f["name"]: f["name"] for f in FIRMS},
              "nl": {"large company": "groot bedrijf", "small start-up": "kleine start-up",
                     "harm spread thin": "schade dun verspreid"}}

YOURS_TEXT = {
    "en": {
        "expected_harm": {
            "title": "Your expected_harm() on eight uses of AI",
            "intro": "The expected harm of each use, on a scale that grows tenfold per step. The uses, their harms and "
                     "the numbers are made up by the course.",
            "none": "Your `expected_harm` does not give a number for each use yet, so there is nothing to draw.",
            "right": "Right: from 0.001 for the game opponent to 30 for social scoring, a factor of 30,000. Which "
                     "uses would you check before they reach the market?",
            "added": "Your `expected_harm` adds probability and severity, so a harm that almost never happens still "
                     "counts in full. How do a small chance and a large harm combine?",
            "severity": "Your `expected_harm` counts each harm in full, whatever its chance. What does the "
                        "probability add?",
            "probability": "Your `expected_harm` counts only the chances, and a small nuisance weighs as much as the "
                           "worst harm. What does the severity add?",
            "last": "Your `expected_harm` keeps only the last harm of each use, so the customer chatbot and medical "
                    "triage come out too low. How do the harms of one use add up?",
            "off": "Some of your dots differ from the course's, drawn in the color of a mistake beside a dashed ring "
                   "where the course puts them. How do the harms of each use add up?",
            "elsewhere": "Right for the eight uses, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "risk_class": {
            "title": "Your risk_class() with two sets of limits",
            "intro": "Each use in the class that your `risk_class` gives it, first with the course's limits, then "
                     "with lower ones. The scores are those of the course's `expected_harm`.",
            "none": "Your `risk_class` does not give one of the names of the classes for each use yet, so there is "
                    "nothing to draw.",
            "right": "Right: with the lower limits, 3 of the 8 uses move up a class, while the uses themselves stay "
                     "the same. Who sets the limits, and on what grounds?",
            "flipped": "Your `risk_class` puts small scores in the highest class: it keeps a class when its lowest "
                       "score is at least the score. Which of the two should be the larger?",
            "off": "Some of your cards sit in a different class from the course's, drawn with a dashed outline. Which "
                   "lowest score does each use reach?",
            "elsewhere": "Right for the eight uses, but not on the other cases of the check, such as a score exactly "
                         "on a limit. What does the check say?",
        },
        "liability_cost": {
            "title": "Your liability_cost() for three companies",
            "intro": "For each company, the open bar is the expected harm of one use, and the filled bar what your "
                     "`liability_cost` says the company expects to pay when only liability acts. The companies are "
                     "made up by the course.",
            "none": "Your `liability_cost` does not give a number for each company yet, so there is nothing to draw.",
            "right": "Right: the large company expects to pay 90% of the harm it causes, the small start-up 9%, and "
                     "the harm spread thin costs its maker 1%. Where does liability alone fall short?",
            "max": "Your `liability_cost` lets a company pay more than the damage, up to all it owns. What can a "
                   "court make a company pay, at most?",
            "assets": "Your `liability_cost` lets every company pay all it owns, whatever the damage. Which of the "
                      "two limits the payment?",
            "uncapped": "Your `liability_cost` lets the small start-up pay damage of 50,000 euros with 5,000 in "
                        "assets. What can a company pay that owns less than the damage?",
            "off": "Some of your bars differ from the course's, drawn in the color of a mistake beside a dashed "
                   "mark where the course puts them. What does each company expect to pay?",
            "elsewhere": "Right for the three companies, but not on the other cases of the check. What does the "
                         "check say?",
        },
        "yours": {"expected_harm": "your expected_harm()", "risk_class": "your risk_class()",
                  "liability_cost": "your liability_cost()"},
        "blocks": ("the course's limits", "lower limits"),
        "moved": "{n} of 8 move up a class",
        "pays": "pays {p}% of the expected harm: {a} of {b} euros",
        "alt_harm": "your expected_harm gives: {rows}",
        "alt_class": "your risk_class gives, with the course's limits: {one}; with lower limits: {two}",
        "alt_cost": "your liability_cost gives: {rows}",
    },
    "nl": {
        "expected_harm": {
            "title": "Je expected_harm() op acht toepassingen van AI",
            "intro": "De verwachte schade van elke toepassing, op een schaal die per stap tien keer zo groot wordt. "
                     "De toepassingen, de schades en de getallen zijn verzonnen door de course.",
            "none": "Je `expected_harm` geeft nog niet bij elke toepassing een getal, dus er is niets te tekenen.",
            "right": "Goed: van 0,001 bij de tegenstander in een game tot 30 bij sociale scoring, een factor 30.000. "
                     "Welke toepassingen zou je controleren voordat de toepassingen op de markt komen?",
            "added": "Je `expected_harm` telt kans en ernst op, zodat een schade die bijna nooit gebeurt toch "
                     "helemaal meetelt. Hoe combineer je een kleine kans met een grote schade?",
            "severity": "Je `expected_harm` telt elke schade helemaal mee, wat de kans ook is. Wat doet de kans "
                        "erbij?",
            "probability": "Je `expected_harm` telt alleen de kansen, en een klein ongemak weegt even zwaar als de "
                           "ergste schade. Wat doet de ernst erbij?",
            "last": "Je `expected_harm` houdt alleen de laatste schade van elke toepassing, zodat de klantenchatbot "
                    "en de medische triage te klein uitvallen. Hoe tellen de schades van één toepassing op?",
            "off": "Sommige punten wijken af van de course: getekend in de kleur van een fout, naast een gestreepte "
                   "ring waar de course het punt zet. Hoe tellen de schades van elke toepassing op?",
            "elsewhere": "Goed voor de acht toepassingen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "risk_class": {
            "title": "Je risk_class() met twee sets grenzen",
            "intro": "Elke toepassing in de klasse die je `risk_class` geeft, eerst met de grenzen van de course, "
                     "daarna met lagere grenzen. De scores komen uit de `expected_harm` van de course.",
            "none": "Je `risk_class` geeft nog niet bij elke toepassing een van de namen van de klassen, dus er is "
                    "niets te tekenen.",
            "right": "Goed: met de lagere grenzen gaan 3 van de 8 toepassingen een klasse omhoog, terwijl de "
                     "toepassingen zelf hetzelfde blijven. Wie legt de grenzen vast, en op welke gronden?",
            "flipped": "Je `risk_class` zet kleine scores in de hoogste klasse: je functie houdt een klasse als de "
                       "laagste score van de klasse minstens de score is. Welke van de twee hoort de grootste te "
                       "zijn?",
            "off": "Sommige kaarten staan in een andere klasse dan bij de course, getekend met een gestreepte rand. "
                   "Welke laagste score haalt elke toepassing?",
            "elsewhere": "Goed voor de acht toepassingen, maar niet bij de andere gevallen van de check, zoals een "
                         "score precies op een grens. Wat zegt de check?",
        },
        "liability_cost": {
            "title": "Je liability_cost() voor drie bedrijven",
            "intro": "Bij elk bedrijf is de open balk de verwachte schade van één keer gebruiken, en de gevulde balk "
                     "wat het bedrijf volgens je `liability_cost` verwacht te betalen als alleen aansprakelijkheid "
                     "werkt. De bedrijven zijn verzonnen door de course.",
            "none": "Je `liability_cost` geeft nog niet bij elk bedrijf een getal, dus er is niets te tekenen.",
            "right": "Goed: het grote bedrijf verwacht 90% te betalen van de schade die het veroorzaakt, de kleine "
                     "start-up 9%, en de dun verspreide schade kost de maker 1%. Waar schiet aansprakelijkheid "
                     "alleen tekort?",
            "max": "Je `liability_cost` laat een bedrijf meer betalen dan de schade, tot alles wat het bedrijf bezit. "
                   "Wat kan een rechter een bedrijf hoogstens laten betalen?",
            "assets": "Je `liability_cost` laat elk bedrijf alles betalen wat het bezit, hoe groot de schade ook is. "
                      "Welke van de twee begrenst de betaling?",
            "uncapped": "Je `liability_cost` laat de kleine start-up een schade van 50.000 euro betalen met 5000 euro "
                        "bezit. Wat kan een bedrijf betalen dat minder bezit dan de schade?",
            "off": "Sommige balken wijken af van de course: getekend in de kleur van een fout, naast een gestreepte "
                   "streep waar de course de balk laat eindigen. Wat verwacht elk bedrijf te betalen?",
            "elsewhere": "Goed voor de drie bedrijven, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"expected_harm": "je expected_harm()", "risk_class": "je risk_class()",
                  "liability_cost": "je liability_cost()"},
        "blocks": ("grenzen van de course", "lagere grenzen"),
        "moved": "{n} van de 8 gaan een klasse omhoog",
        "pays": "betaalt {p}% van de verwachte schade: {a} van {b} euro",
        "alt_harm": "je expected_harm geeft: {rows}",
        "alt_class": "je risk_class geeft, met de grenzen van de course: {one}; met lagere grenzen: {two}",
        "alt_cost": "je liability_cost geeft: {rows}",
    },
}


def _num(x: float, lang: str, digits: int = 3) -> str:
    """A number as the lesson writes it: at most `digits` decimals, no trailing zeros, a decimal comma in Dutch."""
    out = f"{x:,.{digits}f}".rstrip("0").rstrip(".") if abs(x) < 1e15 else f"{x:.3g}"
    out = out if out not in ("-0", "") else "0"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def _is_number(v) -> bool:
    return type(v) in (int, float) and math.isfinite(v)


def _same(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


_LX0, _LX1 = 112.0, 290.0   # where the scale of expected harm runs, from 0.001 to 100


def _log_x(v: float) -> float:
    v = min(max(v, 0.0005), 200.0)
    return _LX0 + (math.log10(v) + 3) / 5 * (_LX1 - _LX0)


def harm_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["expected_harm"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(copy.deepcopy(h)) for h in USES.values()])
    if type(got) is not list or not all(_is_number(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [expected_harm(h) for h in USES.values()]
    bad = [not _same(g, c) for g, c in zip(got, want)]
    off = any(bad)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["expected_harm"], 6.3, 700, loss if off else pred, "end")]
    for k, tick in enumerate((0.001, 0.01, 0.1, 1, 10, 100)):
        x = _log_x(tick)
        parts += [_line(x, 22, x, 28 + 15 * len(USES), ink3, 0.4), _t(x, 20, _num(tick, lang), 5.6, 500, ink2, "middle")]
    rows, y = [], 26.0
    for use, g, c, b in zip(USES, got, want, bad):
        y += 15
        name = USE_NAMES[lang][use]
        parts += [_t(8, y + 2, name, 5.9, 600, ink), _t(322, y + 2, _num(g, lang), 5.9, 700, loss if b else pred, "end")]
        if b:
            parts.append(f'<circle cx="{_log_x(c):.1f}" cy="{y:.1f}" r="4.2" style="fill:none;stroke:{ink};'
                         f'stroke-width:1;stroke-dasharray:2 1.5"/>')
        parts.append(f'<circle cx="{_log_x(g):.1f}" cy="{y:.1f}" r="3.4" style="fill:{loss if b else pred}"/>')
        rows.append(f"{name} {_num(g, lang)}")

    def like(make):
        return off and all(_same(g, make(h)) for g, h in zip(got, USES.values()))

    note = (_note(w["added"], _LOSS_UI) if like(lambda h: sum(p + s for p, s in h)) else
            _note(w["severity"], _LOSS_UI) if like(lambda h: sum(s for _, s in h)) else
            _note(w["probability"], _LOSS_UI) if like(lambda h: sum(p for p, _ in h)) else
            _note(w["last"], _LOSS_UI) if like(lambda h: h[-1][0] * h[-1][1] if h else 0) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, expected_harm) else _note(w["right"]))
    alt = words_["alt_harm"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 12, alt, parts) + note, alt=w["title"])


_CX, _CW = (8.0, 87.0, 166.0, 245.0), 77.0   # the four columns of the classes


def class_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["risk_class"]
    fn = _fn(seen)
    scores = [expected_harm(h) for h in USES.values()]
    names_ = [n for n, _ in LIMITS]
    got = _STOPPED if fn is None else _call(
        lambda: [[fn(s, copy.deepcopy(limits)) for s in scores] for limits in (LIMITS, NEW_LIMITS)])
    if type(got) is not list or not all(type(g) is str and g in names_ for row in got for g in row):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [[risk_class(s, limits) for s in scores] for limits in (LIMITS, NEW_LIMITS)]
    off = got != want
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["risk_class"], 6.3, 700, loss if off else pred, "end")]
    top, alts = 14.0, []
    for b, (limits, row, wrow) in enumerate(zip((LIMITS, NEW_LIMITS), got, want)):
        top += 14
        parts.append(_t(8, top, words_["blocks"][b], 6.4, 700, ink))
        top += 11
        for k, (cls, lowest) in enumerate(limits):
            parts += [_t(_CX[k], top, f"{CLASS_NAMES[lang][cls]} ≥ {_num(lowest, lang)}", 5.8, 600, ink2),
                      _line(_CX[k], top + 3, _CX[k] + _CW - 4, top + 3, ink3, 0.6)]
        filled = [0, 0, 0, 0]
        for use, g, c in zip(USES, row, wrow):
            name = USE_NAMES[lang][use]
            k = names_.index(g)
            y = top + 7 + 13 * filled[k]
            filled[k] += 1
            color = pred if g == c else loss
            parts += [_rect(_CX[k], y, _CW - 4, 10, "none", color, rx=3),
                      _t(_CX[k] + 3, y + 7, name, 5.0 if len(name) > 18 else 5.4, 600, color)]
            if g != c:
                j = names_.index(c)
                yj = top + 7 + 13 * filled[j]
                filled[j] += 1
                parts += [_rect(_CX[j], yj, _CW - 4, 10, "none", ink, "2 1.5", rx=3),
                          _t(_CX[j] + 3, yj + 7, name, 5.0 if len(name) > 18 else 5.4, 500, ink2)]
        top += 7 + 13 * max(filled) + 4
        alts.append(", ".join(f"{USE_NAMES[lang][u]} {CLASS_NAMES[lang][g]}" for u, g in zip(USES, row)))
    moved = sum(names_.index(b) > names_.index(a) for a, b in zip(got[0], got[1]))
    top += 8
    parts.append(_t(8, top, words_["moved"].format(n=moved), 6.3, 700, loss if off else pred))

    def like(make):
        return off and got == [[make(s, limits) for s in scores] for limits in (LIMITS, NEW_LIMITS)]

    def flipped(score, limits):
        found = limits[0][0]
        for name, lowest in limits:
            if lowest >= score:
                found = name
        return found

    note = (_note(w["flipped"], _LOSS_UI) if like(flipped) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, risk_class) else _note(w["right"]))
    alt = words_["alt_class"].format(one=alts[0], two=alts[1])
    return yours.figure(w["title"], _note(w["intro"]) + _svg(top + 8, alt, parts) + note, alt=w["title"])


_BX0, _BW = 8.0, 250.0   # where the bars of a company start, and how long the expected harm is drawn


def cost_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["liability_cost"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(*_firm_args(f)) for f in FIRMS])
    if type(got) is not list or not all(_is_number(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [liability_cost(*_firm_args(f)) for f in FIRMS]
    bad = [not _same(g, c) for g, c in zip(got, want)]
    off = any(bad)
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    parts = [_t(322, 10, words_["yours"]["liability_cost"], 6.3, 700, loss if off else pred, "end")]
    rows, y = [], 14.0
    for f, g, c, b in zip(FIRMS, got, want, bad):
        harm = f["probability"] * f["damage"]
        name = FIRM_NAMES[lang][f["name"]]
        y += 16
        share = g / harm
        parts += [_t(8, y, name, 6.4, 700, ink),
                  _t(322, y, words_["pays"].format(p=_num(100 * share, lang, 1), a=_num(g, lang, 2),
                                                   b=_num(harm, lang, 2)), 5.8, 700, loss if b else pred, "end")]
        y += 5
        parts.append(_rect(_BX0, y, _BW, 9, "none", ink3, rx=1))
        width = _BW * min(max(share, 0.0), 1.25)
        parts.append(_rect(_BX0, y, width, 9, loss if b else pred, loss if b else pred, rx=1))
        if b:
            x = _BX0 + _BW * min(max(c / harm, 0.0), 1.25)
            parts.append(_line(x, y - 3, x, y + 12, ink, 1.2, "2 1.5"))
        y += 12
        rows.append(f"{name} {_num(g, lang, 2)}")

    def like(make):
        return off and all(_same(g, make(*_firm_args(f))) for g, f in zip(got, FIRMS))

    note = (_note(w["max"], _LOSS_UI) if like(lambda p, d, s, a: p * s * max(d, a)) else
            _note(w["assets"], _LOSS_UI) if like(lambda p, d, s, a: p * s * a) else
            _note(w["uncapped"], _LOSS_UI) if like(lambda p, d, s, a: p * s * d) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, liability_cost) else _note(w["right"]))
    alt = words_["alt_cost"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 6, alt, parts) + note, alt=w["title"])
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

# exercise 1: expected_harm, probability times severity, added up over the harms of a use
def _eh(fill: str) -> str:
    return ("def expected_harm(harms):\n    total = 0\n    for probability, severity in harms:\n"
            f"        total = total + {fill}\n    return total\n")


_EH_START = _eh("...")
_EH = _eh("probability * severity")
_EH_ADDED = _eh("probability + severity")
_EH_SEVERITY = _eh("severity")
_EH_PROBABILITY = _eh("probability")
_EH_LAST = _EH.replace("total = total + probability * severity", "total = probability * severity")


# exercise 2: risk_class, the last class whose lowest score the score reaches
def _rc(fill: str) -> str:
    return ("def risk_class(score, limits):\n    found = limits[0][0]\n    for name, lowest in limits:\n"
            f"        if {fill}:\n            found = name\n    return found\n")


_RC_START = _rc("...")
_RC = _rc("score >= lowest")
_RC_FLIPPED = _rc("lowest >= score")
_RC_STRICT = _rc("score > lowest")
_RC_NAME = _rc("name >= lowest")


# exercise 3: liability_cost, what a company expects to pay when only liability acts
def _lc(fill: str) -> str:
    return ("def liability_cost(probability, damage, chance_sued, assets):\n"
            f"    paid = {fill}\n    return probability * chance_sued * paid\n")


_LC_START = _lc("...")
_LC = _lc("min(damage, assets)")
_LC_MAX = _lc("max(damage, assets)")
_LC_ASSETS = _lc("assets")
_LC_DAMAGE = _lc("damage")
_LC_BRACKETS = _lc("min[damage, assets]")

# In the visible cases of expected_harm, each use has one harm, so that keeping only the last harm gives the same;
# the hidden cases have the uses with two harms and the case of the hints.
# In the visible cases of risk_class, no score is exactly on a limit, so that > gives the same as >=; the hidden cases
# have scores on each limit.
# In the visible cases of liability_cost, every company owns more than the damage, so that paying the whole damage
# gives the same; the hidden cases have the small start-up and the case of the hints.
_LIMITS_SHOWN = [list(x) for x in LIMITS]
_TWO_CLASSES = [["low", 0], ["high", 10]]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _str_compare(e: BaseException) -> bool:
    """A TypeError from comparing the name of a class, a string, with a number."""
    return isinstance(e, TypeError) and "'str'" in str(e)


def _subscript(e: BaseException) -> bool:
    """A TypeError from `min[...]`: square brackets after a function."""
    return isinstance(e, TypeError) and "not subscriptable" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "expected_harm": FunctionBox(
        name="expected_harm",
        function="expected_harm",
        start=_EH_START,
        solution=_EH,
        visible=[([(0.5, 10)],), ([],), ([(0.25, 8)],)],
        hidden=[(list(h),) for h in USES.values()] + [
            ([(0.5, 2), (0.25, 4)],), ([(1, 7), (1, 3)],), ([(0, 100)],), ([(0.5, 10), (0.5, 10), (0.5, 10)],)],
        first=[_DOTS],
        picture=harm_picture,
        mistakes=[
            Mistake("added", wrong=_EH_ADDED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the probability and "
                       "the severity, so a harm that almost never happens counts in full. How do the two combine?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt de kans en de ernst op, "
                       "zodat een schade die bijna nooit gebeurt helemaal meetelt. Hoe combineer je de twee?"),
            Mistake("severity", wrong=_EH_SEVERITY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts each harm in full, "
                       "whatever its chance. What does the probability add?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt elke schade helemaal mee, "
                       "wat de kans ook is. Wat doet de kans erbij?"),
            Mistake("probability", wrong=_EH_PROBABILITY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts only the chances, "
                       "and a small nuisance weighs as much as the worst harm. What does the severity add?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen de kansen, en een "
                       "klein ongemak weegt even zwaar als de ergste schade. Wat doet de ernst erbij?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what one harm adds: its probability and its severity, combined.",
                      "nl": "Vervang de `...` door wat één schade toevoegt: de kans en de ernst, gecombineerd."},
            "arguments": _args_text("harms", {"en": "one list of harms", "nl": "één lijst van schades"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does each harm add its probability "
                            "times its severity?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Voegt elke schade de kans keer de "
                            "ernst toe?"},
            "almost": {"en": "Right for the cases the check shows first, in which each use has one harm. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Do the harms of one use add up?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke toepassing één "
                             "schade heeft. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Tellen de "
                             "schades van één toepassing op?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which uses lie close together, and which lie "
                              "far apart?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke toepassingen liggen dicht bij "
                              "elkaar, en welke ver uit elkaar?"},
        },
    ),
    "risk_class": FunctionBox(
        name="risk_class",
        function="risk_class",
        start=_RC_START,
        solution=_RC,
        visible=[(0.02, _LIMITS_SHOWN), (3.2, _LIMITS_SHOWN), (30, _LIMITS_SHOWN)],
        hidden=[(expected_harm(h), [list(x) for x in limits]) for limits in (LIMITS, NEW_LIMITS)
                for h in USES.values()] + [
            (1, _LIMITS_SHOWN), (20, _LIMITS_SHOWN), (0.2, _LIMITS_SHOWN), (0, _LIMITS_SHOWN),
            (5, _TWO_CLASSES), (10, _TWO_CLASSES), (-1, _TWO_CLASSES)],
        first=[_DOTS],
        picture=class_picture,
        mistakes=[
            Mistake("flipped", wrong=_RC_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps a class when its "
                       "lowest score is at least the score, so small scores land in high classes. Which of the two "
                       "should be the larger?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt een klasse als de "
                       "laagste score van de klasse minstens de score is, zodat kleine scores in hoge klassen "
                       "belanden. Welke van de twee hoort de grootste te zijn?"),
            Mistake("name", error=_str_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `name` is the name of a class, a "
                       "string, and Python cannot compare it with a number. Which of the two names holds the score "
                       "you were given?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `name` is de naam van een klasse, een "
                       "string, en Python kan een string niet met een getal vergelijken. Welke van de twee namen "
                       "bevat de score die je functie krijgt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the score reaches the lowest score of the class.",
                      "nl": "Vervang de `...` door een voorwaarde: de score haalt de laagste score van de klasse."},
            "arguments": _args_text("score, limits", {"en": "a score and a list of limits",
                                                      "nl": "een score en een lijst van grenzen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function keep each class "
                            "whose lowest score the score reaches?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Houdt je functie elke klasse waarvan "
                            "de score de laagste score haalt?"},
            "almost": {"en": "Right for the cases the check shows first, in which no score is exactly on a limit. "
                             "But `{call}` gives `{got}`, and it should give `{want}`. Does a score of exactly 1 "
                             "reach the lowest score of high?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen score precies op "
                             "een grens ligt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Haalt een score "
                             "van precies 1 de laagste score van high?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which uses change class with the lower "
                              "limits, and did anything about the uses change?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke toepassingen veranderen van klasse "
                              "met de lagere grenzen, en is er iets aan de toepassingen veranderd?"},
        },
    ),
    "liability_cost": FunctionBox(
        name="liability_cost",
        function="liability_cost",
        start=_LC_START,
        solution=_LC,
        visible=[(0.5, 100, 1, 1000), (0.5, 100, 0.5, 1000), (0.25, 400, 0.5, 1000)],
        hidden=[_firm_args(f) for f in FIRMS] + [
            (0.5, 100, 1, 40), (0.5, 100, 1, 0), (1, 100, 1, 100), (0, 100, 1, 50), (0.5, 100, 0, 1000)],
        first=[_DOTS],
        picture=cost_picture,
        mistakes=[
            Mistake("max", wrong=_LC_MAX,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets a company pay more "
                       "than the damage, up to all it owns. What can a court make a company pay, at most?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat een bedrijf meer betalen "
                       "dan de schade, tot alles wat het bedrijf bezit. Wat kan een rechter een bedrijf hoogstens "
                       "laten betalen?"),
            Mistake("assets", wrong=_LC_ASSETS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lets every company pay all "
                       "it owns, whatever the damage. Which of the two limits the payment?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie laat elk bedrijf alles "
                       "betalen wat het bezit, hoe groot de schade ook is. Welke van de twee begrenst de betaling?"),
            Mistake("brackets", error=_subscript,
                    en="With `{call}`, your function stops with a `TypeError`: square brackets after `min` ask for "
                       "an item of `min`, and a function has no items. Which brackets call a function?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: vierkante haken na `min` vragen om een "
                       "element van `min`, en een functie heeft geen elementen. Met welke haakjes roep je een "
                       "functie aan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what the company can pay: the damage, but never more than it "
                            "owns.",
                      "nl": "Vervang de `...` door wat het bedrijf kan betalen: de schade, maar nooit meer dan het "
                            "bedrijf bezit."},
            "arguments": _args_text("probability, damage, chance_sued, assets",
                                    {"en": "four numbers", "nl": "vier getallen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does the company pay the damage, "
                            "or all it owns when that is less?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Betaalt het bedrijf de schade, of "
                            "alles wat het bezit als dat minder is?"},
            "almost": {"en": "Right for the cases the check shows first, in which every company owns more than the "
                             "damage. But `{call}` gives `{got}`, and it should give `{want}`. What can a company "
                             "pay that owns less than the damage?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk bedrijf meer bezit "
                             "dan de schade. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat kan een "
                             "bedrijf betalen dat minder bezit dan de schade?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: for which company does liability alone work, "
                              "and for which does it fall short?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welk bedrijf werkt aansprakelijkheid "
                              "alleen, en bij welk schiet de aansprakelijkheid tekort?"},
        },
    ),
}

# The lesson is done when these are correct. "regime" is the choice question at the end.
REQUIRED = ["expected_harm", "risk_class", "liability_cost", "regime"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("expected_harm", _EH_START, "empty", None),
    ("expected_harm", "", "empty", None),
    ("expected_harm", _EH, "correct", None),
    ("expected_harm", _eh("severity * probability"), "correct", None),
    ("expected_harm", _eh("(probability * severity)"), "correct", None),
    ("expected_harm", _EH_ADDED, "wrong", "added"),
    ("expected_harm", _eh("severity + probability"), "wrong", "added"),
    ("expected_harm", _EH_SEVERITY, "wrong", "severity"),
    ("expected_harm", _EH_PROBABILITY, "wrong", "probability"),
    ("expected_harm", _EH_LAST, "almost", None),
    ("expected_harm", _eh("probability * severity * 2"), "wrong", None),
    ("expected_harm", _eh("probability *"), "error", None),
    ("expected_harm", _EH.replace("def expected_harm(harms):", "def expected_harm(harms, limits):"), "error",
     "arguments"),
    ("expected_harm", _EH.replace("    return total", "    if total == -1:\n        return total"), "wrong",
     "unreached"),
    ("expected_harm", _EH.replace("    return total", "    found = total"), "wrong", "no-return"),
    ("expected_harm", _EH.replace("    return total", "    print(total)"), "wrong", "prints"),
    ("expected_harm", _EH.replace("    return total", "    more = ...\n    return total"), "wrong", "dots-left"),
    ("expected_harm", "x = 1\n", "wrong", "no-function"),
    ("risk_class", _RC_START, "empty", None),
    ("risk_class", "", "empty", None),
    ("risk_class", _RC, "correct", None),
    ("risk_class", _rc("lowest <= score"), "correct", None),
    ("risk_class", _rc("not score < lowest"), "correct", None),
    ("risk_class", _RC_FLIPPED, "wrong", "flipped"),
    ("risk_class", _rc("score <= lowest"), "wrong", "flipped"),
    ("risk_class", _RC_NAME, "error", "name"),
    ("risk_class", _RC_STRICT, "almost", None),
    ("risk_class", _rc("lowest < score"), "almost", None),
    ("risk_class", _rc("score == lowest"), "wrong", None),
    ("risk_class", _rc("score >="), "error", None),
    ("risk_class", _RC.replace("def risk_class(score, limits):", "def risk_class(score):"), "error", "arguments"),
    ("risk_class", _RC.replace("    return found", "    if found == -1:\n        return found"), "wrong",
     "unreached"),
    ("risk_class", _RC.replace("    return found", "    more = found"), "wrong", "no-return"),
    ("risk_class", _RC.replace("    return found", "    print(found)"), "wrong", "prints"),
    ("risk_class", _RC.replace("    return found", "    more = ...\n    return found"), "wrong", "dots-left"),
    ("risk_class", "x = 1\n", "wrong", "no-function"),
    ("liability_cost", _LC_START, "empty", None),
    ("liability_cost", "", "empty", None),
    ("liability_cost", _LC, "correct", None),
    ("liability_cost", _lc("min(assets, damage)"), "correct", None),
    ("liability_cost", _lc("damage if damage < assets else assets"), "correct", None),
    ("liability_cost", _LC_MAX, "wrong", "max"),
    ("liability_cost", _lc("max(assets, damage)"), "wrong", "max"),
    ("liability_cost", _LC_ASSETS, "wrong", "assets"),
    ("liability_cost", _LC_BRACKETS, "error", "brackets"),
    ("liability_cost", _LC_DAMAGE, "almost", None),
    ("liability_cost", _lc("damage * 1"), "almost", None),
    ("liability_cost", _lc("damage - assets"), "wrong", None),
    ("liability_cost", _lc("min(damage, assets"), "error", None),
    ("liability_cost", _LC.replace("def liability_cost(probability, damage, chance_sued, assets):",
                                   "def liability_cost(probability, damage):"), "error", "arguments"),
    ("liability_cost", _LC.replace("    return probability * chance_sued * paid",
                                   "    if paid == -1:\n        return probability * chance_sued * paid"), "wrong",
     "unreached"),
    ("liability_cost", _LC.replace("    return probability * chance_sued * paid",
                                   "    found = probability * chance_sued * paid"), "wrong", "no-return"),
    ("liability_cost", _LC.replace("    return probability * chance_sued * paid",
                                   "    print(probability * chance_sued * paid)"), "wrong", "prints"),
    ("liability_cost", _LC.replace("    return probability * chance_sued * paid",
                                   "    more = ...\n    return probability * chance_sued * paid"), "wrong",
     "dots-left"),
    ("liability_cost", "x = 1\n", "wrong", "no-function"),
]
