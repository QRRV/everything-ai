# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-artificial-beings: stories of made beings, long before computers and after them. The
golem of Jewish folklore and the Prague story told from the early 19th century; the automata of Jaquet-Droz
(1768 to 1774); Mary Shelley's "Frankenstein" (1818); Karel Čapek's play R.U.R. (1920), which gave the word robot;
and the few types that films, books and games keep returning to. The learner writes count_types, how many stories of
each type a dictionary holds, and earliest, the oldest story of each type. The pictures put the lesson's 15 stories
on a timeline, with the learner's counts and the learner's oldest stories. And a choice about where the word robot
comes from.

Sources, read on 29 November 2026: The MIT Press Reader, "The Czech play that gave us the word 'robot'" (the first
edition of R.U.R., Prague, 1920, with a cover by Josef Čapek; the premiere in Prague in 1921; robota, forced labor;
robots that are neither metallic nor mechanical; the revolt); Wikipedia, Jaquet-Droz automata (1768 to 1774, Pierre
and Henri-Louis Jaquet-Droz and Jean-Frédéric Leschot, the writer, the musician and the draughtsman, a text of up to
40 letters coded on a wheel, the Musée d'Art et d'Histoire of Neuchâtel); Wikipedia, Golem (clay or mud, the Prague
story linked to the late-16th-century rabbi Judah Loew ben Bezalel and told in German literature from the early 19th
century, emet and met, the rampage in some versions); Wikipedia, Frankenstein (published anonymously in London on
1 January 1818, the experiment, the creature without a name); Wikipedia, List of artificial intelligence films (the
years of the films); The Conversation, "What 70 years of AI on film can tell us about the human relationship with
artificial intelligence" (2024) (Robby in "Forbidden Planet", 1956); Kirkus Reviews on "Klara and the Sun" (2021).
"The Last Question" is Isaac Asimov's story of 1956, and "Portal" Valve's game of 2007. The four types, and the type
of each story, are the course's own choice. Every value a learner's code gives back is shown through html.escape."""
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-artificial-beings"
LANGS = ("en", "nl")

# ======== the stories =====================================================================================================

# Each story with its type; the order is not the order in time.
STORIES = {
    "The Iron Giant": "companion",
    "Frankenstein": "rebel",
    "Star Wars": "helper",
    "The Last Question": "outgrows",
    "R.U.R.": "rebel",
    "Klara and the Sun": "companion",
    "Forbidden Planet": "helper",
    "2001: A Space Odyssey": "rebel",
    "Colossus: The Forbin Project": "outgrows",
    "A.I. Artificial Intelligence": "companion",
    "Blade Runner": "rebel",
    "WALL-E": "helper",
    "Transcendence": "outgrows",
    "The Terminator": "rebel",
    "Portal": "rebel",
}

YEARS = {
    "The Iron Giant": 1999,
    "Frankenstein": 1818,
    "Star Wars": 1977,
    "The Last Question": 1956,
    "R.U.R.": 1920,
    "Klara and the Sun": 2021,
    "Forbidden Planet": 1956,
    "2001: A Space Odyssey": 1968,
    "Colossus: The Forbin Project": 1970,
    "A.I. Artificial Intelligence": 2001,
    "Blade Runner": 1982,
    "WALL-E": 2008,
    "Transcendence": 2014,
    "The Terminator": 1984,
    "Portal": 2007,
}

KINDS = ["rebel", "helper", "companion", "outgrows"]   # the rows of the pictures, top to bottom


def count_types(stories: dict) -> dict:
    """How many stories of each type the dictionary holds."""
    counts = {}
    for title in stories:
        kind = stories[title]
        if kind in counts:
            counts[kind] = counts[kind] + 1
        else:
            counts[kind] = 1
    return counts


def earliest(stories: dict, years: dict) -> dict:
    """The title of the oldest story of each type."""
    first = {}
    for title in stories:
        kind = stories[title]
        if kind not in first or years[title] < years[first[kind]]:
            first[kind] = title
    return first


def numbers() -> dict:
    """The numbers the lesson's text and tests use."""
    counts = count_types(STORIES)
    first = earliest(STORIES, YEARS)
    return {"counts": counts, "first": first, "stories": len(STORIES),
            "oldest": min(YEARS[t] for t in STORIES), "newest": max(YEARS[t] for t in STORIES)}


# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size}px;'
            f'font-weight:{weight};fill:{fill}">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "var(--ea-page)", width: float = 1.2,
         dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


KIND_NAMES = {
    "en": {"rebel": "rebel", "helper": "helper", "companion": "companion", "outgrows": "outgrows us"},
    "nl": {"rebel": "rebel", "helper": "helper", "companion": "metgezel", "outgrows": "ontgroeit ons"},
}

IDEA_TEXT = {
    "en": {"title": "The lesson's {n} stories, from {oldest} to {newest}",
           "count": "stories",
           "alt": "A timeline from 1800 to 2030 with four rows: rebel, helper, companion and outgrows us. Each of the "
                  "lesson's {n} stories is a dot in the row of its type, at its year. The rebel row has {rebel} dots, "
                  "from {first_rebel} on; the other rows have 3 each, all from the 20th century on."},
    "nl": {"title": "De {n} verhalen van de les, van {oldest} tot {newest}",
           "count": "verhalen",
           "alt": "Een tijdlijn van 1800 tot 2030 met vier rijen: rebel, helper, metgezel en ontgroeit ons. Elk van "
                  "de {n} verhalen van de les is een stip in de rij van het type, bij het jaar. De rij rebel heeft "
                  "{rebel} stippen, vanaf {first_rebel}; de andere rijen hebben er elk 3, allemaal vanaf de twintigste "
                  "eeuw."},
}

_X0, _X1 = 92, 262          # the years 1800 and 2030
_Y_FIRST, _ROW = 46, 38     # the first row, and the space between rows


def _x(year: int) -> float:
    return _X0 + (year - 1800) * (_X1 - _X0) / 230


def _row_y(k: int) -> float:
    return _Y_FIRST + k * _ROW


def _timeline(lang: str, title: str) -> tuple:
    """The rows of the four types with a dot for each story, and the axis; gives the parts and the height."""
    names = KIND_NAMES[lang]
    parts = [_t(4, 16, title, 11, 600)]
    for k, kind in enumerate(KINDS):
        y = _row_y(k)
        parts += [_t(4, y + 4, names[kind], 11, 600, "var(--ea-ink)"),
                  _line(_X0, y, _X1, y, "var(--ea-line)", 1)]
        for story in STORIES:
            if STORIES[story] == kind:
                parts.append(_dot(_x(YEARS[story]), y, 4.2, "var(--ea-ink-2)"))
    bottom = _row_y(len(KINDS) - 1) + 24
    parts.append(_line(_X0, bottom, _X1, bottom, "var(--ea-ink-3)", 1))
    for year in (1800, 1850, 1900, 1950, 2000):
        parts += [_line(_x(year), bottom, _x(year), bottom + 4, "var(--ea-ink-3)", 1),
                  _t(_x(year), bottom + 16, str(year), 10.5, 400, "var(--ea-ink-2)", "middle")]
    return parts, bottom + 24


def _heading(lang: str) -> str:
    f = numbers()
    return IDEA_TEXT[lang]["title"].format(n=f["stories"], oldest=f["oldest"], newest=f["newest"])


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    f = numbers()
    parts, height = _timeline(lang, _heading(lang))
    parts.append(_t(326, 34, w["count"], 10.5, 400, "var(--ea-ink-2)", "end"))
    for k, kind in enumerate(KINDS):
        parts.append(_t(326, _row_y(k) + 4, str(f["counts"][kind]), 12, 600, "var(--ea-ink)", "end"))
    alt = w["alt"].format(n=f["stories"], rebel=f["counts"]["rebel"], first_rebel=YEARS[f["first"]["rebel"]])
    return _svg(height, alt, parts)


# ======== what the learner's function makes ==============================================================================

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
        "count_types": {
            "title": "Your counts",
            "intro": "Your `count_types` on the lesson's 15 stories, beside the course's count for each type.",
            "none": "Your `count_types` does not give back a dictionary of whole numbers yet: the picture appears when it does.",
            "right": "Your counts are the course's: {rebel} rebels and 3 of each other type. The rebel is the oldest type in the list, and the most common one.",
            "off": "Your counts differ from the course's in a row with a purple number. Does each story add 1 to the count of its type?",
            "extra": "Your dictionary also has keys that are not one of the four types: {keys}.",
            "yours": "yours",
            "course": "course",
            "alt": "A timeline with a row for each type and a dot for each story. At the right, two columns of numbers: your count for each type, and the course's count.",
        },
        "earliest": {
            "title": "Your oldest stories",
            "intro": "Your `earliest` on the lesson's 15 stories: a ring around the story it gives for each type.",
            "none": "Your `earliest` does not give back a dictionary of titles yet: the picture appears when it does.",
            "right": "Your oldest stories are the course's: \"{rebel}\" ({rebel_year}) is the oldest rebel, more than a century before the first helper, companion and mind that outgrows us in the list.",
            "off": "A purple ring is not the oldest story of its row; a dashed ring is. Do you compare the years of the two stories?",
            "alt": "A timeline with a row for each type and a dot for each story. Your function's story for each type has a ring and its title; a dashed ring marks the course's story where yours differs.",
        },
    },
    "nl": {
        "count_types": {
            "title": "Jouw tellingen",
            "intro": "Jouw `count_types` op de 15 verhalen van de les, naast de telling van de course voor elk type.",
            "none": "Je `count_types` geeft nog geen dictionary met gehele getallen terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je tellingen zijn gelijk aan de tellingen van de course: {rebel} rebellen en 3 van elk ander type. De rebel is het oudste type in de lijst, en het type dat het vaakst voorkomt.",
            "off": "Je tellingen verschillen van de tellingen van de course in een rij met een paars getal. Telt elk verhaal 1 op bij het eigen type?",
            "extra": "Je dictionary heeft ook keys buiten de vier types: {keys}.",
            "yours": "jij",
            "course": "course",
            "alt": "Een tijdlijn met een rij voor elk type en een stip voor elk verhaal. Rechts twee kolommen met getallen: jouw telling voor elk type, en de telling van de course.",
        },
        "earliest": {
            "title": "Jouw oudste verhalen",
            "intro": "Jouw `earliest` op de 15 verhalen van de les: een ring om het verhaal dat je functie voor elk type geeft.",
            "none": "Je `earliest` geeft nog geen dictionary met titels terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je oudste verhalen zijn gelijk aan de verhalen van de course: \"{rebel}\" ({rebel_year}) is de oudste rebel, meer dan een eeuw eerder dan de eerste helper, metgezel en geest die ons ontgroeit in de lijst.",
            "off": "Een paarse ring staat niet om het oudste verhaal van de rij; een gestippelde ring wel. Vergelijk je de jaren van de twee verhalen?",
            "alt": "Een tijdlijn met een rij voor elk type en een stip voor elk verhaal. Voor elk type heeft het verhaal van jouw functie een ring en de titel; een gestippelde ring geeft het verhaal van de course aan waar jouw verhaal verschilt.",
        },
    },
}


def _whole(n) -> bool:
    return type(n) is int and -100_000 <= n <= 100_000


def count_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["count_types"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(dict(STORIES)))
    if type(got) is not dict or not all(_whole(v) for v in got.values()):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    parts, height = _timeline(lang, _heading(lang))
    parts += [_t(284, 34, w["yours"], 10, 400, "var(--ea-ink-2)", "end"),
              _t(326, 34, w["course"], 10, 400, "var(--ea-ink-2)", "end")]
    for k, kind in enumerate(KINDS):
        y = _row_y(k) + 4
        mine = got.get(kind)
        right = mine == f["counts"][kind]
        parts += [_t(284, y, "–" if mine is None else str(mine), 12, 600,
                     "var(--ea-ink)" if right else "var(--ea-loss-text)", "end"),
                  _t(326, y, str(f["counts"][kind]), 12, 400, "var(--ea-ink-2)", "end")]
    svg = _svg(height, w["alt"], parts)
    extra = [k for k in got if k not in KINDS]
    if got == f["counts"]:
        said = _note(w["right"].format(rebel=f["counts"]["rebel"]))
    else:
        said = _note(w["off"], _LOSS_UI)
        if extra:
            said += _note(w["extra"].format(keys=", ".join(repr(k) for k in extra[:4])), _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def earliest_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["earliest"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(dict(STORIES), dict(YEARS)))
    if type(got) is not dict or not all(type(v) is str for v in got.values()):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    parts, height = _timeline(lang, _heading(lang))
    for k, kind in enumerate(KINDS):
        y = _row_y(k)
        mine, right = got.get(kind), f["first"][kind]
        if mine != right:
            parts.append(_dot(_x(YEARS[right]), y, 8, "none", "var(--ea-ink-3)", 1.2, "2 2"))
        if mine in YEARS and STORIES[mine] == kind:
            x = _x(YEARS[mine])
            color = "var(--ea-ink)" if mine == right else "var(--ea-loss)"
            text_color = "var(--ea-ink)" if mine == right else "var(--ea-loss-text)"
            parts += [_dot(x, y, 8, "none", color, 1.6),
                      _t(x, y + 19, mine, 9.5, 600, text_color, "start" if x < 170 else "end")]
    svg = _svg(height, w["alt"], parts)
    if got == f["first"]:
        said = _note(w["right"].format(rebel=f["first"]["rebel"], rebel_year=YEARS[f["first"]["rebel"]]))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# ======== the exercises ===================================================================================================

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
    "cleared": {"en": "All the code in the box is gone. Undo with Ctrl+Z (on a Mac: Cmd+Z), or open the lesson again: an empty box then begins with the course's lines again.",
                "nl": "Er staat geen code meer in het vak. Maak het ongedaan met Ctrl+Z (op een Mac: Cmd+Z), of open de les opnieuw: een leeg vak begint dan weer met de regels van de course."},
}

# the stories the check shows first
SHOWN = {"The Iron Giant": "companion", "2001: A Space Odyssey": "rebel", "Frankenstein": "rebel", "R.U.R.": "rebel",
         "Star Wars": "helper"}
SHOWN_YEARS = {t: YEARS[t] for t in SHOWN}

# exercise 1: count_types
_C_HEAD = ("def count_types(stories):\n"
           "    counts = {}\n"
           "    for title in stories:\n"
           "        kind = stories[title]\n"
           "        if kind in counts:\n")
_C_TAIL = ("        else:\n"
           "            counts[kind] = 1\n"
           "    return counts\n")


def _c(fill: str) -> str:
    return _C_HEAD + f"            counts[kind] = {fill}\n" + _C_TAIL


_C_START = _c("...")
_C = _c("counts[kind] + 1")
_C_ONE = _c("1")
_C_ALL = _c("len(stories)")
_C_DOUBLE = _c("counts[kind] * 2")

# exercise 2: earliest
_E_HEAD = ("def earliest(stories, years):\n"
           "    first = {}\n"
           "    for title in stories:\n"
           "        kind = stories[title]\n")
_E_TAIL = ("            first[kind] = title\n"
           "    return first\n")


def _e(fill: str) -> str:
    return _E_HEAD + f"        if kind not in first or {fill}:\n" + _E_TAIL


_E_START = _e("...")
_E = _e("years[title] < years[first[kind]]")
_E_LATEST = _e("years[title] > years[first[kind]]")
_E_ABC = _e("title < first[kind]")
_E_ALWAYS = _e("True")

_HIDDEN_STORIES = [
    ({},),
    ({"Portal": "rebel"},),
    ({"Klara and the Sun": "companion", "The Iron Giant": "companion", "A.I. Artificial Intelligence": "companion"},),
    ({"WALL-E": "helper", "Star Wars": "helper", "Forbidden Planet": "helper", "Transcendence": "outgrows"},),
    (dict(STORIES),),
]

EXERCISES = {
    "count_types": FunctionBox(
        name="count_types",
        function="count_types",
        start=_C_START,
        solution=_C,
        visible=[(dict(SHOWN),)],
        hidden=_HIDDEN_STORIES,
        first=[_DOTS],
        picture=count_picture,
        mistakes=[
            Mistake("one", wrong=_C_ONE,
                    en="`{call}` gives {got}, and it should give {want}: every count stays at 1, since a story of a type you already met sets the count back to 1. What was the count before this story?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elke telling blijft 1, want een verhaal van een type dat je al tegenkwam zet de telling terug op 1. Wat was de telling voor dit verhaal?"),
            Mistake("all", wrong=_C_ALL,
                    en="`{call}` gives {got}, and it should give {want}: a type you meet twice gets the number of all the stories. How many stories of this `kind` did you count so far?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een type dat je twee keer tegenkomt krijgt het aantal van alle verhalen. Hoeveel verhalen van deze `kind` telde je tot nu toe?"),
            Mistake("double", wrong=_C_DOUBLE,
                    en="`{call}` gives {got}, and it should give {want}: the count doubles with each story, so 3 rebels count as 4. How much should one story add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de telling verdubbelt bij elk verhaal, dus tellen 3 rebellen als 4. Hoeveel moet één verhaal erbij tellen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the new count of `kind`: the count so far, plus this story.",
                      "nl": "Vervang de `...` door de nieuwe telling van `kind`: de telling tot nu toe, plus dit verhaal."},
            "arguments": {"en": "The check calls `{call}`, with one dictionary, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(stories)`?",
                          "nl": "De check roept `{call}` aan, met één dictionary, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(stories)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each story add 1 to the count of its type?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elk verhaal 1 op bij de telling van het eigen type?"},
            "almost": {"en": "Right for the stories the check shows first. But `{call}` gives {got}, and it should give {want}. Do you use `counts[kind]`, so that it works for every dictionary of stories?",
                       "nl": "Goed voor de verhalen die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruik je `counts[kind]`, zodat het werkt voor elke dictionary met verhalen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return counts`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return counts`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which type has the most stories in the lesson's list?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welk type heeft de meeste verhalen in de lijst van de les?"},
        },
    ),
    "earliest": FunctionBox(
        name="earliest",
        function="earliest",
        start=_E_START,
        solution=_E,
        visible=[(dict(SHOWN), dict(SHOWN_YEARS))],
        hidden=[(case[0], {t: YEARS[t] for t in case[0]}) for case in _HIDDEN_STORIES],
        first=[_DOTS],
        picture=earliest_picture,
        mistakes=[
            Mistake("latest", wrong=_E_LATEST,
                    en="`{call}` gives {got}, and it should give {want}: you keep the newest story of each type. Which year is the oldest, the smaller or the larger one?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt het nieuwste verhaal van elk type. Welk jaar is het oudst, het kleinste of het grootste?"),
            Mistake("abc", wrong=_E_ABC,
                    en="`{call}` gives {got}, and it should give {want}: you compare the titles, so you get the first title in alphabetical order. Where are the years of the stories?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt de titels, dus krijg je de eerste titel op alfabet. Waar staan de jaren van de verhalen?"),
            Mistake("always", wrong=_E_ALWAYS,
                    en="`{call}` gives {got}, and it should give {want}: your condition is always true, so each story replaces the one before, and the last story of each type stays. When should a story replace `first[kind]`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde is altijd waar, dus vervangt elk verhaal het vorige verhaal, en blijft het laatste verhaal van elk type over. Wanneer moet een verhaal `first[kind]` vervangen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a comparison: is this story older than the story in `first[kind]`?",
                      "nl": "Vervang de `...` door een vergelijking: is dit verhaal ouder dan het verhaal in `first[kind]`?"},
            "arguments": {"en": "The check calls `{call}`, with two dictionaries, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(stories, years)`?",
                          "nl": "De check roept `{call}` aan, met twee dictionaries, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(stories, years)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you compare the year of `title` with the year of `first[kind]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijk je het jaar van `title` met het jaar van `first[kind]`?"},
            "almost": {"en": "Right for the stories the check shows first. But `{call}` gives {got}, and it should give {want}. Do you compare years from `years`, so that it works for every dictionary of stories?",
                       "nl": "Goed voor de verhalen die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Vergelijk je jaren uit `years`, zodat het werkt voor elke dictionary met verhalen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return first`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return first`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how old is the oldest rebel, and how old are the oldest stories of the other types?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoe oud is de oudste rebel, en hoe oud zijn de oudste verhalen van de andere types?"},
        },
    ),
}

# The lesson is done when these are correct. "robot" is the choice question at the end.
REQUIRED = ["count_types", "earliest", "robot"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("count_types", _C_START, "empty", None),
    ("count_types", "", "empty", None),
    ("count_types", _C, "correct", None),
    ("count_types", _c("1 + counts[kind]"), "correct", None),
    ("count_types", _C_ONE, "wrong", "one"),
    ("count_types", _C_ALL, "wrong", "all"),
    ("count_types", _C_DOUBLE, "wrong", "double"),
    ("count_types", _c("counts[kind] + 2"), "wrong", None),
    ("count_types", _c("3"), "almost", None),
    ("count_types", _c("count[kind] + 1"), "error", None),
    ("count_types", _C.replace("def count_types(stories):", "def count_types(stories, years):"), "error", "arguments"),
    ("count_types", _C.replace("    return counts\n", "    if len(counts) > 99:\n        return counts\n"), "wrong",
     "unreached"),
    ("count_types", _C.replace("    return counts\n", "    x = counts\n"), "wrong", "no-return"),
    ("count_types", _C.replace("    return counts\n", "    print(counts)\n"), "wrong", "prints"),
    ("count_types", _C.replace("    return counts\n", "    extra = ...\n    return counts\n"), "wrong", "dots-left"),
    ("count_types", "x = 1\n", "wrong", "no-function"),
    ("earliest", _E_START, "empty", None),
    ("earliest", "", "empty", None),
    ("earliest", _E, "correct", None),
    ("earliest", _e("years[first[kind]] > years[title]"), "correct", None),
    ("earliest", _E_LATEST, "wrong", "latest"),
    ("earliest", _E_ABC, "wrong", "abc"),
    ("earliest", _E_ALWAYS, "wrong", "always"),
    ("earliest", _e("False"), "wrong", None),
    ("earliest", _e("title == \"Frankenstein\""), "almost", None),
    ("earliest", _e("years[title] < year[first[kind]]"), "error", None),
    ("earliest", _E.replace("def earliest(stories, years):", "def earliest(stories):"), "error", "arguments"),
    ("earliest", _E.replace("    return first\n", "    if len(first) > 99:\n        return first\n"), "wrong",
     "unreached"),
    ("earliest", _E.replace("    return first\n", "    x = first\n"), "wrong", "no-return"),
    ("earliest", _E.replace("    return first\n", "    print(first)\n"), "wrong", "prints"),
    ("earliest", _E.replace("    return first\n", "    extra = ...\n    return first\n"), "wrong", "dots-left"),
    ("earliest", "x = 1\n", "wrong", "no-function"),
]
