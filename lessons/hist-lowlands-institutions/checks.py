# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-lowlands-institutions: how the Netherlands and Belgium built an AI field of their own.
KADS (an ESPRIT project with the University of Amsterdam, 1985 to 1990) and its follow-up CommonKADS, which made
building knowledge systems a method; Luc Steels' AI Lab at the Vrije Universiteit Brussel (1983) and the naming game
(1995), in which agents agree on a word without anyone deciding it; and the institutions: the BNAIC conferences, the
BNVKI, the AI degree program at the University of Amsterdam (1992), ICAI (2018), the Netherlands AI Coalition and
the Flemish AI plan (2019). The learner writes heard, what a hearer keeps after a game, and different, how many
different words the agents still use. The pictures run the lesson's 400 games with the learner's function. And a
choice about what CommonKADS gave the people who built knowledge systems.

Sources, read on 29 November 2026: CORDIS, ESPRIT project 1098 (KADS: 23 September 1985 to 23 September 1990, the
partners, the models of expertise, cooperation, requirements and design); Wikipedia, Knowledge Acquisition and
Documentation Structuring; the VUB AI Lab page on KADS-II (ESPRIT P5248, CommonKADS as its result, the VUB team);
Wikipedia, Bob Wielinga (professor at the UvA from 1986, leader of KADS and KADS-II, the book of 2000 with MIT Press);
University of Edinburgh course slides on the CommonKADS organization, task, agent, knowledge and communication models;
Wikipedia, Luc Steels, and Language Science Press, "The Talking Heads experiment: Origins of words and meanings"
(2015) (the AI Lab of 1983, the naming game of 1995, Sony CSL Paris of 1996, the experiment of 1999 to 2001);
Baronchelli, Felici, Caglioti, Loreto and Steels, Journal of Statistical Mechanics (2006), arXiv physics/0509075,
for the rules of the minimal naming game; ILLC blog, "A little history of AI at the UvA" (2020) (the degree
program of 1992); EurAI and TU Delft pages on the BNVKI and BNAIC (the
merger of 1998, Luxembourg from 2008, the conferences from 1988); University of Amsterdam press release of 26 April
2018 (ICAI); NL AIC, 8 October 2019 (more than 65 partners, the Strategic Action Plan for AI on the same day);
EWI Vlaanderen, the Flemish AI plan (2019, 32 million euros a year). The syllables, the seed and the 400 games are
course-made. Every value a learner's code gives back is shown through html.escape."""
import html

import numpy as np

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-lowlands-institutions"
LANGS = ("en", "nl")

# ======== the naming game =================================================================================================

AGENTS = 20       # agents in the population
GAMES = 400       # games, each between two agents
SEED = 5
# made-up words are two different syllables from this list
SYLLABLES = ["zu", "ki", "mo", "ta", "fe", "lu", "ri", "po", "sa", "ne"]


def invent(rng) -> str:
    """A new made-up word of two different syllables."""
    return "".join(SYLLABLES[int(i)] for i in rng.choice(len(SYLLABLES), size=2, replace=False))


def heard(words: list, word: str) -> list:
    """What a hearer keeps after a game: on success only the word, otherwise its words with the new word added."""
    if word in words:
        return [word]
    return words + [word]


def different(lists: list) -> int:
    """How many different words the agents use together."""
    seen = []
    for words in lists:
        for word in words:
            seen.append(word)
    return len(set(seen))


def play(heard_fn=heard, different_fn=different, seed: int = SEED, games: int = GAMES, keep: tuple = ()) -> dict:
    """The minimal naming game: in each game a speaker and a hearer, picked at random. A speaker without words invents
    one, then says one of its words, picked at random. Does the hearer know it, both keep only that word; otherwise the
    hearer adds it. Gives the number of different words after each game, the words of each agent at the end, the
    first game after which all agents have the same one word, and the words of each agent after the games in `keep`."""
    rng = np.random.default_rng(seed)
    lists = [[] for _ in range(AGENTS)]
    counts, snapshots, agreed, invented = [], {}, None, 0
    for game in range(1, games + 1):
        pair = rng.choice(AGENTS, size=2, replace=False)
        speaker, hearer = int(pair[0]), int(pair[1])
        if len(lists[speaker]) == 0:
            lists[speaker] = [invent(rng)]
            invented += 1
        word = lists[speaker][int(rng.integers(len(lists[speaker])))]
        success = word in lists[hearer]
        lists[hearer] = heard_fn(list(lists[hearer]), word)
        if success:
            lists[speaker] = [word]
        counts.append(different_fn([list(words) for words in lists]))
        if agreed is None and all(words == lists[0] and len(words) == 1 for words in lists):
            agreed = game
        if game in keep:
            snapshots[game] = [list(words) for words in lists]
    return {"counts": counts, "lists": lists, "agreed": agreed, "snapshots": snapshots, "invented": invented}


def numbers() -> dict:
    """The numbers the lesson's text and tests use."""
    run_ = play()
    counts = run_["counts"]
    peak = max(counts)
    return {"counts": counts, "peak": peak, "peak_at": counts.index(peak) + 1, "agreed": run_["agreed"],
            "word": run_["lists"][0][0], "end": counts[-1], "invented": run_["invented"]}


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


def _path(points: list, stroke: str, width: float, dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    d = " ".join(f"{'M' if k == 0 else 'L'}{x:.1f} {y:.1f}" for k, (x, y) in enumerate(points))
    return (f'<path d="{d}" style="fill:none;stroke:{stroke};stroke-width:{width:.1f};stroke-linejoin:round;'
            f'stroke-linecap:round{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, stroke: str = "var(--ea-line)", fill: str = "var(--ea-page)") -> str:
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:1"/>')


IDEA_TEXT = {
    "en": {"title": "Game {game}: {n} different words",
           "one": "Game {game}: all 20 agents say \"{word}\"",
           "alt": "Two grids of 20 boxes, one box for each agent, with the words the agent knows. After game {peak_at}, "
                  "the agents know {peak} different words, many of them two or three words at once. After game "
                  "{games}, every box has the same one word, \"{word}\"."},
    "nl": {"title": "Spel {game}: {n} verschillende woorden",
           "one": "Spel {game}: alle 20 agents zeggen \"{word}\"",
           "alt": "Twee rasters van 20 vakjes, een vakje voor elke agent, met de woorden die de agent kent. Na spel "
                  "{peak_at} kennen de agents samen {peak} verschillende woorden, vaak twee of drie per agent. Na spel "
                  "{games} staat in elk vakje hetzelfde ene woord, \"{word}\"."},
}

_BOX_W, _BOX_H, _GAP = 62, 22, 3


def _grid(top: float, lists: list, title: str, winner: str) -> list:
    """The words of the 20 agents, in 4 rows of 5 boxes; the word that wins in the role color of what is learned."""
    parts = [_t(4, top, title, 11, 600)]
    for k, words in enumerate(lists):
        x = 4 + (k % 5) * (_BOX_W + _GAP)
        y = top + 8 + (k // 5) * (_BOX_H + _GAP)
        parts.append(_rect(x, y, _BOX_W, _BOX_H))
        shown = words if len(words) <= 2 else words[:1]   # room for two words, or one and a count
        rest = len(words) - len(shown)
        tx = x + 4
        for word in shown:
            colored = word == winner
            parts.append(_t(tx, y + 15, word, 9.5, 700 if colored else 400,
                            "var(--ea-param-text)" if colored else "var(--ea-ink-2)"))
            tx += 28
        if rest:
            parts.append(_t(x + _BOX_W - 3, y + 15, f"+{rest}", 9, 400, "var(--ea-ink-3)", "end"))
    return parts


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    f = numbers()
    snaps = play(keep=(f["peak_at"], GAMES))["snapshots"]
    parts = _grid(14, snaps[f["peak_at"]], w["title"].format(game=f["peak_at"], n=f["peak"]), f["word"])
    parts += _grid(138, snaps[GAMES], w["one"].format(game=GAMES, word=f["word"]), f["word"])
    alt = w["alt"].format(peak_at=f["peak_at"], peak=f["peak"], games=GAMES, word=f["word"])
    return _svg(246, alt, parts)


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


class _NoAnswer(Exception):
    """The learner's function gave something that is not a list of words, or not a count."""


def _checked_heard(fn):
    def wrapped(words, word):
        new = fn(words, word)
        if type(new) is not list or len(new) > 1000 or not all(type(w) is str for w in new):
            raise _NoAnswer
        return new
    return wrapped


def _checked_different(fn):
    def wrapped(lists):
        n = fn(lists)
        if type(n) is not int or not 0 <= n <= 100_000:
            raise _NoAnswer
        return n
    return wrapped


YOURS_TEXT = {
    "en": {
        "heard": {
            "title": "Your hearers",
            "intro": "The lesson's 400 games, with your `heard` and the course's count: how many different words the 20 agents use after each game.",
            "none": "Your `heard` does not give back a list of words in every game yet: the picture appears when it does.",
            "right": "Your hearers do the same as the course's. After game {peak_at}, the agents use {peak} different words; from game {agreed} on, all 20 say \"{word}\", and nobody chose it.",
            "off": "With your `heard`, the agents still use {mine} different words after 400 games, and with the course's, {course}.",
            "alt": "A line chart of the games 1 to 400: how many different words the 20 agents use after each game, with your function, beside a dashed line for the course's.",
        },
        "different": {
            "title": "Your count",
            "intro": "The lesson's 400 games, with the course's hearers: your `different` after each game.",
            "none": "Your `different` does not give back a whole number of 0 or more after every game yet: the picture appears when it does.",
            "right": "Your count is the same as the course's: up to {peak} different words, after game {peak_at}, and 1 from game {agreed} on.",
            "off": "Your `different` gives {mine_peak} at most, and {mine} at the end; the course's count gives {peak} at most, and {course} at the end.",
            "alt": "A line chart of the games 1 to 400: your count after each game, beside a dashed line for the course's count of different words.",
        },
        "legend": {"yours": "yours", "course": "the course's", "games": "game", "words": "words"},
    },
    "nl": {
        "heard": {
            "title": "Jouw hoorders",
            "intro": "De 400 spellen van de les, met jouw `heard` en de telling van de course: hoeveel verschillende woorden de 20 agents na elk spel gebruiken.",
            "none": "Je `heard` geeft nog niet na elk spel een lijst met woorden terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je hoorders doen hetzelfde als de hoorders van de course. Na spel {peak_at} gebruiken de agents {peak} verschillende woorden; vanaf spel {agreed} zeggen alle 20 \"{word}\", en niemand heeft dit woord gekozen.",
            "off": "Met jouw `heard` gebruiken de agents na 400 spellen nog {mine} verschillende woorden, en met de functie van de course {course}.",
            "alt": "Een lijngrafiek van de spellen 1 tot en met 400: hoeveel verschillende woorden de 20 agents na elk spel gebruiken, met jouw functie, naast een gestippelde lijn voor de functie van de course.",
        },
        "different": {
            "title": "Jouw telling",
            "intro": "De 400 spellen van de les, met de hoorders van de course: jouw `different` na elk spel.",
            "none": "Je `different` geeft nog niet na elk spel een geheel getal van 0 of meer terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je telling is gelijk aan de telling van de course: tot {peak} verschillende woorden, na spel {peak_at}, en 1 vanaf spel {agreed}.",
            "off": "Je `different` geeft hoogstens {mine_peak}, en {mine} aan het eind; de telling van de course geeft hoogstens {peak}, en {course} aan het eind.",
            "alt": "Een lijngrafiek van de spellen 1 tot en met 400: jouw telling na elk spel, naast een gestippelde lijn voor de telling van de course.",
        },
        "legend": {"yours": "jouw functie", "course": "van de course", "games": "spel", "words": "woorden"},
    },
}

_X0, _X1 = 40, 318      # games 1 and 400
_Y0, _Y1 = 132, 38      # 0 and the top of the chart


def _top(values: list) -> int:
    """The top of the chart: a multiple of 5, at least 15."""
    high = max(values)
    return max(15, -(-high // 5) * 5)


def _chart(mine: list, course: list, lang: str, alt: str) -> str:
    leg = YOURS_TEXT[lang]["legend"]
    top = _top(mine + course)
    step = 5 if top <= 20 else 10 if top <= 60 else -(-top // 60) * 10

    def x_of(game: int) -> float:
        return _X0 + (game - 1) * (_X1 - _X0) / (GAMES - 1)

    def y_of(n: float) -> float:
        return _Y0 + min(n, top) * (_Y1 - _Y0) / top

    parts = []
    for n in range(0, top + 1, step):
        parts += [_line(_X0, y_of(n), _X1, y_of(n), "var(--ea-line)", 1),
                  _t(_X0 - 6, y_of(n) + 4, str(n), 10.5, 400, "var(--ea-ink-2)", "end")]
    for game in (1, 100, 200, 300, 400):
        parts.append(_t(x_of(game), _Y0 + 16, str(game), 10.5, 400, "var(--ea-ink-2)", "middle"))
    parts += [_t(_X1, _Y0 + 30, leg["games"], 10.5, 400, "var(--ea-ink-2)", "end"),
              _t(4, _Y1 - 10, leg["words"], 10.5, 400, "var(--ea-ink-2)")]
    parts.append(_path([(x_of(k + 1), y_of(n)) for k, n in enumerate(mine)], "var(--ea-param)", 2.0))
    parts.append(_path([(x_of(k + 1), y_of(n)) for k, n in enumerate(course)], "var(--ea-ink-3)", 1.4, "4 3"))
    # the legend, at the top
    parts += [_line(_X0 + 4, 14, _X0 + 22, 14, "var(--ea-param)", 2.0),
              _t(_X0 + 28, 18, leg["yours"], 10.5, 600, "var(--ea-ink)"),
              _line(_X0 + 132, 14, _X0 + 150, 14, "var(--ea-ink-3)", 1.4, "4 3"),
              _t(_X0 + 156, 18, leg["course"], 10.5, 400, "var(--ea-ink-2)")]
    return _svg(172, alt, parts)


def _picture(seen, kind: str) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang][kind]
    fn = _fn(seen)
    if fn is None:
        got = _STOPPED
    elif kind == "heard":
        got = _call(lambda: play(heard_fn=_checked_heard(fn))["counts"])
    else:
        got = _call(lambda: play(different_fn=_checked_different(fn))["counts"])
    if got is _STOPPED:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    course = f["counts"]
    svg = _chart(got, course, lang, w["alt"])
    if got == course:
        said = _note(w["right"].format(peak=f["peak"], peak_at=f["peak_at"], agreed=f["agreed"], word=f["word"]))
    else:
        said = _note(w["off"].format(mine=got[-1], course=course[-1], mine_peak=max(got), peak=f["peak"]), _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


def heard_picture(seen) -> str:
    return _picture(seen, "heard")


def different_picture(seen) -> str:
    return _picture(seen, "different")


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

# exercise 1: heard
_H_HEAD = ("def heard(words, word):\n"
           "    if word in words:\n")
_H_TAIL = "    return words + [word]\n"


def _h(fill: str) -> str:
    return _H_HEAD + f"        return {fill}\n" + _H_TAIL


_H_START = _h("...")
_H = _h("[word]")
_H_KEEP_ALL = _h("words")
_H_FORGET_ALL = _h("[]")
_H_ADD_AGAIN = _h("words + [word]")
_H_STRING = _h("word")

# exercise 2: different
_D_HEAD = ("def different(lists):\n"
           "    seen = []\n"
           "    for words in lists:\n"
           "        for word in words:\n"
           "            seen.append(word)\n")


def _d(fill: str) -> str:
    return _D_HEAD + f"    return {fill}\n"


_D_START = _d("...")
_D = _d("len(set(seen))")
_D_COUNT_ALL = _d("len(seen)")
_D_AGENTS = _d("len(lists)")
_D_SET = _d("set(seen)")
_D_LAST = _d("len(set(words))")

EXERCISES = {
    "heard": FunctionBox(
        name="heard",
        function="heard",
        start=_H_START,
        solution=_H,
        visible=[(["mosa", "polu"], "polu")],
        hidden=[(["polu"], "polu"), ([], "zuki"), (["mosa", "polu", "fesa"], "mosa"), (["mosa", "polu"], "nezu"),
                (["fesa", "mori", "pofe", "zune"], "pofe")],
        first=[_DOTS],
        picture=heard_picture,
        mistakes=[
            Mistake("keep-all", wrong=_H_KEEP_ALL,
                    en="`{call}` gives {got}, and it should give {want}: after a success, the hearer keeps all its words. The two agents just agreed on `word`: which words should the hearer keep?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: na een succes houdt de hoorder al de eigen woorden. De twee agents zijn het net eens geworden over `word`: welke woorden moet de hoorder houden?"),
            Mistake("forget-all", wrong=_H_FORGET_ALL,
                    en="`{call}` gives {got}, and it should give {want}: the hearer forgets every word, even the word that just worked. Which word should stay?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de hoorder vergeet elk woord, ook het woord dat net werkte. Welk woord moet blijven?"),
            Mistake("add-again", wrong=_H_ADD_AGAIN,
                    en="`{call}` gives {got}, and it should give {want}: the hearer adds `word` again, as after a failure. The hearer already knew `word`, so the game was a success: what should be left?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de hoorder voegt `word` nog een keer toe, net als na een mislukking. De hoorder kende `word` al, dus was het spel een succes: wat moet er overblijven?"),
            Mistake("one-word", wrong=_H_STRING,
                    en="`{call}` gives {got}, and it should give {want}: a word, not a list. The game looks for words in a list: can you put `word` between square brackets?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een woord, geen lijst. Het spel zoekt woorden in een lijst: kun je `word` tussen vierkante haken zetten?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with what the hearer keeps when it already knew `word`.",
                      "nl": "Vervang de `...` door wat de hoorder houdt als de hoorder `word` al kende."},
            "arguments": {"en": "The check calls `{call}`, with a list and a word, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(words, word)`?",
                          "nl": "De check roept `{call}` aan, met een lijst en een woord, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(words, word)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. After a success, does the hearer keep only `word`, in a list?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Houdt de hoorder na een succes alleen `word` over, in een lijst?"},
            "almost": {"en": "Right for the list of the lesson. But `{call}` gives {got}, and it should give {want}. Do you use `word` itself, so that it works wherever the word is in the list?",
                       "nl": "Goed voor de lijst van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruik je `word` zelf, zodat het werkt waar het woord ook in de lijst staat?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still have both of its `return` lines?",
                          "nl": "Met `{call}` geeft je functie niets terug. Staan allebei de `return`-regels er nog in?"},
            "correct": {"en": "Right in all {n} cases. In the picture: the number of words first goes up. Why does it come down again?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: het aantal woorden gaat eerst omhoog. Waarom daalt het daarna weer?"},
        },
    ),
    "different": FunctionBox(
        name="different",
        function="different",
        start=_D_START,
        solution=_D,
        visible=[([["mosa", "polu"], ["mosa", "polu", "fesa"], ["polu"], []],)],
        hidden=[([],), ([[], []],), ([["polu"] for _ in range(20)],), ([["mosa", "polu"], ["polu", "mosa"]],),
                ([["zuki"], ["nezu"], ["pofe", "zune", "mori"]],), ([["polu", "polu"]],)],
        first=[_DOTS],
        picture=different_picture,
        mistakes=[
            Mistake("count-all", wrong=_D_COUNT_ALL,
                    en="`{call}` gives {got}, and it should give {want}: you count every word in `seen`, and a word that two agents know is in it twice. How do you count each word once?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je telt elk woord in `seen`, en een woord dat twee agents kennen staat er twee keer in. Hoe tel je elk woord één keer?"),
            Mistake("agents", wrong=_D_AGENTS,
                    en="`{call}` gives {got}, and it should give {want}: that is the number of agents. What does `seen` hold after the two loops?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het aantal agents. Wat zit er in `seen` na de twee `for`-regels?"),
            Mistake("set", wrong=_D_SET,
                    en="`{call}` gives {got}, and it should give {want}: a set of words, not a number. What gives the number of values in a set?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: een set met woorden, geen getal. Wat geeft het aantal waarden in een set?"),
            Mistake("last-agent", wrong=_D_LAST,
                    en="`{call}` gives {got}, and it should give {want}: after the loops, `words` is the list of the last agent only. Which list holds the words of all the agents?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: na de twee `for`-regels is `words` alleen de lijst van de laatste agent. Welke lijst bevat de woorden van alle agents?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of different words in `seen`.",
                      "nl": "Vervang de `...` door het aantal verschillende woorden in `seen`."},
            "arguments": {"en": "The check calls `{call}`, with one list of lists, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(lists)`?",
                          "nl": "De check roept `{call}` aan, met één lijst van lijsten, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(lists)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you count each word in `seen` once?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Tel je elk woord in `seen` één keer?"},
            "almost": {"en": "Right for the lists of the lesson. But `{call}` gives {got}, and it should give {want}. Do you count the words in `seen`, so that it works for every list of lists?",
                       "nl": "Goed voor de lijsten van de les. Maar `{call}` geeft {got}, en het moet {want} zijn. Tel je de woorden in `seen`, zodat het werkt voor elke lijst van lijsten?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return` and the count?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return` en het aantal?"},
            "correct": {"en": "Right in all {n} cases. In the picture: after which game do all the agents use one word?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: na welk spel gebruiken alle agents één woord?"},
        },
    ),
}

# The lesson is done when these are correct. "commonkads" is the choice question at the end.
REQUIRED = ["heard", "different", "commonkads"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("heard", _H_START, "empty", None),
    ("heard", "", "empty", None),
    ("heard", _H, "correct", None),
    ("heard", _h("[w for w in words if w == word]"), "correct", None),
    ("heard", _H_KEEP_ALL, "wrong", "keep-all"),
    ("heard", _H_FORGET_ALL, "wrong", "forget-all"),
    ("heard", _H_ADD_AGAIN, "wrong", "add-again"),
    ("heard", _H_STRING, "wrong", "one-word"),
    ("heard", _h("[words[0]]"), "wrong", None),
    ("heard", _h("[words[-1]]"), "almost", None),
    ("heard", _h("[wrod]"), "error", None),
    ("heard", _H.replace("def heard(words, word):", "def heard(words):"), "error", "arguments"),
    ("heard", "def heard(words, word):\n    if word in words:\n        if len(words) > 99:\n            return [word]\n"
              "    else:\n        return words + [word]\n", "wrong", "unreached"),
    ("heard", _H.replace("return ", "x = "), "wrong", "no-return"),
    ("heard", _H.replace("return ", "print("), "error", None),
    ("heard", "def heard(words, word):\n    print([word])\n", "wrong", "prints"),
    ("heard", _H.replace("    return words + [word]\n", "    extra = ...\n    return words + [word]\n"), "wrong",
     "dots-left"),
    ("heard", "x = 1\n", "wrong", "no-function"),
    ("different", _D_START, "empty", None),
    ("different", "", "empty", None),
    ("different", _D, "correct", None),
    ("different", _d("len({word for word in seen})"), "correct", None),
    ("different", _D_COUNT_ALL, "wrong", "count-all"),
    ("different", _D_AGENTS, "wrong", "agents"),
    ("different", _D_SET, "wrong", "set"),
    ("different", _D_LAST, "wrong", "last-agent"),
    ("different", _d("len(set(seen)) - 1"), "wrong", None),
    ("different", _d("3"), "almost", None),
    ("different", _d("len(set(sen))"), "error", None),
    ("different", _D.replace("def different(lists):", "def different(lists, words):"), "error", "arguments"),
    ("different", _D.replace("    return len(set(seen))\n", "    if len(seen) > 99:\n        return len(set(seen))\n"),
     "wrong", "unreached"),
    ("different", _D.replace("return ", "x = "), "wrong", "no-return"),
    ("different", _D.replace("    return len(set(seen))\n", "    print(len(set(seen)))\n"), "wrong", "prints"),
    ("different", _D.replace("    return len(set(seen))\n", "    extra = ...\n    return len(set(seen))\n"), "wrong",
     "dots-left"),
    ("different", "x = 1\n", "wrong", "no-function"),
]
