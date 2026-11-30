# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-attention-limits: blinked says whether a second target in a fast stream falls in the
attentional blink, 200 to 500 milliseconds after the first, and changed lists the places where two scenes differ.

Sources, read for this lesson:
- Daniel Simons, a chapter on inattentional blindness in an open textbook
  (opentext.ku.edu/teams/chapter/inattentional-blindness): inattentional blindness is "the surprising failure to
  notice an unexpected object or event when attention is focused on something else"; "Christopher Chabris and I
  revisited them in the late 1990s (Simons & Chabris, 1999)."; "Fully half the observers missed the gorilla when
  counting passes by the team in white."; "a minor delay in noticing something unexpected can mean the difference
  between a fender-bender and a lethal collision."; "Drivers simply do not notice how distracted they are when they
  are talking on a phone."; "Looking is not the same as seeing."
- Siri Carpenter, APA Monitor, April 2001 (apa.org/monitor/apr01/blindness): "we can miss even the most conspicuous
  events."; "In 1999, Harvard University psychologists Daniel Simons, PhD, and Christopher Chabris, PhD, extended Mack
  and Rock's results"; they "instructed participants to count how many times a basketball passed between members of
  one team, ignoring the other team."; the gorilla "stopped to face the camera, thumped its chest and walked off the
  screen--spending a total of nine seconds on screen."; "half of the observers failed to notice a person wearing a
  gorilla suit."; "people often fail to detect change in their visual field, as long as the change occurs during an
  eye movement or when people's view is otherwise interrupted."; "practically, for human performance in areas such as
  aviation and driving."
- Ronald A. Rensink, J. Kevin O'Regan and James J. Clark, "To See or Not to See: The Need for Attention to Perceive
  Changes in Scenes", Psychological Science 8 (1997), 368-373, abstract: "when brief blank fields are placed between
  alternating displays of an original and a modified scene, a striking failure of perception is induced";
  "identification of changes becomes extremely difficult, even when changes are large and made repeatedly.";
  "results also indicate that attention is required to perceive change."
- English Wikipedia, "Attentional blink": "people struggle to notice a second visual target in a rapid sequence" "if
  it appears 200 to 500 milliseconds after the first"; "The term attentional blink was first used in 1992, although
  the phenomenon was probably known before."; "The AB is typically measured by using rapid serial visual presentation
  (RSVP) tasks."
- Raymond, Shapiro and Arnell, "Temporary Suppression of Visual Processing in an RSVP Task: An Attentional Blink?",
  Journal of Experimental Psychology: Human Perception and Performance 18 (1992), 849-860: "probes are poorly
  detected when they are presented during a 270-ms interval beginning 180 ms after the target."; "Probes presented
  immediately after the target or later in the RSVP stream are accurately detected."; "It is as if the perceptual
  and attentional mechanisms blink."; items shown at a rate "from 6 to about 20 items/s."

The window of 200 to 500 milliseconds in blinked is a model with the numbers of the English Wikipedia, not a law; the
scenes of shapes and the stream of the worked example are made up for this lesson. Every value a learner's code gives
back is shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-attention-limits"
LANGS = ("en", "nl")


# ======== the course's numbers ============================================================================================

class Scene(list):
    """A scene of the course with a name, so that a check shows `changed(BEFORE, AFTER)` and not all its rows."""

    def __init__(self, name: str, rows: list):
        super().__init__(rows)
        self.name = name

    def __repr__(self) -> str:
        return self.name

    def __deepcopy__(self, memo) -> "Scene":
        return Scene(self.name, list(self))


# a made-up scene of shapes in three rows of five places: "o" a circle, "s" a square, "t" a triangle, "." nothing
BEFORE = Scene("BEFORE", ["o.st.", "s.o.t", ".to.s"])
# the same scene with four changes: a square and a triangle swap places, a circle becomes a square, a circle is gone
AFTER = Scene("AFTER", ["o.ts.", "s.s.t", ".t..s"])
SHAPES = {"o": "circle", "s": "square", "t": "triangle", ".": "nothing"}
GAPS = list(range(0, 801, 50))   # the gaps of the picture of blinked, in milliseconds


def blinked(gap):
    """True when a second target that comes gap milliseconds after the first falls in the attentional blink: from 200
    up to and including 500 milliseconds, the window of the English Wikipedia."""
    return gap >= 200 and gap <= 500


def changed(before, after):
    """The places [row, column] where the scene after holds a different shape from the scene before."""
    out = []
    for r in range(len(before)):
        for c in range(len(before[r])):
            if before[r][c] != after[r][c]:
                out.append([r, c])
    return out


def numbers() -> dict:
    """The numbers the text and the tests use."""
    ms_per_item = 100
    gap = (6 - 3) * ms_per_item
    return {
        "example": (gap, gap >= 200),
        "items_per_second": 1000 / ms_per_item,
        "blink": [blinked(g) for g in GAPS],
        "changes": changed(BEFORE, AFTER),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_MONO = "var(--ea-font-code)"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", font: str = "") -> str:
    family = f"font-family:{font};" if font else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{family}font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "", rx: float = 3) -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{rx:.0f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)", width: float = 1.2,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


IDEA_TEXT = {
    "en": {
        "panels": ["inattentional blindness", "change blindness", "attentional blink"],
        "window": "200 to 500 ms",
        "alt": "Three small figures of the limits of attention. Inattentional blindness: solid dots pass to each other "
               "between hollow dots, while a star crosses the middle along a line. Change blindness: a scene of three "
               "shapes, then an empty frame, then the same scene with the square turned into a triangle. Attentional "
               "blink: a stream of items along a time line, with a first target T1 and a second target T2 that comes "
               "300 ms later, inside a bracket from 200 to 500 ms after T1.",
    },
    "nl": {
        "panels": ["inattentional blindness", "change blindness", "attentional blink"],
        "window": "200 tot 500 ms",
        "alt": "Drie kleine figuren van de grenzen van aandacht. Inattentional blindness: gevulde stippen spelen "
               "elkaar de bal toe tussen open stippen, en een ster steekt langs een lijn het midden over. Change "
               "blindness: een beeld met drie vormen, dan een leeg kader, dan hetzelfde beeld met het vierkant "
               "veranderd in een driehoek. Attentional blink: een stroom van items langs een tijdlijn, met een eerste "
               "doel T1 en een tweede doel T2 dat 300 ms later komt, binnen een haak van 200 tot 500 ms na T1.",
    },
}


def _dot(x: float, y: float, r: float, solid: bool = True) -> str:
    style = "fill:var(--ea-ink)" if solid else "fill:none;stroke:var(--ea-ink);stroke-width:1.2"
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="{style}"/>'


def _poly(points: list, solid: bool = True) -> str:
    style = "fill:var(--ea-ink)" if solid else "fill:none;stroke:var(--ea-ink);stroke-width:1.2"
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" style="{style}"/>'


def _star(x: float, y: float, r: float) -> str:
    points = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        rr = r if k % 2 == 0 else r * 0.45
        points.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    return _poly(points)


def _shape(kind: str, x: float, y: float, r: float = 3.6) -> str:
    """A shape of a scene with its middle at (x, y): o a circle, s a square, t a triangle, . nothing."""
    if kind == "o":
        return _dot(x, y, r, solid=False)
    if kind == "s":
        return _rect(x - r, y - r, 2 * r, 2 * r, "none", "var(--ea-ink)", rx=0)
    if kind == "t":
        return _poly([(x, y - r * 1.1), (x + r * 1.1, y + r * 0.9), (x - r * 1.1, y + r * 0.9)], solid=False)
    return ""


def _arrow(x1: float, x2: float, y: float) -> str:
    return _line(x1, y, x2 - 3, y, "var(--ea-ink-2)", 1) + _poly([(x2, y), (x2 - 3.5, y - 2.2), (x2 - 3.5, y + 2.2)])


def idea_picture(lang: str) -> str:
    """Three panels in ink: inattentional blindness, change blindness and the attentional blink."""
    w = IDEA_TEXT[_lang(lang)]
    parts = []
    for i, name in enumerate(w["panels"]):
        x0 = 4 + i * 108
        parts.append(_rect(x0, 6, 102, 76, "none", "var(--ea-line)", rx=4))
        parts.append(_t(x0 + 51, 96, name, 7.5, 600, "var(--ea-ink-2)", "middle"))
        if i == 0:
            team = [(x0 + 18, 24), (x0 + 84, 30), (x0 + 30, 66)]
            for k in range(3):
                parts.append(_line(*team[k], *team[(k + 1) % 3], "var(--ea-ink-3)", 0.9))
            for x, y in team:
                parts.append(_dot(x, y, 4.2))
            for x, y in ((x0 + 52, 20), (x0 + 16, 46), (x0 + 80, 62)):
                parts.append(_dot(x, y, 4.2, solid=False))
            parts.append(_line(x0 + 8, 52, x0 + 94, 40, "var(--ea-ink-2)", 0.9))
            parts.append(_star(x0 + 56, 45.6, 6.5))
        elif i == 1:
            scenes = ("ost", "", "ott")
            for k, scene in enumerate(scenes):
                fx = x0 + 6 + k * 33
                parts.append(_rect(fx, 22, 24, 40, "none", "var(--ea-ink-2)", rx=2))
                for j, kind in enumerate(scene):
                    parts.append(_shape(kind, fx + 12, 30 + j * 12))
                if k < 2:
                    parts.append(_arrow(fx + 25, fx + 32, 42))
        else:
            y, t0, scale = 52, x0 + 12, 0.1   # 0.1 pixel per millisecond
            parts.append(_line(x0 + 6, y, x0 + 96, y, "var(--ea-ink-2)", 1))
            for k in range(9):
                parts.append(_line(t0 + k * 10, y - 3, t0 + k * 10, y + 3, "var(--ea-ink-3)", 1))
            parts.append(_rect(t0 - 2.5, y - 12, 5, 12, "var(--ea-ink)", rx=1))
            parts.append(_rect(t0 + 300 * scale - 2.5, y - 12, 5, 12, "none", "var(--ea-ink)", rx=1))
            parts.append(_t(t0, y + 13, "T1", 7, 600, "var(--ea-ink)", "middle"))
            parts.append(_t(t0 + 300 * scale, y + 13, "T2", 7, 600, "var(--ea-ink)", "middle"))
            a, b = t0 + 200 * scale, t0 + 500 * scale
            parts.append(_line(a, y - 20, b, y - 20, "var(--ea-ink)", 1))
            parts.append(_line(a, y - 20, a, y - 16, "var(--ea-ink)", 1))
            parts.append(_line(b, y - 20, b, y - 16, "var(--ea-ink)", 1))
            parts.append(_t((a + b) / 2, y - 25, w["window"], 6.5, 400, "var(--ea-ink-2)", "middle"))
    return _svg(102, w["alt"], parts)
_STOPPED = object()   # what _call gives for a function that stopped with an error
PICTURE_SECONDS = 3   # what the learner's function gets for each picture


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make_):
    """make_() within a time limit; _STOPPED when it stops with an error or runs out of time."""
    try:
        return check.with_time_limit(make_, PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


YOURS_TEXT = {
    "en": {
        "blinked": {
            "title": "Your blinked() along 800 milliseconds",
            "intro": "A second target at every 50 ms from 0 to 800 ms after the first, T1. A filled dot is a target your `blinked` says is missed, an open ring one it says is seen.",
            "none": "Once your `blinked` gives back `True` or `False` for every gap, its answers appear here.",
            "right": "Right: the targets from 200 up to and including 500 ms after T1 fall in the blink, and the ones earlier and later are seen. What does the model say about a target 100 ms after T1?",
            "off": "Some answers differ from the course's, marked with a dashed box. Does your test hold from 200 up to and including 500 ms, and nowhere else?",
        },
        "changed": {
            "title": "Your changed() of two scenes",
            "intro": "The made-up scenes `BEFORE` and `AFTER`: shapes in three rows of five places. A box marks each place your `changed` lists, in both scenes.",
            "none": "Once your `changed` gives back a list of places [row, column] in the scenes, the places appear here.",
            "right": "Right: your function finds all four changes, the two shapes that swapped places too, by comparing every place. How long does it take you to find them by eye?",
            "off": "Some places differ from the course's, marked with a dashed box. Does your `if` compare the shape at one place in `before` with the shape at the same place in `after`?",
        },
        "missed": "missed",
        "seen": "seen",
        "count_missed": "missed: {n} of {total}",
        "count": "changes: {n}",
        "axis": "ms after T1",
        "alt_blinked": "blinked for 0 to 800 ms in steps of 50: {values}",
        "alt_changed": "changed(BEFORE, AFTER): {places}",
    },
    "nl": {
        "blinked": {
            "title": "Je blinked() langs 800 milliseconden",
            "intro": "Een tweede doel om de 50 ms, van 0 tot 800 ms na het eerste doel, T1. Een gevulde stip is een doel dat je `blinked` gemist noemt, een open ring een doel dat je functie gezien noemt.",
            "none": "Zodra je `blinked` voor elke tussentijd `True` of `False` teruggeeft, verschijnen hier de antwoorden.",
            "right": "Goed: de doelen van 200 tot en met 500 ms na T1 vallen in de blink, en de doelen eerder en later worden gezien. Wat zegt het model over een doel 100 ms na T1?",
            "off": "Sommige antwoorden wijken af van de course; daar staat een gestippeld kader. Geldt je test van 200 tot en met 500 ms, en nergens anders?",
        },
        "changed": {
            "title": "Je changed() van twee beelden",
            "intro": "De verzonnen beelden `BEFORE` en `AFTER`: vormen in drie rijen van vijf plekken. Een kader markeert elke plek die je `changed` noemt, in beide beelden.",
            "none": "Zodra je `changed` een lijst plekken [rij, kolom] in de beelden teruggeeft, verschijnen hier de plekken.",
            "right": "Goed: je functie vindt alle vier de veranderingen, ook waar twee vormen van plek wisselden, door elke plek te vergelijken. Hoe lang doe je er zelf over met het blote oog?",
            "off": "Sommige plekken wijken af van de course; daar staat een gestippeld kader. Vergelijkt je `if` de vorm op een plek in `before` met de vorm op dezelfde plek in `after`?",
        },
        "missed": "gemist",
        "seen": "gezien",
        "count_missed": "gemist: {n} van {total}",
        "count": "veranderingen: {n}",
        "axis": "ms na T1",
        "alt_blinked": "blinked voor 0 tot 800 ms in stappen van 50: {values}",
        "alt_changed": "changed(BEFORE, AFTER): {places}",
    },
}


def _marker(x: float, y: float, missed: bool) -> str:
    style = "fill:var(--ea-pred)" if missed else "fill:none;stroke:var(--ea-pred);stroke-width:1.4"
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" style="{style}"/>'


def _bx(gap: float) -> float:
    return 20 + gap * 0.36


def blinked_svg(got: dict, lang: str) -> tuple:
    """A marker per gap from 0 to 800 ms: filled where the learner's blinked says missed, a ring where it says seen;
    a dashed box where the course says otherwise."""
    words_ = YOURS_TEXT[lang]
    parts, y = [], 40
    parts.append(_marker(8, 12, True) + _t(16, 15, words_["missed"], 7, 400, "var(--ea-ink-2)"))
    parts.append(_marker(66, 12, False) + _t(74, 15, words_["seen"], 7, 400, "var(--ea-ink-2)"))
    off = [g for g in GAPS if got[g] != blinked(g)]
    for g in GAPS:
        if g in off:
            parts.append(_rect(_bx(g) - 7.5, y - 7.5, 15, 15, "none", "var(--ea-ink-3)", "2 1.5", 2))
        parts.append(_marker(_bx(g), y, got[g]))
    parts.append(_line(_bx(0), y + 14, _bx(800), y + 14, "var(--ea-ink-3)", 1))
    for g in range(0, 801, 200):
        parts.append(_line(_bx(g), y + 12, _bx(g), y + 16, "var(--ea-ink-3)", 1))
        parts.append(_t(_bx(g), y + 25, str(g), 6.5, 400, "var(--ea-ink-2)", "middle"))
    parts.append(_t(_bx(400), y + 35, words_["axis"], 6.5, 400, "var(--ea-ink-2)", "middle"))
    n = sum(1 for g in GAPS if got[g])
    color = "var(--ea-loss-text)" if off else "var(--ea-pred)"
    parts.append(_t(326, 15, words_["count_missed"].format(n=n, total=len(GAPS)), 7.5, 700, color, "end"))
    values = ", ".join(f"{g}: {got[g]}" for g in GAPS)
    return _svg(82, words_["alt_blinked"].format(values=values), parts), bool(off)


def _places(value) -> set:
    """The places [row, column] the learner's changed gives back, as a set of pairs; a ValueError when value is not a
    list of places inside the scenes."""
    if type(value) is not list:
        raise ValueError("not a list")
    out = set()
    for place in value:
        if type(place) not in (list, tuple) or len(place) != 2 or not all(type(v) is int for v in place):
            raise ValueError("not a place [row, column]")
        if not (0 <= place[0] < len(BEFORE) and 0 <= place[1] < len(BEFORE[place[0]])):
            raise ValueError("not a place inside the scene")
        out.add((place[0], place[1]))
    return out


_CELL = 22.0   # pixels per place of a scene


def changed_svg(got: list, lang: str) -> tuple:
    """BEFORE and AFTER side by side, with a box in the learner's color on every place it lists; a dashed box where
    the course says otherwise."""
    words_ = YOURS_TEXT[lang]
    mine, course = _places(got), {(r, c) for r, c in changed(BEFORE, AFTER)}
    parts = []
    for k, scene in enumerate((BEFORE, AFTER)):
        x0, y0 = 26 + k * 156, 24
        parts.append(_t(x0, y0 - 8, scene.name, 7, 600, "var(--ea-ink-2)", "start", _MONO))
        parts.append(_rect(x0 - 3, y0 - 3, 5 * _CELL + 6, 3 * _CELL + 6, "none", "var(--ea-line)", rx=3))
        for r, row in enumerate(scene):
            for c, kind in enumerate(row):
                x, y = x0 + c * _CELL, y0 + r * _CELL
                if (r, c) in mine ^ course:
                    parts.append(_rect(x - 0.5, y - 0.5, _CELL + 1, _CELL + 1, "none", "var(--ea-ink-3)", "2 1.5", 3))
                if (r, c) in mine:
                    parts.append(f'<rect x="{x + 2:.1f}" y="{y + 2:.1f}" width="{_CELL - 4:.1f}" '
                                 f'height="{_CELL - 4:.1f}" rx="3" style="fill:var(--ea-pred);fill-opacity:0.14;'
                                 f'stroke:var(--ea-pred);stroke-width:1.2"/>')
                parts.append(_shape(kind, x + _CELL / 2, y + _CELL / 2, 5))
    color = "var(--ea-loss-text)" if mine != course else "var(--ea-pred)"
    parts.append(_t(326, 16, words_["count"].format(n=len(mine)), 7.5, 700, color, "end"))
    places = html.escape(repr(sorted([list(p) for p in mine])))
    return _svg(100, words_["alt_changed"].format(places=places), parts), mine != course


def blinked_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["blinked"]
    fn = _fn(seen)

    def run_():
        out = {}
        for g in GAPS:
            value = fn(g)
            if type(value) is not bool:
                raise ValueError("not True or False")
            out[g] = value
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = blinked_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def changed_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["changed"]
    fn = _fn(seen)

    def run_():
        value = fn(copy.deepcopy(BEFORE), copy.deepcopy(AFTER))
        _places(value)
        return copy.deepcopy(value)

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = changed_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])
def _dots_left(got, text_) -> bool:
    """A `...` of the start code left in the box: an Ellipsis in the code, not three dots inside a string."""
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
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# ======== the exercises ===================================================================================================

# exercise 1: blinked
def _bg(fill: str) -> str:
    return f"def blinked(gap):\n    return {fill}\n"


_B_START = _bg("...")
_B = _bg("gap >= 200 and gap <= 500")
_B_LATE = _bg("gap >= 200")
_B_EARLY = _bg("gap <= 500")
_B_SECONDS = _bg("gap >= 0.2 and gap <= 0.5")
_B_FLIPPED = _bg("gap < 200 or gap > 500")
_B_EDGES = _bg("gap > 200 and gap < 500")

# exercise 2: changed
_C_HEAD = ("def changed(before, after):\n"
           "    out = []\n"
           "    for r in range(len(before)):\n"
           "        for c in range(len(before[r])):\n")
_C_END = ("                out.append([r, c])\n"
          "    return out\n")


def _cg(fill: str) -> str:
    return _C_HEAD + f"            if {fill}:\n" + _C_END


_C_START = _cg("...")
_C = _cg("before[r][c] != after[r][c]")
_C_SAME = _cg("before[r][c] == after[r][c]")
_C_ROW = _cg("before[r] != after[r]")
_C_BEFORE = _cg('before[r][c] != "."')
_C_IN_ROW = _cg("before[r][c] not in after[r]")

EXERCISES = {
    "blinked": FunctionBox(
        name="blinked",
        function="blinked",
        start=_B_START,
        solution=_B,
        visible=[(100,), (300,), (700,)],
        hidden=[(200,), (500,), (199,), (501,), (0,), (450.5,), (1000,), (250,), (180,)],
        python_values=True,
        first=[_DOTS],
        picture=blinked_picture,
        mistakes=[
            Mistake("late", wrong=_B_LATE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function says every target from 200 ms on is missed, but the blink ends, and later targets are seen again. Up to how many milliseconds after the first target does the window run?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zegt dat elk doel vanaf 200 ms gemist wordt, terwijl de blink ophoudt en latere doelen weer gezien worden. Tot hoeveel milliseconden na het eerste doel loopt het venster?"),
            Mistake("early", wrong=_B_EARLY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function says a target right after the first one is missed, but in the 1992 study, a target immediately after the first was seen. From how many milliseconds on does the window start?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie zegt dat een doel vlak na het eerste doel gemist wordt, maar in het onderzoek uit 1992 werd een doel direct na het eerste doel gezien. Vanaf hoeveel milliseconden begint het venster?"),
            Mistake("seconds", wrong=_B_SECONDS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `gap` is in milliseconds, and your test uses seconds. How many milliseconds are 0.2 seconds?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `gap` is in milliseconden, en je test gebruikt seconden. Hoeveel milliseconden zijn 0,2 seconden?"),
            Mistake("flipped", wrong=_B_FLIPPED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives `True` where a target is seen and `False` where it is missed. What should `blinked` give for a target inside the window?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft `True` waar een doel gezien wordt en `False` waar een doel gemist wordt. Wat hoort `blinked` te geven voor een doel binnen het venster?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a target in the blink: `gap` is at least 200 and at most 500.",
                      "nl": "Vervang de `...` door de test voor een doel in de blink: `gap` is minstens 200 en hoogstens 500."},
            "arguments": {"en": "The check calls `{call}`, with one gap in milliseconds, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(gap)`?",
                          "nl": "De check roept `{call}` aan, met één tussentijd in milliseconden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(gap)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give `True` exactly when `gap` is from 200 up to and including 500?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie `True` precies wanneer `gap` van 200 tot en met 500 is?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`: the window runs from 200 up to and including 500 ms. Does your test hold at its two edges?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: het venster loopt van 200 tot en met 500 ms. Klopt je test ook op de twee randen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does its line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which targets does your model say are missed?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke doelen noemt je model gemist?"},
        },
    ),
    "changed": FunctionBox(
        name="changed",
        function="changed",
        start=_C_START,
        solution=_C,
        visible=[(["os", "t."], ["os", "tt"]), (["ot"], ["ot"]), (["o.", ".s"], ["s.", ".o"])],
        hidden=[(BEFORE, AFTER), (AFTER, BEFORE), (["os"], ["so"]), (["t.", "..", ".s"], ["t.", "o.", ".s"]),
                (["sss"], ["sts"]), ([""], [""]), (["o"], ["."])],
        python_values=True,
        first=[_DOTS],
        picture=changed_picture,
        mistakes=[
            Mistake("same", wrong=_C_SAME,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function lists the places where nothing changed. Which comparison is true where two shapes differ?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie noemt de plekken waar niets veranderde. Welke vergelijking is waar waar twee vormen verschillen?"),
            Mistake("row", wrong=_C_ROW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `if` compares whole rows, so every place in a row with a change counts as changed. How do you get the shape at one place, row `r` and column `c`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `if` vergelijkt hele rijen, dus telt elke plek in een rij met een verandering als veranderd. Hoe krijg je de vorm op één plek, rij `r` en kolom `c`?"),
            Mistake("before", wrong=_C_BEFORE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `if` looks only at `before`, so every place with a shape counts as changed. What does the shape at the same place in `after` say?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `if` kijkt alleen naar `before`, dus telt elke plek met een vorm als veranderd. Wat zegt de vorm op dezelfde plek in `after`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a change: the shape at row `r` and column `c` of `before` differs from the shape at the same place in `after`.",
                      "nl": "Vervang de `...` door de test voor een verandering: de vorm op rij `r` en kolom `c` van `before` verschilt van de vorm op dezelfde plek in `after`."},
            "arguments": {"en": "The check calls `{call}`, with two scenes, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(before, after)`?",
                          "nl": "De check roept `{call}` aan, met twee beelden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(before, after)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `if` list a place exactly when the shapes at that place in the two scenes differ?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Noemt je `if` een plek precies wanneer de twee beelden op dezelfde plek verschillende vormen hebben?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`: when two shapes swap places, both are still in the row, yet both places have changed. Do you compare place by place?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: als twee vormen van plek wisselen, staan beide vormen nog in de rij, en toch zijn beide plekken veranderd. Vergelijk je plek voor plek?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return out`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return out`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which change would you spot last by eye?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke verandering zou je met het blote oog als laatste zien?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["blinked", "changed", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("blinked", _B_START, "empty", None),
    ("blinked", "", "empty", None),
    ("blinked", _B, "correct", None),
    ("blinked", _bg("200 <= gap <= 500"), "correct", None),
    ("blinked", _bg("gap <= 500 and gap >= 200"), "correct", None),
    ("blinked", _B_LATE, "wrong", "late"),
    ("blinked", _B_EARLY, "wrong", "early"),
    ("blinked", _B_SECONDS, "wrong", "seconds"),
    ("blinked", _B_FLIPPED, "wrong", "flipped"),
    ("blinked", _B_EDGES, "almost", None),
    ("blinked", _bg("gap >= 100 and gap <= 500"), "wrong", None),
    ("blinked", _bg("gpa >= 200 and gap <= 500"), "error", None),
    ("blinked", _B.replace("def blinked(gap):", "def blinked(gap, first):"), "error", "arguments"),
    ("blinked", _B.replace("    return gap", "    if gap < -1:\n        return gap"), "wrong", "unreached"),
    ("blinked", _B.replace("    return gap", "    result = gap"), "wrong", "no-return"),
    ("blinked", _B.replace("    return gap >= 200 and gap <= 500", "    print(gap >= 200 and gap <= 500)"), "wrong",
     "prints"),
    ("blinked", _B.replace("    return gap", "    extra = ...\n    return gap"), "wrong", "dots-left"),
    ("blinked", "x = 1\n", "wrong", "no-function"),
    ("changed", _C_START, "empty", None),
    ("changed", "", "empty", None),
    ("changed", _C, "correct", None),
    ("changed", _cg("after[r][c] != before[r][c]"), "correct", None),
    ("changed", _cg("not before[r][c] == after[r][c]"), "correct", None),
    ("changed", _C_SAME, "wrong", "same"),
    ("changed", _C_ROW, "wrong", "row"),
    ("changed", _C_BEFORE, "wrong", "before"),
    ("changed", _C_IN_ROW, "almost", None),
    ("changed", _cg('after[r][c] != "."'), "wrong", None),
    ("changed", _cg("before[r][c] != aftr[r][c]"), "error", None),
    ("changed", _C.replace("def changed(before, after):", "def changed(before):"), "error", "arguments"),
    ("changed", _C.replace("    return out\n", "    if len(before) < 0:\n        return out\n"), "wrong", "unreached"),
    ("changed", _C.replace("    return out\n", "    result = out\n"), "wrong", "no-return"),
    ("changed", _C.replace("    return out\n", "    print(out)\n"), "wrong", "prints"),
    ("changed", _C.replace("    return out\n", "    extra = ...\n    return out\n"), "wrong", "dots-left"),
    ("changed", "x = 1\n", "wrong", "no-function"),
]
