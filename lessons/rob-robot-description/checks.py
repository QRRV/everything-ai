# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson rob-robot-description: what a robot is built of, written in a file. A robot description lists
the links of a robot and the joints between them, each joint with its type, its parent and child link, where it sits
and how far it may move, in an XML format such as URDF (from ROS) or MJCF (from MuJoCo). The arm of
rob-degrees-of-freedom (0.5 m and 0.4 m) is the file ARM. The learner counts the degrees of freedom of a file (dof),
finds the parent of every link, the kinematic tree (parents), and works out where the hand of an arm is from its joint
angles (hand). The figures of the idea, the slider over the elbow, and the pictures of the learner's work. Nothing
here is random: every run gives the same."""
import contextlib
import html
import io
import math
import xml.etree.ElementTree as ET

import numpy as np

from everything_ai import chart, yours
from everything_ai.check import Code, FunctionBox, Mistake

LANGS = ("en", "nl")


# --- the robots of the lesson, as URDF files ---------------------------------------------------------------------------

class NamedText(Code):
    """The text of a URDF file that the check's messages write by its name, such as ARM. The learner's code gets a
    plain copy."""

    def __new__(cls, text: str, name: str):
        s = super().__new__(cls, text)
        s.name = name
        return s

    def __repr__(self):
        return self.name

    def __str__(self):
        return self.name

    def __deepcopy__(self, memo):
        return str.__str__(self)


def plain(text: str) -> str:
    """The text itself, also of a NamedText."""
    return str.__str__(text)


_LIMITS = {"revolute": '<limit lower="{lo}" upper="{hi}" effort="10" velocity="2"/>',
           "prismatic": '<limit lower="{lo}" upper="{hi}" effort="50" velocity="0.5"/>'}


def urdf(robot: str, links: list, joints: list, first: str = "links") -> str:
    """The text of a URDF file: links by name, and joints as (name, type, parent, child, xyz, axis, (lower, upper)),
    with xyz, axis and the limits left out where they are None. The links come first, or the joints."""
    link_lines = [f'  <link name="{name}"/>' for name in links]
    joint_lines = []
    for name, kind, parent, child, xyz, axis, limit in joints:
        joint_lines.append(f'  <joint name="{name}" type="{kind}">')
        joint_lines.append(f'    <parent link="{parent}"/>')
        joint_lines.append(f'    <child link="{child}"/>')
        if xyz is not None:
            joint_lines.append(f'    <origin xyz="{xyz}"/>')
        if axis is not None:
            joint_lines.append(f'    <axis xyz="{axis}"/>')
        if limit is not None:
            joint_lines.append("    " + _LIMITS[kind].format(lo=limit[0], hi=limit[1]))
        joint_lines.append("  </joint>")
    body = link_lines + joint_lines if first == "links" else joint_lines + link_lines
    return "\n".join([f'<robot name="{robot}">'] + body + ["</robot>"]) + "\n"


ARM_TEXT = urdf("arm", ["base", "upper_arm", "forearm", "hand"], [
    ("shoulder", "revolute", "base", "upper_arm", "0 0 0", "0 0 1", ("-1.57", "1.57")),
    ("elbow", "revolute", "upper_arm", "forearm", "0.5 0 0", "0 0 1", ("-2.5", "2.5")),
    ("wrist", "fixed", "forearm", "hand", "0.4 0 0", None, None)])
ARM = NamedText(ARM_TEXT, "ARM")

# a mobile robot with two wheels, a caster, a lidar and a small arm with a gripper of two fingers
ROVER = NamedText(urdf("rover", ["base", "wheel_l", "wheel_r", "caster", "lidar", "upper_arm", "forearm", "hand",
                                 "finger_l", "finger_r"], [
    ("wheel_l_joint", "continuous", "base", "wheel_l", "0 0.2 0", "0 1 0", None),
    ("wheel_r_joint", "continuous", "base", "wheel_r", "0 -0.2 0", "0 1 0", None),
    ("caster_joint", "fixed", "base", "caster", "-0.25 0 -0.05", None, None),
    ("lidar_joint", "fixed", "base", "lidar", "0.15 0 0.2", None, None),
    ("shoulder", "revolute", "base", "upper_arm", "0.1 0 0.25", "0 0 1", ("-1.57", "1.57")),
    ("elbow", "revolute", "upper_arm", "forearm", "0.3 0 0", "0 0 1", ("-2.5", "2.5")),
    ("wrist", "fixed", "forearm", "hand", "0.25 0 0", None, None),
    ("finger_l_joint", "prismatic", "hand", "finger_l", "0.05 0.01 0", "0 1 0", ("0", "0.04")),
    ("finger_r_joint", "prismatic", "hand", "finger_r", "0.05 -0.01 0", "0 -1 0", ("0", "0.04"))]), "ROVER")

# an industrial arm of six revolute joints, with a fixed flange and a fixed tool at the end; the joints come first
SIX = NamedText(urdf("six", ["base", "link1", "link2", "link3", "link4", "link5", "link6", "flange", "tool"], [
    ("joint1", "revolute", "base", "link1", "0 0 0.3", "0 0 1", ("-3.14", "3.14")),
    ("joint2", "revolute", "link1", "link2", "0 0 0", "0 1 0", ("-2", "2")),
    ("joint3", "revolute", "link2", "link3", "0 0 0.4", "0 1 0", ("-2.5", "2.5")),
    ("joint4", "revolute", "link3", "link4", "0.3 0 0", "1 0 0", ("-3.14", "3.14")),
    ("joint5", "revolute", "link4", "link5", "0 0 0", "0 1 0", ("-2", "2")),
    ("joint6", "revolute", "link5", "link6", "0.08 0 0", "1 0 0", ("-6.28", "6.28")),
    ("flange_joint", "fixed", "link6", "flange", "0.02 0 0", None, None),
    ("tool_joint", "fixed", "flange", "tool", "0.1 0 0", None, None)], first="joints"), "SIX")

# a gantry robot of three prismatic joints, as in rob-pick-and-place
GANTRY = NamedText(urdf("gantry", ["frame", "bridge", "carriage", "gripper"], [
    ("x", "prismatic", "frame", "bridge", "0 0 0", "1 0 0", ("0", "1")),
    ("y", "prismatic", "bridge", "carriage", "0 0 0", "0 1 0", ("0", "0.6")),
    ("z", "prismatic", "carriage", "gripper", "0 0 0.25", "0 0 -1", ("0", "0.23"))]), "GANTRY")

# a door in a wall, with its handle 0.8 m from the hinge
DOOR = NamedText(urdf("door", ["wall", "door", "handle"], [
    ("hinge", "revolute", "wall", "door", "0 0 0", "0 0 1", ("0", "1.6")),
    ("handle_joint", "fixed", "door", "handle", "0.8 0 0", None, None)]), "DOOR")

# one link and no joints: a box that cannot move
BOX = NamedText('<robot name="box">\n  <link name="box"/>\n</robot>\n', "BOX")

# an arm of three revolute joints, 0.4, 0.3 and 0.2 m, on a mount at (0.2, 0.1)
MOUNTED = NamedText(urdf("mounted", ["table", "mount", "link1", "link2", "link3", "tip"], [
    ("mount_joint", "fixed", "table", "mount", "0.2 0.1 0", None, None),
    ("joint1", "revolute", "mount", "link1", "0 0 0.05", "0 0 1", ("-3", "3")),
    ("joint2", "revolute", "link1", "link2", "0.4 0 0", "0 0 1", ("-2.5", "2.5")),
    ("joint3", "revolute", "link2", "link3", "0.3 0 0", "0 0 1", ("-2.5", "2.5")),
    ("tip_joint", "fixed", "link3", "tip", "0.2 0 0", None, None)]), "MOUNTED")

ROBOTS = {"ARM": ARM, "ROVER": ROVER, "SIX": SIX, "GANTRY": GANTRY, "DOOR": DOOR, "BOX": BOX, "MOUNTED": MOUNTED}
L1, L2 = 0.5, 0.4       # the upper arm and the forearm of ARM, as in rob-degrees-of-freedom
SHOULDER = 30           # the shoulder angle of the figure and of the slider, in degrees
ELBOW = 60              # the elbow angle of the figure, and where the slider starts
ELBOW_LIMIT = 2.5       # the elbow may turn from -2.5 to 2.5 rad, as ARM says


class Angles(dict):
    """The joint angles of a call, written as code: {"shoulder": np.pi / 6, "elbow": np.pi / 3}. The learner's code
    gets a plain copy."""

    def __init__(self, codes: dict):
        super().__init__({k: float(eval(v, {"np": np})) for k, v in codes.items()})   # noqa: S307   the course's own
        self.codes = dict(codes)

    def __repr__(self):
        return "{" + ", ".join(f'"{k}": {v}' for k, v in self.codes.items()) + "}"

    def __deepcopy__(self, memo):
        return dict(self)


def numbers(text):
    """The numbers in the text of an attribute, such as "0.5 0 0": [0.5, 0.0, 0.0]."""
    return [float(v) for v in str.__str__(text).split()]


def frame_matrix(x, y, theta):
    """The 3 by 3 matrix of a frame at (x, y), turned by theta, as in math-coordinates-rotation."""
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s, x], [s, c, y], [0.0, 0.0, 1.0]])


def dof(urdf_text) -> int:
    """The degrees of freedom of a robot in a URDF file: one for every joint that is not fixed."""
    robot = ET.fromstring(plain(urdf_text))
    return sum(1 for joint in robot.findall("joint") if joint.get("type") != "fixed")


def parents(urdf_text) -> dict:
    """For every link that hangs from another one, the link it hangs from: the kinematic tree."""
    robot = ET.fromstring(plain(urdf_text))
    return {joint.find("child").get("link"): joint.find("parent").get("link") for joint in robot.findall("joint")}


def hand(urdf_text, angles) -> np.ndarray:
    """Where the last link of an arm is, in the frame of the root, for these joint angles: the frames of the joints
    multiplied from the root out, in the order of the file."""
    robot = ET.fromstring(plain(urdf_text))
    T = frame_matrix(0.0, 0.0, 0.0)
    for joint in robot.findall("joint"):
        x, y, _ = numbers(joint.find("origin").get("xyz"))
        T = T @ frame_matrix(x, y, dict(angles).get(joint.get("name"), 0.0))
    return (T @ np.array([0.0, 0.0, 1.0]))[:2]


def root(urdf_text) -> str:
    """The one link that hangs from no other link."""
    robot = ET.fromstring(plain(urdf_text))
    up = parents(urdf_text)
    return next(link.get("name") for link in robot.findall("link") if link.get("name") not in up)


def joint_list(urdf_text) -> list:
    """The joints of a file as (name, type, parent, child), in the order of the file."""
    robot = ET.fromstring(plain(urdf_text))
    return [(j.get("name"), j.get("type"), j.find("parent").get("link"), j.find("child").get("link"))
            for j in robot.findall("joint")]


def depth(urdf_text, link: str) -> int:
    """How many joints lie between a link and the root."""
    up, n = parents(urdf_text), 0
    while link in up:
        link, n = up[link], n + 1
    return n


def arm_points(theta1: float, theta2: float) -> list:
    """The shoulder, the elbow and the hand of ARM, for angles in degrees."""
    t1, t2 = math.radians(theta1), math.radians(theta2)
    elbow = (L1 * math.cos(t1), L1 * math.sin(t1))
    tip = (elbow[0] + L2 * math.cos(t1 + t2), elbow[1] + L2 * math.sin(t1 + t2))
    return [(0.0, 0.0), elbow, tip]


def facts() -> dict:
    tip = hand(ARM, {"shoulder": math.radians(SHOULDER), "elbow": math.radians(ELBOW)})
    return {"dof": {k: dof(v) for k, v in ROBOTS.items()}, "joints": {k: len(joint_list(v)) for k, v in ROBOTS.items()},
            "links": {k: len(ET.fromstring(plain(v)).findall("link")) for k, v in ROBOTS.items()},
            "hand": tuple(round(float(c), 4) for c in tip), "root": {k: root(v) for k, v in ROBOTS.items()},
            "limit_degrees": math.degrees(ELBOW_LIMIT), "arm_lines": len(ARM_TEXT.splitlines())}


EXAMPLE_TEXT = ('<robot name="door">\n'
                '  <link name="wall"/>\n'
                '  <link name="door"/>\n'
                '  <joint name="hinge" type="revolute">\n'
                '    <parent link="wall"/>\n'
                '    <child link="door"/>\n'
                '    <limit lower="0" upper="1.6" effort="5" velocity="1"/>\n'
                '  </joint>\n'
                '</robot>')


def example_lines() -> list:
    """What the worked example prints."""
    robot = ET.fromstring(EXAMPLE_TEXT)
    out = [robot.get("name")]
    for joint in robot.findall("joint"):
        out.append(f'{joint.get("name")} {joint.get("type")}')
        out.append(f'{joint.find("parent").get("link")} -> {joint.find("child").get("link")}')
        out.append(joint.find("limit").get("upper"))
    return out


# --- small helpers -----------------------------------------------------------------------------------------------------

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-3);margin-top:0.3rem"
_MONO = "font-family:var(--ea-font-code)"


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
    """A point for the text: (0.43, 0.65), and (0,43; 0,65) in Dutch."""
    sep = "; " if lang == "nl" else ", "
    return f"({num(x, lang)}{sep}{num(y, lang)})"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    parts = html.escape(text_).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _head(text_: str) -> str:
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
    "en": {"tree": "The kinematic tree of a mobile robot with an arm",
           "alt_tree": "The ten links of a mobile robot as a tree, with base at the root. Hanging from base: wheel_l "
                       "and wheel_r through continuous joints, caster and lidar through fixed joints, and upper_arm "
                       "through a revolute joint. From upper_arm hangs forearm, revolute; from forearm hangs hand, "
                       "fixed; from hand hang finger_l and finger_r, each through a prismatic joint.",
           "key_tree": "Each link hangs from its parent through one joint; to the right, the type of that joint. Six "
                       "joints move, three are fixed: 6 degrees of freedom.",
           "root": "root",
           "arm": "The arm of the file, at 30° and 60°",
           "alt_arm": "The arm of the file from above, on a grid of 0.5 m: the upper arm from the shoulder at the "
                      "origin, 0.5 m long and turned 30°, and the forearm from the elbow, 0.4 m long and turned 60° "
                      "further. The shoulder and the elbow are circles; the hand, on its fixed wrist at the end of "
                      "the forearm, is a square at (0.43, 0.65).",
           "key_arm": "Circle: a joint that turns, the shoulder and the elbow. Square: the fixed wrist, where the "
                      "hand sits. Grid lines every 0.5 m."},
    "nl": {"tree": "De kinematische boom van een mobiele robot met een arm",
           "alt_tree": "De tien schakels van een mobiele robot als boom, met base als wortel. Aan base hangen "
                       "wheel_l en wheel_r (type continuous), caster en lidar (type fixed) en upper_arm (type "
                       "revolute). Aan upper_arm hangt forearm (revolute); aan forearm hangt hand (fixed); aan hand "
                       "hangen finger_l en finger_r, elk via een gewricht van type prismatic.",
           "key_tree": "Elke schakel hangt via één gewricht aan de ouder; rechts het type van het gewricht. Zes "
                       "gewrichten bewegen, drie zitten vast: 6 vrijheidsgraden.",
           "root": "wortel",
           "arm": "De arm uit het bestand, op 30° en 60°",
           "alt_arm": "De arm uit het bestand van boven, op een rooster van 0,5 m: de bovenarm vanaf de schouder in "
                      "de oorsprong, 0,5 m lang en 30° gedraaid, en de onderarm vanaf de elleboog, 0,4 m lang en nog "
                      "60° verder gedraaid. Schouder en elleboog zijn rondjes; de hand aan de vaste pols (aan het "
                      "eind van de onderarm) is een vierkantje op (0,43; 0,65).",
           "key_arm": "Rondje: een gewricht dat draait, de schouder en de elleboog. Vierkantje: de vaste pols, waar "
                      "de hand zit. Roosterlijnen om de 0,5 m."},
}

TREE_W, _ROW, _TOP = 330, 22, 20
_TYPE_X = 204


def tree_rows(urdf_text) -> list:
    """The links of a file in the order of the tree, depth first, as (link, depth, type of its joint or None)."""
    joints = joint_list(urdf_text)
    kind = {child: k for _, k, _, child in joints}
    children: dict = {}
    for _, _, parent, child in joints:
        children.setdefault(parent, []).append(child)
    out, todo = [], [(root(urdf_text), 0)]
    while todo:
        link, d = todo.pop()
        out.append((link, d, kind.get(link)))
        todo += [(c, d + 1) for c in reversed(children.get(link, []))]
    return out


def _tree_body(urdf_text, right=None, lang: str = "en", top: float = _TOP) -> tuple:
    """The rows of the tree as SVG, and its height; right(link, y) may add something at the right of each row."""
    rows = tree_rows(urdf_text)
    up = parents(urdf_text)
    w = IDEA_TEXT[lang]
    body, at = "", {}
    for i, (link, d, kind) in enumerate(rows):
        y = top + _ROW * i
        x = 6 + 22 * d
        at[link] = (x, y)
        bw = 10 + 6.7 * len(link)
        body += _box(x + bw / 2, y, bw, 17, 3) + _text(x + 5, y + 4, link, 11, "ink", "start", mono=True)
        parent = up.get(link)
        if parent is not None:
            px, py = at[parent]
            body += _line(px + 8, py + 8.5, px + 8, y, "ink-3", 1.0) + _line(px + 8, y, x, y, "ink-3", 1.0)
        if right is None:
            label = w["root"] if kind is None else kind
            body += _text(_TYPE_X, y + 4, label, 11, "ink-3" if kind in (None, "fixed") else "ink", "start",
                          mono=kind is not None)
        else:
            body += right(link, y)
    return body, top + _ROW * (len(rows) - 1) + 16


def tree_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    body, h = _tree_body(ROVER, lang=lang)
    return _head(w["tree"]) + _svg(TREE_W, h, w["alt_tree"], body) + _note(w["key_tree"])


ARM_W, ARM_H = 330, 306
_AX0, _AY0, _ASCALE = 66.0, 227.0, 230.0      # (0, 0) at (66, 227) px, 230 px per meter


def _ax(x: float) -> float:
    return _AX0 + _ASCALE * x


def _ay(y: float) -> float:
    return _AY0 - _ASCALE * y


def _anchor(nx: float) -> str:
    return "start" if nx > 0.35 else "end" if nx < -0.35 else "middle"


def _label_beside(a, b, text_: str, away, offset: float = 9) -> str:
    """A label beside the segment from a to b, on the side farther from the point `away`."""
    mx, my = _ax((a[0] + b[0]) / 2), _ay((a[1] + b[1]) / 2)
    dx, dy = _ax(b[0]) - _ax(a[0]), _ay(b[1]) - _ay(a[1])
    d = math.hypot(dx, dy) or 1.0
    nx, ny = dy / d, -dx / d
    far = (_ax(away[0]), _ay(away[1]))
    if math.hypot(mx + nx - far[0], my + ny - far[1]) < math.hypot(mx - nx - far[0], my - ny - far[1]):
        nx, ny = -nx, -ny
    y = my + ny * offset + 4 + (5 if ny > 0.35 else -5 if ny < -0.35 else 0)
    return _text(mx + nx * offset, y, text_, 11, "ink-2", _anchor(nx), mono=True)


def arm_svg(lang: str, elbow: float = ELBOW, extra: str = "", alt: str = "", limit: bool = False) -> str:
    """ARM from above with the shoulder at SHOULDER and the elbow at `elbow` degrees: the links, a circle for each
    joint that turns, a square for the fixed wrist and the names of the links; `limit` draws how far the elbow may
    turn; `extra` is drawn on top."""
    w = IDEA_TEXT[lang]
    t1, t12 = math.radians(SHOULDER), math.radians(SHOULDER + elbow)
    base, mid, tip = arm_points(SHOULDER, elbow)
    out = ""
    for gx in (0.0, 0.5, 1.0):
        out += _line(_ax(gx), _ay(-0.25), _ax(gx), _ay(0.9), "line", 1.0)
        out += _text(_ax(gx), _ay(-0.25) + 13, num(gx, lang), 11, "ink-3", "middle")
    for gy in (0.0, 0.5):
        out += _line(_ax(-0.15), _ay(gy), _ax(1.0), _ay(gy), "line", 1.0)
        out += _text(_ax(-0.15) - 4, _ay(gy) + 4, num(gy, lang), 11, "ink-3", "end")
    out += _box(_ax(0.0), _ay(0.0) + 12, 34, 12, 2, "inset", "ink-3", 1.0)
    out += _text(_ax(0.0), _ay(0.0) + 32, "base", 11, "ink-2", "middle", mono=True)
    if limit:
        r = 0.12
        start, end = t1 - ELBOW_LIMIT, t1 + ELBOW_LIMIT
        pts = [(mid[0] + r * math.cos(start + (end - start) * i / 40),
                mid[1] + r * math.sin(start + (end - start) * i / 40)) for i in range(41)]
        d = "M" + " L".join(f"{_ax(px):.1f},{_ay(py):.1f}" for px, py in pts)
        out += f'<path d="{d}" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1.2;stroke-dasharray:4 3"/>'
    out += _line(_ax(base[0]), _ay(base[1]), _ax(mid[0]), _ay(mid[1]), "ink", 5)
    out += _line(_ax(mid[0]), _ay(mid[1]), _ax(tip[0]), _ay(tip[1]), "ink", 5)
    for x, y in (base, mid):
        out += _dot(_ax(x), _ay(y), "ink", 6, hollow=True)
    out += (f'<rect x="{_ax(tip[0]) - 4.5:.1f}" y="{_ay(tip[1]) - 4.5:.1f}" width="9" height="9" '
            f'style="fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:1.6"/>')
    out += _label_beside(base, mid, "upper_arm", tip) + _label_beside(mid, tip, "forearm", base)
    hx, hy = math.cos(t12), math.sin(t12)      # the hand label goes on past the forearm
    sx, sy = _ax(tip[0]) + 11 * hx, _ay(tip[1]) - 11 * hy
    out += _text(sx, sy + 4 + (5 if hy < -0.35 else 0), "hand", 11, "ink-2", _anchor(hx), mono=True)
    return _svg(ARM_W, ARM_H, alt or w["alt_arm"], out + extra)


def arm_html(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    return _head(w["arm"]) + arm_svg(lang) + _note(w["key_arm"])


# --- the slider: the elbow -----------------------------------------------------------------------------------------------

ELBOWS = tuple(range(-140, 141, 10))   # the stops of the slider, in degrees

EXPLORE_TEXT = {
    "en": {"title": "The arm with the elbow at {e}°",
           "alt": "The arm of the file from above, with the shoulder at 30° and the elbow at {e}°; the hand at {p}. "
                  "A dashed arc around the elbow: the limit of the elbow, from −2.5 to 2.5 rad.",
           "said": "**{e}°**: the forearm turns {e}° from the line of the upper arm, {r} rad. The hand is at {p} m. "
                   "The file allows the elbow −2.5 to 2.5 rad: −143° to 143°, the dashed arc."},
    "nl": {"title": "De arm met de elleboog op {e}°",
           "alt": "De arm uit het bestand van boven, met de schouder op 30° en de elleboog op {e}°; de hand op {p}. "
                  "Een gestreepte boog om de elleboog: de grens van de elleboog, van −2,5 tot 2,5 rad.",
           "said": "**{e}°**: de onderarm draait {e}° ten opzichte van de lijn van de bovenarm, {r} rad. De hand "
                   "staat op {p} m. Het bestand staat de elleboog −2,5 tot 2,5 rad toe: −143° tot 143°, de "
                   "gestreepte boog."},
}


def _stop(e) -> int:
    """The index of the stop nearest to e."""
    try:
        e = float(e)
    except (TypeError, ValueError):
        e = ELBOW
    if not math.isfinite(e):
        e = ELBOW
    return min(range(len(ELBOWS)), key=lambda i: abs(ELBOWS[i] - e))


def elbow_frame(e, lang: str) -> tuple:
    """What the slider shows at an elbow of e degrees: the arm with its frames and the limit, and where the hand is."""
    lang = _lang(lang)
    e = ELBOWS[_stop(e)]
    t = EXPLORE_TEXT[lang]
    tip = arm_points(SHOULDER, e)[2]
    shown_e, shown_p = num(e, lang, 0), pair(tip[0], tip[1], lang)
    alt = t["alt"].format(e=shown_e, p=shown_p)
    body = _head(t["title"].format(e=shown_e)) + arm_svg(lang, e, alt=alt, limit=True)
    said = t["said"].format(e=shown_e, r=num(math.radians(e), lang), p=shown_p)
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


def as_count(v):
    """v as a whole number, or None: 2, 2.0 and a NumPy integer count; True, 2.5 and "2" do not."""
    n = _number(v) if isinstance(v, (int, float, np.integer, np.floating)) else None
    return int(n) if n is not None and n == int(n) and abs(n) < 1e9 else None


def same_count(got, want) -> bool:
    return as_count(got) is not None and as_count(got) == as_count(want)


def as_links(v):
    """v as a dict of link names, or None: every key and every value a string."""
    if not isinstance(v, dict) or len(v) > 200:
        return None
    if not all(isinstance(k, str) and isinstance(x, str) for k, x in v.items()):
        return None
    return {str(k): str(x) for k, x in v.items()}


def same_links(got, want) -> bool:
    """The same parent for every link, in any order."""
    g, w = as_links(got), as_links(want)
    return g is not None and w is not None and g == w


def as_point(v):
    """v as two finite floats, or None: a list, tuple or NumPy array of two numbers."""
    if isinstance(v, np.ndarray):
        if v.ndim != 1 or v.dtype == bool:
            return None
        v = list(v)
    if not isinstance(v, (list, tuple)) or len(v) != 2:
        return None
    out = tuple(_number(c) for c in v)
    return None if any(c is None for c in out) else out


def same_point(got, want) -> bool:
    """The same point (x, y), with numbers within a millionth; an array of two, a tuple or a list all count."""
    g, w = as_point(got), as_point(want)
    return g is not None and w is not None and all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)
                                                   for a, b in zip(g, w))


# --- the pictures under the checks -------------------------------------------------------------------------------------

COUNTED = ("ARM", "ROVER", "SIX", "GANTRY", "DOOR", "BOX")   # the robots the picture of dof counts
POSES = tuple(range(-120, 121, 30))                          # the elbow angles the picture of hand tries, in degrees

PICTURE_TEXT = {
    "en": {
        "dof": {
            "title": "Your counts",
            "head": "Six robots of this lesson, each with its joints: filled, a joint that moves; hollow, a fixed "
                    "joint. Your `dof` counts the degrees of freedom of each file.",
            "robot": "robot", "joints": "joints", "yours": "yours", "right": "right",
            "same": "Right: your `dof` counts every joint that moves, and no fixed one: 2 for the arm, 6 for the "
                    "mobile robot with its wheels, arm and fingers, and 0 for the box.",
            "other": "For {n} of the six robots, marked in purple, your count differs from the number of joints that "
                     "move.",
            "none": "Your `dof` stops with an error, takes too long or gives something other than a whole number: "
                    "there is nothing to draw yet."},
        "parents": {
            "title": "Your kinematic tree",
            "head": "The ten links of the mobile robot ROVER, as a tree. To the right, the parent your `parents` "
                    "gives each link: blue where it matches the file, purple where it differs or misses.",
            "yours": "your parent",
            "same": "Right: every link but the root gets the link it hangs from, and `base`, the root, gets nothing: "
                    "9 joints, 9 parents.",
            "other": "For {n} of the ten links, your function gives a parent that differs from the file, or none.",
            "extra": "Your dict also holds names of links the robot does not have: {n}.",
            "none": "Your `parents` stops with an error, takes too long or gives something other than a dict of "
                    "link names: there is nothing to draw yet."},
        "hand": {
            "title": "Your hand",
            "head": "The arm of the file with the shoulder at 30° and the elbow at nine angles, from −120° to 120°. "
                    "Rings: where the hand is; blue: where your `hand` puts it; purple: how far off.",
            "same": "Right: at each of the nine angles, your hand lies on its ring. At 60°, the hand is at "
                    "(0.43, 0.65), as in the lesson on degrees of freedom.",
            "other": "For {n} of the nine angles, your hand lies somewhere other than on its ring.",
            "off": "Part of your points lie outside the picture.",
            "none": "Your `hand` stops with an error, takes too long or gives something other than two numbers: "
                    "there is nothing to draw yet."},
    },
    "nl": {
        "dof": {
            "title": "Jouw telling",
            "head": "Zes robots uit deze les, elk met de gewrichten: gevuld een gewricht dat beweegt, open een vast "
                    "gewricht. Je `dof` telt de vrijheidsgraden van elk bestand.",
            "robot": "robot", "joints": "gewrichten", "yours": "jij", "right": "goed",
            "same": "Goed: je `dof` telt elk gewricht dat beweegt, en geen enkel vast gewricht: 2 voor de arm, 6 voor "
                    "de mobiele robot met wielen, arm en vingers, en 0 voor de doos.",
            "other": "Bij {n} van de zes robots (in paars) wijkt je telling af van het aantal gewrichten dat beweegt.",
            "none": "Je `dof` stopt met een fout, duurt te lang of geeft iets anders dan een heel getal: er valt nog "
                    "niets te tekenen."},
        "parents": {
            "title": "Jouw kinematische boom",
            "head": "De tien schakels van de mobiele robot ROVER, als boom. Rechts de ouder volgens je `parents`: "
                    "blauw als de ouder klopt met het bestand, paars als de ouder afwijkt of ontbreekt.",
            "yours": "jouw ouder",
            "same": "Goed: elke schakel behalve de wortel krijgt de schakel waar de schakel aan hangt, en `base` (de "
                    "wortel) krijgt niets: 9 gewrichten, 9 ouders.",
            "other": "Bij {n} van de tien schakels geeft je functie een andere ouder dan het bestand, of geen.",
            "extra": "Je dict bevat ook namen van schakels buiten de robot: {n}.",
            "none": "Je `parents` stopt met een fout, duurt te lang of geeft iets anders dan een dict met namen van "
                    "schakels: er valt nog niets te tekenen."},
        "hand": {
            "title": "Jouw hand",
            "head": "De arm uit het bestand met de schouder op 30° en de elleboog op negen hoeken, van −120° tot 120°. "
                    "Ringen: de plek van de hand; blauw: de plek volgens je `hand`; paars: hoe ver ernaast.",
            "same": "Goed: bij elk van de negen hoeken ligt je hand op de ring. Op 60° staat de hand op (0,43; 0,65), "
                    "net als in de les over vrijheidsgraden.",
            "other": "Bij {n} van de negen hoeken ligt je hand ergens anders dan op de ring.",
            "off": "Een deel van je punten valt buiten het plaatje.",
            "none": "Je `hand` stopt met een fout, duurt te lang of geeft iets anders dan twee getallen: er valt nog "
                    "niets te tekenen."},
    },
}

COUNT_W = 330


def dof_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["dof"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [fn(plain(ROBOTS[k])) for k in COUNTED])
    if got is None or got is _STOPPED or got is _SLOW or any(as_count(g) is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    body = (_text(4, 14, w["robot"], 11, "ink-3") + _text(92, 14, w["joints"], 11, "ink-3")
            + _text(272, 14, w["yours"], 11, "ink-3", "middle") + _text(312, 14, w["right"], 11, "ink-3", "middle"))
    wrong = 0
    for i, (key, g) in enumerate(zip(COUNTED, got)):
        y = 38 + 26 * i
        body += _line(4, y + 13, 326, y + 13, "line", 1.0)
        body += _text(4, y + 4, key, 11, "ink", "start", mono=True)
        for j, (_, kind, _, _) in enumerate(joint_list(ROBOTS[key])):
            body += _dot(98 + 15 * j, y, "ink-2" if kind != "fixed" else "ink-3", 5, hollow=kind == "fixed")
        right = dof(ROBOTS[key])
        mine = as_count(g)
        wrong += mine != right
        shown = str(mine) if abs(mine) < 1000 else "…"
        body += _text(272, y + 4, shown, 12, "pred" if mine == right else "loss", "middle", "bold")
        body += _text(312, y + 4, str(right), 12, "ink", "middle")
    say = w["same"] if wrong == 0 else w["other"].format(n=wrong)
    out = head + _svg(COUNT_W, 38 + 26 * len(COUNTED) - 10, w["title"], body) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


def parents_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["parents"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: fn(plain(ROVER)))
    got = None if got is _STOPPED or got is _SLOW else as_links(got)
    if got is None:
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    want = parents(ROVER)
    links = [link for link, _, _ in tree_rows(ROVER)]
    wrong = [0]

    def right(link, y):
        mine = got.get(link)
        if mine == want.get(link):
            return "" if mine is None else _text(_TYPE_X, y + 4, mine, 11, "pred", "start", mono=True)
        wrong[0] += 1
        shown = "—" if mine is None else (mine if len(mine) <= 14 else mine[:13] + "…")
        return _text(_TYPE_X, y + 4, shown, 11, "loss", "start", mono=True)

    body, h = _tree_body(ROVER, right, lang, top=_TOP + 18)
    body = _text(_TYPE_X, 14, w["yours"], 11, "ink-3") + body
    say = w["same"] if wrong[0] == 0 else w["other"].format(n=wrong[0])
    extra = sum(1 for k in got if k not in links)
    if extra:
        say = (say if wrong[0] else w["other"].format(n=0)) + " " + w["extra"].format(n=extra)
    out = head + _svg(TREE_W, h, w["title"], body) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


def hand_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]["hand"]
    head = _note(w["head"])
    fn = _fn(seen)
    got = None if fn is None else _call(lambda: [as_point(fn(plain(ARM), {"shoulder": math.radians(SHOULDER),
                                                                          "elbow": math.radians(e)})) for e in POSES])
    if got is None or got is _STOPPED or got is _SLOW or any(g is None for g in got):
        return yours.figure(w["title"], head + _note(w["none"]), alt=w["title"])
    extra, wrong, off = "", 0, False
    for e in POSES:
        tip = arm_points(SHOULDER, e)[2]
        extra += _dot(_ax(tip[0]), _ay(tip[1]), "ink-3", 6, hollow=True)
    for e, g in zip(POSES, got):
        tip = arm_points(SHOULDER, e)[2]
        gx, gy = min(max(g[0], -0.22), 1.02), min(max(g[1], -0.32), 0.92)
        off = off or (gx, gy) != g
        if not all(math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-6) for a, b in zip(g, tip)):
            wrong += 1
            extra += _line(_ax(tip[0]), _ay(tip[1]), _ax(gx), _ay(gy), "loss", 1.4)
        extra += _dot(_ax(gx), _ay(gy), "pred", 3.4)
    say = w["same"] if wrong == 0 else w["other"].format(n=wrong)
    if off:
        say += " " + w["off"]
    out = head + arm_svg(lang, ELBOW, extra, w["title"]) + _note(say)
    return yours.figure(w["title"], out, alt=w["title"])


# --- the exercises -----------------------------------------------------------------------------------------------------

REQUIRED = ["dof", "parents", "hand", "wheel"]

_DOTS = Mistake("dots-left", matches=lambda got, text: any("..." in line.split("#", 1)[0] for line in text.splitlines()),
                en="There is still a `...` in your code. Replace it with your own code.",
                nl="Er staat nog een `...` in je code. Vervang de `...` door je eigen code.")


def _attribute_error(e) -> bool:
    return (isinstance(e, AttributeError) and "Element' object has no attribute" in str(e)
            or isinstance(e, TypeError) and "element indices must be integers" in str(e))


def _none_error(e) -> bool:
    return isinstance(e, AttributeError) and "'NoneType' object has no attribute" in str(e)


_ATTRIBUTE = Mistake(
    "attribute", error=_attribute_error,
    en="With `{call}`, your function stops: an element of the XML tree has no `.type` or `.link` of its own, and square brackets give its child elements by number. An attribute comes with `get` and its name in quotes: `joint.get(\"type\")`.",
    nl="Met `{call}` stopt je functie: een element van de XML-boom heeft geen eigen `.type` of `.link`, en vierkante haken geven de kind-elementen op nummer. Een attribuut krijg je met `get` en de naam tussen aanhalingstekens: `joint.get(\"type\")`.")
_FIND_NONE = Mistake(
    "find-none", error=_none_error,
    en="With `{call}`, your function stops: `find` found no element with that name inside the joint, and gives `None`, which has no `get`. Inside a `<joint>` are the elements `<parent>`, `<child>` and `<origin>`: which one do you need?",
    nl="Met `{call}` stopt je functie: `find` vond in het gewricht geen element met deze naam en geeft `None`, en `None` heeft geen `get`. In een `<joint>` staan de elementen `<parent>`, `<child>` en `<origin>`: welk element heb je nodig?")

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
    if isinstance(v, ET.Element):
        return f"<Element {_code(v.tag, depth + 1)}>"
    if isinstance(v, tuple):
        inner = ", ".join(_code(x, depth + 1) for x in v[:12])
        return "(" + inner + ("," if len(v) == 1 else "") + ")"
    if isinstance(v, list):
        return "[" + ", ".join(_code(x, depth + 1) for x in v[:12]) + (", …" if len(v) > 12 else "") + "]"
    if isinstance(v, dict):
        items = list(v.items())
        inner = ", ".join(f"{_code(k, depth + 1)}: {_code(x, depth + 1)}" for k, x in items[:12])
        return "{" + inner + (", …" if len(items) > 12 else "") + "}"
    out = repr(v)
    return out if len(out) <= 120 else out[:120] + "…"


def show_value(v) -> str:
    """A value the way code writes it, as code: `2`, `{"upper_arm": "base"}`, `array([0.433, 0.65])`."""
    out = _code(v)
    out = out if len(out) <= 300 else out[:300] + "…"
    return "`" + out.replace("`", "'") + "`"


# exercise 1: dof, the arm of the lesson first, then the other robots
DOF_CASES = [(ARM,), (ROVER,), (SIX,), (GANTRY,), (DOOR,), (BOX,), (MOUNTED,)]
_F_START = ("import xml.etree.ElementTree as ET\n\n\n"
            "def dof(urdf):\n"
            "    # urdf: the text of a URDF file\n"
            "    robot = ET.fromstring(urdf)\n"
            "    count = 0\n"
            "    for joint in robot.findall(...):\n"
            "        if ...:\n"
            "            count = count + 1\n"
            "    return count\n")


def _f(tag: str = '"joint"', test: str = 'joint.get("type") != "fixed"') -> str:
    return _F_START.replace("findall(...)", f"findall({tag})").replace("if ...:", f"if {test}:")


_F = _f()
_F_ALL = _f(test='joint.get("type")')
_F_REVOLUTE = _f(test='joint.get("type") == "revolute"')
_F_FIXED = _f(test='joint.get("type") == "fixed"')
_F_LINKS = _f('"link"')

# exercise 2: parents, the arm of the lesson first, then the other robots
PARENTS_CASES = DOF_CASES
_P_START = ("import xml.etree.ElementTree as ET\n\n\n"
            "def parents(urdf):\n"
            "    # for each link that hangs from another link: the link it hangs from\n"
            "    robot = ET.fromstring(urdf)\n"
            "    out = {}\n"
            "    for joint in robot.findall(\"joint\"):\n"
            "        parent = joint.find(\"parent\").get(\"link\")\n"
            "        child = ...\n"
            "        out[child] = ...\n"
            "    return out\n")


def _p(child: str = 'joint.find("child").get("link")', value: str = "parent") -> str:
    return _P_START.replace("child = ...", f"child = {child}").replace("out[child] = ...", f"out[child] = {value}")


_P = _p()
_P_PARENT = _p('joint.find("parent").get("link")')
_P_NAME = _p('joint.get("name")')
_P_CHILD = _p(value="child")
_P_ELEMENT = _p('joint.find("child")')


def _elements(got, text) -> bool:
    """A dict that holds elements of the XML tree in place of the names of links."""
    return isinstance(got, dict) and any(isinstance(x, ET.Element) for pair_ in got.items() for x in pair_)


# exercise 3: hand, the arm of the lesson at 30° and 60° first, then other angles and other arms
HAND_CASES = [
    (ARM, Angles({"shoulder": "np.pi / 6", "elbow": "np.pi / 3"})),
    (ARM, Angles({"shoulder": "0.0", "elbow": "0.0"})),
    (ARM, Angles({"shoulder": "np.pi / 2", "elbow": "-np.pi / 2"})),
    (ARM, Angles({"elbow": "np.pi / 2"})),
    (ARM, Angles({"shoulder": "-0.4", "elbow": "2.0"})),
    (DOOR, Angles({"hinge": "1.2"})),
    (MOUNTED, Angles({"joint1": "0.3", "joint2": "-0.6", "joint3": "0.9"})),
    (BOX, Angles({})),
]
_H_START = ("import numpy as np\n"
            "import xml.etree.ElementTree as ET\n\n\n"
            "def hand(urdf, angles):\n"
            "    # angles: for each joint that turns, its angle in radians\n"
            "    robot = ET.fromstring(urdf)\n"
            "    T = frame_matrix(0.0, 0.0, 0.0)\n"
            "    for joint in robot.findall(\"joint\"):\n"
            "        x, y, _ = numbers(joint.find(\"origin\").get(\"xyz\"))\n"
            "        theta = angles.get(joint.get(\"name\"), 0.0)\n"
            "        T = ...\n"
            "    return (T @ np.array([0.0, 0.0, 1.0]))[:2]\n")


def _h(step: str = "T @ frame_matrix(x, y, theta)") -> str:
    return _H_START.replace("T = ...", f"T = {step}")


_H = _h()
_H_ORDER = _h("frame_matrix(x, y, theta) @ T")
_H_NO_ORIGIN = _h("T @ frame_matrix(0.0, 0.0, theta)")
_H_NO_ANGLE = _h("T @ frame_matrix(x, y, 0.0)")
_H_LAST = _h("frame_matrix(x, y, theta)")
_HAND_NAMES = {"numbers": numbers, "frame_matrix": frame_matrix}


EXERCISES = {
    "dof": FunctionBox(
        name="dof",
        picture=dof_picture,
        function="dof",
        names={},
        start=_F_START,
        solution=_F,
        show=show_value,
        compare=same_count,
        visible=DOF_CASES[:1],
        hidden=DOF_CASES[1:],
        first=[_DOTS],
        mistakes=[
            _ATTRIBUTE,
            Mistake("all", wrong=_F_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `if` asks only whether the joint has a type, and every joint has one, so your `dof` counts the fixed joints too. A fixed joint holds two links together without moving. Which type should a joint not have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `if` vraagt alleen of het gewricht een type heeft, en elk gewricht heeft een type. Je `dof` telt nu ook de vaste gewrichten. Een vast gewricht houdt twee schakels aan elkaar zonder te bewegen. Welk type mag een gewricht niet hebben?"),
            Mistake("revolute", wrong=_F_REVOLUTE,
                    en="`{call}` gives {got}, and it should give {want}: your `dof` counts only the `revolute` joints. A wheel on a `continuous` joint and a slide on a `prismatic` joint move as well, each with one degree of freedom. Which type of joint does not move?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `dof` telt alleen de `revolute` gewrichten. Een wiel aan een `continuous` gewricht en een slede aan een `prismatic` gewricht bewegen ook, elk met één vrijheidsgraad. Welk type gewricht beweegt niet?"),
            Mistake("fixed", wrong=_F_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your `dof` counts the fixed joints, the ones that do not move. Which comparison asks whether two texts differ?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `dof` telt de vaste gewrichten, de gewrichten zonder beweging. Welke vergelijking vraagt of twee teksten verschillen?"),
            Mistake("links", wrong=_F_LINKS,
                    en="`{call}` gives {got}, and it should give {want}: your loop goes over the links, and a link has no type, so it counts every link. The degrees of freedom sit in the joints between the links: which elements do you look for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je loop gaat over de schakels, en een schakel heeft geen type. Je telt nu elke schakel. De vrijheidsgraden zitten in de gewrichten tussen de schakels: naar welke elementen zoek je?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the name of the elements the loop goes over, and the test whether a joint moves.",
                      "nl": "Vervang de twee keer `...`: de naam van de elementen voor de loop, en de test of een gewricht beweegt."},
            "arguments": {"en": "The check calls `{call}`, with the text of one URDF file, and the `def` line of your function has another number of names between its parentheses. Can you keep `(urdf)`?",
                          "nl": "De check roept `{call}` aan, met de tekst van één URDF-bestand, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(urdf)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your loop go over the `\"joint\"` elements, and does your `if` count every joint whose type differs from `\"fixed\"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Gaat je loop over de elementen `\"joint\"`, en telt je `if` elk gewricht met een ander type dan `\"fixed\"`?"},
            "almost": {"en": "Right for the arm of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function read the `urdf` it gets?",
                       "nl": "Goed voor de arm van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Leest je functie de `urdf` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a whole number. Does it still end with `return count`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een heel getal zijn. Eindigt je functie nog met `return count`?"},
            "correct": {"en": "Right: the arm has three joints, and the wrist is fixed, so 2 degrees of freedom, as in the lesson on degrees of freedom. The check also counted 6 for the mobile robot and 0 for a box without joints.",
                        "nl": "Goed: de arm heeft drie gewrichten, en de pols zit vast: 2 vrijheidsgraden, net als in de les over vrijheidsgraden. De check telde ook 6 voor de mobiele robot en 0 voor een doos zonder gewrichten."},
        },
    ),
    "parents": FunctionBox(
        name="parents",
        picture=parents_picture,
        function="parents",
        names={},
        start=_P_START,
        solution=_P,
        show=show_value,
        compare=same_links,
        visible=PARENTS_CASES[:1],
        hidden=PARENTS_CASES[1:],
        first=[_DOTS],
        mistakes=[
            _ATTRIBUTE,
            _FIND_NONE,
            Mistake("parent-twice", wrong=_P_PARENT,
                    en="`{call}` gives {got}, and it should give {want}: your `child` reads the `<parent>` element, so each link points at itself. Which element of a joint names the link that hangs from it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `child` leest het element `<parent>`, en dan wijst elke schakel naar zichzelf. Welk element van een gewricht noemt de schakel aan het gewricht?"),
            Mistake("joint-name", wrong=_P_NAME,
                    en="`{call}` gives {got}, and it should give {want}: the keys of your dict are the names of the joints, such as `shoulder`, and not those of the links. The child link is in the element `<child>`, in its attribute `link`.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je dict gebruikt de namen van de gewrichten (zoals `shoulder`) als ingang, en niet de namen van de schakels. De kind-schakel staat in het element `<child>`, in het attribuut `link`."),
            Mistake("child-twice", wrong=_P_CHILD,
                    en="`{call}` gives {got}, and it should give {want}: your dict gives each link its own name. The value should be the link it hangs from: which name holds that one?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je dict geeft elke schakel de eigen naam. De waarde hoort de schakel te zijn waar de schakel aan hangt: in welke naam staat de ouder?"),
            Mistake("element", matches=_elements,
                    en="`{call}` gives {got}: your dict holds elements of the XML tree, and not the names of links. `joint.find(\"child\")` gives the element `<child>`; the name of the link is in its attribute `link`. How do you get an attribute?",
                    nl="`{call}` geeft {got}: je dict bevat elementen van de XML-boom, en niet de namen van schakels. `joint.find(\"child\")` geeft het element `<child>`; de naam van de schakel staat in het attribuut `link`. Hoe krijg je een attribuut?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the name of the link that hangs from the joint, and the link it hangs from.",
                      "nl": "Vervang de twee keer `...`: de naam van de schakel aan het gewricht, en de schakel waar de schakel aan hangt."},
            "arguments": {"en": "The check calls `{call}`, with the text of one URDF file, and the `def` line of your function has another number of names between its parentheses. Can you keep `(urdf)`?",
                          "nl": "De check roept `{call}` aan, met de tekst van één URDF-bestand, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(urdf)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `child` read the attribute `link` of the element `<child>`, and does `out[child]` get the `parent`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Leest `child` het attribuut `link` van het element `<child>`, en krijgt `out[child]` de waarde `parent`?"},
            "almost": {"en": "Right for the arm of the lesson. But `{call}` gives {got}, and it should give {want}. Does your function read the `urdf` it gets?",
                       "nl": "Goed voor de arm van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Leest je functie de `urdf` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give a dict. Does it still end with `return out`?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet een dict zijn. Eindigt je functie nog met `return out`?"},
            "correct": {"en": "Right: `upper_arm` hangs from `base`, `forearm` from `upper_arm` and `hand` from `forearm`. `base` hangs from nothing: it is the root of the tree. Every other link has exactly one parent, as in a transform tree.",
                        "nl": "Goed: `upper_arm` hangt aan `base`, `forearm` aan `upper_arm` en `hand` aan `forearm`. `base` hangt nergens aan: `base` is de wortel van de boom. Elke andere schakel heeft precies één ouder, net als in een transform tree."},
        },
    ),
    "hand": FunctionBox(
        name="hand",
        picture=hand_picture,
        function="hand",
        names=_HAND_NAMES,
        start=_H_START,
        solution=_H,
        show=show_value,
        compare=same_point,
        visible=HAND_CASES[:1],
        hidden=HAND_CASES[1:],
        first=[_DOTS],
        mistakes=[
            _ATTRIBUTE,
            _FIND_NONE,
            Mistake("order", wrong=_H_ORDER,
                    en="`{call}` gives {got}, and it should give {want}: your new frame comes in front of `T`, so each joint turns the arm as if it stood at the root. Each joint sits in the frame of the link before it: on which side of `T` does its matrix go?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je nieuwe assenstelsel staat links van `T`, en dan draait elk gewricht de arm alsof het gewricht bij de wortel stond. Elk gewricht zit in het assenstelsel van de vorige schakel: aan welke kant van `T` komt de matrix van het gewricht?"),
            Mistake("no-origin", wrong=_H_NO_ORIGIN,
                    en="`{call}` gives {got}, and it should give {want}: your joints all sit at (0, 0), so the arm turns but never gets longer. Where in the file is it written where a joint sits?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gewrichten zitten allemaal op (0; 0), en dan draait de arm wel, maar wordt nooit langer. Waar in het bestand staat de plek van een gewricht?"),
            Mistake("no-angle", wrong=_H_NO_ANGLE,
                    en="`{call}` gives {got}, and it should give {want}: your arm lies straight along the x-axis, whatever the angles. Which name holds the angle of the joint?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je arm ligt steeds gestrekt langs de x-as, welke hoeken er ook zijn. In welke naam staat de hoek van het gewricht?"),
            Mistake("last-only", wrong=_H_LAST,
                    en="`{call}` gives {got}, and it should give {want}: each step throws away the `T` so far, and keeps only the frame of the last joint. The frames of the joints multiply, from the root out: what goes in front of the new frame?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke stap gooit de `T` tot nu toe weg, en houdt alleen het assenstelsel van het laatste gewricht. De assenstelsels van de gewrichten worden vermenigvuldigd, vanaf de wortel naar buiten: wat komt er links van het nieuwe assenstelsel?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...`: `T` times the frame of this joint, at its `x` and `y`, turned by `theta`.",
                      "nl": "Vervang de `...`: `T` keer het assenstelsel van dit gewricht, op de `x` en `y` van het gewricht, gedraaid over `theta`."},
            "arguments": {"en": "The check calls `{call}`, with the text of a URDF file and a dict of angles, and the `def` line of your function has another number of names between its parentheses. Can you keep `(urdf, angles)`?",
                          "nl": "De check roept `{call}` aan, met de tekst van een URDF-bestand en een dict met hoeken, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(urdf, angles)` laten staan?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each step multiply `T` by `frame_matrix(x, y, theta)`, with `T` on the left?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldigt elke stap `T` met `frame_matrix(x, y, theta)`, met `T` links?"},
            "almost": {"en": "Right for the arm at 30° and 60°. But `{call}` gives {got}, and it should give {want}. Does your function use the `urdf` and the `angles` it gets?",
                       "nl": "Goed voor de arm op 30° en 60°. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de `urdf` en de `angles` die de functie krijgt?"},
            "unreached": {"en": "With `{call}`, your function gives back `None`, and it should give two numbers. Does it still end with the `return` of the course?",
                          "nl": "Met `{call}` geeft je functie `None` terug, en het moet twee getallen zijn. Eindigt je functie nog met de `return` van de course?"},
            "correct": {"en": "Right: with the shoulder at 30° and the elbow at 60°, the hand is at (0.43, 0.65), the same as in the lesson on degrees of freedom, now read from the file. The check also tried a door on its hinge and an arm of three joints on a mount.",
                        "nl": "Goed: met de schouder op 30° en de elleboog op 60° staat de hand op (0,43; 0,65), net als in de les over vrijheidsgraden, nu uit het bestand gelezen. De check probeerde ook een deur aan een scharnier en een arm van drie gewrichten op een voet."},
        },
    ),
}

CASES = [
    ("dof", _F_START, "empty", None),
    ("dof", _F, "correct", None),
    ("dof", _F_ALL, "wrong", "all"),
    ("dof", _F_REVOLUTE, "wrong", "revolute"),
    ("dof", _F_FIXED, "wrong", "fixed"),
    ("dof", _F_LINKS, "wrong", "links"),
    ("dof", _f(test='joint.type != "fixed"'), "error", "attribute"),
    ("dof", _f(tag="..."), "wrong", "dots-left"),
    ("dof", "import xml.etree.ElementTree as ET\n\n\n"
            "def dof(urdf):\n"
            "    kinds = [joint.get(\"type\") for joint in ET.fromstring(urdf).findall(\"joint\")]\n"
            "    return len(kinds) - kinds.count(\"fixed\")\n", "correct", None),
    ("dof", "def dof(urdf):\n    return 2\n", "almost", None),
    ("parents", _P_START, "empty", None),
    ("parents", _P, "correct", None),
    ("parents", _P_PARENT, "wrong", "parent-twice"),
    ("parents", _P_NAME, "wrong", "joint-name"),
    ("parents", _P_CHILD, "wrong", "child-twice"),
    ("parents", _P_ELEMENT, "wrong", "element"),
    ("parents", _p('joint.find("link").get("name")'), "error", "find-none"),
    ("parents", _p('joint.find("child")["link"]'), "error", "attribute"),
    ("parents", _p(value="..."), "wrong", "dots-left"),
    ("parents", "import xml.etree.ElementTree as ET\n\n\n"
                "def parents(urdf):\n"
                "    out = {}\n"
                "    for joint in reversed(ET.fromstring(urdf).findall(\"joint\")):\n"
                "        out[joint.find(\"child\").get(\"link\")] = joint.find(\"parent\").get(\"link\")\n"
                "    return out\n", "correct", None),
    ("parents", "def parents(urdf):\n"
                "    return {\"upper_arm\": \"base\", \"forearm\": \"upper_arm\", \"hand\": \"forearm\"}\n", "almost", None),
    ("hand", _H_START, "empty", None),
    ("hand", _H, "correct", None),
    ("hand", _H_ORDER, "wrong", "order"),
    ("hand", _H_NO_ORIGIN, "wrong", "no-origin"),
    ("hand", _H_NO_ANGLE, "wrong", "no-angle"),
    ("hand", _H_LAST, "wrong", "last-only"),
    ("hand", _H_START.replace('find("origin")', 'find("pose")').replace("T = ...", "T = T @ frame_matrix(x, y, theta)"),
     "error", "find-none"),
    ("hand", _h("T @ frame_matrix(x, y, ...)"), "wrong", "dots-left"),
    ("hand", _H.replace('joint.find("origin").get("xyz")', 'joint.find("origin").xyz'), "error", "attribute"),
    ("hand", "import numpy as np\n"
             "import xml.etree.ElementTree as ET\n\n\n"
             "def hand(urdf, angles):\n"
             "    x, y, turn = 0.0, 0.0, 0.0\n"
             "    for joint in ET.fromstring(urdf).findall(\"joint\"):\n"
             "        dx, dy, _ = numbers(joint.find(\"origin\").get(\"xyz\"))\n"
             "        x, y = x + np.cos(turn) * dx - np.sin(turn) * dy, y + np.sin(turn) * dx + np.cos(turn) * dy\n"
             "        turn = turn + angles.get(joint.get(\"name\"), 0.0)\n"
             "    return [x, y]\n", "correct", None),
    ("hand", "def hand(urdf, angles):\n    return (0.4330127, 0.65)\n", "almost", None),
]
