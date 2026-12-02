# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson cog-language-debates: heard adds up how many words a child hears in a number of years, from the
words a day in each year, and orders says how many orders of magnitude more words a model read than a child heard.

Sources, read for this lesson:
- English Wikipedia, "Universal grammar": "Universal grammar (UG), in modern linguistics, is the theory of the innate
  biological component of the language faculty", "usually credited to Noam Chomsky"; "one famous poverty of the
  stimulus argument concerns the acquisition of yes-no questions in English."; "children only make mistakes compatible
  with rules targeting hierarchical structure even though the examples which they encounter could have been generated
  by a simpler rule that targets linear order."; the argument concludes that "children are born knowing that
  grammatical rules involve hierarchical structure, even though they have to figure out what those rules are."; "The
  theory of universal grammar remains a subject of debate among linguists." The page cites Crain and Nakayama,
  "Structure dependence in grammar formation", Language 63(3) (1987), pp. 522-543. The page gives no example
  sentences; "The man who is tall is happy." and its two questions are the lesson's own.
- English Wikipedia, "Poverty of the stimulus": the claim "that children are not exposed to rich enough data within
  their linguistic environments" to acquire every feature of their language without innate biases for language;
  Chomsky used the term in Rules and Representations (1980); "The empirical basis of poverty of the stimulus arguments
  has been challenged by Geoffrey Pullum and others."; "some recurrent neural network architectures are able to learn
  hierarchical structure without an explicit constraint."
- English Wikipedia, "Critical period hypothesis": the hypothesis "that claims a person can achieve native-like fluency
  in a language only before a certain age"; first proposed by Wilder Penfield and Lamar Roberts (1959); "was
  popularized by Eric Lenneberg in 1967 with Biological Foundations of Language."; "Lenneberg (1967) asserts that if no
  language is learned by puberty, it cannot be learned in a normal, functional sense."; "adult second-language learners
  nearly always retain an immediately identifiable foreign accent".
- MIT News, "Cognitive scientists define critical period for learning language" (May 1, 2018), on Joshua Hartshorne,
  Josh Tenenbaum and Steven Pinker in Cognition: "669,498 people" took "the 10-minute quiz", "Which English?", shared on
  Facebook; "grammar-learning ability remains strong until age 17 or 18, at which point it drops."; "If you want to have
  native-like knowledge of English grammar you should start by about 10 years old."; "Still unknown is what causes the
  critical period to end around age 18."; "It's possible that there's a biological change. It's also possible that
  it's something social or cultural."
- Alex Warstadt and colleagues, "BLiMP: The Benchmark of Linguistic Minimal Pairs for English" (arXiv 1912.00582,
  TACL 2020): "BLiMP consists of 67 individual datasets, each containing 1,000 minimal pairs"; "We evaluate whether the
  LM assigns a higher probability to the acceptable sentence in each minimal pair"; the pair "The cats annoy Tim." and
  "*The cats annoys Tim."; GPT-2 "performs 8 points below humans overall".
- Alex Warstadt and colleagues, "Call for Papers - The BabyLM Challenge: Sample-efficient pretraining on a
  developmentally plausible corpus" (arXiv 2301.11796, 2023): "Children are exposed to 2M-7M words per year (Gilkerson
  et al., 2017)."; "Choosing the beginning of adolescence (age 12) as a cutoff, the dataset should be between 24M-84M
  words."; two tracks of "(~10M words vs. ~100M words)"; "Modern Language Models are trained on data multiple orders of
  magnitude larger than the amount available to a typical human child."
- Michael C. Frank, "Bridging the data gap between children and large language models", Trends in Cognitive Sciences,
  Vol. 27, No. 11 (2023), pp. 990-992, doi 10.1016/j.tics.2023.08.007: "GPT-3 was trained on 5 x 10^11 tokens";
  "Training datasets are typically measured in tokens, a metric that includes words but also punctuation."; "there is a
  difference of up to five orders of magnitude in language input between LLMs and human children".
- Qwen3 Technical Report (2025): Qwen3 was pretrained on about 36 trillion tokens, as in the lesson
  llm-same-on-open-model.
- English Wikipedia, "Linguistic relativity": "Linguistic relativity asserts that language influences worldview or
  cognition."; the strong version, linguistic determinism, "has fallen out of acceptance by contemporary linguists";
  "research has produced positive empirical evidence supporting a weaker version of linguistic relativity"; Guugu
  Yimithirr "only uses absolute directions when describing spatial relations".
- Jonathan Winawer, Nathan Witthoft, Michael C. Frank, Lisa Wu, Alex R. Wade and Lera Boroditsky, "Russian blues reveal
  effects of language on color discrimination", PNAS, Vol. 104, No. 19 (2007), pp. 7780-7785, doi
  10.1073/pnas.0701644104: "Unlike English, Russian makes an obligatory distinction between lighter blues ("goluboy")
  and darker blues ("siniy")."; 26 native Russian and 24 native English speakers; which of two squares "was
  perceptually identical to the square on top"; "Russian speakers showed a category advantage when tested without
  interference, whereas English speakers did not."; "English speakers tested on the identical stimuli did not show a
  category advantage in any of the conditions."; "this category advantage was eliminated by a verbal, but not a
  spatial, dual task."

The words a day in each year of the lesson's child are made up for this lesson, chosen so that ten years fall inside
the range of 2 to 7 million words a year. Tokens and words are not the same unit; the lesson compares them only in
orders of magnitude. Every value a learner's code gives back is shown through html.escape."""
import ast
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "cog-language-debates"
LANGS = ("en", "nl")
# ======== the course's data and functions =================================================================================


class Named(list):
    """A list that shows itself by its name, as the check writes the call: heard(STEADY)."""

    def __init__(self, name: str, items: list):
        super().__init__(items)
        self.name = name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return Named(self.name, list(self))


class Amount(int):
    """A whole number that shows itself by its name, as the check writes the call: orders(CHILD, QWEN3)."""

    def __new__(cls, name: str, value: int):
        out = super().__new__(cls, value)
        out.name = name
        return out

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self


# Made up for this lesson: how many words a day the lesson's child hears in each year, from birth to age 10. Ten years
# give 45,260,000 words, inside the 20 to 70 million that 2 to 7 million words a year would give.
PER_DAY = Named("PER_DAY", [5000, 8000, 10000, 12000, 13000, 14000, 15000, 15000, 16000, 16000])
STEADY = Named("STEADY", [10000] * 10)   # a child who hears 10,000 words every day for ten years


def heard(per_day):
    """The words a child hears in all the years of per_day together, from the words a day in each year."""
    total = 0
    for words in per_day:
        total = total + 365 * words
    return total


def orders(child, model):
    """How many orders of magnitude more words or tokens the model read than the child heard."""
    ratio = model / child
    return math.log10(ratio)


CHILD = Amount("CHILD", heard(PER_DAY))          # 45,260,000 words by age 10
BABYLM = Amount("BABYLM", 100_000_000)           # the larger BabyLM track: about 100 million words
GPT3 = Amount("GPT3", 5 * 10 ** 11)              # GPT-3: 5 x 10^11 tokens (Frank, 2023)
QWEN3 = Amount("QWEN3", 36 * 10 ** 12)           # Qwen3: about 36 trillion tokens (Qwen3 Technical Report)
MODELS = {"BabyLM": BABYLM, "GPT-3": GPT3, "Qwen3": QWEN3}
LOW, HIGH = 2_000_000, 7_000_000                 # words a child hears in a year (BabyLM, after Gilkerson et al., 2017)


def numbers() -> dict:
    """The numbers the lesson's text names, for the test."""
    return {
        "child": heard(PER_DAY),
        "steady": heard(STEADY),
        "range": (10 * LOW, 10 * HIGH),
        "orders": {name: round(orders(CHILD, model), 2) for name, model in MODELS.items()},
        "times": {name: round(model / CHILD) for name, model in MODELS.items()},
        "example": (365 * 10000, round(GPT3 / (365 * 10000), 1), round(math.log10(GPT3 / (365 * 10000)), 3)),
        "guess": (round(QWEN3 / (10 * HIGH)), round(QWEN3 / (10 * LOW))),
    }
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


IDEA_TEXT = {
    "en": {
        "rows": [("a child, to age 10", "20 to 70 million words"), ("BabyLM dataset", "100 million words"),
                 ("GPT-3", "500 billion tokens"), ("Qwen3", "36 trillion tokens")],
        "ticks": ["1 million", "100 million", "10 billion", "1 trillion", "100 trillion"],
        "axis": "words or tokens, on a log scale",
        "alt": "Words or tokens on a log scale. A child hears 20 to 70 million words by age 10; the BabyLM dataset has "
               "100 million words; GPT-3 read 500 billion tokens and Qwen3 about 36 trillion, five to six steps of 10 "
               "beyond the child.",
    },
    "nl": {
        "rows": [("een kind, tot 10 jaar", "20 tot 70 miljoen woorden"), ("BabyLM-dataset", "100 miljoen woorden"),
                 ("GPT-3", "500 miljard tokens"), ("Qwen3", "36 biljoen tokens")],
        "ticks": ["1 miljoen", "100 miljoen", "10 miljard", "1 biljoen", "100 biljoen"],
        "axis": "woorden of tokens, op een logaritmische schaal",
        "alt": "Woorden of tokens op een logaritmische schaal. Een kind hoort tot het tiende jaar 20 tot 70 miljoen "
               "woorden; de BabyLM-dataset heeft 100 miljoen woorden; GPT-3 las 500 miljard tokens en Qwen3 ongeveer "
               "36 biljoen, vijf tot zes stappen van 10 voorbij het kind.",
    },
}

_LX0, _LX1, _LD0, _LD1 = 114.0, 300.0, 6, 14   # the log axis: where 10^6 and 10^14 are


def _lx(v: float) -> float:
    return _LX0 + (_LX1 - _LX0) * (math.log10(v) - _LD0) / (_LD1 - _LD0)


def idea_picture(lang: str) -> str:
    """How many words a child hears and how many tokens models read, on a log scale, in ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)", "var(--ea-line)"
    parts = []
    for d in range(_LD0, _LD1 + 1):
        x = _LX0 + (_LX1 - _LX0) * (d - _LD0) / (_LD1 - _LD0)
        parts.append(_line(x, 6, x, 98, line, 0.8))
        if d % 2 == 0:
            parts.append(_t(x, 110, w["ticks"][(d - _LD0) // 2], 6.5, 400, ink2, "middle"))
    parts.append(_t((_LX0 + _LX1) / 2, 122, w["axis"], 7, 400, ink2, "middle"))
    for r, (name, amount) in enumerate(w["rows"]):
        y = 20 + r * 23
        parts.append(_t(_LX0 - 6, y - 1, name, 8, 600, ink, "end"))
        parts.append(_t(_LX0 - 6, y + 8, amount, 6.5, 400, ink2, "end"))
        if r == 0:
            x1, x2 = _lx(10 * LOW), _lx(10 * HIGH)
            parts.append(_rect(_LX0, y - 5, x1 - _LX0, 9, "var(--ea-line)", "none", "", 1))
            parts.append(_rect(x1, y - 5, x2 - x1, 9, ink3, "none", "", 1))
            continue
        value = (BABYLM, GPT3, QWEN3)[r - 1]
        parts.append(_rect(_LX0, y - 5, _lx(value) - _LX0, 9, ink2, "none", "", 1))
    return _svg(128, w["alt"], parts)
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
        "heard": {
            "title": "Your heard() year by year",
            "intro": "Each bar is what your `heard` gives for the first years of the made-up `PER_DAY`: the words the lesson's child has heard by that age, in millions.",
            "none": "Once your `heard` gives back a number for the first years of `PER_DAY`, the bars appear here.",
            "right": "Right: about 45 million words by age 10, inside the 20 to 70 million of 2 to 7 million words a year. Each year adds more than the year before. How many times as many tokens did Qwen3 read?",
            "off": "Some bars differ from the course's, drawn dashed. Does each year add 365 times the words a day of that year?",
            "age": "age",
            "million": "{n} million",
        },
        "orders": {
            "title": "Your orders() for three amounts",
            "intro": "Each bar is what your `orders` gives with `CHILD`, the 45,260,000 words the lesson's child hears by age 10, and what was read for the model or dataset of the row: the gap in steps of 10.",
            "none": "Once your `orders` gives back a number for each row, the bars appear here.",
            "right": "Right: BabyLM's 100 million words are less than half a step of 10 above the child; GPT-3 read about 4 steps more, and Qwen3 almost 6: about 795,000 times as much. What does a model that learns grammar from so much text say about a child?",
            "off": "Some bars differ from the course's, drawn dashed. Is your answer the log with base 10 of `ratio`?",
            "axis": "orders of magnitude: steps of 10",
        },
        "alt_heard": "Your heard by age: {rows}",
        "alt_orders": "Your orders for each row: {rows}",
        "alt_row": "{label}: {value}",
    },
    "nl": {
        "heard": {
            "title": "Je heard() jaar voor jaar",
            "intro": "Elke staaf is wat je `heard` teruggeeft voor de eerste jaren van de verzonnen `PER_DAY`: het aantal woorden dat het kind van de les op een leeftijd gehoord heeft, in miljoenen.",
            "none": "Zodra je `heard` een getal teruggeeft voor de eerste jaren van `PER_DAY`, verschijnen hier de staven.",
            "right": "Goed: ongeveer 45 miljoen woorden tot het tiende jaar, binnen de 20 tot 70 miljoen van 2 tot 7 miljoen woorden per jaar. Elk jaar komen er meer woorden bij dan een jaar eerder. Hoeveel keer zoveel tokens las Qwen3?",
            "off": "Sommige staven wijken af van de course; de course staat gestippeld. Komt er elk jaar 365 keer het aantal woorden per dag van dat jaar bij?",
            "age": "leeftijd",
            "million": "{n} miljoen",
        },
        "orders": {
            "title": "Je orders() voor drie hoeveelheden",
            "intro": "Elke staaf is wat je `orders` teruggeeft met `CHILD`, de 45.260.000 woorden van het kind van de les tot het tiende jaar, en wat er gelezen is voor het model of de dataset van de rij: het verschil in stappen van 10.",
            "none": "Zodra je `orders` voor elke rij een getal teruggeeft, verschijnen hier de staven.",
            "right": "Goed: de 100 miljoen woorden van BabyLM liggen minder dan een halve stap van 10 boven het kind; GPT-3 las ongeveer 4 stappen meer, en Qwen3 bijna 6: ongeveer 795.000 keer zoveel. Wat zegt een model dat grammatica leert uit zoveel tekst over een kind?",
            "off": "Sommige staven wijken af van de course; de course staat gestippeld. Is je antwoord de log met grondtal 10 van `ratio`?",
            "axis": "ordes van grootte: stappen van 10",
        },
        "alt_heard": "Je heard per leeftijd: {rows}",
        "alt_orders": "Je orders per rij: {rows}",
        "alt_row": "{label}: {value}",
    },
}


def _num(v: float, digits: int, lang: str) -> str:
    """A number with the given digits after the point, with a decimal comma in Dutch."""
    text_ = f"{v:.{digits}f}"
    return text_.replace(".", ",") if lang == "nl" else text_


def _short(v: float, lang: str) -> str:
    """A value for a label beside a bar: a whole number as it is, a large one as a power of 10, else 2 decimals."""
    if abs(v) >= 100:
        return f"{v:.0e}".replace("e+0", "e").replace("e+", "e")
    if type(v) is int:
        return str(v)
    return _num(v, 2, lang)


def _is_number(v) -> bool:
    return type(v) in (int, float) and math.isfinite(v)


def _same(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)


def heard_svg(got: list, lang: str) -> tuple:
    """A bar per age with the learner's heard, and the course's dashed where it differs; True when one differs."""
    w, words_ = YOURS_TEXT[lang]["heard"], YOURS_TEXT[lang]
    ink2, line = "var(--ea-ink-2)", "var(--ea-line)"
    want = [heard(PER_DAY[:k]) for k in range(1, len(PER_DAY) + 1)]
    top = sorted([abs(v) for v in got] + want)[-1] or 1
    y0, h, x0, step = 104.0, 84.0, 40.0, 27.0
    parts, rows, off = [_line(x0 - 4, y0, x0 + step * len(want), y0, line, 1)], [], False
    for k, (g, c) in enumerate(zip(got, want)):
        x = x0 + step * k
        bar = abs(g) / top * h
        parts.append(_rect(x, y0 - bar if g >= 0 else y0, 18, bar, "var(--ea-pred)", "none", "", 1))
        if not _same(g, c):
            off = True
            parts.append(_rect(x, y0 - c / top * h, 18, c / top * h, "none", "var(--ea-ink-3)", "2 1.5", 1))
        parts.append(_t(x + 9, y0 + 10, str(k + 1), 7.5, 400, ink2, "middle"))
        rows.append(words_["alt_row"].format(label=f'{w["age"]} {k + 1}', value=_num(g / 1e6, 2, lang)))
    parts.append(_t(x0 - 8, y0 + 10, w["age"], 7, 400, ink2, "end"))
    last = got[-1]
    parts.append(_t(x0 + step * (len(want) - 1) + 18, 10, w["million"].format(n=_num(last / 1e6, 1, lang)), 8, 700,
                    "var(--ea-loss-text)" if off else "var(--ea-pred)", "end"))
    return _svg(120, words_["alt_heard"].format(rows="; ".join(rows)), parts), off


def heard_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["heard"]
    fn = _fn(seen)

    def run_():
        out = [fn(list(PER_DAY[:k])) for k in range(1, len(PER_DAY) + 1)]
        if not all(_is_number(v) for v in out):
            raise ValueError("not a number")
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = heard_svg(got, lang)
    note = _note(w["right"]) if not off else _note(w["off"], _LOSS_UI)
    return yours.figure(w["title"], _note(w["intro"]) + svg + note, alt=w["title"])


def orders_svg(got: list, lang: str) -> tuple:
    """A bar per row with the learner's orders, and the course's dashed where it differs; True when one differs."""
    w, words_ = YOURS_TEXT[lang]["orders"], YOURS_TEXT[lang]
    ink, ink2, line = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-line)"
    want = [orders(CHILD, model) for model in MODELS.values()]
    lo = -7 if sorted(got)[0] < 0 else 0
    x0, x1 = 70.0, 300.0

    def xs(v: float) -> float:
        v = sorted([lo, v, 7])[1]   # a value beyond the axis stops at its end
        return x0 + (x1 - x0) * (v - lo) / (7 - lo)

    parts, rows, off = [], [], False
    for d in range(lo, 8):
        parts.append(_line(xs(d), 6, xs(d), 74, line, 0.8))
        parts.append(_t(xs(d), 84, str(d), 7, 400, ink2, "middle"))
    parts.append(_t((x0 + x1) / 2, 96, w["axis"], 7, 400, ink2, "middle"))
    for r, (name, g, c) in enumerate(zip(MODELS, got, want)):
        y = 20 + r * 22
        parts.append(_t(x0 - 6, y + 3, name, 8, 600, ink, "end"))
        a, b = sorted([xs(0), xs(g)])
        parts.append(_rect(a, y - 5, b - a, 10, "var(--ea-pred)", "none", "", 1))
        differs = not _same(g, c)
        off = off or differs
        if differs:
            parts.append(_rect(xs(0), y - 5, xs(c) - xs(0), 10, "none", "var(--ea-ink-3)", "2 1.5", 1))
        label = _short(g, lang)
        end = sorted([xs(g), xs(c)])[-1] if differs else xs(g)
        parts.append(_t(end + 4, y + 3, label, 7.5, 700, "var(--ea-loss-text)" if differs else "var(--ea-pred)"))
        rows.append(words_["alt_row"].format(label=name, value=label))
    return _svg(102, words_["alt_orders"].format(rows="; ".join(rows)), parts), off


def orders_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["orders"]
    fn = _fn(seen)

    def run_():
        out = [fn(CHILD, model) for model in MODELS.values()]
        if not all(_is_number(v) for v in out):
            raise ValueError("not a number")
        return out

    got = _STOPPED if fn is None else _call(run_)
    if type(got) is not list:
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    svg, off = orders_svg(got, lang)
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

# exercise 1: heard
_H_HEAD = ("def heard(per_day):\n"
           "    total = 0\n"
           "    for words in per_day:\n")


def _hg(fill: str) -> str:
    return _H_HEAD + f"        total = total + {fill}\n    return total\n"


_H_START = _hg("...")
_H = _hg("365 * words")
_H_DAY = _hg("words")
_H_WEEK = _hg("7 * words")
_H_AGAIN = _hg("365 * words * len(per_day)")
_H_FIRST = _hg("365 * per_day[0]")

# exercise 2: orders
_O_HEAD = ("import math\n"
           "\n"
           "\n"
           "def orders(child, model):\n"
           "    ratio = model / child\n")


def _og(fill: str) -> str:
    return _O_HEAD + f"    return {fill}\n"


_O_START = _og("...")
_O = _og("math.log10(ratio)")
_O_PLAIN = _og("ratio")
_O_NATURAL = _og("math.log(ratio)")
_O_FLIP = _og("math.log10(1 / ratio)")
_O_ROUND = _og("round(math.log10(ratio), 1)")

EXERCISES = {
    "heard": FunctionBox(
        name="heard",
        function="heard",
        start=_H_START,
        solution=_H,
        names={"PER_DAY": PER_DAY, "STEADY": STEADY},
        visible=[(STEADY,), ([20000, 20000],), ([7000],)],
        hidden=[(PER_DAY,), ([],), ([3000, 9000],), ([0, 10000],), ([5479.5],)],
        python_values=True,
        first=[_DOTS],
        picture=heard_picture,
        mistakes=[
            Mistake("day", wrong=_H_DAY,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the words of a single day for each year. How many days does a year have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt voor elk jaar de woorden van één dag op. Hoeveel dagen heeft een jaar?"),
            Mistake("week", wrong=_H_WEEK,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function adds the words of one week for each year. How many days does a year have?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie telt voor elk jaar de woorden van één week op. Hoeveel dagen heeft een jaar?"),
            Mistake("again", wrong=_H_AGAIN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function multiplies each year by the number of years as well, and the loop already goes through every year once. What does one year add?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie vermenigvuldigt elk jaar ook met het aantal jaren, en de loop gaat al één keer door elk jaar. Wat voegt één jaar toe?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the words a child hears in the year of `words`.",
                      "nl": "Vervang de `...` door het aantal woorden dat een kind in het jaar van `words` hoort."},
            "arguments": {"en": "The check calls `{call}`, with a list of words a day, one number per year, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(per_day)`?",
                          "nl": "De check roept `{call}` aan, met een lijst woorden per dag, één getal per jaar, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(per_day)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Does each year add 365 times its words a day?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Komt er elk jaar 365 keer het aantal woorden per dag bij?"},
            "almost": {"en": "Right for the cases the check shows first, where the child hears the same number of words a day every year. But `{call}` gives `{got}`, and it should give `{want}`. Does your function use the words a day of each year?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin het kind elk jaar evenveel woorden per dag hoort. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Gebruikt je functie de woorden per dag van elk jaar?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met `return total`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many words has the lesson's child heard by age 10?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel woorden heeft het kind van de les tot het tiende jaar gehoord?"},
        },
    ),
    "orders": FunctionBox(
        name="orders",
        function="orders",
        start=_O_START,
        solution=_O,
        names={"CHILD": CHILD, "BABYLM": BABYLM, "GPT3": GPT3, "QWEN3": QWEN3},
        visible=[(1000000, 1000000000), (10, 1000000), (100, 100)],
        hidden=[(CHILD, QWEN3), (CHILD, GPT3), (CHILD, BABYLM), (QWEN3, CHILD), (2, 5)],
        python_values=True,
        first=[_DOTS],
        picture=orders_picture,
        mistakes=[
            Mistake("plain", wrong=_O_PLAIN,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function gives how many times as much, not how many steps of 10 that is. Which function turns a factor of 1,000 into 3?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie geeft hoeveel keer zoveel, niet hoeveel stappen van 10 dat zijn. Welke functie maakt van een factor 1.000 een 3?"),
            Mistake("natural", wrong=_O_NATURAL,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function takes the natural log, with base e, so it counts steps of about 2.7. Which log counts steps of 10?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt de natuurlijke log, met grondtal e, en telt dus stappen van ongeveer 2,7. Welke log telt stappen van 10?"),
            Mistake("flip", wrong=_O_FLIP,
                    en="`{call}` gives `{got}`, and it should give `{want}`: your function takes the log of what the child heard divided by what the model read, so a model that read more comes out below 0. Which of the two goes above the line?",
                    nl="`{call}` geeft `{got}`, en het moet `{want}` zijn: je functie neemt de log van wat het kind hoorde gedeeld door wat het model las, dus komt een model dat meer las onder 0 uit. Welke van de twee komt boven de streep?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the number of steps of 10 in `ratio`.",
                      "nl": "Vervang de `...` door het aantal stappen van 10 in `ratio`."},
            "arguments": {"en": "The check calls `{call}`, with what a child heard and what a model read, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(child, model)`?",
                          "nl": "De check roept `{call}` aan, met wat een kind hoorde en wat een model las, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(child, model)` houden?"},
            "wrong": {"en": "`{call}` gives `{got}`, and it should give `{want}`. Is your answer the log with base 10 of `ratio`?",
                      "nl": "`{call}` geeft `{got}`, en het moet `{want}` zijn. Is je antwoord de log met grondtal 10 van `ratio`?"},
            "almost": {"en": "Right for the cases the check shows first, where the model read exactly 1, 1,000 or 100,000 times as much. But `{call}` gives `{got}`, and it should give `{want}`. Does your function give the steps of 10 without rounding them?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, waarin het model precies 1, 1.000 of 100.000 keer zoveel las. Maar `{call}` geeft `{got}`, en het moet `{want}` zijn. Geeft je functie de stappen van 10 zonder de stappen af te ronden?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with a `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt de functie nog met een regel met `return`?"},
            "correct": {"en": "Right in all {n} cases. In the picture: how many steps of 10 lie between the lesson's child and Qwen3?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel stappen van 10 liggen er tussen het kind van de les en Qwen3?"},
        },
    ),
}

# The lesson is done when these are correct. "relativity" is the choice question at the end.
REQUIRED = ["heard", "orders", "relativity"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("heard", _H_START, "empty", None),
    ("heard", "", "empty", None),
    ("heard", _H, "correct", None),
    ("heard", _hg("words * 365"), "correct", None),
    ("heard", _hg("365.0 * words"), "correct", None),
    ("heard", _H_DAY, "wrong", "day"),
    ("heard", _H_WEEK, "wrong", "week"),
    ("heard", _H_AGAIN, "wrong", "again"),
    ("heard", _H_FIRST, "almost", None),
    ("heard", _hg("365 + words"), "wrong", None),
    ("heard", _hg("365 * word"), "error", None),
    ("heard", _H.replace("def heard(per_day):", "def heard():"), "error", "arguments"),
    ("heard", _H.replace("    return total\n", "    if total < 0:\n        return total\n"), "wrong", "unreached"),
    ("heard", _H.replace("    return total\n", "    result = total\n"), "wrong", "no-return"),
    ("heard", _H.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("heard", _H.replace("    return total\n", "    extra = ...\n    return total\n"), "wrong", "dots-left"),
    ("heard", "x = 1\n", "wrong", "no-function"),
    ("orders", _O_START, "empty", None),
    ("orders", "", "empty", None),
    ("orders", _O, "correct", None),
    ("orders", _og("math.log10(model) - math.log10(child)"), "correct", None),
    ("orders", _og("math.log(ratio) / math.log(10)"), "correct", None),
    ("orders", _O_PLAIN, "wrong", "plain"),
    ("orders", _O_NATURAL, "wrong", "natural"),
    ("orders", _O_FLIP, "wrong", "flip"),
    ("orders", _O_ROUND, "almost", None),
    ("orders", _og("ratio / 10"), "wrong", None),
    ("orders", _og("math.log10(ration)"), "error", None),
    ("orders", _O.replace("def orders(child, model):", "def orders(child):"), "error", "arguments"),
    ("orders", _O.replace("    return math.log10(ratio)\n", "    if ratio < 0:\n        return math.log10(ratio)\n"), "wrong", "unreached"),
    ("orders", _O.replace("    return math.log10(ratio)\n", "    result = math.log10(ratio)\n"), "wrong", "no-return"),
    ("orders", _O.replace("    return math.log10(ratio)\n", "    print(math.log10(ratio))\n"), "wrong", "prints"),
    ("orders", _O.replace("    return math.log10(ratio)\n", "    extra = ...\n    return math.log10(ratio)\n"), "wrong", "dots-left"),
    ("orders", "x = 1\n", "wrong", "no-function"),
]
