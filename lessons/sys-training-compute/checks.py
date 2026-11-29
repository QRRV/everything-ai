# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-training-compute: the FLOPs of a training run by the 6ND rule, the days a run takes on a
number of GPUs, and the FLOPs of one training step of an MLP counted layer by layer; the pictures of the learner's
functions, the picture of the idea, and the demo that measures how much of the learner's computer a training step uses.

The numbers. The digit network is the MLP of the project (784, 64, 10, ReLU, SGD with lr 0.5, mini-batches of 64 over the
6,000 training digits of qmnist-small.npz): 50,890 parameters. torch.utils.flop_counter.FlopCounterMode counts
13,090,816 FLOPs for one training step of 64 digits, 204,544 per digit, where the rule gives 6 · 50,890 = 305,340; step_flops
below gives the same count for every MLP of nn.Linear layers with ReLU between them (tests/test_sys_training_compute.py
compares the two). FlopCounterMode counts the matrix products; the bias, the ReLU, the loss and the optimizer's step add
about 1% (about 128,000 FLOPs a step, most of it the optimizer: 2 per parameter). One epoch of the worked example took
0.083 s on the course's computer (4 threads, PyTorch 2.14, CPU; the median of five runs of the cell), about 14.8 billion
FLOP/s; a product of two 512 × 512 matrices reached 413 billion FLOP/s in the lesson sys-how-fast. COURSE_DEMO is what
demo() measured on the same computer (the median of five runs of demo(), for each number on its own; the
product alone went from 304 to 600 billion FLOP/s across the five).

Facts: GPT-3 175B trained on 300 billion tokens, and its paper (Brown et al. 2020, table D.1) gives 3.14e23 FLOPs for its
training; an A100 does at most 312e12 FLOP/s on 16-bit numbers by NVIDIA's data sheet (without sparsity); Llama 2 70B
trained on 2 trillion tokens in 1,720,320 GPU hours on A100 GPUs (Llama 2 paper, table 2): at 312e12 FLOP/s, 6ND would take
747,863 GPU hours, so the run reached about 43% of that. Every value a learner's code gives back is shown through
html.escape."""
import html
import math
import statistics
import time

from everything_ai import check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-training-compute"
LANGS = ("en", "nl")
DIGITS = paths.ROOT / "data" / "qmnist-small.npz"

SIZES = [784, 64, 10]          # the digit network of the project
PARAMS = 50_890                # its weights and biases
EXAMPLES = 6000                # training digits
BATCH = 64
EPOCHS = 10
STEP_COUNTED = 13_090_816      # FlopCounterMode, one training step of 64 digits
EPOCH_SECONDS = 0.083          # one epoch of the worked example, median of five runs
EXAMPLE_FLOP_S = 14.8e9        # what that epoch reached, counted FLOPs per second
PRODUCT_FLOP_S = 413e9         # a 512 x 512 product in sys-how-fast, on the course's computer
GPT3 = (175e9, 300e9)          # parameters, tokens
GPT3_REPORTED = 3.14e23        # FLOPs, Brown et al. 2020, table D.1
A100 = 312e12                  # FLOP/s at most, 16-bit numbers
SHARE = 0.4                    # the share of exercise 2
GPUS = 1024
LLAMA2 = (70e9, 2e12, 1_720_320)   # parameters, tokens, GPU hours on A100 GPUs
PRICE = 2                      # dollars for one GPU hour, made up
WIDTHS = [16, 64, 256, 1024]   # the hidden layers of the demo
PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together

# What demo() measured on the course's computer: the median of five runs, for each number on its own. FLOPs of one step
# as FlopCounterMode counts them, and the median time of one step of 64 digits, in seconds.
COURSE_DEMO = {
    "product": 441e9,
    "widths": {16: {"flops": 3_272_704, "seconds": 0.000269}, 64: {"flops": 13_090_816, "seconds": 0.000329},
               256: {"flops": 52_363_264, "seconds": 0.000540}, 1024: {"flops": 209_453_056, "seconds": 0.001117}},
}


# ======== the course's own answers ===========================================================================================

def train_flops(n_params, n_examples, epochs):
    return 6 * n_params * n_examples * epochs


def train_days(flops, flop_per_second, share, gpus):
    per_second = flop_per_second * share * gpus
    return flops / per_second / (24 * 3600)


def step_flops(sizes, batch):
    flops = 0
    for i in range(len(sizes) - 1):
        weights = sizes[i] * sizes[i + 1]
        if i == 0:
            passes = 2
        else:
            passes = 3
        flops = flops + 2 * weights * batch * passes
    return flops


def params(sizes) -> int:
    """The weights and biases of an MLP with these layer sizes."""
    return sum(sizes[i] * sizes[i + 1] + sizes[i + 1] for i in range(len(sizes) - 1))


def rule_step(sizes, batch) -> int:
    """One training step by the rule: 6 FLOPs per parameter per example."""
    return 6 * params(sizes) * batch


def facts() -> dict:
    """The numbers the texts of the lesson use."""
    gpt3 = train_flops(GPT3[0], GPT3[1], 1)
    days = train_days(gpt3, A100, SHARE, GPUS)
    full = 6 * LLAMA2[0] * LLAMA2[1] / A100 / 3600
    return {
        "params": params(SIZES), "rule_digit": 6 * PARAMS, "counted_digit": STEP_COUNTED / BATCH,
        "part": STEP_COUNTED / rule_step(SIZES, BATCH), "epoch_rule": train_flops(PARAMS, EXAMPLES, 1),
        "run_rule": train_flops(PARAMS, EXAMPLES, EPOCHS), "epoch_counted": STEP_COUNTED / BATCH * EXAMPLES,
        "example_share": EXAMPLE_FLOP_S / PRODUCT_FLOP_S, "gpt3": gpt3, "gpt3_days": days,
        "gpt3_gpu_hours": days * 24 * GPUS, "gpt3_bill": days * 24 * GPUS * PRICE,
        "llama_full": full, "llama_share": full / LLAMA2[2],
        "wide": params([784, 1024, 10]), "budget_epochs": EPOCHS * PARAMS / params([784, 256, 10]),
    }


# ======== drawing ===========================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_SUPER = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _local(text_: str, lang: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else text_


def whole(n: float, lang: str) -> str:
    """A whole number with its thousands marked: 1,287,000, in Dutch 1.287.000."""
    return _local(f"{int(round(n)):,}", lang).replace("-", "−")


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals and its thousands marked: 21.6, in Dutch 21,6."""
    return _local(f"{x:,.{digits}f}", lang).replace("-", "−")


_WORDS = {"en": {9: "billion", 6: "million"}, "nl": {9: "miljard", 6: "miljoen"}}


def big(v: float, lang: str) -> str:
    """A large number for a picture: 18.3 billion, 13.1 million, 3.15 × 10²³; in Dutch 18,3 miljard."""
    a = abs(v)
    if a >= 1e12:
        exp = int(math.floor(math.log10(a)))
        mant = v / 10 ** exp
        if round(abs(mant), 2) >= 10:
            mant, exp = mant / 10, exp + 1
        return f"{number(mant, lang, 2)} × 10{str(exp).translate(_SUPER)}"
    for exp in (9, 6):
        if a >= 10 ** exp:
            m = v / 10 ** exp
            return f"{number(m, lang, 1 if abs(m) < 100 else 0)} {_WORDS[lang][exp]}"
    return whole(v, lang) if a >= 1 or v == 0 else f"{v:.2g}"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


_HALO = ";paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", halo: bool = False) -> str:
    """A text; with a halo, a line drawn before it stops short of the letters."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre{_HALO if halo else ""}" '
            f'xml:space="preserve">{html.escape(text_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1) -> str:
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}"/>')


def _rect(x: float, y: float, w: float, h: float, style: str, rx: float = 1.5) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" style="{style}"/>'


def _square(x: float, y: float, style: str) -> str:
    return _rect(x, y, 8, 8, style, 1)


_FORWARD = "fill:var(--ea-ink)"
_WEIGHTS = "fill:var(--ea-ink-2)"
_BACK = "fill:var(--ea-ink-3)"
_LIGHT = "fill:var(--ea-ink-3);opacity:0.3"
_OFF = "fill:var(--ea-loss)"

IDEA_TEXT = {
    "en": {"forward": "forward pass", "weights": "gradients of the weights", "back": "gradient back",
           "middle": "a layer after another layer: 6", "first": "the first layer of the digit network: 4",
           "none": "no layer before it", "unit": "FLOPs for each weight, for one example",
           "alt": "Two bars of FLOPs for each weight, for one example. A layer after another layer: 2 for the forward pass, 2 for the gradients of its weights and 2 for the gradient it passes back, 6 in all. The first layer of the digit network: 2 and 2, and nothing to pass back, 4 in all."},
    "nl": {"forward": "forward pass", "weights": "gradiënten van de weights", "back": "gradiënt terug",
           "middle": "een layer na een andere layer: 6", "first": "de eerste layer van het cijfer-netwerk: 4",
           "none": "geen eerdere layer", "unit": "FLOPs voor elke weight, voor één voorbeeld",
           "alt": "Twee balken met FLOPs voor elke weight, voor één voorbeeld. Een layer na een andere layer: 2 voor de forward pass, 2 voor de gradiënten van de weights en 2 voor de gradiënt die de layer terug doorgeeft, samen 6. De eerste layer van het cijfer-netwerk: 2 en 2, en niets om terug te geven, samen 4."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    unit = 300 / 6.4                       # px for one FLOP
    parts = []
    x = 6
    for key, style in [("forward", _FORWARD), ("weights", _WEIGHTS), ("back", _BACK)]:
        parts += [_square(x, 3, style), _t(x + 12, 10.5, w[key], 9.5, 400, "var(--ea-ink-2)")]
        x += 12 + 5.2 * len(w[key]) + 14
    ticks_y = 104
    for f in range(7):
        x = 6 + f * unit
        parts.append(_line(x, 30, x, ticks_y - 10, "var(--ea-line)", 0.6))
        parts.append(_t(x, ticks_y, str(f), 9, 400, "var(--ea-ink-3)", "middle"))
    for row, (label, pieces) in enumerate([(w["middle"], 3), (w["first"], 2)]):
        y = 34 + row * 34
        parts.append(_t(6, y + 2, label, 9.5, 600, "var(--ea-ink)", halo=True))
        for k, style in enumerate([_FORWARD, _WEIGHTS, _BACK][:pieces]):
            parts.append(_rect(6 + 2 * k * unit, y + 6, 2 * unit - 1, 12, style, 1))
        if pieces == 2:
            parts.append(_rect(6 + 4 * unit, y + 6, 2 * unit - 1, 12, _LIGHT, 1))
            parts.append(_t(6 + 5 * unit, y + 15.5, w["none"], 8.5, 600, "var(--ea-ink-2)", "middle"))
    parts.append(_t(6, ticks_y + 14, w["unit"], 9, 600, "var(--ea-ink-3)"))
    return _svg(ticks_y + 20, w["alt"], parts)


# ======== the pictures of the learner's functions ==========================================================================

RUNS = [("digits1", PARAMS, EXAMPLES, 1), ("digits10", PARAMS, EXAMPLES, EPOCHS), ("wide", 814_090, EXAMPLES, EPOCHS),
        ("gpt3", GPT3[0], GPT3[1], 1)]
SETUPS = [(256, SHARE), (1024, SHARE), (4096, SHARE), (1024, 1)]
NETWORKS = [("digits", SIZES), ("two", [784, 256, 256, 10]), ("three", [784, 1024, 1024, 1024, 10])]

YOURS_TEXT = {
    "en": {
        "flops": {"title": "Your FLOPs for four runs",
                  "intro": "Your `train_flops` for four training runs, on a scale where each line is 1,000 times the line before it. The mark on the last bar is what the GPT-3 paper reports.",
                  "names": {"digits1": "digit network, 1 epoch", "digits10": "digit network, 10 epochs",
                            "wide": "1,024 hidden units, 10 epochs", "gpt3": "GPT-3, 300 billion tokens"},
                  "paper": "paper",
                  "none": "Your `train_flops` gives no number for these runs yet.",
                  "right": "GPT-3 costs about 172,000 billion times as much as one epoch of the digit network. For GPT-3, your function gives 3.15 × 10²³ FLOPs, and its paper reports 3.14 × 10²³: the rule gets within 1%.",
                  "off": "For the run {name}, your function gives {got}, and the rule gives {want}.",
                  "unit": "FLOPs",
                  "alt": "Four bars on a scale from a billion to 10²⁴ FLOPs: the FLOPs of your train_flops for one epoch of the digit network, for 10 epochs, for 10 epochs of a network with 1,024 hidden units, and for GPT-3, with a mark at the 3.14 × 10²³ FLOPs of its paper."},
        "days": {"title": "Your days for GPT-3",
                 "intro": "Your `train_days` for the 3.15 × 10²³ FLOPs of GPT-3, on A100 GPUs that do at most 312 trillion FLOP/s each: for three numbers of GPUs with a share of 0.4, and once with a share of 1.",
                 "names": {"256-0.4": "256 GPUs, share 0.4", "1024-0.4": "1,024 GPUs, share 0.4",
                           "4096-0.4": "4,096 GPUs, share 0.4", "1024-1": "1,024 GPUs, share 1"},
                 "label": "{days} days, {hours} GPU hours",
                 "none": "Your `train_days` gives no number for these runs yet.",
                 "right": "Four times as many GPUs make the run four times as short, for the same 701,122 GPU hours: at 2 dollars an hour, about 1.4 million dollars. With a share of 1, the run would take 11.4 days, a share no real run reaches.",
                 "off": "For {name}, your function gives {got} days, and it should be {want}.",
                 "unit": "days",
                 "alt": "Four bars of days for training GPT-3 on A100 GPUs by your train_days: 256, 1,024 and 4,096 GPUs with a share of 0.4, and 1,024 GPUs with a share of 1, each with its GPU hours."},
        "count": {"title": "Your count against the rule",
                  "intro": "Your `step_flops` for one training step of 64 examples, for three MLPs, as a dark bar. The light bar behind it is the 6ND rule: 6 FLOPs per parameter per example.",
                  "names": {"digits": "the digit network: 784, 64, 10", "two": "784, then two layers of 256, 10",
                            "three": "784, then three layers of 1,024, 10"},
                  "label": "{n}, {p}% of the rule",
                  "none": "Your `step_flops` gives no number for these networks yet.",
                  "right": "The more of its layers pass a gradient back, the closer a network gets to the rule: 67% for the digit network, 91% with three layers of 1,024. PyTorch's FlopCounterMode counts the same numbers as your function.",
                  "off": "For {name}, your function gives {got}, and PyTorch counts {want}.",
                  "alt": "Three pairs of bars, one pair per MLP: a light bar for the 6ND rule and a dark bar for your step_flops, for one training step of 64 examples. The digit network gets 67% of the rule, two layers of 256 75%, three layers of 1,024 91%."},
    },
    "nl": {
        "flops": {"title": "Jouw FLOPs voor vier runs",
                  "intro": "Je `train_flops` voor vier trainingsruns, op een schaal waarop elke lijn 1.000 keer zoveel is als de lijn ernaast. Het streepje op de laatste balk is wat de paper over GPT-3 meldt.",
                  "names": {"digits1": "cijfer-netwerk, 1 epoch", "digits10": "cijfer-netwerk, 10 epochs",
                            "wide": "1.024 hidden units, 10 epochs", "gpt3": "GPT-3, 300 miljard tokens"},
                  "paper": "paper",
                  "none": "Je `train_flops` geeft nog geen getal voor deze runs.",
                  "right": "GPT-3 kost ongeveer 172.000 miljard keer zoveel als één epoch van het cijfer-netwerk. Voor GPT-3 geeft je functie 3,15 × 10²³ FLOPs, en de paper meldt 3,14 × 10²³: de vuistregel zit er minder dan 1% naast.",
                  "off": "Voor de run {name} geeft je functie {got}, en de vuistregel geeft {want}.",
                  "unit": "FLOPs",
                  "alt": "Vier balken op een schaal van een miljard tot 10²⁴ FLOPs: de FLOPs van je train_flops voor één epoch van het cijfer-netwerk, voor 10 epochs, voor 10 epochs van een netwerk met 1.024 hidden units, en voor GPT-3, met een streepje bij de 3,14 × 10²³ FLOPs uit de paper."},
        "days": {"title": "Jouw dagen voor GPT-3",
                 "intro": "Je `train_days` voor de 3,15 × 10²³ FLOPs van GPT-3, op A100-GPU's van elk hoogstens 312 biljoen FLOP/s: voor drie aantallen GPU's met een deel van 0,4, en één keer met een deel van 1.",
                 "names": {"256-0.4": "256 GPU's, deel 0,4", "1024-0.4": "1.024 GPU's, deel 0,4",
                           "4096-0.4": "4.096 GPU's, deel 0,4", "1024-1": "1.024 GPU's, deel 1"},
                 "label": "{days} dagen, {hours} GPU-uren",
                 "none": "Je `train_days` geeft nog geen getal voor deze runs.",
                 "right": "Met vier keer zoveel GPU's duurt de run vier keer zo kort, voor dezelfde 701.122 GPU-uren: bij 2 dollar per uur ongeveer 1,4 miljoen dollar. Met een deel van 1 zou de run 11,4 dagen duren, een deel dat geen echte run haalt.",
                 "off": "Voor {name} geeft je functie {got} dagen, en het moet {want} zijn.",
                 "unit": "dagen",
                 "alt": "Vier balken met de duur in dagen van de training van GPT-3 op A100-GPU's volgens je train_days: 256, 1.024 en 4.096 GPU's met een deel van 0,4, en 1.024 GPU's met een deel van 1, elk met de GPU-uren."},
        "count": {"title": "Jouw telling naast de vuistregel",
                  "intro": "Je `step_flops` voor één trainingsstap van 64 voorbeelden, voor drie MLP's, als donkere balk. De lichte balk erachter is de 6ND-vuistregel: 6 FLOPs per parameter per voorbeeld.",
                  "names": {"digits": "het cijfer-netwerk: 784, 64, 10", "two": "784, dan twee layers van 256, 10",
                            "three": "784, dan drie layers van 1.024, 10"},
                  "label": "{n}, {p}% van de vuistregel",
                  "none": "Je `step_flops` geeft nog geen getal voor deze netwerken.",
                  "right": "Hoe meer layers een gradiënt terug doorgeven, hoe dichter een netwerk bij de vuistregel komt: 67% voor het cijfer-netwerk, 91% met drie layers van 1.024. FlopCounterMode van PyTorch telt dezelfde getallen als je functie.",
                  "off": "Voor {name} geeft je functie {got}, en PyTorch telt {want}.",
                  "alt": "Drie paren balken, één paar per MLP: een lichte balk voor de 6ND-vuistregel en een donkere balk voor je step_flops, voor één trainingsstap van 64 voorbeelden. Het cijfer-netwerk komt op 67% van de vuistregel, twee layers van 256 op 75%, drie layers van 1.024 op 91%."},
    },
}


_STOPPED = object()   # what _call gives for a function that stopped with an error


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


def _real(v):
    """v as a float when it is one finite number (not a bool), else None."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        try:
            import numpy as np
            if isinstance(v, np.ndarray) and v.size == 1 and v.dtype.kind in "iuf":
                v = v.item()
            elif isinstance(v, (np.integer, np.floating)):
                v = v.item()
            else:
                return None
        except ImportError:
            return None
    try:
        v = float(v)
    except (OverflowError, ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None


def _code_number(v) -> str:
    """A number the way code writes it: 369.0, 18320400000, 3.15e+23."""
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if isinstance(v, int) and not isinstance(v, bool) and abs(v) < 10 ** 30:
        return str(v)
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r))
    return repr(r) if 1e-4 <= abs(r) < 1e15 or r == 0 else f"{r:.6g}"


def _shown(v) -> str:
    return f"`{_code_number(v)}`"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-30)


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _values(fn, calls: list):
    """The learner's function on each of the calls, as floats; None when one gives no finite number."""
    got = _call(lambda: [fn(*c) for c in calls]) if fn else _STOPPED
    if not isinstance(got, list):
        return None, None
    values = [_real(v) for v in got]
    return (None, None) if any(v is None for v in values) else (values, got)


def flops_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["flops"]
    values, raw = _values(_fn(seen), [(n_, d, e) for _, n_, d, e in RUNS])
    if values is None:
        return _none(w)
    low, high, x0, span = 9, 24, 6, 300          # 10⁹ to 10²⁴ over 300 px

    def x_of(v):
        if v <= 0:
            return x0
        return x0 + span * (min(max(math.log10(v), low - 0.5), high + 0.5) - low) / (high - low)

    top_, row = 6, 34
    bottom = top_ + len(RUNS) * row
    parts = []
    for k in range(0, high - low + 1, 3):
        x = x0 + span * k / (high - low)
        parts.append(_line(x, top_, x, bottom, "var(--ea-line)", 0.6))
        parts.append(_t(x, bottom + 12, "10" + str(low + k).translate(_SUPER), 9, 400, "var(--ea-ink-3)",
                        "middle" if k else "start"))
    said = w["right"]
    for k, ((key, n_, d, e), v, r) in enumerate(zip(RUNS, values, raw)):
        y = top_ + k * row
        want = train_flops(n_, d, e)
        off = not _close(v, want)
        parts.append(_t(x0, y + 11, w["names"][key], 9.5, 600, "var(--ea-ink)", halo=True))
        end = x_of(v)
        parts.append(_rect(x0, y + 15, max(end - x0, 1.5), 10, _OFF if off else _WEIGHTS, 1.5))
        label = big(v, lang)
        if end + 4 + 6.2 * len(label) < 328:
            parts.append(_t(end + 4, y + 24, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", halo=True))
        else:
            parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)", "end",
                            halo=True))
        if key == "gpt3":
            xm = x_of(GPT3_REPORTED)
            parts.append(_line(xm, y + 12, xm, y + 28, "var(--ea-ink)", 1.5))
        if off and said == w["right"]:
            said = w["off"].format(name=w["names"][key], got=_shown(r), want=_shown(want))
    parts.append(_t(x0, bottom + 24, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = (_note(w["intro"]) + _svg(bottom + 30, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


def _setup_key(gpus, share_) -> str:
    return f"{gpus}-{share_:g}"


def days_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["days"]
    flops = train_flops(GPT3[0], GPT3[1], 1)
    values, raw = _values(_fn(seen), [(flops, A100, s, g) for g, s in SETUPS])
    if values is None:
        return _none(w)
    most = train_days(flops, A100, SHARE, SETUPS[0][0])
    scale, top_, row = 280 / most, 4, 34
    parts, said = [], w["right"]
    for k, ((gpus, share_), v, r) in enumerate(zip(SETUPS, values, raw)):
        y = top_ + k * row
        want = train_days(flops, A100, share_, gpus)
        off = not _close(v, want)
        name = w["names"][_setup_key(gpus, share_)]
        parts.append(_t(6, y + 11, name, 9.5, 600, "var(--ea-ink)"))
        label = w["label"].format(days=number(v, lang, 1), hours=whole(v * 24 * gpus, lang)) if abs(v) < 1e9 \
            else _code_number(r)
        parts.append(_t(324, y + 11, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", "end"))
        width = max(min(v, 1.12 * most) * scale, 1.5) if v > 0 else 1.5
        parts.append(_rect(6, y + 15, width, 10, _OFF if off else _WEIGHTS, 1.5))
        if off and said == w["right"]:
            said = w["off"].format(name=name, got=_shown(r), want=_shown(want))
    bottom = top_ + len(SETUPS) * row
    for d in (0, 30, 60, 90, 120):
        x = 6 + d * scale
        parts.append(_t(x, bottom + 8, str(d), 9, 400, "var(--ea-ink-3)", "middle" if d else "start"))
    parts.append(_t(6, bottom + 21, w["unit"], 9, 600, "var(--ea-ink-3)"))
    body = (_note(w["intro"]) + _svg(bottom + 27, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


def count_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["count"]
    values, raw = _values(_fn(seen), [(list(s), BATCH) for _, s in NETWORKS])
    if values is None:
        return _none(w)
    full, top_, row = 280, 4, 46
    parts, said = [], w["right"]
    for k, ((key, sizes), v, r) in enumerate(zip(NETWORKS, values, raw)):
        y = top_ + k * row
        want, rule = step_flops(sizes, BATCH), rule_step(sizes, BATCH)
        off = not _close(v, want)
        name = w["names"][key]
        parts.append(_t(6, y + 11, name, 9.5, 600, "var(--ea-ink)"))
        p = 100 * v / rule
        label = w["label"].format(n=big(v, lang), p=number(p, lang, 0)) if abs(p) < 1e6 else _code_number(r)
        parts.append(_rect(6, y + 15, full, 12, _LIGHT, 1.5))
        width = max(min(p / 100, 1.15) * full, 1.5) if v > 0 else 1.5
        parts.append(_rect(6, y + 17, width, 8, _OFF if off else _FORWARD, 1.5))
        parts.append(_t(6, y + 39, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)"))
        if off and said == w["right"]:
            said = w["off"].format(name=name, got=_shown(r), want=_shown(want))
    bottom = top_ + len(NETWORKS) * row - 4
    body = (_note(w["intro"]) + _svg(bottom + 2, w["alt"], parts)
            + _note(said, _UI if said == w["right"] else _LOSS_UI))
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: how much of the learner's computer one training step uses ===========================================

def demo() -> dict:
    """A product of two 512 x 512 matrices (fastest of ten), and for each hidden layer of WIDTHS the FLOPs of one training
    step of 64 digits, as FlopCounterMode counts them, and the median time of 30 such steps."""
    import numpy as np
    import torch
    from torch import nn
    from torch.utils.flop_counter import FlopCounterMode

    with np.load(DIGITS) as data:
        X = torch.tensor(data["train_images"], dtype=torch.float32) / 255
        y = torch.tensor(data["train_labels"], dtype=torch.int64)
    a = torch.ones((512, 512))
    for _ in range(3):   # to warm up
        a @ a
    fastest = None
    for _ in range(10):
        start = time.perf_counter()
        a @ a
        took = time.perf_counter() - start
        fastest = took if fastest is None else min(fastest, took)
    out = {"product": 2 * 512 ** 3 / fastest, "widths": {}}
    for width in WIDTHS:
        torch.manual_seed(0)
        model = nn.Sequential(nn.Linear(784, width), nn.ReLU(), nn.Linear(width, 10))
        loss_fn = nn.CrossEntropyLoss()
        opt = torch.optim.SGD(model.parameters(), lr=0.5)

        def step(xb, yb):
            loss = loss_fn(model(xb), yb)
            opt.zero_grad()
            loss.backward()
            opt.step()

        with FlopCounterMode(display=False) as counter:
            step(X[:BATCH], y[:BATCH])
        for i in range(3):   # to warm up
            step(X[i * BATCH:(i + 1) * BATCH], y[i * BATCH:(i + 1) * BATCH])
        times = []
        for i in range(30):
            xb, yb = X[i * BATCH:(i + 1) * BATCH], y[i * BATCH:(i + 1) * BATCH]
            start = time.perf_counter()
            step(xb, yb)
            times.append(time.perf_counter() - start)
        out["widths"][width] = {"flops": counter.get_total_flops(), "seconds": statistics.median(times)}
    return out


DEMO_TEXT = {
    "en": {"row": "{w} hidden units", "label": "{f} billion FLOP/s, {p}%", "product": "512 × 512 product",
           "unit": "billions of FLOP/s; the line is a product of two 512 × 512 matrices",
           "said": "On your computer, a training step with 16 hidden units reaches {small} billion FLOP/s, {small_p}% of the {product} billion FLOP/s of a product of two 512 × 512 matrices. With 1,024 hidden units it reaches {large} billion FLOP/s, {large_p}%.",
           "alt": "Four bars, one per width of the hidden layer: the FLOP/s that one training step of 64 digits reached on your computer, beside a line for a product of two 512 × 512 matrices. The wider the layer, the more FLOP/s."},
    "nl": {"row": "{w} hidden units", "label": "{f} miljard FLOP/s, {p}%", "product": "product 512 × 512",
           "unit": "miljarden FLOP/s; de lijn is een product van twee matrices van 512 × 512",
           "said": "Op jouw computer haalt een trainingsstap met 16 hidden units {small} miljard FLOP/s, {small_p}% van de {product} miljard FLOP/s van een product van twee matrices van 512 × 512. Met 1.024 hidden units haalt de stap {large} miljard FLOP/s, {large_p}%.",
           "alt": "Vier balken, één per breedte van de hidden layer: de FLOP/s van één trainingsstap van 64 cijfers op jouw computer, naast een lijn voor een product van twee matrices van 512 × 512. Hoe breder de layer, hoe meer FLOP/s."},
}


def _reached(measured: dict, width: int) -> float:
    m = measured["widths"][width]
    return m["flops"] / m["seconds"]


def demo_picture(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    product = measured["product"]
    scale, top_, row = 250 / product, 16, 32
    x_product = 6 + product * scale
    bottom = top_ + len(WIDTHS) * row
    parts = [_line(x_product, 12, x_product, bottom, "var(--ea-ink-3)", 1),
             _t(min(x_product + 60, 324), 9, w["product"] + ": " + number(product / 1e9, lang, 0), 9, 600,
                "var(--ea-ink-2)", "end")]
    for k, width in enumerate(WIDTHS):
        y = top_ + k * row
        fps = _reached(measured, width)
        parts.append(_t(6, y + 11, w["row"].format(w=whole(width, lang)), 9.5, 600, "var(--ea-ink)", halo=True))
        parts.append(_t(324, y + 11, w["label"].format(f=number(fps / 1e9, lang, 1), p=number(100 * fps / product, lang, 0)),
                        9, 600, "var(--ea-ink-2)", "end", halo=True))
        parts.append(_rect(6, y + 15, max(min(fps, 1.25 * product) * scale, 1.5), 10, _WEIGHTS, 1.5))
    parts.append(_t(6, bottom + 10, w["unit"], 9, 600, "var(--ea-ink-3)"))
    return _svg(bottom + 16, w["alt"], parts)


def demo_say(measured: dict, lang: str) -> str:
    lang = _lang(lang)
    product = measured["product"]
    small, large = _reached(measured, WIDTHS[0]), _reached(measured, WIDTHS[-1])
    return DEMO_TEXT[lang]["said"].format(small=number(small / 1e9, lang, 1), small_p=number(100 * small / product, lang, 0),
                                          product=number(product / 1e9, lang, 0), large=number(large / 1e9, lang, 1),
                                          large_p=number(100 * large / product, lang, 0))


# ======== the exercises =======================================================================================================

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


def _show_number(v) -> str:
    text_ = _code_number(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_number(a, b) -> bool:
    """The same number, within one part in a billion."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


class _Written(float):
    """A number that a check message writes the way the lesson does, such as 3.15e23. The learner's code gets a plain
    float."""

    def __new__(cls, value, text_):
        out = float.__new__(cls, value)
        out.text = text_
        return out

    def __repr__(self):
        return self.text

    def __deepcopy__(self, memo):
        return float(self)


def _flops(line: str) -> str:
    return f"def train_flops(n_params, n_examples, epochs):\n    return {line}\n"


_F_START = _flops("...")
_F = _flops("6 * n_params * n_examples * epochs")
_F_FORWARD = _flops("2 * n_params * n_examples * epochs")
_F_BACKWARD = _flops("4 * n_params * n_examples * epochs")
_F_NO_EPOCHS = _flops("6 * n_params * n_examples")
_F_PLUS = _flops("6 * n_params * n_examples + epochs")


def _days(line: str) -> str:
    return ("def train_days(flops, flop_per_second, share, gpus):\n"
            "    # the FLOPs that all GPUs together really do in one second\n"
            f"    per_second = {line}\n"
            "    return flops / per_second / (24 * 3600)\n")


_D_START = _days("...")
_D = _days("flop_per_second * share * gpus")
_D_NO_SHARE = _days("flop_per_second * gpus")
_D_DIVIDE = _days("flop_per_second / share * gpus")
_D_NO_GPUS = _days("flop_per_second * share")


def _count(line: str) -> str:
    return ("def step_flops(sizes, batch):\n"
            "    flops = 0\n"
            "    for i in range(len(sizes) - 1):\n"
            "        weights = sizes[i] * sizes[i + 1]   # the weights of layer i\n"
            "        if i == 0:\n"
            "            passes = 2    # the forward pass and the gradients of the weights\n"
            "        else:\n"
            "            passes = 3    # and a gradient back to the layer before\n"
            f"        flops = {line}\n"
            "    return flops\n")


_C_START = _count("...")
_C = _count("flops + 2 * weights * batch * passes")
_C_NO_TWO = _count("flops + weights * batch * passes")
_C_NO_BATCH = _count("flops + 2 * weights * passes")
_C_RESET = _count("2 * weights * batch * passes")
_C_RULE = _count("flops + 6 * weights * batch")
_C_FORWARD = _count("flops + 2 * weights * batch")

_GPT3_FLOPS = _Written(3.15e23, "3.15e23")
_A100 = _Written(312e12, "312e12")

EXERCISES = {
    "flops": FunctionBox(
        name="flops",
        function="train_flops",
        start=_F_START,
        solution=_F,
        show=_show_number,
        compare=_same_number,
        visible=[(PARAMS, EXAMPLES, EPOCHS)],
        hidden=[(1000, 100, 1), (175_000_000_000, 300_000_000_000, 1), (3, 7, 2), (1, 1, 1), (50, 0, 4)],
        first=[_DOTS],
        picture=flops_picture,
        mistakes=[
            Mistake("forward", wrong=_F_FORWARD,
                    en="`{call}` gives {got}, and it should give {want}: that counts the forward pass only, 2 FLOPs per parameter per example. What does the backward pass add?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je alleen de forward pass, 2 FLOPs per parameter per voorbeeld. Wat komt er met de backward pass bij?"),
            Mistake("backward", wrong=_F_BACKWARD,
                    en="`{call}` gives {got}, and it should give {want}: that counts the backward pass only, 4 FLOPs per parameter per example. Where is the forward pass?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je alleen de backward pass, 4 FLOPs per parameter per voorbeeld. Waar is de forward pass?"),
            Mistake("no-epochs", wrong=_F_NO_EPOCHS,
                    en="`{call}` gives {got}, and it should give {want}: that is one epoch. How often does the run go over the examples?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is één epoch. Hoe vaak gaat de run over de voorbeelden?"),
            Mistake("plus-epochs", wrong=_F_PLUS,
                    en="`{call}` gives {got}, and it should give {want}: that adds the epochs to the FLOPs of one epoch. What does a second epoch cost?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de epochs op bij de FLOPs van één epoch. Wat kost een tweede epoch?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the FLOPs of the whole run: 6 for every parameter, for every example, in every epoch.",
                      "nl": "Vervang de `...` door de FLOPs van de hele run: 6 voor elke parameter, voor elk voorbeeld, in elke epoch."},
            "arguments": {"en": "The check calls `{call}`, with three numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(n_params, n_examples, epochs)`?",
                          "nl": "De check roept `{call}` aan, met drie getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(n_params, n_examples, epochs)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your function multiply 6, `n_params`, `n_examples` and `epochs`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldigt je functie 6, `n_params`, `n_examples` en `epochs`?"},
            "almost": {"en": "Right for the digit network. But `{call}` gives {got}, and it should give {want}. Does your function use its three arguments, and no fixed number of parameters or examples?",
                       "nl": "Goed voor het cijfer-netwerk. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de drie argumenten, en geen vast aantal parameters of voorbeelden?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. Ten epochs of the digit network cost about 18.3 billion FLOPs by the rule. In the picture: how many FLOPs does the rule give for GPT-3, and how many does its paper report?",
                        "nl": "Goed in alle {n} gevallen. Tien epochs van het cijfer-netwerk kosten volgens de vuistregel ongeveer 18,3 miljard FLOPs. In het plaatje: hoeveel FLOPs geeft de vuistregel voor GPT-3, en hoeveel meldt de paper?"},
        },
    ),
    "days": FunctionBox(
        name="days",
        function="train_days",
        start=_D_START,
        solution=_D,
        show=_show_number,
        compare=_same_number,
        visible=[(_GPT3_FLOPS, _A100, SHARE, GPUS)],
        hidden=[(86400, 1, 1, 1), (100, 10, 0.5, 2), (_Written(8.4e23, "8.4e23"), _A100, 0.43, 2048),
                (_Written(6e18, "6e18"), _Written(1e12, "1e12"), 0.25, 4)],
        first=[_DOTS],
        picture=days_picture,
        mistakes=[
            Mistake("no-share", wrong=_D_NO_SHARE,
                    en="`{call}` gives {got}, and it should give {want}: that is the run at the most FLOP/s the GPUs can do. Which part of it does a real run reach?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de run bij het hoogste aantal FLOP/s van de GPU's. Welk deel daarvan haalt een echte run?"),
            Mistake("divide-share", wrong=_D_DIVIDE,
                    en="`{call}` gives {got}, and it should give {want}: dividing by `share` makes the GPUs faster than they can be. Is a part of the FLOP/s more or less than all of them?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: delen door `share` maakt de GPU's sneller dan mogelijk is. Is een deel van de FLOP/s meer of minder dan alles?"),
            Mistake("no-gpus", wrong=_D_NO_GPUS,
                    en="`{call}` gives {got}, and it should give {want}: that is the run on one GPU. How many FLOPs do `gpus` GPUs do together in a second?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de run op één GPU. Hoeveel FLOPs doen `gpus` GPU's samen in een seconde?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the FLOPs that all GPUs together really do in one second.",
                      "nl": "Vervang de `...` door de FLOPs die alle GPU's samen echt doen in één seconde."},
            "arguments": {"en": "The check calls `{call}`, with four numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(flops, flop_per_second, share, gpus)`?",
                          "nl": "De check roept `{call}` aan, met vier getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(flops, flop_per_second, share, gpus)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `per_second` the FLOP/s of one GPU, times the share it really reaches, times the number of GPUs?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `per_second` de FLOP/s van één GPU, keer het deel dat de GPU echt haalt, keer het aantal GPU's?"},
            "almost": {"en": "Right for GPT-3. But `{call}` gives {got}, and it should give {want}. Does your function use its four arguments, and no fixed numbers?",
                       "nl": "Goed voor GPT-3. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de vier argumenten, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return flops / per_second / (24 * 3600)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return flops / per_second / (24 * 3600)`?"},
            "correct": {"en": "Right in all {n} cases. On 1,024 A100 GPUs at a share of 0.4, GPT-3 takes about 28.5 days. In the picture: what happens to the days and to the GPU hours with four times as many GPUs?",
                        "nl": "Goed in alle {n} gevallen. Op 1.024 A100-GPU's met een deel van 0,4 duurt GPT-3 ongeveer 28,5 dagen. In het plaatje: wat gebeurt er met de dagen en met de GPU-uren bij vier keer zoveel GPU's?"},
        },
    ),
    "count": FunctionBox(
        name="count",
        function="step_flops",
        start=_C_START,
        solution=_C,
        show=_show_number,
        compare=_same_number,
        visible=[(SIZES, BATCH)],
        hidden=[([784, 256, 10], 64), ([784, 64, 64, 10], 64), ([10, 5], 1), ([3, 7, 2], 4), ([2, 3, 4, 5], 2),
                ([5], 3)],
        first=[_DOTS],
        picture=count_picture,
        mistakes=[
            Mistake("no-two", wrong=_C_NO_TWO,
                    en="`{call}` gives {got}, and it should give {want}: that is half. How many FLOPs is one multiplication with one addition?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de helft. Hoeveel FLOPs zijn één vermenigvuldiging en één optelling?"),
            Mistake("no-batch", wrong=_C_NO_BATCH,
                    en="`{call}` gives {got}, and it should give {want}: that is one example. How many examples does one step work on?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is één voorbeeld. Met hoeveel voorbeelden werkt één stap?"),
            Mistake("reset", wrong=_C_RESET,
                    en="`{call}` gives {got}, and it should give {want}: that puts a new number in `flops`, so only the last layer is left. How do you add to the count so far?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo zet je een nieuw getal in `flops`, dus blijft alleen de laatste layer over. Hoe tel je op bij de telling tot nu toe?"),
            Mistake("rule", wrong=_C_RULE,
                    en="`{call}` gives {got}, and it should give {want}: that is the rule, with 6 FLOPs per weight in every layer. How many does the first layer need, with `passes` at 2?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is de vuistregel, met 6 FLOPs per weight in elke layer. Hoeveel heeft de eerste layer nodig, met `passes` op 2?"),
            Mistake("forward", wrong=_C_FORWARD,
                    en="`{call}` gives {got}, and it should give {want}: that is the forward pass only. How many times does a layer use each weight in a training step?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is alleen de forward pass. Hoeveel keer gebruikt een layer elke weight in een trainingsstap?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `flops` grows by the FLOPs of layer `i`: 2 for each weight, for each example, in each of its `passes`.",
                      "nl": "Vervang de `...` zodat `flops` groeit met de FLOPs van layer `i`: 2 voor elke weight, voor elk voorbeeld, in elk van de `passes`."},
            "arguments": {"en": "The check calls `{call}`, with a list of layer sizes and the size of a mini-batch, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(sizes, batch)`?",
                          "nl": "De check roept `{call}` aan, met een lijst van groottes van layers en de grootte van een mini-batch, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(sizes, batch)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does each layer add 2 FLOPs for each of its `weights`, for each example of `batch`, in each of its `passes`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Telt elke layer 2 FLOPs op voor elk van de `weights`, voor elk voorbeeld van `batch`, in elk van de `passes`?"},
            "almost": {"en": "Right for the digit network. But `{call}` gives {got}, and it should give {want}. Does your function count the layers of `sizes`, and give no fixed number?",
                       "nl": "Goed voor het cijfer-netwerk. Maar `{call}` geeft {got}, en het moet {want} zijn. Telt je functie de layers van `sizes`, en geeft de functie geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return flops`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return flops`?"},
            "correct": {"en": "Right in all {n} cases. For one step of 64 digits, your function counts 13,090,816 FLOPs, the same as PyTorch's FlopCounterMode. In the picture: which network gets closest to the rule?",
                        "nl": "Goed in alle {n} gevallen. Voor één stap van 64 cijfers telt je functie 13.090.816 FLOPs, net als FlopCounterMode van PyTorch. In het plaatje: welk netwerk komt het dichtst bij de vuistregel?"},
        },
    ),
}

# The lesson is done when these are correct. "budget" is the choice question after the demo.
REQUIRED = ["flops", "days", "count", "budget"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("flops", _F_START, "empty", None),
    ("flops", "", "empty", None),
    ("flops", _F, "correct", None),
    ("flops", _flops("n_params * n_examples * epochs * 6"), "correct", None),
    ("flops", "def train_flops(n_params, n_examples, epochs):\n    d = n_examples * epochs\n    return 6 * n_params * d\n",
     "correct", None),
    ("flops", _F_FORWARD, "wrong", "forward"),
    ("flops", _F_BACKWARD, "wrong", "backward"),
    ("flops", _F_NO_EPOCHS, "wrong", "no-epochs"),
    ("flops", _F_PLUS, "wrong", "plus-epochs"),
    ("flops", _flops("18320400000"), "almost", None),
    ("flops", _flops("6 * n_param * n_examples * epochs"), "error", None),
    ("flops", _flops("6 * n_params + n_examples + epochs"), "wrong", None),
    ("flops", _F.replace("(n_params, n_examples, epochs)", "(n_params, n_examples)"), "error", "arguments"),
    ("flops", _F.replace("    return ", "    flops = "), "wrong", "no-return"),
    ("flops", _F.replace("    return ", "    print(").replace("epochs\n", "epochs)\n"), "wrong", "prints"),
    ("flops", _F.replace("    return 6", "    extra = ...\n    return 6"), "wrong", "dots-left"),
    ("flops", "x = 1\n", "wrong", "no-function"),
    ("days", _D_START, "empty", None),
    ("days", "", "empty", None),
    ("days", _D, "correct", None),
    ("days", _days("gpus * share * flop_per_second"), "correct", None),
    ("days", "def train_days(flops, flop_per_second, share, gpus):\n    seconds = flops / (flop_per_second * share * gpus)\n"
             "    return seconds / 86400\n", "correct", None),
    ("days", _D_NO_SHARE, "wrong", "no-share"),
    ("days", _D_DIVIDE, "wrong", "divide-share"),
    ("days", _D_NO_GPUS, "wrong", "no-gpus"),
    ("days", "def train_days(flops, flop_per_second, share, gpus):\n    return " + repr(train_days(3.15e23, 312e12, 0.4, 1024))
             + "\n", "almost", None),
    ("days", _days("flop_per_second * share * gpu"), "error", None),
    ("days", _days("flop_per_second * share + gpus"), "wrong", None),
    ("days", _D.replace("(flops, flop_per_second, share, gpus)", "(flops, flop_per_second, share)"), "error", "arguments"),
    ("days", _D.replace("    return flops / per_second / (24 * 3600)\n", ""), "wrong", "no-return"),
    ("days", _D.replace("    return flops / per_second / (24 * 3600)\n", "    print(flops / per_second / (24 * 3600))\n"),
     "wrong", "prints"),
    ("days", _D.replace("    return flops", "    extra = ...\n    return flops"), "wrong", "dots-left"),
    ("days", "x = 1\n", "wrong", "no-function"),
    ("count", _C_START, "empty", None),
    ("count", "", "empty", None),
    ("count", _C, "correct", None),
    ("count", _count("flops + passes * 2 * batch * weights"), "correct", None),
    ("count", "def step_flops(sizes, batch):\n    flops = 0\n    for i in range(len(sizes) - 1):\n"
              "        flops = flops + 6 * sizes[i] * sizes[i + 1] * batch\n        if i == 0:\n"
              "            flops = flops - 2 * sizes[i] * sizes[i + 1] * batch\n    return flops\n", "correct", None),
    ("count", _C_NO_TWO, "wrong", "no-two"),
    ("count", _C_NO_BATCH, "wrong", "no-batch"),
    ("count", _C_RESET, "wrong", "reset"),
    ("count", _C_RULE, "wrong", "rule"),
    ("count", _C_FORWARD, "wrong", "forward"),
    ("count", "def step_flops(sizes, batch):\n    return 13090816\n", "almost", None),
    ("count", _count("flops + 2 * weight * batch * passes"), "error", None),
    ("count", _count("flops + 2 * weights * batch * passes + 1"), "wrong", None),
    ("count", _C.replace("def step_flops(sizes, batch):", "def step_flops(sizes):"), "error", "arguments"),
    ("count", _C.replace("    return flops\n", ""), "wrong", "no-return"),
    ("count", _C.replace("    return flops\n", "    print(flops)\n"), "wrong", "prints"),
    ("count", _C.replace("    return flops\n", "    extra = ...\n    return flops\n"), "wrong", "dots-left"),
    ("count", "x = 1\n", "wrong", "no-function"),
]
