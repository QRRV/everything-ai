# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson hai-in-the-loop: judged gives the share of the decisions of a number of systems that one
person can judge in an hour, and position gives where a person can stand for one decision: in the loop with time to
judge it, on the loop with time to stop it, and otherwise out of the loop.

Sources, read for this lesson:
- Human Rights Watch and the International Human Rights Clinic of Harvard Law School, Losing Humanity: The Case
  against Killer Robots (19 November 2012), by Bonnie Docherty, read on hrw.org: under "Definitions and Technology",
  human-in-the-loop weapons are "Robots that can select targets and deliver force only with a human command";
  human-on-the-loop weapons are "Robots that can select targets and deliver force under the oversight of a human
  operator who can override the robots' actions"; human-out-of-the-loop weapons are "Robots that are capable of
  selecting targets and delivering force without any human input or interaction."; the term fully autonomous weapon
  covers out-of-the-loop weapons and those "that are effectively out-of-the-loop weapons because the supervision is so
  limited"; under "Automatic Weapons Defense Systems": "Human involvement, when it exists at all, is limited to
  accepting or overriding the computer's plan of action in a matter of seconds."; and, "Writing about the C-RAM,
  Singer notes", "the operator really only exercises veto power, and a decision to override a robot's decision must
  be made in only half a second, with few willing to challenge what they view as the better judgment of the
  machine." (footnote 38: P. W. Singer, "War of the Machines", Scientific American, July 2010, p. 63, which was not
  read itself); in the conclusion, under "To All States": "a human may not have enough time to override a computer's
  decision to fire on a target, or a single human operator may not be able to maintain adequate oversight of a swarm
  of dozens of unmanned aircraft. Some on-the-loop weapons could prove as dangerous to civilians as out-of-the-loop
  ones."
- US Department of Defense, Directive 3000.09, Autonomy in Weapon Systems (effective 25 January 2023, reissuing the
  version of 21 November 2012): "Autonomous and semi-autonomous weapon systems will be designed to allow commanders
  and operators to exercise appropriate levels of human judgment over the use of force." (1.2.a); and an exception
  for "Operator-supervised autonomous weapon systems used to select and engage materiel targets for local defense to
  intercept attempted time-critical or saturation attacks" (1.2.d(2)).
- F. Santoni de Sio and J. van den Hoven, "Meaningful human control over autonomous systems: a philosophical
  account", Frontiers in Robotics and AI 5 (2018), DOI 10.3389/frobt.2018.00015: "simple human presence or "being in
  the loop" is not a sufficient condition for being in control"; the tracing condition, that "the system should be
  designed in such a way as to grant the possibility to always trace back the outcome of its operations to at least
  one human".

The quick checks lean on the lessons hai-ironies-of-automation (a person out of the loop, who has lost track of the
task, needs time to take over) and rai-human-oversight (count how many of the system's mistakes the person catches,
not how often the person agrees). Meaningful human control, and weapons that choose their own targets, have a later
lesson of their own.

The agents, their decisions and the eight situations are made up, and so are the seconds a person needs to judge or
stop a decision. The rule in position is the course's: a real choice also weighs what a mistake costs. Learner text in
the pictures goes through html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hai-in-the-loop"
LANGS = ("en", "nl")
# ======== the course's own functions and the made-up data ================================================================

def judged(systems, events, seconds):
    """The share of the decisions that one person can judge in an hour, when `systems` systems each make `events`
    decisions an hour and a person needs `seconds` seconds to judge one."""
    needed = systems * events * seconds
    return min(1, 3600 / needed)


def position(deadline, judge, stop):
    """Where a person can stand for one decision: in the loop when the `deadline` leaves the `judge` seconds needed to
    judge it, on the loop when it leaves at least the `stop` seconds needed to notice it and stop it, and otherwise
    out of the loop."""
    if judge <= deadline:
        return "in"
    if stop <= deadline:
        return "on"
    return "out"


EVENTS, SECONDS = 30, 20      # each made-up agent makes 30 decisions an hour, and a person needs 20 seconds for one
AGENTS = list(range(1, 41))   # the numbers of agents along the bottom of the picture of Exercise 1
SHOWN = [3, 6, 12, 24]        # the numbers of agents whose seconds the top of that picture draws against the hour

# Eight made-up situations: the seconds until the decision must happen, the seconds a person needs to judge it, and
# the seconds a person needs to notice it and stop it.
SITUATIONS = [
    ("loan", 172800, 1800, 60),
    ("scan", 3600, 300, 30),
    ("database", 60, 120, 10),
    ("email", 30, 60, 5),
    ("payment", 20, 90, 5),
    ("video", 5, 30, 3),
    ("brake", 0.5, 3, 1.5),
    ("trade", 0.001, 10, 1),
]


def numbers() -> dict:
    """The numbers the text uses."""
    places = [position(d, j, s) for _, d, j, s in SITUATIONS]
    return {
        "per_agent": EVENTS * SECONDS,
        "all_judged": max(n for n in AGENTS if judged(n, EVENTS, SECONDS) == 1),
        "shown": [judged(n, EVENTS, SECONDS) for n in SHOWN],
        "forty": judged(AGENTS[-1], EVENTS, SECONDS),
        "places": dict(zip([k for k, *_ in SITUATIONS], places)),
        "counts": {p: places.count(p) for p in ("in", "on", "out")},
    }

# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:560px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "title": "where a person can stand",
        "caption": "after Human Rights Watch (2012)",
        "in": "in the loop: the person approves every decision",
        "on": "on the loop: the system acts, and the person watches and can stop it",
        "out": "out of the loop: the system acts alone",
        "system": "the system",
        "person": "the person",
        "action": "the action",
        "proposes": "proposes",
        "approves": "approves",
        "acts": "acts",
        "watches": "watches",
        "stops": "can stop it",
        "nobody": "nobody looks",
        "alt": "Three diagrams of where a person can stand, after Human Rights Watch (2012). In the loop: the system "
               "proposes, the person approves, and only then the action happens. On the loop: the system acts by "
               "itself, and the person watches and can stop it. Out of the loop: the system acts alone, and nobody "
               "looks.",
    },
    "nl": {
        "title": "waar een mens kan staan",
        "caption": "naar Human Rights Watch (2012)",
        "in": "in de loop: de mens keurt elke beslissing goed",
        "on": "on the loop: het systeem handelt, de mens kijkt mee en kan het stoppen",
        "out": "buiten de loop: het systeem handelt alleen",
        "system": "het systeem",
        "person": "de mens",
        "action": "de handeling",
        "proposes": "stelt voor",
        "approves": "keurt goed",
        "acts": "handelt",
        "watches": "kijkt mee",
        "stops": "kan stoppen",
        "nobody": "niemand kijkt",
        "alt": "Drie schema's van waar een mens kan staan, naar Human Rights Watch (2012). In de loop: het systeem "
               "stelt voor, de mens keurt goed, en pas dan volgt de handeling. On the loop: het systeem handelt zelf, en de "
               "mens kijkt mee en kan het stoppen. Buiten de loop: het systeem handelt alleen, en niemand kijkt.",
    },
}


def _num(v: float, lang: str) -> str:
    """A number as the text writes it: no .0, a decimal comma in Dutch, and a real minus sign."""
    text_ = f"{v:g}".replace("-", "−")
    return text_.replace(".", ",") if lang == "nl" else text_


def _circle(x: float, y: float, r: float, fill: str, stroke: str = "none", dash: str = "", width: float = 1.2) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _arrow(x1: float, y1: float, x2: float, y2: float, color: str, width: float = 1.2) -> list:
    """A line from (x1, y1) to (x2, y2) with its head at (x2, y2)."""
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    size = 4.0 + width
    bx, by = x2 - ux * size, y2 - uy * size
    px, py = -uy * size * 0.5, ux * size * 0.5
    return [_line(x1, y1, bx + ux * 0.5, by + uy * 0.5, color, width),
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{color};stroke:none"/>']


_BOX_W, _BOX_H = 72.0, 20.0
_SYS_X, _PER_X, _ACT_X = 14.0, 129.0, 244.0   # the left side of the boxes of the system, the person and the action


def _box(x: float, y: float, label: str, filled: bool = False) -> list:
    ink, page = "var(--ea-ink)", "var(--ea-page)"
    return [_rect(x, y, _BOX_W, _BOX_H, ink if filled else page, "none" if filled else ink, rx=3),
            _t(x + _BOX_W / 2, y + 13, label, 7, 700, page if filled else ink, "middle")]


def idea_picture(lang: str) -> str:
    """Three diagrams in ink, after Human Rights Watch (2012): in the loop, the person approves each proposal of the
    system before the action; on the loop, the system acts and the person watches and can stop it; out of the loop,
    the system acts alone."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 14, w["title"], 8.5, 700, ink), _t(8, 25, w["caption"], 6.5, 600, ink2)]
    # in the loop: system -> person -> action
    y = 56.0
    parts.append(_t(8, y - 14, w["in"], 7, 700, ink))
    parts += _box(_SYS_X, y, w["system"]) + _box(_PER_X, y, w["person"], True) + _box(_ACT_X, y, w["action"])
    parts += _arrow(_SYS_X + _BOX_W + 2, y + 10, _PER_X - 2, y + 10, ink, 1.1)
    parts += _arrow(_PER_X + _BOX_W + 2, y + 10, _ACT_X - 2, y + 10, ink, 1.1)
    parts += [_t((_SYS_X + _BOX_W + _PER_X) / 2, y - 1, w["proposes"], 6.3, 600, ink2, "middle"),
              _t((_PER_X + _BOX_W + _ACT_X) / 2, y - 1, w["approves"], 6.3, 600, ink2, "middle")]
    # on the loop: system -> action, and the person below watches and can stop it
    y = 118.0
    parts.append(_t(8, y - 14, w["on"], 7, 700, ink))
    parts += _box(_SYS_X, y, w["system"]) + _box(_ACT_X, y, w["action"]) + _box(_PER_X, y + 34, w["person"], True)
    parts += _arrow(_SYS_X + _BOX_W + 2, y + 10, _ACT_X - 2, y + 10, ink, 1.1)
    parts.append(_t((_SYS_X + _BOX_W + _ACT_X) / 2, y + 6, w["acts"], 6.3, 600, ink2, "middle"))
    parts += _arrow(_PER_X + 12, y + 32, _SYS_X + _BOX_W - 10, y + _BOX_H + 2, ink2, 1.0)
    parts += _arrow(_PER_X + _BOX_W - 12, y + 32, _ACT_X + 10, y + _BOX_H + 2, ink2, 1.0)
    parts += [_t(_PER_X - 4, y + 50, w["watches"], 6.3, 600, ink2, "end"),
              _t(_PER_X + _BOX_W + 4, y + 50, w["stops"], 6.3, 600, ink2)]
    # out of the loop: system -> action, and nobody
    y = 206.0
    parts.append(_t(8, y - 14, w["out"], 7, 700, ink))
    parts += _box(_SYS_X, y, w["system"]) + _box(_ACT_X, y, w["action"])
    parts += _arrow(_SYS_X + _BOX_W + 2, y + 10, _ACT_X - 2, y + 10, ink, 1.1)
    parts += [_t((_SYS_X + _BOX_W + _ACT_X) / 2, y + 6, w["acts"], 6.3, 600, ink2, "middle"),
              _t((_SYS_X + _BOX_W + _ACT_X) / 2, y + 32, w["nobody"], 6.5, 600, ink3, "middle")]
    return _svg(y + 40, w["alt"], parts)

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


# ======== the pictures of the learner's own judged and position ==========================================================

YOURS_TEXT = {
    "en": {
        "judged": {
            "title": "Your judged() for one person and many agents",
            "intro": "Made-up agents that each make 30 decisions an hour, with 20 seconds to judge each decision: 600 "
                     "seconds of judging an hour for each agent. On top, the seconds that 3, 6, 12 and 24 agents need, "
                     "against the 3,600 seconds of one hour, with what your `judged` gives on the right. Below, what "
                     "your `judged` gives for 1 to 40 agents.",
            "none": "As soon as your `judged` gives one number for each number of agents from 1 to 40, the agents "
                    "appear here.",
            "right": "Right: one person can judge every decision of up to 6 agents. At 12 agents, half of the "
                     "decisions get a look; at 24, a quarter; at 40, only 0.15. The other decisions go ahead without "
                     "anyone looking at them: is that person still in the loop?",
            "off": "Your line differs from the dashed line of the course. Does your `judged` divide the 3,600 seconds "
                   "of an hour by the seconds that all decisions need, and give at most 1?",
            "odd": "Your line leaves the range from 0 to 1, at the top or the bottom of the chart. A share runs from 0 "
                   "to 1: what should your `judged` give when one person has more than enough time?",
            "elsewhere": "For these agents, your `judged` gives the same as the course. The check tries other cases "
                         "too: what does the check say there?",
        },
        "position": {
            "title": "Your position() for 8 situations",
            "intro": "8 made-up situations, on a scale of time from a thousandth of a second to two days. For each "
                     "situation, the dot is the time until the decision takes effect, and the bar runs from the "
                     "seconds a person needs to stop it to the seconds a person needs to judge it. On the right, what "
                     "your `position` gives, with the answer of the course in a dashed box where it differs.",
            "none": "As soon as your `position` gives a text for each of the 8 situations, the situations appear "
                    "here.",
            "right": "Right: the loan and the scan leave time to judge, so a person can be in the loop. The database, "
                     "the email, the payment and the video leave only time to stop: on the loop. Emergency braking "
                     "and the trade leave no time for a person at all, so they need other safeguards, such as limits "
                     "set in advance. For which of them would you buy time, so that a person can be in the loop?",
            "off": "Your answers differ from the dashed boxes of the course. Does your `position` give \"on\" when "
                   "the deadline leaves at least the seconds to stop, the stop time itself included?",
            "elsewhere": "For these 8 situations, your `position` gives the same as the course. The check tries other "
                         "cases too: what does the check say there?",
        },
        "seconds": "seconds of judging an hour",
        "hour": "one hour",
        "agents": "{n} agents",
        "axis_agents": "agents for one person",
        "share": "share judged",
        "yours": {"judged": "your judged()", "position": "your position()"},
        "course": "course",
        "deadline": "time until it takes effect",
        "span": "time to stop … time to judge",
        "times": ["1 ms", "1 s", "1 min", "1 h", "1 day"],
        "situations": {
            "loan": "a loan decision",
            "scan": "a scan for a doctor",
            "database": "an agent changes a database",
            "email": "an agent sends an email",
            "payment": "a payment to block",
            "video": "a live video to moderate",
            "brake": "emergency braking",
            "trade": "a trade by an algorithm",
        },
        "counts": "in {in_} · on {on} · out {out}",
        "alt_judged": "your judged gives {six} for 6 agents, {twelve} for 12 and {forty} for 40",
        "alt_position": "your position gives: {answers}",
    },
    "nl": {
        "judged": {
            "title": "Je judged() voor één mens en veel agents",
            "intro": "Verzonnen agents die elk 30 beslissingen per uur nemen, met 20 seconden om elke beslissing te "
                     "beoordelen: 600 seconden beoordelen per uur voor elke agent. Bovenaan de seconden die 3, 6, 12 "
                     "en 24 agents nodig hebben, tegen de 3600 seconden van één uur, met rechts wat je `judged` geeft. "
                     "Daaronder wat je `judged` geeft voor 1 tot 40 agents.",
            "none": "Zodra je `judged` voor elk aantal agents van 1 tot 40 één getal geeft, verschijnen de agents hier.",
            "right": "Goed: één mens kan elke beslissing van hooguit 6 agents beoordelen. Bij 12 agents wordt de helft "
                     "van de beslissingen bekeken; bij 24 een kwart; bij 40 nog 0,15. De andere beslissingen gaan door "
                     "zonder dat iemand ernaar kijkt: staat deze mens dan nog in de loop?",
            "off": "Je lijn wijkt af van de gestippelde lijn van de course. Deelt je `judged` de 3600 seconden van een "
                   "uur door de seconden die alle beslissingen nodig hebben, en geeft je `judged` hooguit 1?",
            "odd": "Je lijn komt buiten het bereik van 0 tot 1, boven of onder in de grafiek. Een deel loopt van 0 tot "
                   "1: wat moet je `judged` geven als één mens meer dan genoeg tijd heeft?",
            "elsewhere": "Voor deze agents geeft je `judged` hetzelfde als de course. De check probeert ook andere "
                         "gevallen: wat zegt de check daar?",
        },
        "position": {
            "title": "Je position() voor 8 situaties",
            "intro": "8 verzonnen situaties, op een tijdschaal van een duizendste seconde tot twee dagen. Bij elke "
                     "situatie is de stip de tijd tot de beslissing gevolgen heeft, en loopt de balk van de seconden "
                     "die een mens nodig heeft om de beslissing te stoppen tot de seconden om de beslissing te "
                     "beoordelen. Rechts wat je `position` geeft, met het antwoord van de course in een gestippeld "
                     "vak als het afwijkt.",
            "none": "Zodra je `position` voor elk van de 8 situaties een tekst geeft, verschijnen de situaties hier.",
            "right": "Goed: de lening en de scan laten tijd om te beoordelen, en daar kan een mens in de loop staan. "
                     "De database, de e-mail, de betaling en de video laten alleen tijd om te stoppen: on the loop. "
                     "Bij de noodstop en de beursorder heeft een mens helemaal geen tijd; daar zijn andere "
                     "waarborgen nodig, zoals grenzen die vooraf vastliggen. Bij welke situatie zou jij tijd "
                     "inbouwen, zodat een mens in de loop kan staan?",
            "off": "Je antwoorden wijken af van de gestippelde vakken van de course. Geeft je `position` \"on\" als de "
                   "tijd tot de beslissing minstens de seconden om te stoppen laat, de stoptijd zelf meegeteld?",
            "elsewhere": "Voor deze 8 situaties geeft je `position` hetzelfde als de course. De check probeert ook "
                         "andere gevallen: wat zegt de check daar?",
        },
        "seconds": "seconden beoordelen per uur",
        "hour": "één uur",
        "agents": "{n} agents",
        "axis_agents": "agents voor één mens",
        "share": "deel beoordeeld",
        "yours": {"judged": "je judged()", "position": "je position()"},
        "course": "course",
        "deadline": "tijd tot de gevolgen",
        "span": "tijd om te stoppen … tijd om te beoordelen",
        "times": ["1 ms", "1 s", "1 min", "1 u", "1 dag"],
        "situations": {
            "loan": "een besluit over een lening",
            "scan": "een scan voor een arts",
            "database": "een agent wijzigt een database",
            "email": "een agent stuurt een e-mail",
            "payment": "een betaling blokkeren",
            "video": "een livevideo modereren",
            "brake": "een noodstop van een auto",
            "trade": "een beursorder van een algoritme",
        },
        "counts": "in {in_} · on {on} · out {out}",
        "alt_judged": "je judged geeft {six} voor 6 agents, {twelve} voor 12 en {forty} voor 40",
        "alt_position": "je position geeft: {answers}",
    },
}


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))


def _judged_values(fn):
    """fn(n, EVENTS, SECONDS) for each number of agents, stopping with an error when one is not a single finite
    number; the values as a list of floats."""
    def run_():
        found = []
        for n in AGENTS:
            v = fn(n, EVENTS, SECONDS)
            if not _number(v):
                raise ValueError("not one number")
            found.append(float(v))
        return found
    return run_


def _position_values(fn):
    """fn(deadline, judge, stop) for each situation, stopping with an error when one is not a text."""
    def run_():
        found = []
        for _, d, j, s in SITUATIONS:
            v = fn(d, j, s)
            if not isinstance(v, str):
                raise ValueError("not a text")
            found.append(v)
        return found
    return run_


def _differs(a: list, b: list) -> bool:
    return any(abs(x - y) > 1e-6 * max(1.0, abs(y)) for x, y in zip(a, b))


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    want = [course(*c) for c in cases]
    return type(found) is not list or not check.same_value(found, want)


def _clamp(v: float, low: float, high: float) -> float:
    return min(max(v, low), high)


def _path(points: list, color: str, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    d = " ".join(f"{'M' if k == 0 else 'L'}{x:.1f},{y:.1f}" for k, (x, y) in enumerate(points))
    return f'<path d="{d}" style="fill:none;stroke:{color};stroke-width:1.4{dashed}"/>'


def _short(v: float, lang: str) -> str:
    """A value in the picture: rounded to 2 decimals, and a huge one with an exponent."""
    if abs(v) >= 1e4:
        return _num(float(f"{v:.2g}"), lang)
    return _num(round(v, 2) + 0.0, lang)


_BAR_X0, _BAR_W = 62.0, 236.0             # the bars of seconds on top: where 0 is, and how wide the longest bar is
_AG_X0, _AG_X1, _AG_BASE, _AG_H = 40.0, 310.0, 196.0, 80.0   # the chart of shares below


def _ag_x(n: int) -> float:
    return _AG_X0 + (_AG_X1 - _AG_X0) * (n - AGENTS[0]) / (AGENTS[-1] - AGENTS[0])


def judged_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["judged"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_judged_values(fn))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [float(judged(n, EVENTS, SECONDS)) for n in AGENTS]
    off = _differs(got, want)
    odd = any(v < -1e-9 or v > 1 + 1e-9 for v in got)
    pred, loss, ink, ink2, ink3, page = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-page)")
    color = loss if off else pred
    unit = _BAR_W / (SHOWN[-1] * EVENTS * SECONDS)
    hour = _BAR_X0 + 3600 * unit
    parts = [_t(_BAR_X0, 12, words_["seconds"], 6.5, 700, ink2)]
    for k, n in enumerate(SHOWN):
        y = 20.0 + 15.0 * k
        needed = n * EVENTS * SECONDS
        inside = min(needed, 3600) * unit
        parts += [_t(_BAR_X0 - 5, y + 7.5, words_["agents"].format(n=n), 6.5, 600, ink2, "end"),
                  _rect(_BAR_X0, y, inside, 10, ink, "none", rx=1)]
        if needed > 3600:
            parts.append(_rect(hour, y, needed * unit - inside, 10, page, ink3, rx=1))
        parts.append(_t(322, y + 8, _short(got[AGENTS.index(n)], lang), 7, 700, color, "end"))
    bottom = 20.0 + 15.0 * len(SHOWN)
    parts += [_line(hour, 14, hour, bottom, ink2, 1.0), _t(hour + 3, bottom + 7, words_["hour"], 6.3, 700, ink2)]
    # below: the learner's share for each number of agents
    top = _AG_BASE - _AG_H
    parts += [_line(_AG_X0, _AG_BASE, _AG_X1, _AG_BASE, ink3, 0.6), _line(_AG_X0, top, _AG_X1, top, ink3, 0.4),
              _t(_AG_X0 - 3, top + 2.5, "1", 6.3, 600, ink2, "end"),
              _t(_AG_X0 - 3, _AG_BASE + 2.5, "0", 6.3, 600, ink2, "end"),
              _t(_AG_X0, top - 12, words_["share"], 6.5, 700, ink2)]
    for n in (1, 6, 12, 24, 40):
        parts += [_line(_ag_x(n), _AG_BASE, _ag_x(n), _AG_BASE + 3, ink3, 0.6),
                  _t(_ag_x(n), _AG_BASE + 11, str(n), 6.3, 600, ink2, "middle")]
    parts.append(_t((_AG_X0 + _AG_X1) / 2, _AG_BASE + 22, words_["axis_agents"], 6.5, 600, ink2, "middle"))
    if off:
        parts.append(_path([(_ag_x(n), _AG_BASE - _AG_H * v) for n, v in zip(AGENTS, want)], ink2, "2 1.5"))
    mine = [(_ag_x(n), _clamp(_AG_BASE - _AG_H * v, top - 3, _AG_BASE + 4)) for n, v in zip(AGENTS, got)]
    parts.append(_path(mine, color))
    parts += [_circle(x, y, 1.4, color) for x, y in mine]
    parts.append(_t(_AG_X1, min(y_ for _, y_ in mine[-6:]) - 6, words_["yours"]["judged"], 6.3, 700, color, "end"))
    if off:
        parts.append(_t(_ag_x(30), _AG_BASE - _AG_H * want[AGENTS.index(30)] + 12, words_["course"], 6.3, 600, ink2,
                        "middle"))
    alt = words_["alt_judged"].format(six=_short(got[AGENTS.index(6)], lang),
                                      twelve=_short(got[AGENTS.index(12)], lang), forty=_short(got[-1], lang))
    note = (_note(w["odd"], _LOSS_UI) if odd else _note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, judged) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(_AG_BASE + 30, alt, parts) + note, alt=w["title"])


_LOG_LOW, _LOG_HIGH = -3.0, math.log10(2 * 86400)   # the scale of time: a thousandth of a second to two days
_TIME_X0, _TIME_X1 = 124.0, 270.0
_ROW_Y0, _ROW_DY = 50.0, 15.0


def _time_x(seconds: float) -> float:
    return _TIME_X0 + (_TIME_X1 - _TIME_X0) * (math.log10(seconds) - _LOG_LOW) / (_LOG_HIGH - _LOG_LOW)


def position_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["position"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(_position_values(fn))
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [position(d, j, s) for _, d, j, s in SITUATIONS]
    off = got != want
    pred, loss, ink, ink2, ink3 = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                   "var(--ea-ink-3)")
    # the legend: a dot for the time until the decision takes effect, a bar from the time to stop to the time to judge
    parts = [_circle(_TIME_X0 + 3, 12, 2.6, ink), _t(_TIME_X0 + 9, 14.5, words_["deadline"], 6.3, 600, ink2),
             _rect(_TIME_X0, 21, 10, 4, ink3, "none", rx=1), _t(_TIME_X0 + 14, 25.5, words_["span"], 6.3, 600, ink2)]
    for k, ((key, d, j, s), mine, right) in enumerate(zip(SITUATIONS, got, want)):
        y = _ROW_Y0 + _ROW_DY * k
        parts += [_t(8, y + 2.5, words_["situations"][key], 6.5, 600, ink2),
                  _rect(_time_x(s), y - 2, _time_x(j) - _time_x(s), 4, ink3, "none", rx=1),
                  _circle(_time_x(d), y, 2.6, ink)]
        bad = mine != right
        shown = mine if len(mine) <= 3 else mine[:2] + "…"
        parts.append(_t(288, y + 2.5, shown, 7, 700, loss if bad else pred, "middle", _MONO))
        if bad:
            parts += [_rect(305, y - 6, 23, 12, "none", ink2, "2 1.5", rx=2),
                      _t(316.5, y + 2.5, right, 6.5, 600, ink2, "middle", _MONO)]
    axis = _ROW_Y0 + _ROW_DY * (len(SITUATIONS) - 1) + 12
    parts.append(_line(_TIME_X0, axis, _TIME_X1, axis, ink3, 0.6))
    for label, seconds in zip(words_["times"], (0.001, 1, 60, 3600, 86400)):
        parts += [_line(_time_x(seconds), axis, _time_x(seconds), axis + 3, ink3, 0.6),
                  _t(_time_x(seconds), axis + 11, label, 6.3, 600, ink2, "middle")]
    parts.append(_t(288, _ROW_Y0 - 12, words_["yours"]["position"], 6.3, 700, loss if off else pred, "middle"))
    counts = {p: got.count(p) for p in ("in", "on", "out")}
    parts.append(_t(288, axis + 22, words_["counts"].format(in_=counts["in"], on=counts["on"], out=counts["out"]),
                    6.3, 600, ink2, "middle"))
    alt = words_["alt_position"].format(answers=", ".join(
        f"{words_['situations'][key]} {mine}" for (key, *_), mine in zip(SITUATIONS, got)))
    note = (_note(w["off"], _LOSS_UI) if off else
            _note(w["elsewhere"], _LOSS_UI) if _elsewhere(seen, fn, position) else _note(w["right"]))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(axis + 30, alt, parts) + note, alt=w["title"])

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

# ======== the exercises ===================================================================================================

def _plain_number(x) -> str:
    """A number the way Python shows it: a whole number as such, else rounded to 4 decimals, and a huge one as
    `4.2e+18`."""
    if isinstance(x, int):
        return str(x)
    x = float(x)
    if not math.isfinite(x) or abs(x) >= 1e6:
        return f"{x:.3g}"
    return repr(round(x, 4) + 0.0)


def _shown(v) -> str:
    """A value in a check message: numbers as Python shows them, and anything else as Python writes it."""
    if _number(v) or isinstance(v, float):
        return _plain_number(v)
    return check._as_python(v)


# exercise 1: judged, the share of the decisions one person can judge
def _jd(fill: str) -> str:
    return "def judged(systems, events, seconds):\n    needed = systems * events * seconds\n" + f"    return {fill}\n"


_J_START = _jd("...")
_J = _jd("min(1, 3600 / needed)")
_J_INVERSE = _jd("min(1, needed / 3600)")
_J_MINUTES = _jd("min(1, 60 / needed)")
_J_ONE = _jd("min(1, 3600 / (events * seconds))")
_J_MAX = _jd("max(1, 3600 / needed)")
_J_UNCAPPED = _jd("3600 / needed")


# exercise 2: position, where a person can stand for one decision
def _ps(fill: str) -> str:
    return ('def position(deadline, judge, stop):\n    if judge <= deadline:\n        return "in"\n'
            f"    if {fill}:\n" + '        return "on"\n    return "out"\n')


_P_START = _ps("...")
_P = _ps("stop <= deadline")
_P_REVERSE = _ps("stop > deadline")
_P_ALWAYS = _ps("judge > deadline")
_P_BEFORE = _ps("stop < deadline")

# In every visible case of judged, the decisions need more than an hour, so that a share without a cap stays below 1;
# a hidden case needs less. In every visible case of position, the deadline differs from the time to stop; a hidden
# case has a deadline of exactly the time to stop.
_J_VISIBLE = [(4, 30, 60), (2, 45, 50), (6, 50, 30)]
_P_VISIBLE = [(60, 120, 10), (600, 120, 10), (0.5, 3, 1.5)]


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}

EXERCISES = {
    "judged": FunctionBox(
        name="judged",
        function="judged",
        start=_J_START,
        solution=_J,
        visible=_J_VISIBLE,
        hidden=[(1, 30, 20), (3, 20, 60), (8, 30, 20), (40, 30, 20), (1, 10, 6)],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=judged_picture,
        mistakes=[
            Mistake("inverse", wrong=_J_INVERSE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides the seconds that "
                       "all decisions need by the seconds of an hour. Which of the two fits into the other?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt de seconden die alle "
                       "beslissingen nodig hebben door de seconden van een uur. Welke van de twee past in de "
                       "andere?"),
            Mistake("minutes", wrong=_J_MINUTES,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts an hour as 60. "
                       "`needed` is in seconds: how many seconds does an hour have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie rekent een uur als 60. "
                       "`needed` is in seconden: hoeveel seconden heeft een uur?"),
            Mistake("one-system", wrong=_J_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function counts the decisions of "
                       "one system only. How many systems does the person watch?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt alleen de beslissingen "
                       "van één systeem. Hoeveel systemen houdt de mens in de gaten?"),
            Mistake("at-least", wrong=_J_MAX,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives at least 1, and so "
                       "never less than every decision. Which of `min` and `max` keeps a share at most 1?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft minstens 1, en dus nooit "
                       "minder dan elke beslissing. Welke van `min` en `max` houdt een deel op hooguit 1?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the share of the decisions that one person can judge in an hour.",
                      "nl": "Vervang de `...` door het deel van de beslissingen dat één mens in een uur kan "
                            "beoordelen."},
            "arguments": _args_text("systems, events, seconds",
                                    {"en": "the number of systems, the decisions each makes in an hour and the "
                                           "seconds to judge one decision",
                                     "nl": "het aantal systemen, de beslissingen die elk systeem per uur neemt en de "
                                           "seconden om één beslissing te beoordelen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give the share "
                            "of `needed` that fits into the 3,600 seconds of an hour, and never more than 1?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie het deel van "
                            "`needed` dat in de 3600 seconden van een uur past, en nooit meer dan 1?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the decisions need less than an hour, so the person has time to "
                             "spare. Can a share be more than 1?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier hebben de beslissingen minder dan een uur nodig, en houdt "
                             "de mens tijd over. Kan een deel meer zijn dan 1?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: up to how many agents can one person judge "
                              "every decision?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: tot hoeveel agents kan één mens elke "
                              "beslissing beoordelen?"},
        },
    ),
    "position": FunctionBox(
        name="position",
        function="position",
        start=_P_START,
        solution=_P,
        visible=_P_VISIBLE,
        hidden=[(5, 30, 5), (30, 30, 5), (2, 10, 3)] + [(d, j, s) for _, d, j, s in SITUATIONS],
        python_values=True,
        show=_shown,
        first=[_DOTS],
        picture=position_picture,
        mistakes=[
            Mistake("reverse", wrong=_P_REVERSE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function puts a person on the loop "
                       "when there is not even time to stop the decision. When can a person who watches still stop "
                       "it in time?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zet een mens on the loop als er "
                       "zelfs geen tijd is om de beslissing te stoppen. Wanneer kan een mens die meekijkt de "
                       "beslissing nog op tijd stoppen?"),
            Mistake("always", wrong=_P_ALWAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives \"on\" for every "
                       "decision without time to judge it. Is there always time to stop it?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft \"on\" voor elke "
                       "beslissing zonder tijd om de beslissing te beoordelen. Is er altijd tijd om te stoppen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a deadline that leaves time to stop the decision.",
                      "nl": "Vervang de `...` door de test of de tijd tot de beslissing genoeg is om de beslissing "
                            "te stoppen."},
            "arguments": _args_text("deadline, judge, stop",
                                    {"en": "the seconds until the decision takes effect, the seconds to judge it and "
                                           "the seconds to stop it",
                                     "nl": "de seconden tot de beslissing gevolgen heeft, de seconden om de "
                                           "beslissing te beoordelen en de seconden om de beslissing te stoppen"}),
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your test in the second `if` "
                            "compare `stop` with `deadline`, so that a person who can stop the decision in time is "
                            "on the loop?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vergelijkt de test in de tweede `if` "
                            "`stop` met `deadline`, zodat een mens die de beslissing op tijd kan stoppen on the loop "
                            "staat?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should "
                             "give `{want}`: here, the time to stop is exactly the time until the decision takes "
                             "effect. Is a person who stops it at that moment in time?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en "
                             "het moet `{want}` zijn: hier is de tijd om te stoppen precies de tijd tot de beslissing "
                             "gevolgen heeft. Is een mens die op dat moment stopt op tijd?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which situations leave no time for a person "
                              "at all?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke situaties laten helemaal geen tijd "
                              "voor een mens?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["judged", "position", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("judged", _J_START, "empty", None),
    ("judged", "", "empty", None),
    ("judged", _J, "correct", None),
    ("judged", _jd("min(3600 / needed, 1)"), "correct", None),
    ("judged", _jd("min(1.0, 3600 / needed)"), "correct", None),
    ("judged", _jd("3600 / needed if needed > 3600 else 1"), "correct", None),
    ("judged", _jd("min(1, 3600 / (systems * events * seconds))"), "correct", None),
    ("judged", _jd("min(1, 60 * 60 / needed)"), "correct", None),
    ("judged", _J_INVERSE, "wrong", "inverse"),
    ("judged", _jd("min(needed / 3600, 1)"), "wrong", "inverse"),
    ("judged", _J_MINUTES, "wrong", "minutes"),
    ("judged", _jd("min(60 / needed, 1)"), "wrong", "minutes"),
    ("judged", _J_ONE, "wrong", "one-system"),
    ("judged", _jd("min(1, 3600 / events / seconds)"), "wrong", "one-system"),
    ("judged", _J_MAX, "wrong", "at-least"),
    ("judged", _jd("max(3600 / needed, 1)"), "wrong", "at-least"),
    ("judged", _J_UNCAPPED, "almost", None),
    ("judged", _jd("60 * 60 / needed"), "almost", None),
    ("judged", _jd("needed / 3600"), "wrong", None),
    ("judged", _jd("min(1, 3600 / needed))"), "error", None),
    ("judged", _J.replace("def judged(systems, events, seconds):", "def judged(systems, events):"), "error",
     "arguments"),
    ("judged", _J.replace("    return ", "    if needed == -1:\n        return "), "wrong", "unreached"),
    ("judged", _J.replace("    return", "    answer ="), "wrong", "no-return"),
    ("judged", _J.replace("    return ", "    print(needed)\n    answer = "), "wrong", "prints"),
    ("judged", _J.replace("    needed = systems * events * seconds\n",
                          "    needed = systems * events * seconds\n    more = ...\n"), "wrong", "dots-left"),
    ("judged", "x = 1\n", "wrong", "no-function"),
    ("position", _P_START, "empty", None),
    ("position", "", "empty", None),
    ("position", _P, "correct", None),
    ("position", _ps("deadline >= stop"), "correct", None),
    ("position", _ps("not stop > deadline"), "correct", None),
    ("position", _ps("deadline - stop >= 0"), "correct", None),
    ("position", _ps("stop <= deadline < judge"), "correct", None),
    ("position", _P_REVERSE, "wrong", "reverse"),
    ("position", _ps("deadline < stop"), "wrong", "reverse"),
    ("position", _P_ALWAYS, "wrong", "always"),
    ("position", _ps("True"), "wrong", "always"),
    ("position", _ps("stop <= judge"), "wrong", "always"),
    ("position", _P_BEFORE, "almost", None),
    ("position", _ps("deadline > stop"), "almost", None),
    ("position", _ps("deadline <= stop"), "wrong", None),
    ("position", _ps("stop + judge <= deadline"), "wrong", None),
    ("position", _ps("stop <= deadline)"), "error", None),
    ("position", _P.replace("def position(deadline, judge, stop):", "def position(deadline, judge):"), "error",
     "arguments"),
    ("position", _P.replace('    return "out"\n', '    answer = "out"\n'), "wrong", "unreached"),
    ("position", _P.replace('return "', 'answer = "'), "wrong", "no-return"),
    ("position", _P.replace('return "', 'print(stop)\n        answer = "').replace(
        '    print(stop)\n        answer = "out"', '    print(stop)\n    answer = "out"'), "wrong", "prints"),
    ("position", _P.replace('    if judge <= deadline:\n', '    more = ...\n    if judge <= deadline:\n'), "wrong",
     "dots-left"),
    ("position", "x = 1\n", "wrong", "no-function"),
]
