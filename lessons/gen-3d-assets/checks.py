# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-3d-assets: a mesh that an open image-to-3D model made from one picture. Stable Diffusion 1.5
made a picture of a toy lighthouse, and TripoSR made a mesh of it once (data/course-3d-object.npz, made with
data/tools/record_course_3d_object.py): 752 points and 1,500 triangles. The learner turns it with a rotation matrix,
finds the triangles that face the camera, sorts them from far to near and draws it from every side; the triangles that
faced away from the camera of the picture are the ones TripoSR guessed. The course's rotation, turn, facing and
draw_order, the drawing of a mesh, the pictures of the exercises and the block where the learner turns the object.

The pyramid, the pictures and the drawing are the course's own. The facts in the lesson: TripoSR (Tochilkin and others,
2024, arXiv 2403.02151; Stability AI and Tripo AI, MIT) and DreamFusion (Poole and others, 2022, arXiv 2209.14988)."""
import base64
import hashlib
import html
import json

import numpy as np

from everything_ai import check, paths, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

LANGS = ("en", "nl")
DATA = "data/course-3d-object.npz"           # see data/README.md
PICTURE = "data/course-3d-object/picture.jpg"
RECORD = "data/course-3d-object.json"
SIDES = (0, 90, 180, 270)
RANGE = (0, 345, 15)                          # the slider of the block where the learner turns the object


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


# ======== the course's code ===========================================================================================

def rotation(angle):
    """The course's rotation: the matrix that turns points by `angle` degrees about the vertical axis, for
    `points @ rotation(angle)`; a positive angle turns the side that faced the camera to the right."""
    a = np.radians(angle)
    c, s = np.cos(a), np.sin(a)
    return np.array([[c, 0.0, -s],
                     [0.0, 1.0, 0.0],
                     [s, 0.0, c]])


def turn(points, angle):
    """The course's turn: every point turned by `angle` degrees, in one matrix multiplication."""
    return points @ rotation(angle)


def facing(points, faces):
    """The course's facing: True for every triangle whose normal points toward the camera (its z above 0)."""
    a = points[faces[:, 0]]
    b = points[faces[:, 1]]
    c = points[faces[:, 2]]
    normal = np.cross(b - a, c - a)
    return normal[:, 2] > 0


def draw_order(points, faces):
    """The course's draw_order: the row numbers of the triangles from far to near, by the mean z of their corners."""
    corners = points[faces]
    depth = corners[:, :, 2].mean(axis=1)
    return np.argsort(depth)


# ======== the object and the pyramid ==================================================================================

def _load():
    with np.load(paths.ROOT / DATA) as d:
        return d["points"].astype(float), d["faces"].astype(np.int64)


POINTS, FACES = _load()
GUESSED = ~facing(POINTS, FACES)              # the triangles that faced away from the camera of the picture: 728
PYRAMID = np.array([[0.0, 1.0, 0.0], [-1.0, -1.0, 1.0], [1.0, -1.0, 1.0], [0.0, -1.0, -1.0]])
PYRAMID_FACES = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 1], [1, 3, 2]])
TURNED = turn(PYRAMID, 30)                    # the pyramid turned a little: no two triangles at the same depth
BACK = turn(PYRAMID, 180)
SIDE = turn(POINTS, 90)
HALF_TURN = np.array([[-1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, -1.0]])


def record() -> dict:
    """What the course wrote down when it made the picture and the mesh."""
    return json.loads((paths.ROOT / RECORD).read_text(encoding="utf-8"))


def counts(angle: float) -> tuple:
    """At an angle: how many triangles face the camera, and how many of those TripoSR guessed."""
    front = facing(turn(POINTS, angle), FACES)
    return int(front.sum()), int((front & GUESSED).sum())


def size() -> tuple:
    """Width, height and depth of the object, as it stands in the picture."""
    span = POINTS.max(axis=0) - POINTS.min(axis=0)
    return float(span[0]), float(span[1]), float(span[2])


class _Value:
    """A value of the check that names itself in a call, as `points`, and is made new for every call."""

    def __init__(self, name_: str, make):
        self.name, self.make = name_, make

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.make()


V_PYRAMID = _Value("pyramid", lambda: PYRAMID.copy())
V_PYRAMID_FACES = _Value("pyramid_faces", lambda: PYRAMID_FACES.copy())
V_POINTS = _Value("points", lambda: POINTS.copy())
V_FACES = _Value("faces", lambda: FACES.copy())
V_TURNED = _Value("turned", lambda: TURNED.copy())
V_BACK = _Value("back", lambda: BACK.copy())
V_SIDE = _Value("side", lambda: SIDE.copy())


# ======== what a value looks like in a message ========================================================================

def _code(v) -> str:
    return "`" + repr((np.round(np.asarray(v, dtype=float), 3) + 0.0).tolist()) + "`"


def _array(v):
    try:
        return np.asarray(v)
    except Exception:   # noqa: BLE001   anything the learner's code gives back
        return None


def _same(text_: str) -> dict:
    return {"en": text_, "nl": text_}


def show_numbers(v) -> dict:
    """A matrix or a few points in a message, rounded to 3 decimals; many points by their shape."""
    a = _array(v)
    if a is None or a.dtype.kind not in "biuf" or a.ndim == 0:
        return _same(check._as_value(v))
    if a.ndim == 2 and a.shape[0] > 4:
        return {"en": f"an array of shape {a.shape}", "nl": f"een array met shape {a.shape}"}
    return _same(_code(a))


def show_mask(v) -> dict:
    """True and False for every triangle: a few as a list, many by how many are True."""
    a = _array(v)
    if a is None or a.ndim != 1 or a.dtype.kind != "b":
        return show_numbers(v)
    if len(a) <= 4:
        return _same("`" + repr([bool(x) for x in a]) + "`")
    k = int(a.sum())
    return {"en": f"an array of {number(len(a), 'en')} `True`s and `False`s, {number(k, 'en')} of them `True`",
            "nl": f"een array van {number(len(a), 'nl')} keer `True` of `False`, met {number(k, 'nl')} keer `True`"}


def show_order(v) -> dict:
    """Row numbers of triangles: a few as a list, many by how many and the first three."""
    a = _array(v)
    if a is None or a.ndim != 1 or a.dtype.kind not in "iu":
        return show_numbers(v)
    if len(a) <= 4:
        return _same("`" + repr([int(x) for x in a]) + "`")
    first = "`" + repr([int(x) for x in a[:3]]) + "`"
    return {"en": f"an array of {number(len(a), 'en')} row numbers, starting with {first}",
            "nl": f"een array van {number(len(a), 'nl')} rijnummers, beginnend met {first}"}


# ======== drawing a mesh ===============================================================================================

WIDTH = 330
LEVELS = 8                                    # shades of a color, from turned away from the light (0) to facing it (7)
LIGHT = np.array([-0.35, 0.45, 1.0]) / np.linalg.norm([-0.35, 0.45, 1.0])   # from the upper left, in front
REACH = float(np.sqrt(POINTS[:, 0] ** 2 + POINTS[:, 2] ** 2).max())          # the farthest point from the axis
_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = ("font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;"
            "max-width:var(--ea-measure)")
_TEXT = 'font-family="var(--ea-font-ui)" font-size="12" fill="var(--ea-ink-2)"'


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{html.escape(text_)}</div>'


def _text(x: float, y: float, s: str, *, anchor: str = "middle") -> str:
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" {_TEXT}>{html.escape(s)}</text>'


def _shares(kind: str, level: int, dark: bool) -> int:
    """How much of the color goes into a shade, over the page: in the light theme the lit side gets less ink, in the
    dark theme more, so that the side facing the light is the lighter one in both."""
    if kind == "k":
        return 18 + 9 * level if dark else 84 - 8 * level
    return 30 + 10 * level if dark else 100 - 9 * level


def _style(id_: str, used: set, *, edges: bool) -> str:
    """The shades of one drawing: k0 to k7 in ink, g0 to g7 in the color of what a model makes (guessed)."""
    rules = [f"#{id_} path{{stroke-width:{1.2 if edges else 1.1};stroke-linejoin:round}}"]
    for cls in sorted(used):
        kind, level = cls[0], int(cls[1:])
        token = "--ea-ink" if kind == "k" else "--ea-pred"
        for dark in (False, True):
            mix = f"color-mix(in srgb,var({token}) {_shares(kind, level, dark)}%,var(--ea-page))"
            stroke = "var(--ea-page)" if edges else mix
            where = (f':root.dark #{id_} .{cls},.dark #{id_} .{cls},[data-theme="dark"] #{id_} .{cls}' if dark
                     else f"#{id_} .{cls}")
            rules.append(f"{where}{{fill:{mix};stroke:{stroke}}}")
    return "<style>" + "".join(rules) + "</style>"


def _normals(points, faces):
    a, b, c = points[faces[:, 0]], points[faces[:, 1]], points[faces[:, 2]]
    return np.cross(b - a, c - a)


def mesh_paths(points, faces, cx: float, cy: float, scale: float, *, front=None, order=None, guessed=None) -> tuple:
    """The triangles of a mesh as paths, in coordinates twice as fine as the picture: the ones in `front` (all when
    None), in the order `order` (the course's draw_order when None), shaded by how straight they face the light, the
    ones in `guessed` in blue. Gives the paths and the shades used."""
    normal = _normals(points, faces)
    length = np.maximum(np.linalg.norm(normal, axis=1), 1e-12)
    light = np.clip(normal @ LIGHT / length, 0.0, 1.0)
    order = draw_order(points, faces) if order is None else order
    xy = np.rint(np.column_stack([2 * (cx + points[:, 0] * scale), 2 * (cy - points[:, 1] * scale)])).astype(int)
    out, used = [], set()
    for i in order:
        i = int(i)
        if front is not None and not front[i]:
            continue
        cls = ("g" if guessed is not None and guessed[i] else "k") + str(min(LEVELS - 1, int(light[i] * LEVELS)))
        used.add(cls)
        (x0, y0), (x1, y1), (x2, y2) = xy[faces[i]]
        out.append(f'<path class="{cls}" d="M{x0} {y0}L{x1} {y1}L{x2} {y2}z"/>')
    return "".join(out), used


def _scale(w: float, h: float) -> float:
    """One scale for every side, so that the object keeps its size as it turns."""
    return min(w / (2.1 * REACH), h / 2.1)


def view(points, faces, x: float, y: float, w: float, h: float, **kw) -> tuple:
    """A view of a mesh in a box of w by h at (x, y), facing triangles only unless `front` says otherwise."""
    if "front" not in kw:
        kw["front"] = facing(points, faces)
    return mesh_paths(points, faces, x + w / 2, y + h / 2, _scale(w, h), **kw)


def _arrow(matrix, x: float, y: float) -> str:
    """Seen from above, with the camera at the bottom: where the front of the picture points after the turn."""
    d = np.asarray(matrix, dtype=float)[2]                 # (0, 0, 1) @ matrix: the turned front
    dx, dz = float(d[0]), float(d[2])
    n = max(np.hypot(dx, dz), 1e-9)
    ex, ey = x + 10 * dx / n, y + 10 * dz / n
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="none" stroke="var(--ea-line)" stroke-width="1.5"/>'
            f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="var(--ea-ink-2)" stroke-width="2" '
            f'stroke-linecap="round"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="2.5" fill="var(--ea-ink-2)"/>')


def svg(width: float, height: float, alt: str, body: str, used: set, *, edges: bool = False) -> str:
    """A drawing with its own shades, its paths in coordinates twice as fine as the picture (a group scales them)."""
    id_ = "m3d-" + hashlib.sha1(body.encode()).hexdigest()[:10]
    return (f'<svg id="{id_}" viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" height="{height:.0f}" '
            f'role="img" aria-label="{html.escape(alt)}" style="max-width:100%;height:auto;display:block">'
            f'{_style(id_, used, edges=edges)}{body}</svg>')


def paths_group(paths_: str) -> str:
    return f'<g transform="scale(0.5)">{paths_}</g>'


# ======== the idea =====================================================================================================

def picture_uri() -> str:
    return "data:image/jpeg;base64," + base64.b64encode((paths.ROOT / PICTURE).read_bytes()).decode("ascii")


IDEA_TEXT = {
    "en": {"title": "One picture in, a mesh out",
           "picture": "the picture", "mesh": "the mesh",
           "say": "Left, the picture Stable Diffusion made from a prompt. Right, the mesh TripoSR made from it: {p} points and {f} triangles, seen from the front, with the edges of the triangles.",
           "alt": "A picture of a toy lighthouse on a blue background, and beside it the mesh made from it, seen from the front: the same tower of small gray triangles."},
    "nl": {"title": "Eén beeld erin, een mesh eruit",
           "picture": "het beeld", "mesh": "de mesh",
           "say": "Links het beeld van Stable Diffusion bij een prompt. Rechts de mesh van TripoSR bij dat beeld: {p} punten en {f} driehoeken, van voren gezien, met de randen van de driehoeken.",
           "alt": "Een beeld van een speelgoedvuurtoren op een blauwe achtergrond, en ernaast de mesh bij dat beeld, van voren gezien: dezelfde toren van kleine grijze driehoeken."},
}


def idea_html(lang: str) -> str:
    """The picture beside the mesh TripoSR made from it, seen from the front."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    paths_, used = view(POINTS, FACES, 168, 22, 150, 150)
    body = (f'<image href="{picture_uri()}" x="6" y="22" width="150" height="150"/>'
            + _text(81, 14, w["picture"]) + _text(243, 14, w["mesh"]) + paths_group(paths_))
    drawing = svg(WIDTH, 178, w["alt"], body, used, edges=True)
    say = w["say"].format(p=number(len(POINTS), lang), f=number(len(FACES), lang))
    return yours.figure(w["title"], drawing + _note(say), alt=w["alt"])


# ======== the pictures of the exercises ===============================================================================

_STOPPED = object()   # what _call gives for a function that stopped with an error
_SLOW = object()      # what _call gives for a function that ran out of time
PICTURE_SECONDS = 3


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make, seconds: float = PICTURE_SECONDS):
    """make() within a time limit, with what it prints thrown away; _SLOW when the time runs out, _STOPPED when it
    stops with an error."""
    import contextlib
    import io
    from everything_ai.check import Timeout, with_time_limit
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return with_time_limit(make, max(seconds, 0.05))
    except Timeout:
        return _SLOW
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


def _numbers(v, shape):
    """v as an array of floats of this shape with finite numbers only, or None."""
    if v is _STOPPED or v is _SLOW:
        return None
    try:
        a = np.asarray(v, dtype=float)
    except Exception:   # noqa: BLE001
        return None
    return a if a.shape == shape and np.isfinite(a).all() else None


def _mask(v, n: int):
    """v as True and False for n triangles, or None."""
    a = None if v is _STOPPED or v is _SLOW else _array(v)
    if a is None or a.shape != (n,) or a.dtype.kind not in "biu":
        return None
    if a.dtype.kind != "b" and not np.isin(a, (0, 1)).all():
        return None
    return a.astype(bool)


def _order(v, n: int):
    """v as an order of n triangles, every row number once, or None."""
    a = None if v is _STOPPED or v is _SLOW else _array(v)
    if a is None or a.shape != (n,) or a.dtype.kind not in "iu":
        return None
    return a if (np.sort(a) == np.arange(n)).all() else None


PICTURE_TEXT = {
    "en": {"rotation": {"title": "Your rotation matrix at work",
                        "say": "The object turned with your rotation, as points @ rotation(angle), by 0, 45 and 90 degrees. Under each view, an arrow shows from above where the front of the picture points, with the camera at the bottom: with a positive angle it swings to the right.",
                        "none": "Your rotation stops with an error, takes too long, or gives something other than a matrix of 3 by 3 numbers, so nothing can be drawn yet."},
           "turn": {"title": "Your turn, from four sides",
                    "say": "Your turn on the 752 points of the object, by 0, 90, 180 and 270 degrees, each view drawn with the course's facing and draw_order.",
                    "none": "Your turn stops with an error, takes too long, or gives something other than an array of shape (752, 3), so nothing can be drawn yet."},
           "facing": {"title": "What the picture saw, and what was guessed",
                      "front": "from the front", "back": "turned around",
                      "say": "By your facing, {k} of the {f} triangles face the camera of the picture. Left, only those, seen from the front. Right, the object turned around, with the other {g} in blue: the picture never showed them, so TripoSR guessed them.",
                      "none": "Your facing stops with an error, takes too long, or gives something other than True or False for each of the 1,500 triangles, so nothing can be drawn yet."},
           "draw_order": {"title": "Every triangle, in your order",
                          "say": "Your draw_order at 0 and 90 degrees, with all 1,500 triangles drawn, the ones that face away too. In the right order, far to near, the near triangles cover the far ones.",
                          "none": "Your draw_order stops with an error, takes too long, or gives something other than an order of the 1,500 triangles, with every row number once, so nothing can be drawn yet."},
           "alt": {"rotation": "The toy lighthouse drawn three times, turned by your rotation matrix by 0, 45 and 90 degrees, with an arrow under each view for where its front points.",
                   "turn": "The toy lighthouse drawn four times, turned by your function by 0, 90, 180 and 270 degrees.",
                   "facing": "The toy lighthouse from the front with only the triangles your function says face the camera, and turned around with the other triangles in blue.",
                   "draw_order": "The toy lighthouse at 0 and 90 degrees with all its triangles drawn in the order your function gives."}},
    "nl": {"rotation": {"title": "Je rotatiematrix aan het werk",
                        "say": "Het object gedraaid met je rotation, als points @ rotation(angle), over 0, 45 en 90 graden. Onder elk aanzicht wijst een pijl van bovenaf aan waar de voorkant van het beeld naartoe wijst, met de camera onderaan: met een positieve hoek zwaait de pijl naar rechts.",
                        "none": "Je rotation stopt met een fout, duurt te lang, of geeft iets anders dan een matrix van 3 bij 3 getallen, en er is nog niets te tekenen."},
           "turn": {"title": "Je turn, van vier kanten",
                    "say": "Je turn op de 752 punten van het object, over 0, 90, 180 en 270 graden, elk aanzicht getekend met de facing en de draw_order van de course.",
                    "none": "Je turn stopt met een fout, duurt te lang, of geeft iets anders dan een array met shape (752, 3), en er is nog niets te tekenen."},
           "facing": {"title": "Wat het beeld zag, en wat gegokt is",
                      "front": "van voren", "back": "omgedraaid",
                      "say": "Volgens je facing staan {k} van de {f} driehoeken naar de camera van het beeld gekeerd. Links alleen deze driehoeken, van voren gezien. Rechts het object omgedraaid, met de andere {g} in het blauw: het beeld liet deze driehoeken nooit zien, en TripoSR gokte de achterkant.",
                      "none": "Je facing stopt met een fout, duurt te lang, of geeft iets anders dan True of False voor elk van de 1.500 driehoeken, en er is nog niets te tekenen."},
           "draw_order": {"title": "Elke driehoek, in jouw volgorde",
                          "say": "Je draw_order bij 0 en 90 graden, met alle 1.500 driehoeken getekend, ook de afgekeerde. In de goede volgorde (van ver naar dichtbij) bedekken de dichte driehoeken de verre.",
                          "none": "Je draw_order stopt met een fout, duurt te lang, of geeft iets anders dan een volgorde van de 1.500 driehoeken, met elk rijnummer één keer, en er is nog niets te tekenen."},
           "alt": {"rotation": "De speelgoedvuurtoren drie keer getekend, gedraaid met je rotatiematrix over 0, 45 en 90 graden, met onder elk aanzicht een pijl voor de richting van de voorkant.",
                   "turn": "De speelgoedvuurtoren vier keer getekend, gedraaid met je functie over 0, 90, 180 en 270 graden.",
                   "facing": "De speelgoedvuurtoren van voren met alleen de driehoeken naar de camera volgens je functie, en omgedraaid met de andere driehoeken in het blauw.",
                   "draw_order": "De speelgoedvuurtoren bij 0 en 90 graden met al de driehoeken getekend in de volgorde van je functie."}},
}


def _words(seen, name: str) -> tuple:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]
    return lang, w[name], w["alt"][name]


def _none(w: dict, alt: str) -> str:
    return yours.figure(w["title"], _note(w["none"], _LOSS_UI), alt=alt)


def rotation_picture(seen) -> str:
    lang, w, alt = _words(seen, "rotation")
    fn = _fn(seen)
    angles = (0, 45, 90)
    got = [_STOPPED if fn is None else _numbers(_call(lambda a=a: fn(a)), (3, 3)) for a in angles]
    if any(m is None or m is _STOPPED for m in got):
        return _none(w, alt)
    body, used = [], set()
    for k, (a, m) in enumerate(zip(angles, got)):
        x = 4 + k * 108
        paths_, u = view(POINTS @ m, FACES, x, 18, 102, 132)
        body.append(paths_group(paths_))
        used |= u
        body.append(_text(x + 51, 12, f"{a}°"))
        body.append(_arrow(m, x + 51, 168))
    return yours.figure(w["title"], svg(WIDTH, 186, alt, "".join(body), used) + _note(w["say"]), alt=alt)


def turn_picture(seen) -> str:
    lang, w, alt = _words(seen, "turn")
    fn = _fn(seen)
    got = [_STOPPED if fn is None else _numbers(_call(lambda a=a: fn(POINTS.copy(), a)), POINTS.shape) for a in SIDES]
    if any(p is None or p is _STOPPED for p in got):
        return _none(w, alt)
    body, used = [], set()
    for k, (a, p) in enumerate(zip(SIDES, got)):
        x = 3 + k * 81
        paths_, u = view(p, FACES, x, 18, 78, 112)
        body.append(paths_group(paths_))
        used |= u
        body.append(_text(x + 39, 12, f"{a}°"))
    return yours.figure(w["title"], svg(WIDTH, 134, alt, "".join(body), used) + _note(w["say"]), alt=alt)


def facing_picture(seen) -> str:
    lang, w, alt = _words(seen, "facing")
    fn = _fn(seen)
    mask = None if fn is None else _mask(_call(lambda: fn(POINTS.copy(), FACES.copy())), len(FACES))
    if mask is None:
        return _none(w, alt)
    behind = turn(POINTS, 180)
    front_paths, u1 = view(POINTS, FACES, 4, 20, 156, 176, front=mask)
    back_paths, u2 = view(behind, FACES, 170, 20, 156, 176, guessed=~mask)
    body = (paths_group(front_paths + back_paths) + _text(82, 13, w["front"]) + _text(248, 13, w["back"]))
    say = w["say"].format(k=number(int(mask.sum()), lang), f=number(len(FACES), lang), g=number(int((~mask).sum()), lang))
    return yours.figure(w["title"], svg(WIDTH, 200, alt, body, u1 | u2) + _note(say), alt=alt)


def draw_order_picture(seen) -> str:
    lang, w, alt = _words(seen, "draw_order")
    fn = _fn(seen)
    body, used = [], set()
    for k, a in enumerate((0, 90)):
        p = turn(POINTS, a)
        order = None if fn is None else _order(_call(lambda p=p: fn(p.copy(), FACES.copy())), len(FACES))
        if order is None:
            return _none(w, alt)
        x = 4 + k * 166
        paths_, u = view(p, FACES, x, 20, 156, 176, front=None, order=order)
        body.append(paths_group(paths_) + _text(x + 78, 13, f"{a}°"))
        used |= u
    return yours.figure(w["title"], svg(WIDTH, 200, alt, "".join(body), used) + _note(w["say"]), alt=alt)


# ======== the block where the learner turns the object ===============================================================

EXPLORE_TEXT = {
    "en": {"title": "The object from every side",
           "seen": "in the picture", "guessed": "guessed",
           "say": "Turned by {a} degrees: {k} triangles face you, and {g} of them, in blue, faced away from the camera of the picture. TripoSR made those up.",
           "none": "Turned by {a} degrees: {k} triangles face you, all of them seen in the picture.",
           "yours": "With your turn, facing and draw_order.",
           "some": "With your {mine}; the rest is the course's, until yours pass their checks.",
           "course": "With the course's turn, facing and draw_order, until yours pass their checks.",
           "and": " and ",
           "alt": "The toy lighthouse turned by the angle of the slider, with the triangles the picture showed in gray and the ones TripoSR guessed in blue, and an arrow seen from above for where its front points."},
    "nl": {"title": "Het object van elke kant",
           "seen": "in het beeld", "guessed": "gegokt",
           "say": "Gedraaid over {a} graden: {k} driehoeken staan naar je toe, en {g} daarvan, in het blauw, stonden van de camera van het beeld af. Die driehoeken verzon TripoSR.",
           "none": "Gedraaid over {a} graden: {k} driehoeken staan naar je toe, allemaal te zien in het beeld.",
           "yours": "Met je eigen turn, facing en draw_order.",
           "some": "Met je eigen {mine}; de rest is van de course, tot je eigen versies door de check komen.",
           "course": "Met de turn, facing en draw_order van de course, tot je eigen versies door de check komen.",
           "and": " en ",
           "alt": "De speelgoedvuurtoren gedraaid over de hoek van de slider, met de driehoeken uit het beeld in het grijs en de gegokte driehoeken in het blauw, en een pijl van bovenaf voor de richting van de voorkant."},
}

_LEARNER: dict = {}


def learner_fn(key: str, text):
    """The learner's function of an exercise, once it passes its check; else None. Kept per text."""
    if text is MISSING or not isinstance(text, str):
        return None
    if (key, text) not in _LEARNER:
        ex = EXERCISES[key]
        fn = None
        if ex.check(text).state == "correct":
            fn = check.run_code(text, dict(ex.names)).names.get(ex.function)
        if len(_LEARNER) > 32:
            _LEARNER.clear()
        _LEARNER[(key, text)] = fn if callable(fn) else None
    return _LEARNER[(key, text)]


def _try(fn, make, ok):
    """What the learner's function gives, when it works and passes `ok`; else None."""
    if fn is None:
        return None
    got = _call(lambda: make(fn))
    return ok(got)


def explore_html(angle, lang: str, turn_fn=None, facing_fn=None, order_fn=None) -> str:
    """The object turned by `angle`, with the learner's functions where they pass their checks and work: the
    triangles that face the camera, from far to near, the ones TripoSR guessed in blue."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    try:
        angle = int(angle)
    except (TypeError, ValueError):
        angle = 0
    n = len(FACES)
    points = _try(turn_fn, lambda f: f(POINTS.copy(), angle), lambda v: _numbers(v, POINTS.shape))
    mine = []
    if points is None:
        points = turn(POINTS, angle)
    else:
        mine.append("turn")
    guessed = _try(facing_fn, lambda f: f(POINTS.copy(), FACES.copy()), lambda v: _mask(v, n))
    front = _try(facing_fn, lambda f: f(points.copy(), FACES.copy()), lambda v: _mask(v, n))
    if guessed is None or front is None:
        guessed, front = GUESSED, facing(points, FACES)
    else:
        guessed = ~guessed
        mine.append("facing")
    order = _try(order_fn, lambda f: f(points.copy(), FACES.copy()), lambda v: _order(v, n))
    if order is None:
        order = draw_order(points, FACES)
    else:
        mine.append("draw_order")
    paths_, used = view(points, FACES, 20, 6, 190, 244, front=front, order=order, guessed=guessed)
    swatch = ('<rect x="236" y="{y}" width="14" height="14" rx="2" fill="color-mix(in srgb,var({t}) {s}%,var(--ea-page))" '
              'stroke="var(--ea-line)"/>')
    body = (paths_group(paths_) + swatch.format(y=40, t="--ea-ink", s=50) + _text(256, 52, w["seen"], anchor="start")
            + swatch.format(y=64, t="--ea-pred", s=70) + _text(256, 76, w["guessed"], anchor="start")
            + _arrow(rotation(angle), 262, 130))
    drawing = svg(WIDTH, 256, w["alt"], body, used)
    k, g = int(front.sum()), int((front & guessed).sum())
    say = (w["say"] if g else w["none"]).format(a=angle, k=number(k, lang), g=number(g, lang))
    others = [x for x in ("turn", "facing", "draw_order") if x not in mine]
    if not others:
        which = w["yours"]
    elif not mine:
        which = w["course"]
    else:
        which = w["some"].format(mine=w["and"].join(mine))
    return yours.figure(w["title"], drawing + _note(say) + _note(which), alt=w["alt"])


# ======== the exercises ================================================================================================

REQUIRED = ["rotation", "turn", "facing", "draw_order", "back", "tools"]


def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
    import ast
    try:
        tree = ast.parse(text_)
    except SyntaxError:
        return False
    return any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree))


_DOTS = Mistake("dots-left", matches=_dots_left,
                en="There is still a `...` in your code. Can you replace it with your own code?",
                nl="Er staat nog een `...` in je code. Kun je de `...` vervangen door je eigen code?")

_SAME_TEXTS = {
    "missing": {"en": "I cannot see the box. Run the cell with the box again.",
                "nl": "Ik zie het vak niet. Voer de cel met het vak opnieuw uit."},
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then starts with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}


# exercise 1: rotation
def _r(a: str = "np.radians(angle)", top: str = "c, 0.0, -s", bottom: str = "s, 0.0, c") -> str:
    """rotation as the box holds it, with this angle in radians, this top row and this bottom row."""
    return ("def rotation(angle):\n"
            f"    a = {a}\n"
            "    c, s = np.cos(a), np.sin(a)\n"
            f"    return np.array([[{top}],\n"
            "                     [0.0, 1.0, 0.0],\n"
            f"                     [{bottom}]])\n")


_R_START = _r("...", "..., 0.0, ...", "..., 0.0, ...")
_R = _r()
_R_DEGREES = _r("angle")
_R_OTHER = _r(top="c, 0.0, s", bottom="-s, 0.0, c")
_R_SWAPPED = _r(top="s, 0.0, -c", bottom="c, 0.0, s")
_R_NO_MINUS = _r(top="c, 0.0, s", bottom="s, 0.0, c")


# exercise 2: turn
def _t(body: str = "points @ rotation(angle)") -> str:
    return f"def turn(points, angle):\n    return {body}\n"


_T_START = _t("...")
_T = _t()
_T_FIRST = _t("rotation(angle) @ points")
_T_TIMES = _t("points * rotation(angle)")
_T_OTHER = _t("points @ rotation(-angle)")


def _matmul_error(e: BaseException) -> bool:
    return isinstance(e, ValueError) and "matmul" in str(e)


def _broadcast_error(e: BaseException) -> bool:
    return isinstance(e, ValueError) and "broadcast" in str(e)


# exercise 3: facing
def _f(normal: str = "np.cross(b - a, c - a)", back: str = "normal[:, 2] > 0") -> str:
    return ("def facing(points, faces):\n"
            "    a = points[faces[:, 0]]\n"
            "    b = points[faces[:, 1]]\n"
            "    c = points[faces[:, 2]]\n"
            f"    normal = {normal}\n"
            f"    return {back}\n")


_F_START = _f("...", "...")
_F = _f()
_F_BACK = _f(back="normal[:, 2] < 0")
_F_X = _f(back="normal[:, 0] > 0")
_F_ZERO = _f(back="normal[:, 2] >= 0")


# exercise 4: draw_order
def _o(depth: str = "corners[:, :, 2].mean(axis=1)", back: str = "np.argsort(depth)") -> str:
    return ("def draw_order(points, faces):\n"
            "    corners = points[faces]\n"
            f"    depth = {depth}\n"
            f"    return {back}\n")


_O_START = _o("...", "...")
_O = _o()
_O_NEAR = _o(back="np.argsort(depth)[::-1]")
_O_SORT = _o(back="np.sort(depth)")
_O_X = _o("corners[:, :, 0].mean(axis=1)")
_O_AXIS = _o("corners[:, :, 2].mean(axis=0)")
_O_MAX = _o("corners[:, :, 2].max(axis=1)")


EXERCISES = {
    "rotation": FunctionBox(
        name="rotation",
        function="rotation",
        start=_R_START,
        solution=_R,
        names={"np": np},
        show=show_numbers,
        visible=[(90,)],
        hidden=[(0,), (30,), (-45,), (180,)],
        first=[_DOTS],
        picture=rotation_picture,
        mistakes=[
            Mistake("degrees", wrong=_R_DEGREES,
                    en="`{call}` gives {got}: `np.cos` and `np.sin` read the angle as radians, so 90 is more than 14 full turns. Which function of NumPy makes radians of degrees?",
                    nl="`{call}` geeft {got}: `np.cos` en `np.sin` lezen de hoek als radialen, en 90 is dan meer dan 14 hele slagen. Welke functie van NumPy maakt radialen van graden?"),
            Mistake("other-way", wrong=_R_OTHER,
                    en="`{call}` gives {got}: a turn the other way, so the side that faced the camera moves to the left. The formula for the new x is c · x + s · z: in which row does the s of z belong, and with which sign?",
                    nl="`{call}` geeft {got}: een draai de andere kant op, en de kant naar de camera gaat naar links. De formule voor de nieuwe x is c · x + s · z: in welke rij hoort de s bij z, en met welk teken?"),
            Mistake("swapped", wrong=_R_SWAPPED,
                    en="`{call}` gives {got}: the matrix that leaves every point where it is. With `c` and `s` swapped, the matrix turns by 90 degrees minus the angle. Which of the two belongs on the diagonal, where it is 1 at 0 degrees?",
                    nl="`{call}` geeft {got}: de matrix waarbij elk punt blijft waar het is. Met `c` en `s` verwisseld draait de matrix over 90 graden min de hoek. Welke van de twee hoort op de diagonaal, waar de waarde bij 0 graden 1 is?"),
            Mistake("no-minus", wrong=_R_NO_MINUS,
                    en="`{call}` gives {got}: without a minus sign the matrix does not turn. At 90 degrees it swaps x and z, which makes a mirror image. The formula for the new z is c · z − s · x: where does that minus go?",
                    nl="`{call}` geeft {got}: zonder minteken draait de matrix niet. Bij 90 graden verwisselt de matrix x en z, en dat geeft een spiegelbeeld. De formule voor de nieuwe z is c · z − s · x: waar hoort het minteken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the five `...`: first `a`, the angle in radians, then the four numbers of the top row and the bottom row, each `c`, `s`, `-s`, or 0.",
                      "nl": "Vervang de vijf `...`: eerst `a`, de hoek in radialen, daarna de vier getallen van de bovenste en de onderste rij, elk `c`, `s`, `-s` of 0."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has a different number of names between its parentheses. Can you keep `rotation(angle)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `rotation(angle)` houden?"},
            "slow": {"en": "Your function is still not done after 2 seconds. Does it make one matrix and give it back?",
                     "nl": "Je functie is na 2 seconden nog niet klaar. Maakt je functie één matrix, en geeft je functie de matrix terug?"},
            "wrong": {"en": "`{call}` gives {got}, and the course's `rotation` gives {want}. Does each column hold the numbers of one formula: the new x, the new y and the new z?",
                      "nl": "`{call}` geeft {got}, en de `rotation` van de course geeft {want}. Bevat elke kolom de getallen van één formule: de nieuwe x, de nieuwe y en de nieuwe z?"},
            "almost": {"en": "Right for 90 degrees. But `{call}` gives {got}, and the course's `rotation` gives {want}. Does your function work for every angle it gets?",
                       "nl": "Goed voor 90 graden. Toch geeft `{call}` {got}, en de `rotation` van de course geeft {want}. Werkt je functie voor elke hoek?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return np.array(...)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return np.array(...)`?"},
            "correct": {"en": "Right in all {n} cases: at 90 degrees the new x is the old z and the new z is minus the old x, while y stays. The picture turns the object with your matrix.",
                        "nl": "Goed in alle {n} gevallen: bij 90 graden is de nieuwe x de oude z en de nieuwe z min de oude x, terwijl y blijft. De afbeelding draait het object met je matrix."},
        },
    ),
    "turn": FunctionBox(
        name="turn",
        function="turn",
        start=_T_START,
        solution=_T,
        names={"np": np, "rotation": rotation},
        show=show_numbers,
        visible=[(V_PYRAMID, 90)],
        hidden=[(V_POINTS, 30), (V_PYRAMID, 0), (V_PYRAMID, -90), (V_POINTS, 180)],
        first=[_DOTS],
        picture=turn_picture,
        mistakes=[
            Mistake("matrix-first", error=_matmul_error,
                    en="With `{call}`, your function stops with a `ValueError`: the matrix comes first, and (3, 3) @ (4, 3) does not fit, because 3 is not 4. With the points as rows, which of the two goes on the left of `@`?",
                    nl="Met `{call}` stopt je functie met een `ValueError`: de matrix staat voorop, en (3, 3) @ (4, 3) past niet, want 3 is geen 4. Welke van de twee hoort links van `@`, met de punten als rijen?"),
            Mistake("times", error=_broadcast_error,
                    en="With `{call}`, your function stops with a `ValueError`: `*` multiplies number by number, and arrays of shape (4, 3) and (3, 3) cannot be paired up that way. Which sign makes a matrix multiplication?",
                    nl="Met `{call}` stopt je functie met een `ValueError`: `*` vermenigvuldigt getal voor getal, en arrays met shape (4, 3) en (3, 3) passen zo niet op elkaar. Welk teken maakt een matrixvermenigvuldiging?"),
            Mistake("other-way", wrong=_T_OTHER,
                    en="`{call}` gives {got}: the points turned the other way, so the point at the front left went to the back. Does your function turn by `angle` itself?",
                    nl="`{call}` geeft {got}: de punten zijn de andere kant op gedraaid, en het punt linksvoor ging naar achteren. Draait je functie over `angle` zelf?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with every point turned at once: `points` with the matrix `rotation(angle)`, multiplied with `@`.",
                      "nl": "Vervang de `...` door alle punten tegelijk gedraaid: `points` met de matrix `rotation(angle)`, vermenigvuldigd met `@`."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `turn(points, angle)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `turn(points, angle)` houden?"},
            "slow": {"en": "Your function is still not done after 2 seconds. Does it turn all points with one `@`?",
                     "nl": "Je functie is na 2 seconden nog niet klaar. Draait je functie alle punten met één `@`?"},
            "wrong": {"en": "`{call}` gives {got}, and the course's `turn` gives {want}. Does every row of `points` meet the matrix `rotation(angle)` in one `@`?",
                      "nl": "`{call}` geeft {got}, en de `turn` van de course geeft {want}. Komt elke rij van `points` met één `@` samen met de matrix `rotation(angle)`?"},
            "almost": {"en": "Right for the pyramid at 90 degrees. But `{call}` gives {got}, and the course's `turn` gives {want}. Does your function use the points and the angle it gets?",
                       "nl": "Goed voor de piramide bij 90 graden. Toch geeft `{call}` {got}, en de `turn` van de course geeft {want}. Gebruikt je functie de punten en de hoek uit de aanroep?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases: one `@` turns all 752 points of the object, as (752, 3) @ (3, 3) gives (752, 3). The picture shows the object from four sides.",
                        "nl": "Goed in alle {n} gevallen: één `@` draait alle 752 punten van het object, want (752, 3) @ (3, 3) geeft (752, 3). De afbeelding laat het object van vier kanten zien."},
        },
    ),
    "facing": FunctionBox(
        name="facing",
        function="facing",
        start=_F_START,
        solution=_F,
        names={"np": np},
        show=show_mask,
        visible=[(V_PYRAMID, V_PYRAMID_FACES)],
        hidden=[(V_POINTS, V_FACES), (V_BACK, V_PYRAMID_FACES), (V_SIDE, V_FACES)],
        first=[_DOTS],
        picture=facing_picture,
        mistakes=[
            Mistake("back", wrong=_F_BACK,
                    en="`{call}` gives {got}: the triangles that face away, the opposite of what was asked. Either the normal points into the object, with the sides in the other order, or the comparison is turned around. Which sign does the z of the normal have when a triangle faces you?",
                    nl="`{call}` geeft {got}: de afgekeerde driehoeken, het omgekeerde van de vraag. Ofwel wijst de normaal het object in, met de zijden in de andere volgorde, ofwel staat de vergelijking andersom. Welk teken heeft de z van de normaal bij een driehoek naar je toe?"),
            Mistake("x", wrong=_F_X,
                    en="`{call}` gives {got}: the triangles whose normal points to the right. The camera looks along the z-axis; which column of `normal` holds z?",
                    nl="`{call}` geeft {got}: de driehoeken met een normaal naar rechts. De camera kijkt langs de z-as; welke kolom van `normal` bevat z?"),
            Mistake("zero", wrong=_F_ZERO,
                    en="`{call}` gives {got}: the bottom of the pyramid counts as facing you, and its normal points straight down, with a z of exactly 0. You see such a triangle edge-on, as a line. Which comparison leaves out a z of 0?",
                    nl="`{call}` geeft {got}: de onderkant van de piramide telt mee als naar je toe, en de normaal daarvan wijst recht naar beneden, met een z van precies 0. Zo'n driehoek zie je van de zijkant, als een streep. Welke vergelijking laat een z van 0 weg?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: first `normal`, the cross product of two sides of every triangle with `np.cross`, then what to give back: whether the z of each normal is above 0.",
                      "nl": "Vervang de twee `...`: eerst `normal`, het kruisproduct van twee zijden van elke driehoek met `np.cross`, daarna wat de functie teruggeeft: of de z van elke normaal boven 0 ligt."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `facing(points, faces)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `facing(points, faces)` houden?"},
            "slow": {"en": "Your function is still not done after 2 seconds. Does it handle all triangles at once, with arrays?",
                     "nl": "Je functie is na 2 seconden nog niet klaar. Werkt je functie met arrays, voor alle driehoeken tegelijk?"},
            "wrong": {"en": "`{call}` gives {got}, and the course's `facing` gives {want}. Is `normal` the cross product of `b - a` and `c - a`, and do you compare its z with 0?",
                      "nl": "`{call}` geeft {got}, en de `facing` van de course geeft {want}. Is `normal` het kruisproduct van `b - a` en `c - a`, en vergelijk je de z daarvan met 0?"},
            "almost": {"en": "Right for the pyramid. But `{call}` gives {got}, and the course's `facing` gives {want}. Does your function work for every mesh it gets?",
                       "nl": "Goed voor de piramide. Toch geeft `{call}` {got}, en de `facing` van de course geeft {want}. Werkt je functie voor elke mesh?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases: 772 of the 1,500 triangles face the camera of the picture, and the other 728 face away from it. The picture shows both halves.",
                        "nl": "Goed in alle {n} gevallen: 772 van de 1.500 driehoeken staan naar de camera van het beeld, en de andere 728 staan ervan af. De afbeelding laat beide helften zien."},
        },
    ),
    "draw_order": FunctionBox(
        name="draw_order",
        function="draw_order",
        start=_O_START,
        solution=_O,
        names={"np": np},
        show=show_order,
        visible=[(V_TURNED, V_PYRAMID_FACES)],
        hidden=[(V_POINTS, V_FACES), (V_SIDE, V_FACES)],
        first=[_DOTS],
        picture=draw_order_picture,
        mistakes=[
            Mistake("near-first", wrong=_O_NEAR,
                    en="`{call}` gives {got}: the nearest triangle first, so the far ones are drawn over it. A painter starts with what is far away; which way should `depth` go up?",
                    nl="`{call}` geeft {got}: de dichtste driehoek eerst, en de verre driehoeken komen eroverheen. Een schilder begint met wat ver weg is; welke kant op hoort `depth` op te lopen?"),
            Mistake("sorted", wrong=_O_SORT,
                    en="`{call}` gives {got}: the depths themselves, from low to high, not the row numbers of the triangles. Which function of NumPy gives the row numbers that would sort `depth`?",
                    nl="`{call}` geeft {got}: de dieptes zelf, van klein naar groot, niet de rijnummers van de driehoeken. Welke functie van NumPy geeft de rijnummers waarmee `depth` gesorteerd wordt?"),
            Mistake("x", wrong=_O_X,
                    en="`{call}` gives {got}: the triangles from left to right, by the x of their corners. Which coordinate says how far a corner is from the camera?",
                    nl="`{call}` geeft {got}: de driehoeken van links naar rechts, volgens de x van de hoekpunten. Welke coördinaat zegt hoe ver een hoekpunt van de camera is?"),
            Mistake("axis", wrong=_O_AXIS,
                    en="`{call}` gives {got}: three numbers, not one for every triangle. `axis=0` takes the mean over all triangles, one for each corner. Which axis of `corners[:, :, 2]` holds the three corners of a triangle?",
                    nl="`{call}` geeft {got}: drie getallen, niet één per driehoek. `axis=0` neemt het gemiddelde over alle driehoeken, één per hoekpunt. Welke as van `corners[:, :, 2]` bevat de drie hoekpunten van een driehoek?"),
            Mistake("max", wrong=_O_MAX,
                    en="`{call}` gives {got}: the triangles by their nearest corner. That is a rule too, but a long triangle with one corner close by then comes after everything. The course takes the middle of a triangle: which function of an array gives the mean?",
                    nl="`{call}` geeft {got}: de driehoeken volgens het dichtste hoekpunt. Dat is ook een regel, alleen komt een lange driehoek met één hoekpunt dichtbij dan na al het andere. De course neemt het midden van een driehoek: welke functie van een array geeft het gemiddelde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: first `depth`, the mean z of the three corners of every triangle, then the row numbers that sort `depth` from low to high, with `np.argsort`.",
                      "nl": "Vervang de twee `...`: eerst `depth`, de gemiddelde z van de drie hoekpunten van elke driehoek, daarna de rijnummers waarmee `depth` van klein naar groot gesorteerd wordt, met `np.argsort`."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `draw_order(points, faces)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `draw_order(points, faces)` houden?"},
            "slow": {"en": "Your function is still not done after 2 seconds. Does it sort all triangles at once, with `np.argsort`?",
                     "nl": "Je functie is na 2 seconden nog niet klaar. Sorteert je functie alle driehoeken tegelijk, met `np.argsort`?"},
            "wrong": {"en": "`{call}` gives {got}, and the course's `draw_order` gives {want}. Is `depth` the mean z of the corners of each triangle, and does the order run from low to high?",
                      "nl": "`{call}` geeft {got}, en de `draw_order` van de course geeft {want}. Is `depth` de gemiddelde z van de hoekpunten van elke driehoek, en loopt de volgorde van klein naar groot?"},
            "almost": {"en": "Right for the turned pyramid. But `{call}` gives {got}, and the course's `draw_order` gives {want}. Does your function work for every mesh it gets?",
                       "nl": "Goed voor de gedraaide piramide. Toch geeft `{call}` {got}, en de `draw_order` van de course geeft {want}. Werkt je functie voor elke mesh?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases: triangle 1 of the turned pyramid is the farthest, triangle 0 the nearest. The picture draws all 1,500 triangles of the object in your order, so the near ones cover the far ones.",
                        "nl": "Goed in alle {n} gevallen: driehoek 1 van de gedraaide piramide ligt het verst weg, driehoek 0 het dichtst bij. De afbeelding tekent alle 1.500 driehoeken van het object in jouw volgorde, en de dichte driehoeken bedekken de verre."},
        },
    ),
}

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("rotation", _R_START, "empty", None),
    ("rotation", _R, "correct", None),
    ("rotation", _r(top="c, 0.0, ...", bottom="s, 0.0, c"), "wrong", "dots-left"),
    ("rotation", _R_DEGREES, "wrong", "degrees"),
    ("rotation", _R_OTHER, "wrong", "other-way"),
    ("rotation", _R_SWAPPED, "wrong", "swapped"),
    ("rotation", _R_NO_MINUS, "wrong", "no-minus"),
    ("rotation", _R.replace("    return np.array", "    m = np.array"), "wrong", "no-return"),
    # other right answers: degrees to radians by hand, and np.deg2rad
    ("rotation", _r("angle * np.pi / 180"), "correct", None),
    ("rotation", _r("np.deg2rad(angle)"), "correct", None),
    ("turn", _T_START, "empty", None),
    ("turn", _T, "correct", None),
    ("turn", _T_FIRST, "error", "matrix-first"),
    ("turn", _T_TIMES, "error", "times"),
    ("turn", _T_OTHER, "wrong", "other-way"),
    ("turn", _t("points @ rotation(angle).T"), "wrong", "other-way"),
    ("turn", "def turn(points, angle):\n    points @ rotation(angle)\n", "wrong", "no-return"),
    # other right answers: np.dot and np.matmul
    ("turn", _t("np.dot(points, rotation(angle))"), "correct", None),
    ("turn", _t("np.matmul(points, rotation(angle))"), "correct", None),
    ("facing", _F_START, "empty", None),
    ("facing", _F, "correct", None),
    ("facing", _f(back="..."), "wrong", "dots-left"),
    ("facing", _F_BACK, "wrong", "back"),
    ("facing", _f("np.cross(c - a, b - a)"), "wrong", "back"),
    ("facing", _F_X, "wrong", "x"),
    ("facing", _F_ZERO, "wrong", "zero"),
    ("facing", _F.replace("    return normal", "    normal"), "wrong", "no-return"),
    # other right answers: the sides from another corner, and the z of the cross product by hand
    ("facing", _f("np.cross(c - b, a - b)"), "correct", None),
    ("facing", _f("(b - a)[:, 0] * (c - a)[:, 1] - (b - a)[:, 1] * (c - a)[:, 0]", "normal > 0"), "correct", None),
    ("draw_order", _O_START, "empty", None),
    ("draw_order", _O, "correct", None),
    ("draw_order", _o(back="..."), "wrong", "dots-left"),
    ("draw_order", _O_NEAR, "wrong", "near-first"),
    ("draw_order", _O_SORT, "wrong", "sorted"),
    ("draw_order", _O_X, "wrong", "x"),
    ("draw_order", _O_AXIS, "wrong", "axis"),
    ("draw_order", _O_MAX, "wrong", "max"),
    ("draw_order", _O.replace("    return np.argsort", "    np.argsort"), "wrong", "no-return"),
    # other right answers: the sum of the three z's, and a sorted list of row numbers
    ("draw_order", _o("corners[:, :, 2].sum(axis=1)"), "correct", None),
    ("draw_order", _o(back="sorted(range(len(depth)), key=lambda i: depth[i])"), "correct", None),
]
