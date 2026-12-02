# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-theory-of-mind: believes says where a person thinks the marble is, from the moves that
person saw, as in the false-belief task, and joint counts the moments of joint attention in a made-up record of where
a baby and a parent look.

Sources, read for this lesson:
- English Wikipedia, "Sally–Anne test": a test "used in developmental psychology to measure a person's social cognitive
  ability to attribute false beliefs to others."; "Based on the earlier study by Wimmer and Perner (1983)"; the study
  of Simon Baron-Cohen, Alan M. Leslie and Uta Frith, "Does the autistic child have a "theory of mind"?", Cognition 21
  (1985), 37-46, with "61 children—20 of whom were diagnosed autistic under established criteria, 14 with Down
  syndrome" and "27 of whom were determined as clinically unimpaired"; "23 of the 27 clinically unimpaired children
  (85%) and 12 of the 14 children with Down syndrome (86%)"; "However, only four of the 20 autistic children (20%)
  answered correctly."; later, "there is a growing uncertainty among scientists about the importance of the underlying
  theory-of-mind hypothesis of autism" (Tager-Flusberg, 2007); and "researchers have found that frontier models can now
  routinely pass classic false-belief tasks like the Sally–Anne test".
- Rebecca Saxe, "1985 paper on the theory of mind", Spectrum (The Transmitter), 9 May 2008: "The most common measure of
  theory of mind, in cognitive science, is the 'false belief task.'"; a "story about two characters, Sally and Anne",
  with a ball, a brown basket and a green box; "Children at age 5 see it the same way: they breeze through the false
  belief task."; "But 3-year-old children do not."; "These results suggest that children's theory of mind is still
  developing between the ages of 3 and 5 years."; the ability to explain and predict others "by inferring and
  reasoning about another person's states of mind, is called the 'theory of mind.'"; "Failure on the false belief
  task is not indisputable evidence of a specific delay in the theory of mind, however."
- Robert M. Gordon, "Folk Psychology as Mental Simulation", Stanford Encyclopedia of Philosophy: "We typically arrive
  at representing others’ mental states by simulating these states in our own mind"; the modern view was "established
  in 1986, with the publication of Gordon’s ‘Folk Psychology as Simulation’ and Heal’s ‘Replication and
  Functionalism’."; its rival, the theory-theory, is "the view that a tacit psychological theory underlies the ability
  to represent and reason about others’ mental states", and "The main rival of ST is the Theory-Theory (TT)
  (Gopnik & Wellman 1992; …)".
- Michael Tomasello and Malinda Carpenter, "Shared intentionality", Developmental Science 10:1 (2007), 121-125:
  "Shared intentionality, sometimes called ‘we’ intentionality, refers to collaborative interactions in which
  participants share psychological states with one another"; "joint attention is not just two people experiencing the
  same thing at the same time"; "two people experiencing the same thing at the same time and knowing together that
  they are doing this"; "the basic skills and motivations for shared intentionality typically emerge at around the
  first birthday"; "by 9 months of age, human infants have begun to direct others’ attention to objects."; "But when
  it came to sharing attention, we saw virtually no relevant behavior in the chimpanzees."; "what makes human
  cognition different is not more individual brainpower, but rather the ability of humans to learn through other
  persons and their artifacts".

believes is a model of the story: a person thinks the marble is where that person last saw it go. joint is a coding
rule made up for this lesson, not a published one: a moment counts when the baby and the parent look at the same
thing and the baby looks back at the parent right after. The stories, the names Noor and the places in the pictures,
and the record of looks are made up for this lesson. Every value a learner's code gives back is shown through
html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-theory-of-mind"
LANGS = ("en", "nl")
# ======== the course's numbers ============================================================================================

# a move of the marble: where it goes, and who sees it go there
STORY = [{"to": "basket", "seen_by": ["Sally", "Anne"]},
         {"to": "box", "seen_by": ["Anne"]}]
# a made-up longer story for the picture: three people, three places, four moves
PEOPLE = ["Sally", "Anne", "Noor"]
LONG_STORY = [{"to": "basket", "seen_by": ["Sally", "Anne", "Noor"]},
              {"to": "box", "seen_by": ["Anne", "Noor"]},
              {"to": "bag", "seen_by": ["Noor"]},
              {"to": "box", "seen_by": ["Sally", "Noor"]}]
# a made-up record of where a baby and a parent look, moment by moment
MOMENTS = [{"baby": "toy", "parent": "toy"}, {"baby": "parent", "parent": "toy"},
           {"baby": "toy", "parent": "toy"}, {"baby": "ball", "parent": "ball"},
           {"baby": "parent", "parent": "ball"}, {"baby": "ball", "parent": "ball"},
           {"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "baby"},
           {"baby": "cup", "parent": "cup"}, {"baby": "parent", "parent": "baby"}]
# the results of 1985 (Baron-Cohen, Leslie and Frith): children who answered the belief question right, out of all
PASSED_1985 = {"clinically unimpaired": (23, 27), "Down syndrome": (12, 14), "autistic": (4, 20)}


def believes(events, person):
    """Where person thinks the marble is: the place of the last move that person saw; "?" without any."""
    place = "?"
    for event in events:
        if person in event["seen_by"]:
            place = event["to"]
    return place


def really(events):
    """Where the marble really is: the place of the last move, seen or not; "?" without any move."""
    place = "?"
    for event in events:
        place = event["to"]
    return place


def joint(moments):
    """How many moments of joint attention, by the coding rule of this lesson: the baby and the parent look at the
    same thing, and right after, the baby looks back at the parent."""
    count = 0
    for k in range(len(moments) - 1):
        now = moments[k]
        if now["baby"] == now["parent"] and moments[k + 1]["baby"] == "parent":
            count = count + 1
    return count


def numbers() -> dict:
    """The numbers the text and the tests use."""
    return {
        "story": {p: believes(STORY, p) for p in ("Sally", "Anne")},
        "really": really(STORY),
        "grid": [[believes(LONG_STORY[:j + 1], p) for j in range(len(LONG_STORY))] for p in PEOPLE],
        "truth": [really(LONG_STORY[:j + 1]) for j in range(len(LONG_STORY))],
        "joint": joint(MOMENTS),
        "same_thing": sum(1 for m in MOMENTS[:-1] if m["baby"] == m["parent"]),
        "percent": {g: round(100 * a / b) for g, (a, b) in PASSED_1985.items()},
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:520px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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
        "panels": ["1. into the basket", "2. into the box", "3. Sally looks here", "joint attention"],
        "seen": ["Sally and Anne see it", "only Anne sees it", "", ""],
        "baby": "baby",
        "parent": "parent",
        "alt": "Four small figures. 1: a marble goes into a basket while Sally and Anne see it. 2: the marble goes from "
               "the basket into a box while only Anne sees it. 3: a question mark over the basket, where Sally will "
               "look. Joint attention: a baby and a parent each joined by a line to the same toy, and to each other.",
    },
    "nl": {
        "panels": ["1. in de mand", "2. in de doos", "3. hier zoekt Sally", "gedeelde aandacht"],
        "seen": ["Sally en Anne zien het", "alleen Anne ziet het", "", ""],
        "baby": "baby",
        "parent": "ouder",
        "alt": "Vier kleine figuren. 1: een knikker gaat in een mand terwijl Sally en Anne kijken. 2: de knikker gaat "
               "uit de mand in een doos terwijl alleen Anne kijkt. 3: een vraagteken boven de mand, waar Sally gaat "
               "zoeken. Gedeelde aandacht: een baby en een ouder, elk met een lijn verbonden met hetzelfde speeltje, "
               "en met elkaar.",
    },
}


def _basket(x: float, y: float) -> str:
    """A basket in ink with its top middle at (x, y): wider at the top, with one band of weave."""
    pts = f"{x - 13:.1f},{y:.1f} {x + 13:.1f},{y:.1f} {x + 9:.1f},{y + 16:.1f} {x - 9:.1f},{y + 16:.1f}"
    return (f'<polygon points="{pts}" style="fill:none;stroke:var(--ea-ink);stroke-width:1.4"/>'
            + _line(x - 11.5, y + 6, x + 11.5, y + 6, "var(--ea-ink-3)", 1))


def _box(x: float, y: float) -> str:
    """A box in ink with its top middle at (x, y), with a lid."""
    return (_rect(x - 11, y, 22, 16, "none", "var(--ea-ink)", rx=1)
            + _line(x - 13, y, x + 13, y, "var(--ea-ink)", 1.8))


def _marble(x: float, y: float) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" style="fill:var(--ea-ink)"/>'


def idea_picture(lang: str) -> str:
    """Four panels in ink: the marble into the basket, into the box, where Sally looks, and joint attention."""
    w = IDEA_TEXT[_lang(lang)]
    parts = []
    for i, name in enumerate(w["panels"]):
        x0 = 4 + i * 81
        parts.append(_rect(x0, 6, 78, 76, "none", "var(--ea-line)", rx=4))
        parts.append(_t(x0 + 39, 94, name, 7, 600, "var(--ea-ink-2)", "middle"))
        if w["seen"][i]:
            parts.append(_t(x0 + 39, 104, w["seen"][i], 6.5, 400, "var(--ea-ink-2)", "middle"))
        if i < 3:
            parts.append(_basket(x0 + 21, 50) + _box(x0 + 57, 50))
            if i == 0:
                parts.append(_marble(x0 + 21, 46))
                parts.append(_line(x0 + 21, 24, x0 + 21, 40, "var(--ea-ink-2)", 1))
            elif i == 1:
                parts.append(_marble(x0 + 57, 46))
                parts.append(f'<path d="M {x0 + 21:.1f} 44 Q {x0 + 39:.1f} 18 {x0 + 55:.1f} 40" '
                             'style="fill:none;stroke:var(--ea-ink-2);stroke-width:1"/>')
            else:
                parts.append(_t(x0 + 21, 38, "?", 14, 700, "var(--ea-ink)", "middle"))
        else:
            bx, px, ty = x0 + 16, x0 + 62, 24
            parts.append(_rect(x0 + 34, ty - 5, 10, 10, "none", "var(--ea-ink)", rx=1))
            for x in (bx, px):
                parts.append(f'<circle cx="{x:.1f}" cy="62.0" r="4.5" style="fill:var(--ea-ink)"/>')
                parts.append(_line(x, 57, x0 + 39, ty + 6, "var(--ea-ink-2)", 1))
            parts.append(_line(bx + 6, 62, px - 6, 62, "var(--ea-ink-2)", 1))
            parts.append(_t(bx, 76, w["baby"], 6.5, 400, "var(--ea-ink-2)", "middle"))
            parts.append(_t(px, 76, w["parent"], 6.5, 400, "var(--ea-ink-2)", "middle"))
    return _svg(110, w["alt"], parts)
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
        "believes": {
            "title": "Your believes() on a longer story",
            "intro": "A made-up story of four moves: the marble goes into the basket, the box, the bag and the box "
                     "again, and the initials under each move say who saw it. Each row is what your `believes` says "
                     "that person thinks after the move; the bottom row is where the marble really is.",
            "none": "Once your `believes` gives back a place for every person after every move, the rows appear "
                    "here.",
            "right": "Right: each person follows only what that person saw. After the fourth move, Anne is right "
                     "again by luck, without seeing the marble come back: where would Anne have looked after the "
                     "third move?",
            "off": "Some answers differ from the course's, marked with a dashed box. Does your `if` take a move only "
                   "when `person` saw it?",
        },
        "joint": {
            "title": "Your joint() on ten moments",
            "intro": "A made-up record of where a baby and a parent look, moment by moment: a square is a toy, a "
                     "circle a ball, a cup a cup, and a triangle a look at the other. A dot under a moment means "
                     "your `joint` counts it.",
            "none": "Once your `joint` gives back a whole number for every part of the record, the dots appear "
                    "here.",
            "right": "Right: four moments where both look at the same thing and the baby then looks back at the "
                     "parent. Six times, both look at the same thing: why does the rule ask for more?",
            "off": "Some moments differ from the course's, marked with a dashed box. Does your test ask whether the "
                   "baby looks back at the parent in the next moment, and not just somewhere else?",
        },
        "really": "really",
        "places": {"basket": "basket", "box": "box", "bag": "bag"},
        "names": {"baby": "baby", "parent": "parent"},
        "things": {"toy": "toy", "ball": "ball", "cup": "cup", "look": "looks at the other"},
        "result": "joint: {n}",
        "alt_believes": "what each person thinks after each move, and where the marble really is: {values}",
        "alt_joint": "the moments your joint counts, of ten: {values}; in all: {n}",
    },
    "nl": {
        "believes": {
            "title": "Je believes() op een langer verhaal",
            "intro": "Een verzonnen verhaal van vier verplaatsingen: de knikker gaat in de mand, de doos, de tas en "
                     "weer de doos, en de letters onder elke verplaatsing zeggen wie het zag. Elke rij is wat je "
                     "`believes` zegt dat deze persoon denkt na de verplaatsing; de onderste rij is waar de knikker "
                     "echt is.",
            "none": "Zodra je `believes` voor elke persoon na elke verplaatsing een plek teruggeeft, verschijnen "
                    "hier de rijen.",
            "right": "Goed: elke persoon volgt alleen wat deze persoon zelf zag. Na de vierde verplaatsing heeft Anne "
                     "weer gelijk, bij toeval, zonder de knikker terug te zien gaan: waar had Anne gezocht na de "
                     "derde verplaatsing?",
            "off": "Sommige antwoorden wijken af van de course; daar staat een gestippeld kader. Neemt je `if` een "
                   "verplaatsing alleen mee als `person` deze verplaatsing zag?",
        },
        "joint": {
            "title": "Je joint() op tien momenten",
            "intro": "Een verzonnen verslag van waar een baby en een ouder kijken, moment voor moment: een vierkant "
                     "is een speeltje, een cirkel een bal, een beker een beker, en een driehoek een blik naar de "
                     "ander. Een stip onder een moment betekent dat je `joint` het moment telt.",
            "none": "Zodra je `joint` voor elk deel van het verslag een heel getal teruggeeft, verschijnen hier de "
                    "stippen.",
            "right": "Goed: vier momenten waarop beiden naar hetzelfde kijken en de baby daarna terugkijkt naar de "
                     "ouder. Zes keer kijken beiden naar hetzelfde: waarom vraagt de regel meer?",
            "off": "Sommige momenten wijken af van de course; daar staat een gestippeld kader. Vraagt je test of de "
                   "baby in het volgende moment terugkijkt naar de ouder, en niet alleen ergens anders heen?",
        },
        "really": "echt",
        "places": {"basket": "mand", "box": "doos", "bag": "tas"},
        "names": {"baby": "baby", "parent": "ouder"},
        "things": {"toy": "speeltje", "ball": "bal", "cup": "beker", "look": "kijkt naar de ander"},
        "result": "joint: {n}",
        "alt_believes": "wat elke persoon denkt na elke verplaatsing, en waar de knikker echt is: {values}",
        "alt_joint": "de momenten die je joint telt, van tien: {values}; in totaal: {n}",
    },
}


def _place(value, lang: str) -> str:
    """A place as the picture shows it: its name in the lesson's language, or the learner's own value, cut short."""
    names = YOURS_TEXT[lang]["places"]
    text_ = names.get(value, value) if type(value) is str else repr(value)
    return text_ if len(text_) <= 9 else text_[:8] + "…"


def _bx(j: int) -> float:
    return 92 + j * 66


def believes_svg(got: list, lang: str) -> tuple:
    """For every person a row of what the learner's believes says after each move, and the real place below; a
    dashed box where the course says otherwise."""
    words_ = YOURS_TEXT[lang]
    course = numbers()
    parts, off = [], False
    for j, event in enumerate(LONG_STORY):
        parts.append(_t(_bx(j), 12, f"{j + 1}. {_place(event['to'], lang)}", 7, 600, "var(--ea-ink-2)", "middle"))
        parts.append(_t(_bx(j), 22, " ".join(p[0] for p in event["seen_by"]), 6.5, 400, "var(--ea-ink-3)", "middle"))
    for i, person in enumerate(PEOPLE):
        y = 40 + i * 16
        parts.append(_t(4, y, person, 7, 600, "var(--ea-ink-2)"))
        for j in range(len(LONG_STORY)):
            value = got[i][j]
            wrong = value != course["grid"][i][j]
            if wrong:
                off = True
                parts.append(_rect(_bx(j) - 28, y - 9, 56, 12, "none", "var(--ea-ink-3)", "2 1.5", 2))
            color = "var(--ea-loss-text)" if wrong else "var(--ea-pred)"
            parts.append(_t(_bx(j), y, _place(value, lang), 7, 700, color, "middle"))
    parts.append(_line(4, 81, 322, 81, "var(--ea-line)", 1))
    parts.append(_t(4, 93, words_["really"], 7, 600, "var(--ea-ink-2)"))
    for j, place in enumerate(course["truth"]):
        parts.append(_t(_bx(j), 93, _place(place, lang), 7, 400, "var(--ea-ink)", "middle"))
    values = "; ".join(f"{p}: " + ", ".join(_place(v, lang) for v in row) for p, row in zip(PEOPLE, got))
    values += f"; {words_['really']}: " + ", ".join(_place(v, lang) for v in course["truth"])
    return _svg(100, words_["alt_believes"].format(values=values), parts), off


def _jx(k: int) -> float:
    return 58 + k * 28


def _thing(code, x: float, y: float, other: str) -> str:
    """What someone looks at, in ink: a toy as a square, a ball as a circle, a cup, the other person as a triangle
    pointing at the other row, and anything else as a question mark."""
    ink = "fill:none;stroke:var(--ea-ink);stroke-width:1.3"
    if code == "toy":
        return _rect(x - 3.5, y - 3.5, 7, 7, "none", "var(--ea-ink)", rx=1)
    if code == "ball":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.8" style="{ink}"/>'
    if code == "cup":
        return (f'<polygon points="{x - 4:.1f},{y - 4:.1f} {x + 4:.1f},{y - 4:.1f} {x + 3:.1f},{y + 4:.1f} '
                f'{x - 3:.1f},{y + 4:.1f}" style="{ink}"/>')
    if code == other:
        tip = 4 if other == "parent" else -4
        return (f'<polygon points="{x - 4:.1f},{y - tip:.1f} {x + 4:.1f},{y - tip:.1f} {x:.1f},{y + tip:.1f}" '
                'style="fill:var(--ea-ink)"/>')
    return _t(x, y + 3, "?", 8, 700, "var(--ea-ink-2)", "middle")


def joint_svg(marks: list, total: int, lang: str) -> tuple:
    """The record in two rows, a dot in the learner's color under every moment the learner's joint counts, and the
    learner's total; a dashed box where the course says otherwise."""
    words_ = YOURS_TEXT[lang]
    want = [1 if (MOMENTS[k]["baby"] == MOMENTS[k]["parent"] and MOMENTS[k + 1]["baby"] == "parent") else 0
            for k in range(len(MOMENTS) - 1)]
    parts, off = [], False
    for n, (code, label) in enumerate((("toy", "toy"), ("ball", "ball"), ("cup", "cup"), ("parent", "look"))):
        x = 8 + n * 62
        parts.append(_thing(code, x, 8, "parent") + _t(x + 7, 10.5, words_["things"][label], 6.5, 400,
                                                         "var(--ea-ink-2)"))
    for row, (who, other, y) in enumerate((("baby", "parent", 32), ("parent", "baby", 52))):
        parts.append(_t(4, y + 2.5, words_["names"][who], 7, 600, "var(--ea-ink-2)"))
        for k, moment in enumerate(MOMENTS):
            parts.append(_thing(moment[who], _jx(k), y, other))
    for k in range(len(MOMENTS) - 1):
        if marks[k] != want[k]:
            off = True
            parts.append(_rect(_jx(k) - 6, 66, 12, 12, "none", "var(--ea-ink-3)", "2 1.5", 2))
        if marks[k] >= 1:
            parts.append(f'<circle cx="{_jx(k):.1f}" cy="72.0" r="3.2" style="fill:var(--ea-pred)"/>')
    wrong_total = total != joint(MOMENTS)
    off = off or wrong_total
    color = "var(--ea-loss-text)" if wrong_total else "var(--ea-pred)"
    parts.append(_t(326, 92, words_["result"].format(n=total), 7.5, 700, color, "end"))
    values = ", ".join(str(k + 1) for k in range(len(MOMENTS) - 1) if marks[k] >= 1)
    return _svg(98, words_["alt_joint"].format(values=values or "-", n=total), parts), off


def believes_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["believes"]
    fn = _fn(seen)

    def run_():
        grid = []
        for person in PEOPLE:
            row = []
            for j in range(len(LONG_STORY)):
                value = fn(copy.deepcopy(LONG_STORY[:j + 1]), person)
                if type(value) is not str:
                    raise ValueError("not a place")
                row.append(value)
            grid.append(row)
        return grid

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = believes_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def joint_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["joint"]
    fn = _fn(seen)

    def run_():
        counts = []
        for j in range(len(MOMENTS) + 1):
            value = fn(copy.deepcopy(MOMENTS[:j]))
            if type(value) is not int or value < 0 or value > len(MOMENTS):
                raise ValueError("not a count")
            counts.append(value)
        return counts

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    marks = [got[k + 2] - got[k + 1] for k in range(len(MOMENTS) - 1)]
    svg, off = joint_svg(marks, got[-1], lang)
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

# exercise 1: believes
_P_HEAD = ("def believes(events, person):\n"
           "    place = \"?\"\n"
           "    for event in events:\n")
_P_END = ("            place = event[\"to\"]\n"
          "    return place\n")


def _pg(fill: str) -> str:
    return _P_HEAD + f"        if {fill}:\n" + _P_END


_P_START = _pg("...")
_P = _pg('person in event["seen_by"]')
_P_TRUTH = _pg('len(event["seen_by"]) > 0')
_P_NOT = _pg('person not in event["seen_by"]')
_P_ALONE = _pg('event["seen_by"] == [person]')
_P_SALLY = _pg('"Sally" in event["seen_by"]')

# exercise 2: joint
_J_HEAD = ("def joint(moments):\n"
           "    count = 0\n"
           "    for k in range(len(moments) - 1):\n"
           "        now = moments[k]\n")
_J_END = ("            count = count + 1\n"
          "    return count\n")


def _jg(fill: str) -> str:
    return _J_HEAD + f'        if now["baby"] == now["parent"] and {fill}:\n' + _J_END


_J_START = _jg("...")
_J = _jg('moments[k + 1]["baby"] == "parent"')
_J_NEVER = _jg('moments[k + 1] == "parent"')
_J_PARENT = _jg('moments[k + 1]["parent"] == "baby"')
_J_BEFORE = _jg('moments[k - 1]["baby"] == "parent"')
_J_AWAY = _jg('moments[k + 1]["baby"] != now["baby"]')

EXERCISES = {
    "believes": FunctionBox(
        name="believes",
        function="believes",
        start=_P_START,
        solution=_P,
        visible=[(STORY, "Sally"),
                 ([{"to": "box", "seen_by": ["Sally"]}, {"to": "bag", "seen_by": ["Sally", "Anne"]}], "Sally"),
                 ([{"to": "basket", "seen_by": ["Anne"]}], "Sally")],
        hidden=[(STORY, "Anne"), ([], "Sally"), (LONG_STORY, "Noor"), (LONG_STORY[:3], "Anne"), (LONG_STORY, "Sally"),
                (LONG_STORY[:3], "Sally"), ([{"to": "bag", "seen_by": []}], "Noor"),
                ([{"to": "box", "seen_by": ["Noor", "Sally"]}, {"to": "basket", "seen_by": ["Anne"]}], "Noor")],
        python_values=True,
        first=[_DOTS],
        picture=believes_picture,
        mistakes=[
            Mistake("truth", wrong=_P_TRUTH,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function follows every move that anyone saw, so `person` always knows where the marble really is. Which moves can change what `person` thinks?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie volgt elke verplaatsing die iemand zag, dus weet `person` altijd waar de knikker echt is. Welke verplaatsingen kunnen veranderen wat `person` denkt?"),
            Mistake("not", wrong=_P_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function follows exactly the moves that `person` did not see. Which moves should it follow?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie volgt precies de verplaatsingen die `person` niet zag. Welke verplaatsingen hoort de functie te volgen?"),
            Mistake("alone", wrong=_P_ALONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function only follows a move that `person` saw alone, and skips one that `person` saw together with others. Does it matter who else saw the move?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie volgt alleen een verplaatsing als alleen `person` de verplaatsing zag, en slaat een verplaatsing over als `person` deze samen met anderen zag. Maakt het uit wie de verplaatsing nog meer zag?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for a move that `person` saw: the names of everyone who saw the move are in the list `event[\"seen_by\"]`.",
                      "nl": "Vervang de `...` door de test voor een verplaatsing die `person` zag: de namen van iedereen die de verplaatsing zag, staan in de lijst `event[\"seen_by\"]`."},
            "arguments": {"en": "The check calls `{call}`, with a list of moves and a name, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(events, person)`?",
                          "nl": "De check roept `{call}` aan, met een lijst verplaatsingen en een naam, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(events, person)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function follow exactly the moves that `person` saw, and only those?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Volgt je functie precies de verplaatsingen die `person` zag, en alleen deze?"},
            "almost": {"en": "Right for the cases the check shows first, which all ask about Sally. But `{call}` gives `{got}`, and it should give `{want}`: here, the check asks about someone else. Do you test for `person`, the name the call gives?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien; deze gaan allemaal over Sally. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier vraagt de check naar iemand anders. Test je op `person`, de naam die de aanroep meegeeft?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return place`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return place`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: after which move is Noor the only one who knows where the marble is?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: na welke verplaatsing weet alleen Noor waar de knikker is?"},
        },
    ),
    "joint": FunctionBox(
        name="joint",
        function="joint",
        start=_J_START,
        solution=_J,
        visible=[([{"baby": "toy", "parent": "toy"}, {"baby": "parent", "parent": "toy"}],),
                 ([{"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "ball"},
                   {"baby": "cup", "parent": "cup"}],),
                 ([{"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "ball"},
                   {"baby": "ball", "parent": "ball"}, {"baby": "parent", "parent": "baby"}],)],
        hidden=[(MOMENTS,), ([],), ([{"baby": "toy", "parent": "toy"}],),
                ([{"baby": "toy", "parent": "toy"}, {"baby": "ball", "parent": "toy"}],),
                ([{"baby": "parent", "parent": "baby"}, {"baby": "parent", "parent": "baby"}],),
                ([{"baby": "cup", "parent": "cup"}, {"baby": "parent", "parent": "cup"},
                  {"baby": "cup", "parent": "cup"}, {"baby": "parent", "parent": "cup"}],),
                ([{"baby": "ball", "parent": "toy"}, {"baby": "parent", "parent": "toy"}],),
                ([{"baby": "ball", "parent": "ball"}, {"baby": "ball", "parent": "baby"},
                  {"baby": "parent", "parent": "baby"}],)],
        python_values=True,
        first=[_DOTS],
        picture=joint_picture,
        mistakes=[
            Mistake("never", wrong=_J_NEVER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your second test is never true, so your function counts no moment at all, in any case. A moment is a dictionary with two looks: do you compare one look of the next moment with `\"parent\"`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je tweede test is nooit waar, dus telt je functie in geen enkel geval een moment. Een moment is een dictionary met twee blikken: vergelijk je één blik van het volgende moment met `\"parent\"`?"),
            Mistake("parent", wrong=_J_PARENT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your second test asks whether the parent looks at the baby in the next moment. In the rule of this lesson, who looks back at whom?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je tweede test vraagt of de ouder in het volgende moment naar de baby kijkt. Wie kijkt in de regel van deze les terug naar wie?"),
            Mistake("before", wrong=_J_BEFORE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your second test looks at the moment before, `moments[k - 1]`. The look back comes after the shared look: which moment comes right after `now`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je tweede test kijkt naar het vorige moment, `moments[k - 1]`. De blik terug komt na de gedeelde blik: welk moment komt direct na `now`?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the second test: in the next moment, at place `k + 1` of `moments`, the baby looks at the parent.",
                      "nl": "Vervang de `...` door de tweede test: in het volgende moment, op plek `k + 1` van `moments`, kijkt de baby naar de ouder."},
            "arguments": {"en": "The check calls `{call}`, with one list of moments, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(moments)`?",
                          "nl": "De check roept `{call}` aan, met één lijst momenten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(moments)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your second test ask whether the baby looks at the parent in the next moment?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Vraagt je tweede test of de baby in het volgende moment naar de ouder kijkt?"},
            "almost": {"en": "Right for the cases the check shows first, where the baby, after a shared look, either keeps looking or looks back at the parent. But `{call}` gives `{got}`, and it should give `{want}`: here, the baby looks away to something else. Does your test ask where the baby looks next?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar de baby na een gedeelde blik blijft kijken of terugkijkt naar de ouder. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier kijkt de baby weg, naar iets anders. Vraagt je test waar de baby daarna naar kijkt?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return count`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return count`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: in which moments do the baby and the parent look at the same thing, without a look back?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: op welke momenten kijken de baby en de ouder naar hetzelfde, zonder blik terug?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["believes", "joint", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("believes", _P_START, "empty", None),
    ("believes", "", "empty", None),
    ("believes", _P, "correct", None),
    ("believes", _pg('event["seen_by"].count(person) > 0'), "correct", None),
    ("believes", _P_TRUTH, "wrong", "truth"),
    ("believes", _P_NOT, "wrong", "not"),
    ("believes", _P_ALONE, "wrong", "alone"),
    ("believes", _P_SALLY, "almost", None),
    ("believes", _pg('event["seen_by"] == person'), "wrong", None),
    ("believes", _pg('persn in event["seen_by"]'), "error", None),
    ("believes", _P.replace("def believes(events, person):", "def believes(events):"), "error", "arguments"),
    ("believes", _P.replace("    return place\n", "    if place == \"!\":\n        return place\n"), "wrong", "unreached"),
    ("believes", _P.replace("    return place\n", "    result = place\n"), "wrong", "no-return"),
    ("believes", _P.replace("    return place\n", "    print(place)\n"), "wrong", "prints"),
    ("believes", _P.replace("    place = \"?\"\n", "    place = \"?\"\n    extra = ...\n"), "wrong", "dots-left"),
    ("believes", "x = 1\n", "wrong", "no-function"),
    ("joint", _J_START, "empty", None),
    ("joint", "", "empty", None),
    ("joint", _J, "correct", None),
    ("joint", _jg('"parent" == moments[k + 1]["baby"]'), "correct", None),
    ("joint", _J_NEVER, "wrong", "never"),
    ("joint", _jg('now["baby"] == "parent"'), "wrong", "never"),
    ("joint", _J_PARENT, "wrong", "parent"),
    ("joint", _J_BEFORE, "wrong", "before"),
    ("joint", _J_AWAY, "almost", None),
    ("joint", _jg('moments[k + 1]["baby"] != "parent"'), "wrong", None),
    ("joint", _jg('moment[k + 1]["baby"] == "parent"'), "error", None),
    ("joint", _J.replace("def joint(moments):", "def joint(moments, k):"), "error", "arguments"),
    ("joint", _J.replace("    return count\n", "    if count < 0:\n        return count\n"), "wrong", "unreached"),
    ("joint", _J.replace("    return count\n", "    result = count\n"), "wrong", "no-return"),
    ("joint", _J.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("joint", _J.replace("    count = 0\n", "    count = 0\n    extra = ...\n"), "wrong", "dots-left"),
    ("joint", "x = 1\n", "wrong", "no-function"),
]
