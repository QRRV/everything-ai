# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/course-control-sketch.json and the pictures in data/course-control-sketch/, the course's run of
gen-control-sketch: Stable Diffusion 1.5 with LCM-LoRA, steered by TencentARC's T2I-Adapter for sketches, in float32
with the course's code (everything_ai.stable_diffusion), on the lesson's sketch (checks.course_sketch: a horizon and
the outline of a tower) and prompt (checks.PROMPT) at seed 0. It keeps:

- the seconds the adapter takes to load and to run, and the shapes of its four maps;
- the parameters of the adapter, of the U-Net, and of the U-Net's way down with its middle block (what a ControlNet
  copies);
- the picture without a sketch, and with the sketch at each strength of checks.STRENGTHS, with the seconds of every
  step of the denoiser;
- the sketch at each strength of checks.PROMPT_STRENGTHS with the other prompts of checks.PROMPTS, and the tower on
  the right (checks.TOWER_RIGHT) with the first prompt;
- one picture with the maps added by a function (UNet.forward's features as a function, as the lesson's demo adds
  them with the learner's steer), which must give the same pixels as the picture at that strength.

The JSON also has the SHA-256 of the 512 by 512 pixels of each picture. Run from the course folder, with the image
generator and the adapter downloaded (everything_ai.imagegen.download(adapter=True)):

    uv run python data/tools/record_course_control_sketch.py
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
from PIL import Image  # noqa: E402

from everything_ai import hub, paths, stable_diffusion  # noqa: E402

OUT = paths.ROOT / "data" / "course-control-sketch.json"
FOLDER = paths.ROOT / "data" / "course-control-sketch"
SIDE = 240          # pixels on each side of a kept picture
SKETCH = 128        # pixels on each side of a kept sketch: the largest of each square of 4 by 4, so a line stays
QUALITY = 88        # of the JPEGs
FUNCTION_STRENGTH = 0.5   # the strength of the picture made with the maps added by a function


def _lesson():
    spec = importlib.util.spec_from_file_location("control", paths.LESSONS / "gen-control-sketch" / "checks.py")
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


def _sketch_png(sketch: np.ndarray, name: str) -> None:
    k = sketch.shape[0] // SKETCH
    small = sketch.reshape(SKETCH, k, SKETCH, k).max(axis=(1, 3))
    Image.fromarray((small * 255).round().astype(np.uint8), mode="L").save(FOLDER / name, optimize=True)


def main() -> None:
    C = _lesson()
    FOLDER.mkdir(exist_ok=True)
    start = time.perf_counter()
    pipeline = stable_diffusion.Pipeline()
    load = round(time.perf_counter() - start, 1)
    pairs = list(stable_diffusion.FILES.values()) + list(stable_diffusion.ADAPTER_FILES.values())
    revisions = {f"{repo}/{name}": hub.PINNED[(repo, name)]["revision"] for repo, name in pairs}
    unet = pipeline.unet
    down = (_parameters(unet.conv_in) + _parameters(unet.time_embedding) + _parameters(unet.down_blocks)
            + _parameters(unet.mid_block))
    out = {"model": stable_diffusion.SD, "lora": stable_diffusion.LCM, "adapter": stable_diffusion.ADAPTER_FILES["adapter"][0],
           "revisions": revisions, "dtype": "float32", "machine": f"{_cpu()}, {os.cpu_count()} cores",
           "threads": torch.get_num_threads(), "torch": torch.__version__, "code": _code(),
           "steps": stable_diffusion.STEPS, "size": stable_diffusion.SIZE, "guidance": stable_diffusion.GUIDANCE,
           "side": SIDE, "sketch_side": SKETCH, "prompt": C.PROMPT, "seed": C.SEED,
           "sketch": {"horizon": C.HORIZON, "line": C.LINE, "tower": list(C.TOWER), "tower_right": list(C.TOWER_RIGHT)},
           "load_seconds": load}

    left, right = C.course_sketch(C.TOWER), C.course_sketch(C.TOWER_RIGHT)
    _sketch_png(left, "sketch.png")
    _sketch_png(right, "sketch-right.png")
    out["sketch"]["ones"] = int(left.sum())

    start = time.perf_counter()
    pipeline.sketch_features(left)            # the first call loads the adapter
    out["adapter_load_seconds"] = round(time.perf_counter() - start, 2)
    start = time.perf_counter()
    maps = pipeline.sketch_features(left)
    out["adapter_seconds"] = round(time.perf_counter() - start, 2)
    out["maps"] = [list(m.shape) for m in maps]
    out["parameters"] = {"adapter": _parameters(pipeline.adapter), "unet": _parameters(unet), "unet_down": down}
    print("adapter", out["adapter_load_seconds"], out["adapter_seconds"], out["maps"], flush=True)

    def run(name, prompt, sketch=None, strength=1.0, features=None, keep=True):
        steps = []

        def on_step(i, latent_, t=[time.perf_counter()]):
            steps.append(round(time.perf_counter() - t[0], 2))
            t[0] = time.perf_counter()
        begin = time.perf_counter()
        pixels = pipeline.make(prompt, "", C.SEED, sketch=sketch, strength=strength, features=features, on_step=on_step)
        seconds = round(time.perf_counter() - begin, 1)
        if keep:
            Image.fromarray(pixels).resize((SIDE, SIDE), Image.LANCZOS).save(FOLDER / f"{name}.jpg", quality=QUALITY,
                                                                             optimize=True)
        entry = {"name": name, "prompt": prompt, "sketch": None if sketch is None else ("right" if sketch is right else "left"),
                 "strength": strength, "seconds": seconds, "steps": steps,
                 "sha256": hashlib.sha256(pixels.tobytes()).hexdigest()}
        print(name, seconds, flush=True)
        return entry

    runs = [run("none", C.PROMPT, keep=False)]
    for s in C.STRENGTHS:
        runs.append(run(f"strength-{s:g}", C.PROMPT, left, s))
    for s in C.PROMPT_STRENGTHS:
        for k, prompt in enumerate(C.PROMPTS[1:], start=1):
            runs.append(run(f"prompt-{k}-{s:g}", prompt, left, s))
        runs.append(run(f"right-{s:g}", C.PROMPT, right, s))
    unscaled = pipeline.sketch_features(left, 1.0)
    added = run("function", C.PROMPT, features=lambda level, x: C.steer([x], [unscaled[level]], FUNCTION_STRENGTH)[0],
                keep=False)
    added["strength"] = FUNCTION_STRENGTH
    runs.append(added)
    out["runs"] = runs
    by = {r["name"]: r for r in runs}
    out["strength_0_is_none"] = by["strength-0"]["sha256"] == by["none"]["sha256"]
    out["function_is_strength"] = added["sha256"] == by[f"strength-{FUNCTION_STRENGTH:g}"]["sha256"]
    latent = json.loads((paths.ROOT / "data" / "course-latent-diffusion.json").read_text(encoding="utf-8"))
    out["none_is_latent_diffusion"] = by["none"]["sha256"] == latent["sha256"]
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("same", out["strength_0_is_none"], out["function_is_strength"], out["none_is_latent_diffusion"], flush=True)


if __name__ == "__main__":
    main()
