"""Checks of the lesson law-ai-act-high-risk: way_out says whether a system of Annex III only does one of the four
small tasks of Article 6(3) and profiles nobody; high_risk says whether a system is high-risk by Article 6, through
Annex I or Annex III; high_risk_names gives the names of the high-risk systems in a list.

Sources, read on 2 December 2026. This lesson is not legal advice, and the texts change: the AI Act is read as
consolidated on 27 July 2026, after the changes of the Digital Omnibus on AI (Regulation (EU) 2026/1744).
- Regulation (EU) 2024/1689, Article 6, read at the AI Act Service Desk of the European Commission, consolidated "as at
  27 July 2026"; the Digital Omnibus added paragraphs 1a, 1b and 1c, and marked no change in the others. Paragraph 1:
  an AI system is high-risk where both (a) it is a safety component of a product, or is itself a product, "covered by
  the Union harmonisation legislation listed in Annex I", and (b) that product has to undergo a third-party conformity
  assessment before it is placed on the market or put into service. Paragraph 1a: systems used only for aspects other
  than safety, such as user assistance, performance optimization, service efficiency, automation, convenience or
  quality control, "shall not qualify as safety components"; paragraph 1b: a system whose failure or malfunction would
  endanger health and safety is a safety component all the same; paragraph 1c: a third-party assessment only for risks
  other than health and safety, such as the radio spectrum, does not meet point (b). Paragraph 2: "AI systems referred
  to in Annex III shall be considered to be high-risk". Paragraph 3: a system of Annex III is not high-risk where it
  poses no significant risk of harm to health, safety or fundamental rights, including by not materially influencing
  the outcome of decision-making, which is the case where any of these holds: (a) it performs a narrow procedural task;
  (b) it improves the result of a previously completed human activity; (c) it detects decision-making patterns or
  deviations from prior patterns, and is not meant to replace or influence the previously completed human assessment
  without proper human review; (d) it performs a preparatory task to an assessment relevant to the uses of Annex III.
  Its last subparagraph: a system of Annex III "shall always be considered to be high-risk where the AI system
  performs profiling of natural persons". Paragraph 4: a provider who considers that a system of Annex III is not
  high-risk documents that assessment before it places the system on the market, registers it (Article 49(2)), and
  gives the documentation on request. Paragraph 5: the Commission gives guidelines with practical examples of systems
  that are and are not high-risk.
- Annex I, same consolidation: Section A lists, among others, the EU laws on toys, lifts and medical devices, with no
  change marked on those three.
- Annex III, same consolidation, with no change marked: eight areas. Its headings: 1 "Biometrics, in so far as their use
  is permitted under relevant Union or national law"; 2 critical infrastructure, for safety components in the
  management and operation of critical digital infrastructure, road traffic, and the supply of water, gas, heating or
  electricity; 3 "Education and vocational training"; 4 "Employment, workers' management and access to
  self-employment"; 5 "Access to and enjoyment of essential private services and essential public services and
  benefits", among them the creditworthiness of people, except systems that detect financial fraud (point 5(b)); 6 "Law
  enforcement, in so far as their use is permitted under relevant Union or national law"; 7 "Migration, asylum and
  border control management, in so far as their use is permitted under relevant Union or national law"; 8
  "Administration of justice and democratic processes".
- Article 113, same consolidation; the Digital Omnibus changed point (c). The Regulation applies from 2 August 2026, and
  Sections 1 to 3 of Chapter III, the rules for high-risk systems, apply from "2 December 2027 as regards AI systems
  classified as high-risk pursuant to Article 6(2) and Annex III" and from "2 August 2028 as regards AI systems
  classified as high-risk pursuant to Article 6(1) and Annex I".
The twelve systems are made up by the course, and so are their keys, the course's simplification of Article 6: "annex_i"
is True for a safety component of a product of Annex I, or such a product, and "third_party" for a product that needs a
third-party conformity assessment; "area" is the area of Annex III that the use of the system falls in, and "" for a use
outside the eight areas; "task" is "influences" for a system that materially influences a decision, and otherwise the
one of the four small tasks of Article 6(3) that it does; "profiling" is True for a system that profiles people.
Everything that comes from the learner's code and goes into a picture is shown as fixed labels, or passed through
html.escape.
"""
import ast
import copy
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "law-ai-act-high-risk"
LANGS = ("en", "nl")


# ======== the course's own functions and data =========================================================================

def way_out(system):
    ways = ["narrow", "improves", "patterns", "prepares"]
    if system["task"] in ways and not system["profiling"]:
        return True
    return False


def high_risk(system, annex_iii):
    if system["annex_i"] and system["third_party"]:
        return True
    if system["area"] in annex_iii and not way_out(system):
        return True
    return False


def high_risk_names(systems, annex_iii):
    return [system["name"] for system in systems if high_risk(system, annex_iii)]


# The eight areas of Annex III, in its order, as the course writes them.
ANNEX_III = ["biometrics", "critical infrastructure", "education", "employment", "essential services",
             "law enforcement", "migration", "justice"]

# What a system does with a decision: "influences" for a system that materially influences it, and the four small tasks
# of Article 6(3): (a) a narrow procedural task, (b) improving the result of a completed human activity, (c) detecting
# patterns in decisions without replacing the human assessment, (d) a preparatory task.
TASKS = ["influences", "narrow", "improves", "patterns", "prepares"]

# Every task with and without profiling: ten kinds of system, for the picture of way_out.
KINDS = [{"task": task, "profiling": profiling} for task in TASKS for profiling in (False, True)]


def _system(name, annex_i, third_party, area, task, profiling):
    return {"name": name, "annex_i": annex_i, "third_party": third_party, "area": area, "task": task,
            "profiling": profiling}


# Twelve systems, made up by the course.
SYSTEMS = [
    _system("CV ranker", False, False, "employment", "influences", True),        # ranks job applications
    _system("exam grader", False, False, "education", "influences", False),      # grades exams at a university
    _system("fraud detector", False, False, "", "influences", False),            # flags fraud with bank cards
    _system("credit scorer", False, False, "essential services", "influences", True),   # scores loan applicants
    _system("grid balancer", False, False, "critical infrastructure", "influences", False),   # steers a power grid
    _system("lift controller", True, True, "", "influences", False),             # the safety part of a lift
    _system("scan reader", True, True, "", "influences", False),                 # medical device that reads scans
    _system("document sorter", False, False, "migration", "narrow", False),      # sorts visa files by type
    _system("report polisher", False, False, "education", "improves", False),    # polishes a teacher's report
    _system("grade checker", False, False, "education", "patterns", False),      # flags grades out of line
    _system("case indexer", False, False, "justice", "prepares", False),         # indexes case files for a judge
    _system("risk profiler", False, False, "law enforcement", "prepares", True),  # profiles people for the police
]


def numbers() -> dict:
    """The numbers the lesson's text names."""
    return {
        "systems": len(SYSTEMS),
        "areas": len(ANNEX_III),
        "kinds": len(KINDS),
        "ways_out": sum(way_out(k) for k in KINDS),
        "way_out_systems": [s["name"] for s in SYSTEMS if s["area"] and way_out(s)],
        "high": [high_risk(s, ANNEX_III) for s in SYSTEMS],
        "annex_i": [s["name"] for s in SYSTEMS if s["annex_i"] and s["third_party"]],
        "annex_iii": [s["name"] for s in SYSTEMS if s["area"] in ANNEX_III and not way_out(s)],
        "names": high_risk_names(SYSTEMS, ANNEX_III),
        "listed": [s["name"] for s in SYSTEMS if s["area"] in ANNEX_III],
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
        "title": "Four questions: is a system high-risk?",
        "caption": "Article 6 of the AI Act, with Annex I and Annex III",
        "steps": [("Part of a product of Annex I?", ["a safety component of a product that", "a third party has to check"],
                   "yes", ["high-risk", "Article 6(1)", "rules from Aug 2028"]),
                  ("Is its use in Annex III?", ["hiring, education, credit, policing,", "migration and three more"],
                   "no", ["not high-risk", "Article 6(2)"]),
                  ("Does it profile people?", ["it builds a profile of a person"],
                   "yes", ["high-risk", "last line of 6(3)", "rules from Dec 2027"]),
                  ("Only one of four small tasks?", ["narrow, improves, finds patterns or", "prepares, and decides nothing"],
                   "yes", ["not high-risk", "Article 6(3)", "written down: 6(4)"])],
        "end": "High-risk",
        "end_note": "Article 6(2) · rules from Dec 2027",
        "alt": "Four questions from top to bottom. First: is the system part of a product of Annex I, a safety "
               "component of a product that a third party has to check? If so, it is high-risk by Article 6(1), with "
               "rules from August 2028. Second: is its use in Annex III, such as hiring, education, credit, policing "
               "and migration? If not, it is not high-risk. Third: does it profile people? If so, it is high-risk, by "
               "the last line of Article 6(3), with rules from December 2027. Fourth: does it only do one of four "
               "small tasks, narrow, improving, finding patterns or preparing, and decide nothing? If so, it is not "
               "high-risk by Article 6(3), and the provider writes that down by Article 6(4). Otherwise, it is "
               "high-risk by Article 6(2), with rules from December 2027.",
    },
    "nl": {
        "title": "Vier vragen: een hoog risico of niet?",
        "caption": "artikel 6 van de AI Act, met bijlage I en bijlage III",
        "steps": [("Deel van een product uit bijlage I?", ["veiligheidscomponent van een product", "dat een derde moet keuren"],
                   "ja", ["hoog risico", "artikel 6, lid 1", "regels vanaf aug. 2028"]),
                  ("Gebruik uit bijlage III?", ["werving, onderwijs, krediet, politie,", "migratie en nog drie gebieden"],
                   "nee", ["geen hoog risico", "artikel 6, lid 2"]),
                  ("Profileert het mensen?", ["het stelt een profiel van iemand op"],
                   "ja", ["hoog risico", "slot van lid 3", "regels vanaf dec. 2027"]),
                  ("Alleen een van vier kleine taken?", ["beperkt, verbetert, vindt patronen of", "bereidt voor, en beslist niets"],
                   "ja", ["geen hoog risico", "artikel 6, lid 3", "vastgelegd: lid 4"])],
        "end": "Hoog risico",
        "end_note": "artikel 6, lid 2 · regels vanaf dec. 2027",
        "alt": "Vier vragen van boven naar beneden. Eerst: is het systeem deel van een product uit bijlage I, een "
               "veiligheidscomponent van een product dat een derde moet keuren? Zo ja, dan heeft het een hoog risico "
               "volgens artikel 6, lid 1, met regels vanaf augustus 2028. Dan: komt het gebruik voor in bijlage III, "
               "zoals werving, onderwijs, krediet, politie en migratie? Zo niet, dan heeft het geen hoog risico. Dan: "
               "profileert het mensen? Zo ja, dan heeft het een hoog risico volgens het slot van artikel 6, lid 3, met "
               "regels vanaf december 2027. Dan: doet het alleen een van vier kleine taken, beperkt, verbeteren, "
               "patronen vinden of voorbereiden, en beslist het niets? Zo ja, dan heeft het geen hoog risico volgens "
               "artikel 6, lid 3, en legt de aanbieder dat vast volgens lid 4. Anders heeft het een hoog risico "
               "volgens artikel 6, lid 2, met regels vanaf december 2027.",
    },
}

_BX, _BW, _BH, _BTOP, _BSTEP = 8.0, 184.0, 48.0, 46.0, 64.0   # the boxes: left, width, height, first top, step


def _down(x: float, y1: float, y2: float, color: str) -> list:
    """An arrow from (x, y1) down to (x, y2)."""
    head = f"{x - 3:.1f},{y2 - 4.5:.1f} {x + 3:.1f},{y2 - 4.5:.1f} {x:.1f},{y2:.1f}"
    return [_line(x, y1, x, y2 - 4.5, color, 1.1), f'<polygon points="{head}" style="fill:{color}"/>']


def _right(x1: float, x2: float, y: float, color: str) -> list:
    """An arrow from (x1, y) to the right, to (x2, y)."""
    head = f"{x2 - 4.5:.1f},{y - 3:.1f} {x2 - 4.5:.1f},{y + 3:.1f} {x2:.1f},{y:.1f}"
    return [_line(x1, y, x2 - 4.5, y, color, 1.1), f'<polygon points="{head}" style="fill:{color}"/>']


def idea_picture(lang: str) -> str:
    """The four questions of Article 6 as boxes from top to bottom, each with its answer to the right. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    mid = _BX + _BW / 2
    for k, (question, lines, answer, out) in enumerate(w["steps"]):
        top = _BTOP + _BSTEP * k
        parts += [_rect(_BX, top, _BW, _BH, "var(--ea-page)", ink3, rx=4),
                  _t(_BX + 8, top + 16, f"{k + 1}  {question}", 10, 700, ink)]
        parts += [_t(_BX + 8, top + 30 + 11 * j, line, 9, 500, ink2) for j, line in enumerate(lines)]
        y = top + _BH / 2
        parts += _right(_BX + _BW, 222, y, ink2)
        parts += [_t(_BX + _BW + 5, y - 5, answer, 9, 600, ink2), _t(226, y - 9 + 6 * (len(out) == 2), out[0], 10, 700, ink)]
        parts += [_t(226, y + 3 + 6 * (len(out) == 2) + 11 * j, line, 9, 500, ink2) for j, line in enumerate(out[1:])]
        parts += _down(mid, top + _BH, top + _BSTEP, ink2)
    top = _BTOP + _BSTEP * len(w["steps"])
    parts += [_rect(_BX, top, _BW, 38, "var(--ea-inset)", ink, rx=4),
              _t(_BX + 8, top + 16, w["end"], 11, 700, ink), _t(_BX + 8, top + 30, w["end_note"], 9, 500, ink2)]
    return _svg(top + 46, w["alt"], parts)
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
        "way_out": {
            "title": "Your way_out() on ten kinds of system",
            "intro": "For each of the five tasks of `C.TASKS`, without and with profiling, whether your `way_out` "
                     "gives a system of Annex III a way out.",
            "none": "Your `way_out` does not give `True` or `False` for each kind of system yet, so there is nothing "
                    "to draw.",
            "right": "Right: four of the ten kinds have a way out, the four small tasks without profiling. A system "
                     "that sways the decision has none, and neither has one that profiles people, whatever its task. "
                     "Why would profiling weigh more than the size of the task?",
            "task_only": "Your `way_out` also lets out the systems that profile people while they do a small task, "
                         "such as the risk profiler. What does the last line of Article 6(3) say about profiling?",
            "profiling_only": "Your `way_out` lets out every system that profiles nobody, even one that sways the "
                              "decision, such as the exam grader. Which tasks does Article 6(3) name?",
            "narrow_only": "Your `way_out` only lets out a narrow procedural task, and Article 6(3) names four small "
                           "tasks. Which list in the box holds all four?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. Which two things does a way out need?",
            "elsewhere": "Right for the ten kinds, but not on the other cases of the check. What does the check say?",
        },
        "high_risk": {
            "title": "Your high_risk() on twelve systems",
            "intro": "For each system of `C.SYSTEMS`, its route through Article 6, and whether your `high_risk` calls "
                     "it high-risk, with all eight areas of `C.ANNEX_III`.",
            "none": "Your `high_risk` does not give `True` or `False` for each system yet, so there is nothing to "
                    "draw.",
            "right": "Right: seven of the twelve systems are high-risk, two through Annex I and five through Annex "
                     "III. Four systems in an area of Annex III only do a small task and profile nobody, and the "
                     "fraud detector is outside both annexes. Which two of the seven have their rules from August "
                     "2028?",
            "area_only": "Your `high_risk` calls every system in an area of Annex III high-risk, even the four that "
                         "only do a small task, such as the document sorter. Which function in the box asks about "
                         "the way out?",
            "flipped": "Your `high_risk` calls a system of Annex III high-risk exactly when it has a way out, such as "
                       "the document sorter, and misses the CV ranker. What does `not` do in your condition?",
            "or": "Your `high_risk` also calls the fraud detector high-risk, which is outside Annex III: with `or`, "
                  "one of the two parts is enough. Which two things must both hold?",
            "off": "Some of your answers differ from the course's: drawn in the color of a mistake, with a dashed box "
                   "where the course says otherwise. When does a system of Annex III stay high-risk?",
            "elsewhere": "Right for the twelve systems, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "high_risk_names": {
            "title": "Your high_risk_names() on twelve systems",
            "intro": "What your `high_risk_names` gives for all of `C.SYSTEMS` with `C.ANNEX_III`: the names on your "
                     "list on the left, the other systems on the right.",
            "none": "Your `high_risk_names` does not give a list yet, so there is nothing to draw.",
            "right": "Right: your list has seven names, in the order of `C.SYSTEMS`. Each of the seven gets the "
                     "duties of a high-risk system, and the provider of each of the four systems with a way out "
                     "writes down why. By Article 6(4), who decides first that a system of Annex III has a way out?",
            "area_only": "Your list has the systems in an area of Annex III: the four with a way out are on it, and "
                         "the lift controller and the scan reader of Annex I are missing. Which function in the box "
                         "asks all of Article 6?",
            "flipped": "Your list has exactly the systems that are not high-risk. What does your `if` keep?",
            "dicts": "Your list holds whole systems, and the check wants their names. Which key holds the name of a "
                     "system?",
            "all": "Your list has every system. What should decide whether a system is on it?",
            "off": "Some names differ from the course's: drawn in the color of a mistake, with a dashed box where the "
                   "course says otherwise. Which systems belong on the list?",
            "elsewhere": "Right for the twelve systems, but not on the other cases of the check. What does the check "
                         "say?",
        },
        "yours": {"way_out": "your way_out()", "high_risk": "your high_risk()",
                  "high_risk_names": "your high_risk_names()"},
        "tasks": {"influences": "sways the decision", "narrow": "narrow procedural task",
                  "improves": "improves human work", "patterns": "finds patterns", "prepares": "prepares"},
        "areas": {"biometrics": "biometrics", "critical infrastructure": "critical infrastructure",
                  "education": "education", "employment": "employment", "essential services": "essential services",
                  "law enforcement": "law enforcement", "migration": "migration", "justice": "justice"},
        "no_profiling": "no profiling",
        "profiling": "profiles people",
        "out": "way out",
        "no": "no",
        "high": "high-risk",
        "annex_i": "Annex I, checked by a third party",
        "annex_i_own": "Annex I, checked by the maker",
        "neither": "outside both annexes",
        "profiles": "profiles people",
        "count_out": "{n} of 10 kinds have a way out",
        "count_high": "{n} of 12 high-risk",
        "count_list": "{n} of 12 on your list",
        "your_list": "your list",
        "rest": "the rest",
        "alt_way_out": "your way_out gives: {rows}",
        "alt_high_risk": "your high_risk gives: {rows}",
        "alt_high_risk_names": "your high_risk_names gives: {rows}",
    },
    "nl": {
        "way_out": {
            "title": "Je way_out() op tien soorten systemen",
            "intro": "Voor elk van de vijf taken van `C.TASKS`, zonder en met profilering, of je `way_out` een "
                     "systeem uit bijlage III een uitweg geeft.",
            "none": "Je `way_out` geeft nog niet voor elke soort systeem `True` of `False`, dus er is niets te "
                    "tekenen.",
            "right": "Goed: vier van de tien soorten hebben een uitweg, de vier kleine taken zonder profilering. Een "
                     "systeem dat de beslissing stuurt heeft geen uitweg, en een systeem dat mensen profileert ook "
                     "niet, wat de taak ook is. Waarom zou profilering zwaarder wegen dan de omvang van de taak?",
            "task_only": "Je `way_out` geeft ook een uitweg aan systemen die bij een kleine taak mensen profileren, "
                         "zoals de risicoprofiler. Wat zegt het slot van artikel 6, lid 3, over profilering?",
            "profiling_only": "Je `way_out` geeft elk systeem zonder profilering een uitweg, zelfs een systeem dat "
                              "de beslissing stuurt, zoals de examenbeoordelaar. Welke taken noemt artikel 6, lid 3?",
            "narrow_only": "Je `way_out` geeft alleen een beperkte procedurele taak een uitweg, en artikel 6, lid 3, "
                           "noemt vier kleine taken. Welke lijst in het vak bevat alle vier?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Welke twee dingen heeft een uitweg nodig?",
            "elsewhere": "Goed voor de tien soorten, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "high_risk": {
            "title": "Je high_risk() op twaalf systemen",
            "intro": "Voor elk systeem van `C.SYSTEMS` de route door artikel 6, en of je `high_risk` het systeem een "
                     "hoog risico geeft, met alle acht gebieden van `C.ANNEX_III`.",
            "none": "Je `high_risk` geeft nog niet voor elk systeem `True` of `False`, dus er is niets te tekenen.",
            "right": "Goed: zeven van de twaalf systemen hebben een hoog risico, twee via bijlage I en vijf via "
                     "bijlage III. Vier systemen in een gebied van bijlage III doen alleen een kleine taak en "
                     "profileren niemand, en de fraudedetector valt buiten beide bijlagen. Voor welke twee van de "
                     "zeven gelden de regels pas vanaf augustus 2028?",
            "area_only": "Je `high_risk` geeft elk systeem in een gebied van bijlage III een hoog risico, ook de vier "
                         "systemen met alleen een kleine taak, zoals de documentsorteerder. Welke functie in het vak "
                         "vraagt naar de uitweg?",
            "flipped": "Je `high_risk` geeft een systeem uit bijlage III een hoog risico precies als het systeem een "
                       "uitweg heeft, zoals de documentsorteerder, en mist de cv-rangschikker. Wat doet `not` in je "
                       "voorwaarde?",
            "or": "Je `high_risk` geeft ook de fraudedetector een hoog risico, en de detector valt buiten bijlage "
                  "III: met `or` is een van de twee delen genoeg. Welke twee dingen moeten allebei kloppen?",
            "off": "Sommige antwoorden wijken af van de course: getekend in de kleur van een fout, met een gestreept "
                   "vak waar de course iets anders zegt. Wanneer houdt een systeem uit bijlage III een hoog risico?",
            "elsewhere": "Goed voor de twaalf systemen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "high_risk_names": {
            "title": "Je high_risk_names() op twaalf systemen",
            "intro": "Wat je `high_risk_names` geeft voor heel `C.SYSTEMS` met `C.ANNEX_III`: links de namen op je "
                     "lijst, rechts de andere systemen.",
            "none": "Je `high_risk_names` geeft nog geen lijst, dus er is niets te tekenen.",
            "right": "Goed: je lijst heeft zeven namen, in de volgorde van `C.SYSTEMS`. Elk van de zeven krijgt de "
                     "plichten van een systeem met een hoog risico, en de aanbieder van elk van de vier systemen met "
                     "een uitweg legt vast waarom. Wie beslist volgens artikel 6, lid 4, als eerste of een systeem "
                     "uit bijlage III een uitweg heeft?",
            "area_only": "Op je lijst staan de systemen in een gebied van bijlage III: de vier met een uitweg staan "
                         "erop, en de liftbesturing en de scanlezer uit bijlage I ontbreken. Welke functie in het vak "
                         "stelt alle vragen van artikel 6?",
            "flipped": "Op je lijst staan precies de systemen zonder hoog risico. Wat houdt je `if` over?",
            "dicts": "Je lijst bevat hele systemen, en de check wil de namen. Welke key bevat de naam van een "
                     "systeem?",
            "all": "Op je lijst staat elk systeem. Wat moet beslissen of een systeem op de lijst komt?",
            "off": "Sommige namen wijken af van de course: getekend in de kleur van een fout, met een gestreept vak "
                   "waar de course iets anders zegt. Welke systemen horen op de lijst?",
            "elsewhere": "Goed voor de twaalf systemen, maar niet bij de andere gevallen van de check. Wat zegt de "
                         "check?",
        },
        "yours": {"way_out": "je way_out()", "high_risk": "je high_risk()",
                  "high_risk_names": "je high_risk_names()"},
        "tasks": {"influences": "stuurt de beslissing", "narrow": "beperkte procedurele taak",
                  "improves": "verbetert mensenwerk", "patterns": "vindt patronen", "prepares": "bereidt voor"},
        "areas": {"biometrics": "biometrie", "critical infrastructure": "kritieke infrastructuur",
                  "education": "onderwijs", "employment": "werk", "essential services": "essentiële diensten",
                  "law enforcement": "rechtshandhaving", "migration": "migratie", "justice": "rechtspraak"},
        "no_profiling": "geen profilering",
        "profiling": "profileert",
        "out": "uitweg",
        "no": "nee",
        "high": "hoog risico",
        "annex_i": "bijlage I, keuring door een derde",
        "annex_i_own": "bijlage I, keuring door de maker",
        "neither": "buiten beide bijlagen",
        "profiles": "profileert mensen",
        "count_out": "{n} van de 10 soorten met een uitweg",
        "count_high": "{n} van de 12 met een hoog risico",
        "count_list": "{n} van de 12 op je lijst",
        "your_list": "je lijst",
        "rest": "de rest",
        "alt_way_out": "je way_out geeft: {rows}",
        "alt_high_risk": "je high_risk geeft: {rows}",
        "alt_high_risk_names": "je high_risk_names geeft: {rows}",
    },
}

# the names of the systems in the pictures, in each language
SYSTEM_NAMES = {
    "en": {s["name"]: s["name"] for s in SYSTEMS},
    "nl": dict(zip([s["name"] for s in SYSTEMS],
                   ["cv-rangschikker", "examenbeoordelaar", "fraudedetector", "kredietscorer", "netregelaar",
                    "liftbesturing", "scanlezer", "documentsorteerder", "rapportverbeteraar", "cijfercontroleur",
                    "dossierordenaar", "risicoprofiler"])),
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")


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


def _through_annex_i(system) -> bool:
    return bool(system["annex_i"] and system["third_party"])


_WY0, _WROW, _WC1, _WC2, _WCW = 46.0, 26.0, 226.0, 290.0, 58.0   # way_out(): rows, the two column centers, chip


def way_out_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["way_out"]
    fn = _fn(seen)
    args = [(copy.deepcopy(k),) for k in KINDS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(type(g) is bool for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [way_out(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["way_out"], 10.5, 700, loss if off else pred, "end"),
             _t(_WC1, 34, words_["no_profiling"], 9, 600, ink2, "middle"),
             _t(_WC2, 34, words_["profiling"], 9, 600, ink2, "middle")]
    for i, task in enumerate(TASKS):
        y = _WY0 + _WROW * i
        parts += [_t(8, y + 10, words_["tasks"][task], 10, 600, ink),
                  _t(8, y + 21, f'"{task}"', 9, 500, ink2, font=_MONO)]
        for j, cx in enumerate((_WC1, _WC2)):
            k = 2 * i + j
            parts += _row_mark(cx - _WCW / 2, y + 4, _WCW, 14, got[k] == want[k],
                               words_["out"] if got[k] else words_["no"], 9)
    y = _WY0 + _WROW * len(TASKS) + 8
    parts.append(_t(320, y, words_["count_out"].format(n=sum(got)), 10, 700, loss if off else pred, "end"))
    ways = TASKS[1:]

    def task_only(system):
        return system["task"] in ways

    def profiling_only(system):
        return not system["profiling"]

    def narrow_only(system):
        return system["task"] == "narrow" and not system["profiling"]

    note = (_note(w["task_only"], _LOSS_UI) if off and _like(got, args, task_only) else
            _note(w["profiling_only"], _LOSS_UI) if off and _like(got, args, profiling_only) else
            _note(w["narrow_only"], _LOSS_UI) if off and _like(got, args, narrow_only) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, way_out) else _note(w["right"]))
    alt = words_["alt_way_out"].format(rows=", ".join(
        f"{words_['tasks'][k['task']]}, {words_['profiling'] if k['profiling'] else words_['no_profiling']}: "
        f"{words_['out'] if g else words_['no']}" for k, g in zip(KINDS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


def _route(system, words_: dict) -> str:
    """The second line of a system in the picture of high_risk: its route through Article 6."""
    if system["annex_i"]:
        return words_["annex_i"] if system["third_party"] else words_["annex_i_own"]
    if not system["area"]:
        return words_["neither"]
    parts = [words_["areas"][system["area"]], words_["tasks"][system["task"]]]
    return " · ".join(parts + ([words_["profiles"]] if system["profiling"] else []))


_HY0, _HROW, _HX, _HW = 24.0, 26.0, 254.0, 68.0   # high_risk(): first row, row height, chip left and width


def high_risk_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["high_risk"]
    fn = _fn(seen)
    args = [(copy.deepcopy(s), list(ANNEX_III)) for s in SYSTEMS]
    got = _STOPPED if fn is None else _call(lambda: [fn(*copy.deepcopy(a)) for a in args])
    if type(got) is not list or len(got) != len(args) or not all(type(g) is bool for g in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [high_risk(*a) for a in args]
    off = got != want
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["high_risk"], 10.5, 700, loss if off else pred, "end")]
    for i, s in enumerate(SYSTEMS):
        y = _HY0 + _HROW * i
        parts += [_t(8, y + 10, SYSTEM_NAMES[lang][s["name"]], 10, 600, ink),
                  _t(8, y + 21, _route(s, words_), 9, 500, ink2)]
        parts += _row_mark(_HX, y + 5, _HW, 14, got[i] == want[i], words_["high"] if got[i] else words_["no"], 9)
    y = _HY0 + _HROW * len(SYSTEMS) + 10
    parts.append(_t(320, y, words_["count_high"].format(n=sum(got)), 10, 700, loss if off else pred, "end"))

    def area_only(system, annex_iii):
        return _through_annex_i(system) or system["area"] in annex_iii

    def flipped(system, annex_iii):
        return _through_annex_i(system) or (system["area"] in annex_iii and way_out(system))

    def either(system, annex_iii):
        return _through_annex_i(system) or system["area"] in annex_iii or not way_out(system)

    note = (_note(w["area_only"], _LOSS_UI) if off and _like(got, args, area_only) else
            _note(w["flipped"], _LOSS_UI) if off and _like(got, args, flipped) else
            _note(w["or"], _LOSS_UI) if off and _like(got, args, either) else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, high_risk) else _note(w["right"]))
    alt = words_["alt_high_risk"].format(rows=", ".join(
        f"{SYSTEM_NAMES[lang][s['name']]}: {words_['high'] if g else words_['no']}" for s, g in zip(SYSTEMS, got)))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y + 8, alt, parts) + note, alt=w["title"])


_NY0, _NROW, _NL, _NR, _NW = 40.0, 22.0, 8.0, 170.0, 148.0   # high_risk_names(): rows, the two columns, chip width


def _shown_name(item, lang: str) -> str:
    """An item of the learner's list as a short label: the name of a system in the lesson's language, or the start of
    what Python writes for it."""
    if isinstance(item, dict) and isinstance(item.get("name"), str):
        item = item["name"]
    if isinstance(item, str) and item in SYSTEM_NAMES[lang]:
        return SYSTEM_NAMES[lang][item]
    return (item if isinstance(item, str) else repr(item))[:24]


def high_risk_names_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["high_risk_names"]
    fn = _fn(seen)
    args = (copy.deepcopy(SYSTEMS), list(ANNEX_III))
    got = _STOPPED if fn is None else _call(lambda: fn(*copy.deepcopy(args)))
    if type(got) is not list or len(got) > 3 * len(SYSTEMS):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = high_risk_names(*args)
    off = not check.same_value(got, want)
    pred, loss, ink, ink2, ink3 = _COLORS
    parts = [_t(322, 11, words_["yours"]["high_risk_names"], 10.5, 700, loss if off else pred, "end"),
             _t(_NL, 30, words_["your_list"], 9.5, 700, ink2), _t(_NR, 30, words_["rest"], 9.5, 700, ink2)]
    for i, item in enumerate(got):
        parts += _row_mark(_NL, _NY0 + _NROW * i, _NW, 15, isinstance(item, str) and item in want,
                           _shown_name(item, lang), 9)
    rest = [s["name"] for s in SYSTEMS if s["name"] not in got]
    for i, name in enumerate(rest):
        y = _NY0 + _NROW * i
        if name in want:
            parts += _row_mark(_NR, y, _NW, 15, False, _shown_name(name, lang), 9)
        else:
            parts += [_rect(_NR, y, _NW, 15, "var(--ea-page)", ink3, rx=2),
                      _t(_NR + _NW / 2, y + 10.7, _shown_name(name, lang), 9, 500, ink2, "middle")]
    y = _NY0 + _NROW * max(len(got), len(rest), 1) + 8
    parts.append(_t(320, y, words_["count_list"].format(n=len(got)), 10, 700, loss if off else pred, "end"))
    systems, annex_iii = args
    dicts = bool(got) and all(isinstance(g, dict) for g in got)
    note = (_note(w["dicts"], _LOSS_UI) if dicts else
            _note(w["area_only"], _LOSS_UI) if off and got == [s["name"] for s in systems if s["area"] in annex_iii]
            else _note(w["flipped"], _LOSS_UI) if off and got == [s["name"] for s in systems
                                                                  if not high_risk(s, annex_iii)]
            else _note(w["all"], _LOSS_UI) if off and got == [s["name"] for s in systems] else
            _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, high_risk_names) else _note(w["right"]))
    alt = words_["alt_high_risk_names"].format(rows=", ".join(_shown_name(g, lang) for g in got) or "-")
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
    """A dictionary of the lesson's, written in the check's messages by its name, such as C.SYSTEMS[0]."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return {k: copy.deepcopy(v, memo) for k, v in self.items()}


class Named(list):
    """A list of the lesson's, written in the check's messages by its name, such as C.ANNEX_III."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return [copy.deepcopy(x, memo) for x in self]


def _annex() -> Named:
    return Named(ANNEX_III, "C.ANNEX_III")


def _systems(start: int, stop: int) -> Named:
    shown = "C.SYSTEMS" if (start, stop) == (0, len(SYSTEMS)) else \
        f"C.SYSTEMS[{start or ''}:{stop if stop < len(SYSTEMS) else ''}]"
    return Named([Shown(s, f"C.SYSTEMS[{start + i}]") for i, s in enumerate(SYSTEMS[start:stop])], shown)


def _shown(i: int) -> Shown:
    return Shown(SYSTEMS[i], f"C.SYSTEMS[{i}]")


# exercise 1: way_out, whether a system of Annex III only does a small task and profiles nobody
def _wo(fill: str) -> str:
    return ('def way_out(system):\n    ways = ["narrow", "improves", "patterns", "prepares"]\n'
            f'    if {fill}:\n        return True\n    return False\n')


_WO_START = _wo("...")
_WO = _wo('system["task"] in ways and not system["profiling"]')
_WO_TASK = _wo('system["task"] in ways')
_WO_NARROW = _wo('system["task"] == "narrow" and not system["profiling"]')
_WO_PROFILING = _wo('not system["profiling"]')
_WO_OR = _wo('system["task"] in ways or not system["profiling"]')
_WO_FLIPPED = _wo('system["task"] not in ways and not system["profiling"]')
_WO_NO_NOT = _wo('system["task"] in ways and system["profiling"]')
_WO_BARE = _wo('system[task] in ways and not system["profiling"]')
_WO_KEY = _wo('system["tasks"] in ways and not system["profiling"]')


# exercise 2: high_risk, whether Article 6 makes a system high-risk
def _hr(fill: str) -> str:
    return ('def high_risk(system, annex_iii):\n    if system["annex_i"] and system["third_party"]:\n'
            f'        return True\n    if {fill}:\n        return True\n    return False\n')


_HR_START = _hr("...")
_HR = _hr('system["area"] in annex_iii and not way_out(system)')
_HR_AREA = _hr('system["area"] in annex_iii')
_HR_INFLUENCES = _hr('system["area"] in annex_iii and system["task"] == "influences"')
_HR_FLIPPED = _hr('system["area"] in annex_iii and way_out(system)')
_HR_OR = _hr('system["area"] in annex_iii or not way_out(system)')
_HR_NO_AREA = _hr("not way_out(system)")
_HR_C = _hr('system["area"] in annex_iii and not C.way_out(system)')
_HR_ARGS = _hr('system["area"] in annex_iii and not way_out(system, annex_iii)')
_HR_BARE = _hr('system[area] in annex_iii and not way_out(system)')
_HR_KEY = _hr('system["areas"] in annex_iii and not way_out(system)')


# exercise 3: high_risk_names, the names of the high-risk systems in a list
def _hn(fill: str) -> str:
    return f"def high_risk_names(systems, annex_iii):\n    return {fill}\n"


_HN_START = _hn("...")
_HN = _hn('[system["name"] for system in systems if high_risk(system, annex_iii)]')
_HN_AREA = _hn('[system["name"] for system in systems if system["area"] in annex_iii]')
_HN_DICTS = _hn("[system for system in systems if high_risk(system, annex_iii)]")
_HN_FLIPPED = _hn('[system["name"] for system in systems if not high_risk(system, annex_iii)]')
_HN_NO_IF = _hn('[system["name"] for system in systems]')
_HN_C = _hn('[system["name"] for system in systems if C.high_risk(system, annex_iii)]')
_HN_ARGS = _hn('[system["name"] for system in systems if high_risk(system)]')
_HN_WHOLE = _hn('[system["name"] for system in systems if high_risk(systems, annex_iii)]')
_HN_BARE = _hn('[system[name] for system in systems if high_risk(system, annex_iii)]')

# In the visible cases of way_out, the only system with a small task profiles nobody, so that a function that leaves
# out the profiling, or only knows the narrow task, gives the same; the hidden cases have the risk profiler, which
# prepares and profiles, and the other small tasks. In the visible cases of high_risk, every system in an area of Annex
# III sways the decision; the hidden cases have the four systems with a way out, and the risk profiler. In the visible
# cases of high_risk_names, every system in an area of Annex III is high-risk and no system is a product of Annex I;
# the hidden cases have all twelve systems.

_KEYS = ["name", "annex_i", "third_party", "area", "task", "profiling", "ways", "narrow", "improves", "patterns",
         "prepares"]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


def _bare_key(e: BaseException) -> bool:
    """A NameError from a key without quotes: `system[task]`, `system[area]`, `system[name]`."""
    return isinstance(e, NameError) and any(f"'{k}'" in str(e) for k in _KEYS if k != "ways")


def _missing_key(e: BaseException) -> bool:
    return isinstance(e, KeyError)


def _c_prefix(e: BaseException) -> bool:
    return isinstance(e, NameError) and "'C'" in str(e)


def _call_args_way_out(e: BaseException) -> bool:
    return isinstance(e, TypeError) and "way_out()" in str(e)


def _call_args_high_risk(e: BaseException) -> bool:
    return isinstance(e, TypeError) and "high_risk()" in str(e)


def _whole(e: BaseException) -> bool:
    """high_risk called with the whole list of systems, and not with one system."""
    return isinstance(e, TypeError) and "list indices" in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}
_QUOTES = Mistake("quotes", error=_bare_key,
                  en="With `{call}`, your function stops with a `NameError`: without quotes, Python reads a key as a "
                     "name, and that name does not exist. How do you write a key as a piece of text?",
                  nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens leest Python een key "
                     "als een naam, en deze naam bestaat niet. Hoe schrijf je een key als een stuk tekst?")
_C_PREFIX = {
    "way_out": Mistake("c-prefix", error=_c_prefix,
                       en="In the box, the course's function is called just `way_out`, without `C.` in front of it. "
                          "Which part of your call can go?",
                       nl="In het vak heet de functie van de course gewoon `way_out`, zonder `C.` vooraan. Welk deel "
                          "van je aanroep kan weg?"),
    "high_risk": Mistake("c-prefix", error=_c_prefix,
                         en="In the box, the course's function is called just `high_risk`, without `C.` in front of "
                            "it. Which part of your call can go?",
                         nl="In het vak heet de functie van de course gewoon `high_risk`, zonder `C.` vooraan. Welk "
                            "deel van je aanroep kan weg?"),
}

EXERCISES = {
    "way_out": FunctionBox(
        name="way_out",
        function="way_out",
        start=_WO_START,
        solution=_WO,
        visible=[(_shown(7),), (_shown(1),), (_shown(0),)],
        hidden=[(_shown(i),) for i in range(len(SYSTEMS))] + [(dict(k),) for k in KINDS],
        first=[_DOTS],
        picture=way_out_picture,
        mistakes=[
            _QUOTES,
            Mistake("key", error=_missing_key,
                    en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. The "
                       "keys of a system are `\"name\"`, `\"annex_i\"`, `\"third_party\"`, `\"area\"`, `\"task\"` and "
                       "`\"profiling\"`. Which two do you need?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. De "
                       "keys van een systeem zijn `\"name\"`, `\"annex_i\"`, `\"third_party\"`, `\"area\"`, "
                       "`\"task\"` en `\"profiling\"`. Welke twee heb je nodig?"),
            Mistake("profiling-only", wrong=_WO_PROFILING,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a way out to every "
                       "system that profiles nobody, even one that sways the decision. Which tasks does Article 6(3) "
                       "name?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft elk systeem zonder "
                       "profilering een uitweg, zelfs een systeem dat de beslissing stuurt. Welke taken noemt artikel "
                       "6, lid 3?"),
            Mistake("or", wrong=_WO_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, one of the two parts is enough "
                       "for your function. Which two things must both hold for a way out?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` is een van de twee delen genoeg "
                       "voor je functie. Welke twee dingen moeten allebei kloppen voor een uitweg?"),
            Mistake("flipped", wrong=_WO_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives a way out to the "
                       "systems whose task is not in `ways`. What does `not in` ask?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een uitweg aan de systemen "
                       "met een taak buiten `ways`. Wat vraagt `not in`?"),
            Mistake("no-not", wrong=_WO_NO_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only gives a way out to a "
                       "system that profiles people, and the last line of Article 6(3) says the opposite. Which word "
                       "turns `True` into `False`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft alleen een uitweg aan een "
                       "systeem dat mensen profileert, en het slot van artikel 6, lid 3, zegt het omgekeerde. Welk "
                       "woord maakt van `True` een `False`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for a way out: the task of the system is one of the "
                            "four in `ways`, and the system profiles nobody.",
                      "nl": "Vervang de `...` door de voorwaarde voor een uitweg: de taak van het systeem is een van "
                            "de vier in `ways`, en het systeem profileert niemand."},
            "arguments": _args_text("system", {"en": "one dictionary", "nl": "één dictionary"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both things: "
                            "is the task one of the four in `ways`, and does the system profile nobody?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide dingen: is "
                            "de taak een van de vier in `ways`, en profileert het systeem niemand?"},
            "almost": {"en": "Right for the cases the check shows first, in which the only system with a small task "
                             "does a narrow procedural task and profiles nobody. But `{call}` gives `{got}`, and it "
                             "should give `{want}`. Which four tasks are in `ways`, and what does profiling change?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin het enige systeem met "
                             "een kleine taak een beperkte procedurele taak doet en niemand profileert. Maar `{call}` "
                             "geeft `{got}`, en het moet `{want}` zijn. Welke vier taken staan in `ways`, en wat "
                             "verandert profilering?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which kinds have a way out, and what do they "
                              "have in common?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke soorten hebben een uitweg, en wat "
                              "hebben de soorten gemeen?"},
        },
    ),
    "high_risk": FunctionBox(
        name="high_risk",
        function="high_risk",
        start=_HR_START,
        solution=_HR,
        names={"way_out": way_out},
        visible=[(_shown(0), _annex()), (_shown(2), _annex()), (_shown(5), _annex())],
        hidden=[(_shown(i), _annex()) for i in range(len(SYSTEMS))]
        + [({"name": "toy robot", "annex_i": True, "third_party": False, "area": "", "task": "influences",
             "profiling": False}, _annex()),
           ({"name": "lift sensor", "annex_i": True, "third_party": True, "area": "", "task": "narrow",
             "profiling": False}, _annex()),
           ({"name": "timetable", "annex_i": False, "third_party": False, "area": "education", "task": "narrow",
             "profiling": False}, ["education"]),
           ({"name": "pupil profiler", "annex_i": False, "third_party": False, "area": "education",
             "task": "prepares", "profiling": True}, ["education"]),
           (_shown(0), [])],
        first=[_DOTS],
        picture=high_risk_picture,
        mistakes=[
            _C_PREFIX["way_out"],
            Mistake("call-args", error=_call_args_way_out,
                    en="With `{call}`, your function stops with a `TypeError`: `way_out` needs one thing, the system. "
                       "Does your call give it that?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `way_out` heeft één ding nodig, het "
                       "systeem. Geeft je aanroep de functie dat?"),
            _QUOTES,
            Mistake("key", error=_missing_key,
                    en="With `{call}`, your function stops with a `KeyError`: that key is not in the dictionary. The "
                       "keys of a system are `\"name\"`, `\"annex_i\"`, `\"third_party\"`, `\"area\"`, `\"task\"` and "
                       "`\"profiling\"`. Which one says where the system is used?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: deze key staat niet in de dictionary. De "
                       "keys van een systeem zijn `\"name\"`, `\"annex_i\"`, `\"third_party\"`, `\"area\"`, "
                       "`\"task\"` en `\"profiling\"`. Welke key zegt waar het systeem gebruikt wordt?"),
            Mistake("flipped", wrong=_HR_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function calls a system of Annex III "
                       "high-risk exactly when it has a way out. What does `not` do in front of the call?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft een systeem uit bijlage "
                       "III een hoog risico precies als het systeem een uitweg heeft. Wat doet `not` voor de "
                       "aanroep?"),
            Mistake("or", wrong=_HR_OR,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `or`, your function calls a system "
                       "high-risk when only one of the two parts holds. Which two things must both hold?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `or` geeft je functie een systeem een "
                       "hoog risico als een van de twee delen klopt. Welke twee dingen moeten allebei kloppen?"),
            Mistake("no-area", wrong=_HR_NO_AREA,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function calls every system without "
                       "a way out high-risk, even one whose use is outside Annex III. Which key says where a system is "
                       "used?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft elk systeem zonder uitweg "
                       "een hoog risico, ook een systeem met een gebruik buiten bijlage III. Welke key zegt waar een "
                       "systeem gebruikt wordt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition of the second route: the use of the system is in an "
                            "area of `annex_iii`, and it has no way out.",
                      "nl": "Vervang de `...` door de voorwaarde van de tweede route: het systeem wordt gebruikt in "
                            "een gebied van `annex_iii`, en het systeem heeft geen uitweg."},
            "arguments": _args_text("system, annex_iii", {"en": "a dictionary and a list",
                                                          "nl": "een dictionary en een lijst"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your condition ask both things: "
                            "is the area of the system in `annex_iii`, and does `way_out` give it no way out?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je voorwaarde beide dingen: "
                            "staat het gebied van het systeem in `annex_iii`, en geeft `way_out` het systeem geen "
                            "uitweg?"},
            "almost": {"en": "Right for the cases the check shows first, in which every system in an area of Annex III "
                             "sways the decision. But `{call}` gives `{got}`, and it should give `{want}`. Which "
                             "function in the box asks about the way out?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk systeem in een "
                             "gebied van bijlage III de beslissing stuurt. Maar `{call}` geeft `{got}`, en het moet "
                             "`{want}` zijn. Welke functie in het vak vraagt naar de uitweg?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which systems are high-risk through Annex I, and "
                              "which through Annex III?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke systemen hebben een hoog risico via "
                              "bijlage I, en welke via bijlage III?"},
        },
    ),
    "high_risk_names": FunctionBox(
        name="high_risk_names",
        function="high_risk_names",
        start=_HN_START,
        solution=_HN,
        names={"high_risk": high_risk},
        visible=[(_systems(0, 3), _annex()), (_systems(3, 5), _annex()), (_systems(0, 5), ["education"])],
        hidden=[(_systems(0, len(SYSTEMS)), _annex()), (_systems(5, len(SYSTEMS)), _annex()), ([], _annex()),
                (_systems(0, len(SYSTEMS)), [])],
        first=[_DOTS],
        picture=high_risk_names_picture,
        mistakes=[
            _C_PREFIX["high_risk"],
            Mistake("call-args", error=_call_args_high_risk,
                    en="With `{call}`, your function stops with a `TypeError`: `high_risk` needs two things, the "
                       "system and the list of areas. Does your call give it both?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `high_risk` heeft twee dingen nodig, het "
                       "systeem en de lijst met gebieden. Geeft je aanroep de functie allebei?"),
            Mistake("whole", error=_whole,
                    en="With `{call}`, your function stops with an error inside `high_risk`: the function takes one "
                       "system, a dictionary, and your call gives it the whole list. Which name holds the system that "
                       "the list comprehension is at?",
                    nl="Met `{call}` stopt je functie met een fout in `high_risk`: de functie krijgt één systeem, een "
                       "dictionary, en je aanroep geeft de hele lijst. Welke naam bevat het systeem waar de list "
                       "comprehension is?"),
            _QUOTES,
            Mistake("dicts", wrong=_HN_DICTS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list holds whole systems, and the "
                       "check wants their names. Which key holds the name of a system?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst bevat hele systemen, en de check "
                       "wil de namen. Welke key bevat de naam van een systeem?"),
            Mistake("flipped", wrong=_HN_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list has exactly the systems that "
                       "are not high-risk. What does `not` do in your condition?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst bevat precies de systemen zonder "
                       "hoog risico. Wat doet `not` in je voorwaarde?"),
            Mistake("no-if", wrong=_HN_NO_IF,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your list has every system. Which part of "
                       "a list comprehension keeps only some of them?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je lijst bevat elk systeem. Welk deel van "
                       "een list comprehension houdt er maar enkele over?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a list comprehension that gives the name of each system in "
                            "`systems` that `high_risk` calls high-risk.",
                      "nl": "Vervang de `...` door een list comprehension met de naam van elk systeem in `systems` "
                            "dat volgens `high_risk` een hoog risico heeft."},
            "arguments": _args_text("systems, annex_iii", {"en": "two lists", "nl": "twee lijsten"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your list comprehension give "
                            "`system[\"name\"]` for each system, and keep only the ones that `high_risk` calls "
                            "high-risk?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je list comprehension "
                            "`system[\"name\"]` voor elk systeem, en houdt de comprehension alleen de systemen over "
                            "met een hoog risico volgens `high_risk`?"},
            "almost": {"en": "Right for the cases the check shows first, in which every system in an area of Annex III "
                             "is high-risk and no system is a product of Annex I. But `{call}` gives `{got}`, and it "
                             "should give `{want}`. Which function in the box asks all of Article 6?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin elk systeem in een "
                             "gebied van bijlage III een hoog risico heeft en geen systeem een product uit bijlage I "
                             "is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Welke functie in het vak "
                             "stelt alle vragen van artikel 6?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which two systems on your list are not in an "
                              "area of Annex III?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke twee systemen op je lijst staan in "
                              "geen gebied van bijlage III?"},
        },
    ),
}

# The lesson is done when these are correct. "basis" is the choice question at the end.
REQUIRED = ["way_out", "high_risk", "high_risk_names", "basis"]

_WO_RETURN = "    return False\n"
_HR_RETURN = "    return False\n"

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("way_out", _WO_START, "empty", None),
    ("way_out", "", "empty", None),
    ("way_out", _WO, "correct", None),
    ("way_out", _wo('not system["profiling"] and system["task"] in ways'), "correct", None),
    ("way_out", _wo('system["task"] != "influences" and not system["profiling"]'), "correct", None),
    ("way_out", _wo('system["task"] in ways and system["profiling"] == False'), "correct", None),
    ("way_out", _WO_TASK, "almost", None),
    ("way_out", _WO_NARROW, "almost", None),
    ("way_out", _wo('system["task"] in ["narrow", "prepares"] and not system["profiling"]'), "almost", None),
    ("way_out", _WO_PROFILING, "wrong", "profiling-only"),
    ("way_out", _WO_OR, "wrong", "or"),
    ("way_out", _WO_FLIPPED, "wrong", "flipped"),
    ("way_out", _wo('not system["task"] in ways and not system["profiling"]'), "wrong", "flipped"),
    ("way_out", _WO_NO_NOT, "wrong", "no-not"),
    ("way_out", _wo('system["profiling"]'), "wrong", None),
    ("way_out", _WO_BARE, "error", "quotes"),
    ("way_out", _wo('system["task"] in ways and not system[profiling]'), "error", "quotes"),
    ("way_out", _WO_KEY, "error", "key"),
    ("way_out", _wo('system["task"] in ways and'), "error", None),
    ("way_out", _WO.replace("def way_out(system):", "def way_out():"), "error", "arguments"),
    ("way_out", _WO.replace(_WO_RETURN, "    if system == -1:\n        return False\n"), "wrong", "unreached"),
    ("way_out", _WO.replace("        return True\n", "        found = True\n")
     .replace(_WO_RETURN, "    found = False\n"), "wrong", "no-return"),
    ("way_out", _WO.replace(_WO_RETURN, "    print(False)\n"), "wrong", "prints"),
    ("way_out", _WO.replace(_WO_RETURN, "    more = ...\n" + _WO_RETURN), "wrong", "dots-left"),
    ("way_out", "x = 1\n", "wrong", "no-function"),
    ("high_risk", _HR_START, "empty", None),
    ("high_risk", "", "empty", None),
    ("high_risk", _HR, "correct", None),
    ("high_risk", _hr('not way_out(system) and system["area"] in annex_iii'), "correct", None),
    ("high_risk", _hr('system["area"] in annex_iii and way_out(system) == False'), "correct", None),
    ("high_risk", _HR_AREA, "almost", None),
    ("high_risk", _HR_INFLUENCES, "almost", None),
    ("high_risk", _HR_FLIPPED, "wrong", "flipped"),
    ("high_risk", _HR_OR, "wrong", "or"),
    ("high_risk", _HR_NO_AREA, "wrong", "no-area"),
    ("high_risk", _hr('system["area"] not in annex_iii'), "wrong", None),
    ("high_risk", _HR_C, "error", "c-prefix"),
    ("high_risk", _HR_ARGS, "error", "call-args"),
    ("high_risk", _hr('system["area"] in annex_iii and not way_out()'), "error", "call-args"),
    ("high_risk", _HR_BARE, "error", "quotes"),
    ("high_risk", _HR_KEY, "error", "key"),
    ("high_risk", _hr('system["area"] in annex_iii and'), "error", None),
    ("high_risk", _HR.replace("def high_risk(system, annex_iii):", "def high_risk(system):"), "error", "arguments"),
    ("high_risk", _HR.replace(_HR_RETURN, "    if system == -1:\n        return False\n"), "wrong", "unreached"),
    ("high_risk", _HR.replace("        return True\n", "        found = True\n")
     .replace(_HR_RETURN, "    found = False\n"), "wrong", "no-return"),
    ("high_risk", _HR.replace(_HR_RETURN, "    print(False)\n"), "wrong", "prints"),
    ("high_risk", _HR.replace(_HR_RETURN, "    more = ...\n" + _HR_RETURN), "wrong", "dots-left"),
    ("high_risk", "x = 1\n", "wrong", "no-function"),
    ("high_risk_names", _HN_START, "empty", None),
    ("high_risk_names", "", "empty", None),
    ("high_risk_names", _HN, "correct", None),
    ("high_risk_names", _hn('[system["name"] for system in systems if high_risk(system, annex_iii) == True]'),
     "correct", None),
    ("high_risk_names", _hn('[s["name"] for s in systems if high_risk(s, annex_iii)]'), "correct", None),
    ("high_risk_names", _HN_AREA, "almost", None),
    ("high_risk_names", _HN_DICTS, "wrong", "dicts"),
    ("high_risk_names", _HN_FLIPPED, "wrong", "flipped"),
    ("high_risk_names", _HN_NO_IF, "wrong", "no-if"),
    ("high_risk_names", _hn('[system["name"] for system in systems if system["annex_i"]]'), "wrong", None),
    ("high_risk_names", _HN_C, "error", "c-prefix"),
    ("high_risk_names", _HN_ARGS, "error", "call-args"),
    ("high_risk_names", _HN_WHOLE, "error", "whole"),
    ("high_risk_names", _HN_BARE, "error", "quotes"),
    ("high_risk_names", _hn('[system["name"] for system in systems if high_risk(system, annex_iii)'), "error", None),
    ("high_risk_names", _HN.replace("def high_risk_names(systems, annex_iii):", "def high_risk_names(systems):"),
     "error", "arguments"),
    ("high_risk_names", _HN.replace("    return ", "    names = "), "wrong", "no-return"),
    ("high_risk_names", _HN.replace("    return ", "    print(") .replace("annex_iii)]\n", "annex_iii)])\n"), "wrong",
     "prints"),
    ("high_risk_names", _HN + "    more = ...\n", "wrong", "dots-left"),
    ("high_risk_names", "x = 1\n", "wrong", "no-function"),
]
