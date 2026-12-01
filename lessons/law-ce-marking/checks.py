"""Checks of the lesson law-ce-marking: presumed says whether a requirement is presumed met through the standards a
provider followed, who_checks says who must carry out the conformity assessment of a high-risk system in an area of
use, and next_step gives the step a provider must take next on the way to the CE marking.

Sources, read on 1 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, with the changes of the Digital Omnibus on AI, on the AI Act Service Desk of the European
Commission; Article 47 and Annex VI as in the official version of 13 June 2024.
- The European Commission's page on the New Legislative Framework (no date shown): "Adopted in 2008, the new
  legislative framework aims to improve the internal market for goods"; "It also clarifies the use of CE marking and
  creates a toolbox of measures for use in product legislation."; of Decision 768/2008: "In effect, it is a template
  for future product harmonisation legislation".
- The European Commission's page on harmonized standards: "It is created following a request from the European
  Commission" to a European standards organization; the references "must be published in the Official Journal of the
  European Union (OJEU)."; "The use of these standards remains voluntary."; manufacturers "are free to choose another
  technical solution to demonstrate compliance with the mandatory legal requirements."
- AI Act, Article 40(1), in full: high-risk AI systems or general-purpose AI models that conform to harmonized
  standards or parts of them "the references of which have been published in the Official Journal of the European
  Union" "in accordance with Regulation (EU) No 1025/2012" "shall be presumed to be in conformity with the
  requirements set out in Section 2 of this Chapter" or with the obligations of Chapter V, Sections 2 and 3, "to the
  extent that those standards cover those requirements or obligations." Article 41(3) gives the same presumption for
  common specifications, which the Commission may adopt by implementing acts.
- AI Act, the requirements of Chapter III, Section 2, by the titles of Articles 9 to 15 (artificialintelligenceact.eu,
  the text as published in the Official Journal): Risk Management System; Data and Data Governance; Technical
  Documentation; Record-Keeping; Transparency and Provision of Information to Deployers; Human Oversight; Accuracy,
  Robustness and Cybersecurity. The course shortens them to risks, data, documentation, logs, information, oversight
  and robustness.
- AI Act, Article 3: (20) "'conformity assessment' means the process of demonstrating whether the requirements set out
  in Chapter III, Section 2" "relating to a high-risk AI system have been fulfilled;"; (22) "'notified body' means a
  conformity assessment body notified in accordance with this Regulation" "and other relevant Union harmonisation
  legislation;"; (21) a conformity assessment body "performs third-party conformity assessment activities," "including
  testing, certification and inspection;"; (24) "'CE marking' means a marking by which a provider indicates that an AI
  system is in conformity with the requirements" "set out in Chapter III, Section 2 and other applicable Union
  harmonisation legislation providing for its affixing;".
- AI Act, Article 43. (1) For the systems of Annex III, point 1 (biometrics), where the provider applied harmonized
  standards or common specifications, "the provider shall opt for one of the following conformity assessment
  procedures based on:" "(a) the internal control referred to in Annex VI; or" "(b) the assessment of the quality
  management system and the assessment of the technical documentation, with the involvement of a notified body,
  referred to in Annex VII."; Annex VII applies when no such standards exist and common specifications are not
  available, or when the provider applied them not at all or only in part. (2) For Annex III, points 2 to 8,
  "providers shall follow the conformity assessment procedure based on internal control as referred to in Annex VI"
  "which does not provide for the involvement of a notified body." (3) For the systems of Annex I, Section A, "the
  provider of the system shall follow the relevant conformity assessment procedure" "as required in accordance with the
  relevant Union harmonisation legislation." (4) A system that changes substantially after its assessment, beyond the
  changes planned in advance, needs a new conformity assessment.
- AI Act, Annex III, the areas of points 1 to 8: "Biometrics, in so far as their use is permitted under relevant Union
  or national law:"; "Critical infrastructure"; "Education and vocational training:"; "Employment, workers' management
  and access to self-employment:"; "Access to and enjoyment of essential private services and essential public services
  and benefits:"; "Law enforcement, ..."; "Migration, asylum and border control management, ..."; "Administration of
  justice and democratic processes:".
- AI Act, Annex I, Section A, among others the acts "on the safety of toys" (Directive 2009/48/EC) and "on medical
  devices" (Regulation (EU) 2017/745).
- AI Act, Annex VI, "Conformity assessment procedure based on internal control": "The provider verifies that the
  established quality management system is in compliance with the requirements of Article 17."; it also examines the
  technical documentation.
- AI Act, Article 16, what providers of high-risk systems shall do: (f) "ensure that the high-risk AI system undergoes
  the relevant conformity assessment procedure as referred to in Article 43," "prior to its being placed on the market
  or put into service;"; (g) "draw up an EU declaration of conformity in accordance with Article 47;"; (h) "affix the
  CE marking to the high-risk AI system" "to indicate conformity with this Regulation" "in accordance with Article
  48;"; (i) "comply with the registration obligations referred to in Article 49(1);".
- AI Act, Article 47: "By drawing up the EU declaration of conformity, the provider shall assume responsibility" "for
  compliance with the requirements set out in Section 2."; the provider shall "keep it at the disposal of the national
  competent authorities for 10 years" "after the high-risk AI system has been placed on the market or put into
  service."
- AI Act, Article 48: "The CE marking shall be affixed visibly, legibly and indelibly for high-risk AI systems."; "Where
  applicable, the CE marking shall be followed by the identification number of the notified body" "responsible for the
  conformity assessment procedures set out in Article 43."
- The days from which the rules for high-risk systems apply after the Digital Omnibus, 2 December 2027 for Annex III
  and 2 August 2028 for Annex I, and CEN, CENELEC and JTC 21, as in rai-dual-use-and-frameworks and
  law-hard-and-soft-law.

The seven short names of the requirements, the three standards A, B and C with what they cover and whether they are
cited, the eight short names of the areas, the four steps and the four systems with what their providers did are made
up by the course; the steps leave out others, such as the quality management system and the registration in an EU
database. Everything that comes from the learner's code and goes into a picture is shown as fixed labels or passed
through html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-ce-marking"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def presumed(requirement, standards):
    for name, cited, covers in standards:
        if cited and requirement in covers:
            return True
    return False


def who_checks(area, standards_in_full):
    if area == "biometrics" and not standards_in_full:
        return "notified body"
    return "provider"


def next_step(steps, done):
    for k in range(len(steps)):
        if k >= len(done) or done[k] != steps[k]:
            return steps[k]
    return "market"


# The requirements for high-risk systems, Articles 9 to 15 of the AI Act, by the course's short names: managing risks,
# data, technical documentation, logs (record-keeping), information for deployers, oversight by people, and accuracy,
# robustness and cybersecurity.
REQUIREMENTS = ["risks", "data", "documentation", "logs", "information", "oversight", "robustness"]
# Three standards a provider followed: name, whether the reference is cited in the Official Journal, and which
# requirements the standard covers. Made up by the course.
STANDARDS = [["A", True, ["risks"]], ["B", True, ["data", "logs"]], ["C", False, ["oversight", "robustness"]]]
# The eight areas of high-risk uses in the AI Act, by the course's short names.
AREAS = ["biometrics", "infrastructure", "education", "employment", "services", "law enforcement", "migration",
         "justice"]
# The steps before a high-risk system may go on the market, in their order, simplified by the course.
STEPS = ["documentation", "assessment", "declaration", "CE marking"]
# Four made-up systems, each with the steps its provider took, in the order the provider took them.
SYSTEMS = {
    "exam grader": [],
    "CV sorter": ["documentation", "assessment"],
    "loan checker": ["documentation", "assessment", "CE marking", "declaration"],
    "benefits checker": ["documentation", "assessment", "declaration", "CE marking"],
}


def numbers() -> dict:
    """The numbers the lesson's text names."""
    yes = [r for r in REQUIREMENTS if presumed(r, STANDARDS)]
    table = {a: {s: who_checks(a, s) for s in (True, False)} for a in AREAS}
    return {
        "presumed": yes,
        "still": [r for r in REQUIREMENTS if r not in yes],
        "uncited": [r for r in REQUIREMENTS if r not in yes and any(r in c for _, _, c in STANDARDS)],
        "bodies": sum(v == "notified body" for row in table.values() for v in row.values()),
        "cells": 2 * len(AREAS),
        "next": {name: next_step(STEPS, done) for name, done in SYSTEMS.items()},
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
        "title": "From law to market",
        "caption": "the New Legislative Framework, as the AI Act uses it for high-risk systems",
        "law": ("EU law", "essential requirements: what"),
        "standards": ("harmonized standards", "CEN and CENELEC: how"),
        "presumed": ("cited in the Official Journal and", "followed: presumed to comply"),
        "assessment": ("conformity assessment", "before the market"),
        "who": ("the provider itself: internal control,", "or a notified body: a third party"),
        "declaration": ("EU declaration of conformity", "the provider takes responsibility"),
        "kept": ("kept for 10 years", "for the authorities"),
        "marking": ("CE marking", "visible, legible, indelible"),
        "number": ("+ the number of the notified body,", "if one took part"),
        "market": "on the EU market",
        "alt": "A column of steps from top to bottom, joined by arrows. First, an EU law sets the essential "
               "requirements: what a product must do. Beside it, harmonized standards, written by CEN and CENELEC, "
               "say how; when their references are cited in the Official Journal and a product follows them, it is "
               "presumed to comply. Then the conformity assessment before the market: by the provider itself, "
               "through internal control, or by a notified body, a third party. Then the EU declaration of "
               "conformity, by which the provider takes responsibility, kept for 10 years for the authorities. Then "
               "the CE marking, visible, legible and indelible, followed by the number of the notified body if one "
               "took part. Last, the product is on the EU market.",
    },
    "nl": {
        "title": "Van wet naar markt",
        "caption": "het New Legislative Framework, zoals de AI Act het gebruikt voor systemen met een hoog risico",
        "law": ("EU-wet", "essentiële eisen: wat"),
        "standards": ("geharmoniseerde normen", "CEN en CENELEC: hoe"),
        "presumed": ("vermeld in het Publicatieblad en", "gevolgd: vermoeden van conformiteit"),
        "assessment": ("conformiteitsbeoordeling", "voordat het systeem op de markt komt"),
        "who": ("de aanbieder zelf: interne controle,", "of een aangemelde instantie: een derde partij"),
        "declaration": ("EU-conformiteitsverklaring", "de aanbieder neemt de verantwoordelijkheid"),
        "kept": ("10 jaar bewaard", "voor de autoriteiten"),
        "marking": ("CE-markering", "zichtbaar, leesbaar, onuitwisbaar"),
        "number": ("+ het nummer van de aangemelde", "instantie, als er een meedeed"),
        "market": "op de Europese markt",
        "alt": "Een kolom met stappen van boven naar beneden, verbonden door pijlen. Eerst stelt een EU-wet de "
               "essentiële eisen: wat een product moet doen. Ernaast geharmoniseerde normen, geschreven door CEN en "
               "CENELEC, met hoe; staat de verwijzing naar een norm in het Publicatieblad en volgt een product de "
               "norm, dan wordt aangenomen dat het product aan de eisen voldoet. Daarna de conformiteitsbeoordeling "
               "voordat het systeem op de markt komt: door de aanbieder zelf, met interne controle, of door een "
               "aangemelde instantie, een derde partij. Daarna de EU-conformiteitsverklaring, waarmee de aanbieder "
               "de verantwoordelijkheid neemt, 10 jaar bewaard voor de autoriteiten. Daarna de CE-markering, "
               "zichtbaar, leesbaar en onuitwisbaar, met het nummer van de aangemelde instantie als er een meedeed. "
               "Tot slot staat het product op de Europese markt.",
    },
}


def _arrow(x1: float, y1: float, x2: float, y2: float, stroke: str) -> str:
    """A line from (x1, y1) to (x2, y2) with a head at the end; only straight down or straight left."""
    if x1 == x2:
        head = f"{x2 - 3:.1f},{y2 - 4:.1f} {x2 + 3:.1f},{y2 - 4:.1f} {x2:.1f},{y2:.1f}"
        end = (x2, y2 - 4)
    else:
        head = f"{x2 + 4:.1f},{y2 - 3:.1f} {x2 + 4:.1f},{y2 + 3:.1f} {x2:.1f},{y2:.1f}"
        end = (x2 + 4, y2)
    return _line(x1, y1, end[0], end[1], stroke, 1.2) + f'<polygon points="{head}" style="fill:{stroke}"/>'


_LX, _LW, _RX = 8.0, 150.0, 172.0   # the column of steps, its width, and where the notes beside it start


def idea_picture(lang: str) -> str:
    """The New Legislative Framework as a column of steps from the law to the market, with the harmonized standards
    and the notes beside it: ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    mid = _LX + _LW / 2
    parts = [_t(8, 12, w["title"], 7.2, 700, ink), _t(8, 22, w["caption"], 6.2, 500, ink2)]

    def box(x: float, y: float, h: float, lines: tuple, width: float = _LW, left: float = 6.0) -> list:
        out = [_rect(x, y, width, h, "none", ink3, rx=3), _t(x + left, y + 12, lines[0], 6.5, 700, ink)]
        if len(lines) > 1:
            out.append(_t(x + left, y + 23, lines[1], 5.9, 500, ink2))
        return out

    def note(y: float, lines: tuple) -> list:
        return [_t(_RX, y + 12, lines[0], 5.9, 500, ink2), _t(_RX, y + 23, lines[1], 5.9, 500, ink2)]

    rows = (32.0, 96.0, 142.0, 188.0, 234.0)
    parts += box(_LX, rows[0], 30, w["law"]) + box(_RX, rows[0], 30, w["standards"])
    parts.append(_arrow(_RX, rows[0] + 15, _LX + _LW, rows[0] + 15, ink))
    parts += [_t(_RX, rows[0] + 41, w["presumed"][0], 5.9, 500, ink2),
              _t(_RX, rows[0] + 51, w["presumed"][1], 5.9, 600, ink)]
    parts += box(_LX, rows[1], 30, w["assessment"]) + note(rows[1], w["who"])
    parts += box(_LX, rows[2], 30, w["declaration"]) + note(rows[2], w["kept"])
    parts += box(_LX, rows[3], 30, w["marking"], left=40.0) + note(rows[3], w["number"])
    parts.append(_t(_LX + 8, rows[3] + 21, "CE", 15.0, 700, ink))
    parts += box(_LX, rows[4], 20, (w["market"],))
    for top, bottom in zip(rows, rows[1:]):
        parts.append(_arrow(mid, top + 30, mid, bottom, ink))
    return _svg(rows[4] + 28, w["alt"], parts)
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

REQ_NAMES = {
    "en": {r: r for r in REQUIREMENTS},
    "nl": {"risks": "risico's", "data": "data", "documentation": "documentatie", "logs": "logs",
           "information": "informatie", "oversight": "toezicht", "robustness": "robuustheid"},
}
AREA_NAMES = {
    "en": {a: a for a in AREAS},
    "nl": {"biometrics": "biometrie", "infrastructure": "infrastructuur", "education": "onderwijs",
           "employment": "werk", "services": "diensten", "law enforcement": "rechtshandhaving",
           "migration": "migratie", "justice": "rechtspraak"},
}
STEP_NAMES = {
    "en": {s: s for s in STEPS} | {"market": "market"},
    "nl": {"documentation": "documentatie", "assessment": "beoordeling", "declaration": "verklaring",
           "CE marking": "CE-markering", "market": "markt"},
}
SYSTEM_NAMES = {
    "en": {s: s for s in SYSTEMS},
    "nl": {"exam grader": "examenbeoordelaar", "CV sorter": "cv-sorteerder", "loan checker": "leningcontrole",
           "benefits checker": "uitkeringscontrole"},
}

YOURS_TEXT = {
    "en": {
        "presumed": {
            "title": "Your presumed() for seven requirements",
            "intro": "Each requirement with the standards that cover it, and what your `presumed` says about it. A "
                     "filled dot is a standard cited in the Official Journal, an open dot one that is not. The "
                     "standards are made up by the course.",
            "none": "Your `presumed` does not give `True` or `False` for each requirement yet, so there is nothing "
                    "to draw.",
            "right": "Right: 3 of the 7 requirements are presumed met, through A and B. Standard C covers oversight "
                     "and robustness, but it is not cited, so for those the provider has to show it another way, as "
                     "for documentation and information. How could a provider show that a system meets a "
                     "requirement without a standard?",
            "uncited": "Your `presumed` counts standard C too, which is not cited in the Official Journal. What does "
                       "a standard need before following it gives a presumption?",
            "any": "Your `presumed` says yes to every requirement as soon as the provider followed one cited "
                   "standard, whatever that standard covers. Which two things must both hold?",
            "off": "Some of your answers differ from the course's, drawn in the color of a mistake beside a dashed "
                   "box with the course's answer. Which standards cover each requirement, and which are cited?",
            "elsewhere": "Right for the seven requirements, but not on the other cases of the check. What does the "
                         "check say?",
        },
        "who_checks": {
            "title": "Your who_checks() for eight areas",
            "intro": "For each area of high-risk use, who your `who_checks` says must carry out the conformity "
                     "assessment: when the provider followed harmonized standards in full, and when not. The short "
                     "names of the areas are the course's.",
            "none": "Your `who_checks` does not give `\"provider\"` or `\"notified body\"` in each case yet, so "
                    "there is nothing to draw.",
            "right": "Right: a notified body in 1 of the 16 cases, biometrics without standards followed in full. In "
                     "the other 15, the provider checks the system itself. Who then checks a hiring tool before it "
                     "reaches the people it judges?",
            "biometrics": "Your `who_checks` sends biometrics to a notified body even when the provider followed "
                          "harmonized standards in full. What may the provider choose in that case?",
            "or": "Your `who_checks` sends a system to a notified body when the area is biometrics or the standards "
                  "were not followed in full, so most areas get one. Must both hold, or one of the two?",
            "standards": "Your `who_checks` looks only at the standards, whatever the area. For which area does the "
                         "AI Act ask for a notified body?",
            "flipped": "Your `who_checks` sends biometrics to a notified body exactly when the provider did follow "
                       "the standards in full. In which case is the outside check needed?",
            "off": "Some of your dots differ from the course's, drawn in the color of a mistake beside a dashed ring "
                   "where the course puts them. Who checks in each area?",
            "elsewhere": "Right for the eight areas, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "next_step": {
            "title": "Your next_step() for four systems",
            "intro": "The steps that each provider took, in the order taken, and the step that your `next_step` "
                     "says comes next. The systems are made up by the course.",
            "none": "Your `next_step` does not give one of the steps, or `\"market\"`, for each system yet, so there "
                    "is nothing to draw.",
            "right": "Right: only the benefits checker may go on the market. The loan checker took all four steps, "
                     "but put the CE marking on before the declaration, so the declaration comes next. What does a "
                     "CE marking claim before anyone has taken responsibility?",
            "order": "Your `next_step` lets the loan checker on the market, though its provider put the CE marking "
                     "on before drawing up the declaration. Does a step count when it came before a step that "
                     "belongs in front of it?",
            "flipped": "Your `next_step` gives a step that the provider already took. Which step should it give: "
                       "one that was done, or the first that was not?",
            "off": "Some of your next steps differ from the course's, drawn in the color of a mistake beside a "
                   "dashed box with the course's answer. Which step is the first one not done in its place?",
            "elsewhere": "Right for the four systems, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"presumed": "your presumed()", "who_checks": "your who_checks()", "next_step": "your next_step()"},
        "standards": "standards",
        "cited": ("cited", "not cited"),
        "verdict": ("presumed", "to show"),
        "count": "{n} of 7 presumed met",
        "full": ("standards in full", "not in full"),
        "who": ("provider", "notified body"),
        "bodies": "a notified body in {n} of 16 cases",
        "next": "next: {s}",
        "none_yet": "no step taken yet",
        "ready": "{n} of 4 may go on the market",
        "alt_presumed": "your presumed gives: {rows}",
        "alt_who": "your who_checks gives: {rows}",
        "alt_next": "your next_step gives: {rows}",
    },
    "nl": {
        "presumed": {
            "title": "Je presumed() voor zeven eisen",
            "intro": "Elke eis met de normen die de eis dekken, en wat je `presumed` erover zegt. Een gevulde stip is "
                     "een norm met een vermelding in het Publicatieblad, een open stip een norm zonder vermelding. De "
                     "normen zijn verzonnen door de course.",
            "none": "Je `presumed` geeft nog niet bij elke eis `True` of `False`, dus er is niets te tekenen.",
            "right": "Goed: bij 3 van de 7 eisen geldt het vermoeden, via A en B. Norm C dekt toezicht en "
                     "robuustheid, maar staat niet in het Publicatieblad. Toezicht en robuustheid moet de aanbieder "
                     "dus op een andere manier aantonen, net als documentatie en informatie. Hoe kan een aanbieder "
                     "zonder norm laten zien dat een systeem aan een eis voldoet?",
            "uncited": "Je `presumed` telt ook norm C mee, zonder vermelding in het Publicatieblad. Wat heeft een "
                       "norm nodig voordat het volgen van de norm een vermoeden geeft?",
            "any": "Je `presumed` zegt ja tegen elke eis zodra de aanbieder één vermelde norm volgde, wat de norm "
                   "ook dekt. Welke twee dingen moeten allebei gelden?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, naast een "
                   "gestreept vak met het antwoord van de course. Welke normen dekken elke eis, en welke normen "
                   "staan in het Publicatieblad?",
            "elsewhere": "Goed voor de zeven eisen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "who_checks": {
            "title": "Je who_checks() voor acht gebieden",
            "intro": "Bij elk gebied met een hoog risico wie volgens je `who_checks` de conformiteitsbeoordeling "
                     "moet doen: als de aanbieder geharmoniseerde normen volledig volgde, en als dat niet zo is. De "
                     "korte namen van de gebieden komen van de course.",
            "none": "Je `who_checks` geeft nog niet in elk geval `\"provider\"` of `\"notified body\"`, dus er is "
                    "niets te tekenen.",
            "right": "Goed: een aangemelde instantie in 1 van de 16 gevallen, biometrie zonder volledig gevolgde "
                     "normen. In de andere 15 controleert de aanbieder het systeem zelf. Wie controleert dan een tool "
                     "voor werving, voordat de tool sollicitanten beoordeelt?",
            "biometrics": "Je `who_checks` stuurt biometrie ook naar een aangemelde instantie als de aanbieder "
                          "geharmoniseerde normen volledig volgde. Wat mag de aanbieder in dat geval kiezen?",
            "or": "Je `who_checks` stuurt een systeem naar een aangemelde instantie als het gebied biometrie is of "
                  "als de normen niet volledig gevolgd zijn, zodat de meeste gebieden een instantie krijgen. Moeten "
                  "allebei gelden, of een van de twee?",
            "standards": "Je `who_checks` kijkt alleen naar de normen, wat het gebied ook is. Bij welk gebied vraagt "
                         "de AI Act om een aangemelde instantie?",
            "flipped": "Je `who_checks` stuurt biometrie juist naar een aangemelde instantie als de aanbieder de "
                       "normen wel volledig volgde. In welk geval is de controle van buiten nodig?",
            "off": "Sommige stippen wijken af van de course: getekend in de kleur van een fout, naast een gestreepte "
                   "ring waar de course de stip zet. Wie controleert in elk gebied?",
            "elsewhere": "Goed voor de acht gebieden, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "next_step": {
            "title": "Je next_step() voor vier systemen",
            "intro": "De stappen die elke aanbieder zette, in de volgorde van zetten, en de stap die volgens je "
                     "`next_step` de volgende is. De systemen zijn verzonnen door de course.",
            "none": "Je `next_step` geeft nog niet bij elk systeem een van de stappen, of `\"market\"`, dus er is "
                    "niets te tekenen.",
            "right": "Goed: alleen de uitkeringscontrole mag op de markt. De leningcontrole zette alle vier de "
                     "stappen, maar plaatste de CE-markering eerder dan de verklaring, zodat de verklaring de "
                     "volgende stap is. Wat beweert een CE-markering zolang nog niemand de verantwoordelijkheid heeft "
                     "genomen?",
            "order": "Je `next_step` laat de leningcontrole op de markt, terwijl de aanbieder de CE-markering "
                     "plaatste voordat de verklaring er was. Telt een stap als een stap van eerder in de rij pas "
                     "later kwam?",
            "flipped": "Je `next_step` geeft een stap die de aanbieder al zette. Welke stap hoort je functie te "
                       "geven: een stap die gedaan is, of de eerste stap die nog niet gedaan is?",
            "off": "Sommige volgende stappen wijken af van de course: getekend in de kleur van een fout, naast een "
                   "gestreept vak met het antwoord van de course. Welke stap is de eerste stap die niet op de eigen "
                   "plek gedaan is?",
            "elsewhere": "Goed voor de vier systemen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"presumed": "je presumed()", "who_checks": "je who_checks()", "next_step": "je next_step()"},
        "standards": "normen",
        "cited": ("vermeld", "niet vermeld"),
        "verdict": ("vermoeden", "aantonen"),
        "count": "{n} van de 7 met vermoeden",
        "full": ("normen volledig", "niet volledig"),
        "who": ("aanbieder", "aangemelde instantie"),
        "bodies": "een aangemelde instantie in {n} van de 16 gevallen",
        "next": "volgende: {s}",
        "none_yet": "nog geen stap gezet",
        "ready": "{n} van de 4 mogen op de markt",
        "alt_presumed": "je presumed geeft: {rows}",
        "alt_who": "je who_checks geeft: {rows}",
        "alt_next": "je next_step geeft: {rows}",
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
    return got == [make(*a) for a in args]


_SX = (132.0, 164.0, 196.0)   # the columns of the standards A, B and C
_VX = 222.0                   # where the answers start


def presumed_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["presumed"]
    fn = _fn(seen)
    args = [(r, copy.deepcopy(STANDARDS)) for r in REQUIREMENTS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(type(g) is bool for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [presumed(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["presumed"], 6.3, 700, loss if off else pred, "end")]
    parts += [_t(_SX[1], 18, words_["standards"], 5.8, 700, ink, "middle"),
              _line(_SX[0] - 12, 21, _SX[2] + 12, 21, ink3, 0.6)]
    for x, (name, cited, _) in zip(_SX, STANDARDS):
        parts += [_t(x, 29, name, 6.0, 700, ink, "middle"),
                  _t(x, 37, words_["cited"][0 if cited else 1], 4.6, 500, ink2, "middle")]
    rows, y = [], 38.0
    for req, g, c in zip(REQUIREMENTS, got, want):
        y += 14
        name = REQ_NAMES[lang][req]
        parts += [_t(8, y + 2, name, 5.9, 600, ink), _line(8, y + 6, 322, y + 6, ink3, 0.4)]
        for x, (_, cited, covers) in zip(_SX, STANDARDS):
            if req in covers:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" style="fill:{ink if cited else "none"};'
                             f'stroke:{ink};stroke-width:1"/>')
        color = pred if g == c else loss
        label = words_["verdict"][0 if g else 1]
        parts += [_rect(_VX, y - 6, 46, 10, "none", color, rx=3), _t(_VX + 23, y + 1.5, label, 5.4, 700, color,
                                                                     "middle")]
        if g != c:
            parts += [_rect(_VX + 52, y - 6, 46, 10, "none", ink, "2 1.5", rx=3),
                      _t(_VX + 75, y + 1.5, words_["verdict"][0 if c else 1], 5.4, 500, ink2, "middle")]
        rows.append(f"{name} {label}")
    y += 20
    parts.append(_t(8, y, words_["count"].format(n=sum(got)), 6.3, 700, loss if off else pred))

    def any_cited(requirement, standards):
        return any(cited for _, cited, _ in standards)

    note = (_note(w["uncited"], _LOSS_UI) if off and _like(got, args, lambda r, s: any(r in cv for _, _, cv in s)) else
            _note(w["any"], _LOSS_UI) if off and _like(got, args, any_cited) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, presumed) else _note(w["right"]))
    alt = words_["alt_presumed"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_WX = (150.0, 190.0, 245.0, 285.0)   # provider and notified body, with standards in full and without


def who_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["who_checks"]
    fn = _fn(seen)
    args = [(a, s) for a in AREAS for s in (True, False)]
    got = _STOPPED if fn is None else _call(lambda: [fn(*a) for a in args])
    if type(got) is not list or not all(g in ("provider", "notified body") for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [who_checks(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 10, words_["yours"]["who_checks"], 6.3, 700, loss if off else pred, "end")]
    for k, head in enumerate(words_["full"]):
        x0, x1 = _WX[2 * k], _WX[2 * k + 1]
        parts += [_t((x0 + x1) / 2, 24, head, 5.8, 700, ink, "middle"), _line(x0 - 14, 27, x1 + 14, 27, ink3, 0.6)]
        for x, label in zip((x0, x1), words_["who"]):
            parts.append(_t(x, 35, label, 4.9, 500, ink2, "middle"))
    rows, y = [], 36.0
    for i, area in enumerate(AREAS):
        y += 13
        name = AREA_NAMES[lang][area]
        parts += [_t(8, y + 2, name, 5.9, 600, ink), _line(8, y + 6, 322, y + 6, ink3, 0.4)]
        answers = []
        for k in range(2):
            g, c = got[2 * i + k], want[2 * i + k]
            gx = _WX[2 * k + (g == "notified body")]
            cx = _WX[2 * k + (c == "notified body")]
            for x in _WX[2 * k: 2 * k + 2]:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" style="fill:none;stroke:{ink3};'
                             f'stroke-width:0.8"/>')
            if g != c:
                parts.append(f'<circle cx="{cx:.1f}" cy="{y:.1f}" r="4.4" style="fill:none;stroke:{ink};'
                             f'stroke-width:1;stroke-dasharray:2 1.5"/>')
            parts.append(f'<circle cx="{gx:.1f}" cy="{y:.1f}" r="3.2" style="fill:{pred if g == c else loss}"/>')
            answers.append(words_["who"][g == "notified body"])
        rows.append(f"{name} {answers[0]}, {answers[1]}")
    y += 20
    parts.append(_t(8, y, words_["bodies"].format(n=got.count("notified body")), 6.3, 700, loss if off else pred))

    def make(cond):
        return lambda a, s: "notified body" if cond(a, s) else "provider"

    note = (_note(w["biometrics"], _LOSS_UI) if off and _like(got, args, make(lambda a, s: a == "biometrics")) else
            _note(w["or"], _LOSS_UI) if off and _like(got, args, make(lambda a, s: a == "biometrics" or not s)) else
            _note(w["standards"], _LOSS_UI) if off and _like(got, args, make(lambda a, s: not s)) else
            _note(w["flipped"], _LOSS_UI) if off and _like(got, args, make(lambda a, s: a == "biometrics" and s)) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, who_checks) else _note(w["right"]))
    alt = words_["alt_who"].format(rows="; ".join(rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_CHIP = 56.0   # the width of a step


def step_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["next_step"]
    fn = _fn(seen)
    args = [(list(STEPS), list(done)) for done in SYSTEMS.values()]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or not all(g in STEPS or g == "market" for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [next_step(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    names_ = STEP_NAMES[lang]
    parts = [_t(322, 10, words_["yours"]["next_step"], 6.3, 700, loss if off else pred, "end")]
    rows, y = [], 12.0
    for (system, done), g, c in zip(SYSTEMS.items(), got, want):
        y += 15
        name = SYSTEM_NAMES[lang][system]
        color = pred if g == c else loss
        parts += [_t(8, y, name, 6.4, 700, ink),
                  _t(322, y, words_["next"].format(s=names_[g]), 6.2, 700, color, "end")]
        y += 5
        x = 8.0
        for step in done:
            parts += [_rect(x, y, _CHIP - 4, 10, "none", ink3, rx=3),
                      _t(x + (_CHIP - 4) / 2, y + 7, names_[step], 5.2, 500, ink2, "middle")]
            x += _CHIP
        if not done:
            parts.append(_t(8, y + 7, words_["none_yet"], 5.4, 500, ink2))
        if g != c:
            parts += [_rect(x, y, _CHIP - 4, 10, "none", ink, "2 1.5", rx=3),
                      _t(x + (_CHIP - 4) / 2, y + 7, names_[c], 5.2, 600, ink, "middle")]
        if g == "market":
            parts += [_rect(292, y - 1, 30, 12, "none", color, rx=2), _t(307, y + 8, "CE", 8.0, 700, color, "middle")]
        y += 12
        rows.append(f"{name} {names_[g]}")
    y += 14
    parts.append(_t(8, y, words_["ready"].format(n=got.count("market")), 6.3, 700, loss if off else pred))

    def in_any_order(steps, done):
        for step in steps:
            if step not in done:
                return step
        return "market"

    def flipped(steps, done):
        for k in range(len(steps)):
            if k >= len(done) or done[k] == steps[k]:
                return steps[k]
        return "market"

    note = (_note(w["order"], _LOSS_UI) if off and _like(got, args, in_any_order) else
            _note(w["flipped"], _LOSS_UI) if off and _like(got, args, flipped) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, next_step) else _note(w["right"]))
    alt = words_["alt_next"].format(rows="; ".join(rows))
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

# exercise 1: presumed, a requirement covered by a followed standard whose reference is cited
def _pr(fill: str) -> str:
    return ("def presumed(requirement, standards):\n    for name, cited, covers in standards:\n"
            f"        if {fill}:\n            return True\n    return False\n")


_PR_START = _pr("...")
_PR = _pr("cited and requirement in covers")
_PR_UNCITED = _pr("requirement in covers")
_PR_OR = _pr("cited or requirement in covers")
_PR_CITED = _pr("cited")
_PR_FLIPPED = _pr("cited and covers in requirement")


# exercise 2: who_checks, a notified body only for biometrics without harmonized standards in full
def _wc(fill: str) -> str:
    return (f"def who_checks(area, standards_in_full):\n    if {fill}:\n        return \"notified body\"\n"
            "    return \"provider\"\n")


_WC_START = _wc("...")
_WC = _wc("area == \"biometrics\" and not standards_in_full")
_WC_BIOMETRICS = _wc("area == \"biometrics\"")
_WC_OR = _wc("area == \"biometrics\" or not standards_in_full")
_WC_STANDARDS = _wc("not standards_in_full")
_WC_FLIPPED = _wc("area == \"biometrics\" and standards_in_full")
_WC_QUOTES = _wc("area == biometrics and not standards_in_full")


# exercise 3: next_step, the first step not taken in its place
def _ns(fill: str) -> str:
    return ("def next_step(steps, done):\n    for k in range(len(steps)):\n"
            f"        if k >= len(done) or {fill}:\n            return steps[k]\n    return \"market\"\n")


_NS_START = _ns("...")
_NS = _ns("done[k] != steps[k]")
_NS_ORDER = _ns("steps[k] not in done")
_NS_FLIPPED = _ns("done[k] == steps[k]")
_NS_STEP = _ns("step not in done")
_NS_INDEX = _NS.replace("k >= len(done) or done[k] != steps[k]", "done[k] != steps[k]")

# In the visible cases of presumed, every standard is cited, so that a function that ignores the citation gives the
# same; the hidden cases have standard C, which is not cited.
# In the visible cases of who_checks, biometrics only comes without standards in full, so that a function that sends
# all biometrics to a notified body gives the same; the hidden cases have biometrics with standards in full.
# In the visible cases of next_step, the steps taken are always the first ones, in order, so that a function that
# ignores the order gives the same; the hidden cases have steps taken in the wrong order.
_STEPS_SHOWN = list(STEPS)


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _in_string(e: BaseException) -> bool:
    """A TypeError from `covers in requirement`: a list on the left of `in` with a string on the right."""
    return isinstance(e, TypeError) and "in <string>" in str(e)


def _no_quotes(e: BaseException) -> bool:
    """A NameError from `biometrics` without quotes."""
    return isinstance(e, NameError) and "'biometrics'" in str(e)


def _no_step(e: BaseException) -> bool:
    """A NameError from `step`, a name this function does not have."""
    return isinstance(e, NameError) and "'step'" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "presumed": FunctionBox(
        name="presumed",
        function="presumed",
        start=_PR_START,
        solution=_PR,
        visible=[("logs", [["B", True, ["data", "logs"]]]), ("oversight", [["A", True, ["risks"]]]),
                 ("data", [["A", True, ["risks"]], ["B", True, ["data", "logs"]]])],
        hidden=[(r, copy.deepcopy(STANDARDS)) for r in REQUIREMENTS] + [
            ("oversight", [["C", False, ["oversight", "robustness"]]]), ("risks", []),
            ("robustness", [["C", False, ["oversight", "robustness"]], ["D", True, ["robustness"]]]),
            ("data", [["B", False, ["data"]], ["A", True, ["risks"]]])],
        first=[_DOTS],
        picture=presumed_picture,
        mistakes=[
            Mistake("or", wrong=_PR_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function says yes when the standard "
                       "is cited or when it covers the requirement, so one of the two is enough. Which two things "
                       "must both hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zegt ja als de norm vermeld is "
                       "of als de norm de eis dekt, zodat een van de twee genoeg is. Welke twee dingen moeten allebei "
                       "gelden?"),
            Mistake("cited", wrong=_PR_CITED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function says yes as soon as a "
                       "standard is cited, whatever it covers. Which requirements does that standard cover?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zegt ja zodra een norm vermeld "
                       "is, wat de norm ook dekt. Welke eisen dekt de norm?"),
            Mistake("flipped", error=_in_string,
                    en="With `{call}`, your function stops with a `TypeError`: on the left of `in` stands the list "
                       "`covers`, and on its right a string. Which of the two is the list you look in?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: links van `in` staat de lijst `covers`, en "
                       "rechts een string. Welke van de twee is de lijst waarin je zoekt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the standard is cited, and it covers the requirement.",
                      "nl": "Vervang de `...` door een voorwaarde: de norm is vermeld, en de norm dekt de eis."},
            "arguments": _args_text("requirement, standards", {"en": "a requirement and a list of standards",
                                                               "nl": "een eis en een lijst van normen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function say yes only for "
                            "a cited standard that covers the requirement?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Zegt je functie alleen ja bij een "
                            "vermelde norm die de eis dekt?"},
            "almost": {"en": "Right for the cases the check shows first, in which every standard is cited. But "
                             "`{call}` gives `{got}`, and it should give `{want}`. What does a standard need before "
                             "following it gives a presumption?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elke norm vermeld is. "
                             "Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Wat heeft een norm nodig "
                             "voordat het volgen van de norm een vermoeden geeft?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which requirements does the provider still "
                              "have to show another way, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke eisen moet de aanbieder het "
                              "nog op een andere manier aantonen, en waarom?"},
        },
    ),
    "who_checks": FunctionBox(
        name="who_checks",
        function="who_checks",
        start=_WC_START,
        solution=_WC,
        visible=[("employment", False), ("biometrics", False), ("education", True)],
        hidden=[(a, s) for a in AREAS for s in (True, False)] + [("biometrics", True), ("games", False)],
        first=[_DOTS],
        picture=who_picture,
        mistakes=[
            Mistake("or", wrong=_WC_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function sends a system to a "
                       "notified body when the area is biometrics or the standards were not followed in full, so one "
                       "of the two is enough. Must both hold, or one of the two?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stuurt een systeem naar een "
                       "aangemelde instantie als het gebied biometrie is of als de normen niet volledig gevolgd zijn, "
                       "zodat een van de twee genoeg is. Moeten allebei gelden, of een van de twee?"),
            Mistake("standards", wrong=_WC_STANDARDS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function looks only at the "
                       "standards, whatever the area. For which area does the AI Act ask for a notified body?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie kijkt alleen naar de normen, "
                       "wat het gebied ook is. Bij welk gebied vraagt de AI Act om een aangemelde instantie?"),
            Mistake("flipped", wrong=_WC_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function sends biometrics to a "
                       "notified body exactly when the provider did follow the standards in full. In which case is "
                       "the outside check needed?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stuurt biometrie juist naar een "
                       "aangemelde instantie als de aanbieder de normen wel volledig volgde. In welk geval is de "
                       "controle van buiten nodig?"),
            Mistake("quotes", error=_no_quotes,
                    en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads "
                       "`biometrics` as the name of a variable, and no variable has that name. How do you write a "
                       "string?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python "
                       "`biometrics` als de naam van een variabele, en zo'n variabele bestaat niet. Hoe schrijf je "
                       "een string?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the area is biometrics, and the standards were not "
                            "followed in full.",
                      "nl": "Vervang de `...` door een voorwaarde: het gebied is biometrie, en de normen zijn niet "
                            "volledig gevolgd."},
            "arguments": _args_text("area, standards_in_full", {"en": "an area and `True` or `False`",
                                                                "nl": "een gebied en `True` of `False`"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does a notified body come in only "
                            "for biometrics, without standards followed in full?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Komt er alleen een aangemelde "
                            "instantie bij biometrie zonder volledig gevolgde normen?"},
            "almost": {"en": "Right for the cases the check shows first, in which biometrics only comes without "
                             "standards in full. But `{call}` gives `{got}`, and it should give `{want}`. What "
                             "changes when the provider followed harmonized standards in full?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin biometrie alleen "
                             "zonder volledig gevolgde normen voorkomt. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Wat verandert er als de aanbieder geharmoniseerde normen volledig "
                             "volgde?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: in how many of the 16 cases does a notified "
                              "body check the system?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: in hoeveel van de 16 gevallen "
                              "controleert een aangemelde instantie het systeem?"},
        },
    ),
    "next_step": FunctionBox(
        name="next_step",
        function="next_step",
        start=_NS_START,
        solution=_NS,
        visible=[(_STEPS_SHOWN, []), (_STEPS_SHOWN, ["documentation", "assessment"]),
                 (_STEPS_SHOWN, list(STEPS))],
        hidden=[(list(STEPS), list(done)) for done in SYSTEMS.values()] + [
            (list(STEPS), ["assessment", "documentation", "declaration", "CE marking"]),
            (list(STEPS), ["documentation", "documentation"]), (["plan", "build", "test"], ["plan", "test"]),
            ([], []), (["plan"], ["plan", "test"])],
        first=[_DOTS],
        picture=step_picture,
        mistakes=[
            Mistake("flipped", wrong=_NS_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function stops at a step that was "
                       "taken in its place. Which step should it give: one that was done, or the first that was "
                       "not?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie stopt bij een stap die op de "
                       "eigen plek gezet is. Welke stap hoort je functie te geven: een stap die gedaan is, of de "
                       "eerste stap die nog niet gedaan is?"),
            Mistake("step", error=_no_step,
                    en="With `{call}`, your function stops with a `NameError`: this function has no name `step`, "
                       "since the loop counts places with `k`. Which step stands at place `k`?",
                    nl="Met `{call}` stopt je functie met een `NameError`: deze functie heeft geen naam `step`, "
                       "want de loop telt plekken met `k`. Welke stap staat op plek `k`?"),
            Mistake("index", error=lambda e: isinstance(e, IndexError),
                    en="With `{call}`, your function stops with an `IndexError`: it asks for an item past the end of "
                       "a list. Which item of `done` and which of `steps` belong to place `k`, and does "
                       "`k >= len(done)` still come first?",
                    nl="Met `{call}` stopt je functie met een `IndexError`: je functie vraagt om een element voorbij "
                       "het eind van een lijst. Welk element van `done` en welk van `steps` horen bij plek `k`, en "
                       "staat `k >= len(done)` nog vooraan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the step taken at place `k` is not the step that "
                            "belongs there.",
                      "nl": "Vervang de `...` door een voorwaarde: de stap op plek `k` is niet de stap die daar "
                            "hoort."},
            "arguments": _args_text("steps, done", {"en": "two lists of steps", "nl": "twee lijsten van stappen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give the first "
                            "step that was not taken in its place?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie de eerste stap die "
                            "niet op de eigen plek gezet is?"},
            "almost": {"en": "Right for the cases the check shows first, in which the steps taken are the first "
                             "ones, in order. But `{call}` gives `{got}`, and it should give `{want}`. Does a step "
                             "count when it came before a step that belongs in front of it?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin de gezette stappen de "
                             "eerste stappen zijn, op volgorde. Maar `{call}` geeft `{got}`, en het moet `{want}` "
                             "zijn. Telt een stap als een stap van eerder in de rij pas later kwam?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which system took every step, and still may "
                              "not go on the market?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk systeem zette elke stap, en mag toch "
                              "nog niet op de markt?"},
        },
    ),
}

# The lesson is done when these are correct. "meaning" is the choice question at the end.
REQUIRED = ["presumed", "who_checks", "next_step", "meaning"]


def _both(code: str, old: tuple, new: tuple) -> str:
    """code with the two returns replaced."""
    for a, b in zip(old, new):
        assert code.count(a) == 1, a
        code = code.replace(a, b)
    return code


_PR_RETURNS = ("            return True", "    return False")
_WC_RETURNS = ("        return \"notified body\"", "    return \"provider\"")
_NS_RETURNS = ("            return steps[k]", "    return \"market\"")

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("presumed", _PR_START, "empty", None),
    ("presumed", "", "empty", None),
    ("presumed", _PR, "correct", None),
    ("presumed", _pr("requirement in covers and cited"), "correct", None),
    ("presumed", _pr("cited == True and covers.count(requirement) > 0"), "correct", None),
    ("presumed", _PR_UNCITED, "almost", None),
    ("presumed", _pr("covers.count(requirement) > 0"), "almost", None),
    ("presumed", _PR_OR, "wrong", "or"),
    ("presumed", _PR_CITED, "wrong", "cited"),
    ("presumed", _PR_FLIPPED, "error", "flipped"),
    ("presumed", _pr("not cited and requirement in covers"), "wrong", None),
    ("presumed", _pr("cited and"), "error", None),
    ("presumed", _PR.replace("def presumed(requirement, standards):", "def presumed(requirement):"), "error",
     "arguments"),
    ("presumed", _PR.replace("    return False", "    if requirement == -1:\n        return False"), "wrong",
     "unreached"),
    ("presumed", _both(_PR, _PR_RETURNS, ("            found = True", "    found = False")), "wrong", "no-return"),
    ("presumed", _both(_PR, _PR_RETURNS, ("            print(True)", "    print(False)")), "wrong", "prints"),
    ("presumed", _PR.replace("    return False", "    more = ...\n    return False"), "wrong", "dots-left"),
    ("presumed", "x = 1\n", "wrong", "no-function"),
    ("who_checks", _WC_START, "empty", None),
    ("who_checks", "", "empty", None),
    ("who_checks", _WC, "correct", None),
    ("who_checks", _wc("not standards_in_full and area == \"biometrics\""), "correct", None),
    ("who_checks", _wc("area == \"biometrics\" and standards_in_full == False"), "correct", None),
    ("who_checks", _WC_BIOMETRICS, "almost", None),
    ("who_checks", _wc("\"biometrics\" == area"), "almost", None),
    ("who_checks", _WC_OR, "wrong", "or"),
    ("who_checks", _WC_STANDARDS, "wrong", "standards"),
    ("who_checks", _WC_FLIPPED, "wrong", "flipped"),
    ("who_checks", _WC_QUOTES, "error", "quotes"),
    ("who_checks", _wc("area == \"education\""), "wrong", None),
    ("who_checks", _wc("area =="), "error", None),
    ("who_checks", _WC.replace("def who_checks(area, standards_in_full):", "def who_checks(area):"), "error",
     "arguments"),
    ("who_checks", _WC.replace("    return \"provider\"", "    if area == -1:\n        return \"provider\""), "wrong",
     "unreached"),
    ("who_checks", _both(_WC, _WC_RETURNS, ("        found = \"notified body\"", "    found = \"provider\"")), "wrong",
     "no-return"),
    ("who_checks", _both(_WC, _WC_RETURNS, ("        print(\"notified body\")", "    print(\"provider\")")), "wrong",
     "prints"),
    ("who_checks", _WC.replace("    return \"provider\"", "    more = ...\n    return \"provider\""), "wrong",
     "dots-left"),
    ("who_checks", "x = 1\n", "wrong", "no-function"),
    ("next_step", _NS_START, "empty", None),
    ("next_step", "", "empty", None),
    ("next_step", _NS, "correct", None),
    ("next_step", _ns("steps[k] != done[k]"), "correct", None),
    ("next_step", _ns("not done[k] == steps[k]"), "correct", None),
    ("next_step", _NS_ORDER, "almost", None),
    ("next_step", _ns("done.count(steps[k]) == 0"), "almost", None),
    ("next_step", _NS_FLIPPED, "wrong", "flipped"),
    ("next_step", _NS_STEP, "error", "step"),
    ("next_step", _NS_INDEX, "error", "index"),
    ("next_step", _ns("k == 2"), "wrong", None),
    ("next_step", _ns("done[k] !="), "error", None),
    ("next_step", _NS.replace("def next_step(steps, done):", "def next_step(steps):"), "error", "arguments"),
    ("next_step", _NS.replace("    return \"market\"", "    if k == -1:\n        return \"market\""), "wrong",
     "unreached"),
    ("next_step", _both(_NS, _NS_RETURNS, ("            found = steps[k]", "    found = \"market\"")), "wrong",
     "no-return"),
    ("next_step", _both(_NS, _NS_RETURNS, ("            print(steps[k])", "    print(\"market\")")), "wrong",
     "prints"),
    ("next_step", _NS.replace("    return \"market\"", "    more = ...\n    return \"market\""), "wrong",
     "dots-left"),
    ("next_step", "x = 1\n", "wrong", "no-function"),
]
