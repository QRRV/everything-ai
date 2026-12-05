# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/course-project-generator.json and the pictures in data/course-project-generator/, the course's run of
gen-project-generator: Stable Diffusion 1.5 with LCM-LoRA, in float32 with the course's code (everything_ai.
stable_diffusion), Pipeline.make on one prompt (PROMPT, the lighthouse of gen-image-prompts and gen-latent-diffusion)
for every seed of SEEDS and every number of steps of STEPS: the sheet of the lesson. It keeps:

- each picture of the sheet, made at 512 by 512 pixels, as a PNG of TILE by TILE pixels (seed{seed}-steps{steps}.png);
- the seconds each picture took, and the SHA-256 of its 512 by 512 pixels;
- the picture of seed AGAIN[0] at AGAIN[1] steps made a second time, with the number of its 786,432 numbers that differ
  from the first time;
- the seconds it took to load the model.

Run from the course folder, with the image generator downloaded (everything_ai.imagegen.download()):

    uv run python data/tools/record_course_project_generator.py
"""
import hashlib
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

OUT = paths.ROOT / "data" / "course-project-generator.json"
FOLDER = paths.ROOT / "data" / "course-project-generator"
PROMPT = "a lighthouse on a rocky coast, watercolor, at sunset"
NEGATIVE = ""
SEEDS = [0, 1, 2, 3]       # the columns of the sheet
STEPS = [1, 2, 4, 8]       # the rows of the sheet
AGAIN = (0, 4)             # seed and steps of the picture that is made twice
TILE = 96                  # pixels on each side of a kept picture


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


def main() -> None:
    FOLDER.mkdir(exist_ok=True)
    start = time.perf_counter()
    pipeline = stable_diffusion.Pipeline()
    load = round(time.perf_counter() - start, 1)
    revisions = {f"{repo}/{name}": hub.PINNED[(repo, name)]["revision"] for repo, name in stable_diffusion.FILES.values()}
    out = {"model": stable_diffusion.SD, "lora": stable_diffusion.LCM, "revisions": revisions, "dtype": "float32",
           "machine": f"{_cpu()}, {os.cpu_count()} cores", "threads": torch.get_num_threads(), "torch": torch.__version__,
           "code": _code(), "size": stable_diffusion.SIZE, "guidance": stable_diffusion.GUIDANCE, "tile": TILE,
           "prompt": PROMPT, "negative": NEGATIVE, "seeds": SEEDS, "steps": STEPS, "load_seconds": load,
           "timesteps": {str(n): stable_diffusion.lcm_timesteps(n) for n in STEPS}, "pictures": []}
    first = None
    for steps in STEPS:
        for seed in SEEDS:
            start = time.perf_counter()
            pixels = pipeline.make(PROMPT, NEGATIVE, seed=seed, steps=steps)
            seconds = round(time.perf_counter() - start, 1)
            name = f"seed{seed}-steps{steps}.png"
            Image.fromarray(pixels).resize((TILE, TILE), Image.LANCZOS).save(FOLDER / name, optimize=True)
            out["pictures"].append({"seed": seed, "steps": steps, "file": name, "seconds": seconds,
                                    "sha256": hashlib.sha256(pixels.tobytes()).hexdigest()})
            if (seed, steps) == AGAIN:
                first = pixels
            print("seed", seed, "steps", steps, seconds, flush=True)
    start = time.perf_counter()
    second = pipeline.make(PROMPT, NEGATIVE, seed=AGAIN[0], steps=AGAIN[1])
    out["again"] = {"seed": AGAIN[0], "steps": AGAIN[1], "seconds": round(time.perf_counter() - start, 1),
                    "numbers": int(second.size), "differ": int((second != first).sum()),
                    "sha256": hashlib.sha256(second.tobytes()).hexdigest()}
    print("again", out["again"], flush=True)
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
