# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-learning-from-demonstration: a robot arm learns one movement from three recordings of a
person who moves it by hand. The recordings differ in speed, so the lesson first puts each one on the same clock: n
points, evenly spread from its first frame to its last, with a straight line between two frames (align). Then it takes
the mean of the lined-up recordings, point by point (average). The mean becomes a movement primitive: stretched away
from its start, it reaches a new goal in the same time (reach). The figures of the idea, the slider over the new goal,
and the pictures of the learner's work. Nothing here is random: every run gives the same."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as QUICK or MEAN. The learner's code gets a plain
    copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


# --- the three recordings ----------------------------------------------------------------------------------------------

START = 20.0         # the arm starts at 20 degrees
END = 80.0           # and the person moves it to about 80 degrees
PER_SECOND = 10      # the recording keeps 10 angles per second: one per frame


def _smooth(s: float) -> float:
    """From 0 to 1 the way a person moves a hand: slow at the start, fastest halfway, slow at the end."""
    return 10 * s ** 3 - 15 * s ** 4 + 6 * s ** 5


def _recording(seconds: float, end: float, wiggle: float, shift: float) -> list:
    n = round(seconds * PER_SECOND) + 1
    out = []
    for k in range(n):
        s = k / (n - 1)
        y = START + (end - START) * _smooth(s) + wiggle * math.sin(3 * math.pi * s + shift) * math.sin(math.pi * s)
        out.append(round(y, 1) + 0.0)
    return out


QUICK = Named(_recording(1.5, 79.0, 1.2, 0.3), "QUICK")     # 1.5 s: 16 angles
STEADY = Named(_recording(2.0, 81.0, -1.0, 1.1), "STEADY")  # 2.0 s: 21 angles
SLOW = Named(_recording(2.4, 80.0, 0.8, 2.0), "SLOW")       # 2.4 s: 25 angles
DEMOS = Named([QUICK, STEADY, SLOW], "DEMOS")
NAMES = {"QUICK": QUICK, "STEADY": STEADY, "SLOW": SLOW}
N = 21               # the movement the robot keeps: 21 points, 2 s at 10 per second
SECONDS = 2.0
NEW_GOAL = 110       # the new goal of the exercise, in degrees
LIMIT = 90.0         # the top speed of the motor in the slider, in degrees per second


def align(demo, n):
    """n points of a recording, evenly spread from its first frame to its last; between two frames, on the straight line
    from one to the other."""
    points = []
    for k in range(n):
        t = k * (len(demo) - 1) / (n - 1)
        i = min(int(t), len(demo) - 2)
        points.append(demo[i] + (t - i) * (demo[i + 1] - demo[i]))
    return points


def average(demos, n):
    """The recordings put on one clock of n points, and then the mean at each point."""
    lined = []
    for demo in demos:
        lined.append(align(demo, n))
    mean = []
    for k in range(n):
        total = 0
        for points in lined:
            total = total + points[k]
        mean.append(total / len(lined))
    return mean


def reach(path, goal):
    """The movement stretched away from its start, so it ends at goal: every angle keeps its place between start and
    end."""
    start = path[0]
    scale = (goal - start) / (path[-1] - start)
    moved = []
    for y in path:
        moved.append(start + (y - start) * scale)
    return moved


MEAN = Named(average(DEMOS, N), "MEAN")   # the movement the robot keeps


def top_speed(path, seconds: float = SECONDS) -> float:
    """The largest change between two points, in degrees per second, for a movement of the given length in time."""
    per = seconds / (len(path) - 1)
    return max(abs(b - a) / per for a, b in zip(path, path[1:]))


def tick_by_tick(demos) -> list:
    """The mean of the recordings frame by frame, as long as every recording has an angle: no common clock."""
    n = min(len(d) for d in demos)
    return [sum(d[k] for d in demos) / len(demos) for k in range(n)]


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    lined = [align(d, N) for d in DEMOS]
    stretched = reach(MEAN, NEW_GOAL)
    under = [g for g in GOALS if top_speed(reach(MEAN, g)) <= LIMIT]
    return {"frames": [len(d) for d in DEMOS], "seconds": [(len(d) - 1) / PER_SECOND for d in DEMOS],
            "at_half_second": [d[5] for d in DEMOS], "at_quarter": [p[5] for p in lined],
            "tick_by_tick_end": tick_by_tick(DEMOS)[-1], "at_tick_15": [d[15] for d in DEMOS],
            "mean_end": MEAN[-1], "mean_half": MEAN[10], "mean_speed": top_speed(MEAN),
            "scale": (NEW_GOAL - START) / (MEAN[-1] - START), "new_speed": top_speed(stretched),
            "largest_goal": max(under), "next_speed": top_speed(reach(MEAN, max(under) + 10)),
            "quick_half": align(QUICK, N)[10]}


def example_lines() -> list:
    """What the worked example prints: for each recording its number of angles, its seconds and the frame where a
    quarter of the movement falls; then the quick recording at that place, between frame 3 and frame 4."""
    out = [f"{n} {(n - 1) / 10} {0.25 * (n - 1)}" for n in (16, 21, 25)]
    a, b = QUICK[3], QUICK[4]
    return out + [f"{round(a + 0.75 * (b - a), 1)}"]


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 1) -> str:
    """A number for the text, rounded without trailing zeros: 48.4, 110, 1.5; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _title(text_: str) -> str:
    return (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">'
            f'{html.escape(text_)}</div>')


def _plot(panels: list, alt: str, lang: str, height: int = 230) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _times(path, seconds: float = SECONDS) -> list:
    return [seconds * k / (len(path) - 1) for k in range(len(path))]


def _phases(path) -> list:
    return [k / (len(path) - 1) for k in range(len(path))]


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {
        "takes": "Three recordings, three speeds",
        "alt_takes": "The angle of the arm over time in three recordings of the same movement, from 20 to about 80 degrees: the quick one takes 1.5 s, the steady one 2.0 s, the slow one 2.4 s. At 0.5 s the three are at 32, 27 and 24 degrees.",
        "key_takes": "Three recordings of the same movement, 10 angles per second, each ending at a circle. At 0.5 s (the dots), the three are at 32°, 27° and 24°: each at another moment of the movement.",
        "labels": ("1.5 s", "2.0 s", "2.4 s"),
        "x_time": "time (s)", "y": "angle (°)",
        "lined": "On one clock",
        "alt_lined": "The same three recordings, each as 21 points from the start of the movement (0) to its end (1), drawn thin, with their mean drawn thick. At a quarter of the way, all three are near 26 degrees.",
        "key_lined": "The same three recordings on one clock, from the start (0) to the end (1) of the movement, each as 21 points. Thin: the recordings. Thick: their mean, the movement the robot keeps. At a quarter of the way (the dots), all three are near 26°.",
        "x_part": "part of the movement",
    },
    "nl": {
        "takes": "Drie opnames, drie snelheden",
        "alt_takes": "De hoek van de arm in de tijd in drie opnames van dezelfde beweging, van 20 tot ongeveer 80 graden: de snelle duurt 1,5 s, de rustige 2,0 s, de langzame 2,4 s. Op 0,5 s staan de drie op 32, 27 en 24 graden.",
        "key_takes": "Drie opnames van dezelfde beweging, 10 hoeken per seconde, elk met een rondje aan het eind. Op 0,5 s (de stippen) staan de drie op 32°, 27° en 24°: elk op een ander moment van de beweging.",
        "labels": ("1,5 s", "2,0 s", "2,4 s"),
        "x_time": "tijd (s)", "y": "hoek (°)",
        "lined": "Op één klok",
        "alt_lined": "Dezelfde drie opnames, elk als 21 punten van het begin van de beweging (0) tot het eind (1), dun getekend, met het gemiddelde dik. Op een kwart van de weg staan alle drie rond 26 graden.",
        "key_lined": "Dezelfde drie opnames op één klok, van het begin (0) tot het eind (1) van de beweging, elk als 21 punten. Dun: de opnames. Dik: het gemiddelde, de beweging om te bewaren. Op een kwart van de weg (de stippen) staan alle drie rond 26°.",
        "x_part": "deel van de beweging",
    },
}

_STYLES = (("ink", 2.0, False), ("ink-2", 2.0, False), ("ink-3", 2.0, True))


def takes_html(lang: str) -> str:
    """The three recordings over time, each with its own length."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    p = chart.Panel((0, 2.6), (10, 100), xlabel=w["x_time"], ylabel=w["y"], xticks=[0, 0.5, 1, 1.5, 2, 2.5],
                    yticks=[20, 50, 80])
    p.line([0.5, 0.5], [10, 100], "axis", 1.0)
    for demo, (role, width, dashed), label in zip(DEMOS, _STYLES, w["labels"]):
        ts = [k / PER_SECOND for k in range(len(demo))]
        p.line(ts, list(demo), role, width, dashed=dashed)
        p.points([0.5], [demo[5]], role, 4.0)
        p.points([ts[-1]], [demo[-1]], role, 3.4, hollow=True)
        p.text(ts[-1], 91, label, role, anchor="middle", halo=True)
    return _title(w["takes"]) + _plot([p], w["alt_takes"], lang, 220) + _note(w["key_takes"])


def lined_html(lang: str) -> str:
    """The three recordings on one clock of 21 points, with their mean."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    p = chart.Panel((0, 1), (10, 90), xlabel=w["x_part"], ylabel=w["y"], xticks=[0, 0.25, 0.5, 0.75, 1],
                    yticks=[20, 50, 80])
    p.line([0.25, 0.25], [10, 90], "axis", 1.0)
    for demo in DEMOS:
        points = align(demo, N)
        p.line(_phases(points), points, "ink-3", 1.4)
        p.points([0.25], [points[5]], "ink-3", 3.6)
    p.line(_phases(MEAN), list(MEAN), "ink", 2.6)
    return _title(w["lined"]) + _plot([p], w["alt_lined"], lang, 220) + _note(w["key_lined"])


# --- the slider: the new goal ------------------------------------------------------------------------------------------

GOALS = tuple(range(30, 151, 10))   # the stops of the slider, in degrees
GOAL = 80                           # where the slider starts: the goal the person showed

EXPLORE_TEXT = {
    "en": {"title": "Stretched toward a goal of {goal}°", "x": "time (s)", "y": "angle (°)",
           "alt": "The movement the robot learned, from 20 to 80 degrees in 2 seconds, dashed, and the same movement stretched toward a goal of {goal} degrees, solid.",
           "key": "Dashed: the movement the robot learned, from 20° to 80°. Solid: stretched toward the goal, in the same 2 s.",
           "same": "**Goal 80°**: the movement the robot learned itself, with a top speed of {speed}° per second, under the motor's 90.",
           "said": "**Goal {goal}°**: {scale} times as far from 20° as the movement the robot learned, with a top speed of {speed}° per second, under the motor's 90.",
           "over": "**Goal {goal}°**: {scale} times as far from 20° as the movement the robot learned, with a top speed of {speed}° per second: faster than the motor's 90, so this arm cannot follow it in 2 s."},
    "nl": {"title": "Uitgerekt naar een doel van {goal}°", "x": "tijd (s)", "y": "hoek (°)",
           "alt": "De geleerde beweging, van 20 naar 80 graden in 2 seconden, gestreept, en dezelfde beweging uitgerekt naar een doel van {goal} graden, doorgetrokken.",
           "key": "Gestreept: de geleerde beweging, van 20° naar 80°. Doorgetrokken: uitgerekt naar het doel, in dezelfde 2 s.",
           "same": "**Doel 80°**: precies de geleerde beweging, met een topsnelheid van {speed}° per seconde, onder de 90 van de motor.",
           "said": "**Doel {goal}°**: {scale} keer zo ver van 20° als de geleerde beweging, met een topsnelheid van {speed}° per seconde, onder de 90 van de motor.",
           "over": "**Doel {goal}°**: {scale} keer zo ver van 20° als de geleerde beweging, met een topsnelheid van {speed}° per seconde: sneller dan de 90 van de motor, en deze arm kan de beweging in 2 s niet volgen."},
}


def _stop(goal) -> int:
    try:
        goal = float(goal)
    except (TypeError, ValueError, OverflowError):
        goal = GOAL
    if not math.isfinite(goal):
        goal = GOAL
    return min(GOALS, key=lambda v: abs(v - goal))


def goal_said(goal, lang: str) -> str:
    goal = _stop(goal)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    path = reach(MEAN, goal)
    speed = top_speed(path)
    args = {"goal": goal, "scale": num((goal - START) / (MEAN[-1] - START), lang, 2), "speed": num(speed, lang, 1)}
    key = "same" if goal == GOAL else "said" if speed <= LIMIT else "over"
    return w[key].format(**args)


def goal_frame(goal, lang: str) -> tuple:
    """The learned movement dashed and the stretched one solid: (the figure, what it says)."""
    goal = _stop(goal)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    p = chart.Panel((0, SECONDS), (0, 160), title=w["title"].format(goal=goal), xlabel=w["x"], ylabel=w["y"],
                    xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 40, 80, 120, 160])
    p.line([0, SECONDS], [goal, goal], "axis", 1.0)
    p.line(_times(MEAN), list(MEAN), "ink-3", 2.0, dashed=True)
    path = reach(MEAN, goal)
    p.line(_times(path), path, "ink", 2.2)
    body = _plot([p], w["alt"].format(goal=goal), lang) + _note(w["key"])
    return body, goal_said(goal, lang)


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


def _number(v):
    """v as a finite float, or None; True and False are not numbers here."""
    if isinstance(v, bool):
        return None
    try:
        out = float(v)
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) else None


def as_angles(v):
    """v as a list of finite floats, or None: a list or a tuple of numbers."""
    if not isinstance(v, (list, tuple)) or len(v) > 100000:
        return None
    out = [_number(x) for x in v]
    return None if any(x is None for x in out) else out


def same_angles(got, want) -> bool:
    """The same angles, point by point, within a billionth of a degree."""
    g, w = as_angles(got), as_angles(want)
    return (g is not None and w is not None and len(g) == len(w)
            and all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9) for a, b in zip(g, w)))


def _clipped(values, lo: float, hi: float) -> list:
    return [min(max(v, lo - 5), hi + 5) for v in values]


def _differ(mine: list, want: list) -> tuple:
    """How many points differ, and by how much at most."""
    diff = [abs(a - b) for a, b in zip(mine, want)]
    return sum(d > 1e-9 for d in diff), max(diff)


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "align": {
            "title": "Your points",
            "head": "The quick recording of 16 angles as dots, the course's 21 points on a line, and your points in blue, from the start (0) to the end (1) of the movement.",
            "x": "part of the movement", "y": "angle (°)",
            "none": "Your function gives no list of numbers yet: your points show here when it does.",
            "same": "Your 21 points lie on the quick recording. Point 10, halfway, is {half}°: halfway between frame 7 ({a}°) and frame 8 ({b}°).",
            "length": "Your list has {n} points, and the call asks for 21.",
            "other": "Your points differ from the course's at {n} of the 21 points, by up to {big}°.",
            "last": "Your last point is {last}°, and the recording ends at {end}°.",
        },
        "average": {
            "title": "Your average",
            "head": "The three recordings on one clock, thin; the course's average solid, and yours in blue.",
            "x": "part of the movement", "y": "angle (°)",
            "none": "Your function gives no list of numbers yet: your average shows here when it does.",
            "same": "Your average is the course's: from {first}° to {last}°, and {half}° halfway. The wiggles of the three hands have mostly gone.",
            "length": "Your list has {n} points, and the call asks for 21.",
            "other": "Your average differs from the course's at {n} of the 21 points, by up to {big}°.",
        },
        "reach": {
            "title": "Your movement",
            "head": "The movement the robot learned dashed, the course's stretch toward 110° solid, and yours in blue. The thin line is the goal.",
            "x": "time (s)", "y": "angle (°)",
            "none": "Your function gives no list of numbers yet: your movement shows here when it does.",
            "same": "Your movement starts at 20° and ends at 110°: {scale} times as far from the start as the learned one, in the same 2 s, with a top speed of {speed}° per second.",
            "length": "Your list has {n} angles, and the movement has 21.",
            "start": "Your movement starts at {first}°, and the arm stands at 20°: stretching keeps the start where it is.",
            "end": "Your movement ends at {last}°, and the goal is 110°.",
            "other": "Your movement differs from the course's at {n} of the 21 points, by up to {big}°.",
        },
    },
    "nl": {
        "align": {
            "title": "Jouw punten",
            "head": "De snelle opname van 16 hoeken als stippen, de 21 punten van de course op een lijn, en jouw punten in blauw, van het begin (0) tot het eind (1) van de beweging.",
            "x": "deel van de beweging", "y": "hoek (°)",
            "none": "Je functie geeft nog geen lijst met getallen: je punten verschijnen hier zodra je functie dat doet.",
            "same": "Je 21 punten liggen op de snelle opname. Punt 10, halverwege, is {half}°: midden tussen frame 7 ({a}°) en frame 8 ({b}°).",
            "length": "Je lijst heeft {n} punten, en de aanroep vraagt er 21.",
            "other": "Je punten wijken op {n} van de 21 plaatsen af van de punten van de course, tot {big}°.",
            "last": "Je laatste punt is {last}°, en de opname eindigt op {end}°.",
        },
        "average": {
            "title": "Jouw gemiddelde",
            "head": "De drie opnames op één klok, dun; het gemiddelde van de course doorgetrokken, en jouw gemiddelde in blauw.",
            "x": "deel van de beweging", "y": "hoek (°)",
            "none": "Je functie geeft nog geen lijst met getallen: je gemiddelde verschijnt hier zodra je functie dat doet.",
            "same": "Je gemiddelde is gelijk aan het gemiddelde van de course: van {first}° naar {last}°, en {half}° halverwege. Het gewiebel van de drie handen is grotendeels weg.",
            "length": "Je lijst heeft {n} punten, en de aanroep vraagt er 21.",
            "other": "Je gemiddelde wijkt op {n} van de 21 plaatsen af van het gemiddelde van de course, tot {big}°.",
        },
        "reach": {
            "title": "Jouw beweging",
            "head": "De geleerde beweging gestreept, de beweging van de course naar 110° doorgetrokken, en jouw beweging in blauw. De dunne lijn is het doel.",
            "x": "tijd (s)", "y": "hoek (°)",
            "none": "Je functie geeft nog geen lijst met getallen: je beweging verschijnt hier zodra je functie dat doet.",
            "same": "Je beweging begint op 20° en eindigt op 110°: {scale} keer zo ver van het begin als de geleerde beweging, in dezelfde 2 s, met een topsnelheid van {speed}° per seconde.",
            "length": "Je lijst heeft {n} hoeken, en de beweging heeft er 21.",
            "start": "Je beweging begint op {first}°, en de arm staat op 20°: uitrekken verandert het begin niet.",
            "end": "Je beweging eindigt op {last}°, en het doel is 110°.",
            "other": "Je beweging wijkt op {n} van de 21 plaatsen af van de beweging van de course, tot {big}°.",
        },
    },
}


def _angle_panel(w: dict, x_hi: float, lo: float = 0, hi: float = 100, marks=(20, 50, 80)) -> chart.Panel:
    xticks = [0, 0.25, 0.5, 0.75, 1] if x_hi == 1 else [0, 0.5, 1, 1.5, 2]
    return chart.Panel((0, x_hi), (lo, hi), xlabel=w["x"], ylabel=w["y"], xticks=xticks, yticks=list(marks))


def _failed(got) -> bool:
    return got is None or got is _STOPPED or got is _SLOW


def align_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["align"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: fn(list(QUICK), N))
    mine = None if _failed(got) else as_angles(got)
    if not mine:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    want = align(QUICK, N)
    p = _angle_panel(w, 1)
    p.points(_phases(QUICK), list(QUICK), "ink-3", 3.6)
    p.line(_phases(want), want, "ink", 2.0)
    shown = _clipped(mine, 0, 100)
    xs = _phases(mine) if len(mine) > 1 else [0.0]
    p.line(xs, shown, "pred", 1.6)
    p.points(xs, shown, "pred", 3.2, hollow=True)
    if same_angles(mine, want):
        say = w["same"].format(half=num(want[10], lang), a=num(QUICK[7], lang), b=num(QUICK[8], lang))
    elif len(mine) != len(want):
        say = w["length"].format(n=len(mine))
    else:
        n, big = _differ(mine, want)
        say = w["other"].format(n=n, big=num(big, lang, 1))
        if abs(mine[-1] - QUICK[-1]) > 1e-9:
            say += " " + w["last"].format(last=num(mine[-1], lang), end=num(QUICK[-1], lang))
    out = head + _plot([p], w["title"], lang) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


def average_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["average"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: fn([list(d) for d in DEMOS], N))
    mine = None if _failed(got) else as_angles(got)
    if not mine:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    p = _angle_panel(w, 1)
    for demo in DEMOS:
        points = align(demo, N)
        p.line(_phases(points), points, "ink-3", 1.2)
    p.line(_phases(MEAN), list(MEAN), "ink", 2.2)
    shown = _clipped(mine, 0, 100)
    xs = _phases(mine) if len(mine) > 1 else [0.0]
    p.line(xs, shown, "pred", 1.8)
    p.points(xs, shown, "pred", 2.8, hollow=True)
    if same_angles(mine, MEAN):
        say = w["same"].format(first=num(MEAN[0], lang), last=num(MEAN[-1], lang), half=num(MEAN[10], lang))
    elif len(mine) != len(MEAN):
        say = w["length"].format(n=len(mine))
    else:
        n, big = _differ(mine, MEAN)
        say = w["other"].format(n=n, big=num(big, lang, 1))
    out = head + _plot([p], w["title"], lang) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


def reach_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["reach"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: fn(list(MEAN), NEW_GOAL))
    mine = None if _failed(got) else as_angles(got)
    if not mine:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    want = reach(MEAN, NEW_GOAL)
    p = _angle_panel(w, SECONDS, 0, 140, (0, 20, 50, 80, 110, 140))
    p.line([0, SECONDS], [NEW_GOAL, NEW_GOAL], "axis", 1.0)
    p.line(_times(MEAN), list(MEAN), "ink-3", 2.0, dashed=True)
    p.line(_times(want), want, "ink", 2.2)
    shown = _clipped(mine, 0, 140)
    xs = _times(mine) if len(mine) > 1 else [0.0]
    p.line(xs, shown, "pred", 1.8)
    p.points(xs, shown, "pred", 2.8, hollow=True)
    if same_angles(mine, want):
        say = w["same"].format(scale=num((NEW_GOAL - START) / (MEAN[-1] - START), lang, 2),
                               speed=num(top_speed(want), lang))
    elif len(mine) != len(want):
        say = w["length"].format(n=len(mine))
    elif abs(mine[0] - START) > 1e-9:
        say = w["start"].format(first=num(mine[0], lang))
    elif abs(mine[-1] - NEW_GOAL) > 1e-9:
        say = w["end"].format(last=num(mine[-1], lang))
    else:
        n, big = _differ(mine, want)
        say = w["other"].format(n=n, big=num(big, lang, 1))
    out = head + _plot([p], w["title"], lang) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["align", "average", "reach", "wave"]

_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


def _short(v: float) -> str:
    out = f"{round(float(v), 4) + 0.0:g}"
    out = "0" if out == "-0" else out
    # a float shows as Python writes it: 2.0, not 2
    return out + ".0" if isinstance(v, float) and out.lstrip("-").isdigit() else out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it, numbers rounded to four decimals."""
    if depth > 4:
        return "…"
    if isinstance(v, Named):
        return v.name
    if isinstance(v, str):
        return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(v, bool) or v is None:
        return "None" if v is None else repr(bool(v))
    if isinstance(v, (int, float)):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if isinstance(v, tuple):
        inner = ", ".join(_code(x, depth + 1) for x in v[:8])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, list):
        return "[" + ", ".join(_code(x, depth + 1) for x in v[:6]) + (", …" if len(v) > 6 else "") + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `[20.0, 20.3, 21.0, …]`, `None`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _float_index_error(e) -> bool:
    return isinstance(e, TypeError) and "indices must be integers" in str(e)


def _row_error(e) -> bool:
    return isinstance(e, TypeError) and ("'int' and 'list'" in str(e) or "'float' and 'list'" in str(e))


def _index_error(e) -> bool:
    return isinstance(e, IndexError)


# exercise 1: align, the quick recording of 16 angles to 21 points first
ALIGN_CASES = [(QUICK, N), ([0.0, 10.0, 20.0], 5), ([10.0, 30.0], 3), (SLOW, 13), ([5.0, 7.0, 4.0, 9.0], 7),
               ([0.0, 100.0], 2), (STEADY, 21)]
_A_START = ("def align(demo, n):\n"
            "    # demo: the angles of one recording in degrees, one per frame; n: how many points to give back\n"
            "    # t: where point k falls in the recording, counted in frames; i: the frame just before it\n"
            "    points = []\n"
            "    for k in range(n):\n"
            "        t = ...\n"
            "        i = min(int(t), len(demo) - 2)\n"
            "        points.append(demo[i] + (t - i) * ...)\n"
            "    return points\n")


def _a(t: str = "k * (len(demo) - 1) / (n - 1)", step: str = "(demo[i + 1] - demo[i])") -> str:
    out = _A_START.replace("        t = ...\n", f"        t = {t}\n", 1)
    return out.replace("(t - i) * ...)\n", f"(t - i) * {step})\n", 1)


_A = _a()
_A_PAST = _a(t="k * len(demo) / (n - 1)")
_A_SHORT = _a(t="k * (len(demo) - 1) / n")
_A_PART = _a(t="k / (n - 1)")
_A_TICKS = _a(t="k")
_A_FLOOR = _a(step="0")
_A_NEXT = _a(step="demo[i + 1]")
_A_BACK = _a(step="(demo[i] - demo[i + 1])")

# exercise 2: average, the three recordings to 21 points first
AVERAGE_CASES = [(DEMOS, N), ([[0.0, 30.0], [0.0, 10.0, 20.0]], 3), ([[1.0, 2.0, 3.0]], 3),
                 ([[0.0, 4.0], [2.0, 6.0], [4.0, 8.0]], 2), (DEMOS, 6), ([[40.0, 30.0, 20.0, 10.0], [10.0, 20.0, 30.0, 40.0]], 4)]
_V_START = ("def average(demos, n):\n"
            "    # demos: a list of recordings, each a list of angles in degrees; n: how many points to give back\n"
            "    lined = []\n"
            "    for demo in demos:\n"
            "        lined.append(align(demo, n))\n"
            "    mean = []\n"
            "    for k in range(n):\n"
            "        total = 0\n"
            "        for points in lined:\n"
            "            total = total + ...\n"
            "        mean.append(...)\n"
            "    return mean\n")


def _v(add: str = "points[k]", mean: str = "total / len(lined)") -> str:
    out = _V_START.replace("            total = total + ...\n", f"            total = total + {add}\n", 1)
    return out.replace("        mean.append(...)\n", f"        mean.append({mean})\n", 1)


_V = _v()
_V_BY_N = _v(mean="total / n")
_V_SUM = _v(mean="total")
_V_RAW = _v(add="demo[k]")
_V_FIRST = _v(add="points[0]")

# exercise 3: reach, the learned movement toward 110 degrees first
REACH_CASES = [(MEAN, NEW_GOAL), ([0.0, 5.0, 10.0], 20.0), ([10.0, 15.0, 30.0], 50.0), ([20.0, 50.0, 80.0], 50.0),
               ([40.0, 30.0, 20.0], 0.0), ([0.0, 12.0, 10.0], 5.0), (MEAN, 50.0)]
_R_START = ("def reach(path, goal):\n"
            "    # path: a movement in degrees, from path[0] to path[-1]; goal: the angle where the new one ends\n"
            "    start = path[0]\n"
            "    scale = ...\n"
            "    moved = []\n"
            "    for y in path:\n"
            "        moved.append(...)\n"
            "    return moved\n")


def _r(scale: str = "(goal - start) / (path[-1] - start)", new: str = "start + (y - start) * scale") -> str:
    out = _R_START.replace("    scale = ...\n", f"    scale = {scale}\n", 1)
    return out.replace("        moved.append(...)\n", f"        moved.append({new})\n", 1)


_R = _r()
_R_WHOLE = _r(scale="goal / path[-1]")
_R_UPSIDE = _r(scale="(path[-1] - start) / (goal - start)")
_R_TIMES = _r(new="y * scale")
_R_FROM_ZERO = _r(new="(y - start) * scale")
_R_SHIFT = _r(new="y + goal - path[-1]")

EXERCISES = {
    "align": FunctionBox(
        name="align",
        picture=align_picture,
        function="align",
        names={},
        start=_A_START,
        solution=_A,
        show=show_value,
        compare=same_angles,
        visible=ALIGN_CASES[:1],
        hidden=ALIGN_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("float-index", error=_float_index_error,
                    en="With `{call}`, your function stops: a list takes a whole number between its brackets, and `t` is a number with decimals, such as 3.75. Which frames lie on either side of `t`?",
                    nl="Met `{call}` stopt je functie: een lijst neemt een heel getal tussen de haken, en `t` is een getal met decimalen, zoals 3,75. Welke frames liggen aan weerszijden van `t`?"),
            Mistake("past-end", wrong=_A_PAST,
                    en="`{call}` gives {got}, and it should give {want}: your last point lies past the end of the recording. A recording of 16 angles has frames 0 to 15: where should the last point, `k = n - 1`, fall?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je laatste punt ligt voorbij het eind van de opname. Een opname van 16 hoeken heeft de frames 0 tot en met 15: waar hoort het laatste punt, `k = n - 1`, te vallen?"),
            Mistake("short", wrong=_A_SHORT,
                    en="`{call}` gives {got}, and it should give {want}: your last point stops short of the end of the recording. The last point is number `n - 1`: what do you divide `k` by, so `t` reaches the last frame?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je laatste punt komt niet tot het eind van de opname. Het laatste punt heeft nummer `n - 1`: waardoor deel je `k`, zodat `t` het laatste frame haalt?"),
            Mistake("part", wrong=_A_PART,
                    en="`{call}` gives {got}, and it should give {want}: your `t` runs from 0 to 1, so all your points lie between frame 0 and frame 1. `t` counts frames: the part of the way, times what?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `t` loopt van 0 tot 1, en dan liggen al je punten tussen frame 0 en frame 1. `t` telt frames: het deel van de weg, keer wat?"),
            Mistake("frames", wrong=_A_TICKS,
                    en="`{call}` gives {got}, and it should give {want}: your point `k` is frame `k`, so the recording keeps its own clock, and points after the last frame go on past the end. Where should point `k` of `n` fall?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je punt `k` is frame `k`, en dan houdt de opname de eigen klok. Punten na het laatste frame gaan voorbij het eind door. Waar hoort punt `k` van `n` te vallen?"),
            Mistake("floor", wrong=_A_FLOOR,
                    en="`{call}` gives {got}, and it should give {want}: every point of yours is the angle of the frame before it, so your movement goes in little stairs. Between two frames the angle goes part of the way to the next one: how far is it to the next angle?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk punt van je functie is de hoek van het frame vlak voor het punt, en je beweging gaat dan met trapjes. Tussen twee frames gaat de hoek een deel van de weg naar de volgende: hoe ver is het naar de volgende hoek?"),
            Mistake("next", wrong=_A_NEXT,
                    en="`{call}` gives {got}, and it should give {want}: you add a part of the next angle itself, so your points shoot up between two frames. The part `t - i` is a part of the way from `demo[i]` to `demo[i + 1]`: how long is that way?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt een deel van de volgende hoek zelf op, en je punten schieten tussen twee frames omhoog. Het deel `t - i` is een deel van de weg van `demo[i]` naar `demo[i + 1]`: hoe lang is dat stuk?"),
            Mistake("back", wrong=_A_BACK,
                    en="`{call}` gives {got}, and it should give {want}: between two frames your points go the other way, away from the next angle. The way to the next angle is the next one minus this one: which comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: tussen twee frames gaan je punten de andere kant op, weg van de volgende hoek. De weg naar de volgende hoek is de volgende min deze: welke komt eerst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: where point `k` falls in the recording, counted in frames, and the way from frame `i` to the next angle.",
                      "nl": "Vervang de twee keer `...`: waar punt `k` in de opname valt, geteld in frames, en de weg van frame `i` naar de volgende hoek."},
            "arguments": {"en": "The check calls `{call}`, with a recording and a number of points, and the `def` line of your function has another number of names between its parentheses. Can you keep `(demo, n)`?",
                          "nl": "De check roept `{call}` aan, met een opname en een aantal punten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(demo, n)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `t` equal to `k` times the last frame, `len(demo) - 1`, divided by `n - 1`, and does the angle go from `demo[i]` part of the way to `demo[i + 1]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `t` gelijk aan `k` keer het laatste frame, `len(demo) - 1`, gedeeld door `n - 1`, en gaat de hoek van `demo[i]` een deel van de weg naar `demo[i + 1]`?"},
            "almost": {"en": "Right for the quick recording. But `{call}` gives {got}, and it should give {want}. Does your function use the `demo` and `n` it gets?",
                       "nl": "Goed voor de snelle opname. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `demo` en `n` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of angles. Does it still end with `return points`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst hoeken zijn. Eindigt je functie nog met `return points`?"},
            "correct": {"en": "Right: the quick recording of 16 angles now has 21 points, from 20° to 79°, and point 10 lies halfway between frame 7 and frame 8, at 48.4°. The check also stretched a recording of 3 angles to 5 points, squeezed the slow one to 13, and left one of 21 as it was.",
                        "nl": "Goed: de snelle opname van 16 hoeken heeft nu 21 punten, van 20° naar 79°, en punt 10 ligt midden tussen frame 7 en frame 8, op 48,4°. De check rekte ook een opname van 3 hoeken uit tot 5 punten, perste de langzame samen tot 13, en liet een opname van 21 punten ongemoeid."},
        },
    ),
    "average": FunctionBox(
        name="average",
        picture=average_picture,
        function="average",
        names={"align": align},
        start=_V_START,
        solution=_V,
        show=show_value,
        compare=same_angles,
        visible=AVERAGE_CASES[:1],
        hidden=AVERAGE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("row", error=_row_error,
                    en="With `{call}`, your function stops: it adds a whole list to a number. `lined` holds the lined-up recordings; `points` is one of them. Which angle of `points` belongs to point `k`?",
                    nl="Met `{call}` stopt je functie: je functie telt een hele lijst bij een getal op. `lined` bevat de opnames op de klok; `points` is er één van. Welke hoek uit `points` hoort bij punt `k`?"),
            Mistake("by-n", wrong=_V_BY_N,
                    en="`{call}` gives {got}, and it should give {want}: you divide the total by `n`, the number of points, and a mean divides by how many values you added: one per recording. How many recordings are there?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je deelt het totaal door `n`, het aantal punten, en een gemiddelde deelt door het aantal opgetelde waarden: één per opname. Hoeveel opnames zijn er?"),
            Mistake("sum", wrong=_V_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your points are the totals of the angles, three times too large for three recordings. What turns a total into a mean?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je punten zijn de totalen van de hoeken, drie keer te groot bij drie opnames. Wat maakt van een totaal een gemiddelde?"),
            Mistake("raw", wrong=_V_RAW,
                    en="`{call}` gives {got}, and it should give {want}: you add `demo[k]`, a frame of the last recording as it was, before it was lined up. The lined-up angles are in `points`: which one belongs to point `k`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt `demo[k]` op, een frame uit de laatste opname, nog niet op de klok. De hoeken op de klok staan in `points`: welke hoort bij punt `k`?"),
            Mistake("first", wrong=_V_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: every point of your mean is the mean of the first angles, so your movement stays at its start. Which angle of `points` belongs to point `k`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk punt van je gemiddelde is het gemiddelde van de eerste hoeken, en je beweging blijft dan op het begin staan. Welke hoek uit `points` hoort bij punt `k`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the angle of `points` at point `k`, and the mean of the total.",
                      "nl": "Vervang de twee keer `...`: de hoek uit `points` bij punt `k`, en het gemiddelde uit het totaal."},
            "arguments": {"en": "The check calls `{call}`, with a list of recordings and a number of points, and the `def` line of your function has another number of names between its parentheses. Can you keep `(demos, n)`?",
                          "nl": "De check roept `{call}` aan, met een lijst opnames en een aantal punten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(demos, n)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the total add `points[k]` of every lined-up recording, and is the mean the total divided by `len(lined)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt het totaal `points[k]` van elke opname op de klok op, en is het gemiddelde het totaal gedeeld door `len(lined)`?"},
            "almost": {"en": "Right for the three recordings. But `{call}` gives {got}, and it should give {want}. Does your function use the `demos` and `n` it gets?",
                       "nl": "Goed voor de drie opnames. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `demos` en `n` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of angles. Does it still end with `return mean`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst hoeken zijn. Eindigt je functie nog met `return mean`?"},
            "correct": {"en": "Right: the mean of the three recordings runs from 20° to 80° in 21 points, and is 49.9° halfway. The check also averaged two recordings of different lengths, a single recording, and two movements that go in opposite directions.",
                        "nl": "Goed: het gemiddelde van de drie opnames loopt in 21 punten van 20° naar 80°, en is halverwege 49,9°. De check middelde ook twee opnames van verschillende lengte, één losse opname, en twee bewegingen in tegengestelde richting."},
        },
    ),
    "reach": FunctionBox(
        name="reach",
        picture=reach_picture,
        function="reach",
        names={},
        start=_R_START,
        solution=_R,
        show=show_value,
        compare=same_angles,
        visible=REACH_CASES[:1],
        hidden=REACH_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("past-end", error=_index_error,
                    en="With `{call}`, your function stops: it asks for an angle after the last one. A list of 21 angles has indexes 0 to 20: how do you write the last one?",
                    nl="Met `{call}` stopt je functie: je functie vraagt een hoek na de laatste. Een lijst van 21 hoeken heeft de plaatsen 0 tot en met 20: hoe schrijf je de laatste?"),
            Mistake("whole", wrong=_R_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your scale compares the whole angles, 110 to 80, and the movement starts at 20°, not at 0°. How far is the goal from the start, and how far the end of the path?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schaal vergelijkt de hele hoeken, 110 met 80, en de beweging begint op 20°, niet op 0°. Hoe ver ligt het doel van het begin, en hoe ver het eind van het pad?"),
            Mistake("upside-down", wrong=_R_UPSIDE,
                    en="`{call}` gives {got}, and it should give {want}: your movement shrinks while the goal lies further away. The scale says how many times as far the new movement goes: the new distance divided by the old one, or the other way round?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je beweging krimpt, terwijl het doel verder weg ligt. De schaal zegt hoeveel keer zo ver de nieuwe beweging gaat: de nieuwe afstand gedeeld door de oude, of andersom?"),
            Mistake("times", wrong=_R_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: you multiply the whole angle, so your movement no longer starts where the arm stands. Stretch the distance from the start, `y - start`, and add it to what?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vermenigvuldigt de hele hoek, en je beweging begint dan niet meer waar de arm staat. Rek de afstand vanaf het begin uit, `y - start`: en waar tel je deze afstand bij op?"),
            Mistake("from-zero", wrong=_R_FROM_ZERO,
                    en="`{call}` gives {got}, and it should give {want}: your movement starts at 0°, since you stretch the distance from the start but forget the start itself. Where does the arm stand?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je beweging begint op 0°, want je rekt de afstand vanaf het begin uit, zonder het begin zelf. Waar staat de arm?"),
            Mistake("shift", wrong=_R_SHIFT,
                    en="`{call}` gives {got}, and it should give {want}: your movement is the learned one moved up, so it starts at 50° while the arm stands at 20°. Stretch it instead: every angle keeps its place between the start and the goal. How does `scale` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je beweging is de geleerde, omhoog geschoven, en begint dan op 50°, terwijl de arm op 20° staat. Rek de beweging uit: elke hoek houdt de plaats tussen begin en doel. Waar komt `scale` in?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: how many times as far the new movement goes, and each angle stretched away from the start.",
                      "nl": "Vervang de twee keer `...`: hoeveel keer zo ver de nieuwe beweging gaat, en elke hoek uitgerekt vanaf het begin."},
            "arguments": {"en": "The check calls `{call}`, with a movement and a goal, and the `def` line of your function has another number of names between its parentheses. Can you keep `(path, goal)`?",
                          "nl": "De check roept `{call}` aan, met een beweging en een doel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(path, goal)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `scale` the distance from the start to the goal divided by the distance from the start to `path[-1]`, and is each new angle `start` plus `y - start` times `scale`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `scale` de afstand van het begin tot het doel gedeeld door de afstand van het begin tot `path[-1]`, en is elke nieuwe hoek `start` plus `y - start` keer `scale`?"},
            "almost": {"en": "Right for the learned movement toward 110°. But `{call}` gives {got}, and it should give {want}. Does your function use the `path` and `goal` it gets?",
                       "nl": "Goed voor de geleerde beweging naar 110°. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `path` en `goal` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of angles. Does it still end with `return moved`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst hoeken zijn. Eindigt je functie nog met `return moved`?"},
            "correct": {"en": "Right: from 20° to 110° in the same 21 points, 1.5 times as far from the start as the learned movement, with a top speed of 83.9° per second. The check also stretched movements that start elsewhere, one that goes down, and one that overshoots and comes back.",
                        "nl": "Goed: van 20° naar 110° in dezelfde 21 punten, 1,5 keer zo ver van het begin als de geleerde beweging, met een topsnelheid van 83,9° per seconde. De check rekte ook bewegingen uit met een ander begin, één omlaag, en één met een uitschieter voorbij het eind."},
        },
    ),
}

CASES = [
    ("align", _A_START, "empty", None),
    ("align", _A, "correct", None),
    ("align", _A_PAST, "wrong", "past-end"),
    ("align", _A_SHORT, "wrong", "short"),
    ("align", _A_PART, "wrong", "part"),
    ("align", _A_TICKS, "wrong", "frames"),
    ("align", _A_FLOOR, "wrong", "floor"),
    ("align", _A_NEXT, "wrong", "next"),
    ("align", _A_BACK, "wrong", "back"),
    ("align", _a(step="(demo[t] - demo[i])"), "error", "float-index"),
    ("align", _a(t="..."), "wrong", "dots-left"),
    ("align", "def align(demo, n):\n"
              "    last = len(demo) - 1\n"
              "    out = []\n"
              "    for k in range(n):\n"
              "        t = last * k / (n - 1)\n"
              "        i = int(t)\n"
              "        if i >= last:\n"
              "            out.append(demo[last])\n"
              "        else:\n"
              "            out.append(demo[i] * (1 - (t - i)) + demo[i + 1] * (t - i))\n"
              "    return out\n", "correct", None),
    ("align", "def align(demo, n):\n    return " + repr([round(v, 9) for v in align(QUICK, N)]) + "\n", "almost", None),
    ("average", _V_START, "empty", None),
    ("average", _V, "correct", None),
    ("average", _V_BY_N, "wrong", "by-n"),
    ("average", _v(mean="total / len(points)"), "wrong", "by-n"),
    ("average", _V_SUM, "wrong", "sum"),
    ("average", _V_RAW, "wrong", "raw"),
    ("average", _V_FIRST, "wrong", "first"),
    ("average", _v(add="lined[k]"), "error", "row"),
    ("average", _v(mean="..."), "wrong", "dots-left"),
    ("average", _v(mean="total / len(demos)"), "correct", None),
    ("average", "def average(demos, n):\n"
                "    lined = [align(demo, n) for demo in demos]\n"
                "    return [sum(column) / len(column) for column in zip(*lined)]\n", "correct", None),
    ("average", "def average(demos, n):\n    return " + repr(list(MEAN)) + "\n", "almost", None),
    ("reach", _R_START, "empty", None),
    ("reach", _R, "correct", None),
    ("reach", _R_WHOLE, "wrong", "whole"),
    ("reach", _R_UPSIDE, "wrong", "upside-down"),
    ("reach", _R_TIMES, "wrong", "times"),
    ("reach", _R_FROM_ZERO, "wrong", "from-zero"),
    ("reach", _R_SHIFT, "wrong", "shift"),
    ("reach", _r(scale="(goal - start) / (path[len(path)] - start)"), "error", "past-end"),
    ("reach", _r(new="..."), "wrong", "dots-left"),
    ("reach", "def reach(path, goal):\n"
              "    a, b = path[0], path[len(path) - 1]\n"
              "    return [goal - (b - y) * (goal - a) / (b - a) for y in path]\n", "correct", None),
    ("reach", "def reach(path, goal):\n    return " + repr([round(v, 9) for v in reach(MEAN, NEW_GOAL)]) + "\n", "almost", None),
]
