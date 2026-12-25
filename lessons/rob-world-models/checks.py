# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-world-models: a robot that can predict what its actions do can try them in its head first.
A cart on a track: its state is its position and speed, an action is a push. A dynamics model, fitted on 20 recorded
steps from a speed sensor that is a little off, predicts the next speed from the speed and the push (step). Run on its
own predictions, it imagines the path of a whole sequence of pushes (imagine), and a robot can try candidate sequences
in the model and keep the one that ends closest to the goal (plan). The simulator of the course is the real cart. The
figures of the idea, the slider over how far ahead the model imagines, and the pictures of the learner's work."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- named values: the check's messages write them by name, the learner's code gets a plain copy -----------------------

class Named(list):
    """A list that the check's messages write by its name, such as MODEL. The learner's code gets a plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


# --- the cart: the simulator of the course -----------------------------------------------------------------------------

DT = 0.1            # seconds per step
TRUE = (0.95, 0.2)  # the real cart: the next speed is 0.95 * speed + 0.2 * push (friction takes 5% a step)


def real_step(x: float, v: float, u: float) -> tuple:
    """One step of the simulator, the real cart, an Euler step: the position moves with the speed at the start of
    the step, and the push and the friction change the speed."""
    v_next = TRUE[0] * v + TRUE[1] * u
    return x + DT * v, v_next


def real_path(actions, x: float = 0.0, v: float = 0.0) -> list:
    """The positions of the real cart after each push."""
    out = []
    for u in actions:
        x, v = real_step(x, v, u)
        out.append(x)
    return out


# 20 recorded steps of the cart with random pushes: (speed, push, speed one step later). The speed sensor is off by
# about 2 cm/s, so the numbers are not exact; every row starts from the speed the sensor measured.
RECORDED = [(0.0, 0.2, 0.07), (0.07, -0.8, -0.09), (-0.09, -0.6, -0.22), (-0.22, -1.0, -0.43), (-0.43, -0.8, -0.56),
            (-0.56, -0.1, -0.54), (-0.54, -0.8, -0.67), (-0.67, 0.6, -0.49), (-0.49, -0.5, -0.58),
            (-0.58, -0.3, -0.63), (-0.63, -0.6, -0.69), (-0.69, 0.8, -0.5), (-0.5, 0.3, -0.44), (-0.44, -0.9, -0.59),
            (-0.59, 0.9, -0.36), (-0.36, 0.6, -0.2), (-0.2, -1.0, -0.38), (-0.38, 0.9, -0.17), (-0.17, 0.0, -0.17),
            (-0.17, 0.3, -0.11)]


def fit(rows) -> list:
    """The dynamics model: the numbers a and c that make the squared error of a * speed + c * push smallest, where
    gradient descent as in the worked example ends, rounded to three decimals."""
    X = np.array([r[:2] for r in rows], dtype=float)
    y = np.array([r[2] for r in rows], dtype=float)
    w = np.linalg.lstsq(X, y, rcond=None)[0]
    return [round(float(w[0]), 3), round(float(w[1]), 3)]


MODEL = Named(fit(RECORDED), "MODEL")   # [0.941, 0.205]


# --- the course's functions: the solutions of the exercises ------------------------------------------------------------

def step(model, x, v, u):
    v_next = model[0] * v + model[1] * u
    x_next = x + DT * v
    return x_next, v_next


def imagine(model, x, v, actions):
    path = []
    for u in actions:
        x, v = step(model, x, v, u)
        path.append(x)
    return path


def plan(model, x, v, candidates, goal):
    best = candidates[0]
    for actions in candidates:
        end = imagine(model, x, v, actions)[-1]
        if abs(end - goal) < abs(imagine(model, x, v, best)[-1] - goal):
            best = actions
    return best


# --- the pushes of the exercises and the pictures ----------------------------------------------------------------------

PUSHES = Named([1.0] * 5 + [-1.0] * 5, "PUSHES")             # push 0.5 s, then brake 0.5 s
CANDIDATES = Named([[1.0] * k + [0.0] * (20 - k) for k in (4, 6, 8, 10, 12, 14)], "CANDIDATES")
GOAL = 2.0          # m: where the cart should end after 2 s
LONG = [1.0] * 20 + [-1.0] * 20   # the picture of imagine: push 2 s, then brake 2 s
STEADY = [1.0] * 30               # the picture of step: a steady push for 3 s

# --- the slider: how far ahead the model imagines ----------------------------------------------------------------------

HORIZONS = (5, 10, 15, 20, 25, 30, 35, 40)
START_HORIZON = 5
CLOSE = 0.10        # m: within 10 cm counts as close


def ahead_error(horizon: int) -> float:
    """How far, in m, the model's imagined position is from the simulator after `horizon` steps of a steady push."""
    pushes = [1.0] * horizon
    return abs(imagine(MODEL, 0.0, 0.0, pushes)[-1] - real_path(pushes)[-1])


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    picked = plan(MODEL, 0.0, 0.0, CANDIDATES, GOAL)
    real_best = min(CANDIDATES, key=lambda a: abs(real_path(a)[-1] - GOAL))
    return {"model": list(MODEL),
            "first_speed": abs(step(MODEL, 0.0, 0.0, 1.0)[1] - real_step(0.0, 0.0, 1.0)[1]),
            "ahead": {h: ahead_error(h) for h in HORIZONS},
            "longest": max(h for h in HORIZONS if ahead_error(h) < CLOSE),
            "picked": CANDIDATES.index(picked), "picked_end": imagine(MODEL, 0.0, 0.0, picked)[-1],
            "picked_real": real_path(picked)[-1], "real_best": CANDIDATES.index(real_best),
            "steady_real": real_path(STEADY)[-1], "top_speed": TRUE[1] / (1 - TRUE[0])}


def example_lines() -> list:
    """What the worked example prints: gradient descent on five exact steps of the cart, after 10, 20 and 30 steps."""
    X = np.array([[0.0, 1.0], [1.0, 1.0], [2.0, 0.0], [1.5, -1.0], [0.5, 0.5]])
    y = np.array([0.2, 1.15, 1.9, 1.225, 0.575])
    w = np.zeros(2)
    out = []
    for round_ in range(3):
        for _ in range(10):
            r = y - X @ w
            grad_w = -2 * (r @ X) / len(y)
            w = w - 0.2 * grad_w
        out.append(f"{(round_ + 1) * 10} {round(w[0], 3)} {round(w[1], 3)}")
    return out


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_CODE = "font-family:var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 3.05, 7.5, 0.2; a decimal comma in Dutch."""
    x = float(x)
    out = f"{round(x, digits) + 0.0:g}"
    out = "0" if out == "-0" else out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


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


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "") -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    return f'<text x="{round(x, 1)}" y="{round(y, 1)}" style="{style}">{html.escape(s)}</text>'


def _arrow(x0, y0, x1, y1, role: str = "ink-3") -> str:
    """A line from (x0, y0) to (x1, y1) with a small head at the end."""
    n = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    a = (round(x1 - 7 * ux + 4 * uy, 1), round(y1 - 7 * uy - 4 * ux, 1))
    b = (round(x1 - 7 * ux - 4 * uy, 1), round(y1 - 7 * uy + 4 * ux, 1))
    return (f'<line x1="{round(x0, 1)}" y1="{round(y0, 1)}" x2="{round(x1 - 6 * ux, 1)}" y2="{round(y1 - 6 * uy, 1)}" '
            f'style="stroke:var(--ea-{role});stroke-width:1.4"/>'
            f'<polygon points="{round(x1, 1)},{round(y1, 1)} {a[0]},{a[1]} {b[0]},{b[1]}" style="fill:var(--ea-{role})"/>')


def _box(x, y, w_, h_, name: str, sub: str | None = None) -> str:
    out = (f'<rect x="{x}" y="{y}" width="{w_}" height="{h_}" rx="6" style="fill:var(--ea-page);'
           f'stroke:var(--ea-ink-3);stroke-width:1.4"/>')
    if sub:
        return (out + _text(x + w_ / 2, y + h_ / 2 - 2, name, 12, "ink", "middle", "600")
                + _text(x + w_ / 2, y + h_ / 2 + 12, sub, 11, "ink-3", "middle"))
    if "\n" in name:   # a name on two lines
        top, bottom = name.split("\n", 1)
        return (out + _text(x + w_ / 2, y + h_ / 2 - 3, top, 12, "ink", "middle", "600")
                + _text(x + w_ / 2, y + h_ / 2 + 11, bottom, 12, "ink", "middle", "600"))
    return out + _text(x + w_ / 2, y + h_ / 2 + 4, name, 12, "ink", "middle", "600")


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {
        "fit": "What the model learned",
        "alt_fit": "The 20 recorded steps of the cart as dots: across, the speed the dynamics model predicts from the speed and the push; up, the speed the sensor measured one step later. The dots lie close to the dashed line where the two are equal.",
        "key_fit": "Each dot is one recorded step. Across: what the model predicts, 0.941 × speed + 0.205 × push. Up: what the sensor measured. Dashed: where the two are equal.",
        "x_fit": "speed the model predicts (m/s)", "y_fit": "speed measured (m/s)",
        "kinds": "Two kinds of world model",
        "alt_kinds": "Two rows of boxes. Top: the state of the cart and a push go into the dynamics model, which gives the next state. Bottom: the video frames so far and an action go into a video world model, which gives the next frame.",
        "key_kinds": "Both predict what comes next from what is now and an action. Fed their own prediction again and again, they imagine a whole sequence.",
        "state": "state", "state_sub": "x and v", "push": "push", "push_sub": "u",
        "dynamics": "dynamics model", "next": "next state",
        "frames": "frames so far", "action": "action", "video": "video world", "video_sub": "model",
        "frame": "next frame",
    },
    "nl": {
        "fit": "Wat het model geleerd heeft",
        "alt_fit": "De 20 opgenomen stappen van het karretje als stippen: naar rechts de snelheid volgens het dynamics model, uit de snelheid en de duw; omhoog de snelheid volgens de sensor een stap later. De stippen liggen dicht bij de gestreepte lijn waar de twee gelijk zijn.",
        "key_fit": "Elke stip is één opgenomen stap. Naar rechts: de voorspelling van het model, 0,941 × snelheid + 0,205 × duw. Omhoog: de meting van de sensor. Gestreept: waar de twee gelijk zijn.",
        "x_fit": "snelheid volgens het model (m/s)", "y_fit": "gemeten snelheid (m/s)",
        "kinds": "Twee soorten world model",
        "alt_kinds": "Twee rijen blokken. Boven: de state van het karretje en een duw gaan het dynamics model in, en het model geeft de volgende state. Onder: de videobeelden tot nu toe en een action gaan een video world model in, en het model geeft het volgende beeld.",
        "key_kinds": "Allebei voorspellen wat er komt, uit wat er nu is en een action. Krijgt een model steeds de eigen voorspelling als nieuwe invoer, dan bedenkt het model een hele reeks.",
        "state": "state", "state_sub": "x en v", "push": "duw", "push_sub": "u",
        "dynamics": "dynamics model", "next": "volgende\nstate",
        "frames": "beelden tot nu", "action": "action", "video": "video world", "video_sub": "model",
        "frame": "volgend\nbeeld",
    },
}


def fit_html(lang: str) -> str:
    """The recorded steps: what the model predicts against what the sensor measured, with the line of equal."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    p = chart.Panel(x=(-0.8, 0.2), y=(-0.8, 0.2), title=w["fit"], xlabel=w["x_fit"], ylabel=w["y_fit"],
                    xticks=[-0.8, -0.6, -0.4, -0.2, 0.0, 0.2], yticks=[-0.8, -0.6, -0.4, -0.2, 0.0, 0.2])
    p.line([-0.8, 0.2], [-0.8, 0.2], role="ink-3", width=1.2, dashed=True)
    xs = [MODEL[0] * v + MODEL[1] * u for v, u, _ in RECORDED]
    p.points(xs, [n for _, _, n in RECORDED], role="ink", r=3.5)
    return _plot([p], w["alt_fit"], lang, height=250) + _note(w["key_fit"])


def kinds_html(lang: str) -> str:
    """Two rows: state and push into the dynamics model, frames and an action into a video world model."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    out = [_text(4, 16, w["kinds"], 13.5, "ink", weight="600")]
    rows = ((30, w["state"], w["state_sub"], w["push"], w["push_sub"], w["dynamics"], None, w["next"]),
            (138, w["frames"], None, w["action"], None, w["video"], w["video_sub"], w["frame"]))
    for top, a, a_sub, b, b_sub, model, model_sub, out_name in rows:
        out.append(_box(4, top, 96, 38, a, a_sub) + _box(4, top + 50, 96, 38, b, b_sub))
        out.append(_box(122, top + 22, 106, 44, model, model_sub) + _box(248, top + 22, 78, 44, out_name))
        out.append(_arrow(100, top + 19, 122, top + 36) + _arrow(100, top + 69, 122, top + 52))
        out.append(_arrow(228, top + 44, 248, top + 44))
    return _svg(330, 232, w["alt_kinds"], "".join(out)) + _note(w["key_kinds"])


# --- the slider: how far ahead the model imagines ----------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "{steps} steps ahead", "x": "steps imagined ahead", "y": "model off by (cm)",
           "alt": "How far the dynamics model's imagined position is from the simulator, in cm, for 1 to 40 steps of a steady push from rest; the line is solid up to {steps} steps.",
           "key": "Solid: the gap up to the steps of the slider. Dashed: the rest, up to 40 steps. Gray line: 10 cm.",
           "said": "**{steps} steps** ahead ({s} s): the model expects the cart at {m} m, and the simulator puts it at {r} m: {e} cm off, within 10 cm.",
           "far": "**{steps} steps** ahead ({s} s): the model expects the cart at {m} m, and the simulator puts it at {r} m: {e} cm off, more than 10 cm."},
    "nl": {"title": "{steps} stappen vooruit", "x": "stappen vooruit bedacht", "y": "model zit ernaast (cm)",
           "alt": "Hoe ver de bedachte plek van het dynamics model van de simulator af ligt, in cm, voor 1 tot 40 stappen met een vaste duw vanuit stilstand; de lijn is doorgetrokken tot {steps} stappen.",
           "key": "Doorgetrokken: het verschil tot de stappen van de schuif. Gestreept: de rest, tot 40 stappen. Grijze lijn: 10 cm.",
           "said": "**{steps} stappen** vooruit ({s} s): het model verwacht het karretje op {m} m, en de simulator zet het op {r} m: {e} cm ernaast, binnen 10 cm.",
           "far": "**{steps} stappen** vooruit ({s} s): het model verwacht het karretje op {m} m, en de simulator zet het op {r} m: {e} cm ernaast, meer dan 10 cm."},
}

_ALL_AHEAD = list(range(1, HORIZONS[-1] + 1))


def _horizon(steps) -> int:
    """The nearest stop of the slider; text, NaN and the like start over at the first stop."""
    try:
        steps = float(steps)
    except (TypeError, ValueError, OverflowError):
        steps = START_HORIZON
    if not math.isfinite(steps):
        steps = START_HORIZON
    return min(HORIZONS, key=lambda h: abs(h - steps))


def horizon_said(steps, lang: str) -> str:
    steps = _horizon(steps)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    pushes = [1.0] * steps
    m, r = imagine(MODEL, 0.0, 0.0, pushes)[-1], real_path(pushes)[-1]
    e = abs(m - r)
    return w["said" if e < CLOSE else "far"].format(steps=steps, s=num(steps * DT, lang, 1), m=num(m, lang),
                                                     r=num(r, lang), e=num(100 * e, lang, 1))


def horizon_frame(steps, lang: str) -> tuple:
    steps = _horizon(steps)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    gaps = [100 * ahead_error(h) for h in _ALL_AHEAD]
    p = chart.Panel(x=(1, HORIZONS[-1]), y=(0.0, 60.0), title=w["title"].format(steps=steps), xlabel=w["x"],
                    ylabel=w["y"], xticks=[1, 10, 20, 30, 40], yticks=[0, 10, 20, 40, 60])
    p.line([1, HORIZONS[-1]], [100 * CLOSE, 100 * CLOSE], role="ink-3", width=0.8)
    p.line(_ALL_AHEAD, gaps, role="ink-3", width=1.4, dashed=True)
    p.line(_ALL_AHEAD[:steps], gaps[:steps], role="ink", width=2.0)
    p.points([steps], [gaps[steps - 1]], role="ink", r=4.5)
    body = _plot([p], w["alt"].format(steps=steps), lang, height=230) + _note(w["key"])
    return body, horizon_said(steps, lang)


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


def _number(v) -> bool:
    """A real number the pictures can draw: an int or float, finite, and not True or False."""
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def same_value(got, want) -> bool:
    """The same numbers, to a billionth, in the same order; a list and a tuple of the same numbers count as the same.
    True and False are not numbers here."""
    if isinstance(want, (list, tuple)):
        return (isinstance(got, (list, tuple)) and len(got) == len(want)
                and all(same_value(g, w) for g, w in zip(got, want)))
    if _number(want):
        return _number(got) and abs(got - want) <= 1e-9 * max(1.0, abs(want))
    return type(got) is type(want) and got == want


def _numbers(v) -> bool:
    return isinstance(v, (list, tuple)) and len(v) > 0 and all(_number(x) for x in v)


def _shown(xs: list, low: float, high: float) -> list:
    """Numbers held inside the panel, so an odd answer still draws inside the picture."""
    return [min(max(float(x), low), high) for x in xs]


PICTURE_TEXT = {
    "en": {
        "step": {
            "title": "Your step, 30 times in a row",
            "head": "A steady push from rest for 3 s, with `MODEL`: the positions your `step` gives (blue), the course's model (dashed) and the real cart of the simulator (solid).",
            "none": "Your function gives no position and speed yet: the path shows here when it does.",
            "same": "Your `step` runs the model: after 3 s it expects the cart at {m} m, and the real cart is at {r} m. The model's friction is a little too strong, and the gap grows with every step.",
            "other": "Your `step` puts the cart at {mine} m after 3 s, and the course's model at {m} m.",
            "odd": "Your `step` does not give two numbers, a position and a speed, on every step.",
            "x": "seconds", "y": "position (m)",
        },
        "imagine": {
            "title": "Your imagined path",
            "head": "Push for 2 s, then brake for 2 s, from rest: the path your `imagine` gives with `MODEL` (blue), and the real cart of the simulator (solid).",
            "none": "Your function gives no list of positions yet: the path shows here when it does.",
            "same": "Your `imagine` runs the model on its own predictions: after 4 s it expects the cart at {m} m, and the real cart ends at {r} m.",
            "other": "Your `imagine` ends at {mine} m after 4 s, and the course's at {m} m.",
            "odd": "Your `imagine` does not give a list of 40 numbers, one position for each push.",
            "x": "seconds", "y": "position (m)",
        },
        "plan": {
            "title": "Your plan for the goal",
            "head": "The six candidates of `CANDIDATES` as the model imagines them (gray), your pick as imagined (blue) and as the simulator runs it (solid), and the goal at 2 m.",
            "none": "Your function gives no sequence of pushes yet: your pick shows here when it does.",
            "thing": "Your function gives {got}, and the robot needs one of the sequences of `candidates`.",
            "same": "Your `plan` keeps the candidate that ends closest to 2 m, `{s}`: push 1 s, then let the cart roll. The model expects it at {m} m; in the simulator it ends at {r} m.",
            "other": "Your `plan` picks `{s}`, which the model expects to end at {m} m. The course's pick ends at {c} m, closer to the goal of 2 m.",
            "x": "seconds", "y": "position (m)", "goal": "goal",
        },
    },
    "nl": {
        "step": {
            "title": "Jouw functie, 30 keer achter elkaar",
            "head": "Een vaste duw vanuit stilstand, 3 s lang, met `MODEL`: de plekken volgens jouw `step` (blauw), het model van de course (gestreept) en het echte karretje van de simulator (doorgetrokken).",
            "none": "Je functie geeft nog geen plek en snelheid: het pad verschijnt hier zodra je functie dat doet.",
            "same": "Je `step` voert het model uit: na 3 s verwacht het model het karretje op {m} m, en het echte karretje staat op {r} m. De wrijving in het model is iets te sterk, en het verschil groeit met elke stap.",
            "other": "Je `step` zet het karretje na 3 s op {mine} m, en het model van de course op {m} m.",
            "odd": "Je `step` geeft niet bij elke stap twee getallen, een plek en een snelheid.",
            "x": "seconden", "y": "plek (m)",
        },
        "imagine": {
            "title": "Jouw bedachte pad",
            "head": "Vanuit stilstand 2 s duwen, dan 2 s remmen: het pad volgens jouw `imagine` met `MODEL` (blauw), en het echte karretje van de simulator (doorgetrokken).",
            "none": "Je functie geeft nog geen lijst plekken: het pad verschijnt hier zodra je functie dat doet.",
            "same": "Je `imagine` voert het model uit op de eigen voorspellingen: na 4 s verwacht het model het karretje op {m} m, en het echte karretje eindigt op {r} m.",
            "other": "Je `imagine` eindigt na 4 s op {mine} m, en de course op {m} m.",
            "odd": "Je `imagine` geeft geen lijst van 40 getallen, één plek per duw.",
            "x": "seconden", "y": "plek (m)",
        },
        "plan": {
            "title": "Jouw plan voor het doel",
            "head": "De zes kandidaten van `CANDIDATES`, bedacht door het model (grijs), jouw keuze zoals bedacht (blauw) en zoals de simulator de keuze uitvoert (doorgetrokken), en het doel op 2 m.",
            "none": "Je functie geeft nog geen reeks duwen: je keuze verschijnt hier zodra je functie dat doet.",
            "thing": "Je functie geeft {got}, en de robot heeft één van de reeksen uit `candidates` nodig.",
            "same": "Je `plan` houdt de kandidaat met het einde het dichtst bij 2 m, `{s}`: 1 s duwen, dan uitrollen. Het model verwacht het karretje op {m} m; in de simulator eindigt het karretje op {r} m.",
            "other": "Je `plan` kiest `{s}`, en het model verwacht daarmee {m} m aan het eind. De keuze van de course eindigt op {c} m, dichter bij het doel van 2 m.",
            "x": "seconden", "y": "plek (m)", "goal": "doel",
        },
    },
}


def _empty(w: dict, text_: str | None = None) -> str:
    return yours.figure(w["title"], _note(w["head"]) + _note(text_ or w["none"]), alt=w["head"])


def _times(n: int) -> list:
    return [round((k + 1) * DT, 10) for k in range(n)]


def _panel(w: dict, n: int, low: float, high: float, yticks: list):
    return chart.Panel(x=(0.0, n * DT), y=(low, high), title=None, xlabel=w["x"], ylabel=w["y"],
                       xticks=[0, 1, 2, 3, 4][: int(n * DT) + 1], yticks=yticks)


def step_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["step"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)

    def run():
        x, v, out = 0.0, 0.0, []
        for u in STEADY:
            got = fn(list(MODEL), x, v, u)
            if not (isinstance(got, (list, tuple)) and len(got) == 2 and _number(got[0]) and _number(got[1])):
                return None
            x, v = got
            out.append(x)
        return out

    mine = _call(run)
    if _failed(mine):
        return _empty(w)
    if mine is None:
        return _empty(w, w["odd"])
    want = imagine(MODEL, 0.0, 0.0, STEADY)
    real = real_path(STEADY)
    p = _panel(w, len(STEADY), 0.0, 6.0, [0, 2, 4, 6])
    t = _times(len(STEADY))
    p.line(t, real, role="ink", width=1.8)
    p.line(t, want, role="ink-3", width=1.4, dashed=True)
    p.line(t, _shown(mine, -0.5, 6.5), role="pred", width=2.0)
    m, r = num(want[-1], lang), num(real[-1], lang)
    text_ = (w["same"].format(m=m, r=r) if same_value(mine, want)
             else w["other"].format(mine=num(mine[-1], lang), m=m))
    return yours.figure(w["title"], _note(w["head"]) + _plot([p], w["head"], lang, height=210) + _note(text_),
                        alt=w["head"])


def imagine_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["imagine"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    mine = _call(lambda: fn(list(MODEL), 0.0, 0.0, list(LONG)))
    if _failed(mine):
        return _empty(w)
    if not (_numbers(mine) and len(mine) == len(LONG)):
        return _empty(w, w["odd"])
    want = imagine(MODEL, 0.0, 0.0, LONG)
    real = real_path(LONG)
    p = _panel(w, len(LONG), 0.0, 6.0, [0, 2, 4, 6])
    t = _times(len(LONG))
    p.line(t, real, role="ink", width=1.8)
    p.line(t, _shown(mine, -0.5, 6.5), role="pred", width=2.0)
    m, r = num(want[-1], lang), num(real[-1], lang)
    text_ = (w["same"].format(m=m, r=r) if same_value(mine, want)
             else w["other"].format(mine=num(mine[-1], lang), m=m))
    return yours.figure(w["title"], _note(w["head"]) + _plot([p], w["head"], lang, height=210) + _note(text_),
                        alt=w["head"])


def plan_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["plan"]
    fn = _fn(seen)
    if fn is None:
        return _empty(w)
    got = _call(lambda: fn(list(MODEL), 0.0, 0.0, [list(c) for c in CANDIDATES], GOAL))
    if _failed(got) or got is None:
        return _empty(w)
    k = next((i for i, c in enumerate(CANDIDATES) if same_value(got, c)), None)
    if k is None:
        return _empty(w, w["thing"].format(got=show_value(got)))
    picked = CANDIDATES[k]
    course = plan(MODEL, 0.0, 0.0, CANDIDATES, GOAL)
    n = len(picked)
    t = _times(n)
    p = _panel(w, n, 0.0, 3.0, [0, 1, 2, 3])
    p.line([0.0, n * DT], [GOAL, GOAL], role="ink-3", width=1.0, dashed=True)
    p.text(0.05, GOAL + 0.12, w["goal"], role="ink-3", anchor="start", halo=True)
    for c in CANDIDATES:
        p.line(t, imagine(MODEL, 0.0, 0.0, c), role="ink-3", width=1.0)
    p.line(t, real_path(picked), role="ink", width=1.8)
    p.line(t, imagine(MODEL, 0.0, 0.0, picked), role="pred", width=2.2)
    m = num(imagine(MODEL, 0.0, 0.0, picked)[-1], lang)
    if k == CANDIDATES.index(course):
        text_ = w["same"].format(s=_code(picked), m=m, r=num(real_path(picked)[-1], lang))
    else:
        text_ = w["other"].format(s=_code(picked), m=m, c=num(imagine(MODEL, 0.0, 0.0, course)[-1], lang))
    return yours.figure(w["title"], _note(w["head"]) + _plot([p], w["head"], lang, height=210) + _note(text_),
                        alt=w["head"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["step", "imagine", "plan", "dream"]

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
    """A number as Python writes it, a float rounded to seven decimals: 2, 0.10435, 1.0435."""
    if isinstance(v, int):
        out = str(v)
        return out if len(out) <= 20 else out[:20] + "…"
    out = repr(round(v, 7) + 0.0) if abs(v) < 1e15 else f"{v:g}"
    return "0.0" if out == "-0.0" else out


def _runs(v: list) -> list:
    """The list as runs of equal numbers: [1.0, 1.0, 1.0, 0.0] gives [(1.0, 3), (0.0, 1)]."""
    out = []
    for x in v:
        if out and _number(x) and _number(out[-1][0]) and x == out[-1][0]:
            out[-1] = (x, out[-1][1] + 1)
        else:
            out.append((x, 1))
    return out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it, numbers rounded to seven decimals, and in a list to four. A sequence of pushes
    with long runs of the same push the way the lesson writes it, `[1.0] * 10 + [0.0] * 10`, so two sequences can be
    told apart; a long list of positions with its first three and its last three, where the paths part."""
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
        runs = _runs(v)
        if len(v) > 6 and any(n >= 3 for _, n in runs):
            parts, loose = [], []
            for x, n in runs:
                if n >= 3:
                    if loose:
                        parts.append("[" + ", ".join(loose) + "]")
                        loose = []
                    parts.append(f"[{_code(x, depth + 1)}] * {n}")
                else:
                    loose += [_code(x, depth + 1)] * n
            if loose:
                parts.append("[" + ", ".join(loose) + "]")
            return " + ".join(parts[:6]) + (" + …" if len(parts) > 6 else "")
        items = [_code(round(x, 4) if isinstance(x, float) and math.isfinite(x) else x, depth + 1) for x in v]
        return "[" + ", ".join(items if len(v) <= 6 else items[:3] + ["…"] + items[-3:]) + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `(0.10435, 1.0435)`, `[1.0] * 10 + [0.0] * 10`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _list_times_number(e) -> bool:
    """A whole list where one push belongs: `c * u` with a list as `u`."""
    return isinstance(e, TypeError) and "can't multiply sequence" in str(e)


def _list_minus_number(e) -> bool:
    """A whole path where one position belongs: `end - goal` with a list as `end`."""
    return isinstance(e, TypeError) and "unsupported operand" in str(e) and "'list'" in str(e)


def _number_walked(e) -> bool:
    """One position where a sequence of pushes belongs: `imagine(model, x, v, best)` with a number as `best`."""
    return isinstance(e, TypeError) and "object is not iterable" in str(e) and ("'float'" in str(e) or "'int'" in str(e))


# exercise 1: step, one step of the model from a speed of 1 m/s with half a push
STEP_CASES = [(MODEL, 0.0, 1.0, 0.5), (MODEL, 0.0, 0.0, 1.0), (MODEL, 2.0, -0.5, 0.0),
              (Named(list(TRUE), "[0.95, 0.2]"), 1.0, 1.0, -1.0), (Named([1.0, 0.0], "[1.0, 0.0]"), 0.0, 2.0, 1.0),
              (Named([0.5, 1.0], "[0.5, 1.0]"), 3.0, 0.0, -2.0)]
_ST_START = ("def step(model, x, v, u):\n"
             "    # model: [a, c], the learned numbers; the next speed: a * v + c * u\n"
             "    v_next = ...\n"
             "    x_next = x + DT * ...\n"
             "    return x_next, v_next\n")


def _st(speed: str = "model[0] * v + model[1] * u", move: str = "v") -> str:
    text_ = _ST_START.replace("    v_next = ...\n", f"    v_next = {speed}\n", 1)
    return text_.replace("    x_next = x + DT * ...\n", f"    x_next = x + DT * {move}\n", 1)


_ST = _st()
_ST_NEW = _st(move="v_next")
_ST_SWAP = _st(speed="model[1] * v + model[0] * u")
_ST_NO_FRICTION = _st(speed="v + model[1] * u")
_ST_NO_DT = _ST.replace("    x_next = x + DT * v\n", "    x_next = x + v\n", 1)

# exercise 2: imagine, push half a second and brake half a second, from rest
IMAGINE_CASES = [(MODEL, 0.0, 0.0, PUSHES), (MODEL, 0.0, 0.0, Named([1.0] * 20, "[1.0] * 20")),
                 (MODEL, 1.0, 0.5, Named([0.0] * 5, "[0.0] * 5")),
                 (Named(list(TRUE), "[0.95, 0.2]"), 0.0, 0.0, Named([1.0, -1.0, 1.0], "[1.0, -1.0, 1.0]")),
                 (MODEL, 0.0, 0.0, Named([], "[]")), (Named([1.0, 0.0], "[1.0, 0.0]"), 0.0, 1.0, Named([5.0, 5.0], "[5.0, 5.0]"))]
_I_START = ("def imagine(model, x, v, actions):\n"
            "    # actions: one push per step; gives the positions the model expects, one per push\n"
            "    path = []\n"
            "    for u in actions:\n"
            "        x, v = ...\n"
            "        path.append(...)\n"
            "    return path\n")


def _i(run_: str = "step(model, x, v, u)", keep: str = "x") -> str:
    text_ = _I_START.replace("        x, v = ...\n", f"        x, v = {run_}\n", 1)
    return text_.replace("        path.append(...)\n", f"        path.append({keep})\n", 1)


_I = _i()
_I_SPEEDS = _i(keep="v")
_I_PUSH = _i(keep="u")
_I_PAIR = _i(keep="(x, v)")
_I_FIRST = _i(run_="step(model, x, v, actions[0])")
_I_WHOLE = _i(run_="step(model, x, v, actions)")
_I_REST = _i(run_="step(model, 0.0, 0.0, u)")

# exercise 3: plan, the six candidates of CANDIDATES for a goal of 2 m
_BRAKES = Named([[0.0] * 10, [-1.0] * 10, [-1.0] * 5 + [0.0] * 5], "BRAKES")
_TIE = Named([[1.0, -1.0], [-1.0, 1.0]], "[[1.0, -1.0], [-1.0, 1.0]]")
PLAN_CASES = [(MODEL, 0.0, 0.0, CANDIDATES, 2.0), (MODEL, 0.0, 0.0, CANDIDATES, 1.0),
              (MODEL, 0.0, 0.0, CANDIDATES, 3.0), (MODEL, 0.5, 1.0, CANDIDATES, 3.5),
              (Named(list(TRUE), "[0.95, 0.2]"), 0.0, 0.0, CANDIDATES, 2.0), (MODEL, 0.0, 2.0, _BRAKES, 1.0),
              (Named([1.0, 1.0], "[1.0, 1.0]"), 0.0, 0.0, _TIE, 0.0)]
_PL_START = ("def plan(model, x, v, candidates, goal):\n"
             "    # candidates: action sequences to try; goal: the position the cart should end at\n"
             "    best = candidates[0]\n"
             "    for actions in candidates:\n"
             "        end = ...\n"
             "        if abs(end - goal) < abs(imagine(model, x, v, best)[-1] - goal):\n"
             "            best = ...\n"
             "    return best\n")


def _pl(end: str = "imagine(model, x, v, actions)[-1]", keep: str = "actions") -> str:
    text_ = _PL_START.replace("        end = ...\n", f"        end = {end}\n", 1)
    return text_.replace("            best = ...\n", f"            best = {keep}\n", 1)


_PL = _pl()
_PL_FIRST = _pl(end="imagine(model, x, v, actions)[0]")
_PL_END = _pl(keep="end")
_PL_LIST = _pl(end="imagine(model, x, v, actions)")
_PL_ALL = _pl(end="imagine(model, x, v, candidates)[-1]")


EXERCISES = {
    "step": FunctionBox(
        name="step",
        picture=step_picture,
        function="step",
        names={"DT": DT},
        start=_ST_START,
        solution=_ST,
        show=show_value,
        compare=same_value,
        visible=STEP_CASES[:1],
        hidden=STEP_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("new-speed", wrong=_ST_NEW,
                    en="`{call}` gives {got}, and it should give {want}: you move the cart with the new speed `v_next`. In an Euler step, the position moves with the speed the cart has at the start of the step. Which name holds that speed?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verplaatst het karretje met de nieuwe snelheid `v_next`. In een stap van Euler verandert de plek met de snelheid aan het begin van de stap. Welke naam bevat de snelheid van het begin?"),
            Mistake("swap", wrong=_ST_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: you multiply the speed by `model[1]` and the push by `model[0]`. The comment says the next speed is `a * v + c * u`: which place of `model` holds `a`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vermenigvuldigt de snelheid met `model[1]` en de duw met `model[0]`. Het commentaar zegt dat de volgende snelheid `a * v + c * u` is: op welke plek van `model` staat `a`?"),
            Mistake("no-friction", wrong=_ST_NO_FRICTION,
                    en="`{call}` gives {got}, and it should give {want}: you keep all of the speed `v`. The learned number `a` says how much of the speed the cart keeps after the friction of one step: where does `model[0]` go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de hele snelheid `v`. Het geleerde getal `a` zegt hoeveel van de snelheid het karretje overhoudt na de wrijving van één stap: waar hoort `model[0]`?"),
            Mistake("no-dt", wrong=_ST_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}: you add the whole speed to the position, as if a step took 1 second. A step takes `DT` seconds: how far does the cart move in that time?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de hele snelheid bij de plek op, alsof een stap 1 seconde duurt. Een stap duurt `DT` seconden: hoe ver rijdt het karretje in één stap?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the next speed, and the speed the position moves with.",
                      "nl": "Vervang de twee keer `...`: de volgende snelheid, en de snelheid waarmee de plek verandert."},
            "arguments": {"en": "The check calls `{call}`, with a model and three numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(model, x, v, u)`?",
                          "nl": "De check roept `{call}` aan, met een model en drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(model, x, v, u)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `v_next` equal to `model[0] * v + model[1] * u`, and does the position move by `DT * v`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `v_next` gelijk aan `model[0] * v + model[1] * u`, en verandert de plek met `DT * v`?"},
            "almost": {"en": "Right for a speed of 1 m/s and half a push. But `{call}` gives {got}, and it should give {want}. Does your function use the `model`, `x`, `v` and `u` it gets?",
                       "nl": "Goed voor een snelheid van 1 m/s en een halve duw. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `model`, `x`, `v` en `u` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a position and a speed. Does it still end with `return x_next, v_next`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een plek en een snelheid zijn. Eindigt je functie nog met `return x_next, v_next`?"},
            "correct": {"en": "Right: the model expects a speed of 0.941 × 1 + 0.205 × 0.5 = 1.0435 m/s after the step, and the cart moves 0.1 × 1 = 0.1 m with the speed it had. The check also tried a start from rest, a cart that rolls on without a push, the numbers of the simulator itself, a model without friction, and a push backward.",
                        "nl": "Goed: het model verwacht na de stap een snelheid van 0,941 × 1 + 0,205 × 0,5 = 1,0435 m/s, en het karretje rijdt 0,1 × 1 = 0,1 m met de snelheid van het begin. De check probeerde ook een start vanuit stilstand, een karretje dat zonder duw doorrolt, de getallen van de simulator zelf, een model zonder wrijving, en een duw naar achteren."},
        },
    ),
    "imagine": FunctionBox(
        name="imagine",
        picture=imagine_picture,
        function="imagine",
        names={"step": step},
        start=_I_START,
        solution=_I,
        show=show_value,
        compare=same_value,
        visible=IMAGINE_CASES[:1],
        hidden=IMAGINE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("whole-list", error=_list_times_number,
                    en="With `{call}`, your function stops: you give `step` the whole list `actions`, and `step` multiplies one push by a number. Which name holds the push of this round of the loop?",
                    nl="Met `{call}` stopt je functie: je geeft `step` de hele lijst `actions`, en `step` vermenigvuldigt één duw met een getal. Welke naam bevat de duw van deze ronde van de loop?"),
            Mistake("speeds", wrong=_I_SPEEDS,
                    en="`{call}` gives {got}, and it should give {want}: those are the speeds the model expects. `imagine` should give the positions: which name holds the position after the step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de snelheden volgens het model. `imagine` hoort de plekken te geven: welke naam bevat de plek na de stap?"),
            Mistake("push", wrong=_I_PUSH,
                    en="`{call}` gives {got}, and it should give {want}: those are the pushes themselves. `imagine` should give where the model expects the cart after each push: which name holds that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de duwen zelf. `imagine` hoort te geven waar het model het karretje na elke duw verwacht: welke naam bevat dat?"),
            Mistake("pair", wrong=_I_PAIR,
                    en="`{call}` gives {got}, and it should give {want}: you keep the position and the speed of every step together. The path holds only the positions: which of the two goes into `path`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bewaart van elke stap de plek en de snelheid samen. Het pad bevat alleen de plekken: welke van de twee hoort in `path`?"),
            Mistake("first-push", wrong=_I_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: every step gets `actions[0]`, the first push, so the model never brakes. Which name holds the push of this round of the loop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke stap krijgt `actions[0]`, de eerste duw, en het model remt nooit. Welke naam bevat de duw van deze ronde van de loop?"),
            Mistake("from-rest", wrong=_I_REST,
                    en="`{call}` gives {got}, and it should give {want}: every step starts again from rest, at 0. The model should go on from where the step before left the cart: which names hold the position and the speed after the step before?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke stap begint weer vanuit stilstand, op 0. Het model hoort verder te gaan waar de vorige stap het karretje achterliet: welke namen bevatten de plek en de snelheid na de vorige stap?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: one step of the model with the push `u`, and what goes into `path`.",
                      "nl": "Vervang de twee keer `...`: één stap van het model met de duw `u`, en wat er in `path` komt."},
            "arguments": {"en": "The check calls `{call}`, with a model, two numbers and a list of pushes, and the `def` line of your function has another number of names between its parentheses. Can you keep `(model, x, v, actions)`?",
                          "nl": "De check roept `{call}` aan, met een model, twee getallen en een lijst duwen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(model, x, v, actions)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the step `step(model, x, v, u)`, and does `path` get the position `x` after it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de stap `step(model, x, v, u)`, en krijgt `path` daarna de plek `x`?"},
            "almost": {"en": "Right for `PUSHES`. But `{call}` gives {got}, and it should give {want}. Does your function use the `model`, `x`, `v` and `actions` it gets?",
                       "nl": "Goed voor `PUSHES`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `model`, `x`, `v` en `actions` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of positions. Does it still end with `return path`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst plekken zijn. Eindigt je functie nog met `return path`?"},
            "correct": {"en": "Right: 10 positions, one per push. The cart starts to move after the first step, rolls to 0.41 m while the model pushes and brakes, and comes back a little at the end, to 0.40 m. Every step starts from the prediction of the step before: the model imagines on its own output. The check also tried a long push, a cart that rolls on, the numbers of the simulator, no pushes at all, and a model without push.",
                        "nl": "Goed: 10 plekken, één per duw. Na de eerste stap komt het karretje in beweging. Tijdens het duwen en remmen rolt het karretje tot 0,41 m, en aan het eind komt het karretje een stukje terug, tot 0,40 m. Elke stap begint bij de voorspelling van de vorige stap: het model bedenkt verder op de eigen uitvoer. De check probeerde ook een lange duw, een karretje dat doorrolt, de getallen van de simulator, helemaal geen duwen, en een model zonder duw."},
        },
    ),
    "plan": FunctionBox(
        name="plan",
        picture=plan_picture,
        function="plan",
        names={"imagine": imagine},
        start=_PL_START,
        solution=_PL,
        show=show_value,
        compare=same_value,
        visible=PLAN_CASES[:1],
        hidden=PLAN_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("whole-list", error=_list_minus_number,
                    en="With `{call}`, your function stops: `end` is the whole imagined path, and `end - goal` needs one position. Which position of the path tells where the cart ends?",
                    nl="Met `{call}` stopt je functie: `end` is het hele bedachte pad, en `end - goal` heeft één plek nodig. Welke plek van het pad zegt waar het karretje eindigt?"),
            Mistake("all-candidates", error=_list_times_number,
                    en="With `{call}`, your function stops: `imagine` gets the list of all candidates, where one sequence of pushes belongs. Which name holds the candidate of this round of the loop?",
                    nl="Met `{call}` stopt je functie: `imagine` krijgt de lijst met alle kandidaten, en hoort één reeks duwen te krijgen. Welke naam bevat de kandidaat van deze ronde van de loop?"),
            Mistake("end", error=_number_walked,
                    en="With `{call}`, your function stops: `best` becomes a position, `end`, and the next round hands that number to `imagine` as if it were a sequence of pushes. Which name holds the sequence that ends closer to the goal?",
                    nl="Met `{call}` stopt je functie: `best` wordt een plek, `end`, en de volgende ronde geeft dat getal aan `imagine` alsof het een reeks duwen is. Welke naam bevat de reeks met het einde dichter bij het doel?"),
            Mistake("first", wrong=_PL_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: `[0]` is the first position of the path, after one step, and every candidate starts the same. Where does the cart end, at which place of the path?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `[0]` is de eerste plek van het pad, na één stap, en elke kandidaat begint hetzelfde. Waar eindigt het karretje, op welke plek van het pad?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: where the model expects the cart to end with `actions`, and what `best` becomes.",
                      "nl": "Vervang de twee keer `...`: waar het model het karretje met `actions` aan het eind verwacht, en wat `best` wordt."},
            "arguments": {"en": "The check calls `{call}`, with a model, two numbers, a list of candidates and a goal, and the `def` line of your function has another number of names between its parentheses. Can you keep `(model, x, v, candidates, goal)`?",
                          "nl": "De check roept `{call}` aan, met een model, twee getallen, een lijst kandidaten en een doel, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(model, x, v, candidates, goal)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `end` equal to `imagine(model, x, v, actions)[-1]`, and does `best` become `actions`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `end` gelijk aan `imagine(model, x, v, actions)[-1]`, en wordt `best` gelijk aan `actions`?"},
            "almost": {"en": "Right for a goal of 2 m. But `{call}` gives {got}, and it should give {want}. Does your function use the `model`, `x`, `v`, `candidates` and `goal` it gets?",
                       "nl": "Goed voor een doel van 2 m. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `model`, `x`, `v`, `candidates` en `goal` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give one of the candidates. Does it still end with `return best`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet één van de kandidaten zijn. Eindigt je functie nog met `return best`?"},
            "correct": {"en": "Right: pushing for 10 steps, 1 s, and then rolling ends at 2.01 m in the model, the closest of the six to 2 m. In the simulator, the same pushes end at 2.08 m: the model is a little off, and the pick is still right. The check also tried goals of 1 m and 3 m, a cart that is already moving, the numbers of the simulator, three ways to brake, and a tie, where the first candidate stays.",
                        "nl": "Goed: 10 stappen duwen, 1 s, en dan uitrollen eindigt in het model op 2,01 m, van de zes het dichtst bij 2 m. In de simulator eindigen dezelfde duwen op 2,08 m: het model zit er een beetje naast, en de keuze klopt toch. De check probeerde ook doelen van 1 m en 3 m, een karretje dat al rijdt, de getallen van de simulator, drie manieren van remmen, en een gelijke stand, waarbij de eerste kandidaat blijft."},
        },
    ),
}

CASES = [
    ("step", _ST_START, "empty", None),
    ("step", _ST, "correct", None),
    ("step", _ST_NEW, "wrong", "new-speed"),
    ("step", _ST_SWAP, "wrong", "swap"),
    ("step", _ST_NO_FRICTION, "wrong", "no-friction"),
    ("step", _ST_NO_DT, "wrong", "no-dt"),
    ("step", _st(move="..."), "wrong", "dots-left"),
    ("step", "def step(model, x, v, u):\n"
             "    a, c = model\n"
             "    return x + v * DT, a * v + c * u\n", "correct", None),
    ("step", "def step(model, x, v, u):\n    return 0.1, 1.0435\n", "almost", None),
    ("imagine", _I_START, "empty", None),
    ("imagine", _I, "correct", None),
    ("imagine", _I_WHOLE, "error", "whole-list"),
    ("imagine", _I_SPEEDS, "wrong", "speeds"),
    ("imagine", _I_PUSH, "wrong", "push"),
    ("imagine", _I_PAIR, "wrong", "pair"),
    ("imagine", _I_FIRST, "wrong", "first-push"),
    ("imagine", _I_REST, "wrong", "from-rest"),
    ("imagine", _i(keep="..."), "wrong", "dots-left"),
    ("imagine", "def imagine(model, x, v, actions):\n"
                "    path = []\n"
                "    for i in range(len(actions)):\n"
                "        x, v = step(model, x, v, actions[i])\n"
                "        path = path + [x]\n"
                "    return path\n", "correct", None),
    ("imagine", f"def imagine(model, x, v, actions):\n    return {imagine(MODEL, 0.0, 0.0, PUSHES)!r}\n", "almost", None),
    ("plan", _PL_START, "empty", None),
    ("plan", _PL, "correct", None),
    ("plan", _PL_LIST, "error", "whole-list"),
    ("plan", _PL_ALL, "error", "all-candidates"),
    ("plan", _pl(keep="candidates"), "error", "all-candidates"),
    ("plan", _PL_END, "error", "end"),
    ("plan", _PL_FIRST, "wrong", "first"),
    ("plan", _pl(keep="..."), "wrong", "dots-left"),
    ("plan", "def plan(model, x, v, candidates, goal):\n"
             "    ends = [abs(imagine(model, x, v, a)[-1] - goal) for a in candidates]\n"
             "    return candidates[ends.index(min(ends))]\n", "correct", None),
    ("plan", "def plan(model, x, v, candidates, goal):\n    return [1.0] * 10 + [0.0] * 10\n", "almost", None),
]
