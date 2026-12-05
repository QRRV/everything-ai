# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The image generator in a lesson: Stable Diffusion 1.5 with LCM-LoRA (everything_ai.stable_diffusion), downloaded
behind a button, loaded once per session, and run on the learner's prompt with the picture after every step shown
while it works. The checks and the tests never run it: they read the course's recorded pictures, made by the same
code (data/tools/record_course_image_prompts.py). This module imports PyTorch only when the model is loaded."""
import base64
import html
import io
import time

from everything_ai import hub

SD = "stable-diffusion-v1-5/stable-diffusion-v1-5"   # a community copy of runwayml's repository, which was taken down
LCM = "latent-consistency/lcm-lora-sdv1-5"
TAESD = "madebyollin/taesd"
FILES = {   # what each part reads, as (repository, file) in everything_ai.hub.PINNED
    "text_encoder": (SD, "text_encoder/model.fp16.safetensors"),
    "unet": (SD, "unet/diffusion_pytorch_model.fp16.safetensors"),
    "vae": (SD, "vae/diffusion_pytorch_model.fp16.safetensors"),
    "lora": (LCM, "pytorch_lora_weights.safetensors"),
    "taesd": (TAESD, "taesd_decoder.safetensors"),
}
ADAPTER = "TencentARC/t2iadapter_sketch_sd15v2"
ADAPTER_FILES = {   # the T2I-Adapter for sketches, for the lessons that steer with a sketch (gen-control-sketch)
    "adapter": (ADAPTER, "diffusion_pytorch_model.bin"),
}

_LOADED = {}


def files(adapter: bool = False) -> list:
    """The files of the image generator, and with `adapter` also the T2I-Adapter's."""
    return list(FILES.values()) + (list(ADAPTER_FILES.values()) if adapter else [])


def downloaded(adapter: bool = False) -> bool:
    return all(hub.pinned(*pair) is not None for pair in files(adapter))


def size_mb(adapter: bool = False) -> int:
    """The size of all files of the image generator together, in MB, as the lessons' button says it."""
    return round(sum(hub.PINNED[pair]["size"] for pair in files(adapter)) / 1e6)


def download(progress=None, adapter: bool = False) -> None:
    """Download the files one after the other; `progress(done, total)` hears about the bytes of all of them."""
    total = sum(hub.PINNED[pair]["size"] for pair in files(adapter))
    before = 0
    for pair in files(adapter):
        hub.download(*pair, progress=None if progress is None else lambda done, size, b=before: progress(b + done, total))
        before += hub.PINNED[pair]["size"]


def download_or_stop(button, texts: dict, adapter: bool = False) -> None:
    """Stop the cell with `texts["ask"]` and the button until the image generator is downloaded, with `adapter` also
    the T2I-Adapter; a click downloads it, with the progress in the cell. `texts` has "ask", "busy" ({done} and
    {total} in MB), "no_net", "not_pinned", "no_room" and "failed" ({why}), in the lesson's language."""
    import errno
    import urllib.error

    import marimo as mo

    from everything_ai.lesson import download_card
    failed = None
    if not downloaded(adapter) and button.value:
        total, shown = size_mb(adapter), [-1]

        def progress(done, size):
            mb = int(done / 1e6)
            if mb // 20 != shown[0] // 20:   # every 20 MB
                shown[0] = mb
                mo.output.replace(mo.md(texts["busy"].format(done=mb, total=total)))
        try:
            download(progress, adapter)
        except hub.NotPinned:
            failed = texts["not_pinned"]
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            failed = texts["no_net"]
        except OSError as e:
            failed = texts["no_room"] if e.errno == errno.ENOSPC else texts["failed"].format(why=html.escape(str(e)))
    if not downloaded(adapter):
        mo.stop(True, download_card(texts["ask"], button, failed))


def loaded():
    """The image generator, loaded the first time a lesson asks for it, and then kept for the rest of the session."""
    if "pipeline" not in _LOADED:
        from everything_ai import stable_diffusion
        _LOADED["pipeline"] = stable_diffusion.Pipeline()
    return _LOADED["pipeline"]


def png(pixels, size: int | None = None) -> str:
    """A picture (height x width x 3, 0 to 255) as a data address for <img>, made smaller to `size` pixels wide."""
    from PIL import Image
    picture = Image.fromarray(pixels)
    if size and picture.width > size:
        picture = picture.resize((size, round(picture.height * size / picture.width)), Image.LANCZOS)
    out = io.BytesIO()
    picture.save(out, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(out.getvalue()).decode("ascii")


def picture(source: str, note: str, title: str, alt: str) -> str:
    """A picture of the image generator in a lesson, framed as the learner's own (everything_ai.yours.figure), with a
    note under it."""
    from everything_ai import yours
    body = (f'<img src="{source}" alt="{html.escape(alt)}" style="display:block;width:100%;max-width:330px;'
            f'border-radius:4px">'
            f'<div style="font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2);margin-top:0.3rem">'
            f'{html.escape(note)}</div>')
    return yours.figure(title, body, alt=alt)


def demo(prompt: str, negative: str, seed: int, show, words: dict, lang: str) -> str:
    """A lesson's demo: a picture for the learner's prompt, negative prompt and seed, with TAESD's rough picture after
    every step shown by `show(html)`. `words` has "title", "loading", "step" ({step} and {steps}), "done" ({seconds}),
    "load" and "memory", in the lesson's language. The picture, or the message of what went wrong."""
    from everything_ai.chat import memory_full
    show(f'<p><em>{html.escape(words["loading"])}</em></p>')
    try:
        model = loaded()
    except Exception as e:   # noqa: BLE001
        return f'<p><em>{html.escape(words["memory" if memory_full(e) else "load"])}</em></p>'
    from everything_ai import stable_diffusion
    steps, start = stable_diffusion.STEPS, time.perf_counter()

    def on_step(i, latent):
        note = words["step"].format(step=i + 1, steps=steps)
        show(picture(png(model.preview(latent)), note, words["title"], words["title"]))
    try:
        pixels = model.make(prompt, negative, seed, on_step=on_step)
    except Exception as e:
        if memory_full(e):
            return f'<p><em>{html.escape(words["memory"])}</em></p>'
        raise
    seconds = f"{time.perf_counter() - start:.1f}".replace(".", "," if lang == "nl" else ".")
    return picture(png(pixels, 512), words["done"].format(seconds=seconds), words["title"], words["title"])
