# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-writing-history: who invented backpropagation, and when did AI begin? Sources give
different years, since ideas were found more than once, since a report, a paper, a machine and a public show each have
their own date, and since sources disagree about what counts. The learner sets the years of five inventions side by
side: earliest gives the claim with the earliest year, spread how many years lie between the earliest and the latest
claim. And a choice about presentism: reading the past with the knowledge of today.

The years are course-made from these sources, read on 29 November 2026. Backpropagation: Schmidhuber, "Deep Learning in
Neural Networks: An Overview" (2015), for Kelley 1960, Linnainmaa's master's thesis of 1970 ("without reference to
NNs") and Werbos (Harvard PhD thesis 1974; applied to neural networks in 1981); Rumelhart, Hinton and Williams, Nature
323 (1986). The perceptron: Cornell Aeronautical Laboratory Report 85-460-1 (1957); Psychological Review 65 (1958); the
Mark I, assembled and tested in 1959, first shown in public on 23 June 1960 (Wikipedia, Perceptron). Chess: Turochamp
of Turing and Champernowne (1948, never run on a computer in Turing's lifetime), Shannon's paper (1950), Prinz on the
Ferranti Mark I (November 1951, mate-in-two problems), Bernstein on the IBM 704 (1957 in Wikipedia, History of chess
engines; 1958 at the Computer History Museum). First programs: Strachey's draughts program (begun May 1951; a whole
game by the summer of 1952) and Prinz (alanturing.net, Britannica); Samuel's checkers on the IBM 701 (1952); the Logic
Theorist of Newell, Shaw and Simon (begun 1955, completed 1956). AI as a field: McCulloch and Pitts (1943), Turing in
Mind (1950), the proposal for Dartmouth (dated 31 August 1955) and the workshop of the summer of 1956. Every value a
learner's code gives back is shown through html.escape."""
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-writing-history"
LANGS = ("en", "nl")

# ======== the claims ======================================================================================================

# For each invention, a year for each claim: who or what that year belongs to.
_CLAIMS = {
    "AI": {"McCulloch & Pitts": 1943, "Turing": 1950, "McCarthy et al.": 1955, "Dartmouth": 1956},
    "first program": {"Strachey": 1951, "Prinz": 1951, "Samuel": 1952, "Newell, Shaw & Simon": 1956},
    "chess": {"Turing & Champernowne": 1948, "Shannon": 1950, "Prinz": 1951, "Bernstein": 1957},
    "perceptron": {"Report 85-460-1": 1957, "Psychological Review": 1958, "Mark I": 1960},
    "backpropagation": {"Kelley": 1960, "Linnainmaa": 1970, "Werbos": 1974, "Rumelhart, Hinton & Williams": 1986},
}
THINGS = list(_CLAIMS)


def _copy() -> dict:
    return {thing: dict(_CLAIMS[thing]) for thing in _CLAIMS}


# What the lesson's cells see. The pictures use their own copy, so a cell that changes this changes nothing.
CLAIMS = _copy()


def earliest(dates: dict) -> str:
    first = ""
    year = 3000
    for name in dates:
        if dates[name] < year:
            first = name
            year = dates[name]
    return first


def spread(dates: dict) -> int:
    years = sorted([dates[name] for name in dates])
    return years[-1] - years[0]


def numbers() -> dict:
    """The numbers the lesson names."""
    claims = _copy()
    return {"earliest": {thing: earliest(claims[thing]) for thing in THINGS},
            "spread": {thing: spread(claims[thing]) for thing in THINGS},
            "first_year": {thing: min(claims[thing].values()) for thing in THINGS},
            "last_year": {thing: max(claims[thing].values()) for thing in THINGS},
            "before_1986": [1986 - year for year in claims["backpropagation"].values()]}


# ======== pictures ======================================================================================================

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


def _dot(x: float, y: float, fill: str = "var(--ea-data)", r: float = 3.6) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="fill:{fill}"/>'


def _ring(x: float, y: float, r: float = 6.5) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="fill:none;stroke:var(--ea-ink);stroke-width:1.6"/>'


def _years(n, lang: str) -> str:
    """A number of years: 26 years, 1 year; 26 jaar in Dutch."""
    if lang == "nl":
        return f"{n} jaar"
    return f"{n} year" if n in (1, -1) else f"{n} years"


def _and_list(items: list, lang: str) -> str:
    joined = ", ".join(items[:-1])
    return f"{joined} {'en' if lang == 'nl' else 'and'} {items[-1]}" if len(items) > 1 else "".join(items)


IDEA_TEXT = {
    "en": {"notes": ["flight paths", "rounding errors", "thesis", "Nature, widely known"], "span": "26 years",
           "alt": "A timeline from 1955 to 1990 with four dots for backpropagation: Kelley in 1960, flight paths; "
                  "Linnainmaa in 1970, rounding errors; Werbos in 1974, a thesis; Rumelhart, Hinton and Williams in "
                  "1986, in Nature, after which the method was widely known. A bracket shows the 26 years between the "
                  "first and the last."},
    "nl": {"notes": ["vliegbanen", "afrondfouten", "proefschrift", "Nature, breed bekend"], "span": "26 jaar",
           "alt": "Een tijdlijn van 1955 tot 1990 met vier stippen voor backpropagation: Kelley in 1960, vliegbanen; "
                  "Linnainmaa in 1970, afrondfouten; Werbos in 1974, een proefschrift; Rumelhart, Hinton en Williams "
                  "in 1986, in Nature, waarna de methode breed bekend was. Een haak toont de 26 jaar tussen de eerste "
                  "en de laatste."},
}


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]

    def x_of(year: float) -> float:
        return 24 + (year - 1955) * (306 - 24) / 35

    axis_y = 80
    parts = [_line(x_of(1955), axis_y, x_of(1990), axis_y, "var(--ea-axis)", 1)]
    for year in (1960, 1970, 1980, 1990):
        parts.append(_line(x_of(year), axis_y, x_of(year), axis_y + 4, "var(--ea-axis)", 1))
    # the bracket over the 26 years, at the top
    parts += [_line(x_of(1960), 28, x_of(1986), 28, "var(--ea-ink-3)", 1),
              _line(x_of(1960), 28, x_of(1960), 34, "var(--ea-ink-3)", 1),
              _line(x_of(1986), 28, x_of(1986), 34, "var(--ea-ink-3)", 1),
              _t(x_of(1973), 21, w["span"], 10.5, 600, "var(--ea-ink-2)", "middle")]
    # the claims: names above or below the line, so that neighbours do not touch
    claims = [(1960, ["Kelley 1960"], "above"), (1970, ["Linnainmaa 1970"], "below"), (1974, ["Werbos 1974"], "above"),
              (1986, ["Rumelhart, Hinton", "& Williams 1986"], "below")]
    for (year, names, side), note in zip(claims, w["notes"]):
        x = x_of(year)
        parts.append(_dot(x, axis_y, "var(--ea-data)", 4))
        lines = [(name, 600, "var(--ea-ink)") for name in names] + [(note, 400, "var(--ea-ink-2)")]
        anchor, tx = ("end", 318) if year == 1986 else ("middle", x)
        first_y = axis_y - 32 if side == "above" else axis_y + 20
        for k, (text_, weight, fill) in enumerate(lines):
            parts.append(_t(tx, first_y + 13 * k, text_, 10.5, weight, fill, anchor))
    return _svg(134, w["alt"], parts)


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


def _shown(got) -> str:
    """What a learner's function gave, short enough for a sentence."""
    text_ = '"' + got.replace('"', '\\"') + '"' if isinstance(got, str) else repr(got)
    return text_ if len(text_) <= 40 else text_[:37] + "..."


ROWS_TEXT = {
    "en": {"label": {"AI": "AI as a field", "first program": "first AI program", "chess": "first chess program",
                     "perceptron": "perceptron", "backpropagation": "backpropagation"},
           "in_text": {"AI": "AI as a field", "first program": "the first AI program",
                       "chess": "the first chess program", "perceptron": "the perceptron",
                       "backpropagation": "backpropagation"}},
    "nl": {"label": {"AI": "AI als vakgebied", "first program": "eerste AI-programma",
                     "chess": "eerste schaakprogramma", "perceptron": "perceptron", "backpropagation": "backpropagation"},
           "in_text": {"AI": "AI als vakgebied", "first program": "het eerste AI-programma",
                       "chess": "het eerste schaakprogramma", "perceptron": "het perceptron",
                       "backpropagation": "backpropagation"}},
}

# The rows of both pictures: the years 1940 to 1990 from left to right, one row per invention.
_X0, _X1 = 22, 316
_ROW0, _ROW_GAP = 34, 46


def _x(year: float) -> float:
    return _X0 + (year - 1940) * (_X1 - _X0) / 50


def _rows(lang: str) -> tuple:
    """The labels, lines and dots of the five rows, and the height of the drawing with its years axis."""
    labels = ROWS_TEXT[lang]["label"]
    parts = []
    claims = _copy()
    for k, thing in enumerate(THINGS):
        y = _ROW0 + k * _ROW_GAP
        parts.append(_t(0, y - 14, labels[thing], 10.5, 600, "var(--ea-ink-2)"))
        parts.append(_line(_x(1940), y, _x(1990), y, "var(--ea-line)", 0.8))
        for year in claims[thing].values():
            parts.append(_dot(_x(year), y))
    axis_y = _ROW0 + (len(THINGS) - 1) * _ROW_GAP + 44   # below the name under the last row
    parts.append(_line(_x(1940), axis_y - 12, _x(1990), axis_y - 12, "var(--ea-axis)", 1))
    for year in range(1940, 1991, 10):
        parts.append(_line(_x(year), axis_y - 12, _x(year), axis_y - 8, "var(--ea-axis)", 1))
        parts.append(_t(_x(year), axis_y + 2, str(year), 10, 400, "var(--ea-ink-2)", "middle"))
    return parts, axis_y + 8


YOURS_TEXT = {
    "en": {
        "earliest": {"title": "Your earliest claims",
                     "intro": "One row per invention in `C.CLAIMS`, with a dot for each year a source gives. A ring marks the claim your `earliest` picks, with its name.",
                     "none": "Your `earliest` does not give back a name from the table for each invention yet: the picture appears when it does.",
                     "not_name": "Your `earliest` gives {got} for {thing}, and that is not one of its names in the table. The picture appears when your function gives a name for each invention.",
                     "right": "Your picks are the same as the course's. Each earliest claim lies years before the best-known one: McCulloch and Pitts in 1943, 13 years before the workshop at Dartmouth; Kelley in 1960, 26 years before the paper in Nature. For the first AI program, Strachey and Prinz both have 1951: the year alone does not say who was first.",
                     "off": "Your `earliest` gives {mine} for {thing}, and the earliest claim there is {course}, from {year}.",
                     "alt": "Five timelines from 1940 to 1990, one per invention, with a dot for each year a source gives. A ring marks the claim the learner's function picks."},
        "spread": {"title": "How far apart the claims lie",
                   "intro": "The same rows. The bar starts at the earliest year and is as long as what your `spread` gives; the number is at the right of each row.",
                   "none": "Your `spread` does not give back a whole number for each invention yet: the picture appears when it does.",
                   "right": "Your spreads are the same as the course's: {list}. The claims for the perceptron lie closest together: one researcher, with a report, a paper and a machine. The claims for backpropagation lie furthest apart: the method was found again and again before it became widely known.",
                   "off": "Your `spread` gives {mine} for {thing}, and its claims lie {course} apart: from {first} to {last}.",
                   "alt": "Five timelines from 1940 to 1990, one per invention, with a dot for each year a source gives. A bar from the earliest year shows the number of years the learner's function gives."},
    },
    "nl": {
        "earliest": {"title": "Je vroegste claims",
                     "intro": "Eén rij per uitvinding in `C.CLAIMS`, met een stip voor elk jaartal uit een bron. Een ring toont de claim die je `earliest` kiest, met de naam erbij.",
                     "none": "Je `earliest` geeft nog niet voor elke uitvinding een naam uit de tabel terug: de afbeelding verschijnt zodra dat zo is.",
                     "not_name": "Je `earliest` geeft {got} bij {thing}, en dat is geen naam uit de tabel voor deze uitvinding. De afbeelding verschijnt zodra je functie voor elke uitvinding een naam teruggeeft.",
                     "right": "Je keuzes zijn gelijk aan de keuzes van de course. Elke vroegste claim ligt jaren eerder dan de bekendste: McCulloch en Pitts in 1943, 13 jaar eerder dan de zomerbijeenkomst in Dartmouth; Kelley in 1960, 26 jaar eerder dan het paper in Nature. Bij het eerste AI-programma hebben Strachey en Prinz allebei 1951: het jaartal alleen zegt niet wie de eerste was.",
                     "off": "Je `earliest` geeft {mine} bij {thing}, en de vroegste claim daar is {course}, uit {year}.",
                     "alt": "Vijf tijdlijnen van 1940 tot 1990, één per uitvinding, met een stip voor elk jaartal uit een bron. Een ring toont de claim die de functie van de leerling kiest."},
        "spread": {"title": "Hoe ver de claims uit elkaar liggen",
                   "intro": "Dezelfde rijen. De balk begint bij het vroegste jaartal en is zo lang als wat je `spread` teruggeeft; het getal staat rechts bij elke rij.",
                   "none": "Je `spread` geeft nog niet voor elke uitvinding een heel getal terug: de afbeelding verschijnt zodra dat zo is.",
                   "right": "Je uitkomsten zijn gelijk aan de uitkomsten van de course: {list}. De claims voor het perceptron liggen het dichtst bij elkaar: één onderzoeker, met een rapport, een paper en een machine. De claims voor backpropagation liggen het verst uit elkaar: de methode werd steeds opnieuw gevonden, tot de methode breed bekend werd.",
                   "off": "Je `spread` geeft {mine} bij {thing}, en de claims daar liggen {course} uit elkaar: van {first} tot {last}.",
                   "alt": "Vijf tijdlijnen van 1940 tot 1990, één per uitvinding, met een stip voor elk jaartal uit een bron. Een balk vanaf het vroegste jaartal toont het aantal jaren dat de functie van de leerling teruggeeft."},
    },
}


def _mine(fn, kind: str) -> tuple:
    """What fn gives for each invention: (results, None), or (None, (thing, got)) for the first that gives no answer."""
    claims = _copy()
    got_all = {}
    for thing in THINGS:
        got = _call(lambda: fn(dict(claims[thing])))
        if got is _STOPPED:
            return None, None
        if kind == "earliest":
            ok = isinstance(got, str) and got in claims[thing]
        else:
            ok = isinstance(got, int) and not isinstance(got, bool)
        if not ok:
            return None, (thing, got)
        got_all[thing] = got
    return got_all, None


def earliest_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["earliest"]
    in_text = ROWS_TEXT[lang]["in_text"]
    fn = _fn(seen)
    mine, bad = _mine(fn, "earliest") if fn is not None else (None, None)
    if mine is None:
        said = w["not_name"].format(got=_shown(bad[1]), thing=in_text[bad[0]]) if bad else w["none"]
        return yours.figure(w["title"], _note(w["intro"]) + _note(said, _LOSS_UI), alt=w["title"])
    claims = _copy()
    parts, height = _rows(lang)
    for k, thing in enumerate(THINGS):
        y = _ROW0 + k * _ROW_GAP
        x = _x(claims[thing][mine[thing]])
        parts.append(_ring(x, y))
        anchor, tx = ("end", x + 4) if x > 230 else ("start", x - 4)
        parts.append(_t(tx, y + 16, mine[thing], 10.5, 600, "var(--ea-ink)", anchor))
    svg = _svg(height, w["alt"], parts)
    wrong = [thing for thing in THINGS if mine[thing] != earliest(claims[thing])]
    if not wrong:
        said = _note(w["right"])
    else:
        thing = wrong[0]
        course = earliest(claims[thing])
        said = _note(w["off"].format(mine=mine[thing], thing=in_text[thing], course=course,
                                     year=claims[thing][course]), _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def spread_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["spread"]
    in_text = ROWS_TEXT[lang]["in_text"]
    fn = _fn(seen)
    mine, _bad = _mine(fn, "spread") if fn is not None else (None, None)
    if mine is None:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    claims = _copy()
    parts, height = _rows(lang)
    bars = []
    for k, thing in enumerate(THINGS):
        y = _ROW0 + k * _ROW_GAP
        start = _x(min(claims[thing].values()))
        end = min(max(_x(min(claims[thing].values()) + mine[thing]), 0), 330)   # a bar far off the row stops at the edge
        left, right = min(start, end), max(start, end)
        bars.append(f'<rect x="{left:.1f}" y="{y - 4:.1f}" width="{right - left:.1f}" height="8" rx="2" '
                    f'style="fill:var(--ea-data-wash);stroke:var(--ea-data);stroke-width:1"/>')
        parts.append(_t(330, y - 14, _years(mine[thing], lang), 10.5, 600, "var(--ea-ink)", "end"))
    svg = _svg(height, w["alt"], bars + parts)   # the bars behind the dots
    wrong = [thing for thing in THINGS if mine[thing] != spread(claims[thing])]
    if not wrong:
        items = [str(spread(claims[thing])) for thing in THINGS]
        said = _note(w["right"].format(list=_years(_and_list(items, lang), lang)))
    else:
        thing = wrong[0]
        said = _note(w["off"].format(mine=mine[thing], thing=in_text[thing],
                                     course=_years(spread(claims[thing]), lang),
                                     first=min(claims[thing].values()), last=max(claims[thing].values())),
                     _LOSS_UI)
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

# exercise 1: earliest
_E_HEAD = ("def earliest(dates):\n"
           "    first = \"\"\n"
           "    year = 3000\n"
           "    for name in dates:\n")
_E_END = ("            first = name\n"
          "            year = dates[name]\n"
          "    return first\n")


def _e(fill: str) -> str:
    return _E_HEAD + f"        if {fill}:\n" + _E_END


_E_START = _e("...")
_E = _e("dates[name] < year")
_E_TIE = _e("dates[name] <= year")
_E_LATEST = _e("dates[name] > year")
_E_START_VALUE = _e("dates[name] < 3000")

# exercise 2: spread
_S_HEAD = ("def spread(dates):\n"
           "    years = sorted([dates[name] for name in dates])\n")


def _s(fill: str) -> str:
    return _S_HEAD + f"    return {fill}\n"


_S_START = _s("...")
_S = _s("years[-1] - years[0]")
_S_FLIP = _s("years[0] - years[-1]")
_S_COUNT = _s("len(years)")
_S_LATEST = _s("years[-1]")
_S_NEXT = _s("years[1] - years[0]")

EXERCISES = {
    "earliest": FunctionBox(
        name="earliest",
        function="earliest",
        start=_E_START,
        solution=_E,
        visible=[({"Strachey": 1951, "Prinz": 1951, "Samuel": 1952},)],
        hidden=[({"Kelley": 1960, "Linnainmaa": 1970, "Werbos": 1974, "Rumelhart, Hinton & Williams": 1986},),
                ({"Bernstein": 1957, "Prinz": 1951, "Shannon": 1950, "Turing & Champernowne": 1948},),
                ({"Mark I": 1960, "Report 85-460-1": 1957, "Psychological Review": 1958},),
                ({"Turing": 1950},), ({"later": 1990, "earlier": 1990},),
                ({"late": 1999, "early": 1901, "middle": 1950},)],
        first=[_DOTS],
        picture=earliest_picture,
        mistakes=[
            Mistake("tie-last", wrong=_E_TIE,
                    en="`{call}` gives {got}, and it should give {want}: when two claims have the same year, your test moves `first` to the later one. The lesson wants the first of them: which comparison is false when the two years are equal?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: als twee claims hetzelfde jaartal hebben, zet je test `first` op de latere. De les wil de eerste van de twee: welke vergelijking is onwaar als de twee jaartallen gelijk zijn?"),
            Mistake("latest", wrong=_E_LATEST,
                    en="`{call}` gives {got}, and it should give {want}: your test looks for a year later than `year`, and no year in the table is later than 3000, so `first` stays empty. Is an earlier year a smaller or a bigger number?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je test zoekt een jaartal dat later is dan `year`, en geen jaartal in de tabel is later dan 3000, dus blijft `first` leeg. Is een vroeger jaartal een kleiner of een groter getal?"),
            Mistake("start-value", wrong=_E_START_VALUE,
                    en="`{call}` gives {got}, and it should give {want}: you compare with 3000, the year you began with, so every claim passes the test and `first` ends at the last name. What should `dates[name]` be compared with, now that `year` changes in the loop?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt met 3000, het jaartal waarmee je begon, dus komt elke claim door de test en eindigt `first` bij de laatste naam. Waarmee moet je `dates[name]` vergelijken, nu `year` in de loop verandert?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a test that is true when the year of `name` is earlier than `year`.",
                      "nl": "Vervang de `...` door een test die waar is als het jaartal van `name` vroeger is dan `year`."},
            "arguments": {"en": "The check calls `{call}`, with one dictionary, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(dates)`?",
                          "nl": "De check roept `{call}` aan, met één dictionary, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(dates)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test compare the year of `name` with the earliest year found so far?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je test het jaartal van `name` met het vroegste jaartal dat je tot nu toe vond?"},
            "almost": {"en": "Right for the dictionary of the lesson. But `{call}` gives {got}, and it should give {want}. Does your test compare only `dates[name]` and `year`, so that it works for every dictionary?",
                       "nl": "Goed voor de dictionary van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Vergelijkt je test alleen `dates[name]` en `year`, zodat de test werkt voor elke dictionary?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return first`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return first`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many years lie between the earliest claim for AI and the workshop at Dartmouth?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel jaar ligt er tussen de vroegste claim voor AI en de zomerbijeenkomst in Dartmouth?"},
        },
    ),
    "spread": FunctionBox(
        name="spread",
        function="spread",
        start=_S_START,
        solution=_S,
        visible=[({"Bernstein": 1957, "Turing & Champernowne": 1948, "Prinz": 1951, "Shannon": 1950},)],
        hidden=[({"Kelley": 1960, "Linnainmaa": 1970, "Werbos": 1974, "Rumelhart, Hinton & Williams": 1986},),
                ({"McCulloch & Pitts": 1943, "Turing": 1950, "McCarthy et al.": 1955, "Dartmouth": 1956},),
                ({"Mark I": 1960, "Report 85-460-1": 1957, "Psychological Review": 1958},),
                ({"Turing": 1950},), ({"later": 1990, "earlier": 1990},),
                ({"late": 1999, "early": 1901, "middle": 1950},)],
        first=[_DOTS],
        picture=spread_picture,
        mistakes=[
            Mistake("flipped", wrong=_S_FLIP,
                    en="`{call}` gives {got}, and it should give {want}: you take the earliest year minus the latest, which is below zero. Which of the two should come first, so that the years count forward?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt het vroegste jaartal min het laatste, en dat is onder nul. Welke van de twee moet voorop, zodat de jaren vooruit tellen?"),
            Mistake("count", wrong=_S_COUNT,
                    en="`{call}` gives {got}, and it should give {want}: `len(years)` counts the claims, not the years between them. Which two years do you need?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `len(years)` telt de claims, niet de jaren ertussen. Welke twee jaartallen heb je nodig?"),
            Mistake("latest", wrong=_S_LATEST,
                    en="`{call}` gives {got}, and it should give {want}: you give the latest year itself. How many years lie between it and the earliest?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je geeft het laatste jaartal zelf. Hoeveel jaar ligt er tussen dat jaartal en het vroegste?"),
            Mistake("next", wrong=_S_NEXT,
                    en="`{call}` gives {got}, and it should give {want}: you take the second year minus the first, the gap between the two earliest claims. Which item of `years` is the latest year?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je neemt het tweede jaartal min het eerste, de afstand tussen de twee vroegste claims. Welk item van `years` is het laatste jaartal?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the latest year minus the earliest, taken from `years`.",
                      "nl": "Vervang de `...` door het laatste jaartal min het vroegste, allebei uit `years`."},
            "arguments": {"en": "The check calls `{call}`, with one dictionary, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(dates)`?",
                          "nl": "De check roept `{call}` aan, met één dictionary, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(dates)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you take the latest year minus the earliest?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Neem je het laatste jaartal min het vroegste?"},
            "almost": {"en": "Right for the dictionary of the lesson. But `{call}` gives {got}, and it should give {want}. Do you take both years from `years`, so that it works for every dictionary?",
                       "nl": "Goed voor de dictionary van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Neem je allebei de jaartallen uit `years`, zodat het werkt voor elke dictionary?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return` and the number of years?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return` en het aantal jaren?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which invention has its claims closest together, and which furthest apart?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welke uitvinding liggen de claims het dichtst bij elkaar, en bij welke het verst uit elkaar?"},
        },
    ),
}

# The lesson is done when these are correct. "presentism" is the choice question at the end.
REQUIRED = ["earliest", "spread", "presentism"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("earliest", _E_START, "empty", None),
    ("earliest", "", "empty", None),
    ("earliest", _E, "correct", None),
    ("earliest", _e("year > dates[name]"), "correct", None),
    ("earliest", _E_TIE, "wrong", "tie-last"),
    ("earliest", _E_LATEST, "wrong", "latest"),
    ("earliest", _E_START_VALUE, "wrong", "start-value"),
    ("earliest", _E.replace("    return first\n", "    return year\n"), "wrong", None),
    ("earliest", _e("dates[name] < year and dates[name] > 1950"), "almost", None),
    ("earliest", _e("dates[name] < yaer"), "error", None),
    ("earliest", _E.replace("def earliest(dates):", "def earliest(dates, year):"), "error", "arguments"),
    ("earliest", _E.replace("    return first\n", "    if year < 0:\n        return first\n"), "wrong", "unreached"),
    ("earliest", _E.replace("return ", "x = "), "wrong", "no-return"),
    ("earliest", _E.replace("    return first\n", "    print(first)\n"), "wrong", "prints"),
    ("earliest", _E.replace("    return first\n", "    extra = ...\n    return first\n"), "wrong", "dots-left"),
    ("earliest", "x = 1\n", "wrong", "no-function"),
    ("spread", _S_START, "empty", None),
    ("spread", "", "empty", None),
    ("spread", _S, "correct", None),
    ("spread", _s("years[len(years) - 1] - years[0]"), "correct", None),
    ("spread", _S_FLIP, "wrong", "flipped"),
    ("spread", _S_COUNT, "wrong", "count"),
    ("spread", _S_LATEST, "wrong", "latest"),
    ("spread", _S_NEXT, "wrong", "next"),
    ("spread", _s("years[-1] + years[0]"), "wrong", None),
    ("spread", _s("years[-1] - 1948"), "almost", None),
    ("spread", _s("years[-1] - yaers[0]"), "error", None),
    ("spread", _S.replace("def spread(dates):", "def spread(dates, years):"), "error", "arguments"),
    ("spread", _S.replace("    return years[-1] - years[0]\n",
                          "    if len(years) == 0:\n        return years[-1] - years[0]\n"), "wrong", "unreached"),
    ("spread", _S.replace("return ", "x = "), "wrong", "no-return"),
    ("spread", _S.replace("    return years[-1] - years[0]\n", "    print(years[-1] - years[0])\n"), "wrong", "prints"),
    ("spread", _S.replace("    return years[-1] - years[0]\n", "    extra = ...\n    return years[-1] - years[0]\n"),
     "wrong", "dots-left"),
    ("spread", "x = 1\n", "wrong", "no-function"),
]
