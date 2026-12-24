# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-pid: the cart of rob-feedback now stands on a slope that pulls it back 1 m/s², and has to
drive 1 m up to its goal. Proportional control alone stops short of the goal: the steady-state error. The learner works
out how far short (stops_short) and writes a PID controller (pid: the sum of the errors for the I term, how fast the
error changes for the D term, and the push of all three); nine statements are sorted by the term they describe. The
figures of P, PI and PID, the plane over the I and D gains, and the pictures of the learner's work. Nothing here is
random: every run gives the same."""
import contextlib
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the cart on its slope and the course's functions ------------------------------------------------------------------

DT = 0.05            # 20 steps per second
SECONDS = 10
STEPS = 200          # SECONDS / DT
GOAL = 1.0           # the setpoint: 1 m up the slope from where the cart starts
FRICTION = 2.0       # friction takes away 2 m/s² for every m/s the cart drives
MAX_PUSH = 5.0       # the most the motor can push, forward or backward, in m/s²
SLOPE = 1.0          # the slope pulls the cart back 1 m/s², about a ramp that rises 10 cm per meter
KP, KI, KD = 4.0, 1.0, 0.5   # the gains of the exercise: the soonest within 5 cm on the plane
BAND = 0.05          # near the goal: within 5 cm
KIS = (0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0)    # the I gains of the plane, left to right
KDS = (0.0, 0.25, 0.5, 1.0, 2.0, 4.0)        # the D gains of the plane, bottom to top
START = (0.0, 0.0)


def cart_step(position, speed, push):
    """One time step of the cart on the slope: the motor pushes, at most MAX_PUSH either way, friction and the slope
    hold the cart back, and the cart moves on at its new speed."""
    push = max(-MAX_PUSH, min(MAX_PUSH, push))
    speed = speed + (push - FRICTION * speed - SLOPE) * DT
    position = position + speed * DT
    return position, speed


def stops_short(gain, slope):
    """How far short of the goal proportional control leaves the cart: it stands still where the push, gain times the
    error, holds the slope exactly."""
    error = slope / gain
    return error


def pid(kp, ki, kd):
    """A PID controller for STEPS steps: the error now, the sum of all errors so far times the length of a step, and
    how fast the error changes; the position after every step."""
    position, speed = 0.0, 0.0
    total = 0.0
    last = GOAL - position
    positions = []
    for _ in range(STEPS):
        error = GOAL - position
        total = total + error * DT
        change = (error - last) / DT
        push = kp * error + ki * total + kd * change
        last = error
        position, speed = cart_step(position, speed, push)
        positions.append(position)
    return positions


def past(positions) -> float:
    """How far the cart gets past the goal, in meters; below 0 when it never gets there."""
    return max(positions) - GOAL


def settled(positions):
    """The time from which the cart stays within 5 cm of the goal, in seconds; None when it is not there at the end."""
    far = [k for k, x in enumerate(positions) if abs(x - GOAL) > BAND]
    if not far:
        return DT
    if far[-1] == len(positions) - 1:
        return None
    return round((far[-1] + 2) * DT, 2)


def example_lines() -> list:
    """What the worked example prints."""
    return ["0.4", "0.32", "-2.0", "0.92"]


TIMES = [round((k + 1) * DT, 2) for k in range(STEPS)]

# --- words and numbers -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 0.25, 0.5, 2; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def cm(meters: float, lang: str) -> str:
    """A distance in whole centimeters, or with one decimal below 10 cm: 25, 6, 0.7."""
    return num(meters * 100, lang, 1 if abs(meters) < 0.1 else 0)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, height: int = 230) -> str:
    out = chart.figure(panels, alt=alt, width=330, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


_X = (0, 10)
_Y = (0, 1.6)


def _panel(title, w: dict) -> chart.Panel:
    return chart.Panel(_X, _Y, title=title, xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1, 1.5],
                       xlabel=w["x"], ylabel=w["y"])


def _clipped(values) -> list:
    """Values held inside the panel, so a cart that drives away stays a line at the edge."""
    return [min(max(v, _Y[0] - 0.05), _Y[1] + 0.05) for v in values]


def _goal(p: chart.Panel, w: dict) -> None:
    """The goal as a dashed line, with its name above it at the right, clear of a cart that comes in from below."""
    p.line(_X, [GOAL, GOAL], "ink-3", 1.4, dashed=True)
    p.text(9.8, GOAL + 0.1, w["goal"], "ink-3", anchor="end", halo=True)


def _past(p: chart.Panel, positions, w: dict, lang: str) -> None:
    """How far the cart shoots past the goal, as a purple line at its farthest point, with the distance beside it."""
    over = past(positions)
    if over * 100 < 0.5:
        return
    k = positions.index(max(positions))
    p.line([TIMES[k], TIMES[k]], [GOAL, GOAL + over], "loss", 2.6)
    p.text(TIMES[k] + 0.3, min(GOAL + over + 0.08, _Y[1] - 0.03), w["past"].format(cm=cm(over, lang)), "loss",
           anchor="start", halo=True)


def _short(p: chart.Panel, positions, w: dict, lang: str) -> None:
    """How far short of the goal the cart still is after 10 seconds, as a purple line at the right edge, with the
    distance beside it; nothing when the cart is near the goal by then."""
    gap = GOAL - positions[-1]
    if settled(positions) is not None or gap * 100 < 0.5:
        return
    p.line([9.85, 9.85], [positions[-1], GOAL], "loss", 2.6)
    p.text(9.55, GOAL - 0.16, w["gap"].format(cm=cm(gap, lang)), "loss", anchor="end", halo=True)


def _path(title, positions, w: dict, lang: str) -> chart.Panel:
    """The goal dashed, the cart in ink, and how far past or short it is in purple."""
    p = _panel(title, w)
    _goal(p, w)
    p.line([0.0] + TIMES, [0.0] + _clipped(positions), "ink", 2.0)
    _past(p, positions, w, lang)
    _short(p, positions, w, lang)
    return p


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {"p": "P alone, Kp = 4", "pi": "P and I, Ki = 1", "pid": "P, I and D, Kd = 0.5", "x": "time (s)",
           "y": "position (m)", "goal": "goal", "past": "{cm} cm past", "gap": "{cm} cm short",
           "alt_p": "The position of the cart on the slope under proportional control with a gain of 4, with its goal "
                    "at 1 m dashed: it comes up to 0.86 m, falls back a little, and stands still {cm} cm short of "
                    "the goal.",
           "alt_pi": "The same cart with an I term added, Ki = 1: it gets to the goal, shoots {cm} cm past it, and "
                     "stays within 5 cm of the goal from {t} s on.",
           "alt_pid": "The same cart with a D term added as well, Kd = 0.5: it shoots {cm} cm past the goal at most, "
                      "and stays within 5 cm of it from {t} s on."},
    "nl": {"p": "Alleen P, Kp = 4", "pi": "P en I, Ki = 1", "pid": "P, I en D, Kd = 0,5", "x": "tijd (s)",
           "y": "plek (m)", "goal": "doel", "past": "{cm} cm voorbij", "gap": "{cm} cm te kort",
           "alt_p": "De plek van het karretje op de helling met proportionele regeling en een versterking van 4, met "
                    "het doel op 1 m gestreept: het karretje komt tot 0,86 m, zakt iets terug, en staat stil op {cm} cm "
                    "voor het doel.",
           "alt_pi": "Hetzelfde karretje met een I-term erbij, Ki = 1: het komt bij het doel, schiet {cm} cm voorbij, "
                     "en blijft vanaf {t} s binnen 5 cm van het doel.",
           "alt_pid": "Hetzelfde karretje met ook een D-term, Kd = 0,5: het schiet hooguit {cm} cm voorbij het doel, en "
                      "blijft vanaf {t} s binnen 5 cm van het doel."},
}


def idea_html(lang: str) -> str:
    """The figures of the idea: P alone stops short on the slope, the I term gets the cart to the goal and shoots
    past, the D term damps the overshoot."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    alone, with_i, all_three = pid(KP, 0.0, 0.0), pid(KP, KI, 0.0), pid(KP, KI, KD)
    return (_svg([_path(w["p"], alone, w, lang)], w["alt_p"].format(cm=cm(GOAL - alone[-1], lang)), lang)
            + _svg([_path(w["pi"], with_i, w, lang)],
                   w["alt_pi"].format(cm=cm(past(with_i), lang), t=num(settled(with_i), lang)), lang)
            + _svg([_path(w["pid"], all_three, w, lang)],
                   w["alt_pid"].format(cm=cm(past(all_three), lang), t=num(settled(all_three), lang)), lang))


# --- the plane over the I and D gains ----------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "Kp = 4, Ki = {ki}, Kd = {kd}", "x": "time (s)", "y": "position (m)", "goal": "goal",
           "past": "{cm} cm past", "gap": "{cm} cm short",
           "alt": "The position of the cart on the slope under a PID controller with the gains 4, {ki} and {kd}, with "
                  "its goal at 1 m dashed.",
           "head": "**Ki = {ki}, Kd = {kd}**",
           "settled": "{head}: the cart stays within 5 cm of the goal from {t} s on, and {over}.",
           "over": "shoots {cm} cm past it at most", "never": "never shoots past it",
           "short_end": "{head}: after 10 seconds, the cart is still {cm} cm short of the goal.",
           "past_end": "{head}: after 10 seconds, the cart is still {cm} cm past the goal."},
    "nl": {"title": "Kp = 4, Ki = {ki}, Kd = {kd}", "x": "tijd (s)", "y": "plek (m)", "goal": "doel",
           "past": "{cm} cm voorbij", "gap": "{cm} cm te kort",
           "alt": "De plek van het karretje op de helling met een PID-regelaar met de versterkingen 4, {ki} en {kd}, "
                  "met het doel op 1 m gestreept.",
           "head": "**Ki = {ki}, Kd = {kd}**",
           "settled": "{head}: het karretje blijft vanaf {t} s binnen 5 cm van het doel, en {over}.",
           "over": "schiet hooguit {cm} cm voorbij het doel", "never": "schiet nooit voorbij het doel",
           "short_end": "{head}: na 10 seconden staat het karretje nog {cm} cm voor het doel.",
           "past_end": "{head}: na 10 seconden staat het karretje nog {cm} cm voorbij het doel."},
}


def _nearest(v, values, default):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return default
    return min(values, key=lambda x: abs(x - v)) if math.isfinite(v) else default


def said(ki: float, kd: float, lang: str) -> str:
    """The sentence under the plane for the I gain ki and the D gain kd."""
    t = EXPLORE_TEXT[_lang(lang)]
    positions = pid(KP, ki, kd)
    head = t["head"].format(ki=num(ki, lang), kd=num(kd, lang))
    t_in = settled(positions)
    if t_in is None:
        gap = GOAL - positions[-1]
        return (t["short_end"] if gap > 0 else t["past_end"]).format(head=head, cm=cm(abs(gap), lang))
    over = past(positions)
    words = t["over"].format(cm=cm(over, lang)) if over * 100 >= 0.5 else t["never"]
    return t["settled"].format(head=head, t=num(t_in, lang), over=words)


def gains_frame(ki, kd, lang: str) -> tuple:
    """For the plane: the path of the cart under a PID controller with Kp = 4 and the I and D gains ki and kd, and the
    sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    ki = _nearest(ki, KIS, START[0])
    kd = _nearest(kd, KDS, START[1])
    positions = pid(KP, ki, kd)
    shown = {"ki": num(ki, lang), "kd": num(kd, lang)}
    p = _path(None, positions, t, lang)
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(**shown))}</div>')
    body = title + _svg([p], t["alt"].format(**shown), lang, height=240)
    return body, said(ki, kd, lang)


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3   # what the learner's function gets for all the calls of one picture together
MOST_POSITIONS = 5000   # a picture reads at most this many of the learner's positions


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
    return out if math.isfinite(out) and abs(out) < 1e12 else None


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "short": {
            "title": "Your steady-state error",
            "head": "Your `stops_short(4.0, 1.0)` as a blue line, beside the cart with proportional control, K = 4, "
                    "on the slope for 10 seconds; dashed, the goal.",
            "same": "Right: the cart stands still {cm} cm short of the goal, on your line.",
            "other": "Your line is {mine} m short of the goal, and the cart stands still {want} m short.",
            "none": "Your `stops_short` stops with an error, takes too long or gives something other than a number: "
                    "there is nothing to draw yet."},
        "pid": {
            "title": "Your PID controller",
            "head": "Your `pid(4.0, 1.0, 0.5)`, for 10 seconds on the slope: blue is where your cart is, dashed the "
                    "goal.",
            "same": "Right: your cart stays within 5 cm of the goal from {t} s on, and shoots {cm} cm past it at most.",
            "count": "Your list has {got} positions, and the course's has {want}.",
            "far": "After 10 seconds, your cart is {off} cm from the goal, and the course's {want} cm.",
            "over": "Your cart shoots {mine} cm past the goal at most, and the course's {want} cm.",
            "time": "Your cart stays within 5 cm of the goal from {mine} s on, and the course's from {want} s on.",
            "none": "Your `pid` stops with an error, takes too long or gives something other than a list of numbers: "
                    "there is nothing to draw yet."},
        "goal": "goal", "past": "{cm} cm past", "gap": "{cm} cm short", "x": "time (s)", "y": "position (m)",
    },
    "nl": {
        "short": {
            "title": "Je blijvende regelfout",
            "head": "Je `stops_short(4.0, 1.0)` als blauwe lijn, naast het karretje met proportionele regeling, K = 4, "
                    "10 seconden op de helling; gestreept het doel.",
            "same": "Goed: het karretje staat stil op {cm} cm voor het doel, op je lijn.",
            "other": "Je lijn ligt {mine} m voor het doel, en het karretje staat stil op {want} m voor het doel.",
            "none": "Je `stops_short` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt "
                    "nog niets te tekenen."},
        "pid": {
            "title": "Je PID-regelaar",
            "head": "Je `pid(4.0, 1.0, 0.5)`, 10 seconden op de helling: blauw is waar je karretje is, gestreept het "
                    "doel.",
            "same": "Goed: je karretje blijft vanaf {t} s binnen 5 cm van het doel, en schiet hooguit {cm} cm "
                    "voorbij.",
            "count": "Je lijst heeft {got} plekken, en de lijst van de course {want}.",
            "far": "Na 10 seconden staat je karretje {off} cm van het doel, en het karretje van de course {want} cm.",
            "over": "Je karretje schiet hooguit {mine} cm voorbij het doel, en het karretje van de course {want} cm.",
            "time": "Je karretje blijft vanaf {mine} s binnen 5 cm van het doel, en het karretje van de course vanaf "
                    "{want} s.",
            "none": "Je `pid` stopt met een fout, duurt te lang of geeft iets anders dan een lijst getallen: er valt "
                    "nog niets te tekenen."},
        "goal": "doel", "past": "{cm} cm voorbij", "gap": "{cm} cm te kort", "x": "tijd (s)", "y": "plek (m)",
    },
}


def _plain_panel(a: dict) -> chart.Panel:
    p = chart.Panel(_X, _Y, xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1, 1.5], xlabel=a["x"], ylabel=a["y"])
    _goal(p, a)
    return p


def short_picture(seen) -> str:
    lang = _lang(seen.lang)
    a = PICTURE_TEXT[lang]
    w = a["short"]
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: _number(fn(KP, SLOPE)))
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    alone = pid(KP, 0.0, 0.0)
    want = GOAL - alone[-1]
    p = _plain_panel(a)
    p.line([0.0] + TIMES, [0.0] + alone, "ink", 2.0)
    level = min(max(GOAL - got, _Y[0]), _Y[1])
    p.line(_X, [level, level], "pred", 2.2)
    if math.isclose(got, stops_short(KP, SLOPE), rel_tol=1e-6, abs_tol=1e-9):
        say = w["same"].format(cm=cm(want, lang))
    else:
        say = w["other"].format(mine=num(got, lang), want=num(want, lang))
    return yours.figure(w["title"], _note(w["head"]) + _svg([p], w["title"], lang) + _note(say), alt=w["title"])


def _same(mine: list, course: list) -> bool:
    return len(mine) == len(course) and all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-6)
                                            for a, b in zip(mine, course))


def pid_picture(seen) -> str:
    lang = _lang(seen.lang)
    a = PICTURE_TEXT[lang]
    w = a["pid"]
    fn = _fn(seen)

    def go():
        out = fn(KP, KI, KD)
        if not isinstance(out, (list, tuple)) or not out:
            return None
        positions = [_number(x) for x in list(out)[:MOST_POSITIONS]]
        return None if any(x is None for x in positions) else positions

    got = None if fn is None else _call(go)
    if got is None or got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], _note(w["head"]) + _note(w["none"]), alt=w["title"])
    course = pid(KP, KI, KD)
    mine = got[:STEPS]
    p = _plain_panel(a)
    p.line([0.0] + TIMES[:len(mine)], [0.0] + _clipped(mine), "pred", 2.2)
    if all(_Y[0] <= x <= _Y[1] for x in mine):
        _past(p, mine, a, lang)
    if len(got) != STEPS:
        say = w["count"].format(got=len(got), want=STEPS)
    elif _same(got, course):
        say = w["same"].format(t=num(settled(got), lang), cm=cm(past(got), lang))
    elif settled(got) is None:
        say = w["far"].format(off=cm(abs(got[-1] - GOAL), lang), want=cm(abs(course[-1] - GOAL), lang))
    elif past(got) * 100 >= 0.5:
        say = w["over"].format(mine=cm(past(got), lang), want=cm(past(course), lang))
    else:
        say = w["time"].format(mine=num(settled(got), lang), want=num(settled(course), lang))
    return yours.figure(w["title"], _note(w["head"]) + _svg([p], w["title"], lang) + _note(say), alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "still" is the choice question at the end.
REQUIRED = ["short", "pid", "terms", "still"]


def _short_num(v: float) -> str:
    out = f"{round(float(v), 4) + 0.0:g}"
    return "0" if out == "-0" else out


def _numeric(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to four decimals: 0.25, and a list of positions as
    [0.0076, 0.022, …]."""
    if isinstance(v, bool) or v is None:
        return repr(v)
    if _numeric(v):
        return _short_num(v) if math.isfinite(float(v)) else repr(float(v))
    if isinstance(v, (tuple, list)) and all(_numeric(x) for x in v):
        inner = ", ".join(_short_num(x) if math.isfinite(float(x)) else repr(float(x)) for x in v[:6])
        inner += ", …" if len(v) > 6 else ""
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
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

# exercise 3: nine statements, by the term of a PID controller they describe
_P = {"en": "Does this depend on the error at this moment only?",
      "nl": "Hangt dit alleen af van de fout op dit moment?"}
_I = {"en": "Does this depend on all the steps so far?",
      "nl": "Hangt dit af van alle stappen tot nu toe?"}
_D = {"en": "Does this depend on how the error changes?",
      "nl": "Hangt dit af van hoe de fout verandert?"}

TERMS_SORT = Sort(
    name="terms",
    groups={
        "p": {"en": "P term", "nl": "P-term"},
        "i": {"en": "I term", "nl": "I-term"},
        "d": {"en": "D term", "nl": "D-term"},
    },
    items={
        "now": {"en": "**Right now.** Pushes harder the further the cart is from the goal at this moment.",
                "nl": "**Op dit moment.** Duwt harder naarmate het karretje nu verder van het doel is."},
        "alone": {"en": "**Short on its own.** On its own, it leaves the cart 25 cm short on the slope.",
                  "nl": "**Alleen te kort.** Zonder de andere twee termen laat deze term het karretje 25 cm voor het doel staan."},
        "times": {"en": "**4 × 0.25.** With a gain of 4 and 25 cm to go, it pushes 1 m/s².",
                  "nl": "**4 × 0,25.** Met een versterking van 4 en nog 25 cm te gaan duwt deze term 1 m/s²."},
        "adding": {"en": "**Keeps adding.** Grows in every step the cart is still short, even while it stands still.",
                   "nl": "**Telt steeds op.** Groeit bij elke stap dat het karretje nog voor het doel staat, ook als het stilstaat."},
        "holds": {"en": "**Holds the slope.** At the goal, it alone pushes the 1 m/s² that holds the cart there.",
                  "nl": "**Houdt de helling.** Op het doel duwt alleen deze term nog de 1 m/s² waarmee het karretje blijft staan."},
        "history": {"en": "**All the steps so far.** Adds up the error of every step, times the length of a step.",
                    "nl": "**Alle stappen tot nu toe.** Telt de fout van elke stap op, keer de lengte van een stap."},
        "brakes": {"en": "**Brakes.** Pushes back while the cart closes in fast, before it gets to the goal.",
                   "nl": "**Remt.** Duwt terug terwijl het karretje snel nadert, nog voor het bij het doel is."},
        "zero": {"en": "**Nothing when still.** Gives nothing at all while the error stays the same.",
                 "nl": "**Niets bij stilstand.** Geeft helemaal niets zolang de fout gelijk blijft."},
        "speed": {"en": "**How fast.** Looks at how much the error changed since the step before.",
                  "nl": "**Hoe snel.** Kijkt hoeveel de fout veranderd is sinds de vorige stap."},
    },
    solution={"now": "p", "alone": "p", "times": "p",
              "adding": "i", "holds": "i", "history": "i",
              "brakes": "d", "zero": "d", "speed": "d"},
    nudge={"now": _P, "alone": _P, "times": _P,
           "adding": _I, "holds": _I, "history": _I,
           "brakes": _D, "zero": _D, "speed": _D},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the nine statements again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de negen zinnen opnieuw uit."},
        "empty": {"en": "Give each of the nine statements its term: P, I or D.",
                  "nl": "Geef elk van de negen zinnen een term: P, I of D."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. The P term looks at the error now, the I term at all the errors so far, and the D term at how fast the error changes: the present, the past, and where the error is heading.",
                    "nl": "Alle {n} kloppen. De P-term kijkt naar de fout van nu, de I-term naar alle fouten tot nu toe, en de D-term naar hoe snel de fout verandert: het heden, het verleden, en de kant waar de fout op gaat."},
    },
)

# exercise 1: stops_short, first the slope of the lesson with K = 4, then other gains and slopes
S_CASES = [(4.0, 1.0), (2.0, 1.0), (8.0, 1.0), (4.0, 0.5), (4.0, 2.0), (10.0, 3.0), (0.5, 0.25)]
_S_START = ("def stops_short(gain, slope):\n"
            "    # standing still, the push gain * error holds the slope exactly\n"
            "    error = ...\n"
            "    return error\n")


def _s(error: str = "slope / gain") -> str:
    return _S_START.replace("error = ...", f"error = {error}")


_S = _s()
_S_UPSIDE_DOWN = _s("gain / slope")
_S_TIMES = _s("gain * slope")
_S_NO_SLOPE = _s("1 / gain")
_S_NO_GAIN = _s("slope")

# exercise 2: pid, the PID controller with the gains of the lesson first, then other gains
P_CASES = [(4.0, 1.0, 0.5), (4.0, 0.0, 0.0), (4.0, 1.0, 0.0), (4.0, 0.0, 1.0), (8.0, 2.0, 1.0), (2.0, 0.5, 0.25),
           (4.0, 4.0, 2.0)]
_P_START = ("def pid(kp, ki, kd):\n"
            "    # kp, ki, kd: the gains of the P, I and D term\n"
            "    position, speed = 0.0, 0.0\n"
            "    total = 0.0\n"
            "    last = GOAL - position\n"
            "    positions = []\n"
            "    for _ in range(STEPS):\n"
            "        error = GOAL - position\n"
            "        total = ...\n"
            "        change = ...\n"
            "        push = ...\n"
            "        last = error\n"
            "        position, speed = cart_step(position, speed, push)\n"
            "        positions.append(position)\n"
            "    return positions\n")


def _p(total: str = "total + error * DT", change: str = "(error - last) / DT",
       push: str = "kp * error + ki * total + kd * change") -> str:
    return (_P_START.replace("total = ...", f"total = {total}").replace("change = ...", f"change = {change}")
            .replace("push = ...", f"push = {push}"))


_PID = _p()
_P_NO_DT_TOTAL = _p(total="total + error")
_P_RESET = _p(total="error * DT")
_P_NO_DT_CHANGE = _p(change="error - last")
_P_REVERSED_CHANGE = _p(change="(last - error) / DT")
_P_NO_I = _p(push="kp * error + kd * change")
_P_NO_D = _p(push="kp * error + ki * total")

EXERCISES = {
    "terms": TERMS_SORT,
    "short": FunctionBox(
        name="short",
        picture=short_picture,
        function="stops_short",
        names={},
        start=_S_START,
        solution=_S,
        show=_show,
        visible=S_CASES[:1],
        hidden=S_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("upside-down", wrong=_S_UPSIDE_DOWN,
                    en="`{call}` gives {got}, and it should give {want}: with yours, a stronger gain leaves the cart further from the goal, and a steeper slope brings it closer. Standing still, `gain * error` equals `slope`: which of the two do you divide by which?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij jou laat een sterkere versterking het karretje verder van het doel staan, en brengt een steilere helling het dichterbij. Bij stilstand is `gain * error` gelijk aan `slope`: welke van de twee deel je door welke?"),
            Mistake("times", wrong=_S_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: with yours, a stronger gain leaves the cart further from the goal, and it should bring it closer. Standing still, `gain * error` equals `slope`: what is `error` then?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij jou laat een sterkere versterking het karretje verder van het doel staan, en het hoort dichterbij te komen. Bij stilstand is `gain * error` gelijk aan `slope`: wat is `error` dan?"),
            Mistake("no-slope", wrong=_S_NO_SLOPE,
                    en="`{call}` gives {got}, and it should give {want}: your gap is the same on every slope. A steeper slope pulls harder: where does `slope` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je afstand is op elke helling hetzelfde. Een steilere helling trekt harder: waar komt `slope` erin?"),
            Mistake("no-gain", wrong=_S_NO_GAIN,
                    en="`{call}` gives {got}, and it should give {want}: your gap is the same for every gain. A stronger gain pushes harder for the same error: where does `gain` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je afstand is voor elke versterking hetzelfde. Een sterkere versterking duwt harder bij dezelfde fout: waar komt `gain` erin?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: how far short of the goal the cart stands still.",
                      "nl": "Vervang de `...`: hoe ver voor het doel het karretje stil komt te staan."},
            "arguments": {"en": "The check calls `{call}`, with two numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(gain, slope)`?",
                          "nl": "De check roept `{call}` aan, met twee getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(gain, slope)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Standing still, the push `gain * error` is exactly as hard as the `slope`: what is the `error` then?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bij stilstand is de duw `gain * error` precies zo hard als de `slope`: wat is de `error` dan?"},
            "almost": {"en": "Right for `stops_short(4.0, 1.0)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `gain` and the `slope` it gets?",
                       "nl": "Goed voor `stops_short(4.0, 1.0)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `gain` en de `slope` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return error`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return error`?"},
            "correct": {"en": "Right: with K = 4 on a slope of 1 m/s², the cart stands still 0.25 m short, where the push 4 × 0.25 = 1 m/s² holds the slope. Twice the gain halves the gap, and it never becomes 0.",
                        "nl": "Goed: met K = 4 op een helling van 1 m/s² staat het karretje stil op 0,25 m voor het doel, waar de duw 4 × 0,25 = 1 m/s² de helling tegenhoudt. Twee keer zo veel versterking halveert de afstand, en nul wordt de afstand nooit."},
        },
    ),
    "pid": FunctionBox(
        name="pid",
        picture=pid_picture,
        function="pid",
        names={"cart_step": cart_step, "GOAL": GOAL, "STEPS": STEPS, "DT": DT},
        start=_P_START,
        solution=_PID,
        show=_show,
        visible=P_CASES[:1],
        hidden=P_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-dt-total", wrong=_P_NO_DT_TOTAL,
                    en="`{call}` gives {got}, and it should give {want}: your sum adds the whole error in every step, 20 times as much per second as it should, and the cart shoots far past. The I term adds the error times the length of a step: where does `DT` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je som telt elke stap de hele fout op, 20 keer zo veel per seconde als de bedoeling is, en het karretje schiet ver voorbij. De I-term telt de fout keer de lengte van een stap op: waar komt `DT` erin?"),
            Mistake("reset", wrong=_P_RESET,
                    en="`{call}` gives {got}, and it should give {want}: your `total` starts again in every step, and only holds the error of this step. The I term remembers all the steps so far: what do you add the error of this step to?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `total` begint elke stap opnieuw, met alleen de fout van deze stap. De I-term onthoudt alle stappen tot nu toe: waar tel je de fout van deze stap bij op?"),
            Mistake("no-dt-change", wrong=_P_NO_DT_CHANGE,
                    en="`{call}` gives {got}, and it should give {want}: your `change` is how much the error changed in one step, not per second, which makes the D term 20 times too weak. How fast something changes is the change divided by the time it took: what do you divide by?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `change` is hoeveel de fout in één stap veranderde, niet per seconde, en de D-term wordt 20 keer te zwak. Hoe snel iets verandert is de verandering gedeeld door de tijd: waardoor deel je?"),
            Mistake("reversed-change", wrong=_P_REVERSED_CHANGE,
                    en="`{call}` gives {got}, and it should give {want}: your D term pushes the cart on while it closes in, and the cart shoots further past. The change is the error now minus the error of the step before: which one comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je D-term duwt het karretje verder terwijl het nadert, en het karretje schiet verder voorbij. De verandering is de fout van nu min de fout van de vorige stap: welke van de twee komt eerst?"),
            Mistake("no-i", wrong=_P_NO_I,
                    en="`{call}` gives {got}, and it should give {want}: your push has no I term, and the cart stops short of the goal on the slope. Which of the three terms is missing from your `push`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je duw heeft geen I-term, en het karretje blijft op de helling voor het doel staan. Welke van de drie termen ontbreekt in je `push`?"),
            Mistake("no-d", wrong=_P_NO_D,
                    en="`{call}` gives {got}, and it should give {want}: your push has no D term, and the cart shoots further past. Which of the three terms is missing from your `push`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je duw heeft geen D-term, en het karretje schiet verder voorbij. Welke van de drie termen ontbreekt in je `push`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the sum of the errors, how fast the error changes, and the push.",
                      "nl": "Vervang de drie keer `...`: de som van de fouten, hoe snel de fout verandert, en de duw."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(kp, ki, kd)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(kp, ki, kd)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `total` add `error * DT` to itself, is `change` the `error` minus `last`, divided by `DT`, and is the `push` the three gains times their terms?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt `total` er `error * DT` bij op, is `change` de `error` min `last`, gedeeld door `DT`, en is de `push` de som van de drie versterkingen keer de bijbehorende termen?"},
            "almost": {"en": "Right for `pid(4.0, 1.0, 0.5)`. But `{call}` gives {got}, and it should give {want}. Does your function use the `kp`, `ki` and `kd` it gets?",
                       "nl": "Goed voor `pid(4.0, 1.0, 0.5)`. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `kp`, `ki` en `kd` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of positions. Does it still end with `return positions`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst plekken zijn. Eindigt je functie nog met `return positions`?"},
            "correct": {"en": "Right: your cart gets to the goal on the slope, shoots 0.7 cm past at most, and stays within 5 cm of the goal from 1.65 s on. Without the I term, it would stand still 25 cm short.",
                        "nl": "Goed: je karretje komt op de helling bij het doel, schiet hooguit 0,7 cm voorbij, en blijft vanaf 1,65 s binnen 5 cm van het doel. Zonder I-term zou het 25 cm voor het doel stil blijven staan."},
        },
    ),
}

_RIGHT = dict(TERMS_SORT.solution)

CASES = [
    ("terms", {}, "empty", None),
    ("terms", _RIGHT, "correct", None),
    ("terms", {"now": "p", "adding": "i"}, "wrong", "unfinished"),
    ("terms", {**_RIGHT, "alone": "i"}, "wrong", "wrong:alone"),
    ("terms", {**_RIGHT, "times": "d"}, "wrong", "wrong:times"),
    ("terms", {**_RIGHT, "holds": "p"}, "wrong", "wrong:holds"),
    ("terms", {**_RIGHT, "adding": "d"}, "wrong", "wrong:adding"),
    ("terms", {**_RIGHT, "zero": "i"}, "wrong", "wrong:zero"),
    ("terms", {**_RIGHT, "brakes": "p"}, "wrong", "wrong:brakes"),
    ("short", _S_START, "empty", None),
    ("short", _S, "correct", None),
    ("short", _S_UPSIDE_DOWN, "wrong", "upside-down"),
    ("short", _S_TIMES, "wrong", "times"),
    ("short", _S_NO_SLOPE, "wrong", "no-slope"),
    ("short", _S_NO_GAIN, "wrong", "no-gain"),
    ("short", _s("... / gain"), "wrong", "dots-left"),
    ("short", "def stops_short(gain, slope):\n    return slope * (1 / gain)\n", "correct", None),
    ("short", "def stops_short(gain, slope):\n    return 0.25\n", "almost", None),
    ("pid", _P_START, "empty", None),
    ("pid", _PID, "correct", None),
    ("pid", _P_NO_DT_TOTAL, "wrong", "no-dt-total"),
    ("pid", _P_RESET, "wrong", "reset"),
    ("pid", _P_NO_DT_CHANGE, "wrong", "no-dt-change"),
    ("pid", _P_REVERSED_CHANGE, "wrong", "reversed-change"),
    ("pid", _P_NO_I, "wrong", "no-i"),
    ("pid", _P_NO_D, "wrong", "no-d"),
    ("pid", _p(push="..."), "wrong", "dots-left"),
    ("pid", "def pid(kp, ki, kd):\n    x, v, s, before, out = 0.0, 0.0, 0.0, GOAL, []\n    while len(out) < STEPS:\n"
            "        e = GOAL - x\n        s += e * DT\n        d = (e - before) / DT\n        before = e\n"
            "        x, v = cart_step(x, v, kp * e + ki * s + kd * d)\n        out.append(x)\n    return out\n",
     "correct", None),
    ("pid", _p(push="4.0 * error + 1.0 * total + 0.5 * change"), "almost", None),
]
