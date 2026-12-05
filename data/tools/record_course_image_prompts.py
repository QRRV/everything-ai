# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/course-image-prompts.json and the pictures in data/course-image-prompts/, the course's run of
gen-image-prompts: Stable Diffusion 1.5 with LCM-LoRA, in float32 with the course's code (everything_ai.
stable_diffusion), 4 steps at 512 by 512 pixels, on every prompt of the lesson (checks.RECORD), each with its negative
prompt and seed. A picture is kept as a JPEG of SIDE by SIDE pixels; the JSON has its settings, the seconds it took,
and the SHA-256 of the 512 by 512 pixels before they were made smaller. The file is written after every picture, and
a run that was stopped goes on where it was. Run from the course folder, with the image generator downloaded
(everything_ai.imagegen.download()):

    uv run python data/tools/record_course_image_prompts.py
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

import torch  # noqa: E402
from PIL import Image  # noqa: E402

from everything_ai import hub, paths, stable_diffusion  # noqa: E402

OUT = paths.ROOT / "data" / "course-image-prompts.json"
FOLDER = paths.ROOT / "data" / "course-image-prompts"
SIDE = 320      # pixels on each side of a kept picture: a lesson shows it at most 330 pixels wide
QUALITY = 90    # of the JPEG


def _lesson():
    spec = importlib.util.spec_from_file_location("prompts", paths.LESSONS / "gen-image-prompts" / "checks.py")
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


def main() -> None:
    C = _lesson()
    pipeline = stable_diffusion.Pipeline()
    revisions = {f"{repo}/{name}": hub.PINNED[(repo, name)]["revision"] for repo, name in stable_diffusion.FILES.values()}
    out = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {
        "model": stable_diffusion.SD, "lora": stable_diffusion.LCM, "revisions": revisions, "dtype": "float32",
        "machine": f"{_cpu()}, {os.cpu_count()} cores", "threads": torch.get_num_threads(), "torch": torch.__version__,
        "code": _code(), "steps": stable_diffusion.STEPS, "size": stable_diffusion.SIZE,
        "guidance": stable_diffusion.GUIDANCE, "side": SIDE, "pictures": {}}
    FOLDER.mkdir(exist_ok=True)
    for job in C.RECORD:
        if job["key"] in out["pictures"]:
            continue
        t = time.perf_counter()
        pixels = pipeline.make(job["prompt"], job.get("negative", ""), job.get("seed", 0))
        seconds = round(time.perf_counter() - t, 1)
        Image.fromarray(pixels).resize((SIDE, SIDE), Image.LANCZOS).save(
            FOLDER / f"{job['key']}.jpg", quality=QUALITY, optimize=True)
        out["pictures"][job["key"]] = {"prompt": job["prompt"], "negative": job.get("negative", ""),
                                       "seed": job.get("seed", 0), "seconds": seconds,
                                       "sha256": hashlib.sha256(pixels.tobytes()).hexdigest()}
        OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(job["key"], seconds, flush=True)


if __name__ == "__main__":
    main()
