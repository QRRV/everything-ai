# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-ros: the software of a robot as small programs, nodes, that send each other messages over
topics, as in ROS 2. The cart of rob-feedback drives as four nodes: sensor publishes where the cart is on /position,
controller publishes a push on /push, motors pushes the cart, and logger writes everything down. The learner writes
what the middleware does with one message (deliver), the node controller (controller), and the lookup of a point
through a tree of coordinate frames, as tf2 does (where). The figures of the idea, the slider over the time of the
run, and the pictures of the learner's work. Nothing here is random: every run gives the same."""
import contextlib
import html
import io
import math

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import FunctionBox, Mistake

LANGS = ("en", "nl")

# --- the cart as four nodes, and the course's functions ----------------------------------------------------------------

DT = 0.05            # 20 steps per second, as in rob-feedback
STEPS = 200          # 10 seconds
GOAL = 1.0           # the setpoint: 1 m ahead of where the cart starts
FRICTION = 2.0       # friction takes away 2 m/s² for every m/s the cart drives
MAX_PUSH = 5.0       # the most the motor can push, forward or backward, in m/s²
GAIN = 2.0           # the gain of proportional control: 2 m/s² for every meter short
BAND = 0.05          # near the goal: within 5 cm
LIMIT = 20           # the most messages the run hands out in one time step, so that a node cannot keep it busy forever


class Subscriptions(list):
    """A list of (node, topic) pairs, one for each subscription, that shows itself the way the lesson writes it: by
    its name, such as SUBSCRIPTIONS, or as a list with double quotes."""

    def __init__(self, pairs=(), name: str = ""):
        super().__init__(pairs)
        self.name = name

    def __repr__(self) -> str:
        return self.name or "[" + ", ".join(f'("{n}", "{t}")' for n, t in self) + "]"


SUBSCRIPTIONS = Subscriptions([("controller", "/position"), ("logger", "/position"), ("motors", "/push"),
                               ("logger", "/push")], "SUBSCRIPTIONS")
NODES = ("sensor", "controller", "motors", "logger")
TOPICS = ("/position", "/push")


def cart_step(position, speed, push):
    """One time step of the cart of rob-feedback: the motor pushes, at most MAX_PUSH either way, friction holds the
    cart back, and the cart moves on at its new speed."""
    push = max(-MAX_PUSH, min(MAX_PUSH, push))
    speed = speed + (push - FRICTION * speed) * DT
    position = position + speed * DT
    return position, speed


def deliver(subscriptions, topic, message):
    """What the middleware does with one message published on topic: a (node, message) pair for every node that
    subscribed to that topic, in the order of the subscriptions."""
    out = []
    for node, wanted in subscriptions:
        if wanted == topic:
            out.append((node, message))
    return out


def controller(position):
    """The node controller: it gets each message on /position, and publishes a push on /push."""
    push = GAIN * (GOAL - position)
    return [("/push", push)]


class Run:
    """What one run of the four nodes gives: the position after every step, the push the motors held in it, the
    lines of the logger, how many messages went over each topic, how many each node got, the topics a node published
    on, and whether a step ran into LIMIT."""

    def __init__(self):
        self.positions, self.pushes, self.log = [], [], []
        self.counts, self.got, self.published = {}, {}, set()
        self.full = False


def _outputs(out) -> list:
    """What a node gives, as a list of (topic, message) pairs; a ValueError for anything else."""
    if not isinstance(out, (list, tuple)):
        raise ValueError("a node gives a list of (topic, message)")
    pairs = []
    for pair in out:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2 or not isinstance(pair[0], str):
            raise ValueError("a node gives a list of (topic, message)")
        pairs.append((pair[0], pair[1]))
    return pairs


def _push(message) -> float:
    if isinstance(message, (bool, np.bool_)):
        raise ValueError("a push is a number")
    out = float(message)
    if not math.isfinite(out):
        raise ValueError("a push is a finite number")
    return out


def run_nodes(control=controller, steps: int = STEPS, logger_until: float | None = None) -> Run:
    """The cart of rob-feedback as four nodes, for `steps` time steps from standing still at 0. In every step, sensor
    publishes where the cart is on /position; the run hands every message to the nodes that subscribed to its topic,
    and a node's answers go back into the queue; motors keeps the last push it got, and the cart moves one step. With
    logger_until, logger stops at that time, and its subscriptions go with it."""
    run = Run()
    position, speed, push = 0.0, 0.0, 0.0
    for k in range(steps):
        t = k * DT
        gone = logger_until is not None and t >= logger_until - 1e-9
        subs = [(n, tp) for n, tp in SUBSCRIPTIONS if not (gone and n == "logger")]
        queue = [("/position", position)]
        handled = 0
        while queue and handled < LIMIT:
            topic, message = queue.pop(0)
            handled += 1
            run.counts[topic] = run.counts.get(topic, 0) + 1
            for node, m in deliver(subs, topic, message):
                run.got[node] = run.got.get(node, 0) + 1
                if node == "controller":
                    out = _outputs(control(m))
                    run.published |= {tp for tp, _ in out}
                    queue += out
                elif node == "motors":
                    push = _push(m)
                elif node == "logger":
                    run.log.append((round(t, 2), topic, m))
        run.full = run.full or bool(queue)
        run.pushes.append(max(-MAX_PUSH, min(MAX_PUSH, push)))
        position, speed = cart_step(position, speed, push)
        run.positions.append(position)
    return run


def drive(gain: float) -> list:
    """The control loop of rob-feedback in one function, without nodes: the position after every step."""
    position, speed = 0.0, 0.0
    out = []
    for _ in range(STEPS):
        push = gain * (GOAL - position)
        position, speed = cart_step(position, speed, push)
        out.append(position)
    return out


def past(positions) -> float:
    """How far the cart shoots past the goal, in meters."""
    return max(0.0, max(positions) - GOAL)


def settle(positions) -> float | None:
    """The time from which the cart stays within BAND of the goal, or None."""
    for k in range(len(positions)):
        if all(abs(p - GOAL) <= BAND for p in positions[k:]):
            return (k + 1) * DT
    return None


def published_at(k: int, run: Run | None = None) -> tuple:
    """What goes over the two topics in step k: the position sensor publishes, and the push controller answers."""
    run = run or course_run()
    position = 0.0 if k == 0 else run.positions[k - 1]
    return position, GAIN * (GOAL - position)


# --- coordinate frames and the transform tree ---------------------------------------------------------------------------

_ANGLES = {"0.0": 0.0, "np.pi / 2": np.pi / 2, "-np.pi / 2": -np.pi / 2, "np.pi": np.pi, "np.pi / 6": np.pi / 6}


def frame_matrix(x, y, theta):
    """The 3 by 3 matrix of math-coordinates-rotation, in homogeneous coordinates, of a frame at (x, y) turned by
    theta: it takes coordinates in that frame to the frame around it."""
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s, x], [s, c, y], [0.0, 0.0, 1.0]])


def _code_number(v: float) -> str:
    return repr(float(v))


class Tree(dict):
    """A transform tree: for each frame, its parent frame and the matrix from the frame to its parent. It shows
    itself the way the lesson writes it: by its name, such as TREE, or as a dict with frame_matrix."""

    def __init__(self, frames: dict, name: str = ""):
        super().__init__()
        self.name = name
        self.frames = dict(frames)   # frame: (parent, x, y, angle as code)
        for frame, (parent, x, y, angle) in self.frames.items():
            self[frame] = (parent, frame_matrix(x, y, _ANGLES[angle]))

    def __repr__(self) -> str:
        if self.name:
            return self.name
        parts = [f'"{f}": ("{p}", frame_matrix({_code_number(x)}, {_code_number(y)}, {a}))'
                 for f, (p, x, y, a) in self.frames.items()]
        return "{" + ", ".join(parts) + "}"


TREE = Tree({"odom": ("map", 0.5, 0.0, "0.0"),
             "base_link": ("odom", 2.0, 1.0, "np.pi / 2"),
             "laser": ("base_link", 0.2, 0.0, "0.0"),
             "camera": ("base_link", -0.1, 0.0, "np.pi")}, "TREE")
ARM = Tree({"base": ("world", 1.0, 0.5, "np.pi / 2"),
            "elbow": ("base", 0.4, 0.0, "-np.pi / 2"),
            "hand": ("elbow", 0.3, 0.0, "0.0")})
TURNED = Tree({"odom": ("map", 0.0, 0.0, "0.0"),
               "base_link": ("odom", 1.0, 2.0, "np.pi / 6"),
               "laser": ("base_link", 0.25, 0.0, "0.0")})
SEEN = (1.0, 0.0)     # what the laser sees in the text: a point 1 m straight ahead


def where(tree, frame, point):
    """Where a point (x, y) in `frame` lies in the root of the tree: up the tree from frame to parent, each time
    multiplied by the matrix from the frame to its parent."""
    p = np.array([point[0], point[1], 1.0])
    for _ in range(len(tree)):
        if frame in tree:
            parent, T = tree[frame]
            p = T @ p
            frame = parent
    return p[:2]


def chain(tree, frame) -> list:
    """The frames from frame up to the root."""
    out = [frame]
    for _ in range(len(tree)):
        if frame in tree:
            frame = tree[frame][0]
            out.append(frame)
    return out


# the wall the laser sees 1 m ahead, and a box behind the robot that the camera sees, each in its own frame
WALL_POINTS = tuple((1.0, round(-0.6 + 0.2 * i, 2)) for i in range(7))
BOX_POINTS = tuple((0.8, round(-0.3 + 0.15 * i, 2)) for i in range(5))
LOOKS = tuple(("laser", p) for p in WALL_POINTS) + tuple(("camera", p) for p in BOX_POINTS)


def facts() -> dict:
    run = course_run()
    alone = drive(GAIN)
    crashed = run_nodes(logger_until=3.0)
    first_brake = next(k for k in range(STEPS) if published_at(k, run)[1] < 0)
    return {"past": past(run.positions), "settle": settle(run.positions), "same": run.positions == alone,
            "messages": sum(run.counts.values()), "deliveries": sum(run.got.values()), "log": len(run.log),
            "crashed_same": crashed.positions == run.positions, "crashed_log": len(crashed.log),
            "brake": first_brake * DT, "seen": tuple(float(v) for v in where(TREE, "laser", SEEN)),
            "base": tuple(float(v) for v in where(TREE, "base_link", (0.0, 0.0)))}


_KEPT: dict = {}


def course_run() -> Run:
    if "run" not in _KEPT:
        _KEPT["run"] = run_nodes()
    return _KEPT["run"]


def example_lines(lang: str = "en") -> list:
    """What the worked example prints."""
    gets = "gets the push" if lang == "en" else "krijgt de duw"
    out = [f"{node} {gets}" for node, topic in SUBSCRIPTIONS if topic == "/push"]
    laser = np.array([[1.0, 0.0, 0.2], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
    base = np.array([[0.0, -1.0, 2.0], [1.0, 0.0, 1.0], [0.0, 0.0, 1.0]])
    p = np.array([1.0, 0.0, 1.0])
    return out + [str(laser @ p), str(base @ laser @ p)]


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_MONO = "font-family:var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def num(x: float, lang: str, digits: int = 2) -> str:
    """A number for the text, rounded without trailing zeros: 3.6, 0.43, 2; a decimal comma in Dutch, and a real
    minus sign."""
    x = float(x)
    out = f"{x:.0f}" if abs(x) >= 1e5 else f"{round(x, digits) + 0.0:g}"
    out = "0" if out in ("-0", "−0") else out
    out = out.replace("-", "−")
    return out.replace(".", ",") if lang == "nl" else out


def sec(t: float, lang: str) -> str:
    """A time with one decimal, as the slider shows it: 1.0, 2.5."""
    out = f"{float(t):.1f}"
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


def _text(x, y, s: str, size: float = 11, fill: str = "ink-2", anchor: str = "start", weight: str = "",
          mono: bool = False) -> str:
    style = f"font-size:{size}px;fill:var(--ea-{fill});text-anchor:{anchor}"
    style += ";font-weight:600" if weight else ""
    style += ";" + _MONO if mono else ""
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
    "en": {"graph": "The cart as four nodes",
           "alt_graph": "Four nodes and two topics. The node sensor publishes on the topic /position, and the nodes "
                        "controller and logger subscribe to it. The node controller publishes on the topic /push, and "
                        "the nodes motors and logger subscribe to it. A dashed arrow from motors back to sensor: the "
                        "cart moves, and sensor measures it again.",
           "key_graph": "Rounded: a node. Square: a topic. An arrow into a topic publishes; an arrow out of it is a "
                        "subscription. Dashed: no message, the cart itself.",
           "cart": "cart",
           "talk": "Three ways for nodes to talk",
           "alt_talk": "Three timelines, each between node A above and node B below. Topic: A sends a message to B "
                       "again and again, and B never answers. Service: A sends a request, and B sends one response "
                       "back. Action: A sends a goal, B sends feedback three times, and then a result.",
           "rows": (("Topic: messages one way, again and again", ()),
                    ("Service: one request, one response", ("request", "response")),
                    ("Action: a goal, feedback, a result", ("goal", "feedback", "result"))),
           "time": "time",
           "tree": "The transform tree of the robot",
           "alt_tree": "A tree of five frames: map at the root, odom below it, base_link below odom, and laser and "
                       "camera below base_link.",
           "scene": "The frames from above",
           "alt_scene": "The robot from above, on the map. The frame map at the origin, odom 0.5 m to its right, and "
                        "the robot at (2.5, 1) on the map, facing up, with the laser at its front and the camera at "
                        "its back. The laser sees a point 1 m ahead, at (2.5, 2.2) on the map.",
           "seen": "seen: (2.5, 2.2)"},
    "nl": {"graph": "Het karretje als vier nodes",
           "alt_graph": "Vier nodes en twee topics. De node sensor publiceert op het topic /position, en de nodes "
                        "controller en logger zijn op dat topic geabonneerd. De node controller publiceert op het "
                        "topic /push, en de nodes motors en logger zijn op dat topic geabonneerd. Een gestreepte pijl "
                        "van motors terug naar sensor: het karretje beweegt, en sensor meet opnieuw.",
           "key_graph": "Afgerond: een node. Hoekig: een topic. Een pijl naar een topic publiceert; een pijl uit een "
                        "topic is een abonnement. Gestreept: geen bericht, het karretje zelf.",
           "cart": "karretje",
           "talk": "Drie manieren van praten tussen nodes",
           "alt_talk": "Drie tijdlijnen, elk tussen node A boven en node B onder. Topic: A stuurt steeds weer een "
                       "bericht naar B, en B antwoordt nooit. Service: A stuurt een verzoek, en B stuurt één antwoord "
                       "terug. Action: A stuurt een doel, B stuurt drie keer feedback, en daarna een resultaat.",
           "rows": (("Topic: berichten één kant op, steeds weer", ()),
                    ("Service: één verzoek, één antwoord", ("verzoek", "antwoord")),
                    ("Action: een doel, feedback, een resultaat", ("doel", "feedback", "resultaat"))),
           "time": "tijd",
           "tree": "De transform tree van de robot",
           "alt_tree": "Een boom van vijf assenstelsels: map bovenaan, odom eronder, base_link onder odom, en laser "
                       "en camera onder base_link.",
           "scene": "De assenstelsels van boven",
           "alt_scene": "De robot van boven, op de kaart. Het assenstelsel map in de oorsprong, odom 0,5 m rechts "
                        "daarvan, en de robot op (2,5; 1) op de kaart, met de neus omhoog, de laser voorop en de "
                        "camera achterop. De laser ziet een punt 1 m vooruit, op (2,5; 2,2) op de kaart.",
           "seen": "gezien: (2,5; 2,2)"},
}

GRAPH_W, GRAPH_H = 330, 196
_AT = {"sensor": (52, 34, 80), "controller": (278, 34, 88), "motors": (52, 166, 80), "logger": (165, 100, 74)}
_TOPIC_AT = {"/position": (165, 34, 88), "/push": (165, 166, 70)}


def graph_svg(lang: str, values: dict | None = None) -> str:
    """The node graph of the cart: the four nodes, the two topics and the arrows between them. With values, the
    message on each topic is written under its name."""
    w = IDEA_TEXT[lang]
    tall = 36 if values else 24
    out = ""
    for name, (cx, cy, bw) in _AT.items():
        out += _box(cx, cy, bw, 26, 12) + _text(cx, cy + 4, name, 12, "ink", "middle", mono=True)
    for name, (cx, cy, bw) in _TOPIC_AT.items():
        out += _box(cx, cy, bw, tall, 2, "line", "ink-3", 1.1)
        if values:
            out += _text(cx, cy - 3, name, 12, "ink", "middle", mono=True)
            out += _text(cx, cy + 12, values[name], 11, "ink-2", "middle")
        else:
            out += _text(cx, cy + 4, name, 12, "ink", "middle", mono=True)
    half = tall / 2
    out += _arrow(92, 34, 121, 34)                       # sensor -> /position
    out += _arrow(209, 34, 234, 34)                      # /position -> controller
    out += _line(278, 47, 278, 166, "ink-2", 1.4)        # controller -> /push
    out += _arrow(278, 166, 200, 166)
    out += _arrow(130, 166, 92, 166)                     # /push -> motors
    out += _arrow(165, 34 + half, 165, 87)               # /position -> logger
    out += _arrow(165, 166 - half, 165, 113)             # /push -> logger
    out += _arrow(52, 153, 52, 47, "ink-3", 1.3, dashed=True)   # the cart moves, and sensor measures it
    out += _text(46, 104, w["cart"], 11, "ink-3", "end")
    return _svg(GRAPH_W, GRAPH_H, w["alt_graph"], out)


def graph_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    return (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">'
            f'{html.escape(w["graph"])}</div>' + graph_svg(lang) + _note(w["key_graph"]))


TALK_W, TALK_H = 330, 252


def talk_html(lang: str) -> str:
    """Topic, service and action on three timelines between node A and node B."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    out = ""
    for i, (title, labels) in enumerate(w["rows"]):
        top = 8 + 82 * i
        a, b = top + 30, top + 66
        out += _text(4, top + 12, title, 12, "ink", "start", "b")
        out += _text(4, a + 4, "A", 12, "ink-2", "start", mono=True) + _text(4, b + 4, "B", 12, "ink-2", "start",
                                                                             mono=True)
        out += _line(20, a, 322, a, "ink-3", 1.0) + _line(20, b, 322, b, "ink-3", 1.0)
        if i == 0:
            for x in range(40, 320, 46):
                out += _arrow(x, a, x + 12, b)
        elif i == 1:
            out += _arrow(60, a, 74, b) + _text(64, a - 4, labels[0], 11, "ink-3", "middle")
            out += _arrow(206, b, 220, a) + _text(216, a - 4, labels[1], 11, "ink-3", "middle")
        else:
            out += _arrow(40, a, 54, b) + _text(44, a - 4, labels[0], 11, "ink-3", "middle")
            for x in (110, 160, 210):
                out += _arrow(x, b, x + 12, a, "ink-3", 1.3)
            out += _text(172, a - 4, labels[1], 11, "ink-3", "middle")
            out += _arrow(276, b, 290, a) + _text(290, a - 4, labels[2], 11, "ink-3", "middle")
    out += _arrow(250, TALK_H - 6, 320, TALK_H - 6, "ink-3", 1.0, head=5) + _text(244, TALK_H - 2, w["time"], 11,
                                                                                 "ink-3", "end")
    return (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">'
            f'{html.escape(w["talk"])}</div>' + _svg(TALK_W, TALK_H, w["alt_talk"], out))


TREE_W, TREE_H = 330, 92
_TREE_AT = {"map": (36, 46), "odom": (112, 46), "base_link": (202, 46), "laser": (292, 20), "camera": (292, 72)}


def tree_svg(lang: str) -> str:
    """The tree of the frames of TREE: map at the root on the left, each frame joined to its parent."""
    w = IDEA_TEXT[lang]
    out = ""
    for frame, (parent, _) in TREE.items():
        (x0, y0), (x1, y1) = _TREE_AT[parent], _TREE_AT[frame]
        out += _arrow(x1 - (36 if frame in ("laser", "camera") else 40), y1, x0 + (40 if parent == "base_link"
                                                                                    else 30), y0, "ink-3", 1.2)
    for frame, (x, y) in _TREE_AT.items():
        bw = 76 if frame == "base_link" else 58
        out += _box(x, y, bw, 24, 4) + _text(x, y + 4, frame, 12, "ink", "middle", mono=True)
    return _svg(TREE_W, TREE_H, w["alt_tree"], out)


SCENE_W, SCENE_H = 330, 316
_SX0, _SY0, _SCALE = 26.0, 262.0, 82.0     # map (0, 0) at (26, 262) px, 82 px per meter


def _sx(x: float) -> float:
    return _SX0 + _SCALE * x


def _sy(y: float) -> float:
    return _SY0 - _SCALE * y


def _axes(tree, frame: str, label: str, size: float = 0.42, role: str = "ink-2") -> str:
    """The x- and y-axis of a frame of the tree, drawn on the map, with the name of the frame at its origin."""
    o = where(tree, frame, (0.0, 0.0))
    ex = where(tree, frame, (size, 0.0))
    ey = where(tree, frame, (0.0, size))
    out = _arrow(_sx(o[0]), _sy(o[1]), _sx(ex[0]), _sy(ex[1]), role, 1.4, head=5)
    out += _arrow(_sx(o[0]), _sy(o[1]), _sx(ey[0]), _sy(ey[1]), role, 1.4, head=5)
    return out + label


def scene_svg(lang: str, extra: str = "", alt: str = "") -> str:
    """The robot of TREE from above, on the map, with the axes of map, odom and base_link, and the laser and the camera
    on the robot; `extra` is drawn on top."""
    w = IDEA_TEXT[lang]
    out = ""
    for gx in range(0, 4):
        out += _line(_sx(gx), _sy(-0.4), _sx(gx), _sy(3.1), "line", 1.0)
        out += _text(_sx(gx), _sy(-0.4) + 14, num(gx, lang), 11, "ink-3", "middle")
    for gy in range(0, 4):
        out += _line(_sx(-0.2), _sy(gy), _sx(3.6), _sy(gy), "line", 1.0)
        out += _text(_sx(-0.2) - 4, _sy(gy) + 4, num(gy, lang), 11, "ink-3", "end")
    out += _axes(TREE, "odom", _text(_sx(0.55), _sy(0.0) + 14, "odom", 11, "ink-2", "start", mono=True), 0.42,
                 "ink-3")
    out += _arrow(_sx(0), _sy(0), _sx(0.42), _sy(0), "ink", 1.6, head=5)
    out += _arrow(_sx(0), _sy(0), _sx(0), _sy(0.42), "ink", 1.6, head=5)
    out += _text(_sx(0.05), _sy(0.5), "map", 11, "ink", "start", mono=True)
    base = where(TREE, "base_link", (0.0, 0.0))
    out += f'<circle cx="{_sx(base[0]):.1f}" cy="{_sy(base[1]):.1f}" r="{0.25 * _SCALE:.1f}" ' \
           f'style="fill:var(--ea-inset);stroke:var(--ea-ink-2);stroke-width:1.3"/>'
    out += _axes(TREE, "base_link", _text(_sx(base[0]) + 24, _sy(base[1]) + 4, "base_link", 11, "ink-2", "start",
                                          mono=True), 0.42)
    laser = where(TREE, "laser", (0.0, 0.0))
    camera = where(TREE, "camera", (0.0, 0.0))
    # the names of the laser and the camera stand left of the robot, outside its circle, each with a short line to it
    lx, ly, cx, cy = _sx(laser[0]), _sy(laser[1]), _sx(camera[0]), _sy(camera[1])
    out += _line(lx - 27, ly - 10, lx - 7, ly - 2, "ink-3", 1.0) + _line(cx - 27, cy + 13, cx - 7, cy + 3, "ink-3", 1.0)
    out += _box(lx, ly, 12, 8, 2, "ink-2", "ink", 1.0)
    out += _text(lx - 30, ly - 8, "laser", 11, "ink-2", "end", mono=True)
    out += _box(cx, cy, 12, 8, 2, "ink-2", "ink", 1.0)
    out += _text(cx - 30, cy + 19, "camera", 11, "ink-2", "end", mono=True)
    return _svg(SCENE_W, SCENE_H, alt or w["alt_scene"], out + extra)


def tree_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    seen = where(TREE, "laser", SEEN)
    laser = where(TREE, "laser", (0.0, 0.0))
    extra = _line(_sx(laser[0]), _sy(laser[1]), _sx(seen[0]), _sy(seen[1]), "ink-3", 1.2, dashed=True)
    extra += _dot(_sx(seen[0]), _sy(seen[1]), "ink", 4)
    extra += _text(_sx(seen[0]) + 8, _sy(seen[1]) - 6, w["seen"], 11, "ink", "start")
    head = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">'
            f'{{}}</div>')
    return (head.format(html.escape(w["tree"])) + tree_svg(lang) + head.format(html.escape(w["scene"]))
            + scene_svg(lang, extra))


# --- the slider: the time of the run -------------------------------------------------------------------------------------

TIMES = tuple(round(0.1 * k, 1) for k in range(51))   # the stops of the slider: 0.0 to 5.0 s
TIME = 1.0                                             # where it starts

EXPLORE_TEXT = {
    "en": {"title": "The nodes at {t} s",
           "alt": "The four nodes at {t} s: on /position, the position {p} m; on /push, the push {u} m/s². Below, "
                  "the position of the cart from 0 to 5 s, with a dot at {t} s.",
           "position": "{p} m", "push": "{u} m/s²",
           "said": "At {t} s, `sensor` publishes {p} m on `/position`, and `controller` and `logger` get it. "
                   "`controller` publishes a push of {u} m/s² on `/push`, and `motors` and `logger` get it. Since "
                   "the start: {n} messages on each topic, {d} deliveries, and {l} lines in the log.",
           "seconds": "time (s)", "meters": "position (m)"},
    "nl": {"title": "De nodes op {t} s",
           "alt": "De vier nodes op {t} s: op /position de plek {p} m, op /push de duw {u} m/s². Daaronder de plek "
                  "van het karretje van 0 tot 5 s, met een stip op {t} s.",
           "position": "{p} m", "push": "{u} m/s²",
           "said": "Op {t} s publiceert `sensor` {p} m op `/position`, en `controller` en `logger` krijgen het "
                   "bericht. `controller` publiceert een duw van {u} m/s² op `/push`, en `motors` en `logger` "
                   "krijgen dat bericht. Sinds de start: {n} berichten op elk topic, {d} keer bezorgd, en {l} regels "
                   "in het logboek.",
           "seconds": "tijd (s)", "meters": "plek (m)"},
}


def _stop(t) -> int:
    """The index of the stop nearest to t."""
    try:
        t = float(t)
    except (TypeError, ValueError):
        t = TIME
    if not math.isfinite(t):
        t = TIME
    return min(range(len(TIMES)), key=lambda i: abs(TIMES[i] - t))


def time_frame(t, lang: str) -> tuple:
    """What the slider shows at t seconds: the nodes with the messages on both topics, and where the cart is."""
    lang = _lang(lang)
    t = TIMES[_stop(t)]
    k = round(t / DT)
    e = EXPLORE_TEXT[lang]
    run = course_run()
    p, u = published_at(k, run)
    shown_t, shown_p, shown_u = sec(t, lang), num(p, lang, 3), num(u, lang, 3)
    values = {"/position": e["position"].format(p=shown_p), "/push": e["push"].format(u=shown_u)}
    title = e["title"].format(t=shown_t)
    times = [(i + 1) * DT for i in range(100)]
    panel = chart.Panel((0.0, 5.0), (0.0, 1.2), xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1.0], xlabel=e["seconds"],
                        ylabel=e["meters"])
    panel.line([0.0, 5.0], [GOAL, GOAL], "ink-3", 1.2, dashed=True)
    panel.line([0.0] + times, [0.0] + run.positions[:100], "ink", 2.2)
    panel.points([t], [p], "ink", r=4.5)
    alt = e["alt"].format(t=shown_t, p=shown_p, u=shown_u)
    body = (f'<div style="font-family:var(--ea-font-ui);font-size:0.9rem;font-weight:600;color:var(--ea-ink-2)">'
            f'{html.escape(title)}</div>' + graph_svg(lang, values) + _plot([panel], alt, lang, height=200))
    said = e["said"].format(t=shown_t, p=shown_p, u=shown_u, n=k + 1, d=4 * (k + 1), l=2 * (k + 1))
    return body, said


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
    if isinstance(v, (bool, np.bool_)):
        return None
    try:
        out = float(v)
    except Exception:   # noqa: BLE001
        return None
    return out if math.isfinite(out) else None


def _key(v):
    """A message in a form that can be compared and sorted: numbers rounded, tuples and lists as tuples."""
    if isinstance(v, (bool, np.bool_)):
        return ("bool", bool(v))
    n = _number(v) if isinstance(v, (int, float, np.integer, np.floating)) else None
    if n is not None:
        return ("number", round(n, 9) + 0.0)
    if isinstance(v, (list, tuple)):
        return ("seq", tuple(_key(x) for x in v))
    return ("other", repr(v))


def as_pairs(v, most: int = 100):
    """v as a list of (name, message) pairs with a string name, or None."""
    if not isinstance(v, (list, tuple)) or len(v) > most:
        return None
    out = []
    for pair in v:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2 or not isinstance(pair[0], str):
            return None
        out.append((pair[0], pair[1]))
    return out


def same_deliveries(got, want) -> bool:
    """The same (node, message) pairs, in any order: the middleware may hand a message to its subscribers in any
    order."""
    g, w = as_pairs(got), as_pairs(want)
    if g is not None and w is not None:
        return sorted((n, _key(m)) for n, m in g) == sorted((n, _key(m)) for n, m in w)
    if g is None and w is None and isinstance(got, (list, tuple)) and isinstance(want, (list, tuple)):
        return sorted(_key(x) for x in got) == sorted(_key(x) for x in want)   # wrong versions that give no pairs
    return False


def same_messages(got, want) -> bool:
    """The same (topic, message) pairs in the same order, with numbers within a millionth."""
    g, w = as_pairs(got), as_pairs(want)
    if g is None or w is None or len(g) != len(w):
        return False
    for (ta, ma), (tb, mb) in zip(g, w):
        a, b = _number(ma), _number(mb)
        if ta != tb or a is None or b is None or not math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9):
            return False
    return True


def as_point(v):
    """v as two finite floats, or None: the first two numbers of a list, tuple or NumPy array of two or three."""
    if isinstance(v, np.ndarray):
        if v.ndim != 1 or v.dtype == bool:
            return None
        v = list(v)
    if not isinstance(v, (list, tuple)) or len(v) not in (2, 3):
        return None
    out = tuple(_number(c) for c in v[:2])
    return None if any(c is None for c in out) else out


def same_point(got, want) -> bool:
    """The same point (x, y), with numbers within a millionth; an array of two, a tuple or a list all count."""
    g, w = as_point(got), as_point(want)
    return (g is not None and w is not None and (len(got) == 2 or isinstance(got, np.ndarray) and got.shape == (2,))
            and all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9) for a, b in zip(g, w)))


# --- the pictures under the checks -------------------------------------------------------------------------------------

ROBOT = Subscriptions([("localization", "/scan"), ("safety", "/scan"), ("logger", "/scan"), ("localization", "/odom"),
                       ("logger", "/odom"), ("controller", "/pose"), ("screen", "/pose"), ("logger", "/pose"),
                       ("motors", "/cmd_vel"), ("logger", "/cmd_vel")], "ROBOT")
ROBOT_NODES = ("localization", "safety", "controller", "motors", "screen", "logger")
ROBOT_TOPICS = ("/scan", "/odom", "/pose", "/cmd_vel")
ROBOT_MESSAGES = {"/scan": 1.8, "/odom": (2.0, 1.0), "/pose": (2.5, 1.0), "/cmd_vel": 0.3}

PICTURE_TEXT = {
    "en": {
        "deliver": {
            "title": "Your deliveries",
            "head": "A robot with six nodes and four topics. One message is published on each topic, and your "
                    "`deliver` hands it out. Ring: the node subscribed to the topic. Blue dot: your `deliver` hands "
                    "it the message. Purple: a message that goes to the wrong node, a node it misses, or the wrong "
                    "message.",
            "same": "Right: each of the four messages reaches every node that subscribed to its topic, and no other: "
                    "10 deliveries. `logger` gets all four, and `motors` only the one on `/cmd_vel`.",
            "other": "For {n} of the 24 squares, marked in purple, your deliveries differ from the subscriptions.",
            "none": "Your `deliver` stops with an error, takes too long or gives something other than a list of "
                    "(node, message) pairs: there is nothing to draw yet."},
        "controller": {
            "title": "Your node at work",
            "head": "The cart of the lesson for 10 s, with your `controller` in place of the course's. Blue: where "
                    "the cart is with your node; dashed: with the course's.",
            "same": "Right: with your node, the cart drives as with the course's, and as in the lesson on feedback "
                    "control: it shoots 3.6 cm past and stands still at 1 m. Your node got 200 messages and published "
                    "200.",
            "other": "With your node, the cart is at {x} m after 10 s, and with the course's at 1 m.",
            "near": "With your node, the cart also ends near 1 m, but it drives another way: it shoots {p} cm past, "
                    "and stays within 5 cm of the goal from {t} s on. With the course's node: 3.6 cm, and from "
                    "2.05 s on.",
            "silent": "The motors heard nothing on `/push`: your node publishes on {topics}.",
            "loop": "Your node publishes on `/position`, the topic it listens to itself: each of its messages comes "
                    "back to it, {n} times a step, and the run stops it there.",
            "none": "Your `controller` stops with an error, takes too long or gives something other than a list of "
                    "(topic, number) pairs: there is nothing to draw yet.",
            "seconds": "time (s)", "meters": "position (m)"},
        "where": {
            "title": "Your points on the map",
            "head": "The laser sees a wall 1 m ahead, and the camera a box behind the robot: 12 points, each in its "
                    "own frame. Your `where` puts them on the map. Blue: yours; rings: where they belong. Purple: "
                    "how far off yours are.",
            "same": "Right: the wall lies at y = 2.2 m on the map, from x = 1.9 to 3.1 m, in front of the robot, and "
                    "the box behind it, at y = 0.1 m.",
            "other": "{n} of your 12 points lie somewhere other than where they belong.",
            "off": "Part of your points lie outside the picture.",
            "none": "Your `where` stops with an error, takes too long or gives something other than two numbers: "
                    "there is nothing to draw yet."},
    },
    "nl": {
        "deliver": {
            "title": "Jouw bezorging",
            "head": "Een robot met zes nodes en vier topics. Op elk topic wordt één bericht gepubliceerd, en je "
                    "`deliver` deelt het uit. Ring: de node is op het topic geabonneerd. Blauwe stip: je `deliver` "
                    "geeft de node het bericht. Paars: een bericht naar de verkeerde node, een node zonder bericht, of "
                    "het verkeerde bericht.",
            "same": "Goed: elk van de vier berichten komt bij elke node met een abonnement op het topic, en bij geen "
                    "enkele andere: 10 keer bezorgd. `logger` krijgt alle vier, en `motors` alleen het bericht op "
                    "`/cmd_vel`.",
            "other": "Bij {n} van de 24 vakjes (in paars) wijkt je bezorging af van de abonnementen.",
            "none": "Je `deliver` stopt met een fout, duurt te lang of geeft iets anders dan een lijst paren (node, "
                    "bericht): er valt nog niets te tekenen."},
        "controller": {
            "title": "Jouw node aan het werk",
            "head": "Het karretje van de les, 10 s lang, met je `controller` in plaats van de node van de course. "
                    "Blauw: de plek van het karretje met je node; gestreept: met de node van de course.",
            "same": "Goed: met je node rijdt het karretje net als met de node van de course, en net als in de les "
                    "over terugkoppeling: het karretje schiet 3,6 cm voorbij en staat daarna stil op 1 m. Je node "
                    "kreeg 200 berichten en publiceerde er 200.",
            "other": "Met je node staat het karretje na 10 s op {x} m, en met de node van de course op 1 m.",
            "near": "Met je node eindigt het karretje ook bij 1 m, maar het karretje rijdt anders: het schiet {p} cm "
                    "voorbij, en blijft vanaf {t} s binnen 5 cm van het doel. Met de node van de course: 3,6 cm, en "
                    "vanaf 2,05 s.",
            "silent": "De motoren hoorden niets op `/push`: je node publiceert op {topics}.",
            "loop": "Je node publiceert op `/position`, het topic waar je node zelf naar luistert: elk bericht komt "
                    "terug bij je node, {n} keer per stap, en daar stopt de course je node.",
            "none": "Je `controller` stopt met een fout, duurt te lang of geeft iets anders dan een lijst paren "
                    "(topic, getal): er valt nog niets te tekenen.",
            "seconds": "tijd (s)", "meters": "plek (m)"},
        "where": {
            "title": "Jouw punten op de kaart",
            "head": "De laser ziet een muur 1 m vooruit, en de camera een doos achter de robot: 12 punten, elk in het "
                    "eigen assenstelsel. Je `where` zet de punten op de kaart. Blauw: de jouwe; ringen: waar de "
                    "punten horen. Paars: hoe ver de jouwe ernaast liggen.",
            "same": "Goed: de muur ligt op y = 2,2 m op de kaart, van x = 1,9 tot 3,1 m, voor de robot, en de doos "
                    "erachter, op y = 0,1 m.",
            "other": "{n} van je 12 punten liggen ergens anders dan op de juiste plek.",
            "off": "Een deel van je punten valt buiten het plaatje.",
            "none": "Je `where` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt "
                    "nog niets te tekenen."},
    },
}


GRID_W, GRID_H = 330, 186
_COLS = (140, 190, 240, 296)


def deliver_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["deliver"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [as_pairs(fn(Subscriptions(ROBOT), t, ROBOT_MESSAGES[t]))
                                                 for t in ROBOT_TOPICS])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    body = ""
    for x, topic in zip(_COLS, ROBOT_TOPICS):
        body += _text(x, 18, topic, 11, "ink-2", "middle", mono=True)
    wrong = 0
    for i, node in enumerate(ROBOT_NODES):
        y = 44 + 26 * i
        body += _text(4, y + 4, node, 11, "ink-2", "start", mono=True)
        body += _line(100, y + 13, 326, y + 13, "line", 1.0)
        for x, topic, pairs in zip(_COLS, ROBOT_TOPICS, got):
            subscribed = (node, topic) in ROBOT
            mine = [m for n, m in pairs if n == node]
            right = _key(ROBOT_MESSAGES[topic])
            if subscribed:
                body += _dot(x, y, "ink-3", 8, hollow=True)
            if mine and all(_key(m) == right for m in mine) and subscribed and len(mine) == 1:
                body += _dot(x, y, "pred", 4.5)
            elif mine:
                wrong += 1
                body += _dot(x, y, "loss", 4.5)
            elif subscribed:
                wrong += 1
                body += _dot(x, y, "loss", 8, hollow=True)
    say = w["same"] if wrong == 0 else w["other"].format(n=wrong)
    out = head + _svg(GRID_W, GRID_H, w["title"], body) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


def controller_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["controller"]
    head = _note(w["head"])
    fn = _fn(seen)
    run = None if fn is None else _call(lambda: run_nodes(fn))
    if run is None or run is _STOPPED or run is _SLOW:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    course = course_run()
    times = [0.0] + [(k + 1) * DT for k in range(STEPS)]
    p = chart.Panel((0.0, 10.0), (-0.5, 1.5), xticks=[0, 2, 4, 6, 8, 10], yticks=[-0.5, 0, 0.5, 1.0, 1.5],
                    xlabel=w["seconds"], ylabel=w["meters"])
    p.line(times, [0.0] + course.positions, "ink-3", 1.6, dashed=True)
    p.line(times, [0.0] + [min(max(x, -0.6), 1.6) for x in run.positions], "pred", 2.4)
    end = run.positions[-1]
    right = all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9) for a, b in zip(run.positions, course.positions))
    if right:
        say = w["same"]
    elif abs(end - GOAL) <= BAND:
        t = settle(run.positions)   # within BAND at the end, so it has a time
        say = w["near"].format(p=num(100 * past(run.positions), lang, 1), t=num(t, lang))
    else:
        say = w["other"].format(x=num(end, lang))
        if run.full:
            say += " " + w["loop"].format(n=LIMIT)
        elif "/push" not in run.published:
            topics = ", ".join(f"`{t}`" for t in sorted(run.published)) or "—"
            say += " " + w["silent"].format(topics=topics)
    body = head + _plot([p], w["title"], lang, height=230) + _note(say)
    return yours.figure(w["title"], body, alt=w["title"])


def where_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["where"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [as_point(fn(Tree(TREE.frames, "TREE"), f, p)) for f, p in LOOKS])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    extra, wrong, off = "", 0, False
    for (frame, point), g in zip(LOOKS, got):
        want = where(TREE, frame, point)
        extra += _dot(_sx(want[0]), _sy(want[1]), "ink-3", 6, hollow=True)
    for (frame, point), g in zip(LOOKS, got):
        want = where(TREE, frame, point)
        gx, gy = min(max(g[0], -0.3), 3.8), min(max(g[1], -0.45), 3.2)
        off = off or (gx, gy) != g
        if not all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-6) for a, b in zip(g, want)):
            wrong += 1
            extra += _line(_sx(want[0]), _sy(want[1]), _sx(gx), _sy(gy), "loss", 1.4)
        extra += _dot(_sx(gx), _sy(gy), "pred", 3.4)
    say = w["same"] if wrong == 0 else w["other"].format(n=wrong)
    if off:
        say += " " + w["off"]
    out = head + scene_svg(lang, extra, w["title"]) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["deliver", "controller", "where", "talk"]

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
    return out + ".0" if isinstance(v, (float, np.floating)) and out.lstrip("-").isdigit() else out


def _code(v, depth: int = 0) -> str:
    """A value the way code writes it: strings with double quotes, numbers rounded to four decimals."""
    if depth > 4:
        return "…"
    if isinstance(v, str):
        return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(v, (bool, np.bool_)) or v is None:
        return "None" if v is None else repr(bool(v))
    if isinstance(v, (int, float, np.integer, np.floating)):
        return _short(v) if math.isfinite(float(v)) else repr(float(v))
    if isinstance(v, np.ndarray) and v.ndim == 1 and v.size <= 6 and v.dtype != object:
        return "array([" + ", ".join(_code(x, depth + 1) for x in v) + "])"
    if isinstance(v, tuple):
        inner = ", ".join(_code(x, depth + 1) for x in v[:12])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, list):
        return "[" + ", ".join(_code(x, depth + 1) for x in v[:12]) + (", …" if len(v) > 12 else "") + "]"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `[("controller", 0.43)]`, `array([2.5, 2.2])`, `2.0`."""
    out = _code(v)
    out = out if len(out) <= 200 else out[:200] + "…"
    return "`" + out.replace("`", "'") + "`"


# exercise 1: deliver, the message on /position first, then other topics and other subscriptions
DELIVER_CASES = [
    (SUBSCRIPTIONS, "/position", 0.43),
    (SUBSCRIPTIONS, "/push", 1.14),
    (SUBSCRIPTIONS, "/goal", 0.5),
    (Subscriptions([]), "/position", 0.0),
    (Subscriptions([("screen", "/pose"), ("planner", "/pose"), ("logger", "/scan")]), "/pose", (2.5, 1.0)),
    (Subscriptions([("logger", "/scan"), ("safety", "/scan"), ("localization", "/scan")]), "/scan", 1.8),
    (Subscriptions([("motors", "/cmd_vel"), ("logger", "/scan"), ("logger", "/cmd_vel")]), "/cmd_vel", "stop"),
]
_D_START = ("def deliver(subscriptions, topic, message):\n"
            "    # subscriptions: a list of (node, topic), one for each subscription\n"
            "    out = []\n"
            "    for node, wanted in subscriptions:\n"
            "        if ...:\n"
            "            out.append(...)\n"
            "    return out\n")


def _d(test: str = "wanted == topic", pair: str = "(node, message)") -> str:
    return _D_START.replace("if ...:", f"if {test}:").replace("append(...)", f"append({pair})")


_D = _d()
_D_NOT = _d("wanted != topic")
_D_NODE = _d(pair="node")
_D_TOPIC = _d(pair="(node, topic)")
_D_MESSAGE = _d(pair="message")

# exercise 2: controller, standing still at 0 first, then on the way, at the goal, past it and behind the start
CONTROLLER_CASES = [(0.0,), (0.43,), (1.0,), (1.036,), (-0.5,), (0.25,)]
_K_START = ("GOAL = 1.0   # m: where the cart should stop\n"
            "GAIN = 2.0   # m/s² of push for every meter of error\n\n\n"
            "def controller(position):\n"
            "    # gets each message on /position: the position of the cart, in m\n"
            "    push = ...\n"
            "    return [(..., push)]\n")


def _k(push: str = "GAIN * (GOAL - position)", topic: str = '"/push"') -> str:
    return _K_START.replace("push = ...", f"push = {push}").replace("[(..., push)]", f"[({topic}, push)]")


_K = _k()
_K_SIGN = _k("GAIN * (position - GOAL)")
_K_OWN = _k(topic='"/position"')
_K_NO_GAIN = _k("GOAL - position")
_K_BARE = _K.replace("    return [(\"/push\", push)]\n", "    return push\n")
_K_TUPLE = _K.replace("    return [(\"/push\", push)]\n", "    return (\"/push\", push)\n")

# exercise 3: where, the point the laser sees first, then the camera, the robot itself, other frames and other trees
WHERE_CASES = [
    (TREE, "laser", SEEN),
    (TREE, "camera", (1.0, 0.0)),
    (TREE, "base_link", (0.0, 0.0)),
    (TREE, "map", (3.0, 4.0)),
    (TREE, "odom", (1.0, 1.0)),
    (TREE, "laser", (0.5, -0.5)),
    (ARM, "hand", (0.0, 0.0)),
    (ARM, "elbow", (0.1, 0.2)),
    (TURNED, "laser", (2.0, 0.5)),
]
_W_START = ("import numpy as np\n\n\n"
            "def where(tree, frame, point):\n"
            "    # tree: for each frame, its parent and the matrix from the frame to its parent\n"
            "    p = np.array([point[0], point[1], 1.0])   # homogeneous coordinates\n"
            "    for _ in range(len(tree)):   # at most one step up for each frame\n"
            "        if frame in tree:\n"
            "            parent, T = tree[frame]\n"
            "            p = ...\n"
            "            frame = ...\n"
            "    return p[:2]\n")


def _w(p: str = "T @ p", frame: str = "parent") -> str:
    return _W_START.replace("p = ...", f"p = {p}").replace("frame = ...", f"frame = {frame}")


_W = _w()
_W_ORDER = _w("p @ T")
_W_STAYS = _w(frame="frame")


def _is_number(got, text) -> bool:
    return _number(got) is not None


def _is_pair(got, text) -> bool:
    return isinstance(got, tuple) and len(got) == 2 and isinstance(got[0], str)


EXERCISES = {
    "deliver": FunctionBox(
        name="deliver",
        picture=deliver_picture,
        function="deliver",
        names={},
        start=_D_START,
        solution=_D,
        show=show_value,
        compare=same_deliveries,
        visible=DELIVER_CASES[:1],
        hidden=DELIVER_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("not-equal", wrong=_D_NOT,
                    en="`{call}` gives {got}, and it should give {want}: your `deliver` hands the message to every node that subscribed to another topic, and not to the nodes that wait for this one. Which comparison asks whether two names are the same?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `deliver` geeft het bericht aan elke node met een abonnement op een ander topic, en niet aan de nodes met een abonnement op dit topic. Welke vergelijking vraagt of twee namen gelijk zijn?"),
            Mistake("node-only", wrong=_D_NODE,
                    en="`{call}` gives {got}, and it should give {want}: your list names the nodes, but not what they get. Each item is a pair: the node, and the message it gets. How do you write a pair of two values?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst noemt de nodes, maar niet wat de nodes krijgen. Elk item is een paar: de node, en het bericht voor de node. Hoe schrijf je een paar van twee waarden?"),
            Mistake("topic", wrong=_D_TOPIC,
                    en="`{call}` gives {got}, and it should give {want}: your nodes get the name of the topic, and not the message itself. Which name holds what was published?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je nodes krijgen de naam van het topic, en niet het bericht zelf. In welke naam staat wat er gepubliceerd is?"),
            Mistake("message-only", wrong=_D_MESSAGE,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the message once for each subscriber, but not which node gets it. Each item is a pair: which name comes first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat het bericht één keer per abonnee, maar niet welke node het bericht krijgt. Elk item is een paar: welke naam komt eerst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the test whether a subscription is for this topic, and the pair the node gets.",
                      "nl": "Vervang de twee keer `...`: de test of een abonnement bij dit topic hoort, en het paar voor de node."},
            "arguments": {"en": "The check calls `{call}`, with a list of subscriptions, a topic and a message, and the `def` line of your function has another number of names between its parentheses. Can you keep `(subscriptions, topic, message)`?",
                          "nl": "De check roept `{call}` aan, met een lijst abonnementen, een topic en een bericht, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(subscriptions, topic, message)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your `if` compare `wanted` with `topic`, and does each node get the pair `(node, message)`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je `if` de naam `wanted` met `topic`, en krijgt elke node het paar `(node, message)`?"},
            "almost": {"en": "Right for the message of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function use the `subscriptions`, `topic` and `message` it gets?",
                       "nl": "Goed voor het bericht van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `subscriptions`, `topic` en `message` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list of pairs. Does it still end with `return out`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst paren zijn. Eindigt je functie nog met `return out`?"},
            "correct": {"en": "Right: `controller` and `logger` get the position, and `motors` does not, since it subscribed only to `/push`. The node that published it does not know who got it.",
                        "nl": "Goed: `controller` en `logger` krijgen de plek, en `motors` niet, want `motors` is alleen op `/push` geabonneerd. De node met het bericht weet niet wie het bericht kreeg."},
        },
    ),
    "controller": FunctionBox(
        name="controller",
        picture=controller_picture,
        function="controller",
        names={},
        start=_K_START,
        solution=_K,
        show=show_value,
        compare=same_messages,
        visible=CONTROLLER_CASES[:1],
        hidden=CONTROLLER_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("sign", wrong=_K_SIGN,
                    en="`{call}` gives {got}, and it should give {want}: your push points away from the goal, so the cart drives off backward and never comes back. The control error is how far the cart still has to go: the goal minus where it is.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je duw wijst van het doel af, en dan rijdt het karretje achteruit weg en komt nooit terug. De regelfout is hoe ver het karretje nog moet: het doel min de plek."),
            Mistake("own-topic", wrong=_K_OWN,
                    en="`{call}` gives {got}, and it should give {want}: your node publishes the push on `/position`, the topic it listens to itself. The motors subscribed to another topic: which one?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je node publiceert de duw op `/position`, het topic waar je node zelf naar luistert. De motoren zijn op een ander topic geabonneerd: welk topic?"),
            Mistake("no-gain", wrong=_K_NO_GAIN,
                    en="`{call}` gives {got}, and it should give {want}: your push is the control error itself, in meters. Proportional control pushes `GAIN` times the error: where does `GAIN` go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je duw is de regelfout zelf, in meters. Proportionele regeling duwt `GAIN` keer de fout: waar komt `GAIN`?"),
            Mistake("bare", matches=_is_number,
                    en="`{call}` gives {got}: a push, but not where it goes. A node gives a list of (topic, message) pairs, so the run knows on which topic to publish: `[(\"/push\", push)]`.",
                    nl="`{call}` geeft {got}: een duw, maar niet waar de duw heen moet. Een node geeft een lijst paren (topic, bericht), zodat de middleware weet op welk topic het bericht moet: `[(\"/push\", push)]`."),
            Mistake("tuple", matches=_is_pair,
                    en="`{call}` gives {got}: one pair, without a list around it. A node may publish several messages at once, so it gives a list of pairs, even when there is only one. Can you put square brackets around your pair?",
                    nl="`{call}` geeft {got}: één paar, zonder lijst eromheen. Een node kan meerdere berichten tegelijk publiceren, en geeft altijd een lijst paren, ook bij één paar. Kun je vierkante haken om je paar zetten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the push of proportional control, and the topic the motors listen to.",
                      "nl": "Vervang de twee keer `...`: de duw van proportionele regeling, en het topic waar de motoren naar luisteren."},
            "arguments": {"en": "The check calls `{call}`, with one message, where the cart is, and the `def` line of your function has another number of names between its parentheses. Can you keep `(position)`?",
                          "nl": "De check roept `{call}` aan, met één bericht (de plek van het karretje), en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(position)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your `push` `GAIN` times the goal minus the position, and does it go out on `\"/push\"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je `push` gelijk aan `GAIN` keer het doel min de plek, en gaat de duw naar `\"/push\"`?"},
            "almost": {"en": "Right for the cart standing still at 0. But `{call}` gives {got}, and it should give {want}. Does your `push` use the `position` your node gets?",
                       "nl": "Goed voor het karretje in stilstand op 0. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je `push` de `position` die je node krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a list with one pair. Does it still end with `return [(\"/push\", push)]`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een lijst met één paar zijn. Eindigt je functie nog met `return [(\"/push\", push)]`?"},
            "correct": {"en": "Right: at 0, the cart is 1 m short, and your node publishes a push of 2 m/s² on `/push`. Your node does not know who listens: the motors and the logger subscribed themselves.",
                        "nl": "Goed: op 0 moet het karretje nog 1 m, en je node publiceert een duw van 2 m/s² op `/push`. Je node weet niet wie er luistert: de motoren en de logger hebben zich zelf geabonneerd."},
        },
    ),
    "where": FunctionBox(
        name="where",
        picture=where_picture,
        function="where",
        names={},
        start=_W_START,
        solution=_W,
        show=show_value,
        compare=same_point,
        visible=WHERE_CASES[:1],
        hidden=WHERE_CASES[1:],
        first=[_DOTS],
        mistakes=[
            Mistake("order", wrong=_W_ORDER,
                    en="`{call}` gives {got}, and it should give {want}: `p @ T` multiplies the point from the other side, which is not the same. The matrix acts on the point: which one comes first in the product?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `p @ T` vermenigvuldigt het punt van de andere kant, en dat is iets anders. De matrix werkt op het punt: welke van de twee komt eerst in het product?"),
            Mistake("stays", wrong=_W_STAYS,
                    en="`{call}` gives {got}, and it should give {want}: your `frame` stays the same, so the loop uses the matrix of the first frame again and again, and never goes up to its parent. Where is the point after one step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `frame` blijft hetzelfde, en dan gebruikt de loop steeds weer de matrix van het eerste assenstelsel, en gaat nooit omhoog naar de ouder. Waar is het punt na één stap?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the point in the coordinates of the parent, and the frame the next step starts from.",
                      "nl": "Vervang de twee keer `...`: het punt in de coördinaten van de ouder, en het assenstelsel waar de volgende stap begint."},
            "arguments": {"en": "The check calls `{call}`, with a tree, a frame and a point, and the `def` line of your function has another number of names between its parentheses. Can you keep `(tree, frame, point)`?",
                          "nl": "De check roept `{call}` aan, met een boom, een assenstelsel en een punt, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(tree, frame, point)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each step multiply the matrix `T` by the point, `T @ p`, and then move `frame` up to its `parent`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldigt elke stap de matrix `T` met het punt, `T @ p`, en schuift `frame` daarna door naar de ouder, `parent`?"},
            "almost": {"en": "Right for the point the laser sees. But `{call}` gives {got}, and it should give {want}. Does your function use the `tree`, `frame` and `point` it gets?",
                       "nl": "Goed voor het punt van de laser. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `tree`, `frame` en `point` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two numbers. Does it still end with `return p[:2]`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee getallen zijn. Eindigt je functie nog met `return p[:2]`?"},
            "correct": {"en": "Right: the point 1 m ahead of the laser lies at (2.5, 2.2) on the map: 0.2 m to `base_link`, a quarter turn and a move to `odom`, and 0.5 m more to `map`.",
                        "nl": "Goed: het punt 1 m voor de laser ligt op (2,5; 2,2) op de kaart: 0,2 m naar `base_link`, een kwartslag en een verschuiving naar `odom`, en nog 0,5 m naar `map`."},
        },
    ),
}

CASES = [
    ("deliver", _D_START, "empty", None),
    ("deliver", _D, "correct", None),
    ("deliver", _D_NOT, "wrong", "not-equal"),
    ("deliver", _D_NODE, "wrong", "node-only"),
    ("deliver", _D_TOPIC, "wrong", "topic"),
    ("deliver", _D_MESSAGE, "wrong", "message-only"),
    ("deliver", _d(pair="..."), "wrong", "dots-left"),
    ("deliver", "def deliver(subscriptions, topic, message):\n"
                "    return [(node, message) for node, wanted in reversed(subscriptions) if wanted == topic]\n",
     "correct", None),
    ("deliver", "def deliver(subscriptions, topic, message):\n"
                "    return [(\"controller\", 0.43), (\"logger\", 0.43)]\n", "almost", None),
    ("controller", _K_START, "empty", None),
    ("controller", _K, "correct", None),
    ("controller", _K_SIGN, "wrong", "sign"),
    ("controller", _K_OWN, "wrong", "own-topic"),
    ("controller", _K_NO_GAIN, "wrong", "no-gain"),
    ("controller", _K_BARE, "wrong", "bare"),
    ("controller", _K_TUPLE, "wrong", "tuple"),
    ("controller", _k(topic="..."), "wrong", "dots-left"),
    ("controller", "def controller(position):\n"
                   "    error = 1.0 - position\n"
                   "    return [[\"/push\", 2 * error]]\n", "correct", None),
    ("controller", "def controller(position):\n    return [(\"/push\", 2.0)]\n", "almost", None),
    ("where", _W_START, "empty", None),
    ("where", _W, "correct", None),
    ("where", _W_ORDER, "wrong", "order"),
    ("where", _W_STAYS, "wrong", "stays"),
    ("where", _w(frame="..."), "wrong", "dots-left"),
    ("where", "import numpy as np\n\n\n"
              "def where(tree, frame, point):\n"
              "    T = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])\n"
              "    for _ in range(len(tree)):\n"
              "        if frame in tree:\n"
              "            T = tree[frame][1] @ T\n"
              "            frame = tree[frame][0]\n"
              "    p = T @ np.array([point[0], point[1], 1.0])\n"
              "    return (p[0], p[1])\n", "correct", None),
    ("where", "def where(tree, frame, point):\n    return (2.5, 2.2)\n", "almost", None),
]
