# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson hist-fiction-and-policy: how stories about AI enter the debate about it. Isaac Asimov's three
laws for robots and the story "Runaround" (1942); the Frankenstein complex, Asimov's name for the fear that a made
being turns against its maker; "The Terminator" and the stories that the Royal Society looked at in 2018; the hopes and
fears that Cave and Dihal found in stories about AI; and what science fiction got right, such as the screens of
E. M. Forster's "The Machine Stops" (1909). The learner writes more_concern, the stories of a survey that concerned
more people than they excited, and step, one step of the course's own model of the robot Speedy in "Runaround". The
pictures show the urges of that model, what 1,078 people felt about eight stories, and the learner's Speedy, step
after step. And a choice about how to read a story in a debate about policy.

Sources, read on 29 November 2026: Wikipedia, Three Laws of Robotics (the laws in the words of "Runaround", 1942,
collected in "I, Robot", 1950; the stories show robots behaving in unexpected ways as an unintended consequence of
the laws; Asimov's 1964 essay on the stock plot "robots were created and destroyed their creator"); the text of
"Runaround" in Astounding Science Fiction, 1942 (the robot SPD 13, Speedy, on Mercury; the selenium pool 17 miles
away; the order given "casually and without special emphasis", so a weak second law; a strengthened third law; the
gas above the pool; Powell, in danger, breaks the circle through the first law); Wikipedia, Frankenstein complex
(Asimov's term for the fear of mechanical men); the Royal Society, news of 11 December 2018 on the AI
narratives project (Western stories "predominantly show hyper-aggressive figures like the Terminator", Japanese
stories more often AI "as a friend or tool", "significant consequences for research, funding and regulation");
Cave and Dihal, Nature Machine Intelligence 1, 74 to 78 (2019) (four hopes, each paired with a fear; perceptions
"can influence how it is developed, deployed and regulated"); Cave, Coughlan and Dihal, AIES 2019, the paper with
the survey of 1,078 people in the UK (tables 2 to 4: recognition, excited with a score of 8 to 10 and concerned with
a score of 1 to 3, likely and unlikely); Wikipedia, The Machine Stops (November 1909, The Oxford and Cambridge
Review; people alone in rooms under the ground, a machine for something like instant messages and video calls; the
Machine stops). The numbers of the model of Speedy are the course's own: Asimov gives none. Every value a learner's
code gives back is shown through html.escape."""
import html

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "hist-fiction-and-policy"
LANGS = ("en", "nl")

# ======== the survey ======================================================================================================

# Cave, Coughlan and Dihal (AIES 2019), 1,078 people in the UK: the percentage that felt excited by each of eight
# stories about AI (a score of 8 to 10 out of 10), and the percentage that felt concerned (a score of 1 to 3).
EXCITED = {"immortality": 25, "inhumanity": 8, "ease": 29, "obsolescence": 8,
           "gratification": 11, "alienation": 8, "dominance": 17, "uprising": 7}
CONCERNED = {"immortality": 21, "inhumanity": 38, "ease": 13, "obsolescence": 51,
             "gratification": 30, "alienation": 51, "dominance": 34, "uprising": 45}
HOPES = ["immortality", "ease", "gratification", "dominance"]
FEARS = ["inhumanity", "obsolescence", "alienation", "uprising"]   # each the fear of the hope at the same place
PEOPLE = 1078


def more_concern(excited: dict, concerned: dict) -> list:
    """The stories that concerned more people than they excited, in the order of `concerned`."""
    names = []
    for name in concerned:
        if concerned[name] > excited[name]:
            names.append(name)
    return names


# ======== Speedy ==========================================================================================================

# The course's own model of "Runaround": Speedy's urge to obey a casual order is a fixed number, and the urge to
# protect itself is DANGER / distance, so it grows as Speedy comes near the gas above the pool.
DANGER = 7     # the urge to protect itself 1 mile from the pool
START = 17     # miles from the pool, as in the story
WEAK = 2       # the urge to obey the casual order
STEPS = 24     # the steps of the pictures


def step(distance, obey):
    protect = 7 / distance
    if obey > protect:
        return distance - 1
    return distance + 1


def walk(step_fn=step, start=START, obey=WEAK, steps=STEPS) -> list:
    """Speedy's distances, from the start, one step at a time."""
    path = [start]
    for _ in range(steps):
        path.append(step_fn(path[-1], obey))
    return path


def numbers() -> dict:
    path = walk()
    turn = next(k for k in range(1, len(path)) if path[k] > path[k - 1])
    return {"concern": more_concern(EXCITED, CONCERNED), "path": path, "turn": turn,
            "near": min(path), "far": max(path[turn:]), "balance": DANGER / WEAK}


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


def _dot(x: float, y: float, r: float, fill: str, stroke: str = "var(--ea-page)", width: float = 1.2,
         dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
            f'style="fill:{fill};stroke:{stroke};stroke-width:{width}{dashed}"/>')


IDEA_TEXT = {
    "en": {
        "pool": "pool",
        "miles": "miles from the pool",
        "urge": "urge",
        "protect": "urge to protect itself (law 3)",
        "obey": "urge to obey (law 2)",
        "back": "back",
        "closer": "closer",
        "circles": "circles at {balance} miles",
        "alt": "Two urges against the distance to the pool. The urge to protect itself is low far away and climbs steeply near the pool; the urge to obey is a flat line at 2. They cross at {balance} miles: nearer, Speedy steps back, farther away, Speedy steps closer, so Speedy circles there.",
    },
    "nl": {
        "pool": "poel",
        "miles": "mijl van de poel",
        "urge": "drang",
        "protect": "drang om zichzelf te beschermen (wet 3)",
        "obey": "drang om te gehoorzamen (wet 2)",
        "back": "terug",
        "closer": "dichterbij",
        "circles": "cirkelt op {balance} mijl",
        "alt": "Twee drangen tegen de afstand tot de poel. De drang om zichzelf te beschermen is klein ver weg en stijgt steil vlak bij de poel; de drang om te gehoorzamen is een vlakke lijn op 2. De lijnen kruisen op {balance} mijl. Dichterbij stapt Speedy terug en verder weg stapt Speedy dichterbij; dus cirkelt Speedy daar.",
    },
}

# the urge picture: distance 0 to 17 miles from left to right, urge 0 to 7 from bottom to top
_UX0, _UX1, _UY0, _UY1 = 40, 316, 176, 30


def _ux(d: float) -> float:
    return _UX0 + d * (_UX1 - _UX0) / START


def _uy(u: float) -> float:
    return _UY0 + min(u, DANGER) * (_UY1 - _UY0) / DANGER


def _decimal(x: float, lang: str) -> str:
    text_ = f"{x:g}"
    return text_.replace(".", ",") if lang == "nl" else text_


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    balance = DANGER / WEAK
    shown = _decimal(balance, lang)
    parts = []
    for u in range(0, DANGER + 1):
        parts += [_line(_UX0, _uy(u), _UX1, _uy(u), "var(--ea-line)", 1),
                  _t(_UX0 - 6, _uy(u) + 4, str(u), 10.5, 400, "var(--ea-ink-2)", "end")]
    for d in (0, 5, 10, 15, 17):
        parts.append(_t(_ux(d), _UY0 + 16, str(d), 10.5, 400, "var(--ea-ink-2)", "middle"))
    parts += [_t(_UX1, _UY0 + 31, w["miles"], 10.5, 400, "var(--ea-ink-2)", "end"),
              _t(4, 18, w["urge"], 10.5, 400, "var(--ea-ink-2)"),
              _t(_ux(0), _UY0 + 31, w["pool"], 10.5, 400, "var(--ea-ink-2)", "middle")]
    # the urge to protect itself, DANGER / distance, from 1 mile on
    points = [(_ux(d / 4), _uy(DANGER / (d / 4))) for d in range(4, 4 * START + 1)]
    parts.append(_path(points, "var(--ea-ink)", 2.0))
    # the urge to obey: a flat line
    parts.append(_path([(_ux(0), _uy(WEAK)), (_ux(START), _uy(WEAK))], "var(--ea-ink-2)", 1.6, "5 3"))
    # where the two cross
    x = _ux(balance)
    parts += [_line(x, _uy(WEAK), x, _UY0, "var(--ea-ink-3)", 1, "2 2"),
              _dot(x, _uy(WEAK), 4.5, "var(--ea-ink)"),
              _t(x + 8, _uy(WEAK + 1.2), w["circles"].format(balance=shown), 10.5, 600, "var(--ea-ink)")]
    parts += [_t(_ux(1) + 8, _uy(DANGER) + 8, w["protect"], 10.5, 400, "var(--ea-ink)"),
              _t(_UX1, _uy(WEAK) - 7, w["obey"], 10.5, 400, "var(--ea-ink-2)", "end"),
              _t(x - 6, _UY0 - 6, "← " + w["back"], 9.5, 400, "var(--ea-ink-2)", "end"),
              _t(x + 6, _UY0 - 6, w["closer"] + " →", 9.5, 400, "var(--ea-ink-2)")]
    return _svg(_UY0 + 38, w["alt"].format(balance=shown), parts)


# ======== what the learner's function makes ==============================================================================

_STOPPED = object()   # what _call gives for a function that stopped with an error
PICTURE_SECONDS = 3   # what the learner's function gets for each picture

NAMES = {
    "en": {"immortality": "immortality", "inhumanity": "inhumanity", "ease": "ease", "obsolescence": "obsolescence",
           "gratification": "gratification", "alienation": "alienation", "dominance": "dominance",
           "uprising": "uprising"},
    "nl": {"immortality": "onsterfelijkheid", "inhumanity": "onmenselijkheid", "ease": "gemak",
           "obsolescence": "overbodigheid", "gratification": "genot", "alienation": "vervreemding", "dominance": "macht",
           "uprising": "opstand"},
}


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
        "more_concern": {
            "title": "Your stories of concern",
            "intro": "Your `more_concern` on all eight stories of the survey: a dot in the first column for each story your function gives, beside the course's.",
            "none": "Your `more_concern` does not give back a list of the stories yet: the picture appears when it does.",
            "right": "Your stories are the course's: {n} of the 8 concerned more people than they excited. Only ease and immortality did not; even two hopes, gratification and dominance, concerned more people than they excited.",
            "off": "A purple dot or a dashed ring marks a story where your function differs from the course's. Do you compare the concerned dot with the excited ring of each story?",
            "hopes": "hopes",
            "fears": "fears",
            "excited": "excited",
            "concerned": "concerned",
            "yours": "yours",
            "course": "course",
            "alt": "A row for each of the eight stories, four hopes and four fears: a ring at the percentage excited and a dot at the percentage concerned. At the right, a dot for each story your function gives, and a dot for each story the course gives.",
        },
        "step": {
            "title": "Your Speedy",
            "intro": "Your `step`, 24 times, from 17 miles from the pool with the casual order: Speedy's distance after each step, beside the course's.",
            "none": "Your `step` does not give back a distance for every step yet: the picture appears when it does.",
            "right": "Your Speedy walks the course's path: closer, step by step, to {near} miles, and from step {turn} on back and forth between {near} and {far} miles, around {balance} miles, where both urges are equal. A circle, as in the story.",
            "off": "Your Speedy leaves the course's path. Does Speedy step closer only when `obey` is larger than `protect`?",
            "steps": "steps",
            "miles": "miles from the pool",
            "legend_yours": "your Speedy",
            "legend_course": "the course's",
            "alt": "A line chart of Speedy's distance to the pool, step after step: your Speedy as a solid line, the course's Speedy as a dashed line, and a dotted line where both urges are equal.",
        },
    },
    "nl": {
        "more_concern": {
            "title": "Jouw verhalen met meer zorgen",
            "intro": "Jouw `more_concern` op alle acht verhalen van de enquête: een stip in de eerste kolom bij elk verhaal dat je functie geeft, naast de verhalen van de course.",
            "none": "Je `more_concern` geeft nog geen lijst met verhalen terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Je verhalen zijn gelijk aan de verhalen van de course: {n} van de 8 maakten meer mensen bezorgd dan enthousiast. Alleen gemak en onsterfelijkheid niet; zelfs twee soorten hoop, genot en macht, maakten meer mensen bezorgd dan enthousiast.",
            "off": "Een paarse stip of een gestippelde ring geeft een verhaal aan waar je functie verschilt van de course. Vergelijk je bij elk verhaal de stip van bezorgd met de ring van enthousiast?",
            "hopes": "hoop",
            "fears": "angst",
            "excited": "enthousiast",
            "concerned": "bezorgd",
            "yours": "jij",
            "course": "course",
            "alt": "Een rij voor elk van de acht verhalen, vier over hoop en vier over angst: een ring bij het percentage enthousiast en een stip bij het percentage bezorgd. Rechts een stip bij elk verhaal dat jouw functie geeft, en een stip bij elk verhaal dat de course geeft.",
        },
        "step": {
            "title": "Jouw Speedy",
            "intro": "Jouw `step`, 24 keer, vanaf 17 mijl van de poel met het terloopse bevel: de afstand van Speedy na elke stap, naast de afstand van de course.",
            "none": "Je `step` geeft nog niet bij elke stap een afstand terug: de afbeelding verschijnt zodra dat zo is.",
            "right": "Jouw Speedy loopt het pad van de course: stap voor stap dichterbij, tot {near} mijl, en vanaf stap {turn} heen en weer tussen {near} en {far} mijl, rond {balance} mijl, waar beide drangen gelijk zijn. Een cirkel, net als in het verhaal.",
            "off": "Jouw Speedy wijkt af van het pad van de course. Stapt Speedy alleen dichterbij als `obey` groter is dan `protect`?",
            "steps": "stappen",
            "miles": "mijl van de poel",
            "legend_yours": "jouw Speedy",
            "legend_course": "de course",
            "alt": "Een lijngrafiek van de afstand van Speedy tot de poel, stap na stap: jouw Speedy als doorgetrokken lijn, de Speedy van de course als gestreepte lijn, en een gestippelde lijn waar beide drangen gelijk zijn.",
        },
    },
}

# the survey picture: 0 to 60 percent from left to right
_SX0, _SX1, _S_TOP, _S_ROW = 112, 240, 44, 19
_YOURS_X, _COURSE_X = 268, 308


def _sx(p: float) -> float:
    return _SX0 + min(max(p, 0), 60) * (_SX1 - _SX0) / 60


def _rows() -> list:
    """(y, name) for each story, and (y, None) for the two group headings."""
    out, y = [], _S_TOP
    for group in (HOPES, FEARS):
        out.append((y, None))
        y += _S_ROW - 3
        for name in group:
            out.append((y, name))
            y += _S_ROW
        y += 6
    return out


def concern_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["more_concern"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(dict(EXCITED), dict(CONCERNED)))
    if type(got) is not list or not all(type(v) is str for v in got):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    course = more_concern(EXCITED, CONCERNED)
    rows = _rows()
    bottom = rows[-1][0] + 14
    parts = [_t(_YOURS_X, 16, w["yours"], 10, 400, "var(--ea-ink-2)", "middle"),
             _t(_COURSE_X, 16, w["course"], 10, 400, "var(--ea-ink-2)", "middle"),
             _dot(14, 12, 3.6, "none", "var(--ea-ink-2)", 1.4), _t(21, 16, w["excited"], 10, 400, "var(--ea-ink-2)"),
             _dot(94, 12, 3.6, "var(--ea-ink)"), _t(101, 16, w["concerned"], 10, 400, "var(--ea-ink-2)")]
    for p in (0, 20, 40, 60):
        parts += [_line(_sx(p), _S_TOP - 8, _sx(p), bottom - 6, "var(--ea-line)", 1),
                  _t(_sx(p), bottom + 6, f"{p}%", 10, 400, "var(--ea-ink-2)", "middle")]
    groups = iter([w["hopes"], w["fears"]])
    for y, name in rows:
        if name is None:
            parts.append(_t(4, y + 4, next(groups), 10, 600, "var(--ea-ink-2)"))
            continue
        e, c = EXCITED[name], CONCERNED[name]
        parts += [_t(10, y + 4, NAMES[lang][name], 11, 400, "var(--ea-ink)"),
                  _line(_sx(e), y, _sx(c), y, "var(--ea-ink-3)", 1.4),
                  _dot(_sx(e), y, 3.6, "var(--ea-page)", "var(--ea-ink-2)", 1.4),
                  _dot(_sx(c), y, 3.6, "var(--ea-ink)")]
        mine, theirs = name in got, name in course
        if theirs:
            parts.append(_dot(_COURSE_X, y, 3.4, "var(--ea-ink-2)", "var(--ea-ink-2)", 1))
        if mine:
            parts.append(_dot(_YOURS_X, y, 3.4, "var(--ea-ink)" if theirs else "var(--ea-loss)",
                              "var(--ea-ink)" if theirs else "var(--ea-loss)", 1))
        elif theirs:
            parts.append(_dot(_YOURS_X, y, 5, "none", "var(--ea-loss)", 1.2, "2 2"))
    svg = _svg(bottom + 12, w["alt"], parts)
    if got == course:
        said = _note(w["right"].format(n=len(course)))
    else:
        said = _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + said, alt=w["title"])


# the path picture: steps 0 to 24 from left to right, 0 to 20 miles from bottom to top
_PX0, _PX1, _PY0, _PY1 = 40, 316, 176, 34
_TOP_MILES = 20


def _px(k: int) -> float:
    return _PX0 + k * (_PX1 - _PX0) / STEPS


def _py(d: float) -> float:
    return _PY0 + min(max(d, 0), _TOP_MILES) * (_PY1 - _PY0) / _TOP_MILES


def _number(x) -> bool:
    return type(x) in (int, float) and x == x and -1e6 < x < 1e6


def _learner_walk(fn) -> object:
    """Speedy's distances with the learner's step; _STOPPED when a step fails or gives no number."""
    def run_():
        path = [START]
        for _ in range(STEPS):
            nxt = fn(path[-1], WEAK)
            if not _number(nxt):
                return _STOPPED
            path.append(nxt)
        return path
    return _call(run_)


def step_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["step"]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _learner_walk(fn)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    f = numbers()
    course = f["path"]
    parts = []
    for d in range(0, _TOP_MILES + 1, 5):
        parts += [_line(_PX0, _py(d), _PX1, _py(d), "var(--ea-line)", 1),
                  _t(_PX0 - 6, _py(d) + 4, str(d), 10.5, 400, "var(--ea-ink-2)", "end")]
    for k in (0, 6, 12, 18, 24):
        parts.append(_t(_px(k), _PY0 + 16, str(k), 10.5, 400, "var(--ea-ink-2)", "middle"))
    parts += [_t(_PX1, _PY0 + 31, w["steps"], 10.5, 400, "var(--ea-ink-2)", "end"),
              _t(4, _PY1 - 12, w["miles"], 10.5, 400, "var(--ea-ink-2)"),
              _line(_PX0, _py(f["balance"]), _PX1, _py(f["balance"]), "var(--ea-ink-3)", 1, "2 2")]
    same = got == course
    parts.append(_path([(_px(k), _py(d)) for k, d in enumerate(course)], "var(--ea-ink-3)", 1.4, "4 3"))
    parts.append(_path([(_px(k), _py(d)) for k, d in enumerate(got)],
                       "var(--ea-ink)" if same else "var(--ea-loss)", 2.0))
    color = "var(--ea-ink)" if same else "var(--ea-loss)"
    parts += [_line(_PX0 + 92, 14, _PX0 + 110, 14, color, 2.0),
              _t(_PX0 + 116, 18, w["legend_yours"], 10.5, 600, "var(--ea-ink)"),
              _line(_PX0 + 196, 14, _PX0 + 214, 14, "var(--ea-ink-3)", 1.4, "4 3"),
              _t(_PX0 + 220, 18, w["legend_course"], 10.5, 400, "var(--ea-ink-2)")]
    svg = _svg(_PY0 + 38, w["alt"], parts)
    if same:
        said = _note(w["right"].format(near=f["near"], far=f["far"], turn=f["turn"],
                                       balance=_decimal(f["balance"], lang)))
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
SHOWN_EXCITED = {"ease": 29, "uprising": 7, "immortality": 25, "dominance": 17}
SHOWN_CONCERNED = {"ease": 13, "uprising": 45, "immortality": 21, "dominance": 34}

# exercise 1: more_concern
_M_HEAD = ("def more_concern(excited, concerned):\n"
           "    names = []\n"
           "    for name in concerned:\n")
_M_TAIL = ("            names.append(name)\n"
           "    return names\n")


def _m(fill: str) -> str:
    return _M_HEAD + f"        if {fill}:\n" + _M_TAIL


_M_START = _m("...")
_M = _m("concerned[name] > excited[name]")
_M_BACKWARDS = _m("concerned[name] < excited[name]")
_M_HALF = _m("concerned[name] > 50")
_M_ALL = _m("name in excited")

# exercise 2: step
_S_HEAD = ("def step(distance, obey):\n"
           "    protect = 7 / distance\n")
_S_TAIL = ("        return distance - 1\n"
           "    return distance + 1\n")


def _s(fill: str) -> str:
    return _S_HEAD + f"    if {fill}:\n" + _S_TAIL


_S_START = _s("...")
_S = _s("obey > protect")
_S_BACKWARDS = _s("obey < protect")
_S_DISTANCE = _s("obey > distance")
_S_SEVEN = _s("obey > 7")

EXERCISES = {
    "more_concern": FunctionBox(
        name="more_concern",
        function="more_concern",
        start=_M_START,
        solution=_M,
        visible=[(dict(SHOWN_EXCITED), dict(SHOWN_CONCERNED))],
        hidden=[({}, {}),
                ({"uprising": 7}, {"uprising": 45}),
                ({"ease": 29}, {"ease": 13}),
                ({"x": 20, "y": 8}, {"x": 20, "y": 51}),
                (dict(EXCITED), dict(CONCERNED))],
        first=[_DOTS],
        picture=concern_picture,
        mistakes=[
            Mistake("backwards", wrong=_M_BACKWARDS,
                    en="`{call}` gives {got}, and it should give {want}: you keep the stories that excited more people than they concerned. Which of the two numbers should be the larger one?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de verhalen die meer mensen enthousiast dan bezorgd maakten. Welk van de twee getallen moet het grootste zijn?"),
            Mistake("half", wrong=_M_HALF,
                    en="`{call}` gives {got}, and it should give {want}: you keep the stories that concerned more than half of the people. The question is whether more people were concerned than excited: what do you compare `concerned[name]` with?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je houdt de verhalen die meer dan de helft van de mensen bezorgd maakten. De vraag is of meer mensen bezorgd dan enthousiast waren: waarmee vergelijk je `concerned[name]`?"),
            Mistake("all", wrong=_M_ALL,
                    en="`{call}` gives {got}, and it should give {want}: every story is a key of `excited`, so your test is always true. Which two numbers of the story do you compare?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: elk verhaal is een key van `excited`, dus is je test altijd waar. Welke twee getallen van het verhaal vergelijk je?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a comparison: were more people concerned by the story `name` than excited by it?",
                      "nl": "Vervang de `...` door een vergelijking: waren meer mensen bezorgd over het verhaal `name` dan enthousiast?"},
            "arguments": {"en": "The check calls `{call}`, with two dictionaries, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(excited, concerned)`?",
                          "nl": "De check roept `{call}` aan, met twee dictionaries, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(excited, concerned)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you compare `concerned[name]` with `excited[name]`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vergelijk je `concerned[name]` met `excited[name]`?"},
            "almost": {"en": "Right for the stories the check shows first. But `{call}` gives {got}, and it should give {want}. Do you compare the two numbers of each story, so that it works for every survey?",
                       "nl": "Goed voor de verhalen die de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Vergelijk je de twee getallen van elk verhaal, zodat het werkt voor elke enquête?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return names`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return names`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which hopes concerned more people than they excited?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke soorten hoop maakten meer mensen bezorgd dan enthousiast?"},
        },
    ),
    "step": FunctionBox(
        name="step",
        function="step",
        start=_S_START,
        solution=_S,
        visible=[(17, 2)],
        hidden=[(4, 2), (3, 2), (2, 5), (1, 5), (10, 0.5), (7, 1), (2, 8)],
        first=[_DOTS],
        picture=step_picture,
        mistakes=[
            Mistake("backwards", wrong=_S_BACKWARDS,
                    en="`{call}` gives {got}, and it should give {want}: your Speedy steps back while the urge to obey is the stronger one. Which urge should win for a step closer?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: jouw Speedy stapt terug terwijl de drang om te gehoorzamen de sterkste is. Welke drang moet winnen voor een stap dichterbij?"),
            Mistake("distance", wrong=_S_DISTANCE,
                    en="`{call}` gives {got}, and it should give {want}: you compare the urge to obey with the distance, not with the urge to protect itself. Which name holds that urge?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je vergelijkt de drang om te gehoorzamen met de afstand, niet met de drang om zichzelf te beschermen. Welke naam bevat deze drang?"),
            Mistake("seven", wrong=_S_SEVEN,
                    en="`{call}` gives {got}, and it should give {want}: 7 is the urge to protect itself at 1 mile from the pool, and farther away the urge is smaller. Which name holds the urge at this distance?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: 7 is de drang om zichzelf te beschermen op 1 mijl van de poel, en verder weg is de drang kleiner. Welke naam bevat de drang op deze afstand?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a comparison: is the urge to obey, `obey`, larger than the urge to protect itself, `protect`?",
                      "nl": "Vervang de `...` door een vergelijking: is de drang om te gehoorzamen, `obey`, groter dan de drang om zichzelf te beschermen, `protect`?"},
            "arguments": {"en": "The check calls `{call}`, with a distance and an urge, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(distance, obey)`?",
                          "nl": "De check roept `{call}` aan, met een afstand en een drang, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(distance, obey)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does Speedy step closer only when `obey` is larger than `protect`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Stapt Speedy alleen dichterbij als `obey` groter is dan `protect`?"},
            "almost": {"en": "Right for the case the check shows first. But `{call}` gives {got}, and it should give {want}. Do you compare `obey` with `protect`, and does Speedy step back when the two are equal?",
                       "nl": "Goed voor het geval dat de check als eerste laat zien. Maar `{call}` geeft {got}, en het moet {want} zijn. Vergelijk je `obey` met `protect`, en stapt Speedy terug als de twee gelijk zijn?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does every way through it still end with a `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt elke weg door je functie nog met een `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where does your Speedy end up, and why does it never reach the pool?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar komt jouw Speedy uit, en waarom bereikt Speedy de poel nooit?"},
        },
    ),
}

# The lesson is done when these are correct. "thought" is the choice question at the end.
REQUIRED = ["more_concern", "step", "thought"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("more_concern", _M_START, "empty", None),
    ("more_concern", "", "empty", None),
    ("more_concern", _M, "correct", None),
    ("more_concern", _m("excited[name] < concerned[name]"), "correct", None),
    ("more_concern", _M_BACKWARDS, "wrong", "backwards"),
    ("more_concern", _M_HALF, "wrong", "half"),
    ("more_concern", _M_ALL, "wrong", "all"),
    ("more_concern", _m("False"), "wrong", None),
    ("more_concern", _m("concerned[name] > 30"), "almost", None),
    ("more_concern", _m("concerned[name] > excite[name]"), "error", None),
    ("more_concern", _M.replace("def more_concern(excited, concerned):", "def more_concern(excited):"), "error",
     "arguments"),
    ("more_concern", _M.replace("    return names\n", "    if len(names) > 99:\n        return names\n"), "wrong",
     "unreached"),
    ("more_concern", _M.replace("    return names\n", "    x = names\n"), "wrong", "no-return"),
    ("more_concern", _M.replace("    return names\n", "    print(names)\n"), "wrong", "prints"),
    ("more_concern", _M.replace("    return names\n", "    extra = ...\n    return names\n"), "wrong", "dots-left"),
    ("more_concern", "x = 1\n", "wrong", "no-function"),
    ("step", _S_START, "empty", None),
    ("step", "", "empty", None),
    ("step", _S, "correct", None),
    ("step", _s("protect < obey"), "correct", None),
    ("step", _S_BACKWARDS, "wrong", "backwards"),
    ("step", _S_DISTANCE, "wrong", "distance"),
    ("step", _S_SEVEN, "wrong", "seven"),
    ("step", _s("False"), "wrong", None),
    ("step", _s("obey >= protect"), "almost", None),
    ("step", _s("distance > 10"), "almost", None),
    ("step", _s("obey > protects"), "error", None),
    ("step", _S.replace("def step(distance, obey):", "def step(distance):"), "error", "arguments"),
    ("step", _S.replace("    return distance + 1\n", "    if distance > 99:\n        return distance + 1\n"), "wrong",
     "unreached"),
    ("step", _S.replace("        return distance - 1\n    return distance + 1\n",
                        "        x = distance - 1\n    x = distance + 1\n"), "wrong", "no-return"),
    ("step", _S.replace("        return distance - 1\n    return distance + 1\n",
                        "        print(distance - 1)\n    print(distance + 1)\n"), "wrong", "prints"),
    ("step", _S.replace("    return distance + 1\n", "    extra = ...\n    return distance + 1\n"), "wrong",
     "dots-left"),
    ("step", "x = 1\n", "wrong", "no-function"),
]
