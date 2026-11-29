# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The checks of the lesson sys-onnx: exporting a network to an ONNX file, listing the operations in its graph, and
running it with ONNX Runtime; the pictures of the learner's functions, the picture of the idea, and the demo that goes
through the operations of the digit reader one at a time.

The network is the course's digit reader, data/course-qmnist-cnn.pt, the one that *Using a pretrained model* loaded and
*Packing a model* wrote as a safetensors file. When the lesson opens, this module exports it once with
torch.onnx.export to work/onnx/reader.onnx, the file of exercises 2 and 3 and the demo, so that they work before
exercise 1 does; a small MLP with fixed random weights and two files built by hand with onnx.helper are the other
cases. Every file lives in the learner's work folder, work/onnx/. The pixels are the 1,000 test digits of QMNIST in
data/qmnist-small.npz, from 0 to 1 with the ink at 1, as the reader learned them.

torch.onnx.export logs its progress, and long tracebacks when an export fails, through Python's logging; this module
turns those loggers down, so that a learner reads the check and not PyTorch's notes. Every value a learner's code gives
back is shown through html.escape."""
import copy
import html
import logging
import math
import os
import pathlib
import re

import numpy as np
import onnx
import onnxruntime
import torch
import torch.onnx   # the first import takes seconds: here, when the lesson opens, and not in a check
from torch import nn

from everything_ai import check, models, paths, yours
from everything_ai.check import FunctionBox, Mistake

for _name in ("torch.onnx", "torch._subclasses.fake_tensor", "torch.export", "torch._export", "onnxscript"):
    logging.getLogger(_name).setLevel(logging.CRITICAL)
onnxruntime.set_default_logger_severity(3)   # errors only

LESSON = "sys-onnx"
LANGS = ("en", "nl")

PICTURE_SECONDS = 3            # what the learner's function gets for a picture, except an export
EXPORT_SECONDS = 15            # what an export gets: about a second on a laptop, more on a busy one
SHOWN_FIRST = 8                # the picture of exercise 3: the first 8 test digits, and the first 8 the reader misreads


# ======== the files: work/onnx/ ===========================================================================================

class OnnxPath(pathlib.Path):
    """A file in work/onnx/, shown in a check as `C.onnx_path("reader.onnx")`. Each call of a check gets its own copy
    (check._copy), and a copy puts the file the way the check needs it: a file of the course (`content`) is written
    again when it is gone or changed, and the file an export should write (`fresh`) is removed first, also its
    `.data` beside it, so that an old file cannot count for a new export."""

    def __init__(self, *segments, content: bytes | None = None, fresh: bool = False):
        super().__init__(*segments)
        self.content, self.fresh = content, fresh

    def with_segments(self, *segments):
        return pathlib.Path(*segments)   # .parent and the like are plain paths

    def __repr__(self) -> str:
        return f'C.onnx_path("{self.name}")'

    def __deepcopy__(self, memo):
        if self.fresh:
            for p in (pathlib.Path(self), pathlib.Path(str(self) + ".data")):
                p.unlink(missing_ok=True)
        if self.content is not None:
            self.parent.mkdir(parents=True, exist_ok=True)
            if not self.is_file() or self.read_bytes() != self.content:
                self.write_bytes(self.content)
        return OnnxPath(self, content=self.content, fresh=self.fresh)


def onnx_path(name: str) -> OnnxPath:
    """A file in the learner's work folder, work/onnx/<name>, for the worked example and the learner's own code."""
    folder = paths.WORK / "onnx"
    folder.mkdir(parents=True, exist_ok=True)
    return OnnxPath(folder / name)


def _course_file(name: str, data: bytes) -> OnnxPath:
    out = OnnxPath(paths.WORK / "onnx" / name, content=data)
    copy.deepcopy(out)   # writes it
    return out


def _fresh(name: str) -> OnnxPath:
    return OnnxPath(paths.WORK / "onnx" / name, fresh=True)


# ======== the networks and the pixels =====================================================================================

class _Reader(models.DigitCNN):
    """The digit reader, shown in a check as `C.READER`."""

    def __repr__(self) -> str:
        return "C.READER"


class _MLP(nn.Module):
    """A small MLP like the one of *Project: an MLP that reads handwritten digits*, with fixed random weights, shown
    as `C.MLP`: the second network of exercise 1."""

    def __init__(self):
        super().__init__()
        self.hidden = nn.Linear(784, 32)
        self.out = nn.Linear(32, 10)

    def forward(self, images):
        return self.out(torch.relu(self.hidden(images)))

    def __repr__(self) -> str:
        return "C.MLP"


def _reader() -> _Reader:
    model = _Reader()
    model.load_state_dict(torch.load(models.DIGIT_CNN, weights_only=True))
    model.eval()
    return model


def _mlp() -> _MLP:
    model = _MLP()
    g = torch.Generator().manual_seed(51)
    with torch.no_grad():
        for p in model.parameters():
            p.copy_(torch.randn(p.shape, generator=g) * 0.05)
    model.eval()
    return model


class _Pixels(np.ndarray):
    """The pixels of digits, shown in a check by their name, such as `C.PIXELS`."""
    shown = "C.PIXELS"

    def __repr__(self) -> str:
        return self.shown


class _Eight(_Pixels):
    shown = "C.EIGHT"


class _Train(_Pixels):
    shown = "C.TRAIN"


_DATA = np.load(paths.ROOT / "data" / "qmnist-small.npz")
_TEST = (_DATA["test_images"] / 255).astype(np.float32)
LABELS = _DATA["test_labels"].astype(int)
PIXELS = _TEST.view(_Pixels)                                            # the 1,000 test digits
EIGHT = _TEST[:8].copy().view(_Eight)                                   # the first 8 of them
TRAIN = (_DATA["train_images"][:1500] / 255).astype(np.float32).view(_Train)   # 1,500 other digits
READER = _reader()
MLP = _mlp()


def export_reader(model, path):
    model.eval()
    example = torch.zeros(1, 784)
    batch = {0: "batch"}
    torch.onnx.export(model, (example,), path, dynamic_shapes=(batch,), external_data=False, verbose=False)
    return path


def operations(path):
    model = onnx.load(path)
    ops = []
    for node in model.graph.node:
        ops.append(node.op_type)
    return ops


def predict(path, pixels):
    session = onnxruntime.InferenceSession(path)
    name = session.get_inputs()[0].name
    scores = session.run(None, {name: pixels})[0]
    return scores.argmax(axis=1)


def _exported(model) -> bytes:
    """The ONNX file of `model`, as exercise 1 writes it."""
    folder = paths.WORK / "onnx"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"_course-{type(model).__name__.strip('_').lower()}.onnx"
    export_reader(copy.deepcopy(model), target)
    data = target.read_bytes()
    target.unlink(missing_ok=True)
    return data


def _by_hand(kind: str) -> bytes:
    """Two small files built with onnx.helper, for exercises 2 and 3: `logistic`, a linear layer with a sigmoid
    whose input is called `image`; `identity`, one operation that gives its input back."""
    from onnx import TensorProto, helper, numpy_helper
    if kind == "identity":
        nodes = [helper.make_node("Identity", ["pixels"], ["same"], name="copy")]
        inputs = [helper.make_tensor_value_info("pixels", TensorProto.FLOAT, ["batch", 784])]
        outputs = [helper.make_tensor_value_info("same", TensorProto.FLOAT, ["batch", 784])]
        weights = []
    else:
        rng = np.random.default_rng(51)
        w = rng.normal(0, 0.05, (784, 10)).astype(np.float32)
        b = np.zeros(10, dtype=np.float32)
        nodes = [helper.make_node("MatMul", ["image", "w"], ["product"], name="times"),
                 helper.make_node("Add", ["product", "b"], ["sum"], name="plus"),
                 helper.make_node("Sigmoid", ["sum"], ["chance"], name="squash")]
        inputs = [helper.make_tensor_value_info("image", TensorProto.FLOAT, ["batch", 784])]
        outputs = [helper.make_tensor_value_info("chance", TensorProto.FLOAT, ["batch", 10])]
        weights = [numpy_helper.from_array(w, "w"), numpy_helper.from_array(b, "b")]
    graph = helper.make_graph(nodes, kind, inputs, outputs, weights)
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 20)], producer_name="everything-ai")
    model.ir_version = 10
    onnx.checker.check_model(model)
    return model.SerializeToString()


_BYTES = check.kept("sys-onnx-files", lambda: {"reader": _exported(_reader()), "mlp": _exported(_mlp()),
                                               "logistic": _by_hand("logistic"), "identity": _by_hand("identity")})
READER_FILE = _course_file("reader.onnx", _BYTES["reader"])
MLP_FILE = _course_file("mlp.onnx", _BYTES["mlp"])
LOGISTIC_FILE = _course_file("logistic.onnx", _BYTES["logistic"])
IDENTITY_FILE = _course_file("identity.onnx", _BYTES["identity"])
MY_READER = _fresh("my-reader.onnx")   # where exercise 1 writes the reader
MY_MLP = _fresh("my-mlp.onnx")


# ======== the numbers =====================================================================================================

def _dims(value_info) -> list:
    """The shape of an input or output of a file: a whole number per dimension, or the name of a free one."""
    return [d.dim_param or d.dim_value for d in value_info.type.tensor_type.shape.dim]


def _shape_text(dims, lang: str = "en") -> str:
    """A shape as the pictures write it: batch × 8 × 28 × 28; a dimension without a size or a name as ?."""
    return " × ".join(d if isinstance(d, str) else whole(d, lang) if isinstance(d, int) else "?" for d in dims)


def _graph_facts() -> dict:
    model = onnx.load(READER_FILE)
    inferred = onnx.shape_inference.infer_shapes(model)
    shapes = {v.name: _dims(v) for v in list(inferred.graph.value_info) + list(model.graph.input) + list(model.graph.output)}
    weights = {i.name: (list(i.dims), onnx.numpy_helper.to_array(i)) for i in model.graph.initializer}
    nodes = []
    for node in model.graph.node:
        inputs = []
        for name in node.input:
            if name in weights:
                dims, values = weights[name]
                kind = "shape" if name.startswith("val_") else "weight"
                inputs.append({"name": name, "kind": kind, "dims": dims, "count": int(values.size),
                               "values": values.ravel().tolist() if kind == "shape" else None})
            else:
                inputs.append({"name": name, "kind": "tensor", "dims": shapes.get(name, [])})
        nodes.append({"op": node.op_type, "name": node.name, "inputs": inputs, "output": node.output[0],
                      "out_dims": shapes.get(node.output[0], []),
                      "weights": sum(i["count"] for i in inputs if i["kind"] == "weight")})
    for k, n in enumerate(nodes):   # where each tensor comes from: the input of the file, or an operation before
        for i in n["inputs"]:
            if i["kind"] == "tensor":
                i["from"] = next((j + 1 for j in range(k) if nodes[j]["output"] == i["name"]), 0)
    return {"nodes": nodes, "input": (model.graph.input[0].name, _dims(model.graph.input[0])),
            "output": (model.graph.output[0].name, _dims(model.graph.output[0])),
            "opset": next(o.version for o in model.opset_import if o.domain in ("", "ai.onnx")),
            "weights": sum(n["weights"] for n in nodes)}


def _run_facts() -> dict:
    session = onnxruntime.InferenceSession(READER_FILE)
    scores = session.run(None, {session.get_inputs()[0].name: np.asarray(_TEST)})[0]
    with torch.no_grad():
        ref = READER(torch.from_numpy(np.asarray(_TEST))).numpy()
    return {"digits": scores.argmax(axis=1), "torch": ref.argmax(axis=1), "most_apart": float(np.abs(scores - ref).max()),
            "right": int((scores.argmax(axis=1) == LABELS).sum()), "same": int((scores.argmax(axis=1) == ref.argmax(axis=1)).sum())}


def facts() -> dict:
    """The numbers the texts, the pictures and the tests use."""
    def make():
        out = _graph_facts()
        out.update(_run_facts())
        out["size"] = len(_BYTES["reader"])
        out["safetensors"] = 207_424   # the reader as a safetensors file, as *Packing a model* wrote it
        return out
    return check.kept("sys-onnx-facts", make)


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


def percent(x: float, lang: str) -> str:
    """A share as the demo writes it: 97.3 %, and two decimals below 1 %: 0.15 %."""
    digits = 2 if x < 1 else 1
    return _local(f"{x:.{digits}f}", lang) + " %"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code."""
    return "".join(f"<code>{part}</code>" if k % 2 else part for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


_HALO = ";paint-order:stroke;stroke:var(--ea-page);stroke-width:3px;stroke-linejoin:round"


def _t(x: float, y: float, text_: str, size_: float = 12.5, weight: int = 400, fill: str = "var(--ea-ink)",
       anchor: str = "start", halo: bool = False, code: bool = False) -> str:
    """A text; with a halo, a line drawn before it stops short of the letters; with code, in the code font."""
    font = "font-family:var(--ea-font-code);" if code else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="{font}font-size:{size_}px;'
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


def _down(x: float, y1: float, y2: float, stroke: str = "var(--ea-ink-2)") -> str:
    """A line from y1 down to y2 with a head at y2."""
    head = f'<path d="M{x:.1f},{y2:.1f} L{x - 3:.1f},{y2 - 5:.1f} L{x + 3:.1f},{y2 - 5:.1f} Z" style="fill:{stroke}"/>'
    return _line(x, y1, x, y2 - 5, stroke, 1.2) + head


def _right(x1: float, x2: float, y: float, stroke: str = "var(--ea-ink-3)") -> str:
    """A short line from x1 to x2 with a head at x2."""
    head = f'<path d="M{x2:.1f},{y:.1f} L{x2 - 4:.1f},{y - 2.5:.1f} L{x2 - 4:.1f},{y + 2.5:.1f} Z" style="fill:{stroke}"/>'
    return _line(x1, y, x2 - 4, y, stroke, 1) + head


_BOX = "fill:none;stroke:var(--ea-ink-2);stroke-width:1"
_BOX_OFF = "fill:none;stroke:var(--ea-loss);stroke-width:1.4"
_PICKED = "fill:none;stroke:var(--ea-ink);stroke-width:1.8"
_SOFT = "fill:var(--ea-ink-2);opacity:0.12"
_PARAM = "fill:var(--ea-param)"
_TRACK = "fill:var(--ea-line)"

IDEA_TEXT = {
    "en": {"torch": "PyTorch", "torch_line": "the class with forward, and the state_dict with {n} weights",
           "export": "torch.onnx.export, with an example input",
           "onnx": "reader.onnx", "onnx_line": "{ops} operations in order, with the same {n} weights",
           "chain": "Reshape → Conv → Relu → MaxPool → … → Gemm",
           "run": "onnxruntime.InferenceSession, or ONNX Runtime in C++, C#, Java",
           "places": ["server", "gateway", "phone", "browser"],
           "alt": "From top to bottom: the digit reader in PyTorch, its class with forward and its state_dict with 51,648 weights; torch.onnx.export writes it, with an example input, to one file, reader.onnx, with 12 operations in order and the same weights; ONNX Runtime runs that file on a server, a gateway, a phone or in a browser."},
    "nl": {"torch": "PyTorch", "torch_line": "de class met forward, en de state_dict met {n} weights",
           "export": "torch.onnx.export, met een voorbeeldinvoer",
           "onnx": "reader.onnx", "onnx_line": "{ops} operaties op volgorde, met dezelfde {n} weights",
           "chain": "Reshape → Conv → Relu → MaxPool → … → Gemm",
           "run": "onnxruntime.InferenceSession, of ONNX Runtime in C++, C#, Java",
           "places": ["server", "gateway", "telefoon", "browser"],
           "alt": "Van boven naar beneden: de digit reader in PyTorch, de class met forward en de state_dict met 51.648 weights; torch.onnx.export schrijft de reader, met een voorbeeldinvoer, naar één bestand, reader.onnx, met 12 operaties op volgorde en dezelfde weights; ONNX Runtime draait dat bestand op een server, een gateway, een telefoon of in een browser."},
}


def idea_picture(lang: str) -> str:
    lang = _lang(lang)
    w = IDEA_TEXT[lang]
    f = facts()
    n = whole(f["weights"], lang)
    parts = [_rect(20, 4, 290, 36, _BOX, 3),
             _t(165, 19, w["torch"], 10, 600, "var(--ea-ink)", "middle"),
             _t(165, 32, w["torch_line"].format(n=n), 8.5, 400, "var(--ea-ink-2)", "middle"),
             _down(165, 42, 68),
             _t(165, 58, w["export"], 8.5, 600, "var(--ea-ink-2)", "middle", halo=True),
             _rect(20, 70, 290, 50, _BOX, 3),
             _t(165, 85, w["onnx"], 10, 600, "var(--ea-ink)", "middle", code=True),
             _t(165, 98, w["onnx_line"].format(ops=len(f["nodes"]), n=n), 8.5, 400, "var(--ea-ink-2)", "middle"),
             _t(165, 112, w["chain"], 8.5, 400, "var(--ea-ink-3)", "middle", code=True),
             _down(165, 122, 148),
             _t(165, 138, w["run"], 8.5, 600, "var(--ea-ink-2)", "middle", halo=True)]
    for k, place in enumerate(w["places"]):
        x = 20 + k * 74
        parts.append(_rect(x, 150, 68, 22, _BOX, 3))
        parts.append(_t(x + 34, 165, place, 9, 600, "var(--ea-ink)", "middle"))
    return _svg(176, w["alt"], parts)


# ======== the pictures of the learner's functions =============================================================================

YOURS_TEXT = {
    "en": {
        "export": {"title": "Your file",
                   "intro": "What your `export_reader` writes for the digit reader, as ONNX Runtime reads it, and what the file says for the first 8 test digits: in ink where it is right, in the color of mistakes with the right digit in brackets where it is wrong.",
                   "path": "file", "size": "{name}, {size} bytes", "one": "one file",
                   "two": "two files, with {name}.data",
                   "input": "input", "output": "output", "ops": "operations", "shape": "{name}: {shape}",
                   "none": "Your `export_reader` writes no file yet.",
                   "missing": "After your function, `{name}` does not exist.",
                   "right": "One file of about 220,000 bytes, which takes any number of rows of 784 pixels and gives 10 scores for each. ONNX Runtime reads the first 8 digits as PyTorch does.",
                   "cannot": "ONNX Runtime cannot give your file a batch of 8 rows of 784 pixels: its input has the shape {shape}, and a batch of digits has the shape batch × 784.",
                   "other": "For these 8 digits, your file does not give the answers of the digit reader. Does your function export `model`?",
                   "split": "Your file keeps the weights in a second file. With one file, nothing gets lost on the way to the gateway.",
                   "alt": "A list of what is in your file: its size, its input and output with their shapes, and the number of operations; under it the first 8 test digits, each with the digit your file gives."},
        "ops": {"title": "Your operations",
                "intro": "Your `operations` for the course's file of the digit reader, `reader.onnx`, in the order of its graph: from the input, rows of 784 pixels, at the top left, to the output, 10 scores for each digit, at the bottom right.",
                "none": "Your `operations` gives no list for this file yet.",
                "missing": "—",
                "right": "12 operations: two image layers, `Conv`, each with `Relu` and `MaxPool` after it, and three linear layers, `Gemm`, with a `Relu` after the first. The two `Reshape` only change the shape of the numbers: a square of 28 by 28 at the start, one row again after the image layers.",
                "off": "Operation {k} of your list is {got}, and the file says {want}.",
                "length": "Your list has {n} items, and the file holds 12 operations.",
                "alt": "Twelve boxes in two rows, the operations of the digit reader in order, each with the name your function gives it; a box in the color of mistakes where your name differs from the file."},
        "predict": {"title": "Your answers",
                    "intro": "Your `predict` with the course's file `reader.onnx` on the 1,000 test digits: the first 8, and the first 8 that the reader gets wrong in PyTorch, each with the digit your function gives, in ink where it is right, in the color of mistakes with the right digit in brackets where it is wrong.",
                    "none": "Your `predict` gives no digits for these pixels yet.",
                    "right": "ONNX Runtime reads 929 of the 1,000 digits right, and gives the same digit as the reader in PyTorch for all 1,000: their scores differ by less than 0.0001.",
                    "off": "Your function reads {right} of the 1,000 digits right, and differs from the reader in PyTorch for {other} of them.",
                    "alt": "The first 8 test digits and the first 8 that the reader gets wrong, each with the digit your function gives, and in brackets the right digit where it is wrong."},
    },
    "nl": {
        "export": {"title": "Jouw bestand",
                   "intro": "Wat je `export_reader` voor de digit reader schrijft, zoals ONNX Runtime het leest, en wat het bestand zegt bij de eerste 8 testcijfers: in inkt waar het klopt, in de kleur van fouten met het goede cijfer tussen haakjes waar het niet klopt.",
                   "path": "bestand", "size": "{name}, {size} bytes", "one": "één bestand",
                   "two": "twee bestanden, met {name}.data",
                   "input": "invoer", "output": "uitvoer", "ops": "operaties", "shape": "{name}: {shape}",
                   "none": "Je `export_reader` schrijft nog geen bestand.",
                   "missing": "Na je functie staat er geen bestand op `{name}`.",
                   "right": "Eén bestand van ongeveer 220.000 bytes, dat elk aantal rijen van 784 pixels aanneemt en voor elke rij 10 scores geeft. ONNX Runtime leest de eerste 8 cijfers zoals PyTorch.",
                   "cannot": "ONNX Runtime kan je bestand geen batch van 8 rijen van 784 pixels geven: de invoer heeft de vorm {shape}, en een batch cijfers heeft de vorm batch × 784.",
                   "other": "Bij deze 8 cijfers geeft je bestand niet de antwoorden van de digit reader. Exporteert je functie `model`?",
                   "split": "Je bestand bewaart de weights in een tweede bestand. Met één bestand raakt er onderweg naar de gateway niets kwijt.",
                   "alt": "Een lijst van wat er in je bestand staat: de grootte, de invoer en de uitvoer met elk de vorm, en het aantal operaties; daaronder de eerste 8 testcijfers, elk met het cijfer dat je bestand geeft."},
        "ops": {"title": "Jouw operaties",
                "intro": "Je `operations` voor het bestand van de course met de digit reader, `reader.onnx`, in de volgorde van de graaf: van de invoer, rijen van 784 pixels, linksboven, tot de uitvoer, 10 scores per cijfer, rechtsonder.",
                "none": "Je `operations` geeft nog geen lijst voor dit bestand.",
                "missing": "—",
                "right": "12 operaties: twee layers voor afbeeldingen, `Conv`, elk met `Relu` en `MaxPool` erachter, en drie linear layers, `Gemm`, met een `Relu` na de eerste. De twee keer `Reshape` verandert alleen de vorm van de getallen: een vierkant van 28 bij 28 aan het begin, weer één rij na de layers voor afbeeldingen.",
                "off": "Operatie {k} van je lijst is {got}, en het bestand zegt {want}.",
                "length": "Je lijst heeft {n} elementen, en het bestand bevat 12 operaties.",
                "alt": "Twaalf vakjes in twee rijen, de operaties van de digit reader op volgorde, elk met de naam die je functie geeft; een vakje in de kleur van fouten waar je naam afwijkt van het bestand."},
        "predict": {"title": "Jouw antwoorden",
                    "intro": "Je `predict` met het bestand `reader.onnx` van de course op de 1.000 testcijfers: de eerste 8, en de eerste 8 testcijfers die de reader in PyTorch fout leest, elk met het cijfer dat je functie geeft, in inkt waar het klopt, in de kleur van fouten met het goede cijfer tussen haakjes waar het niet klopt.",
                    "none": "Je `predict` geeft nog geen cijfers voor deze pixels.",
                    "right": "ONNX Runtime leest 929 van de 1.000 cijfers goed, en geeft bij alle 1.000 hetzelfde cijfer als de reader in PyTorch: de scores verschillen minder dan 0,0001.",
                    "off": "Je functie leest {right} van de 1.000 cijfers goed, en wijkt bij {other} ervan af van de reader in PyTorch.",
                    "alt": "De eerste 8 testcijfers en de eerste 8 testcijfers die de reader fout leest, elk met het cijfer dat je functie geeft, en tussen haakjes het goede cijfer waar het niet klopt."},
    },
}


_STOPPED = object()   # what _call gives for a function that stopped with an error


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(make_, seconds: float = PICTURE_SECONDS):
    """make_() within a time limit; _STOPPED when it stops with an error or runs out of time."""
    try:
        return check.with_time_limit(make_, seconds)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return _STOPPED


def _none(w) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def _images(pixels) -> list:
    return [np.asarray(p).reshape(28, 28) for p in pixels]


def _row(label: str, value: str, y: float) -> list:
    return [_t(6, y, label, 9, 400, "var(--ea-ink-3)"), _t(92, y, value, 9.5, 600, "var(--ea-ink)", code=True)]


def export_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["export"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(READER), copy.deepcopy(MY_READER)), EXPORT_SECONDS) if fn else _STOPPED
    if got is _STOPPED or got is None or not isinstance(got, (str, os.PathLike)):
        return _none(w)
    path = pathlib.Path(got)
    if not path.is_file():
        return yours.figure(w["title"], _note(w["intro"]) + _note(w["missing"].format(name=path.name), _LOSS_UI),
                            alt=w["title"])
    split = pathlib.Path(str(path) + ".data").exists()
    try:
        session = onnxruntime.InferenceSession(str(path))
        model = onnx.load(str(path), load_external_data=False)
    except Exception:   # noqa: BLE001   not a file ONNX Runtime can read
        return _none(w)
    first, last = session.get_inputs()[0], session.get_outputs()[0]
    name = path.name if len(path.name) <= 24 else path.name[:23] + "…"
    parts = _row(w["path"], w["size"].format(name=name, size=whole(path.stat().st_size, lang)), 14)
    parts += _row("", w["two"].format(name=name) if split else w["one"], 28)
    parts += _row(w["input"], w["shape"].format(name=first.name, shape=_shape_text(first.shape, lang)), 46)
    parts += _row(w["output"], w["shape"].format(name=last.name, shape=_shape_text(last.shape, lang)), 60)
    parts += _row(w["ops"], whole(len(model.graph.node), lang), 74)
    body = _note(w["intro"]) + _svg(80, w["alt"], parts)
    try:
        said = session.run(None, {first.name: np.asarray(EIGHT)})[0].argmax(axis=1).tolist()
    except Exception:   # noqa: BLE001   the input wants another shape
        return yours.figure(w["title"], body + _note(w["cannot"].format(shape=_shape_text(first.shape, lang)), _LOSS_UI),
                            alt=w["title"])
    body += yours.guesses(_images(EIGHT), said, LABELS[:8].tolist(), w["alt"], size=36)
    want = facts()["digits"][:8].tolist()
    closing = w["other"] if said != want else w["split"] if split else w["right"]
    return yours.figure(w["title"], body + _note(closing, _UI if closing == w["right"] else _LOSS_UI), alt=w["title"])


def _code_text(v) -> str:
    """A value of the learner the way code writes it, at most 40 characters: "Gemm", node_view."""
    text_ = check._as_code(v) if isinstance(v, str) else type(v).__name__
    return text_ if len(text_) <= 40 else text_[:37] + "..."


def ops_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["ops"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(READER_FILE))) if fn else _STOPPED
    if not isinstance(got, (list, tuple)):
        return _none(w)
    got = list(got)
    want = [n["op"] for n in facts()["nodes"]]
    parts, said = [], None
    box_w, gap = 48, 6
    for k, op in enumerate(want):
        row, col = divmod(k, 6)
        x, y = 6 + col * (box_w + gap), 14 + row * 44
        mine = got[k] if k < len(got) else None
        off = mine != op
        label = w["missing"] if mine is None else mine if isinstance(mine, str) else type(mine).__name__
        if len(label) > 8:
            label = label[:7] + "…"
        parts.append(_t(x + box_w / 2, y - 3, str(k + 1), 8, 400, "var(--ea-ink-3)", "middle"))
        parts.append(_rect(x, y, box_w, 20, _BOX_OFF if off else _BOX, 3))
        parts.append(_t(x + box_w / 2, y + 13.5, label, 8.5, 600, "var(--ea-loss-text)" if off else "var(--ea-ink)",
                        "middle", code=True))
        if col < 5:
            parts.append(_right(x + box_w + 0.5, x + box_w + gap - 0.5, y + 10))
        if off and said is None and mine is not None:
            said = w["off"].format(k=k + 1, got=f"`{_code_text(mine)}`", want=f'`"{op}"`')
    parts.append(_line(6 + 5 * (box_w + gap) + box_w / 2, 35, 6 + 5 * (box_w + gap) + box_w / 2, 41, "var(--ea-ink-3)"))
    parts.append(_line(6 + box_w / 2, 41, 6 + 5 * (box_w + gap) + box_w / 2, 41, "var(--ea-ink-3)"))
    parts.append(_down(6 + box_w / 2, 41, 58, "var(--ea-ink-3)"))
    if len(got) != len(want):
        said = w["length"].format(n=whole(len(got), lang))
    body = _note(w["intro"]) + _svg(82, w["alt"], parts)
    closing = said or w["right"]
    return yours.figure(w["title"], body + _note(closing, _UI if closing == w["right"] else _LOSS_UI), alt=w["title"])


def _digit_list(v):
    """v as a list of whole numbers when it is a row of them, such as an array of digits; else None."""
    try:
        a = np.asarray(v)
    except Exception:   # noqa: BLE001
        return None
    if a.ndim != 1 or a.dtype.kind not in "iub":
        return None
    return a.astype(int).tolist()


def shown_digits() -> list:
    """The places of the test digits the picture of exercise 3 shows: the first 8, and the first 8 that the reader
    gets wrong in PyTorch."""
    f = facts()
    wrong = [i for i in range(len(LABELS)) if f["torch"][i] != LABELS[i]]
    return list(range(SHOWN_FIRST)) + wrong[:SHOWN_FIRST]


def predict_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["predict"]
    fn = _fn(seen)
    got = _call(lambda: fn(copy.deepcopy(READER_FILE), copy.deepcopy(PIXELS))) if fn else _STOPPED
    digits = None if got is _STOPPED else _digit_list(got)
    if digits is None or len(digits) != len(LABELS):
        return _none(w)
    f = facts()
    right = sum(int(a == b) for a, b in zip(digits, LABELS))
    other = sum(int(a != b) for a, b in zip(digits, f["torch"]))
    shown = shown_digits()
    grid = yours.guesses(_images(np.asarray(PIXELS)[shown]), [digits[i] for i in shown], LABELS[shown].tolist(), w["alt"],
                         size=36)
    closing = w["right"] if other == 0 else w["off"].format(right=whole(right, lang), other=whole(other, lang))
    body = _note(w["intro"]) + grid + _note(closing, _UI if other == 0 else _LOSS_UI)
    return yours.figure(w["title"], body, alt=w["title"])


# ======== the demo: inside the file ========================================================================================

DEMO_TEXT = {
    "en": {"slider": "Operation", "heads": ["operation", "what comes out", "weights"],
           "weights": "{n}", "no": "—",
           "ops": {"Reshape": "puts the same numbers in another shape",
                   "Conv": "a layer for images: small filters of 3 by 3 weights slide over the picture; a later lesson explains it",
                   "Relu": "makes every negative number 0",
                   "MaxPool": "keeps the largest number of each square of 2 by 2, so the picture gets half as wide and half as high; a later lesson explains it",
                   "Gemm": "multiplies by a matrix of weights and adds a bias: a linear layer"},
           "what": "Operation {k}, `{op}`: {what}.",
           "in": "In: {items}.", "out": "Out: `{name}`, {shape}.",
           "from_input": "the input of the file, `{name}`, {shape}",
           "from_op": "`{name}` from operation {k}, {shape}",
           "weight": "the weights `{name}`, {shape}",
           "shape": "the shape `{name}`: {values}",
           "share": "This operation holds {n} of the {total} weights of the file: {p}.",
           "none": "This operation has no weights of its own.",
           "alt": "The 12 operations of the digit reader in order, each with the shape of what comes out and the number of weights it holds; the chosen operation is framed, and a bar shows its share of all weights."},
    "nl": {"slider": "Operatie", "heads": ["operatie", "wat eruit komt", "weights"],
           "weights": "{n}", "no": "—",
           "ops": {"Reshape": "zet dezelfde getallen in een andere vorm",
                   "Conv": "een layer voor afbeeldingen: kleine filters van 3 bij 3 weights schuiven over het plaatje; een latere les legt het uit",
                   "Relu": "maakt elk negatief getal 0",
                   "MaxPool": "houdt van elk vierkant van 2 bij 2 het grootste getal over, zodat het plaatje half zo breed en half zo hoog wordt; een latere les legt het uit",
                   "Gemm": "vermenigvuldigt met een matrix van weights en telt een bias op: een linear layer"},
           "what": "Operatie {k}, `{op}`: {what}.",
           "in": "Erin: {items}.", "out": "Eruit: `{name}`, {shape}.",
           "from_input": "de invoer van het bestand, `{name}`, {shape}",
           "from_op": "`{name}` uit operatie {k}, {shape}",
           "weight": "de weights `{name}`, {shape}",
           "shape": "de vorm `{name}`: {values}",
           "share": "Deze operatie bevat {n} van de {total} weights van het bestand: {p}.",
           "none": "Deze operatie heeft geen eigen weights.",
           "alt": "De 12 operaties van de digit reader op volgorde, elk met de vorm van wat eruit komt en het aantal weights; de gekozen operatie staat in een kader, en een balk toont het deel van alle weights."},
}


def _and(items: list, lang: str) -> str:
    word = " and " if lang == "en" else " en "
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + word + items[-1]


def demo_picture(k: int, lang: str) -> str:
    """The demo: the operations of the digit reader in the course's file, with operation k (from 1) framed, and what
    goes in and comes out of it."""
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    f = facts()
    nodes = f["nodes"]
    k = min(max(int(k), 1), len(nodes))
    row = 17
    parts = [_t(6, 10, w["heads"][0], 8.5, 600, "var(--ea-ink-3)"), _t(100, 10, w["heads"][1], 8.5, 600, "var(--ea-ink-3)"),
             _t(324, 10, w["heads"][2], 8.5, 600, "var(--ea-ink-3)", "end")]
    for j, n in enumerate(nodes):
        y = 16 + j * row
        if j + 1 == k:
            parts.append(_rect(2, y, 326, row - 1, _SOFT, 3))
            parts.append(_rect(2, y, 326, row - 1, _PICKED, 3))
        parts.append(_t(8, y + 12, str(j + 1), 8.5, 400, "var(--ea-ink-3)"))
        parts.append(_t(24, y + 12, n["op"], 9.5, 600, "var(--ea-ink)", code=True))
        parts.append(_t(100, y + 12, _shape_text(n["out_dims"], lang), 9, 400, "var(--ea-ink-2)"))
        parts.append(_t(324, y + 12, whole(n["weights"], lang) if n["weights"] else w["no"], 9, 600,
                        "var(--ea-param-text)" if n["weights"] else "var(--ea-ink-3)", "end"))
    table = _svg(16 + len(nodes) * row + 2, w["alt"], parts)
    n = nodes[k - 1]
    items = []
    for i in n["inputs"]:
        if i["kind"] == "tensor" and i["from"] == 0:
            items.append(w["from_input"].format(name=i["name"], shape=_shape_text(i["dims"], lang)))
        elif i["kind"] == "tensor":
            items.append(w["from_op"].format(name=i["name"], k=i["from"], shape=_shape_text(i["dims"], lang)))
        elif i["kind"] == "weight":
            items.append(w["weight"].format(name=i["name"], shape=_shape_text(i["dims"], lang)))
        else:
            items.append(w["shape"].format(name=i["name"], values=", ".join(str(v).replace("-", "−") for v in i["values"])))
    notes = [w["what"].format(k=k, op=n["op"], what=w["ops"][n["op"]]), w["in"].format(items=_and(items, lang)),
             w["out"].format(name=n["output"], shape=_shape_text(n["out_dims"], lang))]
    total = f["weights"]
    if n["weights"]:
        notes.append(w["share"].format(n=whole(n["weights"], lang), total=whole(total, lang),
                                       p=percent(100 * n["weights"] / total, lang)))
        share = n["weights"] / total * 318
        bar = _svg(14, w["share"].format(n=whole(n["weights"], lang), total=whole(total, lang),
                                         p=percent(100 * n["weights"] / total, lang)),
                   [_rect(6, 3, 318, 8, _TRACK, 2), _rect(6, 3, max(share, 1.5), 8, _PARAM, 2)])
    else:
        notes.append(w["none"])
        bar = ""
    return table + "".join(_note(t) for t in notes) + bar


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


def file_summary(value):
    """What the check of exercise 1 compares: the file at the path the function gives back, as ONNX Runtime reads
    it, right after the call (the course's solution writes the same path after it). The shape of its input, with
    `"free"` for a free dimension, its operations, whether its weights are in a second file, and the digits it gives
    for the first 8 test digits, or `"error"` when ONNX Runtime cannot give it those."""
    if value is None:
        return None
    if not isinstance(value, (str, os.PathLike)):
        return {"returned": type(value).__name__}
    path = pathlib.Path(value)
    if not path.is_file():
        return {"file": False}
    out = {"file": True, "separate": pathlib.Path(str(path) + ".data").exists(), "inputs": None, "ops": None}
    try:
        model = onnx.load(str(path), load_external_data=False)
        out["inputs"] = [["free" if isinstance(d, str) else d for d in _dims(i)] for i in model.graph.input]
        out["ops"] = [n.op_type for n in model.graph.node]
    except Exception:   # noqa: BLE001   not an ONNX file
        pass
    try:
        session = onnxruntime.InferenceSession(str(path))
        out["answers"] = session.run(None, {session.get_inputs()[0].name: np.asarray(EIGHT)})[0].argmax(axis=1).tolist()
    except Exception:   # noqa: BLE001   the input wants another shape, or the file cannot be read
        out["answers"] = "error"
    return out


def _first_input(got):
    if not isinstance(got, dict) or not got.get("inputs"):
        return None
    return got["inputs"][0]


def _export_line(line: str) -> str:
    return ("import torch\n\n\n"
            "def export_reader(model, path):\n"
            "    model.eval()\n"
            f"    example = {line}\n"
            '    batch = {0: "batch"}\n'
            "    torch.onnx.export(model, (example,), path, dynamic_shapes=(batch,), external_data=False, verbose=False)\n"
            "    return path\n")


_E_START = _export_line("...")
_E = _export_line("torch.zeros(1, 784)")
_E_FLAT = _export_line("torch.zeros(784)")
_E_SQUARE = _export_line("torch.zeros(1, 28, 28)")
_E_PICTURE = _export_line("torch.zeros(1, 1, 28, 28)")
_E_TEN = _export_line("torch.zeros(1, 10)")
_E_FIXED = _E.replace(" dynamic_shapes=(batch,),", "")
_E_SPLIT = _E.replace("external_data=False", "external_data=True")


def _ops_line(line: str) -> str:
    return ("import onnx\n\n\n"
            "def operations(path):\n"
            "    model = onnx.load(path)\n"
            "    ops = []\n"
            "    for node in model.graph.node:\n"
            f"        ops.append({line})\n"
            "    return ops\n")


_O_START = _ops_line("...").replace("        ops.append(...)\n", "        ...\n")
_O = _ops_line("node.op_type")
_O_NAME = _ops_line("node.name")
_O_OUTPUT = _ops_line("node.output[0]")
_O_NODE = _ops_line("node")


def _predict_line(line: str) -> str:
    return ("import onnxruntime\n\n\n"
            "def predict(path, pixels):\n"
            "    session = onnxruntime.InferenceSession(path)\n"
            "    name = session.get_inputs()[0].name\n"
            f"    scores = session.run(None, {line})[0]\n"
            "    return scores.argmax(axis=1)\n")


_P_START = _predict_line("...").replace("    scores = session.run(None, ...)[0]\n", "    scores = ...\n")
_P = _predict_line("{name: pixels}")
_P_SCALE = _predict_line("{name: pixels * 255}")
_P_PLAIN = _predict_line("pixels")
_P_X = _predict_line('{"x": pixels}')


def _ops_shown(v) -> str:
    """A list of operations the way code writes it; a node or another value by the name of its kind."""
    if isinstance(v, (list, tuple)):
        items = [_code_text(x) for x in v[:12]]
        text_ = "[" + ", ".join(items) + (", ..." if len(v) > 12 else "") + "]"
    else:
        text_ = _code_text(v)
    return f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>"


def _same_ops(a, b) -> bool:
    return isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and list(a) == list(b)


def _digits_shown(v) -> dict:
    """Digits as the check writes them: an array of 1,000 digits that begins with 7, 2, 1, 0, 4."""
    digits = _digit_list(v)
    if digits is None:
        text_ = check._as_value(v)
        text_ = text_ if len(text_) <= 60 else text_[:57] + "..."
        return {lang: f"`{text_}`" if "`" not in text_ else f"<code>{html.escape(text_)}</code>" for lang in LANGS}
    begin = ", ".join(str(d) for d in digits[:8])
    return {"en": f"an array of {whole(len(digits), 'en')} digits that begins with {begin}",
            "nl": f"een array van {whole(len(digits), 'nl')} cijfers die begint met {begin}"}


def _same_digits(a, b) -> bool:
    da, db = _digit_list(a), _digit_list(b)
    return da is not None and da == db


EXERCISES = {
    "export": FunctionBox(
        name="export",
        function="export_reader",
        start=_E_START,
        solution=_E,
        collect=file_summary,
        compare=lambda a, b: a == b,
        time_limit=EXPORT_SECONDS,
        visible=[(READER, MY_READER)],
        hidden=[(MLP, MY_MLP)],
        first=[_DOTS],
        picture=export_picture,
        mistakes=[
            Mistake("returned", matches=lambda got, text_: isinstance(got, dict) and "returned" in got,
                    en="With `{call}`, your function gives back a value that is not `path`. Does it still end with `return path`?",
                    nl="Met `{call}` geeft je functie iets anders terug dan `path`. Eindigt je functie nog met `return path`?"),
            Mistake("missing", matches=lambda got, text_: isinstance(got, dict) and got.get("file") is False,
                    en="`{call}` gives back `path`, but nothing was written there. Do you give `path` to `torch.onnx.export`?",
                    nl="`{call}` geeft `path` terug, maar daar staat geen bestand. Geef je `path` aan `torch.onnx.export`?"),
            Mistake("split", matches=lambda got, text_: isinstance(got, dict) and bool(got.get("separate")),
                    en="`{call}` puts the weights in a second file beside it, with `.data` at the end of its name. Which argument of `torch.onnx.export` keeps everything in one file?",
                    nl="`{call}` zet de weights in een tweede bestand ernaast, met `.data` aan het eind van de naam. Welk argument van `torch.onnx.export` houdt alles in één bestand?"),
            Mistake("flat", matches=lambda got, text_: _first_input(got) is not None and len(_first_input(got)) == 1,
                    en="`{call}` writes a file whose input has only one dimension: ONNX Runtime cannot give it a batch of 8 rows of 784 pixels. Which dimension does `example` need in front of the 784 pixels?",
                    nl="`{call}` schrijft een bestand met een invoer van één dimensie: ONNX Runtime kan het geen batch van 8 rijen van 784 pixels geven. Welke dimensie komt er in `example` vooraan, voor de 784 pixels?"),
            Mistake("square", matches=lambda got, text_: _first_input(got) is not None and len(_first_input(got)) in (3, 4),
                    en="`{call}` writes a file that wants each digit as a square of 28 by 28 pixels, and the digits come as rows of 784 pixels. Which shape does a batch of digits have when the reader gets it in PyTorch?",
                    nl="`{call}` schrijft een bestand dat elk cijfer als een vierkant van 28 bij 28 pixels wil, en de cijfers komen als rijen van 784 pixels. Welke vorm heeft een batch cijfers als de reader de batch in PyTorch krijgt?"),
            Mistake("fixed", matches=lambda got, text_: _first_input(got) is not None and len(_first_input(got)) == 2
                    and _first_input(got)[0] != "free",
                    en="`{call}` writes a file that only takes a batch of one fixed size. Do you still give `dynamic_shapes=(batch,)` to `torch.onnx.export`?",
                    nl="`{call}` schrijft een bestand dat alleen een batch van één vaste grootte aanneemt. Geef je `dynamic_shapes=(batch,)` nog aan `torch.onnx.export`?"),
            Mistake("export", error=lambda e: type(e).__name__ == "TorchExportError",
                    en="With `{call}`, `torch.onnx.export` stops: the network cannot compute an answer for `example`. Does `example` have the shape of a batch of digits, as the reader gets it in PyTorch?",
                    nl="Met `{call}` stopt `torch.onnx.export`: het netwerk kan geen antwoord uitrekenen voor `example`. Heeft `example` de vorm van een batch cijfers, zoals de reader een batch in PyTorch krijgt?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the example input: a batch with one digit, as the reader gets it in PyTorch.",
                      "nl": "Vervang de `...` door de voorbeeldinvoer: een batch met één cijfer, zoals de reader een batch in PyTorch krijgt."},
            "arguments": {"en": "The check calls `{call}`, with a network and a path, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(model, path)`?",
                          "nl": "De check roept `{call}` aan, met een netwerk en een pad, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(model, path)` houden?"},
            "wrong": {"en": "`{call}` writes a file that does not work like the digit reader: ONNX Runtime cannot run it on a batch of 8 digits, or it gives other answers. Does `example` have the shape of a batch of digits, as the reader gets it in PyTorch?",
                      "nl": "`{call}` schrijft een bestand dat niet werkt zoals de digit reader: ONNX Runtime kan het niet draaien op een batch van 8 cijfers, of het geeft andere antwoorden. Heeft `example` de vorm van een batch cijfers, zoals de reader een batch in PyTorch krijgt?"},
            "almost": {"en": "Right for the digit reader. But with `{call}`, the file does not hold `model`. Does your function export `model`, the network it gets?",
                       "nl": "Goed voor de digit reader. Wel staat `model` met `{call}` niet in het bestand. Exporteert je functie `model`, het netwerk dat de functie krijgt?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return path`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return path`?"},
            "correct": {"en": "Right in both cases. Your file takes any number of rows of 784 pixels, and ONNX Runtime reads the 8 digits as PyTorch does. In the picture: how many operations does your file hold?",
                        "nl": "Goed in beide gevallen. Je bestand neemt elk aantal rijen van 784 pixels aan, en ONNX Runtime leest de 8 cijfers zoals PyTorch. In het plaatje: hoeveel operaties bevat je bestand?"},
        },
    ),
    "ops": FunctionBox(
        name="ops",
        function="operations",
        start=_O_START,
        solution=_O,
        show=_ops_shown,
        compare=_same_ops,
        visible=[(READER_FILE,)],
        hidden=[(MLP_FILE,), (LOGISTIC_FILE,), (IDENTITY_FILE,)],
        first=[_DOTS],
        picture=ops_picture,
        mistakes=[
            Mistake("name", wrong=_O_NAME,
                    en="`{call}` gives {got}, and it should give {want}: those are the names the export gave the nodes. Which field of a node holds its operation?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de namen die de export de nodes gaf. In welk veld van een node staat de operatie?"),
            Mistake("output", wrong=_O_OUTPUT,
                    en="`{call}` gives {got}, and it should give {want}: those are the names of what each node writes. Which field of a node holds its operation?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: dat zijn de namen van wat elke node schrijft. In welk veld van een node staat de operatie?"),
            Mistake("field", error=lambda e: isinstance(e, AttributeError) and re.fullmatch(r"'?\w+'?", str(e)) is not None,
                    en="With `{call}`, your function asks a node for a field it does not have. Which field of a node holds the name of its operation?",
                    nl="Met `{call}` vraagt je functie een node om een veld dat de node niet heeft. In welk veld van een node staat de naam van de operatie?"),
            Mistake("node", wrong=_O_NODE,
                    en="`{call}` gives a list of whole nodes, and it should give {want}. Which field of a node holds the name of its operation?",
                    nl="`{call}` geeft een lijst van hele nodes, en het moet {want} zijn. In welk veld van een node staat de naam van de operatie?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with a line that adds the name of the operation of each `node` to `ops`.",
                      "nl": "Vervang de `...` door een regel die de naam van de operatie van elke `node` aan `ops` toevoegt."},
            "arguments": {"en": "The check calls `{call}`, with one path, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(path)`?",
                          "nl": "De check roept `{call}` aan, met één pad, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(path)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you add, for each `node`, the name of its operation, such as `\"Gemm\"`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Voeg je voor elke `node` de naam van de operatie toe, zoals `\"Gemm\"`?"},
            "almost": {"en": "Right for the digit reader. But `{call}` gives {got}, and it should give {want}. Does your function read the operations from the file at `path`?",
                       "nl": "Goed voor de digit reader. Wel geeft `{call}` {got}, en het moet {want} zijn. Leest je functie de operaties uit het bestand op `path`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return ops`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return ops`?"},
            "correct": {"en": "Right in all {n} cases. The digit reader holds 12 operations, from `Reshape` to `Gemm`, and the other files hold `MatMul`, `Add`, `Sigmoid` and `Identity`. The demo below shows what each operation of the reader does: which of them do you think hold weights?",
                        "nl": "Goed in alle {n} gevallen. De digit reader bevat 12 operaties, van `Reshape` tot `Gemm`, en de andere bestanden bevatten `MatMul`, `Add`, `Sigmoid` en `Identity`. De demo hieronder laat zien wat elke operatie van de reader doet: welke ervan hebben weights, denk je?"},
        },
    ),
    "predict": FunctionBox(
        name="predict",
        function="predict",
        start=_P_START,
        solution=_P,
        show=_digits_shown,
        compare=_same_digits,
        visible=[(READER_FILE, PIXELS)],
        hidden=[(MLP_FILE, EIGHT), (LOGISTIC_FILE, EIGHT), (READER_FILE, TRAIN)],
        first=[_DOTS],
        picture=predict_picture,
        mistakes=[
            Mistake("plain", error=lambda e: isinstance(e, AttributeError) and "keys" in str(e),
                    en="With `{call}`, `session.run` stops: its second argument should be a dict, with the name of each input of the file as a key and its numbers as the value. What goes in as the key here?",
                    nl="Met `{call}` stopt `session.run`: het tweede argument moet een dict zijn, met de naam van elke invoer van het bestand als key en de getallen als value. Wat komt er hier als key in?"),
            Mistake("name", error=lambda e: "missing from input feed" in str(e),
                    en="With `{call}`, ONNX Runtime asks for an input with another name: this file calls its input differently. Which variable holds the name of the input of the file?",
                    nl="Met `{call}` vraagt ONNX Runtime om een invoer met een andere naam: dit bestand noemt de invoer anders. In welke variabele staat de naam van de invoer van het bestand?"),
            Mistake("scale", wrong=_P_SCALE,
                    en="`{call}` gets a few digits wrong: the pixels go in 255 times too large. Does the file get the pixels as they are, from 0 to 1?",
                    nl="`{call}` leest een paar cijfers fout: de pixels gaan er 255 keer te groot in. Krijgt het bestand de pixels onveranderd, van 0 tot 1?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` with the scores: the first output of `session.run` for the pixels, under the name of the input of the file.",
                      "nl": "Vervang de `...` door de scores: de eerste uitvoer van `session.run` voor de pixels, onder de naam van de invoer van het bestand."},
            "arguments": {"en": "The check calls `{call}`, with a path and pixels, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(path, pixels)`?",
                          "nl": "De check roept `{call}` aan, met een pad en pixels, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(path, pixels)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Do you give `session.run` the pixels as they are, under the name of the input?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Geef je `session.run` de pixels onveranderd, onder de naam van de invoer?"},
            "almost": {"en": "Right for the 1,000 test digits. But `{call}` gives {got}, and it should give {want}. Does your function give the session all of `pixels`, however many digits there are?",
                       "nl": "Goed voor de 1.000 testcijfers. Wel geeft `{call}` {got}, en het moet {want} zijn. Geeft je functie de sessie alle `pixels`, hoeveel cijfers het ook zijn?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return scores.argmax(axis=1)`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return scores.argmax(axis=1)`?"},
            "correct": {"en": "Right in all {n} cases. ONNX Runtime reads 929 of the 1,000 test digits right, the same digits as the reader in PyTorch. In the picture: which digits does it get wrong?",
                        "nl": "Goed in alle {n} gevallen. ONNX Runtime leest 929 van de 1.000 testcijfers goed, dezelfde cijfers als de reader in PyTorch. In het plaatje: welke cijfers leest het bestand fout?"},
        },
    ),
}

# The lesson is done when these are correct. "colleague" is the choice question at the end.
REQUIRED = ["export", "ops", "predict", "colleague"]


# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("export", _E_START, "empty", None),
    ("export", "", "empty", None),
    ("export", _E, "correct", None),
    ("export", _export_line("torch.rand(1, 784)"), "correct", None),
    ("export", _export_line("torch.zeros(5, 784)"), "correct", None),
    ("export", _E_FLAT, "wrong", "flat"),
    ("export", _E_SQUARE, "wrong", "square"),
    ("export", _E_PICTURE, "wrong", "square"),
    ("export", _E_FIXED, "wrong", "fixed"),
    ("export", _E_SPLIT, "wrong", "split"),
    ("export", _E_TEN, "error", "export"),
    ("export", _E.replace("    return path\n", "    return model\n"), "wrong", "returned"),
    ("export", _E.replace("(example,), path,", '(example,), str(path) + "2",'), "wrong", "missing"),
    ("export", _E.replace("    model.eval()\n", "    from everything_ai import models\n    model = models.digit_cnn()\n"),
     "almost", None),
    ("export", _export_line("torch.zero(1, 784)"), "error", None),
    ("export", _E.replace("(model, path)", "(model)"), "error", "arguments"),
    ("export", _E.replace("    return path\n", ""), "wrong", "no-return"),
    ("export", _E.replace("    return path\n", "    print(path)\n"), "wrong", "prints"),
    ("export", _E.replace("    return path\n", "    extra = ...\n    return path\n"), "wrong", "dots-left"),
    ("export", "x = 1\n", "wrong", "no-function"),
    ("ops", _O_START, "empty", None),
    ("ops", "", "empty", None),
    ("ops", _O, "correct", None),
    ("ops", _ops_line("str(node.op_type)"), "correct", None),
    ("ops", "import onnx\n\n\ndef operations(path):\n    return [n.op_type for n in onnx.load(path).graph.node]\n",
     "correct", None),
    ("ops", _O_NAME, "wrong", "name"),
    ("ops", _O_OUTPUT, "wrong", "output"),
    ("ops", _O_NODE, "wrong", "node"),
    ("ops", _ops_line("node.op_type.lower()"), "wrong", None),
    ("ops", "def operations(path):\n    return " + repr([n["op"] for n in facts()["nodes"]]) + "\n", "almost", None),
    ("ops", _ops_line("node.op"), "error", "field"),
    ("ops", _ops_line("nodes.op_type"), "error", None),
    ("ops", _O.replace("(path)", "()"), "error", "arguments"),
    ("ops", _O.replace("    return ops\n", ""), "wrong", "no-return"),
    ("ops", _O.replace("    return ops\n", "    print(ops)\n"), "wrong", "prints"),
    ("ops", _O.replace("    return ops\n", "    extra = ...\n    return ops\n"), "wrong", "dots-left"),
    ("ops", "x = 1\n", "wrong", "no-function"),
    ("predict", _P_START, "empty", None),
    ("predict", "", "empty", None),
    ("predict", _P, "correct", None),
    ("predict", _predict_line("{session.get_inputs()[0].name: pixels}"), "correct", None),
    ("predict", _P.replace("    return scores.argmax(axis=1)\n", "    return list(scores.argmax(axis=1))\n"), "correct", None),
    ("predict", _P_SCALE, "wrong", "scale"),
    ("predict", _P_PLAIN, "error", "plain"),
    ("predict", _P_X, "error", "name"),
    ("predict", _predict_line("{name: pixels[:1000]}"), "almost", None),
    ("predict", _predict_line("{name: 1 - pixels}"), "wrong", None),
    ("predict", _predict_line("{name: pixel}"), "error", None),
    ("predict", _P.replace("(path, pixels)", "(path)"), "error", "arguments"),
    ("predict", _P.replace("    return scores.argmax(axis=1)\n", "    digits = scores.argmax(axis=1)\n"), "wrong", "no-return"),
    ("predict", _P.replace("    return scores.argmax(axis=1)\n", "    print(scores.argmax(axis=1))\n"), "wrong", "prints"),
    ("predict", _P.replace("    return scores", "    extra = ...\n    return scores"), "wrong", "dots-left"),
    ("predict", "x = 1\n", "wrong", "no-function"),
]
