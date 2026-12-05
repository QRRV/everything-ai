# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT-0
"""Checks of the lesson gen-latent-diffusion: the three parts of Stable Diffusion. The course's run of Stable Diffusion
1.5 with LCM-LoRA, its parts called one at a time as the lesson's `make` calls them (data/course-latent-diffusion.json
and the pictures in data/course-latent-diffusion/, made by data/tools/record_course_latent_diffusion.py): the seconds
of every part, the latent at five moments, the denoiser's guess after each step, and a harbor at three guidances. The
shape of the latent for a picture (latent_shape), guidance (guide), and the loop that joins the three parts (make),
checked with stand-in parts that run nothing and write down what they are called with (Replay). And the pictures: the
three parts, a slider through the latent, where the time goes, the harbor at three guidances, the learner's latent
beside the picture, the learner's guidance on a line, and the steps the learner's make takes."""
import base64
import html

from everything_ai import check, imagegen, paths, yours
from everything_ai.check import FunctionBox, Mistake

LESSON = "gen-latent-diffusion"
LANGS = ("en", "nl")

DATA = "data/course-latent-diffusion.json"     # see data/README.md
FOLDER = "data/course-latent-diffusion"
DOWNLOADS = {"Stable Diffusion 1.5": imagegen.files()}   # what the demo downloads, for the line under the header

PROMPT = "a lighthouse on a rocky coast, watercolor, at sunset"   # the third stop of gen-image-prompts, seed 0
NEGATIVE = ""
SEED = 0
HARBOR = "a harbor at dawn, oil painting"     # the harbor of gen-image-prompts
HARBOR_NEGATIVE = "boats"
GUIDANCES = (1.0, 2.0, 4.0)
SIZE = 512        # pixels on each side of a picture of Stable Diffusion 1.5
CHANNELS = 4      # numbers at each place of the latent
FACTOR = 8        # one place of the latent stands for 8 by 8 pixels
STEPS = 4         # steps of the denoiser with LCM-LoRA
WIDTH = 330


def _torch():
    import torch
    return torch


def _lang(lang) -> str:
    return lang if lang in LANGS else "en"


def number(x: float, lang: str, digits: int = 0) -> str:
    out = f"{x:,.{digits}f}"
    return out.replace(",", "_").replace(".", ",").replace("_", ".") if lang == "nl" else out


def percent(x: float, lang: str, digits: int = 0) -> str:
    return number(100 * x, lang, digits) + "%"


# ======== the recorded run =============================================================================================

def recorded() -> dict:
    """The course's run (data/course-latent-diffusion.json): its settings, the seconds of every call of a part, the
    latent at five moments, and the harbor at three guidances."""
    import json
    return check.kept((LESSON, "recorded"), lambda: json.loads((paths.ROOT / DATA).read_text(encoding="utf-8")))


def source(name: str) -> str:
    """A recorded picture as a data address for <img>."""
    def make():
        raw = (paths.ROOT / FOLDER / name).read_bytes()
        kind = "png" if name.endswith(".png") else "jpeg"
        return f"data:image/{kind};base64," + base64.b64encode(raw).decode("ascii")
    return check.kept((LESSON, "picture", name), make)


def seconds(part: str) -> list:
    """The seconds of every call of a part in the course's run: "encode", "denoise", "decode" or "taesd"."""
    return [c["seconds"] for c in recorded()["calls"] if c["part"] == part]


def total() -> float:
    """The seconds of the three parts together in the course's run, without TAESD, added up as the lesson shows them:
    the 4 steps of the denoiser and the decoder to a tenth of a second, the text encoder to a hundredth."""
    return round(sum(seconds("denoise")), 1) + round(seconds("decode")[0], 1) + round(seconds("encode")[0], 2)


def millions(part: str, lang: str) -> str:
    """The parameters of a part in millions: "text_encoder", "unet", "decoder" or "taesd"."""
    n = recorded()["parameters"][part] / 1e6
    return number(n, lang, 1 if n < 10 else 0)


def pixels(width: int = SIZE, height: int = SIZE) -> int:
    return width * height * 3


def latent_numbers(width: int = SIZE, height: int = SIZE) -> int:
    return CHANNELS * (height // FACTOR) * (width // FACTOR)


def fewer() -> int:
    """How many times fewer numbers the latent has than the picture: 48."""
    return pixels() // latent_numbers()


def runs_of_guidance() -> dict:
    """The harbor at each guidance: its seconds, the seconds of each step and the SHA-256 of its pixels."""
    return {r["guidance"]: r for r in recorded()["guidance_runs"]}


# ======== HTML helpers ================================================================================================

_UI = "font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-ink-2);margin-top:0.3rem;max-width:var(--ea-measure)"
_LOSS_UI = ("font-family:var(--ea-font-ui);font-size:0.82rem;color:var(--ea-loss-text);margin-top:0.3rem;"
            "max-width:var(--ea-measure)")
_SMALL = "font-family:var(--ea-font-ui);font-size:12px;color:var(--ea-ink-2);line-height:1.35"
_CODE = "font-family:var(--ea-font-code);font-size:11px;color:var(--ea-ink-2)"


def _marked(text_: str) -> str:
    """Escaped text in which `name` is set as code and *words* in italics."""
    import re
    return "".join(f"<code>{part}</code>" if k % 2 else re.sub(r"\*([^*]+)\*", r"<em>\1</em>", part)
                   for k, part in enumerate(html.escape(text_).split("`")))


def _note(text_: str, style: str = _UI) -> str:
    return f'<div style="{style}">{_marked(text_)}</div>'


def _img(name: str, alt: str, width: int, pixelated: bool = False) -> str:
    look = "image-rendering:pixelated;" if pixelated else ""
    return (f'<img src="{source(name)}" alt="{html.escape(alt)}" width="{width}" height="{width}" '
            f'style="display:block;width:{width}px;height:{width}px;border-radius:3px;{look}">')


def _empty(text_: str, width: int) -> str:
    """The place of a picture the course's run does not have."""
    return (f'<div style="width:{width}px;height:{width}px;border:1px dashed var(--ea-line);border-radius:3px;'
            f'display:flex;align-items:center;justify-content:center;text-align:center;padding:4px;'
            f'box-sizing:border-box;{_SMALL}">{html.escape(text_)}</div>')


def _shape_text(shape) -> str:
    return " × ".join(str(n) for n in shape)


# ======== the three parts ==============================================================================================

PARTS_TEXT = {
    "en": {
        "title": "The three parts of Stable Diffusion",
        "prompt": "prompt",
        "encoder": "text encoder",
        "denoiser": "denoiser (a U-Net)",
        "decoder": "decoder",
        "tokens": "cut into tokens: 77 places",
        "vectors": "77 vectors of 768 numbers, for the prompt and for the negative prompt",
        "noise": "starting noise from the seed",
        "loop": "4 steps, each time from the latent the last step gave",
        "latent": "latent: 1 × 4 × 64 × 64 = {n} numbers",
        "picture": "picture: 512 × 512 × 3 = {n} numbers",
        "params": "{m} million parameters",
        "time": "{s} seconds",
        "time_steps": "{s} seconds for the 4 steps",
        "alt": "Three boxes from top to bottom: the text encoder turns the prompt into 77 vectors of 768 numbers; the "
               "denoiser takes 4 steps on a latent of 1 by 4 by 64 by 64 numbers that starts as noise from the seed; "
               "the decoder turns the latent into a picture of 512 by 512 pixels, a lighthouse on a rocky coast at "
               "sunset.",
    },
    "nl": {
        "title": "De drie delen van Stable Diffusion",
        "prompt": "prompt",
        "encoder": "text encoder",
        "denoiser": "denoiser (een U-Net)",
        "decoder": "decoder",
        "tokens": "in tokens geknipt: 77 plaatsen",
        "vectors": "77 vectoren van 768 getallen, voor de prompt en voor de negative prompt",
        "noise": "beginruis uit de seed",
        "loop": "4 stappen, telkens vanuit de latent van de vorige stap",
        "latent": "latent: 1 × 4 × 64 × 64 = {n} getallen",
        "picture": "beeld: 512 × 512 × 3 = {n} getallen",
        "params": "{m} miljoen parameters",
        "time": "{s} seconden",
        "time_steps": "{s} seconden voor de 4 stappen",
        "alt": "Drie vakken van boven naar beneden: de text encoder maakt van de prompt 77 vectoren van 768 getallen; "
               "de denoiser neemt 4 stappen op een latent van 1 bij 4 bij 64 bij 64 getallen, met ruis uit de seed als "
               "begin; de decoder maakt van de latent een beeld van 512 bij 512 pixels, een vuurtoren aan een rotsige "
               "kust bij zonsondergang.",
    },
}


def _box(name: str, lines: list) -> str:
    rest = "".join(f'<div style="{_SMALL}">{html.escape(x)}</div>' for x in lines)
    return (f'<div style="border:1.5px solid var(--ea-ink);border-radius:6px;padding:6px 10px;background:var(--ea-page)">'
            f'<div style="font-family:var(--ea-font-ui);font-size:13px;font-weight:600;color:var(--ea-ink)">'
            f'{html.escape(name)}</div>{rest}</div>')


def _arrow(text_: str) -> str:
    return (f'<div style="display:flex;align-items:center;gap:8px;margin:3px 0 3px 14px">'
            f'<span aria-hidden="true" style="font-family:var(--ea-font-ui);font-size:15px;color:var(--ea-ink-3)">↓</span>'
            f'<span style="{_SMALL}">{html.escape(text_)}</span></div>')


def parts_html(lang: str) -> str:
    """The three parts, top to bottom, with what goes between them, their parameters and their seconds."""
    lang = _lang(lang)
    w = PARTS_TEXT[lang]
    r = recorded()
    one = lambda s: number(s, lang, 1)   # noqa: E731
    body = (
        f'<div style="font-family:var(--ea-font-code);font-size:12px;color:var(--ea-ink);border:1px dashed var(--ea-line);'
        f'border-radius:6px;padding:5px 10px">{html.escape(PROMPT)}</div>'
        + _arrow(w["tokens"])
        + _box(w["encoder"], [w["params"].format(m=millions("text_encoder", lang)),
                              w["time"].format(s=number(seconds("encode")[0], lang, 2))])
        + _arrow(w["vectors"])
        + _box(w["denoiser"], [w["params"].format(m=millions("unet", lang)),
                               w["time_steps"].format(s=one(sum(seconds("denoise")))), "⟳ " + w["loop"]])
        + f'<div style="{_SMALL};margin:2px 0 0 10px">+ {html.escape(w["noise"])}</div>'
        + _arrow(w["latent"].format(n=number(latent_numbers(), lang)))
        + _box(w["decoder"], [w["params"].format(m=millions("decoder", lang)),
                              w["time"].format(s=one(seconds("decode")[0]))])
        + _arrow(w["picture"].format(n=number(pixels(), lang)))
        + f'<div style="margin-left:14px">{_img("picture.jpg", PROMPT, 150)}</div>'
    )
    return yours.figure(w["title"], f'<div role="img" aria-label="{html.escape(w["alt"])}" '
                                    f'style="max-width:{WIDTH}px">{body}</div>', alt=w["alt"])


# ======== the slider through the latent ================================================================================

MOMENTS = [0, 1, 2, 3, 4]   # the latent before step 1 (the starting noise), and after each of the 4 steps

EXPLORE_TEXT = {
    "en": {
        "channels": "the 4 channels of the latent, 64 × 64 each",
        "decoded": "what the decoder makes of it",
        "alt": "Left, the 4 channels of the latent as gray squares; right, the picture the decoder makes of the latent. {said}",
        "start": "Before step 1: the starting noise from the seed, `torch.randn` with a mean of {mean} and a spread of {std}. The denoiser treats it as level 999 of 1,000, where {share} of a picture is left.",
        "after": "After step {k}: the denoiser's guess of the clean latent, with fresh noise mixed back in down to level {level}, where {share} of the picture is left. The spread is {std}.",
        "end": "After step 4: the denoiser's last guess, without new noise. This latent goes to the decoder: the channels look like a small, rough version of the picture.",
    },
    "nl": {
        "channels": "de 4 kanalen van de latent, elk 64 × 64",
        "decoded": "wat de decoder ervan maakt",
        "alt": "Links de 4 kanalen van de latent als grijze vierkanten; rechts het beeld dat de decoder van de latent maakt. {said}",
        "start": "Voor stap 1: de beginruis uit de seed, `torch.randn` met een gemiddelde van {mean} en een spreiding van {std}. De denoiser behandelt de beginruis als niveau 999 van 1.000, waar nog {share} van een beeld over is.",
        "after": "Na stap {k}: de gok van de denoiser voor de schone latent, met verse ruis erdoor gemengd tot niveau {level}, waar nog {share} van het beeld over is. De spreiding is {std}.",
        "end": "Na stap 4: de laatste gok van de denoiser, zonder nieuwe ruis. Deze latent gaat naar de decoder: de kanalen lijken op een kleine, ruwe versie van het beeld.",
    },
}


def moment_said(i: int, lang: str) -> str:
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    r = recorded()
    m = r["moments"][i]
    if i == 0:
        return w["start"].format(mean=number(m["mean"], lang, 2), std=number(m["std"], lang, 2),
                                 share=percent(r["a_bar"][0], lang, 1))
    if i < len(MOMENTS) - 1:
        return w["after"].format(k=i, level=r["timesteps"][i], share=percent(r["a_bar"][i], lang),
                                 std=number(m["std"], lang, 2))
    return w["end"]


def explore_frame(i: int, lang: str) -> tuple[str, str]:
    """A stop of the slider: the latent at moment i, as its 4 channels and as the decoder's picture of it."""
    lang = _lang(lang)
    w = EXPLORE_TEXT[lang]
    i = int(i)
    said = moment_said(i, lang)
    decoded = "picture.jpg" if i == len(MOMENTS) - 1 else f"decoded-{i}.jpg"
    alt = w["alt"].format(said=said.replace("`", ""))
    cell = lambda pic, cap: f'<div>{pic}<div style="{_SMALL};margin-top:3px;max-width:150px">{html.escape(cap)}</div></div>'   # noqa: E731
    body = (f'<div role="img" aria-label="{html.escape(alt)}" style="display:flex;gap:12px;flex-wrap:wrap;'
            f'max-width:{WIDTH}px">'
            + cell(_img(f"latent-{i}.png", w["channels"], 150, pixelated=True), w["channels"])
            + cell(_img(decoded, w["decoded"], 150), w["decoded"]) + '</div>')
    return body, said


# ======== where the time goes ==========================================================================================

TIMES_TEXT = {
    "en": {
        "title": "Where the time goes",
        "encode": "text encoder", "denoise": "denoiser, step {k}", "decode": "decoder",
        "unit": "{s} s",
        "note": "The course's run, on a processor with four cores: {t} seconds for the three parts together.",
        "alt": "Bars of the seconds of each part: the text encoder {e} s, the four steps of the denoiser {d} s, the "
               "decoder {c} s.",
    },
    "nl": {
        "title": "Waar de tijd heen gaat",
        "encode": "text encoder", "denoise": "denoiser, stap {k}", "decode": "decoder",
        "unit": "{s} s",
        "note": "De run van de course, op een processor met vier kernen: {t} seconden voor de drie delen samen.",
        "alt": "Balken van de seconden van elk deel: de text encoder {e} s, de vier stappen van de denoiser {d} s, de "
               "decoder {c} s.",
    },
}


def times_html(lang: str) -> str:
    """The seconds of every call of the course's run as bars."""
    lang = _lang(lang)
    w = TIMES_TEXT[lang]
    rows = [(w["encode"], seconds("encode")[0])]
    rows += [(w["denoise"].format(k=k + 1), s) for k, s in enumerate(seconds("denoise"))]
    rows += [(w["decode"], seconds("decode")[0])]
    top = max(s for _, s in rows)
    bar_w = 150
    out = []
    for label, s in rows:
        width = max(2, round(bar_w * s / top))
        out.append(f'<div style="display:flex;align-items:center;gap:6px;margin:2px 0">'
                   f'<span style="{_SMALL};width:118px;flex:none">{html.escape(label)}</span>'
                   f'<span style="display:inline-block;height:12px;width:{width}px;background:var(--ea-ink-2);'
                   f'border-radius:2px"></span>'
                   f'<span style="{_SMALL}">{w["unit"].format(s=number(s, lang, 2 if s < 1 else 1))}</span></div>')
    alt = w["alt"].format(e=number(seconds("encode")[0], lang, 2), d=number(sum(seconds("denoise")), lang, 1),
                          c=number(seconds("decode")[0], lang, 1))
    body = (f'<div role="img" aria-label="{html.escape(alt)}" style="max-width:{WIDTH}px">{"".join(out)}</div>'
            + _note(w["note"].format(t=number(total(), lang, 1))))
    return yours.figure(w["title"], body, alt=alt)


# ======== the harbor at three guidances ===============================================================================

GUIDANCE_TEXT = {
    "en": {
        "title": "A harbor, negative prompt: boats",
        "caption": "guidance {g}: {s} s",
        "alt": "Three pictures of a harbor at dawn, made with the negative prompt boats. At guidance 1 there are boats "
               "on the water; at guidance 2 there are none; at guidance 4 the colors are glaring and the details are "
               "gone.",
        "note": "Seed 0, prompt *{p}*. The seconds are for the whole picture; with guidance 1 the denoiser guesses only "
                "once per step.",
    },
    "nl": {
        "title": "Een haven, negative prompt: boats",
        "caption": "guidance {g}: {s} s",
        "alt": "Drie beelden van een haven bij dageraad, gemaakt met de negative prompt boats. Bij guidance 1 liggen er "
               "boten op het water; bij guidance 2 geen enkele; bij guidance 4 zijn de kleuren fel en de details weg.",
        "note": "Seed 0, prompt *{p}*. De seconden zijn voor het hele beeld; bij guidance 1 gokt de denoiser slechts "
                "één keer per stap.",
    },
}


def guidance_html(lang: str) -> str:
    """The harbor of gen-image-prompts with the negative prompt "boats", at guidance 1, 2 and 4."""
    lang = _lang(lang)
    w = GUIDANCE_TEXT[lang]
    cells = []
    for g, r in runs_of_guidance().items():
        cap = w["caption"].format(g=f"{g:g}", s=number(r["seconds"], lang))
        cells.append(f'<div>{_img(f"harbor-{g:g}.jpg", cap, 100)}'
                     f'<div style="{_SMALL};margin-top:3px">{html.escape(cap)}</div></div>')
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="display:flex;gap:8px;max-width:{WIDTH}px">'
            f'{"".join(cells)}</div>' + _note(w["note"].format(p=HARBOR)))
    return yours.figure(w["title"], body, alt=w["alt"])


# ======== the course's answers ========================================================================================

def latent_shape(width, height):
    return (1, CHANNELS, height // FACTOR, width // FACTOR)


def guide(noise_negative, noise_prompt, guidance):
    difference = noise_prompt - noise_negative
    return noise_negative + guidance * difference


class _Named(check.Code):
    """A text that names itself in a call the check shows, as `C.PROMPT`, and is the prompt for everything else."""

    def __new__(cls, value: str, name: str):
        out = str.__new__(cls, value)
        out.name = name
        return out

    def __str__(self):
        return self.name

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self


C_PROMPT = _Named(PROMPT, "C.PROMPT")
C_HARBOR = _Named(HARBOR, "C.HARBOR")


class Made:
    """What the stand-in decoder gives back: every call that led to it, and which latent it decoded."""

    def __init__(self, calls: tuple, decoded):
        self.calls, self.decoded = calls, decoded

    def __eq__(self, other):
        return isinstance(other, Made) and self.calls == other.calls

    def __hash__(self):
        return hash(self.calls)

    def __repr__(self):
        return f"Made({self.calls!r})"

    def count(self, part: str) -> int:
        return sum(1 for c in self.calls if c[0] == part)

    def steps(self) -> list:
        return [c for c in self.calls if c[0] == "denoise"]


class Replay:
    """Stand-in parts for the check of `make`. They run no model: they write down what the learner's make calls, with
    what and in what order, and give back numbers that tell the latents apart. The real parts, which make the
    picture, are everything_ai.stable_diffusion.Parts; these take the same calls, draw the same random numbers, and
    stop with the same error for a latent of the wrong shape."""

    steps = STEPS

    def __init__(self, prompt: str, negative: str, seed: int, name: str = "C.PARTS"):
        self.prompt, self.negative, self.seed, self.name = prompt, negative, seed, name
        self.log, self.outs, self.context, self.start = [], [], None, None

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return Replay(self.prompt, self.negative, self.seed, self.name)

    def _which(self, latent):
        """0 for the seed's starting noise, k for the latent the k-th step gave, None for any other."""
        torch = _torch()
        if not isinstance(latent, torch.Tensor) or tuple(latent.shape) != (1, CHANNELS, SIZE // FACTOR, SIZE // FACTOR):
            return None
        if self.start is None:
            self.start = torch.randn((1, CHANNELS, SIZE // FACTOR, SIZE // FACTOR),
                                     generator=torch.Generator().manual_seed(self.seed))
        if latent.dtype == self.start.dtype and torch.equal(latent, self.start):
            return 0
        for k, out in enumerate(self.outs):
            if latent.dtype == out.dtype and torch.equal(latent, out):
                return k + 1
        return None

    def encode(self, prompt, negative=""):
        torch = _torch()
        if (prompt, negative) == (self.prompt, self.negative):
            which = "right"
        elif (prompt, negative) == (self.negative, self.prompt) and self.negative != self.prompt:
            which = "swapped"
        elif prompt == self.prompt:
            which = "negative"
        else:
            which = "other"
        self.log.append(("encode", which))
        self.context = torch.zeros((2, 77, 768))
        return self.context

    def denoise(self, latent, step, context):
        torch = _torch()
        if not isinstance(latent, torch.Tensor):
            raise TypeError(f"the denoiser takes a latent, a tensor, not {type(latent).__name__}")
        if tuple(latent.shape) != (1, CHANNELS, SIZE // FACTOR, SIZE // FACTOR):
            raise ValueError(f"the denoiser takes a latent of 1 by 4 by 64 by 64 numbers, "
                             f"not {' by '.join(str(n) for n in latent.shape)}")
        if isinstance(step, bool) or not isinstance(step, int) or not 0 <= step < self.steps:
            raise IndexError(f"the denoiser has the steps 0 to {self.steps - 1}, not {step!r}")
        fed = self._which(latent)
        self.log.append(("denoise", step, fed, context is self.context and context is not None))
        if step < self.steps - 1:
            torch.randn(latent.shape)   # the real parts draw fresh noise here: the same random numbers
        out = torch.full((1, CHANNELS, SIZE // FACTOR, SIZE // FACTOR), 100.0 + len(self.outs))
        self.outs.append(out)
        return out

    def decode(self, latent):
        fed = self._which(latent)
        self.log.append(("decode", fed))
        return Made(tuple(self.log), fed)


def replay(prompt=PROMPT, negative=NEGATIVE, seed=SEED) -> Replay:
    return Replay(prompt, negative, seed)


PARTS = Replay(PROMPT, NEGATIVE, SEED)


def make(prompt, negative, seed, parts):
    """The course's make: the text encoder once, the starting noise of the seed, 4 steps of the denoiser, and the
    decoder once."""
    torch = _torch()
    context = parts.encode(prompt, negative)
    torch.manual_seed(seed)
    latent = torch.randn(latent_shape(SIZE, SIZE))
    for step in range(parts.steps):
        latent = parts.denoise(latent, step, context)
    return parts.decode(latent)


# ======== under the checks: what the learner's functions give ========================================================

PICTURE_SECONDS = 3   # what the learner's function gets for a picture

YOURS_TEXT = {
    "en": {
        "shape": {"title": "Your latent beside the picture",
                  "intro": "A picture of 768 by 512 pixels and the latent your `latent_shape(768, 512)` gives, drawn to the same scale: each side of the latent counts places, each side of the picture pixels.",
                  "picture": "picture 512 × 768 × 3", "latent": "latent {shape}",
                  "ok": "Your latent has {n} numbers, {k} times fewer than the {p} numbers of the picture.",
                  "off": "Your latent {shape} has {n} numbers; the course's, 1 × 4 × 64 × 96, has {c}.",
                  "none": "Your function did not give a shape of whole numbers for a picture of 768 by 512, so there is nothing to draw yet.",
                  "alt": "A large rectangle for the picture of 768 by 512 pixels, and beside it a small stack of rectangles for the latent {shape}."},
        "guide": {"title": "Your guidance on a line",
                  "intro": "The two guesses of the noise of the check, as points, and what your `guide` gives for guidance 0 to 4. The line runs from the guess for the negative prompt through the guess for the prompt.",
                  "negative": "negative prompt", "prompt": "prompt", "yours": "yours, guidance {g}",
                  "ok": "Your points lie on the line, at 0, 1, 2, 3 and 4 times the way from the negative prompt to the prompt: further from the negative prompt with each step of guidance.",
                  "off": "With guidance 2 your `guide` gives ({x}, {y}); the course's gives ({cx}, {cy}), twice the way from the negative prompt to the prompt.",
                  "none": "Your function did not give two numbers back for the guesses of the check, so there is nothing to draw yet.",
                  "alt": "A plane with the guess for the negative prompt at (0.2, −0.4), the guess for the prompt at (0.5, 0.1), and the points your guide gives for guidance 0 to 4."},
        "make": {"title": "The steps your make takes",
                 "intro": "Your `make` on the prompt of the course's run, with stand-in parts: each picture is from the course's run, at the place where your code calls that part with what the course's run had.",
                 "encode": "text encoder: {n}×", "decode": "decoder",
                 "step": "step {s}", "not_run": "not in the course's run",
                 "ok": "The text encoder once, the denoiser 4 times, each step from the latent the last one gave, and the decoder once: the course's run. On a processor with four cores that took {e} s, {d} s and {c} s.",
                 "start": "the starting noise, as the decoder draws it",
                 "noisy": "the latent after step {k}, still with noise",
                 "none": "Your function stopped before the decoder, so there is nothing to draw yet.",
                 "alt": "A row of the steps your make takes, each with the course's rough picture of that step, and the picture the decoder makes at the end."},
    },
    "nl": {
        "shape": {"title": "Je latent naast het beeld",
                  "intro": "Een beeld van 768 bij 512 pixels en de latent van je `latent_shape(768, 512)`, op dezelfde schaal getekend: elke zijde van de latent telt plaatsen, elke zijde van het beeld pixels.",
                  "picture": "beeld 512 × 768 × 3", "latent": "latent {shape}",
                  "ok": "Je latent heeft {n} getallen, {k} keer minder dan de {p} getallen van het beeld.",
                  "off": "Je latent {shape} heeft {n} getallen; de latent van de course, 1 × 4 × 64 × 96, heeft er {c}.",
                  "none": "Je functie gaf geen vorm van gehele getallen voor een beeld van 768 bij 512, en er valt nog niets te tekenen.",
                  "alt": "Een grote rechthoek voor het beeld van 768 bij 512 pixels, en ernaast een kleine stapel rechthoeken voor de latent {shape}."},
        "guide": {"title": "Je guidance op een lijn",
                  "intro": "De twee gokken van de ruis uit de check, als punten, en wat je `guide` geeft voor guidance 0 tot 4. De lijn loopt van de gok voor de negative prompt door de gok voor de prompt.",
                  "negative": "negative prompt", "prompt": "prompt", "yours": "jouw punt, guidance {g}",
                  "ok": "Je punten liggen op de lijn, op 0, 1, 2, 3 en 4 keer de afstand van de negative prompt naar de prompt: met elke stap guidance verder van de negative prompt.",
                  "off": "Met guidance 2 geeft je `guide` ({x}, {y}); de course geeft ({cx}, {cy}), twee keer de afstand van de negative prompt naar de prompt.",
                  "none": "Je functie gaf geen twee getallen terug voor de gokken uit de check, en er valt nog niets te tekenen.",
                  "alt": "Een vlak met de gok voor de negative prompt op (0,2, −0,4), de gok voor de prompt op (0,5, 0,1), en de punten van je guide voor guidance 0 tot 4."},
        "make": {"title": "De stappen van je make",
                 "intro": "Je `make` op de prompt van de run van de course, met vervangende delen: elk beeld komt uit de run van de course, op de plaats waar je code dat deel aanroept met wat de run van de course had.",
                 "encode": "text encoder: {n}×", "decode": "decoder",
                 "step": "stap {s}", "not_run": "niet in de run van de course",
                 "ok": "De text encoder één keer, de denoiser 4 keer, elke stap vanuit de latent van de vorige stap, en de decoder één keer: de run van de course. Op een processor met vier kernen duurde dat {e} s, {d} s en {c} s.",
                 "start": "de beginruis, zoals de decoder de beginruis tekent",
                 "noisy": "de latent na stap {k}, nog met ruis",
                 "none": "Je functie stopte voor de decoder, en er valt nog niets te tekenen.",
                 "alt": "Een rij met de stappen van je make, elk met het ruwe beeld van de stap uit de run van de course, en het beeld dat de decoder aan het eind maakt."},
    },
}


def _fn(seen):
    run_ = seen.mine
    if run_ is None:
        return None
    fn = run_.names.get(seen.exercise.function)
    return fn if callable(fn) else None


def _call(fn, *args):
    import contextlib
    import copy
    import io
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return check.with_time_limit(lambda: fn(*(copy.deepcopy(a) for a in args)), PICTURE_SECONDS)
    except Exception:   # noqa: BLE001   the check above says what went wrong
        return None


def _figure(w: dict, body: str, said: str, bad: bool) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + body + _note(said, _LOSS_UI if bad else _UI), alt=w["title"])


def _none(w: dict) -> str:
    return yours.figure(w["title"], _note(w["intro"]) + _note(w["none"], _LOSS_UI), alt=w["title"])


def as_shape(v):
    """v as a tuple of whole numbers, as `torch.randn` takes a shape, or None."""
    torch = _torch()
    if isinstance(v, torch.Size):
        v = tuple(v)
    if isinstance(v, (tuple, list)) and v and all(isinstance(n, int) and not isinstance(n, bool) for n in v):
        return tuple(v)
    return None


def same_shape(a, b) -> bool:
    x, y = as_shape(a), as_shape(b)
    return x is not None and x == y


def _show_shape(v):
    shape = as_shape(v)
    if shape is not None:
        return f"`{shape!r}`"
    out = check._as_value(v)
    return out if out.startswith("`") else f"`{out}`"


def shape_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["shape"]
    fn = _fn(seen)
    got = as_shape(_call(fn, 768, 512)) if fn is not None else None
    if got is None or any(n <= 0 or n > 4096 for n in got):
        return _none(w)
    want = latent_shape(768, 512)
    scale = 0.25   # svg pixels per pixel of the picture, and per place of the latent
    pw, ph = 768 * scale, 512 * scale
    h, wd = (got[-2], got[-1]) if len(got) >= 2 else (got[-1], 1)
    layers = min(got[-3], 8) if len(got) >= 3 else 1
    lw, lh = min(wd * scale, 110), min(h * scale, 110)
    x0, y0 = pw + 34, 18
    rects = "".join(f'<rect x="{x0 + 4 * k:.1f}" y="{y0 + 4 * (layers - 1 - k):.1f}" width="{lw:.1f}" height="{lh:.1f}" '
                    f'fill="var(--ea-page)" stroke="var(--ea-ink)" stroke-width="1"/>' for k in range(layers))
    n = 1
    for d in got:
        n *= d
    bad = got != want
    label = w["latent"].format(shape=_shape_text(got))
    svg = (f'<svg viewBox="0 0 {WIDTH} {ph + 46:.0f}" width="{WIDTH}" role="img" '
           f'aria-label="{html.escape(w["alt"].format(shape=_shape_text(got)))}" style="max-width:100%">'
           f'<rect x="1" y="18" width="{pw:.0f}" height="{ph:.0f}" fill="var(--ea-page)" stroke="var(--ea-ink-2)" '
           f'stroke-width="1"/>'
           f'<text x="1" y="12" font-size="11" font-family="var(--ea-font-ui)" fill="var(--ea-ink-2)">'
           f'{html.escape(w["picture"])}</text>'
           f'{rects}'
           f'<text x="{x0}" y="12" font-size="11" font-family="var(--ea-font-ui)" '
           f'fill="{"var(--ea-loss-text)" if bad else "var(--ea-ink-2)"}">{html.escape(label)}</text>'
           f'</svg>')
    if bad:
        said = w["off"].format(shape=_shape_text(got), n=number(n, lang), c=number(latent_numbers(768, 512), lang))
    else:
        said = w["ok"].format(n=number(n, lang), k=pixels(768, 512) // n, p=number(pixels(768, 512), lang))
    return _figure(w, svg, said, bad)


# exercise 2: the guesses of the check, and the plane of its picture
def _t(*xs):
    return _torch().tensor(xs)


class _Tensor:
    """A tensor of the check that names itself in a call, as `C.NEG`; made when the check first needs it."""

    def __init__(self, name: str, make):
        self.name, self.make = name, make

    def __repr__(self):
        return self.name

    def __deepcopy__(self, memo):
        return self.make()


NEG = _Tensor("C.NEG", lambda: _t(0.2, -0.4))
POS = _Tensor("C.POS", lambda: _t(0.5, 0.1))


def _big(seed: int):
    torch = _torch()
    return torch.randn((1, CHANNELS, 2, 2), generator=torch.Generator().manual_seed(seed))


NEG_4 = _Tensor("C.NEG_4", lambda: _big(1))
POS_4 = _Tensor("C.POS_4", lambda: _big(2))


def _pair(v):
    """v as two floats, from a tensor or a list of two numbers, or None."""
    torch = _torch()
    try:
        if isinstance(v, torch.Tensor) and v.numel() == 2:
            x, y = (float(a) for a in v.detach().flatten())
        elif isinstance(v, (list, tuple)) and len(v) == 2:
            x, y = float(v[0]), float(v[1])
        else:
            return None
    except (TypeError, ValueError):
        return None
    import math
    return (x, y) if math.isfinite(x) and math.isfinite(y) else None


def guide_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["guide"]
    fn = _fn(seen)
    if fn is None:
        return _none(w)
    neg, pos = (0.2, -0.4), (0.5, 0.1)
    got = [_pair(_call(fn, NEG, POS, float(g))) for g in range(5)]
    if any(p is None for p in got):
        return _none(w)
    want = [(neg[0] + g * (pos[0] - neg[0]), neg[1] + g * (pos[1] - neg[1])) for g in range(5)]
    bad = any(abs(a[0] - b[0]) > 1e-4 or abs(a[1] - b[1]) > 1e-4 for a, b in zip(got, want))
    xs = [p[0] for p in got + want] + [neg[0], pos[0]]
    ys = [p[1] for p in got + want] + [neg[1], pos[1]]
    lo_x, hi_x, lo_y, hi_y = min(xs) - 0.15, max(xs) + 0.15, min(ys) - 0.15, max(ys) + 0.15
    span = max(hi_x - lo_x, hi_y - lo_y)
    side = 230
    sx = lambda x: 20 + (x - lo_x) / span * side   # noqa: E731
    sy = lambda y: 20 + (hi_y - y) / span * side   # noqa: E731
    parts = [f'<line x1="{sx(want[0][0]):.1f}" y1="{sy(want[0][1]):.1f}" x2="{sx(want[4][0]):.1f}" '
             f'y2="{sy(want[4][1]):.1f}" stroke="var(--ea-line)" stroke-width="1.5"/>']
    for g, (x, y) in enumerate(want):
        parts.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="5" fill="none" stroke="var(--ea-ink-3)" '
                     f'stroke-width="1"/>')
    for g, (x, y) in enumerate(got):
        parts.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="3.5" fill="var(--ea-pred)"/>'
                     f'<text x="{sx(x) + 7:.1f}" y="{sy(y) + 4:.1f}" font-size="11" font-family="var(--ea-font-ui)" '
                     f'fill="var(--ea-ink-2)">{g}</text>')
    for (x, y), label in ((neg, w["negative"]), (pos, w["prompt"])):
        parts.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="4.5" fill="var(--ea-ink)"/>'
                     f'<text x="{sx(x) - 8:.1f}" y="{sy(y) + 16:.1f}" font-size="11" font-family="var(--ea-font-ui)" '
                     f'fill="var(--ea-ink)" text-anchor="end">{html.escape(label)}</text>')
    svg = (f'<svg viewBox="0 0 {WIDTH} {side + 40}" width="{WIDTH}" role="img" aria-label="{html.escape(w["alt"])}" '
           f'style="max-width:100%">{"".join(parts)}</svg>')
    if bad:
        said = w["off"].format(x=number(got[2][0], lang, 2), y=number(got[2][1], lang, 2),
                               cx=number(want[2][0], lang, 2), cy=number(want[2][1], lang, 2))
    else:
        said = w["ok"]
    return _figure(w, svg, said, bad)


def make_picture(seen) -> str:
    lang = _lang(seen.lang)
    w = YOURS_TEXT[lang]["make"]
    fn = _fn(seen)
    got = _call(fn, C_PROMPT, NEGATIVE, SEED, PARTS) if fn is not None else None
    if not isinstance(got, Made):
        return _none(w)
    want = make(PROMPT, NEGATIVE, SEED, replay())
    steps = got.steps()
    cells = []
    good = True   # so far, every call is the course's run
    for j, (_, step, fed, ctx) in enumerate(steps[:6]):
        good = good and step == j and fed == j and ctx and got.count("encode") >= 1
        pic = _img(f"guess-{j + 1}.jpg", w["step"].format(s=step), 72) if good and j < STEPS else _empty(w["not_run"], 72)
        cells.append(f'<div>{pic}<div style="{_CODE};margin-top:2px">{html.escape(w["step"].format(s=step))}</div></div>')
    ok = got == want
    fed = got.decoded
    if ok:
        final, cap = _img("picture.jpg", PROMPT, 150), w["decode"]
    elif fed == 0:
        final, cap = _img("decoded-0.jpg", w["start"], 150), w["start"]
    elif isinstance(fed, int) and fed < STEPS and good and len(steps) >= fed:
        final, cap = _img(f"decoded-{fed}.jpg", w["noisy"].format(k=fed), 150), w["noisy"].format(k=fed)
    else:
        final, cap = _empty(w["not_run"], 150), w["decode"]
    head = f'<div style="{_SMALL};margin-bottom:4px">{html.escape(w["encode"].format(n=got.count("encode")))}</div>'
    body = (f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px">{head}'
            f'<div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px">{"".join(cells)}</div>'
            f'<div>{final}<div style="{_SMALL};margin-top:3px">{html.escape(cap)}</div></div></div>')
    if ok:
        said = w["ok"].format(e=number(seconds("encode")[0], lang, 2), d=number(sum(seconds("denoise")), lang, 1),
                              c=number(seconds("decode")[0], lang, 1))
    else:
        said = _what_is_off(got, lang)
    return _figure(w, body, said, not ok)


# ======== exercise 3: what is off in a run =============================================================================

OFF_TEXT = {
    "en": {
        "no-steps": "Your make decodes without a single step of the denoiser, so the picture is the starting noise. Where is the loop over `range(parts.steps)`?",
        "swapped": "Your make gives the text encoder the negative prompt first. `parts.encode(prompt, negative)` takes the prompt first.",
        "no-negative": "Your make gives the text encoder only the prompt, so the negative prompt does nothing. `parts.encode` takes the negative prompt too.",
        "encode-again": "Your make runs the text encoder {n} times. The prompt does not change between the steps, so once, before the loop, is enough.",
        "decode-again": "Your make runs the decoder {n} times, and the decoder is the slowest part after the denoiser. Once, after the loop, is enough.",
        "order": "The denoiser's steps came in the order {steps}. They go from step 0, at the most noise, to step 3: `range(parts.steps)` gives them in that order.",
        "not-fed": "A step of the denoiser did not get the latent the step before gave back. Does each step write its result back into `latent`?",
        "no-seed": "The starting noise is not the noise of the seed. Does `torch.manual_seed(seed)` come before `torch.randn`, with the shape of `latent_shape(512, 512)`?",
        "context": "A step of the denoiser did not get the vectors of the text encoder. Pass `context`, what `parts.encode` gave back.",
        "last": "The decoder did not get the latent the last step gave back. What goes into `parts.decode`?",
        "other": "Your make does not call the parts the way the course's run does.",
    },
    "nl": {
        "no-steps": "Je make decodeert zonder één stap van de denoiser, en het beeld is de beginruis. Waar is de loop over `range(parts.steps)`?",
        "swapped": "Je make geeft de text encoder eerst de negative prompt. `parts.encode(prompt, negative)` krijgt eerst de prompt.",
        "no-negative": "Je make geeft de text encoder alleen de prompt, en de negative prompt doet niets. `parts.encode` krijgt ook de negative prompt.",
        "encode-again": "Je make draait de text encoder {n} keer. De prompt verandert niet tussen de stappen: één keer, voor de loop, is genoeg.",
        "decode-again": "Je make draait de decoder {n} keer, en na de denoiser is de decoder het traagste deel. Na de loop is één keer genoeg.",
        "order": "De stappen van de denoiser kwamen in de volgorde {steps}. De stappen gaan van stap 0, bij de meeste ruis, naar stap 3: `range(parts.steps)` geeft de stappen in deze volgorde.",
        "not-fed": "Een stap van de denoiser kreeg niet de latent van de vorige stap. Schrijft elke stap de uitkomst terug in `latent`?",
        "no-seed": "De beginruis is niet de ruis van de seed. Komt `torch.manual_seed(seed)` voor `torch.randn`, met de vorm van `latent_shape(512, 512)`?",
        "context": "Een stap van de denoiser kreeg niet de vectoren van de text encoder. Geef `context` mee, wat `parts.encode` teruggaf.",
        "last": "De decoder kreeg niet de latent van de laatste stap. Wat gaat er in `parts.decode`?",
        "other": "Je make roept de delen anders aan dan de run van de course.",
    },
}


def what_is_off(got) -> str | None:
    """The first thing in which a run of the stand-in parts differs from the course's run, as a key of OFF_TEXT, or
    None for the course's run itself. Its first case, the visible one, decides."""
    if not isinstance(got, Made):
        return None
    steps = got.steps()
    encodes = [c[1] for c in got.calls if c[0] == "encode"]
    if not steps:
        return "no-steps"
    if "swapped" in encodes:
        return "swapped"
    if "negative" in encodes:
        return "no-negative"
    if len(encodes) > 1:
        return "encode-again"
    if got.count("decode") > 1:
        return "decode-again"
    if [s[1] for s in steps] != list(range(STEPS)):
        return "order"
    if steps[0][2] is None:
        return "no-seed"
    if any(s[2] != j for j, s in enumerate(steps)):
        return "not-fed"
    if not all(s[3] for s in steps):
        return "context"
    if got.decoded != len(steps):
        return "last"
    if "other" in encodes:
        return "other"
    return None


def _what_is_off(got, lang: str) -> str:
    key = what_is_off(got) or "other"
    steps = ", ".join(str(s[1]) for s in got.steps())
    return OFF_TEXT[lang][key].format(n=max(got.count("encode"), got.count("decode")), steps=steps)


def _off_is(key: str):
    return lambda got, text: what_is_off(got) == key


def _show_made(v):
    """What a make gave back: a picture after its calls, a tensor by its shape, anything else as Python shows it."""
    torch = _torch()
    if isinstance(v, Made):
        steps = ", ".join(str(s[1]) for s in v.steps()) or "-"
        e, d = v.count("encode"), v.count("decode")
        return {"en": f"a picture after the text encoder {e}×, the denoiser at the steps {steps}, and the decoder {d}×",
                "nl": f"een beeld na de text encoder {e}×, de denoiser bij de stappen {steps}, en de decoder {d}×"}
    if isinstance(v, torch.Tensor):
        return {"en": f"a tensor of the shape {_shape_text(v.shape)}", "nl": f"een tensor met de vorm {_shape_text(v.shape)}"}
    out = check._as_value(v)
    return out if out.startswith("`") else f"`{out}`"


def _is_tensor(got, text) -> bool:
    return isinstance(got, _torch().Tensor)


def _floats(got, text) -> bool:
    return (isinstance(got, (tuple, list)) and len(got) == 4 and any(isinstance(n, float) for n in got)
            and as_shape([int(n) for n in got if isinstance(n, (int, float))]) is not None)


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


# exercise 1: latent_shape
_S_HEAD = ("def latent_shape(width, height):\n"
           "    channels = 4   # numbers at each place of the latent\n"
           "    factor = 8     # one place stands for 8 by 8 pixels\n")


def _s(back: str) -> str:
    return _S_HEAD + f"    return {back}\n"


_S_START = _s("...")
_S = _s("(1, channels, height // factor, width // factor)")
_S_SWAPPED = _s("(1, channels, width // factor, height // factor)")
_S_THREE = _s("(1, 3, height // factor, width // factor)")
_S_FOUR = _s("(1, channels, height // 4, width // 4)")
_S_NO_BATCH = _s("(channels, height // factor, width // factor)")
_S_PIXELS = _s("(1, 3, height, width)")

# exercise 2: guide
_G_HEAD = "def guide(noise_negative, noise_prompt, guidance):\n"


def _g(difference: str, back: str) -> str:
    return (_G_HEAD + "    # from the guess for the negative prompt to the guess for the prompt\n"
            + f"    difference = {difference}\n    return {back}\n")


_G_START = _g("...", "...")
_G = _g("noise_prompt - noise_negative", "noise_negative + guidance * difference")
_G_TOWARD = _g("noise_negative - noise_prompt", "noise_prompt + guidance * difference")
_G_FAR = _g("noise_prompt - noise_negative", "noise_prompt + guidance * difference")
_G_TIMES = _g("noise_prompt - noise_negative", "guidance * noise_prompt")
_G_NO_START = _g("noise_prompt - noise_negative", "guidance * difference")
_G_MEAN = _g("noise_prompt - noise_negative", "(noise_negative + noise_prompt) / 2")

# exercise 3: make
_M_HEAD = "import torch\n\n\ndef make(prompt, negative, seed, parts):\n"


def _m(context: str, noise: str, step: str, back: str, seed: str = "    torch.manual_seed(seed)\n",
       loop: str = "    for step in range(parts.steps):\n") -> str:
    return (_M_HEAD + f"    context = {context}   # 1. the text encoder\n" + seed
            + f"    latent = {noise}   # 2. the starting noise\n" + loop
            + f"        latent = {step}   # 3. a step of the denoiser\n" + f"    return {back}   # 4. the decoder\n")


_M_START = _m("...", "...", "...", "...")
_M_ENC, _M_NOISE = "parts.encode(prompt, negative)", "torch.randn(latent_shape(512, 512))"
_M_STEP, _M_BACK = "parts.denoise(latent, step, context)", "parts.decode(latent)"
_M = _m(_M_ENC, _M_NOISE, _M_STEP, _M_BACK)
_M_NO_SEED = _m(_M_ENC, _M_NOISE, _M_STEP, _M_BACK, seed="")
_M_LATENT = _m(_M_ENC, _M_NOISE, _M_STEP, "latent")
_M_SWAPPED = _m("parts.encode(negative, prompt)", _M_NOISE, _M_STEP, _M_BACK)
_M_NO_NEGATIVE = _m("parts.encode(prompt)", _M_NOISE, _M_STEP, _M_BACK)
_M_PIXELS = _m(_M_ENC, "torch.randn((1, 4, 512, 512))", _M_STEP, _M_BACK)
_M_REVERSED = _m(_M_ENC, _M_NOISE, _M_STEP, _M_BACK, loop="    for step in reversed(range(parts.steps)):\n")
_M_ONE_TO_FOUR = _m(_M_ENC, _M_NOISE, _M_STEP, _M_BACK, loop="    for step in range(1, parts.steps + 1):\n")
_M_NOT_FED = (_M_HEAD + f"    context = {_M_ENC}   # 1. the text encoder\n    torch.manual_seed(seed)\n"
              f"    latent = {_M_NOISE}   # 2. the starting noise\n    for step in range(parts.steps):\n"
              f"        new = parts.denoise(latent, step, context)   # 3. a step of the denoiser\n"
              f"    return parts.decode(new)   # 4. the decoder\n")
_M_ENCODE_AGAIN = (_M_HEAD + "    torch.manual_seed(seed)\n"
                   f"    latent = {_M_NOISE}   # 2. the starting noise\n    for step in range(parts.steps):\n"
                   f"        context = {_M_ENC}   # 1. the text encoder\n"
                   f"        latent = {_M_STEP}   # 3. a step of the denoiser\n    return {_M_BACK}   # 4. the decoder\n")
_M_DECODE_AGAIN = (_M_HEAD + f"    context = {_M_ENC}   # 1. the text encoder\n    torch.manual_seed(seed)\n"
                   f"    latent = {_M_NOISE}   # 2. the starting noise\n    for step in range(parts.steps):\n"
                   f"        latent = {_M_STEP}   # 3. a step of the denoiser\n"
                   f"        picture = {_M_BACK}   # 4. the decoder\n    return picture\n")
_M_NO_LOOP = (_M_HEAD + f"    context = {_M_ENC}   # 1. the text encoder\n    torch.manual_seed(seed)\n"
              f"    latent = {_M_NOISE}   # 2. the starting noise\n    return {_M_BACK}   # 4. the decoder\n")


def _shape_error(e) -> bool:
    return "the denoiser takes a latent of 1 by 4 by 64 by 64" in str(e)


def _step_error(e) -> bool:
    return "the denoiser has the steps 0 to" in str(e)


EXERCISES = {
    "shape": FunctionBox(
        name="shape",
        function="latent_shape",
        start=_S_START,
        solution=_S,
        visible=[(768, 512)],
        hidden=[(512, 512), (512, 768), (640, 384), (1024, 1024), (256, 256)],
        compare=same_shape,
        show=_show_shape,
        first=[_DOTS],
        picture=shape_picture,
        mistakes=[
            Mistake("swapped", wrong=_S_SWAPPED,
                    en="`{call}` gives {got}, and it should give {want}: the height and the width are swapped. A tensor "
                       "of PyTorch holds a picture as rows, then columns: the height comes first.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: de hoogte en de breedte zijn omgedraaid. Een "
                       "tensor van PyTorch bewaart een beeld als rijen en daarbinnen kolommen: de hoogte komt eerst."),
            Mistake("three", wrong=_S_THREE,
                    en="`{call}` gives {got}, and it should give {want}. 3 is the number of colors of a pixel; the latent "
                       "has its own number of channels. Which name holds it?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. 3 is het aantal kleuren van een pixel; de latent "
                       "heeft een eigen aantal kanalen. Welke naam bewaart dat aantal?"),
            Mistake("four", wrong=_S_FOUR,
                    en="`{call}` gives {got}, and it should give {want}: one place of the latent stands for 8 by 8 "
                       "pixels, not 4 by 4. Which name holds the 8?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: één plaats van de latent staat voor 8 bij 8 "
                       "pixels, niet 4 bij 4. Welke naam bewaart de 8?"),
            Mistake("no-batch", wrong=_S_NO_BATCH,
                    en="`{call}` gives {got}, and it should give {want}. The denoiser takes a batch of latents, as a "
                       "network in PyTorch takes a batch of examples: one picture is a batch of 1, in front.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn. De denoiser krijgt een batch latents, zoals een "
                       "netwerk in PyTorch een batch voorbeelden krijgt: één beeld is een batch van 1, vooraan."),
            Mistake("pixels", wrong=_S_PIXELS,
                    en="`{call}` gives {got}, the shape of the picture itself, and it should give {want}: the latent is "
                       "8 times smaller on each side, with 4 channels.",
                    nl="`{call}` geeft {got}, de vorm van het beeld zelf, en het moet {want} zijn: de latent is aan elke "
                       "kant 8 keer kleiner, met 4 kanalen."),
            Mistake("floats", matches=_floats,
                    en="`{call}` gives {got}, and it should give {want}: `/` gives a float such as `64.0`, and "
                       "`torch.randn` takes only whole numbers for a shape. `//` divides into a whole number.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `/` geeft een float zoals `64.0`, en "
                       "`torch.randn` neemt alleen gehele getallen voor een vorm. `//` deelt tot een geheel getal."),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the `...` after `return` with the shape of the latent: 1, the channels, the height divided by the factor, and the width divided by the factor.",
                      "nl": "Vervang de `...` na `return` door de vorm van de latent: 1, de kanalen, de hoogte gedeeld door de factor, en de breedte gedeeld door de factor."},
            "arguments": {"en": "The check calls `{call}`, with a width and a height, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(width, height)`?",
                          "nl": "De check roept `{call}` aan, met een breedte en een hoogte, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(width, height)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is the shape 1, `channels`, the height and then the width, each side divided with `//` by `factor`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is de vorm 1, `channels`, de hoogte en dan de breedte, elke kant met `//` gedeeld door `factor`?"},
            "almost": {"en": "Right for 768 by 512. But `{call}` gives {got}, and it should give {want}. Does your function use the `width` and `height` it gets?",
                       "nl": "Goed voor 768 bij 512. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `width` en `height`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return` and the shape?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return` en de vorm?"},
            "correct": {"en": "Right in all {n} cases. For 512 by 512 the latent is 1 × 4 × 64 × 64: 16,384 numbers, 48 times fewer than the 786,432 of the picture. In the picture: your latent beside the picture of 768 by 512.",
                        "nl": "Goed in alle {n} gevallen. Voor 512 bij 512 is de latent 1 × 4 × 64 × 64: 16.384 getallen, 48 keer minder dan de 786.432 van het beeld. In de afbeelding: je latent naast het beeld van 768 bij 512."},
        },
    ),
    "guide": FunctionBox(
        name="guide",
        function="guide",
        start=_G_START,
        solution=_G,
        visible=[(NEG, POS, 2.0)],
        hidden=[(NEG, POS, 1.0), (NEG, POS, 0.0), (POS, NEG, 3.0), (NEG_4, POS_4, 7.5)],
        first=[_DOTS],
        picture=guide_picture,
        mistakes=[
            Mistake("toward", wrong=_G_TOWARD,
                    en="`{call}` gives {got}, and it should give {want}: your guess moves toward the negative prompt "
                       "instead of away from it. Which guess should the step start from?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je gok gaat naar de negative prompt toe in plaats "
                       "van ervandaan. Vanuit welke gok moet de stap beginnen?"),
            Mistake("too-far", wrong=_G_FAR,
                    en="`{call}` gives {got}, and it should give {want}: your step starts at the guess for the prompt, "
                       "so it lands one step too far. With guidance 1 the result should be the guess for the prompt "
                       "itself. Where does the step start?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je stap begint bij de gok voor de prompt, en komt "
                       "een stap te ver uit. Met guidance 1 moet de uitkomst de gok voor de prompt zelf zijn. Waar begint "
                       "de stap?"),
            Mistake("times-prompt", wrong=_G_TIMES,
                    en="`{call}` gives {got}, and it should give {want}: your function makes the guess for the prompt "
                       "bigger, and the negative prompt plays no part. What is `difference` for?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: je functie maakt de gok voor de prompt groter, en "
                       "de negative prompt doet niet mee. Waar dient `difference` voor?"),
            Mistake("no-start", wrong=_G_NO_START,
                    en="`{call}` gives {got}, and it should give {want}: `guidance * difference` is how far to go, but "
                       "from where? Add the guess it starts from.",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: `guidance * difference` zegt hoe ver, maar vanaf "
                       "waar? Tel de gok erbij op waar de stap begint."),
            Mistake("mean", wrong=_G_MEAN,
                    en="`{call}` gives {got}, and it should give {want}: the mean of the two guesses lies halfway, "
                       "whatever the guidance. How does `guidance` come in?",
                    nl="`{call}` geeft {got}, en het moet {want} zijn: het gemiddelde van de twee gokken ligt halverwege, "
                       "wat de guidance ook is. Hoe doet `guidance` mee?"),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the two `...`: `difference` goes from the guess for the negative prompt to the guess for the prompt, and the result starts at the guess for the negative prompt and goes `guidance` times `difference` further.",
                      "nl": "Vervang de twee `...`: `difference` gaat van de gok voor de negative prompt naar de gok voor de prompt, en de uitkomst begint bij de gok voor de negative prompt en gaat `guidance` keer `difference` verder."},
            "arguments": {"en": "The check calls `{call}`, with two guesses and a guidance, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(noise_negative, noise_prompt, guidance)`?",
                          "nl": "De check roept `{call}` aan, met twee gokken en een guidance, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(noise_negative, noise_prompt, guidance)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Is `difference` the guess for the prompt minus the guess for the negative prompt, and does the result start at `noise_negative`?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Is `difference` de gok voor de prompt min de gok voor de negative prompt, en begint de uitkomst bij `noise_negative`?"},
            "almost": {"en": "Right for guidance 2. But `{call}` gives {got}, and it should give {want}. Does your function use the `guidance` it gets?",
                       "nl": "Goed voor guidance 2. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je functie de meegegeven `guidance`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return`?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return`?"},
            "correct": {"en": "Right in all {n} cases. With guidance 1 the result is the guess for the prompt, and with guidance 0 the guess for the negative prompt. In the picture: what your `guide` gives for guidance 0 to 4.",
                        "nl": "Goed in alle {n} gevallen. Met guidance 1 is de uitkomst de gok voor de prompt, en met guidance 0 de gok voor de negative prompt. In de afbeelding: wat je `guide` geeft voor guidance 0 tot 4."},
        },
    ),
    "make": FunctionBox(
        name="make",
        function="make",
        start=_M_START,
        solution=_M,
        names={"latent_shape": latent_shape},
        visible=[(C_PROMPT, NEGATIVE, SEED, PARTS)],
        hidden=[(C_HARBOR, HARBOR_NEGATIVE, 0, Replay(HARBOR, HARBOR_NEGATIVE, 0)),
                (C_PROMPT, NEGATIVE, 3, Replay(PROMPT, NEGATIVE, 3)),
                (C_HARBOR, NEGATIVE, 42, Replay(HARBOR, NEGATIVE, 42))],
        compare=lambda got, want: isinstance(got, Made) and got == want,
        show=_show_made,
        first=[_DOTS],
        picture=make_picture,
        mistakes=[
            Mistake("pixels", error=_shape_error,
                    en="The denoiser stops: it takes a latent of 1 by 4 by 64 by 64 numbers, not a picture of 512 by "
                       "512 pixels. `latent_shape(512, 512)` gives the shape.",
                    nl="De denoiser stopt: de denoiser neemt een latent van 1 bij 4 bij 64 bij 64 getallen, geen beeld "
                       "van 512 bij 512 pixels. `latent_shape(512, 512)` geeft de vorm."),
            Mistake("steps-range", error=_step_error,
                    en="The denoiser stops: its steps are 0 to 3, and your loop asked for another. "
                       "`range(parts.steps)` gives 0, 1, 2 and 3.",
                    nl="De denoiser stopt: de stappen lopen van 0 tot 3, en je loop vroeg om een andere. "
                       "`range(parts.steps)` geeft 0, 1, 2 en 3."),
            Mistake("latent-back", matches=_is_tensor,
                    en="`{call}` gives {got}: the latent, not the picture. The decoder turns the latent into pixels: "
                       "what does the last line give back?",
                    nl="`{call}` geeft {got}: de latent, niet het beeld. De decoder maakt van de latent pixels: wat geeft "
                       "de laatste regel terug?"),
            *[Mistake(key, matches=_off_is(key), en=OFF_TEXT["en"][key], nl=OFF_TEXT["nl"][key])
              for key in ("no-steps", "swapped", "no-negative", "no-seed", "not-fed", "context", "last")],
            Mistake("order", matches=_off_is("order"),
                    en="`{call}` gives {got}. The steps of the denoiser go from step 0, at the most noise, to step 3: "
                       "`range(parts.steps)` gives them in that order.",
                    nl="`{call}` geeft {got}. De stappen van de denoiser gaan van stap 0, bij de meeste ruis, naar stap "
                       "3: `range(parts.steps)` geeft de stappen in deze volgorde."),
            Mistake("encode-again", matches=_off_is("encode-again"),
                    en=OFF_TEXT["en"]["encode-again"].replace("{n}", "4"), nl=OFF_TEXT["nl"]["encode-again"].replace("{n}", "4")),
            Mistake("decode-again", matches=_off_is("decode-again"),
                    en=OFF_TEXT["en"]["decode-again"].replace("{n}", "4"), nl=OFF_TEXT["nl"]["decode-again"].replace("{n}", "4")),
        ],
        texts=_SAME_TEXTS | {
            "empty": {"en": "Replace the four `...`: the text encoder with `parts.encode`, the starting noise with `torch.randn`, a step with `parts.denoise`, and the picture with `parts.decode`.",
                      "nl": "Vervang de vier `...`: de text encoder met `parts.encode`, de beginruis met `torch.randn`, een stap met `parts.denoise`, en het beeld met `parts.decode`."},
            "arguments": {"en": "The check calls `{call}`, with a prompt, a negative prompt, a seed and the parts, and the `def` line of your function has a different number of names between its parentheses. Can you keep `(prompt, negative, seed, parts)`?",
                          "nl": "De check roept `{call}` aan, met een prompt, een negative prompt, een seed en de delen, en de `def`-regel van je functie heeft een ander aantal namen tussen de haakjes. Kun je `(prompt, negative, seed, parts)` houden?"},
            "wrong": {"en": "`{call}` gives {got}, and it should give {want}. Does your make run the text encoder once, the denoiser at each step from the latent the step before gave, and the decoder once?",
                      "nl": "`{call}` geeft {got}, en het moet {want} zijn. Draait je make de text encoder één keer, de denoiser bij elke stap vanuit de latent van de vorige stap, en de decoder één keer?"},
            "almost": {"en": "Right for the lighthouse. But `{call}` gives {got}, and it should give {want}. Does your make use the `prompt`, `negative` and `seed` it gets?",
                       "nl": "Goed voor de vuurtoren. Maar `{call}` geeft {got}, en het moet {want} zijn. Gebruikt je make de meegegeven `prompt`, `negative` en `seed`?"},
            "no_return": {"en": "With `{call}`, your function gives nothing back. Does it still end with `return` and the decoder's picture?",
                          "nl": "Met `{call}` geeft je functie niets terug. Eindigt je functie nog met `return` en het beeld van de decoder?"},
            "correct": {"en": "Right in all {n} cases: your make calls the three parts as the course's run does, and with the real parts it makes the lighthouse of the slider. In the picture: the steps your make takes.",
                        "nl": "Goed in alle {n} gevallen: je make roept de drie delen aan zoals de run van de course, en met de echte delen maakt je make de vuurtoren van de schuif. In de afbeelding: de stappen van je make."},
        },
    ),
}

# The lesson is done when these are correct. "recaption" is the choice question at the end.
REQUIRED = ["shape", "guide", "make", "recaption"]

# What the tests feed each check, and what it must say: (exercise, what the learner typed, state, known mistake).
CASES = [
    ("shape", _S_START, "empty", None),
    ("shape", "", "empty", None),
    ("shape", _S, "correct", None),
    ("shape", _s("(1, 4, height // 8, width // 8)"), "correct", None),
    ("shape", _s("[1, channels, height // factor, width // factor]"), "correct", None),
    ("shape", _s("(1, channels, int(height / factor), int(width / factor))"), "correct", None),
    ("shape", _S_SWAPPED, "wrong", "swapped"),
    ("shape", _S_THREE, "wrong", "three"),
    ("shape", _S_FOUR, "wrong", "four"),
    ("shape", _S_NO_BATCH, "wrong", "no-batch"),
    ("shape", _S_PIXELS, "wrong", "pixels"),
    ("shape", _s("(1, channels, height / factor, width / factor)"), "wrong", "floats"),
    ("shape", _s("(1, channels, 64, 96)"), "almost", None),
    ("shape", _s("(1, channels, height // factr, width // factor)"), "error", None),
    ("shape", _S.replace("def latent_shape(width, height):", "def latent_shape(width):"), "error", "arguments"),
    ("shape", _S.replace("    return (1, channels, height // factor, width // factor)\n", ""), "wrong", "no-return"),
    ("shape", _S.replace("    return (1, channels, height // factor, width // factor)\n",
                         "    print((1, channels, height // factor, width // factor))\n"), "wrong", "prints"),
    ("shape", _s("..."), "empty", None),
    ("shape", "x = 1\n", "wrong", "no-function"),
    ("guide", _G_START, "empty", None),
    ("guide", "", "empty", None),
    ("guide", _G, "correct", None),
    ("guide", _g("noise_prompt - noise_negative", "(1 - guidance) * noise_negative + guidance * noise_prompt"), "correct", None),
    ("guide", _g("noise_prompt - noise_negative", "noise_prompt + (guidance - 1) * difference"), "correct", None),
    ("guide", _G_TOWARD, "wrong", "toward"),
    ("guide", _G_FAR, "wrong", "too-far"),
    ("guide", _G_TIMES, "wrong", "times-prompt"),
    ("guide", _G_NO_START, "wrong", "no-start"),
    ("guide", _G_MEAN, "wrong", "mean"),
    ("guide", _g("noise_prompt - noise_negative", "noise_negative + 2 * difference"), "almost", None),
    ("guide", _g("noise_prompt - noise_negativ", "noise_negative + guidance * difference"), "error", None),
    ("guide", _G.replace("def guide(noise_negative, noise_prompt, guidance):", "def guide(noise_negative, noise_prompt):"),
     "error", "arguments"),
    ("guide", _G.replace("    return noise_negative + guidance * difference\n", ""), "wrong", "no-return"),
    ("guide", _g("noise_prompt - noise_negative", "..."), "wrong", "dots-left"),
    ("guide", "x = 1\n", "wrong", "no-function"),
    ("make", _M_START, "empty", None),
    ("make", "", "empty", None),
    ("make", _M, "correct", None),
    ("make", _m(_M_ENC, "torch.randn((1, 4, 64, 64))", _M_STEP, _M_BACK), "correct", None),
    ("make", _m("parts.encode(prompt, negative=negative)", "torch.randn(1, 4, 64, 64)", "parts.denoise(latent, step, context)",
                _M_BACK), "correct", None),
    ("make", _M_NO_SEED, "wrong", "no-seed"),
    ("make", _M_LATENT, "wrong", "latent-back"),
    ("make", _M_SWAPPED, "wrong", "swapped"),
    ("make", _M_NO_NEGATIVE, "wrong", "no-negative"),
    ("make", _M_PIXELS, "error", "pixels"),
    ("make", _M_REVERSED, "wrong", "order"),
    ("make", _M_ONE_TO_FOUR, "error", "steps-range"),
    ("make", _M_NOT_FED, "wrong", "not-fed"),
    ("make", _M_ENCODE_AGAIN, "wrong", "encode-again"),
    ("make", _M_DECODE_AGAIN, "wrong", "decode-again"),
    ("make", _M_NO_LOOP, "wrong", "no-steps"),
    ("make", _m(_M_ENC, _M_NOISE, "parts.denoise(latent, step, prompt)", _M_BACK), "wrong", "context"),
    ("make", _m(_M_ENC, _M_NOISE, _M_STEP, "parts.decode(torch.randn(latent_shape(512, 512)))"), "wrong", "last"),
    ("make", _m(_M_ENC, _M_NOISE, _M_STEP, _M_BACK, seed="    torch.manual_seed(0)\n"), "wrong", "no-seed"),
    ("make", _m(_M_ENC, _M_NOISE, _M_STEP, "parts.decod(latent)"), "error", None),
    ("make", _M.replace("def make(prompt, negative, seed, parts):", "def make(prompt, seed, parts):"), "error", "arguments"),
    ("make", _M.replace(f"    return {_M_BACK}   # 4. the decoder\n", ""), "wrong", "no-return"),
    ("make", _m(_M_ENC, _M_NOISE, _M_STEP, "..."), "wrong", "dots-left"),
    ("make", "x = 1\n", "wrong", "no-function"),
]


# ======== the demo =====================================================================================================

DEMO_TEXT = {
    "en": {
        "title": "Your picture",
        "loading": "Loading Stable Diffusion 1.5 …",
        "encode": "text encoder: {s} s",
        "step": "denoiser, step {k}: {s} s",
        "decode": "decoder: {s} s",
        "busy": "{part} …",
        "sum": "Together {t} seconds: the text encoder {e}, the denoiser {d} for {n} steps, the decoder {c}.",
        "load": "Loading Stable Diffusion 1.5 stops with an error. Close other programs and press the button again; if it happens again, report it on GitHub.",
        "memory": "The memory of your device is full. Close other programs, and press the button again.",
        "error": "Your `make` stops with an error with the real parts: {why}. Does it still pass its check?",
        "no_picture": "Your `make` did not give back a picture. Does it still pass its check?",
        "alt": "The rough picture of each step of the denoiser, and the decoder's picture at the end.",
    },
    "nl": {
        "title": "Jouw beeld",
        "loading": "Stable Diffusion 1.5 laden …",
        "encode": "text encoder: {s} s",
        "step": "denoiser, stap {k}: {s} s",
        "decode": "decoder: {s} s",
        "busy": "{part} …",
        "sum": "Samen {t} seconden: de text encoder {e}, de denoiser {d} voor {n} stappen, de decoder {c}.",
        "load": "Het laden van Stable Diffusion 1.5 stopt met een fout. Sluit andere programma's en druk opnieuw op de knop; gebeurt het weer, meld het dan op GitHub.",
        "memory": "Het geheugen van je apparaat is vol. Sluit andere programma's, en druk opnieuw op de knop.",
        "error": "Je `make` stopt met een fout bij de echte delen: {why}. Slaagt je `make` nog voor de check?",
        "no_picture": "Je `make` gaf geen beeld terug. Slaagt je `make` nog voor de check?",
        "alt": "Het ruwe beeld van elke stap van de denoiser, en het beeld van de decoder aan het eind.",
    },
}


def learner_function(text: str, name: str):
    """The learner's function `name` from the box of its exercise, with the names the box knows, or None."""
    box = {"latent_shape": "shape", "guide": "guide", "make": "make"}[name]
    run_ = check.run_code(text, dict(EXERCISES[box].names))
    fn = run_.names.get(name) if run_.error is None else None
    return fn if callable(fn) else None


def demo(make_fn, mix_fn, prompt: str, negative: str, seed: int, show, lang: str) -> str:
    """The lesson's demo: `make_fn` (the learner's make, or the course's) with the real parts of Stable Diffusion, and
    `mix_fn` (the learner's guide, or the course's) for guidance. `show(html)` hears after every part what it took,
    with TAESD's rough picture after each step. The picture with the seconds of every part, or what went wrong."""
    from everything_ai.chat import memory_full
    lang = _lang(lang)
    w = DEMO_TEXT[lang]
    show(f'<p><em>{html.escape(w["loading"])}</em></p>')
    try:
        model = imagegen.loaded()
    except Exception as e:   # noqa: BLE001
        return f'<p><em>{html.escape(w["memory" if memory_full(e) else "load"])}</em></p>'
    from everything_ai import stable_diffusion
    lines, thumbs, times = [], [], {"encode": 0.0, "denoise": [], "decode": 0.0}

    def drawn(final: str = "") -> str:
        rows = "".join(f'<div style="{_SMALL}">{html.escape(x)}</div>' for x in lines)
        row = f'<div style="display:flex;gap:6px;flex-wrap:wrap;margin:6px 0">{"".join(thumbs)}</div>' if thumbs else ""
        body = f'<div role="img" aria-label="{html.escape(w["alt"])}" style="max-width:{WIDTH}px">{rows}{row}{final}</div>'
        return yours.figure(w["title"], body, alt=w["alt"])

    def heard(part, secs, value):
        s = number(secs, lang, 2 if secs < 1 else 1)
        if part == "encode":
            times["encode"] += secs
            lines.append(w["encode"].format(s=s))
        elif part == "denoise":
            times["denoise"].append(secs)
            lines.append(w["step"].format(k=len(times["denoise"]), s=s))
            thumbs.append(f'<img src="{imagegen.png(model.preview(value), 72)}" alt="" width="72" height="72" '
                          f'style="display:block;border-radius:3px">')
        else:
            times["decode"] += secs
            lines.append(w["decode"].format(s=s))
        show(drawn())
    parts = stable_diffusion.Parts(model, mix=mix_fn, heard=heard)
    try:
        picture = make_fn(prompt, negative, int(seed), parts)
    except Exception as e:   # noqa: BLE001
        if memory_full(e):
            return f'<p><em>{html.escape(w["memory"])}</em></p>'
        return _note(w["error"].format(why=f"{type(e).__name__}: {e}"), _LOSS_UI)
    import numpy as np
    if not isinstance(picture, np.ndarray) or picture.ndim != 3:
        return _note(w["no_picture"], _LOSS_UI)
    d = sum(times["denoise"])
    t = times["encode"] + d + times["decode"]
    final = (f'<img src="{imagegen.png(picture, 330)}" alt="{html.escape(prompt)}" '
             f'style="display:block;width:100%;max-width:330px;border-radius:4px">'
             + _note(w["sum"].format(t=number(t, lang, 1), e=number(times["encode"], lang, 2), d=number(d, lang, 1),
                                     n=len(times["denoise"]), c=number(times["decode"], lang, 1))))
    return drawn(final)
