# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-degrees-of-freedom: how many numbers it takes to say where every part of a robot is.
Grübler's formula for flat mechanisms of bodies and joints, written by the learner as grubler; a flat arm of two links
with a shoulder and an elbow, whose hand the learner places with hand; its configuration space, in which every setting
of the two joints is one point and a box near the arm becomes a forbidden region; and nine things sorted by their
degrees of freedom. The figure of the arm and its configuration space, the slider over the elbow angle, and the
pictures of what the learner's functions do. Nothing here is random."""
import contextlib
import copy
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake, Sort

LANGS = ("en", "nl")

# --- the arm, the box and the course's functions -----------------------------------------------------------------------

L1 = 0.5           # the upper arm, from the shoulder to the elbow, in meters
L2 = 0.4           # the forearm, from the elbow to the hand
SHOULDER = 30      # the shoulder angle of the figure and of the slider, in degrees
ELBOW = 60         # the elbow angle of the figure, and where the slider starts
ELBOWS = (-150, -120, -90, -60, -30, 0, 30, 60, 90, 120, 150)   # the stops of the slider
BOX = (0.30, 0.70, -0.30, -0.02)   # the box beside the arm: x from 0.30 to 0.70 m, y from -0.30 to -0.02 m
STEP = 5           # the configuration space is drawn on a grid of 5 by 5 degrees


def grubler(bodies, freedoms):
    """The degrees of freedom of a flat mechanism: 3 for every body but the ground, minus 3 - f for every joint that
    leaves f of them."""
    return 3 * (bodies - 1) - sum(3 - f for f in freedoms)


def hand(theta1, theta2):
    """Where the hand of the arm is, for a shoulder angle theta1 and an elbow angle theta2 in degrees; theta2 is
    measured from the upper arm, so the forearm points at theta1 + theta2."""
    a1 = theta1 * np.pi / 180
    a2 = (theta1 + theta2) * np.pi / 180
    return float(L1 * np.cos(a1) + L2 * np.cos(a2)), float(L1 * np.sin(a1) + L2 * np.sin(a2))


def elbow_point(theta1):
    a1 = theta1 * np.pi / 180
    return float(L1 * np.cos(a1)), float(L1 * np.sin(a1))


def _inside(x, y):
    x0, x1, y0, y1 = BOX
    return (x >= x0) & (x <= x1) & (y >= y0) & (y <= y1)


def hits(theta1, theta2) -> str:
    """Which part of the arm is in the box: "upper" for the upper arm, "fore" for the forearm, "" for none."""
    t = np.linspace(0, 1, 61)
    ex, ey = elbow_point(theta1)
    hx, hy = hand(theta1, theta2)
    if np.any(_inside(t * ex, t * ey)):
        return "upper"
    if np.any(_inside(ex + t * (hx - ex), ey + t * (hy - ey))):
        return "fore"
    return ""


def blocked() -> np.ndarray:
    """For every shoulder angle (rows) and elbow angle (columns) of the grid, from -180 up to 180 degrees in steps of
    STEP, whether the arm is in the box."""
    angles = np.arange(-180, 180, STEP)
    t = np.linspace(0, 1, 61)
    a1 = angles[:, None] * np.pi / 180
    a2 = (angles[:, None] + angles[None, :]) * np.pi / 180
    ex, ey = L1 * np.cos(a1), L1 * np.sin(a1)                       # (n, 1)
    hx, hy = ex + L2 * np.cos(a2), ey + L2 * np.sin(a2)             # (n, n)
    upper = np.any(_inside(t[None, :] * ex, t[None, :] * ey), axis=1)   # (n,)
    fx = ex[..., None] + t * (hx - ex)[..., None]
    fy = ey[..., None] + t * (hy - ey)[..., None]
    fore = np.any(_inside(fx, fy), axis=2)
    return upper[:, None] | fore


BLOCKED = blocked()
BLOCKED.flags.writeable = False


def example_lines() -> list:
    """What the worked example prints."""
    return ["6 4 2", "0.433 0.25"]


# --- words and numbers -------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 0.43, 0.65, 2; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def pair(x: float, y: float, lang: str) -> str:
    """A point for the text: (0.43, 0.65), and in Dutch (0,43; 0,65), where a comma is already a decimal comma."""
    sep = "; " if lang == "nl" else ", "
    return f"({num(x, lang)}{sep}{num(y, lang)})"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


# --- drawing the arm and its configuration space -----------------------------------------------------------------------

_ARM_X, _ARM_Y = (-0.3, 1.0), (-0.35, 0.75)
_ARM_HEIGHT = round(258 * (_ARM_Y[1] - _ARM_Y[0]) / (_ARM_X[1] - _ARM_X[0])) + 80   # one meter as long along x and y


def _arm(p: chart.Panel, theta1, theta2, role: str = "ink", width: float = 3.0) -> None:
    """The arm on panel p: the shoulder, the upper arm, the elbow, the forearm and the hand."""
    ex, ey = elbow_point(theta1)
    hx, hy = hand(theta1, theta2)
    p.line([0, ex, hx], [0, ey, hy], role, width)
    p.points([0, ex], [0, ey], role, r=4.5)
    p.points([hx], [hy], role, r=4.5, hollow=True)


def _box(p: chart.Panel) -> None:
    x0, x1, y0, y1 = BOX
    p.rect(x0, y0, x1, y1, "data")


def _cspace(p: chart.Panel) -> None:
    """The forbidden region of the configuration space, in gray: for every shoulder angle of the grid, one filled
    rectangle for every run of elbow angles at which the arm is in the box, each grid point in the middle of its cell."""
    angles = np.arange(-180, 180, STEP)
    half = STEP / 2
    for i, a in enumerate(angles):
        col = BLOCKED[i]
        j = 0
        while j < len(col):
            if col[j]:
                k = j
                while k + 1 < len(col) and col[k + 1]:
                    k += 1
                p.rect(float(a - half), float(angles[j] - half), float(a + half), float(angles[k] + half), "data",
                       solid=True)
                j = k + 1
            else:
                j += 1


def _cpanel(title: str, w: dict) -> chart.Panel:
    return chart.Panel((-180, 180), (-180, 180), title=title, xticks=[-180, -90, 0, 90, 180],
                       yticks=[-180, -90, 0, 90, 180], xlabel=w["t1"], ylabel=w["t2"])


IDEA_TEXT = {
    "en": {"arm": "The arm: θ1 = 30°, θ2 = 60°", "cspace": "Its configuration space", "t1": "θ1, shoulder (°)",
           "t2": "θ2, elbow (°)",
           "alt": "Above, a flat arm of two links: the upper arm of 0.5 m leaves the shoulder at 30 degrees, and the "
                  "forearm of 0.4 m turns 60 degrees further at the elbow, so it points straight up. Below, a square "
                  "of all shoulder and elbow angles from -180 to 180 degrees, with this setting as one point at 30 and "
                  "60."},
    "nl": {"arm": "De arm: θ1 = 30°, θ2 = 60°", "cspace": "De configuration space", "t1": "θ1, schouder (°)",
           "t2": "θ2, elleboog (°)",
           "alt": "Boven een platte arm van twee delen: de bovenarm van 0,5 m vertrekt onder 30 graden uit de "
                  "schouder, en de onderarm van 0,4 m draait in de elleboog 60 graden verder en wijst recht omhoog. "
                  "Onder een vierkant van alle schouder- en elleboogshoeken van -180 tot 180 graden, met deze stand "
                  "als één punt bij 30 en 60."},
}


def arm_html(lang: str) -> str:
    """The figure of the idea: the arm at 30 and 60 degrees with its two angles, and the same setting as one point of
    its configuration space."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    p = chart.Panel(_ARM_X, _ARM_Y, title=w["arm"], xticks=[0, 0.5, 1.0], yticks=[0, 0.5], xlabel="x (m)", ylabel="y (m)")
    ex, ey = elbow_point(SHOULDER)
    p.line([0, 0.35], [0, 0], "axis", 1.2, dashed=True)
    p.line([ex, ex + 0.3 * math.cos(math.radians(SHOULDER))], [ey, ey + 0.3 * math.sin(math.radians(SHOULDER))],
           "axis", 1.2, dashed=True)
    arc1 = [math.radians(d) for d in range(0, SHOULDER + 1, 2)]
    p.line([0.2 * math.cos(a) for a in arc1], [0.2 * math.sin(a) for a in arc1], "ink-3", 1.4)
    arc2 = [math.radians(d) for d in range(SHOULDER, SHOULDER + ELBOW + 1, 2)]
    p.line([ex + 0.13 * math.cos(a) for a in arc2], [ey + 0.13 * math.sin(a) for a in arc2], "ink-3", 1.4)
    _arm(p, SHOULDER, ELBOW)
    p.text(0.29, 0.06, "θ1", "ink-3")
    p.text(ex + 0.17, ey + 0.17, "θ2", "ink-3")
    c = _cpanel(w["cspace"], w)
    c.points([SHOULDER], [ELBOW], "ink", r=5.5)
    return _svg([p], w["alt"], lang, height=_ARM_HEIGHT) + _svg([c], w["cspace"], lang, height=270)


# --- the slider over the elbow angle -----------------------------------------------------------------------------------

EXPLORE_TEXT = {
    "en": {"title": "Elbow angle: {e}°", "arm": "The arm and the box", "cspace": "Configuration space",
           "box": "box", "t1": "θ1, shoulder (°)", "t2": "θ2, elbow (°)",
           "alt": "The arm with its shoulder at 30 degrees and its elbow at {e} degrees, beside a box. Below, the "
                  "configuration space: every setting at which the arm is in the box is gray, and the setting now is a "
                  "ring at 30 and {e}.",
           "said": "**{e}°**: the hand is at {p}.",
           "upper": " The upper arm is in the box.", "fore": " The forearm hits the box: the ring lies in the gray.",
           "free": " The arm is clear of the box."},
    "nl": {"title": "Elleboogshoek: {e}°", "arm": "De arm en de doos", "cspace": "Configuration space",
           "box": "doos", "t1": "θ1, schouder (°)", "t2": "θ2, elleboog (°)",
           "alt": "De arm met de schouder op 30 graden en de elleboog op {e} graden, naast een doos. Eronder de "
                  "configuration space: elke stand waarin de arm in de doos zit is grijs, en de stand van nu is een "
                  "ring bij 30 en {e}.",
           "said": "**{e}°**: de hand staat op {p}.",
           "upper": " De bovenarm zit in de doos.", "fore": " De onderarm raakt de doos: de ring ligt in het grijs.",
           "free": " De arm blijft vrij van de doos."},
}


def elbow_frame(e, lang: str) -> tuple:
    """For the slider: the arm at the shoulder angle SHOULDER and elbow angle e beside the box, the configuration space
    with its forbidden region, and the sentence under it."""
    lang = _lang(lang)
    t = EXPLORE_TEXT[lang]
    try:
        e = float(e)
    except (TypeError, ValueError):
        e = ELBOW
    e = min(ELBOWS, key=lambda v: abs(v - e)) if math.isfinite(e) else ELBOW
    p = chart.Panel(_ARM_X, _ARM_Y, title=t["arm"], xticks=[0, 0.5, 1.0], yticks=[0, 0.5], xlabel="x (m)",
                    ylabel="y (m)")
    _box(p)
    p.text((BOX[0] + BOX[1]) / 2, (BOX[2] + BOX[3]) / 2, t["box"], "ink-3")
    _arm(p, SHOULDER, e)
    c = _cpanel(t["cspace"], t)
    _cspace(c)
    c.line([SHOULDER, SHOULDER], [-180, 180], "ink-3", 1.2, dashed=True)
    c.points([SHOULDER], [e], "ink", r=6, hollow=True)
    hx, hy = hand(SHOULDER, e)
    where = hits(SHOULDER, e)
    said = t["said"].format(e=num(e, lang), p=pair(hx, hy, lang)) + t[where or "free"]
    title = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink)">'
             f'{html.escape(t["title"].format(e=num(e, lang)))}</div>')
    alt = t["alt"].format(e=num(e, lang))
    body = title + _svg([p], alt, lang, height=_ARM_HEIGHT) + _svg([c], t["cspace"], lang, height=270)
    return body, said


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
    if isinstance(v, (bool, np.bool_)):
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

MECHANISMS = [   # what the picture of grubler shows: a name, the bodies with the ground, the freedoms of the joints
    ({"en": "four-bar linkage", "nl": "vierstangenmechanisme", "the": "het vierstangenmechanisme"}, 4, [1, 1, 1, 1]),
    ({"en": "door", "nl": "deur", "the": "de deur"}, 2, [1]),
    ({"en": "arm of two links", "nl": "arm van twee delen", "the": "de arm van twee delen"}, 3, [1, 1]),
    ({"en": "triangle of bars", "nl": "driehoek van staven", "the": "de driehoek van staven"}, 3, [1, 1, 1]),
    ({"en": "five-bar linkage", "nl": "vijfstangenmechanisme", "the": "het vijfstangenmechanisme"}, 5, [1] * 5),
    ({"en": "six-bar linkage", "nl": "zesstangenmechanisme", "the": "het zesstangenmechanisme"}, 6, [1] * 7),
    ({"en": "puck on ice", "nl": "puck op ijs", "the": "de puck op ijs"}, 2, []),
]

PICTURE_TEXT = {
    "en": {
        "grubler": {
            "title": "Your count",
            "head": "Your `grubler` for seven flat mechanisms. Blue: your degrees of freedom; open ring: the course's.",
            "x": "degrees of freedom",
            "same": "Right for all seven: the four-bar linkage moves in one way, the triangle of bars not at all, and "
                    "the puck on ice in three.",
            "other": "Your count differs for {n} of the seven: for the {name}, yours gives {got} and the course "
                     "gives {want}.",
            "off": "Some of your counts lie outside the picture and are drawn at its edge.",
            "none": "Your `grubler` stops with an error, takes too long or gives something other than a number: there "
                    "is nothing to draw yet."},
        "hand": {
            "title": "Your hand",
            "head": "The arm at `hand(30, 60)`, and the hand for every elbow angle from -150 to 150 degrees with the "
                    "shoulder at 30. Blue: your hands; dashed: the circle the course's hand moves on.",
            "x": "x (m)",
            "same": "Right: at 30 and 60 degrees, the hand is at (0.43, 0.65), straight above the elbow, and for every "
                    "elbow angle your hand lies on the circle around the elbow.",
            "other": "Yours: {got} at 30 and 60 degrees. The course's: (0.43, 0.65).",
            "off": "Some of your hands lie outside this picture.",
            "none": "Your `hand` stops with an error, takes too long or gives something other than two numbers: there "
                    "is nothing to draw yet."},
    },
    "nl": {
        "grubler": {
            "title": "Je telling",
            "head": "Je `grubler` voor zeven platte mechanismen. Blauw: je vrijheidsgraden; open ring: de telling van "
                    "de course.",
            "x": "vrijheidsgraden",
            "same": "Goed voor alle zeven: het vierstangenmechanisme beweegt op één manier, de driehoek van staven "
                    "helemaal niet, en de puck op ijs op drie manieren.",
            "other": "Je telling wijkt af bij {n} van de zeven: voor {name} krijg jij {got}, en de course {want}.",
            "off": "Een deel van je tellingen valt buiten het plaatje en staat op de rand getekend.",
            "none": "Je `grubler` stopt met een fout, duurt te lang of geeft iets anders dan een getal: er valt nog "
                    "niets te tekenen."},
        "hand": {
            "title": "Je hand",
            "head": "De arm bij `hand(30, 60)`, en de hand bij elke elleboogshoek van -150 tot 150 graden met de "
                    "schouder op 30. Blauw: je handen; gestreept: de cirkel waarover de hand van de course beweegt.",
            "x": "x (m)",
            "same": "Goed: bij 30 en 60 graden staat de hand op (0,43; 0,65), recht boven de elleboog, en bij elke "
                    "elleboogshoek ligt je hand op de cirkel rond de elleboog.",
            "other": "Het jouwe: {got} bij 30 en 60 graden. De course: (0,43; 0,65).",
            "off": "Een deel van je handen valt buiten dit plaatje.",
            "none": "Je `hand` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt nog "
                    "niets te tekenen."},
    },
}

_COUNT_X = (-6, 6)


def grubler_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["grubler"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [_number(fn(n, list(fs))) for _, n, fs in MECHANISMS])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    rows = len(MECHANISMS)
    p = chart.Panel(_COUNT_X, (-0.7, rows - 0.3), xlabel=w["x"], xticks=[-6, -3, 0, 3, 6], yticks=[])
    p.line([0, 0], [-0.7, rows - 0.3], "axis", 1.0)
    off = False
    for i, ((name, n, fs), g) in enumerate(zip(MECHANISMS, got)):
        y = rows - 1 - i
        right = grubler(n, fs)
        shown = min(max(g, _COUNT_X[0]), _COUNT_X[1])
        off = off or shown != g
        p.text(_COUNT_X[0], y + 0.42, name[lang], "ink-3", anchor="start")
        p.points([right], [y], "ink", r=6, hollow=True)
        p.points([shown], [y], "pred", r=3.6)
    wrong = [(name, g, grubler(n, fs)) for (name, n, fs), g in zip(MECHANISMS, got) if not math.isclose(g, grubler(n, fs))]
    if wrong:
        name, g, want = wrong[0]
        say = w["other"].format(n=len(wrong), name=name["the" if lang == "nl" else lang], got=num(g, lang),
                                want=num(want, lang))
    else:
        say = w["same"]
    if off:
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=300) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def hand_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["hand"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [_pair(fn(SHOULDER, e)) for e in ELBOWS] + [_pair(fn(SHOULDER, ELBOW))])
    if got is None or got is _STOPPED or got is _SLOW or got[-1] is None:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    p = chart.Panel(_ARM_X, _ARM_Y, xlabel=w["x"], xticks=[0, 0.5, 1.0], yticks=[0, 0.5], ylabel="y (m)")
    ex, ey = elbow_point(SHOULDER)
    circle = [k * 2 * math.pi / 72 for k in range(73)]
    p.line([ex + L2 * math.cos(a) for a in circle], [ey + L2 * math.sin(a) for a in circle], "ink-3", 1.2, dashed=True)
    _arm(p, SHOULDER, ELBOW, "ink-3", 2.4)
    inside = [(x, y) for x, y in (g for g in got if g is not None)
              if _ARM_X[0] <= x <= _ARM_X[1] and _ARM_Y[0] <= y <= _ARM_Y[1]]
    if inside:
        p.points([x for x, _ in inside], [y for _, y in inside], "pred", r=3.2)
    x, y = got[-1]
    if _ARM_X[0] <= x <= _ARM_X[1] and _ARM_Y[0] <= y <= _ARM_Y[1]:
        p.points([x], [y], "pred", r=5.5)
    rx, ry = hand(SHOULDER, ELBOW)
    right = all(g is not None and math.isclose(g[0], r[0], abs_tol=1e-6) and math.isclose(g[1], r[1], abs_tol=1e-6)
                for g, r in zip(got, [hand(SHOULDER, e) for e in ELBOWS] + [(rx, ry)]))
    say = w["same"] if right else w["other"].format(got=pair(x, y, lang))
    if len(inside) < sum(1 for g in got if g is not None):
        say += " " + w["off"]
    body = head + _svg([p], w["title"], lang, height=_ARM_HEIGHT) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "six" is the choice question at the end.
REQUIRED = ["grubler", "hand", "count", "six"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _short(v: float) -> str:
    out = f"{round(float(v), 4) + 0.0:g}"
    return "0" if out == "-0" else out


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to four decimals: a pair as (0.433, 0.65)."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(bool(v)) if v is not None else "None"
    if isinstance(v, (int, float, np.integer, np.floating)):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if isinstance(v, (tuple, list)) and len(v) <= 6 and all(
            isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, (bool, np.bool_)) for x in v):
        inner = ", ".join(_short(x) if math.isfinite(float(x)) else repr(float(x)) for x in v)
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

# exercise 3: nine things by their degrees of freedom
_ONE = {"en": "It can only go back and forth along one line: how many numbers say where it is?",
        "nl": "Het kan alleen heen en weer langs één lijn: hoeveel getallen zeggen waar het is?"}
_THREE = {"en": "It stays on a flat surface: two numbers for where, and how many for which way it points?",
          "nl": "Het blijft op een plat vlak: twee getallen voor de plek, en hoeveel voor de richting?"}
_SIX = {"en": "It moves freely through air or water: three numbers for where, and how many for how it is turned?",
        "nl": "Het beweegt vrij door lucht of water: drie getallen voor de plek, en hoeveel voor hoe het gedraaid is?"}

COUNT_SORT = Sort(
    name="count",
    groups={
        "one": {"en": "1 degree of freedom", "nl": "1 vrijheidsgraad"},
        "three": {"en": "3 degrees of freedom", "nl": "3 vrijheidsgraden"},
        "six": {"en": "6 degrees of freedom", "nl": "6 vrijheidsgraden"},
    },
    items={
        "train": {"en": "**Train.** How far along its track is the train?",
                  "nl": "**Trein.** Hoe ver langs het spoor staat de trein?"},
        "elevator": {"en": "**Elevator.** How high in its shaft is the car of the elevator?",
                     "nl": "**Lift.** Hoe hoog in de schacht hangt de liftkooi?"},
        "drawer": {"en": "**Drawer.** How far is the drawer pulled out?",
                   "nl": "**Lade.** Hoe ver staat de lade open?"},
        "parking": {"en": "**Car on a parking lot.** Where on the flat lot is the car, and which way does it point?",
                    "nl": "**Auto op een parkeerterrein.** Waar op het vlakke terrein staat de auto, en welke kant wijst de neus op?"},
        "vacuum": {"en": "**Robot vacuum.** Where on the floor is the robot, and which way does it face?",
                   "nl": "**Robotstofzuiger.** Waar op de vloer staat de robot, en welke kant kijkt de robot op?"},
        "puck": {"en": "**Puck on ice.** Where on the ice does the puck slide, and how far has it turned?",
                 "nl": "**Puck op ijs.** Waar op het ijs glijdt de puck, en hoe ver is de puck gedraaid?"},
        "drone": {"en": "**Drone.** Where in the air is the drone, and how is it tilted and turned?",
                  "nl": "**Drone.** Waar in de lucht hangt de drone, en hoe staat de drone gekanteld en gedraaid?"},
        "submarine": {"en": "**Submarine.** Where under water is the submarine, and which way does it point and roll?",
                      "nl": "**Onderzeeboot.** Waar onder water vaart de onderzeeboot, en hoe staat de boot gedraaid en gekanteld?"},
        "ball": {"en": "**Thrown ball.** Where in the air is the ball, and how is it turned as it spins?",
                 "nl": "**Gegooide bal.** Waar in de lucht is de bal, en hoe staat de bal gedraaid terwijl de bal tolt?"},
    },
    solution={"train": "one", "elevator": "one", "drawer": "one", "parking": "three", "vacuum": "three",
              "puck": "three", "drone": "six", "submarine": "six", "ball": "six"},
    nudge={"train": _ONE, "elevator": _ONE, "drawer": _ONE, "parking": _THREE, "vacuum": _THREE, "puck": _THREE,
           "drone": _SIX, "submarine": _SIX, "ball": _SIX},
    texts={
        "missing": {"en": "I cannot see your choices. Run the cell with the nine things again.",
                    "nl": "Ik zie je keuzes niet. Voer de cel met de negen dingen opnieuw uit."},
        "empty": {"en": "Give each of the nine things its number of degrees of freedom.",
                  "nl": "Geef elk van de negen dingen het aantal vrijheidsgraden."},
        "unfinished": {"en": "Everything you placed so far is right. Place the rest too ({n} to go).",
                       "nl": "Je plaatsingen tot nu toe kloppen allemaal. Plaats ook de rest (nog {n})."},
        "wrong": {"en": "“{item}” is in the wrong group.",
                  "nl": "‘{item}’ staat in de verkeerde groep."},
        "correct": {"en": "All {n} are right. Along a track or a shaft, one number says where something is. On a flat surface, it takes two for the place and one for the direction. Free in air or water, three for the place and three for how it is turned.",
                    "nl": "Alle {n} kloppen. Langs een spoor of in een schacht zegt één getal waar iets is. Op een plat vlak zijn er twee nodig voor de plek en één voor de richting. Vrij in lucht of water drie voor de plek en drie voor hoe het gedraaid is."},
    },
)

# exercise 1: grubler, on the four-bar linkage first, then the other mechanisms of the picture
G_CASES = [(_Val(str(n), n), _Val(str(fs), fs)) for _, n, fs in MECHANISMS]
_G_START = ("def grubler(bodies, freedoms):\n"
            "    # every body but the ground has 3 freedoms in the plane\n"
            "    free = ...\n"
            "    taken = 0\n"
            "    for f in freedoms:\n"
            "        # a joint that leaves f freedoms takes 3 - f\n"
            "        taken = taken + ...\n"
            "    return free - taken\n")


def _g(free: str = "3 * (bodies - 1)", take: str = "(3 - f)") -> str:
    return _G_START.replace("free = ...", f"free = {free}").replace("taken + ...", f"taken + {take}")


_G = _g()
_G_GROUND = _g(free="3 * bodies")
_G_ADDS_F = _g(take="f")
_G_TAKES_ALL = _g(take="3")
_G_NO_THREE = _g(free="bodies - 1")
_G_SPACE = _g(free="6 * (bodies - 1)", take="(6 - f)")

# exercise 2: hand, at 30 and 60 degrees first, then other settings
H_CASES = [(_Val("30", 30), _Val("60", 60)), (_Val("0", 0), _Val("0", 0)), (_Val("90", 90), _Val("0", 0)),
           (_Val("0", 0), _Val("90", 90)), (_Val("45", 45), _Val("-90", -90)), (_Val("180", 180), _Val("180", 180)),
           (_Val("-30", -30), _Val("120", 120))]
_H_START = ("import numpy as np\n\n\n"
            "def hand(theta1, theta2):\n"
            "    # both angles in degrees; theta2 is measured from the upper arm\n"
            "    a1 = theta1 * np.pi / 180\n"
            "    a2 = ...\n"
            "    elbow_x = L1 * np.cos(a1)\n"
            "    elbow_y = L1 * np.sin(a1)\n"
            "    x = ...\n"
            "    y = ...\n"
            "    return x, y\n")


def _h(a2: str = "(theta1 + theta2) * np.pi / 180", x: str = "elbow_x + L2 * np.cos(a2)",
       y: str = "elbow_y + L2 * np.sin(a2)") -> str:
    return _H_START.replace("a2 = ...", f"a2 = {a2}").replace("x = ...", f"x = {x}").replace("y = ...", f"y = {y}")


_H = _h()
_H_OWN = _h(a2="theta2 * np.pi / 180")
_H_DEGREES = _h(a2="theta1 + theta2")
_H_NO_ELBOW = _h(x="L2 * np.cos(a2)", y="L2 * np.sin(a2)")
_H_SIN_COS = _h(x="elbow_x + L2 * np.sin(a2)", y="elbow_y + L2 * np.cos(a2)")
_H_L1 = _h(x="elbow_x + L1 * np.cos(a2)", y="elbow_y + L1 * np.sin(a2)")

EXERCISES = {
    "count": COUNT_SORT,
    "grubler": FunctionBox(
        name="grubler",
        picture=grubler_picture,
        function="grubler",
        names={},
        start=_G_START,
        solution=_G,
        show=_show,
        visible=G_CASES[:1],
        hidden=G_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("ground", wrong=_G_GROUND,
                    en="`{call}` gives {got}, and it should give {want}: your `free` counts the ground as a body that can move. Which of the `bodies` is fixed?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `free` telt de grond mee als een lichaam dat kan bewegen. Welk van de `bodies` zit vast?"),
            Mistake("adds-f", wrong=_G_ADDS_F,
                    en="`{call}` gives {got}, and it should give {want}: each joint of yours takes f freedoms, the very number it leaves. A hinge leaves 1 of the 3: how many does it take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij jou neemt elk gewricht f vrijheden, precies het aantal dat het overlaat. Een scharnier laat 1 van de 3 over: hoeveel neemt het?"),
            Mistake("takes-all", wrong=_G_TAKES_ALL,
                    en="`{call}` gives {got}, and it should give {want}: each joint of yours takes all 3 freedoms, so nothing can move. A hinge still lets two bars turn: how many freedoms does it leave?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij jou neemt elk gewricht alle 3 de vrijheden, en dan beweegt er niets. Een scharnier laat twee staven nog draaien: hoeveel vrijheden laat het over?"),
            Mistake("no-three", wrong=_G_NO_THREE,
                    en="`{call}` gives {got}, and it should give {want}: your `free` gives each body 1 freedom. A flat body can slide along x, slide along y and turn: how many is that?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `free` geeft elk lichaam 1 vrijheid. Een plat lichaam kan schuiven langs x, schuiven langs y en draaien: hoeveel is dat?"),
            Mistake("space", wrong=_G_SPACE,
                    en="`{call}` gives {got}, and it should give {want}: your count uses 6 freedoms per body, as in space. These mechanisms lie flat: how many freedoms does a body have in the plane?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telling rekent met 6 vrijheden per lichaam, zoals in de ruimte. Deze mechanismen liggen plat: hoeveel vrijheden heeft een lichaam in het vlak?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the freedoms of the bodies, and what each joint takes.",
                      "nl": "Vervang de twee keer `...`: de vrijheden van de lichamen, en wat elk gewricht neemt."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(bodies, freedoms)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(bodies, freedoms)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `free` 3 for every body but the ground, and does every joint take 3 minus its `f`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `free` 3 voor elk lichaam behalve de grond, en neemt elk gewricht 3 min de eigen `f`?"},
            "almost": {"en": "Right for the four-bar linkage. But `{call}` gives {got}, and it should give {want}. Does your function use the `bodies` and `freedoms` it gets?",
                       "nl": "Goed voor het vierstangenmechanisme. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `bodies` en `freedoms` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with `return free - taken`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met `return free - taken`?"},
            "correct": {"en": "Right: the four-bar linkage has 3 · 3 = 9 freedoms, and its four hinges take 2 each, 8 in all: 1 degree of freedom is left. The triangle of bars comes out at 0, a rigid frame, and the puck on ice at 3.",
                        "nl": "Goed: het vierstangenmechanisme heeft 3 · 3 = 9 vrijheden, en de vier scharnieren nemen er elk 2, samen 8: er blijft 1 vrijheidsgraad over. De driehoek van staven komt uit op 0, een star frame, en de puck op ijs op 3."},
        },
    ),
    "hand": FunctionBox(
        name="hand",
        picture=hand_picture,
        function="hand",
        names={"L1": L1, "L2": L2},
        start=_H_START,
        solution=_H,
        show=_show,
        visible=H_CASES[:1],
        hidden=H_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("own-angle", wrong=_H_OWN,
                    en="`{call}` gives {got}, and it should give {want}: your forearm points at `theta2` itself. The elbow angle is measured from the upper arm: in which direction does the forearm point, then?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je onderarm wijst naar `theta2` zelf. De elleboogshoek telt vanaf de bovenarm: welke kant wijst de onderarm dan op?"),
            Mistake("degrees", wrong=_H_DEGREES,
                    en="`{call}` gives {got}, and it should give {want}: your `a2` is in degrees, and `np.cos` and `np.sin` take radians. How did `a1` turn degrees into radians?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `a2` staat in graden, en `np.cos` en `np.sin` rekenen met radialen. Hoe maakte `a1` van graden radialen?"),
            Mistake("no-elbow", wrong=_H_NO_ELBOW,
                    en="`{call}` gives {got}, and it should give {want}: your hand is as far from the shoulder as the forearm is long. The forearm starts at the elbow: what do you add to it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je hand staat even ver van de schouder als de onderarm lang is. De onderarm begint bij de elleboog: wat tel je erbij op?"),
            Mistake("sin-cos", wrong=_H_SIN_COS,
                    en="`{call}` gives {got}, and it should give {want}: your `x` and `y` swap the cosine and the sine. Which of the two goes along x?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `x` en `y` verwisselen de cosinus en de sinus. Welke van de twee hoort bij x?"),
            Mistake("l1", wrong=_H_L1,
                    en="`{call}` gives {got}, and it should give {want}: your forearm is as long as the upper arm. How long is the forearm?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je onderarm is even lang als de bovenarm. Hoe lang is de onderarm?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: the direction of the forearm, and the x and y of the hand.",
                      "nl": "Vervang de drie keer `...`: de richting van de onderarm, en de x en y van de hand."},
            "arguments": {"en": "The check calls `{call}`, with two angles, and the `def` line of your function has another number of names between its parentheses. Can you keep `(theta1, theta2)`?",
                          "nl": "De check roept `{call}` aan, met twee hoeken, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(theta1, theta2)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the forearm point at `theta1 + theta2`, in radians, and does the hand lie `L2` from the elbow in that direction?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Wijst de onderarm naar `theta1 + theta2`, in radialen, en ligt de hand `L2` van de elleboog in deze richting?"},
            "almost": {"en": "Right for 30 and 60 degrees. But `{call}` gives {got}, and it should give {want}. Does your function use the `theta1` and `theta2` it gets?",
                       "nl": "Goed voor 30 en 60 graden. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `theta1` en `theta2` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two numbers. Does it still end with `return x, y`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee getallen zijn. Eindigt je functie nog met `return x, y`?"},
            "correct": {"en": "Right: at 30 and 60 degrees, the forearm points at 90 degrees, straight up, and the hand is at (0.433, 0.65). Stretched out at 0 and 0, it reaches 0.9 m; folded back at 180 and 180, it is 0.1 m from the shoulder.",
                        "nl": "Goed: bij 30 en 60 graden wijst de onderarm naar 90 graden, recht omhoog, en staat de hand op (0,433; 0,65). Gestrekt bij 0 en 0 reikt de arm 0,9 m ver; dubbelgevouwen bij 180 en 180 staat de hand 0,1 m van de schouder."},
        },
    ),
}

_RIGHT = dict(COUNT_SORT.solution)

CASES = [
    ("count", {}, "empty", None),
    ("count", _RIGHT, "correct", None),
    ("count", {"train": "one", "drone": "six"}, "wrong", "unfinished"),
    ("count", {**_RIGHT, "elevator": "three"}, "wrong", "wrong:elevator"),
    ("count", {**_RIGHT, "parking": "one"}, "wrong", "wrong:parking"),
    ("count", {**_RIGHT, "vacuum": "six"}, "wrong", "wrong:vacuum"),
    ("count", {**_RIGHT, "puck": "one"}, "wrong", "wrong:puck"),
    ("count", {**_RIGHT, "submarine": "three"}, "wrong", "wrong:submarine"),
    ("count", {**_RIGHT, "ball": "three"}, "wrong", "wrong:ball"),
    ("grubler", _G_START, "empty", None),
    ("grubler", _G, "correct", None),
    ("grubler", _G_GROUND, "wrong", "ground"),
    ("grubler", _G_ADDS_F, "wrong", "adds-f"),
    ("grubler", _G_TAKES_ALL, "wrong", "takes-all"),
    ("grubler", _G_NO_THREE, "wrong", "no-three"),
    ("grubler", _G_SPACE, "wrong", "space"),
    ("grubler", _g(take="(3 - ...)"), "wrong", "dots-left"),
    ("grubler", "def grubler(bodies, freedoms):\n    return 3 * (bodies - 1 - len(freedoms)) + sum(freedoms)\n",
     "correct", None),
    ("grubler", "def grubler(bodies, freedoms):\n    return 1\n", "almost", None),
    ("hand", _H_START, "empty", None),
    ("hand", _H, "correct", None),
    ("hand", _H_OWN, "wrong", "own-angle"),
    ("hand", _H_DEGREES, "wrong", "degrees"),
    ("hand", _H_NO_ELBOW, "wrong", "no-elbow"),
    ("hand", _H_SIN_COS, "wrong", "sin-cos"),
    ("hand", _H_L1, "wrong", "l1"),
    ("hand", _h(y="elbow_y + ..."), "wrong", "dots-left"),
    ("hand", "import math\n\n\ndef hand(theta1, theta2):\n    t1 = math.radians(theta1)\n    t2 = math.radians(theta1 + theta2)\n"
             "    return L1 * math.cos(t1) + L2 * math.cos(t2), L1 * math.sin(t1) + L2 * math.sin(t2)\n", "correct", None),
    ("hand", "def hand(theta1, theta2):\n    return 0.4330127018922193, 0.65\n", "almost", None),
]
