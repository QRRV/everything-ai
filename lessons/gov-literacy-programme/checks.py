# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-literacy-programme: modules_for gives the modules a person needs for all the roles the
person has in a made-up AI literacy program; gaps gives the modules where the level of a person is below the level a
role asks for; progress gives the share of the planned modules a person has done, as a whole percent.

Sources, read on 3 December 2026.
- AI Act, Regulation (EU) 2024/1689, Article 4 as amended by the Digital Omnibus on AI,
  https://artificialintelligenceact.eu/article/4: providers and deployers "shall take measures to support the
  development of AI literacy of their staff" and of other persons dealing with the operation and use of AI systems on
  their behalf, taking into account their "technical knowledge, experience, education and training and the context
  the AI systems are to be used in", and "considering the persons or groups of persons on whom the AI systems are to be
  used".
- European Commission, AI Literacy - Questions & Answers,
  https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers: providers and deployers "should
  consider at least the following steps and questions", among them "Consider the risk of the AI systems provided or
  deployed" and "Concretely build their AI literacy actions on the preceding analysis"; the duty "concerns anyone in
  the organisation directly dealing with an AI system"; "There is no need for a certificate."; "Organisations can keep
  an internal record of trainings"; Article 4 "does not entail an obligation to measure the knowledge of AI of
  employees".
- Duri Long and Brian Magerko, both at Georgia Tech, What is AI Literacy? Competencies and Design Considerations, CHI '20, 25-30 April 2020,
  https://doi.org/10.1145/3313831.3376727, camera-ready version at
  https://aiunplugged.lmc.gatech.edu/wp-content/uploads/sites/36/2020/08/CHI-2020-AI-Literacy-Paper-Camera-Ready.pdf:
  "We define AI literacy as a set of competencies that enables individuals to critically evaluate AI technologies;"
  "communicate and collaborate effectively with AI; and use AI as a tool online, at home, and in the workplace."; five
  themes as questions, "What is AI?; What can AI do?; How does AI work?; How should AI be used?; and How do people
  perceive AI?"; competencies such as Recognizing AI, AI's Strengths & Weaknesses, Human Role in AI, Data Literacy,
  Critically Interpreting Data and Ethics; "The literature we reviewed in response to these two questions included 150
  documents (Table 1)."; "such as children interacting with AI in their homes or adults using AI in the workplace."
  The project page https://aiunplugged.lmc.gatech.edu/ai-literacy lists the 17 competencies, the last one
  Programmability, and the 15 design considerations.
- Joint Research Centre of the European Commission, Riina Vuorikari, Stefano Kluzer and Yves Punie, DigComp 2.2: The
  Digital Competence Framework for Citizens, 17 March 2022, JRC128415, https://doi.org/10.2760/115376, at
  https://publications.jrc.ec.europa.eu/repository/handle/JRC128415: "The Digital Competence Framework for Citizen
  (DigComp) provides a common understanding of what digital competence is."; "the integrated DigComp 2.2 framework
  provides more than 250 new examples of knowledge, skills and attitudes".
- European Commission, news of 18 June 2026, https://education.ec.europa.eu/node/3537: with the OECD, "an AI Literacy
  (AILit) Framework for primary and secondary education."; four dimensions, to engage with, create with, manage and
  shape AI; "19 competences organised around knowledge, skills and attitudes"; for teachers, education leaders,
  policymakers and learning designers; it complements the PISA 2029 Media and AI Literacy (MAIL) assessment.
- AILit Framework, Empowering Learners for the Age of AI,
  https://ailiteracyframework.org/blog/empowering-learners-for-the-age-of-ai-literacy-framework/: a draft in May 2025,
  with more than 2,000 respondents from more than 100 countries to its consultation; domains "Engage with AI, Create
  with AI, Manage AI, and Shape AI"; "progression across primary and secondary education at basic, intermediate, and
  advanced levels."

The three roles developer, decider and manager come from the route of the course. The seven modules, the role matrix,
the levels each role asks for, the job titles of the insurer, the levels of its people and the modules they did are
made up by the course; the names of the levels, basic, intermediate and advanced, are those of the AILit Framework,
with 0 for none added by the course. Not legal advice. The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake
LESSON = "gov-literacy-programme"
LANGS = ("en", "nl")

# the three roles of the course's made-up literacy program: who builds AI, who decides with its output, who manages it
ROLES = ["developer", "decider", "manager"]
# the seven modules of the program
MODULES = ["basics", "limits", "data", "oversight", "law", "building", "risk"]
# the role matrix: the modules each role needs
MATRIX = {
    "developer": ["basics", "limits", "data", "building"],
    "decider": ["basics", "limits", "oversight"],
    "manager": ["basics", "limits", "law", "risk"],
}
# the level each role asks for in each of its modules: 1 basic, 2 intermediate, 3 advanced
TARGETS = {
    "developer": {"basics": 2, "limits": 2, "data": 3, "building": 3},
    "decider": {"basics": 1, "limits": 2, "oversight": 3},
    "manager": {"basics": 1, "limits": 1, "law": 2, "risk": 2},
}
# the job titles of a made-up insurer, with the roles of each
ROLES_OF = {
    "analyst": ["developer"],
    "claims handler": ["decider"],
    "team lead": ["manager"],
    "head of claims": ["decider", "manager"],
    "data lead": ["developer", "manager"],
}
# the level each person has now in each module, from 0 for none to 3 for advanced
LEVELS = {
    "analyst": {"basics": 2, "limits": 3, "data": 3, "oversight": 1, "law": 0, "building": 0, "risk": 0},
    "claims handler": {"basics": 1, "limits": 1, "data": 0, "oversight": 2, "law": 1, "building": 0, "risk": 0},
    "team lead": {"basics": 1, "limits": 2, "data": 1, "oversight": 2, "law": 0, "building": 0, "risk": 0},
    "head of claims": {"basics": 2, "limits": 2, "data": 1, "oversight": 3, "law": 1, "building": 0, "risk": 2},
    "data lead": {"basics": 3, "limits": 2, "data": 3, "oversight": 1, "law": 0, "building": 2, "risk": 1},
}
# the modules each person has done
DONE = {
    "analyst": {"basics", "limits", "data"},
    "claims handler": {"basics", "limits", "law"},
    "team lead": {"basics"},
    "head of claims": {"basics", "oversight"},
    "data lead": {"basics", "limits", "data", "building", "risk", "oversight"},
}


def modules_for(roles, matrix):
    plan = set()
    for role in roles:
        plan = plan | set(matrix[role])
    return plan


def gaps(levels, target):
    short = []
    for name in target:
        if levels[name] < target[name]:
            short.append(name)
    return short


def progress(done, plan):
    if len(plan) == 0:
        return 100
    return round(100 * len(done & plan) / len(plan))


# the plan of each person: the modules of all the person's roles
PLAN = {person: modules_for(roles, MATRIX) for person, roles in ROLES_OF.items()}
# each person with each role, in the order of ROLES_OF
PAIRS = [(person, role) for person, roles in ROLES_OF.items() for role in roles]


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    short = {f"{p} as {r}": gaps(LEVELS[p], TARGETS[r]) for p, r in PAIRS}
    return {
        "roles": len(ROLES),
        "modules": len(MODULES),
        "plans": {p: sorted(PLAN[p], key=MODULES.index) for p in ROLES_OF},
        "sizes": {p: len(PLAN[p]) for p in ROLES_OF},
        "planned": sum(len(PLAN[p]) for p in ROLES_OF),
        "all_roles": len(modules_for(ROLES, MATRIX)),
        "pairs": len(PAIRS),
        "gaps": short,
        "gap_count": sum(len(g) for g in short.values()),
        "progress": {p: progress(DONE[p], PLAN[p]) for p in ROLES_OF},
        "done_in_plan": sum(len(DONE[p] & PLAN[p]) for p in ROLES_OF),
        "outside": {p: sorted(DONE[p] - PLAN[p]) for p in ROLES_OF},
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
        "title": "An AI literacy program by role",
        "caption": "Each role gets its own modules, at its own level",
        "about": {"basics": "what AI is, how it works", "limits": "errors and bias",
                  "data": "good data and privacy", "oversight": "checking AI output",
                  "law": "AI Act and privacy law", "building": "build, test, monitor",
                  "risk": "risks and choices of use"},
        "levels": ["basic", "intermediate", "advanced"],
        "dash": "not needed",
        "sources": ["Building blocks: Long and Magerko (2020), DigComp 2.2 (2022),",
                    "and the AILit Framework of the OECD and the Commission (2026)"],
        "alt": "A table of the course's made-up literacy program, with a row for each of seven modules and a column "
               "for each role, developer, decider and manager; the dots in a cell give the level the role asks for, "
               "1 basic, 2 intermediate or 3 advanced, and a dash means the role does not need the module. {rows}. "
               "Under the table: the building blocks, Long and Magerko (2020), DigComp 2.2 (2022), and the AILit "
               "Framework of the OECD and the Commission (2026).",
        "row": "{module}, {about}: {levels}",
        "none": "not needed",
    },
    "nl": {
        "title": "Een programma voor AI-geletterdheid per rol",
        "caption": "Elke rol krijgt eigen modules, op een eigen niveau",
        "about": {"basics": "wat AI is, hoe het werkt", "limits": "fouten en bias",
                  "data": "goede data en privacy", "oversight": "AI-output controleren",
                  "law": "AI Act en de AVG", "building": "bouwen, testen, bewaken",
                  "risk": "risico's en inzet van AI"},
        "levels": ["basis", "gemiddeld", "gevorderd"],
        "dash": "niet nodig",
        "sources": ["Bouwstenen: Long en Magerko (2020), DigComp 2.2 (2022),",
                    "en het AILit Framework van de OESO en de Commissie (2026)"],
        "alt": "Een tabel van het verzonnen programma van de course, met een rij voor elk van zeven modules en een "
               "kolom voor elke rol, developer, decider en manager; de stippen in een vakje geven het niveau dat de "
               "rol vraagt, 1 basis, 2 gemiddeld of 3 gevorderd, en een streepje betekent dat de rol de module niet "
               "nodig heeft. {rows}. Onder de tabel de bouwstenen: Long en Magerko (2020), DigComp 2.2 (2022), en "
               "het AILit Framework van de OESO en de Commissie (2026).",
        "row": "{module}, {about}: {levels}",
        "none": "niet nodig",
    },
}

_RX = (200.0, 250.0, 300.0)   # the middle of the column of each role


def _dots_at(cx: float, cy: float, n: int, fill: str) -> list:
    """n small dots side by side, centered on cx."""
    return [f'<circle cx="{cx + (j - (n - 1) / 2) * 7:.1f}" cy="{cy:.1f}" r="2.4" style="fill:{fill};stroke:none"/>'
            for j in range(n)]


def idea_picture(lang: str) -> str:
    """The role matrix of the course's made-up literacy program: a row for each module, a column for each role, and
    in each cell the level the role asks for, as one to three dots, or a dash when the role does not need the module;
    under it, the frameworks the program borrows from. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    for x, role in zip(_RX, ROLES):
        parts.append(_t(x, 48, role, 8.5, 700, ink, "middle", font=_MONO))
    y0, row = 54.0, 18.0
    alt_rows = []
    for k, module in enumerate(MODULES):
        y = y0 + k * row
        parts += [_rect(8, y, 314, 15, "var(--ea-inset)", "none", rx=2),
                  _t(14, y + 10.5, module, 8.5, 700, ink, font=_MONO), _t(64, y + 10.5, w["about"][module], 8, 500,
                                                                          ink2)]
        levels = []
        for x, role in zip(_RX, ROLES):
            level = TARGETS[role].get(module, 0)
            if level:
                parts += _dots_at(x, y + 7.5, level, ink)
                levels.append(f"{role} {level}")
            else:
                parts.append(_t(x, y + 10.5, "–", 8.5, 500, ink3, "middle"))
                levels.append(f"{role} {w['none']}")
        alt_rows.append(w["row"].format(module=module, about=w["about"][module], levels=", ".join(levels)))
    y = y0 + len(MODULES) * row + 12
    x = 8.0
    for n, word in enumerate(w["levels"], start=1):
        parts += _dots_at(x + 2.4 + (n - 1) * 3.5, y - 3, n, ink2)
        x += n * 7 + 4
        parts.append(_t(x, y, word, 8, 500, ink2))
        x += len(word) * 4.6 + 14
    parts += [_t(x + 3, y, "–", 8.5, 500, ink3, "middle"), _t(x + 10, y, w["dash"], 8, 500, ink2)]
    y += 12
    parts.append(_line(8, y, 322, y, ink3, 1))
    for j, line in enumerate(w["sources"]):
        parts.append(_t(8, y + 14 + 11 * j, line, 8.5, 600, ink2))
    return _svg(y + 14 + 11 * len(w["sources"]), w["alt"].format(rows="; ".join(alt_rows)), parts)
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


# ======== the pictures of the learner's own functions ==================================================================

YOURS_TEXT = {
    "en": {
        "modules_for": {
            "title": "Your modules_for, person by person",
            "intro": "A row for each made-up person of the insurer, with the roles of `C.ROLES_OF`, and a column for "
                     "each module. A cell in color: a module in the set your `modules_for(roles, C.MATRIX)` gives. A "
                     "dashed outline: where yours differs from the course.",
            "none": "Here your function gives no set of modules for every person. As soon as it does, the picture "
                    "follows.",
            "right": "Right: 22 modules in all, from 3 for the claims handler to 6 for the data lead. The head of "
                     "claims and the data lead get the modules of two roles, with basics and limits only once.",
            "last": "Right for the people with one role, but the head of claims and the data lead keep only the "
                    "modules of the last role in the list. Does `plan` keep what it already had?",
            "empty": "Every plan of yours is empty. Does `plan` grow with the modules of each role?",
            "off": "Some cells differ from the course. Does `plan` get every module of every role of the person, "
                   "and nothing else?",
            "elsewhere": "Right for these people, but not in every case of the check. Does your function work for any "
                         "list of roles?",
            "heads": ["person and roles", "modules in the plan"],
            "yes": "yes",
            "count": "right for {n} of 35 cells",
            "extra": "Also in your sets, though the program has no such module: {names}",
        },
        "gaps": {
            "title": "Your gaps, person by person and role by role",
            "intro": "A row for each made-up person with each role, and a column for each module the role asks for, "
                     "with the level of the person and the level the role asks for, from `C.LEVELS` and `C.TARGETS`. "
                     "A cell in color: a module your `gaps(levels, target)` gives as a gap. A dashed outline: where "
                     "yours differs from the course.",
            "none": "Here your function gives no list of modules for every person and role. As soon as it does, the "
                    "picture follows.",
            "right": "Right: 9 gaps over 7 pairs of person and role. The head of claims reaches every level as a "
                     "decider and lacks only law as a manager; the claims handler did the limits module, and still "
                     "has level 1 of 2.",
            "zero": "Right where the person has level 0, but the claims handler has 1 for limits where the role asks "
                    "for 2. Is a level below the target a gap too?",
            "opposite": "Your colored cells are the modules where the person is above the level. Which way round does "
                        "your comparison go?",
            "equal": "Yours also marks the modules where the person has exactly the level the role asks for. Is "
                     "reaching the level enough?",
            "differs": "Yours also marks the modules where the person is above the level. Is a higher level a gap?",
            "top": "Yours marks every module below 3, whatever the role asks for. Does your condition look at "
                   "`target`?",
            "always": "Yours marks every module of every role. Does your condition compare the two levels?",
            "never": "Yours marks no module at all. Does your condition compare the level of the person with the "
                     "target?",
            "off": "Some cells differ from the course. Does your condition hold when the level of the person is "
                   "below the target, and only then?",
            "elsewhere": "Right for these people, but not in every case of the check. Does your function work for any "
                         "levels and target?",
            "heads": ["person", "role", "level and target for each module"],
            "count": "right for {n} of 49 cells",
            "extra": "Also in your lists, though the program has no such module: {names}",
        },
        "progress": {
            "title": "Your progress, person by person",
            "intro": "A row for each made-up person, with a bar for the share of the plan your `progress(done, plan)` "
                     "gives, from `C.DONE` and `C.PLAN`. A gray line: the course's answer. A dashed outline: where "
                     "yours differs from the course.",
            "none": "Here your function gives no number for every person. As soon as it does, the picture follows.",
            "right": "Right: 13 of the 22 planned modules are done. The claims handler is at 67, not 100: the law "
                     "module was done outside the plan, and oversight is still to do.",
            "all": "Yours counts every module done, the ones outside the plan included: the claims handler gets 100 with "
                   "oversight still to do. Which modules are both done and in the plan?",
            "union": "Yours goes over 100 where a person did a module outside the plan. Which modules are both done "
                     "and in the plan?",
            "left": "Your bars show what is still to do, not what is done. Which modules are both done and in the "
                    "plan?",
            "whole": "Everyone of yours is at 100. Does your count look at `done`?",
            "outside": "Your bars count only the modules done outside the plan. Which modules are both done and in "
                       "the plan?",
            "off": "Some bars differ from the course. Do you count the modules that are both done and in the plan?",
            "elsewhere": "Right for these people, but not in every case of the check. Does your function work for any "
                         "two sets?",
            "heads": ["person", "share of the plan done", "%"],
            "of": "{a} of {b} done",
            "count": "right for {n} of 5 people",
        },
        "yours": {"modules_for": "your modules_for", "gaps": "your gaps", "progress": "your progress"},
        "alt": {"modules_for": "Your modules_for for each person of C.ROLES_OF with C.MATRIX: {rows}.",
                "gaps": "Your gaps for each person with each role, with C.LEVELS and C.TARGETS: {rows}.",
                "progress": "Your progress for each person, with C.DONE and C.PLAN: {rows}."},
    },
    "nl": {
        "modules_for": {
            "title": "Jouw modules_for, per persoon",
            "intro": "Een rij voor elke verzonnen persoon van de verzekeraar, met de rollen uit `C.ROLES_OF`, en een "
                     "kolom voor elke module. Een gekleurd vakje: een module in de set van jouw "
                     "`modules_for(roles, C.MATRIX)`. Een gestreepte rand: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie niet voor elke persoon een set met modules. De afbeelding volgt zodra je "
                    "functie dat doet.",
            "right": "Goed: 22 modules in totaal, van 3 voor de claimbehandelaar tot 6 voor de data lead. Het hoofd "
                     "claims en de data lead krijgen de modules van twee rollen, met basics en limits één keer.",
            "last": "Goed voor de mensen met één rol, maar het hoofd claims en de data lead houden alleen de modules "
                    "van de laatste rol in de lijst. Houdt `plan` vast wat er al in zat?",
            "empty": "Elk plan van jou is leeg. Groeit `plan` met de modules van elke rol?",
            "off": "Sommige vakjes verschillen van de course. Krijgt `plan` elke module van elke rol van de persoon, "
                   "en verder niets?",
            "elsewhere": "Goed voor deze mensen, maar niet in elk geval van de check. Werkt je functie voor elke "
                         "lijst met rollen?",
            "heads": ["persoon en rollen", "modules in het plan"],
            "yes": "ja",
            "count": "goed voor {n} van de 35 vakjes",
            "extra": "Ook in je sets, al heeft het programma zo'n module niet: {names}",
        },
        "gaps": {
            "title": "Jouw gaps, per persoon en per rol",
            "intro": "Een rij voor elke verzonnen persoon met elke rol, en een kolom voor elke module van de rol, met "
                     "het niveau van de persoon en het gevraagde niveau, uit `C.LEVELS` en `C.TARGETS`. Een gekleurd "
                     "vakje: een tekort volgens jouw `gaps(levels, target)`. Een gestreepte rand: waar het jouwe "
                     "verschilt van de course.",
            "none": "Hier geeft je functie niet voor elke persoon en rol een lijst met modules. De afbeelding volgt "
                    "zodra je functie dat doet.",
            "right": "Goed: 9 tekorten verdeeld over 7 paren van persoon en rol. Het hoofd claims haalt als decider "
                     "elk niveau en mist als manager alleen law; de claimbehandelaar deed de module limits, en zit "
                     "nog steeds op niveau 1 van 2.",
            "zero": "Goed waar de persoon niveau 0 heeft, alleen heeft de claimbehandelaar 1 voor limits, en de rol "
                    "vraagt 2. Is een niveau onder het doel ook een tekort?",
            "opposite": "Jouw gekleurde vakjes zijn de modules waar de persoon boven het niveau zit. Welke kant op "
                        "hoort je vergelijking?",
            "equal": "Bij jou kleuren ook de modules waar de persoon precies het gevraagde niveau heeft. Is het niveau "
                     "halen genoeg?",
            "differs": "Bij jou kleuren ook de modules waar de persoon boven het niveau zit. Is een hoger niveau een "
                       "tekort?",
            "top": "Bij jou kleurt elke module onder 3, wat de rol ook vraagt. Kijkt je voorwaarde naar `target`?",
            "always": "Bij jou kleurt elke module van elke rol. Vergelijkt je voorwaarde de twee niveaus?",
            "never": "Bij jou kleurt geen enkele module. Vergelijkt je voorwaarde het niveau van de persoon met het "
                     "doel?",
            "off": "Sommige vakjes verschillen van de course. Klopt je voorwaarde als het niveau van de persoon onder "
                   "het doel ligt, en alleen dan?",
            "elsewhere": "Goed voor deze mensen, maar niet in elk geval van de check. Werkt je functie voor elk "
                         "niveau en elk doel?",
            "heads": ["persoon", "rol", "niveau en doel per module"],
            "count": "goed voor {n} van de 49 vakjes",
            "extra": "Ook in je lijsten, al heeft het programma zo'n module niet: {names}",
        },
        "progress": {
            "title": "Jouw progress, per persoon",
            "intro": "Een rij voor elke verzonnen persoon, met een balk voor het deel van het plan volgens jouw "
                     "`progress(done, plan)`, uit `C.DONE` en `C.PLAN`. Een grijze lijn: het antwoord van de course. "
                     "Een gestreepte rand: waar het jouwe verschilt van de course.",
            "none": "Hier geeft je functie niet voor elke persoon een getal. De afbeelding volgt zodra je functie dat "
                    "doet.",
            "right": "Goed: 13 van de 22 geplande modules zijn klaar. De claimbehandelaar zit op 67, niet op 100: de "
                     "module law viel buiten het plan, en oversight moet nog.",
            "all": "Bij jou telt elke afgeronde module mee, ook buiten het plan: de claimbehandelaar komt op 100, met "
                   "oversight nog open. Welke modules zijn klaar en staan in het plan?",
            "union": "Bij jou komt het boven 100 als iemand een module buiten het plan deed. Welke modules zijn klaar "
                     "en staan in het plan?",
            "left": "Jouw balken tonen wat nog moet, niet wat klaar is. Welke modules zijn klaar en staan in het "
                    "plan?",
            "whole": "Bij jou zit iedereen op 100. Kijkt je telling naar `done`?",
            "outside": "Jouw balken tellen alleen de afgeronde modules buiten het plan. Welke modules zijn klaar en "
                       "staan in het plan?",
            "off": "Sommige balken verschillen van de course. Tel je de afgeronde modules uit het plan?",
            "elsewhere": "Goed voor deze mensen, maar niet in elk geval van de check. Werkt je functie voor elke twee "
                         "sets?",
            "heads": ["persoon", "deel van het plan klaar", "%"],
            "of": "{a} van {b} klaar",
            "count": "goed voor {n} van de 5 mensen",
        },
        "yours": {"modules_for": "jouw modules_for", "gaps": "jouw gaps", "progress": "jouw progress"},
        "alt": {"modules_for": "Jouw modules_for voor elke persoon van C.ROLES_OF met C.MATRIX: {rows}.",
                "gaps": "Jouw gaps voor elke persoon met elke rol, met C.LEVELS en C.TARGETS: {rows}.",
                "progress": "Jouw progress voor elke persoon, met C.DONE en C.PLAN: {rows}."},
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a value as Python prints it. Text with a backtick or a
    brace goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    text_ = _written(_py(v)) if isinstance(v, (dict, list, tuple, set, frozenset)) else check._as_value(_py(v))
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(check.same_value(_py(g), course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _number_cell(x: float, y: float, text_: str, good: bool, w: float = 24.0) -> list:
    """The learner's value in a cell, in the colors of a model's answer: blue when right, purple with a dashed
    outline when it differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = [_rect(x, y, w, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss, rx=2),
           _t(x + w / 2, y + 8.5, text_, 8, 700, _PRED_TEXT if good else _COLORS[1], "middle")]
    if not good:
        out.append(_rect(x - 2, y - 2, w + 4, 15, "none", ink, "2 1.5", rx=3))
    return out


def _cut(text_: str, n: int = 6) -> str:
    """A value of the learner's in a small cell: at most n characters, cut with an ellipsis."""
    return text_ if len(text_) <= n else text_[:n - 1] + "…"


def _wrap(text_: str, width: int = 64, lines: int = 2) -> list:
    """text_ in lines of at most `width` characters, broken at spaces; at most `lines` lines, the last one cut with
    an ellipsis when more is left."""
    out, line = [], ""
    for word in text_.split(" "):
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    out.append(line)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][:width - 1] + "…"
    return [x[:width] for x in out]


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(str(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])


def _module_heads(parts: list, x0: float, step: float, w: float, y: float) -> None:
    """The names of the modules over the columns of a grid, on two lines that take turns, so that a long name fits."""
    for k, module in enumerate(MODULES):
        parts.append(_t(x0 + k * step + w / 2, y + (9 if k % 2 else 0), module, 8, 700, _COLORS[3], "middle",
                        font=_MONO))


def _strings(got, kind) -> bool:
    """True when got is of the kind, a set or a list, and holds only text."""
    return isinstance(got, kind) and all(isinstance(x, str) for x in got)


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if mine == rows:
            return key
    return "off"


_MX0, _MS, _MW = 108.0, 30.0, 26.0   # modules_for: the left edge of the grid, the step and the width of a cell


def modules_for_picture(seen) -> str:
    """A row for each made-up person with the person's roles, and a column for each module, in color where the set of
    the learner's modules_for holds the module."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["modules_for"]
    fn = _fn(seen)
    people = list(ROLES_OF)
    got = _call(lambda: [fn(list(ROLES_OF[p]), copy.deepcopy(MATRIX)) for p in people]) if fn else None
    if type(got) is not list or len(got) != len(people) or not all(_strings(g, (set, frozenset)) for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = [[m in got[r] for m in MODULES] for r in range(len(people))]
    want = [[m in PLAN[p] for m in MODULES] for p in people]
    extra = sorted({x for g in got for x in g if x not in MODULES})
    off = mine != want or bool(extra)
    heads = w["heads"]
    parts = [_t(8, 53, heads[0], 8, 700, ink2), _t(_MX0 + (len(MODULES) * _MS - 4) / 2, 30, heads[1], 8, 700, ink2,
                                                   "middle")]
    _module_heads(parts, _MX0, _MS, _MW, 44)
    y0, row = 60.0, 24.0
    right_ = 0
    alt_rows = []
    for r, person in enumerate(people):
        y = y0 + r * row
        parts += [_t(8, y + 9, person, 8.5, 600, ink2), _t(8, y + 19, ", ".join(ROLES_OF[person]), 8, 500, ink3,
                                                           font=_MONO)]
        for k, module in enumerate(MODULES):
            x = _MX0 + k * _MS
            good = mine[r][k] == want[r][k]
            right_ += good
            if mine[r][k]:
                parts += _number_cell(x, y + 4, w["yes"], good, _MW)
            else:
                parts.append(_t(x + _MW / 2, y + 12.5, "–", 8, 500, ink3, "middle"))
                if not good:
                    parts.append(_rect(x - 2, y + 2, _MW + 4, 15, "none", ink, "2 1.5", rx=3))
        alt_rows.append(f"{person} " + (" ".join(m for m, v in zip(MODULES, mine[r]) if v) or "-"))
    height = _foot(w, parts, y0 + len(people) * row, right_, off, extra)
    if off:
        last = [[m in MATRIX[ROLES_OF[p][-1]] for m in MODULES] for p in people]
        key = _which(mine, {"last": last, "empty": [[False] * len(MODULES) for _ in people]})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, modules_for):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("modules_for", lang, parts, height, off, alt_rows, note)


_GX0, _GS, _GW = 118.0, 29.0, 25.0   # gaps: the left edge of the grid, the step and the width of a cell


def gaps_picture(seen) -> str:
    """A row for each made-up person with each role, and a column for each module, with the level of the person and
    the level the role asks for in each module of the role, in color where the learner's gaps gives the module."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["gaps"]
    fn = _fn(seen)
    got = _call(lambda: [fn(dict(LEVELS[p]), dict(TARGETS[r])) for p, r in PAIRS]) if fn else None
    if type(got) is not list or len(got) != len(PAIRS) or not all(_strings(g, list) for g in got):
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    mine = [[m in got[i] for m in MODULES] for i in range(len(PAIRS))]

    def rows(test) -> list:
        return [[m in TARGETS[r] and test(LEVELS[p][m], TARGETS[r][m]) for m in MODULES] for p, r in PAIRS]

    want = rows(lambda a, b: a < b)
    extra = sorted({x for g in got for x in g if x not in MODULES})
    off = mine != want or bool(extra)
    heads = w["heads"]
    parts = [_t(8, 53, heads[0], 8, 700, ink2), _t(76, 53, heads[1], 8, 700, ink2),
             _t(_GX0 + (len(MODULES) * _GS - 4) / 2, 30, heads[2], 8, 700, ink2, "middle")]
    _module_heads(parts, _GX0, _GS, _GW, 44)
    y0, row = 60.0, 17.0
    right_ = 0
    alt_rows = []
    for i, (person, role) in enumerate(PAIRS):
        y = y0 + i * row
        if i == 0 or PAIRS[i - 1][0] != person:
            parts.append(_t(8, y + 8.5, person, 8.5, 600, ink2))
            if i:
                parts.append(_line(8, y - 3, 322, y - 3, ink3, 0.6, "2 2"))
        parts.append(_t(76, y + 8.5, role, 8, 500, ink3, font=_MONO))
        for k, module in enumerate(MODULES):
            x = _GX0 + k * _GS
            good = mine[i][k] == want[i][k]
            right_ += good
            asked = TARGETS[role].get(module)
            text_ = f"{LEVELS[person][module]}/{asked if asked else '–'}"
            if mine[i][k]:
                parts += _number_cell(x, y, text_, good, _GW)
            elif asked:
                parts.append(_t(x + _GW / 2, y + 8.5, text_, 8, 500, ink3, "middle"))
                if not good:
                    parts.append(_rect(x - 2, y - 2, _GW + 4, 15, "none", ink, "2 1.5", rx=3))
        alt_rows.append(f"{person} as {role} " + (" ".join(m for m, v in zip(MODULES, mine[i]) if v) or "-"))
    height = _foot(w, parts, y0 + len(PAIRS) * row, right_, off, extra)
    if off:
        key = _which(mine, {"zero": rows(lambda a, b: a == 0), "opposite": rows(lambda a, b: a > b),
                            "equal": rows(lambda a, b: a <= b), "differs": rows(lambda a, b: a != b),
                            "top": rows(lambda a, b: a < 3), "always": rows(lambda a, b: True),
                            "never": rows(lambda a, b: False)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, gaps):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("gaps", lang, parts, height, off, alt_rows, note)


_BX0, _BX1 = 112.0, 268.0   # progress: the left and the right end of a bar, 0 and 100


def _bx(value: float) -> float:
    return _BX0 + min(max(value, 0), 100) / 100 * (_BX1 - _BX0)


def progress_picture(seen) -> str:
    """A row for each made-up person, with a bar for the share of the plan the learner's progress gives, a gray line
    at the course's answer, and the learner's number on the right."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["progress"]
    fn = _fn(seen)
    people = list(ROLES_OF)
    got = _call(lambda: [fn(set(DONE[p]), set(PLAN[p])) for p in people]) if fn else None
    if type(got) is not list or len(got) != len(people) or not all(
            isinstance(_py(g), (int, float)) and not isinstance(_py(g), bool) and math.isfinite(_py(g)) for g in got):
        return _none(w)
    got = [_py(g) for g in got]
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [progress(DONE[p], PLAN[p]) for p in people]
    good_ = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good_)
    heads = w["heads"]
    parts = [_t(8, 40, heads[0], 8, 700, ink2), _t((_BX0 + _BX1) / 2, 40, heads[1], 8, 700, ink2, "middle"),
             _t(299, 40, heads[2], 8, 700, ink2, "middle")]
    y0, row = 48.0, 24.0
    alt_rows = []
    for r, person in enumerate(people):
        y = y0 + r * row
        parts += [_t(8, y + 9, person, 8.5, 600, ink2),
                  _t(8, y + 19, w["of"].format(a=len(DONE[person] & PLAN[person]), b=len(PLAN[person])), 8, 500,
                     ink3),
                  _rect(_BX0, y + 5, _BX1 - _BX0, 10, "var(--ea-inset)", ink3, rx=2)]
        if got[r] > 0:
            parts.append(_rect(_BX0, y + 5, _bx(got[r]) - _BX0, 10, "var(--ea-pred-wash)" if good_[r]
                               else "var(--ea-loss-wash)", pred if good_[r] else loss, rx=2))
        parts.append(_line(_bx(want[r]), y + 2, _bx(want[r]), y + 18, ink3, 1.6))
        parts += _number_cell(284, y + 4.5, _cut(f"{got[r]:g}"), good_[r], 30)
        alt_rows.append(f"{person} {got[r]:g}")
    y = y0 + len(people) * row
    for value in (0, 50, 100):
        parts.append(_t(_bx(value), y + 4, str(value), 8, 500, ink3, "middle"))
    height = _foot(w, parts, y + 10, sum(good_), off, [])
    if off:
        def each(count) -> list:
            return [round(100 * count(DONE[p], PLAN[p]) / len(PLAN[p])) for p in people]
        key = _which(got, {"all": each(lambda d, p: len(d)), "union": each(lambda d, p: len(d | p)),
                           "left": each(lambda d, p: len(p - d)), "whole": each(lambda d, p: len(p)),
                           "outside": each(lambda d, p: len(d - p))})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, progress):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("progress", lang, parts, height, off, alt_rows, note)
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
    """A list or dict of the lesson's, written in the check's messages by its name, such as C.BOARD; the learner's
    function gets its own plain copy."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _written(value) -> str:
    """A value as Python writes it, with double quotes, and the names of a set from A to Z, so that a message reads
    the same in every run."""
    if isinstance(value, (set, frozenset)):
        return "{" + ", ".join(_written(v) for v in sorted(value)) + "}" if value else "set()"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{_written(k)}: {_written(v)}" for k, v in value.items()) + "}"
    if isinstance(value, list):
        return "[" + ", ".join(_written(v) for v in value) + "]"
    if isinstance(value, tuple):
        return "(" + ", ".join(_written(v) for v in value) + ("," if len(value) == 1 else "") + ")"
    return repr(value).replace("'", '"')


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))




_MATRIX = Named(MATRIX, "C.MATRIX")
_EVERY = _named(["developer", "decider", "manager"])
_NOBODY = _named([])
_LAW = _named({"law"})
_TWO = _named({"basics", "limits"})
_EMPTY = _named(set())
_ONE = _named({"oversight": 2})


def _roles(person: str) -> Named:
    return Named(ROLES_OF[person], f'C.ROLES_OF["{person}"]')


def _levels(person: str) -> Named:
    return Named(LEVELS[person], f'C.LEVELS["{person}"]')


def _target(role: str) -> Named:
    return Named(TARGETS[role], f'C.TARGETS["{role}"]')


def _done(person: str) -> Named:
    return Named(DONE[person], f'C.DONE["{person}"]')


def _plan(person: str) -> Named:
    return Named(PLAN[person], f'C.PLAN["{person}"]')


# exercise 1: modules_for, the modules of all the roles of a person
def _mf(fill: str) -> str:
    return ("def modules_for(roles, matrix):\n    plan = set()\n    for role in roles:\n"
            f"        plan = {fill}\n    return plan\n")


_MF_START = _mf("...")
_MF = _mf("plan | set(matrix[role])")
_MF_LAST = _mf("set(matrix[role])")
_MF_AND = _mf("plan & set(matrix[role])")
_MF_MINUS = _mf("plan - set(matrix[role])")
_MF_LIST = _mf("matrix[role]")
_MF_PLUS = _mf("plan + set(matrix[role])")
_MF_RAW = _mf("plan | matrix[role]")
_MF_KEY = _mf('plan | set(matrix["role"])')


# exercise 2: gaps, the modules where a person is below the level a role asks for
def _ga(fill: str) -> str:
    return ("def gaps(levels, target):\n    short = []\n    for name in target:\n"
            f"        if {fill}:\n            short.append(name)\n    return short\n")


_GA_START = _ga("...")
_GA = _ga("levels[name] < target[name]")
_GA_ZERO = _ga("levels[name] == 0")
_GA_ABOVE = _ga("levels[name] > target[name]")
_GA_EQUAL = _ga("levels[name] <= target[name]")
_GA_DIFFER = _ga("levels[name] != target[name]")
_GA_TOP = _ga("levels[name] < 3")
_GA_KEY = _ga('levels["name"] < target["name"]')
_GA_DICTS = _ga("levels < target")
_GA_TEXT = _ga('"levels[name] < target[name]"')


# exercise 3: progress, the share of the plan a person has done
def _pr(fill: str) -> str:
    return ("def progress(done, plan):\n    if len(plan) == 0:\n        return 100\n"
            f"    return round(100 * {fill} / len(plan))\n")


_PR_START = _pr("...")
_PR = _pr("len(done & plan)")
_PR_ALL = _pr("len(done)")
_PR_UNION = _pr("len(done | plan)")
_PR_LEFT = _pr("len(plan - done)")
_PR_WHOLE = _pr("len(plan)")
_PR_OUTSIDE = _pr("len(done - plan)")
_PR_SET = _pr("done & plan")

# The visible cases of modules_for give a person with one role, so that keeping only the modules of the last role gives
# the same; the hidden cases add people with two roles and more. The visible gaps of gaps are all levels of 0, so that
# == 0 gives the same; the hidden cases add a level of 1 below 2, and 2 below 3, and one target the claims handler
# meets just so, with no gap. The visible people of progress did only
# modules of their plan, so that len(done) gives the same; the hidden cases add the claims handler, who did the law
# module outside the plan.
def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a key the dict does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _type_error(*parts: str):
    """A test on a TypeError whose message holds all of parts, such as 'set' and 'str'."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and all(p in str(e) for p in parts)
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_TEXT_MISTAKE = {
    "en": "`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of text, and Python "
          "takes any text that is not empty as true. What happens without the quotes?",
    "nl": "`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk tekst, en "
          "Python ziet elke tekst met inhoud als waar. Wat gebeurt er zonder de aanhalingstekens?",
}


def _quoted_if(got, text_) -> bool:
    """A condition in quotes: an if whose test is a piece of text."""
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(n, ast.If) and isinstance(n.test, ast.Constant) and isinstance(n.test.value, str)
               for n in ast.walk(tree))


EXERCISES = {
    "modules_for": FunctionBox(
        name="modules_for",
        function="modules_for",
        start=_MF_START,
        solution=_MF,
        visible=[(_roles("claims handler"), _MATRIX), (_roles("analyst"), _MATRIX)],
        hidden=[(_roles("head of claims"), _MATRIX), (_roles("data lead"), _MATRIX), (_roles("team lead"), _MATRIX),
                (_EVERY, _MATRIX), (_NOBODY, _MATRIX)],
        show=_shown,
        first=[_DOTS],
        picture=modules_for_picture,
        mistakes=[
            Mistake("empty", wrong=_MF_AND,
                    en="`{call}` gives {got}, and it should give {want}: `plan` starts as an empty `set()`, and `&` "
                       "keeps only what both sets share, `-` only what the second set lacks, so `plan` stays empty. "
                       "Which sign gives the modules of both sets together?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `plan` begint als een lege `set()`, en `&` houdt "
                       "alleen over wat beide sets delen, `-` alleen wat de tweede set mist, dus blijft `plan` leeg. "
                       "Welk teken geeft de modules van beide sets samen?"),
            Mistake("kind", wrong=_MF_LIST,
                    en="`{call}` gives {got}, and it should give {want}: `matrix[role]` is a list, and a list keeps "
                       "only the modules of one role. Which function makes a set of a list?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `matrix[role]` is een lijst, en een lijst houdt "
                       "alleen de modules van één rol. Welke functie maakt een set van een lijst?"),
            Mistake("list", error=_type_error("for |:", "'set'", "'list'"),
                    en="With `{call}`, your function stops with a `TypeError`: `matrix[role]` is a list, and Python "
                       "joins a set only with another set. Which function makes a set of a list?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `matrix[role]` is een lijst, en Python voegt "
                       "een set alleen samen met een andere set. Welke functie maakt een set van een lijst?"),
            Mistake("plus", error=_type_error("for +:", "'set'"),
                    en="With `{call}`, your function stops with a `TypeError`: Python cannot add two sets with `+`. "
                       "Which sign gives the items of two sets together?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: Python kan twee sets niet optellen met `+`. "
                       "Welk teken geeft de items van twee sets samen?"),
            Mistake("key", error=_key_error(("role",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"role\"` with quotes is a key named "
                       "role, and the matrix has none. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"role\"` met aanhalingstekens is een key met "
                       "precies deze vier letters als naam, en de matrix heeft zo'n key niet. Wat gebeurt er zonder "
                       "de aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with `plan` joined with the modules of `role`, as a set.",
                      "nl": "Vervang de `...` door `plan` samen met de modules van `role`, als set."},
            "arguments": _args_text("roles, matrix", {"en": "a list of roles and a role matrix",
                                                      "nl": "een lijst met rollen en een rolmatrix"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `plan` grow, role by role, with the "
                            "modules of each role?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `plan` per rol met de modules van "
                            "elke rol?"},
            "almost": {"en": "Right for the cases the check shows first, each with one role. But `{call}` gives {got}, "
                             "and it should give {want}. Does `plan` keep the modules of the roles before the last "
                             "one?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, elk met één rol. Alleen geeft "
                             "`{call}` {got}, en het moet {want} zijn. Houdt `plan` de modules van de eerdere rollen "
                             "vast?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which person needs the most modules, and why?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wie heeft de meeste modules nodig, en "
                              "waarom?"},
        },
    ),
    "gaps": FunctionBox(
        name="gaps",
        function="gaps",
        start=_GA_START,
        solution=_GA,
        visible=[(_levels("analyst"), _target("developer")), (_levels("team lead"), _target("manager"))],
        hidden=[(_levels("claims handler"), _target("decider")), (_levels("head of claims"), _target("decider")),
                (_levels("head of claims"), _target("manager")), (_levels("data lead"), _target("developer")),
                (_levels("data lead"), _target("manager")), (_levels("claims handler"), _ONE)],
        show=_shown,
        first=[_DOTS],
        picture=gaps_picture,
        mistakes=[
            Mistake("opposite", wrong=_GA_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: with `>`, your function keeps the modules "
                       "where the person is above the level the role asks for. Where is the person short?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>` houdt je functie de modules over waar "
                       "de persoon boven het gevraagde niveau zit. Waar komt de persoon tekort?"),
            Mistake("equal", wrong=_GA_EQUAL,
                    en="`{call}` gives {got}, and it should give {want}: with `<=`, a module where the person already "
                       "has the level the role asks for counts as a gap. Is reaching the level enough?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `<=` telt een module waar de persoon het "
                       "gevraagde niveau al heeft als tekort. Is het niveau halen genoeg?"),
            Mistake("differs", wrong=_GA_DIFFER,
                    en="`{call}` gives {got}, and it should give {want}: with `!=`, a module where the person is above "
                       "the level counts as a gap too. Is a level higher than needed a problem?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `!=` telt ook een module waar de persoon "
                       "boven het niveau zit als tekort. Is een hoger niveau dan nodig een probleem?"),
            Mistake("top", wrong=_GA_TOP,
                    en="`{call}` gives {got}, and it should give {want}: with `< 3`, every module below advanced "
                       "counts, whatever the role asks for. Which value in `target` gives the level of the module?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `< 3` telt elke module onder gevorderd "
                       "mee, wat de rol ook vraagt. Welke waarde in `target` geeft het niveau van de module?"),
            Mistake("key", error=_key_error(("name",)),
                    en="With `{call}`, your function stops with a `KeyError`: `\"name\"` with quotes is a key named "
                       "name, and the dicts have none. What happens without the quotes?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `\"name\"` met aanhalingstekens is een key met "
                       "precies deze vier letters als naam, en de dicts hebben zo'n key niet. Wat gebeurt er zonder "
                       "de aanhalingstekens?"),
            Mistake("dicts", error=_type_error("'<'", "'dict'"),
                    en="With `{call}`, your function stops with a `TypeError`: `levels` and `target` are dicts, and "
                       "Python cannot compare a dict with `<`. Which value belongs to `name` in each dict?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `levels` en `target` zijn dicts, en Python "
                       "kan een dict niet vergelijken met `<`. Welke waarde hoort bij `name` in elke dict?"),
            Mistake("text", matches=_quoted_if, en=_TEXT_MISTAKE["en"], nl=_TEXT_MISTAKE["nl"]),
            Mistake("always", wrong=_ga("True"),
                    en="`{call}` gives {got}, and it should give {want}: your condition always holds, so every module "
                       "of the role counts as a gap. Does it compare the level of the person with the level of the "
                       "role?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt altijd, dus telt elke module "
                       "van de rol als tekort. Vergelijkt je voorwaarde het niveau van de persoon met het niveau "
                       "van de rol?"),
            Mistake("never", wrong=_ga("False"),
                    en="`{call}` gives {got}, and it should give {want}: your condition never holds, so nobody is "
                       "short. Does it compare `levels[name]` with the level of the role?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde klopt nooit, dus komt niemand "
                       "tekort. Vergelijkt je voorwaarde `levels[name]` met het niveau van de rol?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: the level of the person in `name` is below the level "
                            "the role asks for.",
                      "nl": "Vervang de `...` door een voorwaarde: het niveau van de persoon in `name` ligt onder het "
                            "niveau dat de rol vraagt."},
            "arguments": _args_text("levels, target", {"en": "the levels of a person and the levels of a role",
                                                       "nl": "de niveaus van een persoon en de niveaus van een rol"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold when "
                            "`levels[name]` is smaller than the level the role asks for, and only then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde als `levels[name]` "
                            "kleiner is dan het niveau dat de rol vraagt, en alleen dan?"},
            "almost": {"en": "Right for the cases the check shows first, whose gaps are all levels of 0. But `{call}` "
                             "gives {got}, and it should give {want}. Is level 1 enough where the role asks for 2?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met alleen tekorten bij niveau "
                             "0. Alleen geeft `{call}` {got}, en het moet {want} zijn. Is niveau 1 genoeg als de rol 2 "
                             "vraagt?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which person is short in no module of one of "
                              "the person's roles?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wie komt in geen enkele module van een van "
                              "de eigen rollen tekort?"},
        },
    ),
    "progress": FunctionBox(
        name="progress",
        function="progress",
        start=_PR_START,
        solution=_PR,
        visible=[(_done("analyst"), _plan("analyst")), (_done("team lead"), _plan("team lead"))],
        hidden=[(_done("claims handler"), _plan("claims handler")), (_done("head of claims"), _plan("head of claims")),
                (_done("data lead"), _plan("data lead")), (_LAW, _TWO), (_EMPTY, _EMPTY)],
        show=_shown,
        first=[_DOTS],
        picture=progress_picture,
        mistakes=[
            Mistake("union", wrong=_PR_UNION,
                    en="`{call}` gives {got}, and it should give {want}: with the modules in at least one of the two "
                       "sets, the count holds every module of the plan, done or not. Which sign keeps only the "
                       "modules in both sets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met de modules in minstens een van de twee sets "
                       "telt je functie elke module van het plan, klaar of niet. Welk teken houdt alleen de modules "
                       "in beide sets over?"),
            Mistake("left", wrong=_PR_LEFT,
                    en="`{call}` gives {got}, and it should give {want}: `plan - done` holds the modules still to do, "
                       "not the ones done. Which modules are both done and in the plan?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `plan - done` bevat de nog openstaande modules, "
                       "en niet de afgeronde. Welke modules zijn klaar en staan in het plan?"),
            Mistake("whole", wrong=_PR_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: `len(plan)` divided by `len(plan)` is always "
                       "1, so everyone is at 100. Does your count look at `done`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(plan)` gedeeld door `len(plan)` is altijd "
                       "1, dus zit iedereen op 100. Kijkt je telling naar `done`?"),
            Mistake("outside", wrong=_PR_OUTSIDE,
                    en="`{call}` gives {got}, and it should give {want}: `done - plan` holds the modules done outside "
                       "the plan. Which modules are both done and in the plan?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `done - plan` bevat de afgeronde modules buiten "
                       "het plan. Welke modules zijn klaar en staan in het plan?"),
            Mistake("count", error=_type_error("for *:", "'int'", "'set'"),
                    en="With `{call}`, your function stops with a `TypeError`: a set times a number has no meaning in "
                       "Python. Which function gives the number of items in a set?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: een set keer een getal betekent niets in "
                       "Python. Welke functie geeft het aantal items in een set?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of modules that are both in `done` and in `plan`.",
                      "nl": "Vervang de `...` door het aantal modules dat zowel in `done` als in `plan` staat."},
            "arguments": _args_text("done, plan", {"en": "the modules done and the modules of the plan",
                                                   "nl": "de afgeronde modules en de modules van het plan"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your count hold only the modules "
                            "that are done and in the plan?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt je functie alleen de afgeronde modules "
                            "uit het plan?"},
            "almost": {"en": "Right for the cases the check shows first, whose people did only modules of their plan. "
                             "But `{call}` gives {got}, and it should give {want}. Does a module done outside the plan "
                             "count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met alleen afgeronde modules uit "
                             "het eigen plan. Alleen geeft `{call}` {got}, en het moet {want} zijn. Telt een "
                             "module buiten het plan mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: who is furthest along, and who has the most "
                              "left to do?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: wie is het verst, en wie heeft nog het "
                              "meeste te doen?"},
        },
    ),
}

REQUIRED = ["modules_for", "gaps", "progress", "recall"]

CASES = [
    ("modules_for", _MF_START, "empty", None),
    ("modules_for", "", "empty", None),
    ("modules_for", _MF, "correct", None),
    ("modules_for", _mf("set(matrix[role]) | plan"), "correct", None),
    ("modules_for", _mf("plan.union(matrix[role])"), "correct", None),
    ("modules_for", "def modules_for(roles, matrix):\n    plan = set()\n    for role in roles:\n"
                    "        for name in matrix[role]:\n            plan.add(name)\n    return plan\n", "correct", None),
    ("modules_for", _MF_LAST, "almost", None),
    ("modules_for", _MF_AND, "wrong", "empty"),
    ("modules_for", _MF_MINUS, "wrong", "empty"),
    ("modules_for", _mf("set()"), "wrong", "empty"),
    ("modules_for", _MF_LIST, "wrong", "kind"),
    ("modules_for", _MF_RAW, "error", "list"),
    ("modules_for", _MF_PLUS, "error", "plus"),
    ("modules_for", _MF_KEY, "error", "key"),
    ("modules_for", _mf("plan | set(matrx[role])"), "error", None),
    ("modules_for", _mf("plan | set(matrix[role]"), "error", None),
    ("modules_for", _MF.replace("def modules_for(roles, matrix):", "def modules_for(roles):"), "error", "arguments"),
    ("modules_for", _MF.replace("return plan", "answer = plan"), "wrong", "no-return"),
    ("modules_for", _MF.replace("return plan", "print(plan)"), "wrong", "prints"),
    ("modules_for", _MF + "    more = ...\n", "wrong", "dots-left"),
    ("modules_for", "x = 1\n", "wrong", "no-function"),
    ("gaps", _GA_START, "empty", None),
    ("gaps", "", "empty", None),
    ("gaps", _GA, "correct", None),
    ("gaps", _ga("target[name] > levels[name]"), "correct", None),
    ("gaps", _ga("levels[name] <= target[name] - 1"), "correct", None),
    ("gaps", _ga("not levels[name] >= target[name]"), "correct", None),
    ("gaps", _GA_ZERO, "almost", None),
    ("gaps", _GA_ABOVE, "wrong", "opposite"),
    ("gaps", _ga("target[name] < levels[name]"), "wrong", "opposite"),
    ("gaps", _GA_EQUAL, "wrong", "equal"),
    ("gaps", _GA_DIFFER, "wrong", "differs"),
    ("gaps", _GA_TOP, "wrong", "top"),
    ("gaps", _GA_TEXT, "wrong", "text"),
    ("gaps", _ga("True"), "wrong", "always"),
    ("gaps", _ga("False"), "wrong", "never"),
    ("gaps", _GA_KEY, "error", "key"),
    ("gaps", _GA_DICTS, "error", "dicts"),
    ("gaps", _ga("levels[name] < target"), "error", "dicts"),
    ("gaps", _ga("levls[name] < target[name]"), "error", None),
    ("gaps", _ga("levels[name] < target[name]]"), "error", None),
    ("gaps", _GA.replace("def gaps(levels, target):", "def gaps(levels):"), "error", "arguments"),
    ("gaps", _GA.replace("return short", "answer = short"), "wrong", "no-return"),
    ("gaps", _GA.replace("return short", "print(short)"), "wrong", "prints"),
    ("gaps", _GA + "    more = ...\n", "wrong", "dots-left"),
    ("gaps", "x = 1\n", "wrong", "no-function"),
    ("progress", _PR_START, "empty", None),
    ("progress", "", "empty", None),
    ("progress", _PR, "correct", None),
    ("progress", _pr("len(plan & done)"), "correct", None),
    ("progress", _pr("(len(plan) - len(plan - done))"), "correct", None),
    ("progress", _PR_ALL, "almost", None),
    ("progress", _PR_UNION, "wrong", "union"),
    ("progress", _PR_LEFT, "wrong", "left"),
    ("progress", _PR_WHOLE, "wrong", "whole"),
    ("progress", _PR_OUTSIDE, "wrong", "outside"),
    ("progress", _PR_SET, "error", "count"),
    ("progress", _pr("len(don & plan)"), "error", None),
    ("progress", _pr("len(done & plan"), "error", None),
    ("progress", _PR.replace("def progress(done, plan):", "def progress(done):"), "error", "arguments"),
    ("progress", _PR.replace("    return round(", "    answer = round("), "wrong", "unreached"),
    ("progress", _PR.replace("    return round(100 * len(done & plan) / len(plan))",
                             "    print(round(100 * len(done & plan) / len(plan)))"), "wrong", "prints"),
    ("progress", _PR + "    more = ...\n", "wrong", "dots-left"),
    ("progress", "x = 1\n", "wrong", "no-function"),
]
