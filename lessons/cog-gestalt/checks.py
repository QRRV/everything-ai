# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-gestalt: groups splits a row of dots into groups by proximity, where two neighbors are
farther apart than a gap, and alike splits a row of shades into groups by similarity, where two neighbors differ by
more than a step.

Sources, read for this lesson:
- English Wikipedia, "Principles of grouping": "The principles of grouping (or Gestalt laws of grouping) are a set of
  principles in psychology, first proposed by Gestalt psychologists"; "built upon the work of Max Wertheimer and
  others"; "objects or shapes that are close to one another appear to form groups"; "perception lends itself to
  seeing stimuli that physically resemble each other as part of the same object"; "Humans have a tendency to group and
  organize lines or curves that follow an established direction"; "The principle of closure refers to the mind's
  tendency to see complete figures or forms even if a picture is incomplete"; "Proximity, Similarity, Continuity,
  Closure, and Connectedness."; "Either principle can dominate the other, depending on the application and
  combination of the two."; "the similarity principle dominates the proximity principle; the rows are probably seen
  before the columns."
- OpenStax, Psychology 2e, section 5.6 "Gestalt Principles of Perception": "In the early part of the 20th century,
  Max Wertheimer published a paper"; "Wolfgang Köhler and Kurt Koffka"; the word gestalt "literally means form or
  pattern"; "its use reflects the idea that the whole is different from the sum of its parts"; "Figure is the object
  or person that is the focus of the visual field, while the ground is the background."; "This principle asserts
  that things that are close to one another tend to be grouped together"; "According to this principle, things that
  are alike tend to be grouped together"; "The principle of closure states that we organize our perceptions into
  complete objects rather than as a series of parts".
- "Neural Networks Trained on Natural Scenes Exhibit Gestalt Closure", arXiv 1903.01069 (first version 2019):
  "We examine the law of closure"; "a state-of-the-art convolutional neural network, trained to classify natural
  images, exhibits closure"; "as assessed by similarity of internal representations".

The rows of dots, their positions and shades, and the gaps and steps are made up for this lesson: the rules with a
fixed gap or step are a model of two principles, not how people group. Every value a learner's code gives back is
shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-gestalt"
LANGS = ("en", "nl")


# ======== the course's numbers ============================================================================================

class Row(list):
    """A row of the course with a name, so that a check shows `groups(ROW, 1)` and not all its numbers."""

    def __init__(self, name: str, values: list):
        super().__init__(values)
        self.name = name

    def __repr__(self) -> str:
        return self.name

    def __deepcopy__(self, memo) -> "Row":
        return Row(self.name, list(self))


# made-up positions of nine dots along a line: three close together, two, then four
ROW = Row("ROW", [0, 1, 2, 5, 6, 10, 11, 12, 13])
# made-up shades of eight dots in a row with even spaces, from 0 (faint) to 9 (solid)
SHADES = Row("SHADES", [1, 2, 2, 8, 9, 7, 3, 4])


def groups(xs, gap):
    """The dots at positions xs, from left to right, in groups: a new group starts where a dot is more than gap away
    from its neighbor on the left."""
    out = [[xs[0]]]
    for k in range(1, len(xs)):
        if xs[k] - xs[k - 1] > gap:
            out.append([xs[k]])
        else:
            out[-1].append(xs[k])
    return out


def alike(shades, step):
    """The dots with these shades, from left to right, in groups: a new group starts where a shade differs by more
    than step from the shade of its neighbor on the left."""
    out = [[shades[0]]]
    for k in range(1, len(shades)):
        if abs(shades[k] - shades[k - 1]) > step:
            out.append([shades[k]])
        else:
            out[-1].append(shades[k])
    return out


def numbers() -> dict:
    """The numbers the text and the tests use."""
    xs = [1, 2, 3, 7]
    return {
        "row_1": groups(ROW, 1),
        "row_3": groups(ROW, 3),
        "shades_2": alike(SHADES, 2),
        "shades_5": alike(SHADES, 5),
        "example": (xs[1] - xs[0], xs[3] - xs[2], xs[3] - xs[2] > 2),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:560px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "panels": ["proximity", "similarity", "continuity", "closure"],
        "alt": "Four small figures of the Gestalt principles. Proximity: eight dots in two clumps of four, seen as two "
               "groups. Similarity: a square grid of dots with even spaces, whose rows are solid and hollow by turns, "
               "seen as rows. Continuity: two smooth lines that cross, seen as two lines and not as four pieces. "
               "Closure: a circle drawn with four gaps in its line, seen as one circle.",
    },
    "nl": {
        "panels": ["nabijheid", "gelijkheid", "voortzetting", "geslotenheid"],
        "alt": "Vier kleine figuren van de gestaltprincipes. Nabijheid: acht stippen in twee groepjes van vier, gezien "
               "als twee groepen. Gelijkheid: een vierkant raster van stippen met gelijke afstanden, met om en om een "
               "rij gevulde en een rij open stippen, gezien als rijen. Voortzetting: twee vloeiende lijnen die elkaar "
               "kruisen, gezien als twee lijnen en niet als vier stukken. Geslotenheid: een cirkel met vier "
               "openingen in de lijn, gezien als één cirkel.",
    },
}


def _dot(x: float, y: float, r: float, solid: bool = True, fill: str = "var(--ea-ink)") -> str:
    style = f"fill:{fill}" if solid else "fill:none;stroke:var(--ea-ink);stroke-width:1.2"
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" style="{style}"/>'


def _path(d: str, width: float = 1.6) -> str:
    return f'<path d="{d}" style="fill:none;stroke:var(--ea-ink);stroke-width:{width};stroke-linecap:round"/>'


def idea_picture(lang: str) -> str:
    """Four panels in ink: proximity, similarity, continuity and closure."""
    w = IDEA_TEXT[_lang(lang)]
    parts = []
    for i, name in enumerate(w["panels"]):
        x0 = 4 + i * 82
        parts.append(_rect(x0, 6, 76, 76, "none", "var(--ea-line)", rx=4))
        parts.append(_t(x0 + 38, 96, name, 8.5, 600, "var(--ea-ink-2)", "middle"))
        if i == 0:
            for cx in (x0 + 14, x0 + 26, x0 + 50, x0 + 62):
                for cy in (36, 50):
                    parts.append(_dot(cx, cy, 3.6))
        elif i == 1:
            for r in range(4):
                for c in range(4):
                    parts.append(_dot(x0 + 14 + c * 16, 20 + r * 16, 3.6, solid=r % 2 == 0))
        elif i == 2:
            parts.append(_path(f"M{x0 + 8} 66 C{x0 + 30} 66 {x0 + 46} 22 {x0 + 68} 22"))
            parts.append(_path(f"M{x0 + 8} 26 C{x0 + 30} 30 {x0 + 46} 62 {x0 + 68} 62"))
        else:
            cx, cy, r = x0 + 38, 44, 24
            for k in range(4):
                a0 = math.radians(k * 90 + 14)
                a1 = math.radians(k * 90 + 76)
                parts.append(_path(f"M{cx + r * math.cos(a0):.1f} {cy + r * math.sin(a0):.1f} "
                                   f"A{r} {r} 0 0 1 {cx + r * math.cos(a1):.1f} {cy + r * math.sin(a1):.1f}"))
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
        "groups": {
            "title": "Your groups() of a row of dots",
            "intro": "The made-up row `ROW`: nine dots along a line, at the positions 0 to 13. Each box is a group your `groups` makes, with a gap of 1 at the top and a gap of 3 at the bottom.",
            "none": "Once your `groups` gives back the dots of `ROW` in groups, from left to right, the groups appear here.",
            "right": "Right: with a gap of 1, the row falls into three groups; with a gap of 3, the first two groups become one. From which gap on are all nine dots one group?",
            "off": "Some groups differ from the course's, drawn as dashed boxes. Does your `if` compare each dot with its neighbor on the left?",
        },
        "alike": {
            "title": "Your alike() of a row of shades",
            "intro": "The made-up row `SHADES`: eight dots with even spaces, each with a shade from 0 (faint) to 9 (solid), written under it. Each box is a group your `alike` makes, with a step of 2 at the top and a step of 5 at the bottom.",
            "none": "Once your `alike` gives back the shades of `SHADES` in groups, from left to right, the groups appear here.",
            "right": "Right: with a step of 2, the shades fall into three groups; with a step of 5, the last two groups become one. From which step on is the whole row one group?",
            "off": "Some groups differ from the course's, drawn as dashed boxes. Does your `if` count a difference to a fainter shade the same as a difference to a more solid one?",
        },
        "count": "groups: {n}",
        "alt": "{label}: {groups}",
    },
    "nl": {
        "groups": {
            "title": "Je groups() van een rij stippen",
            "intro": "De verzonnen rij `ROW`: negen stippen langs een lijn, op de posities 0 tot en met 13. Elk kader is een groep die je `groups` maakt, met grens 1 bovenaan en grens 3 onderaan.",
            "none": "Zodra je `groups` de stippen van `ROW` in groepen teruggeeft, van links naar rechts, verschijnen hier de groepen.",
            "right": "Goed: met grens 1 valt de rij in drie groepen; met grens 3 worden de eerste twee groepen één groep. Vanaf welke grens vormen alle negen stippen één groep?",
            "off": "Sommige groepen wijken af van de course; de course staat als gestippeld kader. Vergelijkt je `if` elke stip met de buur links ervan?",
        },
        "alike": {
            "title": "Je alike() van een rij tinten",
            "intro": "De verzonnen rij `SHADES`: acht stippen op gelijke afstand, elk met een tint van 0 (vaag) tot 9 (vol), met het getal eronder. Elk kader is een groep die je `alike` maakt, met een stap van 2 bovenaan en een stap van 5 onderaan.",
            "none": "Zodra je `alike` de tinten van `SHADES` in groepen teruggeeft, van links naar rechts, verschijnen hier de groepen.",
            "right": "Goed: met een stap van 2 vallen de tinten in drie groepen; met een stap van 5 worden de laatste twee groepen één groep. Vanaf welke stap is de hele rij één groep?",
            "off": "Sommige groepen wijken af van de course; de course staat als gestippeld kader. Telt je `if` een verschil met een vagere tint even zwaar als een verschil met een vollere tint?",
        },
        "count": "groepen: {n}",
        "alt": "{label}: {groups}",
    },
}


def _is_number(v) -> bool:
    return type(v) in (int, float) and v == v and abs(v) < 1e12


def _num(v: float, lang: str) -> str:
    """A whole number as it is, any other number with 2 decimals and a decimal comma in Dutch."""
    text_ = str(v) if type(v) is int or float(v).is_integer() else f"{v:.2f}"
    text_ = text_[:-2] if type(v) is float and text_.endswith(".0") else text_
    return text_.replace(".", ",") if lang == "nl" else text_


def _spans(value, row: list) -> list:
    """The groups as (first index, last index) along the row, when value holds the dots of the row in groups, in
    order; otherwise a ValueError."""
    if type(value) is not list or not value:
        raise ValueError("not a list of groups")
    spans, start = [], 0
    for group in value:
        if type(group) is not list or not group or not all(_is_number(v) for v in group):
            raise ValueError("not a group of numbers")
        if group != list(row[start:start + len(group)]):
            raise ValueError("not the dots of the row in order")
        spans.append((start, start + len(group) - 1))
        start = start + len(group)
    if start != len(row):
        raise ValueError("not every dot of the row")
    return spans


def _boxes(x_of, y: float, got: list, want: list, row: list) -> tuple:
    """A box per group of the learner around its dots; the course's groups dashed where they differ."""
    parts = []
    mine, course = _spans(got, row), _spans(want, row)
    for a, b in course:
        if (a, b) not in mine:
            parts.append(_rect(x_of(a) - 11, y - 12, x_of(b) - x_of(a) + 22, 24, "none", "var(--ea-ink-3)", "2 1.5", 8))
    for a, b in mine:
        parts.append(f'<rect x="{x_of(a) - 8:.1f}" y="{y - 9:.1f}" width="{x_of(b) - x_of(a) + 16:.1f}" height="18" '
                     f'rx="7" style="fill:var(--ea-pred);fill-opacity:0.14;stroke:var(--ea-pred);stroke-width:1.2"/>')
    return parts, mine != course


def _count(n: int, y: float, off: bool, lang: str) -> str:
    color = "var(--ea-loss-text)" if off else "var(--ea-pred)"
    return _t(326, y, YOURS_TEXT[lang]["count"].format(n=n), 7.5, 700, color, "end")


_GX0, _GU = 22.0, 21.0   # the dots of groups: where position 0 is, pixels per 1


def _gx(i: int) -> float:
    return _GX0 + _GU * ROW[i]


def groups_svg(got: dict, lang: str) -> tuple:
    """ROW with the learner's groups for a gap of 1 and of 3."""
    words_ = YOURS_TEXT[lang]
    parts, alts, off = [], [], False
    for k, gap in enumerate((1, 3)):
        y = 30 + k * 50
        parts.append(_t(4, y - 16, f"groups(ROW, {gap})", 7, 600, "var(--ea-ink-2)", "start", _MONO))
        more, differs = _boxes(_gx, y, got[gap], groups(ROW, gap), ROW)
        parts.extend(more)
        off = off or differs
        for i, pos in enumerate(ROW):
            parts.append(_dot(_gx(i), y, 3.6))
            parts.append(_t(_gx(i), y + 20, _num(pos, lang), 6.5, 400, "var(--ea-ink-2)", "middle"))
        parts.append(_count(len(got[gap]), y - 16, differs, lang))
        alts.append(words_["alt"].format(label=f"groups(ROW, {gap})", groups=html.escape(repr(got[gap]))))
    return _svg(106, "; ".join(alts), parts), off


_AX0, _AU = 30.0, 38.0   # the dots of alike: where the first dot is, pixels between two dots


def _ax(i: int) -> float:
    return _AX0 + _AU * i


def alike_svg(got: dict, lang: str) -> tuple:
    """SHADES with the learner's groups for a step of 2 and of 5."""
    words_ = YOURS_TEXT[lang]
    parts, alts, off = [], [], False
    for k, step in enumerate((2, 5)):
        y = 30 + k * 54
        parts.append(_t(4, y - 18, f"alike(SHADES, {step})", 7, 600, "var(--ea-ink-2)", "start", _MONO))
        more, differs = _boxes(_ax, y, got[step], alike(SHADES, step), SHADES)
        parts.extend(more)
        off = off or differs
        for i, shade in enumerate(SHADES):
            parts.append(f'<circle cx="{_ax(i):.1f}" cy="{y:.1f}" r="5.5" style="fill:var(--ea-ink);'
                         f'fill-opacity:{(shade + 1) / 10:.1f};stroke:var(--ea-ink-3);stroke-width:0.8"/>')
            parts.append(_t(_ax(i), y + 22, _num(shade, lang), 6.5, 400, "var(--ea-ink-2)", "middle"))
        parts.append(_count(len(got[step]), y - 18, differs, lang))
        alts.append(words_["alt"].format(label=f"alike(SHADES, {step})", groups=html.escape(repr(got[step]))))
    return _svg(114, "; ".join(alts), parts), off


def _picture(seen, name: str, row: list, settings: tuple, draw) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang][name]
    fn = _fn(seen)

    def run_():
        out = {}
        for setting in settings:
            value = fn(copy.deepcopy(row), setting)
            _spans(value, row)
            out[setting] = copy.deepcopy(value)
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = draw(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def groups_picture(seen) -> str:
    return _picture(seen, "groups", ROW, (1, 3), groups_svg)


def alike_picture(seen) -> str:
    return _picture(seen, "alike", SHADES, (2, 5), alike_svg)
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

# exercise 1: groups
_G_HEAD = ("def groups(xs, gap):\n"
           "    out = [[xs[0]]]\n"
           "    for k in range(1, len(xs)):\n")
_G_END = ("            out.append([xs[k]])\n"
          "        else:\n"
          "            out[-1].append(xs[k])\n"
          "    return out\n")


def _gg(fill: str) -> str:
    return _G_HEAD + f"        if {fill}:\n" + _G_END


_G_START = _gg("...")
_G = _gg("xs[k] - xs[k - 1] > gap")
_G_FIRST = _gg("xs[k] - xs[0] > gap")
_G_PLACE = _gg("xs[k] > gap")
_G_CLOSE = _gg("xs[k] - xs[k - 1] < gap")
_G_EQUAL = _gg("xs[k] - xs[k - 1] >= gap")
_G_START_OF_GROUP = _gg("xs[k] - out[-1][0] > gap")

# exercise 2: alike
_A_HEAD = ("def alike(shades, step):\n"
           "    out = [[shades[0]]]\n"
           "    for k in range(1, len(shades)):\n")
_A_END = ("            out.append([shades[k]])\n"
          "        else:\n"
          "            out[-1].append(shades[k])\n"
          "    return out\n")


def _ag(fill: str) -> str:
    return _A_HEAD + f"        if {fill}:\n" + _A_END


_A_START = _ag("...")
_A = _ag("abs(shades[k] - shades[k - 1]) > step")
_A_FIRST = _ag("abs(shades[k] - shades[0]) > step")
_A_SHADE = _ag("shades[k] > step")
_A_SIGN = _ag("shades[k] - shades[k - 1] > step")

EXERCISES = {
    "groups": FunctionBox(
        name="groups",
        function="groups",
        start=_G_START,
        solution=_G,
        visible=[([1, 2, 3, 7, 8, 12], 2), ([5, 7, 12], 2), ([4], 3)],
        hidden=[(ROW, 1), (ROW, 3), (ROW, 4), ([0, 2, 4, 6, 8, 20], 2), ([3, 4], 0), ([0.5, 1.0, 2.5], 1),
                ([0, 10, 20, 30], 5)],
        python_values=True,
        first=[_DOTS],
        picture=groups_picture,
        mistakes=[
            Mistake("first", wrong=_G_FIRST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: after the first gap, every dot starts a group of its own, because your `if` measures from the first dot of the whole row. Which dot is the neighbor of the dot at `k`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: na de eerste grote afstand begint elke stip een eigen groep, omdat je `if` meet vanaf de eerste stip van de hele rij. Welke stip is de buur van de stip op plek `k`?"),
            Mistake("place", wrong=_G_PLACE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `if` looks at where a dot is on the line, not at how far it is from its neighbor. How far apart are the dots at `k - 1` and `k`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `if` kijkt waar een stip op de lijn staat, niet hoe ver de stip van de buur af staat. Hoe ver liggen de stippen op plek `k - 1` en `k` uit elkaar?"),
            Mistake("close", wrong=_G_CLOSE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function starts a new group where two dots are close, and keeps far dots together. When should a dot start a new group?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie begint een nieuwe groep waar twee stippen dicht bij elkaar staan, en houdt verre stippen bij elkaar. Wanneer hoort een stip een nieuwe groep te beginnen?"),
            Mistake("equal", wrong=_G_EQUAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: two dots exactly `gap` apart still belong together, and your function splits them. Which comparison starts a group only where the distance is more than `gap`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: twee stippen die precies `gap` uit elkaar staan, horen nog bij elkaar, en je functie haalt het paar uit elkaar. Welke vergelijking begint alleen een groep waar de afstand groter is dan `gap`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a new group: the dot at `k` is more than `gap` away from its neighbor on the left.",
                      "nl": "Vervang de `...` door de test voor een nieuwe groep: de stip op plek `k` staat meer dan `gap` van de buur links ervan."},
            "arguments": {"en": "The check calls `{call}`, with a list of positions and a gap, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(xs, gap)`?",
                          "nl": "De check roept `{call}` aan, met een lijst posities en een grens, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(xs, gap)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does a dot start a new group exactly when it is more than `gap` away from its neighbor on the left?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Begint een stip een nieuwe groep precies wanneer de stip meer dan `gap` van de buur links ervan staat?"},
            "almost": {"en": "Right for the cases the check shows first, where every group is narrow. But `{call}` gives `{got}`, and it should give `{want}`: a long chain of close dots is one group, however wide it gets. Do you measure from the neighbor on the left, or from the first dot of the group?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar elke groep smal is. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: een lange ketting van stippen dicht bij elkaar is één groep, hoe breed de ketting ook wordt. Meet je vanaf de buur links, of vanaf de eerste stip van de groep?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return out`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return out`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how does the gap change the groups?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe verandert de afstand de groepen?"},
        },
    ),
    "alike": FunctionBox(
        name="alike",
        function="alike",
        start=_A_START,
        solution=_A,
        visible=[([1, 2, 6, 7, 9], 2), ([3, 3, 3], 1), ([0, 9], 4)],
        hidden=[(SHADES, 2), (SHADES, 5), ([9, 8, 2, 1], 2), ([5], 0), ([4, 4, 5], 0), ([0.5, 0.7, 2.0], 1),
                ([2, 7, 2], 3)],
        python_values=True,
        first=[_DOTS],
        picture=alike_picture,
        mistakes=[
            Mistake("first", wrong=_A_FIRST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `if` compares every shade with the first shade of the whole row. Which shade is the neighbor of the shade at `k`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `if` vergelijkt elke tint met de eerste tint van de hele rij. Welke tint is de buur van de tint op plek `k`?"),
            Mistake("shade", wrong=_A_SHADE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `if` looks at how solid one shade is, not at how much it differs from its neighbor. What is the difference between the shades at `k - 1` and `k`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `if` kijkt hoe vol één tint is, niet hoeveel de tint van de buur verschilt. Wat is het verschil tussen de tinten op plek `k - 1` en `k`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a new group: the shade at `k` differs by more than `step` from the shade on its left.",
                      "nl": "Vervang de `...` door de test voor een nieuwe groep: de tint op plek `k` verschilt meer dan `step` van de tint links ervan."},
            "arguments": {"en": "The check calls `{call}`, with a list of shades and a step, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(shades, step)`?",
                          "nl": "De check roept `{call}` aan, met een lijst tinten en een stap, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(shades, step)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does a dot start a new group exactly when its shade differs by more than `step` from the shade on its left?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Begint een stip een nieuwe groep precies wanneer de tint meer dan `step` verschilt van de tint links ervan?"},
            "almost": {"en": "Right for the cases the check shows first, where the shades only grow from left to right. But `{call}` gives `{got}`, and it should give `{want}`: a shade far below its neighbor differs just as much as one far above it. How does `abs` help?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar de tinten van links naar rechts alleen groeien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: een tint ver onder de buur verschilt net zo veel als een tint ver erboven. Hoe helpt `abs` daarbij?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return out`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return out`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how does the step change the groups?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe verandert de stap de groepen?"},
        },
    ),
}

# The lesson is done when these are correct. "conflict" is the choice question at the end.
REQUIRED = ["groups", "alike", "conflict"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("groups", _G_START, "empty", None),
    ("groups", "", "empty", None),
    ("groups", _G, "correct", None),
    ("groups", _gg("gap < xs[k] - xs[k - 1]"), "correct", None),
    ("groups", _gg("xs[k] - out[-1][-1] > gap"), "correct", None),
    ("groups", _G_FIRST, "wrong", "first"),
    ("groups", _G_PLACE, "wrong", "place"),
    ("groups", _G_CLOSE, "wrong", "close"),
    ("groups", _G_EQUAL, "wrong", "equal"),
    ("groups", _G_START_OF_GROUP, "almost", None),
    ("groups", _gg("xs[k] - xs[k - 1] > gap * 2"), "wrong", None),
    ("groups", _gg("xs[k] - xs[k - 1] > gpa"), "error", None),
    ("groups", _G.replace("def groups(xs, gap):", "def groups(xs):"), "error", "arguments"),
    ("groups", _G.replace("    return out\n", "    if len(xs) < 0:\n        return out\n"), "wrong", "unreached"),
    ("groups", _G.replace("    return out\n", "    result = out\n"), "wrong", "no-return"),
    ("groups", _G.replace("    return out\n", "    print(out)\n"), "wrong", "prints"),
    ("groups", _G.replace("    return out\n", "    extra = ...\n    return out\n"), "wrong", "dots-left"),
    ("groups", "x = 1\n", "wrong", "no-function"),
    ("alike", _A_START, "empty", None),
    ("alike", "", "empty", None),
    ("alike", _A, "correct", None),
    ("alike", _ag("abs(shades[k - 1] - shades[k]) > step"), "correct", None),
    ("alike", _ag("abs(shades[k] - out[-1][-1]) > step"), "correct", None),
    ("alike", _A_FIRST, "wrong", "first"),
    ("alike", _A_SHADE, "wrong", "shade"),
    ("alike", _A_SIGN, "almost", None),
    ("alike", _ag("abs(shades[k] - shades[k - 1]) >= step"), "wrong", None),
    ("alike", _ag("abs(shades[k] - shades[k - 1]) > stpe"), "error", None),
    ("alike", _A.replace("def alike(shades, step):", "def alike(shades):"), "error", "arguments"),
    ("alike", _A.replace("    return out\n", "    if len(shades) < 0:\n        return out\n"), "wrong", "unreached"),
    ("alike", _A.replace("    return out\n", "    result = out\n"), "wrong", "no-return"),
    ("alike", _A.replace("    return out\n", "    print(out)\n"), "wrong", "prints"),
    ("alike", _A.replace("    return out\n", "    extra = ...\n    return out\n"), "wrong", "dots-left"),
    ("alike", "x = 1\n", "wrong", "no-function"),
]
