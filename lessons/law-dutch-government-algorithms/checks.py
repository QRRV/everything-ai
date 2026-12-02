"""Checks of the lesson law-dutch-government-algorithms: missing gives which parts a decision of a Dutch government body
leaves empty, of the parts the General Administrative Law Act (Awb) asks for; reclaim gives how much of a childcare
benefit a parent pays back by a proportional rule that the course made up; to_do gives which requirements, in the style
of the Algoritmekader, apply to a role in a phase of the lifecycle.

Sources, read on 2 December 2026. This lesson is not legal advice. The sources are in Dutch; the course paraphrases
them in English.
- Algemene wet bestuursrecht (Awb, the General Administrative Law Act, an act of 4 June 1992), as in force from 1 May
  2022, https://wetten.overheid.nl/BWBR0005537/2022-11-01/1. Article 3:2: in preparing a decision, the body gathers the
  needed knowledge of the relevant facts and the interests to weigh. Article 3:3: a power is used only for the aim it
  was given for. Article 3:4: the body weighs the interests directly involved, unless a rule or the power itself limits
  that (paragraph 1); the adverse effects for those concerned may not be out of proportion to the aims of the decision
  (paragraph 2). Article 3:45: the decision says that objection or appeal is possible, by whom, within which period and
  with which body. Article 3:46: a decision must rest on a sound reasoning. Article 3:47: the reasoning is stated when
  the decision is announced, with, where possible, the legal rule it is based on.
- Informatiepunt Leefomgeving, Algemene beginselen van behoorlijk bestuur, https://iplo.nl/thema/water/handreiking-
  lozingen/procedure-rechtsbescherming/algemene-beginselen-behoorlijk-bestuur/: careful preparation (3:2), fair play
  (2:4), sound and knowable reasoning (3:47), legal certainty and legitimate expectations, equality (Article 1 of the
  Constitution), no misuse of power (3:3), and proportionality (3:4, paragraph 2).
- Afdeling bestuursrechtspraak van de Raad van State (the Administrative Jurisdiction Division of the Council of
  State), 17 May 2017, ECLI:NL:RVS:2017:1259, the ruling on the PAS and the calculation program AERIUS, as R. Benhadi,
  Geautomatiseerde besluitvorming in het omgevingsrecht, StAB 3/2017, https://www.hekkelman.nl/app/uploads/2019/02/
  59d342e53b515_Geautomatiseerde-besluitvorming-in-het-omgevingsrecht-Rachid-Benhadi.pdf, quotes it: for a third party,
  such a program cannot be looked into, so the body must make its choices, data and assumptions public, completely, in
  time and of its own accord, in a suitable way, so that others can contest them with reasons.
- Raad van State, advisory division, unsolicited advice of 31 August 2018: read the principles of good administration,
  the duties to give reasons and of care above all, more strictly in the context of digitalization (as cited in a
  master's thesis hosted by the Council of State, Algoritmes & Besluiten, 2019).
- Accountancy Vanmorgen, 23 October 2019, https://www.accountancyvanmorgen.nl/2019/10/23/belastingdienst-krijgt-meer-
  ruimte-voor-maatwerk-bij-toeslagen/, on the rulings 201802802/1/A2 and 201900753/1/A2 of the Administrative
  Jurisdiction Division: until then, a parent who had not paid all childcare costs lost, in principle, the whole right
  to childcare benefit, and the whole advance had to be paid back; now the Tax Administration may lower the benefit
  instead of setting it to zero, and in special circumstances not reclaim, in whole or in part.
- Answers to questions from parliament, Kamerstuk 37 020 VII, nr. 44 (21 October 2026), https://zoek.
  officielebekendmakingen.nl/kst-1279019.pdf: the bill Wet versterking waarborgfunctie Awb, revised after its
  consultation of 2024, is to go to parliament at the end of 2027, after advice of the Council of State planned for the
  second quarter of 2027; it keeps, among others, proportionality for powers that the law binds (Article 3:4) and a
  duty to give understandable reasons. Its explanatory memorandum of July 2026 speaks of strengthening the human
  measure in administrative law.
- Letter of the State Secretary of the Interior of 11 July 2025 on algorithmic decision-making and the Awb (Kamerstuk
  26643 and 29362, nr. 1372), as published by the Eerste Kamer: after a consultation with sixteen responses, no bill;
  scholars proposed adding to Article 3:46 a duty to explain in plain language which data and which decision rules were
  used; the government started two tracks to study it.
- Algoritmekader, https://algoritmes.overheid.nl/nl/algoritmekader/over-het-algoritmekader: a website of the Ministry
  of the Interior and Kingdom Relations (BZK), a tool for governments that use algorithms, AI included, made open
  source; first the report Implementatiekader Verantwoorde inzet van algoritmen (June 2023), renamed Algoritmekader in
  2024, a beta until 19 December 2024, version 2.5 of 24 March 2026. It bundles requirements from laws such as the AI
  Act and the Awb, recommended measures and tools; the requirements page counts 62 requirements and says the overview
  is not complete. Ten topics, nine phases of the lifecycle numbered 0 to 8 (organization responsibilities, problem
  analysis, design, data exploration and preparation, development, verification and validation, implementation,
  monitoring and management, phasing out), and four roles (policy and advice professional, lawyer, developer, project
  lead). Two requirements come from the Awb: organizations decide with care, and organizations can explain clearly why
  and how algorithms lead to a decision.

DECISIONS, PARENTS and REQUIREMENTS are made up by the course: the decisions are not real ones, the proportional rule of
reclaim is the course's own and no court prescribed it, and the roles and phases of the requirements are the course's
choice, in the style of the Algoritmekader. The pictures show the learner's text with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-dutch-government-algorithms"
LANGS = ("en", "nl")

# the parts of a decision that the Awb asks for, as the course simplifies it: the rule (Article 3:47), the facts
# (Articles 3:2 and 3:46), the reason that links them to the outcome (Article 3:46), and how to object (Article 3:45)
PARTS = ["rule", "facts", "reason", "objection"]
# course-made decisions of Dutch government bodies; "" is a part that the decision leaves empty
DECISIONS = {
    "grant reclaimed": {"outcome": "you must pay back your grant", "rule": "", "facts": "", "reason": "",
                        "objection": ""},
    "permit refused": {"outcome": "your terrace permit is refused", "rule": "the municipal rule on terraces",
                       "facts": "a terrace of 40 square meters, where the rule allows 30",
                       "reason": "the terrace is larger than the rule allows",
                       "objection": "within six weeks, to the municipal executive"},
    "benefit stopped": {"outcome": "your benefit stops on 1 March", "rule": "",
                        "facts": "an income of 2,150 euros a month", "reason": "",
                        "objection": "within six weeks, to the municipality"},
    "allowance lowered": {"outcome": "your allowance is lowered", "rule": "the rule on allowances", "facts": "",
                          "reason": "", "objection": "within six weeks, to the agency"},
    "parking permit": {"outcome": "your parking permit is refused", "rule": "the municipal rule on parking",
                       "facts": "two permits at this address already", "reason": "the rule allows two per address",
                       "objection": ""},
}
# course-made parents: childcare benefit for a year, the childcare costs of that year, and the part of the costs
# that the parent can show was paid, all in euros
PARENTS = {
    "parent A": {"benefit": 8000, "costs": 10000, "paid": 9600},
    "parent B": {"benefit": 6000, "costs": 7500, "paid": 7500},
    "parent C": {"benefit": 9000, "costs": 12000, "paid": 6000},
    "parent D": {"benefit": 4000, "costs": 5000, "paid": 4950},
    "parent E": {"benefit": 7000, "costs": 8000, "paid": 0},
}
# the roles and the phases of the lifecycle of the Algoritmekader, the phases numbered 0 to 8
ROLES = ["policy", "lawyer", "developer", "project lead"]
PHASES = ["organization", "problem analysis", "design", "data", "development", "verification", "implementation",
          "monitoring", "phasing out"]
# course-made requirements in the style of the Algoritmekader: the roles and phases they apply to are the course's
REQUIREMENTS = {
    "decide with care": {"roles": ["project lead", "policy"], "phases": [2, 4, 5]},
    "explain the decision": {"roles": ["project lead", "developer"], "phases": [2, 6, 7]},
    "no discrimination": {"roles": ["developer", "policy"], "phases": [3, 4, 5, 7]},
    "assess privacy risks": {"roles": ["lawyer", "project lead"], "phases": [1, 2]},
    "human oversight": {"roles": ["developer", "project lead"], "phases": [2, 6, 7]},
    "keep the records": {"roles": ["lawyer"], "phases": [6, 7, 8]},
}


# ======== the course's functions ======================================================================================

def missing(decision, parts):
    gaps = []
    for part in parts:
        if decision[part] == "":
            gaps.append(part)
    return gaps


def reclaim(benefit, costs, paid):
    if paid >= costs:
        return 0
    unpaid = costs - paid
    return benefit * unpaid / costs


def to_do(requirements, role, phase):
    names = []
    for name in requirements:
        requirement = requirements[name]
        if role in requirement["roles"] and phase in requirement["phases"]:
            names.append(name)
    return names


def all_or_nothing(benefit, costs, paid):
    """The rule of before October 2019, as the course simplifies it: the whole benefit back when not all was paid."""
    return 0 if paid >= costs else benefit


def numbers() -> dict:
    """The numbers the lesson's texts use."""
    return {
        "missing": {name: missing(d, PARTS) for name, d in DECISIONS.items()},
        "reclaim": {name: reclaim(p["benefit"], p["costs"], p["paid"]) for name, p in PARENTS.items()},
        "old": {name: all_or_nothing(p["benefit"], p["costs"], p["paid"]) for name, p in PARENTS.items()},
        "reclaim_total": sum(reclaim(p["benefit"], p["costs"], p["paid"]) for p in PARENTS.values()),
        "old_total": sum(all_or_nothing(p["benefit"], p["costs"], p["paid"]) for p in PARENTS.values()),
        "project_lead_2": to_do(REQUIREMENTS, "project lead", 2),
        "policy_4": to_do(REQUIREMENTS, "policy", 4),
        "developer": {phase: to_do(REQUIREMENTS, "developer", phase) for phase in range(len(PHASES))},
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
        "title": "What a Dutch decision needs",
        "caption": "the General Administrative Law Act (Awb), simplified",
        "bands": [("Rule (Article 3:47)", [
                      "names, where it can, the legal rule",
                      "the decision rests on"]),
                  ("Facts (Article 3:2)", [
                      "the relevant facts and interests,",
                      "gathered with care"]),
                  ("Reason (Article 3:46)", [
                      "why these facts lead to this outcome:",
                      "a sound reasoning, stated with the decision"]),
                  ("Weighing (Article 3:4)", [
                      "if the rule leaves room: interests weighed,",
                      "and no harm out of proportion to the aim"]),
                  ("Objection (Article 3:45)", [
                      "who can object, where, and within which",
                      "period: by law, six weeks"])],
        "alt": "What a Dutch decision needs, by the General Administrative Law Act (Awb), simplified. Rule, Article "
               "3:47: the decision names, where it can, the legal rule it rests on. Facts, Article 3:2: the relevant "
               "facts and interests, gathered with care. Reason, Article 3:46: why these facts lead to this outcome, "
               "a sound reasoning, stated with the decision. Weighing, Article 3:4: if the rule leaves room, the "
               "interests are weighed, and the harm is not out of proportion to the aim. Objection, Article 3:45: who "
               "can object, where, and within which period; by law, six weeks.",
    },
    "nl": {
        "title": "Wat een Nederlands besluit nodig heeft",
        "caption": "de Algemene wet bestuursrecht (Awb), vereenvoudigd",
        "bands": [("Regel (artikel 3:47)", [
                      "noemt waar het kan het wettelijk voorschrift",
                      "waarop het besluit berust"]),
                  ("Feiten (artikel 3:2)", [
                      "de relevante feiten en belangen,",
                      "zorgvuldig verzameld"]),
                  ("Reden (artikel 3:46)", [
                      "waarom deze feiten tot deze uitkomst leiden:",
                      "een deugdelijke motivering, bij het besluit"]),
                  ("Afweging (artikel 3:4)", [
                      "als de regel ruimte laat: belangen afgewogen,",
                      "en geen nadeel dat onevenredig is aan het doel"]),
                  ("Bezwaar (artikel 3:45)", [
                      "wie bezwaar kan maken, waar, en binnen welke",
                      "termijn: volgens de wet zes weken"])],
        "alt": "Wat een Nederlands besluit nodig heeft, volgens de Algemene wet bestuursrecht (Awb), vereenvoudigd. "
               "Regel, artikel 3:47: het besluit noemt waar het kan het wettelijk voorschrift waarop het berust. "
               "Feiten, artikel 3:2: de relevante feiten en belangen, zorgvuldig verzameld. Reden, artikel 3:46: "
               "waarom deze feiten tot deze uitkomst leiden, een deugdelijke motivering, bij het besluit vermeld. "
               "Afweging, artikel 3:4: als de regel ruimte laat, zijn de belangen afgewogen, en is het nadeel niet "
               "onevenredig aan het doel. Bezwaar, artikel 3:45: wie bezwaar kan maken, waar, en binnen welke "
               "termijn; volgens de wet zes weken.",
    },
}

_BTOP, _BGAP = 42.0, 7.0   # the top of the first band, and the gap between bands


def _band_height(lines: list) -> float:
    return 28.0 + 11.0 * (len(lines) - 1) + 9.0


def idea_picture(lang: str) -> str:
    """What a Dutch decision needs by the Awb: five parts, each with its article. Ink only."""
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
        "missing": {
            "title": "Your missing parts of each decision",
            "intro": "A row for each course-made decision in `C.DECISIONS`, a column for each part of `C.PARTS`, and "
                     "a filled cell where the list that your `missing` gives holds the part.",
            "none": "Here comes a grid of decisions and parts, once `missing(decision, parts)` gives back a list.",
            "right": "Right: only the terrace permit gives every part. The reclaimed grant gives nothing but its "
                     "outcome, and the stopped benefit names its facts, but not the rule it rests on, nor why the "
                     "facts lead to the outcome.",
            "off": "The dashed frames differ from what the course gives: every part of `C.PARTS` that the decision "
                   "leaves as `\"\"`.",
            "elsewhere": "Right for these decisions, but not for the other cases of the check. Does your function look "
                         "at every part of `parts`, whatever the list holds?",
            "swapped": "Your cells are filled where the decision does say something: your condition holds when the "
                       "part is not empty. Which way round should it go?",
            "nothing": "Your function finds nothing missing, not even in the reclaimed grant, which gives only its "
                       "outcome. Does your condition look at what `decision` holds for `part`?",
            "rule": "Your function marks all parts of a decision or none, by its rule alone. Does your condition look "
                    "at the part of this round of the for-loop?",
        },
        "reclaim": {
            "title": "Your reclaim for five parents",
            "intro": "A row for each course-made parent in `C.PARENTS`: the outline is the whole benefit, all that "
                     "the rule of before 2019 would reclaim, and the bar is what your `reclaim` gives.",
            "none": "Here comes a row for each parent, once `reclaim(benefit, costs, paid)` gives back a number.",
            "right": "Right: from these five parents, your rule reclaims 11,860 euros in all, where all or nothing "
                     "would reclaim 28,000. Parent A, who could not show 400 of 10,000 euros, pays back 320 instead "
                     "of 8,000.",
            "off": "The dashed bars differ from what the course gives: the share of the benefit that matches the "
                   "share of the costs that was not paid.",
            "elsewhere": "Right for these parents, but not for the other cases of the check. Does your function take "
                         "the share of `benefit` that matches `unpaid` out of `costs`?",
            "all": "Your bars fill the whole benefit of every parent who did not pay everything: that is the rule of "
                   "all or nothing, of before 2019. Which share of `benefit` matches the unpaid share of `costs`?",
            "unpaid": "Your function gives back the unpaid costs themselves, not a share of the benefit: parent A "
                      "would pay back 400 euros. How much of a benefit of 8,000 euros matches 400 of 10,000?",
        },
        "to_do": {
            "title": "Your requirements for a developer",
            "intro": "A row for each course-made requirement in `C.REQUIREMENTS`, a column for each phase of the "
                     "lifecycle from 0 to 8, and a filled cell where the list that your `to_do` gives for the role "
                     "`\"developer\"` in that phase holds the requirement.",
            "none": "Here comes a grid of requirements and phases, once `to_do(requirements, role, phase)` gives back "
                    "a list.",
            "right": "Right: as a developer, you have something to do in phases 2 to 7, and the most in phase 7, "
                     "monitoring: explaining decisions, checking for discrimination and human oversight.",
            "off": "The dashed frames differ from what the course gives: each requirement that has the developer "
                   "among its roles and the phase among its phases.",
            "elsewhere": "Right for the developer, but not for the other cases of the check. Does your condition ask "
                         "for the role and the phase both, whatever role and phase the check gives?",
            "or": "Your grid also fills requirements where only the role fits, or only the phase. Does your condition "
                  "ask that both fit?",
            "role": "Your grid fills each requirement of the developer in every phase, even in phase 0, before "
                    "anything is built. Does your condition look at `phase` as well?",
            "phase": "Your grid fills every requirement of a phase, even one for the lawyer, such as keeping the "
                     "records. Does your condition look at `role` as well?",
        },
        "yours": {"missing": "yours: missing", "reclaim": "yours: reclaim", "to_do": "yours: to_do"},
        "paid": "paid {paid} of {costs}",
        "phase": "phase",
        "euros": "euros",
        "alt": {"missing": "Your missing parts for each decision: {rows}.",
                "reclaim": "Your reclaim for each parent: {rows}.",
                "to_do": "Your requirements for a developer in each phase: {rows}."},
        "nothing": "nothing",
    },
    "nl": {
        "missing": {
            "title": "Je ontbrekende delen van elk besluit",
            "intro": "Een rij voor elk besluit in `C.DECISIONS`, door de course bedacht, een kolom voor elk deel van "
                     "`C.PARTS`, en een gevuld vakje waar de lijst die je `missing` geeft het deel bevat.",
            "none": "Hier komt een rooster van besluiten en delen, zodra `missing(decision, parts)` een lijst "
                    "teruggeeft.",
            "right": "Goed: alleen de vergunning voor het terras geeft elk deel. De teruggevorderde beurs geeft niets "
                     "behalve de uitkomst, en de gestopte uitkering noemt de feiten, maar niet de regel waarop het "
                     "besluit berust, en ook niet waarom de feiten tot de uitkomst leiden.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: elk deel van `C.PARTS` dat het besluit "
                   "als `\"\"` laat.",
            "elsewhere": "Goed voor deze besluiten, maar niet voor de andere gevallen van de check. Kijkt je functie "
                         "naar elk deel van `parts`, wat de lijst ook bevat?",
            "swapped": "Je vakjes zijn gevuld waar het besluit wel iets zegt: je voorwaarde geldt als het deel niet "
                       "leeg is. Welke kant moet het op?",
            "nothing": "Je functie vindt geen enkel ontbrekend deel, zelfs niet bij de teruggevorderde beurs, met "
                       "slechts een uitkomst. Kijkt je voorwaarde naar wat `decision` bij `part` bevat?",
            "rule": "Je functie markeert alle delen van een besluit of geen enkel deel, alleen op grond van de regel. "
                    "Kijkt je voorwaarde naar het deel van deze ronde van de for-loop?",
        },
        "reclaim": {
            "title": "Je terugvordering bij vijf ouders",
            "intro": "Een rij voor elke ouder in `C.PARENTS`, door de course bedacht: de omlijning is de hele "
                     "toeslag, alles wat de regel van voor 2019 zou terugvorderen, en de balk is wat je `reclaim` "
                     "geeft.",
            "none": "Hier komt een rij voor elke ouder, zodra `reclaim(benefit, costs, paid)` een getal teruggeeft.",
            "right": "Goed: bij deze vijf ouders vordert je regel samen 11.860 euro terug, waar alles of niets 28.000 "
                     "euro zou terugvorderen. Ouder A, met 400 van 10.000 euro zonder bewijs, betaalt 320 euro terug "
                     "in plaats van 8.000.",
            "off": "De gestippelde balken wijken af van wat de course geeft: het deel van de toeslag dat past bij het "
                   "deel van de kosten dat niet betaald is.",
            "elsewhere": "Goed voor deze ouders, maar niet voor de andere gevallen van de check. Neemt je functie het "
                         "deel van `benefit` dat past bij `unpaid` van `costs`?",
            "all": "Je balken vullen de hele toeslag van elke ouder die niet alles betaalde: dat is de regel van alles "
                   "of niets, van voor 2019. Welk deel van `benefit` past bij het onbetaalde deel van `costs`?",
            "unpaid": "Je functie geeft de onbetaalde kosten zelf terug, niet een deel van de toeslag: ouder A zou 400 "
                      "euro terugbetalen. Hoeveel van een toeslag van 8.000 euro past bij 400 van 10.000?",
        },
        "to_do": {
            "title": "Je vereisten voor een ontwikkelaar",
            "intro": "Een rij voor elk vereiste in `C.REQUIREMENTS`, door de course bedacht, een kolom voor elke fase "
                     "van de levenscyclus van 0 tot 8, en een gevuld vakje waar de lijst die je `to_do` voor de rol "
                     "`\"developer\"` in deze fase geeft het vereiste bevat.",
            "none": "Hier komt een rooster van vereisten en fasen, zodra `to_do(requirements, role, phase)` een lijst "
                    "teruggeeft.",
            "right": "Goed: als ontwikkelaar heb je iets te doen in de fasen 2 tot en met 7, en het meest in fase 7, "
                     "monitoring: besluiten uitleggen, controleren op discriminatie en menselijk toezicht.",
            "off": "De gestippelde kaders wijken af van wat de course geeft: elk vereiste met de ontwikkelaar onder de "
                   "rollen en de fase onder de fasen.",
            "elsewhere": "Goed voor de ontwikkelaar, maar niet voor de andere gevallen van de check. Vraagt je "
                         "voorwaarde om de rol en de fase allebei, welke rol en fase de check ook geeft?",
            "or": "Je rooster vult ook vereisten waar alleen de rol past, of alleen de fase. Vraagt je voorwaarde dat "
                  "allebei passen?",
            "role": "Je rooster vult elk vereiste van de ontwikkelaar in elke fase, zelfs in fase 0, voordat er iets "
                    "gebouwd is. Kijkt je voorwaarde ook naar `phase`?",
            "phase": "Je rooster vult elk vereiste van een fase, zelfs een vereiste voor de jurist, zoals de "
                     "archivering. Kijkt je voorwaarde ook naar `role`?",
        },
        "yours": {"missing": "jouw antwoord: missing", "reclaim": "jouw antwoord: reclaim",
                  "to_do": "jouw antwoord: to_do"},
        "paid": "{paid} van {costs} betaald",
        "phase": "fase",
        "euros": "euro",
        "alt": {"missing": "Je ontbrekende delen voor elk besluit: {rows}.",
                "reclaim": "Je terugvordering voor elke ouder: {rows}.",
                "to_do": "Je vereisten voor een ontwikkelaar in elke fase: {rows}."},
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


def _euros(v: float, lang: str) -> str:
    """An amount in euros as the pictures write it: whole euros when it is whole, with a separator per thousand."""
    if abs(v - round(v)) < 1e-9:
        text_ = f"{round(v):,}"
    else:
        text_ = f"{v:,.1f}"
    if lang == "nl":
        text_ = text_.replace(",", "_").replace(".", ",").replace("_", ".")
    return text_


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


_MROW, _MY0, _MX0, _MDX = 30.0, 44.0, 160.0, 44.0   # missing: row height, first row, x of the first column, step


def missing_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["missing"]
    fn = _fn(seen)
    got = {}
    for name, decision in DECISIONS.items():
        v = _STOPPED if fn is None else _call(lambda d=decision: fn(copy.deepcopy(d), list(PARTS)))
        if not isinstance(v, list):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got[name] = v
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    for j, part in enumerate(PARTS):
        parts.append(_t(_MX0 + _MDX * j, 36, part, 8, 600, ink2, "middle", font=_MONO))
    y = _MY0
    for name, decision in DECISIONS.items():
        want, mine = missing(decision, PARTS), got[name]
        off = off or not check.same_value(mine, want)
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5),
                  _t(8, y + 9, name, 9.5, 700, ink),
                  _t(8, y + 20, _short(decision["outcome"], 31), 8, 500, ink2)]
        for j, part in enumerate(PARTS):
            parts += _cell(_MX0 + _MDX * j, y + 1, part in mine, part in want, 32.0)
        alt_rows.append(f"{name}: {', '.join(map(str, mine)) or words_['nothing']}")
        y += _MROW
    parts.insert(0, _t(322, 11, words_["yours"]["missing"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(check.same_value(got[n], [p for p in PARTS if rule(d, p)]) for n, d in DECISIONS.items())

        if like(lambda d, p: d[p] != ""):
            note = _note(w["swapped"], _LOSS_UI)
        elif like(lambda d, p: False):
            note = _note(w["nothing"], _LOSS_UI)
        elif like(lambda d, p: d["rule"] == ""):
            note = _note(w["rule"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, missing):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["missing"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_RCROW, _RCY0, _RCX, _RCW, _RCMAX = 30.0, 24.0, 128.0, 138.0, 10000.0   # reclaim: rows, track x and width, top


def _rcx(euros: float) -> float:
    return _RCX + _RCW * max(0.0, min(euros, _RCMAX)) / _RCMAX


def reclaim_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["reclaim"]
    fn = _fn(seen)
    got = []
    for p in PARENTS.values():
        v = None if fn is None else _number(_call(lambda p=p: fn(p["benefit"], p["costs"], p["paid"])))
        if v is None:
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got.append(v)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    y = _RCY0
    for euros in (0, 5000, 10000):
        parts.append(_t(_rcx(euros), y + 2, _euros(euros, lang), 8, 500, ink3, "middle"))
    y += 6
    for (name, p), mine in zip(PARENTS.items(), got):
        want = reclaim(p["benefit"], p["costs"], p["paid"])
        right_ = _same_number(mine, want)
        off = off or not right_
        paid = words_["paid"].format(paid=_euros(p["paid"], lang), costs=_euros(p["costs"], lang))
        parts += [_t(8, y + 12, name, 9.5, 700, ink),
                  _t(8, y + 23, paid, 8.5, 500, ink2),
                  _rect(_RCX, y + 5, _rcx(p["benefit"]) - _RCX, 10, "none", ink3, rx=2),
                  _rect(_RCX, y + 5, _rcx(mine) - _RCX, 10, "var(--ea-pred-wash)" if right_ else "var(--ea-loss-wash)",
                        pred if right_ else loss, "" if right_ else "3 2", rx=2)]
        if not right_:
            parts.append(_frame(_RCX - 2, y + 3, max(_rcx(mine) - _RCX, 0.0) + 4, 14))
        shown = _euros(mine, lang)
        parts.append(_t(322, y + 13.5, shown, 9.5, 700, pred if right_ else loss, "end"))
        alt_rows.append(f"{name}: {shown} {words_['euros']}")
        y += _RCROW
    parts.insert(0, _t(322, 11, words_["yours"]["reclaim"], 10.5, 700, loss if off else pred, "end"))
    if off:
        if all(_same_number(m, all_or_nothing(p["benefit"], p["costs"], p["paid"]))
               for m, p in zip(got, PARENTS.values())):
            note = _note(w["all"], _LOSS_UI)
        elif all(_same_number(m, max(p["costs"] - p["paid"], 0)) for m, p in zip(got, PARENTS.values())):
            note = _note(w["unpaid"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, reclaim):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["reclaim"].format(rows=", ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 2, alt, parts) + note, alt=w["title"])


_ROLE = "developer"   # the role of the picture of to_do
_TROW, _TY0, _TX0, _TDX = 22.0, 48.0, 152.0, 19.5   # to_do: row height, first row, x of the first column, step


def to_do_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["to_do"]
    fn = _fn(seen)
    got = []
    for phase in range(len(PHASES)):
        v = _STOPPED if fn is None else _call(lambda phase=phase: fn(copy.deepcopy(REQUIREMENTS), _ROLE, phase))
        if not isinstance(v, list):
            return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
        got.append(v)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = False
    parts, alt_rows = [], []
    parts.append(_t(_TX0 + _TDX * 4, 26, words_["phase"], 8, 600, ink2, "middle"))
    for phase in range(len(PHASES)):
        parts.append(_t(_TX0 + _TDX * phase, 38, str(phase), 8, 600, ink2, "middle"))
    y = _TY0
    for name in REQUIREMENTS:
        parts += [_line(8, y - 3, 322, y - 3, ink3, 0.5), _t(8, y + 10, name, 8, 600, ink, font=_MONO)]
        y += _TROW
    for phase, mine in enumerate(got):
        want = to_do(REQUIREMENTS, _ROLE, phase)
        off = off or not check.same_value(mine, want)
        for i, name in enumerate(REQUIREMENTS):
            parts += _cell(_TX0 + _TDX * phase, _TY0 + _TROW * i, name in mine, name in want, 12.0)
        alt_rows.append(f"{words_['phase']} {phase}: {', '.join(map(str, mine)) or words_['nothing']}")
    parts.insert(0, _t(322, 11, words_["yours"]["to_do"], 10.5, 700, loss if off else pred, "end"))
    if off:
        def like(rule) -> bool:
            return all(check.same_value(m, [n for n, r in REQUIREMENTS.items() if rule(r, phase)])
                       for phase, m in enumerate(got))

        if like(lambda r, ph: _ROLE in r["roles"] or ph in r["phases"]):
            note = _note(w["or"], _LOSS_UI)
        elif like(lambda r, ph: _ROLE in r["roles"]):
            note = _note(w["role"], _LOSS_UI)
        elif like(lambda r, ph: ph in r["phases"]):
            note = _note(w["phase"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, to_do):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["to_do"].format(rows="; ".join(alt_rows))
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
    """A value of the lesson's, written in the check's messages by its name, such as C.DECISIONS["permit refused"];
    the learner's function gets a copy of the value itself."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value, memo)


_DECISION = {name: Named(decision, f'C.DECISIONS["{name}"]') for name, decision in DECISIONS.items()}
_PARTS = Named(PARTS, "C.PARTS")
_REQUIREMENTS = Named(REQUIREMENTS, "C.REQUIREMENTS")
# a decision with its keys in another order, checked on two parts only: the list follows the order of parts
_SHUFFLED = {"objection": "", "rule": "a rule", "facts": "", "reason": "a reason", "outcome": "an outcome"}
# two requirements in the other order, one for each of two roles
_TWO = {"keep the records": {"roles": ["lawyer"], "phases": [6, 7, 8]},
        "explain the decision": {"roles": ["project lead", "developer"], "phases": [2, 6, 7]}}


# exercise 1: missing, the parts that a decision leaves empty
def _mi(fill: str) -> str:
    return (f"def missing(decision, parts):\n    gaps = []\n    for part in parts:\n        if {fill}:\n"
            "            gaps.append(part)\n    return gaps\n")


_MI_START = _mi("...")
_MI = _mi('decision[part] == ""')
_MI_RULE = _mi('decision["rule"] == ""')
_MI_SWAPPED = _mi('decision[part] != ""')
_MI_NAME = _mi('part == ""')
_MI_IN = _mi("part in decision")
_MI_QUOTED = _mi('decision["part"] == ""')
_MI_LIST = _mi('decision[parts] == ""')

# exercise 2: reclaim, the share of the benefit that matches the share of the costs not paid
def _rc(fill: str) -> str:
    return ("def reclaim(benefit, costs, paid):\n    if paid >= costs:\n        return 0\n    unpaid = costs - paid\n"
            f"    return {fill}\n")


_RC_START = _rc("...")
_RC = _rc("benefit * unpaid / costs")
_RC_RETURN = "    return benefit * unpaid / costs\n"
_RC_ALL = _rc("benefit")
_RC_UNPAID = _rc("unpaid")
_RC_KEPT = _rc("benefit * paid / costs")
_RC_SHARE = _rc("unpaid / costs")
_RC_COST = _rc("benefit * unpaid / cost")

# exercise 3: to_do, the requirements for a role in a phase
def _td(fill: str) -> str:
    return ("def to_do(requirements, role, phase):\n    names = []\n    for name in requirements:\n"
            f"        requirement = requirements[name]\n        if {fill}:\n            names.append(name)\n"
            "    return names\n")


_TD_START = _td("...")
_TD = _td('role in requirement["roles"] and phase in requirement["phases"]')
_TD_OR = _td('role in requirement["roles"] or phase in requirement["phases"]')
_TD_ROLE = _td('role in requirement["roles"]')
_TD_KEYS = _td('role in requirement["phases"] and phase in requirement["roles"]')
_TD_NOT = _td('role in requirement["roles"] and phase not in requirement["phases"]')
_TD_DICT = _td('role in requirements["roles"] and phase in requirements["phases"]')
_TD_BARE = _td("role in requirement[roles] and phase in requirement[phases]")

# In the visible cases of missing, one decision leaves every part empty and the other none, so that looking at the
# rule in every round gives the same; the hidden cases leave some parts empty. In the visible cases of reclaim, the
# parent paid nothing or everything, so that the whole benefit, the rule of all or nothing, gives the same; the hidden
# cases paid a part. In the visible cases of to_do, every requirement fits both the role and the phase, or neither, so
# that or, or the role alone, gives the same; the hidden cases have requirements that fit one of the two.


def _unhashable(e: BaseException) -> bool:
    """A TypeError from using a whole list as a key of a dict."""
    return isinstance(e, TypeError) and "unhashable" in str(e)


def _quoted_key(word: str):
    """A KeyError from the text of a name, such as "part", instead of the value in the name."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and str(e).strip("'\"") == word
    return test


def _unknown(e: BaseException) -> bool:
    """A NameError from a name that the function does not have, such as cost or roles."""
    return isinstance(e, NameError)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "missing": FunctionBox(
        name="missing",
        function="missing",
        start=_MI_START,
        solution=_MI,
        visible=[(_DECISION["grant reclaimed"], _PARTS), (_DECISION["permit refused"], _PARTS)],
        hidden=[(_DECISION["benefit stopped"], _PARTS), (_DECISION["allowance lowered"], _PARTS),
                (_DECISION["parking permit"], _PARTS), (_DECISION["benefit stopped"], ["rule", "facts"]),
                (_DECISION["permit refused"], ["objection"]), (_SHUFFLED, ["facts", "objection", "rule"])],
        show=_shown,
        first=[_DOTS],
        picture=missing_picture,
        mistakes=[
            Mistake("quoted", error=_quoted_key("part"),
                    en="With `{call}`, your function stops with a `KeyError`: with quotes, `\"part\"` is the piece "
                       "of text part, and a decision has no key of that name. How do you use the part in the name "
                       "`part`?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: met aanhalingstekens is `\"part\"` het stuk "
                       "tekst part, en een besluit heeft geen key met deze naam. Hoe gebruik je het deel in de naam "
                       "`part`?"),
            Mistake("whole-list", error=_unhashable,
                    en="With `{call}`, your function stops with a `TypeError`: it looks up the whole list `parts` in "
                       "the dict, and a list cannot be a key. Which name holds the part of this round of the "
                       "for-loop?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: je functie zoekt de hele lijst `parts` op "
                       "in de dict, en een lijst kan geen key zijn. Welke naam bevat het deel van deze ronde van de "
                       "for-loop?"),
            Mistake("swapped", wrong=_MI_SWAPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function keeps the parts that the "
                       "decision does fill in. Which way round should the comparison go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie houdt de delen die het besluit "
                       "wel invult. Welke kant moet de vergelijking op?"),
            Mistake("name", wrong=_MI_NAME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition compares the name of the "
                       "part with `\"\"`, and a name is never empty. What does `decision` hold for this part?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde vergelijkt de naam van het "
                       "deel met `\"\"`, en een naam is nooit leeg. Wat bevat `decision` bij dit deel?"),
            Mistake("in-dict", wrong=_MI_IN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: every part is a key of the decision, "
                       "even an empty one, so your condition is always `True`. How do you look at what the decision "
                       "says for the part?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: elk deel is een key van het besluit, ook "
                       "een leeg deel, dus is je voorwaarde altijd `True`. Hoe kijk je naar wat het besluit bij het "
                       "deel zegt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `decision` leaves `part` empty.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `decision` het deel `part` leeg "
                            "laat."},
            "arguments": _args_text("decision, parts", {"en": "a decision and a list of parts",
                                                       "nl": "een besluit en een lijst met delen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "`decision` leaves `part` empty?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als "
                            "`decision` het deel `part` leeg laat?"},
            "almost": {"en": "Right for a decision that leaves everything empty, or nothing. But `{call}` gives "
                             "`{got}`, and it should give `{want}`. Does your condition look at the part of this "
                             "round of the for-loop?",
                       "nl": "Goed voor een besluit dat alles leeg laat, of niets. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn. Kijkt je voorwaarde naar het deel van deze ronde van de "
                             "for-loop?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which decision gives every part?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk besluit geeft elk deel?"},
        },
    ),
    "reclaim": FunctionBox(
        name="reclaim",
        function="reclaim",
        start=_RC_START,
        solution=_RC,
        visible=[(8000, 10000, 0), (8000, 10000, 10000)],
        hidden=[(8000, 10000, 9600), (9000, 12000, 6000), (4000, 5000, 4950), (6000, 7500, 7000),
                (8000, 10000, 12000), (100, 4, 1)],
        show=_shown,
        first=[_DOTS],
        picture=reclaim_picture,
        mistakes=[
            Mistake("unknown", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: it uses a name that it does not "
                       "have. Which names does it have: `benefit`, `costs`, `paid` and `unpaid`?",
                    nl="Met `{call}` stopt je functie met een `NameError`: je functie gebruikt een naam die je "
                       "functie niet heeft. Welke namen heeft je functie: `benefit`, `costs`, `paid` en `unpaid`?"),
            Mistake("unpaid", wrong=_RC_UNPAID,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives back the unpaid "
                       "costs, not a share of the benefit. Which share of `benefit` matches the unpaid share of "
                       "`costs`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft de onbetaalde kosten "
                       "terug, niet een deel van de toeslag. Welk deel van `benefit` past bij het onbetaalde deel van "
                       "`costs`?"),
            Mistake("kept", wrong=_RC_KEPT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the part of the "
                       "benefit that the parent may keep, for the costs that were paid. Which part goes back?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het deel van de toeslag "
                       "dat de ouder mag houden, voor de kosten die betaald zijn. Welk deel gaat terug?"),
            Mistake("share", wrong=_RC_SHARE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the unpaid share of "
                       "the costs, a number from 0 to 1, and not an amount in euros. What do you multiply it by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het onbetaalde deel van "
                       "de kosten, een getal van 0 tot 1, en geen bedrag in euro. Waarmee vermenigvuldig je het?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of `benefit` that matches the share of `costs` that is "
                            "`unpaid`.",
                      "nl": "Vervang de `...` door het deel van `benefit` dat past bij het deel van `costs` dat "
                            "`unpaid` is."},
            "arguments": _args_text("benefit, costs, paid", {"en": "a benefit, the costs and the part paid",
                                                            "nl": "een toeslag, de kosten en het betaalde deel"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function multiply "
                            "`benefit` by the unpaid share of `costs`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vermenigvuldigt je functie `benefit` "
                            "met het onbetaalde deel van `costs`?"},
            "almost": {"en": "Right when the parent paid nothing or everything. But `{call}` gives `{got}`, and it "
                             "should give `{want}`. Does your function give back only the share of `benefit` that "
                             "matches the unpaid share of `costs`?",
                       "nl": "Goed als de ouder niets of alles betaalde. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Geeft je functie alleen het deel van `benefit` terug dat past bij het "
                             "onbetaalde deel van `costs`?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how much does parent A pay back by your rule, "
                              "and how much by the rule of before 2019?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel betaalt ouder A terug volgens je "
                              "regel, en hoeveel volgens de regel van voor 2019?"},
        },
    ),
    "to_do": FunctionBox(
        name="to_do",
        function="to_do",
        start=_TD_START,
        solution=_TD,
        visible=[(_REQUIREMENTS, "project lead", 2), (_REQUIREMENTS, "policy", 4)],
        hidden=[(_REQUIREMENTS, "lawyer", 1), (_REQUIREMENTS, "developer", 7), (_REQUIREMENTS, "lawyer", 0),
                (_REQUIREMENTS, "project lead", 8), (_REQUIREMENTS, "citizen", 2), (_TWO, "developer", 6)],
        show=_shown,
        first=[_DOTS],
        picture=to_do_picture,
        mistakes=[
            Mistake("whole-dict", error=_quoted_key("roles"),
                    en="With `{call}`, your function stops with a `KeyError`: it looks up `\"roles\"` in "
                       "`requirements`, the dict of all requirements. Which name holds the dict of the requirement "
                       "of this round?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: je functie zoekt `\"roles\"` op in "
                       "`requirements`, de dict met alle vereisten. Welke naam bevat de dict van het vereiste van "
                       "deze ronde?"),
            Mistake("bare", error=_unknown,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `roles` is a name "
                       "that your function does not have. How do you write a key of a dict as a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `roles` een "
                       "naam die je functie niet heeft. Hoe schrijf je een key van een dict als stuk tekst?"),
            Mistake("keys", wrong=_TD_KEYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition looks for the role among "
                       "the phases, and the phase among the roles. Which key holds the roles?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde zoekt de rol tussen de "
                       "fasen, en de fase tussen de rollen. Welke key bevat de rollen?"),
            Mistake("not-phase", wrong=_TD_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your condition holds when the phase is "
                       "not one of the phases of the requirement. Which way round should it go?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je voorwaarde geldt als de fase niet bij "
                       "de fasen van het vereiste hoort. Welke kant moet het op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition that is `True` when `role` is one of the roles of "
                            "`requirement` and `phase` one of its phases.",
                      "nl": "Vervang de `...` door een voorwaarde die `True` is als `role` een van de rollen van "
                            "`requirement` is en `phase` een van de fasen."},
            "arguments": _args_text("requirements, role, phase",
                                    {"en": "a dict of requirements, a role and a phase",
                                     "nl": "een dict met vereisten, een rol en een fase"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your condition `True` when "
                            "`role` is one of the roles of `requirement` and `phase` one of its phases?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je voorwaarde `True` als `role` "
                            "een van de rollen van `requirement` is en `phase` een van de fasen?"},
            "almost": {"en": "Right where each requirement fits the role and the phase both, or neither. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask that the "
                             "role and the phase both fit?",
                       "nl": "Goed waar elk vereiste bij de rol en de fase allebei past, of bij geen van beide. "
                             "Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde dat de rol "
                             "en de fase allebei passen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in which phase does a developer have the "
                              "most to do?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in welke fase heeft een ontwikkelaar het "
                              "meest te doen?"},
        },
    ),
}

REQUIRED = ["missing", "reclaim", "to_do", "basis"]

CASES = [
    ("missing", _MI_START, "empty", None),
    ("missing", "", "empty", None),
    ("missing", _MI, "correct", None),
    ("missing", _mi('len(decision[part]) == 0'), "correct", None),
    ("missing", _mi('not decision[part]'), "correct", None),
    ("missing", _MI_RULE, "almost", None),
    ("missing", _MI_SWAPPED, "wrong", "swapped"),
    ("missing", _MI_NAME, "wrong", "name"),
    ("missing", _mi('decision == ""'), "wrong", "name"),
    ("missing", _MI_IN, "wrong", "in-dict"),
    ("missing", _mi('decision[part] == "" or part == "facts"'), "wrong", None),
    ("missing", _MI_QUOTED, "error", "quoted"),
    ("missing", _MI_LIST, "error", "whole-list"),
    ("missing", _mi('decision[part] == ""))'), "error", None),
    ("missing", _MI.replace("def missing(decision, parts):", "def missing(decision):"), "error", "arguments"),
    ("missing", _MI.replace("    return gaps\n", "    if parts == []:\n        return gaps\n"), "wrong", "unreached"),
    ("missing", _MI.replace("    return gaps\n", "    answer = gaps\n"), "wrong", "no-return"),
    ("missing", _MI.replace("    return gaps\n", "    print(gaps)\n"), "wrong", "prints"),
    ("missing", _MI + "    more = ...\n", "wrong", "dots-left"),
    ("missing", "x = 1\n", "wrong", "no-function"),
    ("reclaim", _RC_START, "empty", None),
    ("reclaim", "", "empty", None),
    ("reclaim", _RC, "correct", None),
    ("reclaim", _rc("benefit * (costs - paid) / costs"), "correct", None),
    ("reclaim", _rc("unpaid / costs * benefit"), "correct", None),
    ("reclaim", _RC_ALL, "almost", None),
    ("reclaim", _rc("benefit - paid"), "almost", None),
    ("reclaim", _RC_UNPAID, "wrong", "unpaid"),
    ("reclaim", _RC_KEPT, "wrong", "kept"),
    ("reclaim", _RC_SHARE, "wrong", "share"),
    ("reclaim", _rc("benefit * unpaid / costs + 1"), "wrong", None),
    ("reclaim", _RC_COST, "error", "unknown"),
    ("reclaim", _rc("benefit * unpaid / costs)"), "error", None),
    ("reclaim", _RC.replace("def reclaim(benefit, costs, paid):", "def reclaim(benefit, costs):"), "error",
     "arguments"),
    ("reclaim", _RC.replace(_RC_RETURN, "    if benefit == 0:\n    " + _RC_RETURN), "wrong", "unreached"),
    ("reclaim", _RC.replace(_RC_RETURN, "    answer = benefit * unpaid / costs\n").replace(
        "        return 0\n", "        answer = 0\n"), "wrong", "no-return"),
    ("reclaim", _RC.replace(_RC_RETURN, "    print(benefit * unpaid / costs)\n").replace(
        "        return 0\n", "        print(0)\n"), "wrong", "prints"),
    ("reclaim", _RC + "    more = ...\n", "wrong", "dots-left"),
    ("reclaim", "x = 1\n", "wrong", "no-function"),
    ("to_do", _TD_START, "empty", None),
    ("to_do", "", "empty", None),
    ("to_do", _TD, "correct", None),
    ("to_do", _td('phase in requirement["phases"] and role in requirement["roles"]'), "correct", None),
    ("to_do", _td('role in requirements[name]["roles"] and phase in requirements[name]["phases"]'), "correct",
     None),
    ("to_do", _TD_OR, "almost", None),
    ("to_do", _TD_ROLE, "almost", None),
    ("to_do", _td('phase in requirement["phases"]'), "almost", None),
    ("to_do", _TD_KEYS, "wrong", "keys"),
    ("to_do", _TD_NOT, "wrong", "not-phase"),
    ("to_do", _td('role not in requirement["roles"] and phase in requirement["phases"]'), "wrong", None),
    ("to_do", _TD_DICT, "error", "whole-dict"),
    ("to_do", _TD_BARE, "error", "bare"),
    ("to_do", _td('role in requirement["roles"] and phase in requirement["phases"])'), "error", None),
    ("to_do", _TD.replace("def to_do(requirements, role, phase):", "def to_do(requirements, role):"), "error",
     "arguments"),
    ("to_do", _TD.replace("    return names\n", "    if phase == 99:\n        return names\n"), "wrong", "unreached"),
    ("to_do", _TD.replace("    return names\n", "    answer = names\n"), "wrong", "no-return"),
    ("to_do", _TD.replace("    return names\n", "    print(names)\n"), "wrong", "prints"),
    ("to_do", _TD + "    more = ...\n", "wrong", "dots-left"),
    ("to_do", "x = 1\n", "wrong", "no-function"),
]
