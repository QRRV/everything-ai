# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/course-clip.json and data/course-clip.npz, the course's run of gen-clip: OpenCLIP's ViT-B/32 of LAION
(everything_ai.clip) in float32 with the course's code, on the 1,000 test pictures of data/fashion-mnist-small.npz.
CLIP was never trained on Fashion-MNIST: it sorts the pictures by comparing each with a text per class.

The NPZ holds, as float16 to keep it small, every row of length 1 before it was rounded:

- `pictures`: the vectors of the 1,000 pictures inverted (255 minus every pixel: dark clothes on white, as in a web
  shop), in order, and `picture_lengths`, the length of each vector before it was scaled to 1;
- `texts`: the vectors of the texts in the JSON's `texts` (checks.texts(): the ten classes in each template of
  checks.TEMPLATES, the captions of checks.BATCH and the searches of checks.QUERIES), and `text_lengths`.

The JSON has the texts, the share of the pictures sorted right and the confusion matrix for each template, with the
pictures as they are (light on dark) and inverted, both computed from the vectors rounded to float16 as the lesson
does; the seconds of loading the model, of the image encoder per picture and of the text encoder per text; the
parameters of the image encoder and of the text side; the model's logit scale; the model's revision, the SHA-256 of
fashion-mnist-small.npz, the commit of the code, the machine, threads and PyTorch. Run from the course folder, with
CLIP downloaded (everything_ai.hub.download(*everything_ai.clip.FILE)):

    uv run python data/tools/record_course_clip.py
"""
import hashlib
import importlib.util
import io
import json
import os
import platform
import subprocess
import tempfile
import time

os.environ.setdefault("EAI_WORK", tempfile.mkdtemp())

import numpy as np  # noqa: E402
import torch  # noqa: E402

from everything_ai import clip, hub, paths  # noqa: E402

OUT = paths.ROOT / "data" / "course-clip.json"
VECTORS = paths.ROOT / "data" / "course-clip.npz"
FASHION = paths.ROOT / "data" / "fashion-mnist-small.npz"
BATCH = 50   # pictures in one run of the image encoder


def _lesson():
    spec = importlib.util.spec_from_file_location("clip_lesson", paths.LESSONS / "gen-clip" / "checks.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _cpu() -> str:
    try:
        for line in open("/proc/cpuinfo", encoding="utf-8"):
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or platform.machine()


def _code() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=paths.ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        return ""


def _parameters(module) -> int:
    return sum(p.numel() for p in module.parameters())


def _pictures(model, images: np.ndarray) -> tuple[torch.Tensor, float]:
    """The vectors of the image encoder before they are scaled to length 1, (n, 512), and the seconds per picture."""
    out, start = [], time.perf_counter()
    with torch.no_grad():
        for i in range(0, len(images), BATCH):
            out.append(model.visual(torch.cat([clip.prepare(a) for a in images[i:i + BATCH]])))
    return torch.cat(out), (time.perf_counter() - start) / len(images)


def _rounded(v: torch.Tensor) -> torch.Tensor:
    """Vectors scaled to length 1 and rounded to float16, back in float32: what the lesson computes with."""
    return torch.nn.functional.normalize(v, dim=-1).half().float()


def main() -> None:
    C = _lesson()
    start = time.perf_counter()
    model = clip.load()
    load = round(time.perf_counter() - start, 2)
    data = np.load(FASHION)
    images, labels = data["test_images"].reshape(-1, 28, 28), torch.tensor(data["test_labels"]).long()
    texts = C.texts()

    with torch.no_grad():
        model.text(clip.ids(texts[:10]))   # a first run, which is slower than the others
        start = time.perf_counter()
        raw_texts = torch.cat([model.text(clip.ids(texts[i:i + 10])) for i in range(0, len(texts), 10)])
    text_seconds = (time.perf_counter() - start) / len(texts)

    plain, _ = _pictures(model, images)
    inverted, picture_seconds = _pictures(model, 255 - images)
    t = _rounded(raw_texts)
    results = {}
    for form, vectors in (("plain", plain), ("inverted", inverted)):
        p = _rounded(vectors)
        for k, (name, _) in enumerate(C.TEMPLATES):
            guess = (p @ t[10 * k:10 * k + 10].T).argmax(dim=1)
            confusion = np.zeros((10, 10), dtype=int)
            for a, b in zip(labels.tolist(), guess.tolist()):
                confusion[a, b] += 1
            results.setdefault(name, {})[form] = {"right": int((guess == labels).sum()), "confusion": confusion.tolist()}
            print(name, form, results[name][form]["right"], flush=True)

    out = {"model": clip.FILE[0], "file": clip.FILE[1], "revision": hub.PINNED[clip.FILE]["revision"],
           "fashion_sha256": hashlib.sha256(FASHION.read_bytes()).hexdigest(), "dtype": "float32",
           "machine": f"{_cpu()}, {os.cpu_count()} cores", "threads": torch.get_num_threads(),
           "torch": torch.__version__, "code": _code(),
           "load_seconds": load, "picture_seconds": round(picture_seconds, 4), "text_seconds": round(text_seconds, 4),
           "parameters": {"image": _parameters(model.visual), "all": _parameters(model)},
           "scale": round(model.scale(), 3), "pictures": len(images), "texts": texts, "results": results}
    out["parameters"]["text"] = out["parameters"]["all"] - out["parameters"]["image"]
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    buffer = io.BytesIO()
    np.savez_compressed(buffer, pictures=_rounded(inverted).half().numpy(),
                        picture_lengths=inverted.norm(dim=-1).numpy().astype(np.float32),
                        texts=t.half().numpy(), text_lengths=raw_texts.norm(dim=-1).numpy().astype(np.float32))
    VECTORS.write_bytes(buffer.getvalue())
    print("load", load, "s; per picture", round(picture_seconds, 4), "s; per text", round(text_seconds, 4), "s")


if __name__ == "__main__":
    main()
