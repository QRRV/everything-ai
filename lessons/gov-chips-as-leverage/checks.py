# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""Checks of the lesson gov-chips-as-leverage: training_flop estimates the training compute of a model from its GPU
hours and the rate a GPU reaches; above gives the models whose training compute is greater than a threshold;
rules_crossed gives the rules whose threshold a training crosses.

Sources, read on 3 December 2026.
- Regulation (EU) 2024/1689, the AI Act, Article 51, https://artificialintelligenceact.eu/article/51/: by 51(2), a
  general-purpose AI model is presumed to have high impact capabilities "when the cumulative amount of computation used
  for its training measured in floating point operations is greater than 10²⁵"; by 51(3), "The Commission shall adopt
  delegated acts in accordance with Article 97 to amend the thresholds"; by 51(1)(b), the Commission can also designate
  a model. The rules for general-purpose AI models apply from 2 August 2025 (Article 113, as in the lesson
  law-ai-act-origins).
- California, SB 53, the Transparency in Frontier Artificial Intelligence Act, signed on 29 September 2025, in effect
  from 1 January 2026 (Davis Wright Tremaine, 2 October 2025: "The bill will become effective January 1, 2026."; Future
  of Privacy Forum, https://fpf.org/blog/californias-sb-53-the-first-frontier-ai-law-explained/). Business and
  Professions Code 22757.11, https://codes.findlaw.com/ca/business-and-professions-code/bpc-sect-22757-11.html: (i)(1) a
  frontier model is a foundation model "trained using a quantity of computing power greater than 10²⁶ integer or
  floating-point operations"; (i)(2) the computing counts "computing for the original training run" and "any subsequent
  fine-tuning, reinforcement learning, or other material modifications"; (j) a large frontier developer has annual gross
  revenues "in excess of five hundred million dollars" in the preceding calendar year. Brookings (23 December 2025): the
  10²⁶ "mirrors the 2023 Executive Order on AI".
- Executive Order 14110 of 30 October 2023: companies that train models above 10²⁶ operations notify the government
  (Heim and Koessler, below); revoked by Executive Order 14148 of 20 January 2025, section 2(ggg),
  https://www.presidency.ucsb.edu/documents/executive-order-14148-initial-rescissions-harmful-executive-orders-and-actions.
- Girish Sastry, Lennart Heim, Haydn Belfield, Markus Anderljung, Miles Brundage and 14 others, Computing Power and the
  Governance of Artificial Intelligence, 13 February 2024, https://arxiv.org/abs/2402.08797: "AI-relevant compute is a
  particularly effective point of intervention: it is detectable, excludable, and quantifiable, and is produced via an
  extremely concentrated supply chain."
- Lennart Heim and Leonie Koessler, Training Compute Thresholds: Features and Functions in AI Regulation, 2024,
  https://arxiv.org/abs/2405.10799: "training compute currently is the most suitable metric to identify GPAI models that
  deserve regulatory oversight"; a threshold serves as an initial filter, after which a closer look follows.
- The Llama team at Meta, The Llama 3 Herd of Models, 2024, https://arxiv.org/abs/2407.21783: "our flagship language
  model was pre-trained using 3.8×10²⁵ FLOPs", "405B trainable parameters on 15.6T text tokens". The model card of Llama
  3.1, https://huggingface.co/meta-llama/Llama-3.1-405B: H100-80GB, 1.46M GPU hours for 8B, 7.0M for 70B, 30.84M for
  405B. 3.8×10²⁵ / (30.84M × 3600) gives 3.42×10¹⁴ FLOP/s per GPU: the rate Meta reached, worked out by the course.
- DeepSeek-AI, DeepSeek-V3 Technical Report, 2024, table 1: 2,664K H800 GPU hours of pretraining, 119K for longer texts
  and 5K of post-training, as in the lesson sys-why-training-costs-millions.
- Brown et al. (2020), Language Models are Few-Shot Learners, table D.1, OpenAI's own estimates: BERT-Large 5.33×10²⁰,
  T5-11B 3.30×10²², GPT-3 175B 3.14×10²³ FLOPs, as in the lesson sys-moores-law; there too Epoch AI's growth of the
  largest trainings, 5.3 times a year from 2010 to May 2024.
- Epoch AI, Models over 10²⁵ FLOP, updated 6 June 2025, https://epoch.ai/data-insights/models-over-1e25-flop: "As of
  June 2025, we have identified over 30 publicly announced AI models from 12 different AI developers"; GPT-4, released in
  March 2023, is the earliest model at that scale.
- ASML, press release on the results of 2025, 28 January 2026: "headquartered in Veldhoven, the Netherlands"; more than
  44,000 employees (FTE); net sales of 32.7 billion euros in 2025. ASML, EUV lithography systems,
  https://www.asml.com/en/products/euv-lithography-systems: "The technology, which is unique to ASML, prints microchips
  using light with a wavelength of just 13.5 nm"; "only ASML – with our partners and suppliers – continued work toward a
  viable system."; EUV makes "mass production of the world's most advanced microchips possible"; "EUV systems are used to
  print the most intricate layers on a chip, with the rest of the layers printed using various DUV systems." ASML,
  Light and lasers, https://www.asml.com/en/technology/lithography-principles/light-and-lasers: DUV with 248 nm (KrF)
  and 193 nm (ArF).

The estimates of the course take one rate for every GPU; the rate of a real training depends on the chip, the number
format and the software. Not legal advice. The pictures show the learner's numbers and names with html.escape.
"""
import ast
import copy
import html
import math

from everything_ai import check, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gov-chips-as-leverage"
LANGS = ("en", "nl")

RATE = 3.42e14   # FLOP/s per H100 GPU: Meta's 3.8×10²⁵ FLOPs over 30.84 million GPU hours, worked out by the course
DEEPSEEK = [2664000, 119000, 5000]   # H800 GPU hours of DeepSeek-V3: pretraining, longer texts, post-training
HOURS = {"Llama 3.1 8B": [1460000], "DeepSeek-V3": DEEPSEEK, "Llama 3.1 70B": [7000000],
         "Llama 3.1 405B": [30840000]}   # the GPU hours the makers published, for the estimates of the course
PUBLISHED = {"BERT-Large": 5.33e20, "T5-11B": 3.30e22, "GPT-3 175B": 3.14e23}   # OpenAI's own estimates, table D.1
META_FLOP = 3.8e25   # what Meta reports for Llama 3.1 405B
RULES = {"AI Act": 1e25, "SB 53": 1e26}   # the thresholds of two rules, in FLOP, as they stood on 3 December 2026


def training_flop(parts, rate):
    total = 0
    for hours in parts:
        total = total + hours * 3600 * rate
    return total


def above(models, threshold):
    names = set()
    for name, flop in models.items():
        if flop > threshold:
            names.add(name)
    return names


def rules_crossed(flop, rules):
    names = []
    for name, threshold in rules.items():
        if flop > threshold:
            names = names + [name]
    return names


# the training compute of seven models in FLOP, from the least to the most: three published by OpenAI, four estimated
# by the course from GPU hours with RATE
MODELS = dict(PUBLISHED) | {name: training_flop(parts, RATE) for name, parts in HOURS.items()}


def numbers() -> dict:
    """The numbers and names the text uses, worked out from the lists."""
    return {
        "rate": META_FLOP / (HOURS["Llama 3.1 405B"][0] * 3600),
        "estimates": {name: training_flop(parts, RATE) for name, parts in HOURS.items()},
        "above": {t: sorted(above(MODELS, t)) for t in (1e23, 1e24, 1e25, 1e26)},
        "crossed": {name: rules_crossed(flop, RULES) for name, flop in MODELS.items()},
        "ten_times": rules_crossed(10 * MODELS["Llama 3.1 405B"], RULES),
    }
# ======== the pictures ====================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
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


# ======== the picture of the idea =====================================================================================

IDEA_TEXT = {
    "en": {
        "title": "Training compute and two lines",
        "caption": "Seven trainings against the thresholds of two rules",
        "axis": "training compute in FLOP, log scale",
        "note": "≈ estimate of the course, from GPU hours and C.RATE",
        "alt": "Bars on a log scale for the training compute of seven models: BERT-Large, 5.3 × 10²⁰ FLOP; T5-11B, "
               "3.3 × 10²²; GPT-3 175B, 3.1 × 10²³; and the estimates of the course for Llama 3.1 8B, 1.8 × 10²⁴; "
               "DeepSeek-V3, 3.4 × 10²⁴; Llama 3.1 70B, 8.6 × 10²⁴; and Llama 3.1 405B, 3.8 × 10²⁵. A dashed line "
               "marks the 10²⁵ of the AI Act, which only Llama 3.1 405B crosses, and a second one the 10²⁶ of SB 53, "
               "which none of them crosses.",
    },
    "nl": {
        "title": "Trainingscompute en twee grenzen",
        "caption": "Zeven trainingen tegen de grenzen van twee regels",
        "axis": "trainingscompute in FLOP, logaritmische schaal",
        "note": "≈ schatting van de course, uit GPU-uren en C.RATE",
        "alt": "Balken op een logaritmische schaal voor de trainingscompute van zeven modellen: BERT-Large, 5,3 × 10²⁰ "
               "FLOP; T5-11B, 3,3 × 10²²; GPT-3 175B, 3,1 × 10²³; en de schattingen van de course voor Llama 3.1 8B, "
               "1,8 × 10²⁴; DeepSeek-V3, 3,4 × 10²⁴; Llama 3.1 70B, 8,6 × 10²⁴; en Llama 3.1 405B, 3,8 × 10²⁵. Een "
               "streepjeslijn markeert de 10²⁵ van de AI Act, alleen overschreden door Llama 3.1 405B, en een tweede "
               "lijn de 10²⁶ van SB 53, door geen enkel model overschreden.",
    },
}

_SUPER = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
_LX0, _LW, _LLO, _LHI = 140.0, 182.0, 20, 27   # the log scale: left side, width, and its first and last power of 10


def _power(v: float, lang: str) -> str:
    """A number as a power of 10, such as 3.8 × 10²⁵, with a decimal comma in Dutch."""
    mantissa, exponent = f"{v:.1e}".split("e")
    head = "10" + str(int(exponent)).translate(_SUPER)
    if mantissa == "1.0":
        return head
    return f"{mantissa.replace('.', ',') if lang == 'nl' else mantissa} × {head}"


def _x(v: float) -> float:
    """Where a number of FLOP sits on the log scale, kept on the scale."""
    if not v > 0:
        return _LX0
    return _LX0 + _LW * (min(max(math.log10(v), _LLO), _LHI) - _LLO) / (_LHI - _LLO)


def _scale(y: float, ink2: str, ink3: str) -> list:
    """The axis of the log scale at height y, with a mark and a label at every second power of 10."""
    parts = [_line(_LX0, y, _LX0 + _LW, y, ink3, 1)]
    for p in range(_LLO, _LHI + 1):
        x = _x(10.0 ** p)
        parts.append(_line(x, y, x, y + 3, ink3, 1))
        if p % 2 == 0:
            parts.append(_t(x, y + 12, "10" + str(p).translate(_SUPER), 8, 500, ink2, "middle"))
    return parts


def _rule_lines(top: float, bottom: float, ink2: str, ink3: str, labels: bool = True) -> list:
    """The dashed lines of the two rules of C.RULES, with their names above them."""
    parts = []
    for k, (name, threshold) in enumerate(RULES.items()):
        x = _x(threshold)
        parts.append(_line(x, top, x, bottom, ink3, 1, "3 2"))
        if labels:
            parts.append(_t(x - 2 if k == 0 else x + 2, top - 3, name, 8.5, 700, ink2, "end" if k == 0 else "start"))
    return parts


_IY0, _IROW = 58.0, 17.0   # the first row of the idea picture, and the height of a row


def idea_picture(lang: str) -> str:
    """A bar for each of the seven trainings of C.MODELS on a log scale of FLOP, with the dashed lines of the two rules
    of C.RULES. Ink only."""
    w = IDEA_TEXT[_lang(lang)]
    ink, ink2, ink3 = "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)"
    parts = [_t(8, 15, w["title"], 12, 700, ink), _t(8, 30, w["caption"], 10, 500, ink2)]
    bottom = _IY0 + len(MODELS) * _IROW
    parts += _rule_lines(_IY0 - 4, bottom, ink2, ink3)
    for k, (name, flop) in enumerate(MODELS.items()):
        y = _IY0 + k * _IROW
        value = ("" if name in PUBLISHED else "≈ ") + _power(flop, _lang(lang))
        parts += [_t(8, y + 9.5, name, 8.5, 500, ink2),
                  _t(_LX0 - 4, y + 9.5, value, 8.5, 700, ink, "end"),
                  _rect(_LX0, y + 2, _x(flop) - _LX0, 10, "var(--ea-inset)", ink2, rx=2)]
    parts += _scale(bottom + 2, ink2, ink3)
    parts += [_t(_LX0 + _LW / 2, bottom + 26, w["axis"], 8, 500, ink2, "middle"),
              _t(8, bottom + 40, w["note"], 8, 500, ink3)]
    return _svg(bottom + 46, w["alt"], parts)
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


# ======== the pictures of the learner's own functions ====================================================================

YOURS_TEXT = {
    "en": {
        "training_flop": {
            "title": "Your training_flop, model by model",
            "intro": "A bar for each of four trainings, on a log scale: the training compute your "
                     "`training_flop(parts, C.RATE)` gives for the GPU hours the makers published. A dashed outline: "
                     "what the course gives, where yours differs.",
            "none": "Here come the bars, once `training_flop(parts, rate)` gives back a number.",
            "right": "Right: DeepSeek-V3 took about 3.4 × 10²⁴ FLOP, and Llama 3.1 405B about 3.8 × 10²⁵, as Meta "
                     "reports. Only that one crosses the dashed line of the AI Act.",
            "off": "The bars with a dashed outline differ from what the course gives: the GPU hours of all parts, "
                   "times 3600, times the rate.",
            "elsewhere": "Right for the four trainings, but not for the other cases of the check. Does your function "
                         "use `parts` and `rate`, and not fixed numbers?",
            "seconds": "Your bars are 3600 times too short. A rate counts FLOPs per second: how many seconds are in "
                       "one hour?",
            "minutes": "Your bars are 60 times too short: you counted minutes. How many seconds are in one hour?",
            "rate": "Your numbers are GPU seconds, not FLOPs. What does each GPU do in every second?",
            "last": "Right for the trainings in one part, but DeepSeek-V3 gets only its last part, 5000 GPU hours of "
                    "post-training. Does `total` keep what it had?",
            "count": "right for {n} of 4 trainings",
        },
        "above": {
            "title": "Your above, at four thresholds",
            "intro": "A row for each model of `C.MODELS`, with its training compute, and a cell for each of four "
                     "thresholds: a filled cell when your `above(C.MODELS, threshold)` gives the model.",
            "none": "Here come the cells, once `above(models, threshold)` gives back a set of names.",
            "right": "Right: each higher threshold catches fewer models: 5 above 10²³, 4 above 10²⁴, only Llama 3.1 "
                     "405B above 10²⁵, and none above 10²⁶.",
            "off": "The cells with a dashed outline differ from what the course gives: the models with more training "
                   "compute than the threshold.",
            "elsewhere": "Right at these four thresholds, but not for the other cases of the check. What does your "
                         "function give for a model with exactly the threshold, or for a dict of its own?",
            "below": "Your cells hold the models below each threshold. Which side of the line do the rules catch?",
            "every": "Every cell of yours is filled, at every threshold. Does your condition compare `flop` with "
                     "`threshold`?",
            "fixed": "Your four columns are the same. Does your condition use `threshold`, or a fixed number?",
            "heads": ["> 10²³", "> 10²⁴", "> 10²⁵", "> 10²⁶"],
            "count": "right in {n} of 28 cells",
            "extra": "not in C.MODELS: {names}",
        },
        "rules_crossed": {
            "title": "Your rules_crossed, training by training",
            "intro": "A row for each model of `C.MODELS`, and one for a training ten times as large as Llama 3.1 "
                     "405B, with a cell for each rule of `C.RULES`: a filled cell when your "
                     "`rules_crossed(flop, C.RULES)` names the rule.",
            "none": "Here come the cells, once `rules_crossed(flop, rules)` gives back a list of names.",
            "right": "Right: of the seven, only Llama 3.1 405B falls under the AI Act, and none under SB 53. A "
                     "training ten times as large would fall under both.",
            "off": "The cells with a dashed outline differ from what the course gives: the rules whose threshold the "
                   "training crosses.",
            "elsewhere": "Right for these trainings, but not for the other cases of the check. Does your function use "
                         "`flop` and `rules`, and not fixed names?",
            "last": "Right for most rows, but the largest training gets only SB 53, the last rule it crosses. Does "
                    "`names` keep the names it had?",
            "below": "Your cells hold the rules a training stays below. Which rules apply to a training?",
            "heads": ["AI Act", "SB 53"],
            "ten": "Llama 405B × 10",
            "count": "right in {n} of 16 cells",
            "extra": "not in C.RULES: {names}",
        },
        "yours": {"training_flop": "yours: training_flop", "above": "yours: above",
                  "rules_crossed": "yours: rules_crossed"},
        "alt": {"training_flop": "Your training_flop for four trainings: {rows}.",
                "above": "Your above at four thresholds: {rows}.",
                "rules_crossed": "Your rules_crossed, training by training: {rows}."},
    },
    "nl": {
        "training_flop": {
            "title": "Je training_flop, model voor model",
            "intro": "Een balk voor elk van vier trainingen, op een logaritmische schaal: de trainingscompute uit je "
                     "`training_flop(parts, C.RATE)` voor de gepubliceerde GPU-uren van de makers. Een "
                     "streepjesrand: de uitkomst van de course, waar jouw balk afwijkt.",
            "none": "Hier komen de balken, zodra `training_flop(parts, rate)` een getal teruggeeft.",
            "right": "Goed: DeepSeek-V3 kostte ongeveer 3,4 × 10²⁴ FLOP, en Llama 3.1 405B ongeveer 3,8 × 10²⁵, net "
                     "als in de opgave van Meta. Alleen deze training gaat over de streepjeslijn van de AI Act.",
            "off": "De balken met een streepjesrand wijken af van de uitkomst van de course: de GPU-uren van alle "
                   "delen, keer 3600, keer het tempo.",
            "elsewhere": "Goed voor de vier trainingen, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `parts` en `rate`, en geen vaste getallen?",
            "seconds": "Je balken zijn 3600 keer te kort. Een tempo telt FLOPs per seconde: hoeveel seconden heeft "
                       "één uur?",
            "minutes": "Je balken zijn 60 keer te kort: je telde minuten. Hoeveel seconden heeft één uur?",
            "rate": "Je getallen zijn GPU-seconden, geen FLOPs. Wat doet elke GPU in elke seconde?",
            "last": "Goed voor de trainingen in één deel, maar DeepSeek-V3 krijgt alleen het laatste deel, 5000 "
                    "GPU-uren post-training. Houdt `total` vast wat er al in stond?",
            "count": "goed voor {n} van de 4 trainingen",
        },
        "above": {
            "title": "Je above, bij vier grenzen",
            "intro": "Een rij per model van `C.MODELS`, met de trainingscompute, en een vak voor elk van vier "
                     "grenzen: een gevuld vak als je `above(C.MODELS, threshold)` het model geeft.",
            "none": "Hier komen de vakken, zodra `above(models, threshold)` een set met namen teruggeeft.",
            "right": "Goed: elke hogere grens vangt minder modellen: 5 boven 10²³, 4 boven 10²⁴, alleen Llama 3.1 "
                     "405B boven 10²⁵, en geen enkel boven 10²⁶.",
            "off": "De vakken met een streepjesrand wijken af van de uitkomst van de course: de modellen met meer "
                   "trainingscompute dan de grens.",
            "elsewhere": "Goed bij deze vier grenzen, maar niet voor de andere gevallen van de check. Wat geeft je "
                         "functie voor een model met precies de grens, of voor een eigen dict?",
            "below": "Je vakken bevatten de modellen onder elke grens. Aan welke kant van de lijn vallen de modellen "
                     "onder de regels?",
            "every": "Elk vak van jou is gevuld, bij elke grens. Vergelijkt je voorwaarde `flop` met `threshold`?",
            "fixed": "Je vier kolommen zijn gelijk. Gebruikt je voorwaarde `threshold`, of een vast getal?",
            "heads": ["> 10²³", "> 10²⁴", "> 10²⁵", "> 10²⁶"],
            "count": "goed in {n} van de 28 vakken",
            "extra": "niet in C.MODELS: {names}",
        },
        "rules_crossed": {
            "title": "Je rules_crossed, training voor training",
            "intro": "Een rij per model van `C.MODELS`, en een voor een training tien keer zo groot als Llama 3.1 "
                     "405B, met een vak per regel van `C.RULES`: een gevuld vak als je `rules_crossed(flop, C.RULES)` "
                     "de regel noemt.",
            "none": "Hier komen de vakken, zodra `rules_crossed(flop, rules)` een lijst met namen teruggeeft.",
            "right": "Goed: van de zeven valt alleen Llama 3.1 405B onder de AI Act, en geen enkel model onder SB 53. "
                     "Een training tien keer zo groot zou onder allebei vallen.",
            "off": "De vakken met een streepjesrand wijken af van de uitkomst van de course: de regels met een grens "
                   "onder de compute van de training.",
            "elsewhere": "Goed voor deze trainingen, maar niet voor de andere gevallen van de check. Gebruikt je "
                         "functie `flop` en `rules`, en geen vaste namen?",
            "last": "Goed voor de meeste rijen, en toch krijgt de grootste training alleen SB 53, de laatste regel boven "
                    "de grens. Houdt `names` de namen vast van eerder?",
            "below": "Je vakken bevatten de regels met een grens boven de training. Welke regels gelden voor een "
                     "training?",
            "heads": ["AI Act", "SB 53"],
            "ten": "Llama 405B × 10",
            "count": "goed in {n} van de 16 vakken",
            "extra": "niet in C.RULES: {names}",
        },
        "yours": {"training_flop": "jouw training_flop", "above": "jouw above", "rules_crossed": "jouw rules_crossed"},
        "alt": {"training_flop": "Je training_flop voor vier trainingen: {rows}.",
                "above": "Je above bij vier grenzen: {rows}.",
                "rules_crossed": "Je rules_crossed, training voor training: {rows}."},
    },
}

_COLORS = ("var(--ea-pred)", "var(--ea-loss-text)", "var(--ea-ink)", "var(--ea-ink-2)", "var(--ea-ink-3)")
_PRED_TEXT = "var(--ea-pred-text)"
_SHOWN = 8   # the most names a message writes out
THRESHOLDS = [1e23, 1e24, 1e25, 1e26]   # the columns of the picture of above
TEN = 10 * MODELS["Llama 3.1 405B"]   # the last row of the picture of rules_crossed


def _num(v) -> float | None:
    """The learner's number as a float; None for anything that is not an int or a float."""
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    return None


def _members(v) -> list | None:
    """The learner's names as a list: a set, list or tuple of pieces of text; None for anything else."""
    if isinstance(v, (set, frozenset, list, tuple)) and all(isinstance(x, str) for x in v):
        return list(v)
    return None


def _same(a, b) -> bool:
    """The same names in any container: a set, a list or a tuple, each name once; anything else compares as a
    value, numbers within a small margin."""
    na, nb = _members(a), _members(b)
    if na is not None and nb is not None:
        return len(na) == len(set(na)) and set(na) == set(nb)
    return check.same_value(a, b)


def _shown(v):
    """{got} and {want} in a message, with their own backticks: a set by its names from A to Z, a list or tuple in
    its own order, a number as Python prints it."""
    names = _members(v)
    if names is None or isinstance(v, str):
        text_ = check._as_value(v)
        return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"
    if isinstance(v, (set, frozenset)):
        names, open_, close = sorted(names), "{", "}"
    elif isinstance(v, tuple):
        open_, close = "(", ")"
    else:
        open_, close = "[", "]"
    if not names:
        return "`set()`" if open_ == "{" else f"`{open_}{close}`"
    inner = ", ".join(check._as_code(n) for n in names[:_SHOWN])
    if len(names) <= _SHOWN:
        return f"`{open_}{inner}{close}`"
    return {"en": f"`{open_}{inner}, …{close}` ({len(names)} names in all)",
            "nl": f"`{open_}{inner}, …{close}` ({len(names)} namen in totaal)"}


def _elsewhere(seen, fn, course) -> bool:
    """True when fn and the course's function differ on a case of the check, or when fn stops there."""
    cases = list(seen.exercise.visible) + list(seen.exercise.hidden)
    found_ = _call(lambda: [fn(*copy.deepcopy(c)) for c in cases])
    if type(found_) is not list:
        return True
    return not all(_same(g, course(*copy.deepcopy(c))) for g, c in zip(found_, cases))


def _wrap(text_: str, width: int = 64, lines: int = 2) -> list:
    """text_ in lines of at most `width` characters, broken at spaces; at most `lines` lines, the last one cut with
    an ellipsis when more is left."""
    out, line = [], ""
    for word in text_.split(" "):
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    out.append(line)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][:width - 1] + "…"
    return out


def _value(v: float, lang: str) -> str:
    """A number of the learner's as a power of 10, even when it is 0, below 0 or no finite number."""
    if v == 0:
        return "0"
    if not math.isfinite(v):
        return str(v)
    return ("-" if v < 0 else "") + _power(abs(v), lang)


def _close(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=1e-6)


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


_FY0, _FROW = 46.0, 20.0   # the picture of training_flop: the first row, and the height of a row


def training_flop_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["training_flop"]
    fn = _fn(seen)
    got = []
    for parts in HOURS.values() if fn else []:   # no more calls once one stops
        got.append(_num(_call(lambda parts=parts: fn(list(parts), RATE))))
        if got[-1] is None:
            break
    if fn is None or len(got) < len(HOURS):
        return _none(w)
    want = [training_flop(parts, RATE) for parts in HOURS.values()]
    pred, loss, ink, ink2, ink3 = _COLORS
    ok = [_close(g, v) for g, v in zip(got, want)]
    off = not all(ok)
    bottom = _FY0 + len(HOURS) * _FROW
    parts_ = [_t(322, 12, words_["yours"]["training_flop"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    parts_ += _rule_lines(_FY0 - 4, bottom, ink2, ink3)
    alt_rows = []
    for k, (name, g, v, good) in enumerate(zip(HOURS, got, want, ok)):
        y = _FY0 + k * _FROW
        parts_ += [_t(8, y + 10.5, name, 8.5, 500, ink2 if good else loss),
                   _t(_LX0 - 4, y + 10.5, _value(g, lang), 8.5, 700, _PRED_TEXT if good else loss, "end"),
                   _rect(_LX0, y + 3, _x(g) - _LX0, 11, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)",
                         pred if good else loss, rx=2)]
        if not good:
            parts_.append(_rect(_LX0, y + 3, _x(v) - _LX0, 11, "none", ink2, "2 1.5", rx=2))
        alt_rows.append(f"{name}: {_value(g, lang)}")
    parts_ += _scale(bottom + 2, ink2, ink3)
    right_ = sum(ok)
    parts_.append(_t(8, bottom + 30, w["count"].format(n=right_), 9, 700, loss if off else _PRED_TEXT))
    if off:
        if all(_close(g, v / 3600) for g, v in zip(got, want)):
            note = _note(w["seconds"], _LOSS_UI)
        elif all(_close(g, v / 60) for g, v in zip(got, want)):
            note = _note(w["minutes"], _LOSS_UI)
        elif all(_close(g, v / RATE) for g, v in zip(got, want)):
            note = _note(w["rate"], _LOSS_UI)
        elif _close(got[1], DEEPSEEK[-1] * 3600 * RATE) and ok[0] and ok[2] and ok[3]:
            note = _note(w["last"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, training_flop):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["training_flop"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(bottom + 38, alt, parts_) + note, alt=w["title"])


def _cell(x: float, y: float, mine: bool, good: bool) -> list:
    """One cell of a grid: filled when the learner's answer holds the name, with a dashed outline when it differs
    from the course's."""
    pred, loss, ink, ink2, ink3 = _COLORS
    out = []
    if mine:
        out.append(_rect(x, y, 26, 10, "var(--ea-pred-wash)" if good else "var(--ea-loss-wash)", pred if good else loss,
                         rx=2))
    elif good:
        out.append(f'<circle cx="{x + 13:.1f}" cy="{y + 5:.1f}" r="1.3" style="fill:{ink3}"/>')
    if not good:
        out.append(_rect(x - 2, y - 2, 30, 14, "none", ink, "2 1.5", rx=3))
    return out


def _extra_lines(w, extra: list, y: float) -> tuple:
    """The learner's names that the course does not know, escaped and cut, under the grid."""
    out = []
    lines = _wrap(w["extra"].format(names=", ".join(sorted(extra))), 70) if extra else []
    for j, line in enumerate(lines):
        out.append(_t(8, y + 10 * j, line, 8, 500, _COLORS[1]))
    return out, 10 * len(lines)


_AX0, _ASTEP, _AY0, _AROW = 164.0, 40.0, 42.0, 16.0   # the grid of above: first column, step, first row, row height


def above_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["above"]
    fn = _fn(seen)
    got = []
    for t in THRESHOLDS if fn else []:   # no more calls once one stops
        got.append(_members(_call(lambda t=t: fn(dict(MODELS), t))))
        if got[-1] is None:
            break
    if fn is None or len(got) < len(THRESHOLDS):
        return _none(w)
    mine = [set(g) for g in got]
    want = [above(MODELS, t) for t in THRESHOLDS]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = mine != want or any(len(g) != len(set(g)) for g in got)
    parts = [_t(322, 12, words_["yours"]["above"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for k, head in enumerate(w["heads"]):
        parts.append(_t(_AX0 + k * _ASTEP + 13, _AY0 - 6, head, 8, 700, ink2, "middle"))
    right_, alt_rows = 0, []
    for r, (name, flop) in enumerate(MODELS.items()):
        y = _AY0 + r * _AROW
        parts += [_t(8, y + 8.5, name, 8.5, 500, ink2), _t(_AX0 - 10, y + 8.5, _power(flop, lang), 8, 500, ink2, "end")]
        for k in range(len(THRESHOLDS)):
            good = (name in mine[k]) == (name in want[k])
            right_ += good
            parts += _cell(_AX0 + k * _ASTEP, y, name in mine[k], good)
        alt_rows.append(f"{name}: " + ", ".join(w["heads"][k] for k in range(len(THRESHOLDS)) if name in mine[k]))
    y = _AY0 + len(MODELS) * _AROW + 6
    parts += [_line(8, y, 322, y, ink3, 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, loss if off else _PRED_TEXT)]
    extra, height = _extra_lines(w, sorted(set().union(*mine) - set(MODELS)), y + 27)
    parts += extra
    y += 22 + height
    if off:
        if all(m == {n for n, f in MODELS.items() if f < t} for m, t in zip(mine, THRESHOLDS)):
            note = _note(w["below"], _LOSS_UI)
        elif all(m == set(MODELS) for m in mine):
            note = _note(w["every"], _LOSS_UI)
        elif all(m == mine[0] for m in mine):
            note = _note(w["fixed"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, above):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["above"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])


_RX0, _RSTEP = 200.0, 56.0   # the grid of rules_crossed: first column, step


def rules_crossed_picture(seen) -> str:
    lang = _lang(seen.lang)
    words_ = YOURS_TEXT[lang]
    w = words_["rules_crossed"]
    fn = _fn(seen)
    rows = list(MODELS.items()) + [(w["ten"], TEN)]
    got = []
    for _, flop in rows if fn else []:   # no more calls once one stops
        got.append(_members(_call(lambda flop=flop: fn(flop, dict(RULES)))))
        if got[-1] is None:
            break
    if fn is None or len(got) < len(rows):
        return _none(w)
    want = [rules_crossed(flop, RULES) for _, flop in rows]
    pred, loss, ink, ink2, ink3 = _COLORS
    off = not all(_same(g, v) for g, v in zip(got, want))
    parts = [_t(322, 12, words_["yours"]["rules_crossed"], 10.5, 700, loss if off else _PRED_TEXT, "end")]
    for k, head in enumerate(w["heads"]):
        parts.append(_t(_RX0 + k * _RSTEP + 13, _AY0 - 6, head, 8, 700, ink2, "middle"))
    right_, alt_rows = 0, []
    for r, ((name, flop), g, v) in enumerate(zip(rows, got, want)):
        y = _AY0 + r * _AROW
        parts += [_t(8, y + 8.5, name, 8.5, 500, ink2), _t(_AX0 - 10, y + 8.5, _power(flop, lang), 8, 500, ink2, "end")]
        for k, rule in enumerate(RULES):
            good = (rule in g) == (rule in v)
            right_ += good
            parts += _cell(_RX0 + k * _RSTEP, y, rule in g, good)
        alt_rows.append(f"{name}: {', '.join(g) if g else '-'}")
    y = _AY0 + len(rows) * _AROW + 6
    parts += [_line(8, y, 322, y, ink3, 0.8),
              _t(8, y + 14, w["count"].format(n=right_), 9, 700, loss if off else _PRED_TEXT)]
    extra, height = _extra_lines(w, sorted(set().union(*[set(g) for g in got]) - set(RULES)), y + 27)
    parts += extra
    y += 22 + height
    if off:
        if all(_same(g, v[-1:]) for g, v in zip(got, want)):
            note = _note(w["last"], _LOSS_UI)
        elif all(_same(g, [n for n, t in RULES.items() if flop < t]) for g, (_, flop) in zip(got, rows)):
            note = _note(w["below"], _LOSS_UI)
        else:
            note = _note(w["off"], _LOSS_UI)
    elif _elsewhere(seen, fn, rules_crossed):
        note = _note(w["elsewhere"], _LOSS_UI)
    else:
        note = _note(w["right"])
    alt = words_["alt"]["rules_crossed"].format(rows="; ".join(alt_rows))
    return yours.figure(w["title"], _note(w["intro"]) + _svg(y, alt, parts) + note, alt=w["title"])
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

# ======== the exercises ===============================================================================================

class Named:
    """A number, list or dict of the lesson's, written in the check's messages by its name, such as C.RATE or 1e25;
    the learner's function gets its own plain copy."""

    def __init__(self, value, name: str):
        self.value, self.name = value, name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return copy.deepcopy(self.value)


def _flop(value: float, name: str = "") -> Named:
    """A number of FLOP or FLOP/s, written in scientific notation, such as 1e25."""
    return Named(value, name or f"{value:.0e}".replace("e+", "e"))


_RATE = Named(RATE, "C.RATE")
_DS = Named(DEEPSEEK, "C.DEEPSEEK")
_MO = Named(MODELS, "C.MODELS")
_RU = Named(RULES, "C.RULES")


# exercise 1: training_flop, the FLOPs of the GPU hours of all parts
def _tf(fill: str) -> str:
    return ("def training_flop(parts, rate):\n    total = 0\n    for hours in parts:\n"
            f"        total = {fill}\n    return total\n")


_TF_START = _tf("...")
_TF = _tf("total + hours * 3600 * rate")
_TF_RETURN = "    return total\n"
_TF_LAST = _tf("hours * 3600 * rate")
_TF_SECONDS = _tf("total + hours * rate")
_TF_MINUTES = _tf("total + hours * 60 * rate")
_TF_NO_RATE = _tf("total + hours * 3600")
_TF_QUOTED = _tf('"total + hours * 3600 * rate"')


# exercise 2: above, the names of the models with more training compute than a threshold
def _ab(fill: str) -> str:
    return ("def above(models, threshold):\n    names = set()\n    for name, flop in models.items():\n"
            f"        if {fill}:\n            names.add(name)\n    return names\n")


_AB_START = _ab("...")
_AB = _ab("flop > threshold")
_AB_EQUAL = _ab("flop >= threshold")
_AB_BELOW = _ab("flop < threshold")
_AB_FIXED = _ab("flop > 1e25")
_AB_QUOTED = _ab('"flop > threshold"')
_AB_NAME = _ab("name > threshold")


# exercise 3: rules_crossed, the names of the rules whose threshold a training crosses
def _rc(fill: str) -> str:
    return ("def rules_crossed(flop, rules):\n    names = []\n    for name, threshold in rules.items():\n"
            f"        if flop > threshold:\n            names = {fill}\n    return names\n")


_RC_START = _rc("...")
_RC = _rc("names + [name]")
_RC_LAST = _rc("[name]")
_RC_TEXT = _rc("names + name")
_RC_THRESHOLD = _rc("names + [threshold]")
_RC_NAME = _rc("name")
_RC_QUOTED = _rc('"names + [name]"')

# The visible cases of training_flop have one part each, so that a function that keeps only the last part gives the
# same; in the hidden cases, DeepSeek-V3 has three. The visible cases of above have no model with exactly the threshold,
# so that `>=` gives the same; in the hidden cases, one model has exactly 1e25. The visible cases of rules_crossed cross
# one rule at most, so that keeping only the last name gives the same; in the hidden cases, 2e26 crosses both rules.


def _text_compare(e: BaseException) -> bool:
    """A TypeError from comparing a piece of text with a number, such as a name with a threshold."""
    return isinstance(e, TypeError) and "not supported between instances of 'str' and" in str(e)


def _text_join(e: BaseException) -> bool:
    """A TypeError from adding a piece of text to a list."""
    return isinstance(e, TypeError) and 'can only concatenate list (not "str") to list' in str(e)


_NO_RETURN = {"en": "With `{call}`, your function gives nothing back. Does it still end in a `return`?",
              "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met een `return`?"}


def _args_text(args: str, given: dict) -> dict:
    return {"en": f"The check calls `{{call}}`, with {given['en']}, and the `def` line of your function has a "
                  f"different number of names between its parentheses. Can you keep `({args})`?",
            "nl": f"De check roept `{{call}}` aan, met {given['nl']}, en de `def`-regel van je functie heeft een ander "
                  f"aantal namen tussen de haakjes. Kun je `({args})` houden?"}


EXERCISES = {
    "training_flop": FunctionBox(
        name="training_flop",
        function="training_flop",
        start=_TF_START,
        solution=_TF,
        visible=[([1000], _flop(1e14)), ([500000], _flop(4e14))],
        hidden=[(_DS, _RATE), ([30840000], _RATE), ([1000, 1000], _flop(1e14)), ([], _RATE), ([10, 20, 30], _flop(1e12))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=training_flop_picture,
        mistakes=[
            Mistake("seconds", wrong=_TF_SECONDS,
                    en="`{call}` gives {got}, and it should give {want}: 3600 times too little. A rate counts FLOPs "
                       "per second, and `hours` counts hours. How many seconds are in one hour?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: 3600 keer te weinig. Een tempo telt FLOPs per "
                       "seconde, en `hours` telt uren. Hoeveel seconden heeft één uur?"),
            Mistake("minutes", wrong=_TF_MINUTES,
                    en="`{call}` gives {got}, and it should give {want}: 60 times too little, since your function "
                       "turns hours into minutes. How many seconds are in one hour?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: 60 keer te weinig, want je functie maakt van "
                       "uren minuten. Hoeveel seconden heeft één uur?"),
            Mistake("no-rate", wrong=_TF_NO_RATE,
                    en="`{call}` gives {got}, and it should give {want}: your function counts GPU seconds. How many "
                       "FLOPs does a GPU do in each of those seconds?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie telt GPU-seconden. Hoeveel FLOPs doet "
                       "een GPU in elk van deze seconden?"),
            Mistake("quoted", wrong=_TF_QUOTED,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your new value is a piece of "
                       "text, not a number. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je nieuwe waarde een "
                       "stuk tekst, geen getal. Wat gebeurt er zonder de aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the new value of `total`: what it was, plus the FLOPs of this "
                            "part.",
                      "nl": "Vervang de `...` door de nieuwe waarde van `total`: de vorige waarde, plus de FLOPs van "
                            "dit deel."},
            "arguments": _args_text("parts, rate", {"en": "a list of GPU hours and a rate in FLOP/s",
                                                    "nl": "een lijst GPU-uren en een tempo in FLOP/s"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `total` grow by the hours of each "
                            "part, in seconds, times `rate`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Groeit `total` met de uren van elk deel, in "
                            "seconden, keer `rate`?"},
            "almost": {"en": "Right for the cases the check shows first, with one part each. But `{call}` gives {got}, "
                             "and it should give {want}. Does `total` keep what it had, from the parts before?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met één deel per geval. Maar "
                             "`{call}` geeft {got}, en het moet {want} zijn. Houdt `total` vast wat er al in stond, "
                             "van de eerdere delen?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which of the four trainings crosses the line "
                              "of the AI Act?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke van de vier trainingen gaat over de "
                              "grens van de AI Act?"},
        },
    ),
    "above": FunctionBox(
        name="above",
        function="above",
        start=_AB_START,
        solution=_AB,
        visible=[(_MO, _flop(1e24)), (_MO, _flop(1e25))],
        hidden=[(_MO, _flop(1e26)), (Named({"A": 1e25, "B": 2e25}, '{"A": 1e25, "B": 2e25}'), _flop(1e25)),
                (_MO, _flop(1e20)), (Named({}, "{}"), _flop(1e25)), (Named({"A": 5e24}, '{"A": 5e24}'), _flop(1e25))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=above_picture,
        mistakes=[
            Mistake("name", error=_text_compare,
                    en="With `{call}`, your function stops with a `TypeError`: `name` is a piece of text, and Python "
                       "cannot compare a piece of text with a number. Which of the two names holds the training "
                       "compute?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: `name` is een stuk tekst, en Python kan een "
                       "stuk tekst niet met een getal vergelijken. Welke van de twee namen bevat de trainingscompute?"),
            Mistake("below", wrong=_AB_BELOW,
                    en="`{call}` gives {got}, and it should give {want}: your function gives the models below the "
                       "threshold. Which models does a rule with a threshold catch?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft de modellen onder de grens. "
                       "Welke modellen vallen onder een regel met een grens?"),
            Mistake("fixed", wrong=_AB_FIXED,
                    en="`{call}` gives {got}, and it should give {want}: your condition uses a fixed number. Which "
                       "name holds the threshold the check gives?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je voorwaarde gebruikt een vast getal. Welke "
                       "naam bevat de grens van de check?"),
            Mistake("quoted", wrong=_AB_QUOTED,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your condition is a piece of "
                       "text, and `if` counts every piece of text that is not empty as true. What happens without "
                       "the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je voorwaarde een stuk "
                       "tekst, en `if` telt elk stuk tekst dat niet leeg is als waar. Wat gebeurt er zonder de "
                       "aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the condition that `flop` is greater than `threshold`.",
                      "nl": "Vervang de `...` door de voorwaarde dat `flop` groter is dan `threshold`."},
            "arguments": _args_text("models, threshold", {"en": "a dict of models and a threshold in FLOP",
                                                          "nl": "een dict met modellen en een grens in FLOP"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your condition hold exactly when "
                            "`flop` is greater than `threshold`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je voorwaarde precies als `flop` "
                            "groter is dan `threshold`?"},
            "almost": {"en": "Right for the cases the check shows first, in which no model has exactly the threshold. "
                             "But `{call}` gives {got}, and it should give {want}. The AI Act says greater than: does "
                             "a model with exactly 1e25 count?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, zonder model met precies de "
                             "grens. Maar `{call}` geeft {got}, en het moet {want} zijn. De AI Act zegt groter dan: "
                             "telt een model met precies 1e25 mee?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: how many models does each higher threshold "
                              "catch?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: hoeveel modellen vangt elke hogere grens?"},
        },
    ),
    "rules_crossed": FunctionBox(
        name="rules_crossed",
        function="rules_crossed",
        start=_RC_START,
        solution=_RC,
        visible=[(_flop(3.8e25, "3.8e25"), _RU), (_flop(5e24), _RU)],
        hidden=[(_flop(2e26), _RU), (_flop(1e25), _RU), (_flop(1e26), _RU),
                (_flop(1e23), Named({"A": 1e20, "B": 1e22, "C": 1e24}, '{"A": 1e20, "B": 1e22, "C": 1e24}')),
                (_flop(3.8e25, "3.8e25"), Named({}, "{}"))],
        compare=_same,
        show=_shown,
        first=[_DOTS],
        picture=rules_crossed_picture,
        mistakes=[
            Mistake("text", error=_text_join,
                    en="With `{call}`, your function stops with a `TypeError`: Python can only add a list to a list, "
                       "and `name` is a piece of text. How do you make a list with only `name` in it?",
                    nl="Met `{call}` stopt je functie met een `TypeError`: Python kan alleen een lijst bij een lijst "
                       "optellen, en `name` is een stuk tekst. Hoe maak je een lijst met alleen `name` erin?"),
            Mistake("threshold", wrong=_RC_THRESHOLD,
                    en="`{call}` gives {got}, and it should give {want}: your list holds the thresholds, and the "
                       "check asks for the names of the rules. Which of the two names holds the name of the rule?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je lijst bevat de grenzen, en de check vraagt "
                       "om de namen van de regels. Welke van de twee namen bevat de naam van de regel?"),
            Mistake("name", wrong=_RC_NAME,
                    en="`{call}` gives {got}, and it should give {want}: your function gives one piece of text, not a "
                       "list. How do you add the name to the list in `names`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie geeft één stuk tekst, geen lijst. "
                       "Hoe voeg je de naam toe aan de lijst in `names`?"),
            Mistake("quoted", wrong=_RC_QUOTED,
                    en="`{call}` gives {got}, and it should give {want}: with quotes, your new value is a piece of "
                       "text, not a list. What happens without the quotes?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: met aanhalingstekens is je nieuwe waarde een "
                       "stuk tekst, geen lijst. Wat gebeurt er zonder de aanhalingstekens?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the new value of `names`: the list it was, with `name` added at "
                            "the end.",
                      "nl": "Vervang de `...` door de nieuwe waarde van `names`: de vorige lijst, met `name` erbij aan "
                            "het eind."},
            "arguments": _args_text("flop, rules", {"en": "a training compute in FLOP and a dict of rules",
                                                    "nl": "een trainingscompute in FLOP en een dict met regels"}),
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `names` get the name of each rule "
                            "whose threshold `flop` crosses?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Krijgt `names` de naam van elke regel met "
                            "een grens onder `flop`?"},
            "almost": {"en": "Right for the cases the check shows first, which cross one rule at most. But `{call}` "
                             "gives {got}, and it should give {want}. Does `names` keep the names it had?",
                       "nl": "Goed voor de gevallen die de check als eerste laat zien, met hooguit één regel. Maar "
                             "`{call}` geeft {got}, en het moet {want} zijn. Houdt `names` de namen van eerder vast?"},
            "no_return": _NO_RETURN,
            "correct": {"en": "Right in all {n} cases. In the picture: which training falls under both rules?",
                        "nl": "Goed in alle {n} gevallen. In de afbeelding: welke training valt onder allebei de "
                              "regels?"},
        },
    ),
}

REQUIRED = ["training_flop", "above", "rules_crossed", "lever"]

CASES = [
    ("training_flop", _TF_START, "empty", None),
    ("training_flop", "", "empty", None),
    ("training_flop", _TF, "correct", None),
    ("training_flop", _tf("total + rate * 3600 * hours"), "correct", None),
    ("training_flop", _tf("total + hours * 60 * 60 * rate"), "correct", None),
    ("training_flop", _tf("(hours * 3600 * rate) + total"), "correct", None),
    ("training_flop", _TF.replace("total = total + hours * 3600 * rate", "total += hours * 3600 * rate"), "correct",
     None),
    ("training_flop", _TF_LAST, "almost", None),
    ("training_flop", _TF_SECONDS, "wrong", "seconds"),
    ("training_flop", _TF_MINUTES, "wrong", "minutes"),
    ("training_flop", _TF_NO_RATE, "wrong", "no-rate"),
    ("training_flop", _TF_QUOTED, "wrong", "quoted"),
    ("training_flop", _tf("total + hours * 24 * rate"), "wrong", None),
    ("training_flop", _tf("total + hours * 3600 * rate)"), "error", None),
    ("training_flop", _tf("total + hours * 3600 * speed"), "error", None),
    ("training_flop", _TF.replace("def training_flop(parts, rate):", "def training_flop(parts):"), "error",
     "arguments"),
    ("training_flop", _TF.replace(_TF_RETURN, "    if len(parts) == -1:\n    " + _TF_RETURN), "wrong", "unreached"),
    ("training_flop", _TF.replace("return ", "answer = "), "wrong", "no-return"),
    ("training_flop", _TF.replace(_TF_RETURN, "    print(total)\n"), "wrong", "prints"),
    ("training_flop", _TF + "    more = ...\n", "wrong", "dots-left"),
    ("training_flop", "x = 1\n", "wrong", "no-function"),
    ("above", _AB_START, "empty", None),
    ("above", "", "empty", None),
    ("above", _AB, "correct", None),
    ("above", _ab("threshold < flop"), "correct", None),
    ("above", _ab("not flop <= threshold"), "correct", None),
    ("above", _ab("flop - threshold > 0"), "correct", None),
    ("above", _AB_EQUAL, "almost", None),
    ("above", _AB_BELOW, "wrong", "below"),
    ("above", _AB_FIXED, "wrong", "fixed"),
    ("above", _AB_QUOTED, "wrong", "quoted"),
    ("above", _ab("flop > 2 * threshold"), "wrong", None),
    ("above", _AB_NAME, "error", "name"),
    ("above", _ab("flop > threshold)"), "error", None),
    ("above", _AB.replace("def above(models, threshold):", "def above(models):"), "error", "arguments"),
    ("above", _AB.replace("    return names\n", "    if len(names) == -1:\n        return names\n"), "wrong",
     "unreached"),
    ("above", _AB.replace("return ", "answer = "), "wrong", "no-return"),
    ("above", _AB.replace("    return names\n", "    print(names)\n"), "wrong", "prints"),
    ("above", _AB + "    more = ...\n", "wrong", "dots-left"),
    ("above", "x = 1\n", "wrong", "no-function"),
    ("rules_crossed", _RC_START, "empty", None),
    ("rules_crossed", "", "empty", None),
    ("rules_crossed", _RC, "correct", None),
    ("rules_crossed", _rc("[name] + names"), "correct", None),
    ("rules_crossed", _rc("list(names) + [name]"), "correct", None),
    ("rules_crossed", _rc("names + [name] + []"), "correct", None),
    ("rules_crossed", _RC_LAST, "almost", None),
    ("rules_crossed", _RC_THRESHOLD, "wrong", "threshold"),
    ("rules_crossed", _RC_NAME, "wrong", "name"),
    ("rules_crossed", _RC_QUOTED, "wrong", "quoted"),
    ("rules_crossed", _rc("names + [name, name]"), "wrong", None),
    ("rules_crossed", _RC_TEXT, "error", "text"),
    ("rules_crossed", _rc("names + [name]]"), "error", None),
    ("rules_crossed", _RC.replace("def rules_crossed(flop, rules):", "def rules_crossed(flop):"), "error",
     "arguments"),
    ("rules_crossed", _RC.replace("    return names\n", "    if len(names) == -1:\n        return names\n"), "wrong",
     "unreached"),
    ("rules_crossed", _RC.replace("return ", "answer = "), "wrong", "no-return"),
    ("rules_crossed", _RC.replace("    return names\n", "    print(names)\n"), "wrong", "prints"),
    ("rules_crossed", _RC + "    more = ...\n", "wrong", "dots-left"),
    ("rules_crossed", "x = 1\n", "wrong", "no-function"),
]
