# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-tools-and-platforms: the software and the cheap robots to practice on. Four platforms with
their prices (an SO-101 pair of arms, a Duckiebot, a TurtleBot 4 Lite and a TurtleBot 4), each with what you can
practice on it; the learner picks the cheapest one for a goal within a budget (pick). A leader arm, moved by hand,
steers a follower arm: every frame, the follower turns to the angle of the leader, at most `step` degrees
(follow). A recording keeps, for every frame, its time, the angle of the follower (what the robot observes) and the
angle of the leader (what the person asked for) (record). The figures of the idea, the slider over the limit per frame,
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
    """A list that the check's messages write by its name, such as LEADER or PLATFORMS. The learner's code gets a
    plain copy."""

    def __init__(self, items, name: str):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        import copy
        return [copy.deepcopy(v, memo) for v in self]


# --- the platforms -----------------------------------------------------------------------------------------------------

# price in dollars, rounded, with the year of that price; "can" is what you can practice on it
PLATFORM_FACTS = [
    {"name": "SO-101", "price": 255, "year": 2025, "can": ["arm"]},
    {"name": "Duckiebot", "price": 429, "year": 2026, "can": ["camera"]},
    {"name": "TurtleBot 4 Lite", "price": 1195, "year": 2022, "can": ["camera", "lidar"]},
    {"name": "TurtleBot 4", "price": 1850, "year": 2022, "can": ["camera", "lidar"]},
]
PLATFORMS = Named([{"name": p["name"], "price": p["price"], "can": list(p["can"])} for p in PLATFORM_FACTS],
                  "PLATFORMS")
BACKWARDS = Named(list(reversed([dict(p, can=list(p["can"])) for p in PLATFORMS])), "PLATFORMS[::-1]")
ALOHA_PRICE = 20000   # ALOHA, two pairs of arms for research (2023): under 20,000 dollars
GOALS = ("arm", "camera", "lidar")


def pick(platforms, goal, budget):
    """The name of the cheapest platform that can do goal and costs at most budget; None when there is none."""
    choice, lowest = None, budget
    for p in platforms:
        if goal in p["can"]:
            if p["price"] <= lowest:
                choice, lowest = p["name"], p["price"]
    return choice


# --- the leader and the follower ---------------------------------------------------------------------------------------

FPS = 30          # frames per second of the recording
SECONDS = 2       # the recording lasts 2 s: 61 frames, from 0 s to 2 s
STEP = 6          # the limit per frame of the figure and the check, in degrees
TIMES = [i / FPS for i in range(SECONDS * FPS + 1)]


def _ramp(t: float, t0: float, t1: float, a: float, b: float) -> float:
    """From a at t0 to b at t1, smoothly, as a hand moves: slow, fast, slow."""
    if t <= t0:
        return a
    if t >= t1:
        return b
    u = (t - t0) / (t1 - t0)
    return a + (b - a) * (1 - math.cos(math.pi * u)) / 2


def _leader_at(t: float) -> float:
    """The hand turns the first joint of the leader from 0° to 60° between 0.2 s and 0.5 s, holds it, and turns it back
    to 20° between 1.1 s and 1.4 s."""
    return _ramp(t, 1.1, 1.4, 60, 20) if t > 1.1 else _ramp(t, 0.2, 0.5, 0, 60)


LEADER = Named([round(_leader_at(t), 1) + 0.0 for t in TIMES], "LEADER")


def follow(leader, step):
    """The angle of the follower in each frame: it starts where the leader starts, and every frame it turns to the
    leader, at most step degrees."""
    follower = leader[0]
    path = []
    for goal in leader:
        gap = goal - follower
        gap = max(-step, min(step, gap))
        follower = follower + gap
        path.append(follower)
    return path


FOLLOWER = Named([round(v, 6) + 0.0 for v in follow(LEADER, STEP)], "FOLLOWER")


def record(leader, follower, fps):
    """One dict per frame: its number, its time in seconds, the angle of the follower and the angle of the leader."""
    return [{"frame_index": i, "timestamp": i / fps, "observation.state": follower[i], "action": leader[i]}
            for i in range(len(leader))]


def lag(leader, follower) -> tuple:
    """(how far the follower falls behind at most, in degrees; the time of that frame, in seconds)."""
    gaps = [abs(a - b) for a, b in zip(leader, follower)]
    k = max(range(len(gaps)), key=lambda i: gaps[i])
    return gaps[k], k / FPS


def caught_up(leader, follower, after: float = 0.5):
    """The first time from `after` on at which the follower is with the leader again, or None."""
    for i, t in enumerate(TIMES):
        if t >= after - 1e-9 and i < len(follower) and abs(leader[i] - follower[i]) < 0.05:
            return t
    return None


def ticks_to_degrees(ticks: int) -> float:
    """A motor of the SO-101 reports where it is as a number from 0 to 4095 for one turn; 2048 is the middle."""
    return (ticks - 2048) * 360 / 4096


READINGS = {"shoulder_pan": 2048, "shoulder_lift": 1365, "elbow_flex": 2731, "wrist_flex": 2048,
            "wrist_roll": 3072, "gripper": 2300}


def example_lines() -> list:
    """What the worked example prints, line by line."""
    return [f"{name} {t} {round(ticks_to_degrees(t), 1)}" for name, t in READINGS.items()]


def facts() -> dict:
    """The numbers the text of the lesson uses."""
    big, at = lag(LEADER, FOLLOWER)
    return {"lag": big, "lag_at": at, "back": caught_up(LEADER, FOLLOWER), "frames": len(LEADER),
            "lidar_1500": pick(PLATFORMS, "lidar", 1500), "camera_1500": pick(PLATFORMS, "camera", 1500),
            "smallest_within_5": min(s for s in range(1, 21) if lag(LEADER, follow(LEADER, s))[0] <= 5)}


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_MONO = "font-family:var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 0.57, 16, 2; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def money(x: float, lang: str) -> str:
    """A price in dollars for the text: 1,195 dollars, and 1.195 dollar in Dutch."""
    s = f"{round(x):,}"
    return (s.replace(",", ".") + " dollar") if lang == "nl" else (s + " dollars")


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


def _box(cx, cy, w_, h_, round_: float = 4, fill: str = "page", stroke: str = "ink", width: float = 1.3) -> str:
    return (f'<rect x="{cx - w_ / 2:.1f}" y="{cy - h_ / 2:.1f}" width="{w_:.1f}" height="{h_:.1f}" rx="{round_}" '
            f'style="fill:var(--ea-{fill});stroke:var(--ea-{stroke});stroke-width:{width}"/>')


def _dot(x, y, role: str = "ink", r: float = 3.2, hollow: bool = False) -> str:
    style = (f"fill:var(--ea-page);stroke:var(--ea-{role});stroke-width:1.6" if hollow
             else f"fill:var(--ea-{role})")
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="{style}"/>'


# --- the figures of the idea -------------------------------------------------------------------------------------------

IDEA_TEXT = {
    "en": {
        "platforms": "What a platform costs",
        "alt_platforms": "Bars on a log scale of dollars: an SO-101 pair of arms 255 dollars (2025), a Duckiebot 429 dollars without its computer (2026), a TurtleBot 4 Lite 1,195 dollars and a TurtleBot 4 1,850 dollars (2022), and, dashed, ALOHA, two pairs of arms for research, under 20,000 dollars (2023).",
        "key_platforms": "Price in dollars, on a log scale: each step to the right is ten times as much. Prices at launch or in the shop, in the year beside each name; the Duckiebot without its computer. Dashed: ALOHA, for comparison.",
        "rows": {"SO-101": "SO-101, leader and follower", "Duckiebot": "Duckiebot", "TurtleBot 4 Lite": "TurtleBot 4 Lite",
                 "TurtleBot 4": "TurtleBot 4", "ALOHA": "ALOHA, two pairs of arms"},
        "under": "under ",
        "pair": "Leader and follower",
        "alt_pair": "Two arms side by side. The left one, the leader, is turned by hand, shown by a curved arrow. An arrow carries its six angles, 30 times a second, to the right one, the follower, which turns to the same pose; the pose it heads for is dashed.",
        "key_pair": "Solid: where each arm is now. Dashed: the pose the follower heads for, that of the leader.",
        "leader": "leader",
        "follower": "follower",
        "hand": "turned by hand",
        "angles": "six angles,",
        "often": "30 times a second",
        "goal": "goal",
    },
    "nl": {
        "platforms": "Wat een platform kost",
        "alt_platforms": "Staven op een logaritmische schaal in dollars: een paar SO-101-armen 255 dollar (2025), een Duckiebot 429 dollar zonder computer (2026), een TurtleBot 4 Lite 1.195 dollar en een TurtleBot 4 1.850 dollar (2022), en gestreept ALOHA, twee paar armen voor onderzoek, onder 20.000 dollar (2023).",
        "key_platforms": "Prijs in dollars, op een logaritmische schaal: elke stap naar rechts is tien keer zo veel. Prijzen bij de introductie of in de winkel, in het jaar naast elke naam; de Duckiebot zonder computer. Gestreept: ALOHA, ter vergelijking.",
        "rows": {"SO-101": "SO-101, leader en follower", "Duckiebot": "Duckiebot", "TurtleBot 4 Lite": "TurtleBot 4 Lite",
                 "TurtleBot 4": "TurtleBot 4", "ALOHA": "ALOHA, twee paar armen"},
        "under": "onder ",
        "pair": "Leader en follower",
        "alt_pair": "Twee armen naast elkaar. De linker arm (de leader) wordt met de hand gedraaid: zie de gebogen pijl. Een pijl brengt de zes hoeken, 30 keer per seconde, naar de rechter arm, de follower, en de follower draait naar dezelfde stand; deze stand is gestreept.",
        "key_pair": "Doorgetrokken: waar elke arm nu staat. Gestreept: de stand waar de follower heen draait, de stand van de leader.",
        "leader": "leader",
        "follower": "follower",
        "hand": "met de hand gedraaid",
        "angles": "zes hoeken,",
        "often": "30 keer per seconde",
        "goal": "doel",
    },
}

PLAT_W, PLAT_H = 330, 252
_PX0, _PX1 = 14.0, 300.0            # where 100 and 30,000 dollars sit
_PLO, _PHI = 100.0, 30000.0


def _px(price: float) -> float:
    return _PX0 + (_PX1 - _PX0) * math.log10(price / _PLO) / math.log10(_PHI / _PLO)


def _price_label(price: float, lang: str) -> str:
    s = f"{round(price):,}"
    return s.replace(",", ".") if lang == "nl" else s


def platforms_html(lang: str) -> str:
    """The four platforms as bars on a log scale of dollars, with ALOHA dashed for comparison."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    rows = [(p["name"], p["price"], p["year"], False) for p in PLATFORM_FACTS] + [("ALOHA", ALOHA_PRICE, 2023, True)]
    body = ""
    top, gap = 14, 40
    axis_y = top + gap * len(rows) + 4
    for v in (100, 1000, 10000):
        x = _px(v)
        body += _line(x, top - 6, x, axis_y, "line", 1.0)
        body += _text(x, axis_y + 15, _price_label(v, lang), 11, "ink-3", "middle")
    body += _line(_PX0, axis_y, _PX1, axis_y, "axis", 1.0)
    for i, (name, price, year, dashed) in enumerate(rows):
        y = top + gap * i
        body += _text(_PX0 + 2, y + 6, f"{w['rows'][name]} · {year}", 11, "ink-2")
        x1 = _px(price)
        if dashed:
            body += (f'<rect x="{_PX0:.1f}" y="{y + 12:.1f}" width="{x1 - _PX0:.1f}" height="11" rx="2" '
                     f'style="fill:none;stroke:var(--ea-ink-3);stroke-width:1.3;stroke-dasharray:5 4"/>')
            label = w["under"] + _price_label(price, lang)
        else:
            body += (f'<rect x="{_PX0:.1f}" y="{y + 12:.1f}" width="{x1 - _PX0:.1f}" height="11" rx="2" '
                     f'style="fill:var(--ea-ink-2)"/>')
            label = _price_label(price, lang)
        if x1 + 6 + 7 * len(label) <= PLAT_W:
            body += _text(x1 + 6, y + 21, label, 11, "ink", "start")
        else:   # no room to the right: inside the dashed outline, at its end, on a rim of the page's color
            body += _text(x1 - 6, y + 21, label, 11, "ink", "end", halo=True)
    out = _svg(PLAT_W, PLAT_H, w["alt_platforms"], body) + _note(w["key_platforms"])
    return f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">{html.escape(w["platforms"])}</div>' + out


PAIR_W, PAIR_H = 330, 158
_UPPER, _FORE = 58, 50                 # the lengths of the two links of the drawn arms, in px
_LEADER_POSE = (68, -40)               # shoulder and elbow of the leader, in degrees from the horizontal and the upper arm
_FOLLOWER_POSE = (68, -62)             # the follower is a little behind


def _arm(bx: float, by: float, pose: tuple, role: str = "ink", dashed: bool = False, width: float = 5) -> tuple:
    """A drawn arm on a base at (bx, by): (svg, the tip)."""
    a1 = math.radians(pose[0])
    a2 = a1 + math.radians(pose[1])
    ex, ey = bx + _UPPER * math.cos(a1), by - _UPPER * math.sin(a1)
    tx, ty = ex + _FORE * math.cos(a2), ey - _FORE * math.sin(a2)
    out = _line(bx, by, ex, ey, role, width if not dashed else 1.6, dashed)
    out += _line(ex, ey, tx, ty, role, width if not dashed else 1.6, dashed)
    if not dashed:
        out += _dot(bx, by, role, 4.5, hollow=True) + _dot(ex, ey, role, 4.5, hollow=True)
        # a gripper: two short fingers at the tip
        for turn in (-0.45, 0.45):
            out += _line(tx, ty, tx + 9 * math.cos(a2 + turn), ty - 9 * math.sin(a2 + turn), role, 2.4)
    return out, (tx, ty)


def pair_html(lang: str) -> str:
    """The leader, turned by hand, and the follower, which turns to the pose of the leader."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    base_y = 122
    lx, fx = 50, 232
    body = _box(lx, base_y + 7, 46, 12, 2, "page", "ink-2", 1.2) + _box(fx, base_y + 7, 46, 12, 2, "page", "ink-2", 1.2)
    ghost, (gx, gy) = _arm(fx, base_y, _LEADER_POSE, "ink-3", dashed=True)
    lead, _ = _arm(lx, base_y, _LEADER_POSE)
    foll, _ = _arm(fx, base_y, _FOLLOWER_POSE)
    body += ghost + lead + foll
    # the hand turns the forearm of the leader: a curved arrow about its elbow, above the forearm
    a1 = math.radians(_LEADER_POSE[0])
    ex, ey = lx + _UPPER * math.cos(a1), base_y - _UPPER * math.sin(a1)
    r = 38
    t0, t1 = math.radians(36), math.radians(74)
    p0 = (ex + r * math.cos(t0), ey - r * math.sin(t0))
    p1 = (ex + r * math.cos(t1), ey - r * math.sin(t1))
    body += (f'<path d="M {p0[0]:.1f} {p0[1]:.1f} A {r} {r} 0 0 0 {p1[0]:.1f} {p1[1]:.1f}" '
             f'style="fill:none;stroke:var(--ea-ink-2);stroke-width:1.4"/>')
    tx, ty = -math.sin(t1), -math.cos(t1)   # the way the arc goes on at its end, on the screen
    body += _arrow(p1[0] - tx * 2, p1[1] - ty * 2, p1[0] + tx * 5, p1[1] + ty * 5, "ink-2", 1.4, head=7)
    body += _text(p1[0] - 4, p1[1] - 12, w["hand"], 11, "ink-2", "start")
    # the angles go from the leader to the follower
    body += _arrow(128, base_y - 16, 196, base_y - 16, "ink-2", 1.6, head=7)
    body += (_text(162, base_y - 38, w["angles"], 11, "ink-2", "middle")
             + _text(162, base_y - 25, w["often"], 11, "ink-2", "middle"))
    body += _text(lx, base_y + 28, w["leader"], 12, "ink", "middle", "bold")
    body += _text(fx, base_y + 28, w["follower"], 12, "ink", "middle", "bold")
    body += _text(gx - 6, gy - 8, w["goal"], 11, "ink-3", "end")
    out = _svg(PAIR_W, PAIR_H, w["alt_pair"], body) + _note(w["key_pair"])
    return f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">{html.escape(w["pair"])}</div>' + out


# --- the slider: the limit per frame -----------------------------------------------------------------------------------

STEPS = tuple(range(2, 13))   # the stops of the slider, in degrees per frame

EXPLORE_TEXT = {
    "en": {"title": "Leader and follower, at {s}° per frame", "x": "time (s)", "y": "angle (°)",
           "alt": "The angle of the first joint over 2 seconds: the leader dashed, the follower solid, with a limit of {s}° per frame.",
           "key": "Dashed: the leader, turned by hand. Solid: the follower.",
           "lag": "**{s}° per frame**, {v}° per second: the follower falls up to {lag}° behind the leader, at {at} s, and is with it again at {back} s.",
           "never": "**{s}° per frame**, {v}° per second: the follower falls up to {lag}° behind the leader, at {at} s, and does not catch up before the hand turns the leader back at 1.1 s.",
           "keeps": "**{s}° per frame**, {v}° per second: the follower keeps up with the leader, never more than {lag}° behind.",
           "every": "**{s}° per frame**, {v}° per second: the follower keeps up with the leader in every frame."},
    "nl": {"title": "Leader en follower, op {s}° per frame", "x": "tijd (s)", "y": "hoek (°)",
           "alt": "De hoek van het eerste gewricht in 2 seconden: de leader gestreept, de follower doorgetrokken, met een grens van {s}° per frame.",
           "key": "Gestreept: de leader, met de hand gedraaid. Doorgetrokken: de follower.",
           "lag": "**{s}° per frame**, {v}° per seconde: de follower loopt tot {lag}° achter op de leader, op {at} s, en is op {back} s weer bij de leader.",
           "never": "**{s}° per frame**, {v}° per seconde: de follower loopt tot {lag}° achter op de leader, op {at} s, en haalt de leader niet in: op 1,1 s draait de hand de leader al terug.",
           "keeps": "**{s}° per frame**, {v}° per seconde: de follower houdt de leader bij, nooit meer dan {lag}° erachter.",
           "every": "**{s}° per frame**, {v}° per seconde: de follower houdt de leader in elk frame bij."},
}


def _stop(s) -> int:
    try:
        s = int(round(float(s)))
    except (TypeError, ValueError, OverflowError):
        s = STEP
    return min(STEPS, key=lambda v: abs(v - s))


def _angle_panel(title: str, w: dict) -> chart.Panel:
    return chart.Panel((0, SECONDS), (-5, 70), title=title, xlabel=w["x"], ylabel=w["y"],
                       xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 20, 40, 60])


def step_said(s, lang: str) -> str:
    s = _stop(s)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    path = follow(LEADER, s)
    big, at = lag(LEADER, path)
    back = caught_up(LEADER, path)
    args = {"s": s, "v": s * FPS, "lag": num(big, lang, 1), "at": num(at, lang, 2)}
    if big < 0.05:
        return w["every"].format(**args)
    if big < 0.5:
        return w["keeps"].format(**args)
    if back is None or back > 1.1:
        return w["never"].format(**args)
    return w["lag"].format(back=num(back, lang, 2), **args)


def step_frame(s, lang: str) -> tuple:
    """The leader dashed and the follower solid, with the limit s per frame: (the figure, what it says)."""
    s = _stop(s)
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    p = _angle_panel(w["title"].format(s=s), w)
    p.line(TIMES, list(LEADER), "ink-3", 2.0, dashed=True)
    p.line(TIMES, follow(LEADER, s), "ink", 2.2)
    body = _plot([p], w["alt"].format(s=s), lang) + _note(w["key"])
    return body, step_said(s, lang)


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


def same_name(got, want) -> bool:
    """The same name, or both None."""
    if want is None:
        return got is None
    return isinstance(got, str) and got == want


def as_path(v):
    """v as a list of finite floats, or None: a list or a tuple of numbers."""
    if not isinstance(v, (list, tuple)) or len(v) > 10000:
        return None
    out = [_number(x) for x in v]
    return None if any(x is None for x in out) else out


def same_path(got, want) -> bool:
    """The same angles, frame by frame, within a millionth of a degree."""
    g, w = as_path(got), as_path(want)
    return (g is not None and w is not None and len(g) == len(w)
            and all(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-6) for a, b in zip(g, w)))


KEYS = ("frame_index", "timestamp", "observation.state", "action")


def as_frames(v):
    """v as a list of frames, each a tuple of the four numbers, or None: every frame a dict with the four keys."""
    if not isinstance(v, (list, tuple)) or len(v) > 10000:
        return None
    out = []
    for f in v:
        if not isinstance(f, dict) or any(k not in f for k in KEYS):
            return None
        row = tuple(_number(f[k]) for k in KEYS)
        if any(x is None for x in row):
            return None
        out.append(row)
    return out


def same_frames(got, want) -> bool:
    """The same frames: the same number, a time within a thousandth of a second, the same two angles."""
    g, w = as_frames(got), as_frames(want)
    return (g is not None and w is not None and len(g) == len(w)
            and all(a[0] == b[0] and math.isclose(a[1], b[1], abs_tol=1e-3)
                    and math.isclose(a[2], b[2], abs_tol=1e-6) and math.isclose(a[3], b[3], abs_tol=1e-6)
                    for a, b in zip(g, w)))


# --- the pictures under the checks -------------------------------------------------------------------------------------

SITUATIONS = (("lidar", 1500), ("camera", 1500), ("arm", 255), ("lidar", 1000))   # what the picture of pick asks

PICTURE_TEXT = {
    "en": {
        "pick": {
            "title": "Your choices",
            "head": "For four goals and budgets: a dot for every platform that can do the goal, at its price; the dashed tick is the budget.",
            "row": "{goal}, at most {money}",
            "yours": "yours: {name}",
            "right": "right: {name}",
            "none_name": "none",
            "none": "Your function gives no name or `None` yet: the four choices show here when it does.",
            "same": "All four choices are right: the cheapest platform that can do the goal, within the budget.",
            "other": "{n} of the four choices differ from the cheapest platform that can do the goal within the budget.",
        },
        "follow": {
            "title": "Your follower",
            "head": "The leader dashed, the course's follower solid, and yours in blue, with 6° per frame.",
            "x": "time (s)", "y": "angle (°)",
            "none": "Your function gives no list of angles yet: your follower shows here when it does.",
            "same": "Your follower is the course's: up to {lag}° behind the leader, and with it again at {back} s.",
            "length": "Your list has {n} angles, and the leader has {m}: one angle for every frame of the leader.",
            "jump": "Your follower turns up to {big}° in one frame, more than the 6° allowed.",
            "other": "Your follower differs from the course's in {n} of the {m} frames, by up to {big}°.",
        },
        "record": {
            "title": "Your recording",
            "head": "The action of your frames in blue, at their time; the leader solid and the follower dashed.",
            "x": "time (s)", "y": "angle (°)",
            "none": "Your function gives no list of frames with the four keys yet: your recording shows here when it does.",
            "same": "Your recording is right: {n} frames in 2 s, each with the angle of the follower and that of the leader.",
            "length": "Your recording has {n} frames, and the arms have {m}: one frame for every angle.",
            "time": "The time of your last frame is {t} s, and the recording lasts 2 s.",
            "state": "The action of your frames is the angle of the follower: a model would learn to stay where the arm already is.",
            "other": "{n} of the {m} frames differ from the course's.",
            "table": ("frame", "time", "state", "action"),
        },
    },
    "nl": {
        "pick": {
            "title": "Jouw keuzes",
            "head": "Voor vier doelen en budgetten: een stip voor elk platform dat het doel aankan, op de prijs van het platform; het gestreepte streepje is het budget.",
            "row": "{goal}, hoogstens {money}",
            "yours": "jouw keuze: {name}",
            "right": "goed: {name}",
            "none_name": "geen",
            "none": "Je functie geeft nog geen naam of `None`: de vier keuzes verschijnen hier zodra je functie dat doet.",
            "same": "Alle vier de keuzes kloppen: het goedkoopste platform voor het doel, binnen het budget.",
            "other": "{n} van de vier keuzes wijken af van het goedkoopste platform voor het doel binnen het budget.",
        },
        "follow": {
            "title": "Jouw follower",
            "head": "De leader gestreept, de follower van de course doorgetrokken, en jouw follower in blauw, met 6° per frame.",
            "x": "tijd (s)", "y": "hoek (°)",
            "none": "Je functie geeft nog geen lijst met hoeken: je follower verschijnt hier zodra je functie dat doet.",
            "same": "Je follower is gelijk aan de follower van de course: tot {lag}° achter op de leader, en op {back} s weer bij de leader.",
            "length": "Je lijst heeft {n} hoeken, en de leader heeft er {m}: één hoek voor elk frame van de leader.",
            "jump": "Je follower draait tot {big}° in één frame, meer dan de toegestane 6°.",
            "other": "Je follower wijkt in {n} van de {m} frames af van de follower van de course, tot {big}°.",
        },
        "record": {
            "title": "Jouw opname",
            "head": "De action van jouw frames in blauw, op het tijdstip van elk frame; de leader doorgetrokken en de follower gestreept.",
            "x": "tijd (s)", "y": "hoek (°)",
            "none": "Je functie geeft nog geen lijst met frames met de vier ingangen: je opname verschijnt hier zodra je functie dat doet.",
            "same": "Je opname klopt: {n} frames in 2 s, elk met de hoek van de follower en de hoek van de leader.",
            "length": "Je opname heeft {n} frames, en de armen hebben er {m}: één frame voor elke hoek.",
            "time": "De tijd van je laatste frame is {t} s, en de opname duurt 2 s.",
            "state": "De action van je frames is de hoek van de follower: een model zou leren om te blijven waar de arm al staat.",
            "other": "{n} van de {m} frames wijken af van de frames van de course.",
            "table": ("frame", "tijd", "state", "action"),
        },
    },
}

PICK_W = 330


def pick_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["pick"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [fn([dict(p, can=list(p["can"])) for p in PLATFORMS], g, b)
                                                 for g, b in SITUATIONS])
    if got is None or got is _STOPPED or got is _SLOW or any(not (g is None or isinstance(g, str)) for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    price = {p["name"]: p["price"] for p in PLATFORMS}
    body, wrong = "", 0
    for i, ((goal, budget), mine) in enumerate(zip(SITUATIONS, got)):
        y = 6 + 58 * i
        right = pick(PLATFORMS, goal, budget)
        ok = mine == right
        wrong += not ok
        body += _text(4, y + 10, w["row"].format(goal=goal, money=money(budget, lang)), 11, "ink-2")
        sy = y + 24
        body += _line(_PX0, sy, _PX1, sy, "line", 1.0)
        bx = _px(budget)
        body += _line(bx, sy - 9, bx, sy + 9, "ink-3", 1.4, dashed=True)
        for p in PLATFORMS:
            if goal in p["can"]:
                body += _dot(_px(p["price"]), sy, "ink-2", 3.6)
        if right is not None:
            body += _dot(_px(price[right]), sy, "ink", 7.5, hollow=True)
        if isinstance(mine, str) and mine in price:
            body += _dot(_px(price[mine]), sy, "pred" if ok else "loss", 5.5, hollow=True)
        shown = w["none_name"] if mine is None else (mine if len(mine) <= 22 else mine[:21] + "…")
        body += _text(4, y + 48, w["yours"].format(name=shown), 11, "pred" if ok else "loss", "start", "bold")
        body += _text(170, y + 48, w["right"].format(name=w["none_name"] if right is None else right), 11, "ink")
    say = w["same"] if wrong == 0 else w["other"].format(n=wrong)
    out = head + _svg(PICK_W, 6 + 58 * len(SITUATIONS), w["title"], body) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


def _clipped(values, lo: float = -5, hi: float = 70) -> list:
    return [min(max(v, lo - 2), hi + 2) for v in values]


def follow_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["follow"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: fn(list(LEADER), STEP))
    path = None if got is _STOPPED or got is _SLOW else as_path(got)
    if not path:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    want = list(FOLLOWER)
    p = _angle_panel("", w)
    p.line(TIMES, list(LEADER), "ink-3", 2.0, dashed=True)
    p.line(TIMES, want, "ink", 2.2)
    n = min(len(path), len(TIMES))
    p.line(TIMES[:n], _clipped(path[:n]), "pred", 2.2)
    if same_path(path, want):
        big, _ = lag(LEADER, want)
        say = w["same"].format(lag=num(big, lang, 1), back=num(caught_up(LEADER, want), lang, 2))
    elif len(path) != len(want):
        say = w["length"].format(n=len(path), m=len(want))
    else:
        jumps = [abs(b - a) for a, b in zip(path, path[1:])]
        biggest = max(jumps) if jumps else 0.0
        diff = [abs(a - b) for a, b in zip(path, want)]
        say = w["other"].format(n=sum(d > 1e-6 for d in diff), m=len(want), big=num(max(diff), lang, 1))
        if biggest > STEP + 1e-6:
            say = w["jump"].format(big=num(biggest, lang, 1)) + " " + say
    out = head + _plot([p], w["title"], lang) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


def _cell(v, lang: str, digits: int = 3) -> str:
    return num(v, lang, digits) if abs(v) < 1e6 else "…"


def record_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["record"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: fn(list(LEADER), list(FOLLOWER), FPS))
    frames = None if got is _STOPPED or got is _SLOW else as_frames(got)
    if not frames:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    want = as_frames(record(LEADER, FOLLOWER, FPS))
    p = _angle_panel("", w)
    p.line(TIMES, list(FOLLOWER), "ink-3", 2.0, dashed=True)
    p.line(TIMES, list(LEADER), "ink", 2.2)
    shown = [(t, a) for _, t, _, a in frames if -0.05 <= t <= SECONDS + 0.05]
    if shown:
        p.points([t for t, _ in shown], _clipped([a for _, a in shown]), "pred", 2.6)
    rows = [frames[0], frames[1], frames[2], frames[-1]] if len(frames) >= 4 else frames
    names = w["table"]
    table = "".join(f'<th style="padding:0 0.6rem 0 0;text-align:right;font-weight:600">{html.escape(h)}</th>' for h in names)
    table = f"<tr>{table}</tr>"
    for k, r in enumerate(rows):
        if k == 3 and len(frames) > 4:
            table += "<tr>" + '<td style="padding:0 0.6rem 0 0;text-align:right">…</td>' * 4 + "</tr>"
        table += "<tr>" + "".join(f'<td style="padding:0 0.6rem 0 0;text-align:right">{_cell(v, lang)}</td>' for v in r) + "</tr>"
    table = (f'<table style="font-family:var(--ea-font-code);font-size:0.8rem;color:var(--ea-ink-2);'
             f'border-collapse:collapse;margin:0.2rem 0">{table}</table>')
    if same_frames(got, record(LEADER, FOLLOWER, FPS)):
        say = w["same"].format(n=len(frames))
    elif len(frames) != len(want):
        say = w["length"].format(n=len(frames), m=len(want))
    elif not math.isclose(frames[-1][1], SECONDS, abs_tol=1e-3):
        say = w["time"].format(t=_cell(frames[-1][1], lang, 2))
    elif all(math.isclose(f[3], f[2], abs_tol=1e-6) for f in frames):
        say = w["state"]
    else:
        say = w["other"].format(n=sum(not (a[0] == b[0] and math.isclose(a[1], b[1], abs_tol=1e-3)
                                           and math.isclose(a[2], b[2], abs_tol=1e-6)
                                           and math.isclose(a[3], b[3], abs_tol=1e-6))
                                      for a, b in zip(frames, want)), m=len(want))
    out = head + _plot([p], w["title"], lang) + table + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["pick", "follow", "record", "tool"]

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
    """A value the way code writes it: strings with double quotes, numbers rounded to four decimals."""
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
        return "[" + ", ".join(_code(x, depth + 1) for x in v[:8]) + (", …" if len(v) > 8 else "") + "]"
    if isinstance(v, dict):
        items = list(v.items())
        inner = ", ".join(f"{_code(k, depth + 1)}: {_code(x, depth + 1)}" for k, x in items[:8])
        return "{" + inner + (", …" if len(items) > 8 else "") + "}"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `"Duckiebot"`, `[0, 0, 1.8, …]`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


def _attribute_error(e) -> bool:
    return isinstance(e, AttributeError) and "'dict' object has no attribute" in str(e)


def _key_error(e) -> bool:
    return isinstance(e, KeyError)


# exercise 1: pick, the four platforms first, then other goals, budgets and the list the other way round
PICK_CASES = [(PLATFORMS, "lidar", 1500), (PLATFORMS, "camera", 1500), (PLATFORMS, "lidar", 1000),
              (PLATFORMS, "arm", 255), (PLATFORMS, "lidar", 5000), (PLATFORMS, "arm", 200),
              (BACKWARDS, "lidar", 5000), (BACKWARDS, "camera", 1000)]
_K_START = ("def pick(platforms, goal, budget):\n"
            "    # platforms: a list of dicts with \"name\", \"price\" in dollars and \"can\": what you can practice on it\n"
            "    choice = None\n"
            "    lowest = budget\n"
            "    for p in platforms:\n"
            "        if ...:\n"
            "            if ...:\n"
            "                choice = p[\"name\"]\n"
            "                lowest = p[\"price\"]\n"
            "    return choice\n")


def _k(can: str = 'goal in p["can"]', cheap: str = 'p["price"] <= lowest') -> str:
    out = _K_START.replace("        if ...:", f"        if {can}:", 1)
    return out.replace("            if ...:", f"            if {cheap}:", 1)


_K = _k()
_K_STRICT = _k(cheap='p["price"] < lowest')
_K_LAST = _k(cheap='p["price"] <= budget')
_K_EQUALS = _k(can='goal == p["can"]')
_K_GREATER = _k(cheap='p["price"] >= lowest')

# exercise 2: follow, the leader of the lesson first
FOLLOW_CASES = [(LEADER, 6), (LEADER, 9), (LEADER, 20), ([90, 90, 0, 0, 0, 0], 30), ([0, 10, 25, 25], 10), ([5.0], 3)]
_W_START = ("def follow(leader, step):\n"
            "    # leader: the angle of one joint of the leader arm in each frame, in degrees\n"
            "    # step: the most the follower may turn in one frame, in degrees\n"
            "    follower = leader[0]\n"
            "    path = []\n"
            "    for goal in leader:\n"
            "        gap = ...\n"
            "        gap = max(-step, min(step, gap))\n"
            "        follower = ...\n"
            "        path.append(follower)\n"
            "    return path\n")


def _w(gap: str = "goal - follower", new: str = "follower + gap") -> str:
    out = _W_START.replace("        gap = ...\n", f"        gap = {gap}\n", 1)
    return out.replace("        follower = ...\n", f"        follower = {new}\n", 1)


_W = _w()
_W_COPY = _w(new="goal")
_W_AWAY = _w(gap="follower - goal")
_W_GAP = _w(new="gap")
_W_FIRST = _w(gap="goal - leader[0]")

# exercise 3: record, the arms of the lesson first
RECORD_CASES = [(LEADER, FOLLOWER, 30), ([0.0, 10.0, 20.0], [0.0, 6.0, 12.0], 10),
                ([0.0, 1.0, 2.0, 3.0], [0.0, 0.5, 1.5, 2.5], 4), ([5.0], [5.0], 30)]
_R_START = ("def record(leader, follower, fps):\n"
            "    # leader, follower: the angle of one joint of each arm in each frame, in degrees\n"
            "    # fps: how many frames there are in one second\n"
            "    frames = []\n"
            "    for i in range(len(leader)):\n"
            "        frame = {\n"
            "            \"frame_index\": i,\n"
            "            \"timestamp\": ...,\n"
            "            \"observation.state\": follower[i],\n"
            "            \"action\": ...,\n"
            "        }\n"
            "        frames.append(frame)\n"
            "    return frames\n")


def _r(time: str = "i / fps", action: str = "leader[i]") -> str:
    out = _R_START.replace('"timestamp": ...,', f'"timestamp": {time},', 1)
    return out.replace('"action": ...,', f'"action": {action},', 1)


_R = _r()
_R_STATE = _r(action="follower[i]")
_R_TIMES = _r(time="i * fps")
_R_INDEX = _r(time="i")
_R_LATE = _r(time="(i + 1) / fps")


def _zero_error(e) -> bool:
    return isinstance(e, ZeroDivisionError)


def _index_error(e) -> bool:
    return isinstance(e, IndexError)


EXERCISES = {
    "pick": FunctionBox(
        name="pick",
        picture=pick_picture,
        function="pick",
        names={},
        start=_K_START,
        solution=_K,
        show=show_value,
        compare=same_name,
        visible=PICK_CASES[:1],
        hidden=PICK_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("attribute", error=_attribute_error,
                    en="With `{call}`, your function stops: a dict has no `.can` or `.price` of its own. A value of a dict comes with square brackets and its key in quotes: `p[\"can\"]`.",
                    nl="Met `{call}` stopt je functie: een dict heeft geen eigen `.can` of `.price`. Een waarde uit een dict krijg je met vierkante haken en de naam tussen aanhalingstekens: `p[\"can\"]`."),
            Mistake("key", error=_key_error,
                    en="With `{call}`, your function stops: a platform has no such key. Each dict has three: `\"name\"`, `\"price\"` and `\"can\"`.",
                    nl="Met `{call}` stopt je functie: een platform heeft geen ingang met deze naam. Elke dict heeft er drie: `\"name\"`, `\"price\"` en `\"can\"`."),
            Mistake("equals", wrong=_K_EQUALS,
                    en="`{call}` gives {got}, and it should give {want}: your first test asks whether the goal equals the whole list `p[\"can\"]`, and a text never equals a list, so no platform fits. Which word asks whether a list holds a value?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je eerste test vraagt of het doel gelijk is aan de hele lijst `p[\"can\"]`. Een tekst is nooit gelijk aan een lijst, en dan past geen enkel platform. Welk woord vraagt of een lijst een waarde bevat?"),
            Mistake("strict", wrong=_K_STRICT,
                    en="`{call}` gives {got}, and it should give {want}: with `<`, a platform that costs exactly the budget does not fit. A budget of 255 dollars buys a platform of 255 dollars: which comparison lets an equal price through?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `<` past een platform van precies het budget niet. Met een budget van 255 dollar koop je een platform van 255 dollar: welke vergelijking laat een gelijke prijs door?"),
            Mistake("last", wrong=_K_LAST,
                    en="`{call}` gives {got}, and it should give {want}: your second test compares the price with the budget, so every platform within the budget wins in turn, and the last one stays. Which name holds the lowest price found so far?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je tweede test vergelijkt de prijs met het budget. Elk platform binnen het budget wint dan om de beurt, en het laatste blijft over. In welke naam staat de laagste prijs tot nu toe?"),
            Mistake("greater", wrong=_K_GREATER,
                    en="`{call}` gives {got}, and it should give {want}: with `>=`, a platform wins when it costs at least as much as the best so far, so your choice gets dearer. Which way should the comparison go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met `>=` wint een platform als het minstens zo duur is als het beste tot nu toe, en dan wordt je keuze steeds duurder. Welke kant op hoort de vergelijking te gaan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test whether the platform can do the goal, and the test whether its price is at most the lowest so far.",
                      "nl": "Vervang de twee keer `...`: de test of het platform het doel aankan, en de test of de prijs hoogstens de laagste tot nu toe is."},
            "arguments": {"en": "The check calls `{call}`, with a list of platforms, a goal and a budget, and the `def` line of your function has another number of names between its parentheses. Can you keep `(platforms, goal, budget)`?",
                          "nl": "De check roept `{call}` aan, met een lijst platforms, een doel en een budget, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(platforms, goal, budget)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your first test ask whether `goal` is in `p[\"can\"]`, and your second whether `p[\"price\"]` is at most `lowest`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vraagt je eerste test of `goal` in `p[\"can\"]` staat, en je tweede of `p[\"price\"]` hoogstens `lowest` is?"},
            "almost": {"en": "Right for a lidar and 1,500 dollars. But `{call}` gives {got}, and it should give {want}. Does your function use the goal and the budget it gets, and keep the cheapest platform?",
                       "nl": "Goed voor een lidar en 1.500 dollar. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie het doel en het budget uit de aanroep, en houdt je functie het goedkoopste platform?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give the name of a platform. Does it still end with `return choice`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet de naam van een platform zijn. Eindigt je functie nog met `return choice`?"},
            "correct": {"en": "Right: for a lidar and 1,500 dollars, the TurtleBot 4 Lite, since the TurtleBot 4 costs 1,850. The check also found the Duckiebot for a camera, nothing with a lidar for 1,000 dollars, and the SO-101 for exactly 255.",
                        "nl": "Goed: voor een lidar en 1.500 dollar de TurtleBot 4 Lite, want de TurtleBot 4 kost 1.850. De check vond ook de Duckiebot voor een camera, niets met een lidar voor 1.000 dollar, en de SO-101 voor precies 255."},
        },
    ),
    "follow": FunctionBox(
        name="follow",
        picture=follow_picture,
        function="follow",
        names={},
        start=_W_START,
        solution=_W,
        show=show_value,
        compare=same_path,
        visible=FOLLOW_CASES[:1],
        hidden=FOLLOW_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("copy", wrong=_W_COPY,
                    en="`{call}` gives {got}, and it should give {want}: your follower jumps straight to the leader, so the limit of `step` per frame never counts. The follower turns by `gap`, the part of the way it may go: from where does it start?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je follower springt meteen naar de leader, en dan telt de grens van `step` per frame nooit. De follower draait over `gap`, het deel van de weg dat mag: vanaf welke hoek?"),
            Mistake("away", wrong=_W_AWAY,
                    en="`{call}` gives {got}, and it should give {want}: your follower turns away from the leader, the wrong way. The gap is the way from the follower to the goal: what do you subtract from what?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je follower draait van de leader weg, de verkeerde kant op. Het verschil is de weg van de follower naar het doel: wat trek je van wat af?"),
            Mistake("gap-only", wrong=_W_GAP,
                    en="`{call}` gives {got}, and it should give {want}: your follower becomes the step itself, a small angle near 0, and forgets where it was. Where does the follower end up after it turns by `gap`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je follower wordt de stap zelf, een kleine hoek rond 0, en vergeet waar de follower was. Waar komt de follower uit na een draai over `gap`?"),
            Mistake("first", wrong=_W_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: your gap is measured from the first angle of the leader, not from where the follower is now, so the follower keeps turning past the leader. From which angle does the gap start?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je verschil telt vanaf de eerste hoek van de leader, en niet vanaf de huidige hoek van de follower. De follower draait dan door, voorbij de leader. Vanaf welke hoek telt het verschil?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the gap from the follower to the goal, and where the follower is after it turns by the gap.",
                      "nl": "Vervang de twee keer `...`: het verschil van de follower naar het doel, en waar de follower staat na een draai over dat verschil."},
            "arguments": {"en": "The check calls `{call}`, with the angles of the leader and a limit per frame, and the `def` line of your function has another number of names between its parentheses. Can you keep `(leader, step)`?",
                          "nl": "De check roept `{call}` aan, met de hoeken van de leader en een grens per frame, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(leader, step)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `gap` the goal minus the follower, and does `follower` become the follower plus `gap`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `gap` het doel min de follower, en wordt `follower` de follower plus `gap`?"},
            "almost": {"en": "Right for the leader of the lesson at 6° per frame. But `{call}` gives {got}, and it should give {want}. Does your function use the `leader` and the `step` it gets?",
                       "nl": "Goed voor de leader van de les met 6° per frame. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `leader` en de `step` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of angles. Does it still end with `return path`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst hoeken zijn. Eindigt je functie nog met `return path`?"},
            "correct": {"en": "Right: at 6° per frame, the follower falls up to 16° behind the leader, and is with it again at 0.57 s. At 20° per frame it keeps up, and a drop of 90° takes three frames at 30° each.",
                        "nl": "Goed: met 6° per frame loopt de follower tot 16° achter op de leader, en op 0,57 s is de follower weer bij. Met 20° per frame houdt de follower de leader bij, en een val van 90° duurt drie frames van 30°."},
        },
    ),
    "record": FunctionBox(
        name="record",
        picture=record_picture,
        function="record",
        names={},
        start=_R_START,
        solution=_R,
        show=show_value,
        compare=same_frames,
        visible=RECORD_CASES[:1],
        hidden=RECORD_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("zero", error=_zero_error,
                    en="With `{call}`, your function stops at frame 0: it divides by 0. Frame `i` comes `i` frames after the start, and each frame lasts one `fps`-th of a second: what do you divide by what?",
                    nl="Met `{call}` stopt je functie bij frame 0: je functie deelt door 0. Frame `i` komt `i` frames na het begin, en elk frame duurt 1 / `fps` seconde: wat deel je door wat?"),
            Mistake("next", error=_index_error,
                    en="With `{call}`, your function stops at the last frame: it asks for an angle after the last one. The action of a frame is what the leader asks for in that same frame: which index?",
                    nl="Met `{call}` stopt je functie bij het laatste frame: je functie vraagt een hoek na de laatste. De action van een frame is wat de leader in hetzelfde frame vraagt: welk nummer?"),
            Mistake("state", wrong=_R_STATE,
                    en="`{call}` gives {got}, and it should give {want}: the action of your frames is the angle of the follower, the same as the state. A model would learn from it to stay where the arm already is. Which arm says what the person asked for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de action van je frames is de hoek van de follower, gelijk aan de state. Een model zou daaruit leren om te blijven waar de arm al staat. Welke arm zegt wat de mens vroeg?"),
            Mistake("times", wrong=_R_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: your times grow by `fps` seconds per frame, so 2 s of recording ends at 1,800 s. One frame lasts 1 / `fps` of a second: what do you do with `i` and `fps`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je tijden groeien met `fps` seconden per frame, en dan eindigt een opname van 2 s op 1.800 s. Eén frame duurt 1 / `fps` seconde: wat doe je met `i` en `fps`?"),
            Mistake("index", wrong=_R_INDEX,
                    en="`{call}` gives {got}, and it should give {want}: your time is the number of the frame, not seconds, so 2 s of recording ends at 60. How many seconds does one frame last?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je tijd is het nummer van het frame, en geen seconden. Een opname van 2 s eindigt dan op 60. Hoeveel seconden duurt één frame?"),
            Mistake("late", wrong=_R_LATE,
                    en="`{call}` gives {got}, and it should give {want}: your first frame is at 1 / `fps` of a second, and not at 0. Frame 0 is the start of the recording: what is its time?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je eerste frame staat op 1 / `fps` seconde, en niet op 0. Frame 0 is het begin van de opname: welke tijd hoort bij frame 0?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the time of frame `i` in seconds, and the angle the leader asks for in that frame.",
                      "nl": "Vervang de twee keer `...`: de tijd van frame `i` in seconden, en de hoek waar de leader in dit frame om vraagt."},
            "arguments": {"en": "The check calls `{call}`, with the angles of the leader and the follower and the frames per second, and the `def` line of your function has another number of names between its parentheses. Can you keep `(leader, follower, fps)`?",
                          "nl": "De check roept `{call}` aan, met de hoeken van de leader en de follower en het aantal frames per seconde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(leader, follower, fps)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the time of frame `i` equal to `i / fps`, and the action the angle of the leader in that frame?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de tijd van frame `i` gelijk aan `i / fps`, en de action de hoek van de leader in dit frame?"},
            "almost": {"en": "Right for the arms of the lesson at 30 frames per second. But `{call}` gives {got}, and it should give {want}. Does your function use the `fps` it gets?",
                       "nl": "Goed voor de armen van de les met 30 frames per seconde. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `fps` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of frames. Does it still end with `return frames`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst frames zijn. Eindigt je functie nog met `return frames`?"},
            "correct": {"en": "Right: 61 frames in 2 s, from 0 s to 2 s, each with the angle of the follower as the state and the angle of the leader as the action. From frames like these, a model learns later which action fits which state.",
                        "nl": "Goed: 61 frames in 2 s, van 0 s tot 2 s, elk met de hoek van de follower als state en de hoek van de leader als action. Uit zulke frames leert een model later welke action bij welke state past."},
        },
    ),
}

CASES = [
    ("pick", _K_START, "empty", None),
    ("pick", _K, "correct", None),
    ("pick", _K_EQUALS, "wrong", "equals"),
    ("pick", _K_STRICT, "wrong", "strict"),
    ("pick", _K_LAST, "wrong", "last"),
    ("pick", _K_GREATER, "wrong", "greater"),
    ("pick", _k(can='goal in p.can'), "error", "attribute"),
    ("pick", _k(can='goal in p["goals"]'), "error", "key"),
    ("pick", _k(cheap="..."), "wrong", "dots-left"),
    ("pick", "def pick(platforms, goal, budget):\n"
             "    fits = [p for p in platforms if goal in p[\"can\"] and p[\"price\"] <= budget]\n"
             "    if not fits:\n"
             "        return None\n"
             "    return min(fits, key=lambda p: p[\"price\"])[\"name\"]\n", "correct", None),
    ("pick", "def pick(platforms, goal, budget):\n    return \"TurtleBot 4 Lite\"\n", "almost", None),
    ("follow", _W_START, "empty", None),
    ("follow", _W, "correct", None),
    ("follow", _W_COPY, "wrong", "copy"),
    ("follow", _W_AWAY, "wrong", "away"),
    ("follow", _w(new="follower - gap"), "wrong", "away"),
    ("follow", _W_GAP, "wrong", "gap-only"),
    ("follow", _W_FIRST, "wrong", "first"),
    ("follow", _w(new="..."), "wrong", "dots-left"),
    ("follow", "def follow(leader, step):\n"
               "    path = [leader[0]]\n"
               "    for goal in leader[1:]:\n"
               "        now = path[-1]\n"
               "        if goal > now + step:\n"
               "            goal = now + step\n"
               "        if goal < now - step:\n"
               "            goal = now - step\n"
               "        path.append(goal)\n"
               "    return path\n", "correct", None),
    ("follow", "def follow(leader, step):\n    return " + repr(list(FOLLOWER)) + "\n", "almost", None),
    ("record", _R_START, "empty", None),
    ("record", _R, "correct", None),
    ("record", _R_STATE, "wrong", "state"),
    ("record", _R_TIMES, "wrong", "times"),
    ("record", _R_INDEX, "wrong", "index"),
    ("record", _R_LATE, "wrong", "late"),
    ("record", _r(time="fps / i"), "error", "zero"),
    ("record", _r(action="leader[i + 1]"), "error", "next"),
    ("record", _r(action="..."), "wrong", "dots-left"),
    ("record", "def record(leader, follower, fps):\n"
               "    return [{\"frame_index\": i, \"timestamp\": round(i / fps, 3),\n"
               "             \"observation.state\": s, \"action\": a}\n"
               "            for i, (a, s) in enumerate(zip(leader, follower))]\n", "correct", None),
    ("record", "def record(leader, follower, fps):\n"
               "    return [{\"frame_index\": i, \"timestamp\": i / 30, \"observation.state\": follower[i],\n"
               "             \"action\": leader[i]} for i in range(len(leader))]\n", "almost", None),
]
