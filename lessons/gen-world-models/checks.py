# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-world-models: a world model of a small grid game. A player walks through a room of 5 by 8
places with two crates in it, and sees the 3 by 3 tiles around itself: a frame. From 3,000 recorded steps of a player
that moves at random, a table of counts learns which frame comes after a frame and an action; the model predicts the
most frequent one, and a dream plays inside the model, each frame made from the frame the model made before. The room,
the recorded play, the course's learn, predict, dream and mistakes, the functions the learner writes, their pictures and
the play block.

The room, the play and the pictures are the course's own. The facts in the lesson: Genie 3 (Google DeepMind, August 5,
2025), GameNGen (Valevski and others, 2024, arXiv 2408.14837) and World Models (Ha and Schmidhuber, 2018, arXiv
1803.10122)."""
import html

import numpy as np

from everything_ai import check, yours
from everything_ai.check import MISSING, FunctionBox, Mistake

LANGS = ("en", "nl")
ROOM = (
    "##########",
    "#........#",
    "#.c......#",
    "#........#",
    "#......c.#",
    "#........#",
    "##########",
)
TILES = {".": 0, "#": 1, "c": 2}   # floor, wall, crate: the numbers of a frame
FLOOR, WALL, CRATE = 0, 1, 2
GRID = np.array([[TILES[ch] for ch in row] for row in ROOM])
MOVES = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
ACTIONS = list(MOVES)
ARROWS = {"up": "↑", "down": "↓", "left": "←", "right": "→"}
START = (3, 8)          # where the walks of the lesson start: the wall on the right, a crate down to the left
RECORD_START = (3, 4)   # where the recorded play starts
STEPS = 3000
SEED = 0
WALK = ["left", "left", "left", "right", "right", "right"]
SMALL_WALK = WALK + ["left", "right"]
SQUARE = ["up", "up", "left", "left", "down", "down", "right", "right"]
MAX_MOVES = 200         # the play block stops taking moves after this many


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


# ======== the game ======================================================================================================

def view(place) -> tuple:
    """The frame at a place: the 3 by 3 tiles around it, as a tuple of three rows of three numbers."""
    r, c = place
    return tuple(tuple(int(v) for v in GRID[r - 1 + i, c - 1:c + 2]) for i in range(3))


def step(place, action):
    """One step of the game: the place next to `place` in the direction of `action`, or `place` itself when a wall or
    a crate is in the way."""
    r, c = place[0] + MOVES[action][0], place[1] + MOVES[action][1]
    return (r, c) if GRID[r, c] == FLOOR else place


def record(steps: int = STEPS, seed: int = SEED, start=RECORD_START) -> list:
    """Recorded play: a player that picks one of the four actions at random at every step, as a list of
    (frame, action, frame after) for every step."""
    rng = np.random.default_rng(seed)
    place, play = start, []
    for _ in range(steps):
        action = ACTIONS[int(rng.integers(4))]
        after = step(place, action)
        play.append((view(place), action, view(after)))
        place = after
    return play


def walked(start, actions) -> list:
    """The play of a walk: (frame, action, frame after) for every action, from `start`."""
    place, play = start, []
    for action in actions:
        after = step(place, action)
        play.append((view(place), action, view(after)))
        place = after
    return play


def places_of(start, actions) -> list:
    """Every place of a walk, the start included."""
    out = [start]
    for action in actions:
        out.append(step(out[-1], action))
    return out


def real_frames(start, actions) -> list:
    """The frames the real game shows on a walk, the start included."""
    return [view(p) for p in places_of(start, actions)]


PLACES = [(r, c) for r in range(GRID.shape[0]) for c in range(GRID.shape[1]) if GRID[r, c] == FLOOR]
EMPTY = ((0, 0, 0), (0, 0, 0), (0, 0, 0))   # floor all around: the frame of 10 places
CORNER = view((1, 1))
START_FRAME = view(START)
CRATES = ((2, 2, 2), (2, 0, 2), (2, 2, 2))   # a frame the play never shows
WALL_LEFT = view((3, 1))


# ======== the course's code ===========================================================================================

def learn(play) -> dict:
    """The course's learn: for every pair of a frame and an action, how often each frame came after it."""
    model = {}
    for frame, action, after in play:
        key = (frame, action)
        if key not in model:
            model[key] = {}
        if after not in model[key]:
            model[key][after] = 0
        model[key][after] += 1
    return model


def predict(model, frame, action):
    """The course's predict: the frame that came most often after the frame and the action, the first one seen where
    several tie; the frame itself for a pair the play never showed."""
    key = (frame, action)
    if key not in model:
        return frame
    counts = model[key]
    best = None
    most = 0
    for after in counts:
        if counts[after] > most:
            best = after
            most = counts[after]
    return best


def dream(model, frame, actions) -> list:
    """The course's dream: the start frame, then for every action the frame the model predicts from the frame before."""
    frames = [frame]
    for action in actions:
        frame = predict(model, frame, action)
        frames.append(frame)
    return frames


def mistakes(dreamed, real) -> list:
    """The course's mistakes: for every frame, how many of its 9 tiles differ between the dream and the real game."""
    counts = []
    for i in range(len(real)):
        wrong = (np.array(dreamed[i]) != np.array(real[i])).sum()
        counts.append(int(wrong))
    return counts


PLAY = record()
MODEL = learn(PLAY)
SMALL_PLAY = walked(START, SMALL_WALK)
SMALL_MODEL = learn(SMALL_PLAY)
WALK_REAL = real_frames(START, WALK)
WALK_DREAM = dream(MODEL, START_FRAME, WALK)
WALK_MISTAKES = mistakes(WALK_DREAM, WALK_REAL)                    # [0, 0, 0, 0, 1, 1, 4]
SQUARE_REAL = real_frames(START, SQUARE)
SQUARE_DREAM = dream(MODEL, START_FRAME, SQUARE)
EMPTY_PLACES = [p for p in PLACES if view(p) == EMPTY]             # 10 places
FRAMES = sorted({view(p) for p in PLACES})                         # 23 frames


def empty_right() -> list:
    """What came after floor all around and a step to the right: (frame, count), most frequent first."""
    counts = MODEL[(EMPTY, "right")]
    return sorted(counts.items(), key=lambda kv: -kv[1])


def visits() -> dict:
    """How often the recorded play stood on each place, the start included."""
    rng = np.random.default_rng(SEED)
    place, out = RECORD_START, {p: 0 for p in PLACES}
    out[place] += 1
    for _ in range(STEPS):
        place = step(place, ACTIONS[int(rng.integers(4))])
        out[place] += 1
    return out


def moved(moves, action) -> list:
    """The moves of the play block with one more, up to MAX_MOVES."""
    moves = list(moves)
    return moves + [action] if len(moves) < MAX_MOVES else moves


class _Value:
    """A value of the check that names itself in a call, as `model`, and is made new for every call."""

    def __init__(self, name_: str, make):
        self.name, self.make = name_, make

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.make()


def _copied_model(model: dict):
    return lambda: {k: dict(v) for k, v in model.items()}


V_SMALL_PLAY = _Value("small_play", lambda: list(SMALL_PLAY))
V_PLAY = _Value("play", lambda: list(PLAY))
V_BUMPS = _Value("bumps", lambda: walked((1, 1), ["up", "up", "left", "down", "right"]))
V_MODEL = _Value("model", _copied_model(MODEL))
V_SMALL = _Value("small", _copied_model(SMALL_MODEL))
V_TIED = _Value("tied", lambda: {(EMPTY, "left"): {WALL_LEFT: 3, EMPTY: 3}})
V_EMPTY = _Value("empty", lambda: EMPTY)
V_CORNER = _Value("corner", lambda: CORNER)
V_START = _Value("start", lambda: START_FRAME)
V_CRATES = _Value("crates", lambda: CRATES)
V_DREAMED = _Value("dreamed", lambda: list(WALK_DREAM))
V_REAL = _Value("real", lambda: list(WALK_REAL))
V_DREAMED_SQUARE = _Value("dreamed_square", lambda: list(SQUARE_DREAM))
V_REAL_SQUARE = _Value("real_square", lambda: list(SQUARE_REAL))


# ======== what a value looks like in a message ========================================================================

def _frame_ok(frame) -> bool:
    """A frame as the game makes it: three rows of three tile numbers."""
    try:
        rows = [list(row) for row in frame]
        return len(rows) == 3 and all(len(row) == 3 and all(int(v) == v and int(v) in (0, 1, 2) for v in row)
                                      for row in rows)
    except (TypeError, ValueError):
        return False


def _frame_code(frame) -> str:
    return "`" + repr(tuple(tuple(int(v) for v in row) for row in frame)) + "`"


def show_model(v) -> dict:
    """A model in a message: how many keys, and what its counts add up to."""
    if type(v) is not dict:
        text = check._as_value(v)
        return {"en": text, "nl": text}
    n = len(v)
    try:
        total = sum(c for counts in v.values() for c in counts.values())
    except (AttributeError, TypeError):
        return {"en": f"a dict with {n} keys", "nl": f"een dict met {n} keys"}
    return {"en": f"a dict with {n} keys, whose counts add up to {number(total, 'en')}",
            "nl": f"een dict met {n} keys, en de tellingen zijn samen {number(total, 'nl')}"}


def show_frame(v) -> dict:
    """A frame in a message, as code; anything else as the check shows it."""
    if _frame_ok(v):
        return {"en": _frame_code(v), "nl": _frame_code(v)}
    text = check._as_value(v)
    return {"en": text, "nl": text}


def show_frames(v) -> dict:
    """A list of frames in a message: how many, and the last one."""
    if isinstance(v, list) and v and all(_frame_ok(f) for f in v):
        return {"en": f"a list of {len(v)} frames, the last {_frame_code(v[-1])}",
                "nl": f"een lijst van {len(v)} beelden, met als laatste {_frame_code(v[-1])}"}
    if isinstance(v, list) and len(v) > 3:
        return {"en": f"a list of {len(v)} values", "nl": f"een lijst van {len(v)} waarden"}
    text = check._as_value(v)
    return {"en": text, "nl": text}


# ======== drawing ======================================================================================================

WIDTH = 330
_FILL = {FLOOR: "var(--ea-page)", WALL: "var(--ea-ink-3)", CRATE: "var(--ea-inset)"}
_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = ("font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;"
            "max-width:var(--ea-measure)")
_TEXT = 'font-family="var(--ea-font-ui)" font-size="12" fill="var(--ea-ink-2)"'
_BOLD = 'font-family="var(--ea-font-ui)" font-size="12" font-weight="600" fill="var(--ea-ink)"'


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{html.escape(text_)}</div>'


def _tile(v: int, x: float, y: float, cell: float) -> str:
    out = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" fill="{_FILL[v]}" '
           f'stroke="var(--ea-line)" stroke-width="1"/>')
    if v == CRATE:   # a box with a cross
        m = cell * 0.18
        a, b = x + m, y + m
        s = cell - 2 * m
        out += (f'<rect x="{a:.1f}" y="{b:.1f}" width="{s:.1f}" height="{s:.1f}" fill="none" stroke="var(--ea-ink-2)" '
                f'stroke-width="1.5"/><path d="M{a:.1f} {b:.1f}L{a + s:.1f} {b + s:.1f}M{a + s:.1f} {b:.1f}L{a:.1f} '
                f'{b + s:.1f}" stroke="var(--ea-ink-2)" stroke-width="1.2"/>')
    return out


def _player(x: float, y: float, cell: float) -> str:
    return f'<circle cx="{x + cell / 2:.1f}" cy="{y + cell / 2:.1f}" r="{cell * 0.28:.1f}" fill="var(--ea-ink)"/>'


def frame_svg(frame, x: float, y: float, cell: float, *, made: bool = False, wrong=()) -> str:
    """A frame: its 9 tiles with the player in the middle. `made`: a frame the model made, with an orange edge;
    `wrong`: the tiles that differ from the real game, edged in purple."""
    out = []
    for i in range(3):
        for j in range(3):
            out.append(_tile(int(frame[i][j]), x + j * cell, y + i * cell, cell))
    out.append(_player(x + cell, y + cell, cell))
    for i, j in wrong:
        out.append(f'<rect x="{x + j * cell + 1.5:.1f}" y="{y + i * cell + 1.5:.1f}" width="{cell - 3:.1f}" '
                   f'height="{cell - 3:.1f}" fill="none" stroke="var(--ea-loss)" stroke-width="2.5"/>')
    if made:
        out.append(f'<rect x="{x - 2:.1f}" y="{y - 2:.1f}" width="{3 * cell + 4:.1f}" height="{3 * cell + 4:.1f}" '
                   f'rx="2" fill="none" stroke="var(--ea-pred)" stroke-width="2.5"/>')
    return "".join(out)


def _unknown_svg(x: float, y: float, cell: float) -> str:
    """The place of a frame the learner's code did not give."""
    s = 3 * cell
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" fill="none" stroke="var(--ea-loss)" '
            f'stroke-width="1.5" stroke-dasharray="4 3"/><text x="{x + s / 2:.1f}" y="{y + s / 2 + 5:.1f}" '
            f'text-anchor="middle" font-family="var(--ea-font-ui)" font-size="14" fill="var(--ea-loss-text)">?</text>')


def _differ(a, b) -> list:
    """The tiles where two frames differ, as (row, column)."""
    return [(i, j) for i in range(3) for j in range(3) if int(a[i][j]) != int(b[i][j])]


def map_svg(x: float, y: float, cell: float, *, player=None, marks=()) -> str:
    """The room: walls, floor and crates; the player at `player`, and dashed circles on the places in `marks`."""
    out = []
    for r in range(GRID.shape[0]):
        for c in range(GRID.shape[1]):
            out.append(_tile(int(GRID[r, c]), x + c * cell, y + r * cell, cell))
    for r, c in marks:
        out.append(f'<circle cx="{x + c * cell + cell / 2:.1f}" cy="{y + r * cell + cell / 2:.1f}" r="{cell * 0.3:.1f}" '
                   f'fill="none" stroke="var(--ea-ink-2)" stroke-width="1.5" stroke-dasharray="3 2"/>')
    if player is not None:
        out.append(_player(x + player[1] * cell, y + player[0] * cell, cell))
    return "".join(out)


def _svg(width: float, height: float, alt: str, body: str) -> str:
    return (f'<svg viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" height="{height:.0f}" role="img" '
            f'aria-label="{html.escape(alt)}" style="max-width:100%;height:auto;display:block">{body}</svg>')


def _text(x: float, y: float, s: str, *, anchor: str = "start", bold: bool = False, loss: bool = False) -> str:
    style = _BOLD if bold else _TEXT
    if loss:
        style = style.replace('fill="var(--ea-ink-2)"', 'fill="var(--ea-loss-text)"')
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" {style}>{html.escape(s)}</text>'


# ======== the idea and the places =====================================================================================

IDEA_TEXT = {
    "en": {"title": "What the model counted", "from": "floor all around",
           "then": "then a step to the right, and next came:",
           "times": "{k} times", "say": "Of the {n} steps to the right from floor all around, {k} gave floor all around again: the model predicts that frame, edged in orange.",
           "alt": "The frame of floor all around, and the four frames that came after a step to the right in the recorded play, each with how often it came; the most frequent one is edged in orange."},
    "nl": {"title": "Wat het model telde", "from": "overal vloer",
           "then": "dan een stap naar rechts, en daarna kwam:",
           "times": "{k} keer", "say": "Van de {n} stappen naar rechts vanaf overal vloer gaven er {k} weer overal vloer: het model voorspelt dat beeld, met de oranje rand.",
           "alt": "Het beeld met overal vloer, en de vier beelden na een stap naar rechts in het opgenomen spel, elk met hoe vaak het beeld kwam; het vaakste beeld heeft een oranje rand."},
}


def counts_svg(counts: list, lang: str, *, start=EMPTY) -> str:
    """A frame, and the frames that came after it with their counts, most frequent first; the first one edged in
    orange, as the model's prediction."""
    w = IDEA_TEXT[_lang(lang)]
    cell = 15
    body = [frame_svg(start, 0, 6, cell), _text(54, 22, w["from"], bold=True), _text(54, 40, w["then"])]
    shown = counts[:4]
    for k, (frame, n) in enumerate(shown):
        x = 4 + k * 82
        body.append(frame_svg(frame, x + 2, 66, cell, made=k == 0))
        body.append(_text(x + 24, 128, w["times"].format(k=number(n, lang)), anchor="middle", bold=k == 0))
    return _svg(WIDTH, 136, w["alt"], "".join(body))


def idea_html(lang: str) -> str:
    """The idea of the lesson: what came after floor all around and a step to the right, with the counts."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    counts = empty_right()
    total = sum(n for _, n in counts)
    body = counts_svg(counts, lang) + _note(w["say"].format(n=number(total, lang), k=number(counts[0][1], lang)))
    return yours.figure(w["title"], body, alt=w["alt"])


PLACES_TEXT = {
    "en": {"title": "Ten places, one frame",
           "say": "In {k} of the {n} places, all the player sees is floor all around, marked with a dashed circle. From that frame alone, nothing tells them apart.",
           "alt": "The room of the game, 5 by 8 places inside a wall, with two crates; the ten places where all the player sees is floor are marked with a dashed circle."},
    "nl": {"title": "Tien plaatsen, één beeld",
           "say": "Op {k} van de {n} plaatsen ziet de speler slechts vloer om zich heen, aangegeven met een gestippelde cirkel. Uit dat beeld alleen is niet te zien welke plaats het is.",
           "alt": "De kamer van het spel, 5 bij 8 plaatsen binnen een muur, met twee kratten; de tien plaatsen waar de speler slechts vloer ziet hebben een gestippelde cirkel."},
}


def places_html(lang: str) -> str:
    """The room with the places where the frame is floor all around."""
    lang = _lang(lang)
    w = PLACES_TEXT[lang]
    cell = 26
    body = _svg(10 * cell, 7 * cell, w["alt"], map_svg(0, 0, cell, marks=EMPTY_PLACES))
    body += _note(w["say"].format(k=len(EMPTY_PLACES), n=len(PLACES)))
    return yours.figure(w["title"], body, alt=w["alt"])


ROOM_TEXT = {
    "en": {"title": "The room and a frame",
           "say": "The room has {n} places to stand, two crates and a wall around it. The player stands at the dot, beside the wall, with a crate down to the left; on the right is what the player sees there: the frame {f}.",
           "you": "the frame", "alt": "The room of the game with the player beside the wall on the right, and the frame of 3 by 3 tiles the player sees there: the wall on the right, a crate down to the left."},
    "nl": {"title": "De kamer en een beeld",
           "say": "De kamer heeft {n} plaatsen om op te staan, twee kratten en een muur eromheen. De speler staat bij de stip, naast de muur, met een krat linksonder; rechts staat wat de speler daar ziet: het beeld {f}.",
           "you": "het beeld", "alt": "De kamer van het spel met de speler naast de muur rechts, en het beeld van 3 bij 3 tegels dat de speler daar ziet: de muur rechts, een krat linksonder."},
}


def room_html(lang: str) -> str:
    """The room with the player at the start of the walks, and the frame the player sees there."""
    lang = _lang(lang)
    w = ROOM_TEXT[lang]
    cell = 22
    body = map_svg(0, 0, cell, player=START) + frame_svg(START_FRAME, 244, 40, 22)
    body += _text(277, 26, w["you"], anchor="middle")
    svg = _svg(WIDTH, 7 * cell, w["alt"], body)
    say = w["say"].format(n=len(PLACES), f=repr(START_FRAME))
    return yours.figure(w["title"], svg + _note(say), alt=w["alt"])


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


PICTURE_TEXT = {
    "en": {"learn": {"title": "Your model of the recorded play",
                     "say": "Your `learn` on all {s} steps of the play: a dict with {k} keys, whose counts add up to {t}. Above, what it counted after floor all around and a step to the right.",
                     "missing": "Your `learn` on all {s} steps of the play: a dict with {k} keys, but nothing under floor all around and a step to the right.",
                     "none": "Your `learn` stops with an error, takes too long, or gives something other than a dict of counts, so nothing can be drawn yet."},
           "predict": {"title": "Your predictions from floor all around",
                       "from": "from", "say": "Your `predict` with the course's model, from floor all around, for each of the four actions. A guess that is not a frame shows as a question mark.",
                       "none": "Your `predict` stops with an error or takes too long, so nothing can be drawn yet."},
           "dream": {"title": "Your dream of the walk",
                     "game": "the game", "dreamed": "your dream",
                     "say": "Three steps to the left and three back, from beside the wall. Your dream, with the course's model and `predict`, edged in orange, under the real game; a tile that differs from the game is edged in purple: {m} in all.",
                     "none": "Your `dream` stops with an error, takes too long, or gives something other than a list of frames, so nothing can be drawn yet."},
           "mistakes": {"title": "Your count of the mistakes",
                        "frame": "frame", "say": "Your `mistakes` on the dream of the walk: the tiles of each frame that differ from the real game, out of 9.",
                        "none": "Your `mistakes` stops with an error, takes too long, or gives something other than a list of numbers, one for each frame, so nothing can be drawn yet."},
           "alt": {"learn": "The frames that came after floor all around and a step to the right, with the counts of your model.",
                   "predict": "The frame of floor all around, and the frame your function guesses for each of the four actions.",
                   "dream": "Seven frames of the real game in a row, and under them the seven frames of your dream, with the tiles that differ edged in purple.",
                   "mistakes": "Bars for the seven frames of the dream, each as high as the number of tiles your function counted for it."}},
    "nl": {"learn": {"title": "Je model van het opgenomen spel",
                     "say": "Je `learn` op alle {s} stappen van het opgenomen spel: een dict met {k} keys, en de tellingen zijn samen {t}. Hierboven staat wat er geteld is na overal vloer en een stap naar rechts.",
                     "missing": "Je `learn` op alle {s} stappen van het opgenomen spel: een dict met {k} keys, zonder iets onder overal vloer en een stap naar rechts.",
                     "none": "Je `learn` stopt met een fout, duurt te lang, of geeft iets anders dan een dict met tellingen, en er is nog niets te tekenen."},
           "predict": {"title": "Je voorspellingen vanaf overal vloer",
                       "from": "vanaf", "say": "Je `predict` met het model van de course, vanaf overal vloer, voor elk van de vier actions. Een gok zonder geldig beeld staat er als vraagteken.",
                       "none": "Je `predict` stopt met een fout of duurt te lang, en er is nog niets te tekenen."},
           "dream": {"title": "Je droom van de wandeling",
                     "game": "het spel", "dreamed": "je droom",
                     "say": "Drie stappen naar links en drie terug, vanaf de muur. Je droom (met het model en de `predict` van de course) heeft een oranje rand, onder het echte spel; een tegel met een verschil met het spel heeft een paarse rand: {m} in totaal.",
                     "none": "Je `dream` stopt met een fout, duurt te lang, of geeft iets anders dan een lijst van beelden, en er is nog niets te tekenen."},
           "mistakes": {"title": "Je telling van de fouten",
                        "frame": "beeld", "say": "Je `mistakes` op de droom van de wandeling: de tegels van elk beeld met een verschil met het echte spel, van de 9.",
                        "none": "Je `mistakes` stopt met een fout, duurt te lang, of geeft iets anders dan een lijst getallen (één per beeld), en er is nog niets te tekenen."},
           "alt": {"learn": "De beelden na overal vloer en een stap naar rechts, met de tellingen van je model.",
                   "predict": "Het beeld met overal vloer, en het beeld dat je functie gokt voor elk van de vier actions.",
                   "dream": "Zeven beelden van het echte spel op een rij, en daaronder de zeven beelden van je droom, met een paarse rand om de tegels met een verschil.",
                   "mistakes": "Staven voor de zeven beelden van de droom, elk zo hoog als het aantal tegels dat je functie voor dat beeld telde."}},
}


def _words(seen, name: str) -> tuple:
    lang = _lang(seen.lang)
    w = PICTURE_TEXT[lang]
    return lang, w[name], w["alt"][name]


def _none(w: dict, alt: str) -> str:
    return yours.figure(w["title"], _note(w["none"], _LOSS_UI), alt=alt)


def learn_picture(seen) -> str:
    lang, w, alt = _words(seen, "learn")
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(list(PLAY)))
    try:
        total = sum(c for counts in got.values() for c in counts.values()) if type(got) is dict else None
    except (AttributeError, TypeError):
        total = None
    if not isinstance(total, (int, np.integer)):
        return _none(w, alt)
    counts = got.get((EMPTY, "right"))
    if not isinstance(counts, dict) or not counts or not all(_frame_ok(f) and isinstance(n, (int, np.integer))
                                                              for f, n in counts.items()):
        return yours.figure(w["title"], _note(w["missing"].format(s=number(STEPS, lang), k=len(got)), _LOSS_UI), alt=alt)
    shown = sorted(counts.items(), key=lambda kv: -kv[1])
    say = w["say"].format(s=number(STEPS, lang), k=len(got), t=number(int(total), lang))
    return yours.figure(w["title"], counts_svg(shown, lang) + _note(say), alt=alt)


def predict_picture(seen) -> str:
    lang, w, alt = _words(seen, "predict")
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: [fn({k: dict(v) for k, v in MODEL.items()}, EMPTY, a) for a in ACTIONS])
    if not isinstance(got, list):
        return _none(w, alt)
    cell = 15
    body = [frame_svg(EMPTY, 0, 30, cell), _text(22, 18, w["from"], anchor="middle")]
    for k, (action, frame) in enumerate(zip(ACTIONS, got)):
        x = 80 + k * 64
        body.append(_text(x + 22, 18, f"{ARROWS[action]} {action}", anchor="middle"))
        body.append(frame_svg(frame, x, 30, cell, made=True) if _frame_ok(frame) else _unknown_svg(x, 30, cell))
    return yours.figure(w["title"], _svg(WIDTH, 82, alt, "".join(body)) + _note(w["say"]), alt=alt)


def strips_svg(real: list, dreamed: list, actions: list, lang: str, alt: str, w: dict) -> tuple:
    """The frames of the real game in a row, the dream under them; gives the svg and how many tiles differ."""
    cell = 10
    gap = 13
    body = [_text(0, 12, w["game"]), _text(0, 70, w["dreamed"])]
    wrong_all = 0
    for k, frame in enumerate(real):
        x = 2 + k * (3 * cell + gap)
        body.append(frame_svg(frame, x, 20, cell))
        if k < len(actions):
            body.append(_text(x + 3 * cell + gap / 2, 40, ARROWS[actions[k]], anchor="middle"))
        mine = dreamed[k] if k < len(dreamed) else None
        if mine is not None and _frame_ok(mine):
            wrong = _differ(mine, frame)
            wrong_all += len(wrong)
            body.append(frame_svg(mine, x, 78, cell, made=True, wrong=wrong))
        else:
            wrong_all += 9
            body.append(_unknown_svg(x, 78, cell))
    width = 4 + len(real) * (3 * cell + gap)
    return _svg(max(width, 120), 112, alt, "".join(body)), wrong_all


def dream_picture(seen) -> str:
    lang, w, alt = _words(seen, "dream")
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn({k: dict(v) for k, v in MODEL.items()}, START_FRAME, list(WALK)))
    if not isinstance(got, list) or not got:
        return _none(w, alt)
    svg, wrong = strips_svg(WALK_REAL, got, WALK, lang, alt, w)
    return yours.figure(w["title"], svg + _note(w["say"].format(m=wrong)), alt=alt)


def mistakes_picture(seen) -> str:
    lang, w, alt = _words(seen, "mistakes")
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: fn(list(WALK_DREAM), list(WALK_REAL)))
    if (not isinstance(got, list) or len(got) != len(WALK_REAL)
            or not all(isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, bool) for v in got)):
        return _none(w, alt)
    unit, base, left = 9, 120, 24
    body = [f'<line x1="{left - 4}" y1="{base}" x2="{left + 7 * 40}" y2="{base}" stroke="var(--ea-line)"/>']
    for k, v in enumerate(got):
        v = float(v)
        h = max(0.0, min(v, 9.0)) * unit
        x = left + k * 40
        if h > 0:
            body.append(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="24" height="{h:.1f}" fill="var(--ea-loss)"/>')
        shown = number(v, lang) if v == int(v) else number(v, lang, 1)
        body.append(_text(x + 12, base - h - 5, shown, anchor="middle", loss=True))
        body.append(_text(x + 12, base + 15, str(k), anchor="middle"))
    body.append(_text(left + 7 * 20, base + 32, w["frame"], anchor="middle"))
    return yours.figure(w["title"], _svg(WIDTH, base + 38, alt, "".join(body)) + _note(w["say"]), alt=alt)


# ======== the play block ===============================================================================================

PLAY_TEXT = {
    "en": {"title": "Playing inside the model", "room": "the room", "game": "the game", "dreamed": "the dream",
           "start": "Press a button to take a step. The game moves the player in the room; the dream gets only your actions, and makes every frame from the frame it made before.",
           "moves": "{n} moves. The dream differs from the game in {m} of the 9 tiles.",
           "same": "{n} moves. The dream and the game show the same frame.",
           "full": "That is {n} moves: press Start over to play again.",
           "yours": "With your `learn` and your `dream`.",
           "course": "With the course's `learn` and `dream`, until yours pass their checks.",
           "alt": "The room with the player where the real game has it now, the frame the game shows there, and the frame the dream shows after the same actions, with the tiles that differ edged in purple."},
    "nl": {"title": "Spelen in het model", "room": "de kamer", "game": "het spel", "dreamed": "de droom",
           "start": "Druk op een knop voor een stap. Het spel zet de speler in de kamer een plaats verder; de droom krijgt slechts je actions, en maakt elk beeld uit het vorige beeld.",
           "moves": "{n} stappen. De droom verschilt van het spel in {m} van de 9 tegels.",
           "same": "{n} stappen. De droom en het spel tonen hetzelfde beeld.",
           "full": "Dat zijn {n} stappen: druk op Opnieuw beginnen om opnieuw te spelen.",
           "yours": "Met je eigen `learn` en `dream`.",
           "course": "Met de `learn` en `dream` van de course, tot je eigen versies door de check komen.",
           "alt": "De kamer met de speler op de plaats van het echte spel, het beeld van het spel daar, en het beeld van de droom na dezelfde actions, met een paarse rand om de tegels met een verschil."},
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


def _dreamed(moves: list, learn_fn, dream_fn):
    """The frames of the dream after the moves, with the learner's functions where they work; and whether theirs did."""
    try:
        if learn_fn is None or dream_fn is None:
            raise ValueError
        frames = dream_fn(learn_fn(list(PLAY)), START_FRAME, list(moves))
        if not isinstance(frames, list) or len(frames) != len(moves) + 1 or not _frame_ok(frames[-1]):
            raise ValueError
        return frames, True
    except Exception:   # noqa: BLE001   the learner's code: the course's version takes its place
        return dream(MODEL, START_FRAME, list(moves)), False


def play_html(moves, lang: str, learn_fn=None, dream_fn=None) -> str:
    """The play block: the room with the player where the real game puts it after the moves, the frame of the game, and
    the frame of the dream after the same moves, with the tiles that differ."""
    lang = _lang(lang)
    w = PLAY_TEXT[lang]
    moves = [m for m in list(moves or []) if m in MOVES][:MAX_MOVES]
    place = places_of(START, moves)[-1]
    real = view(place)
    frames, theirs = _dreamed(moves, learn_fn, dream_fn)
    mine = frames[-1]
    wrong = _differ(mine, real)
    cell = 20
    body = [_text(0, 12, w["room"]), map_svg(0, 20, cell, player=place),
            _text(218, 12, w["game"]), frame_svg(real, 220, 20, 17),
            _text(218, 96, w["dreamed"]), frame_svg(mine, 220, 104, 17, made=True, wrong=wrong)]
    svg = _svg(WIDTH, 20 + 7 * cell + 4, w["alt"], "".join(body))
    if not moves:
        say = w["start"]
    elif wrong:
        say = w["moves"].format(n=len(moves), m=len(wrong))
    else:
        say = w["same"].format(n=len(moves))
    notes = _note(say, _LOSS_UI if wrong else _UI)
    if len(moves) >= MAX_MOVES:
        notes += _note(w["full"].format(n=MAX_MOVES))
    notes += _note((w["yours"] if theirs else w["course"]).replace("`", ""))
    return yours.figure(w["title"], svg + notes, alt=w["alt"])


# ======== the exercises ================================================================================================

REQUIRED = ["learn", "predict", "dream", "lost", "mistakes", "memory"]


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


# exercise 1: learn
def _l(body: str = "        if after not in model[key]:\n            model[key][after] = 0\n        model[key][after] += 1\n") -> str:
    """learn as the box holds it, with this body under the line that makes an empty dict for a new key."""
    return ("def learn(play):\n"
            "    model = {}\n"
            "    for frame, action, after in play:\n"
            "        key = (frame, action)\n"
            "        if key not in model:\n"
            "            model[key] = {}\n"
            f"{body}"
            "    return model\n")


_L_START = _l("        ...\n")
_L = _l()
_L_ONE = _l("        model[key][after] = 1\n")
_L_FRAME = _l("        model[key] = after\n")
_L_REPLACE = _l("        model[key] = {after: 1}\n")
_L_NO_START = _l("        model[key][after] += 1\n")


# exercise 2: predict
def _p(unseen: str = "frame", body: str = "        if counts[after] > most:\n            best = after\n            most = counts[after]\n") -> str:
    """predict as the box holds it, with this guess for a pair the play never showed, and this body of the loop."""
    return ("def predict(model, frame, action):\n"
            "    key = (frame, action)\n"
            "    if key not in model:\n"
            f"        return {unseen}\n"
            "    counts = model[key]\n"
            "    best = None\n"
            "    most = 0\n"
            "    for after in counts:\n"
            f"{body}"
            "    return best\n")


_P_START = _p("...", "        ...\n")
_P = _p()
_P_LAST = _p(body="        best = after\n")
_P_TIE = _p(body="        if counts[after] >= most:\n            best = after\n            most = counts[after]\n")
_P_COUNT = _p(body="        if counts[after] > most:\n            best = counts[after]\n            most = counts[after]\n")
_P_NONE = _p("None")


# exercise 3: dream
def _d(body: str = "        frame = predict(model, frame, action)\n        frames.append(frame)\n") -> str:
    """dream as the box holds it, with this body of the loop."""
    return ("def dream(model, frame, actions):\n"
            "    frames = [frame]\n"
            "    for action in actions:\n"
            f"{body}"
            "    return frames\n")


_D_START = _d("        ...\n")
_D = _d()
_D_FROM_START = _d("        frames.append(predict(model, frame, action))\n")
_D_APPEND_FIRST = _d("        frames.append(frame)\n        frame = predict(model, frame, action)\n")


# exercise 5: mistakes
def _m(line: str = "(np.array(dreamed[i]) != np.array(real[i])).sum()") -> str:
    """mistakes as the box holds it, with this line: how many tiles of frame i differ."""
    return ("def mistakes(dreamed, real):\n"
            "    counts = []\n"
            "    for i in range(len(real)):\n"
            f"        wrong = {line}\n"
            "        counts.append(int(wrong))\n"
            "    return counts\n")


_M_START = _m("...")
_M = _m()
_M_FRAME = _m("dreamed[i] != real[i]")
_M_SAME = _m("(np.array(dreamed[i]) == np.array(real[i])).sum()")
_M_ABS = _m("np.abs(np.array(dreamed[i]) - np.array(real[i])).sum()")
_M_MINUS = _m("(np.array(dreamed[i]) - np.array(real[i])).sum()")
_M_TUPLES = _m("(dreamed[i] - real[i]).sum()")


def _tuple_minus(e: BaseException) -> bool:
    return isinstance(e, TypeError) and "tuple" in str(e) and "-" in str(e)


EXERCISES = {
    "learn": FunctionBox(
        name="learn",
        function="learn",
        start=_L_START,
        solution=_L,
        show=show_model,
        visible=[(V_SMALL_PLAY,)],
        hidden=[(V_PLAY,), (V_BUMPS,), ([],)],
        first=[_DOTS],
        picture=learn_picture,
        mistakes=[
            Mistake("one", wrong=_L_ONE,
                    en="`{call}` gives {got}: every count is 1, however often a frame came. In `small_play` the walk goes left from the start frame twice. What should the count under that frame be then?",
                    nl="`{call}` geeft {got}: elke telling is 1, hoe vaak een beeld ook kwam. In `small_play` gaat de wandeling twee keer naar links vanaf het beginbeeld. Wat hoort de telling onder dat beeld dan te zijn?"),
            Mistake("frame", wrong=_L_FRAME,
                    en="`{call}` gives {got}: under each key your model holds the frame that came after it, not a dict of counts. With one frame per key, how can the model know which frame came most often?",
                    nl="`{call}` geeft {got}: onder elke key bewaart je model het beeld erna, geen dict met tellingen. Hoe weet het model met één beeld per key welk beeld het vaakst kwam?"),
            Mistake("replace", wrong=_L_REPLACE,
                    en="`{call}` gives {got}: each step puts a new dict under its key, so only the last frame after it is left, with the count 1. How can you add 1 to the count that is already there?",
                    nl="`{call}` geeft {got}: elke stap zet een nieuwe dict onder de key, en slechts het laatste beeld erna blijft over, met de telling 1. Hoe tel je 1 op bij de telling van het beeld in de dict?"),
            Mistake("no-start", error=lambda e: isinstance(e, KeyError),
                    en="With `{call}`, your function stops with a `KeyError`: the first time a frame comes after a key, it is not in `model[key]` yet, so it has no count to add 1 to. How did the worked example start a count at 0?",
                    nl="Met `{call}` stopt je functie met een `KeyError`: de eerste keer na een key staat een beeld nog niet in `model[key]`, en er is nog geen telling om 1 bij op te tellen. Hoe begon het uitgewerkte voorbeeld een telling bij 0?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the count: if `after` is not in `model[key]` yet, give it the count 0, and then add 1 to its count.",
                      "nl": "Vervang de `...` door de telling: staat `after` nog niet in `model[key]`, geef het beeld dan de telling 0, en tel daarna 1 op bij de telling."},
            "arguments": {"en": "The check calls `{call}`, with one value, and the `def` line of your function has a different number of names between its parentheses. Can you keep `learn(play)`?",
                          "nl": "De check roept `{call}` aan, met één waarde, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `learn(play)` houden?"},
            "slow": {"en": "Your function is still not done after 2 seconds. Does it go through the play once, one step at a time?",
                     "nl": "Je functie is na 2 seconden nog niet klaar. Gaat je functie één keer door `play`, stap voor stap?"},
            "wrong": {"en": "`{call}` gives {got}, and the course's `learn` gives {want}. Does every frame after a key get its own count, which goes up by 1 each time it comes?",
                      "nl": "`{call}` geeft {got}, en de `learn` van de course geeft {want}. Krijgt elk beeld na een key een eigen telling, met 1 erbij bij elke keer?"},
            "almost": {"en": "Right for `small_play`. But `{call}` gives {got}, and the course's `learn` gives {want}. Does your function work for every list of steps it gets?",
                       "nl": "Goed voor `small_play`. Toch geeft `{call}` {got}, en de `learn` van de course geeft {want}. Werkt je functie voor elke lijst stappen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return model`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return model`?"},
            "correct": {"en": "Right in all {n} cases: from the 3,000 steps of the play your model learned 92 keys, 92 pairs of a frame and an action. The picture shows what it counted after floor all around and a step to the right.",
                        "nl": "Goed in alle {n} gevallen: uit de 3.000 stappen van het opgenomen spel leerde je model 92 keys, 92 paren van een beeld en een action. De afbeelding laat zien wat je model telde na overal vloer en een stap naar rechts."},
        },
    ),
    "predict": FunctionBox(
        name="predict",
        function="predict",
        start=_P_START,
        solution=_P,
        show=show_frame,
        visible=[(V_MODEL, V_EMPTY, "right")],
        hidden=[(V_MODEL, V_EMPTY, "up"), (V_MODEL, V_CORNER, "up"), (V_MODEL, V_START, "right"),
                (V_MODEL, V_CRATES, "down"), (V_TIED, V_EMPTY, "left"), (V_SMALL, V_START, "left")],
        first=[_DOTS],
        picture=predict_picture,
        mistakes=[
            Mistake("last", wrong=_P_LAST,
                    en="`{call}` gives {got}: the frame that comes last in `counts`, not the one that came most often. Does a frame take the place of `best` only when its count is higher than `most`, and does `most` then become that count?",
                    nl="`{call}` geeft {got}: het laatste beeld in `counts`, niet het beeld dat het vaakst kwam. Neemt een beeld de plaats van `best` slechts in bij een hogere telling dan `most`, en wordt `most` dan gelijk aan deze telling?"),
            Mistake("count", wrong=_P_COUNT,
                    en="`{call}` gives {got}: the highest count, not the frame with that count. Which name holds the frame?",
                    nl="`{call}` geeft {got}: de hoogste telling, niet het beeld met deze telling. Welke naam bevat het beeld?"),
            Mistake("tie", wrong=_P_TIE, state="almost",
                    en="Right when one frame came most often. But `{call}` gives {got}: in `tied` two frames came 3 times each, and with `>=` the later one wins. The first one seen should stay; which comparison lets a frame win only with a higher count?",
                    nl="Goed als één beeld het vaakst kwam. Toch geeft `{call}` {got}: in `tied` kwamen twee beelden elk 3 keer, en met `>=` wint het latere beeld. Het eerst geziene beeld hoort te blijven; welke vergelijking laat een beeld slechts winnen met een hogere telling?"),
            Mistake("none", wrong=_P_NONE, state="almost",
                    en="Right for pairs the play showed. But `{call}` gives `None`: the play never showed the frame `crates`, and a dream cannot go on from `None`. The model should guess that nothing changes; which frame is that?",
                    nl="Goed voor paren uit het spel. Toch geeft `{call}` `None`: het spel liet het beeld `crates` nooit zien, en een droom kan niet verder vanaf `None`. Het model hoort te gokken dat er niets verandert; welk beeld is dat?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: the first with what the model guesses for a pair the play never showed (that nothing changes), the second with the body of the loop, which keeps the frame with the highest count so far in `best`.",
                      "nl": "Vervang de twee `...`: de eerste door wat het model gokt voor een paar dat het spel nooit liet zien (dat er niets verandert), de tweede door de body van de loop, met het beeld met de hoogste telling tot nu toe in `best`."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `predict(model, frame, action)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `predict(model, frame, action)` houden?"},
            "slow": {"en": "Your function is still not done after 2 seconds. Does it go through `counts` once?",
                     "nl": "Je functie is na 2 seconden nog niet klaar. Gaat je functie één keer door `counts`?"},
            "wrong": {"en": "`{call}` gives {got}, and the course's `predict` gives {want}: floor all around, which came 141 times of 195. Does `best` end with the frame of the highest count?",
                      "nl": "`{call}` geeft {got}, en de `predict` van de course geeft {want}: overal vloer, 141 van de 195 keer. Eindigt `best` met het beeld van de hoogste telling?"},
            "almost": {"en": "Right for floor all around and a step to the right. But `{call}` gives {got}, and the course's `predict` gives {want}. Does your function work for every model, frame and action it gets?",
                       "nl": "Goed voor overal vloer en een stap naar rechts. Toch geeft `{call}` {got}, en de `predict` van de course geeft {want}. Werkt je functie voor elk model, elk beeld en elke action?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return best`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return best`?"},
            "unreached": {"en": "With `{call}`, your function gives nothing back: the pair is in the model, so Python never gets to the `return` under `if key not in model`. Does the function still end with `return best`?",
                          "nl": "Met `{call}` geeft je functie niets terug: het paar staat in het model, en Python komt nooit bij de `return` onder `if key not in model`. Eindigt je functie nog met `return best`?"},
            "correct": {"en": "Right in all {n} cases: from floor all around, a step to the right gave floor all around again 141 times of 195, so that is the guess, whatever place the player is really at. The picture shows your guess for each action.",
                        "nl": "Goed in alle {n} gevallen: vanaf overal vloer gaf een stap naar rechts 141 van de 195 keer weer overal vloer, en dat beeld is de gok, op welke plaats de speler ook echt staat. De afbeelding laat je gok voor elke action zien."},
        },
    ),
    "dream": FunctionBox(
        name="dream",
        function="dream",
        start=_D_START,
        solution=_D,
        names={"predict": predict},
        show=show_frames,
        visible=[(V_MODEL, V_START, list(WALK))],
        hidden=[(V_MODEL, V_START, []), (V_MODEL, V_CORNER, ["right", "right", "down", "down", "left"]),
                (V_SMALL, V_START, list(WALK) + ["left"]), (V_MODEL, V_START, list(SQUARE))],
        first=[_DOTS],
        picture=dream_picture,
        mistakes=[
            Mistake("from-start", wrong=_D_FROM_START,
                    en="`{call}` gives {got}: every frame is predicted from the start frame, as if the player stood still. From which frame should each prediction start?",
                    nl="`{call}` geeft {got}: elk beeld wordt voorspeld vanaf het beginbeeld, alsof de speler stil bleef staan. Vanaf welk beeld hoort elke voorspelling te beginnen?"),
            Mistake("append-first", wrong=_D_APPEND_FIRST,
                    en="`{call}` gives {got}: the start frame is in the list twice, and the frame after the last action is missing. Which comes first in the loop: the prediction, or appending it?",
                    nl="`{call}` geeft {got}: het beginbeeld staat twee keer in de lijst, en het beeld na de laatste action ontbreekt. Wat komt eerst in de loop: de voorspelling, of het toevoegen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with two lines: predict the next frame from `frame` with `predict`, and append it to `frames`.",
                      "nl": "Vervang de `...` door twee regels: voorspel het volgende beeld vanaf `frame` met `predict`, en voeg het beeld toe aan `frames`."},
            "arguments": {"en": "The check calls `{call}`, with three values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `dream(model, frame, actions)`?",
                          "nl": "De check roept `{call}` aan, met drie waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `dream(model, frame, actions)` houden?"},
            "slow": {"en": "Your function is still not done after 2 seconds. Does it take one step for every action in `actions`?",
                     "nl": "Je functie is na 2 seconden nog niet klaar. Zet je functie één stap voor elke action in `actions`?"},
            "wrong": {"en": "`{call}` gives {got}, and the course's `dream` gives {want}. Does each new frame come from `predict`, with the frame before it?",
                      "nl": "`{call}` geeft {got}, en de `dream` van de course geeft {want}. Komt elk nieuw beeld uit `predict`, met het vorige beeld?"},
            "almost": {"en": "Right for the walk. But `{call}` gives {got}, and the course's `dream` gives {want}. Does your function use the model and the actions it gets?",
                       "nl": "Goed voor de wandeling. Toch geeft `{call}` {got}, en de `dream` van de course geeft {want}. Gebruikt je functie het model en de actions uit de aanroep?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return frames`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return frames`?"},
            "correct": {"en": "Right in all {n} cases: on the way out the dream shows the crate and then floor all around, as the game does. On the way back it stays on floor all around, and the crate and the wall never come back. The picture puts your dream under the real game.",
                        "nl": "Goed in alle {n} gevallen: op de heenweg toont de droom de krat en daarna overal vloer, net als het spel. Op de terugweg blijft de droom op overal vloer, en de krat en de muur komen nooit terug. De afbeelding zet je droom onder het echte spel."},
        },
    ),
    "mistakes": FunctionBox(
        name="mistakes",
        function="mistakes",
        start=_M_START,
        solution=_M,
        names={"np": np},
        visible=[(V_DREAMED, V_REAL)],
        hidden=[(V_DREAMED_SQUARE, V_REAL_SQUARE), (V_REAL, V_REAL), ([V_START], [V_START])],
        first=[_DOTS],
        picture=mistakes_picture,
        mistakes=[
            Mistake("frame", wrong=_M_FRAME,
                    en="`{call}` gives {got}: 1 for a frame that differs at all, however many tiles differ. The last frame lost the wall and the crate: how many of its tiles are wrong?",
                    nl="`{call}` geeft {got}: 1 voor elk beeld met een verschil, hoeveel tegels er ook verschillen. Het laatste beeld mist de muur en de krat: hoeveel tegels zijn daar fout?"),
            Mistake("same", wrong=_M_SAME,
                    en="`{call}` gives {got}: the tiles that are the same, 9 for a frame without mistakes. Which comparison gives `True` where two tiles differ?",
                    nl="`{call}` geeft {got}: de gelijke tegels, 9 voor een beeld zonder fouten. Welke vergelijking geeft `True` waar twee tegels verschillen?"),
            Mistake("abs", wrong=_M_ABS,
                    en="`{call}` gives {got}: the sizes of the differences, so floor (0) where the game has a crate (2) counts as 2 mistakes. Which comparison counts each wrong tile once?",
                    nl="`{call}` geeft {got}: de grootte van de verschillen, en vloer (0) op een plaats met een krat (2) telt als 2 fouten. Welke vergelijking telt elke foute tegel één keer?"),
            Mistake("minus", wrong=_M_MINUS,
                    en="`{call}` gives {got}: the differences added up, so floor where the game has a crate gives −2, floor where it has a wall −1, and a crate where it has floor 2. They can cancel out, and go below 0. Which comparison counts each wrong tile once?",
                    nl="`{call}` geeft {got}: de verschillen opgeteld, en vloer op een plaats met een krat geeft −2, vloer op een plaats met een muur −1, en een krat op een plaats met vloer 2. De verschillen kunnen tegen elkaar wegvallen, en onder 0 komen. Welke vergelijking telt elke foute tegel één keer?"),
            Mistake("tuples", error=_tuple_minus,
                    en="With `{call}`, your function stops with a `TypeError`: a frame is a tuple, and Python cannot subtract one tuple from another, or compare them tile by tile. Which function of NumPy makes an array of a frame?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: een beeld is een tuple, en Python kan een tuple niet van een ander aftrekken of tegel voor tegel vergelijken. Welke functie van NumPy maakt van een beeld een array?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of tiles of frame `i` that differ: make both frames arrays with `np.array`, compare them with `!=`, and count the `True`s with `.sum()`.",
                      "nl": "Vervang de `...` door het aantal tegels van beeld `i` met een verschil: maak van beide beelden een array met `np.array`, vergelijk de twee arrays met `!=`, en tel de `True`s met `.sum()`."},
            "arguments": {"en": "The check calls `{call}`, with two values, and the `def` line of your function has a different number of names between its parentheses. Can you keep `mistakes(dreamed, real)`?",
                          "nl": "De check roept `{call}` aan, met twee waarden, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `mistakes(dreamed, real)` houden?"},
            "slow": {"en": "Your function is still not done after 2 seconds. Does it go through the frames once?",
                     "nl": "Je functie is na 2 seconden nog niet klaar. Gaat je functie één keer door de beelden?"},
            "wrong": {"en": "`{call}` gives {got}, and the course's `mistakes` gives {want}. Does `wrong` count the tiles where frame `i` of the dream and of the game differ?",
                      "nl": "`{call}` geeft {got}, en de `mistakes` van de course geeft {want}. Telt `wrong` de tegels waar beeld `i` van de droom en van het spel verschillen?"},
            "almost": {"en": "Right for the walk. But `{call}` gives {got}, and the course's `mistakes` gives {want}. Does your function work for any two lists of frames of the same length?",
                       "nl": "Goed voor de wandeling. Toch geeft `{call}` {got}, en de `mistakes` van de course geeft {want}. Werkt je functie voor elke twee lijsten beelden van dezelfde lengte?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return counts`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return counts`?"},
            "correct": {"en": "Right in all {n} cases: the dream of the walk makes 0, 0, 0, 0, 1, 1 and 4 mistakes. The way out is right; on the way back the crate stays away, and in the last frame the wall too. The picture shows your counts as bars.",
                        "nl": "Goed in alle {n} gevallen: de droom van de wandeling maakt 0, 0, 0, 0, 1, 1 en 4 fouten. De heenweg klopt; op de terugweg blijft de krat weg, en in het laatste beeld ook de muur. De afbeelding laat je tellingen als staven zien."},
        },
    ),
}

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("learn", _L_START, "empty", None),
    ("learn", _L, "correct", None),
    ("learn", _l("        if after not in model[key]:\n            ...\n        model[key][after] += 1\n"), "wrong", "dots-left"),
    ("learn", _L_ONE, "wrong", "one"),
    ("learn", _L_FRAME, "wrong", "frame"),
    ("learn", _L_REPLACE, "wrong", "replace"),
    ("learn", _L_NO_START, "error", "no-start"),
    ("learn", _L.replace("    return model\n", ""), "wrong", "no-return"),
    # other right answers: with else, and the count in one line
    ("learn", _l("        if after in model[key]:\n            model[key][after] += 1\n        else:\n            model[key][after] = 1\n"), "correct", None),
    ("learn", _l("        if after not in model[key]:\n            model[key][after] = 0\n        model[key][after] = model[key][after] + 1\n"), "correct", None),
    ("predict", _P_START, "empty", None),
    ("predict", _P, "correct", None),
    ("predict", _p("frame", "        ...\n"), "wrong", "dots-left"),
    ("predict", _P_LAST, "wrong", "last"),
    ("predict", _p(body="        if counts[after] > most:\n            best = after\n"), "wrong", "last"),
    ("predict", _P_COUNT, "wrong", "count"),
    ("predict", _P_TIE, "almost", "tie"),
    ("predict", _P_NONE, "almost", "none"),
    ("predict", _P.replace("    return best\n", ""), "wrong", "unreached"),
    # another right answer: max over the counts, then the first frame with that count
    ("predict", _p(body="        if counts[after] == max(counts.values()) and best is None:\n            best = after\n"), "correct", None),
    ("dream", _D_START, "empty", None),
    ("dream", _D, "correct", None),
    ("dream", _d("        frame = predict(model, frame, ...)\n        frames.append(frame)\n"), "wrong", "dots-left"),
    ("dream", _D_FROM_START, "wrong", "from-start"),
    ("dream", _D_APPEND_FIRST, "wrong", "append-first"),
    ("dream", _D.replace("    return frames\n", ""), "wrong", "no-return"),
    # another right answer: the last frame of the list
    ("dream", _d("        frames.append(predict(model, frames[-1], action))\n"), "correct", None),
    ("mistakes", _M_START, "empty", None),
    ("mistakes", _M, "correct", None),
    ("mistakes", _m("(np.array(dreamed[i]) != ...).sum()"), "wrong", "dots-left"),
    ("mistakes", _M_FRAME, "wrong", "frame"),
    ("mistakes", _M_SAME, "wrong", "same"),
    ("mistakes", _M_ABS, "wrong", "abs"),
    ("mistakes", _M_MINUS, "wrong", "minus"),
    ("mistakes", _M_TUPLES, "error", "tuples"),
    ("mistakes", _M.replace("    return counts\n", ""), "wrong", "no-return"),
    # another right answer: np.sum, and 9 minus the tiles that are the same
    ("mistakes", _m("np.sum(np.array(dreamed[i]) != np.array(real[i]))"), "correct", None),
    ("mistakes", _m("9 - (np.array(dreamed[i]) == np.array(real[i])).sum()"), "correct", None),
]
