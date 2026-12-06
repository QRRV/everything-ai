# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-actuators: what a gearbox does to the speed and the torque of a motor, the smallest gearbox
that lets a motor hold a load at the end of an arm, and which gripper fits which object, sorted by the learner. The
figure of two gears, the slider over the gear ratio with an arm that holds its load or sags, and the pictures of what
the learner's functions do. Nothing here is random."""
import contextlib
import copy
import html
import io
import math

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the motor, the gearbox and the arm --------------------------------------------------------------------------------

G = 9.81             # m/s², what gravity does to every kilogram: a force of 9.81 N
EFFICIENCY = 0.9     # the part of the torque that gets through the gears; the rest is lost to friction
MOTOR_RPM = 3000     # the motor of the slider and the exercises: 3000 turns a minute ...
MOTOR_TORQUE = 0.5   # ... with a torque of 0.5 N·m
LOAD = 2.0           # kg, at the end of ...
ARM = 0.5            # ... an arm 0.5 m long
RATIOS = (5, 10, 20, 30, 50, 100)                # the gearboxes there are to choose from, smallest first
SLIDER_RATIOS = (1, 2, 5, 10, 20, 30, 50, 100)   # the stops of the slider; 1 means without a gearbox


def geared(rpm, torque, ratio):
    """The speed and the torque at the joint behind a gearbox of ratio:1."""
    joint_rpm = rpm / ratio
    joint_torque = torque * ratio * EFFICIENCY
    return joint_rpm, joint_torque


def holding_torque(mass, arm):
    """The torque it takes to hold `mass` kg still at the end of an arm `arm` m long, held level."""
    return mass * G * arm


def pick_ratio(mass, arm, motor_torque):
    """The smallest gearbox in RATIOS that lets the motor hold the load, or None if none of them does."""
    needed = mass * G * arm
    for ratio in RATIOS:
        if motor_torque * ratio * EFFICIENCY >= needed:
            return ratio
    return None


def example_lines() -> list:
    """What the worked example prints."""
    return ["9.81", "300.0 4.5"]


# --- words and numbers -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str) -> str:
    """A number for the text, rounded to two decimals without trailing zeros: 13.5, 9.81, 100; a decimal comma in
    Dutch, and a real minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, 2) + 0.0:g}"
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _figure(body: str, alt: str, height: int) -> str:
    return (f'<figure class="ea-figure" role="img" aria-label="{html.escape(alt)}" style="margin:0.25rem 0 0.75rem;'
            f'max-width:min(100%,330px)"><svg viewBox="0 0 330 {height}" aria-hidden="true" style="width:100%;'
            f'height:auto;font-family:var(--ea-font-ui)">{body}</svg></figure>')


# --- the figure of two gears -------------------------------------------------------------------------------------------

GEARS_TEXT = {
    "en": {"motor": "motor", "joint": "joint", "teeth": "{n} teeth", "rpm": "rpm",
           "alt": "Two gears side by side. A small gear of 12 teeth on the motor turns at 3000 rpm with 0.5 N·m. It "
                  "drives a large gear of 36 teeth on the joint, which turns at 1000 rpm with 1.35 N·m: three times "
                  "slower, and three times the torque minus friction."},
    "nl": {"motor": "motor", "joint": "gewricht", "teeth": "{n} tanden", "rpm": "omw/min",
           "alt": "Twee tandwielen naast elkaar. Een klein tandwiel van 12 tanden op de motor draait 3000 omw/min met "
                  "0,5 N·m. Het kleine tandwiel drijft een groot tandwiel van 36 tanden op het gewricht aan, met "
                  "1000 omw/min en 1,35 N·m: drie keer zo langzaam, en drie keer het koppel min wrijving."},
}


def _gear(cx: float, cy: float, r: float, teeth: int, turn: float = 0.0, tooth: float = 6.0) -> str:
    """A gear as one outline: `teeth` teeth of height `tooth` on a circle of radius r, turned by `turn` teeth."""
    points = []
    for k in range(teeth):
        for part, rr in ((0.0, r), (0.15, r + tooth), (0.5, r + tooth), (0.65, r)):
            a = 2 * math.pi * (k + part + turn) / teeth
            points.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return (f'<polygon points="{" ".join(points)}" fill="var(--ea-page)" stroke="var(--ea-ink)" stroke-width="1.6" '
            f'stroke-linejoin="round"/><circle cx="{cx}" cy="{cy}" r="{max(3.0, r * 0.18):.1f}" fill="none" '
            f'stroke="var(--ea-ink)" stroke-width="1.6"/>')


def gears_html(lang: str) -> str:
    """A small gear on the motor driving a gear three times its size on the joint, with what each one does."""
    lang = _lang(lang)
    w = GEARS_TEXT[lang]
    small, big = (62, 84, 21), (62 + 21 + 63 + 6, 84, 63)
    out_rpm, out_torque = geared(MOTOR_RPM, MOTOR_TORQUE, 3)

    def label(x, y, words, head=False):
        style = "font-size:12px;fill:var(--ea-ink);font-weight:600" if head else "font-size:12px;fill:var(--ea-ink-3)"
        return f'<text x="{x}" y="{y}" text-anchor="middle" style="{style}">{html.escape(words)}</text>'

    body = (_gear(*small, 12, turn=0.0) + _gear(*big, 36, turn=0.5)
            + label(small[0], 132, w["motor"], True) + label(small[0], 148, w["teeth"].format(n=12))
            + label(small[0], 164, f'{num(MOTOR_RPM, lang)} {w["rpm"]}') + label(small[0], 180, f'{num(MOTOR_TORQUE, lang)} N·m')
            + label(big[0], 172, w["joint"], True) + label(big[0], 188, w["teeth"].format(n=36))
            + label(big[0], 204, f'{num(out_rpm, lang)} {w["rpm"]}, {num(out_torque, lang)} N·m'))
    return _figure(body, w["alt"], 214)


# --- the arm of the slider ---------------------------------------------------------------------------------------------

ARM_TEXT = {
    "en": {"title": "Gear ratio {r}:1", "load": "2 kg", "bar": "torque at the joint",
           "needed": "the load needs {n} N·m",
           "alt": "A robot arm 0.5 m long on a post, with a box of 2 kg at its end and a motor with a gearbox of {r}:1 "
                  "in its joint. {state} Under it, a bar shows the torque at the joint, {t} N·m, beside a mark at the "
                  "9.81 N·m the load needs.",
           "holds": "The arm holds the box level.", "sags": "The arm sags under the box.",
           "said": "**{r}:1**: the joint turns at {rpm} rpm with {t} N·m.",
           "said_holds": " The load needs 9.81 N·m: the arm holds it.",
           "said_sags": " The load needs 9.81 N·m: the arm sags."},
    "nl": {"title": "Overbrenging {r}:1", "load": "2 kg", "bar": "koppel op het gewricht",
           "needed": "de last vraagt {n} N·m",
           "alt": "Een robotarm van 0,5 m op een paal, met een doos van 2 kg aan het eind en een motor met een "
                  "overbrenging van {r}:1 in het gewricht. {state} Eronder toont een balk het koppel op het gewricht, "
                  "{t} N·m, naast een streep bij de 9,81 N·m voor de last.",
           "holds": "De arm houdt de doos recht.", "sags": "De arm zakt door onder de doos.",
           "said": "**{r}:1**: het gewricht draait {rpm} omw/min met {t} N·m.",
           "said_holds": " De last vraagt 9,81 N·m: de arm houdt de last.",
           "said_sags": " De last vraagt 9,81 N·m: de arm zakt door."},
}
_BAR_X, _BAR_W, _BAR_TOP = 14.0, 300.0, 48.0   # the torque bar: from x 14, 300 px for 0 to 48 N·m


def _bar_x(torque: float) -> float:
    return _BAR_X + _BAR_W * min(max(torque, 0.0), _BAR_TOP) / _BAR_TOP


def arm_frame(ratio, lang: str) -> tuple:
    """For the slider: the arm with its load and the torque bar for a gearbox of `ratio`:1, and the sentence under it."""
    lang = _lang(lang)
    w = ARM_TEXT[lang]
    try:
        ratio = float(ratio)
    except (TypeError, ValueError):
        ratio = 10.0
    ratio = min(SLIDER_RATIOS, key=lambda v: abs(v - ratio)) if math.isfinite(ratio) else 10
    rpm, torque = geared(MOTOR_RPM, MOTOR_TORQUE, ratio)
    needed = holding_torque(LOAD, ARM)
    holds = torque >= needed
    angle = 0.0 if holds else math.radians(28)
    jx, jy, length = 52.0, 40.0, 150.0
    tx, ty = jx + length * math.cos(angle), jy + length * math.sin(angle)
    parts = [f'<line x1="10" y1="150" x2="320" y2="150" stroke="var(--ea-ink-3)" stroke-width="1.4"/>',
             f'<rect x="{jx - 10}" y="{jy}" width="20" height="{150 - jy}" fill="var(--ea-page)" stroke="var(--ea-ink)" '
             f'stroke-width="1.6"/>',
             f'<line x1="{jx}" y1="{jy}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="var(--ea-ink)" stroke-width="7" '
             f'stroke-linecap="round"/>',
             f'<circle cx="{jx}" cy="{jy}" r="11" fill="var(--ea-page)" stroke="var(--ea-ink)" stroke-width="2"/>',
             f'<circle cx="{jx}" cy="{jy}" r="3" fill="var(--ea-ink)"/>',
             f'<rect x="{tx - 15:.1f}" y="{ty + 3:.1f}" width="30" height="26" rx="2" fill="var(--ea-page)" '
             f'stroke="var(--ea-ink)" stroke-width="1.6"/>',
             f'<text x="{tx:.1f}" y="{ty + 20:.1f}" text-anchor="middle" style="font-size:11px;fill:var(--ea-ink)">'
             f'{html.escape(w["load"])}</text>']
    end, mark = _bar_x(torque), _bar_x(needed)
    parts += [f'<text x="{_BAR_X}" y="172" text-anchor="start" style="font-size:12px;fill:var(--ea-ink-3)">'
              f'{html.escape(w["bar"])}</text>',
              f'<rect x="{_BAR_X}" y="178" width="{_BAR_W}" height="12" fill="none" stroke="var(--ea-line)" '
              f'stroke-width="1"/>',
              f'<rect x="{_BAR_X}" y="178" width="{max(end - _BAR_X, 1.0):.1f}" height="12" fill="var(--ea-data)"/>',
              f'<line x1="{mark:.1f}" y1="174" x2="{mark:.1f}" y2="194" stroke="var(--ea-ink)" stroke-width="1.6" '
              f'stroke-dasharray="3 2"/>',
              f'<text x="{mark - 4:.1f}" y="208" text-anchor="start" style="font-size:11px;fill:var(--ea-ink)">'
              f'{html.escape(w["needed"].format(n=num(needed, lang)))}</text>']
    state = w["holds"] if holds else w["sags"]
    r = num(ratio, lang)
    svg = _figure("".join(parts), w["alt"].format(r=r, state=state, t=num(torque, lang)), 214)
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(w["title"].format(r=r))}</div>')
    said = w["said"].format(r=r, rpm=num(rpm, lang), t=num(torque, lang))
    said += w["said_holds"] if holds else w["said_sags"]
    return title + svg, said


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


def _number(v):
    """v as a finite float, or None; True and False are not numbers here."""
    if isinstance(v, bool):
        return None
    try:
        out = float(v)
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) else None


def _pair(v):
    """v as two finite floats, or None."""
    if not isinstance(v, (tuple, list)) or len(v) != 2:
        return None
    a, b = _number(v[0]), _number(v[1])
    return None if a is None or b is None else (a, b)


# --- the pictures under the checks -------------------------------------------------------------------------------------

PICTURE_TEXT = {
    "en": {
        "geared": {
            "title": "Your gearbox",
            "head": "The torque at the joint from your `geared(3000, 0.5, ratio)`, for gear ratios from 1 to 100. Blue: "
                    "yours; dashed: 0.5 N·m times the ratio, minus 10% friction.",
            "x": "gear ratio", "y": "N·m",
            "same": "Right: at 50:1, the joint turns at 60 rpm with 22.5 N·m, 45 times the torque of the motor at a "
                    "fiftieth of its speed.",
            "other": "At 50:1, yours gives {rpm} rpm and {t} N·m, and the joint should get 60 rpm and 22.5 N·m.",
            "off": "Part of your line lies outside this picture.",
            "none": "Your `geared` stops with an error, takes too long or gives something other than two numbers: there "
                    "is nothing to draw yet."},
        "ratio": {
            "title": "Your gearbox for the arm",
            "head": "The torque at the joint with each gearbox in `RATIOS`, for 2 kg at the end of an arm of 0.5 m. "
                    "Blue: the gearbox your `pick_ratio(2.0, 0.5, 0.5)` picks; dashed: the 9.81 N·m the load needs.",
            "x": "gearbox", "y": "N·m", "needed": "needed: {n} N·m",
            "same": "Right: 30:1 is the smallest gearbox that holds the load: 13.5 N·m at the joint, more than the "
                    "9.81 N·m needed, at 100 rpm.",
            "weak": "Your `pick_ratio` picks {r}:1: {t} N·m at the joint, less than the 9.81 N·m the load needs. The "
                    "arm sags.",
            "big": "Your `pick_ratio` picks {r}:1. That holds the load, and so does 30:1, which turns the joint at 100 "
                   "rpm instead of {rpm} rpm.",
            "nothing": "Your `pick_ratio` gives `None`, no gearbox at all, and 30:1 holds the load.",
            "other": "Your `pick_ratio` gives {got}, and that is not one of the gearboxes in `RATIOS`.",
            "none": "Your `pick_ratio` stops with an error or takes too long: there is nothing to draw yet."},
    },
    "nl": {
        "geared": {
            "title": "Je overbrenging",
            "head": "Het koppel op het gewricht uit je `geared(3000, 0.5, ratio)`, voor overbrengingen van 1 tot 100. "
                    "Blauw: het jouwe; gestreept: 0,5 N·m keer de overbrenging, min 10% wrijving.",
            "x": "overbrenging", "y": "N·m",
            "same": "Goed: bij 50:1 draait het gewricht 60 omw/min met 22,5 N·m, 45 keer het koppel van de motor bij "
                    "een vijftigste van de snelheid.",
            "other": "Bij 50:1 geeft het jouwe {rpm} omw/min en {t} N·m, en het gewricht hoort 60 omw/min en 22,5 N·m "
                     "te krijgen.",
            "off": "Een deel van je lijn ligt buiten dit plaatje.",
            "none": "Je `geared` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt nog "
                    "niets te tekenen."},
        "ratio": {
            "title": "Je overbrenging voor de arm",
            "head": "Het koppel op het gewricht met elke overbrenging in `RATIOS`, voor 2 kg aan het eind van een arm "
                    "van 0,5 m. Blauw: de keuze van je `pick_ratio(2.0, 0.5, 0.5)`; gestreept: de 9,81 N·m voor de "
                    "last.",
            "x": "overbrenging", "y": "N·m", "needed": "nodig: {n} N·m",
            "same": "Goed: 30:1 is de kleinste overbrenging voor de last: 13,5 N·m op het gewricht, meer dan de nodige "
                    "9,81 N·m, bij 100 omw/min.",
            "weak": "Je `pick_ratio` kiest {r}:1: {t} N·m op het gewricht, minder dan de 9,81 N·m voor de last. De "
                    "arm zakt door.",
            "big": "Je `pick_ratio` kiest {r}:1. Daarmee houdt de arm de last, en met 30:1 ook, bij 100 omw/min in "
                   "plaats van {rpm} omw/min.",
            "nothing": "Je `pick_ratio` geeft `None`, helemaal geen overbrenging, en 30:1 houdt de last.",
            "other": "Je `pick_ratio` geeft {got}, en dat is geen van de overbrengingen in `RATIOS`.",
            "none": "Je `pick_ratio` stopt met een fout of duurt te lang: er valt nog niets te tekenen."},
    },
}

_GEAR_XS = [1, 2, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
_Y_TOP = 50.0


def geared_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["geared"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None
    if fn is not None:
        values = _call(lambda: [_pair(fn(MOTOR_RPM, MOTOR_TORQUE, r)) for r in _GEAR_XS])
        got = values if isinstance(values, list) and None not in values else None
    if got is None:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    p = chart.Panel((0, 100), (0, _Y_TOP), xticks=[0, 25, 50, 75, 100], yticks=[0, 10, 20, 30, 40, 50],
                    xlabel=w["x"], ylabel=w["y"])
    p.line(_GEAR_XS, [geared(MOTOR_RPM, MOTOR_TORQUE, r)[1] for r in _GEAR_XS], "ink-3", 1.6, dashed=True)
    inside = [(r, t) for r, (_, t) in zip(_GEAR_XS, got) if -0.5 <= t <= _Y_TOP + 0.5]
    if len(inside) >= 2:
        p.line([r for r, _ in inside], [t for _, t in inside], "pred", 2.2)
    rpm, torque = got[_GEAR_XS.index(50)]
    if -0.5 <= torque <= _Y_TOP + 0.5:
        p.points([50], [torque], "pred", r=4)
    right = all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)
                for r, pair in zip(_GEAR_XS, got) for a, b in zip(pair, geared(MOTOR_RPM, MOTOR_TORQUE, r)))
    say = w["same"] if right else w["other"].format(rpm=num(rpm, lang), t=num(torque, lang))
    if len(inside) < len(got):
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=210) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def ratio_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["ratio"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(LOAD, ARM, MOTOR_TORQUE))
    if got is _STOPPED or got is _SLOW:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    picked = got if isinstance(got, int) and not isinstance(got, bool) and got in RATIOS else None
    needed = holding_torque(LOAD, ARM)
    p = chart.Panel((-0.6, len(RATIOS) - 0.4), (0, _Y_TOP), xticks=list(range(len(RATIOS))),
                    xtick_labels=[f"{r}:1" for r in RATIOS], yticks=[0, 10, 20, 30, 40, 50], xlabel=w["x"],
                    ylabel=w["y"])
    for i, r in enumerate(RATIOS):
        t = geared(MOTOR_RPM, MOTOR_TORQUE, r)[1]
        p.rect(i - 0.32, 0, i + 0.32, t, "pred" if r == picked else "data", solid=r == picked)
    p.line([-0.6, len(RATIOS) - 0.4], [needed, needed], "ink", 1.4, dashed=True)
    p.text(-0.5, needed + 6.5, w["needed"].format(n=num(needed, lang)), "ink", anchor="start", halo=True)
    best = pick_ratio(LOAD, ARM, MOTOR_TORQUE)
    if picked == best:
        say = w["same"]
    elif picked is not None and geared(MOTOR_RPM, MOTOR_TORQUE, picked)[1] < needed:
        say = w["weak"].format(r=picked, t=num(geared(MOTOR_RPM, MOTOR_TORQUE, picked)[1], lang))
    elif picked is not None:
        say = w["big"].format(r=picked, rpm=num(geared(MOTOR_RPM, MOTOR_TORQUE, picked)[0], lang))
    elif got is None:
        say = w["nothing"]
    else:
        say = w["other"].format(got="`" + _short_repr(got) + "`")
    body = head + _svg([p], w["title"], lang, height=210) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def _short_repr(v) -> str:
    out = repr(v).replace("`", "'")
    return out if len(out) <= 40 else out[:40] + "…"


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "leg" is the choice question at the end.
REQUIRED = ["geared", "ratio", "grippers", "leg"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _short(v: float) -> str:
    out = f"{round(float(v), 3) + 0.0:g}"
    return "0" if out == "-0" else out


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to three decimals: a pair as (60, 22.5)."""
    if isinstance(v, bool) or v is None:
        return repr(v)
    if isinstance(v, (int, float)):
        return _short(v) if math.isfinite(float(v)) else repr(v)
    if isinstance(v, (tuple, list)) and len(v) <= 6 and all(isinstance(x, (int, float)) and not isinstance(x, bool)
                                                            for x in v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(x) for x in v)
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

# exercise 3: sort nine objects by the gripper that fits them
_FLAT = {"en": "Is there a flat, smooth side for a suction cup to seal on, and can fingers get around it?",
         "nl": "Heeft het voorwerp een vlakke, gladde kant voor een zuignap, en kunnen vingers eromheen?"}
_HARD = {"en": "Would a suction cup seal on something this small, round or uneven? And can hard fingers squeeze it without harm?",
         "nl": "Sluit een zuignap op iets kleins, ronds of ongelijks? En kunnen harde vingers erin knijpen zonder schade?"}
_SOFT = {"en": "What does a hard squeeze do to it, and can a suction cup seal on its skin or crust?",
         "nl": "Wat doet een harde kneep ermee, en sluit een zuignap op de schil of de korst?"}

GRIPPERS_SORT = Sort(
    name="grippers",
    groups={
        "fingers": {"en": "Two hard fingers", "nl": "Twee harde vingers"},
        "suction": {"en": "A suction cup", "nl": "Een zuignap"},
        "soft": {"en": "Soft fingers", "nl": "Zachte vingers"},
    },
    items={
        "box": {"en": "**Cardboard box.** A closed box with a flat, smooth top, on a shelf in a warehouse.",
                "nl": "**Kartonnen doos.** Een dichte doos met een vlakke, gladde bovenkant, op een plank in een magazijn."},
        "glass": {"en": "**Sheet of glass.** Flat, smooth and too wide for fingers to reach around.",
                  "nl": "**Glasplaat.** Vlak, glad en te breed om met vingers te omvatten."},
        "envelope": {"en": "**Envelope.** A flat paper envelope lying on a table, too thin to get fingers under.",
                     "nl": "**Envelop.** Een platte papieren envelop op een tafel, te dun om vingers onder te krijgen."},
        "bolt": {"en": "**Bolt.** A small metal bolt with a thread, from a bin full of bolts.",
                 "nl": "**Bout.** Een kleine metalen bout met schroefdraad, uit een bak vol bouten."},
        "tube": {"en": "**Test tube.** A narrow, round glass tube standing in a rack.",
                 "nl": "**Reageerbuis.** Een smalle, ronde glazen buis in een rek."},
        "screwdriver": {"en": "**Screwdriver.** A tool with a round handle, lying on a workbench.",
                        "nl": "**Schroevendraaier.** Gereedschap met een ronde handgreep, op een werkbank."},
        "strawberry": {"en": "**Strawberry.** Ripe and soft, with a bumpy skin, and bruised by a hard squeeze.",
                       "nl": "**Aardbei.** Rijp en zacht, met een hobbelige schil, en gekneusd bij een harde kneep."},
        "bread": {"en": "**Bread roll.** Soft inside, with a crust that crumbles under a hard grip.",
                  "nl": "**Broodje.** Zacht vanbinnen, met een korst; bij een harde greep brokkelt de korst af."},
        "peach": {"en": "**Peach.** Ripe, with a fuzzy skin, and bruised by a hard squeeze.",
                  "nl": "**Perzik.** Rijp, met een donzige schil, en gekneusd bij een harde kneep."},
    },
    solution={"box": "suction", "glass": "suction", "envelope": "suction", "bolt": "fingers", "tube": "fingers",
              "screwdriver": "fingers", "strawberry": "soft", "bread": "soft", "peach": "soft"},
    nudge={"box": _FLAT, "glass": _FLAT, "envelope": _FLAT, "bolt": _HARD, "tube": _HARD, "screwdriver": _HARD,
           "strawberry": _SOFT, "bread": _SOFT, "peach": _SOFT},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the nine objects again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de negen voorwerpen opnieuw uit."},
        "empty": {"en": "Give each of the nine objects the gripper that fits it.",
                  "nl": "Geef elk van de negen voorwerpen de grijper met de beste pasvorm."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. A suction cup needs a flat, smooth side: the box, the glass and the envelope. Two hard fingers grip what is small, round and strong: the bolt, the test tube and the screwdriver. Soft fingers take what bruises or crumbles: the strawberry, the bread roll and the peach.",
                    "nl": "Alle {n} kloppen. Een zuignap heeft een vlakke, gladde kant nodig: de doos, de glasplaat en de envelop. Twee harde vingers pakken wat klein, rond en stevig is: de bout, de reageerbuis en de schroevendraaier. Zachte vingers nemen wat kneust of brokkelt: de aardbei, het broodje en de perzik."},
    },
)

# exercise 1: geared, on a motor of 3000 rpm and 0.5 N·m behind 50:1 first, then other motors and gearboxes
G_CASES = [(_Val("3000", 3000), _Val("0.5", 0.5), _Val("50", 50)),
           (_Val("3000", 3000), _Val("0.5", 0.5), _Val("1", 1)),
           (_Val("1500", 1500), _Val("2.0", 2.0), _Val("10", 10)),
           (_Val("6000", 6000), _Val("0.1", 0.1), _Val("100", 100)),
           (_Val("0", 0), _Val("0.5", 0.5), _Val("10", 10)),
           (_Val("3000", 3000), _Val("0.5", 0.5), _Val("2.5", 2.5))]
_G_START = ("def geared(rpm, torque, ratio):\n"
            "    # a gearbox of ratio:1 turns the joint ratio times slower and ratio times stronger, minus friction\n"
            "    joint_rpm = ...\n"
            "    joint_torque = ...\n"
            "    return joint_rpm, joint_torque\n")


def _g(rpm: str = "rpm / ratio", torque: str = "torque * ratio * EFFICIENCY") -> str:
    return _G_START.replace("joint_rpm = ...", f"joint_rpm = {rpm}").replace("joint_torque = ...", f"joint_torque = {torque}")


_G = _g()
_G_SWAPPED = _g(rpm="rpm * ratio", torque="torque / ratio * EFFICIENCY")
_G_NO_FRICTION = _g(torque="torque * ratio")
_G_FASTER = _g(rpm="rpm * ratio")

# exercise 2: pick_ratio, on 2 kg at 0.5 m with a motor of 0.5 N·m first, then other loads and motors
P_CASES = [(_Val("2.0", 2.0), _Val("0.5", 0.5), _Val("0.5", 0.5)),
           (_Val("0.2", 0.2), _Val("0.3", 0.3), _Val("0.5", 0.5)),
           (_Val("5.0", 5.0), _Val("0.6", 0.6), _Val("0.5", 0.5)),
           (_Val("20.0", 20.0), _Val("1.0", 1.0), _Val("0.5", 0.5)),
           (_Val("3.0", 3.0), _Val("0.4", 0.4), _Val("0.3", 0.3)),
           (_Val("1.0", 1.0), _Val("0.25", 0.25), _Val("0.2", 0.2))]
_P_START = ("def pick_ratio(mass, arm, motor_torque):\n"
            "    # the torque it takes to hold mass kg level at the end of an arm, arm m from the joint\n"
            "    needed = ...\n"
            "    for ratio in RATIOS:\n"
            "        # the torque at the joint with this gearbox, friction included, against what is needed\n"
            "        if ...:\n"
            "            return ratio\n"
            "    return None\n")


def _p(needed: str = "mass * G * arm", test: str = "motor_torque * ratio * EFFICIENCY >= needed") -> str:
    return _P_START.replace("needed = ...", f"needed = {needed}").replace("if ...:", f"if {test}:")


_P = _p()
_P_NO_G = _p(needed="mass * arm")
_P_NO_FRICTION = _p(test="motor_torque * ratio >= needed")
_P_NO_ARM = _p(needed="mass * G")

EXERCISES = {
    "grippers": GRIPPERS_SORT,
    "geared": FunctionBox(
        name="geared",
        picture=geared_picture,
        function="geared",
        names={"EFFICIENCY": EFFICIENCY},
        start=_G_START,
        solution=_G,
        show=_show,
        visible=G_CASES[:1],
        hidden=G_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_G_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your gearbox works the wrong way round, so the joint turns faster than the motor and with less torque. A large gear driven by a small one: does it turn faster or slower?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je overbrenging werkt andersom, en het gewricht draait sneller dan de motor met minder koppel. Draait een groot tandwiel met een klein tandwiel als aandrijving sneller of langzamer?"),
            Mistake("no-friction", wrong=_G_NO_FRICTION,
                    en="`{call}` gives {got}, and it should give {want}: your torque loses nothing to friction. Which name in the box says how much of the torque gets through the gears?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je koppel komt zonder wrijving door de tandwielen. Welke naam in het vak zegt hoeveel van het koppel door de tandwielen komt?"),
            Mistake("faster", wrong=_G_FASTER,
                    en="`{call}` gives {got}, and it should give {want}: your joint turns faster than the motor and gets more torque as well. Can a gearbox give more speed and more torque at once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gewricht draait sneller dan de motor en krijgt ook meer koppel. Kan een overbrenging tegelijk meer snelheid en meer koppel geven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the speed of the joint and the torque at the joint.",
                      "nl": "Vervang de twee keer `...`: de snelheid van het gewricht en het koppel op het gewricht."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(rpm, torque, ratio)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(rpm, torque, ratio)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `joint_rpm` the motor's speed divided by the ratio, and `joint_torque` the motor's torque times the ratio times `EFFICIENCY`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `joint_rpm` de snelheid van de motor gedeeld door de overbrenging, en `joint_torque` het koppel van de motor keer de overbrenging keer `EFFICIENCY`?"},
            "almost": {"en": "Right for 3000 rpm and 0.5 N·m at 50:1. But `{call}` gives {got}, and it should give {want}. Does your function use the `rpm`, `torque` and `ratio` it gets?",
                       "nl": "Goed voor 3000 omw/min en 0,5 N·m bij 50:1. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `rpm`, `torque` en `ratio` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two numbers. Does it still end with `return joint_rpm, joint_torque`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee getallen zijn. Eindigt je functie nog met `return joint_rpm, joint_torque`?"},
            "correct": {"en": "Right: behind 50:1, the motor's 3000 rpm and 0.5 N·m become 60 rpm and 22.5 N·m at the joint. Speed goes down by the ratio, and torque goes up by the ratio, minus friction.",
                        "nl": "Goed: achter 50:1 worden de 3000 omw/min en 0,5 N·m van de motor 60 omw/min en 22,5 N·m op het gewricht. De snelheid gaat omlaag met de overbrenging, en het koppel gaat omhoog met de overbrenging, min wrijving."},
        },
    ),
    "ratio": FunctionBox(
        name="ratio",
        picture=ratio_picture,
        function="pick_ratio",
        names={"G": G, "EFFICIENCY": EFFICIENCY, "RATIOS": RATIOS},
        start=_P_START,
        solution=_P,
        show=_show,
        visible=P_CASES[:1],
        hidden=P_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-g", wrong=_P_NO_G,
                    en="`{call}` gives {got}, and it should give {want}: your `needed` is the mass times the arm, without gravity. What turns kilograms into a force in newtons?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `needed` is de massa keer de arm, zonder zwaartekracht. Wat maakt van kilogrammen een kracht in newton?"),
            Mistake("no-friction", wrong=_P_NO_FRICTION,
                    en="`{call}` gives {got}, and it should give {want}: your gearbox loses nothing to friction, so a gearbox that is just too weak looks strong enough. Where does `EFFICIENCY` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je overbrenging heeft geen wrijving, en een net te zwakke overbrenging lijkt sterk genoeg. Waar komt `EFFICIENCY` erin?"),
            Mistake("no-arm", wrong=_P_NO_ARM,
                    en="`{call}` gives {got}, and it should give {want}: your `needed` leaves out the length of the arm. Does a load further from the joint take more torque or less?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `needed` laat de lengte van de arm weg. Kost een last verder van het gewricht meer koppel of minder?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the torque the load needs, and the test whether a gearbox gives enough.",
                      "nl": "Vervang de twee keer `...`: het koppel voor de last, en de toets of een overbrenging genoeg geeft."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has another number of names between its parentheses. Can you keep `(mass, arm, motor_torque)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(mass, arm, motor_torque)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `needed` the mass times `G` times the arm, and does the loop give back the first ratio whose torque at the joint is at least `needed`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `needed` de massa keer `G` keer de arm, en geeft de loop de eerste overbrenging terug met minstens `needed` aan koppel op het gewricht?"},
            "almost": {"en": "Right for 2 kg at 0.5 m. But `{call}` gives {got}, and it should give {want}. Does your function use the `mass`, `arm` and `motor_torque` it gets?",
                       "nl": "Goed voor 2 kg op 0,5 m. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `mass`, `arm` en `motor_torque` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and one of the gearboxes in `RATIOS` holds this load. Does the `if` compare the torque at the joint with `needed`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en een van de overbrengingen in `RATIOS` houdt deze last. Vergelijkt de `if` het koppel op het gewricht met `needed`?"},
            "correct": {"en": "Right: 30:1 is the first gearbox in `RATIOS` that holds 2 kg at 0.5 m. A heavier load or a longer arm needs a larger ratio, and 20 kg at 1 m needs more than any of them: then your function gives `None`.",
                        "nl": "Goed: 30:1 is de eerste overbrenging in `RATIOS` voor 2 kg op 0,5 m. Een zwaardere last of een langere arm vraagt een grotere overbrenging, en 20 kg op 1 m vraagt meer dan elke overbrenging in de lijst: dan geeft je functie `None`."},
        },
    ),
}

_RIGHT = dict(GRIPPERS_SORT.solution)

CASES = [
    ("grippers", {}, "empty", None),
    ("grippers", _RIGHT, "correct", None),
    ("grippers", {"box": "suction", "bolt": "fingers"}, "wrong", "unfinished"),
    ("grippers", {**_RIGHT, "box": "fingers"}, "wrong", "wrong:box"),
    ("grippers", {**_RIGHT, "envelope": "soft"}, "wrong", "wrong:envelope"),
    ("grippers", {**_RIGHT, "bolt": "suction"}, "wrong", "wrong:bolt"),
    ("grippers", {**_RIGHT, "tube": "soft"}, "wrong", "wrong:tube"),
    ("grippers", {**_RIGHT, "strawberry": "fingers"}, "wrong", "wrong:strawberry"),
    ("grippers", {**_RIGHT, "peach": "suction"}, "wrong", "wrong:peach"),
    ("geared", _G_START, "empty", None),
    ("geared", _G, "correct", None),
    ("geared", _G_SWAPPED, "wrong", "swapped"),
    ("geared", _G_NO_FRICTION, "wrong", "no-friction"),
    ("geared", _G_FASTER, "wrong", "faster"),
    ("geared", _g(torque="torque * ratio * ..."), "wrong", "dots-left"),
    ("geared", "def geared(rpm, torque, ratio):\n    return rpm / ratio, EFFICIENCY * ratio * torque\n", "correct", None),
    ("geared", "def geared(rpm, torque, ratio):\n    return 60.0, 22.5\n", "almost", None),
    ("ratio", _P_START, "empty", None),
    ("ratio", _P, "correct", None),
    ("ratio", _P_NO_G, "wrong", "no-g"),
    ("ratio", _P_NO_FRICTION, "wrong", "no-friction"),
    ("ratio", _P_NO_ARM, "wrong", "no-arm"),
    ("ratio", _p(needed="mass * ... * arm"), "wrong", "dots-left"),
    ("ratio", "def pick_ratio(mass, arm, motor_torque):\n    good = [r for r in RATIOS if motor_torque * r * EFFICIENCY > mass * G * arm]\n"
              "    return min(good) if good else None\n", "correct", None),
    ("ratio", "def pick_ratio(mass, arm, motor_torque):\n    return 30\n", "almost", None),
]
