# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-safety-culture: normal gives the systems in the corner of Perrow's chart where interactions
are complex and coupling is tight; silent gives the teams that reported no near miss; decider gives the role that knows
a problem best, whatever its rank.

Sources, read on 3 December 2026.
- System accident, Wikipedia, https://en.wikipedia.org/wiki/Normal_accident: Charles Perrow (1984), Normal Accidents;
  in Perrow's words of 2012, a system accident is an "unexpected interaction of two or more failures (because of
  interactive complexity)" that "causes a cascade of failures (because of tight coupling)". Perrow considered the
  accident at Three Mile Island normal: "I maintained that the accident was normal, because in complex systems there
  are bound to be multiple faults that cannot be avoided by planning."
- Dick Piccard, a review of Charles Perrow, Normal Accidents (Basic Books, 1984), revised 14 April 2011,
  https://people.ohio.edu/piccard/entropy/perrow.html: "Perrow presents a graph in which the horizontal dimension
  describes the interactions, from extremes of linear to complex, and the vertical dimension describes the coupling,
  from loose to tight."; "the post office is near the linear interaction - loose coupling corner"; "research and
  development firms are near the complex interaction - loose coupling corner"; "nuclear power plants are near the
  complex interaction - tight coupling corner"; "dams are near the linear interaction - tight coupling corner."; "airways
  and Junior colleges are near the center". "Tightly coupled systems respond more rapidly to perturbations, but the
  response may be disastrous." "Loosely coupled systems can accommodate shocks, failures, and pressures for change
  without destabilization." "A system in which two or more discrete failures can interact in unexpected ways is
  described as" interactively complex.
- Karl E. Weick and Kathleen M. Sutcliffe, Managing the Unexpected, University of Michigan,
  https://www.bus.umich.edu/facultyresearch/research/managingunexpected.htm: high-reliability organizations "include
  aircraft carriers, nuclear power plants and firefighting crews."; five practices: "Preoccupation with failure.",
  "Reluctance to simplify interpretations.", "Sensitivity to operations.", "Commitment to resilience.", "Deference to
  expertise."; "Encourage the reporting of errors and pay attention to any failures."; "focusing on earlier, less
  obvious events where something out of the ordinary occurs or there is a near miss."; "Avoid using rank and status as
  the sole basis for determining who makes decisions when unexpected events occur."
- NIST, AI Risk Management Framework 1.0 (2023), core, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/:
  GOVERN 4, "Organizational teams are committed to a culture that considers and communicates AI risk."; GOVERN 4.1,
  "Organizational policies and practices are in place to foster a critical thinking and safety-first mindset" "in the
  design, development, deployment, and uses of AI systems to minimize potential negative impacts."; GOVERN 4.3,
  "Organizational practices are in place to enable AI testing, identification of incidents, and information sharing."
- NASA, Aviation Safety Reporting System overview, updated 3 March 2026,
  https://www.nasa.gov/human-systems-integration-division/aviation-safety-reporting-system-overview: a part of
  aviation safety culture "since 1976"; "a voluntary, confidential, non-punitive, safety reporting system"; "The FAA
  provides funding for the program and offers important incentives to reporters including protections against
  certificate action and civil fine."; "NASA serves as the independent third-party that manages the day-to-day operation
  of the program."; "All reports are held in strict confidence and de-identified by ASRS safety analysts."; "has
  collected and analyzed over 2 million safety reports to date"; reports come from "pilots, air traffic controllers,
  dispatchers, cabin crew, maintenance technicians, UAS/Drone operators".
- NTSB, investigation HWY18MH010, https://www.ntsb.gov/investigations/pages/hwy18mh010.aspx: a test vehicle of Uber
  Advanced Technologies Group, driven by its automated driving system, struck a pedestrian in Tempe, Arizona, on
  18 March 2018; "The ADS detected the pedestrian 5.6 seconds before impact."; "The system design precluded activation
  of emergency braking for collision mitigation"; probable cause, the operator's failure to monitor the driving
  environment; contributing, Uber ATG's "inadequate safety risk assessment procedures", "ineffective oversight of
  vehicle operators" and "lack of adequate mechanisms for addressing operators' automation complacency", "all a
  consequence of its inadequate safety culture." Letters of 11 December 2019,
  https://www.ntsb.gov/safety/safety-recs/recletters/H-19-047-052.pdf, on "the NTSB's November 19, 2019, report";
  H-19-52 to Uber ATG: "Complete the implementation of a safety management system for automated driving system testing"
  "that, at a minimum, includes safety policy, safety risk management, safety assurance, and safety promotion."

The scores on the chart, the company, its teams, reports, crew and years are made up by the course; the places of
Perrow's four examples follow the chart as the review describes it. Not legal advice.
The pictures show the learner's values with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-safety-culture"
LANGS = ("en", "nl")

# Perrow's chart as numbers: for each system, how complex its interactions are (0 linear, 10 complex) and how tight
# its coupling is (0 loose, 10 tight). The first four follow Perrow's chart as a review describes it; the four AI
# systems are scored by the course.
SYSTEMS = {
    "post office": {"complexity": 2, "coupling": 2},
    "dam": {"complexity": 2, "coupling": 8},
    "research lab": {"complexity": 8, "coupling": 2},
    "nuclear plant": {"complexity": 9, "coupling": 9},
    "spam filter": {"complexity": 3, "coupling": 3},
    "chat assistant": {"complexity": 7, "coupling": 3},
    "trading bot": {"complexity": 7, "coupling": 9},
    "coding agent": {"complexity": 8, "coupling": 6},
}
LINE = 5   # from this score on, a system counts as complex, or as tightly coupled

# The teams of the made-up AI company, and the reports they filed in one quarter: a team and the kind of report.
TEAMS = {"data", "training", "evals", "deploy", "support"}
REPORTS = [
    ("evals", "near miss"), ("support", "incident"), ("evals", "near miss"), ("data", "near miss"),
    ("deploy", "incident"), ("support", "near miss"), ("deploy", "incident"), ("evals", "incident"),
    ("data", "near miss"), ("deploy", "incident"),
]

# The crew on call: for each role its rank (5 is the highest) and its years of experience with each kind of problem.
CREW = {
    "director": {"rank": 5, "years": {"outage": 1, "bias": 2, "leak": 3}},
    "team lead": {"rank": 4, "years": {"outage": 4, "bias": 1, "leak": 2}},
    "security officer": {"rank": 3, "years": {"outage": 2, "bias": 0, "leak": 8}},
    "on-call engineer": {"rank": 2, "years": {"outage": 6, "bias": 0, "leak": 1}},
    "data scientist": {"rank": 2, "years": {"outage": 0, "bias": 7, "leak": 2}},
}
PROBLEMS = ["outage", "bias", "leak"]

NAMES = list(SYSTEMS)   # the systems, in the order of the chart's list
TEAM_ORDER = ["data", "training", "evals", "deploy", "support"]   # the teams, in the order of the pictures


def normal(systems, line):
    found = []
    for name, entry in systems.items():
        if entry["complexity"] >= line and entry["coupling"] >= line:
            found.append(name)
    return found


def silent(reports, teams):
    speaking = set()
    for team, kind in reports:
        if kind == "near miss":
            speaking.add(team)
    return teams - speaking


def decider(crew, problem):
    best = ""
    most = -1
    for role, entry in crew.items():
        years = entry["years"][problem]
        if years > most:
            best = role
            most = years
    return best


def numbers() -> dict:
    """The numbers the text uses, worked out from the made-up data."""
    kinds = {}
    for team, kind in REPORTS:
        kinds.setdefault(team, []).append(kind)
    return {
        "systems": len(SYSTEMS),
        "normal": normal(SYSTEMS, LINE),
        "normal_7": normal(SYSTEMS, 7),
        "reports": len(REPORTS),
        "near_misses": sum(kind == "near miss" for team, kind in REPORTS),
        "incidents": sum(kind == "incident" for team, kind in REPORTS),
        "kinds": kinds,
        "silent": sorted(silent(REPORTS, TEAMS)),
        "deciders": {p: decider(CREW, p) for p in PROBLEMS},
        "by_rank": max(CREW, key=lambda r: CREW[r]["rank"]),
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
        "title": "Perrow's chart, with four AI systems",
        "caption": "Across: complex interactions; up: tight coupling",
        "linear": "linear",
        "complex": "complex",
        "loose": "loose",
        "tight": "tight",
        "axis": "interactions",
        "up": "coupling",
        "perrow": "Perrow's examples, placed after a review of the book",
        "ours": "AI systems, scored by the course",
        "corner": "shaded: both scores 5 or more",
        "alt": "Perrow's chart: across, how complex the interactions of a system are, from linear to complex; up, how "
               "tight its coupling is, from loose to tight. The post office sits near the linear and loose corner, the "
               "dam near linear and tight, the research lab near complex and loose, and the nuclear plant near complex "
               "and tight. Four AI systems scored by the course: the spam filter near the post office, the chat "
               "assistant near the research lab, and the trading bot and the coding agent in the shaded corner, with "
               "the nuclear plant, where both scores are 5 or more.",
    },
    "nl": {
        "title": "Perrows grafiek met vier AI-systemen",
        "caption": "Opzij: complexe interacties; omhoog: strakke koppeling",
        "linear": "lineair",
        "complex": "complex",
        "loose": "los",
        "tight": "strak",
        "axis": "interacties",
        "up": "koppeling",
        "perrow": "voorbeelden van Perrow, geplaatst volgens een recensie",
        "ours": "AI-systemen, gescoord door de course",
        "corner": "gearceerd: beide scores 5 of meer",
        "alt": "De grafiek van Perrow: opzij hoe complex de interacties van een systeem zijn, van lineair tot complex; "
               "omhoog hoe strak de koppeling is, van los tot strak. Het postkantoor staat bij de hoek van lineair en "
               "los, de dam bij lineair en strak, het onderzoekslab bij complex en los, en de kerncentrale bij complex "
               "en strak. Vier AI-systemen, gescoord door de course: de spamfilter bij het postkantoor, de "
               "chatassistent bij het onderzoekslab, en de trading bot en de coding agent in de gearceerde hoek, samen "
               "met de kerncentrale, met beide scores 5 of meer.",
    },
}

# The names on the chart, in the lesson's language: the keys of SYSTEMS stay English in the code.
SYSTEM_TEXT = {
    "en": {name: name for name in SYSTEMS},
    "nl": {"post office": "postkantoor", "dam": "dam", "research lab": "onderzoekslab", "nuclear plant": "kerncentrale",
           "spam filter": "spamfilter", "chat assistant": "chatassistent", "trading bot": "trading bot",
           "coding agent": "coding agent"},
}
PERROW = ("post office", "dam", "research lab", "nuclear plant")   # Perrow's four examples; the rest are AI systems

_GX0, _GX1, _GY0, _GY1 = 44.0, 296.0, 248.0, 56.0   # the chart: left, right, the y of score 0, the y of score 10
# where the label of each system sits: dx and dy from its point, and its anchor
_LABEL = {"post office": (12, 3, "start"), "spam filter": (12, 3, "start"), "dam": (12, 3, "start"),
          "research lab": (12, 3, "start"), "chat assistant": (0, -12, "middle"), "nuclear plant": (0, 19, "middle"),
          "trading bot": (0, -12, "middle"), "coding agent": (12, 3, "start")}


def _gx(score: float) -> float:
    return _GX0 + (_GX1 - _GX0) * score / 10


def _gy(score: float) -> float:
    return _GY0 + (_GY1 - _GY0) * score / 10


def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", width: float = 1.2, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _chart(parts: list, lang: str, top: float) -> float:
    """Perrow's chart with the systems of SYSTEMS, the corner of both scores at least LINE shaded, its axes and
    ticks, shifted down by top; gives the y under the axis words."""
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    dy = top - _GY1
    # the corner runs on past 10, where no score can be, so that the labels of its systems stay inside it
    parts.append(_rect(_gx(LINE), _gy(10) + dy - 12, _GX1 + 28 - _gx(LINE), _gy(LINE) - _gy(10) + 12,
                       "var(--ea-inset)", ink3, "3 2", rx=2))
    parts += [_line(_GX0, _GY0 + dy, _GX1, _GY0 + dy, ink2, 1), _line(_GX0, _GY0 + dy, _GX0, _GY1 + dy, ink2, 1)]
    for score in (0, 5, 10):
        parts += [_line(_gx(score), _GY0 + dy, _gx(score), _GY0 + dy + 3, ink3, 1),
                  _t(_gx(score), _GY0 + dy + 12, str(score), 8, 500, ink2, "middle"),
                  _line(_GX0 - 3, _gy(score) + dy, _GX0, _gy(score) + dy, ink3, 1),
                  _t(_GX0 - 5, _gy(score) + dy + 3, str(score), 8, 500, ink2, "end")]
    parts += [_t(_GX0, _GY0 + dy + 24, w["linear"], 8, 500, ink2), _t(_GX1, _GY0 + dy + 24, w["complex"], 8, 500, ink2,
                                                                      "end"),
              _t((_GX0 + _GX1) / 2, _GY0 + dy + 24, w["axis"], 8.5, 700, ink, "middle"),
              _t(_GX0 + 4, _GY1 + dy - 6, w["up"], 8.5, 700, ink),
              _t(8, _gy(9) + dy + 3, w["tight"], 8, 500, ink2), _t(8, _gy(1) + dy + 3, w["loose"], 8, 500, ink2)]
    for name, entry in SYSTEMS.items():
        x, y = _gx(entry["complexity"]), _gy(entry["coupling"]) + dy
        parts.append(_circle(x, y, 3, "var(--ea-page)" if name in PERROW else ink, ink, 1.2))
        ddx, ddy, anchor = _LABEL[name]
        parts.append(_t(x + ddx, y + ddy, SYSTEM_TEXT[lang][name], 8.5, 500, ink2, anchor))
    return _GY0 + dy + 24


def _legend(parts: list, lang: str, y: float) -> float:
    """The legend of the chart: Perrow's examples, the AI systems and the shaded corner; gives the y under it."""
    w = IDEA_TEXT[lang]
    ink, ink2 = "var(--ea-ink)", "var(--ea-ink-2)"
    parts += [_circle(12, y - 3, 3, "var(--ea-page)", ink, 1.2), _t(20, y, w["perrow"], 8, 500, ink2),
              _circle(12, y + 9, 3, ink, ink, 1.2), _t(20, y + 12, w["ours"], 8, 500, ink2),
              _rect(8, y + 17, 8, 7, "var(--ea-inset)", "var(--ea-ink-3)", "3 2", rx=1),
              _t(20, y + 24, w["corner"], 8, 500, ink2)]
    return y + 24


def idea_picture(lang: str) -> str:
    """Perrow's chart: across how complex the interactions are, up how tight the coupling is, with the four examples
    of Perrow as open dots, the four AI systems of the course as filled dots, and the corner of both scores at least 5
    shaded. Ink only."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = [_t(8, 15, w["title"], 12, 700, "var(--ea-ink)"), _t(8, 30, w["caption"], 10, 500, "var(--ea-ink-2)")]
    bottom = _chart(parts, lang, 58)
    bottom = _legend(parts, lang, bottom + 16)
    return _svg(bottom + 8, w["alt"], parts)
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
        "normal": {
            "title": "Your normal, on Perrow's chart",
            "intro": "The chart of `C.SYSTEMS`, with a ring around each system that your `normal(C.SYSTEMS, 5)` "
                     "gives. A dashed circle: what the course gives, where yours differs.",
            "none": "Here come the rings, once `normal(systems, line)` gives back a list of names.",
            "right": "Right: the nuclear plant, the trading bot and the coding agent sit in the shaded corner, with "
                     "both scores 5 or more. In those three, small failures can meet in ways nobody planned, and "
                     "spread before anyone can step in.",
            "either": "Your list also holds systems with only one of the two scores at 5 or more, such as the dam. "
                      "Does one of the two scores make a system complex and tightly coupled?",
            "complexity": "Your list holds every system with complex interactions, the research lab and the chat "
                          "assistant too, whose coupling is loose. What about the coupling?",
            "coupling": "Your list holds every tightly coupled system, the dam too, whose interactions are linear. "
                        "What about the interactions?",
            "below": "Your list holds the systems with both scores under the line, near the linear and loose corner. "
                     "Which way round do the comparisons go?",
            "everything": "Your list holds every system. Does your condition compare both scores with `line`?",
            "empty": "Your list is empty, but three systems have both scores at 5 or more. Does your condition "
                     "compare `entry[\"complexity\"]` and `entry[\"coupling\"]` with `line`?",
            "off": "The systems with a dashed circle differ from what the course gives: the systems with both scores "
                   "at `line` or more.",
            "elsewhere": "Right for this chart with the line at 5, but not for the other cases of the check. What does "
                         "your function give with another line, or for a system right on the line?",
            "ring": "ring: in your list",
            "extra": "not systems of C.SYSTEMS: {names}",
            "count": "right for {n} of 8 systems",
        },
        "silent": {
            "title": "Your silent, team by team",
            "intro": "A row for each team in `C.TEAMS`: a dot for each near miss and each incident it reported in "
                     "`C.REPORTS`, and a filled cell when your `silent(C.REPORTS, C.TEAMS)` gives the team. A dashed "
                     "outline: what the course gives, where yours differs.",
            "none": "Here come the rows, once `silent(reports, teams)` gives back a set of teams.",
            "right": "Right: deploy reported three incidents and not one near miss, and training reported nothing at "
                     "all. A team with incidents but no near misses has had close calls too: it is just not telling "
                     "anyone.",
            "nothing": "Your set holds only the teams that reported nothing at all. Deploy reported three incidents, "
                       "but not one near miss: does an incident count as speaking up about what almost went wrong?",
            "incident": "Your set holds the teams that reported no incident. Which kind of report should count?",
            "everything": "Your set holds every team, as if nobody reported a near miss. Is `kind` compared with "
                          "`\"near miss\"`, written exactly as in the reports?",
            "empty": "Your set is empty, but two teams reported no near miss. Does your condition look at the kind of "
                     "each report?",
            "off": "The rows with a dashed outline differ from what the course gives: the teams that reported no near "
                   "miss.",
            "elsewhere": "Right for these reports, which are all near misses or incidents, but not for the other cases "
                         "of the check. What about a report of another kind, such as an idea?",
            "heads": ["team", "near misses", "incidents", "yours"],
            "extra": "not teams of C.TEAMS: {names}",
            "count": "right for {n} of 5 teams",
        },
        "decider": {
            "title": "Your decider, problem by problem",
            "intro": "A row for each role in `C.CREW`, with its rank and its years of experience with each problem. "
                     "In each problem's column, a filled cell for the role your `decider(C.CREW, problem)` gives. A "
                     "dashed outline: what the course gives, where yours differs.",
            "none": "Here come the cells, once `decider(crew, problem)` gives back the name of a role.",
            "right": "Right: the on-call engineer decides on an outage, the data scientist on bias and the security "
                     "officer on a leak. The director, with the highest rank, knows none of the three problems best.",
            "rank": "Your function looks at the rank: for an outage, it gives the team lead, while the on-call "
                    "engineer has the most years. Does rank decide, or experience with the problem?",
            "nobody": "Your function gives `\"\"` for every problem: no role passes your condition. Which "
                      "comparison finds more years than the most so far?",
            "last": "Your function gives the data scientist for every problem, the last role in `C.CREW`. Does your "
                    "condition compare `years` with the most years so far?",
            "off": "The cells with a dashed outline differ from what the course gives: for each problem, the first "
                   "role with the most years of experience.",
            "elsewhere": "Right for these three problems, in which no two roles have just as many years, but not for "
                         "the other cases of the check. With a tie, which role keeps the decision?",
            "heads": ["role", "rank"],
            "problems": {"outage": "outage", "bias": "bias", "leak": "leak"},
            "extra": "not roles of C.CREW: {names}",
            "count": "right for {n} of 3 problems",
        },
        "yours": {"normal": "your normal", "silent": "your silent", "decider": "your decider"},
        "alt": {"normal": "Your normal for the systems on the chart: {rows}.",
                "silent": "Your silent for the teams of the company: {rows}.",
                "decider": "Your decider for the problems of the crew: {rows}."},
    },
    "nl": {
        "normal": {
            "title": "Je normal, op de grafiek van Perrow",
            "intro": "De grafiek van `C.SYSTEMS`, met een ring om elk systeem dat je `normal(C.SYSTEMS, 5)` geeft. "
                     "Een gestreepte cirkel: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier komen de ringen, zodra `normal(systems, line)` een lijst met namen teruggeeft.",
            "right": "Goed: de kerncentrale, de trading bot en de coding agent staan in de gearceerde hoek, met beide "
                     "scores 5 of meer. Daar kunnen kleine fouten elkaar op een onvoorziene manier raken, en "
                     "zich verspreiden voordat iemand kan ingrijpen.",
            "either": "Je lijst bevat ook systemen met één van de twee scores op 5 of meer, zoals de dam. Maakt één "
                      "score een systeem complex en strak gekoppeld?",
            "complexity": "Je lijst bevat elk systeem met complexe interacties, ook het onderzoekslab en de "
                          "chatassistent, met een losse koppeling. Hoe zit het met de koppeling?",
            "coupling": "Je lijst bevat elk strak gekoppeld systeem, ook de dam, met lineaire interacties. Hoe zit het "
                        "met de interacties?",
            "below": "Je lijst bevat de systemen met beide scores onder de lijn, bij de hoek van lineair en los. Welke "
                     "kant op gaan de vergelijkingen?",
            "everything": "Je lijst bevat elk systeem. Vergelijkt je voorwaarde beide scores met `line`?",
            "empty": "Je lijst is leeg, terwijl drie systemen beide scores op 5 of meer hebben. Vergelijkt je "
                     "voorwaarde `entry[\"complexity\"]` en `entry[\"coupling\"]` met `line`?",
            "off": "De systemen met een gestreepte cirkel verschillen van wat de course geeft: de systemen met beide "
                   "scores op `line` of meer.",
            "elsewhere": "Goed voor deze grafiek met de lijn op 5, maar niet voor de andere gevallen van de check. Wat "
                         "geeft je functie met een andere lijn, of voor een systeem precies op de lijn?",
            "ring": "ring: in jouw lijst",
            "extra": "geen systemen van C.SYSTEMS: {names}",
            "count": "goed voor {n} van de 8 systemen",
        },
        "silent": {
            "title": "Je silent, team voor team",
            "intro": "Een rij voor elk team in `C.TEAMS`: een stip voor elke near miss en elk incident in "
                     "`C.REPORTS`, en een gevuld vakje als je `silent(C.REPORTS, C.TEAMS)` het team geeft. Een "
                     "streepjesrand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier komen de rijen, zodra `silent(reports, teams)` een set met teams teruggeeft.",
            "right": "Goed: deploy meldde drie incidenten en geen enkele near miss, en training meldde helemaal "
                     "niets. Een team met incidenten zonder near misses heeft ook bijna-ongelukken gehad, alleen "
                     "vertelt niemand erover.",
            "nothing": "Je set bevat alleen de teams zonder een enkele melding. Deploy meldde drie incidenten, en geen "
                       "enkele near miss: telt een incident als melden van wat bijna misging?",
            "incident": "Je set bevat de teams zonder incident. Welke soort melding hoort te tellen?",
            "everything": "Je set bevat elk team, alsof niemand een near miss meldde. Vergelijk je `kind` met "
                          "`\"near miss\"`, precies zo geschreven als in de meldingen?",
            "empty": "Je set is leeg, terwijl twee teams geen near miss meldden. Kijkt je voorwaarde naar de soort van "
                     "elke melding?",
            "off": "De rijen met een streepjesrand verschillen van wat de course geeft: de teams zonder near miss.",
            "elsewhere": "Goed voor deze meldingen, allemaal near misses of incidenten, maar niet voor de andere "
                         "gevallen van de check. Hoe zit het met een melding van een andere soort, zoals een idee?",
            "heads": ["team", "near misses", "incidenten", "jouw"],
            "extra": "geen teams van C.TEAMS: {names}",
            "count": "goed voor {n} van de 5 teams",
        },
        "decider": {
            "title": "Je decider, probleem voor probleem",
            "intro": "Een rij voor elke rol in `C.CREW`, met de rang en de jaren ervaring met elk probleem. In de "
                     "kolom van elk probleem een gevuld vakje voor de rol uit je `decider(C.CREW, problem)`. Een "
                     "streepjesrand: wat de course geeft, waar het jouwe verschilt.",
            "none": "Hier komen de vakjes, zodra `decider(crew, problem)` de naam van een rol teruggeeft.",
            "right": "Goed: de on-call engineer beslist bij een storing, de data scientist bij bias en de security "
                     "officer bij een lek. De director, met de hoogste rang, kent geen van de drie problemen het best.",
            "rank": "Je functie kijkt naar de rang: bij een storing geeft je functie de team lead, terwijl de "
                    "on-call engineer de meeste jaren heeft. Beslist de rang, of de ervaring met het probleem?",
            "nobody": "Je functie geeft `\"\"` voor elk probleem: geen rol komt door je voorwaarde. Welke "
                      "vergelijking vindt meer jaren dan het hoogste aantal tot nu toe?",
            "last": "Je functie geeft voor elk probleem de data scientist, de laatste rol in `C.CREW`. Vergelijkt je "
                    "voorwaarde `years` met het hoogste aantal jaren tot nu toe?",
            "off": "De vakjes met een streepjesrand verschillen van wat de course geeft: voor elk probleem de eerste "
                   "rol met de meeste jaren ervaring.",
            "elsewhere": "Goed voor deze drie problemen, zonder twee rollen met evenveel jaren, maar niet voor de "
                         "andere gevallen van de check. Welke rol houdt de beslissing bij een gelijke stand?",
            "heads": ["rol", "rang"],
            "problems": {"outage": "storing", "bias": "bias", "leak": "lek"},
            "extra": "geen rollen van C.CREW: {names}",
            "count": "goed voor {n} van de 3 problemen",
        },
        "yours": {"normal": "jouw normal", "silent": "jouw silent", "decider": "jouw decider"},
        "alt": {"normal": "Je normal voor de systemen op de grafiek: {rows}.",
                "silent": "Je silent voor de teams van het bedrijf: {rows}.",
                "decider": "Je decider voor de problemen van de crew: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"
_SHOWN = 8   # the most items a message writes out


def _items(v) -> list | None:
    """The learner's answer as a list: a set, list or tuple of names, or of uses written as tuples of names; None for
    anything else."""
    if not isinstance(v, (set, frozenset, list, tuple)):
        return None
    if all(isinstance(x, str) for x in v):
        return list(v)
    if all(isinstance(x, tuple) and all(isinstance(p, str) for p in x) for x in v):
        return list(v)
    return None


def _same(a, b) -> bool:
    """The same items in any container: a set, a list or a tuple, each item once; anything else compares as a
    value."""
    ia, ib = _items(a), _items(b)
    if ia is not None and ib is not None:
        return len(ia) == len(set(ia)) and set(ia) == set(ib)
    return check.same_value(a, b)


def _item_code(x) -> str:
    """One name, or one use, as the lessons write it in code: ("voice team", "calls", "training")."""
    if isinstance(x, tuple):
        return "(" + ", ".join(check._as_code(p) for p in x) + ")"
    return check._as_code(x)


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a set by its items from A to Z, a list or tuple in
    its own order, anything else as Python prints it. Text with a backtick or a brace goes in a code element with the
    braces as entities, so it cannot read as a placeholder."""
    items = _items(v)
    if items is None or isinstance(v, str):
        text_ = check._as_value(v)
    else:
        if isinstance(v, (set, frozenset)):
            items, open_, close = sorted(items), "{", "}"
        elif isinstance(v, tuple):
            open_, close = "(", ")"
        else:
            open_, close = "[", "]"
        if not items:
            return "`set()`" if open_ == "{" else f"`{open_}{close}`"
        inner = ", ".join(_item_code(x) for x in items[:_SHOWN])
        if len(items) > _SHOWN:
            return {"en": f"`{open_}{inner}, …{close}` ({len(items)} items in all)",
                    "nl": f"`{open_}{inner}, …{close}` ({len(items)} items in totaal)"}
        text_ = f"{open_}{inner}{close}"
    if "`" not in text_ and "{" not in text_ and "}" not in text_:
        return f"`{text_}`"
    if isinstance(v, (set, frozenset)) and "`" not in text_ and not any("{" in x or "}" in x for x in items):
        return f"`{text_}`"
    return "<code>" + html.escape(text_).replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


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


def _cell(x: float, y: float, mine: bool, good: bool) -> list:
    """One cell for the learner's answer: filled when the answer holds the item, with a dashed outline when it
    differs from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = []
    if mine:
        out.append(_rect(x, y, 26, 10, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss,
                         rx=2))
    elif good:
        out.append(f'<circle cx="{x + 13:.1f}" cy="{y + 5:.1f}" r="1.3" style="fill:{ink3}"/>')
    if not good:
        out.append(_rect(x - 2, y - 2, 30, 14, "none", ink, "2 1.5", rx=3))
    return out


def _mark(x: float, y: float, on: bool) -> list:
    """A fact of the course's data, in ink: a box when it holds, a short dash when it does not."""
    if on:
        return [_rect(x, y, 26, 10, "var(--ea-inset)", "var(--ea-ink-2)", rx=2)]
    return [_line(x + 10, y + 5, x + 16, y + 5, "var(--ea-ink-3)", 1)]


def _item_text(x) -> str:
    return " / ".join(x) if isinstance(x, tuple) else x


def _foot(w, parts: list, y: float, right_: int, off: bool, extra: list) -> float:
    """The rule, the count and the learner's items that the course does not know, escaped and cut; gives the height
    of the picture."""
    parts += [_line(8, y, 322, y, _COLORS[4], 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, _COLORS[1] if off else _PRED_TEXT)]
    lines = _wrap(w["extra"].format(names=", ".join(sorted(_item_text(x) for x in extra))), 70) if extra else []
    for j, line in enumerate(lines):
        parts.append(_t(8, y + 27 + 10 * j, line, 8, 500, _COLORS[1]))
    return y + 22 + 10 * len(lines)


def _figure(name: str, lang: str, parts: list, height: float, off: bool, alt_rows: list, note: str) -> str:
    words_ = YOURS_TEXT[lang]
    parts.insert(0, _t(322, 12, words_["yours"][name], 10.5, 700, _COLORS[1] if off else _PRED_TEXT, "end"))
    alt = words_["alt"][name].format(rows=", ".join(alt_rows) or "-")
    w = words_[name]
    return yours.figure(w["title"], _note(w["intro"]) + _svg(height, alt, parts) + note, alt=w["title"])



def normal_picture(seen) -> str:
    """Perrow's chart with a ring around each system the learner's normal gives, and a dashed circle where it differs
    from the course's."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["normal"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(copy.deepcopy(SYSTEMS), LINE))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), set(normal(SYSTEMS, LINE))
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    parts = []
    bottom = _chart(parts, lang, 40)
    right_ = 0
    dy = 40 - _GY1
    for name, entry in SYSTEMS.items():
        x, y = _gx(entry["complexity"]), _gy(entry["coupling"]) + dy
        good = (name in mine) == (name in want)
        right_ += good
        if name in mine:
            parts.append(_circle(x, y, 6.5, "none", pred if good else loss, 2))
        if not good:
            parts.append(_circle(x, y, 9.5, "none", ink, 1, "2 1.5"))
    parts += [_circle(12, bottom + 13, 4.5, "none", pred, 2), _t(22, bottom + 16, w["ring"], 8, 500, ink2)]
    height = _foot(w, parts, bottom + 26, right_, off, sorted(mine - set(NAMES)))
    if off:
        def where(test):
            return {n for n, e in SYSTEMS.items() if test(e)}
        if mine == where(lambda e: e["complexity"] >= LINE or e["coupling"] >= LINE):
            key = "either"
        elif mine == where(lambda e: e["complexity"] >= LINE):
            key = "complexity"
        elif mine == where(lambda e: e["coupling"] >= LINE):
            key = "coupling"
        elif mine == where(lambda e: e["complexity"] < LINE and e["coupling"] < LINE):
            key = "below"
        elif mine >= set(NAMES):
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, normal):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("normal", lang, parts, height, off, [SYSTEM_TEXT[lang][n] for n in NAMES if n in mine], note)


_SCOLS = (8.0, 100.0, 190.0)   # the columns of silent: team, near misses, incidents
_CX = 290.0   # the column of the learner's cells


def silent_picture(seen) -> str:
    """A row for each team, with a dot for each near miss and each incident it reported, and a cell for each team
    the learner's silent gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["silent"]
    fn = _fn(seen)
    got = _items(_call(lambda: fn(list(REPORTS), set(TEAMS)))) if fn else None
    if got is None or any(not isinstance(x, str) for x in got):
        return _none(w)
    mine, want = set(got), silent(REPORTS, TEAMS)
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or len(got) != len(mine)
    heads = w["heads"]
    parts = [_t(_SCOLS[0], 40, heads[0], 8, 700, ink2), _t(_SCOLS[1], 40, heads[1], 8, 700, ink2),
             _t(_SCOLS[2], 40, heads[2], 8, 700, ink2), _t(_CX + 13, 40, heads[3], 8, 700, ink2, "middle")]
    y0, row = 48.0, 17.0
    right_ = 0
    for r, team in enumerate(TEAM_ORDER):
        y = y0 + r * row
        good = (team in mine) == (team in want)
        right_ += good
        parts.append(_t(_SCOLS[0], y + 8.5, team, 8.5, 500, ink2))
        for col, kind in ((1, "near miss"), (2, "incident")):
            count = sum(1 for t, k in REPORTS if t == team and k == kind)
            for j in range(count):
                parts.append(_circle(_SCOLS[col] + 4 + 11 * j, y + 5, 3.2,
                                     "var(--ea-page)" if kind == "near miss" else ink2, ink2, 1.2))
            if not count:
                parts.append(_line(_SCOLS[col] + 1, y + 5, _SCOLS[col] + 7, y + 5, ink3, 1))
        parts += _cell(_CX, y, team in mine, good)
    height = _foot(w, parts, y0 + len(TEAMS) * row + 6, right_, off, sorted(mine - TEAMS))
    if off:
        if mine == TEAMS - {t for t, k in REPORTS}:
            key = "nothing"
        elif mine == TEAMS - {t for t, k in REPORTS if k == "incident"}:
            key = "incident"
        elif mine >= TEAMS:
            key = "everything"
        elif not mine:
            key = "empty"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, silent):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    return _figure("silent", lang, parts, height, off, [t for t in TEAM_ORDER if t in mine], note)


_DCOLS = (8.0, 112.0, 160.0)   # the columns of decider: role, rank, the first problem
_DSTEP = 52.0   # the step between the problems' columns


def _by_rank(crew, problem):
    """What decider gives with entry["rank"] > most in its condition: a known mistake."""
    best, most = "", -1
    for role, entry in crew.items():
        years = entry["years"][problem]
        if entry["rank"] > most:
            best, most = role, years
    return best


def decider_picture(seen) -> str:
    """A row for each role with its rank and its years per problem, and in each problem's column a cell for the role
    the learner's decider gives."""
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["decider"]
    fn = _fn(seen)
    if not fn:
        return _none(w)
    got = {p: _call(lambda p=p: fn(copy.deepcopy(CREW), p)) for p in PROBLEMS}
    if all(g is None for g in got.values()) or any(g is not None and not isinstance(g, str) for g in got.values()):
        return _none(w)
    want = {p: decider(CREW, p) for p in PROBLEMS}
    pred, loss, ink, ink2, ink3 = _COLORS
    off = got != want
    parts = [_t(_DCOLS[0], 40, w["heads"][0], 8, 700, ink2), _t(_DCOLS[1] + 10, 40, w["heads"][1], 8, 700, ink2,
                                                                  "middle")]
    for k, p in enumerate(PROBLEMS):
        parts.append(_t(_DCOLS[2] + k * _DSTEP + 13, 40, w["problems"][p], 8, 700, ink2, "middle"))
    y0, row = 48.0, 17.0
    for r, (role, entry) in enumerate(CREW.items()):
        y = y0 + r * row
        parts += [_t(_DCOLS[0], y + 8.5, role, 8.5, 500, ink2), _t(_DCOLS[1] + 10, y + 8.5, str(entry["rank"]), 8.5,
                                                                   500, ink2, "middle")]
        for k, p in enumerate(PROBLEMS):
            x = _DCOLS[2] + k * _DSTEP
            good = got[p] == want[p]
            if got[p] == role:
                parts.append(_rect(x, y, 26, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                                   pred if good else loss, rx=2))
            if want[p] == role and not good:
                parts.append(_rect(x - 2, y - 2, 30, 15, "none", ink, "2 1.5", rx=3))
            parts.append(_t(x + 13, y + 8.5, str(entry["years"][p]), 8.5, 500, ink if got[p] == role else ink2,
                            "middle"))
    right_ = sum(got[p] == want[p] for p in PROBLEMS)
    extra = sorted({g for g in got.values() if isinstance(g, str) and g not in CREW})
    height = _foot(w, parts, y0 + len(CREW) * row + 6, right_, off, extra)
    if off:
        if got == {p: _by_rank(CREW, p) for p in PROBLEMS}:
            key = "rank"
        elif all(g == "" for g in got.values()):
            key = "nobody"
        elif all(g == list(CREW)[-1] for g in got.values()):
            key = "last"
        else:
            key = "off"
        note = _note(w[key], _LOSS_UI)
    elif _elsewhere(seen, fn, decider):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    rows = [f"{w['problems'][p]}: {got[p] if isinstance(got[p], str) else '-'}" for p in PROBLEMS]
    return _figure("decider", lang, parts, height, off, rows, note)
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
    """A list or dict of the lesson's, written in the check's messages by its name, such as C.SYSTEMS; the learner's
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


_SYSTEMS = Named(SYSTEMS, "C.SYSTEMS")
_REPORTS = Named(REPORTS, "C.REPORTS")
_TEAMS = Named(TEAMS, "C.TEAMS")
_CREW = Named(CREW, "C.CREW")
_ROBOTS = _named({"warehouse robot": {"complexity": 6, "coupling": 8},
                  "self-driving car": {"complexity": 8, "coupling": 9}})
_SHIFTS = _named({"night shift": {"rank": 1, "years": {"outage": 3}},
                  "day shift": {"rank": 2, "years": {"outage": 3}}})


# exercise 1: normal, the systems with complex interactions and tight coupling
def _no(fill: str) -> str:
    return ("def normal(systems, line):\n    found = []\n    for name, entry in systems.items():\n"
            f"        if {fill}:\n            found.append(name)\n    return found\n")


_NO_START = _no("...")
_NO = _no('entry["complexity"] >= line and entry["coupling"] >= line')
_NO_ABOVE = _no('entry["complexity"] > line and entry["coupling"] > line')
_NO_EITHER = _no('entry["complexity"] >= line or entry["coupling"] >= line')
_NO_COMPLEXITY = _no('entry["complexity"] >= line')
_NO_COUPLING = _no('entry["coupling"] >= line')
_NO_BELOW = _no('entry["complexity"] < line and entry["coupling"] < line')
_NO_FIVE = _no('entry["complexity"] >= 5 and entry["coupling"] >= 5')
_NO_TEXT = _no('"entry[\'complexity\'] >= line and entry[\'coupling\'] >= line"')
_NO_SYSTEMS = _no('systems["complexity"] >= line and systems["coupling"] >= line')
_NO_QUOTES = _no("entry[complexity] >= line and entry[coupling] >= line")
_NO_KEY = _no('entry["complex"] >= line and entry["tight"] >= line')
_NO_NAME = _no('name["complexity"] >= line and name["coupling"] >= line')


# exercise 2: silent, the teams that reported no near miss
def _si(fill: str) -> str:
    return ("def silent(reports, teams):\n    speaking = set()\n    for team, kind in reports:\n"
            f"        if {fill}:\n            speaking.add(team)\n    return teams - speaking\n")


_SI_START = _si("...")
_SI = _si('kind == "near miss"')
_SI_NOT_INCIDENT = _si('kind != "incident"')
_SI_ANY = _si("True")
_SI_INCIDENT = _si('kind == "incident"')
_SI_NOBODY = _si('kind == "near misses"')
_SI_QUOTES = _si("kind == near_miss")


# exercise 3: decider, the role with the most years of experience with a problem
def _de(fill: str) -> str:
    return ("def decider(crew, problem):\n    best = \"\"\n    most = -1\n    for role, entry in crew.items():\n"
            "        years = entry[\"years\"][problem]\n"
            f"        if {fill}:\n            best = role\n            most = years\n    return best\n")


_DE_START = _de("...")
_DE = _de("years > most")
_DE_TIE = _de("years >= most")
_DE_RANK = _de('entry["rank"] > most')
_DE_FEWER = _de("years < most")
_DE_TEXT = _de('"years > most"')
_DE_DICT = _de('entry["years"] > most')
_DE_BEST = _de("years > best")
_DE_ROLE = _de("role > most")

# The visible cases of normal have no score exactly on the line, so that a function with > gives the same; the hidden
# cases hold such scores, the trading bot with the line at 7 among them. The visible cases of silent have only near
# misses and incidents, so that a function that asks for anything but an incident gives the same; a hidden case holds
# an idea. The visible cases of decider have no two roles with just as many years, so that a function with >= gives
# the same; a hidden case holds a night shift and a day shift with three years each.


def _key_error(names: tuple):
    """A test on a KeyError for one of names, such as a key the dict does not have."""
    def test(e: BaseException) -> bool:
        return isinstance(e, KeyError) and bool(e.args) and e.args[0] in names
    return test


def _name_error(names: tuple):
    """A test on a NameError for one of names, such as a key that misses its quotes."""
    def test(e: BaseException) -> bool:
        return isinstance(e, NameError) and any(f"'{name}'" in str(e) for name in names)
    return test


def _string_index(e: BaseException) -> bool:
    """A TypeError from a piece of text used as a dict, such as name["complexity"]."""
    return isinstance(e, TypeError) and "string indices must be integers" in str(e)


def _compare_error(left: str, right: str):
    """A test on a TypeError from > between a `left` and a `right`, such as a dict and a number."""
    def test(e: BaseException) -> bool:
        return isinstance(e, TypeError) and f"'{left}' and '{right}'" in str(e)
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


def _shown_role(v):
    """{got} and {want} for decider: a role as Python writes it, with its own backticks."""
    if isinstance(v, str) and "`" not in v and "{" not in v and "}" not in v:
        return f"`{_written(v)}`"
    return _shown(v)


EXERCISES = {
    "normal": FunctionBox(
        name="normal",
        function="normal",
        start=_NO_START,
        solution=_NO,
        visible=[(_SYSTEMS, 5), (_ROBOTS, 7)],
        hidden=[(_SYSTEMS, 7), (_named({"airways": {"complexity": 5, "coupling": 5}}), 5), (_named({}), 5),
                (_SYSTEMS, 10), (_SYSTEMS, 0)],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=normal_picture,
        mistakes=[
            Mistake("either", wrong=_NO_EITHER,
                    en="`{call}` gives {got}, and it should give {want}: with `or`, one score at `line` or more is "
                       "enough. Does a system need both?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `or` is één score op `line` of meer genoeg. "
                       "Heeft een systeem allebei nodig?"),
            Mistake("complexity", wrong=_NO_COMPLEXITY,
                    en="`{call}` gives {got}, and it should give {want}: your function only looks at the "
                       "interactions. What about the coupling?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie kijkt alleen naar de interacties. "
                       "Hoe zit het met de koppeling?"),
            Mistake("coupling", wrong=_NO_COUPLING,
                    en="`{call}` gives {got}, and it should give {want}: your function only looks at the coupling. "
                       "What about the interactions?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie kijkt alleen naar de koppeling. Hoe "
                       "zit het met de interacties?"),
            Mistake("below", wrong=_NO_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the systems with both scores "
                       "under the line. Which way round do the comparisons go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de systemen met beide scores "
                       "onder de lijn. Welke kant op gaan de vergelijkingen?"),
            Mistake("five", wrong=_NO_FIVE,
                    en="`{call}` gives {got}, and it should give {want}: your function compares the scores with 5, "
                       "and the check can pass another `line`. Which name holds the line?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt de scores met 5, en de "
                       "check kan een andere `line` meegeven. Welke naam bevat de lijn?"),
            Mistake("text", wrong=_NO_TEXT, **_TEXT_MISTAKE),
            Mistake("systems", error=_key_error(("complexity", "coupling")),
                    en="With `{call}`, your function stops with a `KeyError`: `systems` holds a dict for each system, "
                       "by name, and has no key `\"complexity\"` of its own. Which name in the `for` holds the dict "
                       "of one system?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: `systems` bevat een dict voor elk systeem, "
                       "op naam, en heeft zelf geen key `\"complexity\"`. Welke naam in de `for` bevat de dict van "
                       "één systeem?"),
            Mistake("quotes", error=_name_error(("complexity", "coupling")),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, `complexity` is a "
                       "name, and your function has no such name. How do you write a key that is a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens is `complexity` een "
                       "naam, en je functie kent deze naam niet. Hoe schrijf je een key van tekst?"),
            Mistake("key", error=_key_error(("complex", "tight", "interactions", "coupled")),
                    en="With `{call}`, your function stops with a `KeyError`: the dict of a system has the keys "
                       "`\"complexity\"` and `\"coupling\"`. Which key holds the score of the interactions?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: de dict van een systeem heeft de keys "
                       "`\"complexity\"` en `\"coupling\"`. Welke key bevat de score van de interacties?"),
            Mistake("name", error=_string_index,
                    en="With `{call}`, your function stops with a `TypeError`: `name` is the name of a system, a "
                       "piece of text, not its dict. Which name in the `for` holds the dict of one system?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `name` is de naam van een systeem, een "
                       "stuk tekst, niet de dict van het systeem. Welke naam in de `for` bevat de dict van één "
                       "systeem?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `entry[\"complexity\"]` is at least `line`, and "
                            "`entry[\"coupling\"]` is at least `line`.",
                      "nl": "Vervang de `...` door een voorwaarde: `entry[\"complexity\"]` is minstens `line`, en "
                            "`entry[\"coupling\"]` is minstens `line`."},
            "arguments": _args_text("systems, line", {"en": "a dict of systems and a number for the line",
                                                      "nl": "een dict met systemen en een getal voor de lijn"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "system with both scores at `line` or more?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elk systeem met "
                            "beide scores op `line` of meer?"},
            "almost": {"en": "Right for the cases the check shows first, in which no score lies exactly on the line. "
                             "But `{call}` gives {got}, and it should give {want}. Does a score right on the line "
                             "count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder score precies op de "
                             "lijn. Maar `{call}` geeft {got}, en het moet {want} zijn. Telt een score precies op de "
                             "lijn mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which AI system sits closest to the nuclear "
                              "plant?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk AI-systeem staat het dichtst bij de "
                              "kerncentrale?"},
        },
    ),
    "silent": FunctionBox(
        name="silent",
        function="silent",
        start=_SI_START,
        solution=_SI,
        visible=[(_REPORTS, _TEAMS),
                 (_named([("ops", "near miss"), ("ml", "incident")]), _named({"ops", "ml", "legal"}))],
        hidden=[(_named([("ops", "idea"), ("ml", "near miss")]), _named({"ops", "ml"})), (_named([]), _TEAMS),
                (_REPORTS, _named(set())), (_named([("visitors", "near miss")]), _named({"ops"})),
                (_named([("ops", "incident"), ("ops", "near miss")]), _named({"ops"}))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=silent_picture,
        mistakes=[
            Mistake("any", wrong=_SI_ANY,
                    en="`{call}` gives {got}, and it should give {want}: in your function, every report counts, "
                       "incidents too, so only teams that reported nothing at all stay silent. Which kind of report "
                       "should count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: in je functie telt elke melding, ook een "
                       "incident, en zo blijven alleen teams zonder een enkele melding stil. Welke soort melding hoort "
                       "te tellen?"),
            Mistake("incident", wrong=_SI_INCIDENT,
                    en="`{call}` gives {got}, and it should give {want}: your set holds the teams that reported no "
                       "incident. Which kind of report should count?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je set bevat de teams zonder incident. Welke "
                       "soort melding hoort te tellen?"),
            Mistake("nobody", wrong=_SI_NOBODY,
                    en="`{call}` gives {got}, and it should give {want}: in your function, no report counts, so every "
                       "team stays silent. Is `kind` compared with `\"near miss\"`, written exactly as in the "
                       "reports?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: in je functie telt geen enkele melding, en zo "
                       "blijft elk team stil. Vergelijk je `kind` met `\"near miss\"`, precies zo geschreven als in de "
                       "meldingen?"),
            Mistake("quotes", error=_name_error(("near_miss", "near")),
                    en="With `{call}`, your function stops with a `NameError`: without quotes, your function looks "
                       "for a name, and has no such name. How do you write a piece of text?",
                    nl="Met `{call}` stopt je functie met een `NameError`: zonder aanhalingstekens zoekt je functie "
                       "een naam, en kent deze naam niet. Hoe schrijf je een stuk tekst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `kind` is `\"near miss\"`.",
                      "nl": "Vervang de `...` door een voorwaarde: `kind` is `\"near miss\"`."},
            "arguments": _args_text("reports, teams",
                                    {"en": "a list of reports, each a team and a kind, and a set of teams",
                                     "nl": "een lijst met meldingen, elk een team en een soort, en een set met teams"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold for each "
                            "report that is a near miss, and for nothing else?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde voor elke melding van "
                            "een near miss, en voor niets anders?"},
            "almost": {"en": "Right for the cases the check shows first, in which every report is a near miss or an "
                             "incident. But `{call}` gives {got}, and it should give {want}. What about a report of "
                             "another kind, such as an idea?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met alleen near misses en "
                             "incidenten. Maar `{call}` geeft {got}, en het moet {want} zijn. Hoe zit het met een "
                             "melding van een andere soort, zoals een idee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which silent team did report problems?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk stil team meldde wel problemen?"},
        },
    ),
    "decider": FunctionBox(
        name="decider",
        function="decider",
        start=_DE_START,
        solution=_DE,
        visible=[(_CREW, "outage"), (_CREW, "bias")],
        hidden=[(_CREW, "leak"), (_SHIFTS, "outage"), (_named({}), "outage"),
                (_named({"intern": {"rank": 1, "years": {"bias": 0}}}), "bias")],
        compare=_same,
        show=_shown_role,
        first=[_DOTS],
        picture=decider_picture,
        mistakes=[
            Mistake("rank", wrong=_DE_RANK,
                    en="`{call}` gives {got}, and it should give {want}: your function compares the rank, while the "
                       "decision goes to whoever knows the problem best. Which name holds the years of experience "
                       "with the problem?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie vergelijkt de rang, terwijl de "
                       "beslissing gaat naar wie het probleem het best kent. Welke naam bevat de jaren ervaring met "
                       "het probleem?"),
            Mistake("text", wrong=_DE_TEXT, **_TEXT_MISTAKE),
            Mistake("dict", error=_compare_error("dict", "int"),
                    en="With `{call}`, your function stops with a `TypeError`: `entry[\"years\"]` is the dict of "
                       "years per problem, and `>` cannot compare a dict with a number. Which name holds the years "
                       "for this problem?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `entry[\"years\"]` is de dict met jaren per "
                       "probleem, en `>` kan een dict niet met een getal vergelijken. Welke naam bevat de jaren voor "
                       "dit probleem?"),
            Mistake("best", error=_compare_error("int", "str"),
                    en="With `{call}`, your function stops with a `TypeError`: `best` holds the name of a role, a "
                       "piece of text, and `>` cannot compare it with a number. Which name holds the most years so "
                       "far?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `best` bevat de naam van een rol, een stuk "
                       "tekst, en `>` kan tekst niet met een getal vergelijken. Welke naam bevat het hoogste aantal "
                       "jaren tot nu toe?"),
            Mistake("role", error=_compare_error("str", "int"),
                    en="With `{call}`, your function stops with a `TypeError`: `role` is the name of a role, a piece "
                       "of text, and `>` cannot compare it with a number. Which name holds the years of this role?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `role` is de naam van een rol, een stuk "
                       "tekst, en `>` kan tekst niet met een getal vergelijken. Welke naam bevat de jaren van deze "
                       "rol?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a condition: `years` is more than `most`.",
                      "nl": "Vervang de `...` door een voorwaarde: `years` is meer dan `most`."},
            "arguments": _args_text("crew, problem", {"en": "a dict of roles and the name of a problem",
                                                      "nl": "een dict met rollen en de naam van een probleem"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hand the decision "
                            "to a role only when it has more years with the problem than every role before it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geeft je voorwaarde de beslissing alleen aan "
                            "een rol met meer jaren ervaring dan elke eerdere rol?"},
            "almost": {"en": "Right for the cases the check shows first, in which no two roles have just as many "
                             "years. But `{call}` gives {got}, and it should give {want}. With a tie, does the first "
                             "role keep the decision?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder twee rollen met evenveel "
                             "jaren. Maar `{call}` geeft {got}, en het moet {want} zijn. Houdt de eerste rol de "
                             "beslissing bij een gelijke stand?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: for which problem would the director decide "
                              "worst?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welk probleem zou de director het "
                              "slechtst beslissen?"},
        },
    ),
}

REQUIRED = ["normal", "silent", "decider", "uber"]

CASES = [
    ("normal", _NO_START, "empty", None),
    ("normal", "", "empty", None),
    ("normal", _NO, "correct", None),
    ("normal", _no('entry["coupling"] >= line and entry["complexity"] >= line'), "correct", None),
    ("normal", _no('min(entry["complexity"], entry["coupling"]) >= line'), "correct", None),
    ("normal", _no('not (entry["complexity"] < line or entry["coupling"] < line)'), "correct", None),
    ("normal", _no('line <= entry["complexity"] and line <= entry["coupling"]'), "correct", None),
    ("normal", _NO_ABOVE, "almost", None),
    ("normal", _NO_EITHER, "wrong", "either"),
    ("normal", _NO_COMPLEXITY, "wrong", "complexity"),
    ("normal", _NO_COUPLING, "wrong", "coupling"),
    ("normal", _NO_BELOW, "wrong", "below"),
    ("normal", _NO_FIVE, "wrong", "five"),
    ("normal", _NO_TEXT, "wrong", "text"),
    ("normal", _no('entry["complexity"] >= line and entry["coupling"] >= 8'), "wrong", None),
    ("normal", _NO_SYSTEMS, "error", "systems"),
    ("normal", _NO_QUOTES, "error", "quotes"),
    ("normal", _NO_KEY, "error", "key"),
    ("normal", _NO_NAME, "error", "name"),
    ("normal", _no('entry["complexity"] >= line and entry["coupling"] >= line)'), "error", None),
    ("normal", _no('entri["complexity"] >= line and entry["coupling"] >= line'), "error", None),
    ("normal", _NO.replace("def normal(systems, line):", "def normal(systems):"), "error", "arguments"),
    ("normal", _NO.replace("    return found\n", "    if len(found) == -1:\n        return found\n"), "wrong",
     "unreached"),
    ("normal", _NO.replace("return ", "answer = "), "wrong", "no-return"),
    ("normal", _NO.replace("    return found\n", "    print(found)\n"), "wrong", "prints"),
    ("normal", _NO + "    more = ...\n", "wrong", "dots-left"),
    ("normal", "x = 1\n", "wrong", "no-function"),
    ("silent", _SI_START, "empty", None),
    ("silent", "", "empty", None),
    ("silent", _SI, "correct", None),
    ("silent", _si('"near miss" == kind'), "correct", None),
    ("silent", _si('kind in ("near miss",)'), "correct", None),
    ("silent", _si('kind == "near miss" and team in teams'), "correct", None),
    ("silent", _SI_NOT_INCIDENT, "almost", None),
    ("silent", _SI_ANY, "wrong", "any"),
    ("silent", _si("kind"), "wrong", "any"),
    ("silent", _SI_INCIDENT, "wrong", "incident"),
    ("silent", _SI_NOBODY, "wrong", "nobody"),
    ("silent", _si('team == "near miss"'), "wrong", "nobody"),
    ("silent", _si('team == "evals"'), "wrong", None),
    ("silent", _SI_QUOTES, "error", "quotes"),
    ("silent", _si('kind == "near miss")'), "error", None),
    ("silent", _si('knd == "near miss"'), "error", None),
    ("silent", _SI.replace("def silent(reports, teams):", "def silent(reports):"), "error", "arguments"),
    ("silent", _SI.replace("    return teams - speaking\n",
                           "    if len(speaking) == -1:\n        return teams - speaking\n"), "wrong", "unreached"),
    ("silent", _SI.replace("return ", "answer = "), "wrong", "no-return"),
    ("silent", _SI.replace("    return teams - speaking\n", "    print(teams - speaking)\n"), "wrong", "prints"),
    ("silent", _SI + "    more = ...\n", "wrong", "dots-left"),
    ("silent", "x = 1\n", "wrong", "no-function"),
    ("decider", _DE_START, "empty", None),
    ("decider", "", "empty", None),
    ("decider", _DE, "correct", None),
    ("decider", _de("most < years"), "correct", None),
    ("decider", _de("years - most > 0"), "correct", None),
    ("decider", _de("not years <= most"), "correct", None),
    ("decider", _de('entry["years"][problem] > most'), "correct", None),
    ("decider", _DE_TIE, "almost", None),
    ("decider", _DE_RANK, "wrong", "rank"),
    ("decider", _DE_FEWER, "wrong", None),
    ("decider", _DE_TEXT, "wrong", "text"),
    ("decider", _de("years > 6"), "wrong", None),
    ("decider", _DE_DICT, "error", "dict"),
    ("decider", _DE_BEST, "error", "best"),
    ("decider", _DE_ROLE, "error", "role"),
    ("decider", _de("years > most)"), "error", None),
    ("decider", _de("year > most"), "error", None),
    ("decider", _DE.replace("def decider(crew, problem):", "def decider(crew):"), "error", "arguments"),
    ("decider", _DE.replace("    return best\n", "    if most == -2:\n        return best\n"), "wrong",
     "unreached"),
    ("decider", _DE.replace("return ", "answer = "), "wrong", "no-return"),
    ("decider", _DE.replace("    return best\n", "    print(best)\n"), "wrong", "prints"),
    ("decider", _DE + "    more = ...\n", "wrong", "dots-left"),
    ("decider", "x = 1\n", "wrong", "no-function"),
]
