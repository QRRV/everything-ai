# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-simulators: a tiny physics simulator for a bouncing ball. One Euler step for the height and
the speed of a falling ball (fall), the contact with the floor: below the floor and moving down, the speed turns
around and keeps a part e of itself (bounce), and the loop that takes the steps and records the heights (simulate).
The exact path of a ball, the energy that shows whether a simulator keeps to the physics, the figures of the idea, the
slider over the time step, and the pictures of the learner's work. Nothing here is random: every run gives the same."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")


# --- the physics of the ball -------------------------------------------------------------------------------------------

G = 9.81          # gravity, in meters per second per second
DROP = 1.0        # the ball is let go at 1 m above the floor, at rest
SECONDS = 4.0     # how long the simulations of the slider and the pictures run
E_TENNIS = 0.75   # a tennis ball keeps about three quarters of its speed in a bounce (rules of tennis, from the rebound)
E_GUESS = 0.9     # the simulator of the reality gap guesses a bouncier ball


def fall(y, v, dt):
    """One Euler step of a falling ball: the height changes by the speed, the speed by gravity, both with the values at
    the start of the step."""
    return y + v * dt, v - G * dt


def bounce(y, v, e):
    """The contact with the floor: a ball below the floor that still moves down turns around, and keeps a part e of
    its speed."""
    if y < 0:
        if v < 0:
            v = -e * v
    return y, v


def simulate(y, v, dt, seconds, e):
    """The height at the start and after every step of dt: one step, then the contact, then the record."""
    heights = [y]
    for i in range(round(seconds / dt)):
        y, v = fall(y, v, dt)
        y, v = bounce(y, v, e)
        heights.append(y)
    return heights


def energy(y, v) -> float:
    """The energy of the ball per kilogram, in joules: from its height and from its speed. A ball that bounces without
    loss (e = 1) keeps it the same."""
    return G * y + v * v / 2


def times(dt: float, seconds: float = SECONDS) -> list:
    return [i * dt for i in range(round(seconds / dt) + 1)]


def exact_height(t: float, e: float, y0: float = DROP) -> float:
    """The height of a ball let go at rest at y0 at time t, worked out exactly: parabolas between the bounces, each
    bounce keeping a part e of the speed."""
    t_hit = math.sqrt(2 * y0 / G)
    if t <= t_hit:
        return y0 - G * t * t / 2
    start, speed = t_hit, e * G * t_hit
    for _ in range(200):
        flight = 2 * speed / G
        if flight < 1e-9:
            return 0.0
        if t <= start + flight:
            s = t - start
            return speed * s - G * s * s / 2
        start, speed = start + flight, e * speed
    return 0.0


def bounce_times(e: float, n: int, y0: float = DROP) -> list:
    """When the ball hits the floor the first n times, exactly."""
    t_hit = math.sqrt(2 * y0 / G)
    out, start, speed = [t_hit], t_hit, e * G * t_hit
    while len(out) < n:
        start += 2 * speed / G
        speed *= e
        out.append(start)
    return out


def tops(heights) -> list:
    """The highest point of every bounce after the drop: the local tops of the heights."""
    return [heights[i] for i in range(1, len(heights) - 1) if heights[i] > heights[i - 1] and heights[i] >= heights[i + 1]]


def sink(heights) -> float:
    """How far the ball goes below the floor at most, in meters (0 when never)."""
    return max(0.0, -min(heights))


def summary(dt: float, e: float = 1.0) -> dict:
    """What the slider says about a simulation of SECONDS with steps of dt."""
    hs = simulate(DROP, 0.0, dt, SECONDS, e)
    return {"sink": sink(hs), "tops": tops(hs), "steps": round(1 / dt)}


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    t_hit = math.sqrt(2 * DROP / G)
    guess, real = bounce_times(E_GUESS, 3), bounce_times(E_TENNIS, 3)
    tennis = simulate(DROP, 0.0, 0.01, SECONDS, E_TENNIS)
    largest = max(dt for dt in DTS if all(t <= DROP + 0.1 for t in summary(dt)["tops"]))
    return {"t_hit": t_hit, "v_hit": G * t_hit, "gain": G * G * 0.1 * 0.1 / 2,
            "third_guess": guess[2], "third_real": real[2], "top_guess": E_GUESS ** 2 * DROP, "top_real": E_TENNIS ** 2 * DROP,
            "tennis_tops": tops(tennis)[:3], "exact_tops": [E_TENNIS ** (2 * k) * DROP for k in (1, 2, 3)],
            "largest_within_10cm": largest}


def example_lines() -> list:
    """What the worked example prints, line by line: the time to the floor and the speed there, then for four time
    steps the centimeters of one step at that speed and the steps for one simulated second."""
    t = (2 * DROP / G) ** 0.5
    speed = G * t
    return [f"{round(t, 3)} {round(speed, 2)}"] + [f"{dt} {round(speed * dt * 100, 1)} {round(1 / dt)}"
                                                    for dt in (0.1, 0.05, 0.01, 0.002)]


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_MONO = "font-family:var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 0.45, 16, 2; a decimal comma in Dutch, and a real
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


def _svg(w_: float, h_: float, alt: str, body: str) -> str:
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.5rem;'
            f'max-width:min(100%,{round(w_)}px)"><svg viewBox="0 0 {round(w_)} {round(h_)}" aria-hidden="true" '
            f'style="width:100%;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums">{body}'
            f'</svg></figure>')


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "",
          mono: bool = False, halo: bool = False) -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    style += ";" + _MONO if mono else ""
    style += ";stroke:var(--ea-page);stroke-width:4px;stroke-linejoin:round;paint-order:stroke" if halo else ""
    return f'<text x="{round(x, 1)}" y="{round(y, 1)}" style="{style}">{html.escape(s)}</text>'


def _line(x0, y0, x1, y1, role: str = "ink", width: float = 1.5, dashed: bool = False) -> str:
    dash = ";stroke-dasharray:5 4" if dashed else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" style="stroke:var(--ea-{role});'
            f'stroke-width:{width};stroke-linecap:round{dash}"/>')


def _arrow(x0, y0, x1, y1, role: str = "ink-2", width: float = 1.4, dashed: bool = False, head: float = 6) -> str:
    """A line from (x0, y0) to (x1, y1) with a head at the end."""
    d = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by = x1 - ux * head, y1 - uy * head
    px, py = -uy * head * 0.5, ux * head * 0.5
    tip = (f'<polygon points="{x1:.1f},{y1:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
           f'style="fill:var(--ea-{role})"/>')
    return _line(x0, y0, bx, by, role, width, dashed) + tip


def _box(x, y, w_, h_, round_: float = 4, fill: str = "page", stroke: str = "ink", width: float = 1.3) -> str:
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w_:.1f}" height="{h_:.1f}" rx="{round_}" '
            f'style="fill:var(--ea-{fill});stroke:var(--ea-{stroke});stroke-width:{width}"/>')


def _dot(x, y, role: str = "ink", r: float = 3.2, hollow: bool = False) -> str:
    style = (f"fill:var(--ea-page);stroke:var(--ea-{role});stroke-width:1.6" if hollow
             else f"fill:var(--ea-{role})")
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="{style}"/>'


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {
        "loop": "One step of a simulator",
        "alt_loop": "Four boxes from top to bottom, joined by arrows: the ball at time t, with its height y and speed v; one Euler step of dt, y + v·dt and v − g·dt; the contact with the floor, where a ball below the floor that moves down turns its speed, v = −e·v; and the record of the height, at t + dt. An arrow goes back from the last box to the first: the next step.",
        "key_loop": "The simulator takes this loop again and again, every dt seconds of simulated time. A simulator such as MuJoCo does the same for every body of a robot at once, with forces of motors, springs and friction beside gravity.",
        "boxes": [("the ball at time t", "height y, speed v"),
                  ("1. one Euler step of dt", "y + v·dt  and  v − g·dt"),
                  ("2. contact: below the floor, moving down?", "then the speed turns: v = −e·v"),
                  ("3. record the height", "the time is now t + dt")],
        "next": ("next", "step"),
        "gap": "One drop, two balls",
        "alt_gap": "The height of a ball dropped from 1 m, over 2.5 seconds. Solid: a real tennis ball, which keeps about 0.75 of its speed in a bounce. Dashed: a simulator that guesses 0.9. The simulated ball bounces higher and hits the floor for the third time at 2.00 s; the real one at 1.64 s, marked with dots.",
        "key_gap": "Solid: a real tennis ball, e about 0.75. Dashed: a simulator that guesses e = 0.9. Dots: the third time each ball hits the floor.",
        "x": "time (s)", "y": "height (m)",
    },
    "nl": {
        "loop": "Eén stap van een simulator",
        "alt_loop": "Vier vakken van boven naar beneden, verbonden door pijlen: de bal op tijd t, met hoogte y en snelheid v; één stap van Euler van dt, y + v·dt en v − g·dt; het contact met de vloer, waar een bal onder de vloer met een snelheid omlaag omdraait, v = −e·v; en het bijhouden van de hoogte, op t + dt. Een pijl gaat van het laatste vak terug naar het eerste: de volgende stap.",
        "key_loop": "De simulator doorloopt deze kring steeds opnieuw, elke dt seconden gesimuleerde tijd. Een simulator als MuJoCo doet hetzelfde voor elk lichaam van een robot tegelijk, met krachten van motoren, veren en wrijving naast de zwaartekracht.",
        "boxes": [("de bal op tijd t", "hoogte y, snelheid v"),
                  ("1. één stap van Euler van dt", "y + v·dt  en  v − g·dt"),
                  ("2. contact: onder de vloer, naar beneden?", "dan draait de snelheid om: v = −e·v"),
                  ("3. houd de hoogte bij", "de tijd is nu t + dt")],
        "next": ("volgende", "stap"),
        "gap": "Eén val, twee ballen",
        "alt_gap": "De hoogte van een bal, losgelaten op 1 m, in 2,5 seconden. Doorgetrokken: een echte tennisbal, met ongeveer 0,75 van de snelheid over na een stuit. Gestreept: een simulator met een schatting van 0,9. De gesimuleerde bal stuitert hoger en raakt de vloer voor de derde keer op 2,00 s; de echte op 1,64 s, met stippen gemarkeerd.",
        "key_gap": "Doorgetrokken: een echte tennisbal, e ongeveer 0,75. Gestreept: een simulator met als schatting e = 0,9. Stippen: de derde keer dat elke bal de vloer raakt.",
        "x": "tijd (s)", "y": "hoogte (m)",
    },
}

LOOP_W, LOOP_H = 330, 236
_BX, _BW, _BH, _BGAP = 8, 262, 40, 18


def loop_html(lang: str) -> str:
    """The loop of one step: the ball now, the Euler step, the contact, the record, and back."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body = ""
    top = 8
    for i, (head, sub) in enumerate(w["boxes"]):
        y = top + i * (_BH + _BGAP)
        body += _box(_BX, y, _BW, _BH, 5, "page", "ink" if i else "ink-2", 1.3)
        body += _text(_BX + 10, y + 16, head, 12, "ink", "start", "bold")
        body += _text(_BX + 10, y + 32, sub, 11, "ink-2", "start", mono=i in (1, 2))
        if i:
            body += _arrow(_BX + _BW / 2, y - _BGAP + 1, _BX + _BW / 2, y - 2, "ink-2", 1.4)
    # back from the last box to the first, along the right
    last = top + 3 * (_BH + _BGAP) + _BH / 2
    first = top + _BH / 2
    rx = _BX + _BW + 26
    body += _line(_BX + _BW + 2, last, rx, last, "ink-2", 1.4)
    body += _line(rx, last, rx, first, "ink-2", 1.4)
    body += _arrow(rx, first, _BX + _BW + 3, first, "ink-2", 1.4)
    mid = (first + last) / 2
    body += _text(rx, mid - 2, w["next"][0], 11, "ink-2", "middle", halo=True)
    body += _text(rx, mid + 12, w["next"][1], 11, "ink-2", "middle", halo=True)
    return _title(w["loop"]) + _svg(LOOP_W, LOOP_H, w["alt_loop"], body) + _note(w["key_loop"])


GAP_SECONDS = 2.5


def gap_html(lang: str) -> str:
    """The same drop, for a real tennis ball and for a simulator that guesses a bouncier ball."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    ts = [i * 0.005 for i in range(round(GAP_SECONDS / 0.005) + 1)]
    p = chart.Panel((0, GAP_SECONDS), (-0.05, 1.1), xlabel=w["x"], ylabel=w["y"],
                    xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 0.5, 1])
    p.line(ts, [exact_height(t, E_GUESS) for t in ts], "ink-3", 2.0, dashed=True)
    p.line(ts, [exact_height(t, E_TENNIS) for t in ts], "ink", 2.2)
    guess, real = bounce_times(E_GUESS, 3)[2], bounce_times(E_TENNIS, 3)[2]
    p.points([real], [0.0], "ink", 4.5)
    p.points([guess], [0.0], "ink-3", 4.5, hollow=True)
    return _title(w["gap"]) + _plot([p], w["alt_gap"], lang, 220) + _note(w["key_gap"])


# --- the slider: the time step -----------------------------------------------------------------------------------------

DTS = (0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1)   # the stops of the slider, in seconds
DT = 0.01                                          # where the slider starts

EXPLORE_TEXT = {
    "en": {"title": "A bouncing ball, steps of dt = {dt} s", "x": "time (s)", "y": "height (m)",
           "alt": "The height of a ball dropped from 1 m that keeps all its speed in a bounce, over 4 seconds: the exact path dashed, back to 1 m every bounce, and the simulation with steps of {dt} s solid.",
           "key": "Dashed: the exact path, back to 1 m every bounce. Solid: the simulation. The floor is at 0.",
           "said": "**dt = {dt} s**, {n} steps per simulated second: the ball sinks up to {sink} cm into the floor, and its bounces reach {tops} m instead of 1 m.",
           "close": "**dt = {dt} s**, {n} steps per simulated second: the ball sinks at most {sink} cm into the floor, and its bounces reach {tops} m instead of 1 m: close, for {n} steps per second."},
    "nl": {"title": "Een stuiterende bal, stappen van dt = {dt} s", "x": "tijd (s)", "y": "hoogte (m)",
           "alt": "De hoogte van een bal, losgelaten op 1 m, met de hele snelheid over na een stuit, in 4 seconden: de exacte baan gestreept, na elke stuit terug op 1 m, en de simulatie met stappen van {dt} s doorgetrokken.",
           "key": "Gestreept: de exacte baan, na elke stuit terug op 1 m. Doorgetrokken: de simulatie. De vloer ligt op 0.",
           "said": "**dt = {dt} s**, {n} stappen per gesimuleerde seconde: de bal zakt tot {sink} cm in de vloer, en de stuiten komen tot {tops} m in plaats van 1 m.",
           "close": "**dt = {dt} s**, {n} stappen per gesimuleerde seconde: de bal zakt hoogstens {sink} cm in de vloer, en de stuiten komen tot {tops} m in plaats van 1 m: dichtbij, voor {n} stappen per seconde."},
}


def _stop(dt) -> float:
    try:
        dt = float(dt)
    except (TypeError, ValueError, OverflowError):
        dt = DT
    if not math.isfinite(dt):
        dt = DT
    return min(DTS, key=lambda v: abs(math.log(v) - math.log(max(dt, 1e-6))))


def _tops_text(values: list, lang: str, digits: int = 2) -> str:
    shown = [num(t, lang, digits) for t in values]
    word = {"en": " and ", "nl": " en "}[lang]
    return shown[0] if len(shown) == 1 else ", ".join(shown[:-1]) + word + shown[-1]


def dt_said(dt, lang: str) -> str:
    dt = _stop(dt)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    s = summary(dt)
    close = max(s["tops"]) <= DROP + 0.05
    args = {"dt": num(dt, lang, 3), "n": round(1 / dt), "sink": num(s["sink"] * 100, lang, 1),
            "tops": _tops_text(s["tops"], lang, 3 if close else 2)}
    return (w["close"] if close else w["said"]).format(**args)


def _height_panel(title: str, w: dict, lo: float = -0.5, hi: float = 2.4) -> chart.Panel:
    return chart.Panel((0, SECONDS), (lo, hi), title=title, xlabel=w["x"], ylabel=w["y"],
                       xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2] if hi > 1.5 else [0, 0.5, 1])


def dt_frame(dt, lang: str) -> tuple:
    """The exact path dashed and the simulation solid, with steps of dt: (the figure, what it says)."""
    dt = _stop(dt)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    p = _height_panel(w["title"].format(dt=num(dt, lang, 3)), w)
    fine = [i * 0.005 for i in range(round(SECONDS / 0.005) + 1)]
    p.line([0, SECONDS], [0, 0], "axis", 1.0)
    p.line(fine, [exact_height(t, 1.0) for t in fine], "ink-3", 2.0, dashed=True)
    p.line(times(dt), simulate(DROP, 0.0, dt, SECONDS, 1.0), "ink", 2.0)
    body = _plot([p], w["alt"].format(dt=num(dt, lang, 3)), lang) + _note(w["key"])
    return body, dt_said(dt, lang)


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


def as_pair(v):
    """v as (height, speed), two finite floats, or None: a tuple or a list of two numbers."""
    if not isinstance(v, (list, tuple)) or len(v) != 2:
        return None
    out = (_number(v[0]), _number(v[1]))
    return None if None in out else out


def same_pair(got, want) -> bool:
    """The same height and speed, within a billionth."""
    g, w = as_pair(got), as_pair(want)
    return (g is not None and w is not None
            and all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9) for a, b in zip(g, w)))


def as_heights(v):
    """v as a list of finite floats, or None: a list or a tuple of numbers."""
    if not isinstance(v, (list, tuple)) or len(v) > 100000:
        return None
    out = [_number(x) for x in v]
    return None if any(x is None for x in out) else out


def same_heights(got, want) -> bool:
    """The same heights, step by step, within a billionth of a meter."""
    g, w = as_heights(got), as_heights(want)
    return (g is not None and w is not None and len(g) == len(w)
            and all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9) for a, b in zip(g, w)))


def _clipped(values, lo: float, hi: float) -> list:
    return [min(max(v, lo - 0.05), hi + 0.05) for v in values]


# --- the pictures under the checks -------------------------------------------------------------------------------------

FALL_DT, FALL_STEPS = 0.1, 5                                   # the picture of fall: five steps of 0.1 s from 1 m
TOUCHES = ((0.03, -2.0), (-0.03, -4.0), (-0.01, 2.0), (0.02, 1.5))   # the picture of bounce: height and speed
TOUCH_E = 0.75
SIM_CASE = (DROP, 0.0, 0.01, SECONDS, E_TENNIS)                 # the picture of simulate: the tennis ball

PICTURE_TEXT = {
    "en": {
        "fall": {
            "title": "Your steps",
            "head": "A ball let go at 1 m, in five of your steps of 0.1 s, in blue; the course's steps dashed, and the exact fall solid.",
            "x": "time (s)", "y": "height (m)",
            "none": "Your function gives no pair of numbers yet: your steps show here when it does.",
            "same": "Your steps are the course's. After 0.4 s your ball is at {mine} m, and the exact fall at {exact} m: each step uses the speed at its start, while the ball speeds up during the step.",
            "other": "Your steps differ from the course's: after 0.4 s your ball is at {mine} m and moves at {v} m/s, and the course's at {want} m and {wv} m/s.",
        },
        "bounce": {
            "title": "Your contact",
            "head": "Four moments just after a step, with e = 0.75: the speed after the step dashed, the right speed after the contact solid, and yours in blue, each as an arrow from the ball. The line is the floor.",
            "cases": ("above, down", "below, down", "below, up", "above, up"),
            "right": "right {v}",
            "yours": "yours {v}",
            "none": "Your function gives no pair of numbers yet: the four moments show here when it does.",
            "same": "All four are right: only the ball below the floor that still moves down turns around, and keeps 0.75 of its speed.",
            "other": "{n} of the four moments differ from the right contact.",
            "other_one": "1 of the four moments differs from the right contact.",
            "height": "Your function changes the height too: the contact turns only the speed.",
        },
        "simulate": {
            "title": "Your simulator",
            "head": "A tennis ball let go at 1 m, e = 0.75, in steps of 0.01 s for 4 s: your heights in blue, the course's solid, and the exact path of the ball dashed.",
            "x": "time (s)", "y": "height (m)",
            "none": "Your function gives no list of heights yet: your ball shows here when it does.",
            "same": "Your simulator is the course's: the ball bounces up to {tops} m. Exactly, a ball with e = 0.75 reaches {exact} m: steps of 0.01 s make it a little too lively.",
            "length": "Your list has {n} heights, and 4 s in steps of 0.01 s gives {m}: the start, and one height after every step.",
            "through": "Your ball falls through the floor, down to {low} m: does every step end with the contact?",
            "other": "Your heights differ from the course's in {n} of the {m} steps, by up to {big} m.",
        },
    },
    "nl": {
        "fall": {
            "title": "Jouw stappen",
            "head": "Een bal, losgelaten op 1 m, in vijf stappen van 0,1 s van jouw functie, in blauw; de stappen van de course gestreept, en de exacte val doorgetrokken.",
            "x": "tijd (s)", "y": "hoogte (m)",
            "none": "Je functie geeft nog geen paar getallen: je stappen verschijnen hier zodra je functie dat doet.",
            "same": "Je stappen zijn gelijk aan de stappen van de course. Na 0,4 s is je bal op {mine} m, en de exacte val op {exact} m: elke stap gebruikt de snelheid bij het begin, terwijl de bal tijdens de stap sneller gaat.",
            "other": "Je stappen wijken af van de stappen van de course: na 0,4 s is je bal op {mine} m met {v} m/s, en de bal van de course op {want} m met {wv} m/s.",
        },
        "bounce": {
            "title": "Jouw contact",
            "head": "Vier momenten vlak na een stap, met e = 0,75: de snelheid na de stap gestreept, de goede snelheid na het contact doorgetrokken, en jouw snelheid in blauw, elk als pijl vanaf de bal. De lijn is de vloer.",
            "cases": ("boven, omlaag", "onder, omlaag", "onder, omhoog", "boven, omhoog"),
            "right": "goed {v}",
            "yours": "jij {v}",
            "none": "Je functie geeft nog geen paar getallen: de vier momenten verschijnen hier zodra je functie dat doet.",
            "same": "Alle vier kloppen: alleen een bal onder de vloer met een snelheid omlaag draait om, en houdt 0,75 van de snelheid over.",
            "other": "{n} van de vier momenten wijken af van het goede contact.",
            "other_one": "1 van de vier momenten wijkt af van het goede contact.",
            "height": "Je functie verandert ook de hoogte: het contact draait alleen de snelheid om.",
        },
        "simulate": {
            "title": "Jouw simulator",
            "head": "Een tennisbal, losgelaten op 1 m, e = 0,75, in stappen van 0,01 s gedurende 4 s: jouw hoogtes in blauw, de hoogtes van de course doorgetrokken, en de exacte baan van de bal gestreept.",
            "x": "tijd (s)", "y": "hoogte (m)",
            "none": "Je functie geeft nog geen lijst met hoogtes: je bal verschijnt hier zodra je functie dat doet.",
            "same": "Je simulator is gelijk aan de simulator van de course: de bal stuitert tot {tops} m. Precies uitgerekend komt een bal met e = 0,75 tot {exact} m: stappen van 0,01 s maken de bal iets te levendig.",
            "length": "Je lijst heeft {n} hoogtes, en 4 s in stappen van 0,01 s geeft er {m}: het begin, en één hoogte na elke stap.",
            "through": "Je bal valt door de vloer, tot {low} m: eindigt elke stap met het contact?",
            "other": "Je hoogtes wijken in {n} van de {m} stappen af van de hoogtes van de course, tot {big} m.",
        },
    },
}


def fall_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["fall"]
    head = _note(w["head"])
    fn = _fn(seen)

    def run(f):
        y, v, out = DROP, 0.0, [(DROP, 0.0)]
        for _ in range(FALL_STEPS):
            got = as_pair(f(y, v, FALL_DT))
            if got is None:
                return None
            y, v = got
            out.append(got)
        return out

    mine = None if fn is None else _call(lambda: run(fn))
    if mine is None or mine is _STOPPED or mine is _SLOW:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    want = run(fall)
    ts = [i * FALL_DT for i in range(FALL_STEPS + 1)]
    lo, hi = -0.15, 1.2
    p = chart.Panel((0, FALL_DT * FALL_STEPS), (lo, hi), xlabel=w["x"], ylabel=w["y"],
                    xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 0.5, 1])
    t_hit = math.sqrt(2 * DROP / G)
    fine = [t_hit * i / 60 for i in range(61)]
    p.line([0, FALL_DT * FALL_STEPS], [0, 0], "axis", 1.0)
    p.line(fine, [exact_height(t, 1.0) for t in fine], "ink", 2.2)
    p.line(ts, [y for y, _ in want], "ink-3", 2.0, dashed=True)
    p.points(ts, [y for y, _ in want], "ink-3", 3.0)
    p.line(ts, _clipped([y for y, _ in mine], lo, hi), "pred", 2.0)
    p.points(ts, _clipped([y for y, _ in mine], lo, hi), "pred", 3.6, hollow=True)
    if all(same_pair(a, b) for a, b in zip(mine, want)):
        say = w["same"].format(mine=num(mine[4][0], lang, 2), exact=num(exact_height(0.4, 1.0), lang, 2))
    else:
        say = w["other"].format(mine=num(mine[4][0], lang, 2), v=num(mine[4][1], lang, 2),
                                want=num(want[4][0], lang, 2), wv=num(want[4][1], lang, 2))
    out = head + _plot([p], w["title"], lang) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


TOUCH_W, TOUCH_H = 330, 196
_FLOOR = 94
_PX_PER_M = 1200      # heights: 1 cm is 12 px
_PX_PER_MS = 8        # speeds: 1 m/s is 8 px


def _speed_arrow(x, y, v, role: str, dashed: bool = False) -> str:
    if abs(v) < 1e-9:
        return _dot(x, y, role, 2.2)
    end = y - max(-36, min(36, v * _PX_PER_MS))
    return _arrow(x, y, x, end, role, 1.8, dashed, head=5)


def _speed_label(v: float, lang: str) -> str:
    return num(v, lang, 2) if abs(v) < 1000 else "…"


def bounce_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["bounce"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [as_pair(fn(y, v, TOUCH_E)) for y, v in TOUCHES])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    body = _line(4, _FLOOR, TOUCH_W - 4, _FLOOR, "ink-2", 2.0)
    wrong, moved = 0, False
    for i, ((y, v), mine) in enumerate(zip(TOUCHES, got)):
        cx = 45 + 80 * i
        right = bounce(y, v, TOUCH_E)
        ok = same_pair(mine, right)
        wrong += not ok
        moved = moved or not math.isclose(mine[0], y, abs_tol=1e-9)
        by = _FLOOR - max(-0.06, min(0.06, y)) * _PX_PER_M
        body += _text(cx, 14, w["cases"][i], 11, "ink-2", "middle")
        body += f'<circle cx="{cx:.1f}" cy="{by:.1f}" r="6" style="fill:var(--ea-ink-3);fill-opacity:0.35;stroke:var(--ea-ink-2);stroke-width:1.2"/>'
        body += _speed_arrow(cx - 14, by, v, "ink-3", dashed=True)
        body += _speed_arrow(cx, by, right[1], "ink")
        body += _speed_arrow(cx + 14, by, mine[1], "pred" if ok else "loss")
        body += _text(cx, 172, w["right"].format(v=_speed_label(right[1], lang)), 11, "ink", "middle")
        body += _text(cx, 187, w["yours"].format(v=_speed_label(mine[1], lang)), 11, "pred" if ok else "loss", "middle", "bold")
    say = w["same"] if wrong == 0 else w["other_one"] if wrong == 1 else w["other"].format(n=wrong)
    if moved:
        say += " " + w["height"]
    out = head + _svg(TOUCH_W, TOUCH_H, w["title"], body) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


def simulate_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["simulate"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: fn(*SIM_CASE))
    hs = None if got is _STOPPED or got is _SLOW else as_heights(got)
    if not hs:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    want = simulate(*SIM_CASE)
    ts = times(SIM_CASE[2])
    lo, hi = -0.2, 1.1
    p = chart.Panel((0, SECONDS), (lo, hi), xlabel=w["x"], ylabel=w["y"], xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1])
    p.line([0, SECONDS], [0, 0], "axis", 1.0)
    fine = [i * 0.005 for i in range(round(SECONDS / 0.005) + 1)]
    p.line(fine, [exact_height(t, E_TENNIS) for t in fine], "ink-3", 1.8, dashed=True)
    p.line(ts, want, "ink", 2.2)
    n = min(len(hs), len(ts))
    p.line(ts[:n], _clipped(hs[:n], lo, hi), "pred", 2.0)
    if same_heights(hs, want):
        say = w["same"].format(tops=_tops_text(tops(want)[:3], lang),
                               exact=_tops_text([E_TENNIS ** (2 * k) * DROP for k in (1, 2, 3)], lang))
    elif len(hs) != len(want):
        say = w["length"].format(n=len(hs), m=len(want))
    elif min(hs) < -0.2:
        say = w["through"].format(low=num(min(hs), lang, 2))
    else:
        diff = [abs(a - b) for a, b in zip(hs, want)]
        say = w["other"].format(n=sum(d > 1e-9 for d in diff), m=len(want) - 1, big=num(max(diff), lang, 3))
    out = head + _plot([p], w["title"], lang) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["fall", "bounce", "simulate", "gap"]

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
    """A value the way code writes it, as code: `(0.8, -2.981)`, `[1.0, 1.0, 0.999, …]`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _early_error(e) -> bool:
    return isinstance(e, UnboundLocalError)


def _small_g_error(e) -> bool:
    return isinstance(e, NameError) and not isinstance(e, UnboundLocalError) and "'g'" in str(e)


def _missing_error(e) -> bool:
    return isinstance(e, TypeError) and "positional argument" in str(e)


# exercise 1: fall, a ball at 1 m that falls at 2 m/s first, then from rest, thrown up, at the floor and a long step
FALL_CASES = [(1.0, -2.0, 0.1), (1.0, 0.0, 0.1), (0.5, 3.0, 0.02), (0.0, -4.0, 0.001), (2.0, 1.0, 0.5)]
_F_START = ("def fall(y, v, dt):\n"
            "    # y: the height above the floor in meters, v: the speed upward in meters per second\n"
            "    # dt: the time step in seconds, G: gravity, 9.81 meters per second per second\n"
            "    new_y = ...\n"
            "    new_v = ...\n"
            "    return new_y, new_v\n")


def _f(height: str = "y + v * dt", speed: str = "v - G * dt") -> str:
    out = _F_START.replace("    new_y = ...\n", f"    new_y = {height}\n", 1)
    return out.replace("    new_v = ...\n", f"    new_v = {speed}\n", 1)


_F = _f()
_F_UP = _f(speed="v + G * dt")
_F_SPEED_NO_DT = _f(speed="v - G")
_F_HEIGHT_NO_DT = _f(height="y + v")
_F_DOWN = _f(height="y - v * dt")
_F_NEW_SPEED = (_F_START.replace("    new_y = ...\n    new_v = ...\n",
                                 "    new_v = v - G * dt\n    new_y = y + new_v * dt\n", 1))
_F_SWAP = _F.replace("    return new_y, new_v\n", "    return new_v, new_y\n", 1)

# exercise 2: bounce, a tennis ball 2 cm below the floor that moves down at 4.4 m/s first
BOUNCE_CASES = [(-0.02, -4.4, 0.75), (0.3, -2.0, 0.75), (-0.01, 2.0, 0.75), (-0.05, -3.0, 1.0), (-0.03, -4.0, 0.0),
                (0.0, -1.0, 0.75), (0.2, 1.0, 0.5)]
_B_START = ("def bounce(y, v, e):\n"
            "    # y, v: the height and the speed upward of the ball after a step\n"
            "    # e: the part of its speed the ball keeps in a bounce, from 0 to 1\n"
            "    if y < 0:\n"
            "        if ...:\n"
            "            v = ...\n"
            "    return y, v\n")


def _b(test: str = "v < 0", speed: str = "-e * v") -> str:
    out = _B_START.replace("        if ...:\n", f"        if {test}:\n", 1)
    return out.replace("            v = ...\n", f"            v = {speed}\n", 1)


_B = _b()
_B_AGAIN = _b(test="y < 0")
_B_UP = _b(test="v > 0")
_B_NO_TURN = _b(speed="e * v")
_B_NO_E = _b(speed="-v")
_B_E_ONLY = _b(speed="e")

# exercise 3: simulate, the tennis ball of the picture first
SIM_CASES = [(1.0, 0.0, 0.01, 4.0, 0.75), (1.0, 0.0, 0.1, 1.0, 1.0), (0.5, 3.0, 0.02, 2.0, 0.8), (2.0, 0.0, 0.05, 3.0, 0.5),
             (1.0, 0.0, 0.1, 0.3, 1.0)]
_S_START = ("def simulate(y, v, dt, seconds, e):\n"
            "    # y, v: the height in meters and the speed upward at the start\n"
            "    # dt: the time step in seconds, seconds: how long the simulation runs\n"
            "    # e: the part of its speed the ball keeps in a bounce\n"
            "    heights = [y]\n"
            "    for i in range(round(seconds / dt)):\n"
            "        y, v = ...\n"
            "        y, v = ...\n"
            "        heights.append(y)\n"
            "    return heights\n")


def _s(first: str = "fall(y, v, dt)", second: str = "bounce(y, v, e)") -> str:
    out = _S_START.replace("        y, v = ...\n        y, v = ...\n",
                           f"        y, v = {first}\n        y, v = {second}\n", 1)
    return out


_S = _s()
_S_TWICE = _s(second="fall(y, v, dt)")
_S_NO_CONTACT = _S_START.replace("        y, v = ...\n        y, v = ...\n", "        y, v = fall(y, v, dt)\n", 1)
_S_E_ONE = _s(second="bounce(y, v, 1)")
_S_DT_FOR_E = _s(second="bounce(y, v, dt)")

EXERCISES = {
    "fall": FunctionBox(
        name="fall",
        picture=fall_picture,
        function="fall",
        names={"G": G},
        start=_F_START,
        solution=_F,
        show=show_value,
        compare=same_pair,
        visible=FALL_CASES[:1],
        hidden=FALL_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("early", error=_early_error,
                    en="With `{call}`, your function stops: `new_y` uses `new_v` before your function has made it. An Euler step takes the values at the start of the step: which speed is that?",
                    nl="Met `{call}` stopt je functie: `new_y` gebruikt `new_v`, en `new_v` bestaat dan nog niet. Een stap van Euler neemt de waarden bij het begin van de stap: welke snelheid is dat?"),
            Mistake("small-g", error=_small_g_error,
                    en="With `{call}`, your function stops: Python knows no `g`. Python tells capitals apart, and gravity is called `G` here.",
                    nl="Met `{call}` stopt je functie: Python kent geen `g`. Python ziet het verschil tussen een hoofdletter en een kleine letter, en de zwaartekracht heet hier `G`."),
            Mistake("up", wrong=_F_UP,
                    en="`{call}` gives {got}, and it should give {want}: your speed grows upward, so gravity pushes the ball up. The speed upward drops by `G` every second: plus or minus?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je snelheid groeit omhoog, en dan duwt de zwaartekracht de bal omhoog. De snelheid omhoog neemt elke seconde af met `G`: plus of min?"),
            Mistake("speed-no-dt", wrong=_F_SPEED_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}: your speed changes by `G` in one step, as if every step lasted a whole second. How much does the speed change in `dt` seconds?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je snelheid verandert met `G` in één stap, alsof elke stap een hele seconde duurt. Hoeveel verandert de snelheid in `dt` seconden?"),
            Mistake("height-no-dt", wrong=_F_HEIGHT_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}: your height changes by the whole speed in one step, as if every step lasted a second. How far does the ball go in `dt` seconds?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je hoogte verandert met de hele snelheid in één stap, alsof elke stap een seconde duurt. Hoe ver gaat de bal in `dt` seconden?"),
            Mistake("down", wrong=_F_DOWN,
                    en="`{call}` gives {got}, and it should give {want}: your ball goes up while its speed points down. `v` counts upward, so a negative `v` lowers the height: plus or minus?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bal gaat omhoog, terwijl de snelheid omlaag wijst. `v` telt omhoog, en een negatieve `v` verlaagt dan de hoogte: plus of min?"),
            Mistake("new-speed", wrong=_F_NEW_SPEED,
                    en="`{call}` gives {got}, and it should give {want}: your height uses the new speed, after gravity. That is another step rule, and not a bad one; this lesson takes the plain Euler step, with the speed at the start of the step: `v`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je hoogte gebruikt de nieuwe snelheid, na de zwaartekracht. Dat is een andere regel voor een stap, en geen slechte; deze les neemt de gewone stap van Euler, met de snelheid bij het begin van de stap: `v`."),
            Mistake("swap", wrong=_F_SWAP,
                    en="`{call}` gives {got}, and it should give {want}: your pair has the speed first and the height second. In which order does the check want them back?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je paar heeft eerst de snelheid en dan de hoogte. In welke volgorde wil de check de twee terug?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the height after one step of `dt`, and the speed after it.",
                      "nl": "Vervang de twee keer `...`: de hoogte na één stap van `dt`, en de snelheid erna."},
            "arguments": {"en": "The check calls `{call}`, with a height, a speed and a time step, and the `def` line of your function has another number of names between its parentheses. Can you keep `(y, v, dt)`?",
                          "nl": "De check roept `{call}` aan, met een hoogte, een snelheid en een tijdstap, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(y, v, dt)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `new_y` the height plus the speed times `dt`, and `new_v` the speed minus `G` times `dt`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `new_y` de hoogte plus de snelheid keer `dt`, en `new_v` de snelheid min `G` keer `dt`?"},
            "almost": {"en": "Right for a ball at 1 m that falls at 2 m/s. But `{call}` gives {got}, and it should give {want}. Does your function use the `y`, `v` and `dt` it gets?",
                       "nl": "Goed voor een bal op 1 m met een val van 2 m/s. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `y`, `v` en `dt` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a pair of numbers. Does it still end with `return new_y, new_v`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een paar getallen zijn. Eindigt je functie nog met `return new_y, new_v`?"},
            "correct": {"en": "Right: from 1 m at −2 m/s, one step of 0.1 s gives 0.8 m and −2.981 m/s. The check also let a ball fall from rest, threw one up at 3 m/s, and took a step of half a second.",
                        "nl": "Goed: vanaf 1 m met −2 m/s geeft één stap van 0,1 s een hoogte van 0,8 m en −2,981 m/s. De check liet ook een bal vallen vanuit stilstand, gooide er een omhoog met 3 m/s, en zette een stap van een halve seconde."},
        },
    ),
    "bounce": FunctionBox(
        name="bounce",
        picture=bounce_picture,
        function="bounce",
        names={},
        start=_B_START,
        solution=_B,
        show=show_value,
        compare=same_pair,
        visible=BOUNCE_CASES[:1],
        hidden=BOUNCE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("again", wrong=_B_AGAIN,
                    en="`{call}` gives {got}, and it should give {want}: your contact turns a ball below the floor that already moves up, so the next step turns it down again, and it stays stuck under the floor. Which ball should turn around?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je contact draait ook een bal onder de vloer met een snelheid omhoog om. De volgende stap draait de bal dan weer omlaag, en de bal blijft onder de vloer hangen. Welke bal hoort om te draaien?"),
            Mistake("up", wrong=_B_UP,
                    en="`{call}` gives {got}, and it should give {want}: your contact turns a ball that moves up, and lets a ball that moves down go on through the floor. Which sign does the speed of a falling ball have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je contact draait een bal met een snelheid omhoog om, en laat een bal met een snelheid omlaag door de vloer gaan. Welk teken heeft de snelheid van een vallende bal?"),
            Mistake("no-turn", wrong=_B_NO_TURN,
                    en="`{call}` gives {got}, and it should give {want}: your ball slows down but keeps moving down, into the floor. After a bounce it moves up: what happens to the sign of `v`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bal gaat langzamer, maar blijft omlaag gaan, de vloer in. Na een stuit gaat de bal omhoog: wat gebeurt er met het teken van `v`?"),
            Mistake("no-e", wrong=_B_NO_E,
                    en="`{call}` gives {got}, and it should give {want}: your ball turns around with all its speed, so it never loses any, whatever `e` says. What part of its speed does the ball keep?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bal draait om met de hele snelheid, en raakt dan nooit snelheid kwijt, wat `e` ook zegt. Welk deel van de snelheid houdt de bal over?"),
            Mistake("e-only", wrong=_B_E_ONLY,
                    en="`{call}` gives {got}, and it should give {want}: your new speed is `e` itself, the same after every bounce, however fast the ball came down. `e` is a part of the speed: of which speed?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je nieuwe snelheid is `e` zelf, na elke stuit even groot, hoe snel de bal ook viel. `e` is een deel van de snelheid: van welke snelheid?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test whether the ball still moves down, and its speed after the bounce.",
                      "nl": "Vervang de twee keer `...`: de test of de bal nog omlaag gaat, en de snelheid na de stuit."},
            "arguments": {"en": "The check calls `{call}`, with a height, a speed and the part `e` of the speed that remains, and the `def` line of your function has another number of names between its parentheses. Can you keep `(y, v, e)`?",
                          "nl": "De check roept `{call}` aan, met een hoogte, een snelheid en het deel `e` van de snelheid na een stuit, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(y, v, e)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your contact ask whether `v` is below 0, and make `v` equal to `-e * v`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt je contact of `v` onder 0 ligt, en maakt je contact `v` gelijk aan `-e * v`?"},
            "almost": {"en": "Right for the tennis ball 2 cm below the floor. But `{call}` gives {got}, and it should give {want}. Does your function use the `y`, `v` and `e` it gets?",
                       "nl": "Goed voor de tennisbal 2 cm onder de vloer. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `y`, `v` en `e` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a pair of numbers. Does it still end with `return y, v`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een paar getallen zijn. Eindigt je functie nog met `return y, v`?"},
            "correct": {"en": "Right: at −4.4 m/s with e = 0.75, the ball leaves the floor at 3.3 m/s. The check also left alone a ball above the floor, a ball on it, and a ball below it that already moves up.",
                        "nl": "Goed: met −4,4 m/s en e = 0,75 verlaat de bal de vloer met 3,3 m/s. De check liet ook een bal boven de vloer met rust, een bal op de vloer, en een bal onder de vloer met al een snelheid omhoog."},
        },
    ),
    "simulate": FunctionBox(
        name="simulate",
        picture=simulate_picture,
        function="simulate",
        names={"fall": fall, "bounce": bounce},
        start=_S_START,
        solution=_S,
        show=show_value,
        compare=same_heights,
        visible=SIM_CASES[:1],
        hidden=SIM_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("missing", error=_missing_error,
                    en="With `{call}`, your function stops: a call to `fall` or `bounce` misses a value. `fall` needs `y`, `v` and `dt`; `bounce` needs `y`, `v` and `e`.",
                    nl="Met `{call}` stopt je functie: een aanroep van `fall` of `bounce` mist een waarde. `fall` heeft `y`, `v` en `dt` nodig; `bounce` heeft `y`, `v` en `e` nodig."),
            Mistake("twice", wrong=_S_TWICE,
                    en="`{call}` gives {got}, and it should give {want}: your loop calls `fall` twice, so it takes two steps for every height and never meets the floor. What comes after the step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loop roept `fall` twee keer aan, en zet dan twee stappen voor elke hoogte, zonder ooit de vloer te zien. Wat komt er na de stap?"),
            Mistake("no-contact", wrong=_S_NO_CONTACT,
                    en="`{call}` gives {got}, and it should give {want}: your ball falls and falls, through the floor, since nothing in the loop looks for it. Which function turns the ball at the floor?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bal valt en valt, door de vloer, want niets in de loop kijkt naar de vloer. Welke functie draait de bal om bij de vloer?"),
            Mistake("e-one", wrong=_S_E_ONE,
                    en="`{call}` gives {got}, and it should give {want}: your ball keeps all its speed in every bounce, whatever `e` the call gives. What should `bounce` get as its third value?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je bal houdt bij elke stuit de hele snelheid, welke `e` de aanroep ook geeft. Wat hoort `bounce` als derde waarde te krijgen?"),
            Mistake("dt-for-e", wrong=_S_DT_FOR_E,
                    en="`{call}` gives {got}, and it should give {want}: your `bounce` gets `dt` as the part of the speed that remains, so the ball keeps almost nothing and stays on the floor. Which value says how bouncy the ball is?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `bounce` krijgt `dt` als het deel van de snelheid na een stuit. De bal houdt dan bijna niets over en blijft op de vloer liggen. Welke waarde zegt hoe goed de bal stuitert?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: one step of the fall with `fall`, and then the contact with `bounce`.",
                      "nl": "Vervang de twee keer `...`: één stap van de val met `fall`, en dan het contact met `bounce`."},
            "arguments": {"en": "The check calls `{call}`, with a height, a speed, a time step, a number of seconds and `e`, and the `def` line of your function has another number of names between its parentheses. Can you keep `(y, v, dt, seconds, e)`?",
                          "nl": "De check roept `{call}` aan, met een hoogte, een snelheid, een tijdstap, een aantal seconden en `e`, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(y, v, dt, seconds, e)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each step call `fall(y, v, dt)` first and `bounce(y, v, e)` after it, both into `y, v`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Roept elke stap eerst `fall(y, v, dt)` aan en daarna `bounce(y, v, e)`, allebei in `y, v`?"},
            "almost": {"en": "Right for the tennis ball of the picture. But `{call}` gives {got}, and it should give {want}. Does your function use the values it gets?",
                       "nl": "Goed voor de tennisbal van het plaatje. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de waarden uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of heights. Does it still end with `return heights`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst hoogtes zijn. Eindigt je functie nog met `return heights`?"},
            "correct": {"en": "Right: 401 heights in 4 s, from the drop to the last step. The tennis ball bounces up to 0.59, 0.35 and 0.21 m; with exact physics it would reach 0.56, 0.32 and 0.18 m. For this ball, steps of 0.01 s are a little too large.",
                        "nl": "Goed: 401 hoogtes in 4 s, van de val tot de laatste stap. De tennisbal stuitert tot 0,59, 0,35 en 0,21 m; met exacte natuurkunde zou de bal tot 0,56, 0,32 en 0,18 m komen. Voor deze bal zijn stappen van 0,01 s iets te groot."},
        },
    ),
}

CASES = [
    ("fall", _F_START, "empty", None),
    ("fall", _F, "correct", None),
    ("fall", _F_UP, "wrong", "up"),
    ("fall", _F_SPEED_NO_DT, "wrong", "speed-no-dt"),
    ("fall", _F_HEIGHT_NO_DT, "wrong", "height-no-dt"),
    ("fall", _F_DOWN, "wrong", "down"),
    ("fall", _F_NEW_SPEED, "wrong", "new-speed"),
    ("fall", _F_SWAP, "wrong", "swap"),
    ("fall", _f(height="y + new_v * dt"), "error", "early"),
    ("fall", _f(speed="v - g * dt"), "error", "small-g"),
    ("fall", _f(speed="..."), "wrong", "dots-left"),
    ("fall", "def fall(y, v, dt):\n    return y + dt * v, v - dt * 9.81\n", "correct", None),
    ("fall", "def fall(y, v, dt):\n    return 0.8, -2.981\n", "almost", None),
    ("bounce", _B_START, "empty", None),
    ("bounce", _B, "correct", None),
    ("bounce", _B_AGAIN, "wrong", "again"),
    ("bounce", _b(test="True"), "wrong", "again"),
    ("bounce", _B_UP, "wrong", "up"),
    ("bounce", _B_NO_TURN, "wrong", "no-turn"),
    ("bounce", _B_NO_E, "wrong", "no-e"),
    ("bounce", _B_E_ONLY, "wrong", "e-only"),
    ("bounce", _b(speed="..."), "wrong", "dots-left"),
    ("bounce", "def bounce(y, v, e):\n"
               "    if y >= 0:\n"
               "        return y, v\n"
               "    if v >= 0:\n"
               "        return y, v\n"
               "    return y, v * -e\n", "correct", None),
    ("bounce", "def bounce(y, v, e):\n    return -0.02, 3.3\n", "almost", None),
    ("simulate", _S_START, "empty", None),
    ("simulate", _S, "correct", None),
    ("simulate", _S_TWICE, "wrong", "twice"),
    ("simulate", _S_NO_CONTACT, "wrong", "no-contact"),
    ("simulate", _S_E_ONE, "wrong", "e-one"),
    ("simulate", _S_DT_FOR_E, "wrong", "dt-for-e"),
    ("simulate", _s(second="bounce(y, v)"), "error", "missing"),
    ("simulate", _s(second="..."), "wrong", "dots-left"),
    ("simulate", "def simulate(y, v, dt, seconds, e):\n"
                 "    heights = [y]\n"
                 "    while len(heights) <= round(seconds / dt):\n"
                 "        y, v = bounce(*fall(y, v, dt), e)\n"
                 "        heights = heights + [y]\n"
                 "    return heights\n", "correct", None),
    ("simulate", "def simulate(y, v, dt, seconds, e):\n    return " + repr(simulate(*SIM_CASES[0])) + "\n", "almost", None),
]
