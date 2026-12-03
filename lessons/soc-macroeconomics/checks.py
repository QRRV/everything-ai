# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson soc-macroeconomics: tfp_gain gives the gain in total factor productivity from the share of
tasks AI takes on and the cost it saves there; labor_effects adds up the productivity, displacement and
reinstatement effects of made-up technologies on labor demand; expected_change gives the expected change in the
wages of a made-up company's workers under a plan, from the outcomes and their probabilities.

Sources, read on 3 December 2026.
- Daron Acemoglu, The Simple Macroeconomics of AI, NBER Working Paper 32487, May 2024,
  https://www.nber.org/papers/w32487, and the version of 12 May 2024 at
  https://economics.mit.edu/sites/default/files/2024-05/The%20Simple%20Macroeconomics%20of%20AI.pdf; published in
  Economic Policy 40(121), 2025, pages 13-58: "a version of Hulten's theorem"; "no more than a 0.66% increase in total
  factor productivity (TFP) over 10 years"; "This calculation implies that 20% of US labor tasks are exposed to AI.";
  "among all exposed tasks, 23% can be profitably performed by AI"; "I take the average labor cost savings to be 27%";
  "average overall cost savings of 14.4%"; GDP grows by 0.93 to 1.16 percent over the next 10 years;
  "productivity gains from AI are unlikely to lead to sizable wage rises."; "AI will further expand the gap between
  capital and labor income as a whole."; "New tasks created with AI can more significantly boost productivity.";
  "some of the new AI-generated tasks are manipulative and may have negative social value". The course multiplies
  20% by 23% itself, which gives 4.6% of all tasks, and 4.6% by 14.4%, which gives 0.66%.
- Daron Acemoglu and Pascual Restrepo, Automation and New Tasks: How Technology Displaces and Reinstates Labor,
  Journal of Economic Perspectives 33(2), Spring 2019, pages 3-30, https://www.aeaweb.org/doi/10.1257/jep.33.2.3,
  in the version of 12 April 2019 at https://www.bu.edu/econ/files/2019/05/JEP_automation_March_29_nber.pdf:
  "Effect of automation on labor demand = Productivity effect + Displacement effect."; "Automation therefore
  increases the size of the pie, but labor gets a smaller slice."; "Effect of new tasks on labor demand = Productivity
  effect + Reinstatement effect."; "The reinstatement effect is the polar opposite of the displacement effect"; the
  threat to jobs and wages comes from so-so technologies "that generate small productivity improvements."; "Examples
  of so-so technologies include automated customer service, which has displaced human service representatives"; "but
  is generally deemed to be low-quality and thus unlikely to have generated large productivity gains."
- Erik Brynjolfsson, The Turing Trap: The Promise & Peril of Human-Like Artificial Intelligence, Daedalus 151(2),
  Spring 2022, pages 272-287,
  https://www.amacad.org/publication/daedalus/turing-trap-promise-peril-human-artificial-intelligence, and
  https://arxiv.org/abs/2201.04200 of 11 January 2022: "a situation I call the Turing Trap"; "being trapped in an
  equilibrium in which those without power have no way to improve their outcomes"; "As machines become better
  substitutes for human labor, workers lose economic and political bargaining power"; "In contrast, when technologies
  augment human capabilities, more of the gains go to human workers."; "augmentation creates new capabilities and new
  products and services, ultimately generating far more value than merely human-like AI"; "With the invention of the
  airplane, a new job category was born: pilots."; "there are currently excess incentives for automation rather than
  augmentation among technologists, business executives, and policy-makers"; "the U.S. tax code currently encourages
  capital investment over investment in labor".

The technologies, their effects and the plans of the company are made up by the course: they show the ideas of the
sources, not their measurements. The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math
import re

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "soc-macroeconomics"
LANGS = ("en", "nl")

EXPOSED = 0.20        # Acemoglu (2024): the share of US labor tasks exposed to AI
PROFITABLE = 0.23     # the share of the exposed tasks that AI can profitably take on
SAVING = 0.144        # the average overall cost saving in the tasks AI takes on
LABOR_SAVING = 0.27   # the average labor cost saving in these tasks
# the cases of the picture of tfp_gain: Acemoglu's numbers, the labor cost saving, and two what-ifs
SCENARIOS = [(0.2, 0.23, 0.144), (0.2, 0.23, 0.27), (0.2, 0.5, 0.144), (0.2, 1.0, 0.144)]
# made-up technologies: the effect on labor demand in percent of productivity, displacement and new tasks
AUTOMATION = {"kiosk": (0.5, -3.0, 0.0), "callbot": (0.5, -2.5, 0.0), "robot": (4.0, -2.5, 0.0)}
TECHS = AUTOMATION | {"assistant": (1.5, -2.0, 1.0), "design_app": (1.0, -0.5, 3.0)}
# made-up plans of a company: the possible changes in percent of the total wages of its workers, each with its
# probability
PLANS = {"automate": [(0.25, -6.0), (0.25, -4.0), (0.25, -2.0), (0.25, 0.0)],
         "augment": [(0.25, -2.0), (0.25, 1.0), (0.25, 4.0), (0.25, 9.0)],
         "new_product": [(0.6, -2.0), (0.4, 10.0)]}


def tfp_gain(exposed, profitable, saving):
    """The gain in total factor productivity in percent, rounded to 2 decimals: the share of all tasks that AI takes
    on, times the cost it saves there."""
    share = exposed * profitable
    return round(100 * share * saving, 2)


def labor_effects(techs):
    """For each technology, its effect on labor demand in percent: productivity plus displacement plus new tasks."""
    effects = {}
    for name, (productivity, displacement, reinstatement) in techs.items():
        effects[name] = productivity + displacement + reinstatement
    return effects


def expected_change(outcomes):
    """The expected change in percent, rounded to 2 decimals: each change times its probability, added up."""
    total = 0
    for probability, change in outcomes:
        total += probability * change
    return round(total, 2)


def numbers() -> dict:
    """The numbers the text uses, worked out from the data."""
    effects = labor_effects(TECHS)
    return {
        "share": round(100 * EXPOSED * PROFITABLE, 1),
        "tfp": [tfp_gain(*s) for s in SCENARIOS],
        "effects": effects,
        "so_so": [name for name, v in effects.items() if v < 0],
        "without_new": {name: p + d for name, (p, d, r) in TECHS.items()},
        "plans": {name: expected_change(o) for name, o in PLANS.items()},
        "means": {name: round(sum(c for _, c in o) / len(o), 2) for name, o in PLANS.items()},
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



IDEA_TEXT = {
    "en": {
        "title": "A small gain, and who gets it",
        "rows": [("all tasks", "100%"), ("exposed to AI", "20%"), ("profitable for AI", "23% of 20% = 4.6%")],
        "sum": "× 14.4% cost saving in these tasks = +0.66% TFP in 10 years",
        "boxes": [["So-so automation", "replaces workers, but", "adds little productivity"],
                  ["Turing trap", "AI that imitates people:", "workers lose bargaining power"]],
        "sources": ["Acemoglu (2024); Acemoglu and Restrepo (2019);",
                    "Brynjolfsson (2022). The course multiplies the shares."],
        "alt": "Three bars: all tasks, 100 percent; tasks exposed to AI, 20 percent; tasks AI can profitably take on, "
               "23 percent of these 20 percent, 4.6 percent of all tasks. Times a cost saving of 14.4 percent in these "
               "tasks, total factor productivity grows 0.66 percent in ten years. Below, two boxes: so-so automation "
               "replaces workers but adds little productivity; in the Turing trap, AI imitates people and workers "
               "lose bargaining power.",
    },
    "nl": {
        "title": "Een kleine winst, en voor wie",
        "rows": [("alle taken", "100%"), ("blootgesteld aan AI", "20%"), ("lonend voor AI", "23% van 20% = 4,6%")],
        "sum": "× 14,4% kostenbesparing in deze taken = +0,66% TFP in 10 jaar",
        "boxes": [["So-so automation", "vervangt werkenden, maar", "voegt weinig productiviteit toe"],
                  ["Turingval", "AI als kopie van mensen:", "werkenden krijgen minder macht"]],
        "sources": ["Acemoglu (2024); Acemoglu en Restrepo (2019);",
                    "Brynjolfsson (2022). De course vermenigvuldigt zelf."],
        "alt": "Drie balken: alle taken, 100 procent; taken blootgesteld aan AI, 20 procent; taken met winst voor AI, "
               "23 procent van deze 20 procent, 4,6 procent van alle taken. Keer een kostenbesparing van 14,4 procent "
               "in deze taken groeit de totale factorproductiviteit 0,66 procent in tien jaar. Daaronder twee vakken: "
               "so-so automation vervangt werkenden maar voegt weinig productiviteit toe; in de Turingval bootst AI "
               "mensen na, en werkenden krijgen minder onderhandelingsmacht.",
    },
}


def idea_picture(lang: str) -> str:
    """Ink only: three bars from all tasks to the share AI can profitably take on, the sum that gives the growth of
    TFP, and two boxes for so-so automation and the Turing trap."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 11, 700, ink)]
    for k, ((label, value), share) in enumerate(zip(w["rows"], (1.0, EXPOSED, EXPOSED * PROFITABLE))):
        y = 26 + 19 * k
        width = 170 * share
        parts += [_t(8, y + 9, label, 8.5, 600, ink), _rect(112, y, width, 12, "var(--ea-inset)", ink3, rx=2),
                  _t(112 + width + 5, y + 9, value, 8.5, 700 if k == 2 else 500, ink if k == 2 else ink2)]
    parts += [_line(8, 90, 322, 90, ink3, 0.6), _t(8, 104, w["sum"], 8.5, 700, ink)]
    for k, lines in enumerate(w["boxes"]):
        x = 8 + 162 * k
        parts.append(_rect(x, 114, 152, 44, "none", ink3, rx=3))
        parts += [_t(x + 7, 128 + 12 * j, line, 8.5 if j == 0 else 8, 700 if j == 0 else 500, ink if j == 0 else ink2)
                  for j, line in enumerate(lines)]
    parts += [_line(8, 168, 322, 168, ink3, 0.8),
              _t(8, 180, w["sources"][0], 8, 500, ink3), _t(8, 191, w["sources"][1], 8, 500, ink3)]
    return _svg(198, w["alt"], parts)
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


# ======== the pictures of the learner's functions =======================================================================

YOURS_TEXT = {
    "en": {
        "yours": {"tfp_gain": "your tfp_gain", "labor_effects": "your labor_effects",
                  "expected_change": "your expected_change"},
        "alt": {"tfp_gain": "For the numbers of Acemoglu and three what-ifs, the growth of TFP in ten years in "
                            "percent that your tfp_gain gives: {rows}.",
                "labor_effects": "For five made-up technologies, the three effects on labor demand and the total "
                                 "your labor_effects gives: {rows}.",
                "expected_change": "For three made-up plans, the possible changes in the total wages of the workers "
                                   "and the expected change your expected_change gives: {rows}."},
        "tfp_gain": {
            "title": "Your tfp_gain, case by case",
            "intro": "For the numbers of Acemoglu and three what-ifs, a bar as long as the growth of TFP in ten years "
                     "that your `tfp_gain(exposed, profitable, saving)` gives, in percent, with a gray line at the "
                     "course's answer. Under each label, the three numbers of the call.",
            "none": "No picture yet: once your function gives a number for each case, it appears here.",
            "right": "Right: with the numbers of Acemoglu, AI takes on 23 percent of the 20 percent exposed tasks, "
                     "4.6 percent of all tasks, and saves 14.4 percent of their cost there: TFP grows 0.66 percent in "
                     "ten years. With the labor saving of 27 percent, it is 1.24. Even if AI took on every exposed "
                     "task, it would be 2.88.",
            "add": "Your bars are far too long: they hold the sum of two shares. Which share of all tasks is 23 "
                   "percent of 20 percent?",
            "profitable": "Your bars count 23 percent of all tasks, not of the exposed ones. What do you multiply "
                          "`profitable` by?",
            "exposed": "Your bars count every exposed task, as if each one were profitable. What do you multiply "
                       "`exposed` by?",
            "hundred": "Your bars are 100 times too long: the `return` line already multiplies by 100. Can you leave the "
                       "100 out of `share`?",
            "fixed": "Your last two bars are as short as the first: your code uses 23 percent, whatever `profitable` "
                     "is. Does your code use the `profitable` it gets?",
            "off": "Some numbers differ from the course. Does `share` hold `exposed` times `profitable`?",
            "elsewhere": "Right for these four cases, all with 20 percent exposed tasks, but not in every case of the "
                         "check. Does your code use the `exposed` it gets?",
            "head": "growth of TFP in 10 years, in %",
            "rows": ["Acemoglu", "labor saving", "half profitable", "all profitable"],
            "count": "right for {n} of 4 cases",
        },
        "labor_effects": {
            "title": "Your labor_effects, technology by technology",
            "intro": "For each made-up technology of `C.TECHS`, a bar for each effect on labor demand: productivity to "
                     "the right, displacement to the left, new tasks to the right. The colored line is the total your "
                     "labor_effects gives, the gray line the course's, and the cell holds your number.",
            "none": "No picture yet: once your function gives a number for each technology, it appears here.",
            "right": "Right: the kiosk and the callbot replace workers and save little, so labor demand falls by 2.5 "
                     "and 2 percent: so-so automation. The robot replaces workers too, but it saves so much that "
                     "demand rises. The assistant gives 0.5 thanks to its new tasks; without them, it would give "
                     "-0.5.",
            "new": "Your totals for `assistant` and `design_app` leave out their new tasks. Which effect of `C.TECHS` is "
                   "missing?",
            "minus": "Your totals are too high where workers are replaced: subtracting a negative displacement adds "
                     "jobs. How do you add a negative effect?",
            "only": "Your totals hold only the productivity effect, and every technology looks good for jobs. Which "
                    "two effects are missing?",
            "loss": "Your totals leave out the productivity effect, and even the robot lowers labor demand. Which "
                    "effect is missing?",
            "off": "Some totals differ from the course. Does each total add up `productivity`, `displacement` and "
                   "`reinstatement`?",
            "elsewhere": "Right for these five technologies, but not in every case of the check. Does your code work "
                         "for any dict of technologies?",
            "legend": ["productivity", "displacement", "new tasks"],
            "head": "effect on labor demand, in %",
            "extra": "names the course does not know: {names}",
            "count": "right for {n} of 5 technologies",
        },
        "expected_change": {
            "title": "Your expected_change, plan by plan",
            "intro": "For each made-up plan of `C.PLANS`, a circle for each possible change in the total wages of the "
                     "workers, larger when it is more likely. The colored line is the expected change your "
                     "expected_change gives, the gray line the course's, and the cell holds your number.",
            "none": "No picture yet: once your function gives a number for each plan, it appears here.",
            "right": "Right: with automation, the workers can expect 3 percent less in wages; with augmentation, 3 "
                     "percent more. The new product gives 2.8: a large gain with a probability of 40 percent, a small "
                     "drop with 60 percent. The plain mean of its two outcomes is 4: too high.",
            "sum": "Your lines are too far out: each change counts in full, without its probability. What do you "
                   "multiply each change by?",
            "prob": "All your lines are at 1: you add up the probabilities. What does each probability weigh?",
            "add": "Your lines are far off: adding a probability and a change mixes two different things. How do you "
                   "weigh a change by its probability?",
            "mean": "Your line for `new_product` is at the plain mean of its outcomes, 4, as if both were equally "
                    "likely. Does your code weigh each change by its own probability?",
            "off": "Some numbers differ from the course. Does `total` grow by `probability` times `change`?",
            "elsewhere": "Right for these three plans, but not in every case of the check. Does your code work for any "
                         "list of outcomes?",
            "head": "change in total wages, in %",
            "count": "right for {n} of 3 plans",
        },
    },
    "nl": {
        "yours": {"tfp_gain": "jouw tfp_gain", "labor_effects": "jouw labor_effects",
                  "expected_change": "jouw expected_change"},
        "alt": {"tfp_gain": "Voor de getallen van Acemoglu en drie andere gevallen de groei van de TFP in tien jaar "
                            "in procent volgens jouw tfp_gain: {rows}.",
                "labor_effects": "Voor vijf verzonnen technologieën de drie effecten op de vraag naar arbeid en het "
                                 "totaal volgens jouw labor_effects: {rows}.",
                "expected_change": "Voor drie verzonnen plannen de mogelijke veranderingen in de totale lonen van de "
                                   "werkenden en de verwachte verandering volgens jouw expected_change: {rows}."},
        "tfp_gain": {
            "title": "Jouw tfp_gain, geval voor geval",
            "intro": "Voor de getallen van Acemoglu en drie andere gevallen een balk zo lang als de groei van de TFP "
                     "in tien jaar volgens jouw `tfp_gain(exposed, profitable, saving)`, in procent, met een grijze "
                     "lijn op het antwoord van de course. Onder elk label staan de drie getallen van de aanroep.",
            "none": "Nog geen afbeelding: zodra je functie voor elk geval een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: met de getallen van Acemoglu neemt AI 23 procent over van de 20 procent blootgestelde "
                     "taken, 4,6 procent van alle taken, en bespaart daar 14,4 procent van de kosten: de TFP groeit "
                     "0,66 procent in tien jaar. Met de besparing op arbeid van 27 procent is het 1,24. Zelfs als AI "
                     "elke blootgestelde taak overnam, was het 2,88.",
            "add": "Je balken zijn veel te lang: de balken tonen de som van twee aandelen. Welk aandeel van alle taken is 23 "
                   "procent van 20 procent?",
            "profitable": "Je balken tellen 23 procent van alle taken, niet van de blootgestelde taken. Waarmee "
                          "vermenigvuldig je `profitable`?",
            "exposed": "Je balken tellen elke blootgestelde taak, alsof elke taak loont. Waarmee vermenigvuldig je "
                       "`exposed`?",
            "hundred": "Je balken zijn 100 keer te lang: de `return`-regel vermenigvuldigt al met 100. Kun je de 100 uit "
                       "`share` weglaten?",
            "fixed": "Je laatste twee balken zijn even kort als de eerste: je code rekent met 23 procent, wat "
                     "`profitable` ook is. Gebruikt je code de `profitable` van de aanroep?",
            "off": "Sommige getallen wijken af van de course. Bevat `share` `exposed` keer `profitable`?",
            "elsewhere": "Goed voor deze vier gevallen, alle met 20 procent blootgestelde taken, maar niet in elk geval "
                         "van de check. Gebruikt je code de `exposed` van de aanroep?",
            "head": "groei van de TFP in 10 jaar, in %",
            "rows": ["Acemoglu", "besparing op arbeid", "helft loont", "alles loont"],
            "count": "goed voor {n} van de 4 gevallen",
        },
        "labor_effects": {
            "title": "Jouw labor_effects, technologie voor technologie",
            "intro": "Voor elke verzonnen technologie van `C.TECHS` een balk voor elk effect op de vraag naar arbeid: "
                     "productiviteit naar rechts, verdringing naar links, nieuwe taken naar rechts. De gekleurde "
                     "streep is het totaal volgens jouw labor_effects, de grijze streep het totaal van de course, en "
                     "het vak bevat je getal.",
            "none": "Nog geen afbeelding: zodra je functie voor elke technologie een getal geeft, verschijnt de "
                    "afbeelding hier.",
            "right": "Goed: de kiosk en de callbot vervangen werkenden en besparen weinig, en zo daalt de vraag naar "
                     "arbeid met 2,5 en 2 procent: so-so automation. Ook de robot vervangt werkenden, maar bespaart "
                     "zoveel dat de vraag stijgt. De assistent geeft 0,5 dankzij nieuwe taken; zonder nieuwe taken "
                     "was het -0,5.",
            "new": "Je totalen voor `assistant` en `design_app` laten de nieuwe taken weg. Welk effect uit `C.TECHS` "
                   "ontbreekt?",
            "minus": "Je totalen zijn te hoog bij vervangen werk: een negatieve verdringing aftrekken telt banen op. "
                     "Hoe tel je een negatief effect op?",
            "only": "Je totalen bevatten alleen het productiviteitseffect, en elke technologie lijkt goed voor banen. "
                    "Welke twee effecten ontbreken?",
            "loss": "Je totalen laten het productiviteitseffect weg, en zelfs de robot verlaagt de vraag naar arbeid. "
                    "Welk effect ontbreekt?",
            "off": "Sommige totalen wijken af van de course. Telt elk totaal `productivity`, `displacement` en "
                   "`reinstatement` op?",
            "elsewhere": "Goed voor deze vijf technologieën, maar niet in elk geval van de check. Werkt je code voor "
                         "elke dict met technologieën?",
            "legend": ["productiviteit", "verdringing", "nieuwe taken"],
            "head": "effect op de vraag naar arbeid, in %",
            "extra": "namen buiten de course: {names}",
            "count": "goed voor {n} van de 5 technologieën",
        },
        "expected_change": {
            "title": "Jouw expected_change, plan voor plan",
            "intro": "Voor elk verzonnen plan van `C.PLANS` een cirkel voor elke mogelijke verandering in de totale "
                     "lonen van de werkenden, groter bij een grotere kans. De gekleurde streep is de verwachte "
                     "verandering volgens jouw expected_change, de grijze streep het antwoord van de course, en het "
                     "vak bevat je getal.",
            "none": "Nog geen afbeelding: zodra je functie voor elk plan een getal geeft, verschijnt de afbeelding "
                    "hier.",
            "right": "Goed: met automatisering kunnen de werkenden 3 procent minder loon verwachten, met augmentatie 3 "
                     "procent meer. Het nieuwe product geeft 2,8: een grote winst met een kans van 40 procent, een "
                     "kleine daling met 60 procent. Het gewone gemiddelde van de twee uitkomsten is 4: te hoog.",
            "sum": "Je strepen staan te ver naar buiten: elke verandering telt volledig mee, zonder de kans. Waarmee "
                   "vermenigvuldig je elke verandering?",
            "prob": "Al je strepen staan op 1: je telt de kansen op. Wat weegt elke kans?",
            "add": "Je strepen staan ver naast de course: een kans en een verandering optellen haalt twee "
                   "verschillende dingen door elkaar. Hoe weeg je een verandering met de kans?",
            "mean": "Je streep voor `new_product` staat op het gewone gemiddelde van de uitkomsten, 4, alsof beide even "
                    "waarschijnlijk zijn. Weegt je code elke verandering met de eigen kans?",
            "off": "Sommige getallen wijken af van de course. Groeit `total` met `probability` keer `change`?",
            "elsewhere": "Goed voor deze drie plannen, maar niet in elk geval van de check. Werkt je code voor elke "
                         "lijst met uitkomsten?",
            "head": "verandering in totale lonen, in %",
            "count": "goed voor {n} van de 3 plannen",
        },
    },
}
_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"


def _py(v):
    """A value of the learner's as plain Python: a number of NumPy as an int, a float or a bool."""
    return v.item() if hasattr(v, "item") and not isinstance(v, (str, bytes)) else v


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a value as Python prints it, a float with its decimal point. Text with a backtick or a
    brace goes in a code element with the braces as entities, so it cannot read as a placeholder."""
    text_ = _written(_py(v)) if isinstance(_py(v), (dict, list, tuple, set, frozenset, float)) else check._as_value(_py(v))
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


def _number(v) -> bool:
    """True for a finite number that is not True or False."""
    v = _py(v)
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _which(mine: list, variants: dict) -> str:
    """The key of the first known answer that gives the same picture as the learner's, or "off"."""
    for key, rows in variants.items():
        if len(mine) == len(rows) and all(check.same_value(a, b) for a, b in zip(mine, rows)):
            return key
    return "off"


def _d(v: float, lang: str) -> str:
    """A number of the data as the text writes it, with a decimal comma in Dutch."""
    text_ = f"{v:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _pct(share: float, lang: str) -> str:
    """A share of the data as a percentage, such as 14.4% (14,4% in Dutch)."""
    return _d(round(100 * share, 1), lang) + "%"


def _learner(v) -> str:
    """A value of the learner's in a cell, with its decimal point in both languages."""
    return _cut(_written(v))


def _numbers_of(seen, cases: list):
    """The learner's function on each case, as a list of plain numbers, or None."""
    fn = _fn(seen)
    if fn is None:
        return None, None
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(got) is not list or len(got) != len(cases) or not all(_number(g) for g in got):
        return fn, None
    return fn, [_py(g) for g in got]


def _mark(x: float, y: float, good: bool, half: float = 10.0) -> str:
    """The learner's answer as a short upright line, blue when right and purple when it differs from the course."""
    return _line(x, y - half, x, y + half, _COLORS[0] if good else _COLORS[1], 2.2)


_TB, _TPX = 124.0, 48.0   # tfp_gain: where the bars start, and the pixels for one percent


def _tfp_values(share) -> list:
    """tfp_gain for each case of the picture, with share(exposed, profitable) in the place of the course's share."""
    return [round(100 * share(e, p) * s, 2) for e, p, s in SCENARIOS]


def tfp_gain_picture(seen) -> str:
    """For each case of the picture, a bar as long as the growth of TFP the learner's tfp_gain gives, with a gray line
    at the course's answer and the learner's number in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["tfp_gain"]
    fn, got = _numbers_of(seen, SCENARIOS)
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [tfp_gain(*s) for s in SCENARIOS]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(_TB, 30, w["head"], 8, 600, ink2)]
    for v in (0, 1, 2, 3):
        parts += [_t(_TB + v * _TPX, 42, str(v), 8, 500, ink3, "middle"),
                  _line(_TB + v * _TPX, 46, _TB + v * _TPX, 46 + 26 * len(SCENARIOS), ink3, 0.8 if v == 0 else 0.5,
                        "" if v == 0 else "2 2")]
    alt_rows = []
    for k, (e, p, s) in enumerate(SCENARIOS):
        y = 60 + 26 * k
        length = min(max(got[k], 0), 3.3) * _TPX
        parts += [_t(8, y, w["rows"][k], 8.5, 600, ink2),
                  _t(8, y + 10, f"{_pct(e, lang)} × {_pct(p, lang)} × {_pct(s, lang)}", 8, 500, ink3),
                  _rect(_TB, y - 5, length, 10, "var(--ea-pred-wash)" if good[k] else "var(--ea-loss-wash)",
                        pred if good[k] else loss, rx=2),
                  _line(_TB + want[k] * _TPX, y - 8, _TB + want[k] * _TPX, y + 8, ink3, 1.6)]
        parts += _number_cell(292, y - 5.5, _learner(got[k]), good[k], 30)
        alt_rows.append(f"{w['rows'][k]} {got[k]:g}")
    height = _foot(w, parts, 60 + 26 * len(SCENARIOS) - 6, sum(good), off, [])
    if off:
        key = _which(got, {"add": _tfp_values(lambda e, p: e + p),
                           "profitable": _tfp_values(lambda e, p: p),
                           "exposed": _tfp_values(lambda e, p: e),
                           "hundred": _tfp_values(lambda e, p: 100 * e * p),
                           "fixed": _tfp_values(lambda e, p: e * 0.23)})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, tfp_gain):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("tfp_gain", lang, parts, height, off, alt_rows, note)


_LZ, _LPX, _LLO, _LHI = 184.0, 13.0, -4.5, 6.5   # labor_effects: the zero line, the pixels for one percent, the ends


def _lx(v: float) -> float:
    return _LZ + min(max(v, _LLO), _LHI) * _LPX


def _effects_of(seen):
    """The learner's labor_effects on C.TECHS: the function, the totals in the order of C.TECHS or None, and the
    names the course does not know."""
    fn = _fn(seen)
    if fn is None:
        return None, None, []
    got = _call(lambda: fn(copy.deepcopy(TECHS)))
    if not isinstance(got, dict) or not all(name in got and _number(got[name]) for name in TECHS):
        return fn, None, []
    return fn, [_py(got[name]) for name in TECHS], [k for k in got if k not in TECHS]


def labor_effects_picture(seen) -> str:
    """For each made-up technology, a thin bar for each of its three effects from a zero line, the learner's total as a
    colored line and in a cell, and the course's total as a gray line."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["labor_effects"]
    fn, got, extra = _effects_of(seen)
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    effects = labor_effects(TECHS)
    want = [effects[name] for name in TECHS]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    styles = [("var(--ea-inset)", ink3), (ink3, ink3), ("none", ink2)]
    parts = []
    for j, (label, (fill, stroke)) in enumerate(zip(w["legend"], styles)):
        x = 8 + 104 * j
        parts += [_rect(x, 23, 12, 5, fill, stroke, rx=1), _t(x + 16, 28, label, 8, 500, ink2)]
    parts.append(_t(8, 44, w["head"], 8, 600, ink2))
    for v in (-4, -2, 0, 2, 4, 6):
        parts += [_t(_lx(v), 56, str(v), 8, 500, ink3, "middle"),
                  _line(_lx(v), 60, _lx(v), 60 + 26 * len(TECHS), ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2")]
    alt_rows = []
    for k, (name, values) in enumerate(TECHS.items()):
        y = 74 + 26 * k
        parts.append(_t(8, y + 3, name, 8.5, 600, ink2, font=_MONO))
        for j, (v, (fill, stroke)) in enumerate(zip(values, styles)):
            start, end = sorted((_lx(0), _lx(v)))
            parts.append(_rect(start, y - 7 + 5 * j, end - start, 4, fill, stroke, rx=0))
        parts += [_line(_lx(want[k]), y - 9, _lx(want[k]), y + 9, ink3, 1.6), _mark(_lx(got[k]), y, good[k], 11)]
        parts += _number_cell(292, y - 5.5, _learner(got[k]), good[k], 30)
        alt_rows.append(f"{name} {got[k]:g}")
    height = _foot(w, parts, 74 + 26 * len(TECHS) - 8, sum(good), off, extra)
    if off:
        key = _which(got, {"new": [p + d for p, d, r in TECHS.values()],
                           "minus": [p - d + r for p, d, r in TECHS.values()],
                           "only": [p for p, d, r in TECHS.values()],
                           "loss": [d + r for p, d, r in TECHS.values()]})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, labor_effects):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("labor_effects", lang, parts, height, off, alt_rows, note)


_EZ, _EPX, _ELO, _EHI = 184.0, 8.5, -8.0, 11.5   # expected_change: the zero line, the pixels for one percent, the ends


def _ex(v: float) -> float:
    return _EZ + min(max(v, _ELO), _EHI) * _EPX


def _plan_values(add) -> list:
    """expected_change for each plan of the picture, with add(probability, change) in the place of the course's
    term."""
    return [round(sum(add(p, c) for p, c in outcomes), 2) for outcomes in PLANS.values()]


def expected_change_picture(seen) -> str:
    """For each made-up plan, a circle for each outcome at its change, larger when it is more likely, the course's
    expected change as a gray line, and the learner's as a colored line and in a cell."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["expected_change"]
    fn, got = _numbers_of(seen, [(outcomes,) for outcomes in PLANS.values()])
    if got is None:
        return _none(w)
    pred, loss, ink, ink2, ink3 = _COLORS
    want = [expected_change(outcomes) for outcomes in PLANS.values()]
    good = [check.same_value(g, v) for g, v in zip(got, want)]
    off = not all(good)
    parts = [_t(8, 30, w["head"], 8, 600, ink2)]
    for v in (-8, -4, 0, 4, 8):
        parts += [_t(_ex(v), 44, str(v), 8, 500, ink3, "middle"),
                  _line(_ex(v), 48, _ex(v), 48 + 30 * len(PLANS), ink3, 0.8 if v == 0 else 0.5, "" if v == 0 else "2 2")]
    alt_rows = []
    for k, (name, outcomes) in enumerate(PLANS.items()):
        y = 63 + 30 * k
        parts.append(_t(8, y + 3, name, 8.5, 600, ink2, font=_MONO))
        for p, c in outcomes:
            parts.append(f'<circle cx="{_ex(c):.1f}" cy="{y:.1f}" r="{1.5 + 7 * p:.1f}" '
                         f'style="fill:var(--ea-inset);stroke:{ink3};stroke-width:1.1"/>')
        parts += [_line(_ex(want[k]), y - 10, _ex(want[k]), y + 10, ink3, 1.6), _mark(_ex(got[k]), y, good[k], 12)]
        parts += _number_cell(292, y - 5.5, _learner(got[k]), good[k], 30)
        alt_rows.append(f"{name} {got[k]:g}")
    height = _foot(w, parts, 63 + 30 * len(PLANS) - 10, sum(good), off, [])
    if off:
        key = _which(got, {"sum": _plan_values(lambda p, c: c),
                           "prob": _plan_values(lambda p, c: p),
                           "add": _plan_values(lambda p, c: p + c),
                           "mean": [round(sum(c for _, c in o) / len(o), 2) for o in PLANS.values()]})
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, expected_change):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("expected_change", lang, parts, height, off, alt_rows, note)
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
    return repr(_py(value)).replace("'", '"')


def _named(value) -> Named:
    """A list, set or dict made up for a case, written as Python writes it."""
    return Named(value, _written(value))


_AUTOMATION = Named(AUTOMATION, "C.AUTOMATION")
_TECHS = Named(TECHS, "C.TECHS")
_PLAN = {name: Named(outcomes, f'C.PLANS["{name}"]') for name, outcomes in PLANS.items()}


def _tg(fill: str) -> str:
    return f"def tfp_gain(exposed, profitable, saving):\n    share = {fill}\n    return round(100 * share * saving, 2)\n"


_TG_START = _tg("...")
_TG = _tg("exposed * profitable")
_TG_FIXED = _tg("exposed * 0.23")                 # almost: Acemoglu's 23 percent as a fixed number
_TG_ADD = _tg("exposed + profitable")
_TG_PROFITABLE = _tg("profitable")
_TG_EXPOSED = _tg("exposed")
_TG_HUNDRED = _tg("100 * exposed * profitable")
_TG_CALL = _tg("profitable(exposed)")
_TG_NP = _tg("np.prod([exposed, profitable])")


def _le(fill: str) -> str:
    return ("def labor_effects(techs):\n    effects = {}\n"
            "    for name, (productivity, displacement, reinstatement) in techs.items():\n"
            f"        effects[name] = {fill}\n    return effects\n")


_LE_START = _le("...")
_LE = _le("productivity + displacement + reinstatement")
_LE_NEW = _le("productivity + displacement")    # almost: without the new tasks
_LE_MINUS = _le("productivity - displacement + reinstatement")
_LE_ONLY = _le("productivity")
_LE_LOSS = _le("displacement + reinstatement")
_LE_NAME = _le("name + productivity")
_LE_TUPLE = _le("techs[name] + reinstatement")


def _ec(fill: str) -> str:
    return ("def expected_change(outcomes):\n    total = 0\n    for probability, change in outcomes:\n"
            f"        total += {fill}\n    return round(total, 2)\n")


_EC_START = _ec("...")
_EC = _ec("probability * change")
_EC_MEAN = _ec("change / len(outcomes)")         # almost: every outcome counts the same
_EC_SUM = _ec("change")
_EC_PROB = _ec("probability")
_EC_ADD = _ec("probability + change")
_EC_LIST = _ec("probability * outcomes")
_EC_INDEX = _ec("outcomes[probability]")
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


def _attr_error(name: str):
    """A test on an AttributeError for the attribute name, such as a method a list does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, AttributeError) and f"'{name}'" in str(e)
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a key written without its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and getattr(e, "name", None) in names
    return test


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "tfp_gain": FunctionBox(
        name="tfp_gain",
        function="tfp_gain",
        start=_TG_START,
        solution=_TG,
        visible=[(0.2, 0.23, 0.144), (0.2, 0.23, 0.27)],
        hidden=[(0.2, 0.5, 0.144), (0.3, 0.23, 0.144), (0.2, 0.0, 0.144), (1.0, 1.0, 0.144)],
        show=_shown,
        first=[_DOTS],
        picture=tfp_gain_picture,
        mistakes=[
            Mistake("add", wrong=_TG_ADD,
                    en="`{call}` gives {got}, and it should give {want}: the sum of the two shares is larger than "
                       "either of them, while AI takes on 23 percent of the 20 percent of tasks it can reach. What "
                       "gives a share of a share?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de som van de twee aandelen is groter dan elk "
                       "aandeel apart, terwijl AI 23 procent neemt van de 20 procent taken binnen bereik. Wat geeft "
                       "een aandeel van een aandeel?"),
            Mistake("profitable", wrong=_TG_PROFITABLE,
                    en="`{call}` gives {got}, and it should give {want}: `profitable` is a share of the exposed tasks, "
                       "not of all tasks. Which share of all tasks does AI take on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `profitable` is een aandeel van de "
                       "blootgestelde taken, niet van alle taken. Welk aandeel van alle taken neemt AI over?"),
            Mistake("exposed", wrong=_TG_EXPOSED,
                    en="`{call}` gives {got}, and it should give {want}: not every exposed task is worth taking on, "
                       "only the share `profitable` of them. What do you multiply `exposed` by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: niet elke blootgestelde taak loont, alleen het "
                       "aandeel `profitable` ervan. Waarmee vermenigvuldig je `exposed`?"),
            Mistake("hundred", wrong=_TG_HUNDRED,
                    en="`{call}` gives {got}, and it should give {want}: the `return` line already multiplies by 100, "
                       "so `share` should stay a share, such as 0.046. Can you leave the 100 out?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de `return`-regel vermenigvuldigt al met 100, "
                       "en zo hoort `share` een aandeel te blijven, zoals 0,046. Kun je de 100 weglaten?"),
            Mistake("call", error=_type_error("not callable"),
                    en="With `{call}`, your function stops with a `TypeError`: `profitable` is a number, and a number "
                       "cannot be called with parentheses. Which sign multiplies two numbers?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `profitable` is een getal, en een getal kun "
                       "je niet aanroepen met haakjes. Welk teken vermenigvuldigt twee getallen?"),
            Mistake("np", error=_name_error(("np",)),
                    en="With `{call}`, your function stops with a `NameError`: the box does not import NumPy, so "
                       "Python does not know `np`. Which sign multiplies two numbers without NumPy?",
                    nl="Met `{call}` stopt je functie met een `NameError`: het vak importeert NumPy niet, en zo kent "
                       "Python `np` niet. Welk teken vermenigvuldigt twee getallen zonder NumPy?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of all tasks that AI takes on.",
                      "nl": "Vervang de `...` door het aandeel van alle taken dat AI overneemt."},
            "arguments": _args_text("exposed, profitable, saving", {"en": "two shares and a cost saving",
                                                                    "nl": "twee aandelen en een kostenbesparing"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `share` hold the share of all tasks "
                            "that AI takes on, a share of a share?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `share` het aandeel van alle taken "
                            "dat AI overneemt, een aandeel van een aandeel?"},
            "almost": {"en": "Right for the cases the check shows first, with the 23 percent of Acemoglu. But "
                             "`{call}` gives {got}, and it should give {want}. Does your code use the `profitable` it "
                             "gets?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met de 23 procent van "
                             "Acemoglu. Alleen geeft `{call}` {got}, en het moet {want} zijn. Gebruikt je code de "
                             "`profitable` van de aanroep?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how much does TFP grow in ten years with the "
                              "numbers of Acemoglu, and how much if AI took on every exposed task?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel groeit de TFP in tien jaar met de "
                              "getallen van Acemoglu, en hoeveel als AI elke blootgestelde taak overnam?"},
        },
    ),
    "labor_effects": FunctionBox(
        name="labor_effects",
        function="labor_effects",
        start=_LE_START,
        solution=_LE,
        visible=[(_AUTOMATION,), (_named({"spreadsheet": (5.0, -1.5, 0.0)}),)],
        hidden=[(_TECHS,), (_named({"chatbot": (0.5, -1.0, 1.0)}),), (_named({}),)],
        show=_shown,
        first=[_DOTS],
        picture=labor_effects_picture,
        mistakes=[
            Mistake("minus", wrong=_LE_MINUS,
                    en="`{call}` gives {got}, and it should give {want}: `displacement` is already negative, such as "
                       "`-3.0`, so subtracting it adds jobs instead of taking them away. How do you add a negative "
                       "effect?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `displacement` is al negatief, zoals `-3.0`, "
                       "en zo telt aftrekken er banen bij op in plaats van banen weg te halen. Hoe tel je een "
                       "negatief effect op?"),
            Mistake("only", wrong=_LE_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: your effects hold only the productivity "
                       "effect, so every technology looks good for jobs. Which two effects are missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je effecten bevatten alleen het "
                       "productiviteitseffect, en zo lijkt elke technologie goed voor banen. Welke twee effecten "
                       "ontbreken?"),
            Mistake("loss", wrong=_LE_LOSS,
                    en="`{call}` gives {got}, and it should give {want}: your effects leave out the productivity "
                       "effect, while cheaper production raises the demand for labor in other tasks. Which effect is "
                       "missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je effecten laten het productiviteitseffect "
                       "weg, terwijl goedkopere productie de vraag naar arbeid in andere taken verhoogt. Welk effect "
                       "ontbreekt?"),
            Mistake("name", error=_type_error("can only concatenate str"),
                    en="With `{call}`, your function stops with a `TypeError`: `name` is text, such as `\"kiosk\"`, "
                       "and Python cannot add text and a number. Which names hold the three effects?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `name` is tekst, zoals `\"kiosk\"`, en "
                       "Python kan tekst en een getal niet optellen. Welke namen bevatten de drie effecten?"),
            Mistake("tuple", error=_type_error("can only concatenate tuple"),
                    en="With `{call}`, your function stops with a `TypeError`: `techs[name]` is the whole tuple of "
                       "three effects, and Python cannot add a tuple and a number. Which names hold the effects one "
                       "by one?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `techs[name]` is de hele tuple met drie "
                       "effecten, en Python kan een tuple en een getal niet optellen. Welke namen bevatten de "
                       "effecten los?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the effect of the technology on labor demand: its three effects "
                            "added up.",
                      "nl": "Vervang de `...` door het effect van de technologie op de vraag naar arbeid: de drie "
                            "effecten bij elkaar opgeteld."},
            "arguments": _args_text("techs", {"en": "a dict of technologies", "nl": "een dict met technologieën"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each value hold the productivity "
                            "effect, the displacement effect and the effect of new tasks added up?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat elke waarde de som van het "
                            "productiviteitseffect, het verdringingseffect en het effect van nieuwe taken?"},
            "almost": {"en": "Right for the cases the check shows first, with automation alone. But `{call}` gives "
                             "{got}, and it should give {want}. Does your code also count the new tasks?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met alleen automatisering. "
                             "Alleen geeft `{call}` {got}, en het moet {want} zijn. Telt je code ook de nieuwe taken "
                             "mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which technologies lower the demand for labor, "
                              "and which one would without its new tasks?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke technologieën verlagen de vraag naar "
                              "arbeid, en welke zou dat doen zonder de nieuwe taken?"},
        },
    ),
    "expected_change": FunctionBox(
        name="expected_change",
        function="expected_change",
        start=_EC_START,
        solution=_EC,
        visible=[(_PLAN["automate"],), (_PLAN["augment"],)],
        hidden=[(_PLAN["new_product"],), (_named([(0.9, -1.0), (0.1, 20.0)]),),
                (_named([(0.7, -3.0), (0.3, 1.0)]),), (_named([(1.0, 2.0)]),)],
        show=_shown,
        first=[_DOTS],
        picture=expected_change_picture,
        mistakes=[
            Mistake("sum", wrong=_EC_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your total adds up the changes without their "
                       "probabilities, so four outcomes count four times. What do you multiply each change by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je totaal telt de veranderingen op zonder de "
                       "kansen, en zo tellen vier uitkomsten vier keer mee. Waarmee vermenigvuldig je elke "
                       "verandering?"),
            Mistake("prob", wrong=_EC_PROB,
                    en="`{call}` gives {got}, and it should give {want}: your total adds up the probabilities, which "
                       "always come to 1. What does each probability weigh?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je totaal telt de kansen op, met altijd 1 als "
                       "som. Wat weegt elke kans?"),
            Mistake("add", wrong=_EC_ADD,
                    en="`{call}` gives {got}, and it should give {want}: adding a probability and a change mixes two "
                       "different things. How do you weigh a change by its probability?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een kans en een verandering optellen haalt twee "
                       "verschillende dingen door elkaar. Hoe weeg je een verandering met de kans?"),
            Mistake("list", error=_type_error("can't multiply sequence"),
                    en="With `{call}`, your function stops with a `TypeError`: `outcomes` is the whole list, and "
                       "Python cannot multiply a list by a float. Which name holds the change of one outcome?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `outcomes` is de hele lijst, en Python kan "
                       "een lijst niet met een float vermenigvuldigen. Welke naam bevat de verandering van één "
                       "uitkomst?"),
            Mistake("index", error=_type_error("list indices must be integers"),
                    en="With `{call}`, your function stops with a `TypeError`: a list takes a whole number between "
                       "square brackets, not a probability. Which names does the `for` line give you?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: een lijst wil een geheel getal tussen "
                       "vierkante haken, geen kans. Welke namen geeft de `for`-regel je?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what each outcome adds to the expected value: its change, weighed "
                            "by its probability.",
                      "nl": "Vervang de `...` door wat elke uitkomst bijdraagt aan de verwachtingswaarde: de "
                            "verandering, gewogen met de kans."},
            "arguments": _args_text("outcomes", {"en": "a list of outcomes", "nl": "een lijst met uitkomsten"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the total grow by each change times "
                            "its probability?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit het totaal met elke verandering "
                            "keer de kans?"},
            "almost": {"en": "Right for the cases the check shows first, where every outcome has the same "
                             "probability. But `{call}` gives {got}, and it should give {want}. Does your code weigh "
                             "each change by its own probability?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met dezelfde kans voor elke "
                             "uitkomst. Alleen geeft `{call}` {got}, en het moet {want} zijn. Weegt je code elke "
                             "verandering met de eigen kans?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which plan can the workers expect more from, "
                              "and how much more?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: van welk plan kunnen de werkenden meer "
                              "verwachten, en hoeveel meer?"},
        },
    ),
}

REQUIRED = ["tfp_gain", "labor_effects", "expected_change", "recall"]

CASES = [
    ("tfp_gain", _TG_START, "empty", None),
    ("tfp_gain", "", "empty", None),
    ("tfp_gain", _TG, "correct", None),
    ("tfp_gain", _tg("profitable * exposed"), "correct", None),
    ("tfp_gain", _tg("(exposed * profitable)"), "correct", None),
    ("tfp_gain", _TG_FIXED, "almost", None),
    ("tfp_gain", _TG_ADD, "wrong", "add"),
    ("tfp_gain", _TG_PROFITABLE, "wrong", "profitable"),
    ("tfp_gain", _TG_EXPOSED, "wrong", "exposed"),
    ("tfp_gain", _TG_HUNDRED, "wrong", "hundred"),
    ("tfp_gain", _tg("exposed / profitable"), "wrong", None),
    ("tfp_gain", _TG_CALL, "error", "call"),
    ("tfp_gain", _TG_NP, "error", "np"),
    ("tfp_gain", _tg("exposed x profitable"), "error", None),
    ("tfp_gain", _TG.replace("def tfp_gain(exposed, profitable, saving):", "def tfp_gain(exposed, profitable):"),
     "error", "arguments"),
    ("tfp_gain", _TG.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("tfp_gain", _TG.replace("    return round(", "    print(round(").replace(", 2)\n", ", 2))\n"), "wrong", "prints"),
    ("tfp_gain", _TG + "    more = ...\n", "wrong", "dots-left"),
    ("tfp_gain", "x = 1\n", "wrong", "no-function"),
    ("labor_effects", _LE_START, "empty", None),
    ("labor_effects", "", "empty", None),
    ("labor_effects", _LE, "correct", None),
    ("labor_effects", _le("reinstatement + displacement + productivity"), "correct", None),
    ("labor_effects", _le("sum(techs[name])"), "correct", None),
    ("labor_effects", _LE_NEW, "almost", None),
    ("labor_effects", _LE_MINUS, "wrong", "minus"),
    ("labor_effects", _LE_ONLY, "wrong", "only"),
    ("labor_effects", _LE_LOSS, "wrong", "loss"),
    ("labor_effects", _le("productivity * displacement"), "wrong", None),
    ("labor_effects", _LE_NAME, "error", "name"),
    ("labor_effects", _LE_TUPLE, "error", "tuple"),
    ("labor_effects", _le("productivity + displacement +"), "error", None),
    ("labor_effects", _LE.replace("def labor_effects(techs):", "def labor_effects():"), "error", "arguments"),
    ("labor_effects", _LE.replace("    return effects\n", "    answer = effects\n"), "wrong", "no-return"),
    ("labor_effects", _LE.replace("    return effects\n", "    print(effects)\n"), "wrong", "prints"),
    ("labor_effects", _LE + "    more = ...\n", "wrong", "dots-left"),
    ("labor_effects", "x = 1\n", "wrong", "no-function"),
    ("expected_change", _EC_START, "empty", None),
    ("expected_change", "", "empty", None),
    ("expected_change", _EC, "correct", None),
    ("expected_change", _ec("change * probability"), "correct", None),
    ("expected_change", _EC_MEAN, "almost", None),
    ("expected_change", _EC_SUM, "wrong", "sum"),
    ("expected_change", _EC_PROB, "wrong", "prob"),
    ("expected_change", _EC_ADD, "wrong", "add"),
    ("expected_change", _ec("probability * change / 2"), "wrong", None),
    ("expected_change", _EC_LIST, "error", "list"),
    ("expected_change", _EC_INDEX, "error", "index"),
    ("expected_change", _ec("probability * change)"), "error", None),
    ("expected_change", _EC.replace("def expected_change(outcomes):", "def expected_change():"), "error",
     "arguments"),
    ("expected_change", _EC.replace("    return round(", "    answer = round("), "wrong", "no-return"),
    ("expected_change", _EC.replace("    return round(", "    print(round(").replace(", 2)\n", ", 2))\n"), "wrong",
     "prints"),
    ("expected_change", _EC + "    more = ...\n", "wrong", "dots-left"),
    ("expected_change", "x = 1\n", "wrong", "no-function"),
]
