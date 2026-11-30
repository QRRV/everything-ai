# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson phil-symbol-grounding: where do symbols get their meaning? A dictionary defines every word with
other words, so a trip through it never stops: it goes round. Harnad (1990) called this the symbol grounding problem
and proposed that some symbols be grounded in what is seen, after which definitions can do the rest: "zebra" = "horse"
& "stripes". The course's dictionary has 15 made-up entries, every word of a definition has its own entry, and it holds
five loops. The learner writes follow, the trip from a word that always takes the first word of the definition, and
learnable, the words that can be learned from a few seen words. The pictures show the learner's trips from three words
and the words the learner's function learns from three sets of seen words. And a choice: what does the problem ask of a
language model that learned from text alone?

Sources, read on 30 November 2026: S. Harnad, "The Symbol Grounding Problem", Physica D 42, 335-346 (1990), checked on
two copies (arxiv.org/html/cs/9906002 and a preprint PDF): "How can the meanings of the meaningless symbol tokens,
manipulated solely on the basis of their (arbitrary) shapes, be grounded in anything but other meaningless symbols?";
"Suppose you had to learn Chinese as a second language and the only source of information you had was a
Chinese/Chinese dictionary. The trip through the dictionary would amount to a merry-go-round, passing endlessly from
one meaningless symbol or symbol-string (the definientes) to another (the definienda), never coming to a halt on what
anything meant."; two versions, "one difficult, and one, I think, impossible"; the two examples are Searle's Chinese
Room and the dictionary; "Symbolic representations must be grounded bottom-up in nonsymbolic representations of two
kinds"; "a hybrid nonsymbolic/symbolic system"; ""Zebra" = "horse" & "stripes"", and zebra "inherits the grounding";
"parasitic on the meanings in our heads". E. M. Bender and A. Koller, "Climbing towards NLU: On Meaning, Form, and
Understanding in the Age of Data", ACL 2020 (aclanthology.org/2020.acl-main.463): "a system trained only on form has
a priori no way to learn meaning"; "for a human or a machine to learn a language, they must solve what Harnad (1990)
calls the symbol grounding problem." Every value a learner's code gives back is shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "phil-symbol-grounding"
LANGS = ("en", "nl")

# ======== the numbers =====================================================================================================

# The course's dictionary, made up for this lesson: each word with the words of its definition. Every word of a
# definition has its own entry, and the entries hold five loops: living and alive, thing and object, big and large,
# lines and marks, dark and night.
DICTIONARY = {
    "zebra": ["horse", "stripes"],
    "horse": ["animal", "big"],
    "stripes": ["lines", "dark"],
    "animal": ["living", "thing"],
    "living": ["alive"],
    "alive": ["living"],
    "thing": ["object"],
    "object": ["thing"],
    "big": ["large"],
    "large": ["big"],
    "lines": ["long", "marks"],
    "long": ["big"],
    "marks": ["lines"],
    "dark": ["night"],
    "night": ["dark"],
}
GROUNDED = ["alive", "object", "large", "marks", "night"]   # one seen word in each loop
PAIR = ["horse", "stripes"]                                 # Harnad's two seen words
ANIMAL_BIG = ["animal", "big"]                              # enough for horse, not for zebra
SEEN_SETS = [GROUNDED, PAIR, ANIMAL_BIG]                    # the three panels of the picture
STARTS = ["zebra", "stripes", "night"]                      # the trips in the picture


def follow(dictionary, word):
    path = []
    while word not in path:
        path.append(word)
        word = dictionary[word][0]
    return path + [word]


def learnable(dictionary, grounded):
    known = set(grounded)
    for _ in range(len(dictionary)):
        for word in dictionary:
            count = 0
            for part in dictionary[word]:
                if part in known:
                    count = count + 1
            if count == len(dictionary[word]):
                known.add(word)
    return sorted(known)


def numbers() -> dict:
    return {"trips": {s: follow(DICTIONARY, s) for s in STARTS},
            "seen": learnable(DICTIONARY, GROUNDED), "pair": learnable(DICTIONARY, PAIR),
            "animal_big": learnable(DICTIONARY, ANIMAL_BIG),
            "closed": all(p in DICTIONARY for d in DICTIONARY.values() for p in d), "words": len(DICTIONARY)}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_MONO = "var(--ea-font-code)"
_CHAR_W = 6.6      # the width of one character of the code font at 11px, about
_NODE_H = 22.0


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


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none", dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="3" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1.2{dashed}"/>')


def _head(x: float, y: float, ux: float, uy: float, fill: str, size: float = 6.0) -> str:
    """An arrowhead with its point at (x, y), pointing along (ux, uy)."""
    bx, by = x - ux * size, y - uy * size
    px, py = -uy * size * 0.5, ux * size * 0.5
    return (f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'style="fill:{fill}"/>')


def _arrow(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)") -> str:
    d = math.hypot(x2 - x1, y2 - y1) or 1.0
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    return _line(x1, y1, x2 - ux * 5, y2 - uy * 5, stroke, 1.2) + _head(x2, y2, ux, uy, stroke)


def _width(word: str) -> float:
    return len(word) * _CHAR_W + 12


def _edge(cx: float, cy: float, w: float, toward: tuple) -> tuple:
    """Where a line from the middle of a box of width w toward a point leaves the box, 3 px out."""
    dx, dy = toward[0] - cx, toward[1] - cy
    hw, hh = w / 2 + 3, _NODE_H / 2 + 3
    t = min(hw / abs(dx) if dx else math.inf, hh / abs(dy) if dy else math.inf)
    return cx + dx * t, cy + dy * t


def _node(cx: float, cy: float, word: str, fill: str = "var(--ea-inset)", stroke: str = "var(--ea-ink-3)",
          ink: str = "var(--ea-ink)", weight: int = 600) -> list:
    w = _width(word)
    return [_rect(cx - w / 2, cy - _NODE_H / 2, w, _NODE_H, fill, stroke),
            _t(cx, cy + 4, word, 11, weight, ink, "middle", _MONO)]


def _link(a: tuple, b: tuple) -> str:
    """An arrow from node a to node b, each (x, y, word)."""
    x1, y1 = _edge(a[0], a[1], _width(a[2]), (b[0], b[1]))
    x2, y2 = _edge(b[0], b[1], _width(b[2]), (a[0], a[1]))
    return _arrow(x1, y1, x2, y2)


IDEA_TEXT = {
    "en": {
        "loop": "only words: a loop", "grounded": "tied to what is seen", "seen": "seen",
        "zebra": "zebra = horse & stripes",
        "alt": "Two small graphs. Left, only words: big points to large, large to great, and great back to big, a loop with no way out. Right, zebra points to horse and stripes, and horse and stripes are each tied to something seen, outside the words; so zebra = horse & stripes gets its meaning from them.",
    },
    "nl": {
        "loop": "alleen woorden: een rondje", "grounded": "vast aan wat je ziet", "seen": "gezien",
        "zebra": "zebra = horse & stripes",
        "alt": "Twee kleine grafen. Links alleen woorden: big wijst naar large, large naar great en great terug naar big, een rondje zonder uitweg. Rechts wijst zebra naar horse en stripes, en horse en stripes hangen elk vast aan iets wat gezien is, buiten de woorden; zo krijgt zebra = horse & stripes betekenis via horse en stripes.",
    },
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    big, large, great = (75.0, 52.0, "big"), (120.0, 112.0, "large"), (30.0, 112.0, "great")
    zebra, horse, stripes = (250.0, 52.0, "zebra"), (208.0, 108.0, "horse"), (288.0, 108.0, "stripes")
    parts = [_t(75, 16, w["loop"], 10, 600, "var(--ea-ink)", "middle"),
             _t(250, 16, w["grounded"], 10, 600, "var(--ea-ink)", "middle"),
             _line(162, 8, 162, 172, "var(--ea-line)", 1)]
    for a, b in ((big, large), (large, great), (great, big), (zebra, horse), (zebra, stripes)):
        parts.append(_link(a, b))
    for node in (big, large, great, zebra, horse, stripes):
        parts += _node(node[0], node[1], node[2])
    for x, _, _ in (horse, stripes):
        parts += [_line(x, 108 + _NODE_H / 2 + 2, x, 136, "var(--ea-data)", 1.4, "3 2"),
                  _rect(x - 24, 136, 48, 18, "var(--ea-data-wash)", "var(--ea-data)"),
                  _t(x, 149, w["seen"], 9.5, 600, "var(--ea-ink)", "middle")]
    parts.append(_t(250, 172, w["zebra"], 10, 400, "var(--ea-ink-2)", "middle", _MONO))
    return _svg(178, w["alt"], parts)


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


def _trip(x):
    """The learner's trip as a list of words that ends with a word it passed before; None when it is not one."""
    if type(x) is not list or not 2 <= len(x) <= 30 or not all(isinstance(v, str) for v in x):
        return None
    return x if x[-1] in x[:-1] else None


def _known(x):
    """The learner's known words as a set of strings; None when it is not a list, a tuple or a set of them."""
    if not isinstance(x, (list, tuple, set, frozenset)) or not all(isinstance(v, str) for v in x):
        return None
    return set(x)


YOURS_TEXT = {
    "en": {
        "follow": {
            "title": "Your trips through the dictionary",
            "intro": "Where your `follow` goes from zebra, stripes and night in the course's dictionary of 15 words. The arc runs from the last word back to the word where the trip starts going round.",
            "none": "Your `follow` does not give back a trip yet: a list of words that ends with a word it passed before. The picture appears when it does.",
            "right": "Right: every trip ends in a loop of words that define each other, such as living and alive. Definitions alone never get you off the merry-go-round.",
            "off": "A purple word differs from the trip the course takes. Do you look up the first word of the definition of the word you are at now?",
            "alt": "Three trips through the course's dictionary, from zebra, stripes and night, as rows of words joined by arrows. An arc runs from the last word back to the word where the trip starts going round. A purple word differs from the course's trip.",
        },
        "learnable": {
            "title": "Your words learned from definitions",
            "intro": "What your `learnable` gives for the course's dictionary of 15 words, from three sets of seen words. A filled word is seen, a framed word is learned from its definition, and a plain word stays unknown.",
            "none": "Your `learnable` does not give back a list of words yet: the picture appears when it does.",
            "right": "Right: {a} seen words, one in each loop, are enough to learn all {n} from definitions. With horse and stripes seen, you learn zebra and nothing else; with animal and big, you learn horse, large and long, but not zebra, since nothing grounds stripes.",
            "off": "A purple word is known when it should not be, or the other way round. Do you add a word only when every word of its definition is known?",
            "seen": "seen: {words}", "summary": "{k} of {n} words known",
            "alt": "The 15 words of the course's dictionary, three times: with five seen words, alive, object, large, marks and night; with horse and stripes seen; and with animal and big seen. Seen words are filled, words your function learns from definitions are framed, and the rest are plain. A purple word differs from the course's answer.",
        },
    },
    "nl": {
        "follow": {
            "title": "Jouw tochten door het woordenboek",
            "intro": "Waar je `follow` heen gaat vanaf zebra, stripes en night in het woordenboek van de course met 15 woorden. De boog loopt van het laatste woord terug naar het woord waar het rondje begint.",
            "none": "Je `follow` geeft nog geen tocht terug: een lijst woorden die eindigt met een woord dat al eerder langskwam. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: elke tocht eindigt in een rondje woorden die elkaar omschrijven, zoals living en alive. Met alleen omschrijvingen kom je nooit van de draaimolen af.",
            "off": "Een paars woord verschilt van de tocht van de course. Zoek je het eerste woord op van de omschrijving van het woord waar je nu bent?",
            "alt": "Drie tochten door het woordenboek van de course, vanaf zebra, stripes en night, als rijen woorden met pijlen ertussen. Een boog loopt van het laatste woord terug naar het woord waar het rondje begint. Een paars woord verschilt van de tocht van de course.",
        },
        "learnable": {
            "title": "Jouw woorden, geleerd uit omschrijvingen",
            "intro": "Wat je `learnable` geeft voor het woordenboek van de course met 15 woorden, vanuit drie groepen geziene woorden. Een gevuld woord is gezien, een omkaderd woord is geleerd uit de omschrijving, en een kaal woord blijft onbekend.",
            "none": "Je `learnable` geeft nog geen lijst woorden terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: {a} geziene woorden, één in elk rondje, zijn genoeg om alle {n} uit omschrijvingen te leren. Met horse en stripes gezien leer je zebra en verder niets; met animal en big leer je horse, large en long, maar zebra niet, want niets maakt stripes vast.",
            "off": "Een paars woord is bekend terwijl het dat niet hoort te zijn, of andersom. Voeg je een woord pas toe als elk woord van de omschrijving bekend is?",
            "seen": "gezien: {words}", "summary": "{k} van de {n} woorden bekend",
            "alt": "De 15 woorden van het woordenboek van de course, drie keer: met vijf geziene woorden, alive, object, large, marks en night; met horse en stripes gezien; en met animal en big gezien. Geziene woorden zijn gevuld, woorden die je functie uit omschrijvingen leert zijn omkaderd, en de rest is kaal. Een paars woord verschilt van het antwoord van de course.",
        },
    },
}

_ROW0, _ROW_H = 34.0, 60.0          # the top of the first row of the trip picture, and the room for each row
_GAP = 16.0                         # the room for the arrow between two words of a trip


def _trip_row(mine: list, course: list, top: float) -> tuple:
    """The parts of one trip, and whether any of it differs from the course's trip."""
    parts, xs, x = [], [], 4.0
    words = mine[:-1]
    off_any = False
    for k, word in enumerate(words):
        w = _width(word)
        if x + w > 326:
            parts.append(_t(x, top + 15, "…", 12, 600, "var(--ea-ink-2)"))
            off_any = True
            break
        off = k >= len(course) - 1 or course[k] != word
        off_any = off_any or off
        stroke = "var(--ea-loss)" if off else "var(--ea-ink-3)"
        ink = "var(--ea-loss-text)" if off else "var(--ea-ink)"
        parts += [_rect(x, top, w, _NODE_H, "var(--ea-inset)", stroke),
                  _t(x + w / 2, top + 15, word, 11, 600, ink, "middle", _MONO)]
        if k:
            parts.append(_arrow(x - _GAP + 2, top + _NODE_H / 2, x - 2, top + _NODE_H / 2))
        xs.append(x + w / 2)
        x += w + _GAP
    else:
        j = mine.index(mine[-1])
        loop_off = len(mine) - 1 != len(course) - 1 or mine[-1] != course[-1] or j != course.index(course[-1])
        off_any = off_any or loop_off
        stroke = "var(--ea-loss)" if loop_off else "var(--ea-ink-2)"
        x1, x2 = xs[-1], xs[j]
        if j == len(xs) - 1:   # a word whose definition starts with itself
            d = f"M {x1 - 6:.1f},{top - 1:.1f} C {x1 - 16:.1f},{top - 22:.1f} {x1 + 16:.1f},{top - 22:.1f} {x1 + 6:.1f},{top - 6:.1f}"
            end, ux = x1 + 6, 0.0
        else:
            d = f"M {x1:.1f},{top - 1:.1f} C {x1:.1f},{top - 22:.1f} {x2:.1f},{top - 22:.1f} {x2:.1f},{top - 6:.1f}"
            end, ux = x2, 0.0
        parts += [f'<path d="{d}" style="fill:none;stroke:{stroke};stroke-width:1.2"/>',
                  _head(end, top - 1, ux, 1.0, stroke, 5.5)]
    return parts, off_any


def follow_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["follow"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(copy.deepcopy(DICTIONARY), s) for s in STARTS])
    trips = [] if type(got) is not list else [_trip(x) for x in got]
    if len(trips) != len(STARTS) or any(t is None for t in trips):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts, wrong = [], 0
    for r, (start, mine) in enumerate(zip(STARTS, trips)):
        row, off = _trip_row(mine, follow(DICTIONARY, start), _ROW0 + r * _ROW_H)
        parts += row
        wrong += off
    svg = _svg(_ROW0 + len(STARTS) * _ROW_H - 26, w["alt"], parts)
    said = _note(w["right"]) if not wrong else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def _chips(items: list, top: float) -> tuple:
    """Lay out words as chips in rows that wrap within 330: [(x, y, width, word)] and the bottom."""
    out, x, y = [], 4.0, top
    for word in items:
        width = _width(word)
        if x + width > 326 and x > 4:
            x, y = 4.0, y + _NODE_H + 6
        out.append((x, y, width, word))
        x += width + 6
    return out, y + _NODE_H


def _panel(mine: set, seen_words: list, top: float, w: dict) -> tuple:
    """One set of seen words: the parts, the bottom and the number of words that differ."""
    course = set(learnable(DICTIONARY, seen_words))
    parts = [_t(4, top + 11, w["seen"].format(words=", ".join(seen_words)), 10, 600, "var(--ea-ink)")]
    chips, bottom = _chips(list(DICTIONARY), top + 18)
    wrong = 0
    for x, y, width, word in chips:
        known = word in mine
        off = known != (word in course)
        wrong += off
        if word in seen_words:
            parts.append(_rect(x, y, width, _NODE_H, "var(--ea-data-wash)", "var(--ea-loss)" if off else "var(--ea-data)"))
        elif known:
            parts.append(_rect(x, y, width, _NODE_H, "none", "var(--ea-loss)" if off else "var(--ea-ink)"))
        elif off:
            parts.append(_rect(x, y, width, _NODE_H, "none", "var(--ea-loss)", "3 2"))
        ink = "var(--ea-loss-text)" if off else "var(--ea-ink)" if known else "var(--ea-ink-3)"
        parts.append(_t(x + width / 2, y + 15, word, 11, 600 if word in seen_words else 400, ink, "middle", _MONO))
    k = sum(word in mine for word in DICTIONARY)
    parts.append(_t(4, bottom + 15, w["summary"].format(k=k, n=len(DICTIONARY)), 10, 600, "var(--ea-ink-2)"))
    return parts, bottom + 22, wrong


def learnable_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["learnable"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn(copy.deepcopy(DICTIONARY), list(s)) for s in SEEN_SETS])
    sets = [] if type(got) is not list else [_known(x) for x in got]
    if len(sets) != len(SEEN_SETS) or any(s is None for s in sets):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts, top, wrong = [], 2.0, 0
    for mine, seen_words in zip(sets, SEEN_SETS):
        panel, top, off = _panel(mine, seen_words, top, w)
        parts += panel
        wrong += off
        top += 10
    svg = _svg(top - 6, w["alt"], parts)
    if not wrong:
        said = _note(w["right"].format(a=len(GROUNDED), n=len(DICTIONARY)))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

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

# exercise 1: follow
_F_HEAD = ("def follow(dictionary, word):\n"
           "    path = []\n"
           "    while word not in path:\n"
           "        path.append(word)\n")
_F_TAIL = "    return path + [word]\n"


def _f(fill: str) -> str:
    return _F_HEAD + f"        word = {fill}\n" + _F_TAIL


_F_START = _f("...")
_F = _f("dictionary[word][0]")
_F_LAST = _f("dictionary[word][-1]")
_F_FIRST = _f("dictionary[path[0]][0]")
_F_SAME = _f("word")

# exercise 2: learnable
_L_HEAD = ("def learnable(dictionary, grounded):\n"
           "    known = set(grounded)\n"
           "    for _ in range(len(dictionary)):\n"
           "        for word in dictionary:\n"
           "            count = 0\n"
           "            for part in dictionary[word]:\n"
           "                if part in known:\n"
           "                    count = count + 1\n")
_L_TAIL = ("                known.add(word)\n"
           "    return sorted(known)\n")


def _l(fill: str) -> str:
    return _L_HEAD + f"            if {fill}:\n" + _L_TAIL


_L_START = _l("...")
_L = _l("count == len(dictionary[word])")
_L_ANY = _l("count > 0")
_L_NONE = _l("count == 0")
_L_LETTERS = _l("count == len(word)")

_SMALL = {"zebra": ["horse", "stripes"], "horse": ["animal"], "stripes": ["lines"], "animal": ["horse"],
          "lines": ["stripes"]}
_SIX = {"a": ["b", "x"], "b": ["c"], "c": ["a", "b"], "x": ["y"], "y": ["x"], "z": ["a"]}

EXERCISES = {
    "follow": FunctionBox(
        name="follow",
        function="follow",
        start=_F_START,
        solution=_F,
        visible=[({"big": ["large"], "large": ["great", "big"], "great": ["big", "large"]}, "big"), (_SMALL, "zebra")],
        hidden=[({"a": ["a"]}, "a"), ({"a": ["b"], "b": ["c"], "c": ["d"], "d": ["b"]}, "a"), (_SIX, "z"),
                (_SIX, "x"), ({"night": ["dark"], "dark": ["night"]}, "dark"), (_SMALL, "lines")],
        first=[_DOTS],
        picture=follow_picture,
        mistakes=[
            Mistake("last", wrong=_F_LAST,
                    en="`{call}` gives {got}, and it should give {want}: you follow the last word of each definition. Which word of the definition should the trip take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je volgt het laatste woord van elke omschrijving. Welk woord van de omschrijving hoort de tocht te nemen?"),
            Mistake("first", wrong=_F_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: you look up the definition of the first word of the trip every time. Should you look up the word you are at now?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je zoekt elke keer de omschrijving van het eerste woord van de tocht op. Hoor je niet het woord op te zoeken waar je nu bent?"),
            Mistake("same", wrong=_F_SAME,
                    en="`{call}` gives {got}, and it should give {want}: `word` stays the same word, so the trip stops at once. Where in `dictionary` is the next word?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `word` blijft hetzelfde woord, dus stopt de tocht meteen. Waar in `dictionary` staat het volgende woord?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the first word of the definition of `word`.",
                      "nl": "Vervang de `...` door het eerste woord van de omschrijving van `word`."},
            "arguments": {"en": "The check calls `{call}`, with a dictionary and a word, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(dictionary, word)`?",
                          "nl": "De check roept `{call}` aan, met een woordenboek en een woord, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(dictionary, word)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the next `word` the first word of the definition of the word you are at?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is het volgende `word` het eerste woord van de omschrijving van het woord waar je bent?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your trip work for any dictionary?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Werkt je tocht bij elk woordenboek?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return path + [word]`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return path + [word]`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: does any trip ever stop at a word?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: stopt er ooit een tocht bij een woord?"},
        },
    ),
    "learnable": FunctionBox(
        name="learnable",
        function="learnable",
        start=_L_START,
        solution=_L,
        visible=[({"zebra": ["horse", "stripes"], "horse": ["animal", "big"]}, ["animal", "big", "stripes"]),
                 ({"zebra": ["horse", "stripes"], "horse": ["animal", "big"], "big": ["large"]}, ["stripes", "animal"])],
        hidden=[({}, ["a"]), ({"a": ["b"]}, []), ({"a": []}, []), ({"d": ["c"], "c": ["b"], "b": ["a"]}, ["a"]),
                ({"zebra": ["horse", "stripes"], "horse": ["animal", "big"], "stripes": ["lines", "dark"],
                  "big": ["large"], "lines": ["long"]}, ["animal", "large", "long", "dark"]),
                ({"a": ["b", "c"], "b": ["a"], "c": ["a"], "d": ["e"], "e": ["d"]}, ["b"])],
        first=[_DOTS],
        picture=learnable_picture,
        mistakes=[
            Mistake("any", wrong=_L_ANY,
                    en="`{call}` gives {got}, and it should give {want}: you add a word as soon as one word of its definition is known. Is one known word enough to learn a word?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voegt een woord toe zodra één woord van de omschrijving bekend is. Is één bekend woord genoeg om een woord te leren?"),
            Mistake("none", wrong=_L_NONE,
                    en="`{call}` gives {got}, and it should give {want}: you add the words of which no word of the definition is known. Should `count` be as small as possible, or as large?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voegt de woorden toe waarvan geen enkel woord van de omschrijving bekend is. Hoort `count` zo klein mogelijk te zijn, of zo groot mogelijk?"),
            Mistake("letters", wrong=_L_LETTERS,
                    en="`{call}` gives {got}, and it should give {want}: `len(word)` is the number of letters of the word. How many words does its definition have?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(word)` is het aantal letters van het woord. Hoeveel woorden heeft de omschrijving?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition for learning `word`: every word of its definition is known.",
                      "nl": "Vervang de `...` door de voorwaarde om `word` te leren: elk woord van de omschrijving is bekend."},
            "arguments": {"en": "The check calls `{call}`, with a dictionary and a list of seen words, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(dictionary, grounded)`?",
                          "nl": "De check roept `{call}` aan, met een woordenboek en een lijst geziene woorden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(dictionary, grounded)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you add a word exactly when every word of its definition is known?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Voeg je een woord precies dan toe als elk woord van de omschrijving bekend is?"},
            "almost": {"en": "Right for the tests the check shows first. But `{call}` gives {got}, and it should give {want}. Does your condition hold for any dictionary?",
                       "nl": "Goed voor de tests die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde bij elk woordenboek?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return sorted(known)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return sorted(known)`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which seen words does the course's dictionary need, and could 4 be enough?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke geziene woorden heeft het woordenboek van de course nodig, en zouden er 4 genoeg zijn?"},
        },
    ),
}

# The lesson is done when these are correct. "text-only" is the choice question at the end.
REQUIRED = ["follow", "learnable", "text-only"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("follow", _F_START, "empty", None),
    ("follow", "", "empty", None),
    ("follow", _F, "correct", None),
    ("follow", _f("dictionary[word][:1][0]"), "correct", None),
    ("follow", _f("dictionary.get(word)[0]"), "correct", None),
    ("follow", _F_LAST, "wrong", "last"),
    ("follow", _F_FIRST, "wrong", "first"),
    ("follow", _F_SAME, "wrong", "same"),
    ("follow", _f("dictionary[word][0] if len(path) < 3 else path[1]"), "wrong", None),
    ("follow", _f("dictionary[word][0] if len(dictionary) < 6 else word"), "almost", None),
    ("follow", _f("dictionary[wrod][0]"), "error", None),
    ("follow", _F.replace("def follow(dictionary, word):", "def follow(dictionary):"), "error", "arguments"),
    ("follow", _F.replace("    return path + [word]\n", "    if len(path) < 0:\n        return path + [word]\n"), "wrong",
     "unreached"),
    ("follow", _F.replace("    return path + [word]\n", "    trip = path + [word]\n"), "wrong", "no-return"),
    ("follow", _F.replace("    return path + [word]\n", "    print(path + [word])\n"), "wrong", "prints"),
    ("follow", _F.replace("    return path + [word]\n", "    extra = ...\n    return path + [word]\n"), "wrong", "dots-left"),
    ("follow", "x = 1\n", "wrong", "no-function"),
    ("learnable", _L_START, "empty", None),
    ("learnable", "", "empty", None),
    ("learnable", _L, "correct", None),
    ("learnable", _l("len(dictionary[word]) == count"), "correct", None),
    ("learnable", _l("count >= len(dictionary[word])"), "correct", None),
    ("learnable", _L_ANY, "wrong", "any"),
    ("learnable", _L_NONE, "wrong", "none"),
    ("learnable", _L_LETTERS, "wrong", "letters"),
    ("learnable", _l('count == len(dictionary[word]) and word != "zebra"'), "wrong", None),
    ("learnable", _l("count == len(dictionary[word]) and len(dictionary) < 4"), "almost", None),
    ("learnable", _l("count == len(dictionary[wrd])"), "error", None),
    ("learnable", _L.replace("def learnable(dictionary, grounded):", "def learnable(dictionary):"), "error", "arguments"),
    ("learnable", _L.replace("    return sorted(known)\n", "    if len(known) < 0:\n        return sorted(known)\n"), "wrong",
     "unreached"),
    ("learnable", _L.replace("    return sorted(known)\n", "    words = sorted(known)\n"), "wrong", "no-return"),
    ("learnable", _L.replace("    return sorted(known)\n", "    print(sorted(known))\n"), "wrong", "prints"),
    ("learnable", _L.replace("    return sorted(known)\n", "    extra = ...\n    return sorted(known)\n"), "wrong", "dots-left"),
    ("learnable", "x = 1\n", "wrong", "no-function"),
]
