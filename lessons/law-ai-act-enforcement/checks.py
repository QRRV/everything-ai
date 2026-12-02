"""Checks of the lesson law-ai-act-enforcement: top_fine gives the cap of a fine under Article 99 of the AI Act for a
large company; max_fine gives the cap for a company of any size, with the rules for SMEs and small mid-caps; enforcer
says whether the AI Office or a national market surveillance authority supervises an AI model or system.

Sources, read on 2 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, after the changes of the Digital Omnibus on AI, at the AI Act Service Desk of the
European Commission (each page: based on the EUR-Lex consolidated version "as at 27 July 2026", CELEX
02024R1689-20260727, with NEW and AMENDED marks).
- Article 99(1), marked AMENDED: Member States lay down the penalties, which may include fines, warnings and
  non-monetary measures, and which "shall be effective, proportionate and dissuasive"; they take into account "the
  interests of SMEs, including start-ups, and SMCs, and their economic viability". Article 99(3): non-compliance with
  the prohibitions of Article 5 is subject to fines of up to EUR 35 000 000 or, if the offender is an undertaking, up
  to 7 % of its total worldwide annual turnover for the preceding financial year, "whichever is higher". Article
  99(4): non-compliance with other obligations, among them those of providers (Article 16), deployers (Article 26),
  notified bodies and Article 50, up to EUR 15 000 000 or 3 %; a new point (da) adds Article 25(2) and (4). Article
  99(5): the supply of "incorrect, incomplete or misleading information" to notified bodies or national competent
  authorities, up to EUR 7 500 000 or 1 %. Article 99(6), not marked: for SMEs, including start-ups, each fine is up to
  the percentages or amount of paragraphs 3, 4 and 5, "whichever thereof is lower". Article 99(6a), marked NEW: "In
  the case of SMCs, each fine referred to in paragraphs 4 and 5 shall be up to the percentages or amount referred
  therein, whichever is lower." Article 99(7) lists what counts when the amount is decided, among them the nature,
  gravity and duration of the infringement, the size, annual turnover and market share of the operator, its degree of
  cooperation, and whether it acted intentionally or negligently.
- Article 101: the Commission may fine providers of general-purpose AI models up to 3 % of their annual total
  worldwide turnover in the preceding financial year or EUR 15 000 000, whichever is higher.
- Article 113, as read for the lesson law-ai-act-origins: Chapter XII, the penalties, applies from 2 August 2025,
  except Article 101, which applies from the general date of 2 August 2026.
- Article 70(1): each Member State establishes or designates "at least one notifying authority and at least one
  market surveillance authority"; by paragraph 2, a market surveillance authority is the single point of contact, and
  the contact details were public by 2 August 2025.
- Article 64(1), in the text of 2024, which the Service Desk shows without the changes: "The Commission shall develop
  Union expertise and capabilities in the field of AI through the AI Office."
- Article 75(1), marked AMENDED: "The AI Office shall be exclusively competent for the supervision and enforcement of
  the obligations under this Regulation" for (a) AI systems based on a general-purpose AI model where the model and the
  system have the same provider, except systems related to products of Annex I, systems of point 2 of Annex III,
  systems of law enforcement, border management and financial institutions as far as Article 74(6) covers them, and
  systems of point 8 of Annex III for the administration of justice; and (b) AI systems "that constitute or that are
  integrated into a very large online platform" or a very large online search engine under the Digital Services Act.
  This covers providers, and deployers only when they are the provider or belong to the same undertaking.
- Article 75a(1) and (2), marked NEW: the AI Office has "all the powers of a market surveillance authority", and it
  may open an investigation on its own initiative or after a complaint under Article 85.
- Article 85: "any natural or legal person having grounds to consider that there has been an infringement" may
  submit complaints to the relevant market surveillance authority, "without prejudice to other administrative or
  judicial remedies"; complaints are taken into account for market surveillance.
- Article 86(1): an affected person subject to a decision taken by the deployer on the basis of the output of a
  high-risk AI system of Annex III, except the "systems listed under point 2 thereof", which produces "legal effects or
  similarly significantly affects that person" in a way that the person considers to have "an adverse impact on their
  health, safety or fundamental rights", has the right to obtain from the deployer "clear and meaningful explanations
  of the role of the AI system in the decision-making procedure" and the main elements of the decision taken. By
  paragraph 3, the article applies only to the extent that the right is not otherwise provided for under Union law.
- SMEs: Eurostat, "EU small and medium-sized enterprises: an overview" (27 June 2022): enterprises with "fewer than
  250 persons employed", with a turnover under EUR 50 million and/or a balance sheet total under EUR 43 million, after
  Commission Recommendation 2003/361/EC. Small mid-caps: Commission Recommendation (EU) 2025/1099 of 21 May 2025, read
  in the Official Journal: enterprises that are not SMEs, employ fewer than 750 persons, and have an annual turnover not
  above EUR 150 million or an annual balance sheet total not above EUR 129 million.
The companies and the AI models and systems are made up by the course, and so are their keys, the course's
simplification: a company has a "turnover" in millions of euros, the total worldwide annual turnover of the previous
financial year, and a "size", "sme", "smc" for a small mid-cap or "large"; the caps in RULES are in millions of euros.
An item has "what", "model" for a general-purpose AI model or "system"; "platform", True for a system that is or is part
of a very large online platform or search engine; "own_model", True for a system built on a general-purpose AI model of
the same provider; and "area", the field of an exception of Article 75(1)(a), or "" for none: "product" for a product
of Annex I, "infrastructure" for point 2 of Annex III, "police", "border" and "finance" for law enforcement, border
management and financial institutions, and "justice" for point 8 of Annex III.
Everything that comes from the learner's code and goes into a picture is shown as fixed labels or numbers, or passed
through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-ai-act-enforcement"
LANGS = ("en", "nl")

# The caps of Article 99(3), (4) and (5): an amount in millions of euros, and a percentage of the turnover.
RULES = {
    "ban": {"amount": 35, "percent": 7},
    "duty": {"amount": 15, "percent": 3},
    "info": {"amount": 7.5, "percent": 1},
}
KINDS = list(RULES)
SIZES = ["sme", "smc", "large"]
TURNOVERS = [1, 10, 100, 1000, 10000, 100000]   # the turnovers in the picture of top_fine, in millions of euros


def _firm(name: str, turnover: float, size: str) -> dict:
    return {"name": name, "turnover": turnover, "size": size}


# eight companies, made up by the course; the turnover is in millions of euros
FIRMS = [
    _firm("chatbot start-up", 2, "sme"),
    _firm("hiring app maker", 40, "sme"),
    _firm("school software maker", 15, "sme"),
    _firm("camera maker", 120, "smc"),
    _firm("credit scorer", 90, "smc"),
    _firm("insurer", 800, "large"),
    _firm("online shop", 2000, "large"),
    _firm("phone maker", 50000, "large"),
]

EXCEPTED = ["product", "infrastructure", "police", "border", "finance", "justice"]


def _item(name: str, what: str, platform: bool = False, own_model: bool = False, area: str = "") -> dict:
    return {"name": name, "what": what, "platform": platform, "own_model": own_model, "area": area}


# fourteen AI models and systems, made up by the course
ITEMS = [
    _item("general-purpose model", "model"),
    _item("assistant of a model maker", "system", own_model=True),
    _item("hiring screener", "system"),
    _item("social media feed", "system", platform=True),
    _item("search answer box", "system", platform=True, own_model=True),
    _item("police photo search", "system", own_model=True, area="police"),
    _item("credit check of a bank", "system", own_model=True, area="finance"),
    _item("talking toy", "system", own_model=True, area="product"),
    _item("power grid planner", "system", own_model=True, area="infrastructure"),
    _item("court summary tool", "system", own_model=True, area="justice"),
    _item("border document check", "system", own_model=True, area="border"),
    _item("exam grader", "system"),
    _item("translation app", "system", own_model=True),
    _item("shop chatbot", "system"),
]


def top_fine(kind, turnover):
    amount = RULES[kind]["amount"]
    percent = RULES[kind]["percent"]
    return max(amount, turnover * percent / 100)


def low_fine(kind, turnover):
    amount = RULES[kind]["amount"]
    percent = RULES[kind]["percent"]
    return min(amount, turnover * percent / 100)


def max_fine(kind, firm):
    turnover = firm["turnover"]
    if firm["size"] == "sme" or firm["size"] == "smc" and kind != "ban":
        return low_fine(kind, turnover)
    return top_fine(kind, turnover)


def enforcer(item):
    excepted = ["product", "infrastructure", "police", "border", "finance", "justice"]
    if item["what"] == "model" or item["platform"]:
        return "office"
    if item["own_model"] and item["area"] not in excepted:
        return "office"
    return "national"


def numbers() -> dict:
    """The numbers the lesson's text names, worked out from the rules and the data."""
    fines = {(k, f["name"]): max_fine(k, f) for k in KINDS for f in FIRMS}
    return {
        "turns": {k: RULES[k]["amount"] * 100 / RULES[k]["percent"] for k in KINDS},
        "lower": sum(max_fine(k, f) < top_fine(k, f["turnover"]) for k in KINDS for f in FIRMS),
        "cells": len(fines),
        "startup_ban": fines[("ban", "chatbot start-up")],
        "shop_ban": fines[("ban", "online shop")],
        "office": sum(enforcer(i) == "office" for i in ITEMS),
        "national": sum(enforcer(i) == "national" for i in ITEMS),
        "big": top_fine("ban", 100000),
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
        "title": "Who enforces the AI Act",
        "caption": "who checks, who fines, and what a person can do",
        "bands": [("Market surveillance authorities · each country", [
                      "check most AI systems on the market",
                      "ask for documents, impose fines,",
                      "order a system off the market",
                      "receive complaints, Article 85"]),
                  ("AI Office · European Commission", [
                      "general-purpose AI models, fined by the Commission",
                      "systems on a model of the same provider,",
                      "apart from the exceptions",
                      "systems in very large platforms or search engines"]),
                  ("Notified bodies", ["check some high-risk systems before the market"]),
                  ("A person who meets an AI system", [
                      "complain to a market surveillance authority",
                      "ask the deployer for an explanation, Article 86"])],
        "alt": "Who enforces the AI Act. Market surveillance authorities, in each country: they check most AI systems "
               "on the market, ask for documents, impose fines, order a system off the market, and receive complaints "
               "under Article 85. The AI Office of the European Commission: general-purpose AI models, which the "
               "Commission fines; systems on a model of the same provider, apart from the exceptions; systems in very "
               "large platforms or search engines. Notified bodies check some high-risk systems before the market. A "
               "person who meets an AI system can complain to a market surveillance authority, and ask the deployer for "
               "an explanation under Article 86.",
    },
    "nl": {
        "title": "Wie de AI Act handhaaft",
        "caption": "wie controleert, wie beboet, en wat iemand zelf kan doen",
        "bands": [("Markttoezichthouders · in elk land", [
                      "controleren de meeste AI-systemen op de markt",
                      "vragen documenten op, leggen boetes op,",
                      "laten een systeem van de markt halen",
                      "ontvangen klachten, artikel 85"]),
                  ("AI-bureau · Europese Commissie", [
                      "AI-modellen voor algemene doeleinden,",
                      "met boetes van de Commissie",
                      "systemen op een model van dezelfde aanbieder,",
                      "behalve de uitzonderingen",
                      "systemen in zeer grote platforms of zoekmachines"]),
                  ("Aangemelde instanties", ["controleren sommige systemen met een hoog risico",
                                             "voordat de systemen op de markt komen"]),
                  ("Iemand die een AI-systeem tegenkomt", [
                      "een klacht indienen bij een markttoezichthouder",
                      "uitleg vragen aan de gebruiksverantwoordelijke,",
                      "artikel 86"])],
        "alt": "Wie de AI Act handhaaft. Markttoezichthouders, in elk land: controleren de meeste AI-systemen op de "
               "markt, vragen documenten op, leggen boetes op, laten een systeem van de markt halen en ontvangen "
               "klachten volgens artikel 85. Het AI-bureau van de Europese Commissie: AI-modellen voor algemene "
               "doeleinden, met boetes van de Commissie; systemen op een model van dezelfde aanbieder, behalve de "
               "uitzonderingen; systemen in zeer grote platforms of zoekmachines. Aangemelde instanties controleren "
               "sommige systemen met een hoog risico voordat de systemen op de markt komen. Iemand die een AI-systeem "
               "tegenkomt kan een klacht indienen bij een markttoezichthouder en de gebruiksverantwoordelijke om "
               "uitleg vragen volgens artikel 86.",
    },
}

_BTOP, _BGAP = 42.0, 8.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 10.0


def idea_picture(lang: str) -> str:
    """Who enforces the AI Act: the national authorities, the AI Office, notified bodies, and a person. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    top = _BTOP
    for k, (head, lines) in enumerate(w["bands"]):
        h = _band_height(lines)
        parts += [_rect(8, top, 314, h, "var(--ea-inset)" if k == 3 else "var(--ea-page)", ink if k == 3 else ink3,
                        rx=4),
                  _t(16, top + 15, head, 10, 700, ink)]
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


# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "top_fine": {
            "title": "Your top_fine() from 1 million to 100 billion",
            "intro": "For the three kinds of breach and six turnovers of a large company: the cap of your `top_fine`, "
                     "as a dot, on the lines of the course. Both axes grow ten times with each step.",
            "none": "Your `top_fine` does not give a number for each turnover yet, so there is nothing to draw.",
            "right": "Right: each line stays at the fixed amount, and rises with the turnover once the percentage is "
                     "higher, above 500 million euros for a ban and another duty, and above 750 million for wrong "
                     "information. Why would a fixed amount alone hardly worry a company with a turnover of 100 "
                     "billion euros?",
            "share_only": "Your `top_fine` gives only the percentage, so a company with a small turnover faces a cap "
                          "of a few thousand euros, even for a ban. What does \"whichever is higher\" add?",
            "no_hundred": "Your caps are a hundred times too high where the percentage decides: 7 percent of a "
                          "turnover is the turnover times 7, divided by 100. Where does the division go?",
            "lower": "Your `top_fine` gives the lower of the two, the rule for SMEs. Which of the two does Article "
                     "99 ask for a large company?",
            "off": "Some of your caps differ from the course's: drawn in the color of a mistake, with a dashed ring "
                   "where the course says otherwise. Which of the two numbers does Article 99 take?",
            "elsewhere": "Right for the eighteen dots, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "max_fine": {
            "title": "Your max_fine() for eight companies",
            "intro": "For each company of `C.FIRMS` and each kind of breach: the cap of your `max_fine`, in millions "
                     "of euros.",
            "none": "Your `max_fine` does not give a number for each company yet, so there is nothing to draw.",
            "right": "Right: the three SMEs always get the lower of the two, and the two small mid-caps do so apart "
                     "from the bans. The chatbot start-up risks at most 140,000 euros for a ban, and the online shop "
                     "140 million. Is a cap of 35 million euros for the camera maker in proportion, next to 2.8 "
                     "million for the hiring app maker?",
            "sme_only": "Your `max_fine` gives the small mid-caps the higher of the two everywhere, like a large "
                        "company. What does the new paragraph 6a add?",
            "smc_all": "Your `max_fine` also gives the small mid-caps the lower of the two for a ban. Which paragraphs "
                       "does paragraph 6a name?",
            "off": "Some of your caps differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which companies get the lower of the two, and for which "
                   "breaches?",
            "elsewhere": "Right for the eight companies, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "enforcer": {
            "title": "Your enforcer() on fourteen models and systems",
            "intro": "For each model or system of `C.ITEMS`, what it is, and who supervises it by your `enforcer`. "
                     "Own model: built on a general-purpose AI model of the same provider.",
            "none": "Your `enforcer` does not give `\"office\"` or `\"national\"` for each one yet, so there is nothing "
                    "to draw.",
            "right": "Right: the AI Office supervises five of the fourteen, the general-purpose model, the two systems "
                     "on a model of the same provider without an exception, and the two very large platforms. The "
                     "other nine are for a market surveillance authority of a country. Why would the EU leave the "
                     "police photo search to the countries?",
            "own_only": "Your `enforcer` sends every system on a model of the same provider to the AI Office, even the "
                        "police photo search and the talking toy. Which fields does Article 75 leave to the "
                        "countries?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which two things must both hold?",
            "elsewhere": "Right for the fourteen models and systems, but not on the other cases of the check. What "
                         "does the check say?",
        },
        "yours": {"top_fine": "your top_fine()", "max_fine": "your max_fine()", "enforcer": "your enforcer()"},
        "kinds": {"ban": "ban", "duty": "other duty", "info": "wrong info"},
        "x_title": "turnover, millions of euros",
        "y_title": "cap, millions of euros",
        "count_top": "a turnover of 100 billion: up to {v} million for a ban",
        "sizes": {"sme": "SME", "smc": "small mid-cap", "large": "large"},
        "turnover": "turnover {v} million",
        "millions": "in millions of euros",
        "count_max": "{n} of 24 caps use the lower of the two",
        "whats": {"model": "a model, not a system", "system": "AI system"},
        "platform": "very large platform",
        "own": "own model",
        "areas": {"product": "Annex I product", "infrastructure": "critical infrastructure",
                  "police": "law enforcement", "border": "border management", "finance": "financial institution",
                  "justice": "courts"},
        "who": {"office": "AI Office", "national": "national"},
        "count_enforcer": "{a} AI Office · {b} national",
        "alt_top_fine": "The caps of your top_fine, in millions of euros: {rows}.",
        "alt_max_fine": "The caps of your max_fine, in millions of euros: {rows}.",
        "alt_enforcer": "Who supervises each model or system by your enforcer: {rows}.",
    },
    "nl": {
        "top_fine": {
            "title": "Jouw top_fine() van 1 miljoen tot 100 miljard",
            "intro": "Voor de drie soorten overtredingen en zes omzetten van een groot bedrijf: het maximum van je "
                     "`top_fine`, als punt, op de lijnen van de course. Beide assen worden bij elke stap tien keer zo "
                     "groot.",
            "none": "Je `top_fine` geeft nog niet bij elke omzet een getal, dus er is niets te tekenen.",
            "right": "Goed: elke lijn blijft op het vaste bedrag, en stijgt met de omzet zodra het percentage hoger "
                     "is, boven 500 miljoen euro bij een verbod en een andere plicht, en boven 750 miljoen bij foute "
                     "informatie. Waarom maakt een vast bedrag alleen weinig indruk op een bedrijf met een omzet van "
                     "100 miljard euro?",
            "share_only": "Je `top_fine` geeft alleen het percentage: een bedrijf met een kleine omzet riskeert dan "
                          "een maximum van een paar duizend euro, zelfs bij een verbod. Wat voegt \"het hoogste van "
                          "de twee\" toe?",
            "no_hundred": "Je maxima zijn honderd keer te hoog waar het percentage de doorslag geeft: 7 procent van "
                          "een omzet is de omzet keer 7, gedeeld door 100. Waar hoort de deling?",
            "lower": "Je `top_fine` geeft het laagste van de twee, de regel voor het mkb. Welk van de twee vraagt "
                     "artikel 99 bij een groot bedrijf?",
            "off": "Sommige maxima wijken af van de course: getekend in de kleur van een fout, met een gestreepte "
                   "ring waar de course iets anders zegt. Welk van de twee getallen neemt artikel 99?",
            "elsewhere": "Goed voor de achttien punten, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "max_fine": {
            "title": "Jouw max_fine() voor acht bedrijven",
            "intro": "Voor elk bedrijf uit `C.FIRMS` en elke soort overtreding: het maximum van je `max_fine`, in "
                     "miljoenen euro.",
            "none": "Je `max_fine` geeft nog niet bij elk bedrijf een getal, dus er is niets te tekenen.",
            "right": "Goed: de drie mkb-bedrijven krijgen altijd het laagste van de twee, en de twee kleine midcaps "
                     "ook, behalve bij een verbod. De chatbotstart-up riskeert hoogstens 140.000 euro bij een verbod, "
                     "en de webwinkel 140 miljoen. Staat een maximum van 35 miljoen euro voor de cameramaker in "
                     "verhouding tot 2,8 miljoen voor de maker van de sollicitatie-app?",
            "sme_only": "Je `max_fine` geeft de kleine midcaps overal het hoogste van de twee, zoals een groot bedrijf. "
                        "Wat voegt het nieuwe lid 6 bis toe?",
            "smc_all": "Je `max_fine` geeft de kleine midcaps ook bij een verbod het laagste van de twee. Welke leden "
                       "noemt lid 6 bis?",
            "off": "Sommige maxima wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke bedrijven krijgen het laagste van de "
                   "twee, en bij welke overtredingen?",
            "elsewhere": "Goed voor de acht bedrijven, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "enforcer": {
            "title": "Jouw enforcer() bij veertien modellen en systemen",
            "intro": "Voor elk model of systeem uit `C.ITEMS`: wat het is, en wie er toezicht op houdt volgens je "
                     "`enforcer`. Eigen model: gebouwd op een AI-model voor algemene doeleinden van dezelfde "
                     "aanbieder.",
            "none": "Je `enforcer` geeft nog niet bij elk model of systeem `\"office\"` of `\"national\"`, dus er is "
                    "niets te tekenen.",
            "right": "Goed: het AI-bureau houdt toezicht op vijf van de veertien, het model voor algemene doeleinden, "
                     "de twee systemen op een model van dezelfde aanbieder zonder uitzondering, en de twee zeer grote "
                     "platforms. De andere negen zijn voor een markttoezichthouder van een land. Waarom zou de EU de "
                     "fotozoeker van de politie aan de landen laten?",
            "own_only": "Je `enforcer` stuurt elk systeem op een model van dezelfde aanbieder naar het AI-bureau, ook "
                        "de fotozoeker van de politie en het pratende speelgoed. Welke terreinen laat artikel 75 aan de "
                        "landen?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke twee dingen moeten allebei "
                   "kloppen?",
            "elsewhere": "Goed voor de veertien modellen en systemen, maar niet bij de andere gevallen van de check. "
                         "Wat zegt de check?",
        },
        "yours": {"top_fine": "jouw top_fine()", "max_fine": "jouw max_fine()", "enforcer": "jouw enforcer()"},
        "kinds": {"ban": "verbod", "duty": "andere plicht", "info": "foute info"},
        "x_title": "omzet, miljoenen euro",
        "y_title": "maximum, miljoenen euro",
        "count_top": "een omzet van 100 miljard: tot {v} miljoen bij een verbod",
        "sizes": {"sme": "mkb", "smc": "kleine midcap", "large": "groot"},
        "turnover": "omzet {v} miljoen",
        "millions": "in miljoenen euro",
        "count_max": "{n} van de 24 maxima nemen het laagste van de twee",
        "whats": {"model": "een model, geen systeem", "system": "AI-systeem"},
        "platform": "zeer groot platform",
        "own": "eigen model",
        "areas": {"product": "product uit bijlage I", "infrastructure": "kritieke infrastructuur",
                  "police": "rechtshandhaving", "border": "grenstoezicht", "finance": "financiële instelling",
                  "justice": "rechtspraak"},
        "who": {"office": "AI-bureau", "national": "nationaal"},
        "count_enforcer": "{a} AI-bureau · {b} nationaal",
        "alt_top_fine": "De maxima van je top_fine, in miljoenen euro: {rows}.",
        "alt_max_fine": "De maxima van je max_fine, in miljoenen euro: {rows}.",
        "alt_enforcer": "Wie toezicht houdt op elk model of systeem volgens je enforcer: {rows}.",
    },
}

# the names of the companies and the items in the pictures, in each language
FIRM_NAMES = {
    "en": {f["name"]: f["name"] for f in FIRMS},
    "nl": dict(zip([f["name"] for f in FIRMS],
                   ["chatbotstart-up", "maker van een sollicitatie-app", "maker van schoolsoftware", "cameramaker",
                    "kredietbeoordelaar", "verzekeraar", "webwinkel", "telefoonmaker"])),
}
ITEM_NAMES = {
    "en": {i["name"]: i["name"] for i in ITEMS},
    "nl": dict(zip([i["name"] for i in ITEMS],
                   ["model voor algemene doeleinden", "assistent van een modelmaker", "sollicitatiefilter",
                    "socialemediafeed", "antwoordvak van een zoekmachine", "fotozoeker van de politie",
                    "kredietcheck van een bank", "pratend speelgoed", "planner voor het stroomnet",
                    "samenvatter voor rechtbanken", "documentcontrole aan de grens", "examenbeoordelaar", "vertaalapp",
                    "winkelchatbot"])),
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


def _number(v) -> bool:
    return type(v) in (int, float) and math.isfinite(v)


def _money(v, lang: str) -> str:
    """A number of millions as the lesson's language writes it: 3,500 and 0.14 in English, 3.500 and 0,14 in Dutch."""
    if not _number(v):
        return repr(v)[:8]
    text_ = f"{v:,.2f}".rstrip("0").rstrip(".") if abs(v) < 1e12 else f"{v:.1e}"
    return text_.translate(str.maketrans(",.", ".,")) if lang == "nl" else text_


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*copy.deepcopy(c)) for c in cases]
    return type(found_) is not list or not check.same_value(found_, want)


def _like(got, args: list, make) -> bool:
    """True when got is what make gives on each of args."""
    return check.same_value(got, [make(*copy.deepcopy(a)) for a in args])


def _row_mark(x: float, y: float, w: float, h: float, right_: bool, text_: str, size: float = 9.5,
              pad: float = 2.5) -> list:
    """The learner's answer in a small box: blue when it is the course's, in the color of a mistake with a dashed
    box around it when it is not."""
    pred, loss, ink = _COLORS[:3]
    out = [_rect(x, y, w, h, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)", pred if right_ else loss,
                 rx=2)]
    if not right_:
        out.append(_rect(x - pad, y - pad, w + 2 * pad, h + 2 * pad, "none", ink, "2 1.5", rx=3))
    out.append(_t(x + w / 2, y + h / 2 + size * 0.36, text_, size, 700, pred if right_ else loss, "middle"))
    return out


_TX0, _TX1, _TY0, _TY1 = 46.0, 254.0, 30.0, 226.0   # top_fine(): the plot area
_TLO, _THI = -2.0, 4.0   # the plot shows caps from 0.01 to 10,000 million euros, as powers of ten


def _tx(turnover: float) -> float:
    return _TX0 + 9 + (_TX1 - _TX0 - 9) * math.log10(turnover) / 5


def _ty(v: float) -> float:
    power = math.log10(v) if _number(v) and v > 0 else _TLO
    return _TY1 - (_TY1 - _TY0) * (min(max(power, _TLO), _THI) - _TLO) / (_THI - _TLO)


def top_fine_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["top_fine"]
    fn = _fn(seen)
    args = [(k, t) for k in KINDS for t in TURNOVERS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*a) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(_number(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [top_fine(*a) for a in args]
    ok = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(ok)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["top_fine"], 10.5, 700, loss if off else pred, "end"),
             _line(_TX0, _TY1, _TX1, _TY1, ink3), _line(_TX0, _TY0, _TX0, _TY1, ink3)]
    for p in range(int(_TLO), int(_THI) + 1):
        y = _ty(10.0 ** p)
        parts += [_line(_TX0 - 3, y, _TX0, y, ink3), _t(_TX0 - 5, y + 3, _money(10.0 ** p, lang), 8.5, 500, ink2,
                                                       "end")]
    for t in TURNOVERS:
        parts += [_line(_tx(t), _TY1, _tx(t), _TY1 + 3, ink3), _t(_tx(t), _TY1 + 13, _money(t, lang), 8.5, 500, ink2,
                                                                 "middle")]
    parts += [_t((_TX0 + _TX1) / 2, _TY1 + 26, words_["x_title"], 9, 600, ink2, "middle"),
              _t(8, 22, words_["y_title"], 9, 600, ink2)]
    for k in KINDS:
        turn = RULES[k]["amount"] * 100 / RULES[k]["percent"]
        a, b, c = (_tx(1), _ty(top_fine(k, 1))), (_tx(turn), _ty(top_fine(k, turn))), (_tx(1e5), _ty(top_fine(k, 1e5)))
        parts += [_line(*a, *b, ink3, 1.6), _line(*b, *c, ink3, 1.6),
                  _t(_TX1 + 6, c[1] + 3, words_["kinds"][k], 9, 600, ink2)]
    for (k, t), g, right_ in zip(args, got, ok):
        x, y = _tx(t), _ty(g)
        if not right_:
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" style="fill:none;stroke:{ink};stroke-width:1.1;'
                         f'stroke-dasharray:2 1.5"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" style="fill:{pred if right_ else loss}"/>')
    y = _TY1 + 44
    parts.append(_t(320, y, words_["count_top"].format(v=_money(got[TURNOVERS.index(100000)], lang)), 10, 700,
                    loss if off else pred, "end"))

    def share_only(kind, turnover):
        return turnover * RULES[kind]["percent"] / 100

    def no_hundred(kind, turnover):
        return max(RULES[kind]["amount"], turnover * RULES[kind]["percent"])

    note = (_note(w["share_only"], _LOSS_UI) if off and _like(got, args, share_only) else
            _note(w["no_hundred"], _LOSS_UI) if off and _like(got, args, no_hundred) else
            _note(w["lower"], _LOSS_UI) if off and _like(got, args, low_fine) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, top_fine) else _note(w["right"]))
    alt = words_["alt_top_fine"].format(rows=", ".join(
        f"{words_['kinds'][k]}, {words_['turnover'].format(v=_money(t, lang))}: {_money(g, lang)}"
        for (k, t), g in zip(args, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_MY0, _MROW, _MC, _MW = 40.0, 28.0, (192.0, 246.0, 299.0), 46.0   # max_fine(): rows, three columns, chip


def max_fine_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["max_fine"]
    fn = _fn(seen)
    args = [(k, copy.deepcopy(f)) for f in FIRMS for k in KINDS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(_number(g) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [max_fine(*a) for a in args]
    ok = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(ok)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["max_fine"], 10.5, 700, loss if off else pred, "end"),
             _t(8, 30, words_["millions"], 9, 500, ink2),
             *[_t(_MC[c], 30, words_["kinds"][k], 9, 600, ink2, "middle") for c, k in enumerate(KINDS)]]
    for r, firm in enumerate(FIRMS):
        y = _MY0 + _MROW * r
        parts += [_t(8, y + 10, FIRM_NAMES[lang][firm["name"]], 10, 600, ink),
                  _t(8, y + 21, f'{words_["sizes"][firm["size"]]} · '
                                f'{words_["turnover"].format(v=_money(firm["turnover"], lang))}', 9, 500, ink2)]
        for c in range(3):
            k = 3 * r + c
            parts += _row_mark(_MC[c] - _MW / 2, y + 5, _MW, 14, ok[k], _money(got[k], lang), 9)
    y = _MY0 + _MROW * len(FIRMS) + 8
    lower = sum(_number(g) and g < top_fine(a[0], a[1]["turnover"]) - 1e-9 for g, a in zip(got, args))
    parts.append(_t(320, y, words_["count_max"].format(n=lower), 10, 700, loss if off else pred, "end"))

    def sme_only(kind, firm):
        return (low_fine if firm["size"] == "sme" else top_fine)(kind, firm["turnover"])

    def smc_all(kind, firm):
        return (low_fine if firm["size"] in ["sme", "smc"] else top_fine)(kind, firm["turnover"])

    note = (_note(w["sme_only"], _LOSS_UI) if off and _like(got, args, sme_only) else
            _note(w["smc_all"], _LOSS_UI) if off and _like(got, args, smc_all) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, max_fine) else _note(w["right"]))
    alt = words_["alt_max_fine"].format(rows=", ".join(
        f"{FIRM_NAMES[lang][a[1]['name']]}, {words_['kinds'][a[0]]}: {_money(g, lang)}" for a, g in zip(args, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


def _what(item, words_: dict) -> str:
    """The second line of an item in the picture of enforcer: what it is, and what the rules look at."""
    parts = [] if item["what"] == "system" and (item["platform"] or item["own_model"]) else [words_["whats"][item["what"]]]
    if item["platform"]:
        parts.append(words_["platform"])
    if item["own_model"]:
        parts.append(words_["own"])
    if item["area"]:
        parts.append(words_["areas"][item["area"]])
    return " · ".join(parts)


def _shown_who(value, words_: dict) -> str:
    """The learner's answer as a short word: the word of the lesson's language, or the start of what Python writes."""
    if isinstance(value, str) and value in words_["who"]:
        return words_["who"][value]
    return repr(value)[:12]


_NY0, _NROW, _NX, _NW = 24.0, 26.0, 256.0, 66.0   # enforcer(): first row, row height, chip left and width


def enforcer_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["enforcer"]
    fn = _fn(seen)
    args = [(copy.deepcopy(i),) for i in ITEMS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(isinstance(g, str) for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [enforcer(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["enforcer"], 10.5, 700, loss if off else pred, "end")]
    for i, item in enumerate(ITEMS):
        y = _NY0 + _NROW * i
        parts += [_t(8, y + 10, ITEM_NAMES[lang][item["name"]], 10, 600, ink),
                  _t(8, y + 21, _what(item, words_), 9, 500, ink2)]
        parts += _row_mark(_NX, y + 5, _NW, 14, got[i] == want[i], _shown_who(got[i], words_), 9)
    y = _NY0 + _NROW * len(ITEMS) + 10
    parts.append(_t(320, y, words_["count_enforcer"].format(a=got.count("office"), b=got.count("national")), 10, 700,
                    loss if off else pred, "end"))

    def own_only(item):
        return "office" if item["what"] == "model" or item["platform"] or item["own_model"] else "national"

    note = (_note(w["own_only"], _LOSS_UI) if off and _like(got, args, own_only) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, enforcer) else _note(w["right"]))
    alt = words_["alt_enforcer"].format(rows=", ".join(
        f"{ITEM_NAMES[lang][i['name']]}: {_shown_who(g, words_)}" for i, g in zip(ITEMS, got)))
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

class Shown(dict):
    """A dictionary of the lesson's, written in the check's messages by its name, such as C.FIRMS[0]."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


def _firm_shown(i: int) -> Shown:
    return Shown(FIRMS[i], f"C.FIRMS[{i}]")


def _item_shown(i: int) -> Shown:
    return Shown(ITEMS[i], f"C.ITEMS[{i}]")


# exercise 1: top_fine, the cap of Article 99 for a large company
def _tf(fill: str) -> str:
    return ('def top_fine(kind, turnover):\n    amount = RULES[kind]["amount"]\n'
            f'    percent = RULES[kind]["percent"]\n    return {fill}\n')


_TF_START = _tf("...")
_TF = _tf("max(amount, turnover * percent / 100)")
_TF_SHARE = _tf("turnover * percent / 100")
_TF_NO_HUNDRED = _tf("max(amount, turnover * percent)")
_TF_LOWER = _tf("min(amount, turnover * percent / 100)")
_TF_SUM = _tf("amount + turnover * percent / 100")


# exercise 2: max_fine, the cap for a company of any size
def _mf(fill: str) -> str:
    return ('def max_fine(kind, firm):\n    turnover = firm["turnover"]\n'
            f'    if {fill}:\n        return low_fine(kind, turnover)\n    return top_fine(kind, turnover)\n')


_MF_START = _mf("...")
_MF = _mf('firm["size"] == "sme" or firm["size"] == "smc" and kind != "ban"')
_MF_SME = _mf('firm["size"] == "sme"')
_MF_SMC_ALL = _mf('firm["size"] in ["sme", "smc"]')
_MF_BRACKETS = _mf('(firm["size"] == "sme" or firm["size"] == "smc") and kind != "ban"')
_MF_NO_SME = _mf('firm["size"] == "smc" and kind != "ban"')
_MF_FLIPPED = _mf('firm["size"] == "large"')
_MF_KIND = _mf('kind != "ban"')
_MF_BARE = _mf('firm[size] == "sme" or firm["size"] == "smc" and kind != "ban"')
_MF_KEY = _mf('firm["type"] == "sme" or firm["type"] == "smc" and kind != "ban"')


# exercise 3: enforcer, who supervises an AI model or system
def _en(fill: str) -> str:
    return ('def enforcer(item):\n'
            '    excepted = ["product", "infrastructure", "police", "border", "finance", "justice"]\n'
            '    if item["what"] == "model" or item["platform"]:\n        return "office"\n'
            f'    if {fill}:\n        return "office"\n    return "national"\n')


_EN_START = _en("...")
_EN = _en('item["own_model"] and item["area"] not in excepted')
_EN_OWN = _en('item["own_model"]')
_EN_OR = _en('item["own_model"] or item["area"] not in excepted')
_EN_IN = _en('item["own_model"] and item["area"] in excepted')
_EN_NO_OWN = _en('item["area"] not in excepted')
_EN_BARE = _en('item[own_model] and item["area"] not in excepted')
_EN_KEY = _en('item["model"] and item["area"] not in excepted')

# In the visible cases of top_fine, the percentage is always above the amount, so that a function that leaves out the
# amount gives the same; the hidden cases have turnovers from 1 million euros up. In the visible cases of max_fine, no
# company is a small mid-cap, so that leaving out paragraph 6a, or its limit to paragraphs 4 and 5, gives the same; the
# hidden cases have the camera maker and the credit scorer. In the visible cases of enforcer, no system is in a field of
# an exception, so that leaving out the exceptions gives the same; the hidden cases have all fourteen items.

_FIRM_KEYS = ["name", "turnover", "size"]
_ITEM_KEYS = ["name", "what", "platform", "own_model", "area"]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _bare(keys: list):
    """A NameError from a key without quotes, such as `firm[size]`."""
    return lambda e: isinstance(e, NameError) and any(f"'{k}'" in str(e) for k in keys)


def _missing_key(e: BaseException) -> bool:
    return isinstance(e, KeyError)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _quotes(keys: list) -> Mistake:
    return Mistake("quotes", error=_bare(keys),
                   en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a key as "
                      "a name, and that name does not exist. How do you write a key as a piece of text?",
                   nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een key "
                      "als een naam, en deze naam bestaat niet. Hoe schrijf je een key als een stuk tekst?")


def _key(keys: dict, en: str, nl: str) -> Mistake:
    return Mistake("key", error=_missing_key,
                   en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. "
                      + keys["en"] + " " + en,
                   nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. "
                      + keys["nl"] + " " + nl)


_FIRM_KEYS_TEXT = {"en": "The keys of a company are `\"name\"`, `\"turnover\"` and `\"size\"`.",
                   "nl": "De keys van een bedrijf zijn `\"name\"`, `\"turnover\"` en `\"size\"`."}
_ITEM_KEYS_TEXT = {"en": "The keys of a model or system are `\"name\"`, `\"what\"`, `\"platform\"`, `\"own_model\"` and "
                         "`\"area\"`.",
                   "nl": "De keys van een model of systeem zijn `\"name\"`, `\"what\"`, `\"platform\"`, `\"own_model\"` "
                         "en `\"area\"`."}

EXERCISES = {
    "top_fine": FunctionBox(
        name="top_fine",
        function="top_fine",
        start=_TF_START,
        solution=_TF,
        names={"RULES": RULES},
        visible=[("ban", 2000), ("duty", 1000), ("info", 5000)],
        hidden=[(k, t) for k in KINDS for t in TURNOVERS + [f["turnover"] for f in FIRMS] + [500, 750]],
        first=[_DOTS],
        picture=top_fine_picture,
        mistakes=[
            Mistake("no-hundred", wrong=_TF_NO_HUNDRED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function multiplies the turnover by "
                       "the percentage itself, which is a hundred times too much. How do you take a percentage of a "
                       "number?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vermenigvuldigt de omzet met het "
                       "percentage zelf, en dat is honderd keer te veel. Hoe neem je een percentage van een getal?"),
            Mistake("lower", wrong=_TF_LOWER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the lower of the two, "
                       "the rule for SMEs. Which of the two does Article 99 ask for a large company?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het laagste van de twee, de "
                       "regel voor het mkb. Welk van de twee vraagt artikel 99 bij een groot bedrijf?"),
            Mistake("sum", wrong=_TF_SUM,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the amount and the "
                       "percentage of the turnover, and Article 99 takes one of the two. Which one?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt het bedrag en het "
                       "percentage van de omzet op, en artikel 99 neemt een van de twee. Welke?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the cap of Article 99: the higher of `amount` and `percent` "
                            "percent of `turnover`.",
                      "nl": "Vervang de `...` door het maximum van artikel 99: het hoogste van `amount` en `percent` "
                            "procent van `turnover`."},
            "arguments": _args_text("kind, turnover", {"en": "a kind and a turnover", "nl": "een soort en een omzet"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function take the higher "
                            "of the two numbers: the amount, and the percentage of the turnover?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Neemt je functie het hoogste van de "
                            "twee getallen: het bedrag, en het percentage van de omzet?"},
            "almost": {"en": "Right for the cases the check shows first, in which the percentage of the turnover is "
                             "above the amount. But `{call}` gives `{got}`, and it should give `{want}`. What does "
                             "\"whichever is higher\" ask for a small turnover?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin het percentage van de "
                             "omzet boven het bedrag ligt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat "
                             "vraagt \"het hoogste van de twee\" bij een kleine omzet?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: above which turnover does the percentage "
                              "decide?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: boven welke omzet geeft het percentage de "
                              "doorslag?"},
        },
    ),
    "max_fine": FunctionBox(
        name="max_fine",
        function="max_fine",
        start=_MF_START,
        solution=_MF,
        names={"top_fine": top_fine, "low_fine": low_fine},
        visible=[("ban", _firm_shown(6)), ("ban", _firm_shown(1)), ("duty", _firm_shown(5))],
        hidden=[(k, _firm_shown(i)) for i in range(len(FIRMS)) for k in KINDS],
        first=[_DOTS],
        picture=max_fine_picture,
        mistakes=[
            _quotes(_FIRM_KEYS),
            _key(_FIRM_KEYS_TEXT, "Which one holds the size?", "Welke bevat de grootte?"),
            Mistake("brackets", wrong=_MF_BRACKETS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives an SME the higher of "
                       "the two for a ban, and paragraph 6 holds for all three paragraphs. Which part of your "
                       "condition should be about small mid-caps alone?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een mkb-bedrijf bij een "
                       "verbod het hoogste van de twee, en lid 6 geldt voor alle drie de leden. Welk deel van je "
                       "voorwaarde hoort alleen over kleine midcaps te gaan?"),
            Mistake("no-sme", wrong=_MF_NO_SME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives an SME the cap of a "
                       "large company. Which companies does paragraph 6 name?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een mkb-bedrijf het "
                       "maximum van een groot bedrijf. Welke bedrijven noemt lid 6?"),
            Mistake("flipped", wrong=_MF_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the large companies "
                       "the lower of the two, and the small ones the higher. Which companies get the lower?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de grote bedrijven het "
                       "laagste van de twee, en de kleine bedrijven het hoogste. Welke bedrijven krijgen het laagste?"),
            Mistake("kind-only", wrong=_MF_KIND,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function looks at the kind of breach "
                       "alone, not at the size of the company. Which key holds the size?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie kijkt alleen naar de soort "
                       "overtreding, niet naar de grootte van het bedrijf. Welke key bevat de grootte?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for the lower of the two: an SME, or a small mid-cap "
                            "for a breach that is not a ban.",
                      "nl": "Vervang de `...` door de voorwaarde voor het laagste van de twee: een mkb-bedrijf, of een "
                            "kleine midcap bij een overtreding die geen verbod is."},
            "arguments": _args_text("kind, firm", {"en": "a kind and a dictionary", "nl": "een soort en een dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both rules: "
                            "an SME, or a small mid-cap with a `kind` that is not `\"ban\"`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide regels: een "
                            "mkb-bedrijf, of een kleine midcap met een `kind` die niet `\"ban\"` is?"},
            "almost": {"en": "Right for the cases the check shows first, in which no company is a small mid-cap. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. What does paragraph 6a say, and for "
                             "which paragraphs?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen bedrijf een kleine "
                             "midcap is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat zegt lid 6 bis, en "
                             "voor welke leden?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the 24 caps use the lower of the "
                              "two?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel van de 24 maxima nemen het laagste "
                              "van de twee?"},
        },
    ),
    "enforcer": FunctionBox(
        name="enforcer",
        function="enforcer",
        start=_EN_START,
        solution=_EN,
        visible=[(_item_shown(1),), (_item_shown(2),), (_item_shown(0),)],
        hidden=[(_item_shown(i),) for i in range(len(ITEMS))],
        first=[_DOTS],
        picture=enforcer_picture,
        mistakes=[
            _quotes(_ITEM_KEYS),
            _key(_ITEM_KEYS_TEXT, "Which two do you need?", "Welke twee heb je nodig?"),
            Mistake("or", wrong=_EN_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, one of the two parts is enough "
                       "for your function. Which two things must both hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` is een van de twee delen genoeg "
                       "voor je functie. Welke twee dingen moeten allebei kloppen?"),
            Mistake("in", wrong=_EN_IN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function sends exactly the "
                       "exceptions to the AI Office. What does `in` ask, and what does `not in` ask?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stuurt juist de uitzonderingen "
                       "naar het AI-bureau. Wat vraagt `in`, en wat vraagt `not in`?"),
            Mistake("no-own", wrong=_EN_NO_OWN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function sends a system to the AI "
                       "Office even when it runs on a model of another provider. Which key says whether the model is "
                       "the provider's own?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stuurt een systeem naar het "
                       "AI-bureau, ook als het systeem op een model van een andere aanbieder draait. Welke key zegt of "
                       "het model van de aanbieder zelf is?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition of Article 75(1)(a): a system on a model of the same "
                            "provider, outside the fields of the exceptions.",
                      "nl": "Vervang de `...` door de voorwaarde van artikel 75, lid 1, punt a: een systeem op een "
                            "model van dezelfde aanbieder, buiten de terreinen van de uitzonderingen."},
            "arguments": _args_text("item", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both things: "
                            "is `item[\"own_model\"]` `True`, and is `item[\"area\"]` not in `excepted`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide dingen: is "
                            "`item[\"own_model\"]` `True`, en staat `item[\"area\"]` niet in `excepted`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no system is in a field of an "
                             "exception. But `{call}` gives `{got}`, and it should give `{want}`. Which fields does "
                             "Article 75 leave to the countries?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin geen systeem op een "
                             "terrein van een uitzondering valt. Maar `{call}` geeft `{got}`, en het moet `{want}` "
                             "zijn. Welke terreinen laat artikel 75 aan de landen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many of the fourteen does the AI Office "
                              "supervise?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op hoeveel van de veertien houdt het "
                              "AI-bureau toezicht?"},
        },
    ),
}

# The lesson is done when these are correct. "basis" is the choice question at the end.
REQUIRED = ["top_fine", "max_fine", "enforcer", "basis"]

_TF_RETURN = "    return max(amount, turnover * percent / 100)\n"
_MF_RETURN = "    return top_fine(kind, turnover)\n"
_EN_RETURN = '    return "national"\n'

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("top_fine", _TF_START, "empty", None),
    ("top_fine", "", "empty", None),
    ("top_fine", _TF, "correct", None),
    ("top_fine", _tf("max(turnover * percent / 100, amount)"), "correct", None),
    ("top_fine", _tf("max(amount, turnover / 100 * percent)"), "correct", None),
    ("top_fine", _tf("max(amount, turnover * (percent / 100))"), "correct", None),
    ("top_fine", _TF_SHARE, "almost", None),
    ("top_fine", _TF_NO_HUNDRED, "wrong", "no-hundred"),
    ("top_fine", _TF_LOWER, "wrong", "lower"),
    ("top_fine", _TF_SUM, "wrong", "sum"),
    ("top_fine", _tf("max(amount, percent)"), "wrong", None),
    ("top_fine", _tf("max(amount, turnover * percent /"), "error", None),
    ("top_fine", _TF.replace("def top_fine(kind, turnover):", "def top_fine(kind):"), "error", "arguments"),
    ("top_fine", _TF.replace(_TF_RETURN, "    if kind == -1:\n" + _TF_RETURN.replace("    ", "        ", 1)), "wrong",
     "unreached"),
    ("top_fine", _TF.replace("return ", "answer = "), "wrong", "no-return"),
    ("top_fine", _TF.replace(_TF_RETURN, "    print(max(amount, turnover * percent / 100))\n"), "wrong", "prints"),
    ("top_fine", _TF + "    more = ...\n", "wrong", "dots-left"),
    ("top_fine", "x = 1\n", "wrong", "no-function"),
    ("max_fine", _MF_START, "empty", None),
    ("max_fine", "", "empty", None),
    ("max_fine", _MF, "correct", None),
    ("max_fine", _mf('firm["size"] == "sme" or (firm["size"] == "smc" and kind != "ban")'), "correct", None),
    ("max_fine", _mf('firm["size"] == "sme" or kind != "ban" and firm["size"] == "smc"'), "correct", None),
    ("max_fine", _mf('firm["size"] == "sme" or firm["size"] == "smc" and kind in ["duty", "info"]'), "correct", None),
    ("max_fine", _MF_SME, "almost", None),
    ("max_fine", _MF_SMC_ALL, "almost", None),
    ("max_fine", _mf('firm["size"] != "large"'), "almost", None),
    ("max_fine", _MF_BRACKETS, "wrong", "brackets"),
    ("max_fine", _MF_NO_SME, "wrong", "no-sme"),
    ("max_fine", _MF_FLIPPED, "wrong", "flipped"),
    ("max_fine", _MF_KIND, "wrong", "kind-only"),
    ("max_fine", _mf("True"), "wrong", None),
    ("max_fine", _MF_BARE, "error", "quotes"),
    ("max_fine", _mf('firm["size"] == "sme" or firm[size] == "smc" and kind != "ban"'), "error", "quotes"),
    ("max_fine", _MF_KEY, "error", "key"),
    ("max_fine", _mf('firm["size"] == "sme" or'), "error", None),
    ("max_fine", _MF.replace("def max_fine(kind, firm):", "def max_fine(firm):"), "error", "arguments"),
    ("max_fine", _MF.replace(_MF_RETURN, "    if kind == -1:\n        return top_fine(kind, turnover)\n"), "wrong",
     "unreached"),
    ("max_fine", _MF.replace("return ", "answer = "), "wrong", "no-return"),
    ("max_fine", _MF.replace(_MF_RETURN, "    print(top_fine(kind, turnover))\n"), "wrong", "prints"),
    ("max_fine", _MF.replace(_MF_RETURN, "    more = ...\n" + _MF_RETURN), "wrong", "dots-left"),
    ("max_fine", "x = 1\n", "wrong", "no-function"),
    ("enforcer", _EN_START, "empty", None),
    ("enforcer", "", "empty", None),
    ("enforcer", _EN, "correct", None),
    ("enforcer", _en('item["area"] not in excepted and item["own_model"]'), "correct", None),
    ("enforcer", _en('item["own_model"] == True and not item["area"] in excepted'), "correct", None),
    ("enforcer", _en('item["own_model"] and item["area"] == ""'), "correct", None),
    ("enforcer", _EN_OWN, "almost", None),
    ("enforcer", _EN_OR, "wrong", "or"),
    ("enforcer", _EN_IN, "wrong", "in"),
    ("enforcer", _EN_NO_OWN, "wrong", "no-own"),
    ("enforcer", _en('item["area"] == "police"'), "wrong", None),
    ("enforcer", _EN_BARE, "error", "quotes"),
    ("enforcer", _en('item["own_model"] and item[area] not in excepted'), "error", "quotes"),
    ("enforcer", _EN_KEY, "error", "key"),
    ("enforcer", _en('item["own_model"] and'), "error", None),
    ("enforcer", _EN.replace("def enforcer(item):", "def enforcer():"), "error", "arguments"),
    ("enforcer", _EN.replace(_EN_RETURN, '    if item == -1:\n        return "national"\n'), "wrong", "unreached"),
    ("enforcer", _EN.replace("return ", "answer = "), "wrong", "no-return"),
    ("enforcer", _EN.replace(_EN_RETURN, '    print("national")\n'), "wrong", "prints"),
    ("enforcer", _EN.replace(_EN_RETURN, "    more = ...\n" + _EN_RETURN), "wrong", "dots-left"),
    ("enforcer", "x = 1\n", "wrong", "no-function"),
]
