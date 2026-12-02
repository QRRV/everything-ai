# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson cog-cognitive-science: the numbers of a brain and of a GPU side by side, the course's own
`orders` and `steps`, the exercises with their known mistakes, the idea picture of the two views of a mind, and the
pictures of the learner's orders of magnitude and steps.

Sources, read on 30 November 2026. George A. Miller, "The cognitive revolution: a historical perspective", Trends in
Cognitive Sciences 7(3), 141-144 (2003): "I date the moment of conception of cognitive science as 11 September, 1956,
the second day of a symposium organized by the 'Special Interest Group in Information Theory' at the Massachusetts
Institute of Technology"; "The morning began with a paper by Newell and Simon on their 'logic machine'."; "Noam
Chomsky's contribution used information theory as a foil for a public exposition of transformational generative
grammar."; "I talked about how we avoid the bottleneck created by our limited short-term memory."; "The cognitive
revolution in psychology was a counterrevolution."; "by the mid-1950s it had become apparent that it could not
succeed."; "As Chomsky remarked, defining psychology as the science of behavior was like defining physics as the
science of meter reading."; "so we talked about cognition instead."; "I argued that at least six disciplines were
involved: psychology, linguistics, neuroscience, computer science, anthropology and philosophy." (the report of
Keyser, Miller and Walker to the Alfred P. Sloan Foundation, 1978); "cybernetics used concepts developed by computer
science to model brain functions elucidated in neuroscience."; Harvard, Carnegie-Mellon and La Jolla called the field
cognitive studies, information-processing psychology and cognitive science; "For myself, I prefer to speak of the
cognitive sciences, in the plural."
John B. Watson, "Psychology as the behaviorist views it", Psychological Review 20, 158-177 (1913): "Psychology as the
behaviorist views it is a purely objective experimental branch of natural science. Its theoretical goal is the
prediction and control of behavior."; "Introspection forms no essential part of its methods"; "given the response the
stimuli can be predicted; given the stimuli the response can be predicted."
David E. Rumelhart, "The architecture of mind: a connectionist approach" (1989), p. 135: "Neurons operate in the time
scale of milliseconds, whereas computer components operate in the time scale of nanoseconds"; "This means that human
processes that take on the order of a second or less can involve only a hundred or so time steps."; "what Feldman
(1985) calls the "100-step program" constraint". Jerome A. Feldman, "Neural representation of conceptual knowledge",
TR-189, University of Rochester (1986): "Human reactions, over a wide range of tasks, take a few hundred milliseconds
or about 100 times the switching time of individual neurons."; "The 100-step rule for simple behaviors".
The brain's power: Herculano-Houzel, PLoS One 6(3):e17514 (2011): "the human brain, at 2% of body mass, consumes about
20% of the whole body energy budget"; Kovac, EMBO Reports 11(1):2 (2010): "The energy output of the resting adult human
body is equal to the power of a 100 W electrical light bulb." Firing rates: AI Impacts, "Neuron firing rates in
humans" (2015, updated 2020): "neurons fire at 0.1-2Hz on average"; "neurons are generally not capable of firing at
more than 250-1000 Hz", with absolute refractory periods of 1-2 ms; BioNumbers 107124: 1000 Hz, "the maximum firing
rate imposed by a 1 msec absolute refractory period". Nerve signals: BioNumbers 107125, up to 100 m/s in myelinated
axons. The 86 billion neurons are Azevedo and others (2009), as in phil-transhumanism; the 80 billion transistors and
700 W of an H100 are NVIDIA's, as in sys-chip-supply-chain and sys-data-centers.
The step of 5 milliseconds, the chip's step of a nanosecond and the boxes of the idea picture are the course's own.
Every value a learner's code gives back is shown through html.escape."""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-cognitive-science"
LANGS = ("en", "nl")

# ======== the numbers ====================================================================================================

# a human brain and an H100 GPU side by side: (brain, chip) for units, steps per second at most, and watts
PAIRS = {"units": (86000000000, 80000000000), "speed": (1000, 1000000000), "watts": (20, 700)}
BODY_WATTS = 100       # a resting adult body
BRAIN_SHARE = 0.2      # of the body's energy
LIMIT = 500            # a reaction of half a second, in milliseconds
NEURON_STEP = 5        # milliseconds a step: a few hundred milliseconds are about 100 steps
SLOW_STEP = 7          # a step that does not fit a whole number of times into half a second
CHIP_STEP = 0.000001   # a nanosecond, in milliseconds


def orders(brain, chip):
    ratio = chip / brain
    return math.log10(ratio)


def steps(limit, step):
    count = 0
    time = step
    while time <= limit:
        count = count + 1
        time = time + step
    return count


def numbers() -> dict:
    """What the text says: the orders of magnitude of each pair, the steps in half a second, and the brain's watts."""
    out = {key: orders(*pair) for key, pair in PAIRS.items()}
    out["steps"] = steps(LIMIT, NEURON_STEP)
    out["slow"] = steps(LIMIT, SLOW_STEP)
    out["chip_steps"] = round(LIMIT / CHIP_STEP)
    out["brain_watts"] = BODY_WATTS * BRAIN_SHARE
    out["times"] = PAIRS["speed"][1] / PAIRS["speed"][0]
    return out
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:480px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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


def _num(x, lang: str, digits: int = 2) -> str:
    """A number as the lesson writes it: 1.54, in Dutch 1,54; a whole number without decimals; 1,000 or 1.000; a
    minus sign for a number below 0."""
    if not math.isfinite(x) or abs(x) >= 1e15:
        text_ = f"{x:.3g}"
    elif float(x).is_integer():
        text_ = f"{int(x):,}"
        text_ = text_.replace(",", ".") if lang == "nl" else text_
    else:
        text_ = f"{x:,.{digits}f}"
        text_ = text_.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else text_
    return text_.replace("-", "−")


_WORDS = {"en": [(1e12, "trillion"), (1e9, "billion"), (1e6, "million")],
          "nl": [(1e12, "biljoen"), (1e9, "miljard"), (1e6, "miljoen")]}


def _count(x: float, lang: str) -> str:
    """A count in words: 86 billion, 500 million; in Dutch 86 miljard, 500 miljoen."""
    for value, word in _WORDS[_lang(lang)]:
        if abs(x) >= value:
            return f"{_num(x / value, lang, 1)} {word}"
    return _num(x, lang)


def _arrow(x1: float, x2: float, y: float) -> str:
    """A thin arrow from x1 to x2 at height y, its head at x2."""
    return (_line(x1, y, x2 - 4, y, "var(--ea-ink-2)", 1.1)
            + f'<polygon points="{x2:.1f},{y:.1f} {x2 - 5:.1f},{y - 3:.1f} {x2 - 5:.1f},{y + 3:.1f}" '
              f'style="fill:var(--ea-ink-2)"/>')


# the idea picture: the same task in the eyes of a behaviorist and of a cognitive scientist
IDEA_TEXT = {
    "en": {
        "behaviorism": "behaviorism: only what goes in and what comes out",
        "cognitive": "cognitive science: what happens in between",
        "stimulus": "stimulus",
        "response": "response",
        "closed": "not studied",
        "steps": ["perceive", "remember", "decide"],
        "caption": "information is taken in, represented, stored and used",
        "alt": "Two views of the same task. Behaviorism draws a stimulus, a closed box that is not studied, and a "
               "response. Cognitive science opens the box: a stimulus is perceived, remembered and used to decide, "
               "and then comes the response.",
    },
    "nl": {
        "behaviorism": "behaviorisme: alleen wat erin gaat en wat eruit komt",
        "cognitive": "cognitiewetenschap: wat er tussenin gebeurt",
        "stimulus": "prikkel",
        "response": "reactie",
        "closed": "niet onderzocht",
        "steps": ["waarnemen", "onthouden", "beslissen"],
        "caption": "informatie wordt opgenomen, voorgesteld, bewaard en gebruikt",
        "alt": "Twee manieren om naar dezelfde taak te kijken. Het behaviorisme tekent een prikkel, een gesloten doos "
               "zonder onderzoek, en een reactie. De cognitiewetenschap maakt de doos open: een prikkel wordt "
               "waargenomen, onthouden en gebruikt om te beslissen, en dan volgt de reactie.",
    },
}
_BOX0, _BOX1 = 80.0, 250.0   # where the box between stimulus and response begins and ends


def _row(top: float, w: dict) -> list:
    """The stimulus on the left, the response on the right, and the arrows to and from the box between them."""
    mid = top + 18
    return [_t(8, mid + 3, w["stimulus"], 9, 600, "var(--ea-ink)"), _arrow(58, _BOX0 - 2, mid),
            _arrow(_BOX1 + 2, 272, mid), _t(274, mid + 3, w["response"], 9, 600, "var(--ea-ink)")]


def idea_picture(lang: str) -> str:
    w = IDEA_TEXT[_lang(lang)]
    parts = [_t(8, 12, w["behaviorism"], 8.5, 600, "var(--ea-ink-2)")]
    parts += _row(18, w)
    parts += [_rect(_BOX0, 22, _BOX1 - _BOX0, 28, "var(--ea-inset)", "var(--ea-ink-2)"),
              _t((_BOX0 + _BOX1) / 2, 39, w["closed"], 8, 400, "var(--ea-ink-2)", "middle")]
    parts.append(_t(8, 78, w["cognitive"], 8.5, 600, "var(--ea-ink-2)"))
    parts += _row(84, w)
    parts.append(_rect(_BOX0, 88, _BOX1 - _BOX0, 28, "none", "var(--ea-ink-2)", "3 2"))
    width, gap = 46.0, 12.0
    for k, step in enumerate(w["steps"]):
        x = _BOX0 + 4 + k * (width + gap)
        parts += [_rect(x, 93, width, 18, "var(--ea-page)", "var(--ea-ink)"),
                  _t(x + width / 2, 105, step, 7.5, 400, "var(--ea-ink)", "middle")]
        if k:
            parts.append(_arrow(x - gap + 1, x - 1, 102))
    parts.append(_t((_BOX0 + _BOX1) / 2, 130, w["caption"], 7.5, 400, "var(--ea-ink-2)", "middle"))
    return _svg(138, w["alt"], parts)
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
        "orders": {
            "title": "Your orders() for a brain and a chip",
            "intro": "Three numbers of a human brain and of an H100 GPU on one log scale: from one gridline to the next is a factor of 1,000. The circle is the brain. Your `orders` says how many factors of 10 the chip lies to the right of it, and the square goes where your `orders` puts it.",
            "none": "Your `orders` does not give back a number yet. The picture appears when it does.",
            "right": "Right: as many parts as a brain, give or take, six orders of magnitude more steps per second, and one and a half orders of magnitude more watts. Which number would you expect to decide who reads a sentence better?",
            "off": "A purple square is where your `orders` puts the chip, and the gray square is where the chip is. Does your `orders` give the power of 10 that turns the brain's number into the chip's?",
        },
        "steps": {
            "title": "Your steps() for half a second",
            "intro": "Each small block is one step your `steps` counts, laid end to end on a time line; the dashed line is the limit of half a second. Below them is a chip, whose components take a nanosecond a step: far too many steps to draw one by one.",
            "none": "Your `steps` does not give back a number yet. The picture appears when it does.",
            "right": "Right: 100 steps of 5 milliseconds, and 71 of 7 milliseconds with a bit of time left over. A chip takes 500 million steps in the same half second. How could slow neurons still recognize a word in that time?",
            "off": "A purple row differs from the course. Does your `while` loop add a step as long as the end of that step, `time`, is still within `limit`?",
        },
        "rows": {"units": "units: 86 billion neurons, 80 billion transistors",
                 "speed": "steps per second: 1,000 and 1 billion",
                 "watts": "watts: 20 and 700"},
        "yours": "your orders()",
        "brain": "brain",
        "chip": "chip (H100)",
        "your_chip": "where your orders() puts it",
        "limit": "half a second",
        "ms": "{n} ms",
        "step_row": "neurons, {size} ms a step: your steps({limit}, {size}) = {got}",
        "chip_row": "chip, 1 ns a step: {n} steps, too many to draw",
        "alt_orders": "On a log scale, the brain and the chip for units, steps per second and watts; your orders gives {units}, {speed} and {watts}.",
        "alt_steps": "Your steps gives {fast} steps of 5 milliseconds and {slow} steps of 7 milliseconds in half a second; a chip takes {chip} steps.",
    },
    "nl": {
        "orders": {
            "title": "Jouw orders() voor een brein en een chip",
            "intro": "Drie getallen van menselijke hersenen en van een H100-GPU op één logaritmische schaal: van de ene rasterlijn naar de volgende is een factor 1.000. Het rondje is het brein. Je `orders` zegt hoeveel factoren 10 de chip rechts van het brein ligt, en het vierkantje staat waar je `orders` de chip neerzet.",
            "none": "Je `orders` geeft nog geen getal terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: ongeveer evenveel onderdelen als een brein, zes ordes van grootte meer stappen per seconde, en anderhalve orde van grootte meer watt. Welk getal zou volgens jou bepalen wie een zin beter leest?",
            "off": "Een paars vierkantje staat waar je `orders` de chip neerzet, en het grijze vierkantje staat waar de chip echt staat. Geeft je `orders` de macht van 10 waarmee het getal van het brein het getal van de chip wordt?",
        },
        "steps": {
            "title": "Jouw steps() voor een halve seconde",
            "intro": "Je `steps` telt de stappen, en elk blokje is er één, achter elkaar op een tijdlijn; de gestippelde lijn is de grens van een halve seconde. Daaronder staat een chip, met een nanoseconde per stap: veel te veel stappen om een voor een te tekenen.",
            "none": "Je `steps` geeft nog geen getal terug. De afbeelding verschijnt zodra dat zo is.",
            "right": "Goed: 100 stappen van 5 milliseconden, en 71 van 7 milliseconden met een beetje tijd over. Een chip zet in dezelfde halve seconde 500 miljoen stappen. Hoe herkennen trage neuronen dan toch binnen een halve seconde een woord?",
            "off": "Een paarse rij verschilt van de course. Voegt je `while`-loop een stap toe zolang het einde van de stap, `time`, nog binnen `limit` valt?",
        },
        "rows": {"units": "eenheden: 86 miljard neuronen, 80 miljard transistors",
                 "speed": "stappen per seconde: 1.000 en 1 miljard",
                 "watts": "watt: 20 en 700"},
        "yours": "jouw orders()",
        "brain": "brein",
        "chip": "chip (H100)",
        "your_chip": "waar je orders() de chip neerzet",
        "limit": "een halve seconde",
        "ms": "{n} ms",
        "step_row": "neuronen, {size} ms per stap: jouw steps({limit}, {size}) = {got}",
        "chip_row": "chip, 1 ns per stap: {n} stappen, te veel om te tekenen",
        "alt_orders": "Op een logaritmische schaal het brein en de chip voor eenheden, stappen per seconde en watt; je orders geeft {units}, {speed} en {watts}.",
        "alt_steps": "Je steps geeft {fast} stappen van 5 milliseconden en {slow} stappen van 7 milliseconden in een halve seconde; een chip zet {chip} stappen.",
    },
}


def _number(got) -> float:
    """A value of the learner's made into a float, or an error: a bool or a text is not a number."""
    if type(got) is bool or not isinstance(got, (int, float)):
        raise TypeError("not a number")
    return float(got)


def _same(a: float, b: float) -> bool:
    return math.isfinite(a) and math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


# the picture of orders: a row for each pair, the brain as a circle and the chip as a square on a log scale
_OX0, _OX1 = 10.0, 238.0   # where 1 and 10 to the power 12 lie
_DECADES = 12


def _ox(log10_value: float) -> float:
    return _OX0 + (_OX1 - _OX0) * min(max(log10_value, 0.0), _DECADES) / _DECADES


def orders_svg(got: dict, w: dict, lang: str) -> tuple:
    """The brain and the chip for each pair, with the chip where the learner's orders puts it; a chip that lands
    elsewhere is a dashed purple square beside the gray one. Gives the svg and the number of rows that differ."""
    parts = [_t(250, 12, w["yours"], 8, 600, "var(--ea-ink-2)")]
    off, y = 0, 20.0
    for key, (brain, chip) in PAIRS.items():
        mine = got[key]
        bad = not _same(mine, orders(brain, chip))
        off += bad
        axis = y + 22
        parts += [_t(_OX0, y + 8, w["rows"][key], 7.5, 400, "var(--ea-ink-2)"),
                  _line(_OX0, axis, _OX1, axis, "var(--ea-axis)", 1)]
        for decade in range(0, _DECADES + 1, 3):
            parts.append(_line(_ox(decade), axis - 6, _ox(decade), axis + 6, "var(--ea-line)", 0.8))
        bx, cx = _ox(math.log10(brain)), _ox(math.log10(chip))
        parts.append(_rect(cx - 4, axis - 4, 8, 8, "var(--ea-ink-3)", "var(--ea-ink-2)" if not bad else "none", rx=1))
        if bad and math.isfinite(mine):
            mx = _ox(math.log10(brain) + mine)
            parts.append(_rect(mx - 5, axis - 5, 10, 10, "none", "var(--ea-loss)", "2 1.5", rx=1))
        parts.append(f'<circle cx="{bx:.1f}" cy="{axis:.1f}" r="4" '
                     f'style="fill:none;stroke:var(--ea-ink);stroke-width:1.4"/>')
        parts.append(_t(250, axis + 3, _num(mine, lang), 9, 600 if bad else 400,
                        "var(--ea-loss-text)" if bad else "var(--ea-ink)", font=_MONO))
        y += 34
    y += 5
    for decade, label in ((0, "1"), (3, "10³"), (6, "10⁶"), (9, "10⁹"), (12, "10¹²")):
        parts.append(_t(_ox(decade), y, label, 7.5, 400, "var(--ea-ink-2)", "middle"))
    y += 16
    parts += [f'<circle cx="{_OX0 + 4:.1f}" cy="{y - 3:.1f}" r="4" '
              f'style="fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:1.4"/>',
              _t(_OX0 + 12, y, w["brain"], 8, 400, "var(--ea-ink)"),
              _rect(_OX0 + 60, y - 7, 8, 8, "var(--ea-ink-3)", "var(--ea-ink-2)", rx=1),
              _t(_OX0 + 72, y, w["chip"], 8, 400, "var(--ea-ink)")]
    if off:
        parts += [_rect(_OX0 + 140, y - 8, 10, 10, "none", "var(--ea-loss)", "2 1.5", rx=1),
                  _t(_OX0 + 154, y, w["your_chip"], 8, 400, "var(--ea-loss-text)")]
    alt = w["alt_orders"].format(**{key: _num(got[key], lang) for key in PAIRS})
    return _svg(y + 8, alt, parts), off


# the picture of steps: the learner's steps as blocks on a time line, and the chip's as one band
_TX0, _TX1, _T_MAX = 10.0, 318.0, 625.0   # where 0 and 625 milliseconds lie


def _tx(ms: float) -> float:
    return _TX0 + (_TX1 - _TX0) * min(max(ms, 0.0), _T_MAX) / _T_MAX


def steps_svg(got: dict, w: dict, lang: str) -> tuple:
    """The learner's steps of 5 and of 7 milliseconds in half a second as blocks, a row that differs in purple, and
    the chip's steps as one band. Gives the svg and the number of rows that differ."""
    parts, off, y = [], 0, 22.0
    limit_x = _tx(LIMIT)
    for step in (NEURON_STEP, SLOW_STEP):
        mine = got[step]
        bad = not _same(mine, steps(LIMIT, step))
        off += bad
        parts.append(_t(_TX0, y, w["step_row"].format(size=step, limit=LIMIT, got=_num(mine, lang)), 7.5,
                        600 if bad else 400, "var(--ea-loss-text)" if bad else "var(--ea-ink)"))
        n = int(min(max(mine, 0.0), _T_MAX / step + 1)) if math.isfinite(mine) else 0
        pitch = (_TX1 - _TX0) * step / _T_MAX
        fill = "var(--ea-loss)" if bad else "var(--ea-ink-3)"
        for k in range(n):
            x = _TX0 + k * pitch
            if x + pitch * 0.75 > _TX1:
                break
            parts.append(_rect(x, y + 5, pitch * 0.75, 10, fill, rx=0))
        y += 30
    parts += [_t(_TX0, y, w["chip_row"].format(n=_count(numbers()["chip_steps"], lang)), 7.5, 400, "var(--ea-ink)"),
              _rect(_TX0, y + 5, limit_x - _TX0, 10, "var(--ea-ink-3)", rx=0)]
    y += 22
    parts += [_line(limit_x, 8, limit_x, y, "var(--ea-ink-2)", 1, "3 2"),
              _t(limit_x, 7, w["limit"], 7.5, 600, "var(--ea-ink-2)", "middle"),
              _line(_TX0, y + 2, _TX1, y + 2, "var(--ea-axis)", 1)]
    for ms in range(0, 700, 100):
        x = _tx(ms)
        parts += [_line(x, y, x, y + 4, "var(--ea-axis)", 1),
                  _t(x, y + 13, w["ms"].format(n=ms), 7.5, 400, "var(--ea-ink-2)", "middle")]
    alt = w["alt_steps"].format(fast=_num(got[NEURON_STEP], lang), slow=_num(got[SLOW_STEP], lang),
                                chip=_count(numbers()["chip_steps"], lang))
    return _svg(y + 18, alt, parts), off


def orders_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["orders"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: {key: _number(fn(*pair)) for key, pair in PAIRS.items()})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = orders_svg(got, words, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def steps_picture(seen) -> str:
    lang = _lang(seen.lang)
    w, words = YOURS_TEXT[lang]["steps"], YOURS_TEXT[lang]
    fn = _fn(seen)
    got = _STOPPED if fn is None else _call(lambda: {step: _number(fn(LIMIT, step)) for step in (NEURON_STEP, SLOW_STEP)})
    if type(got) is not dict:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = steps_svg(got, words, lang)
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

# exercise 1: orders
_O_HEAD = ("import math\n"
           "\n"
           "\n"
           "def orders(brain, chip):\n"
           "    ratio = chip / brain\n")


def _or(fill: str) -> str:
    return _O_HEAD + f"    return {fill}\n"


_O_START = _or("...")
_O = _or("math.log10(ratio)")
_O_INVERTED = _or("math.log10(brain / chip)")
_O_RATIO = _or("ratio")
_O_NATURAL = _or("math.log(ratio)")
_O_DIGITS = _or("len(str(round(ratio))) - 1")

# exercise 2: steps
_P_HEAD = ("def steps(limit, step):\n"
           "    count = 0\n"
           "    time = step\n")
_P_TAIL = ("        count = count + 1\n"
           "        time = time + step\n"
           "    return count\n")


def _st(fill: str) -> str:
    return _P_HEAD + f"    while {fill}:\n" + _P_TAIL


_P_START = _st("...")
_P = _st("time <= limit")
_P_BELOW = _st("time < limit")
_P_COUNT = _st("count < limit")
_P_ONCE = _st("time <= step")

EXERCISES = {
    "orders": FunctionBox(
        name="orders",
        function="orders",
        start=_O_START,
        solution=_O,
        visible=[(20, 700), (1000, 1000000000)],
        hidden=[(86000000000, 80000000000), (1, 10), (10, 1), (2, 2), (5, 500000), (0.5, 50), (700, 20), (3, 7)],
        python_values=True,
        first=[_DOTS],
        picture=orders_picture,
        mistakes=[
            Mistake("inverted", wrong=_O_INVERTED,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `orders` takes the brain's number over the chip's, so a chip with more watts comes out below 0. Which number should be on top, so that the chip's lead counts up?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `orders` deelt het getal van het brein door dat van de chip, en een chip met meer watt komt dan onder 0 uit. Welk getal hoort bovenaan te staan, zodat de voorsprong van de chip positief telt?"),
            Mistake("ratio", wrong=_O_RATIO,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `orders` gives how many times as large the chip's number is, not the number of factors of 10. What turns 1,000 into 3?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `orders` geeft hoeveel keer zo groot het getal van de chip is, niet het aantal factoren 10. Wat maakt van 1.000 een 3?"),
            Mistake("natural", wrong=_O_NATURAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: `math.log` has base e, so your `orders` counts factors of about 2.72. Which function of `math` counts factors of 10?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: `math.log` heeft grondtal e, en je `orders` telt dan factoren van ongeveer 2,72. Welke functie van `math` telt factoren 10?"),
            Mistake("digits", wrong=_O_DIGITS,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your `orders` counts digits, as the worked example did, which only gives whole steps. Which function of `math` gives the exact power of 10, also between two whole steps?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je `orders` telt cijfers, zoals het uitgewerkte voorbeeld, en dat geeft alleen hele stappen. Welke functie van `math` geeft de precieze macht van 10, ook tussen twee hele stappen in?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the orders of magnitude: the power of 10 that gives `ratio`.",
                      "nl": "Vervang de `...` door het aantal ordes van grootte: de macht van 10 waarmee je `ratio` krijgt."},
            "arguments": {"en": "The check calls `{call}`, with the brain's number and the chip's, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(brain, chip)`?",
                          "nl": "De check roept `{call}` aan, met het getal van het brein en dat van de chip, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(brain, chip)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your `orders` give the power of 10 that gives `ratio`, such as 2 for a `ratio` of 100?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je `orders` de macht van 10 waarmee je `ratio` krijgt, zoals 2 bij een `ratio` van 100?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `orders` work when the brain's number is the larger one, such as 86 billion neurons against 80 billion transistors?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Werkt je `orders` ook als het brein het grootste getal heeft, zoals 86 miljard neuronen tegen 80 miljard transistors?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does its last line still begin with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel van je functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: in which of the three numbers is the brain ahead?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: bij welk van de drie getallen ligt het brein voor?"},
        },
    ),
    "steps": FunctionBox(
        name="steps",
        function="steps",
        start=_P_START,
        solution=_P,
        visible=[(500, 5), (300, 4)],
        hidden=[(500, 7), (10, 20), (5, 5), (1000, 1), (250, 3), (1, 0.5), (100, 10), (12, 5)],
        python_values=True,
        first=[_DOTS],
        picture=steps_picture,
        mistakes=[
            Mistake("below", wrong=_P_BELOW,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loop stops before the step that ends exactly at the limit. Does a step that ends at 500 milliseconds still fit into 500 milliseconds?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je loop slaat de laatste stap over, de stap die precies op de grens eindigt. Past een stap die op 500 milliseconden eindigt nog binnen 500 milliseconden?"),
            Mistake("count", wrong=_P_COUNT,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loop compares the number of steps with the limit in milliseconds. Which name says when the step ends?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je loop vergelijkt het aantal stappen met de grens in milliseconden. Welke naam zegt wanneer de stap eindigt?"),
            Mistake("once", wrong=_P_ONCE,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your loop compares `time` with one step, so it stops after the first step. What should the end of each step stay within?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je loop vergelijkt `time` met één stap, en stopt dan na de eerste stap. Waarbinnen hoort het einde van elke stap te blijven?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition: the step that ends at `time` still fits within `limit`.",
                      "nl": "Vervang de `...` door de voorwaarde: de stap die op `time` eindigt, past nog binnen `limit`."},
            "arguments": {"en": "The check calls `{call}`, with the limit and the length of one step, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(limit, step)`?",
                          "nl": "De check roept `{call}` aan, met de grens en de duur van één stap, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(limit, step)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does your loop go on exactly as long as the step that ends at `time` still fits within `limit`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Gaat je loop precies zo lang door als de stap die op `time` eindigt nog binnen `limit` past?"},
            "almost": {"en": "Right for the cases the check shows first. But `{call}` gives `{got}`, and it should give `{want}`. Does your `steps` count only whole steps when they do not fit a whole number of times, such as steps of 7 milliseconds in 500?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Telt je `steps` alleen hele stappen, ook bij stappen die er geen heel aantal keer in passen, zoals stappen van 7 milliseconden in 500?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return count`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return count`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many times as many steps does the chip take in the same half second?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel keer zoveel stappen zet de chip in dezelfde halve seconde?"},
        },
    ),
}

# The lesson is done when these are correct. "approach" is the choice question at the end.
REQUIRED = ["orders", "steps", "approach"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("orders", _O_START, "empty", None),
    ("orders", "", "empty", None),
    ("orders", _O, "correct", None),
    ("orders", _or("math.log10(chip) - math.log10(brain)"), "correct", None),
    ("orders", _or("math.log10(chip / brain)"), "correct", None),
    ("orders", _or("math.log(ratio) / math.log(10)"), "correct", None),
    ("orders", _O_INVERTED, "wrong", "inverted"),
    ("orders", _O_RATIO, "wrong", "ratio"),
    ("orders", _O_NATURAL, "wrong", "natural"),
    ("orders", _O_DIGITS, "wrong", "digits"),
    ("orders", _or("abs(math.log10(ratio))"), "almost", None),
    ("orders", _or("math.log10(ratio) * 10"), "wrong", None),
    ("orders", _or("math.log10(ration)"), "error", None),
    ("orders", _O.replace("def orders(brain, chip):", "def orders(brain):"), "error", "arguments"),
    ("orders", _O.replace("    return math.log10(ratio)\n", "    if ratio == -1:\n        return math.log10(ratio)\n"),
     "wrong", "unreached"),
    ("orders", _O.replace("    return math.log10(ratio)\n", "    result = math.log10(ratio)\n"), "wrong", "no-return"),
    ("orders", _O.replace("    return math.log10(ratio)\n", "    print(math.log10(ratio))\n"), "wrong", "prints"),
    ("orders", _O.replace("    return math.log10(ratio)\n", "    extra = ...\n    return math.log10(ratio)\n"), "wrong",
     "dots-left"),
    ("orders", "x = 1\n", "wrong", "no-function"),
    ("steps", _P_START, "empty", None),
    ("steps", "", "empty", None),
    ("steps", _P, "correct", None),
    ("steps", _st("limit >= time"), "correct", None),
    ("steps", _st("not time > limit"), "correct", None),
    ("steps", _st("time - limit <= 0"), "correct", None),
    ("steps", _P_BELOW, "wrong", "below"),
    ("steps", _P_COUNT, "wrong", "count"),
    ("steps", _P_ONCE, "wrong", "once"),
    ("steps", _st("count < limit / step"), "almost", None),
    ("steps", _st("time <= limit + step"), "wrong", None),
    ("steps", _st("time <= limt"), "error", None),
    ("steps", _P.replace("def steps(limit, step):", "def steps(limit):"), "error", "arguments"),
    ("steps", _P.replace("    return count\n", "    if count == -1:\n        return count\n"), "wrong", "unreached"),
    ("steps", _P.replace("    return count\n", "    final = count\n"), "wrong", "no-return"),
    ("steps", _P.replace("    return count\n", "    print(count)\n"), "wrong", "prints"),
    ("steps", _P.replace("    return count\n", "    extra = ...\n    return count\n"), "wrong", "dots-left"),
    ("steps", "x = 1\n", "wrong", "no-function"),
]
