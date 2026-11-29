# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-mobile-runtimes: the MB of a PyTorch model in a format, the most answers a second a chip
of a phone can give, and the ms of an answer when the operations of a model switch between chips; the pictures of the
learner's functions, the picture of the idea, and the demo that puts four models on a made-up phone.

The numbers. The phone is made up, of a realistic size: an app may use 3,000 MB for its model, the memory delivers
50 GB/s to all three chips, and the CPU, the GPU and the NPU compute 0.1, 1 and 4 trillion FLOP/s, in every format
they run; the NPU runs 16 bits or fewer. A MB is 1,000,000 bytes, a GB 1,000 MB. The models: the digit reader (51,648
parameters, 665,128 FLOPs for an answer, as PyTorch's FlopCounterMode counts them), an image model of a size made for
phones (3,400,000 parameters, 600,000,000 FLOPs for a picture), Qwen3-0.6B (596,049,920 parameters) and a language model
of 7 billion parameters, with 2 FLOPs for each parameter for a token. The image model of exercise 3 is 9 operations:
four times a convolution and an activation, then a linear layer, with made-up ms on the CPU and on the NPU, and 2 ms
for every copy between them. The runtimes and their dates: Google's blog of 4 September 2024 (LiteRT, the new name of
TensorFlow Lite, more than 100,000 apps on 2.7 billion devices), PyTorch's blog of 22 October 2025 (ExecuTorch 1.0),
and the coremltools documentation (Core ML uses the CPU, the GPU and the Neural Engine). Every value a learner's code
gives back is shown through html.escape."""
import copy
import html
import math

import torch
from torch import nn

from everything_ai import check, models, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "sys-mobile-runtimes"
LANGS = ("en", "nl")

PICTURE_SECONDS = 3            # what the learner's function gets for all calls of a picture together
BYTES_PER_MB = 1_000_000
# The made-up phone.
PHONE_GB = 8
APP_MB = 3000                  # what one app may use for its model
GB_PER_SECOND = 50             # the memory, shared by the three chips
CHIPS = ["cpu", "gpu", "npu"]
CHIP_FLOPS = [100_000_000_000, 1_000_000_000_000, 4_000_000_000_000]
CHIP_BITS = [32, 32, 16]       # the most bits a number may have on each chip
# The models: the parameters, and the FLOPs of one answer (for a language model, one token).
MODELS = ["reader", "image", "qwen", "big"]
PARAMETERS = {"reader": 51_648, "image": 3_400_000, "qwen": 596_049_920, "big": 7_000_000_000}
MODEL_FLOPS = {"reader": 665_128, "image": 600_000_000, "qwen": 2 * 596_049_920, "big": 2 * 7_000_000_000}
TOKENS = ["qwen", "big"]       # the models whose answer is a token
BITS = [32, 16, 8, 4]
FORMATS = {32: "FP32", 16: "FP16", 8: "INT8", 4: "INT4"}
# The picture of exercise 2: (model, bits).
SPEED_ROWS = [("reader", 8), ("image", 8), ("qwen", 4)]
# Exercise 3: the image model as 9 operations, and the ms of each on the CPU and on the NPU.
OPERATIONS = ["conv", "act", "conv", "act", "conv", "act", "conv", "act", "linear"]
CPU_MS = {"conv": 4, "act": 0.5, "linear": 0.5}
NPU_MS = {"conv": 0.4, "act": 0.1, "linear": 0.1}
COPY_MS = 2
PLANS = ["cpu", "npu", "mixed"]
# The demo.
DEMO_MODEL, DEMO_BITS = "qwen", 4


# ======== the course's answers ===============================================================================================

def model_megabytes(model, bits):
    parameters = 0
    for p in model.parameters():
        parameters = parameters + p.numel()
    return parameters * bits / 8 / 1000000


def most_answers_per_second(flops, megabytes, flops_per_second, gb_per_second):
    compute = flops / flops_per_second
    reading = megabytes / 1000 / gb_per_second
    slowest = max(compute, reading)
    return 1 / slowest


def answer_ms(op_ms, chips, copy_ms):
    total = 0
    for k in range(len(op_ms)):
        total = total + op_ms[k]
        if k > 0 and chips[k] != chips[k - 1]:
            total = total + copy_ms
    return total


# ======== the models of the checks ============================================================================================

class _Reader(models.DigitCNN):
    """The digit reader, shown in a check as `C.READER`."""

    def __repr__(self) -> str:
        return "C.READER"


class _Layer(nn.Linear):
    """One linear layer of 784 inputs and 10 outputs, shown as `C.LAYER`."""

    def __repr__(self) -> str:
        return "C.LAYER"


class _StandIn(nn.Module):
    """A model with as many parameters as a real one, without their numbers: its tensors are on PyTorch's meta device,
    so they take no memory, and `p.numel()` still counts them."""

    def __init__(self, shapes: list, shown: str):
        super().__init__()
        self.shown = shown
        self.weights = nn.ParameterList([nn.Parameter(torch.empty(s, device="meta")) for s in shapes])

    def __repr__(self) -> str:
        return self.shown


def _reader() -> _Reader:
    model = _Reader()
    model.load_state_dict(torch.load(models.DIGIT_CNN, weights_only=True))
    model.eval()
    return model


def _layer() -> _Layer:
    torch.manual_seed(52)
    return _Layer(784, 10)


READER = _reader()
LAYER = _layer()
IMAGE = _StandIn([(32, 3, 3, 3), (3_400_000 - 864,)], "C.IMAGE")
QWEN = _StandIn([(151_936, 1024), (596_049_920 - 151_936 * 1024,)], "C.QWEN")
BIG = _StandIn([(7_000_000_000,)], "C.BIG")
STAND_IN = {"reader": READER, "image": IMAGE, "qwen": QWEN, "big": BIG}


def plan(kind: str) -> tuple[list, list]:
    """The ms of each operation of the image model, and the chip it runs on: all on the CPU, all on the NPU, or on the
    NPU with the activations on the CPU, as this NPU does not know them."""
    if kind == "cpu":
        return [CPU_MS[o] for o in OPERATIONS], ["cpu"] * len(OPERATIONS)
    if kind == "npu":
        return [NPU_MS[o] for o in OPERATIONS], ["npu"] * len(OPERATIONS)
    chips = ["cpu" if o == "act" else "npu" for o in OPERATIONS]
    return [(CPU_MS if c == "cpu" else NPU_MS)[o] for o, c in zip(OPERATIONS, chips)], chips


def speed(model: str, bits: int) -> dict:
    """What the made-up phone does with `model` in `bits`: its MB, whether it fits, and for each chip the seconds it
    computes an answer, the seconds of reading the weights, the most answers a second, and what sets the pace; None for
    a chip that does not run this many bits."""
    mb = PARAMETERS[model] * bits / 8 / BYTES_PER_MB
    out = {"mb": mb, "fits": mb <= APP_MB, "chips": []}
    for k, chip in enumerate(CHIPS):
        if bits > CHIP_BITS[k]:
            out["chips"].append(None)
            continue
        compute = MODEL_FLOPS[model] / CHIP_FLOPS[k]
        reading = mb / 1000 / GB_PER_SECOND
        out["chips"].append({"compute": compute, "reading": reading, "answers": 1 / max(compute, reading),
                             "limit": "reading" if reading >= compute else "compute"})
    return out


def facts() -> dict:
    """The numbers the texts and the tests use."""
    out = {"mb": {(m, b): PARAMETERS[m] * b / 8 / BYTES_PER_MB for m in MODELS for b in BITS},
           "speed": {(m, b): speed(m, b) for m in MODELS for b in BITS},
           "plans": {kind: answer_ms(*plan(kind), COPY_MS) for kind in PLANS},
           "flops_per_byte": {m: MODEL_FLOPS[m] / (PARAMETERS[m] * b / 8) for m, b in SPEED_ROWS},
           "npu_per_byte": CHIP_FLOPS[2] / (GB_PER_SECOND * 1e9)}
    q = out["speed"][("qwen", 4)]["chips"]
    out["guess"] = q[2]["answers"] / q[0]["answers"]
    return out


# ======== drawing ===========================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;max-width:var(--ea-measure)"
_SVG = "width:100%;max-width:330px;height:auto;font-family:var(--ea-font-ui);font-variant-numeric:tabular-nums"


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def _local(text_: str, lang: str) -> str:
    """1,234.5 as Dutch writes it: 1.234,5."""
    return text_.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else text_


def whole(n: float, lang: str) -> str:
    """A whole number with its thousands marked: 1,287, in Dutch 1.287."""
    return _local(f"{int(round(n)):,}", lang).replace("-", "−")


def number(x: float, lang: str, digits: int = 1) -> str:
    """A number with `digits` decimals and its thousands marked: 21.6, in Dutch 21,6."""
    return _local(f"{x:,.{digits}f}", lang).replace("-", "−")


def _trimmed(text_: str, lang: str) -> str:
    """A number without zeros at the end of its decimals: 20.0 as 20, 0.10 as 0.1; 1,000 stays 1,000."""
    point = "," if _lang(lang) == "nl" else "."
    return text_.rstrip("0").rstrip(point) if point in text_ else text_


def amount(x: float, lang: str) -> str:
    """A number as the pictures write it: whole from 10,000 on, one decimal from 1, two below 1, and more where two
    would round it to 0; without zeros at the end: 20, 0.1, 166.7, 6,666.7, 150,347."""
    if abs(x) >= 10000:
        return whole(x, lang)
    if abs(x) >= 1:
        return _trimmed(number(x, lang, 1), lang)
    digits = 2
    while digits < 6 and x != 0 and round(abs(x), digits) == 0:
        digits += 1
    return _trimmed(number(x, lang, digits), lang)


def megabytes(x: float, lang: str) -> str:
    """Megabytes as the pictures write them: one decimal from 1 on, so 298.0 and 2,384.2; as amount() below 1."""
    return number(x, lang, 1) if abs(x) >= 1 else amount(x, lang)


def milliseconds(x: float, lang: str) -> str:
    """Milliseconds as the demo writes them: one decimal from 1 on, so 6.0 and 11.9, as the texts write them; as
    amount() below 1."""
    return megabytes(x, lang)


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


_HALO = ";paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", halo: bool = False, code: bool = False) -> str:
    """A text; with a halo, a line drawn before it stops short of the letters."""
    font = "font-family:var(--ea-font-code);" if code else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{font}font-size:{size_}px;'
            f'font-weight:{weight};fill:{fill};white-space:pre{_HALO if halo else ""}" '
            f'xml:space="preserve">{html.escape(text_)}</text>')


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


def _arrow(x1: float, y1: float, x2: float, y2: float, stroke: str = "var(--ea-ink-2)") -> str:
    """A line from (x1, y1) to (x2, y2) with a head at the end."""
    length = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    bx, by = x2 - 5 * ux, y2 - 5 * uy
    head = (f'<path d="M{x2:.1f},{y2:.1f} L{bx - 3 * uy:.1f},{by + 3 * ux:.1f} L{bx + 3 * uy:.1f},{by - 3 * ux:.1f} Z" '
            f'style="fill:{stroke}"/>')
    return _line(x1, y1, bx, by, stroke, 1.2) + head


_INK = "fill:var(--ea-ink)"
_INK_2 = "fill:var(--ea-ink-2)"
_OFF = "fill:var(--ea-loss)"
_BOX = "fill:none;stroke:var(--ea-ink-2);stroke-width:1"
_BOX_OFF = "fill:none;stroke:var(--ea-loss);stroke-width:1.4"
_PICKED = "fill:none;stroke:var(--ea-ink);stroke-width:1.8"
_SOFT = "fill:var(--ea-ink-2);opacity:0.12"
_COPY = "fill:var(--ea-line);stroke:var(--ea-ink-3);stroke-width:0.6"
_TRACK = "fill:var(--ea-line)"

RUNTIMES = ["litert", "coreml", "executorch"]
RUNTIME_FILES = {"litert": ".tflite", "coreml": ".mlpackage", "executorch": ".pte"}

IDEA_TEXT = {
    "en": {"model": ["PyTorch", "model"],
           "names": {"litert": "LiteRT", "coreml": "Core ML", "executorch": "ExecuTorch"},
           "makers": {"litert": "Google", "coreml": "Apple", "executorch": "PyTorch"},
           "devices": {"litert": "Android, iOS, small devices", "coreml": "iPhone, iPad, Mac",
                       "executorch": "iOS, Android, laptops"},
           "chips": "Each runs the model on the CPU, GPU or NPU of the phone.",
           "alt": "A PyTorch model goes three ways: to a .tflite file for LiteRT of Google, on Android, iOS and small devices; to a .mlpackage file for Core ML of Apple, on iPhone, iPad and Mac; and to a .pte file for ExecuTorch of PyTorch, on iOS, Android and laptops. Each runs the model on the CPU, GPU or NPU of the phone."},
    "nl": {"model": ["model in", "PyTorch"],
           "names": {"litert": "LiteRT", "coreml": "Core ML", "executorch": "ExecuTorch"},
           "makers": {"litert": "Google", "coreml": "Apple", "executorch": "PyTorch"},
           "devices": {"litert": "Android, iOS, kleine apparaten", "coreml": "iPhone, iPad, Mac",
                       "executorch": "iOS, Android, laptops"},
           "chips": "Elk draait het model op de CPU, GPU of NPU van de telefoon.",
           "alt": "Een model in PyTorch gaat drie kanten op: naar een .tflite-bestand voor LiteRT van Google, op Android, iOS en kleine apparaten; naar een .mlpackage-bestand voor Core ML van Apple, op iPhone, iPad en Mac; en naar een .pte-bestand voor ExecuTorch van PyTorch, op iOS, Android en laptops. Elk draait het model op de CPU, GPU of NPU van de telefoon."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    parts = [_rect(6, 36, 68, 58, _BOX, 3)]
    parts.append(_t(40, 61, w["model"][0], 9.5, 600, "var(--ea-ink)", "middle"))
    parts.append(_t(40, 74, w["model"][1], 9.5, 600, "var(--ea-ink)", "middle"))
    for k, name in enumerate(RUNTIMES):
        y = 8 + k * 42
        parts.append(_arrow(76, 65, 100, y + 13))
        parts.append(_t(104, y + 17, RUNTIME_FILES[name], 9, 600, "var(--ea-ink)", code=True))
        parts.append(_t(170, y + 12, w["names"][name], 9.5, 600, "var(--ea-ink)"))
        parts.append(_t(326, y + 12, w["makers"][name], 8.5, 400, "var(--ea-ink-3)", "end"))
        parts.append(_t(170, y + 25, w["devices"][name], 8.5, 400, "var(--ea-ink-2)"))
    parts.append(_line(6, 134, 326, 134, "var(--ea-line)", 0.8))
    parts.append(_t(6, 150, w["chips"], 9, 400, "var(--ea-ink-2)"))
    return _svg(156, w["alt"], parts)


# ======== the pictures of the learner's functions =============================================================================

YOURS_TEXT = {
    "en": {
        "size": {"title": "Your megabytes",
                 "intro": "Your `model_megabytes` for four models in four formats: the digit reader, the image model, Qwen3-0.6B and the language model of 7 billion parameters. A cell says too big where the model does not fit in the 3,000 MB an app may use.",
                 "names": {"reader": "digit reader", "image": "image model", "qwen": "Qwen3-0.6B", "big": "7B language model"},
                 "count": "{n} parameters", "billion": "{n} billion parameters", "big": "too big",
                 "none": "Your `model_megabytes` gives no number for these models yet.",
                 "right": "The digit reader takes 0.2 MB even in FP32. Qwen3-0.6B fits in every format, from 2,384.2 MB in FP32 to 298.0 MB in INT4. The language model of 7 billion parameters fits in none: in INT4 it still takes 3,500 MB.",
                 "off": "For the {name} in {format}, your function gives {got}, and it should give {want}.",
                 "alt": "A grid with four models in rows and the formats FP32, FP16, INT8 and INT4 in columns: each cell gives the MB of the model as your function computes it, and says too big where the model does not fit in the 3,000 MB an app may use."},
        "speed": {"title": "Your answers a second",
                  "intro": "Your `most_answers_per_second` on the three chips of the made-up phone, on a log scale: the digit reader and the image model in INT8, and Qwen3-0.6B in INT4, for which an answer is one token. On the right: what sets the pace.",
                  "names": {"reader": "digit reader, INT8", "image": "image model, INT8", "qwen": "Qwen3-0.6B, INT4"},
                  "chips": {"cpu": "CPU", "gpu": "GPU", "npu": "NPU"},
                  "limit": {"compute": "computing", "reading": "reading"},
                  "unit": "answers a second",
                  "none": "Your `most_answers_per_second` gives no number for these models yet.",
                  "right": "On the NPU, the image model gives 40 times as many pictures a second as on the CPU: 6,666.7 against 166.7. Qwen3-0.6B gets only twice as many tokens: 167.8 against 83.9, as reading its 298.0 MB takes 6.0 ms for every token, on every chip.",
                  "off": "For the {name} on the {chip}, your function gives {got}, and it should give {want}.",
                  "alt": "Nine bars on a log scale with the most answers a second of the digit reader, the image model and Qwen3-0.6B on the CPU, the GPU and the NPU of the made-up phone, as your function gives them, each with what sets the pace: computing or reading."},
        "split": {"title": "Your answer times",
                  "intro": "Your `answer_ms` for the image model as 9 operations, four times a convolution and an activation, then a linear layer, in three plans: all on the CPU, all on the NPU, and on an NPU that does not know the activation, which then runs on the CPU. A copy costs 2 ms.",
                  "names": {"cpu": "all on the CPU", "npu": "all on the NPU", "mixed": "NPU, activations on the CPU"},
                  "legend": {"cpu": "CPU", "npu": "NPU", "copy": "copy"},
                  "ms": "{ms} ms",
                  "none": "Your `answer_ms` gives no number for these plans yet.",
                  "right": "All on the NPU, an answer takes 2.1 ms, and all on the CPU 18.5 ms. With the activations on the CPU, it takes 19.7 ms: 8 switches of 2 ms each cost more than the NPU saves.",
                  "off": "For the plan {name}, your function gives {got}, and it should give {want}.",
                  "alt": "Three bars with the ms of one answer of the image model, split into its operations and the copies between the chips: all on the CPU, all on the NPU, and on the NPU with the activations on the CPU; the number after each bar is what your function gives."},
    },
    "nl": {
        "size": {"title": "Jouw megabytes",
                 "intro": "Je `model_megabytes` voor vier modellen in vier formaten: de digit reader, het beeldmodel, Qwen3-0.6B en het language model van 7 miljard parameters. Een vakje zegt te groot waar het model niet past in de 3.000 MB die een app mag gebruiken.",
                 "names": {"reader": "digit reader", "image": "beeldmodel", "qwen": "Qwen3-0.6B", "big": "language model 7B"},
                 "count": "{n} parameters", "billion": "{n} miljard parameters", "big": "te groot",
                 "none": "Je `model_megabytes` geeft nog geen getal voor deze modellen.",
                 "right": "De digit reader neemt zelfs in FP32 maar 0,2 MB in. Qwen3-0.6B past in elk formaat, van 2.384,2 MB in FP32 tot 298,0 MB in INT4. Het language model van 7 miljard parameters past in geen enkel formaat: in INT4 neemt het nog 3.500 MB in.",
                 "off": "Voor de {name} in {format} geeft je functie {got}, en het moet {want} zijn.",
                 "alt": "Een rooster met vier modellen in de rijen en de formaten FP32, FP16, INT8 en INT4 in de kolommen: elk vakje geeft de MB van het model volgens je functie, en zegt te groot waar het model niet past in de 3.000 MB die een app mag gebruiken."},
        "speed": {"title": "Jouw antwoorden per seconde",
                  "intro": "Je `most_answers_per_second` op de drie chips van de verzonnen telefoon, op een logschaal: de digit reader en het beeldmodel in INT8, en Qwen3-0.6B in INT4, waarbij een antwoord één token is. Rechts: wat het tempo bepaalt.",
                  "names": {"reader": "digit reader, INT8", "image": "beeldmodel, INT8", "qwen": "Qwen3-0.6B, INT4"},
                  "chips": {"cpu": "CPU", "gpu": "GPU", "npu": "NPU"},
                  "limit": {"compute": "rekenen", "reading": "lezen"},
                  "unit": "antwoorden per seconde",
                  "none": "Je `most_answers_per_second` geeft nog geen getal voor deze modellen.",
                  "right": "Op de NPU geeft het beeldmodel 40 keer zoveel plaatjes per seconde als op de CPU: 6.666,7 tegen 166,7. Qwen3-0.6B krijgt slechts twee keer zoveel tokens: 167,8 tegen 83,9, want het lezen van de 298,0 MB kost voor elk token 6,0 ms, op elke chip.",
                  "off": "Voor de {name} op de {chip} geeft je functie {got}, en het moet {want} zijn.",
                  "alt": "Negen balken op een logschaal met het hoogste aantal antwoorden per seconde van de digit reader, het beeldmodel en Qwen3-0.6B op de CPU, de GPU en de NPU van de verzonnen telefoon, volgens je functie, elk met wat het tempo bepaalt: rekenen of lezen."},
        "split": {"title": "Jouw tijden per antwoord",
                  "intro": "Je `answer_ms` voor het beeldmodel als 9 operaties, vier keer een convolutie en een activatiefunctie, en dan een linear layer, in drie plannen: alles op de CPU, alles op de NPU, en op een NPU die de activatiefunctie niet kent, zodat de activatiefunctie op de CPU draait. Een kopie kost 2 ms.",
                  "names": {"cpu": "alles op de CPU", "npu": "alles op de NPU", "mixed": "NPU, activaties op de CPU"},
                  "legend": {"cpu": "CPU", "npu": "NPU", "copy": "kopie"},
                  "ms": "{ms} ms",
                  "none": "Je `answer_ms` geeft nog geen getal voor deze plannen.",
                  "right": "Alles op de NPU duurt een antwoord 2,1 ms, en alles op de CPU 18,5 ms. Met de activaties op de CPU duurt het 19,7 ms: 8 wissels van elk 2 ms kosten meer dan de NPU wint.",
                  "off": "Voor het plan {name} geeft je functie {got}, en het moet {want} zijn.",
                  "alt": "Drie balken met de ms van één antwoord van het beeldmodel, verdeeld over de operaties en de kopieën tussen de chips: alles op de CPU, alles op de NPU, en op de NPU met de activaties op de CPU; het getal achter elke balk geeft je functie."},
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
    if isinstance(v, bool):
        return None
    if hasattr(v, "item") and not isinstance(v, (int, float)):
        try:
            v = v.item()
        except (ValueError, TypeError, AttributeError, RuntimeError, NotImplementedError):
            return None
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return None
    try:
        v = float(v)
    except (OverflowError, ValueError, TypeError):
        return None
    return v if math.isfinite(v) else None


def _code_number(v) -> str:
    """A number the way code writes it, rounded to 10 figures: 5.4, not 5.4000000000000004; anything else the way the
    check writes a value."""
    r = _real(v)
    if r is None:
        text_ = check._as_value(v)
        return text_ if len(text_) <= 60 else text_[:57] + "..."
    if isinstance(v, int) and not isinstance(v, bool) and abs(v) < 10 ** 30:
        return str(v)
    if r.is_integer() and abs(r) < 1e15:
        return str(int(r)) + ".0"
    return f"{r:.10g}"


def _shown(v) -> str:
    text_ = _code_number(v)
    if len(text_) > 80:
        text_ = text_[:77] + "..."
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _close(a, b) -> bool:
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _closing(w, said) -> str:
    return _note(said, _UI if said == w["right"] else _LOSS_UI)


def _numbers(seen, calls: list):
    """The learner's numbers for `calls`, as floats, and what the function gave; None when any is not one finite
    number."""
    fn = _fn(seen)
    got = _call(lambda: [fn(*copy.deepcopy(c)) for c in calls]) if fn else _STOPPED
    if not isinstance(got, list):
        return None, got
    values = [_real(v) for v in got]
    return (None, got) if any(v is None for v in values) else (values, got)


def size_calls() -> list:
    """The calls of the picture of exercise 1: ((model, bits), the call), row by row."""
    return [((m, b), (STAND_IN[m], b)) for m in MODELS for b in BITS]


def size_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["size"]
    pairs = size_calls()
    values, got = _numbers(seen, [c for _, c in pairs])
    if values is None:
        return _none(w)
    left, col, row = 96, 57, 30
    parts, said = [], None
    for j, b in enumerate(BITS):
        parts.append(_t(left + j * col + col / 2 - 1, 12, FORMATS[b], 9, 600, "var(--ea-ink-2)", "middle"))
    for i, m in enumerate(MODELS):
        y = 20 + i * row
        parts.append(_t(6, y + 13, w["names"][m], 9.5, 600, "var(--ea-ink)"))
        count = (w["billion"].format(n=amount(PARAMETERS[m] / 1e9, lang)) if PARAMETERS[m] >= 1e9
                 else w["count"].format(n=whole(PARAMETERS[m], lang)))
        parts.append(_t(6, y + 24, count, 7.5, 400, "var(--ea-ink-3)"))
        for j, b in enumerate(BITS):
            k = i * len(BITS) + j
            want = PARAMETERS[m] * b / 8 / BYTES_PER_MB
            off = not _close(values[k], want)
            x = left + j * col
            parts.append(_rect(x, y + 2, col - 3, row - 4, _BOX_OFF if off else _BOX, 2))
            label = megabytes(values[k], lang) if -1e9 < values[k] < 1e9 else _code_number(got[k])
            if abs(values[k]) >= 100_000:
                label = ("> " if values[k] > 0 else "< −") + whole(99_999, lang)
            parts.append(_t(x + (col - 3) / 2, y + 14, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)",
                            "middle"))
            if values[k] > APP_MB:
                parts.append(_t(x + (col - 3) / 2, y + 24, w["big"], 7.5, 600, "var(--ea-ink-3)", "middle"))
            if off and said is None:
                said = w["off"].format(name=w["names"][m], format=FORMATS[b], got=_shown(got[k]), want=_shown(want))
    height = 20 + row * len(MODELS) + 2
    body = _note(w["intro"]) + _svg(height, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


def speed_calls() -> list:
    """The calls of the picture of exercise 2: ((model, bits, chip), the call)."""
    out = []
    for m, b in SPEED_ROWS:
        for k, chip in enumerate(CHIPS):
            out.append(((m, b, chip), (MODEL_FLOPS[m], PARAMETERS[m] * b / 8 / BYTES_PER_MB, CHIP_FLOPS[k], GB_PER_SECOND)))
    return out


LOG_LOW, LOG_HIGH = 1, 6       # the log scale of the picture of exercise 2: 10 to 1,000,000 answers a second


def speed_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["speed"]
    pairs = speed_calls()
    values, got = _numbers(seen, [c for _, c in pairs])
    if values is None:
        return _none(w)
    left, right_ = 50, 230
    scale = (right_ - left) / (LOG_HIGH - LOG_LOW)

    def x_of(n):
        if n <= 10 ** LOG_LOW:
            return left
        return left + min(math.log10(n) - LOG_LOW, LOG_HIGH - LOG_LOW + 0.4) * scale

    parts, said, y = [], None, 4
    top = y
    block = 14 + 14 * len(CHIPS) + 6
    for e in range(LOG_LOW, LOG_HIGH + 1):
        x = left + (e - LOG_LOW) * scale
        parts.append(_line(x, top, x, top + block * len(SPEED_ROWS) - 4, "var(--ea-line)", 0.6))
    for i, (m, b) in enumerate(SPEED_ROWS):
        yy = top + i * block
        parts.append(_t(6, yy + 11, w["names"][m], 9.5, 600, "var(--ea-ink)", halo=True))
        s = speed(m, b)["chips"]
        for k, chip in enumerate(CHIPS):
            n = i * len(CHIPS) + k
            ry = yy + 16 + k * 14
            want = s[k]["answers"]
            off = not _close(values[n], want)
            parts.append(_t(14, ry + 8.5, w["chips"][chip], 8.5, 600, "var(--ea-ink-2)"))
            end = max(x_of(values[n]), left + 1.2)
            parts.append(_rect(left, ry + 1, end - left, 9, _OFF if off else _INK_2, 1.5))
            label = amount(values[n], lang) if -1e9 < values[n] < 1e9 else _code_number(got[n])
            if len(label) > 12:
                label = label[:11] + "…"
            parts.append(_t(end + 4, ry + 9, label, 8.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)"))
            parts.append(_t(326, ry + 9, w["limit"][s[k]["limit"]], 8, 400, "var(--ea-ink-3)", "end"))
            if off and said is None:
                said = w["off"].format(name=w["names"][m], chip=w["chips"][chip], got=_shown(got[n]), want=_shown(want))
    bottom = top + block * len(SPEED_ROWS)
    for e in (1, 3, 5):
        x = left + (e - LOG_LOW) * scale
        parts.append(_t(x, bottom + 8, whole(10 ** e, lang), 8, 400, "var(--ea-ink-3)", "middle"))
    parts.append(_t(left, bottom + 21, w["unit"], 8.5, 600, "var(--ea-ink-3)"))
    body = _note(w["intro"]) + _svg(bottom + 26, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


def split_calls() -> list:
    """The calls of the picture of exercise 3: (plan, the call)."""
    return [(kind, (*plan(kind), COPY_MS)) for kind in PLANS]


MS_WIDE = 24                   # the ms the width of a bar in the picture of exercise 3 stands for


def split_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["split"]
    pairs = split_calls()
    values, got = _numbers(seen, [c for _, c in pairs])
    if values is None:
        return _none(w)
    left, wide, row = 6, 262, 36
    scale = wide / MS_WIDE
    parts, said = [], None
    for i, (kind, (op_ms, chips, copy_ms)) in enumerate(pairs):
        y = 4 + i * row
        want = answer_ms(op_ms, chips, copy_ms)
        off = not _close(values[i], want)
        parts.append(_t(left, y + 10, w["names"][kind], 9.5, 600, "var(--ea-ink)"))
        x = left
        for k in range(len(op_ms)):
            if k > 0 and chips[k] != chips[k - 1]:
                parts.append(_rect(x, y + 15, copy_ms * scale, 12, _COPY, 0))
                x += copy_ms * scale
            parts.append(_rect(x, y + 15, op_ms[k] * scale, 12, _INK if chips[k] == "npu" else _INK_2, 0))
            x += op_ms[k] * scale
        mine = values[i]
        shown = amount(mine, lang) if -1e6 < mine < 1e6 else _code_number(got[i])
        if len(shown) > 10:
            shown = shown[:9] + "…"
        label = w["ms"].format(ms=shown)
        wide_ = 5.2 * len(label)
        at, anchor = min(x + 4, 326 - wide_), "start"
        if off:
            # the learner's number goes beside its own mark, past the end of the bar where there is room
            mark = left + min(max(mine, 0), MS_WIDE + 3) * scale
            parts.append(_line(mark, y + 12, mark, y + 30, "var(--ea-loss)", 1.6))
            if mark >= x + 2 and mark + 4 + wide_ <= 326:
                at = mark + 4
            elif mark >= x + 2 and mark - 4 - wide_ >= x + 2:
                at, anchor = mark - 4, "end"
        parts.append(_t(at, y + 25, label, 9, 600, "var(--ea-loss-text)" if off else "var(--ea-ink-2)", anchor))
        if off and said is None:
            said = w["off"].format(name=w["names"][kind], got=_shown(got[i]), want=_shown(want))
    y = 4 + row * len(PLANS) + 2
    lx = left
    for key, style in (("npu", _INK), ("cpu", _INK_2), ("copy", _COPY)):
        parts.append(_rect(lx, y, 10, 8, style, 0))
        parts.append(_t(lx + 14, y + 7.5, w["legend"][key], 8.5, 400, "var(--ea-ink-2)"))
        lx += 70
    body = _note(w["intro"]) + _svg(y + 12, w["alt"], parts) + _closing(w, said or w["right"])
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: a model on the made-up phone =============================================================================

DEMO_TEXT = {
    "en": {"models": {"reader": "digit reader", "image": "image model", "qwen": "Qwen3-0.6B", "big": "7B language model"},
           "formats": {32: "FP32", 16: "FP16", 8: "INT8", 4: "INT4"},
           "size": "{name} in {format}: {mb} MB", "fits": "fits in the {app} MB an app may use",
           "big": "too big: an app may use {app} MB",
           "chips": {"cpu": "CPU", "gpu": "GPU", "npu": "NPU"},
           "speed": "{n} trillion FLOP/s", "compute": "computing", "reading": "reading", "ms": "{ms} ms",
           "most": "at most", "per": {"answers": "answers a second", "tokens": "tokens a second"},
           "limit": {"compute": "waits for the chip", "reading": "waits for the memory"},
           "bits": "runs 16 bits", "fewer": "or fewer", "none": "—",
           "alt": "The size of the model against the 3,000 MB an app may use, and three columns for the CPU, the GPU and the NPU of the made-up phone: how long the chip computes one answer, how long reading the weights takes, the most answers a second, and whether the chip waits for itself or for the memory."},
    "nl": {"models": {"reader": "digit reader", "image": "beeldmodel", "qwen": "Qwen3-0.6B", "big": "language model 7B"},
           "formats": {32: "FP32", 16: "FP16", 8: "INT8", 4: "INT4"},
           "size": "{name} in {format}: {mb} MB", "fits": "past in de {app} MB die een app mag gebruiken",
           "big": "te groot: een app mag {app} MB gebruiken",
           "chips": {"cpu": "CPU", "gpu": "GPU", "npu": "NPU"},
           "speed": "{n} biljoen FLOP/s", "compute": "rekenen", "reading": "lezen", "ms": "{ms} ms",
           "most": "hoogstens", "per": {"answers": "antwoorden per seconde", "tokens": "tokens per seconde"},
           "limit": {"compute": "wacht op de chip", "reading": "wacht op het geheugen"},
           "bits": "draait 16 bits", "fewer": "of minder", "none": "—",
           "alt": "De grootte van het model naast de 3.000 MB die een app mag gebruiken, en drie kolommen voor de CPU, de GPU en de NPU van de verzonnen telefoon: hoe lang de chip over één antwoord rekent, hoe lang het lezen van de weights duurt, het hoogste aantal antwoorden per seconde, en of de chip op zichzelf wacht of op het geheugen."},
}


def demo_picture(model: str, bits: int, lang: str) -> str:
    """The demo: `model` in `bits` on the made-up phone."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    model = model if model in PARAMETERS else DEMO_MODEL
    bits = bits if bits in FORMATS else DEMO_BITS
    s = speed(model, bits)
    parts = [_t(6, 13, w["size"].format(name=w["models"][model], format=w["formats"][bits], mb=megabytes(s["mb"], lang)),
                10, 600, "var(--ea-ink)")]
    track = 318
    parts.append(_rect(6, 20, track, 8, _TRACK, 2))
    parts.append(_rect(6, 20, min(s["mb"] / APP_MB, 1) * track, 8, _INK if s["fits"] else _INK_2, 2))
    note = w["fits" if s["fits"] else "big"].format(app=whole(APP_MB, lang))
    parts.append(_t(6, 41, note, 8.5, 600, "var(--ea-ink-2)"))
    per = w["per"]["tokens" if model in TOKENS else "answers"]
    col, top_ = 104, 52
    for k, chip in enumerate(CHIPS):
        x = 6 + k * (col + 3)
        c = s["chips"][k]
        parts.append(_rect(x, top_, col, 24, _SOFT, 3))
        parts.append(_t(x + 5, top_ + 11, w["chips"][chip], 9.5, 600, "var(--ea-ink)"))
        parts.append(_t(x + 5, top_ + 20, w["speed"].format(n=amount(CHIP_FLOPS[k] / 1e12, lang)), 7.5, 400,
                        "var(--ea-ink-3)"))
        y = top_ + 38
        if not s["fits"] or c is None:
            first, second = (w["none"], "") if c is not None else (w["bits"], w["fewer"])
            parts.append(_t(x + 5, y, first, 8.5, 600, "var(--ea-ink-2)"))
            if second:
                parts.append(_t(x + 5, y + 12, second, 8.5, 600, "var(--ea-ink-2)"))
            continue
        longest = max(c["compute"], c["reading"])
        for label, key in ((w["compute"], "compute"), (w["reading"], "reading")):
            parts.append(_t(x + 5, y, label, 8, 400, "var(--ea-ink-3)"))
            parts.append(_t(x + col - 4, y, w["ms"].format(ms=milliseconds(c[key] * 1000, lang)), 8.5, 600, "var(--ea-ink)",
                            "end"))
            parts.append(_rect(x + 5, y + 4, (col - 10) * c[key] / longest, 5, _INK if key == c["limit"] else _INK_2, 1))
            y += 24
        parts.append(_t(x + 5, y, w["most"], 8, 400, "var(--ea-ink-3)"))
        parts.append(_t(x + 5, y + 13, amount(c["answers"], lang), 10.5, 600, "var(--ea-ink)"))
        parts.append(_t(x + 5, y + 25, per, 8, 400, "var(--ea-ink-2)"))
        parts.append(_t(x + 5, y + 39, w["limit"][c["limit"]], 8, 600, "var(--ea-ink-2)"))
    return _svg(top_ + 38 + 48 + 44, w["alt"], parts)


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


def _same(a, b) -> bool:
    """The same number within one part in a billion, or the same text."""
    ra, rb = _real(a), _real(b)
    if ra is None or rb is None:
        return check.same_value(a, b)
    return math.isclose(ra, rb, rel_tol=1e-9, abs_tol=1e-12)


def _size(line: str) -> str:
    return ("def model_megabytes(model, bits):\n"
            "    parameters = 0\n"
            "    for p in model.parameters():\n"
            "        parameters = parameters + p.numel()\n"
            f"    return {line}\n")


_S_START = _size("...")
_S = _size("parameters * bits / 8 / 1000000")
_S_BITS = _size("parameters * bits / 1000000")
_S_BYTES = _size("parameters * bits / 8")
_S_FOUR = _size("parameters * 4 / 1000000")
_S_MIB = _size("parameters * bits / 8 / 1024 / 1024")


def _speed(line: str) -> str:
    return ("def most_answers_per_second(flops, megabytes, flops_per_second, gb_per_second):\n"
            "    compute = flops / flops_per_second\n"
            "    reading = megabytes / 1000 / gb_per_second\n"
            f"    slowest = {line}\n"
            "    return 1 / slowest\n")


_A_START = _speed("...")
_A = _speed("max(compute, reading)")
_A_MIN = _speed("min(compute, reading)")
_A_SUM = _speed("compute + reading")
_A_COMPUTE = _speed("compute")
_A_READING = _speed("reading")


def _split(test: str) -> str:
    return ("def answer_ms(op_ms, chips, copy_ms):\n"
            "    total = 0\n"
            "    for k in range(len(op_ms)):\n"
            "        total = total + op_ms[k]\n"
            f"        if {test}:\n"
            "            total = total + copy_ms\n"
            "    return total\n")


_M_START = _split("...")
_M = _split("k > 0 and chips[k] != chips[k - 1]")
_M_EVERY = _split("k > 0")
_M_SAME = _split("k > 0 and chips[k] == chips[k - 1]")
_M_FIRST = _split("chips[k] != chips[k - 1]")

_LM_CALL = (2_000_000_000, 500, 1_000_000_000_000, 50)   # a language model of 1 billion parameters in INT4, on the GPU
_SPLIT_CALL = ([0.4, 0.5, 0.4, 0.1], ["npu", "cpu", "npu", "npu"], 2)

EXERCISES = {
    "size": FunctionBox(
        name="size",
        function="model_megabytes",
        start=_S_START,
        solution=_S,
        show=_shown,
        compare=_same,
        visible=[(READER, 32)],
        hidden=[(READER, 8), (READER, 4), (LAYER, 32), (LAYER, 16), (IMAGE, 8), (QWEN, 4), (BIG, 4), (READER, 1)],
        first=[_DOTS],
        picture=size_picture,
        mistakes=[
            Mistake("bits", wrong=_S_BITS,
                    en="`{call}` gives {got}, and it should give {want}: that is the number of bits, in millions. How many bits go into a byte?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het aantal bits, in miljoenen. Hoeveel bits gaan er in een byte?"),
            Mistake("bytes", wrong=_S_BYTES,
                    en="`{call}` gives {got}, and it should give {want}: that is the number of bytes. How many bytes go into a MB?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat is het aantal bytes. Hoeveel bytes gaan er in een MB?"),
            Mistake("four", wrong=_S_FOUR,
                    en="`{call}` gives {got}, and it should give {want}: that gives every parameter 4 bytes, as in FP32. Does your function use `bits`?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo krijgt elke parameter 4 bytes, zoals in FP32. Gebruikt je functie `bits`?"),
            Mistake("mib", wrong=_S_MIB,
                    en="`{call}` gives {got}, and it should give {want}: that counts a MB as 1,048,576 bytes. How many bytes does this lesson count in a MB?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je een MB als 1.048.576 bytes. Hoeveel bytes telt deze les in een MB?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the MB of the model: the number of parameters times the bits of each, in bytes, in MB.",
                      "nl": "Vervang de `...` door de MB van het model: het aantal parameters keer de bits van elke parameter, in bytes, in MB."},
            "arguments": {"en": "The check calls `{call}`, with a model and a number, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(model, bits)`?",
                          "nl": "De check roept `{call}` aan, met een model en een getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(model, bits)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you multiply the parameters by the bits of each, and turn the bits into bytes and the bytes into MB?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Vermenigvuldig je de parameters met de bits van elke parameter, en maak je van de bits bytes en van de bytes MB?"},
            "almost": {"en": "Right for the digit reader in FP32. But `{call}` gives {got}, and it should give {want}. Does your function use `parameters` and `bits`, and give no fixed number?",
                       "nl": "Goed voor de digit reader in FP32. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie `parameters` en `bits`, en geeft de functie geen vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still begin its last line with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Begint de laatste regel nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. The digit reader takes 0.206592 MB in FP32, and Qwen3-0.6B 298.02496 MB in INT4. In the picture: which model fits in no format?",
                        "nl": "Goed in alle {n} gevallen. De digit reader neemt in FP32 0,206592 MB in, en Qwen3-0.6B in INT4 298,02496 MB. In het plaatje: welk model past in geen enkel formaat?"},
        },
    ),
    "speed": FunctionBox(
        name="speed",
        function="most_answers_per_second",
        start=_A_START,
        solution=_A,
        show=_shown,
        compare=_same,
        visible=[_LM_CALL],
        hidden=[c for _, c in speed_calls()] + [(1000, 1000, 1000, 1), (10, 0, 5, 50), (0, 100, 4_000_000_000_000, 50)],
        first=[_DOTS],
        picture=speed_picture,
        mistakes=[
            Mistake("min", wrong=_A_MIN,
                    en="`{call}` gives {got}, and it should give {want}: that takes the quicker of the two times. While one is done, is the other one done too?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo neem je de snelste van de twee tijden. Is de andere klaar als de snelste klaar is?"),
            Mistake("sum", wrong=_A_SUM,
                    en="`{call}` gives {got}, and it should give {want}: that adds the two times, as if the chip waits while the weights come in. The chip computes while it reads: which of the two takes longest?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je de twee tijden op, alsof de chip stilstaat terwijl de weights binnenkomen. De chip rekent terwijl de weights binnenkomen: welke van de twee duurt het langst?"),
            Mistake("compute", wrong=_A_COMPUTE,
                    en="`{call}` gives {got}, and it should give {want}: that looks only at the computing. How long does reading the weights take?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo kijk je alleen naar het rekenen. Hoe lang duurt het lezen van de weights?"),
            Mistake("reading", wrong=_A_READING,
                    en="`{call}` gives {got}, and it should give {want}: that looks only at the reading. How long does the chip compute?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo kijk je alleen naar het lezen. Hoe lang rekent de chip?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the slower of the two times: the computing, and the reading of the weights.",
                      "nl": "Vervang de `...` door de langste van de twee tijden: het rekenen, en het lezen van de weights."},
            "arguments": {"en": "The check calls `{call}`, with four numbers, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(flops, megabytes, flops_per_second, gb_per_second)`?",
                          "nl": "De check roept `{call}` aan, met vier getallen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(flops, megabytes, flops_per_second, gb_per_second)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `slowest` the longer of the two times?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `slowest` de langste van de twee tijden?"},
            "almost": {"en": "Right for the language model on the GPU. But `{call}` gives {got}, and it should give {want}. Does `slowest` come from `compute` and `reading`, and not from a fixed number?",
                       "nl": "Goed voor het language model op de GPU. Maar `{call}` geeft {got}, en het moet {want} zijn. Komt `slowest` uit `compute` en `reading`, en niet uit een vast getal?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return 1 / slowest`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return 1 / slowest`?"},
            "correct": {"en": "Right in all {n} cases. The GPU computes a token in 0.002 seconds, and then waits 0.008 seconds for the weights: 100 tokens a second. In the picture: which model gains the most from the NPU?",
                        "nl": "Goed in alle {n} gevallen. De GPU rekent een token uit in 0,002 seconde, en wacht dan 0,008 seconde op de weights: 100 tokens per seconde. In het plaatje: welk model wint het meest bij de NPU?"},
        },
    ),
    "split": FunctionBox(
        name="split",
        function="answer_ms",
        start=_M_START,
        solution=_M,
        show=_shown,
        compare=_same,
        visible=[_SPLIT_CALL],
        hidden=[c for _, c in split_calls()] + [([1, 1], ["cpu", "npu"], 3), ([2, 2, 2], ["npu", "npu", "cpu"], 1.5),
                                                ([1], ["gpu"], 3), ([], [], 2), ([1, 2, 3], ["a", "b", "a"], 0)],
        first=[_DOTS],
        picture=split_picture,
        mistakes=[
            Mistake("every", wrong=_M_EVERY,
                    en="`{call}` gives {got}, and it should give {want}: that adds a copy after every operation. Does the data move when two operations run on the same chip?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je na elke operatie een kopie. Moet de data verhuizen als twee operaties op dezelfde chip draaien?"),
            Mistake("same", wrong=_M_SAME,
                    en="`{call}` gives {got}, and it should give {want}: that adds a copy where the chip stays the same. Where does the data have to move?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: zo tel je een kopie waar de chip dezelfde blijft. Waar moet de data verhuizen?"),
            Mistake("first", wrong=_M_FIRST,
                    en="`{call}` gives {got}, and it should give {want}: for the first operation, `chips[k - 1]` is `chips[-1]`, the chip of the last operation. Has the first operation a chip before it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: bij de eerste operatie is `chips[k - 1]` gelijk aan `chips[-1]`, de chip van de laatste operatie. Is er bij de eerste operatie al een chip om mee te vergelijken?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the test of a switch: operation `k` runs on a chip that differs from the chip of the operation before it.",
                      "nl": "Vervang de `...` door de test van een wissel: operatie `k` draait op een chip die verschilt van de chip van de vorige operatie."},
            "arguments": {"en": "The check calls `{call}`, with two lists and a number, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(op_ms, chips, copy_ms)`?",
                          "nl": "De check roept `{call}` aan, met twee lijsten en een getal, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(op_ms, chips, copy_ms)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your test hold only where operation `k` runs on a chip that differs from the one before it?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Klopt je test alleen waar operatie `k` op een andere chip draait dan de vorige operatie?"},
            "almost": {"en": "Right for the four operations. But `{call}` gives {got}, and it should give {want}. Does your function use its arguments, and does its test hold only at a switch?",
                       "nl": "Goed voor de vier operaties. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de argumenten, en klopt de test alleen bij een wissel?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return total`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return total`?"},
            "correct": {"en": "Right in all {n} cases. The four operations take 1.4 ms, and the switch to the CPU and back costs 2 copies of 2 ms: 5.4 ms. In the picture: which plan is the slowest?",
                        "nl": "Goed in alle {n} gevallen. De vier operaties kosten 1,4 ms, en de wissel naar de CPU en terug kost 2 kopieën van 2 ms: 5,4 ms. In het plaatje: welk plan is het traagst?"},
        },
    ),
}

# The lesson is done when these are correct. "runtime" is the choice question at the end.
REQUIRED = ["size", "speed", "split", "runtime"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("size", _S_START, "empty", None),
    ("size", "", "empty", None),
    ("size", _S, "correct", None),
    ("size", _size("bits / 8 * parameters / 1000000"), "correct", None),
    ("size", _size("parameters * (bits / 8) / 1000000"), "correct", None),
    ("size", _S_BITS, "wrong", "bits"),
    ("size", _S_BYTES, "wrong", "bytes"),
    ("size", _S_FOUR, "wrong", "four"),
    ("size", _S_MIB, "wrong", "mib"),
    ("size", "def model_megabytes(model, bits):\n    return 0.206592\n", "almost", None),
    ("size", _size("parameter * bits / 8 / 1000000"), "error", None),
    ("size", _size("parameters * bits / 8 / 100000"), "wrong", None),
    ("size", _S.replace("(model, bits)", "(model)"), "error", "arguments"),
    ("size", _S.replace("    return parameters", "    size = parameters"), "wrong", "no-return"),
    ("size", _S.replace("    return parameters * bits / 8 / 1000000\n", "    print(parameters * bits / 8 / 1000000)\n"),
     "wrong", "prints"),
    ("size", _S.replace("    return parameters", "    extra = ...\n    return parameters"), "wrong", "dots-left"),
    ("size", "x = 1\n", "wrong", "no-function"),
    ("speed", _A_START, "empty", None),
    ("speed", "", "empty", None),
    ("speed", _A, "correct", None),
    ("speed", _speed("max(reading, compute)"), "correct", None),
    ("speed", _speed("compute if compute > reading else reading"), "correct", None),
    ("speed", _A_MIN, "wrong", "min"),
    ("speed", _A_SUM, "wrong", "sum"),
    ("speed", _A_COMPUTE, "wrong", "compute"),
    ("speed", _A_READING, "wrong", "reading"),
    ("speed", _speed("0.01"), "almost", None),
    ("speed", _speed("max(compute, readings)"), "error", None),
    ("speed", _speed("compute * reading"), "wrong", None),
    ("speed", _A.replace("(flops, megabytes, flops_per_second, gb_per_second)", "(flops, megabytes, flops_per_second)"),
     "error", "arguments"),
    ("speed", _A.replace("    return 1 / slowest", "    answers = 1 / slowest"), "wrong", "no-return"),
    ("speed", _A.replace("    return 1 / slowest", "    print(1 / slowest)"), "wrong", "prints"),
    ("speed", _A.replace("    return 1 / slowest", "    extra = ...\n    return 1 / slowest"), "wrong", "dots-left"),
    ("speed", "x = 1\n", "wrong", "no-function"),
    ("split", _M_START, "empty", None),
    ("split", "", "empty", None),
    ("split", _M, "correct", None),
    ("split", _split("k >= 1 and chips[k - 1] != chips[k]"), "correct", None),
    ("split", _split("0 < k and not chips[k] == chips[k - 1]"), "correct", None),
    ("split", _M_EVERY, "wrong", "every"),
    ("split", _M_SAME, "wrong", "same"),
    ("split", _M_FIRST, "wrong", "first"),
    ("split", "def answer_ms(op_ms, chips, copy_ms):\n    return 5.4\n", "almost", None),
    ("split", _split("k > 0 and chip[k] != chips[k - 1]"), "error", None),
    ("split", _split("k > 0 and op_ms[k] != op_ms[k - 1]"), "wrong", None),
    ("split", _M.replace("(op_ms, chips, copy_ms)", "(op_ms, chips)"), "error", "arguments"),
    ("split", _M.replace("    return total\n", "    result = total\n"), "wrong", "no-return"),
    ("split", _M.replace("    return total\n", "    print(total)\n"), "wrong", "prints"),
    ("split", _M.replace("    return total\n", "    extra = ...\n    return total\n"), "wrong", "dots-left"),
    ("split", "x = 1\n", "wrong", "no-function"),
]
