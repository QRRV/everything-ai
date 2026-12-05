# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""Writes data/course-latent-diffusion.json and the pictures in data/course-latent-diffusion/, the course's run of
gen-latent-diffusion: Stable Diffusion 1.5 with LCM-LoRA, in float32 with the course's code (everything_ai.
stable_diffusion), its three parts called one at a time (Parts) on the lesson's prompt and seed (checks.PROMPT,
checks.SEED), as the lesson's `make` calls them. It keeps:

- the seconds of every call: the text encoder, each step of the denoiser, the decoder, and TAESD;
- the latent at five moments (the starting noise, and after each of the 4 steps) as a gray picture of its 4 channels
  side by side (2 by 2, 64 by 64 pixels each, gray = 128 + LATENT_GRAY * value), its mean and spread, and the
  decoder's picture of it (MOMENT pixels on each side; the last one is the finished picture, SIDE);
- TAESD's rough picture of the denoiser's guess of the clean latent after each step;
- the shape of the text encoder's output and the prompt's tokens;
- the number of parameters of each part;
- the harbor of gen-image-prompts with the negative prompt "boats" at each guidance of checks.GUIDANCES, with the
  seconds per step of the denoiser.

The JSON also has the SHA-256 of the 512 by 512 pixels of each finished picture. Run from the course folder, with the
image generator downloaded (everything_ai.imagegen.download()):

    uv run python data/tools/record_course_latent_diffusion.py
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

OUT = paths.ROOT / "data" / "course-latent-diffusion.json"
FOLDER = paths.ROOT / "data" / "course-latent-diffusion"
SIDE = 320          # pixels on each side of a kept picture of the decoder
MOMENT = 240        # pixels on each side of the decoder's picture of a latent that still holds noise
SMALL = 160         # pixels on each side of a kept picture of TAESD
QUALITY = 90        # of the JPEGs
NOISY = 80          # of the JPEGs of a latent that still holds noise: noise takes many bytes, and is noise
LATENT_GRAY = 40    # gray levels per unit of a latent's numbers: -3.2 is black, 3.2 is white


def _lesson():
    spec = importlib.util.spec_from_file_location("latent", paths.LESSONS / "gen-latent-diffusion" / "checks.py")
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


def _jpg(pixels: np.ndarray, name: str, side: int, quality: int = QUALITY) -> None:
    Image.fromarray(pixels).resize((side, side), Image.LANCZOS).save(FOLDER / name, quality=quality, optimize=True)


def _channels(latent: torch.Tensor, name: str) -> dict:
    """The 4 channels of a latent of 1 by 4 by 64 by 64 as one gray picture of 2 by 2 channels, and its numbers."""
    x = latent[0].float()
    gray = (128 + LATENT_GRAY * x).round().clamp(0, 255).to(torch.uint8).numpy()
    top, bottom = np.concatenate([gray[0], gray[1]], axis=1), np.concatenate([gray[2], gray[3]], axis=1)
    Image.fromarray(np.concatenate([top, bottom], axis=0), mode="L").save(FOLDER / name, optimize=True)
    return {"mean": round(float(x.mean()), 4), "std": round(float(x.std()), 4),
            "min": round(float(x.min()), 3), "max": round(float(x.max()), 3),
            "corner": [round(float(v), 4) for v in x[:, 0, 0]]}


def _parameters(module) -> int:
    return sum(p.numel() for p in module.parameters())


def main() -> None:
    C = _lesson()
    FOLDER.mkdir(exist_ok=True)
    pipeline = stable_diffusion.Pipeline()
    revisions = {f"{repo}/{name}": hub.PINNED[(repo, name)]["revision"] for repo, name in stable_diffusion.FILES.values()}
    out = {"model": stable_diffusion.SD, "lora": stable_diffusion.LCM, "revisions": revisions, "dtype": "float32",
           "machine": f"{_cpu()}, {os.cpu_count()} cores", "threads": torch.get_num_threads(), "torch": torch.__version__,
           "code": _code(), "steps": stable_diffusion.STEPS, "size": stable_diffusion.SIZE,
           "guidance": stable_diffusion.GUIDANCE, "side": SIDE, "moment": MOMENT, "small": SMALL,
           "latent_gray": LATENT_GRAY,
           "timesteps": stable_diffusion.lcm_timesteps(),
           "a_bar": [round(float(pipeline.alphas[t]), 4) for t in stable_diffusion.lcm_timesteps()],
           "parameters": {"text_encoder": _parameters(pipeline.text_encoder), "unet": _parameters(pipeline.unet),
                          "decoder": _parameters(pipeline.vae), "taesd": _parameters(pipeline.taesd)}}

    # the run, as the lesson's make calls the parts
    calls, guesses = [], []

    def heard(part, seconds, value):
        calls.append({"part": part, "seconds": round(seconds, 2)})
        if part == "denoise":
            guesses.append(value)
    parts = stable_diffusion.Parts(pipeline, heard=heard)
    torch.manual_seed(C.SEED)
    latent = torch.randn((1, 4, 64, 64))
    moments = [latent]
    context = parts.encode(C.PROMPT, C.NEGATIVE)
    for step in range(parts.steps):
        latent = parts.denoise(latent, step, context)
        moments.append(latent)
    pixels = parts.decode(latent)
    start = time.perf_counter()
    pipeline.preview(latent)
    calls.append({"part": "taesd", "seconds": round(time.perf_counter() - start, 2)})
    out["calls"] = calls
    out["sha256"] = hashlib.sha256(pixels.tobytes()).hexdigest()
    _jpg(pixels, "picture.jpg", SIDE)
    out["context"] = {"shape": list(context.shape), "tokens": pipeline.tokenizer.pieces(C.PROMPT)}
    out["moments"] = []
    for i, m in enumerate(moments):
        entry = _channels(m, f"latent-{i}.png")
        if i < len(moments) - 1:
            _jpg(pipeline.decode(m), f"decoded-{i}.jpg", MOMENT, NOISY)
        entry["level"] = stable_diffusion.lcm_timesteps()[i] if i < len(moments) - 1 else 0
        out["moments"].append(entry)
        print("moment", i, flush=True)
    for i, g in enumerate(guesses):
        _jpg(pipeline.preview(g), f"guess-{i + 1}.jpg", SMALL)

    # the harbor at each guidance
    out["guidance_runs"] = []
    for g in C.GUIDANCES:
        steps_ = []

        def on_step(i, latent_, t=[time.perf_counter()]):
            steps_.append(round(time.perf_counter() - t[0], 2))
            t[0] = time.perf_counter()
        start = time.perf_counter()
        harbor = pipeline.make(C.HARBOR, C.HARBOR_NEGATIVE, 0, guidance=g, on_step=on_step)
        seconds = round(time.perf_counter() - start, 1)
        name = f"harbor-{g:g}.jpg"
        _jpg(harbor, name, SIDE)
        out["guidance_runs"].append({"guidance": g, "prompt": C.HARBOR, "negative": C.HARBOR_NEGATIVE, "seed": 0,
                                     "seconds": seconds, "steps": steps_,
                                     "sha256": hashlib.sha256(harbor.tobytes()).hexdigest()})
        print("guidance", g, seconds, flush=True)
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
