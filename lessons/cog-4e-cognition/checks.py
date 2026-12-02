# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-4e-cognition: recall answers a question from what a person knows by heart and, failing
that, from a notebook, as in the thought experiment of Inga and Otto, and cost gives the cost of transport of a
walker, the energy for each unit of weight and each unit of distance.

Sources, read for this lesson:
- MIT Open Encyclopedia of Cognitive Science, "4E Cognition" (oecs.mit.edu): "4E cognition refers to the idea that
  cognition is embodied, embedded, enacted, and extended."; "The core idea of embodied cognition is that to understand
  the mind, it is important to look beyond neural processes"; a cognitive phenomenon is embedded if it is "(partially)
  causally dependent upon environmental" …, and extended if it is "(partially) constituted by environmental" …; the
  label goes back to academic meetings held in 2006 to 2007; "the idea of the extended mind is usually
  attributed to Clark and Chalmers' (1998) essay".
- English Wikipedia, "4E cognition": the four views "challenge traditional views of the mind as something that happens
  only inside the brain"; embodied, the mind "vitally interconnected with a larger physical/biological body";
  embedded, "which refers to the limitations placed on the body by the external environment and laws of nature";
  extended, "which argues that the mind is supplemented and even enhanced by the exterior world"; enactive, "which is
  the argument that without dynamic processes, actions that require reactions, the mind would be ineffectual".
- Andy Clark and David J. Chalmers, "The Extended Mind", Analysis 58 (1998), 10-23: "Where does the mind stop and the
  rest of the world begin?"; "an active externalism, based on the active role of the environment in driving
  cognitive processes"; "the notebook plays for Otto the same role that memory plays for Inga"; "The information in
  the notebook functions just like the information constituting an ordinary non-occurrent belief"; a part of the
  world that does a job which, "were it done in the head, we would have no hesitation in recognizing as part of the
  cognitive process"; and "Cognitive processes ain't (all) in the head!"
- English Wikipedia, "Passive dynamics": "The term and its principles were developed by Tad McGeer in the late
  1980s."; "McGeer showed that a human-like frame can walk itself down a slope without requiring muscles or motors.";
  such walkers "relied only on gravity and the natural swinging of their limbs to move forward down a slope"; "Unlike
  traditional robots, which expend energy by using motors to control every motion"; "Morphological computation is
  the ability of the mechanical system to accomplish control functions."; the specific cost of transport is "the
  amount of energy required to carry a unit weight a unit distance" (Tucker, 1975); "Passive dynamic walkers such as
  the Cornell Efficient Biped have the same specific cost of transport as humans, 0.20." (Collins, Wisse and Ruina,
  2001); "By comparison, Honda's biped ASIMO, which does not utilize the passive dynamics of its own limbs, has a
  specific cost of transport of 3.23." (Collins, Wisse, Ruina and Tedrake, Science, 2005).
- Matej Hoffmann and Rolf Pfeifer, "The Implications of Embodiment for Behavior and Cognition: Animal and Robotic
  Case Studies" (arXiv:1202.0440): "'morphological computation' when morphology and materials take over some of the
  functions normally attributed to the brain"; a passive dynamic walker "is capable of walking down an incline without
  any actuation and without control"; "there are no motors, no sensors, and there is no microprocessor on the
  robot"; such properties "can be exploited to achieve stability and energy efficiency".

recall is a model of the lookup in the thought experiment only: the head first, then the notebook from top to bottom.
The topics, the times, what Inga and Otto know and the notebook are made up for this lesson, as are the walkers in
the picture of cost: their energies are chosen so that the right cost gives the published values. Every value a
learner's code gives back is shown through html.escape."""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-4e-cognition"
LANGS = ("en", "nl")
# ======== the course's numbers ============================================================================================

# a made-up day: five topics, what Inga knows by heart, what Otto knows by heart, and the lines of Otto's notebook,
# each a topic and a fact; no one knows the time of the cinema
TOPICS = ["train", "dentist", "bakery", "library", "cinema"]
INGA_HEAD = {"train": "8:15", "dentist": "9:30", "bakery": "7:00", "library": "10:00"}
OTTO_HEAD = {"train": "8:15"}
OTTO_NOTEBOOK = [["dentist", "9:30"], ["bakery", "7:00"], ["library", "10:00"]]
# made-up walkers for the picture of cost: name, energy in joules, mass in kilograms, distance in meters; the energies
# are chosen so that the right cost gives the published values (English Wikipedia, "Passive dynamics")
WALKERS = [("passive", 1962, 10, 100), ("motors", 31689, 10, 100), ("person", 137340, 70, 1000)]
# the published costs of transport: people and the Cornell Efficient Biped, and Honda's ASIMO
PUBLISHED = {"people": 0.20, "Cornell Efficient Biped": 0.20, "ASIMO": 3.23}
GRAVITY = 9.81   # newtons for each kilogram


def recall(topic, head, notebook):
    """What a person answers about topic: what the head holds; failing that, the fact on the first line of the
    notebook about topic; "?" when neither has it."""
    if topic in head:
        return head[topic]
    for line in notebook:
        if line[0] == topic:
            return line[1]
    return "?"


def where(topic, head, notebook) -> str:
    """Where the answer comes from: "head", "notebook" or "-"."""
    if topic in head:
        return "head"
    if any(line[0] == topic for line in notebook):
        return "notebook"
    return "-"


def cost(energy, mass, distance):
    """The cost of transport: the energy for each newton of weight and each meter, rounded to two decimals."""
    weight = mass * GRAVITY
    return round(energy / (weight * distance), 2)


def numbers() -> dict:
    """The numbers the text and the tests use."""
    inga = [recall(t, INGA_HEAD, []) for t in TOPICS]
    otto = [recall(t, OTTO_HEAD, OTTO_NOTEBOOK) for t in TOPICS]
    return {
        "inga": inga,
        "otto": otto,
        "same": sum(1 for a, b in zip(inga, otto) if a == b),
        "where": [where(t, OTTO_HEAD, OTTO_NOTEBOOK) for t in TOPICS],
        "costs": [cost(e, m, d) for _, e, m, d in WALKERS],
        "times": round(PUBLISHED["ASIMO"] / PUBLISHED["Cornell Efficient Biped"]),
        "example": [(line[0], line[1], line[0] == "bakery") for line in OTTO_NOTEBOOK[:2]],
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
        "panels": ["extended mind", "a walker without a motor", "cost of transport"],
        "memory": "memory",
        "notebook": "notebook",
        "bars": ["people", "Cornell", "ASIMO"],
        "alt": "Three small figures. Extended mind: Inga's memory and Otto's notebook, each with an arrow to the "
               "same answer, 8:15. A walker without a motor: two legs on a slope, one swinging forward. Cost of "
               "transport: three bars, 0.20 for people, 0.20 for the Cornell Efficient Biped and 3.23 for ASIMO.",
    },
    "nl": {
        "panels": ["extended mind", "loopmachine zonder motor", "cost of transport"],
        "memory": "geheugen",
        "notebook": "notitieboekje",
        "bars": ["mensen", "Cornell", "ASIMO"],
        "alt": "Drie kleine figuren. Extended mind: het geheugen van Inga en het notitieboekje van Otto, elk met een "
               "pijl naar hetzelfde antwoord, 8:15. Een loopmachine zonder motor: twee benen op een helling, één "
               "zwaait naar voren. Cost of transport: drie staven, 0,20 voor mensen, 0,20 voor de Cornell "
               "Efficient Biped en 3,23 voor ASIMO.",
    },
}


def _arrow(x1: float, y: float, x2: float) -> str:
    """An arrow in ink from (x1, y) to (x2, y)."""
    return (_line(x1, y, x2 - 3, y, "var(--ea-ink-2)", 1.1)
            + f'<polygon points="{x2:.1f},{y:.1f} {x2 - 4:.1f},{y - 2.5:.1f} {x2 - 4:.1f},{y + 2.5:.1f}" '
              'style="fill:var(--ea-ink-2)"/>')


def _number(value: float, lang: str) -> str:
    """A number with two decimals, with a decimal comma in Dutch."""
    text_ = f"{value:.2f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def idea_picture(lang: str) -> str:
    """Three panels in ink: memory and a notebook giving the same answer, a walker on a slope, and the published
    costs of transport."""
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = []
    for i, name in enumerate(w["panels"]):
        x0 = 4 + i * 108
        parts.append(_rect(x0, 6, 102, 76, "none", "var(--ea-line)", rx=4))
        parts.append(_t(x0 + 51, 94, name, 7.5, 600, "var(--ea-ink-2)", "middle"))
    # extended mind: Inga's memory and Otto's notebook, the same answer
    for row, (who, store) in enumerate((("Inga", w["memory"]), ("Otto", w["notebook"]))):
        y = 26 + row * 32
        parts.append(_t(10, y + 3, who, 7, 600, "var(--ea-ink)"))
        parts.append(_rect(30, y - 8, 44, 16, "none", "var(--ea-ink)", rx=2 if row else 7))
        parts.append(_t(52, y + 2.5, store, 6, 400, "var(--ea-ink-2)", "middle"))
        if row:
            for k in range(3):
                parts.append(f'<circle cx="{33 + k * 5:.1f}" cy="{y - 8:.1f}" r="1.2" style="fill:var(--ea-ink)"/>')
        parts.append(_arrow(76, y, 88))
        parts.append(_t(98, y + 3, "8:15", 7, 700, "var(--ea-ink)", "middle"))
    # a walker without a motor on a slope: a hip, a leg in stance and a leg swinging forward, downhill to the right
    x0 = 112

    def slope(x: float) -> float:
        return 40 + 0.4 * (x - x0 - 6)

    parts.append(_line(x0 + 6, slope(x0 + 6), x0 + 96, slope(x0 + 96), "var(--ea-ink-2)", 1.2))
    hip_x, hip_y = x0 + 48, 20
    stance_x, swing_x = x0 + 40, x0 + 60
    swing_y = slope(swing_x) - 7
    parts.append(_line(hip_x, hip_y, stance_x, slope(stance_x) - 1, "var(--ea-ink)", 2))
    parts.append(_line(stance_x - 3, slope(stance_x - 3) - 1, stance_x + 4, slope(stance_x + 4) - 1, "var(--ea-ink)", 2))
    parts.append(_line(hip_x, hip_y, swing_x, swing_y, "var(--ea-ink)", 2))
    parts.append(_line(swing_x - 3, swing_y - 1.2, swing_x + 4, swing_y + 1.6, "var(--ea-ink)", 2))
    parts.append(f'<circle cx="{hip_x:.1f}" cy="{hip_y:.1f}" r="3" style="fill:var(--ea-ink)"/>')
    parts.append(f'<path d="M {x0 + 56:.1f} {swing_y - 12:.1f} Q {x0 + 66:.1f} {swing_y - 13:.1f} '
                 f'{x0 + 72:.1f} {swing_y - 6:.1f}" style="fill:none;stroke:var(--ea-ink-3);stroke-width:1"/>')
    parts.append(f'<polygon points="{x0 + 74:.1f},{swing_y - 3:.1f} {x0 + 69.5:.1f},{swing_y - 5.5:.1f} '
                 f'{x0 + 73.5:.1f},{swing_y - 8.5:.1f}" style="fill:var(--ea-ink-3)"/>')
    # cost of transport: the published values as bars
    x0 = 220
    top = max(PUBLISHED.values())
    for k, value in enumerate(PUBLISHED.values()):
        x = x0 + 14 + k * 30
        h = 50 * value / top
        parts.append(_rect(x, 70 - h, 16, h, "var(--ea-ink-2)", rx=1))
        parts.append(_t(x + 8, 66 - h, _number(value, lang), 6.5, 700, "var(--ea-ink)", "middle"))
        parts.append(_t(x + 8, 78, w["bars"][k], 6, 400, "var(--ea-ink-2)", "middle"))
    return _svg(100, w["alt"], parts)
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
        "recall": {
            "title": "Your recall() on a made-up day",
            "intro": "Five questions about a made-up day. Inga knows four times by heart; Otto knows one by heart "
                     "and keeps three in a notebook. Each answer is what your `recall` gives, and next to it, where "
                     "the answer is kept.",
            "none": "Once your `recall` gives back a string for every question, the answers appear here.",
            "right": "Right: Inga and Otto give the same five answers, from different places. For Clark and "
                     "Chalmers, this is the point: is a notebook used like this part of Otto's memory?",
            "off": "Some answers differ from the course's, marked with a dashed box. Does your test find the line "
                   "whose first item is `topic`?",
        },
        "cost": {
            "title": "Your cost() on three made-up walkers",
            "intro": "A passive walker and a robot with motors, both 10 kg over 100 m, and a person of 70 kg over "
                     "1,000 m, all made up. Each bar is the cost of transport your `cost` gives; the energies are "
                     "chosen so that the right costs equal the published values.",
            "none": "Once your `cost` gives back a number of 0 or more for every walker, the bars appear here.",
            "right": "Right: 0.2 for the passive walker and for the person, 3.23 for the robot with motors, the "
                     "values published for the Cornell Efficient Biped, for people and for ASIMO. How many times "
                     "more energy does the robot use for the same mass and the same distance?",
            "off": "Some bars differ from the course's, marked with a dashed box. Do you divide `energy` by "
                   "`weight` and by `distance`, both?",
        },
        "head": ["topic", "Inga", "kept in", "Otto", "kept in"],
        "where": {"head": "head", "notebook": "notebook", "-": "-"},
        "walkers": {"passive": "passive walker", "motors": "robot with motors", "person": "person"},
        "scale": "off the scale",
        "alt_recall": "the answers your recall gives, for Inga and for Otto: {values}",
        "alt_cost": "the costs of transport your cost gives: {values}",
    },
    "nl": {
        "recall": {
            "title": "Je recall() op een verzonnen dag",
            "intro": "Vijf vragen over een verzonnen dag. Inga kent vier tijden uit het hoofd; Otto kent er één uit "
                     "het hoofd en heeft er drie in een notitieboekje. Elk antwoord is wat je `recall` geeft, met "
                     "ernaast waar het antwoord bewaard is.",
            "none": "Zodra je `recall` voor elke vraag een string teruggeeft, verschijnen hier de antwoorden.",
            "right": "Goed: Inga en Otto geven dezelfde vijf antwoorden, uit verschillende plekken. Voor Clark en "
                     "Chalmers gaat het hierom: hoort een notitieboekje dat zo gebruikt wordt bij het geheugen van "
                     "Otto?",
            "off": "Sommige antwoorden wijken af van de course; daar staat een gestippeld kader. Vindt je test de "
                   "regel waarvan het eerste item `topic` is?",
        },
        "cost": {
            "title": "Je cost() op drie verzonnen lopers",
            "intro": "Een passieve loopmachine en een robot met motoren, allebei 10 kg over 100 m, en een mens van "
                     "70 kg over 1000 m, allemaal verzonnen. Elke staaf is de cost of transport die je `cost` geeft; "
                     "de energieën zijn zo gekozen dat de goede kosten gelijk zijn aan de gepubliceerde waarden.",
            "none": "Zodra je `cost` voor elke loper een getal van 0 of meer teruggeeft, verschijnen hier de staven.",
            "right": "Goed: 0,2 voor de passieve loopmachine en voor de mens, 3,23 voor de robot met motoren: de "
                     "waarden gepubliceerd voor de Cornell Efficient Biped, voor mensen en voor ASIMO. Hoeveel keer "
                     "meer energie gebruikt de robot voor dezelfde massa en dezelfde afstand?",
            "off": "Sommige staven wijken af van de course; daar staat een gestippeld kader. Deel je `energy` door "
                   "`weight` en door `distance`, allebei?",
        },
        "head": ["onderwerp", "Inga", "bewaard in", "Otto", "bewaard in"],
        "where": {"head": "hoofd", "notebook": "notitieboekje", "-": "-"},
        "walkers": {"passive": "passieve loopmachine", "motors": "robot met motoren", "person": "mens"},
        "scale": "buiten de schaal",
        "alt_recall": "de antwoorden die je recall geeft, voor Inga en voor Otto: {values}",
        "alt_cost": "de cost of transport die je cost geeft: {values}",
    },
}


def _answer(value) -> str:
    """An answer as the picture shows it: the learner's own string, cut short; anything else as its repr."""
    text_ = value if type(value) is str else repr(value)
    return text_ if len(text_) <= 9 else text_[:8] + "…"


def recall_svg(got: list, lang: str) -> tuple:
    """For every topic of the made-up day, the learner's answers for Inga and for Otto, and where each answer is kept;
    a dashed box where the course says otherwise."""
    words_ = YOURS_TEXT[lang]
    course = numbers()
    xs = [6, 92, 150, 222, 280]
    parts, off = [], False
    for x, name in zip(xs, words_["head"]):
        parts.append(_t(x, 12, name, 7, 600, "var(--ea-ink-2)", "start" if x == 6 else "middle"))
    parts.append(_line(4, 17, 326, 17, "var(--ea-line)", 1))
    for i, topic in enumerate(TOPICS):
        y = 30 + i * 14
        parts.append(_t(6, y, topic, 7, 400, "var(--ea-ink)", font=_MONO))
        for who, x, head, notebook, want in ((0, xs[1], INGA_HEAD, [], course["inga"][i]),
                                             (1, xs[3], OTTO_HEAD, OTTO_NOTEBOOK, course["otto"][i])):
            value = got[who][i]
            wrong = value != want
            if wrong:
                off = True
                parts.append(_rect(x - 24, y - 9, 48, 12, "none", "var(--ea-ink-3)", "2 1.5", 2))
            color = "var(--ea-loss-text)" if wrong else "var(--ea-pred)"
            parts.append(_t(x, y, _answer(value), 7, 700, color, "middle"))
            kept = words_["where"][where(topic, head, notebook)]
            parts.append(_t(x + 58, y, kept, 6.5, 400, "var(--ea-ink-2)", "middle"))
    values = "; ".join(f"{t}: {_answer(a)}, {_answer(b)}" for t, a, b in zip(TOPICS, got[0], got[1]))
    return _svg(100, words_["alt_recall"].format(values=values), parts), off


def _amount(value: float, lang: str) -> str:
    """A whole number with thousands marked as the language does; Dutch leaves four digits together."""
    if lang == "nl":
        return str(value) if value < 10000 else f"{value:,}".replace(",", ".")
    return f"{value:,}"


def _shown(value, lang: str) -> str:
    """A cost as the picture writes it: as Python prints it, with a decimal comma in Dutch, cut short."""
    text_ = repr(value)
    text_ = text_ if len(text_) <= 8 else text_[:7] + "…"
    return text_.replace(".", ",") if lang == "nl" else text_


def cost_svg(got: list, lang: str) -> tuple:
    """A bar in the learner's color for the cost each made-up walker gets, with its value; a dashed box at the course's
    value where the learner's differs, and bars beyond the scale stop at the top."""
    words_ = YOURS_TEXT[lang]
    course = numbers()["costs"]
    top = 1.3 * max(course)
    parts, off = [], False
    parts.append(_line(20, 80, 310, 80, "var(--ea-line)", 1))
    for k, (name, energy, mass, distance) in enumerate(WALKERS):
        x = 65 + k * 100
        value, want = got[k], course[k]
        wrong = value != want
        h = 60 * min(value, top) / top
        if wrong:
            off = True
            hw = 60 * want / top
            parts.append(_rect(x - 20, 80 - hw, 40, hw, "none", "var(--ea-ink-3)", "2 1.5", 2))
        parts.append(_rect(x - 14, 80 - h, 28, h, "var(--ea-pred)", rx=1))
        color = "var(--ea-loss-text)" if wrong else "var(--ea-pred)"
        label = _shown(value, lang) + (f" ({words_['scale']})" if value > top else "")
        parts.append(_t(x, 76 - max(h, 60 * want / top if wrong else 0), label, 7, 700, color, "middle"))
        parts.append(_t(x, 91, words_["walkers"][name], 7, 600, "var(--ea-ink-2)", "middle"))
        parts.append(_t(x, 101, f"{_amount(energy, lang)} J, {mass} kg, {_amount(distance, lang)} m", 6.5, 400,
                        "var(--ea-ink-3)", "middle"))
    values = ", ".join(f"{words_['walkers'][w[0]]}: {_shown(v, lang)}" for w, v in zip(WALKERS, got))
    return _svg(106, words_["alt_cost"].format(values=values), parts), off


def recall_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["recall"]
    fn = _fn(seen)

    def run_():
        rows = []
        for head, notebook in ((INGA_HEAD, []), (OTTO_HEAD, OTTO_NOTEBOOK)):
            row = []
            for topic in TOPICS:
                value = fn(topic, copy.deepcopy(head), copy.deepcopy(notebook))
                if type(value) is not str:
                    raise ValueError("not an answer")
                row.append(value)
            rows.append(row)
        return rows

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = recall_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def cost_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["cost"]
    fn = _fn(seen)

    def run_():
        values = []
        for _, energy, mass, distance in WALKERS:
            value = fn(energy, mass, distance)
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                raise ValueError("not a cost")
            values.append(value)
        return values

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = cost_svg(got, lang)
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

# exercise 1: recall
_R_HEAD = ("def recall(topic, head, notebook):\n"
           "    if topic in head:\n"
           "        return head[topic]\n"
           "    for line in notebook:\n")
_R_END = ("            return line[1]\n"
          "    return \"?\"\n")


def _rg(fill: str) -> str:
    return _R_HEAD + f"        if {fill}:\n" + _R_END


_R_START = _rg("...")
_R = _rg("line[0] == topic")
_R_NEVER = _rg("line[1] == topic")
_R_ALWAYS = _rg("topic not in head")
_R_NOT = _rg("line[0] != topic")
_R_FIRST = _rg("notebook[0][0] == topic")

# exercise 2: cost
_C_HEAD = ("def cost(energy, mass, distance):\n"
           "    weight = mass * 9.81\n")


def _cg(fill: str) -> str:
    return _C_HEAD + f"    return round({fill}, 2)\n"


_C_START = _cg("...")
_C = _cg("energy / (weight * distance)")
_C_DISTANCE = _cg("energy / weight")
_C_MASS = _cg("energy / (mass * distance)")
_C_ORDER = _cg("energy / weight * distance")
_C_HUNDRED = _cg("energy / (weight * 100)")

EXERCISES = {
    "recall": FunctionBox(
        name="recall",
        function="recall",
        start=_R_START,
        solution=_R,
        visible=[("dentist", {}, [["dentist", "9:30"], ["train", "8:15"]]),
                 ("train", {"train": "8:15"}, []),
                 ("bakery", {"train": "8:15"}, [["dentist", "9:30"]])],
        hidden=[("dentist", {}, [["train", "8:15"], ["dentist", "9:30"]]), ("cinema", OTTO_HEAD, OTTO_NOTEBOOK),
                ("library", OTTO_HEAD, OTTO_NOTEBOOK), ("train", {"train": "8:15"}, [["train", "8:45"]]),
                ("train", {}, []), ("bakery", {}, [["bakery", "7:00"], ["bakery", "7:30"]]),
                ("dentist", INGA_HEAD, []), ("bakery", OTTO_HEAD, OTTO_NOTEBOOK)],
        python_values=True,
        first=[_DOTS],
        picture=recall_picture,
        mistakes=[
            Mistake("never", wrong=_R_NEVER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test is never true here, so your function never takes a fact from the notebook. Each line is a list of two items, the topic and the fact: which of the two do you compare with `topic`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test is hier nooit waar, dus haalt je functie nooit een feit uit het notitieboekje. Elke regel is een lijst van twee items, het onderwerp en het feit: welke van de twee vergelijk je met `topic`?"),
            Mistake("always", wrong=_R_ALWAYS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your test is true for every line, so your function gives the fact on the first line of the notebook, whatever the topic. Which line holds the fact about `topic`?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je test is waar voor elke regel, dus geeft je functie het feit op de eerste regel van het notitieboekje, welk onderwerp het ook is. Op welke regel staat het feit over `topic`?"),
            Mistake("not", wrong=_R_NOT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives the fact on the first line about another topic. Which line should it take?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft het feit op de eerste regel over een ander onderwerp. Welke regel hoort de functie te nemen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test for the line about `topic`: each `line` is a list of two strings, and the topic of a line is its first item.",
                      "nl": "Vervang de `...` door de test voor de regel over `topic`: elke `line` is een lijst van twee strings, en het onderwerp van een regel is het eerste item."},
            "arguments": {"en": "The check calls `{call}`, with a topic, a dictionary and a list of lines, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(topic, head, notebook)`?",
                          "nl": "De check roept `{call}` aan, met een onderwerp, een dictionary en een lijst regels, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(topic, head, notebook)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your test true exactly for a line whose topic is `topic`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je test precies waar voor een regel met `topic` als onderwerp?"},
            "almost": {"en": "Right for the cases the check shows first, where the topic is on the first line of the notebook. But `{call}` gives `{got}`, and it should give `{want}`: here, the topic is further down. Does your test look at `line`, the line the loop is at?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waar het onderwerp op de eerste regel van het notitieboekje staat. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier staat het onderwerp verder naar beneden. Kijkt je test naar `line`, de regel waar de loop is?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return \"?\"`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return \"?\"`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: where does Otto keep the time of the train, and why does your function never open the notebook for it?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: waar bewaart Otto de tijd van de trein, en waarom slaat je functie het notitieboekje er nooit voor open?"},
        },
    ),
    "cost": FunctionBox(
        name="cost",
        function="cost",
        start=_C_START,
        solution=_C,
        visible=[(1962, 10, 100), (31689, 10, 100), (98100, 100, 100)],
        hidden=[(137340, 70, 1000), (0, 10, 100), (500, 2, 50), (4905, 50, 10), (19620, 20, 1000), (1000, 1, 1),
                (1962, 10, 1000)],
        python_values=True,
        first=[_DOTS],
        picture=cost_picture,
        mistakes=[
            Mistake("distance", wrong=_C_DISTANCE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides by the weight only, so it gives the energy for each newton over the whole walk. The cost of transport is for each meter too: what else do you divide by?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt alleen door de zwaartekracht, dus geeft de functie de energie per newton over de hele tocht. De cost of transport is ook per meter: waar deel je nog meer door?"),
            Mistake("mass", wrong=_C_MASS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function divides by the mass in kilograms, so the result is 9.81 times too large. Which name holds the weight in newtons?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie deelt door de massa in kilogram, dus is de uitkomst 9,81 keer te groot. Welke naam bevat de zwaartekracht in newton?"),
            Mistake("order", wrong=_C_ORDER,
                    en="`{call}` gives `{got}`, and it should give `{want}`: Python does `/` and `*` from left to right, so your function divides by `weight` and then multiplies by `distance`. How do you make Python multiply first?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: Python doet `/` en `*` van links naar rechts, dus deelt je functie door `weight` en vermenigvuldigt de functie daarna met `distance`. Hoe laat je Python eerst vermenigvuldigen?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the cost of transport: the energy for each newton of weight and each meter.",
                      "nl": "Vervang de `...` door de cost of transport: de energie per newton zwaartekracht en per meter."},
            "arguments": {"en": "The check calls `{call}`, with an energy, a mass and a distance, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(energy, mass, distance)`?",
                          "nl": "De check roept `{call}` aan, met een energie, een massa en een afstand, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(energy, mass, distance)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Do you divide `energy` by both `weight` and `distance`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Deel je `energy` door `weight` en door `distance`, allebei?"},
            "almost": {"en": "Right for the cases the check shows first, which are all walks of 100 m. But `{call}` gives `{got}`, and it should give `{want}`: here, the walk has a different length. Do you use `distance`, the distance the call gives?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien; dit zijn allemaal tochten van 100 m. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn: hier heeft de tocht een andere lengte. Gebruik je `distance`, de afstand die de aanroep meegeeft?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does its last line still begin with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: which walkers let gravity and the swing of their legs do most of the work, and how can you tell from the bars?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke lopers laten de zwaartekracht en het zwaaien van de benen het meeste werk doen, en hoe zie je dat aan de staven?"},
        },
    ),
}

# The lesson is done when these are correct. "which" is the choice question at the end.
REQUIRED = ["recall", "cost", "which"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("recall", _R_START, "empty", None),
    ("recall", "", "empty", None),
    ("recall", _R, "correct", None),
    ("recall", _rg("topic == line[0]"), "correct", None),
    ("recall", _R_NEVER, "wrong", "never"),
    ("recall", _rg("topic in notebook"), "wrong", "never"),
    ("recall", _R_ALWAYS, "wrong", "always"),
    ("recall", _rg("True"), "wrong", "always"),
    ("recall", _R_NOT, "wrong", "not"),
    ("recall", _R_FIRST, "almost", None),
    ("recall", _rg("line[0] == \"train\""), "wrong", None),
    ("recall", _rg("lines[0] == topic"), "error", None),
    ("recall", _R.replace("def recall(topic, head, notebook):", "def recall(topic, notebook):"), "error", "arguments"),
    ("recall", _R.replace("    return \"?\"\n", "    if topic == \"!\":\n        return \"?\"\n"), "wrong", "unreached"),
    ("recall", _R.replace("        return head[topic]\n", "        answer = head[topic]\n").replace(
        "            return line[1]\n", "            answer = line[1]\n").replace("    return \"?\"\n", "    answer = \"?\"\n"),
     "wrong", "no-return"),
    ("recall", _R.replace("        return head[topic]\n", "        print(head[topic])\n").replace(
        "            return line[1]\n", "            print(line[1])\n").replace("    return \"?\"\n", "    print(\"?\")\n"),
     "wrong", "prints"),
    ("recall", _R.replace("    for line in notebook:\n", "    extra = ...\n    for line in notebook:\n"), "wrong", "dots-left"),
    ("recall", "x = 1\n", "wrong", "no-function"),
    ("cost", _C_START, "empty", None),
    ("cost", "", "empty", None),
    ("cost", _C, "correct", None),
    ("cost", _cg("energy / weight / distance"), "correct", None),
    ("cost", _C_DISTANCE, "wrong", "distance"),
    ("cost", _C_MASS, "wrong", "mass"),
    ("cost", _C_ORDER, "wrong", "order"),
    ("cost", _C_HUNDRED, "almost", None),
    ("cost", _cg("energy * weight * distance"), "wrong", None),
    ("cost", _cg("energy / (weigth * distance)"), "error", None),
    ("cost", _C.replace("def cost(energy, mass, distance):", "def cost(energy, mass):"), "error", "arguments"),
    ("cost", _C.replace("    return round(", "    if weight < 0:\n        return round("), "wrong", "unreached"),
    ("cost", _C.replace("    return round(", "    result = round("), "wrong", "no-return"),
    ("cost", _C.replace("    return round(energy / (weight * distance), 2)\n", "    print(round(energy / (weight * distance), 2))\n"), "wrong", "prints"),
    ("cost", _C.replace("    weight = mass * 9.81\n", "    weight = mass * 9.81\n    extra = ...\n"), "wrong", "dots-left"),
    ("cost", "x = 1\n", "wrong", "no-function"),
]
