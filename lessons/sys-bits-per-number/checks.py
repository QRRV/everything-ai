# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-bits-per-number: the largest number of a float format, the scale that turns the
weights of a layer into small whole numbers, and what a number becomes in FP16 or BF16; the pictures of the learner's
functions, and the demo that stores the course's MLP for the handwritten digits in fewer and fewer bits.

The formats: FP32 and FP16 are those of IEEE 754 (1, 8, 23 and 1, 5, 10 bits); BF16 (1, 8, 7) comes from Google Brain
and is in PyTorch as torch.bfloat16; TF32 (1, 8, 10) is what NVIDIA GPUs since the A100 (2020) use inside a matrix
multiplication of FP32 tensors. The MLP is the one of the project lesson torch-mlp-digits, trained the same way, on the
first 6,000 training images of QMNIST (data/README.md), and measured on its first 1,000 test images.

Every value a learner's code gives back is shown through html.escape."""
import copy
import functools
from decimal import Decimal
import html
import math
import re

import numpy as np
import torch   # imported once, when the lesson opens: the first import takes longer than a check may
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from everything_ai import check, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-bits-per-number"
LANGS = ("en", "nl")

DATA = "data/qmnist-small.npz"   # the first 6,000 training and 1,000 test images of QMNIST: see data/README.md
HIDDEN, LR, EPOCHS, BATCH = 64, 0.5, 10, 64   # the MLP of torch-mlp-digits: 64 hidden neurons, 10 epochs of 64
FORMATS = {"FP32": (8, 23), "TF32": (8, 10), "BF16": (8, 7), "FP16": (5, 10)}   # exponent bits, mantissa bits
DTYPES = {"FP32": torch.float32, "BF16": torch.bfloat16, "FP16": torch.float16}
DEMO_BITS = [2, 3, 4, 5, 6, 8, 16, 32]   # the stops of the demo: 16 is BF16, the others below 16 are INT
SCALE_BYTES = 4   # each layer's scale is stored as one FP32 number, as are the biases
PICTURE_SECONDS = 3   # what the learner's function gets for all calls of a picture together


def largest(exponent_bits, mantissa_bits):
    top = 2 ** (exponent_bits - 1) - 1
    return (2 - 2 ** -mantissa_bits) * 2 ** top


def scale_of(w, bits):
    top = 2 ** (bits - 1) - 1
    return w.abs().max() / top


def stored(x, dtype):
    small = x.to(dtype)
    return small.to(torch.float32)


# ======== the course's MLP ====================================================================================================

@functools.lru_cache(maxsize=1)
def tensors():
    """The training images and labels and the test images and labels as tensors; every pixel divided by 255."""
    d = np.load(paths.ROOT / DATA)
    return (torch.tensor(d["train_images"], dtype=torch.float32) / 255, torch.tensor(d["train_labels"], dtype=torch.int64),
            torch.tensor(d["test_images"], dtype=torch.float32) / 255, torch.tensor(d["test_labels"], dtype=torch.int64))


class DigitsMLP(nn.Module):
    """The MLP of torch-mlp-digits: 784 pixels, a hidden layer with ReLU, and 10 logits."""
    def __init__(self, hidden):
        super().__init__()
        self.hidden = nn.Linear(784, hidden)
        self.out = nn.Linear(hidden, 10)

    def forward(self, x):
        return self.out(torch.relu(self.hidden(x)))


@functools.lru_cache(maxsize=1)
def trained() -> DigitsMLP:
    """The course's MLP, trained as in the demo of torch-mlp-digits, with the same seeds: the same model every time.
    It takes a second or two, once."""
    X, y, _, _ = tensors()
    torch.manual_seed(0)
    model = DigitsMLP(HIDDEN)
    loader = DataLoader(TensorDataset(X, y), batch_size=BATCH, shuffle=True)
    torch.manual_seed(2)
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.SGD(model.parameters(), lr=LR)
    for _ in range(EPOCHS):
        for xb, yb in loader:
            loss = loss_fn(model(xb), yb)
            opt.zero_grad()
            loss.backward()
            opt.step()
    model.eval()
    for p in model.parameters():
        p.requires_grad_(False)
    return model


def right(model) -> int:
    """How many of the 1,000 test digits the model reads right."""
    _, _, Xt, yt = tensors()
    with torch.no_grad():
        return int((model(Xt).argmax(dim=1) == yt).sum())


def in_format(model, dtype):
    """A copy of the model whose numbers are stored in dtype and computed with in FP32 again."""
    out = copy.deepcopy(model)
    with torch.no_grad():
        for p in out.parameters():
            p.copy_(p.to(dtype).to(torch.float32))
    return out


def as_integers(w, bits, scale):
    """The whole numbers of w in a format of `bits` bits with this scale: from -top to top."""
    top = 2 ** (bits - 1) - 1
    return torch.round(w / scale).clamp(-top, top)


def quantized(model, bits, scale=scale_of):
    """A copy of the model whose weights are whole numbers of `bits` bits times one scale per layer, as `scale`
    gives it; the biases stay as they are."""
    out = copy.deepcopy(model)
    with torch.no_grad():
        for layer in (out.hidden, out.out):
            s = float(scale(layer.weight, bits))
            layer.weight.copy_(as_integers(layer.weight, bits, s) * s)
    return out


def counts() -> dict:
    """The weights and the other numbers of the MLP: 784 · 64 + 64 · 10 weights, 64 + 10 biases."""
    model = trained()
    weights = model.hidden.weight.numel() + model.out.weight.numel()
    return {"weights": weights, "biases": sum(p.numel() for p in model.parameters()) - weights}


def kilobytes(bits: int) -> float:
    """The memory of the MLP with its weights in `bits` bits, in kilobytes of 1,000 bytes. A float format stores
    every number that way; an integer format stores the weights that way, and the biases and the two scales in FP32."""
    n = counts()
    if bits >= 16:
        return (n["weights"] + n["biases"]) * bits / 8 / 1000
    return (n["weights"] * bits / 8 + (n["biases"] + 2) * SCALE_BYTES) / 1000


def neuron() -> int:
    """The hidden neuron the demo draws: the one whose weights vary most, the clearest pattern."""
    return int(trained().hidden.weight.std(dim=1).argmax())


@functools.lru_cache(maxsize=1)
def results() -> dict:
    """What the MLP reads right in each format of the demo, and FP16 too."""
    model = trained()
    out = {32: right(model), 16: right(in_format(model, torch.bfloat16)), "fp16": right(in_format(model, torch.float16))}
    for bits in DEMO_BITS:
        if bits <= 8:
            out[bits] = right(quantized(model, bits))
    return out


def zero_share(bits: int) -> float:
    """The part of the hidden weights that becomes 0 in an integer format of `bits` bits."""
    w = trained().hidden.weight
    return float((as_integers(w, bits, float(scale_of(w, bits))) == 0).float().mean())


def facts() -> dict:
    """The numbers the lesson's texts print."""
    n = counts()
    return {
        "largest": {name: largest(*f) for name, f in FORMATS.items()},
        "step": {name: 2.0 ** -f[1] for name, f in FORMATS.items()},
        "weights": n["weights"], "biases": n["biases"], "numbers": n["weights"] + n["biases"],
        "kb": {bits: kilobytes(bits) for bits in DEMO_BITS},
        "right": results(),
        "zeros": {bits: zero_share(bits) for bits in (8, 4, 2)},
        "scale4": float(scale_of(trained().hidden.weight, 4)),
        "half_fp16": 2.0 ** -11, "half_bf16": 2.0 ** -8,
        "example": {name: stored(torch.tensor([300.0, 1 / 3, 1e-8]), d).tolist() for name, d in DTYPES.items()},
        "square": {name: float((torch.tensor(300.0).to(d) * torch.tensor(300.0).to(d)).float()) for name, d in DTYPES.items()},
    }


# ======== how numbers are written =============================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"
_SUPER = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
_PLAIN = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789−")
_RAISED = re.compile("[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+")   # an exponent, which a picture draws raised and smaller


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _dutch(text_: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".")


def _local(text_: str, lang: str) -> str:
    return _dutch(text_) if lang == "nl" else text_


def whole(n: int, lang: str) -> str:
    """A whole number with its thousands marked: 65,504, in Dutch 65.504; a minus as a real minus."""
    return _local(f"{n:,}", lang).replace("-", "−")


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals and its thousands marked: 203.6, in Dutch 203,6."""
    return _local(f"{x:,.{digits}f}", lang).replace("-", "−")


def power(p: int) -> str:
    """10 to the power p, as a label: 1, 10⁵, 10⁻⁸."""
    return "1" if p == 0 else "10" + str(p).translate(_SUPER)


def sci(x: float, lang: str, digits: int = 2) -> str:
    """A number in powers of 10: 3.4 × 10³⁸, in Dutch 3,4 × 10³⁸; 0 as 0."""
    if x == 0:
        return "0"
    p = math.floor(math.log10(abs(x)))
    m = x / 10 ** p
    if round(abs(m), digits - 1) >= 10:
        p, m = p + 1, m / 10
    return _local(f"{m:.{digits - 1}f}", lang).replace("-", "−") + " × 10" + str(p).translate(_SUPER)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code, and 10³⁸ gets a raised 38: fonts draw ³ and ⁸ unlike each other."""
    text_ = "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))
    return _RAISED.sub(lambda m: f"<sup>{m.group().translate(_PLAIN)}</sup>", text_)


def _raised(text_: str, size_: float) -> str:
    """Escaped SVG text in which an exponent such as the ³⁸ of 10³⁸ is drawn raised and smaller."""
    pieces = _RAISED.split(html.escape(text_))
    powers = _RAISED.findall(html.escape(text_))
    out = pieces[0]
    lift = 0.4 * size_
    for power_, rest in zip(powers, pieces[1:]):
        out += (f'<tspan dy="{-lift:.1f}" style="font-size:{0.72 * size_:.1f}px">{power_.translate(_PLAIN)}</tspan>'
                f'<tspan dy="{lift:.1f}">{rest}</tspan>')
    return out


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre" xml:space="preserve">{_raised(text_, size_)}</text>')


def _svg(height: float, alt: str, parts: list) -> str:
    return (f'<svg viewBox="0 0 330 {height:.0f}" role="img" aria-label="{html.escape(alt)}" style="{_SVG}">'
            f'{"".join(parts)}</svg>')


def _line(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-line)", width: float = 1,
          dash: str = "") -> str:
    dashed = f";stroke-dasharray:{dash}" if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'style="stroke:{stroke};stroke-width:{width}{dashed}"/>')


def _rect(x: float, y: float, w: float, h: float, style: str, rx: float = 1.5) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" style="{style}"/>'


def _dot(x: float, y: float, r: float, style: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="{style}"/>'


# ======== the picture of the idea: the bits of six formats ====================================================================

IDEA_TEXT = {
    "en": {"legend": {"sign": "sign", "exponent": "exponent", "mantissa": "mantissa or number"},
           "rows": {"FP32": "up to 3.4 × 10³⁸, steps of 1 part in 8.4 million",
                    "TF32": "the reach of FP32, the steps of FP16",
                    "BF16": "up to 3.4 × 10³⁸, steps of 1 part in 128",
                    "FP16": "up to 65,504, steps of 1 part in 1,024",
                    "INT8": "whole numbers from −127 to 127, times a scale",
                    "INT4": "whole numbers from −7 to 7, times a scale"},
           "alt": "Six bars of bits: FP32 with 1 sign bit, 8 exponent bits and 23 mantissa bits; TF32 with 1, 8 and 10; "
                  "BF16 with 1, 8 and 7; FP16 with 1, 5 and 10; INT8 with 8 bits for a whole number, and INT4 with 4."},
    "nl": {"legend": {"sign": "teken", "exponent": "exponent", "mantissa": "mantisse of getal"},
           "rows": {"FP32": "tot 3,4 × 10³⁸, stappen van 1 deel op 8,4 miljoen",
                    "TF32": "het bereik van FP32, de stappen van FP16",
                    "BF16": "tot 3,4 × 10³⁸, stappen van 1 deel op 128",
                    "FP16": "tot 65.504, stappen van 1 deel op 1.024",
                    "INT8": "gehele getallen van −127 tot 127, keer een schaal",
                    "INT4": "gehele getallen van −7 tot 7, keer een schaal"},
           "alt": "Zes balken met bits: FP32 met 1 bit voor het teken, 8 bits exponent en 23 bits mantisse; TF32 met 1, "
                  "8 en 10; BF16 met 1, 8 en 7; FP16 met 1, 5 en 10; INT8 met 8 bits voor een geheel getal, en INT4 met 4."},
}
_IDEA_ROWS = [("FP32", [("sign", 1), ("exponent", 8), ("mantissa", 23)]),
              ("TF32", [("sign", 1), ("exponent", 8), ("mantissa", 10)]),
              ("BF16", [("sign", 1), ("exponent", 8), ("mantissa", 7)]),
              ("FP16", [("sign", 1), ("exponent", 5), ("mantissa", 10)]),
              ("INT8", [("mantissa", 8)]),
              ("INT4", [("mantissa", 4)])]
_FILL = {"sign": "var(--ea-ink)", "exponent": "var(--ea-ink-3)", "mantissa": "var(--ea-ink-2)"}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = []
    x = 0.0
    for key in ("sign", "exponent", "mantissa"):
        parts.append(_rect(x, 6, 10, 10, f"fill:{_FILL[key]}", 1))
        parts.append(_t(x + 14, 15, w["legend"][key], 10.5, 400, "var(--ea-ink-2)"))
        x += 14 + 6.2 * len(w["legend"][key]) + 16
    x0 = 50
    for i, (name, segments) in enumerate(_IDEA_ROWS):
        y = 32 + i * 40
        parts.append(_t(0, y + 12, name, 12, 600))
        left = x0
        for key, n in segments:
            parts.append(_rect(left, y, 8 * n - 0.8, 16, f"fill:{_FILL[key]}", 1))
            if n > 1:
                parts.append(_t(left + 4 * n, y + 12, str(n), 10.5, 600, "var(--ea-page)", "middle"))
            left += 8 * n
        parts.append(_t(x0, y + 29, w["rows"][name], 10.5, 400, "var(--ea-ink-2)"))
    return _svg(32 + len(_IDEA_ROWS) * 40 - 4, w["alt"], parts)


# ======== the pictures of the learner's work ==================================================================================

YOURS_TEXT = {
    "en": {"largest": {
               "title": "Your formats on a map",
               "intro": "Each float format as a dot: to the right, the bigger its step between 1 and the next number; "
                        "up, the larger the largest number your `largest` gives for it. Both axes are log scales; an open "
                        "dot lies beyond the edge.",
               "x": "step after 1", "y": "largest number",
               "none": "Your `largest` stops with an error, takes too long, or does not give a number above 0 for each "
                       "format, so the picture waits.",
               "right": "BF16 reaches as far as FP32, with steps 65,536 times as big; FP16 takes smaller steps than BF16, "
                        "but stops at 65,504. TF32 combines the reach of FP32 with the steps of FP16.",
               "off": "Your function gives `{got}` for `{call}`, and {name} reaches `{want}`.",
               "alt": "Four dots on log scales, FP32, TF32, BF16 and FP16, with the step after 1 to the right and the "
                      "largest number as the learner's function gives it upward."},
           "scale": {
               "title": "Your scale on the hidden layer",
               "intro": "The 50,176 weights of the hidden layer of the course's MLP, counted per small range of values. "
                        "The orange lines are the 15 values of INT4 with the scale your `scale_of` gives: −7 to 7 times "
                        "your scale.",
               "x": "weight",
               "none": "Your `scale_of` stops with an error, takes too long, or does not give one number above 0 for "
                       "each layer, so the picture waits.",
               "said": "With your scale, the hidden layer in INT4 takes {used} different values, {cut} weights lie "
                       "beyond the outer lines and are cut off there, and the MLP reads {right} of the 1,000 test digits "
                       "right, against {full} in FP32.",
               "right": "Your scale puts the weight furthest from 0 on the outer line. Almost half of the weights lie "
                        "closer to 0 than half a step, and become 0.",
               "off": "For the hidden layer your function gives `{got}`, and the largest |w| divided by 7 is `{want}`.",
               "alt": "Bars with the number of weights of the hidden layer per range of values, from −0.35 to 0.35, "
                      "and orange lines at the 15 values of INT4 with the learner's scale."},
           "stored": {
               "title": "Your 16-bit numbers",
               "intro": "61 numbers from 10⁻⁹ to 10⁶, stored with your `stored` in FP16 and in BF16, and how far each "
                        "one ends up from the number, as a part of that number. Both axes are log scales.",
               "y": "error",
               "exact": "exact", "inf": "inf",
               "legend": {"FP16": "FP16", "BF16": "BF16"},
               "none": "Your `stored` stops with an error, takes too long, or does not give one number for each of the "
                       "61 numbers, so the picture waits.",
               "right": "FP16 is off by at most 1 part in 2,048 from 0.0001 to 65,504, but stores the smallest numbers "
                        "as 0 and everything above 65,504 as inf. BF16 is off by up to 1 part in 256, from 10⁻⁹ to 10⁶.",
               "off": "For `{x}` in {name}, your function gives `{got}`, and {name} stores `{want}`.",
               "alt": "Two rows of dots on log scales, one for FP16 and one for BF16: for each number from 10 to the power "
                      "−9 to 10 to the power 6, how far storing it moves it, as a part of the number."}},
    "nl": {"largest": {
               "title": "Je formaten op een kaart",
               "intro": "Elk float-formaat als stip: naar rechts de grotere stap tussen 1 en het volgende getal, naar "
                        "boven het grotere getal dat je `largest` als grootste geeft. Beide assen zijn logaritmisch; een "
                        "open stip ligt voorbij de rand.",
               "x": "stap na 1", "y": "grootste getal",
               "none": "Je `largest` stopt met een fout, duurt te lang, of geeft niet voor elk formaat een getal boven 0, "
                       "dus wacht het plaatje.",
               "right": "BF16 reikt net zo ver als FP32, met stappen van 65.536 keer zo groot; FP16 zet kleinere stappen "
                        "dan BF16, maar houdt op bij 65.504. TF32 combineert het bereik van FP32 met de stappen van FP16.",
               "off": "Je functie geeft `{got}` voor `{call}`, en {name} reikt tot `{want}`.",
               "alt": "Vier stippen op logaritmische schalen, FP32, TF32, BF16 en FP16, met naar rechts de stap na 1 en "
                      "naar boven het grootste getal volgens de functie van de leerling."},
           "scale": {
               "title": "Je schaal op de hidden layer",
               "intro": "De 50.176 weights van de hidden layer van het MLP van de course, geteld per klein stukje van de "
                        "waarden. De oranje lijnen zijn de 15 waarden van INT4 met de schaal uit je `scale_of`: −7 tot 7 "
                        "keer je schaal.",
               "x": "weight",
               "none": "Je `scale_of` stopt met een fout, duurt te lang, of geeft niet voor elke layer één getal boven 0, "
                       "dus wacht het plaatje.",
               "said": "Met je schaal neemt de hidden layer in INT4 {used} verschillende waarden aan. Er liggen {cut} "
                       "weights voorbij de buitenste lijnen en worden daar afgekapt, en het MLP leest {right} van de 1.000 "
                       "testcijfers goed, tegen {full} in FP32.",
               "right": "Je schaal zet de weight die het verst van 0 ligt op de buitenste lijn. Bijna de helft van de "
                        "weights ligt dichter bij 0 dan een halve stap, en wordt 0.",
               "off": "Voor de hidden layer geeft je functie `{got}`, en de grootste |w| gedeeld door 7 is `{want}`.",
               "alt": "Balken met het aantal weights van de hidden layer per stukje van de waarden, van −0,35 tot 0,35, "
                      "en oranje lijnen bij de 15 waarden van INT4 met de schaal van de leerling."},
           "stored": {
               "title": "Je getallen in 16 bits",
               "intro": "61 getallen van 10⁻⁹ tot 10⁶, met je `stored` bewaard in FP16 en in BF16, en hoe ver elk getal "
                        "daarna van het getal af ligt, als deel van dat getal. Beide assen zijn logaritmisch.",
               "y": "fout",
               "exact": "precies", "inf": "inf",
               "legend": {"FP16": "FP16", "BF16": "BF16"},
               "none": "Je `stored` stopt met een fout, duurt te lang, of geeft niet voor elk van de 61 getallen één getal, "
                       "dus wacht het plaatje.",
               "right": "FP16 zit van 0,0001 tot 65.504 hooguit 1 deel op 2.048 ernaast, maar bewaart de kleinste getallen "
                        "als 0 en alles boven 65.504 als inf. BF16 zit tot 1 deel op 256 ernaast, van 10⁻⁹ tot 10⁶.",
               "off": "Voor `{x}` in {name} geeft je functie `{got}`, en {name} bewaart `{want}`.",
               "alt": "Twee rijen stippen op logaritmische schalen, één voor FP16 en één voor BF16: voor elk getal van 10 "
                      "tot de macht −9 tot 10 tot de macht 6 hoe ver het bewaren het getal verschuift, als deel van het "
                      "getal."}},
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


def _number(v) -> bool:
    return isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_))


def _positive_log(v):
    """log10 of v when v is a number above 0, also an int too large for a float; else _STOPPED."""
    if isinstance(v, torch.Tensor) and v.numel() == 1 and v.dtype.is_floating_point:
        v = float(v)
    if not _number(v):
        return _STOPPED
    try:
        if isinstance(v, (int, np.integer)):
            return math.log10(int(v)) if v > 0 else _STOPPED
        v = float(v)
    except (OverflowError, ValueError):
        return _STOPPED
    return math.log10(v) if math.isfinite(v) and v > 0 else _STOPPED


def _scalar(v):
    """v as a float when it is one finite number above 0: a number, or a tensor or array holding one; else _STOPPED."""
    if isinstance(v, (torch.Tensor, np.ndarray)):
        if (v.size if isinstance(v, np.ndarray) else v.numel()) != 1:
            return _STOPPED
        if isinstance(v, torch.Tensor) and (v.dtype == torch.bool or v.is_complex()):
            return _STOPPED
        v = v.item()
    if not _number(v):
        return _STOPPED
    try:
        v = float(v)
    except OverflowError:
        return _STOPPED
    return v if math.isfinite(v) and v > 0 else _STOPPED


def _code_number(v) -> str:
    """A number the way code writes it: 65504, 0.04864, 4.295e+09."""
    if isinstance(v, torch.Tensor) and v.numel() == 1:
        v = v.item()
    if isinstance(v, (int, np.integer)) and not isinstance(v, (bool, np.bool_)):
        return str(int(v)) if abs(int(v)) < 10 ** 15 else f"{Decimal(int(v)):.4g}"
    if _number(v):
        v = float(v)
        return str(int(v)) if v.is_integer() and abs(v) < 1e15 else f"{v:.4g}"
    text_ = check._as_value(v)
    return text_ if len(text_) <= 60 else text_[:57] + "..."


def _map_x(step: float) -> float:
    return 52 + 236 * (math.log10(step) + 8) / 8


def _map_y(log_largest: float) -> float:
    return 150 - 128 * min(max(log_largest, 0.0), 40.0) / 40


def largest_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["largest"]
    fn = _fn(seen)
    got = _call(lambda: {name: fn(*f) for name, f in FORMATS.items()}) if fn else _STOPPED
    logs = {name: _positive_log(v) for name, v in got.items()} if isinstance(got, dict) else {}
    if not logs or any(v is _STOPPED for v in logs.values()):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    parts = []
    for p in (0, 10, 20, 30, 40):
        parts.append(_line(52, _map_y(p), 288, _map_y(p), "var(--ea-line)"))
        parts.append(_t(48, _map_y(p) + 3.5, power(p), 9.5, 400, "var(--ea-ink-3)", "end"))
    for p in (-8, -6, -4, -2, 0):
        parts.append(_line(_map_x(10.0 ** p), 22, _map_x(10.0 ** p), 150, "var(--ea-line)"))
        parts.append(_t(_map_x(10.0 ** p), 163, power(p), 9.5, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(288, 178, w["x"], 9.5, 400, "var(--ea-ink-2)", "end"))
    parts.append(_t(0, 12, w["y"], 9.5, 400, "var(--ea-ink-2)"))
    sides = {"FP32": "start", "TF32": "end", "BF16": "start", "FP16": "start"}
    for name, (_, m) in FORMATS.items():
        x, y = _map_x(2.0 ** -m), _map_y(logs[name])
        beyond = logs[name] > 40 or logs[name] < 0   # off the map: an open dot on its edge
        parts.append(_dot(x, y, 4, "fill:var(--ea-page);stroke:var(--ea-ink);stroke-width:1.5" if beyond
                          else "fill:var(--ea-ink)"))
        label = name
        dx = 7 if sides[name] == "start" else -7
        parts.append(_t(x + dx, y + (12 if y < 30 else -6), label, 10.5, 600, "var(--ea-ink)", sides[name]))
    said = w["right"]
    for name, f in FORMATS.items():
        want = largest(*f)
        mine = got[name]
        if not math.isclose(logs[name], math.log10(want), abs_tol=1e-9):
            said = w["off"].format(got=_code_number(mine), call=f"largest({f[0]}, {f[1]})", name=name,
                                   want=_code_number(want))
            break
    body = _note(w["intro"]) + _svg(184, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


_BINS, _SPAN = 40, 0.35   # the bars of the picture of scale_of: 40 ranges from -0.35 to 0.35


def scale_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["scale"]
    fn = _fn(seen)
    model = trained()
    layers = (model.hidden.weight, model.out.weight)
    got = _call(lambda: [fn(layer.clone(), 4) for layer in layers]) if fn else _STOPPED
    scales = [_scalar(v) for v in got] if isinstance(got, list) else [_STOPPED]
    if any(s is _STOPPED for s in scales):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    hidden = layers[0]
    q = as_integers(hidden, 4, scales[0])
    used = int(q.unique().numel())
    cut = int((hidden.abs() / scales[0] > 7.5).sum())
    mine = copy.deepcopy(model)
    with torch.no_grad():
        for layer, s in zip((mine.hidden, mine.out), scales):
            layer.weight.copy_(as_integers(layer.weight, 4, s) * s)
    reads = right(mine)
    counts_ = torch.histc(hidden, bins=_BINS, min=-_SPAN, max=_SPAN).tolist()
    x0, x1, y0, y1 = 40, 320, 140, 16
    top = max(counts_)

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (v + _SPAN) / (2 * _SPAN)

    parts = [_line(x0, y0, x1, y0, "var(--ea-ink-3)")]
    width = (x1 - x0) / _BINS
    for i, c in enumerate(counts_):
        h = (y0 - y1) * c / top
        parts.append(_rect(x0 + i * width + 0.4, y0 - h, width - 0.8, h, "fill:var(--ea-ink-3)", 0.5))
    for k in range(-7, 8):
        v = k * scales[0]
        if -_SPAN <= v <= _SPAN:
            parts.append(_line(x(v), y1 - 4, x(v), y0, "var(--ea-param)", 1.2))
    for v in (-0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3):
        parts.append(_t(x(v), y0 + 13, _local(f"{v:g}", lang).replace("-", "−"), 9.5, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(x1, y0 + 27, w["x"], 9.5, 400, "var(--ea-ink-2)", "end"))
    parts.append(_t(0, y1 + 4, whole(int(top), lang), 9.5, 400, "var(--ea-ink-3)"))
    parts.append(_t(0, y0, "0", 9.5, 400, "var(--ea-ink-3)"))
    said = w["said"].format(used=used, cut=whole(cut, lang), right=whole(reads, lang), full=whole(right(model), lang))
    want = float(scale_of(hidden, 4))
    if math.isclose(scales[0], want, rel_tol=1e-6):
        said += " " + w["right"]
    else:
        said += " " + w["off"].format(got=_code_number(scales[0]), want=_code_number(want))
    body = _note(w["intro"]) + _svg(y0 + 32, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


def picture_numbers() -> torch.Tensor:
    """The 61 numbers of the picture of stored: 10 to the power -9 to 10 to the power 6, four per power of 10."""
    return torch.logspace(-9, 6, 61)


def _as_floats(v, n: int):
    """v as n floats of a tensor, or None."""
    if isinstance(v, (str, bytes, dict)) or v is None:
        return None
    try:
        t = torch.as_tensor(v)
        if t.dtype == torch.bool or t.is_complex():
            return None
        t = t.to(torch.float32)
    except (TypeError, ValueError, RuntimeError, OverflowError):
        return None
    return t if t.shape == (n,) else None


def stored_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["stored"]
    fn = _fn(seen)
    xs = picture_numbers()
    names = ("FP16", "BF16")
    got = _call(lambda: [fn(xs.clone(), DTYPES[name]) for name in names]) if fn else _STOPPED
    outs = [_as_floats(v, len(xs)) for v in got] if isinstance(got, list) else [None]
    if any(o is None or bool(torch.isnan(o).any()) for o in outs):
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])
    x0, x1, y_inf, y_top, y_low, y_exact = 52, 318, 30, 44, 134, 150

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (math.log10(v) + 9) / 15

    def y(err: float) -> float:
        if math.isinf(err):
            return y_inf
        if err == 0:
            return y_exact
        return y_low - (y_low - y_top) * (min(max(math.log10(err), -5.0), 0.0) + 5) / 5

    parts = []
    for p in (0, -1, -2, -3, -4, -5):
        parts.append(_line(x0, y(10.0 ** p), x1, y(10.0 ** p), "var(--ea-line)"))
        parts.append(_t(x0 - 4, y(10.0 ** p) + 3.5, power(p), 9.5, 400, "var(--ea-ink-3)", "end"))
    parts.append(_t(x0 - 4, y_inf + 3.5, w["inf"], 9.5, 400, "var(--ea-ink-3)", "end"))
    parts.append(_t(x0 - 4, y_exact + 3.5, w["exact"], 9.5, 400, "var(--ea-ink-3)", "end"))
    for p in (-9, -6, -3, 0, 3, 6):
        parts.append(_t(x(10.0 ** p), y_exact + 17, power(p), 9.5, 400, "var(--ea-ink-3)", "middle"))
    styles = {"FP16": ("fill:var(--ea-ink)", -2.0), "BF16": ("fill:var(--ea-page);stroke:var(--ea-ink-2);stroke-width:1.2", 2.0)}
    for name, out in zip(names, outs):
        style, shift = styles[name]
        for v, s in zip(xs.tolist(), out.tolist()):
            err = math.inf if math.isinf(s) else abs(s - v) / v
            parts.append(_dot(x(v), y(err) + shift, 2.1, style))
    parts.append(_dot(x1 - 82, 10, 3, styles["FP16"][0]))
    parts.append(_t(x1 - 76, 13.5, w["legend"]["FP16"], 10.5, 600))
    parts.append(_dot(x1 - 36, 10, 3, styles["BF16"][0]))
    parts.append(_t(x1 - 30, 13.5, w["legend"]["BF16"], 10.5, 600, "var(--ea-ink-2)"))
    parts.append(_t(0, 13.5, w["y"], 9.5, 400, "var(--ea-ink-2)"))
    said = w["right"]
    for name, out in zip(names, outs):
        want = stored(xs, DTYPES[name])
        differs = ~((out == want) | (torch.isnan(out) & torch.isnan(want)))
        if bool(differs.any()):
            i = int(differs.nonzero()[0])
            said = w["off"].format(x=f"{float(xs[i]):.4g}", name=name, got=_code_number(float(out[i])),
                                   want=_code_number(float(want[i])))
            break
    body = _note(w["intro"]) + _svg(y_exact + 24, w["alt"], parts) + _note(said)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: the course's MLP in fewer and fewer bits ==================================================================

DEMO_TEXT = {
    "en": {"title": "The MLP in {name}",
           "caption": "one hidden neuron: its 784 weights",
           "memory": "memory", "reads": "test digits right", "values": "values per weight",
           "kb": "{kb} KB of {full} KB", "of": "{n} of 1,000",
           "many": {32: "4.3 billion", 16: "65,536"},
           "said": {32: "FP32: {kb} KB, and {right} of the 1,000 test digits right. Every weight keeps 7 digits.",
                    16: "BF16: half the memory, {kb} KB, and {right} right; FP16 gives {fp16}. Each weight moves by at "
                        "most 1 part in 256: too little to see.",
                    8: "INT8: a quarter of the memory, {kb} KB, and {right} right. 255 values per weight are plenty.",
                    6: "INT6: {kb} KB and {right} right, with 63 values per weight.",
                    5: "INT5: {kb} KB and {right} right, with 31 values per weight.",
                    4: "INT4: an eighth of the memory, {kb} KB, and {right} right. The neuron keeps its pattern, but "
                       "{zeros} of the hidden weights became 0.",
                    3: "INT3: {kb} KB and still {right} right, with only 7 values per weight.",
                    2: "INT2: {kb} KB, and only {right} right. Each weight is −1, 0 or 1 times the scale, and {zeros} of "
                       "the hidden weights became 0: the patterns are gone."},
           "alt": "On the left the 784 weights of one hidden neuron as a 28 by 28 image, orange for positive and gray for "
                  "negative, as the chosen format stores them; on the right the memory of the MLP, the test digits it "
                  "reads right, and how many values a weight can take."},
    "nl": {"title": "Het MLP in {name}",
           "caption": "één hidden neuron: de 784 weights",
           "memory": "geheugen", "reads": "testcijfers goed", "values": "waarden per weight",
           "kb": "{kb} KB van {full} KB", "of": "{n} van 1.000",
           "many": {32: "4,3 miljard", 16: "65.536"},
           "said": {32: "FP32: {kb} KB, en {right} van de 1.000 testcijfers goed. Elke weight houdt 7 cijfers.",
                    16: "BF16: half het geheugen, {kb} KB, en {right} goed; FP16 geeft {fp16}. Elke weight verschuift "
                        "hooguit 1 deel op 256: te weinig om te zien.",
                    8: "INT8: een kwart van het geheugen, {kb} KB, en {right} goed. 255 waarden per weight zijn ruim "
                       "genoeg.",
                    6: "INT6: {kb} KB en {right} goed, met 63 waarden per weight.",
                    5: "INT5: {kb} KB en {right} goed, met 31 waarden per weight.",
                    4: "INT4: een achtste van het geheugen, {kb} KB, en {right} goed. Het neuron houdt het patroon, "
                       "terwijl {zeros} van de weights in de hidden layer 0 werd.",
                    3: "INT3: {kb} KB en nog steeds {right} goed, met slechts 7 waarden per weight.",
                    2: "INT2: {kb} KB, en slechts {right} goed. Elke weight is −1, 0 of 1 keer de schaal, en {zeros} van "
                       "de weights in de hidden layer werd 0: de patronen zijn weg."},
           "alt": "Links de 784 weights van één hidden neuron als afbeelding van 28 bij 28, oranje voor positief en grijs "
                  "voor negatief, zoals het gekozen formaat de weights bewaart; rechts het geheugen van het MLP, de "
                  "testcijfers die het MLP goed leest, en hoeveel waarden een weight kan aannemen."},
}
_SHADES = 12   # the steps of orange and gray in the picture of a neuron


def format_name(bits: int) -> str:
    return {32: "FP32", 16: "BF16"}.get(bits, f"INT{bits}")


def _percent(x: float) -> str:
    return f"{round(100 * x)}%"


def _neuron_svg(weights: torch.Tensor, top: float, x0: float, y0: float, cell: float) -> list:
    """The 784 weights as a 28 by 28 image: one path per shade, orange for a positive weight and gray for a negative."""
    paths_ = {}
    for i, v in enumerate(weights.tolist()):
        level = min(_SHADES, round(abs(v) / top * _SHADES))
        if level == 0:
            continue
        key = (v > 0, level)
        r, c = divmod(i, 28)
        paths_.setdefault(key, []).append(f"M{x0 + c * cell:.0f} {y0 + r * cell:.0f}h{cell:g}v{cell:g}h{-cell:g}z")
    out = [_rect(x0 - 0.5, y0 - 0.5, 28 * cell + 1, 28 * cell + 1, "fill:none;stroke:var(--ea-line);stroke-width:1", 0)]
    for (positive, level), cells in sorted(paths_.items()):
        fill_ = "var(--ea-param)" if positive else "var(--ea-ink-3)"
        out.append(f'<path d="{"".join(cells)}" style="fill:{fill_};fill-opacity:{level / _SHADES:.2f}"/>')
    return out


def frame(bits: float, lang: str) -> tuple[str, str]:
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    bits = min(DEMO_BITS, key=lambda b: abs(b - float(bits)))
    model = trained()
    k = neuron()
    if bits == 32:
        shown = model
    elif bits == 16:
        shown = in_format(model, torch.bfloat16)
    else:
        shown = quantized(model, bits)
    weights = shown.hidden.weight[k]
    top = float(model.hidden.weight[k].abs().max())
    reads = results()[bits]
    name = format_name(bits)
    parts = [_t(0, 14, w["title"].format(name=name), 12.5, 600)]
    parts += _neuron_svg(weights, top, 0, 24, 4)
    parts.append(_t(0, 152, w["caption"], 9.5, 400, "var(--ea-ink-2)"))
    full = kilobytes(32)
    kb = kilobytes(bits)
    rows = [(w["memory"], kb / full, w["kb"].format(kb=number(kb, lang), full=number(full, lang))),
            (w["reads"], reads / 1000, w["of"].format(n=whole(reads, lang)))]
    for j, (label, share, value) in enumerate(rows):
        y = 34 + j * 40
        parts.append(_t(128, y, label, 10.5, 400, "var(--ea-ink-2)"))
        parts.append(_rect(128, y + 6, 196, 9, "fill:var(--ea-line)", 1))
        parts.append(_rect(128, y + 6, 196 * share, 9, "fill:var(--ea-ink-2)", 1))
        parts.append(_t(128, y + 28, value, 11.5, 600))
    many = w["many"].get(bits, whole(2 ** bits - 1, lang))
    parts.append(_t(128, 114, w["values"], 10.5, 400, "var(--ea-ink-2)"))
    parts.append(_t(128, 131, many, 11.5, 600))
    zeros = zero_share(bits) if bits <= 8 else 0.0
    said = w["said"][bits].format(kb=number(kb, lang), right=whole(reads, lang), fp16=whole(results()["fp16"], lang),
                                  zeros=_percent(zeros))
    return _svg(158, w["alt"], parts), said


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


class _Tensor(torch.Tensor):
    """A tensor that a check message writes the way the lesson's code does, such as
    torch.tensor([300.0, 1 / 3, 1e-8]). The learner's code gets a plain copy."""
    shown = ""

    def __repr__(self):
        return self.shown

    def __deepcopy__(self, memo):
        return self.as_subclass(torch.Tensor).clone()


def _tensor(values: list, shown: str) -> torch.Tensor:
    t = torch.Tensor._make_subclass(_Tensor, torch.tensor(values, dtype=torch.float32))
    t.shown = shown
    return t


def _show_number(v) -> str:
    if isinstance(v, torch.Tensor) and v.numel() == 1 and v.dtype.is_floating_point:
        return f"`{_code_number(float(v))}`"
    if _number(v):
        return f"`{_code_number(v)}`"
    text_ = check._as_value(v)
    text_ = text_ if len(text_) <= 60 else text_[:57] + "..."
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _show_tensor(v) -> str:
    t = None
    if isinstance(v, torch.Tensor) and v.dim() == 1 and v.dtype.is_floating_point:
        t = v.to(torch.float32)
    if t is None:
        text_ = check._as_value(v)
        text_ = text_ if len(text_) <= 60 else text_[:57] + "..."
        return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"
    return "`[" + ", ".join(f"{x:.5g}" for x in t[:6].tolist()) + (", ..." if t.numel() > 6 else "") + "]`"


def _same_largest(a, b) -> bool:
    """The same largest number, within one part in a billion, even when one of them is an int too large for a float."""
    la, lb = _positive_log(a), _positive_log(b)
    if la is _STOPPED or lb is _STOPPED:
        return check.same_value(a, b)
    return math.isclose(la, lb, abs_tol=1e-9 / math.log(10))


def _same_scale(a, b) -> bool:
    """The same scale, within one part in a million: a number, or a tensor that holds one."""
    sa, sb = _scalar(a), _scalar(b)
    if sa is _STOPPED or sb is _STOPPED:
        return False
    return math.isclose(sa, sb, rel_tol=1e-6)


def _same_tensor(a, b) -> bool:
    """The same numbers, exactly, inf and all: what a format stores is exact."""
    if not isinstance(a, torch.Tensor) or not isinstance(b, torch.Tensor) or a.shape != b.shape:
        return False
    if not a.dtype.is_floating_point:
        return False
    a, b = a.to(torch.float32), b.to(torch.float32)
    return bool(((a == b) | (torch.isnan(a) & torch.isnan(b))).all())


def _l(line: str) -> str:
    return ("def largest(exponent_bits, mantissa_bits):\n"
            f"    top = {line}\n"
            "    return (2 - 2 ** -mantissa_bits) * 2 ** top\n")


_L_START = _l("...")
_L = _l("2 ** (exponent_bits - 1) - 1")
_L_ALL = _l("2 ** exponent_bits - 1")
_L_NO_MINUS = _l("2 ** (exponent_bits - 1)")
_L_SQUARE = _l("exponent_bits ** 2 - 1")
_L_TIMES = _l("2 * (exponent_bits - 1) - 1")


def _s(line: str) -> str:
    return ("def scale_of(w, bits):\n"
            "    top = 2 ** (bits - 1) - 1\n"
            f"    return {line}\n")


_S_START = _s("...")
_S = _s("w.abs().max() / top")
_S_NO_ABS = _s("w.max() / top")
_S_MEAN = _s("w.abs().mean() / top")
_S_SUM = _s("w.abs().sum() / top")
_S_NO_TOP = _s("w.abs().max()")


def _d(line: str) -> str:
    return ("import torch\n\n\n"
            "def stored(x, dtype):\n"
            f"    small = {line}\n"
            "    return small.to(torch.float32)\n")


_D_START = _d("...")
_D = _d("x.to(dtype)")
_D_NONE = _d("x")
_D_BF16 = _d("x.to(torch.bfloat16)")
_D_WHOLE = _d("x.to(torch.int32)")

WEIGHTS = _tensor([0.5, -1.25, 0.75, 1.0], "torch.tensor([0.5, -1.25, 0.75, 1.0])")   # the example of scale_of
NUMBERS = _tensor([300.0, 1 / 3, 1e-8], "torch.tensor([300.0, 1 / 3, 1e-8])")         # the example of stored

EXERCISES = {
    "largest": FunctionBox(
        name="largest",
        function="largest",
        start=_L_START,
        solution=_L,
        show=_show_number,
        compare=_same_largest,
        visible=[(5, 10)],
        hidden=[(8, 7), (8, 23), (8, 10), (11, 52), (5, 2), (3, 4), (2, 1)],
        first=[_DOTS],
        picture=largest_picture,
        mistakes=[
            Mistake("all-bits", wrong=_L_ALL,
                    en="`{call}` gives {got}, and it should give {want}: your `top` counts every pattern of the exponent bits. The offset of FP32 is 127 for 8 bits, about half of the 256 patterns: what is the offset of `exponent_bits` bits?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je `top` telt elk patroon van de exponentbits. De verschuiving van FP32 is 127 bij 8 bits, ongeveer de helft van de 256 patronen: wat is de verschuiving bij `exponent_bits` bits?"),
            Mistake("no-minus", wrong=_L_NO_MINUS,
                    en="`{call}` gives {got}, twice what it should give, {want}: your `top` is one too high. For FP32, 8 exponent bits give a highest exponent of 127, not 128. What do you take off?",
                    nl="`{call}` geeft {got}, twee keer wat het moet zijn, {want}: je `top` is één te hoog. Bij FP32 geven 8 exponentbits een hoogste exponent van 127, geen 128. Wat haal je eraf?"),
            Mistake("square", wrong=_L_SQUARE,
                    en="`{call}` gives {got}, and it should give {want}: `exponent_bits ** 2` is `exponent_bits` times itself. The patterns of the bits are 2 times 2 times 2, once for each bit. Which of the two is the base?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `exponent_bits ** 2` is `exponent_bits` keer zichzelf. De patronen van de bits zijn 2 keer 2 keer 2, één keer per bit. Welke van de twee is het grondtal?"),
            Mistake("times", wrong=_L_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: `*` multiplies once, and every extra exponent bit doubles the number of patterns. Which operator raises 2 to a power?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `*` vermenigvuldigt één keer, en elk extra exponentbit verdubbelt het aantal patronen. Welke operator verheft 2 tot een macht?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `top` is the highest exponent of a format with `exponent_bits` exponent bits.",
                      "nl": "Vervang de `...` zodat `top` de hoogste exponent is van een formaat met `exponent_bits` exponentbits."},
            "arguments": {"en": "The check calls `{call}`, with the exponent bits and the mantissa bits, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(exponent_bits, mantissa_bits)`?",
                          "nl": "De check roept `{call}` aan, met de exponentbits en de bits van de mantisse, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(exponent_bits, mantissa_bits)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `top` 127 for 8 exponent bits and 15 for 5?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `top` 127 bij 8 exponentbits en 15 bij 5?"},
            "almost": {"en": "Right for FP16. But `{call}` gives {got}, and it should give {want}. Does `top` use `exponent_bits`, and no fixed number?",
                       "nl": "Goed voor FP16. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt `top` de naam `exponent_bits`, en geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right in all {n} cases. FP16 stops at 65,504, BF16 and FP32 reach about `3.4e38`, FP64 about `1.8e308`. In the picture: which two formats lie at the same height?",
                        "nl": "Goed in alle {n} gevallen. FP16 houdt op bij 65.504, BF16 en FP32 reiken tot ongeveer `3.4e38`, FP64 tot ongeveer `1.8e308`. In het plaatje: welke twee formaten liggen even hoog?"},
        },
    ),
    "scale": FunctionBox(
        name="scale",
        function="scale_of",
        start=_S_START,
        solution=_S,
        show=_show_number,
        compare=_same_scale,
        visible=[(WEIGHTS, 8)],
        hidden=[(WEIGHTS, 4), (_tensor([[0.2, -0.1], [0.05, 0.3]], "torch.tensor([[0.2, -0.1], [0.05, 0.3]])"), 8),
                (_tensor([-3.0, 1.0, 2.0], "torch.tensor([-3.0, 1.0, 2.0])"), 2),
                (_tensor([0.001, 0.002], "torch.tensor([0.001, 0.002])"), 6),
                (_tensor([7.0], "torch.tensor([7.0])"), 3)],
        first=[_DOTS],
        picture=scale_picture,
        mistakes=[
            Mistake("no-abs", wrong=_S_NO_ABS,
                    en="`{call}` gives {got}, and it should give {want}: your scale starts from the largest weight, and here a negative weight lies further from 0. Which function gives each weight its distance to 0 first?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schaal begint bij de grootste weight, en hier ligt een negatieve weight verder van 0. Welke functie geeft elke weight eerst de afstand tot 0?"),
            Mistake("mean", wrong=_S_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: your scale starts from the mean distance to 0. Every weight further away than that gets cut off at `top`. Which weight should land exactly on `top`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schaal begint bij de gemiddelde afstand tot 0. Elke weight die verder weg ligt wordt afgekapt bij `top`. Welke weight moet precies op `top` landen?"),
            Mistake("sum", wrong=_S_SUM,
                    en="`{call}` gives {got}, and it should give {want}: your scale adds up all distances to 0, so every weight becomes 0 or close to it. Which single weight sets the scale?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je schaal telt alle afstanden tot 0 op, zodat elke weight 0 wordt of bijna 0. Welke ene weight bepaalt de schaal?"),
            Mistake("no-top", wrong=_S_NO_TOP,
                    en="`{call}` gives {got}, `top` times what it should give, {want}: with this scale the largest weight becomes 1, and all whole numbers above 1 go unused. By what do you divide?",
                    nl="`{call}` geeft {got}, `top` keer wat het moet zijn, {want}: met deze schaal wordt de grootste weight 1, en blijven alle gehele getallen boven 1 ongebruikt. Waardoor deel je?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that the function gives back the scale: the largest distance of a weight to 0, divided by `top`.",
                      "nl": "Vervang de `...` zodat de functie de schaal teruggeeft: de grootste afstand van een weight tot 0, gedeeld door `top`."},
            "arguments": {"en": "The check calls `{call}`, with a tensor of weights and a number of bits, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(w, bits)`?",
                          "nl": "De check roept `{call}` aan, met een tensor met weights en een aantal bits, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(w, bits)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is your scale the largest distance of a weight to 0, divided by `top`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is je schaal de grootste afstand van een weight tot 0, gedeeld door `top`?"},
            "almost": {"en": "Right for the four weights in 8 bits. But `{call}` gives {got}, and it should give {want}. Does your function use `w` and `top`, and no fixed numbers?",
                       "nl": "Goed voor de vier weights in 8 bits. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `w` en `top`, en geen vaste getallen?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its last line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. With a scale of 0.009843, the weight −1.25 becomes −127 and 1.0 becomes 102. In the picture: how many of the hidden weights land on the line at 0?",
                        "nl": "Goed in alle {n} gevallen. Met een schaal van 0,009843 wordt de weight −1,25 het getal −127, en 1,0 wordt 102. In het plaatje: hoeveel van de weights in de hidden layer landen op de lijn bij 0?"},
        },
    ),
    "stored": FunctionBox(
        name="stored",
        function="stored",
        start=_D_START,
        solution=_D,
        show=_show_tensor,
        compare=_same_tensor,
        visible=[(NUMBERS, torch.float16)],
        hidden=[(NUMBERS, torch.bfloat16), (NUMBERS, torch.float32),
                (_tensor([70000.0, 65504.0], "torch.tensor([70000.0, 65504.0])"), torch.float16),
                (_tensor([70000.0, 65504.0], "torch.tensor([70000.0, 65504.0])"), torch.bfloat16),
                (_tensor([0.1, -2.5, 1e-5], "torch.tensor([0.1, -2.5, 1e-5])"), torch.bfloat16),
                (_tensor([], "torch.tensor([])"), torch.float16)],
        first=[_DOTS],
        picture=stored_picture,
        mistakes=[
            Mistake("no-format", wrong=_D_NONE,
                    en="`{call}` gives {got}: the numbers as they were, and it should give {want}. `small` should hold `x` in the format `dtype`: which method of a tensor changes its dtype?",
                    nl="`{call}` geeft {got}: de getallen onveranderd, en het moet {want} zijn. `small` moet `x` bevatten in het formaat `dtype`: welke methode van een tensor verandert de dtype?"),
            Mistake("fixed-bf16", wrong=_D_BF16,
                    en="`{call}` gives {got}, and it should give {want}: your function always uses BF16. The check passes the format as `dtype`: can you use that name instead?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie gebruikt altijd BF16. De check geeft het formaat mee als `dtype`: kun je de naam `dtype` gebruiken?"),
            Mistake("whole", wrong=_D_WHOLE,
                    en="`{call}` gives {got}, and it should give {want}: your function stores whole numbers, so 1/3 becomes 0. `dtype` names a float format: can you use that name instead?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie bewaart gehele getallen, zodat 1/3 de waarde 0 krijgt. `dtype` noemt een float-formaat: kun je de naam `dtype` gebruiken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` so that `small` holds `x` in the format `dtype`.",
                      "nl": "Vervang de `...` zodat `small` de getallen van `x` bevat in het formaat `dtype`."},
            "arguments": {"en": "The check calls `{call}`, with a tensor and a format, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(x, dtype)`?",
                          "nl": "De check roept `{call}` aan, met een tensor en een formaat, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(x, dtype)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does `small` hold `x` in the format `dtype`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Bevat `small` de getallen van `x` in het formaat `dtype`?"},
            "almost": {"en": "Right in FP16. But `{call}` gives {got}, and it should give {want}. Does your function use `dtype`, and no fixed format?",
                       "nl": "Goed in FP16. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `dtype`, en geen vast formaat?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with the `return` line?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met de `return`-regel?"},
            "correct": {"en": "Right in all {n} cases. In FP16, 70,000 becomes inf and 1e-8 becomes 0; BF16 keeps both, as 70,144 and `1.0012e-08`. In the picture: where does FP16 beat BF16?",
                        "nl": "Goed in alle {n} gevallen. In FP16 wordt 70.000 inf en 1e-8 wordt 0; BF16 houdt allebei, als 70.144 en `1.0012e-08`. In het plaatje: waar is FP16 beter dan BF16?"},
        },
    ),
}

# The lesson is done when these are correct. "two" is the choice question after the demo.
REQUIRED = ["largest", "scale", "stored", "two"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("largest", _L_START, "empty", None),
    ("largest", "", "empty", None),
    ("largest", _L, "correct", None),
    ("largest", _l("2 ** exponent_bits // 2 - 1"), "correct", None),
    ("largest", "def largest(exponent_bits, mantissa_bits):\n"
                "    offset = 2 ** (exponent_bits - 1) - 1\n"
                "    return (2 - 2 ** -mantissa_bits) * 2.0 ** offset\n", "correct", None),
    ("largest", _L_ALL, "wrong", "all-bits"),
    ("largest", _L_NO_MINUS, "wrong", "no-minus"),
    ("largest", _L_SQUARE, "wrong", "square"),
    ("largest", _L_TIMES, "wrong", "times"),
    ("largest", _l("15"), "almost", None),
    ("largest", _l("2 ** (exponent_bit - 1) - 1"), "error", None),
    ("largest", _l("2 ** (exponent_bits + 1) - 1"), "wrong", None),
    ("largest", _L.replace("def largest(exponent_bits, mantissa_bits):", "def largest(exponent_bits):"), "error",
     "arguments"),
    ("largest", _L.replace("    return (2 - 2 ** -mantissa_bits) * 2 ** top\n", ""), "wrong", "no-return"),
    ("largest", _L.replace("    return (2 - 2 ** -mantissa_bits) * 2 ** top\n",
                           "    print((2 - 2 ** -mantissa_bits) * 2 ** top)\n"), "wrong", "prints"),
    ("largest", _L.replace("    return (2", "    extra = ...\n    return (2"), "wrong", "dots-left"),
    ("largest", "x = 1\n", "wrong", "no-function"),
    ("scale", _S_START, "empty", None),
    ("scale", "", "empty", None),
    ("scale", _S, "correct", None),
    ("scale", "import torch\n\n\n" + _s("torch.max(torch.abs(w)) / top"), "correct", None),
    ("scale", _s("float(w.abs().max()) / top"), "correct", None),
    ("scale", _s("max(w.max(), -w.min()) / top"), "correct", None),
    ("scale", _S_NO_ABS, "wrong", "no-abs"),
    ("scale", _S_MEAN, "wrong", "mean"),
    ("scale", _S_SUM, "wrong", "sum"),
    ("scale", _S_NO_TOP, "wrong", "no-top"),
    ("scale", _s("1.25 / 127"), "almost", None),
    ("scale", _s("weights.abs().max() / top"), "error", None),
    ("scale", _s("w.abs().max() / bits"), "wrong", None),
    ("scale", _S.replace("def scale_of(w, bits):", "def scale_of(w):"), "error", "arguments"),
    ("scale", _S.replace("    return w.abs().max() / top\n", ""), "wrong", "no-return"),
    ("scale", _S.replace("    return w.abs().max() / top\n", "    print(w.abs().max() / top)\n"), "wrong", "prints"),
    ("scale", _S.replace("    return w", "    extra = ...\n    return w"), "wrong", "dots-left"),
    ("scale", "x = 1\n", "wrong", "no-function"),
    ("stored", _D_START, "empty", None),
    ("stored", "", "empty", None),
    ("stored", _D, "correct", None),
    ("stored", _d("x.type(dtype)"), "correct", None),
    ("stored", _d("x.to(dtype=dtype)"), "correct", None),
    ("stored", _D_NONE, "wrong", "no-format"),
    ("stored", _D_BF16, "wrong", "fixed-bf16"),
    ("stored", _D_WHOLE, "wrong", "whole"),
    ("stored", _d("x.to(torch.float16)"), "almost", None),
    ("stored", _d("x.to(dtyp)"), "error", None),
    ("stored", _d("x.to(torch.float64)"), "wrong", "no-format"),
    ("stored", _d("x * 2"), "wrong", None),
    ("stored", _D.replace("def stored(x, dtype):", "def stored(x):"), "error", "arguments"),
    ("stored", _D.replace("    return small.to(torch.float32)\n", ""), "wrong", "no-return"),
    ("stored", _D.replace("    return small.to(torch.float32)\n", "    print(small.to(torch.float32))\n"), "wrong",
     "prints"),
    ("stored", _D.replace("    return small", "    extra = ...\n    return small"), "wrong", "dots-left"),
    ("stored", "x = 1\n", "wrong", "no-function"),
]
