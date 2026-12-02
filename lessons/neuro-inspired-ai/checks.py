# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson neuro-inspired-ai: remember keeps the newest experiences in a memory with room for size of
them, and learn moves an estimate a part of the way toward each value, in order or with replay.

Sources, read for this lesson:
- D. Hassabis, D. Kumaran, C. Summerfield and M. Botvinick, "Neuroscience-Inspired Artificial Intelligence", Neuron
  95 (July 19, 2017) 245-258 (a PDF on cenl.ucsd.edu): "The benefits to developing AI of closely examining biological
  intelligence are two-fold."; "First, neuroscience provides a rich source of inspiration for new types of algorithms
  and architectures"; "Second, neuroscience can provide validation of AI techniques that already exist." On
  convolutional networks: "These operations were directly inspired by single-cell recordings from the mammalian
  visual cortex", citing Hubel and Wiesel (1959) and Fukushima (1980). On replay: "One key ingredient in DQN is
  experience replay, whereby the network stores a subset of the training data in an instance-based way"; "Critically,
  experience replay was directly inspired by theories"; "parallel or complementary learning systems in the
  hippocampus and neocortex"; "this information is gradually consolidated to the neocortex in sleep or resting
  periods"; "The replay buffer in DQN might thus be thought of as a very primitive hippocampus". On attention: "Rather
  than processing all input in parallel, visual attention shifts strategically among locations and objects";
  "attentional mechanisms have been a source of inspiration for AI architectures".
- D. Hassabis, C. Summerfield and M. Botvinick, "AI and Neuroscience: A virtuous circle", DeepMind blog, August 2,
  2017: "creating a virtuous circle whereby AI researchers use ideas from neuroscience to build new technology"; "But
  this exchange of knowledge cannot be a one-way street."; "During sleep or quiet resting, biological brains "replay"
  temporal patterns of neuronal activity".
- M. A. Wilson and B. L. McNaughton, "Reactivation of Hippocampal Ensemble Memories During Sleep", Science 265 (29
  July 1994) (a PDF on weizmann.ac.il): "Cells that fired together when the animal occupied particular locations in
  the environment" "exhibited an increased tendency to fire together during subsequent sleep."
- S. Zhang and R. S. Sutton, "A Deeper Look at Experience Replay", arXiv 1712.01275: "Experience replay was first
  introduced by Lin (1992)." (a paper in Machine Learning 8, as cited there); "We then remove the
  oldest transition in the replay buffer and add t into the buffer."; a buffer of 10^6 is the usual size.
- V. Mnih and others, "Human-level control through deep reinforcement learning", Nature 518 (26 February 2015)
  529-533 (a PDF on klab.tch.harvard.edu): "we used a biologically inspired mechanism termed experience replay";
  "Convergent evidence suggests that the hippocampus may support the physical realization of such a process in the
  mammalian brain."; 49 Atari games; "a replay memory of 1 million most recent frames"; the update "samples uniformly
  at random" from the stored experiences, and "randomizing the samples breaks these correlations".
- D. Kumaran and D. Hassabis, "From Pixels to Actions: Human-level control through Deep Reinforcement Learning",
  Google Research blog, February 25, 2015: "a neurobiologically inspired mechanism, termed 'experience replay'";
  "through the ultra-fast reactivation of recent experiences during rest periods (e.g., sleep)"; without replay,
  "a severe deterioration in performance".
- Wikipedia, "Neocognitron": "The neocognitron was inspired by the model proposed by Hubel & Wiesel in 1959."; it
  "served as the inspiration for convolutional neural networks". Fukushima's paper appeared in Biological Cybernetics
  36 (1980) 193-202.
- D. L. K. Yamins, H. Hong, C. F. Cadieu, E. A. Solomon, D. Seibert and J. J. DiCarlo, "Performance-optimized
  hierarchical models predict neural responses in higher visual cortex", PNAS (2014) 8619-8624 (the abstract on
  dicarlolab.mit.edu): a network trained to recognize objects, with no data from brains, and "its top output layer
  turns out to be highly predictive of IT spiking responses".

The agent, its two places and its visits are made up. The draws of the replay come from random.Random(9) and are
written out in REPLAYED. Learner text in the pictures goes through html.escape.
"""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "neuro-inspired-ai"
LANGS = ("en", "nl")


# ======== the course's own memory and learner ==========================================================================

def remember(memory, experience, size):
    memory = memory + [experience]
    return memory[-size:]


def learn(estimate, values, rate):
    for value in values:
        estimate = estimate + rate * (value - estimate)
    return estimate


# The picture of Exercise 1: experiences 1 to 10 go into a memory with room for 4.
STEPS = 10
SIZE = 4


def memories(fn=None) -> list:
    """The memory after each of the experiences 1 to STEPS, made with fn (the course's remember when None)."""
    fn = fn or remember
    memory, out = [], []
    for experience in range(1, STEPS + 1):
        memory = fn(memory, experience, SIZE)
        out.append(memory)
    return out


# The picture of Exercise 2, made up: an agent visits place A 40 times, which gives 10 each time, and then place B 40
# times, which gives 30. On average a visit gives 20. The agent learns from each visit in order, or with replay: after
# each visit, it learns from one visit drawn at random from all visits so far. The draws below came from
# random.Random(9), with random.choice(DAY[:t + 1]) at visit t, and are written out so that they never change.
DAY = [10] * 40 + [30] * 40
REPLAYED = [10] * 45 + [30] + [10] * 9 + [30, 30, 10, 10, 10, 10, 30, 10, 10, 10, 30, 10, 10, 10, 30, 10, 30, 10,
                                          30, 30, 30, 10, 30, 10, 30]
RATE = 0.1
START = 0


def courses(values, fn=None) -> list:
    """The estimate after each of the visits 0 to 80, learned with fn (the course's learn when None)."""
    fn = fn or learn
    return [fn(START, values[:k], RATE) for k in range(len(values) + 1)]


def numbers() -> dict:
    """The numbers the text uses."""
    return {
        "example": remember([1, 2, 3, 4], 5, 4),
        "fill": [remember([], 1, 3), remember([1], 2, 3), remember([1, 2], 3, 3), remember([1, 2, 3], 4, 3)],
        "in_order": round(learn(START, DAY, RATE), 1),
        "replayed": round(learn(START, REPLAYED, RATE), 1),
        "b_replayed": REPLAYED.count(30),
        "average": sum(DAY) / len(DAY),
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
        "brain": ["neuron", "simple cell", "sleep replay", "attention"],
        "ai": ["unit", "filter", "replay buffer", "attention"],
        "alt": "Four small figures, each with an idea from the brain above and what AI made of it below, joined by an "
               "arrow down. Neuron to unit: a cell body with dendrites and an axon above, a circle with three inputs "
               "and an output below. Simple cell to filter: a small patch with an upright bar of light above, a grid "
               "of three by three numbers below, -1, 0 and 1 in each row. Sleep replay to replay buffer: four places "
               "joined by a path, with an arc that runs back over them, above; four boxes numbered 1 to 4, with one "
               "of them picked, below. Attention to attention: five dots, one of them inside a circle, above; five "
               "bars, one of them tall, below.",
    },
    "nl": {
        "brain": ["neuron", "eenvoudige cel", "replay in de slaap", "aandacht"],
        "ai": ["eenheid", "filter", "replay buffer", "attention"],
        "alt": "Vier kleine figuren, elk met een idee uit het brein bovenaan en wat AI ervan maakte onderaan, "
               "verbonden door een pijl omlaag. Neuron naar eenheid: een cellichaam met dendrieten en een axon "
               "bovenaan, een cirkel met drie inputs en een output onderaan. Eenvoudige cel naar filter: een klein "
               "vlak met een rechtopstaande streep licht bovenaan, een rooster van drie bij drie getallen onderaan, "
               "-1, 0 en 1 in elke rij. Replay in de slaap naar replay buffer: vier plekken verbonden door een pad, "
               "met een boog die er terug overheen loopt, bovenaan; vier vakjes met de nummers 1 tot en met 4, "
               "waarvan er één gekozen is, onderaan. Aandacht naar attention: vijf stippen, waarvan één in een "
               "cirkel, bovenaan; vijf staafjes, waarvan één hoog, onderaan.",
    },
}

_PANEL_X = [4.0, 85.0, 166.0, 247.0]    # the left edge of each panel of the idea picture
_HEIGHTS = [5, 8, 26, 6, 4]             # the bars of the fourth panel


def _arrow_down(x: float, y1: float, y2: float) -> str:
    head = f"{x - 3:.1f},{y2 - 4:.1f} {x + 3:.1f},{y2 - 4:.1f} {x:.1f},{y2:.1f}"
    return _line(x, y1, x, y2 - 4, "var(--ea-ink-2)", 1.1) + f'<polygon points="{head}" style="fill:var(--ea-ink-2)"/>'


def idea_picture(lang: str) -> str:
    """Four panels in ink: an idea from the brain above, what AI made of it below."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, page = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-page)"
    parts = []
    for i, x0 in enumerate(_PANEL_X):
        parts.append(_rect(x0, 2, 78, 114, "none", "var(--ea-line)", rx=4))
        parts.append(_t(x0 + 39, 13, w["brain"][i], 7, 600, ink2, "middle"))
        parts.append(_t(x0 + 39, 110, w["ai"][i], 7, 600, ink2, "middle"))
        parts.append(_arrow_down(x0 + 39, 50, 62))
    # neuron to unit
    x0 = _PANEL_X[0]
    cx = x0 + 34
    for dy in (-9, 0, 9):
        parts.append(_line(x0 + 12, 33 + dy, cx - 5, 33 + dy / 3, ink2, 0.9))
    parts.append(_line(cx + 5, 33, x0 + 62, 33, ink2, 1.1))
    for dy in (-5, 0, 5):
        parts.append(_line(x0 + 62, 33, x0 + 68, 33 + dy, ink2, 0.9))
    parts.append(f'<circle cx="{cx:.1f}" cy="33" r="5.5" style="fill:{page};stroke:{ink};stroke-width:1.2"/>')
    for dy in (-9, 0, 9):
        parts.append(_line(x0 + 14, 80 + dy, cx - 6, 80 + dy / 3, ink2, 1.1))
    parts.append(_line(cx + 7, 80, x0 + 64, 80, ink2, 1.1))
    parts.append(f'<circle cx="{cx:.1f}" cy="80" r="7" style="fill:{page};stroke:{ink};stroke-width:1.2"/>')
    # simple cell to filter
    x0 = _PANEL_X[1]
    parts.append(_rect(x0 + 26, 20, 26, 26, "none", ink2, rx=2))
    parts.append(_line(x0 + 39, 24, x0 + 39, 42, ink, 3.0))
    for r in range(3):
        for c, value in enumerate(("-1", "0", "1")):
            parts.append(_t(x0 + 22 + c * 17, 75 + r * 10, value, 7, 400, ink, "middle", _MONO))
    parts.append(_rect(x0 + 13, 67, 52, 31, "none", ink2, rx=2))
    # sleep replay to replay buffer
    x0 = _PANEL_X[2]
    xs = [x0 + 14 + k * 16 for k in range(4)]
    parts.append(_line(xs[0], 40, xs[-1], 40, ink2, 1.0))
    for x in xs:
        parts.append(f'<circle cx="{x:.1f}" cy="40" r="2.6" style="fill:{ink};stroke:none"/>')
    parts.append(f'<path d="M {xs[-1]:.1f} 35 Q {(xs[0] + xs[-1]) / 2:.1f} 14 {xs[0]:.1f} 35" '
                 f'style="fill:none;stroke:{ink2};stroke-width:1.0"/>')
    for k, x in enumerate(xs):
        picked = k == 2
        parts.append(_rect(x - 6.5, 70, 13, 12, "none", ink if picked else ink2, rx=2))
        parts.append(_t(x, 79, str(k + 1), 7, 600 if picked else 400, ink, "middle", _MONO))
    parts.append(_line(xs[2], 82, xs[2], 92, ink, 1.2))
    parts.append(f'<circle cx="{xs[2]:.1f}" cy="94" r="2" style="fill:{ink};stroke:none"/>')
    # attention to attention
    x0 = _PANEL_X[3]
    for k in range(5):
        parts.append(f'<circle cx="{x0 + 15 + k * 12:.1f}" cy="34" r="2.2" style="fill:{ink};stroke:none"/>')
    parts.append(f'<circle cx="{x0 + 39:.1f}" cy="34" r="7" style="fill:none;stroke:{ink};stroke-width:1.1"/>')
    for k, h in enumerate(_HEIGHTS):
        parts.append(_rect(x0 + 12 + k * 12, 96 - h, 6, h, ink2, rx=1))
    parts.append(_line(x0 + 9, 96, x0 + 69, 96, ink2, 0.8))
    return _svg(118, w["alt"], parts)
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
        "remember": {
            "title": "Your remember() over ten experiences",
            "intro": "The experiences 1 to 10 go one by one into a memory that starts empty, with a `size` of 4. Each row "
                     "is the memory your `remember` gives after that experience. Where a row differs, the course's row "
                     "stands beside it, dashed.",
            "none": "Once your `remember` gives back a list of experiences every time, the memory appears here.",
            "right": "Right: the memory fills up to 4, and from then on each new experience pushes out the oldest. "
                     "Which experiences are gone for good after the tenth?",
            "off": "Some rows differ from the course's, which stand beside them, dashed. Does your memory keep the "
                   "newest experiences, at most `size` of them?",
        },
        "learn": {
            "title": "Your learn() with and without replay",
            "intro": "A made-up agent visits place A 40 times, which gives 10 each time, and then place B 40 times, "
                     "which gives 30; on average a visit gives 20. The lines are the estimates your `learn` gives, with "
                     "a `rate` of 0.1: in order, from each visit as it comes, and with replay, from one visit drawn at "
                     "random from all visits so far.",
            "none": "Once your `learn` gives back a number every time, the estimates appear here.",
            "right": "Right: in order, the estimate ends at 29.7, almost the value of place B, and place A is "
                     "forgotten; with replay it ends at 19.9, close to the average of 20. Why does the replay line "
                     "still wobble?",
            "off": "Your estimates, the solid lines, differ from the course's, the dashed lines. Does your line move "
                   "the estimate a part `rate` of the way toward each value?",
        },
        "after": "after",
        "yours": "yours",
        "course": "course",
        "visit": "visit",
        "estimate": "estimate",
        "places": ["place A", "place B"],
        "lines": ["in order", "with replay"],
        "average": "average 20",
        "alt_remember": "the memory your remember gives after each of the experiences 1 to 10: {values}",
        "alt_learn": "the estimates your learn gives after every tenth visit, in order and with replay: {values}",
    },
    "nl": {
        "remember": {
            "title": "Je remember() over tien ervaringen",
            "intro": "De ervaringen 1 tot en met 10 gaan een voor een in een geheugen dat leeg begint, met een `size` "
                     "van 4. Elke rij is het geheugen dat je `remember` geeft na deze ervaring. De rij van de course "
                     "staat er gestippeld naast, overal waar een rij afwijkt.",
            "none": "Zodra je `remember` elke keer een lijst ervaringen teruggeeft, verschijnt hier het geheugen.",
            "right": "Goed: het geheugen loopt vol tot 4, en vanaf dan duwt elke nieuwe ervaring de oudste eruit. "
                     "Welke ervaringen zijn na de tiende voorgoed weg?",
            "off": "Sommige rijen wijken af van de course; de rijen van de course staan er gestippeld naast. Houdt je "
                   "geheugen de nieuwste ervaringen, hoogstens `size` stuks?",
        },
        "learn": {
            "title": "Je learn() met en zonder replay",
            "intro": "Een verzonnen agent bezoekt 40 keer plek A, met elke keer 10, en daarna 40 keer plek B, met "
                     "elke keer 30; gemiddeld levert een bezoek 20 op. De lijnen zijn de schattingen van je `learn`, "
                     "met een `rate` van 0,1: op volgorde, van elk bezoek zodra het komt, en met replay, van één "
                     "bezoek dat willekeurig gekozen is uit alle bezoeken tot dan toe.",
            "none": "Zodra je `learn` elke keer een getal teruggeeft, verschijnen hier de schattingen.",
            "right": "Goed: op volgorde eindigt de schatting op 29,7, bijna de waarde van plek B, en is plek A "
                     "vergeten; met replay eindigt de schatting op 19,9, dicht bij het gemiddelde van 20. Waarom "
                     "wiebelt de lijn met replay nog?",
            "off": "Je schattingen, de doorgetrokken lijnen, wijken af van de course, de gestippelde lijnen. Schuift "
                   "je regel de schatting bij elke waarde een deel `rate` van de weg op, richting de waarde?",
        },
        "after": "na",
        "yours": "jij",
        "course": "course",
        "visit": "bezoek",
        "estimate": "schatting",
        "places": ["plek A", "plek B"],
        "lines": ["op volgorde", "met replay"],
        "average": "gemiddeld 20",
        "alt_remember": "het geheugen dat je remember geeft na elk van de ervaringen 1 tot en met 10: {values}",
        "alt_learn": "de schattingen van je learn na elk tiende bezoek, op volgorde en met replay: {values}",
    },
}


def _number_ok(value) -> bool:
    return type(value) in (int, float) and math.isfinite(value)


def _close(a: float, b: float) -> bool:
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


_BOX, _GAP = 15.0, 2.0          # the boxes of one memory in the picture of Exercise 1
_MINE_X, _COURSE_X = 46.0, 252.0
_MAX_BOXES = 11                 # more experiences than this end in a "…"


def _boxes(x0: float, y: float, memory: list, fill_text: str, stroke: str, dash: str = "") -> list:
    parts = []
    for k, item in enumerate(memory[:_MAX_BOXES]):
        x = x0 + k * (_BOX + _GAP)
        parts.append(_rect(x, y, _BOX, _BOX - 3, "none", stroke, dash, 2))
        parts.append(_t(x + _BOX / 2, y + 9, str(item), 7, 600, fill_text, "middle", _MONO))
    if len(memory) > _MAX_BOXES:
        parts.append(_t(x0 + _MAX_BOXES * (_BOX + _GAP), y + 9, "…", 7, 600, fill_text))
    return parts


def remember_svg(got: list, lang: str) -> tuple:
    """A row per experience with the learner's memory, and the course's memory dashed beside it where it differs;
    True when a row differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink2 = "var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink-2)"
    course = memories()
    parts = [_t(_MINE_X, 10, words_["yours"], 6.5, 600, ink2)]
    off = any(mine != want for mine, want in zip(got, course))
    if off:
        parts.append(_t(_COURSE_X, 10, words_["course"], 6.5, 600, ink2))
    for k, (mine, want) in enumerate(zip(got, course)):
        y = 16 + k * 15
        parts.append(_t(_MINE_X - 6, y + 9, f"{words_['after']} {k + 1}", 6.5, 400, ink2, "end"))
        wrong = mine != want
        color = loss if wrong else pred
        parts += _boxes(_MINE_X, y, mine, color, color)
        if wrong:
            parts += _boxes(_COURSE_X, y, want, ink2, "var(--ea-ink-3)", "2 1.5")
    values = "; ".join(f"{k + 1}: [{', '.join(str(v) for v in mine)}]" for k, mine in enumerate(got))
    return _svg(16 + len(course) * 15 + 2, words_["alt_remember"].format(values=values), parts), off


_VX0, _VX1 = 34.0, 286.0      # the axis of the visits in the picture of Exercise 2
_STEPS = [10 * b * m for b in (1, 10, 100, 1000, 10 ** 4, 10 ** 5) for m in (1, 2, 5)]   # gridline steps


def _vx(visit: float) -> float:
    return _VX0 + visit / len(DAY) * (_VX1 - _VX0)


def learn_svg(got: list, lang: str) -> tuple:
    """The places along the visits, and the learner's estimates in order and with replay, the course's dashed where
    they differ; True when an estimate differs."""
    words_ = YOURS_TEXT[lang]
    pred, loss, ink, ink2, ink3, line = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)",
                                         "var(--ea-ink-3)", "var(--ea-line)")
    course = [courses(DAY), courses(REPLAYED)]
    off = any(not _close(a, b) for mine, want in zip(got, course) for a, b in zip(mine, want))
    parts = []
    # the places: A for the first 40 visits, B for the last 40
    for k, label in enumerate(words_["places"]):
        x0, x1 = _vx(40 * k), _vx(40 * (k + 1))
        parts.append(_line(x0 + 1, 10, x1 - 1, 10, ink3, 2.2))
        parts.append(_t((x0 + x1) / 2, 7, label, 6.5, 600, ink2, "middle"))
    top_v = max(32.0, max(max(v) for v in got + course))
    low_v = min(0.0, min(min(v) for v in got + course))
    top, height = 30.0, 88.0
    base = top + height

    def vy(value: float) -> float:
        return top + (top_v - value) / (top_v - low_v) * height

    parts.append(_t(4, top - 9, words_["estimate"], 6.5, 600, ink2))
    step = next(s_ for s_ in _STEPS if (top_v - low_v) / s_ <= 6)
    for value in range(math.ceil(low_v / step) * step, math.floor(top_v) + 1, step):
        parts.append(_line(_VX0, vy(value), _VX1, vy(value), line, 0.8))
        parts.append(_t(_VX0 - 4, vy(value) + 2.5, f"{value:g}", 6.5, 400, ink2, "end"))
    parts.append(_line(_VX0, vy(20), _VX1, vy(20), ink, 0.9))
    parts.append(_t(_VX0 + 3, vy(20) - 3, words_["average"], 6.5, 400, ink))
    for m in range(0, len(DAY) + 1, 20):
        parts.append(_t(_vx(m), base + 10, str(m), 6.5, 400, ink2, "middle"))
    parts.append(_t((_VX0 + _VX1) / 2, base + 20, words_["visit"], 6.5, 400, ink2, "middle"))
    stroke = loss if off else pred
    ends = []
    for k, (mine, want) in enumerate(zip(got, course)):
        if off:
            coords = " ".join(f"{_vx(m):.1f},{vy(v):.1f}" for m, v in enumerate(want))
            parts.append(f'<polyline points="{coords}" style="fill:none;stroke:{ink2};stroke-width:1.1;'
                         f'stroke-dasharray:3 2"/>')
        coords = " ".join(f"{_vx(m):.1f},{vy(v):.1f}" for m, v in enumerate(mine))
        parts.append(f'<polyline points="{coords}" style="fill:none;stroke:{stroke};stroke-width:1.5"/>')
        ends.append(vy(mine[-1]))
    # the two labels at the line ends, inside the chart and kept apart
    ends = [min(max(y, top + 4), base - 4) for y in ends]
    if abs(ends[0] - ends[1]) < 8:
        mid = (ends[0] + ends[1]) / 2
        ends = [mid - 4, mid + 4] if ends[0] <= ends[1] else [mid + 4, mid - 4]
    for k, y in enumerate(ends):
        parts.append(_t(_VX1 + 3, y + 2.5, words_["lines"][k], 6.5, 600, stroke))
    values = "; ".join(f"{name}: {', '.join(f'{v:.1f}' for v in mine[::10])}" for name, mine in zip(words_["lines"], got))
    return _svg(base + 25, words_["alt_learn"].format(values=values), parts), off


def _memory_ok(value) -> bool:
    return type(value) is list and len(value) <= 1000 and all(type(v) is int for v in value)


def remember_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["remember"]
    fn = _fn(seen)

    def checked(memory, experience, size):
        value = fn(list(memory), experience, size)
        if not _memory_ok(value):
            raise ValueError("not a list of experiences")
        return value

    def run_():
        return memories(checked)

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = remember_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def learn_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["learn"]
    fn = _fn(seen)

    def checked(estimate, values, rate):
        value = fn(estimate, list(values), rate)
        if not _number_ok(value) or abs(value) > 1e6:
            raise ValueError("not a number")
        return value

    def run_():
        return [courses(DAY, checked), courses(REPLAYED, checked)]

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = learn_svg(got, lang)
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

# exercise 1: remember
_R_HEAD = ("def remember(memory, experience, size):\n"
           "    memory = memory + [experience]\n")


def _rg(fill: str) -> str:
    return _R_HEAD + f"    return {fill}\n"


_R_START = _rg("...")
_R = _rg("memory[-size:]")
_R_OLDEST = _rg("memory[:size]")
_R_ONE = _rg("memory[-size]")
_R_AFTER = _rg("memory[size:]")
_R_DROP = _rg("memory[1:]")

# exercise 2: learn
_L_HEAD = ("def learn(estimate, values, rate):\n"
           "    for value in values:\n")
_L_END = "    return estimate\n"


def _lg(fill: str) -> str:
    return _L_HEAD + f"        estimate = estimate + {fill}\n" + _L_END


_L_START = _lg("...")
_L = _lg("rate * (value - estimate)")
_L_WHOLE = _lg("rate * value")
_L_JUMP = _lg("value - estimate")
_L_AWAY = _lg("rate * (estimate - value)")
_L_ABS = _lg("rate * abs(value - estimate)")

EXERCISES = {
    "remember": FunctionBox(
        name="remember",
        function="remember",
        start=_R_START,
        solution=_R,
        visible=[([1, 2, 3], 4, 3), ([5, 6], 7, 2), ([8], 9, 1)],
        hidden=[([], 1, 3), ([1], 2, 3), ([1, 2], 3, 3), ([1, 2, 3, 4], 5, 4), ([], 7, 1), ([0, 0, 0], 1, 5),
                ([3, 1, 2], 2, 3), ([4, 5, 6, 7, 8], 9, 5), ([2], 2, 2), ([10, 20], 30, 4)],
        python_values=True,
        first=[_DOTS],
        picture=remember_picture,
        mistakes=[
            Mistake("oldest", wrong=_R_OLDEST,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `memory[:size]` keeps the first experiences of the list, the oldest, so the new one falls off at once. Which end of the list holds the newest experiences?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `memory[:size]` houdt de eerste ervaringen van de lijst, de oudste, zodat de nieuwe er meteen weer af valt. Aan welke kant van de lijst staan de nieuwste ervaringen?"),
            Mistake("one", wrong=_R_ONE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `memory[-size]` is one experience, not a list of them. Which sign between the brackets makes a slice?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `memory[-size]` is één ervaring, geen lijst. Welk teken tussen de haken maakt er een slice van?"),
            Mistake("after", wrong=_R_AFTER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `memory[size:]` skips the first `size` experiences and keeps what comes after them. How do you count `size` places from the end of a list?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `memory[size:]` slaat de eerste `size` ervaringen over en houdt wat erna komt. Hoe tel je `size` plaatsen vanaf het eind van een lijst?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the part of `memory` to keep: the newest experiences, at most `size` of them.",
                      "nl": "Vervang de `...` door het stuk van `memory` om te houden: de nieuwste ervaringen, hoogstens `size` stuks."},
            "arguments": {"en": "The check calls `{call}`, with a memory, an experience and a size, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(memory, experience, size)`?",
                          "nl": "De check roept `{call}` aan, met een geheugen, een ervaring en een grootte, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(memory, experience, size)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your function give back a list with the newest experiences, at most `size` of them?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie een lijst terug met de nieuwste ervaringen, hoogstens `size` stuks?"},
            "almost": {"en": "Right for the cases the check shows first, where the memory was full. But `{call}` gives `{got}`, and it should give `{want}`: here, the memory still has room. Should an experience go when there is room for it?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar het geheugen vol was. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier heeft het geheugen nog plek. Hoort er een ervaring weg te gaan als er plek voor is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does its last line still start with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which experiences does the memory hold after the tenth?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke ervaringen zitten er na de tiende in het geheugen?"},
        },
    ),
    "learn": FunctionBox(
        name="learn",
        function="learn",
        start=_L_START,
        solution=_L,
        visible=[(0, [10, 10], 0.5), (10, [30], 0.25), (0, [10, 30], 0.5)],
        hidden=[(5, [], 0.5), (20, [10], 0.5), (0, [10, 10, 10, 10], 0.5), (30, [10, 30], 0.5), (0, [10], 1),
                (0, [10], 0), (8, [4, 4, 4], 0.25), (-10, [10], 0.5), (0, [10, 30, 10, 30], 0.1), (2.5, [0.5], 0.5)],
        python_values=True,
        first=[_DOTS],
        picture=learn_picture,
        mistakes=[
            Mistake("whole", wrong=_L_WHOLE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: with `rate * value`, the estimate grows at every value, even when it is already right. How far is the estimate from the value?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: met `rate * value` groeit de schatting bij elke waarde, ook als de schatting al klopt. Hoe ver ligt de schatting van de waarde af?"),
            Mistake("jump", wrong=_L_JUMP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: without `rate`, the estimate jumps all the way to each new value and keeps nothing of the earlier ones. Which part of the way should it move?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: zonder `rate` springt de schatting helemaal naar elke nieuwe waarde en houdt de schatting niets van de eerdere over. Welk deel van de weg hoort de schatting af te leggen?"),
            Mistake("away", wrong=_L_AWAY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `estimate - value` points from the value to the estimate, so the estimate moves away from the value. Which way round should the difference be?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `estimate - value` wijst van de waarde naar de schatting, zodat de schatting van de waarde af beweegt. Hoe hoort het verschil om te staan?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with how far the estimate moves for one value: a part `rate` of the way from `estimate` to `value`.",
                      "nl": "Vervang de `...` door hoe ver de schatting opschuift bij één waarde: een deel `rate` van de weg van `estimate` naar `value`."},
            "arguments": {"en": "The check calls `{call}`, with an estimate, a list of values and a rate, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(estimate, values, rate)`?",
                          "nl": "De check roept `{call}` aan, met een schatting, een lijst waarden en een rate, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(estimate, values, rate)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your line move the estimate a part `rate` of the way toward each value?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Schuift je regel de schatting bij elke waarde een deel `rate` van de weg op, richting de waarde?"},
            "almost": {"en": "Right for the cases the check shows first, where every value lies above the estimate. But `{call}` gives `{got}`, and it should give `{want}`: here, a value lies below it. Does your estimate go down when a value is lower?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar elke waarde boven de schatting ligt. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier ligt een waarde eronder. Gaat je schatting omlaag bij een lagere waarde?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return estimate`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return estimate`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where does each line end, and which one remembers place A?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar eindigt elke lijn, en welke lijn onthoudt plek A?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["remember", "learn", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("remember", _R_START, "empty", None),
    ("remember", "", "empty", None),
    ("remember", _R, "correct", None),
    ("remember", _rg("memory[max(0, len(memory) - size):]"), "correct", None),
    ("remember", _rg("memory[len(memory) - size:] if len(memory) > size else memory"), "correct", None),
    ("remember", _R_OLDEST, "wrong", "oldest"),
    ("remember", _R_ONE, "wrong", "one"),
    ("remember", _R_AFTER, "wrong", "after"),
    ("remember", _R_DROP, "almost", None),
    ("remember", _rg("memory[len(memory) - size:]"), "almost", None),
    ("remember", _rg("memory"), "wrong", None),
    ("remember", _rg("memory[-siz:]"), "error", None),
    ("remember", _R.replace("def remember(memory, experience, size):", "def remember(memory, experience):"), "error", "arguments"),
    ("remember", _R.replace("    return memory[-size:]\n", "    if size > 50:\n        return memory[-size:]\n"), "wrong", "unreached"),
    ("remember", _R.replace("    return memory[-size:]\n", "    answer = memory[-size:]\n"), "wrong", "no-return"),
    ("remember", _R.replace("    return memory[-size:]\n", "    print(memory[-size:])\n"), "wrong", "prints"),
    ("remember", _R.replace(_R_HEAD, _R_HEAD + "    extra = ...\n"), "wrong", "dots-left"),
    ("remember", "x = 1\n", "wrong", "no-function"),
    ("learn", _L_START, "empty", None),
    ("learn", "", "empty", None),
    ("learn", _L, "correct", None),
    ("learn", _lg("(value - estimate) * rate"), "correct", None),
    ("learn", _lg("rate * value - rate * estimate"), "correct", None),
    ("learn", _L_WHOLE, "wrong", "whole"),
    ("learn", _L_JUMP, "wrong", "jump"),
    ("learn", _L_AWAY, "wrong", "away"),
    ("learn", _L_ABS, "almost", None),
    ("learn", _lg("rate * max(value - estimate, 0)"), "almost", None),
    ("learn", _lg("rate * (value + estimate)"), "wrong", None),
    ("learn", _lg("rate * (valu - estimate)"), "error", None),
    ("learn", _L.replace("def learn(estimate, values, rate):", "def learn(estimate, values):"), "error", "arguments"),
    ("learn", _L.replace("    return estimate\n", "    if rate > 50:\n        return estimate\n"), "wrong", "unreached"),
    ("learn", _L.replace("    return estimate\n", "    answer = estimate\n"), "wrong", "no-return"),
    ("learn", _L.replace("    return estimate\n", "    print(estimate)\n"), "wrong", "prints"),
    ("learn", _L.replace(_L_HEAD, _L_HEAD + "        extra = ...\n"), "wrong", "dots-left"),
    ("learn", "x = 1\n", "wrong", "no-function"),
]
