# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-line-follower: a simulated robot on a light floor with a dark line, a closed track shaped
like a peanut. Two light sensors 8 cm ahead of the robot read how dark the floor is under them (sense), a rule turns
their difference into a turn (think), and the motors drive 1.5 cm straight ahead and turn (act), 20 times a second.
sensors, steer and move, the functions the learner writes, the lap the robot drives with each of them, the figure of
the robot from above and the slider over k, how strongly the rule turns. Nothing here is random."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the track, the robot and the course's functions -------------------------------------------------------------------


def _fixed(a) -> np.ndarray:
    a = np.array(a, dtype=float)
    a.flags.writeable = False
    return a


_T = np.linspace(0, 2 * np.pi, 721)[:-1]
_R = 1.0 + 0.4 * np.cos(2 * _T) + 0.1 * np.sin(3 * _T)
TRACK = _fixed(np.stack([1.3 * _R * np.cos(_T), _R * np.sin(_T)], axis=1))   # the middle of the line, 720 points, in m
WIDTH = 0.016     # how far from the middle of the line the floor is half as dark, in m: the line is about 3 cm wide
AHEAD = _fixed([[0.08, 0.025], [0.08, -0.025]])   # the left and the right sensor in the robot's own frame, in m
V = 0.3           # how fast the robot drives, in m per second
DT = 0.05         # one step of the loop, in seconds: 20 steps a second
STEPS = 600       # 30 seconds: one lap of the track, and a little more
K = 4.0           # how strongly the rule of the lesson turns
KS = (0, 0.5, 1, 2, 4, 8, 16, 24, 32)   # the values of the slider
START = (0.0, 0.5, math.pi)   # on the line at the top of the track, facing left along it
LOST = 0.15       # farther than this from the middle of the line, the robot has lost it, in m
ZIGZAG = 50       # more turns from left to right and back than this in one lap: the robot swings across the line


def rotation(theta):
    """The 2 by 2 matrix that turns a point by theta radians, counterclockwise."""
    c = np.cos(theta)
    s = np.sin(theta)
    return np.array([[c, -s], [s, c]])


def turn_and_move(points, theta, t):
    """Every row of points turned by theta around the origin, then moved by t."""
    return points @ rotation(theta).T + t


def darkness(points) -> np.ndarray:
    """How dark the floor is at each row of points: 1 in the middle of the line, fading to 0 a few cm beside it."""
    points = np.asarray(points, dtype=float).reshape(-1, 2)
    d = np.sqrt(((points[:, None, :] - TRACK[None, :, :]) ** 2).sum(axis=2)).min(axis=1)
    return 1 / (1 + (d / WIDTH) ** 4)


def distance(x: float, y: float) -> float:
    """How far (x, y) is from the middle of the line, in m."""
    return float(np.sqrt(((TRACK - [x, y]) ** 2).sum(axis=1)).min())


def sensors(x, y, theta):
    """Where the two sensors of a robot at (x, y), facing theta, are in the room: the left one in the first row."""
    return AHEAD @ rotation(theta).T + np.array([x, y])


def steer(left, right, k):
    """How fast to turn, in radians per second, positive to the left: k times how much darker it is on the left."""
    return k * (left - right)


def move(x, y, theta, turn):
    """One step of the motors: V meters per second straight ahead for DT seconds, and a turn of turn radians per
    second."""
    new_x = x + V * np.cos(theta) * DT
    new_y = y + V * np.sin(theta) * DT
    new_theta = theta + turn * DT
    return new_x, new_y, new_theta


def _numbers(v, shape: tuple):
    """v as a float array of this shape with only finite numbers, or None; True and False are not numbers here."""
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        a = np.array(v, dtype=float)
    except Exception:   # noqa: BLE001
        return None
    if a.shape != shape or not np.isfinite(a).all():
        return None
    return a


def _flips(turns) -> int:
    """How often the turn changes from left to right or back, leaving out turns too small to see."""
    t = np.asarray(turns, dtype=float)
    t = t[np.abs(t) > 0.05]
    return int((np.diff(np.sign(t)) != 0).sum()) if len(t) > 1 else 0


def _around(path, parts: int = 24) -> float:
    """How much of the track the path passed: the share of its 24 parts with a point of the path near the line."""
    p = np.asarray(path, dtype=float)
    d = np.sqrt(((p[:, None, :] - TRACK[None, :, :]) ** 2).sum(axis=2))
    near = d.argmin(axis=1)[d.min(axis=1) <= LOST]
    return len(set((near * parts // len(TRACK)).tolist())) / parts


def drive(k=K, sense_fn=None, steer_fn=None, move_fn=None, steps: int = STEPS) -> dict:
    """The loop of the lesson from START: sense, think, act, `steps` times, with the course's sensors, steer and move,
    or the learner's where one is given. It stops 3 seconds after the robot lost the line, and where a function of the
    learner gives something that is not what it should be ("broken", with that function's name)."""
    x, y, theta = START
    path, turns, lost, broken = [(x, y)], [], None, None
    for i in range(steps):
        points = _numbers((sense_fn or sensors)(x, y, theta), (2, 2))
        if points is None:
            broken = "sensors"
            break
        left, right = (float(v) for v in darkness(points))
        turn = _numbers((steer_fn or steer)(left, right, k), ())
        if turn is None:
            broken = "steer"
            break
        new = _numbers((move_fn or move)(x, y, theta, float(turn)), (3,))
        if new is None:
            broken = "move"
            break
        x, y, theta = (float(v) for v in new)
        path.append((x, y))
        turns.append(float(turn))
        if lost is None and distance(x, y) > LOST:
            lost = round((i + 1) * DT, 2)
        if lost is not None and (i + 1) * DT > lost + 3:
            break
    return {"path": np.array(path), "lost": lost, "flips": _flips(turns), "broken": broken,
            "seconds": round(len(turns) * DT, 2), "around": _around(path)}


RUNS = {k: drive(k) for k in KS}   # the slider's laps, drawn once


def kind(run_: dict, k: float = K) -> str:
    """What a lap shows: the robot never turns, turns too little, follows the line, swings across it, stays near it
    without getting around the track, or turns too much."""
    if run_["lost"] is None:
        if run_["around"] < 1:
            return "stuck"
        return "zigzag" if run_["flips"] > ZIGZAG else "lap"
    if k == 0:
        return "zero"
    return "weak" if k < K else "strong"


def example_values() -> list:
    """What the worked example prints: the step, how far from the line in cm, the two readings and the turn."""
    ahead = np.array([[0.08, 0.025], [0.08, -0.025]])
    x, y, theta = 0.0, 0.02, 0.0
    out = []
    for step in range(12):
        c, s = np.cos(theta), np.sin(theta)
        rot = np.array([[c, -s], [s, c]])
        left, right = 1 / (1 + ((ahead @ rot.T + np.array([x, y]))[:, 1] / 0.016) ** 4)
        turn = 4.0 * (left - right)
        out.append((step, round(float(y) * 100, 1), round(float(left), 2), round(float(right), 2), round(float(turn), 2)))
        x, y, theta = x + 0.3 * np.cos(theta) * 0.05, y + 0.3 * np.sin(theta) * 0.05, theta + turn * 0.05
    return out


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


def number(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text: a decimal comma in Dutch, and a real minus sign."""
    out = f"{x + 0.0:.{digits}f}".replace("-", "−")
    out = out[1:] if out.startswith("−") and set(out[1:]) <= set("0.") else out   # no "−0.00"
    return out.replace(".", ",") if lang == "nl" else out


def short(x: float, lang: str) -> str:
    """A value of k or a time as short as it goes: 4, 0.5, 1.5; in Dutch 0,5."""
    out = f"{x + 0.0:g}"
    return out.replace(".", ",") if lang == "nl" else out


def _svg(panels: list, alt: str, lang: str, width: int = 330, height: int = 250) -> str:
    out = chart.figure(panels, alt=alt, width=width, height=height)
    return chart.with_decimal_comma(out) if lang == "nl" else out


def _height(x: tuple, y: tuple, width: int) -> int:
    """The height of a panel `width` wide on which one unit along x is as long as one unit along y: 72 px of the width
    and 80 px of the height go to the axes and the title."""
    return round((width - 72) * (y[1] - y[0]) / (x[1] - x[0])) + 80


# --- the robot from above ----------------------------------------------------------------------------------------------

ROBOT_TEXT = {
    "en": {"title": "The robot from above, in cm", "line": "the line", "forward": "forward", "wheel": "wheel and motor",
           "left": "left {v}", "right": "right {v}",
           "alt": "A robot from above, a circle with a wheel and motor on each side, facing right. A dark line runs "
                  "along it, 1.5 cm to its right. Two light sensors sit 8 cm ahead of it: the left one, 4 cm from the "
                  "line, reads {l}; the right one, 1 cm from the line, reads {r}.",
           "note": "The rule: `turn = k * (left - right)`, here 4 · ({l} − {r}) = {t} radians per second. Negative "
                   "is to the right: toward the line."},
    "nl": {"title": "De robot van bovenaf, in cm", "line": "de lijn", "forward": "vooruit", "wheel": "wiel en motor",
           "left": "links {v}", "right": "rechts {v}",
           "alt": "Een robot van bovenaf, een cirkel met aan elke kant een wiel en een motor, met de voorkant naar "
                  "rechts. Een donkere lijn loopt langs de robot, 1,5 cm rechts ervan. Twee lichtsensoren zitten 8 cm "
                  "voor de robot: de linker, 4 cm van de lijn, meet {l}; de rechter, 1 cm van de lijn, meet {r}.",
           "note": "De regel: `turn = k * (left - right)`, hier 4 · ({l} − {r}) = {t} radialen per seconde. Negatief "
                   "is naar rechts: naar de lijn toe."},
}

_ZOOM_X, _ZOOM_Y = (-8.0, 15.0), (-8.0, 8.0)
_BESIDE = -1.5   # the line, 1.5 cm to the right of the robot in the figure


def zoom_readings() -> tuple:
    """What the two sensors of the figure read: the line 1.5 cm to the right of the robot."""
    left = 1 / (1 + ((2.5 - _BESIDE) / (WIDTH * 100)) ** 4)
    right = 1 / (1 + ((-2.5 - _BESIDE) / (WIDTH * 100)) ** 4)
    return left, right


def _body(p: chart.Panel, role: str = "ink") -> None:
    """The robot at the origin of a panel in cm, facing right: a body of radius 5 cm, two wheels and a forward arrow."""
    a = np.linspace(0, 2 * np.pi, 61)
    p.line(5 * np.cos(a), 5 * np.sin(a), role, 1.8)
    for side in (1, -1):
        p.rect(-2.2, side * 5.2, 2.2, side * 6.6, "ink-2", solid=True)
    p.arrow(-2.5, 0, 3.2, 0, "ink-2", 1.8)


def robot_html(lang: str) -> str:
    """The robot from above with the line beside it, its two sensors and what they read."""
    lang = _lang(lang)
    w = ROBOT_TEXT[lang]
    p = chart.Panel(_ZOOM_X, _ZOOM_Y, title=w["title"], xticks=[-5, 0, 5, 10, 15], yticks=[-5, 0, 5])
    p.line(list(_ZOOM_X), [_BESIDE, _BESIDE], "data", 22)
    p.text(12.6, _BESIDE - 0.55, w["line"], "ink", halo=True)
    _body(p)
    p.text(0.3, 1.6, w["forward"], "ink-2")
    p.text(0, 7.4, w["wheel"], "ink-2")
    left, right = (round(v, 2) for v in zoom_readings())
    shown = {"l": number(left, lang), "r": number(right, lang), "t": number(K * (left - right), lang)}
    p.points([8, 8], [2.5, -2.5], "ink", r=4.5)
    p.text(11.2, 3.6, w["left"].format(v=shown["l"]), "ink")
    p.text(11.2, -4.6, w["right"].format(v=shown["r"]), "ink")
    svg = _svg([p], w["alt"].format(**shown), lang, height=_height(_ZOOM_X, _ZOOM_Y, 330))
    return f'<div style="max-width:330px">{svg}{_note(w["note"].format(**shown))}</div>'


# --- the track and a lap on it -----------------------------------------------------------------------------------------

_TRACK_X, _TRACK_Y = (-2.2, 2.2), (-1.0, 1.1)


def _inside(path) -> np.ndarray:
    """The path up to where it leaves the panel, so that a robot that drove off is drawn to the edge."""
    path = np.asarray(path, dtype=float)
    out = (path[:, 0] < _TRACK_X[0]) | (path[:, 0] > _TRACK_X[1]) | (path[:, 1] < _TRACK_Y[0]) | (path[:, 1] > _TRACK_Y[1])
    end = int(np.argmax(out)) if out.any() else len(path)
    return path[:max(end, 1)]


def _lost_at(run_: dict):
    """Where the robot is at the moment it lost the line."""
    if run_["lost"] is None:
        return None
    i = min(int(round(run_["lost"] / DT)), len(run_["path"]) - 1)
    return run_["path"][i]


def _track_panel(title: str, words: dict, run_: dict) -> chart.Panel:
    p = chart.Panel(_TRACK_X, _TRACK_Y, title=title, xticks=[-2, -1, 0, 1, 2], yticks=[-1, 0, 1], xlabel=words["x"],
                    ylabel=words["y"])
    p.line(list(TRACK[:, 0]) + [TRACK[0, 0]], list(TRACK[:, 1]) + [TRACK[0, 1]], "data", 7)
    x, y, theta = START
    p.points([x], [y], "ink", r=6, hollow=True)
    p.arrow(x, y, x + 0.35 * math.cos(theta), y + 0.35 * math.sin(theta), "ink", 1.8)
    # "start" under the ring, or over it when the robot lost the line just below the start
    at = _lost_at(run_)
    below = at is None or math.hypot(at[0] - x - 0.08, at[1] - y + 0.22) > 0.3
    p.text(x + 0.08, y - 0.22 if below else y + 0.22, words["start"], "ink")
    return p


def _lap(p: chart.Panel, run_: dict, role: str, words: dict) -> None:
    path = _inside(run_["path"])
    p.line(path[:, 0], path[:, 1], role, 1.8)
    at = _lost_at(run_)
    if at is not None and _TRACK_X[0] < at[0] < _TRACK_X[1] and _TRACK_Y[0] < at[1] < _TRACK_Y[1]:
        p.points([at[0]], [at[1]], role, r=7, hollow=True)
        # beside the ring, on the side away from the start, so that the two words never meet
        left = at[0] < -0.05 or at[0] > 1.6
        p.text(at[0] - 0.12 if left else at[0] + 0.12, at[1] - 0.04, words["lost"], role, "end" if left else "start",
               halo=True)


EXPLORE_TEXT = {
    "en": {"title": "The lap with k = {k}", "x": "x (m)", "y": "y (m)", "start": "start", "lost": "lost",
           "alt": "A closed track shaped like a peanut, about 3.7 m wide and 1.5 m high, seen from above, and the path "
                  "the robot drives from the start at the top, with k = {k}.",
           "zero": "**k = 0**: the robot never turns, and drives straight off the line after {t} s, where the track "
                   "bends.",
           "weak": "**k = {k}**: the robot turns too little. It leaves the line after {t} s, in a bend it cannot turn "
                   "sharply enough for.",
           "lap": "**k = {k}**: the robot follows the line for the whole lap of 30 s.",
           "stuck": "**k = {k}**: the robot stays near the line, but does not get around the track in 30 s.",
           "zigzag": "**k = {k}**: the robot stays on the line, but swings across it all the way: the turn changes from "
                     "left to right and back {n} times.",
           "strong": "**k = {k}**: the robot turns too much. Each turn takes the sensors past the line, the next one "
                     "back even further, and after {t} s it loses the line."},
    "nl": {"title": "De ronde met k = {k}", "x": "x (m)", "y": "y (m)", "start": "start", "lost": "kwijt",
           "alt": "Een gesloten baan in de vorm van een pinda, ongeveer 3,7 m breed en 1,5 m hoog, van bovenaf, en de "
                  "weg van de robot vanaf de start bovenaan, met k = {k}.",
           "zero": "**k = 0**: de robot draait nooit, en rijdt na {t} s rechtdoor van de lijn af, waar de baan "
                   "afbuigt.",
           "weak": "**k = {k}**: de robot draait te weinig. Na {t} s raakt de robot de lijn kwijt, in een bocht te "
                   "scherp voor zo'n zwakke regel.",
           "lap": "**k = {k}**: de robot volgt de lijn de hele ronde van 30 s.",
           "stuck": "**k = {k}**: de robot blijft bij de lijn, en komt in 30 s toch niet rond de baan.",
           "zigzag": "**k = {k}**: de robot blijft op de lijn, en slingert er de hele weg overheen: de draai wisselt "
                     "{n} keer van links naar rechts of terug.",
           "strong": "**k = {k}**: de robot draait te veel. Elke draai brengt de sensoren voorbij de lijn, de volgende "
                     "nog verder terug, en na {t} s raakt de robot de lijn kwijt."},
}


def track_frame(k, lang: str) -> tuple:
    """For the slider: the lap with this k, and the sentence under it."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    try:
        k = float(k)
    except (TypeError, ValueError):
        k = K
    k = min(KS, key=lambda v: abs(v - k)) if math.isfinite(k) else K
    run_ = RUNS[k]
    ks = short(k, lang)
    p = _track_panel(w["title"].format(k=ks), w, run_)
    _lap(p, run_, "ink", w)
    said = w[kind(run_, k)].format(k=ks, t=short(run_["lost"] or 0, lang), n=run_["flips"])
    svg = _svg([p], w["alt"].format(k=ks), lang, height=_height(_TRACK_X, _TRACK_Y, 330))
    return svg, said


# --- the learner's function, safely ------------------------------------------------------------------------------------

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 4   # what the learner's function gets for a whole lap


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

PICTURE_TEXT = {
    "en": {
        "x": "x (m)", "y": "y (m)", "start": "start", "lost": "lost", "zoom": "Seen from the robot, in cm",
        "off": "your sensors: outside this picture", "off_one": "one of your sensors: outside this picture",
        "lap": "The robot follows the line for the whole lap of 30 s.",
        "stuck": "The robot stays near the line, but does not get around the track in 30 s.",
        "zigzag": "The robot stays on the line, but swings across it: the turn changes from left to right and back {n} "
                  "times.",
        "lost_line": "The robot loses the line after {t} s.",
        "broken": "After {t} s, your `{name}` gives something it should not, and the robot stops there.",
        "sensors": {
            "title": "Your sensors, on the track",
            "alt": "Top: the robot from above with your two sensors and the places they belong. Bottom: the track and "
                   "the path the robot drives with your sensors.",
            "head": "Top: `sensors(1.0, 0.5, np.pi / 2)` seen from the robot, facing right, with your two sensors in "
                    "blue and gray rings where they belong. Bottom: a lap with your `sensors` and the course's rule "
                    "and motors.",
            "same": "Your sensors sit where they belong: 8 cm ahead of the robot, 2.5 cm to its left and to its right.",
            "other": "Your sensors are not where they belong, so the robot reads the floor in the wrong places.",
            "none": "Your `sensors` stops with an error, takes too long or gives something other than two rows of 2 "
                    "numbers: there is nothing to draw yet."},
        "steer": {
            "title": "Your rule, on the track",
            "alt": "The track seen from above and the path the robot drives with your rule and k = 4.",
            "head": "A lap with your `steer` and k = 4, and the course's sensors and motors. Gray: the line. Blue: where "
                    "the robot drives.",
            "same": "Your rule is `k * (left - right)`.",
            "other": "Your rule is not `k * (left - right)`; the lap shows what it does.",
            "none": "Your `steer` stops with an error, takes too long or gives something other than one number: there "
                    "is nothing to draw yet."},
        "move": {
            "title": "Your motors, on the track",
            "alt": "The track seen from above and the path the robot drives with your step of the motors.",
            "head": "A lap with your `move`, and the course's sensors and rule. Gray: the line. Blue: where the robot "
                    "drives.",
            "same": "Your step is right: 1.5 cm straight ahead, then the turn.",
            "other": "Your step is not 1.5 cm straight ahead and then the turn; the lap shows what it does.",
            "none": "Your `move` stops with an error, takes too long or gives something other than three numbers: "
                    "there is nothing to draw yet."},
    },
    "nl": {
        "x": "x (m)", "y": "y (m)", "start": "start", "lost": "kwijt", "zoom": "Gezien vanuit de robot, in cm",
        "off": "je sensoren: buiten dit plaatje", "off_one": "een van je sensoren: buiten dit plaatje",
        "lap": "De robot volgt de lijn de hele ronde van 30 s.",
        "stuck": "De robot blijft bij de lijn, en komt in 30 s toch niet rond de baan.",
        "zigzag": "De robot blijft op de lijn, en slingert er overheen: de draai wisselt {n} keer van links naar rechts "
                  "of terug.",
        "lost_line": "De robot raakt de lijn kwijt na {t} s.",
        "broken": "Na {t} s geeft je `{name}` iets wat niet klopt, en de robot stopt daar.",
        "sensors": {
            "title": "Je sensoren, op de baan",
            "alt": "Boven: de robot van bovenaf met je twee sensoren en de plekken waar de sensoren horen. Onder: de "
                   "baan en de weg van de robot met je sensoren.",
            "head": "Boven: `sensors(1.0, 0.5, np.pi / 2)` gezien vanuit de robot, met de voorkant naar rechts, met je "
                    "twee sensoren in blauw en grijze ringen waar de sensoren horen. Onder: een ronde met je `sensors` "
                    "en de regel en motoren van de course.",
            "same": "Je sensoren zitten op de goede plek: 8 cm voor de robot, 2,5 cm links en 2,5 cm rechts.",
            "other": "Je sensoren zitten niet op de goede plek, en de robot meet de vloer dan op de verkeerde plekken.",
            "none": "Je `sensors` stopt met een fout, duurt te lang of geeft iets anders dan twee rijen van 2 getallen: "
                    "er valt nog niets te tekenen."},
        "steer": {
            "title": "Je regel, op de baan",
            "alt": "De baan van bovenaf en de weg van de robot met je regel en k = 4.",
            "head": "Een ronde met je `steer` en k = 4, en de sensoren en motoren van de course. Grijs: de lijn. Blauw: "
                    "waar de robot rijdt.",
            "same": "Je regel is `k * (left - right)`.",
            "other": "Je regel is niet `k * (left - right)`; de ronde laat zien wat je regel doet.",
            "none": "Je `steer` stopt met een fout, duurt te lang of geeft iets anders dan één getal: er valt nog niets "
                    "te tekenen."},
        "move": {
            "title": "Je motoren, op de baan",
            "alt": "De baan van bovenaf en de weg van de robot met je stap van de motoren.",
            "head": "Een ronde met je `move`, en de sensoren en de regel van de course. Grijs: de lijn. Blauw: waar de "
                    "robot rijdt.",
            "same": "Je stap klopt: 1,5 cm rechtdoor, en dan de draai.",
            "other": "Je stap is niet 1,5 cm rechtdoor en dan de draai; de ronde laat zien wat je stap doet.",
            "none": "Je `move` stopt met een fout, duurt te lang of geeft iets anders dan drie getallen: er valt nog "
                    "niets te tekenen."},
    },
}

_PROBES = {   # a few calls of each function, to say whether the learner's gives what the course's gives
    "sensors": [(1.0, 0.5, math.pi / 2), (0.3, -0.2, 2.0), (-1.0, 0.4, -0.7)],
    "steer": [(0.8, 0.2, 4.0), (0.1, 0.7, 2.5), (0.0, 0.0, 4.0)],
    "move": [(0.0, 0.5, math.pi, 2.0), (1.0, -0.3, 0.4, -1.5), (-0.5, 0.2, -2.0, 0.0)],
}
_COURSE = {"sensors": sensors, "steer": steer, "move": move}
_SHAPES = {"sensors": (2, 2), "steer": (), "move": (3,)}


def _same(name: str, fn) -> bool:
    for args in _PROBES[name]:
        got = _numbers(fn(*args), _SHAPES[name])
        if got is None or not np.allclose(got, np.array(_COURSE[name](*args), dtype=float), atol=1e-6):
            return False
    return True


def _outcome(w: dict, run_: dict, lang: str, name: str) -> str:
    if run_["broken"]:
        return w["broken"].format(t=short(run_["seconds"], lang), name=run_["broken"])
    if run_["lost"] is not None:
        return w["lost_line"].format(t=short(run_["lost"], lang))
    if run_["around"] < 1:
        return w["stuck"]
    return w["zigzag"].format(n=run_["flips"]) if run_["flips"] > ZIGZAG else w["lap"]


_MINE_X, _MINE_Y = (-10.0, 15.0), (-10.0, 10.0)   # the robot and the learner's sensors, in cm


def _none(w: dict, head: str) -> str:
    return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])


def _picture(seen, name: str) -> str:
    lang = _lang(seen.lang)
    texts = PICTURE_TEXT[lang]
    w = texts[name]
    head = _note(w["head"])
    fn = _fn(seen)
    if fn is None:
        return _none(w, head)
    first = _call(lambda: _numbers(fn(*_PROBES[name][0]), _SHAPES[name]))
    if not isinstance(first, np.ndarray):
        return _none(w, head)
    same = _call(lambda: _same(name, fn))
    run_ = _call(lambda: drive(K, **{{"sensors": "sense_fn", "steer": "steer_fn", "move": "move_fn"}[name]: fn}))
    if not isinstance(run_, dict):
        return _none(w, head)
    svgs = ""
    if name == "sensors":
        z = chart.Panel(_MINE_X, _MINE_Y, title=texts["zoom"], xticks=[-10, -5, 0, 5, 10, 15], yticks=[-10, -5, 0, 5, 10])
        _body(z)
        # the learner's two points in the robot's own frame, in cm: back from the room, turned by -90 degrees
        mine = (first - np.array([1.0, 0.5])) @ rotation(math.pi / 2) * 100
        z.points(AHEAD[:, 0] * 100, AHEAD[:, 1] * 100, "ink-3", r=8, hollow=True)
        inside = ((mine[:, 0] > _MINE_X[0] + 0.5) & (mine[:, 0] < _MINE_X[1] - 0.5)
                  & (mine[:, 1] > _MINE_Y[0] + 0.5) & (mine[:, 1] < _MINE_Y[1] - 0.5))
        if inside.any():
            z.points(mine[inside, 0], mine[inside, 1], "pred", r=4.5)
        if not inside.all():
            z.text(2.5, -8.6, texts["off" if not inside.any() else "off_one"], "pred", halo=True)
        svgs += _svg([z], w["alt"], lang, height=_height(_MINE_X, _MINE_Y, 330))
    p = _track_panel("", texts, run_)
    _lap(p, run_, "pred", texts)
    svgs += _svg([p], w["alt"], lang, height=_height(_TRACK_X, _TRACK_Y, 330))
    say = w["same" if same is True else "other"] + " " + _outcome(texts, run_, lang, name)
    return yours.figure(w["title"], head + svgs + _note(say), alt=w["title"])


def sensors_picture(seen) -> str:
    return _picture(seen, "sensors")


def steer_picture(seen) -> str:
    return _picture(seen, "steer")


def move_picture(seen) -> str:
    return _picture(seen, "move")


# --- the exercises -----------------------------------------------------------------------------------------------------

# The lesson is done when these are correct. "bigger" is the choice question at the end.
REQUIRED = ["sensors", "steer", "move", "bigger"]


class _Val:
    """A test value that a check message shows as code: written out, or by a name of the lesson."""

    def __init__(self, shown: str, value):
        self.shown, self.value = shown, value

    def __repr__(self) -> str:
        return self.shown

    def __deepcopy__(self, memo):
        return self.value


def _v(shown: str, value) -> _Val:
    return _Val(shown, value)


def _short(v: float) -> str:
    out = f"{round(float(v), 3) + 0.0:g}"
    return "0" if out == "-0" else out


def _show(v) -> str:
    """A value the way code writes it, with numbers rounded to three decimals: a tuple in parentheses, an array as rows
    of numbers."""
    if isinstance(v, (bool, np.bool_)) or v is None:
        return repr(v if v is None else bool(v))
    if isinstance(v, str):
        out = repr(v)
        return out if len(out) <= 120 else out[:120] + "…"
    try:
        a = np.array(v, dtype=float)
    except Exception:   # noqa: BLE001
        out = repr(v)
        return out if len(out) <= 120 else out[:120] + "…"
    if a.ndim == 0:
        return _short(a)
    if a.ndim == 1 and a.size <= 9:
        inner = ", ".join(_short(x) for x in a)
        return f"({inner})" if isinstance(v, tuple) else f"[{inner}]"
    if a.ndim == 2 and a.size <= 12:
        return "[" + ", ".join("[" + ", ".join(_short(x) for x in row) + "]" for row in a) + "]"
    return f"an array of shape {a.shape}"


_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# exercise 1: sensors, for a robot facing up, then other places and angles
S_CASES = [(_v("1.0", 1.0), _v("0.5", 0.5), _v("np.pi / 2", math.pi / 2)),
           (_v("0.0", 0.0), _v("0.5", 0.5), _v("np.pi", math.pi)),
           (_v("0.0", 0.0), _v("0.0", 0.0), _v("0.0", 0.0)),
           (_v("-1.0", -1.0), _v("2.0", 2.0), _v("-np.pi / 4", -math.pi / 4)),
           (_v("0.5", 0.5), _v("-0.3", -0.3), _v("2.0", 2.0)),
           (_v("2.0", 2.0), _v("1.0", 1.0), _v("np.pi / 6", math.pi / 6))]
_S_START = ("import numpy as np\n\n\n"
            "def sensors(x, y, theta):\n"
            "    # the two light sensors in the robot's own frame: 8 cm ahead, 2.5 cm to its left and to its right\n"
            "    ahead = np.array([[0.08, 0.025],\n"
            "                      [0.08, -0.025]])\n"
            "    # the same two points in the room: turned by theta, then moved to (x, y)\n"
            "    return ...\n")


def _s(back: str = "ahead @ rotation(theta).T + np.array([x, y])") -> str:
    return _S_START.replace("return ...", f"return {back}")


_S = _s()
_S_NO_T = _s("ahead @ rotation(theta) + np.array([x, y])")
_S_MATRIX_FIRST = _s("rotation(theta) @ ahead + np.array([x, y])")
_S_NO_MOVE = _s("ahead @ rotation(theta).T")
_S_SWAPPED = _s("ahead @ rotation(theta).T + np.array([y, x])")
_S_MOVE_FIRST = _s("(ahead + np.array([x, y])) @ rotation(theta).T")

# exercise 2: steer, darker on the left at k = 4, then other readings and other k
T_CASES = [(_v("0.8", 0.8), _v("0.2", 0.2), _v("4.0", 4.0)),
           (_v("0.1", 0.1), _v("0.9", 0.9), _v("4.0", 4.0)),
           (_v("0.5", 0.5), _v("0.5", 0.5), _v("4.0", 4.0)),
           (_v("0.0", 0.0), _v("1.0", 1.0), _v("1.0", 1.0)),
           (_v("1.0", 1.0), _v("0.0", 0.0), _v("16.0", 16.0)),
           (_v("0.3", 0.3), _v("0.1", 0.1), _v("0.5", 0.5))]
_T_START = ("def steer(left, right, k):\n"
            "    # left, right: how dark the floor is under each sensor, from 0 to 1\n"
            "    # give back how fast to turn, in radians per second, positive to the left\n"
            "    return ...\n")


def _t(back: str = "k * (left - right)") -> str:
    return _T_START.replace("return ...", f"return {back}")


_T = _t()
_T_SWAPPED = _t("k * (right - left)")
_T_NO_K = _t("left - right")
_T_SUM = _t("k * (left + right)")
_T_FULL = ("def steer(left, right, k):\n"
           "    if left > right:\n"
           "        return k\n"
           "    return -k\n")

# exercise 3: move, at the start of the track, then other places, angles and turns
M_CASES = [(_v("0.0", 0.0), _v("0.5", 0.5), _v("np.pi", math.pi), _v("2.0", 2.0)),
           (_v("0.0", 0.0), _v("0.0", 0.0), _v("0.0", 0.0), _v("0.0", 0.0)),
           (_v("1.0", 1.0), _v("-0.3", -0.3), _v("np.pi / 2", math.pi / 2), _v("-1.5", -1.5)),
           (_v("-0.5", -0.5), _v("0.2", 0.2), _v("-2.0", -2.0), _v("4.0", 4.0)),
           (_v("2.0", 2.0), _v("1.0", 1.0), _v("np.pi / 6", math.pi / 6), _v("10.0", 10.0)),
           (_v("0.3", 0.3), _v("0.4", 0.4), _v("7.0", 7.0), _v("-0.5", -0.5))]
_M_START = ("import numpy as np\n\n\n"
            "def move(x, y, theta, turn):\n"
            "    # drive V meters per second straight ahead for DT seconds, and turn at turn radians per second\n"
            "    new_x = ...\n"
            "    new_y = ...\n"
            "    new_theta = ...\n"
            "    return new_x, new_y, new_theta\n")


def _m(nx: str = "x + V * np.cos(theta) * DT", ny: str = "y + V * np.sin(theta) * DT",
       nt: str = "theta + turn * DT") -> str:
    return (_M_START.replace("new_x = ...", f"new_x = {nx}").replace("new_y = ...", f"new_y = {ny}")
            .replace("new_theta = ...", f"new_theta = {nt}"))


_M = _m()
_M_SWAPPED = _m(nx="x + V * np.sin(theta) * DT", ny="y + V * np.cos(theta) * DT")
_M_NO_DT = _m(nx="x + V * np.cos(theta)", ny="y + V * np.sin(theta)", nt="theta + turn")
_M_NO_TURN = _m(nt="theta")
_M_TURN_FIRST = _m(nx="x + V * np.cos(theta + turn * DT) * DT", ny="y + V * np.sin(theta + turn * DT) * DT")
_M_DEGREES = _m(nx="x + V * np.cos(theta * np.pi / 180) * DT", ny="y + V * np.sin(theta * np.pi / 180) * DT")

EXERCISES = {
    "sensors": FunctionBox(
        name="sensors",
        picture=sensors_picture,
        function="sensors",
        names={"rotation": rotation, "turn_and_move": turn_and_move},
        start=_S_START,
        solution=_S,
        show=_show,
        visible=S_CASES[:1],
        hidden=S_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("no-transpose", wrong=_S_NO_T,
                    en="`{call}` gives {got}, and it should give {want}: `ahead @ rotation(theta)` turns the sensors the other way, by minus theta. With one point per row, which matrix turns every row by theta?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `ahead @ rotation(theta)` draait de sensoren de andere kant op, over min theta. Welke matrix draait elke rij over theta als elk punt een rij is?"),
            Mistake("matrix-first", wrong=_S_MATRIX_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: `rotation(theta) @ ahead` turns the columns of `ahead`, not its rows, and each sensor is a row. Which product turns every row?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `rotation(theta) @ ahead` draait de kolommen van `ahead`, niet de rijen, en elke sensor is een rij. Welk product draait elke rij?"),
            Mistake("no-move", wrong=_S_NO_MOVE,
                    en="`{call}` gives {got}, and it should give {want}: your sensors are turned, but they stay around the origin of the room, and not around the robot. What do you add to every row to move it to (x, y)?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je sensoren zijn gedraaid, maar blijven rond de oorsprong van de kamer, en niet rond de robot. Wat tel je bij elke rij op om de rij naar (x, y) te verschuiven?"),
            Mistake("swapped", wrong=_S_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: `x` and `y` are swapped in the move. Which one belongs first, with the x of each sensor?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `x` en `y` zijn verwisseld in de verschuiving. Welke van de twee hoort eerst, bij de x van elke sensor?"),
            Mistake("move-first", wrong=_S_MOVE_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: you move the sensors first and turn them after, so the move gets turned too. Which comes first: turning or moving?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verschuift de sensoren eerst en draait daarna, en de verschuiving draait dan mee. Wat komt eerst: draaien of verschuiven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: the two rows of `ahead` turned by `theta`, with `rotation(theta)`, and then moved by (`x`, `y`).",
                      "nl": "Vervang de `...`: de twee rijen van `ahead` gedraaid over `theta`, met `rotation(theta)`, en dan verschoven met (`x`, `y`)."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(x, y, theta)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x, y, theta)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you turn every row of `ahead` by `theta` and then add (`x`, `y`)?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Draai je elke rij van `ahead` over `theta`, en tel je daarna (`x`, `y`) op?"},
            "almost": {"en": "Right for the robot facing up. But `{call}` gives {got}, and it should give {want}. Does your function use the `x`, `y` and `theta` it gets?",
                       "nl": "Goed voor de robot met de voorkant naar boven. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `x`, `y` en `theta` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give the two sensors. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet de twee sensoren zijn. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right: facing up, the left sensor is at (0.975, 0.58) and the right one at (1.025, 0.58): to the left is toward smaller x. Your function puts the sensors of a robot anywhere in the room.",
                        "nl": "Goed: met de voorkant naar boven zit de linker sensor op x = 0,975 en de rechter 5 cm verder naar rechts, allebei op y = 0,58: links is naar kleinere x. Je functie zet de sensoren van een robot overal in de kamer neer."},
        },
    ),
    "steer": FunctionBox(
        name="steer",
        picture=steer_picture,
        function="steer",
        names={},
        start=_T_START,
        solution=_T,
        show=_show,
        visible=T_CASES[:1],
        hidden=T_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_T_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: your rule turns toward the lighter side, away from the line. It is darker on the left here: which way should the robot turn, and is that positive or negative?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regel draait naar de lichte kant, van de lijn weg. Links is het hier donkerder: welke kant moet de robot op draaien, en is dat positief of negatief?"),
            Mistake("no-k", wrong=_T_NO_K,
                    en="`{call}` gives {got}, and it should give {want}: your rule gives the difference, but leaves out `k`. What does `k` say, and where does it go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regel geeft het verschil, maar laat `k` weg. Wat zegt `k`, en waar hoort `k`?"),
            Mistake("sum", wrong=_T_SUM,
                    en="`{call}` gives {got}, and it should give {want}: you add the two readings, so the robot turns left wherever the floor is dark. When both sensors read the same, should the robot turn?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt de twee metingen op, en de robot draait dan naar links overal waar de vloer donker is. Moet de robot draaien als beide sensoren hetzelfde meten?"),
            Mistake("full", wrong=_T_FULL,
                    en="`{call}` gives {got}, and it should give {want}: your rule always turns at the full `k`, even when the readings differ only a little. How can the turn grow with the difference?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je regel draait altijd met de volle `k`, ook als de metingen weinig verschillen. Hoe groeit de draai mee met het verschil?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how fast to turn: `k` times the difference between `left` and `right`.",
                      "nl": "Vervang de `...` door hoe snel de robot moet draaien: `k` keer het verschil tussen `left` en `right`."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(left, right, k)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(left, right, k)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your turn `k` times how much darker it is on the left than on the right?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je draai `k` keer hoeveel donkerder het links is dan rechts?"},
            "almost": {"en": "Right for 0.8 and 0.2. But `{call}` gives {got}, and it should give {want}. Does your rule use the `left`, `right` and `k` it gets?",
                       "nl": "Goed voor 0,8 en 0,2. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je regel de `left`, `right` en `k` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a number. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een getal zijn. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right: darker on the left gives a positive turn, to the left, toward the line, and equal readings give 0: straight on. The further the line is to one side, the faster the robot turns.",
                        "nl": "Goed: links donkerder geeft een positieve draai, naar links, naar de lijn toe, en gelijke metingen geven 0: rechtdoor. Hoe verder de lijn opzij ligt, hoe sneller de robot draait."},
        },
    ),
    "move": FunctionBox(
        name="move",
        picture=move_picture,
        function="move",
        names={"V": V, "DT": DT},
        start=_M_START,
        solution=_M,
        show=_show,
        visible=M_CASES[:1],
        hidden=M_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("swapped", wrong=_M_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: the sine and the cosine are swapped. Facing angle theta, the point 1 m ahead is (cos θ, sin θ) away: which of the two goes with x?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de sinus en de cosinus zijn verwisseld. Met de voorkant op hoek theta ligt het punt 1 m vooruit (cos θ, sin θ) verder: welke van de twee hoort bij x?"),
            Mistake("no-dt", wrong=_M_NO_DT,
                    en="`{call}` gives {got}, and it should give {want}: your robot drives and turns for a whole second in one step. One step lasts `DT` seconds: how far does the robot get in that time?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot rijdt en draait in één stap een hele seconde. Eén stap duurt `DT` seconden: hoe ver komt de robot in zo'n stap?"),
            Mistake("no-turn", wrong=_M_NO_TURN,
                    en="`{call}` gives {got}, and it should give {want}: your robot drives, but never turns, so the rule has nothing to say. How much does the angle change in one step at `turn` radians per second?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je robot rijdt, maar draait nooit, en de regel heeft dan niets te zeggen. Hoeveel verandert de hoek in één stap bij `turn` radialen per seconde?"),
            Mistake("turn-first", wrong=_M_TURN_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: you turn first and then drive in the new direction. In this lesson the robot drives with the angle it has now, and turns after: which `theta` goes into `np.cos` and `np.sin`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je draait eerst en rijdt dan in de nieuwe richting. In deze les rijdt de robot met de hoek van nu, en draait daarna: welke `theta` hoort in `np.cos` en `np.sin`?"),
            Mistake("degrees", wrong=_M_DEGREES,
                    en="`{call}` gives {got}, and it should give {want}: you read `theta` as degrees, and it is in radians already, as `np.cos` and `np.sin` want. Does `theta` need changing?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je leest `theta` als graden, en `theta` staat al in radialen, zoals `np.cos` en `np.sin` willen. Moet `theta` nog veranderen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the three `...`: `new_x` and `new_y` go `V * DT` meters straight ahead, along (cos θ, sin θ), and `new_theta` turns by `turn * DT`.",
                      "nl": "Vervang de drie keer `...`: `new_x` en `new_y` gaan `V * DT` meter rechtdoor, langs (cos θ, sin θ), en `new_theta` draait met `turn * DT`."},
            "arguments": {"en": "The check calls `{call}`, with four values, and the `def` line of your function has another number of names between its parentheses. Can you keep `(x, y, theta, turn)`?",
                          "nl": "De check roept `{call}` aan, met vier waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x, y, theta, turn)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does the robot go `V * DT` straight ahead with the angle it has now, and does the angle change by `turn * DT`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat de robot `V * DT` rechtdoor met de hoek van nu, en verandert de hoek met `turn * DT`?"},
            "almost": {"en": "Right for the start of the track. But `{call}` gives {got}, and it should give {want}. Does your step use the `x`, `y`, `theta` and `turn` it gets?",
                       "nl": "Goed voor de start van de baan. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je stap de `x`, `y`, `theta` en `turn` uit de aanroep?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give three numbers. Does it still end with `return new_x, new_y, new_theta`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet drie getallen zijn. Eindigt je functie nog met `return new_x, new_y, new_theta`?"},
            "correct": {"en": "Right: facing left, the robot goes 1.5 cm to the left, from x = 0 to −0.015, and turns 0.1 radians to the left. Twenty such steps make one second of driving.",
                        "nl": "Goed: met de voorkant naar links gaat de robot 1,5 cm naar links, van x = 0 naar −0,015, en draait 0,1 radiaal naar links. Twintig zulke stappen maken één seconde rijden."},
        },
    ),
}

CASES = [
    ("sensors", _S_START, "empty", None),
    ("sensors", _S, "correct", None),
    ("sensors", _S_NO_T, "wrong", "no-transpose"),
    ("sensors", _S_MATRIX_FIRST, "wrong", "matrix-first"),
    ("sensors", _S_NO_MOVE, "wrong", "no-move"),
    ("sensors", _S_SWAPPED, "wrong", "swapped"),
    ("sensors", _S_MOVE_FIRST, "wrong", "move-first"),
    ("sensors", _S_START.replace("return ...", "points = ...\n    return points"), "wrong", "dots-left"),
    ("sensors", _S_START.replace("return ...", "return turn_and_move(ahead, theta, np.array([x, y]))"), "correct", None),
    ("sensors", "import numpy as np\n\n\ndef sensors(x, y, theta):\n"
                "    c, s = np.cos(theta), np.sin(theta)\n"
                "    return np.array([[x + 0.08 * c - 0.025 * s, y + 0.08 * s + 0.025 * c],\n"
                "                     [x + 0.08 * c + 0.025 * s, y + 0.08 * s - 0.025 * c]])\n", "correct", None),
    ("sensors", "def sensors(x, y, theta):\n    return [[0.975, 0.58], [1.025, 0.58]]\n", "almost", None),
    ("steer", _T_START, "empty", None),
    ("steer", _T, "correct", None),
    ("steer", _T_SWAPPED, "wrong", "swapped"),
    ("steer", _T_NO_K, "wrong", "no-k"),
    ("steer", _T_SUM, "wrong", "sum"),
    ("steer", _T_FULL, "wrong", "full"),
    ("steer", "def steer(left, right, k):\n    turn = left - right\n    return k * turn\n", "correct", None),
    ("steer", "def steer(left, right, k):\n    return 2.4\n", "almost", None),
    ("steer", _T_START.replace("return ...", "return k * ..."), "wrong", "dots-left"),
    ("move", _M_START, "empty", None),
    ("move", _M, "correct", None),
    ("move", _M_SWAPPED, "wrong", "swapped"),
    ("move", _M_NO_DT, "wrong", "no-dt"),
    ("move", _M_NO_TURN, "wrong", "no-turn"),
    ("move", _M_TURN_FIRST, "wrong", "turn-first"),
    ("move", _M_DEGREES, "wrong", "degrees"),
    ("move", _m(nt="..."), "wrong", "dots-left"),
    ("move", "import math\n\n\ndef move(x, y, theta, turn):\n    step = V * DT\n"
             "    return x + step * math.cos(theta), y + step * math.sin(theta), theta + turn * DT\n", "correct", None),
    ("move", "def move(x, y, theta, turn):\n    return -0.015, 0.5, 3.2415926535897933\n", "almost", None),
]
