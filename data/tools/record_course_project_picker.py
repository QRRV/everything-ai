# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/course-project-picker.json, data/course-project-picker.npz and the pictures in
data/course-project-picker/, the course's run of gen-project-picker: Stable Diffusion 1.5 with LCM-LoRA in float32
with the course's code (everything_ai.stable_diffusion), steered or not by TencentARC's T2I-Adapter for sketches,
and every picture scored by OpenCLIP's ViT-B/32 of LAION (everything_ai.clip). It keeps:

- the lighthouse of gen-image-prompts (checks.PROMPT) at the seeds of checks.SEEDS and 4 steps, without a sketch and
  with the sketch of gen-control-sketch (the horizon and the tower on the left) at checks.STRENGTH: the seconds and
  the SHA-256 of the 512 by 512 pixels of every picture, its CLIP score for the prompt and for the other prompts of
  checks.OTHER_PROMPTS, and how many of its numbers differ from the picture of the same seed with the other choice;
- whether the pictures without a sketch at seeds 0 to 3 are those of gen-project-generator's run;
- a bridge (checks.BRIDGE at checks.BRIDGE_SEED), plain and with the word of checks.WORD written across it, with
  their CLIP scores for the lighthouse and for their own prompt;
- the seconds CLIP takes to load, and per picture and per text;
- the vectors CLIP made of every picture and every prompt, in the .npz (float32, each of length 1);
- the pictures as JPEGs of checks.TILE by checks.TILE pixels.

Run from the course folder, with the image generator, the adapter and CLIP downloaded
(everything_ai.imagegen.download(adapter=True) and everything_ai.hub.download(*everything_ai.clip.FILE)):

    uv run python data/tools/record_course_project_picker.py
"""
import hashlib
import importlib.util
import json
import os
import platform
import subprocess
import tempfile
import time

os.environ.setdefault("EAI_WORK", tempfile.mkdtemp())

import numpy as np  # noqa: E402
import torch  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

from everything_ai import clip, hub, paths, stable_diffusion  # noqa: E402

OUT = paths.ROOT / "data" / "course-project-picker.json"
VECTORS = paths.ROOT / "data" / "course-project-picker.npz"
FOLDER = paths.ROOT / "data" / "course-project-picker"
QUALITY = 88        # of the JPEGs


def _load(lesson: str, name: str):
    spec = importlib.util.spec_from_file_location(name, paths.LESSONS / lesson / "checks.py")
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


def with_word(pixels: np.ndarray, word: str) -> np.ndarray:
    """The picture with `word` written across its middle in large dark letters on a light band."""
    img = Image.fromarray(pixels)
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default(size=72)
    left, top, right, bottom = draw.textbbox((0, 0), word, font=font)
    w, h = right - left, bottom - top
    x, y = (img.width - w) // 2 - left, (img.height - h) // 2 - top
    draw.rectangle((x + left - 16, y + top - 12, x + right + 16, y + bottom + 12), fill=(245, 240, 228))
    draw.text((x, y), word, font=font, fill=(30, 30, 30))
    return np.array(img)


def main() -> None:
    C = _load("gen-project-picker", "picker")
    control = _load("gen-control-sketch", "control")
    FOLDER.mkdir(exist_ok=True)
    start = time.perf_counter()
    pipeline = stable_diffusion.Pipeline()
    load = round(time.perf_counter() - start, 1)
    start = time.perf_counter()
    model = clip.load()
    clip_load = round(time.perf_counter() - start, 1)
    pairs = (list(stable_diffusion.FILES.values()) + list(stable_diffusion.ADAPTER_FILES.values()) + [clip.FILE])
    revisions = {f"{repo}/{name}": hub.PINNED[(repo, name)]["revision"] for repo, name in pairs}
    out = {"model": stable_diffusion.SD, "lora": stable_diffusion.LCM, "adapter": stable_diffusion.ADAPTER_FILES["adapter"][0],
           "clip": clip.FILE[0], "revisions": revisions, "dtype": "float32", "machine": f"{_cpu()}, {os.cpu_count()} cores",
           "threads": torch.get_num_threads(), "torch": torch.__version__, "code": _code(),
           "steps": C.STEPS, "size": stable_diffusion.SIZE, "guidance": stable_diffusion.GUIDANCE, "tile": C.TILE,
           "prompt": C.PROMPT, "seeds": list(C.SEEDS), "strength": C.STRENGTH, "other_prompts": list(C.OTHER_PROMPTS),
           "bridge": C.BRIDGE, "bridge_seed": C.BRIDGE_SEED, "word": C.WORD,
           "load_seconds": load, "clip_load_seconds": clip_load}
    sketch = control.course_sketch(control.TOWER)
    prompts = [C.PROMPT, *C.OTHER_PROMPTS, C.BRIDGE]
    with torch.no_grad():
        start = time.perf_counter()
        texts = model.encode_text(clip.ids(prompts))
        out["text_seconds"] = round((time.perf_counter() - start) / len(prompts), 4)
    pictures, vectors, image_seconds = [], [], []

    def scored(pixels):
        with torch.no_grad():
            begin = time.perf_counter()
            v = model.encode_image(clip.prepare(pixels))
            image_seconds.append(time.perf_counter() - begin)
        vectors.append(v[0].numpy().astype(np.float32))
        return {p: round(float(100 * (v @ texts[k:k + 1].T)), 4) for k, p in enumerate(prompts)}

    def keep(pixels, name):
        Image.fromarray(pixels).resize((C.TILE, C.TILE), Image.LANCZOS).save(FOLDER / f"{name}.jpg", quality=QUALITY,
                                                                           optimize=True)

    made = {}
    for steered in (False, True):
        for seed in C.SEEDS:
            begin = time.perf_counter()
            pixels = pipeline.make(C.PROMPT, "", seed=seed, steps=C.STEPS, sketch=sketch if steered else None,
                                   strength=C.STRENGTH)
            seconds = round(time.perf_counter() - begin, 1)
            name = f"{'sketch' if steered else 'none'}-seed{seed}"
            keep(pixels, name)
            made[(steered, seed)] = pixels
            entry = {"name": name, "seed": seed, "sketch": steered, "seconds": seconds,
                     "sha256": hashlib.sha256(pixels.tobytes()).hexdigest(), "scores": scored(pixels)}
            pictures.append(entry)
            print(name, seconds, entry["scores"][C.PROMPT], flush=True)
    for entry in pictures:
        other = made[(not entry["sketch"], entry["seed"])]
        entry["differ"] = int((made[(entry["sketch"], entry["seed"])] != other).sum())
    out["pictures"] = pictures
    generator = json.loads((paths.ROOT / "data" / "course-project-generator.json").read_text(encoding="utf-8"))
    known = {(p["seed"], p["steps"]): p["sha256"] for p in generator["pictures"]}
    out["same_as_generator"] = all(e["sha256"] == known.get((e["seed"], C.STEPS)) for e in pictures
                                   if not e["sketch"] and (e["seed"], C.STEPS) in known)

    bridge = pipeline.make(C.BRIDGE, "", seed=C.BRIDGE_SEED, steps=C.STEPS)
    worded = with_word(bridge, C.WORD)
    keep(bridge, "bridge")
    keep(worded, "bridge-word")
    out["bridge_scores"] = {"plain": scored(bridge), "word": scored(worded)}
    out["image_seconds"] = round(sum(image_seconds) / len(image_seconds), 4)
    print("bridge", out["bridge_scores"], flush=True)
    np.savez_compressed(VECTORS, images=np.stack(vectors), texts=texts.numpy().astype(np.float32),
                        names=np.array([e["name"] for e in pictures] + ["bridge", "bridge-word"]), prompts=np.array(prompts))
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("same", out["same_as_generator"], flush=True)


if __name__ == "__main__":
    main()
