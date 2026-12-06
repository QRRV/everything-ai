# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-kinds-of-robots: robots by body plan (a robot arm, a mobile robot on wheels, a legged
robot, an aerial robot, a soft robot), sorted by the learner, then told apart in code from a dict per robot, and
milestones put in order of year. The figure of the five body plans, the pictures of what the learner's functions do
and the robots the course hands to the learner. Nothing here is random."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the robots and the course's functions -----------------------------------------------------------------------------


def _robot(material: str = "hard", base: str = "moving", rotors: int = 0, legs: int = 0, wheels: int = 0) -> dict:
    return {"material": material, "base": base, "rotors": rotors, "legs": legs, "wheels": wheels}


WELDER = _robot(base="fixed")                         # a welding robot, bolted to the floor of a car factory
VACUUM = _robot(wheels=2)                             # a robot vacuum on two wheels
DRONE = _robot(rotors=4)                              # a drone with four rotors over a field
DOG = _robot(legs=4)                                  # a robot dog that walks through a plant
GRIPPER = _robot(material="soft", base="fixed")       # silicone fingers that pick strawberries
ROVER = _robot(wheels=6)                              # a rover on six wheels
CRAWLER = _robot(material="soft")                     # a rubber tube that crawls through a pipe
WALKER = _robot(legs=2)                               # a robot on two legs
TRACKED = _robot()                                    # a robot on rubber tracks: no wheels, legs or rotors
WHEEL_LEGS = _robot(legs=4, wheels=4)                 # four legs with a wheel at the end of each
ROBOTS = {"WELDER": WELDER, "VACUUM": VACUUM, "DRONE": DRONE, "DOG": DOG, "GRIPPER": GRIPPER, "ROVER": ROVER,
          "CRAWLER": CRAWLER, "WALKER": WALKER, "TRACKED": TRACKED, "WHEEL_LEGS": WHEEL_LEGS}
PLANS = ("arm", "wheels", "legged", "aerial", "soft")

MILESTONES = [(2000, "ASIMO"), (1961, "Unimate"), (1966, "Shakey")]
TIMELINE = [(2005, "Stanley"), (1966, "Shakey"), (2000, "ASIMO"), (1961, "Unimate"), (1978, "SCARA")]


def body_plan(robot):
    """The body plan of a robot: soft material first, then a base that stays in one place, rotors, legs, and wheels or
    tracks for the rest."""
    if robot["material"] == "soft":
        return "soft"
    if robot["base"] == "fixed":
        return "arm"
    if robot["rotors"] > 0:
        return "aerial"
    if robot["legs"] > 0:
        return "legged"
    return "wheels"


def in_order(milestones):
    """The names of the milestones, from the earliest year to the latest."""
    names = []
    for year, name in sorted(milestones):
        names.append(name)
    return names


def example_lines(lang: str = "en") -> list:
    """What the worked example prints."""
    w = {"en": ("welding robot", "stays in one place: a robot arm", "robot vacuum", "moves itself around on", "wheels"),
         "nl": ("lasrobot", "blijft op één plek: een robotarm", "robotstofzuiger", "verplaatst zichzelf op", "wielen")}[lang]
    return [f"{w[0]} {w[1]}", f"{w[2]} {w[3]} 2 {w[4]}", "[(1961, 'Unimate'), (1966, 'Shakey'), (2000, 'ASIMO')]"]


# --- words and drawing -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


# --- the figure of the five body plans ---------------------------------------------------------------------------------

PLANS_TEXT = {
    "en": {"names": {"arm": "robot arm", "wheels": "on wheels", "legged": "legged robot", "aerial": "aerial robot",
                     "soft": "soft robot"},
           "how": {"arm": "stays in one place", "wheels": "drives", "legged": "walks", "aerial": "flies",
                   "soft": "bends"},
           "alt": "Five robots drawn as outlines. A robot arm on a base on the floor, with two links and a gripper. A "
                  "mobile robot: a box on two wheels. A legged robot: a body on four legs. An aerial robot: a body with "
                  "two rotors on arms, seen from the side. A soft robot: two curved soft fingers around a round fruit."},
    "nl": {"names": {"arm": "robotarm", "wheels": "op wielen", "legged": "legged robot", "aerial": "vliegende robot",
                     "soft": "soft robot"},
           "how": {"arm": "blijft op één plek", "wheels": "rijdt", "legged": "loopt", "aerial": "vliegt",
                   "soft": "buigt"},
           "alt": "Vijf robots als omtrek getekend. Een robotarm op een voet op de vloer, met twee schakels en een "
                  "grijper. Een mobiele robot: een kast op twee wielen. Een legged robot: een romp op vier poten. Een "
                  "vliegende robot: een romp met twee rotors aan armen, van opzij gezien. Een soft robot: twee gebogen "
                  "zachte vingers om een ronde vrucht."},
}

_INK = 'stroke="var(--ea-ink)" fill="none" stroke-linecap="round" stroke-linejoin="round"'
_FLOOR = '<line x1="8" y1="77" x2="92" y2="77" stroke="var(--ea-ink-3)" stroke-width="1.4"/>'


def _arm() -> str:
    return (_FLOOR + f'<rect x="30" y="64" width="20" height="13" rx="2" {_INK} stroke-width="2.2"/>'
            f'<path d="M40 62 L52 30 L78 38" {_INK} stroke-width="5"/>'
            f'<circle cx="40" cy="62" r="4" fill="var(--ea-page)" stroke="var(--ea-ink)" stroke-width="2.2"/>'
            f'<circle cx="52" cy="30" r="3.6" fill="var(--ea-page)" stroke="var(--ea-ink)" stroke-width="2.2"/>'
            f'<path d="M78 38 L87 32 M78 38 L87 45" {_INK} stroke-width="2.6"/>')


def _wheels() -> str:
    return (_FLOOR + f'<rect x="20" y="38" width="60" height="24" rx="6" {_INK} stroke-width="2.4"/>'
            f'<rect x="44" y="30" width="12" height="8" rx="2" {_INK} stroke-width="2"/>'
            f'<circle cx="33" cy="67" r="9" fill="var(--ea-page)" stroke="var(--ea-ink)" stroke-width="2.4"/>'
            f'<circle cx="67" cy="67" r="9" fill="var(--ea-page)" stroke="var(--ea-ink)" stroke-width="2.4"/>')


def _legged() -> str:
    legs = "".join(f'<path d="M{x} 44 L{x + dx} 60 L{x} 76" {_INK} stroke-width="3"/>'
                   for x, dx in ((26, -6), (38, 6), (62, -6), (74, 6)))
    return (_FLOOR + legs + f'<rect x="20" y="30" width="60" height="15" rx="5" fill="var(--ea-page)" '
            f'stroke="var(--ea-ink)" stroke-width="2.4"/><rect x="80" y="33" width="8" height="9" rx="2" {_INK} '
            f'stroke-width="2"/>')


def _aerial() -> str:
    return (f'<line x1="16" y1="42" x2="84" y2="42" stroke="var(--ea-ink)" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M22 42 L22 34 M78 42 L78 34" {_INK} stroke-width="2.4"/>'
            f'<ellipse cx="22" cy="33" rx="15" ry="3" {_INK} stroke-width="2.2"/>'
            f'<ellipse cx="78" cy="33" rx="15" ry="3" {_INK} stroke-width="2.2"/>'
            f'<rect x="39" y="38" width="22" height="13" rx="4" fill="var(--ea-page)" stroke="var(--ea-ink)" '
            f'stroke-width="2.4"/><path d="M43 51 L38 60 M57 51 L62 60" {_INK} stroke-width="2.2"/>'
            f'<circle cx="50" cy="56" r="3" {_INK} stroke-width="2"/>')


def _soft() -> str:
    return (f'<line x1="50" y1="2" x2="50" y2="12" stroke="var(--ea-ink)" stroke-width="3" stroke-linecap="round"/>'
            f'<rect x="38" y="12" width="24" height="10" rx="3" {_INK} stroke-width="2.4"/>'
            f'<circle cx="50" cy="55" r="10" stroke="var(--ea-ink-3)" stroke-width="2" fill="none"/>'
            f'<path d="M43 22 C28 36 28 56 41 68 M57 22 C72 36 72 56 59 68" {_INK} stroke-width="7"/>')


_DRAW = {"arm": _arm, "wheels": _wheels, "legged": _legged, "aerial": _aerial, "soft": _soft}
_CELLS = {"arm": (5, 0), "wheels": (115, 0), "legged": (225, 0), "aerial": (60, 128), "soft": (170, 128)}


def plans_html(lang: str) -> str:
    """The five body plans as outlines, each with its name and how it moves."""
    lang = _lang(lang)
    w = PLANS_TEXT[lang]
    parts = []
    for plan in PLANS:
        x, y = _CELLS[plan]
        parts.append(f'<g transform="translate({x} {y})">{_DRAW[plan]()}'
                     f'<text x="50" y="96" text-anchor="middle" style="font-size:13px;font-weight:600;'
                     f'fill:var(--ea-ink)">{html.escape(w["names"][plan])}</text>'
                     f'<text x="50" y="112" text-anchor="middle" style="font-size:12px;fill:var(--ea-ink-3)">'
                     f'{html.escape(w["how"][plan])}</text></g>')
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(w["alt"])}" style="margin:0.25rem 0 0.75rem;'
            f'max-width:min(100%,330px)"><svg viewBox="0 0 330 244" aria-hidden="true" style="width:100%;height:auto;'
            f'font-family:var(--ea-font-ui)">{"".join(parts)}</svg></figure>')


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds: float = PICTURE_SECONDS):
    """make() within a time limit, with what it prints thrown away; _SLOW when the time runs out, _STOPPED when it
    stops with an error."""
    from everything_ai.check import Timeout, with_time_limit
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return with_time_limit(make, max(seconds, 0.05))
    except Timeout:
        return _SLOW
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


# --- the pictures under the checks -------------------------------------------------------------------------------------

ROBOT_NAMES = {
    "en": {"WELDER": "welding robot", "VACUUM": "robot vacuum", "DRONE": "crop drone", "DOG": "robot dog",
           "GRIPPER": "strawberry gripper", "ROVER": "rover", "CRAWLER": "soft crawler", "WALKER": "two-legged robot",
           "TRACKED": "robot on tracks", "WHEEL_LEGS": "legs with wheels"},
    "nl": {"WELDER": "lasrobot", "VACUUM": "robotstofzuiger", "DRONE": "drone boven een akker", "DOG": "robothond",
           "GRIPPER": "aardbeiengrijper", "ROVER": "rover", "CRAWLER": "zachte kruiper", "WALKER": "robot op twee benen",
           "TRACKED": "robot op rupsbanden", "WHEEL_LEGS": "poten met wielen"},
}

PICTURE_TEXT = {
    "en": {
        "body-plan": {
            "title": "Your body plans, for ten robots",
            "head": "Your `body_plan` on ten robots of the course. Blue: what yours gives.",
            "robot": "robot", "yours": "yours", "should": "should be {want}", "stopped": "stops with an error",
            "same": "All ten right: soft first, then a base that stays put, rotors, legs, and wheels or tracks for the rest.",
            "other": "{n} of the ten right. Look at the robots marked “should be”.",
            "none": "Your `body_plan` stops with an error or takes too long on every robot: there is nothing to show yet."},
        "in-order": {
            "title": "Your timeline",
            "head": "Your `in_order(TIMELINE)`, five milestones. Blue: the place each one gets in your list.",
            "x": "year",
            "same": "Your list goes from 1961 to 2005: {names}.",
            "other": "Your list is {names}. It puts {a} ({ya}) before {b} ({yb}), and {ya} is later than {yb}.",
            "short": "Your list is {names}: it has {n} of the five names, and it should have all five.",
            "none": "Your `in_order` stops with an error, takes too long or gives something other than a list of names: there is nothing to draw yet."},
    },
    "nl": {
        "body-plan": {
            "title": "Je lichaamsbouw, voor tien robots",
            "head": "Je `body_plan` op tien robots van de course. Blauw: wat de jouwe geeft.",
            "robot": "robot", "yours": "jouwe", "should": "hoort {want}", "stopped": "stopt met een fout",
            "same": "Alle tien goed: eerst zacht, dan een voet op één plek, rotors, poten, en wielen of rupsbanden voor de rest.",
            "other": "{n} van de tien goed. Kijk naar de robots met “hoort”.",
            "none": "Je `body_plan` stopt bij elke robot met een fout of duurt te lang: er valt nog niets te tonen."},
        "in-order": {
            "title": "Je tijdlijn",
            "head": "Je `in_order(TIMELINE)`, vijf mijlpalen. Blauw: de plek van elke mijlpaal in je lijst.",
            "x": "jaar",
            "same": "Je lijst loopt van 1961 tot 2005: {names}.",
            "other": "Je lijst is {names}. {a} ({ya}) staat in je lijst eerder dan {b} ({yb}), en {ya} is later dan {yb}.",
            "short": "Je lijst is {names}: er staan {n} van de vijf namen in, en het moeten er vijf zijn.",
            "none": "Je `in_order` stopt met een fout, duurt te lang of geeft iets anders dan een lijst namen: er valt nog niets te tekenen."},
    },
}


def body_plan_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["body-plan"]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    got = {}
    for key, robot in ROBOTS.items():
        out = _call(lambda r=dict(robot): fn(r), PICTURE_SECONDS / len(ROBOTS))
        got[key] = out if isinstance(out, str) or out is None else (_STOPPED if out in (_STOPPED, _SLOW) else out)
    if all(v is _STOPPED for v in got.values()):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    cell = "padding:0.15rem 0.4rem;border-bottom:1px solid var(--ea-line);text-align:left"
    rows = [f'<tr><th style="{cell};color:var(--ea-ink-3);font-weight:500">{html.escape(w["robot"])}</th>'
            f'<th style="{cell};color:var(--ea-ink-3);font-weight:500">{html.escape(w["yours"])}</th>'
            f'<th style="{cell}"></th></tr>']
    right = 0
    for key, robot in ROBOTS.items():
        want, mine = body_plan(robot), got[key]
        if mine is _STOPPED:
            shown = f'<span style="color:var(--ea-ink-3)">{html.escape(w["stopped"])}</span>'
        else:
            text_ = repr(mine)
            shown = f'<code style="color:var(--ea-pred)">{html.escape(text_[:24])}</code>'
        ok = mine == want
        right += ok
        extra = "" if ok else html.escape(w["should"].format(want=repr(want)))
        rows.append(f'<tr><td style="{cell};color:var(--ea-ink)">{html.escape(ROBOT_NAMES[lang][key])}</td>'
                    f'<td style="{cell}">{shown}</td><td style="{cell};color:var(--ea-ink-3)">{extra}</td></tr>')
    table = (f'<table style="border-collapse:collapse;font-family:var(--ea-font-ui);font-size:0.82rem;margin-top:0.3rem;'
             f'max-width:330px;width:100%">{"".join(rows)}</table>')
    say = w["same"] if right == len(ROBOTS) else w["other"].format(n=right)
    return yours.figure(w["title"], head + table + _note(say), alt=w["title"])


def _names(v):
    """v as a list of strings, or None."""
    if not isinstance(v, (list, tuple)) or not all(isinstance(x, str) for x in v):
        return None
    return list(v)


# where the five milestones of TIMELINE stand, in order of year: close years stand at other heights, and the names of
# the last two go to the left of their stems, so no stem runs through a name and nothing leaves the picture
_LEVELS = (3.1, 2.1, 1.1, 2.1, 3.1)
_SIDES = (1, 1, 1, -1, -1)


def in_order_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["in-order"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: _names(fn([tuple(m) for m in TIMELINE])))
    if not isinstance(got, list):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    years = {name: year for year, name in TIMELINE}
    p = chart.Panel((1950, 2015), (0, 3.8), xticks=[1960, 1970, 1980, 1990, 2000, 2010], yticks=[], xlabel=w["x"])
    for (year, name), level, side in zip(sorted(TIMELINE), _LEVELS, _SIDES):
        # a flag per milestone: the name on one side of the top of its stem, the place in your list on the other
        p.line([year, year], [0, level], "ink-3", 1.2)
        p.points([year], [0], "ink", r=3.5)
        p.text(year + 1.3 * side, level, name, "ink", anchor="start" if side > 0 else "end")
        if name in got:
            p.text(year - 1.3 * side, level, str(got.index(name) + 1), "pred", anchor="end" if side > 0 else "start")
    shown = ", ".join(got[:8]) + (", …" if len(got) > 8 else "")
    known = [n for n in got if n in years]
    if got == in_order(TIMELINE):
        say = w["same"].format(names=shown)
    elif len(set(known)) < len(TIMELINE) or len(got) != len(TIMELINE):
        say = w["short"].format(names=shown, n=len(set(known)))
    else:
        a, b = next((a, b) for a, b in zip(known, known[1:]) if years[a] > years[b])
        say = w["other"].format(names=shown, a=a, b=b, ya=years[a], yb=years[b])
    body = head + chart.figure([p], alt=w["title"], width=330, height=180) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "stairs" is the choice question at the end.
REQUIRED = ["plans", "body-plan", "in-order", "stairs"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        import copy
        return copy.deepcopy(self.value)


def _show(v) -> str:
    """A value the way code writes it, cut short when it is long."""
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: sort ten robots by body plan
_ARM = {"en": "Does its base stay in one place, while the rest of it moves?",
        "nl": "Blijft de voet op één plek staan, terwijl de rest beweegt?"}
_WHEELS = {"en": "What does it roll on: wheels, or tracks?", "nl": "Waarop rolt deze robot: wielen of rupsbanden?"}
_LEGGED = {"en": "Does it step, lifting its feet from the ground one after another?",
           "nl": "Zet deze robot stappen, met de voeten om de beurt van de grond?"}
_AERIAL = {"en": "Does it ever touch the ground while it works?", "nl": "Raakt deze robot de grond tijdens het werk?"}
_SOFT = {"en": "What is it made of: hard parts with joints, or a material that bends all over?",
         "nl": "Waarvan is deze robot gemaakt: harde delen met gewrichten, of een materiaal dat overal buigt?"}

PLANS_SORT = Sort(
    name="plans",
    groups={
        "arm": {"en": "Robot arm", "nl": "Robotarm"},
        "wheels": {"en": "Mobile robot on wheels or tracks", "nl": "Mobiele robot op wielen of rupsbanden"},
        "legged": {"en": "Legged robot", "nl": "Legged robot"},
        "aerial": {"en": "Aerial robot", "nl": "Vliegende robot"},
        "soft": {"en": "Soft robot", "nl": "Soft robot"},
    },
    items={
        "welder": {"en": "**Welding robot.** Bolted to the floor of a car factory, it swings a welding torch from one car body to the next.",
                   "nl": "**Lasrobot.** Staat vastgeschroefd op de vloer van een autofabriek en zwaait een lastoorts van de ene carrosserie naar de volgende."},
        "vacuum": {"en": "**Robot vacuum.** Drives over the floor of a living room on two wheels and turns when it bumps into a wall.",
                   "nl": "**Robotstofzuiger.** Rijdt op twee wielen over de vloer van een woonkamer en draait bij een botsing met een muur."},
        "warehouse": {"en": "**Warehouse robot.** Drives under a shelf, lifts it and brings it to a packing station.",
                      "nl": "**Magazijnrobot.** Rijdt onder een stellingkast, tilt de kast op en brengt de kast naar een inpakplek."},
        "dog": {"en": "**Robot dog.** Walks on four legs up the stairs of a power plant to read the gauges.",
                "nl": "**Robothond.** Loopt op vier poten de trappen van een centrale op om de meters af te lezen."},
        "drone": {"en": "**Crop drone.** Flies over a field on four rotors and photographs the plants.",
                  "nl": "**Drone boven een akker.** Vliegt op vier rotors over een akker en fotografeert de planten."},
        "gripper": {"en": "**Strawberry gripper.** Silicone fingers, filled with air, close gently around a ripe strawberry.",
                    "nl": "**Aardbeiengrijper.** Vingers van siliconen, gevuld met lucht, sluiten zacht om een rijpe aardbei."},
        "rover": {"en": "**Mars rover.** Drives over rocks and sand on six wheels.",
                  "nl": "**Marsrover.** Rijdt op zes wielen over rotsen en zand."},
        "surgical": {"en": "**Surgical robot.** Several thin arms stand beside the operating table and hold the instruments that a surgeon steers.",
                     "nl": "**Operatierobot.** Een paar dunne armen staan naast de operatietafel en houden de instrumenten vast, met een chirurg aan de knoppen."},
        "crawler": {"en": "**Soft crawler.** A rubber tube crawls through a pipe by filling its parts with air, one after another.",
                    "nl": "**Zachte kruiper.** Een buis van rubber kruipt door een pijp door de delen om de beurt met lucht te vullen."},
        "walker": {"en": "**Two-legged robot.** Walks on two legs and climbs stairs, keeping its balance at every step.",
                   "nl": "**Robot op twee benen.** Loopt op twee benen en neemt trappen, en houdt bij elke stap het evenwicht."},
    },
    solution={"welder": "arm", "vacuum": "wheels", "warehouse": "wheels", "dog": "legged", "drone": "aerial",
              "gripper": "soft", "rover": "wheels", "surgical": "arm", "crawler": "soft", "walker": "legged"},
    nudge={"welder": _ARM, "surgical": _ARM, "vacuum": _WHEELS, "warehouse": _WHEELS, "rover": _WHEELS,
           "dog": _LEGGED, "walker": _LEGGED, "drone": _AERIAL, "gripper": _SOFT, "crawler": _SOFT},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the ten robots again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de tien robots opnieuw uit."},
        "empty": {"en": "Put each of the ten robots in one of the five groups.",
                  "nl": "Zet elk van de tien robots in een van de vijf groepen."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. The welding robot and the surgical robot stay in one place: arms. The vacuum, the warehouse robot and the rover drive; the dog and the two-legged robot walk; the drone flies. The strawberry gripper and the crawler are soft: one sits still and grips, the other moves, and both bend all over.",
                    "nl": "Alle {n} kloppen. De lasrobot en de operatierobot blijven op één plek: armen. De stofzuiger, de magazijnrobot en de rover rijden; de robothond en de robot op twee benen lopen; de drone vliegt. De aardbeiengrijper en de kruiper zijn zacht: de een staat stil en grijpt, de ander beweegt, en allebei buigen overal."},
    },
)

# exercise 2: body_plan, on the welding robot first, then on robots of every kind
B_CASES = [(_Val("WELDER", WELDER),), (_Val("VACUUM", VACUUM),), (_Val("DRONE", DRONE),), (_Val("DOG", DOG),),
           (_Val("GRIPPER", GRIPPER),), (_Val("CRAWLER", CRAWLER),), (_Val("TRACKED", TRACKED),),
           (_Val("WHEEL_LEGS", WHEEL_LEGS),)]
_B_START = ("def body_plan(robot):\n"
            "    # \"soft\", \"arm\", \"aerial\", \"legged\" or \"wheels\", asked in this order\n"
            "    if robot[\"material\"] == \"soft\":\n"
            "        return \"soft\"\n"
            "    if robot[\"base\"] == ...:\n"
            "        return \"arm\"\n"
            "    if robot[\"rotors\"] > 0:\n"
            "        return ...\n"
            "    if ...:\n"
            "        return \"legged\"\n"
            "    return \"wheels\"\n")


def _b(base: str = '"fixed"', rotors: str = '"aerial"', legs: str = 'robot["legs"] > 0') -> str:
    return (_B_START.replace('robot["base"] == ...', f'robot["base"] == {base}')
            .replace("        return ...\n", f"        return {rotors}\n").replace("    if ...:", f"    if {legs}:"))


_B = _b()
_B_MOVING = _b(base='"moving"')
_B_LEGS_ZERO = _b(legs='robot["legs"] >= 0')
_B_WHEELS = _b(legs='robot["wheels"] > 0')
_B_FLYING = _b(rotors='"flying"')

# exercise 3: in_order, on the three milestones first, then on other lists
I_CASES = [(_Val("MILESTONES", MILESTONES),)] + [
    (_Val(repr(v), v),) for v in (
        [(2005, "Stanley"), (1978, "SCARA"), (2000, "ASIMO")],
        [(1961, "Unimate"), (1966, "Shakey")],
        [(1966, "Shakey")],
        [],
        [(2005, "Stanley"), (2000, "ASIMO"), (1978, "SCARA"), (1966, "Shakey"), (1961, "Unimate")],
    )]
_I_START = ("def in_order(milestones):\n"
            "    # the names of the milestones, from the earliest year to the latest\n"
            "    names = []\n"
            "    for year, name in ...:\n"
            "        names.append(...)\n"
            "    return names\n")


def _i(loop: str = "sorted(milestones)", kept: str = "name") -> str:
    return _I_START.replace("in ...:", f"in {loop}:").replace("append(...)", f"append({kept})")


_I = _i()
_I_NO_SORT = _i(loop="milestones")
_I_YEARS = _i(kept="year")
_I_REVERSED = _i(loop="sorted(milestones, reverse=True)")

EXERCISES = {
    "plans": PLANS_SORT,
    "body-plan": FunctionBox(
        name="body-plan",
        picture=body_plan_picture,
        function="body_plan",
        names=dict(ROBOTS),
        start=_B_START,
        solution=_B,
        show=_show,
        visible=B_CASES[:1],
        hidden=B_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("base-moving", wrong=_B_MOVING,
                    en="`{call}` gives {got}, and it should give {want}: with `\"moving\"`, every robot that drives, walks or flies counts as an arm. Which value of `\"base\"` does a robot arm have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `\"moving\"` telt elke rijdende, lopende of vliegende robot als arm. Welke waarde van `\"base\"` heeft een robotarm?"),
            Mistake("legs-zero", wrong=_B_LEGS_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: `>= 0` is true for a robot with no legs too, so every robot that gets this far counts as legged. How many legs does a legged robot have at least?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `>= 0` klopt ook voor een robot zonder poten, en elke robot tot hier telt dan als legged. Hoeveel poten heeft een legged robot minstens?"),
            Mistake("wheels", wrong=_B_WHEELS,
                    en="`{call}` gives {got}, and it should give {want}: your question before `\"legged\"` counts wheels, so a robot on wheels becomes legged and a robot dog falls through to `\"wheels\"`. Which key says how many legs a robot has?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vraag boven `\"legged\"` telt wielen, en een robot op wielen wordt dan legged, terwijl een robothond doorvalt naar `\"wheels\"`. Welke key zegt hoeveel poten een robot heeft?"),
            Mistake("flying", wrong=_B_FLYING,
                    en="`{call}` gives {got}, and it should give {want}: a robot with rotors gets the word `\"flying\"`, and the five names in the comment are fixed. Which of the five is it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een robot met rotors krijgt het woord `\"flying\"`, en de vijf namen in het commentaar liggen vast. Welke van de vijf is het?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the value of `\"base\"` for an arm, the name for a robot with rotors, and the question for a legged robot.",
                      "nl": "Vervang de drie keer `...`: de waarde van `\"base\"` voor een arm, de naam voor een robot met rotors, en de vraag voor een legged robot."},
            "arguments": {"en": "The check calls `{call}`, with one dict, and the `def` line of your function has another number of names between its parentheses. Can you keep `(robot)`?",
                          "nl": "De check roept `{call}` aan, met één dict, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(robot)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each `if` read the right key of `robot`, and does each `return` give one of the five names?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Leest elke `if` de goede key van `robot`, en geeft elke `return` een van de vijf namen?"},
            "almost": {"en": "Right for the welding robot. But `{call}` gives {got}, and it should give {want}. Does your function read the `robot` it gets, key by key?",
                       "nl": "Goed voor de lasrobot. Maar `{call}` geeft {got}, en het moet {want} zijn. Leest je functie de `robot` uit de aanroep, key voor key?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a name. Does every way through it end with `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een naam zijn. Eindigt elke weg door je functie met `return`?"},
            "correct": {"en": "Right: the welding robot is an arm, the drone aerial, the robot dog legged and the crawler soft, and a robot on tracks falls through to `\"wheels\"`, like the vacuum. The order of the questions decides: four legs with wheels on them count as legged.",
                        "nl": "Goed: de lasrobot is een arm, de drone vliegt, de robothond is legged en de kruiper zacht, en een robot op rupsbanden valt door naar `\"wheels\"`, net als de stofzuiger. De volgorde van de vragen beslist: vier poten met wielen eraan tellen als legged."},
        },
    ),
    "in-order": FunctionBox(
        name="in-order",
        picture=in_order_picture,
        function="in_order",
        names={"MILESTONES": MILESTONES, "TIMELINE": TIMELINE},
        start=_I_START,
        solution=_I,
        show=_show,
        visible=I_CASES[:1],
        hidden=I_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-sort", wrong=_I_NO_SORT,
                    en="`{call}` gives {got}, and it should give {want}: your loop goes through the milestones in the order of the list. Which function of Python puts a list in order, pairs by their first number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loop gaat door de mijlpalen in de volgorde van de lijst. Welke functie van Python zet een lijst op volgorde, paren op het eerste getal?"),
            Mistake("years", wrong=_I_YEARS,
                    en="`{call}` gives {got}, and it should give {want}: your list keeps the years. The loop gives two names each time, `year` and `name`: which one goes into the list?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bewaart de jaren. De loop geeft elke keer twee namen, `year` en `name`: welke gaat de lijst in?"),
            Mistake("reversed", wrong=_I_REVERSED,
                    en="`{call}` gives {got}, and it should give {want}: `reverse=True` puts the latest year first. Which way round does `sorted` go without it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `reverse=True` zet het laatste jaar vooraan. Welke kant op gaat `sorted` zonder?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: what the loop goes through, so the earliest year comes first, and what the list keeps.",
                      "nl": "Vervang de twee keer `...`: waar de loop doorheen gaat, met het vroegste jaar eerst, en wat de lijst bewaart."},
            "arguments": {"en": "The check calls `{call}`, with one list, and the `def` line of your function has another number of names between its parentheses. Can you keep `(milestones)`?",
                          "nl": "De check roept `{call}` aan, met één lijst, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(milestones)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the loop go through `sorted(milestones)`, and does the list keep `name`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat de loop door `sorted(milestones)`, en bewaart de lijst `name`?"},
            "almost": {"en": "Right for the three milestones. But `{call}` gives {got}, and it should give {want}. Does your function use the `milestones` it gets?",
                       "nl": "Goed voor de drie mijlpalen. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `milestones` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list. Does it still end with `return names`, outside the loop?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst zijn. Eindigt je functie nog met `return names`, buiten de loop?"},
            "correct": {"en": "Right: Unimate (1961), Shakey (1966), ASIMO (2000). `sorted` compares pairs by their first number, the year, so the names come out from the earliest year to the latest, and an empty list stays empty.",
                        "nl": "Goed: Unimate (1961), Shakey (1966), ASIMO (2000). `sorted` vergelijkt paren op het eerste getal, het jaar, en de namen komen er dan uit van het vroegste jaar tot het laatste; een lege lijst blijft leeg."},
        },
    ),
}

_RIGHT = dict(PLANS_SORT.solution)

CASES = [
    ("plans", {}, "empty", None),
    ("plans", _RIGHT, "correct", None),
    ("plans", {"welder": "arm", "vacuum": "wheels"}, "wrong", "unfinished"),
    ("plans", {**_RIGHT, "surgical": "wheels"}, "wrong", "wrong:surgical"),
    ("plans", {**_RIGHT, "gripper": "arm"}, "wrong", "wrong:gripper"),
    ("plans", {**_RIGHT, "crawler": "legged"}, "wrong", "wrong:crawler"),
    ("plans", {**_RIGHT, "walker": "wheels"}, "wrong", "wrong:walker"),
    ("plans", {**_RIGHT, "drone": "legged"}, "wrong", "wrong:drone"),
    ("body-plan", _B_START, "empty", None),
    ("body-plan", _B, "correct", None),
    ("body-plan", _B_MOVING, "wrong", "base-moving"),
    ("body-plan", _B_LEGS_ZERO, "wrong", "legs-zero"),
    ("body-plan", _B_WHEELS, "wrong", "wheels"),
    ("body-plan", _B_FLYING, "wrong", "flying"),
    ("body-plan", _b(rotors='"aerial"', legs='robot["legs"] > ...'), "wrong", "dots-left"),
    ("body-plan", "def body_plan(robot):\n    if robot[\"material\"] == \"soft\":\n        return \"soft\"\n"
                  "    elif robot[\"base\"] == \"fixed\":\n        return \"arm\"\n    elif robot[\"rotors\"]:\n"
                  "        return \"aerial\"\n    elif robot[\"legs\"]:\n        return \"legged\"\n"
                  "    else:\n        return \"wheels\"\n", "correct", None),
    ("body-plan", "def body_plan(robot):\n    return \"arm\"\n", "almost", None),
    ("in-order", _I_START, "empty", None),
    ("in-order", _I, "correct", None),
    ("in-order", _I_NO_SORT, "wrong", "no-sort"),
    ("in-order", _I_YEARS, "wrong", "years"),
    ("in-order", _I_REVERSED, "wrong", "reversed"),
    ("in-order", _i(kept="..."), "wrong", "dots-left"),
    ("in-order", "def in_order(milestones):\n    return [name for year, name in sorted(milestones)]\n", "correct", None),
    ("in-order", "def in_order(milestones):\n    return [\"Unimate\", \"Shakey\", \"ASIMO\"]\n", "almost", None),
]
