# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-llm-brain: a language model plans for a robot with the skills the robot has, as in SayCan
and Inner Monologue. The planner says how useful each skill is as the next step, the robot how likely it can do it
here, and the skill with the highest product goes first (pick_skill). After a step, success detection lists the facts
the step should have made true that are missing from the scene (missing). A step that fails is tried again, up to a
number of tries (try_step). A small simulated kitchen runs the skills: a scene is a list of facts, and a robot of the
course slips at fixed tries, so every run gives the same. The figures of the idea, the slider over the number of tries,
and the pictures of the learner's work."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as SKILLS. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


# --- the simulated kitchen ---------------------------------------------------------------------------------------------

PLACES = ("counter", "drawer", "spill", "table", "sink")

# what each skill needs in the scene, the facts it takes away, and the facts it adds; "go to the ..." moves the robot
RULES = {
    "open the drawer": (["robot at drawer", "drawer closed"], ["drawer closed"], ["drawer open"]),
    "pick up the sponge": (["robot at drawer", "drawer open", "sponge in drawer", "gripper empty"],
                           ["sponge in drawer", "gripper empty"], ["holding sponge"]),
    "wipe the spill": (["robot at spill", "holding sponge", "spill on floor"], ["spill on floor"], ["floor dry"]),
    "done": ([], [], []),
}

# the facts each step should make true: what success detection looks for after it
EXPECT = {f"go to the {p}": [f"robot at {p}"] for p in PLACES}
EXPECT.update({"open the drawer": ["drawer open"], "pick up the sponge": ["holding sponge"],
               "wipe the spill": ["floor dry", "holding sponge"], "done": []})

MOST_CALLS = 1000   # a robot stops with an error after this many skills: a loop that keeps going stops here


def run_skill(step, scene: list) -> bool:
    """What the skill `step` does to `scene`, a list of facts, in place: True when it worked, False when it cannot be
    done here, and then the scene stays as it was. A step the robot has no skill for does nothing."""
    if not isinstance(step, str):
        return False
    if step.startswith("go to the ") and step[len("go to the "):] in PLACES:
        scene[:] = [f for f in scene if not f.startswith("robot at ")] + ["robot at " + step[len("go to the "):]]
        return True
    if step not in RULES:
        return False
    need, gone, new = RULES[step]
    if any(f not in scene for f in need):
        return False
    scene[:] = [f for f in scene if f not in gone] + [f for f in new if f not in scene]
    return True


class Robot:
    """A simulated kitchen robot. robot(step) runs the skill `step` and gives the scene after it, a list of facts. The
    skill fails, and the scene stays as it was, when what it needs is not there, or when the robot slips on this try:
    `slips` says how many times each step slips before it works. `calls` keeps every step it ran, with whether it
    worked, for the pictures."""

    def __init__(self, name: str, scene, slips=None):
        self.name = name
        self.scene = list(scene)
        self.slips = dict(slips or {})
        self.calls = []

    def __repr__(self):
        return self.name

    def __call__(self, step):
        if len(self.calls) >= MOST_CALLS:
            raise RuntimeError(f"the robot ran {MOST_CALLS} skills")
        if isinstance(step, str) and self.slips.get(step, 0) > 0:
            self.slips[step] -= 1
            worked = False
        else:
            worked = run_skill(step, self.scene)
        self.calls.append((step if isinstance(step, str) else repr(step)[:40], worked))
        return list(self.scene)


START = ["robot at counter", "drawer closed", "sponge in drawer", "gripper empty", "spill on floor"]
AT_DRAWER = ["robot at drawer", "drawer open", "sponge in drawer", "gripper empty", "spill on floor"]
CLOSED_AT_DRAWER = ["robot at drawer", "drawer closed", "sponge in drawer", "gripper empty", "spill on floor"]
EMPTY_AT_SPILL = ["robot at spill", "drawer open", "sponge in drawer", "gripper empty", "spill on floor"]
PLAN = ["go to the drawer", "open the drawer", "pick up the sponge", "go to the spill", "wipe the spill"]
PLAN_SLIPS = {"open the drawer": 1, "pick up the sponge": 2}   # the drawer sticks once, the sponge slips twice
PLAN_TRIES = 3


def kitchen() -> Robot:
    """The robot of the pictures: at the counter, with the sponge in the closed drawer and a spill on the floor."""
    return Robot("kitchen", START, PLAN_SLIPS)


# --- the course's functions --------------------------------------------------------------------------------------------

def pick_skill(skills, useful, can_do):
    best = 0
    for i in range(len(skills)):
        if useful[i] * can_do[i] > useful[best] * can_do[best]:
            best = i
    return skills[best]


def missing(expected, scene):
    gaps = []
    for fact in expected:
        if fact not in scene:
            gaps.append(fact)
    return gaps


def try_step(step, do, tries):
    for attempt in range(1, tries + 1):
        scene = do(step)
        if missing(EXPECT[step], scene) == []:
            return attempt
    return 0


def run_plan(plan, do, tries, step_fn=try_step) -> list:
    """Every step of plan in turn with step_fn: how many tries each step took; the plan stops after a step that does
    not work (0)."""
    out = []
    for step in plan:
        n = step_fn(step, do, tries)
        out.append(n)
        if n == 0:
            break
    return out


# --- the spill of SayCan: four skills, how useful the planner finds each, how likely the robot can do each -------------

SKILLS = Named(["find a sponge", "find a vacuum", "go to the table", "done"], "SKILLS")
USEFUL = Named([0.30, 0.45, 0.15, 0.10], "USEFUL")
CAN_DO = Named([0.75, 0.05, 0.80, 1.00], "CAN_DO")
LABELS = {"en": {"find a sponge": "sponge", "find a vacuum": "vacuum", "go to the table": "table", "done": "done"},
          "nl": {"find a sponge": "spons", "find a vacuum": "stofzuiger", "go to the table": "tafel", "done": "klaar"}}
# where each label goes from its dot, in points of the chart: (dx, dy, anchor)
LABEL_AT = {"find a sponge": (0.012, 0.05, "start"), "find a vacuum": (-0.012, 0.07, "end"),
            "go to the table": (0.012, 0.05, "start"), "done": (0.012, 0.02, "start")}

WORKS = 0.8            # the chance one try of a step works, in the worked example and the slider
TRIES = (1, 2, 3, 4, 5, 6)
START_TRIES = 1
LONG_PLAN = 20         # the task of the slider: a plan of 20 steps
AT_LEAST = 0.9         # that works at least 9 times in 10


def step_works(tries: int, works: float = WORKS) -> float:
    """The chance a step works within `tries` tries: it fails only when every try fails."""
    return 1 - (1 - works) ** tries


def plan_works(steps: int, tries: int, works: float = WORKS) -> float:
    """The chance every step of a plan works, each within `tries` tries."""
    return step_works(tries, works) ** steps


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    products = [u * c for u, c in zip(USEFUL, CAN_DO)]
    return {"products": products, "pick": pick_skill(SKILLS, USEFUL, CAN_DO),
            "planner_pick": SKILLS[USEFUL.index(max(USEFUL))],
            "step": {t: step_works(t) for t in TRIES}, "plan10": {t: plan_works(10, t) for t in TRIES},
            "plan20": {t: plan_works(LONG_PLAN, t) for t in TRIES},
            "fewest": min(t for t in TRIES if plan_works(LONG_PLAN, t) >= AT_LEAST),
            "run": run_plan(PLAN, kitchen(), PLAN_TRIES)}


def example_lines() -> list:
    """What the worked example prints: for 1, 2 and 3 tries, the chance a step works and the chance a plan of 10
    steps works, when one try works 8 times in 10."""
    out = []
    for tries in (1, 2, 3):
        step = 1 - (1 - 0.8) ** tries
        out.append(f"{tries} {round(step, 3)} {round(step ** 10, 3)}")
    return out


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_CODE = "font-family:var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 1) -> str:
    """A number for the text, rounded without trailing zeros: 0.225, 96, 1.5; a decimal comma in Dutch."""
    x = float(x)
    out = f"{round(x, digits) + 0.0:g}"
    out = "0" if out == "-0" else out
    return out.replace(".", ",") if lang == "nl" else out


def pct(x: float, lang: str) -> str:
    """A chance as a percentage with at most one decimal: 85.1, 96.8, 80."""
    return num(100 * x, lang, 1)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _plot(panels: list, alt: str, lang: str, height: int = 230) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _svg(w_: float, h_: float, alt: str, body: str) -> str:
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{round(w_)}px)"><svg viewBox="0 0 {round(w_)} {round(h_)}" aria-hidden="true" '
            f'style="width:100%;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{body}'
            f'</svg></figure>')


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "",
          code: bool = False) -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    style += f";{_CODE}" if code else ""
    return f'<text x="{round(x, 1)}" y="{round(y, 1)}" style="{style}">{html.escape(s)}</text>'


def _arrow(x0, y0, x1, y1, role: str = "ink-3") -> str:
    """A line from (x0, y0) to (x1, y1) with a small head at the end."""
    n = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    a = (round(x1 - 7 * ux + 4 * uy, 1), round(y1 - 7 * uy - 4 * ux, 1))
    b = (round(x1 - 7 * ux - 4 * uy, 1), round(y1 - 7 * uy + 4 * ux, 1))
    return (f'<line x1="{x0}" y1="{y0}" x2="{round(x1 - 6 * ux, 1)}" y2="{round(y1 - 6 * uy, 1)}" '
            f'style="stroke:var(--ea-{role});stroke-width:1.4"/>'
            f'<polygon points="{x1},{y1} {a[0]},{a[1]} {b[0]},{b[1]}" style="fill:var(--ea-{role})"/>')


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {
        "useful": "Useful, and possible here",
        "alt_useful": "Four skills for a spilled drink, placed by how useful the planner finds each (across) and how likely the robot can do it here (up): find a sponge 0.30 and 0.75, find a vacuum 0.45 and 0.05, go to the table 0.15 and 0.80, done 0.10 and 1.00. Dashed curves join the points with the same product. Find a sponge lies on the highest.",
        "key_useful": "Across: how useful the planner finds each skill for the spill. Up: how likely the robot can do it here. Dashed: the points with a product of 0.05, 0.1 and 0.2. SayCan picks the skill on the highest curve: `find a sponge`.",
        "x_useful": "useful (planner)", "y_can_do": "can do (robot)",
        "loop": "A planner and a robot in one loop",
        "alt_loop": "Four boxes in a loop. The planner, a language model, chooses a robot skill; the robot runs it; success detection looks at the scene; what worked, or what is missing, goes back to the planner.",
        "key_loop": "The same loop as an agent: the skills are the tools, and success detection gives the result back.",
        "planner": "planner", "model": "language model", "skill": "robot skill", "robot": "robot",
        "detect": "success detection", "picks": "chooses", "runs": "runs", "scene": "scene",
        "back": "worked, or what is missing",
    },
    "nl": {
        "useful": "Nuttig, en hier mogelijk",
        "alt_useful": "Vier skills bij gemorste drank, geplaatst naar hoe nuttig de planner elke skill vindt (naar rechts) en hoe waarschijnlijk de robot de skill hier kan uitvoeren (omhoog): spons 0,30 en 0,75, stofzuiger 0,45 en 0,05, tafel 0,15 en 0,80, klaar 0,10 en 1,00. Gestreepte krommen verbinden de punten met hetzelfde product. De spons ligt op de hoogste.",
        "key_useful": "Naar rechts: hoe nuttig de planner elke skill vindt bij de gemorste drank. Omhoog: hoe waarschijnlijk de robot de skill hier kan uitvoeren. Gestreept: de punten met een product van 0,05, 0,1 en 0,2. SayCan kiest de skill op de hoogste kromme: `find a sponge`.",
        "x_useful": "nuttig (planner)", "y_can_do": "kan het (robot)",
        "loop": "Een planner en een robot in één loop",
        "alt_loop": "Vier blokken in een kring. Een language model als planner kiest een robot skill; de robot voert de skill uit; succesdetectie bekijkt de scène; wat gelukt is, of wat ontbreekt, gaat terug naar de planner.",
        "key_loop": "Dezelfde loop als bij een agent: de skills zijn de tools, en succesdetectie geeft het resultaat terug.",
        "planner": "planner", "model": "language model", "skill": "robot skill", "robot": "robot",
        "detect": "succesdetectie", "picks": "kiest", "runs": "voert uit", "scene": "scène",
        "back": "gelukt, of wat ontbreekt",
    },
}

PRODUCTS = (0.05, 0.1, 0.2)   # the dashed curves of the figure: every point on one has the same product
# where each curve gets its number: the right edge, but the lowest curve further left, clear of "vacuum"
CURVE_LABEL_AT = {0.05: (0.30, "middle"), 0.1: (0.497, "end"), 0.2: (0.497, "end")}


def skills_panel(lang: str, mine=None, title: str | None = None):
    """The four skills of the spill by how useful and how possible they are, with the curves of equal product. With
    `mine`, a skill the learner's function picked, drawn as a blue dot; the course's pick gets a ring."""
    w = IDEA_TEXT[lang]
    p = chart.Panel(x=(0.0, 0.5), y=(0.0, 1.1), title=title, xlabel=w["x_useful"], ylabel=w["y_can_do"],
                    xticks=[0.0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0.0, 0.5, 1.0])
    for c in PRODUCTS:
        xs = [c / 1.1 + (0.5 - c / 1.1) * k / 40 for k in range(41)]
        p.line(xs, [c / x for x in xs], role="ink-3", width=1.0, dashed=True)
        x, anchor = CURVE_LABEL_AT[c]
        p.text(x, c / x + 0.055, num(c, lang, 2), role="ink-3", anchor=anchor, halo=True)
    p.points(list(USEFUL), list(CAN_DO), role="ink", r=4.5)
    for s, u, c in zip(SKILLS, USEFUL, CAN_DO):
        dx, dy, anchor = LABEL_AT[s]
        p.text(u + dx, c + dy, LABELS[lang][s], role="ink-2", anchor=anchor, halo=True)
    if mine is not None:
        best = SKILLS.index(pick_skill(SKILLS, USEFUL, CAN_DO))
        p.points([USEFUL[best]], [CAN_DO[best]], role="ink-3", r=9, hollow=True)
        k = SKILLS.index(mine)
        p.points([USEFUL[k]], [CAN_DO[k]], role="pred", r=4.5)
    return p


def useful_html(lang: str) -> str:
    """The figure of SayCan's choice: how useful times how possible."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body = _plot([skills_panel(lang)], w["alt_useful"], lang, height=240)
    return yours.figure(w["useful"], body + _note(w["key_useful"]), alt=w["alt_useful"])


def loop_html(lang: str) -> str:
    """The loop: the planner chooses a skill, the robot runs it, success detection looks, and tells the planner."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    left, right, bw, top, bottom, bh = 6.0, 194.0, 130.0, 30.0, 126.0, 40.0
    out = []
    boxes = ((left, top, w["planner"], w["model"]), (right, top, w["skill"], None),
             (right, bottom, w["robot"], None), (left, bottom, w["detect"], None))
    for x, y, name, sub in boxes:
        out.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="6" style="fill:var(--ea-page);'
                   f'stroke:var(--ea-ink-3);stroke-width:1.4"/>')
        if sub:
            out.append(_text(x + bw / 2, y + 17, name, 12, "ink", "middle", "600")
                       + _text(x + bw / 2, y + 32, sub, 11, "ink-3", "middle"))
        else:
            out.append(_text(x + bw / 2, y + bh / 2 + 4, name, 12, "ink", "middle", "600"))
    mid_top, mid_bottom = top + bh / 2, bottom + bh / 2
    gap = (left + bw + right) / 2
    out.append(_arrow(left + bw, mid_top, right, mid_top) + _text(gap, mid_top - 7, w["picks"], 11, "ink-2", "middle"))
    out.append(_arrow(right + bw / 2, top + bh, right + bw / 2, bottom)
               + _text(right + bw / 2 + 6, (top + bh + bottom) / 2 + 4, w["runs"], 11, "ink-2"))
    out.append(_arrow(right, mid_bottom, left + bw, mid_bottom)
               + _text(gap, mid_bottom - 7, w["scene"], 11, "ink-2", "middle"))
    out.append(_arrow(left + bw / 2, bottom, left + bw / 2, top + bh)
               + _text(left + bw / 2 + 6, (top + bh + bottom) / 2 + 4, w["back"], 11, "ink-2"))
    title = _text(4, 16, w["loop"], 13.5, "ink", weight="600")
    return _svg(330, bottom + bh + 6, w["alt_loop"], title + "".join(out)) + _note(w["key_loop"])


# --- the slider: the number of tries per step --------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "{tries} per step", "one": "1 try", "more": "{tries} tries",
           "x": "steps in the plan", "y": "chance the plan works",
           "alt": "The chance a whole plan works, for plans of 1 to 20 steps, when each try of a step works 8 times in 10: dashed with 1 try per step, solid with {tries}.",
           "key": "Dashed: 1 try per step. Solid: the tries of the slider. The dot: a plan of 20 steps.",
           "said": "**{tries}** per step: a step works {s}% of the time, and a plan of 20 steps {p}% of the time, less than 90%.",
           "under": "**{tries}** per step: a step works {s}% of the time, and a plan of 20 steps {p}% of the time, at least 90%."},
    "nl": {"title": "{tries} per stap", "one": "1 poging", "more": "{tries} pogingen",
           "x": "stappen in het plan", "y": "kans dat het plan lukt",
           "alt": "De kans dat een heel plan lukt, voor plannen van 1 tot 20 stappen, als elke poging van een stap 8 van de 10 keer lukt: gestreept met 1 poging per stap, doorgetrokken met {tries}.",
           "key": "Gestreept: 1 poging per stap. Doorgetrokken: de pogingen van de schuif. De stip: een plan van 20 stappen.",
           "said": "**{tries}** per stap: een stap lukt in {s}% van de keren, en een plan van 20 stappen in {p}%, minder dan 90%.",
           "under": "**{tries}** per stap: een stap lukt in {s}% van de keren, en een plan van 20 stappen in {p}%, minstens 90%."},
}

_PLAN_STEPS = list(range(1, LONG_PLAN + 1))


def _tries(tries) -> int:
    """The nearest stop of the slider; text, NaN and the like start over at 1 try."""
    try:
        tries = float(tries)
    except (TypeError, ValueError, OverflowError):
        tries = START_TRIES
    if not math.isfinite(tries):
        tries = START_TRIES
    return min(TRIES, key=lambda v: abs(v - tries))


def _tries_words(tries: int, lang: str) -> str:
    w = EXPLORE_TEXT[lang]
    return w["one"] if tries == 1 else w["more"].format(tries=tries)


def tries_said(tries, lang: str) -> str:
    tries = _tries(tries)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    p = plan_works(LONG_PLAN, tries)
    return w["under" if p >= AT_LEAST else "said"].format(tries=_tries_words(tries, lang),
                                                            s=pct(step_works(tries), lang), p=pct(p, lang))


def tries_frame(tries, lang: str) -> tuple:
    tries = _tries(tries)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    p = chart.Panel(x=(1, LONG_PLAN), y=(0.0, 1.0), title=w["title"].format(tries=_tries_words(tries, lang)),
                    xlabel=w["x"], ylabel=w["y"], xticks=[1, 5, 10, 15, 20], yticks=[0.0, 0.5, 0.9, 1.0])
    p.line([1, LONG_PLAN], [AT_LEAST, AT_LEAST], role="ink-3", width=0.8)
    p.line(_PLAN_STEPS, [plan_works(n, 1) for n in _PLAN_STEPS], role="ink-3", width=1.6, dashed=True)
    p.line(_PLAN_STEPS, [plan_works(n, tries) for n in _PLAN_STEPS], role="ink", width=2.0)
    p.points([LONG_PLAN], [plan_works(LONG_PLAN, tries)], role="ink", r=4.5)
    body = _plot([p], w["alt"].format(tries=tries), lang, height=230) + _note(w["key"])
    return body, tries_said(tries, lang)


# --- what the pictures do with the learner's function ------------------------------------------------------------------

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


def _failed(got) -> bool:
    return got is _STOPPED or got is _SLOW


def same_value(got, want) -> bool:
    """The same skill, the same list of facts, or the same whole number of tries; True is not 1 here."""
    if isinstance(want, bool) or isinstance(got, bool):
        return type(got) is type(want) and got == want
    if isinstance(want, int):
        return isinstance(got, (int, float)) and not isinstance(got, bool) and got == want
    if isinstance(want, list):
        return isinstance(got, list) and len(got) == len(want) and all(same_value(g, w) for g, w in zip(got, want))
    return type(got) is type(want) and got == want


def plan_checks() -> list:
    """Every try of the course's run of PLAN in the kitchen: (step, which try, the scene after it). The drawer sticks
    once and the sponge slips twice, so there are 8 tries."""
    robot = kitchen()
    out = []
    for step in PLAN:
        worked = False
        for k in range(1, PLAN_TRIES + 1):
            scene = robot(step)
            out.append((step, k, scene))
            if missing(EXPECT[step], scene) == []:
                worked = True
                break
        if not worked:
            break
    return out


PICTURE_TEXT = {
    "en": {
        "pick_skill": {
            "title": "Your choice for the spill",
            "head": "The four skills of `SKILLS`: the course's choice in a ring, yours as a blue dot.",
            "none": "Your function gives no skill of `SKILLS` yet: your choice shows here when it does.",
            "thing": "Your function gives {got}, and the robot needs the name of one of the skills, such as `\"find a sponge\"`.",
            "same": "Your function picks `find a sponge`: 0.30 × 0.75 = 0.225, the highest product. The planner alone would pick `find a vacuum`, which the robot cannot do here.",
            "other": "Your function picks `{s}`, with a product of {p}. `find a sponge` has 0.225.",
        },
        "missing": {
            "title": "Your success detection",
            "head": "After every try of the plan in the kitchen, what your `missing` finds missing (blue), and the course's where it differs.",
            "none": "Your function gives no list yet: what it finds shows here when it does.",
            "same": "Your `missing` finds every gap: after the stuck drawer and the two slips of the sponge it lists what is missing, and after every step that worked, nothing.",
            "other": "Your `missing` differs from the course's after {n} of the 8 tries.",
            "try": "try {k}", "course": "course:",
        },
        "try_step": {
            "title": "Your plan in the kitchen",
            "head": "The plan of five steps with your `try_step`, at most 3 tries a step: every try of the robot as a square, filled when it worked; your number of tries in blue, the course's beside it.",
            "none": "Your function gives no number yet: the plan shows here when it does.",
            "same": "Your `try_step` takes the plan to the end: the drawer opens on the second try, the sponge stays in the gripper on the third, and every other step works the first time.",
            "other": "Your `try_step` gives {mine} for the steps it ran, and the course's gives {want}.",
            "odd": "Your `try_step` does not give a whole number of tries for each step.",
            "tries": "tries", "yours": "yours", "course": "course", "not_run": "not run",
        },
    },
    "nl": {
        "pick_skill": {
            "title": "Jouw keuze bij de gemorste drank",
            "head": "De vier skills van `SKILLS`: de keuze van de course in een ring, die van jou als blauwe stip.",
            "none": "Je functie geeft nog geen skill van `SKILLS`: je keuze verschijnt hier zodra je functie dat doet.",
            "thing": "Je functie geeft {got}, en de robot heeft de naam van één van de skills nodig, zoals `\"find a sponge\"`.",
            "same": "Je functie kiest `find a sponge`: 0,30 × 0,75 = 0,225, het hoogste product. De planner alleen zou `find a vacuum` kiezen, en de robot kan dat hier niet.",
            "other": "Je functie kiest `{s}`, met een product van {p}. `find a sponge` heeft 0,225.",
        },
        "missing": {
            "title": "Jouw succesdetectie",
            "head": "Na elke poging van het plan in de keuken: wat jouw `missing` mist (blauw), en dat van de course waar het verschilt.",
            "none": "Je functie geeft nog geen lijst: wat je functie vindt, verschijnt hier zodra je functie dat doet.",
            "same": "Je `missing` vindt elk gat: na de klemmende la en de twee keer dat de spons wegglipt, staat er wat ontbreekt, en na elke gelukte stap niets.",
            "other": "Je `missing` wijkt na {n} van de 8 pogingen af van de course.",
            "try": "poging {k}", "course": "course:",
        },
        "try_step": {
            "title": "Jouw plan in de keuken",
            "head": "Het plan van vijf stappen met jouw `try_step`, hooguit 3 pogingen per stap: elke poging van de robot als vierkantje, gevuld als de poging lukte; jouw aantal pogingen in blauw, dat van de course ernaast.",
            "none": "Je functie geeft nog geen getal: het plan verschijnt hier zodra je functie dat doet.",
            "same": "Je `try_step` brengt het plan tot het eind: de la gaat bij de tweede poging open, de spons blijft bij de derde in de grijper, en elke andere stap lukt meteen.",
            "other": "Je `try_step` geeft {mine} voor de uitgevoerde stappen, en de course geeft {want}.",
            "odd": "Je `try_step` geeft niet voor elke stap een heel aantal pogingen.",
            "tries": "pogingen", "yours": "jij", "course": "course", "not_run": "niet uitgevoerd",
        },
    },
}


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def pick_skill_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["pick_skill"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    got = _call(lambda: fn(list(SKILLS), list(USEFUL), list(CAN_DO)))
    if _failed(got):
        return _empty(w)
    if isinstance(got, bool) or not isinstance(got, (str, int)):
        return _empty(w)
    if not isinstance(got, str) or got not in SKILLS:
        return _empty(w, w["thing"].format(got=show_value(got)))
    k = SKILLS.index(got)
    if got == pick_skill(SKILLS, USEFUL, CAN_DO):
        text_ = w["same"]
    else:
        text_ = w["other"].format(s=got, p=num(USEFUL[k] * CAN_DO[k], lang, 4))
    body = _plot([skills_panel(lang, mine=got)], w["head"], lang, height=240)
    return yours.figure(w["title"], _note(w["head"]) + body + _note(text_), alt=w["head"])


def _code_html(v, role: str = "ink") -> str:
    return f'<code style="color:var(--ea-{role})">{html.escape(_code(v))}</code>'


def missing_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["missing"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    checks = plan_checks()
    got = _call(lambda: [fn(list(EXPECT[step]), list(scene)) for step, _, scene in checks])
    if _failed(got) or not isinstance(got, list) or not all(isinstance(g, list) for g in got):
        return _empty(w)
    rows, differ = [], 0
    for (step, k, scene), mine in zip(checks, got):
        want = missing(EXPECT[step], scene)
        same = same_value(mine, want)
        differ += not same
        extra = "" if same else f' <span style="color:var(--ea-ink-3)">{w["course"]}</span> {_code_html(want, "ink-3")}'
        rows.append(f'<div style="margin:0.15rem 0"><code>{html.escape(step)}</code> '
                    f'<span style="color:var(--ea-ink-3)">{w["try"].format(k=k)}</span><br>'
                    f'{_code_html(mine, "pred")}{extra}</div>')
    body = (f'<div style="font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);max-width:330px">'
            + "".join(rows) + "</div>")
    text_ = w["other"].format(n=differ) if differ else w["same"]
    return yours.figure(w["title"], _note(w["head"]) + body + _note(text_), alt=w["head"])


def _tries_number(n) -> bool:
    """A number of tries the picture can write: a whole number from -999 to 999, and not True or False."""
    return isinstance(n, int) and not isinstance(n, bool) and -999 <= n <= 999


def _plan_svg(spans: list, w: dict) -> str:
    """One row per step of PLAN: its tries as squares, filled when the try worked; the learner's number of tries and
    the course's. Steps after a step that did not work are not run."""
    want = run_plan(PLAN, kitchen(), PLAN_TRIES)
    top, row, x0, size = 30.0, 26.0, 136.0, 13.0
    mine_x, course_x = 262, 306
    out = [_text(x0, 16, w["tries"], 11, "ink-3"), _text(mine_x, 16, w["yours"], 11, "ink-3", "middle"),
           _text(course_x, 16, w["course"], 11, "ink-3", "middle")]
    for j, step in enumerate(PLAN):
        y = top + j * row
        ran = j < len(spans)
        out.append(_text(4, y + 10, step, 11, "ink" if ran else "ink-3", code=True))
        if j < len(want):
            out.append(_text(course_x, y + 10, str(want[j]), 12, "ink-3", "middle"))
        if not ran:
            out.append(_text(x0, y + 10, w["not_run"], 11, "ink-3"))
            continue
        _, calls, n = spans[j]
        for c, (_, worked) in enumerate(calls[:5]):
            x = x0 + c * (size + 4)
            fill = "var(--ea-ink)" if worked else "none"
            stroke = "ink" if worked else "ink-3"
            out.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2" style="fill:{fill};'
                       f'stroke:var(--ea-{stroke});stroke-width:1.6"/>')
        if len(calls) > 5:
            out.append(_text(x0 + 5 * (size + 4), y + 10, "…", 11, "ink-3"))
        shown = str(n) if _tries_number(n) else "?"
        out.append(_text(mine_x, y + 10, shown, 12, "pred", "middle", "600"))
    return _svg(330, top + len(PLAN) * row, w["head"], "".join(out))


def try_step_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["try_step"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    robot = kitchen()
    spans = []

    def counted(step, do, tries):
        before = len(robot.calls)
        n = fn(step, do, tries)
        spans.append((step, robot.calls[before:], n))
        return n

    got = _call(lambda: run_plan(PLAN, robot, PLAN_TRIES, counted))
    if _failed(got) or not spans:
        return _empty(w)
    want = run_plan(PLAN, kitchen(), PLAN_TRIES)
    mine = [n for _, _, n in spans]
    if same_value(mine, want):
        text_ = w["same"]
    elif all(_tries_number(n) for n in mine):
        text_ = w["other"].format(mine=show_value(mine), want=show_value(want))
    else:
        text_ = w["odd"]
    return yours.figure(w["title"], _note(w["head"]) + _plan_svg(spans, w) + _note(text_), alt=w["head"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["pick_skill", "missing", "try_step", "no-check"]

_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _short(v) -> str:
    """A number as Python writes it, a float rounded to seven decimals: 2, 0.225, 0.0225."""
    if isinstance(v, int):
        out = str(v)
        return out if len(out) <= 20 else out[:20] + "…"
    out = repr(round(v, 7) + 0.0) if abs(v) < 1e15 else f"{v:g}"
    return "0.0" if out == "-0.0" else out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it: strings with double quotes, numbers rounded to seven decimals."""
    if depth > 4:
        return "…"
    if isinstance(v, Named):
        return v.name
    if isinstance(v, str):
        out = '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
        return out if len(out) <= 60 else out[:60] + "…"
    if isinstance(v, bool) or v is None:
        return "None" if v is None else repr(bool(v))
    if isinstance(v, int):
        return _short(v)
    if isinstance(v, float):
        return _short(v) if math.isfinite(v) else repr(v)
    if isinstance(v, tuple):
        inner = ", ".join(_code(x, depth + 1) for x in v[:8])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, list):
        return "[" + ", ".join(_code(x, depth + 1) for x in v[:6]) + (", …" if len(v) > 6 else "") + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `"find a sponge"`, `["floor dry"]`, `2`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _robot_called(e) -> bool:
    """The robot itself where a list of facts belongs: `fact not in scene` with the robot as `scene`."""
    return isinstance(e, TypeError) and "'Robot'" in str(e) and "iterable" in str(e)


# exercise 1: pick_skill, the spill of SayCan first
PICK_CASES = [(SKILLS, USEFUL, CAN_DO), (["wipe", "rinse"], [0.5, 0.25], [0.5, 1.0]), (["done"], [1.0], [1.0]),
              (["grab", "push"], [0.5, 0.45], [0.9, 0.4]),
              (["find a cup", "find a mug", "done"], [0.2, 0.7, 0.1], [0.9, 0.2, 1.0]),
              (["open", "pull", "push"], [0.3, 0.3, 0.4], [0.2, 0.9, 0.5])]
_P_START = ("def pick_skill(skills, useful, can_do):\n"
            "    # useful: how useful the planner finds each skill; can_do: how likely the robot can do it here\n"
            "    best = 0\n"
            "    for i in range(len(skills)):\n"
            "        if ... > useful[best] * can_do[best]:\n"
            "            best = i\n"
            "    return ...\n")


def _p(score: str = "useful[i] * can_do[i]", out: str = "skills[best]") -> str:
    text_ = _P_START.replace("        if ... > ", f"        if {score} > ", 1)
    return text_.replace("    return ...\n", f"    return {out}\n", 1)


_P = _p()
_P_USEFUL = _p(score="useful[i]")
_P_CAN_DO = _p(score="can_do[i]")
_P_SUM = _p(score="useful[i] + can_do[i]")
_P_INDEX = _p(out="best")
_P_SCORE = _p(out="useful[best] * can_do[best]")

# exercise 2: missing, the facts of a wipe that did not work first
AFTER = Named(["robot at spill", "holding sponge", "spill on floor"], "AFTER")
MISSING_CASES = [(Named(EXPECT["wipe the spill"], 'EXPECT["wipe the spill"]'), AFTER),
                 (["holding sponge"], ["robot at drawer", "holding sponge"]), ([], ["robot at counter"]),
                 (["robot at drawer", "drawer open"], ["robot at drawer", "drawer closed"]),
                 (["robot at spill", "holding sponge", "floor dry"], ["robot at drawer"]), (["floor dry"], [])]
_M_START = ("def missing(expected, scene):\n"
            "    # expected: the facts the step should make true; scene: the facts the robot sees now\n"
            "    gaps = []\n"
            "    for fact in expected:\n"
            "        if ...:\n"
            "            gaps.append(...)\n"
            "    return gaps\n")


def _m(test: str = "fact not in scene", add: str = "fact") -> str:
    text_ = _M_START.replace("        if ...:\n", f"        if {test}:\n", 1)
    return text_.replace("            gaps.append(...)\n", f"            gaps.append({add})\n", 1)


_M = _m()
_M_IN = _m(test="fact in scene")
_M_OWN = _m(test="fact not in expected")
_M_SCENE = _m(add="scene")
_M_ALL = _m(add="expected")

# exercise 3: try_step, a robot whose gripper slips once first
STEP_CASES = [("pick up the sponge", Robot("slips_once", AT_DRAWER, {"pick up the sponge": 1}), 3),
              ("pick up the sponge", Robot("steady", AT_DRAWER), 3),
              ("pick up the sponge", Robot("slips_always", AT_DRAWER, {"pick up the sponge": 99}), 3),
              ("pick up the sponge", Robot("slips_once", AT_DRAWER, {"pick up the sponge": 1}), 1),
              ("open the drawer", Robot("slips_twice", CLOSED_AT_DRAWER, {"open the drawer": 2}), 5),
              ("wipe the spill", Robot("empty_handed", EMPTY_AT_SPILL), 4),
              ("go to the spill", Robot("steady", AT_DRAWER), 2)]
_S_START = ("def try_step(step, do, tries):\n"
            "    # step: the name of a skill; do: the robot, do(step) runs the skill and gives the scene after it\n"
            "    for attempt in range(1, tries + 1):\n"
            "        scene = ...\n"
            "        if missing(EXPECT[step], scene) == []:\n"
            "            return ...\n"
            "    return 0\n")


def _s(scene: str = "do(step)", out: str = "attempt") -> str:
    text_ = _S_START.replace("        scene = ...\n", f"        scene = {scene}\n", 1)
    return text_.replace("            return ...\n", f"            return {out}\n", 1)


_S = _s()
_S_TRUST = _s(out="1")
_S_TRIES = _s(out="tries")
_S_STEP = _s(scene="step")
_S_SCENE = _s(out="scene")

EXERCISES = {
    "pick_skill": FunctionBox(
        name="pick_skill",
        picture=pick_skill_picture,
        function="pick_skill",
        names={},
        start=_P_START,
        solution=_P,
        show=show_value,
        compare=same_value,
        visible=PICK_CASES[:1],
        hidden=PICK_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("useful-only", wrong=_P_USEFUL,
                    en="`{call}` gives {got}, and it should give {want}: your comparison looks only at how useful the planner finds skill `i`, and not at whether the robot can do it here. Which number says how likely the robot can do skill `i`, and what does SayCan do with the two numbers?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijking kijkt alleen naar hoe nuttig de planner skill `i` vindt, en niet of de robot skill `i` hier kan uitvoeren. Welk getal zegt hoe waarschijnlijk de robot skill `i` kan uitvoeren, en wat doet SayCan met de twee getallen?"),
            Mistake("can-do-only", wrong=_P_CAN_DO,
                    en="`{call}` gives {got}, and it should give {want}: your comparison looks only at whether the robot can do skill `i`, and `done` it can always do. How useful the planner finds a skill counts too: what does SayCan do with the two numbers?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijking kijkt alleen of de robot skill `i` kan uitvoeren, en `done` kan de robot altijd. Ook telt mee hoe nuttig de planner een skill vindt: wat doet SayCan met de twee getallen?"),
            Mistake("sum", wrong=_P_SUM,
                    en="`{call}` gives {got}, and it should give {want}: you add `useful[i]` and `can_do[i]`, and the line compares with a product, `useful[best] * can_do[best]`. A skill the robot cannot do here should score close to 0: which operation gives that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt `useful[i]` en `can_do[i]` op, en de regel vergelijkt met een product, `useful[best] * can_do[best]`. Bij een skill buiten het bereik van de robot hoort een score dicht bij 0: welke rekensom geeft dat?"),
            Mistake("index", wrong=_P_INDEX,
                    en="`{call}` gives {got}, and it should give {want}: `best` is the place of the skill in the list. The robot needs its name: which list holds the names?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `best` is de plek van de skill in de lijst. De robot heeft de naam nodig: welke lijst bevat de namen?"),
            Mistake("score", wrong=_P_SCORE,
                    en="`{call}` gives {got}, and it should give {want}: that is the score of the best skill. The robot needs to know which skill to run: what is its name in `skills`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de score van de beste skill. De robot moet weten welke skill uit te voeren: wat is de naam in `skills`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the score of skill `i`, and what the function gives back.",
                      "nl": "Vervang de twee keer `...`: de score van skill `i`, en wat de functie teruggeeft."},
            "arguments": {"en": "The check calls `{call}`, with a list of skills and two lists of numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(skills, useful, can_do)`?",
                          "nl": "De check roept `{call}` aan, met een lijst skills en twee lijsten getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(skills, useful, can_do)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the score of skill `i` equal to `useful[i] * can_do[i]`, and does your function give back `skills[best]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de score van skill `i` gelijk aan `useful[i] * can_do[i]`, en geeft je functie `skills[best]` terug?"},
            "almost": {"en": "Right for the spill. But `{call}` gives {got}, and it should give {want}. Does your function use the `skills`, `useful` and `can_do` it gets?",
                       "nl": "Goed voor de gemorste drank. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `skills`, `useful` en `can_do` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give the name of a skill. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet de naam van een skill zijn. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right: `find a sponge` scores 0.30 × 0.75 = 0.225, more than `go to the table` with 0.12 and `done` with 0.10. `find a vacuum`, the planner's favorite, scores 0.0225: the robot sees no vacuum here. The check also tried a tie, where the first skill wins, and four other lists of skills.",
                        "nl": "Goed: `find a sponge` scoort 0,30 × 0,75 = 0,225, meer dan `go to the table` met 0,12 en `done` met 0,10. `find a vacuum`, de favoriet van de planner, komt op 0,0225: de robot ziet hier geen stofzuiger. De check probeerde ook een gelijke stand, waarbij de eerste skill wint, en vier andere lijsten skills."},
        },
    ),
    "missing": FunctionBox(
        name="missing",
        picture=missing_picture,
        function="missing",
        names={},
        start=_M_START,
        solution=_M,
        show=show_value,
        compare=same_value,
        visible=MISSING_CASES[:1],
        hidden=MISSING_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("in", wrong=_M_IN,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the facts that are in the scene, what already worked. Success detection looks for what is missing: which test is true for a fact the scene lacks?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de feiten in de scène, wat al gelukt is. Succesdetectie zoekt wat ontbreekt: welke test is waar voor een feit buiten de scène?"),
            Mistake("own", wrong=_M_OWN,
                    en="`{call}` gives {got}, and it should give {want}: you look for `fact` in `expected`, where every `fact` comes from. Where should a fact be after the step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je zoekt `fact` in `expected`, waar elke `fact` vandaan komt. Waar hoort een feit na de stap te staan?"),
            Mistake("scene", wrong=_M_SCENE,
                    en="`{call}` gives {got}, and it should give {want}: you add the whole `scene` for every missing fact. Which name holds the one fact that is missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voegt voor elk ontbrekend feit de hele `scene` toe. Welke naam bevat het ene feit dat ontbreekt?"),
            Mistake("expected", wrong=_M_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you add the whole list `expected` for every missing fact. Which name holds the one fact that is missing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voegt voor elk ontbrekend feit de hele lijst `expected` toe. Welke naam bevat het ene feit dat ontbreekt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test for a fact that is missing, and what goes into `gaps`.",
                      "nl": "Vervang de twee keer `...`: de test voor een feit dat ontbreekt, en wat er in `gaps` komt."},
            "arguments": {"en": "The check calls `{call}`, with two lists of facts, and the `def` line of your function has another number of names between its parentheses. Can you keep `(expected, scene)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten feiten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(expected, scene)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you test with `fact not in scene`, and add `fact` to `gaps`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Test je met `fact not in scene`, en voeg je `fact` toe aan `gaps`?"},
            "almost": {"en": "Right for `AFTER`. But `{call}` gives {got}, and it should give {want}. Does your function use the `expected` and `scene` it gets?",
                       "nl": "Goed voor `AFTER`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `expected` en `scene` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of facts. Does it still end with `return gaps`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst feiten zijn. Eindigt je functie nog met `return gaps`?"},
            "correct": {"en": "Right: after the try, the robot holds the sponge, but `\"floor dry\"` is not in the scene, so the step did not work. The check also tried an empty list of facts, a scene with every fact in it, and a scene with none of them.",
                        "nl": "Goed: na de poging houdt de robot de spons vast, maar `\"floor dry\"` staat niet in de scène: de stap is niet gelukt. De check probeerde ook een lege lijst feiten, een scène met alle feiten erin, en een scène zonder één ervan."},
        },
    ),
    "try_step": FunctionBox(
        name="try_step",
        picture=try_step_picture,
        function="try_step",
        names={"missing": missing, "EXPECT": EXPECT},
        start=_S_START,
        solution=_S,
        show=show_value,
        compare=same_value,
        visible=STEP_CASES[:1],
        hidden=STEP_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-call", error=_robot_called,
                    en="With `{call}`, your function stops: `scene` is the robot `do` itself, and not what the robot gives back. How do you let the robot run `step`?",
                    nl="Met `{call}` stopt je functie: `scene` is de robot `do` zelf, en niet wat de robot teruggeeft. Hoe laat je de robot `step` uitvoeren?"),
            Mistake("trust", wrong=_S_TRUST,
                    en="`{call}` gives {got}, and it should give {want}: your function gives 1 as soon as the step works, even when that took more tries. Which name counts the tries?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft 1 zodra de stap lukt, ook als dat meer pogingen kostte. Welke naam telt de pogingen?"),
            Mistake("tries", wrong=_S_TRIES,
                    en="`{call}` gives {got}, and it should give {want}: you give back `tries`, the most tries the step may take, and the step worked sooner. Which name counts the tries so far?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft `tries` terug, het grootste aantal pogingen, en de stap lukte eerder. Welke naam telt de pogingen tot nu toe?"),
            Mistake("step", wrong=_S_STEP,
                    en="`{call}` gives {got}, and it should give {want}: your `scene` is the name of the step. The robot never runs it, and success detection finds every fact missing. What gives the scene after the robot runs `step`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `scene` is de naam van de stap. De robot voert de stap nooit uit, en succesdetectie mist elk feit. Wat geeft de scène nadat de robot `step` uitvoert?"),
            Mistake("scene", wrong=_S_SCENE,
                    en="`{call}` gives {got}, and it should give {want}: you give back the scene, and `try_step` should say how many tries the step took. Which name counts them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft de scène terug, en `try_step` hoort te zeggen hoeveel pogingen de stap kostte. Welke naam telt de pogingen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the scene after one try of the robot, and what the function gives back when the step worked.",
                      "nl": "Vervang de twee keer `...`: de scène na één poging van de robot, en wat de functie teruggeeft als de stap gelukt is."},
            "arguments": {"en": "The check calls `{call}`, with a step, a robot and a number of tries, and the `def` line of your function has another number of names between its parentheses. Can you keep `(step, do, tries)`?",
                          "nl": "De check roept `{call}` aan, met een stap, een robot en een aantal pogingen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(step, do, tries)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `scene` equal to `do(step)`, and does your function give back `attempt` as soon as nothing is missing?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `scene` gelijk aan `do(step)`, en geeft je functie `attempt` terug zodra er niets ontbreekt?"},
            "almost": {"en": "Right for `slips_once`. But `{call}` gives {got}, and it should give {want}. Does your function use the `step`, `do` and `tries` it gets?",
                       "nl": "Goed voor `slips_once`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `step`, `do` en `tries` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number of tries. Does it still end with `return 0`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een aantal pogingen zijn. Eindigt je functie nog met `return 0`?"},
            "correct": {"en": "Right: the sponge slips on the first try, success detection finds `\"holding sponge\"` missing, and the second try works: 2. The check also tried a robot that never slips, one that always slips, a single try, a drawer that sticks twice, and a spill the robot cannot wipe without a sponge in its gripper: 0, however many tries.",
                        "nl": "Goed: de spons glipt bij de eerste poging weg, succesdetectie mist `\"holding sponge\"`, en de tweede poging lukt: 2. De check probeerde ook een robot zonder uitglijders, een robot met alleen uitglijders, één enkele poging, een la met twee keer haperen, en een plas zonder spons in de grijper: 0, hoeveel pogingen ook."},
        },
    ),
}

CASES = [
    ("pick_skill", _P_START, "empty", None),
    ("pick_skill", _P, "correct", None),
    ("pick_skill", _P_USEFUL, "wrong", "useful-only"),
    ("pick_skill", _P_CAN_DO, "wrong", "can-do-only"),
    ("pick_skill", _P_SUM, "wrong", "sum"),
    ("pick_skill", _P_INDEX, "wrong", "index"),
    ("pick_skill", _P_SCORE, "wrong", "score"),
    ("pick_skill", _p(out="..."), "wrong", "dots-left"),
    ("pick_skill", "def pick_skill(skills, useful, can_do):\n"
                   "    scores = [u * c for u, c in zip(useful, can_do)]\n"
                   "    return skills[scores.index(max(scores))]\n", "correct", None),
    ("pick_skill", "def pick_skill(skills, useful, can_do):\n    return \"find a sponge\"\n", "almost", None),
    ("missing", _M_START, "empty", None),
    ("missing", _M, "correct", None),
    ("missing", _M_IN, "wrong", "in"),
    ("missing", _M_OWN, "wrong", "own"),
    ("missing", _M_SCENE, "wrong", "scene"),
    ("missing", _M_ALL, "wrong", "expected"),
    ("missing", _m(add="..."), "wrong", "dots-left"),
    ("missing", "def missing(expected, scene):\n    return [f for f in expected if f not in scene]\n", "correct", None),
    ("missing", "def missing(expected, scene):\n    return [\"floor dry\"]\n", "almost", None),
    ("try_step", _S_START, "empty", None),
    ("try_step", _S, "correct", None),
    ("try_step", _S_TRUST, "wrong", "trust"),
    ("try_step", _S_TRIES, "wrong", "tries"),
    ("try_step", _S_STEP, "wrong", "step"),
    ("try_step", _S_SCENE, "wrong", "scene"),
    ("try_step", _s(scene="do"), "error", "no-call"),
    ("try_step", _s(out="..."), "wrong", "dots-left"),
    ("try_step", "def try_step(step, do, tries):\n"
                 "    for attempt in range(tries):\n"
                 "        if missing(EXPECT[step], do(step)) == []:\n"
                 "            return attempt + 1\n"
                 "    return 0\n", "correct", None),
    ("try_step", "def try_step(step, do, tries):\n    return 2\n", "almost", None),
]
