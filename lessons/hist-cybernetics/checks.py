# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-cybernetics: feedback before AI. A heater that corrects a share of the gap to its goal
at each step (negative feedback), counted with a while loop until it is within half a degree; the largest overshoot
of a list of temperatures, for heaters that correct too strongly; and a choice about a microphone that squeals.

A heater with gain g changes the gap to its goal from d to (1 - g) * d at each step: with g between 0 and 1 the gap
shrinks without changing sign, with g between 1 and 2 it changes sign and shrinks (the temperature swings past the
goal and back), and with g above 2 each swing is bigger than the last."""
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-cybernetics"
LANGS = ("en", "nl")


class _NamedList(list):
    """A list that the check shows as `C.RINGING`, and that a learner's function gets as a plain copy."""

    def __init__(self, name: str, values):
        super().__init__(values)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return list(self)


# ======== the heater ======================================================================================================

START, GOAL = 15, 20   # degrees: where the room starts, and the goal of the thermostat
CLOSE = 0.5            # within this many degrees below the goal counts as there
MOST_STEPS = 100       # steps_to_goal stops here, even when the room never gets there


def steps_to_goal(now: float, goal: float, gain: float) -> int:
    """The steps a heater that adds gain times the gap at each step needs to come within CLOSE of the goal."""
    steps = 0
    while goal - now > CLOSE and steps < MOST_STEPS:
        now = now + gain * (goal - now)
        steps = steps + 1
    return steps


def track(now: float, goal: float, gain: float, n: int) -> list:
    """n temperatures of a heater that corrects gain times the gap at each step, the first one `now`."""
    out = [now]
    while len(out) < n:
        now = now + gain * (goal - now)
        out.append(now)
    return out


def overshoot(temps: list, goal: float) -> float:
    """How far the temperature goes past the goal at most; 0 when it never goes past it."""
    most = 0
    for t in temps:
        if t - goal > most:
            most = t - goal
    return most


def on_off(now: float, goal: float, minutes: int) -> list:
    """The worked example: a heater that adds 1.5 degrees a minute when the room is below the goal, and is off
    otherwise, while the room loses 1 degree a minute."""
    out = []
    minute = 0
    while minute < minutes:
        if now < goal:
            now = now + 1.5
        else:
            now = now - 1
        minute = minute + 1
        out.append(now)
    return out


GAINS = [0.1, 0.25, 0.5, 1.0]   # the bars of the picture of exercise 1
CALM = _NamedList("C.CALM", track(START, GOAL, 0.5, 10))
RINGING = _NamedList("C.RINGING", track(START, GOAL, 1.5, 10))
SPILLING = _NamedList("C.SPILLING", track(START, GOAL, 2.2, 10))
TRACKS = [(0.5, CALM), (1.5, RINGING), (2.2, SPILLING)]   # the three charts of exercise 2


def facts() -> dict:
    """The numbers the texts give, worked out from the heater."""
    return {
        "steps": {g: steps_to_goal(START, GOAL, g) for g in GAINS},
        "never": steps_to_goal(START, GOAL, 0.0),
        "ringing": [round(t, 4) for t in RINGING[:5]],
        "overshoot": {g: round(overshoot(temps, GOAL), 1) for g, temps in TRACKS},
        "guess": [round(t, 4) for t in track(START, GOAL, 1.5, 5)],
        "spilling": [round(t, 2) for t in SPILLING[:4]],
        "on_off": on_off(START, GOAL, 10),
    }


# ======== small pieces of pictures ========================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_CODE = "var(--ea-font-code)"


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


def _num(x: float, lang: str) -> str:
    """A number as the texts write it: whole numbers without decimals, others with at most two; a decimal comma in
    Dutch."""
    shown = f"{round(x):d}" if abs(x - round(x)) < 0.005 else f"{x:.2f}".rstrip("0")
    return shown.replace(".", ",") if lang == "nl" else shown


def _arrow(x1: float, y1: float, x2: float, y2: float) -> str:
    """A line from (x1, y1) to (x2, y2), level or upright, with a head at the end."""
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    head = [(x2, y2), (x2 - 6 * dx - 3.5 * dy, y2 - 6 * dy - 3.5 * dx), (x2 - 6 * dx + 3.5 * dy, y2 - 6 * dy + 3.5 * dx)]
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in head)
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - 5 * dx:.1f}" y2="{y2 - 5 * dy:.1f}" '
            f'style="stroke:var(--ea-ink-2);stroke-width:1.5"/>'
            f'<polygon points="{points}" style="fill:var(--ea-ink-2)"/>')


def _block(x: float, y: float, w: float, title: str, sub: str) -> str:
    return (f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="5" style="fill:var(--ea-page);stroke:var(--ea-ink);'
            f'stroke-width:1.2"/>' + _t(x + w / 2, y + 16, title, 12, 600, "var(--ea-ink)", "middle")
            + _t(x + w / 2, y + 31, sub, 10.5, 400, "var(--ea-ink-2)", "middle"))


IDEA_TEXT = {
    "en": {"title": "A thermostat: measure, compare, correct",
           "goal": ("goal", "20 degrees"), "compare": ("compare", "gap = goal − now"),
           "heater": ("heater", "adds gain × gap"), "room": ("room", "now: 15 degrees"),
           "meter": ("thermometer", "measures now"),
           "loop": "the gap shrinks",
           "alt": "A diagram of a thermostat. The goal, 20 degrees, goes into a box that compares it with the "
                  "temperature now and gives the gap. The gap goes to the heater, which adds gain times the gap to the "
                  "room. A thermometer measures the room and sends the temperature now back to the comparison, so the "
                  "circle goes around and around, and the gap shrinks."},
    "nl": {"title": "Een thermostaat: meten, vergelijken, bijsturen",
           "goal": ("doel", "20 graden"), "compare": ("vergelijk", "gat = doel − nu"),
           "heater": ("kachel", "+ gain × gat"), "room": ("kamer", "nu: 15 graden"),
           "meter": ("thermometer", "meet nu"),
           "loop": "het gat krimpt",
           "alt": "Een schema van een thermostaat. Het doel van 20 graden gaat naar een blok dat het doel vergelijkt "
                  "met de temperatuur nu en het gat geeft. Het gat gaat naar de kachel; de kachel telt gain keer het gat bij de "
                  "kamer op. Een thermometer meet de kamer en stuurt de temperatuur nu terug naar het "
                  "vergelijken, zodat de kring rond en rond gaat, en het gat kleiner wordt."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    top, low = 34, 124   # the two rows of blocks
    parts = [_t(0, 15, w["title"], 14, 600)]
    parts.append(_block(0, top, 76, *w["goal"]))
    parts.append(_block(100, top, 108, *w["compare"]))
    parts.append(_block(232, top, 98, *w["heater"]))
    parts.append(_block(100, low, 108, *w["meter"]))
    parts.append(_block(232, low, 98, *w["room"]))
    parts.append(_arrow(76, top + 20, 100, top + 20))
    parts.append(_arrow(208, top + 20, 232, top + 20))
    parts.append(_arrow(281, top + 40, 281, low))
    parts.append(_arrow(232, low + 20, 208, low + 20))
    parts.append(_arrow(154, low, 154, top + 40))
    parts.append(_t(218, (top + 40 + low) / 2 + 4, w["loop"], 11, 400, "var(--ea-ink-2)", "middle"))
    return _svg(low + 44, w["alt"], parts)


# ======== the pictures of the learner's work =============================================================================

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


def _numbers(got, n: int, whole: bool) -> list | None:
    """got as a list of n numbers (whole numbers from 0 when whole), or None."""
    if not isinstance(got, list) or len(got) != n:
        return None
    for v in got:
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v != v or abs(v) > 1e6:
            return None
        if whole and (not isinstance(v, int) or v < 0):
            return None
    return list(got)


YOURS_TEXT = {
    "en": {
        "steps": {"title": "How many steps your heater needs",
                  "intro": "From 15 to 20 degrees, with four values of `gain`. A bar for each, as long as the number "
                           "of steps your `steps_to_goal` gives:",
                  "none": "Your `steps_to_goal` does not give a whole number of steps for each `gain` yet: the "
                          "picture appears when it does.",
                  "right": "A stronger correction reaches the goal in fewer steps: 22 steps with a `gain` of 0.1, and "
                           "one step with a `gain` of 1.0, which closes the whole gap at once.",
                  "off": "With a `gain` of {gain}, your `steps_to_goal` gives {got} steps, and the heater needs {want}.",
                  "alt": "Four bars, one for each gain: 0.1, 0.25, 0.5 and 1.0, each as long as the number of steps "
                         "your function gives from 15 to 20 degrees; a bar that differs from the heater is marked, with "
                         "a dashed outline at the right length."},
        "over": {"title": "How far past the goal your function sees",
                 "intro": "Three heaters from 15 degrees with a goal of 20, ten measurements each. The dashed line is "
                          "the goal; the line across the chart is the overshoot your `overshoot` gives:",
                 "none": "Your `overshoot` does not give a number for each of the three lists yet: the picture appears "
                         "when it does.",
                 "yours": "your overshoot: {got}",
                 "right": "With a `gain` of 0.5 the heater never passes the goal. With 1.5 it shoots 2.5 degrees past "
                          "it and swings back, a little less each time. With 2.2 each swing is bigger than the last, "
                          "like the hand with the glass of water in the paper of 1943.",
                 "off": "With a `gain` of {gain}, your `overshoot` gives {got}, and the temperature goes at most {want} "
                        "degrees past the goal.",
                 "alt": "Three line charts of ten temperatures each, for a gain of 0.5, 1.5 and 2.2, with the goal of "
                        "20 degrees as a dashed line and a solid line at the goal plus the overshoot your function "
                        "gives; a value that differs is marked, with a dashed line at the right height."},
    },
    "nl": {
        "steps": {"title": "Hoeveel stappen je kachel nodig heeft",
                  "intro": "Van 15 naar 20 graden, met vier waarden van `gain`. Een balk voor elke waarde, zo lang "
                           "als het aantal stappen dat je `steps_to_goal` geeft:",
                  "none": "Je `steps_to_goal` geeft nog geen heel aantal stappen voor elke `gain`: de afbeelding "
                          "verschijnt zodra de functie dat doet.",
                  "right": "Hoe sterker de correctie, hoe minder stappen tot het doel: 22 stappen met een `gain` van "
                           "0,1, en één stap met een `gain` van 1,0, waarmee het hele gat in één keer dicht is.",
                  "off": "Met een `gain` van {gain} geeft je `steps_to_goal` {got} stappen, en de kachel heeft er "
                         "{want} nodig.",
                  "alt": "Vier balken, één voor elke gain: 0,1, 0,25, 0,5 en 1,0, elk zo lang als het aantal stappen "
                         "dat je functie geeft van 15 naar 20 graden; een balk die afwijkt van de kachel is gemarkeerd, "
                         "met een gestippelde rand op de juiste lengte."},
        "over": {"title": "Hoe ver voorbij het doel je functie ziet",
                 "intro": "Drie kachels vanaf 15 graden met een doel van 20, elk tien metingen. De gestippelde lijn is "
                          "het doel; de lijn dwars door de grafiek is de overshoot die je `overshoot` geeft:",
                 "none": "Je `overshoot` geeft nog geen getal voor elk van de drie lijsten: de afbeelding verschijnt "
                         "zodra de functie dat doet.",
                 "yours": "jouw overshoot: {got}",
                 "right": "Met een `gain` van 0,5 komt de kachel nooit voorbij het doel. Met 1,5 schiet de "
                          "temperatuur 2,5 graden voorbij het doel en zwaait terug, elke keer iets minder ver. Met 2,2 "
                          "is elke zwaai groter dan de vorige, zoals de hand met het glas water in de publicatie "
                          "uit 1943.",
                 "off": "Met een `gain` van {gain} geeft je `overshoot` {got}, en de temperatuur komt hoogstens {want} "
                        "graden boven het doel.",
                 "alt": "Drie lijngrafieken van elk tien temperaturen, voor een gain van 0,5, 1,5 en 2,2, met het doel "
                        "van 20 graden als gestippelde lijn en een doorgetrokken lijn op het doel plus de overshoot die "
                        "je functie geeft; een waarde die afwijkt is gemarkeerd, met een gestippelde lijn op de juiste "
                        "hoogte."},
    },
}


def steps_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["steps"]
    fn = _fn(seen)
    got = _call(lambda: [fn(START, GOAL, g) for g in GAINS]) if fn is not None else None
    values = _numbers(got, len(GAINS), True) if got is not _STOPPED else None
    if values is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    want = [steps_to_goal(START, GOAL, g) for g in GAINS]
    x0, room, row = 74, 220, 30
    top = max(want + [min(v, MOST_STEPS) for v in values] + [24])
    scale = room / top
    parts, off = [], []
    for k, (g, mine, right) in enumerate(zip(GAINS, values, want)):
        y = 4 + k * row
        wrong = mine != right
        parts.append(_t(0, y + 14, f"gain = {g}", 11.5, 400, "var(--ea-ink-2)", "start", _CODE))
        length = max(2.0, min(mine, MOST_STEPS) * scale)
        style = "fill:var(--ea-loss);stroke:none" if wrong else "fill:var(--ea-ink-2);stroke:none"
        parts.append(f'<rect x="{x0}" y="{y + 3}" width="{length:.1f}" height="16" rx="2" style="{style}"/>')
        if wrong:
            parts.append(f'<rect x="{x0}" y="{y + 1}" width="{max(2.0, right * scale):.1f}" height="20" rx="2" '
                         f'style="fill:none;stroke:var(--ea-ink);stroke-width:1;stroke-dasharray:3 3"/>')
            off.append(w["off"].format(gain=_num(g, lang), got=mine, want=right))
        end = x0 + max(length, right * scale if wrong else 0) + 5
        parts.append(_t(min(end, 316), y + 15, str(mine), 11.5, 600,
                        "var(--ea-loss-text)" if wrong else "var(--ea-ink)", "start", _CODE))
    svg = _svg(4 + len(GAINS) * row, w["alt"], parts)
    said = _note(" ".join(off), _LOSS_UI) if off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


_CHART = 64   # the height of one chart of exercise 2


def over_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["over"]
    fn = _fn(seen)
    got = _call(lambda: [fn(list(temps), GOAL) for _, temps in TRACKS]) if fn is not None else None
    values = _numbers(got, len(TRACKS), False) if got is not _STOPPED else None
    if values is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1 = 64, 326
    parts, off = [], []
    for k, ((g, temps), mine) in enumerate(zip(TRACKS, values)):
        right = overshoot(temps, GOAL)
        wrong = abs(mine - right) > 1e-9
        y0 = 6 + k * (_CHART + 28)
        lo, hi = min(temps + [GOAL]), max(temps + [GOAL + right])
        lo, hi = lo - 0.05 * (hi - lo), hi + 0.05 * (hi - lo)

        def y_of(v, y0=y0, lo=lo, hi=hi):
            v = min(max(v, lo), hi)   # a value outside the chart is drawn at its edge
            return y0 + _CHART - (v - lo) / (hi - lo) * _CHART

        parts.append(_t(0, y0 + 12, f"gain = {g}", 11.5, 600, "var(--ea-ink)", "start", _CODE))
        parts.append(f'<line x1="{x0}" y1="{y_of(GOAL):.1f}" x2="{x1}" y2="{y_of(GOAL):.1f}" '
                     f'style="stroke:var(--ea-ink-3);stroke-width:1;stroke-dasharray:4 3"/>')
        step = (x1 - x0) / (len(temps) - 1)
        points = " ".join(f"{x0 + i * step:.1f},{y_of(t):.1f}" for i, t in enumerate(temps))
        parts.append(f'<polyline points="{points}" style="fill:none;stroke:var(--ea-ink);stroke-width:1.5"/>')
        for i, t in enumerate(temps):
            parts.append(f'<circle cx="{x0 + i * step:.1f}" cy="{y_of(t):.1f}" r="2" style="fill:var(--ea-ink)"/>')
        if wrong:
            parts.append(f'<line x1="{x0}" y1="{y_of(GOAL + right):.1f}" x2="{x1}" y2="{y_of(GOAL + right):.1f}" '
                         f'style="stroke:var(--ea-ink-2);stroke-width:1;stroke-dasharray:2 3"/>')
        color = "var(--ea-loss)" if wrong else "var(--ea-ink-2)"
        parts.append(f'<line x1="{x0}" y1="{y_of(GOAL + mine):.1f}" x2="{x1}" y2="{y_of(GOAL + mine):.1f}" '
                     f'style="stroke:{color};stroke-width:2"/>')
        parts.append(_t(x0, y0 + _CHART + 18, w["yours"].format(got=_num(mine, lang)), 11, 600,
                        "var(--ea-loss-text)" if wrong else "var(--ea-ink-2)"))
        if wrong:
            off.append(w["off"].format(gain=_num(g, lang), got=_num(mine, lang), want=_num(right, lang)))
    svg = _svg(6 + len(TRACKS) * (_CHART + 28) - 4, w["alt"], parts)
    said = _note(" ".join(off), _LOSS_UI) if off else _note(w["right"])
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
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

# exercise 1: steps_to_goal
_S_HEAD = ("def steps_to_goal(now, goal, gain):\n"
           "    steps = 0\n"
           "    while goal - now > 0.5 and steps < 100:\n")
_S_END = ("        steps = steps + 1\n"
          "    return steps\n")


def _s(line: str) -> str:
    return _S_HEAD + f"        now = {line}\n" + _S_END


_S_START = _s("now + ...")
_S = _s("now + gain * (goal - now)")
_S_FIXED = _s("now + gain")
_S_FORGETS = _s("gain * (goal - now)")
_S_SIGN = _s("now - gain * (goal - now)")

# exercise 2: overshoot
_O_HEAD = ("def overshoot(temps, goal):\n"
           "    most = 0\n"
           "    for t in temps:\n")
_O_END = ("            most = t - goal\n"
          "    return most\n")


def _o(test: str) -> str:
    return _O_HEAD + f"        if {test}:\n" + _O_END


_O_START = _o("...")
_O = _o("t - goal > most")
_O_ABOVE = _o("t > goal")
_O_TEMP = _o("t > most")
_O_LESS = _o("t - goal < most")

EXERCISES = {
    "steps": FunctionBox(
        name="steps",
        function="steps_to_goal",
        start=_S_START,
        solution=_S,
        visible=[(15, 20, 0.5)],
        hidden=[(15, 20, 0.25), (19.8, 20, 0.5), (0, 20, 1.0), (10, 20, 0.1), (15, 20, 0.0)],
        first=[_DOTS],
        picture=steps_picture,
        mistakes=[
            Mistake("fixed", wrong=_S_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your heater adds `gain` degrees at every step, as much when the room is 5 degrees too cold as when it is almost there. Does the correction depend on the gap?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kachel voegt bij elke stap `gain` graden toe, evenveel bij een kamer die 5 graden te koud is als bij een kamer die er bijna is. Hangt de correctie af van het gat?"),
            Mistake("forgets-now", wrong=_S_FORGETS,
                    en="`{call}` gives {got}, and it should give {want}: the new `now` is the correction alone, as if the room started from 0 degrees at every step. Is the correction added to the temperature it had?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de nieuwe `now` is alleen de correctie, alsof de kamer bij elke stap bij 0 graden begint. Wordt de correctie opgeteld bij de temperatuur die de kamer al had?"),
            Mistake("sign", wrong=_S_SIGN,
                    en="`{call}` gives {got}, and it should give {want}: your heater cools when the room is too cold, so the gap grows at every step and the loop stops only at 100 steps. That is positive feedback. Which way should the correction go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je kachel koelt als de kamer te koud is, dus groeit het gat bij elke stap, en stopt de loop pas bij 100 stappen. Dat is positieve feedback. Welke kant moet de correctie op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the correction: how much warmer the room gets in one step.",
                      "nl": "Vervang de `...` door de correctie: hoeveel warmer de kamer in één stap wordt."},
            "arguments": {"en": "The check calls `{call}`, with a temperature, a goal and a gain, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(now, goal, gain)`?",
                          "nl": "De check roept `{call}` aan, met een temperatuur, een doel en een gain, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(now, goal, gain)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the correction `gain` times the gap between `goal` and `now`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de correctie `gain` keer het gat tussen `goal` en `now`?"},
            "almost": {"en": "Right for `steps_to_goal(15, 20, 0.5)`. But `{call}` gives {got}, and it should give {want}. Does your correction use `gain` and `goal`, and not fixed numbers?",
                       "nl": "Goed voor `steps_to_goal(15, 20, 0.5)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je correctie `gain` en `goal`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return steps`, under the loop?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return steps`, onder de loop?"},
            "correct": {"en": "Right in all {n} cases. Each step closes the same share of the gap: from 5 degrees to 2.5, to 1.25, to 0.625, to 0.3125. In the picture: what happens to the number of steps when `gain` is twice as big?",
                        "nl": "Goed in alle {n} gevallen. Elke stap sluit hetzelfde deel van het gat: van 5 graden naar 2,5, naar 1,25, naar 0,625, naar 0,3125. In de afbeelding: wat gebeurt er met het aantal stappen als `gain` twee keer zo groot is?"},
        },
    ),
    "over": FunctionBox(
        name="over",
        function="overshoot",
        start=_O_START,
        solution=_O,
        visible=[(RINGING, 20)],
        hidden=[(CALM, 20), (SPILLING, 20), ([], 20), ([21, 25, 19], 20), ([19, 19.5], 20), ([20.5], 20),
                ([30, 10], 20), ([22, 21, 23, 20], 20)],
        first=[_DOTS],
        picture=over_picture,
        mistakes=[
            Mistake("above", wrong=_O_ABOVE,
                    en="`{call}` gives {got}, and it should give {want}: your test is true for every temperature above the goal, so `most` ends with the last one, not the highest. What should a new temperature beat?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test is waar voor elke temperatuur boven het doel, dus eindigt `most` met de laatste, niet met de hoogste. Wat moet een nieuwe temperatuur verslaan?"),
            Mistake("temperature", wrong=_O_TEMP,
                    en="`{call}` gives {got}, and it should give {want}: your test compares the temperature `t` itself with `most`, a number of degrees past the goal. Which number can you compare with `most`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test vergelijkt de temperatuur `t` zelf met `most`, een aantal graden voorbij het doel. Welk getal kun je met `most` vergelijken?"),
            Mistake("less", wrong=_O_LESS,
                    en="`{call}` gives {got}, and it should give {want}: your test keeps the lowest temperature, the furthest below the goal. Which way should the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test houdt de laagste temperatuur, het verst onder het doel. Welke kant moet de vergelijking op?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is `True` when temperature `t` goes further past the goal than `most`.",
                      "nl": "Vervang de `...` door een test die `True` is als temperatuur `t` verder voorbij het doel komt dan `most`."},
            "arguments": {"en": "The check calls `{call}`, with a list of temperatures and a goal, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(temps, goal)`?",
                          "nl": "De check roept `{call}` aan, met een lijst van temperaturen en een doel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(temps, goal)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your test true when `t` is further above `goal` than the overshoot so far?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je test waar als `t` verder boven `goal` ligt dan de overshoot tot nu toe?"},
            "almost": {"en": "Right for `C.RINGING`. But `{call}` gives {got}, and it should give {want}. Does your test use `t`, `goal` and `most`, and not fixed numbers?",
                       "nl": "Goed voor `C.RINGING`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je test `t`, `goal` en `most`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return most`, under the loop?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return most`, onder de loop?"},
            "correct": {"en": "Right in all {n} cases. A list that never goes past the goal gives 0. In the picture: for which `gain` does each swing get bigger?",
                        "nl": "Goed in alle {n} gevallen. Een lijst die nooit voorbij het doel komt geeft 0. In de afbeelding: bij welke `gain` wordt elke zwaai groter?"},
        },
    ),
}

# The lesson is done when these are correct. "squeal" is the choice question at the end.
REQUIRED = ["steps", "over", "squeal"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("steps", _S_START, "empty", None),
    ("steps", "", "empty", None),
    ("steps", _S, "correct", None),
    ("steps", _s("now + (goal - now) * gain"), "correct", None),
    ("steps", _s("gain * goal + (1 - gain) * now"), "correct", None),
    ("steps", _S_FIXED, "wrong", "fixed"),
    ("steps", _S_FORGETS, "wrong", "forgets-now"),
    ("steps", _S_SIGN, "wrong", "sign"),
    ("steps", _s("now + 2 * gain * (goal - now)"), "wrong", None),
    ("steps", _s("now + 0.5 * (goal - now)"), "almost", None),
    ("steps", _s("now + gain * (goal - nw)"), "error", None),
    ("steps", _S.replace("def steps_to_goal(now, goal, gain):", "def steps_to_goal(now, goal):"), "error", "arguments"),
    ("steps", _S.replace("    return steps\n", ""), "wrong", "no-return"),
    ("steps", _S.replace("    return steps\n", "    print(steps)\n"), "wrong", "prints"),
    ("steps", _S.replace("    return steps\n", "    extra = ...\n    return steps\n"), "wrong", "dots-left"),
    ("steps", "x = 1\n", "wrong", "no-function"),
    ("over", _O_START, "empty", None),
    ("over", "", "empty", None),
    ("over", _O, "correct", None),
    ("over", _o("most < t - goal"), "correct", None),
    ("over", _o("t - goal >= most"), "correct", None),
    ("over", _o("t > goal + most"), "correct", None),
    ("over", _O_ABOVE, "wrong", "above"),
    ("over", _O_TEMP, "wrong", "temperature"),
    ("over", _O_LESS, "wrong", "less"),
    ("over", _o("goal - t > most"), "almost", None),
    ("over", _o("t + goal > most"), "wrong", None),
    ("over", _o("t - goal > mots"), "error", None),
    ("over", _O.replace("def overshoot(temps, goal):", "def overshoot(temps):"), "error", "arguments"),
    ("over", _O.replace("    return most\n", ""), "wrong", "no-return"),
    ("over", _O.replace("    return most\n", "    print(most)\n"), "wrong", "prints"),
    ("over", _O.replace("    return most\n", "    extra = ...\n    return most\n"), "wrong", "dots-left"),
    ("over", "x = 1\n", "wrong", "no-function"),
]
